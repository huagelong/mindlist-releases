"""Restore ONNX Runtime 1.15.1 from Microsoft's checksum-pinned NuGet package."""
import argparse
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import tempfile
from urllib.parse import urljoin, urlparse
from urllib.request import url2pathname
import zipfile


PACKAGE_URL = ('https://api.nuget.org/v3-flatcontainer/microsoft.ml.onnxruntime/'
               '1.15.1/microsoft.ml.onnxruntime.1.15.1.nupkg')
PACKAGE_SHA256 = 'da45c9bf6472637fc97eec243eac979cdc3456d0e4380ecfeffdeec75a627431'
IOS_PREFIX = 'runtimes/ios/native/onnxruntime.xcframework/'


def install_linux(archive, bundle):
    library = archive.read('runtimes/linux-arm64/native/libonnxruntime.so')
    if library[:6] != b'\x7fELF\x02\x01' or int.from_bytes(library[18:20], 'little') != 183:
        raise ValueError('Expected a Linux AArch64 ONNX Runtime library')
    destination = bundle / 'lib'
    if not destination.is_dir():
        raise ValueError('Build the Linux bundle before installing ONNX Runtime')
    (destination / 'libonnxruntime.so.1.15.1').write_bytes(library)
    (destination / 'onnxruntime-LICENSE.txt').write_bytes(archive.read('LICENSE.txt'))


def install_ios(archive, package_config):
    config = json.loads(package_config.read_text(encoding='utf-8'))
    package = next(item for item in config['packages'] if item['name'] == 'onnxruntime')
    root_uri = urljoin(package_config.resolve().as_uri(), package['rootUri'])
    parsed = urlparse(root_uri)
    if parsed.scheme != 'file' or parsed.netloc:
        raise ValueError('Expected a local onnxruntime package')
    ios = Path(url2pathname(parsed.path)) / 'ios'
    podspec = ios / 'onnxruntime.podspec'
    original = podspec.read_text(encoding='utf-8')
    dependency = "  s.dependency 'onnxruntime-objc', '1.15.1'"
    if original.count(dependency) != 1:
        raise ValueError('Expected the unmodified onnxruntime 1.4.1 iOS podspec')
    # The Flutter plugin calls the C API through Dart FFI; it does not use ObjC.
    # Keep its entry point linked even though no Swift/ObjC source references it.
    replacement = "\n".join([
        "  s.vendored_frameworks = 'onnxruntime.xcframework'",
        "  s.libraries = 'c++'",
        "  s.weak_frameworks = 'CoreML'",
        "  s.user_target_xcconfig = { 'OTHER_LDFLAGS' => '$(inherited) -Wl,-u,_OrtGetApiBase' }",
    ])
    for name in archive.namelist():
        if name.startswith(IOS_PREFIX) and not name.endswith('/'):
            relative = Path(name.removeprefix(IOS_PREFIX))
            if relative.is_absolute() or '..' in relative.parts:
                raise ValueError('Invalid framework member path')
            target = ios / 'onnxruntime.xcframework' / relative
            target.parent.mkdir(parents=True, exist_ok=True)
            with archive.open(name) as source, target.open('wb') as destination:
                shutil.copyfileobj(source, destination)
    framework = ios / 'onnxruntime.xcframework'
    if not (framework / 'ios-arm64/onnxruntime.framework/onnxruntime').is_file():
        raise ValueError('The NuGet package is missing the iOS device framework')
    (ios / 'onnxruntime-LICENSE.txt').write_bytes(archive.read('LICENSE.txt'))
    podspec.write_text(original.replace(dependency, replacement), encoding='utf-8')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('platform', choices=['linux-arm64', 'ios'])
    parser.add_argument('--archive', type=Path, help='Use an already downloaded package')
    parser.add_argument('--bundle', type=Path, default=Path('build/linux/arm64/release/bundle'))
    parser.add_argument('--package-config', type=Path, default=Path('.dart_tool/package_config.json'))
    args = parser.parse_args()
    with tempfile.TemporaryDirectory(prefix='mindlist-onnx-') as temporary:
        archive_path = args.archive or Path(temporary) / 'onnxruntime.nupkg'
        if args.archive is None:
            subprocess.run(['curl', '--fail', '--location', '--retry', '3',
                            '--connect-timeout', '20', '--max-time', '300',
                            '--output', str(archive_path), PACKAGE_URL], check=True)
        with archive_path.open('rb') as source:
            actual_hash = hashlib.file_digest(source, 'sha256').hexdigest()
        if actual_hash != PACKAGE_SHA256:
            raise ValueError('ONNX Runtime NuGet checksum mismatch')
        with zipfile.ZipFile(archive_path) as archive:
            if args.platform == 'linux-arm64':
                install_linux(archive, args.bundle)
            else:
                install_ios(archive, args.package_config)
    print(f'Installed verified ONNX Runtime 1.15.1 for {args.platform}.')


if __name__ == '__main__':
    main()
