import importlib.util
import io
import json
import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
from botocore.exceptions import ClientError

spec = importlib.util.spec_from_file_location('publish_r2', Path(__file__).with_name('publish_r2.py'))
release = importlib.util.module_from_spec(spec)
spec.loader.exec_module(release)


class Storage:
    def __init__(self):
        self.objects = {}
        self.uploads = 0
        self.deleted = []
        self.delete_error = False
        self.upload_options = []

    def head_object(self, Bucket, Key):
        if Key not in self.objects:
            raise ClientError({'Error': {'Code': '404'}}, 'HeadObject')
        return self.objects[Key]

    def upload_file(self, path, bucket, key, ExtraArgs):
        self.uploads += 1
        self.upload_options.append(ExtraArgs)
        self.objects[key] = {'ContentLength': Path(path).stat().st_size, 'Metadata': ExtraArgs['Metadata']}

    def get_paginator(self, name):
        return self

    def paginate(self, Bucket, Prefix, Delimiter=None):
        if Delimiter:
            yield {'CommonPrefixes': [{'Prefix': 'releases/0.9.0-99/'}]}
            return
        yield {'Contents': [{'Key': Prefix + 'one.exe'}]}
        yield {'Contents': [{'Key': Prefix + 'two.zip'}]}

    def delete_objects(self, Bucket, Delete):
        self.deleted += [item['Key'] for item in Delete['Objects']]
        return {'Errors': [{'Code': 'AccessDenied'}]} if self.delete_error else {}


class PublishTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.files = self.root / 'artifacts'
        self.files.mkdir()
        for number in range(15):
            (self.files / f'MindList-test-{number}.zip').write_bytes(b'installer')
        notes = self.root / 'notes.txt'
        self.notes = '\n'.join(f'<{tag}>\n{tag} · 同步\n</{tag}>' for tag in
                               ('en-US', 'de-DE', 'es-ES', 'fr-FR', 'ja-JP', 'ko-KR', 'pt-BR', 'zh-CN', 'zh-TW'))
        notes.write_text(self.notes, encoding='utf-8')
        self.payload = self.root / 'payload.json'
        config = {'VERSION_NAME': '2.0.0', 'BUILD_NUMBER': '100', 'SOURCE_SHA': 'a' * 40,
                  'RELEASE_R2_BUCKET': 'release-test', 'RELEASE_DOWNLOAD_ORIGIN': 'https://download.example',
                  'RELEASE_NOTES_FILE': str(notes), 'MINDLIST_RELEASE_API': 'https://app.example',
                  'RELEASE_INGEST_TOKEN': 'placeholder-token'}
        env = patch.dict(os.environ, config)
        env.start()
        self.addCleanup(env.stop)
        self.storage = Storage()
        client = patch.object(release, 's3_client', return_value=self.storage)
        client.start()
        self.addCleanup(client.stop)

    def test_upload_is_immutable_and_retry_verifies_without_overwriting(self):
        release.upload(self.files, self.payload)
        payload = json.loads(self.payload.read_text(encoding='utf-8'))
        self.assertEqual(len(payload['artifacts']), 15)
        self.assertEqual(payload['releaseNotes'], self.notes)
        release.upload(self.files, self.payload)
        self.assertEqual(self.storage.uploads, 15)
        self.assertTrue(all(options['StorageClass'] == 'STANDARD' for options in self.storage.upload_options))
        self.assertTrue(all(options['CacheControl'] == 'public, max-age=31536000, immutable'
                            for options in self.storage.upload_options))
        next(self.files.iterdir()).write_bytes(b'different installer')
        with self.assertRaisesRegex(ValueError, 'Refusing to overwrite'):
            release.upload(self.files, self.payload)

    def test_retry_rejects_installers_in_infrequent_access_storage(self):
        release.upload(self.files, self.payload)
        for item in self.storage.objects.values():
            item['StorageClass'] = 'STANDARD_IA'
        with self.assertRaisesRegex(ValueError, 'must use R2 Standard'):
            release.upload(self.files, self.payload)

    def test_apk_signer_metadata_is_included_in_the_pending_manifest(self):
        next(self.files.iterdir()).rename(self.files / 'MindList-test.apk')
        with patch.object(release, 'apk_signing_certificate', return_value='c' * 64) as signer:
            release.upload(self.files, self.payload)
        signer.assert_called_once()
        artifacts = json.loads(self.payload.read_text(encoding='utf-8'))['artifacts']
        self.assertEqual(next(item for item in artifacts if item['name'].endswith('.apk'))['signingCertificateSha256'], 'c' * 64)
        self.assertTrue(all('signingCertificateSha256' not in item for item in artifacts if not item['name'].endswith('.apk')))

    def test_apk_signature_verification_rejects_invalid_or_multiple_signers(self):
        sdk = self.root / 'sdk'
        jar = sdk / 'build-tools/36.0.0/lib/apksigner.jar'
        jar.parent.mkdir(parents=True)
        jar.touch()
        with patch.dict(os.environ, {'ANDROID_HOME': str(sdk)}), patch.object(release.subprocess, 'run') as run:
            run.return_value.stdout = 'Number of signers: 1\nSigner #1 certificate SHA-256 digest: ' + 'A' * 64 + '\n'
            self.assertEqual(release.apk_signing_certificate(self.root / 'test.apk'), 'a' * 64)
            self.assertTrue(run.call_args.kwargs['check'])
            self.assertIn('--verbose', run.call_args.args[0])
            run.return_value.stdout += 'Signer #2 certificate SHA-256 digest: ' + 'B' * 64 + '\n'
            with self.assertRaisesRegex(ValueError, 'one verified APK signer'):
                release.apk_signing_certificate(self.root / 'test.apk')

    def test_build_tools_37_accepts_one_certificate_across_signing_schemes(self):
        sdk = self.root / 'sdk'
        jar = sdk / 'build-tools/37.0.0/lib/apksigner.jar'
        jar.parent.mkdir(parents=True)
        jar.touch()
        output = ('Number of signers: 1\nV2 Signer: certificate SHA-256 digest: ' + 'A' * 64 +
                  '\nV3 Signer: certificate SHA-256 digest: ' + 'a' * 64 + '\n')
        with patch.dict(os.environ, {'ANDROID_HOME': str(sdk)}), patch.object(release.subprocess, 'run') as run:
            run.return_value.stdout = output
            self.assertEqual(release.apk_signing_certificate(self.root / 'test.apk'), 'a' * 64)
            for invalid in [output.replace('signers: 1', 'signers: 2'),
                            output.replace('a' * 64, 'b' * 64),
                            output.replace('Number of signers: 1\n', ''),
                            'Number of signers: 1\n']:
                run.return_value.stdout = invalid
                with self.assertRaisesRegex(ValueError, 'one verified APK signer'):
                    release.apk_signing_certificate(self.root / 'test.apk')

    def test_register_uses_scoped_endpoint_and_deletes_every_retired_page(self):
        self.payload.write_text('{}')
        result = io.BytesIO(json.dumps({'id': '2.0.0-100', 'keep': ['2.0.0-100'], 'remove': ['1.0.0-1']}).encode())
        with patch.object(release.urllib.request, 'build_opener') as opener:
            opener.return_value.open.return_value = result
            release.register(self.payload)
            request = opener.return_value.open.call_args.args[0]
            self.assertEqual(request.full_url, 'https://app.example/api/mindlist/v1/releases/ingest')
            self.assertEqual(request.get_header('User-agent'), 'MindList-Release/1.0')
        self.assertEqual(self.storage.deleted, ['releases/0.9.0-99/one.exe', 'releases/0.9.0-99/two.zip',
                                              'releases/1.0.0-1/one.exe', 'releases/1.0.0-1/two.zip'])

    def test_invalid_retention_prefix_never_deletes_objects(self):
        self.payload.write_text('{}')
        result = io.BytesIO(json.dumps({'id': '2.0.0-100', 'keep': ['2.0.0-100'], 'remove': ['1.0.0-1', '../../sync']}).encode())
        with patch.object(release.urllib.request, 'build_opener') as opener:
            opener.return_value.open.return_value = result
            with self.assertRaisesRegex(ValueError, 'retention prefix'):
                release.register(self.payload)
        self.assertEqual(self.storage.deleted, [])

    def test_register_accepts_more_than_seven_retained_builds(self):
        self.payload.write_text('{}')
        keep = ['2.0.0-100', '0.9.0-99'] + [f'2.0.0-{build}' for build in range(1, 7)]
        result = io.BytesIO(json.dumps({'id': '2.0.0-100', 'keep': keep, 'remove': ['1.0.0-1']}).encode())
        with patch.object(release.urllib.request, 'build_opener') as opener:
            opener.return_value.open.return_value = result
            release.register(self.payload)
        self.assertEqual(self.storage.deleted, ['releases/1.0.0-1/one.exe', 'releases/1.0.0-1/two.zip'])

    def test_cleanup_errors_fail_the_job(self):
        self.payload.write_text('{}')
        self.storage.delete_error = True
        result = io.BytesIO(json.dumps({'id': '2.0.0-100', 'keep': ['2.0.0-100'], 'remove': ['1.0.0-1']}).encode())
        with patch.object(release.urllib.request, 'build_opener') as opener:
            opener.return_value.open.return_value = result
            with self.assertRaisesRegex(RuntimeError, 'cleanup failed'):
                release.register(self.payload)


if __name__ == '__main__':
    unittest.main()
