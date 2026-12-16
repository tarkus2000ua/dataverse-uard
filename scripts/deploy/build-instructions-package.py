#!/usr/bin/env python3
"""Build the production instructions transport from a committed UaRD revision."""
import argparse
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import zipfile

ROOT = Path(__file__).resolve().parents[2]
SOURCES = Path(__file__).resolve().parent / 'instructions-package'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output-dir', required=True)
    parser.add_argument('--ref', default='HEAD')
    parser.add_argument('--date', default='2026-12-15')
    args = parser.parse_args()
    output = Path(args.output_dir).resolve()
    name = 'uard-instructions-production-' + args.date
    package = output / name
    archive_path = output / (name + '.zip')
    if package.exists() or archive_path.exists():
        raise SystemExit('Use a new output directory; existing packages are not overwritten')
    def git(*words):
        return subprocess.check_output(['git', '-C', str(ROOT), *words])
    commit = git('rev-parse', args.ref + '^{commit}').decode().strip()
    def committed(path):
        return git('show', commit + ':' + path)
    assets = json.loads(committed('customization/reference-materials/assets.json'))
    paths = [item['destination'] for item in assets] + [
        'documents.xhtml', 'uard/content/documents.uk.xhtml', 'uard/content/documents.en.xhtml',
        'resources/css/uard/documents.css', 'resources/css/uard/reference-menu.css',
    ]
    assert len(paths) == len(set(paths)) and len(paths) >= 16
    package.mkdir(parents=True)
    entries = []
    for relative in paths:
        content = committed('src/main/webapp/' + relative)
        destination = package / 'payload/application' / relative
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_bytes(content)
        entries.append({'path': relative, 'bytes': len(content), 'sha256': hashlib.sha256(content).hexdigest()})
    for filename in ['admin.py', 'config.example.json', 'README.md']:
        shutil.copyfile(SOURCES / filename, package / filename)
    shutil.copyfile(SOURCES / 'VALIDATION.md', package / 'VALIDATION.md')
    shutil.copyfile(SOURCES / 'validation-results.json', package / 'VALIDATION.json')
    (package / 'reference_materials.py').write_bytes(committed('scripts/customization/reference_materials.py'))
    merge = package / 'merge'
    merge.mkdir()
    labels = {}
    for lang, filename in [('en', 'Bundle.properties'), ('uk', 'Bundle_ua.properties')]:
        labels[lang] = {}
        for line in committed('customization/lang/' + filename).decode('utf-8').splitlines():
            if line.startswith('org.header.guides.') and not line.startswith('org.header.guides.draft='):
                key, value = line.split('=', 1)
                labels[lang][key] = value
    (merge / 'labels.json').write_text(json.dumps(labels, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    (merge / 'footer-links.partial.json').write_text('{"documents": "/documents.xhtml"}\n', encoding='utf-8')
    (package / 'PDF-PROVENANCE.json').write_bytes(committed('customization/reference-materials/pdf/manifest.json'))
    manifest = {
        'schema': 1, 'date': args.date, 'dataverse_version': '6.12', 'source_commit': commit,
        'tested_source_commits': ['e1c3ebd793', 'c5793285bf'], 'files': entries,
        'retained_prerequisites': ['/guide/', '/video-guides.xhtml'],
        'production_read_only_review': {
            'date': args.date, 'base_url': 'https://uard.dntb.gov.ua',
            'existing_header': 'uard-guides-menu: written reference and video guides',
            'existing_videos': 4, 'documents_footer': 'pending text',
            'institution_link_to_preserve': '/institution-registration-email.xhtml',
        },
    }
    (package / 'manifest.json').write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    listing = 'ACTION\tAPPLICATION-RELATIVE PATH\tBYTES\tSHA256\n'
    listing += ''.join('ADD/REPLACE\t' + e['path'] + '\t' + str(e['bytes']) + '\t' + e['sha256'] + '\n' for e in entries)
    listing += '\nMERGE\tdataverse_header.xhtml\nMERGE\tWEB-INF/pretty-config.xml\nMERGE\tWEB-INF/classes/propertyFiles/Bundle.properties\nMERGE\tactive language_dir/Bundle*.properties (EN and UK/UA only)\nMERGE\tactive FooterCustomizationFile\n'
    (package / 'FILES.tsv').write_text(listing, encoding='utf-8')
    sums = []
    for path in sorted(package.rglob('*')):
        if path.is_file():
            sums.append(hashlib.sha256(path.read_bytes()).hexdigest() + '  ' + path.relative_to(package).as_posix())
    (package / 'SHA256SUMS').write_text('\n'.join(sums) + '\n', encoding='utf-8')
    subprocess.run(['python3', str(package / 'admin.py'), 'check-package'], check=True)
    year, month, day = [int(value) for value in args.date.split('-')]
    with zipfile.ZipFile(archive_path, 'x', compression=zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        for path in sorted(package.rglob('*')):
            if path.is_file():
                info = zipfile.ZipInfo(name + '/' + path.relative_to(package).as_posix(), (year, month, day, 0, 0, 0))
                info.compress_type = zipfile.ZIP_DEFLATED
                info.create_system = 3
                info.external_attr = 0o100644 << 16
                archive.writestr(info, path.read_bytes(), compress_type=zipfile.ZIP_DEFLATED, compresslevel=9)
    with zipfile.ZipFile(archive_path) as archive:
        assert archive.testzip() is None
    sha = hashlib.sha256(archive_path.read_bytes()).hexdigest()
    (output / (name + '.zip.sha256')).write_text(sha + '  ' + archive_path.name + '\n', encoding='utf-8')
    print(json.dumps({'archive': str(archive_path), 'bytes': archive_path.stat().st_size, 'sha256': sha, 'application_files': len(entries), 'source_commit': commit}, indent=2))


if __name__ == '__main__':
    main()
