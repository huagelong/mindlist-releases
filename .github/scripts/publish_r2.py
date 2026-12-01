"""Upload immutable release files, register a pending build, then prune retired R2 files."""
import argparse
import hashlib
import json
import mimetypes
import os
from pathlib import Path
import re
import subprocess
import urllib.request


def s3_client():
    import boto3
    from botocore.config import Config
    return boto3.client('s3', endpoint_url=os.environ['RELEASE_R2_ENDPOINT'], region_name='auto',
                        config=Config(signature_version='s3v4', request_checksum_calculation='when_required',
                                      response_checksum_validation='when_required', retries={'max_attempts': 5}))


def sha256(path):
    digest = hashlib.sha256()
    with path.open('rb') as source:
        for block in iter(lambda: source.read(1024 * 1024), b''):
            digest.update(block)
    return digest.hexdigest()


def apk_signing_certificate(path):
    sdk = os.environ.get('ANDROID_HOME') or os.environ.get('ANDROID_SDK_ROOT')
    jars = list(Path(sdk).glob('build-tools/*/lib/apksigner.jar')) if sdk else []
    if not jars:
        raise RuntimeError('Android build-tools are required to verify APK update compatibility')
    jar = max(jars, key=lambda item: tuple(int(n) for n in re.findall(r'\d+', item.parents[1].name)))
    java_home = os.environ.get('JAVA_HOME')
    java = str(Path(java_home) / 'bin' / ('java.exe' if os.name == 'nt' else 'java')) if java_home else 'java'
    result = subprocess.run([java, '-jar', str(jar), 'verify', '--verbose', '--print-certs', str(path)],
                            check=True, capture_output=True, text=True, timeout=60)
    signer_counts = re.findall(r'^Number of signers: (\d+)\s*$', result.stdout, re.MULTILINE)
    # Build-tools 37 labels certificates by signing scheme (for example, V2 Signer).
    certificates = set(re.findall(
        r'^(?:Signer #\d+|V[1-4](?:\.\d+)? Signer(?: #\d+)?):? certificate SHA-256 digest: ([0-9a-fA-F]{64})\s*$',
        result.stdout, re.MULTILINE))
    certificates = {certificate.lower() for certificate in certificates}
    if signer_counts != ['1'] or len(certificates) != 1:
        raise ValueError('Expected one verified APK signer')
    return certificates.pop()


def upload(directory, payload_path):
    from botocore.exceptions import ClientError
    version = os.environ['VERSION_NAME']
    build = int(os.environ['BUILD_NUMBER'])
    release_id = f'{version}-{build}'
    if not re.fullmatch(r'\d+\.\d+\.\d+-\d+', release_id):
        raise ValueError('Invalid release version')
    paths = sorted(Path(directory).iterdir())
    if len(paths) != 15 or any(not path.is_file() or not path.name.startswith('MindList-') for path in paths):
        raise ValueError('Expected exactly 15 verified installers')
    notes = Path(os.environ['RELEASE_NOTES_FILE']).read_text(encoding='utf-8-sig').strip()
    if not notes or len(notes) > 8000:
        raise ValueError('Release notes must contain 1–8000 characters')
    client = s3_client()
    bucket = os.environ['RELEASE_R2_BUCKET']
    origin = os.environ['RELEASE_DOWNLOAD_ORIGIN'].rstrip('/')
    artifacts = []
    for path in paths:
        key = f'releases/{release_id}/{path.name}'
        digest = sha256(path)
        size = path.stat().st_size
        try:
            existing = client.head_object(Bucket=bucket, Key=key)
        except ClientError as error:
            if str(error.response['Error']['Code']) not in ('404', 'NoSuchKey', 'NotFound'):
                raise
            existing = None
        if existing is not None:
            if existing['ContentLength'] != size or existing.get('Metadata', {}).get('sha256') != digest:
                raise ValueError(f'Refusing to overwrite an existing installer: {path.name}')
        else:
            client.upload_file(str(path), bucket, key, ExtraArgs={
                'StorageClass': 'STANDARD',
                'Metadata': {'sha256': digest}, 'CacheControl': 'public, max-age=31536000, immutable',
                'ContentType': mimetypes.guess_type(path.name)[0] or 'application/octet-stream',
                'ContentDisposition': f'attachment; filename="{path.name}"',
            })
        head = client.head_object(Bucket=bucket, Key=key)
        if head['ContentLength'] != size or head.get('Metadata', {}).get('sha256') != digest:
            raise ValueError(f'R2 verification failed: {path.name}')
        if head.get('StorageClass', 'STANDARD') != 'STANDARD':
            raise ValueError(f'Installer must use R2 Standard storage: {path.name}')
        artifact = {'name': path.name, 'url': f'{origin}/{key}', 'size': size, 'sha256': digest}
        if path.suffix == '.apk':
            artifact['signingCertificateSha256'] = apk_signing_certificate(path)
        artifacts.append(artifact)
    payload = {'version': version, 'buildNumber': build, 'sourceSha': os.environ['SOURCE_SHA'],
               'releaseNotes': notes, 'artifacts': artifacts}
    Path(payload_path).write_text(json.dumps(payload, ensure_ascii=False), encoding='utf-8')
    print(f'Uploaded and verified {len(artifacts)} installers for {release_id}.')


def register(payload_path):
    endpoint = os.environ['MINDLIST_RELEASE_API'].rstrip('/') + '/api/mindlist/v1/releases/ingest'
    if not endpoint.startswith('https://'):
        raise ValueError('The release API must use HTTPS')
    request = urllib.request.Request(endpoint, data=Path(payload_path).read_bytes(), method='POST', headers={
        'Authorization': 'Bearer ' + os.environ['RELEASE_INGEST_TOKEN'], 'Content-Type': 'application/json',
        'User-Agent': 'MindList-Release/1.0',
    })
    # Do not forward the release credential across a redirect.
    class NoRedirect(urllib.request.HTTPRedirectHandler):
        def redirect_request(self, req, fp, code, msg, headers, newurl):
            return None
    with urllib.request.build_opener(NoRedirect).open(request, timeout=60) as response:
        result = json.load(response)
    if (not 1 <= len(result['keep']) <= 7 or result['id'] not in result['keep'] or
            any(not re.fullmatch(r'\d+\.\d+\.\d+-\d+', item) for item in result['remove'] + result['keep'])):
        raise ValueError('Invalid retention prefix from server')
    client = s3_client()
    bucket = os.environ['RELEASE_R2_BUCKET']
    retired = set(result['remove'])
    # A failed earlier run may have uploaded files before the API received its build.
    # This workflow is serialized, so unregistered prefixes are safe to retire here.
    for page in client.get_paginator('list_objects_v2').paginate(Bucket=bucket, Prefix='releases/', Delimiter='/'):
        for item in page.get('CommonPrefixes', []):
            release_id = item['Prefix'].removeprefix('releases/').removesuffix('/')
            if re.fullmatch(r'\d+\.\d+\.\d+-\d+', release_id) and release_id not in result['keep']:
                retired.add(release_id)
    if retired.intersection(result['keep']):
        raise ValueError('Conflicting retention instructions')
    for release_id in sorted(retired):
        prefix = f'releases/{release_id}/'
        for page in client.get_paginator('list_objects_v2').paginate(Bucket=bucket, Prefix=prefix):
            objects = [{'Key': item['Key']} for item in page.get('Contents', [])]
            if objects:
                deleted = client.delete_objects(Bucket=bucket, Delete={'Objects': objects, 'Quiet': True})
                if deleted.get('Errors'):
                    raise RuntimeError('R2 cleanup failed; rerun the publish job')
        print(f'Removed retired R2 release {release_id}.')
    print(f'Build {result["id"]} is awaiting confirmation in the admin dashboard.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('mode', choices=['upload', 'register'])
    parser.add_argument('--directory', default='artifacts')
    parser.add_argument('--payload', default='release-payload.json')
    args = parser.parse_args()
    if args.mode == 'upload':
        upload(args.directory, args.payload)
    else:
        register(args.payload)
