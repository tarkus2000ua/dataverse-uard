#!/usr/bin/env python3
"""Prepare, apply, verify and roll back the UaRD instructions overlay (Python 3.9+)."""
import argparse
import difflib
import hashlib
import http.cookiejar
import json
import os
from pathlib import Path
import re
import stat
import sys
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
import zipfile
from html.parser import HTMLParser

sys.dont_write_bytecode = True
PACKAGE = Path(__file__).resolve().parent


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def contained(path, root):
    return path == root or root in path.parents


def local_file(root, relative):
    rel = Path(relative)
    require(not rel.is_absolute() and '..' not in rel.parts, 'Unsafe relative path: ' + relative)
    result = root / rel
    require(contained(result.resolve(), root.resolve()), 'Path escapes its configured root: ' + str(result))
    require(not result.is_symlink(), 'Symbolic-link target requires manual review: ' + str(result))
    return result


def read_json(path):
    return json.loads(Path(path).read_text(encoding='utf-8-sig'))


def save_json(path, value):
    Path(path).write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    Path(path).chmod(0o600)


def check_package():
    checks = (PACKAGE / 'SHA256SUMS').read_text(encoding='utf-8').splitlines()
    for line in checks:
        expected, relative = line.split('  ', 1)
        path = local_file(PACKAGE, relative)
        require(path.is_file() and digest(path.read_bytes()) == expected, 'Package checksum mismatch: ' + relative)
    manifest = read_json(PACKAGE / 'manifest.json')
    require(manifest['dataverse_version'] == '6.12', 'Unexpected package platform')
    for entry in manifest['files']:
        path = local_file(PACKAGE / 'payload/application', entry['path'])
        require(path.is_file() and digest(path.read_bytes()) == entry['sha256'], 'Payload mismatch: ' + entry['path'])
    return manifest


def file_info(path):
    if not path.exists():
        return None
    require(path.is_file() and not path.is_symlink(), 'Expected a regular file: ' + str(path))
    st = path.stat()
    return {'sha256': digest(path.read_bytes()), 'mode': stat.S_IMODE(st.st_mode), 'uid': st.st_uid, 'gid': st.st_gid}


def load_config(path):
    cfg = read_json(path)
    require(cfg.get('dataverse_version') == '6.12', 'Confirm Dataverse 6.12 in config first')
    for key in ['app_dir', 'language_dir', 'footer_file']:
        require(Path(cfg[key]).is_absolute(), key + ' must be an absolute production path')
        cfg[key] = str(Path(cfg[key]).resolve())
    app = Path(cfg['app_dir'])
    require(app != Path('/') and (app / 'WEB-INF/web.xml').is_file(), 'app_dir is not the existing exploded Dataverse application')
    require(Path(cfg['language_dir']).is_dir(), 'The active dataverse.lang.directory must exist')
    require(Path(cfg['footer_file']).is_file(), 'The active FooterCustomizationFile must exist')
    aliases = cfg.setdefault('alias_dirs', {})
    require(set(aliases) <= {'curator-guide', 'researcher-guide'}, 'Only the two guide aliases are supported')
    for key, value in list(aliases.items()):
        target = Path(value)
        require(target.is_absolute() and target.resolve() != Path('/'), 'Alias directory must be explicit and absolute')
        aliases[key] = str(target.resolve())
        require(not contained(app, target.resolve()), 'Alias directory cannot contain the application root')
    return cfg


def update_pretty(text):
    namespace = 'http://ocpsoft.com/prettyfaces/3.3.0'
    root = ET.fromstring(text)
    require(root.tag == '{' + namespace + '}pretty-config' and '<pretty-config' in text, 'Unexpected PrettyFaces XML; merge the supplied snippet manually')
    extra = []
    for role in ['curator', 'researcher']:
        identity = 'uard-' + role + '-guide'
        route = '/' + role + '-guide/'
        view = '/' + role + '-guide/index.html'
        matches = [node for node in root if any(child.tag.endswith('}pattern') and child.attrib.get('value') == route for child in node)]
        require(len(matches) <= 1, 'Duplicate PrettyFaces route: ' + route)
        if matches:
            views = [child.attrib.get('value') for child in matches[0] if child.tag.endswith('}view-id')]
            require(views == [view], 'Conflicting PrettyFaces route: ' + route)
            continue
        require(not any(node.attrib.get('id') == identity for node in root), 'Conflicting PrettyFaces ID: ' + identity)
        extra.append('    <url-mapping id="' + identity + '">\n        <pattern value="' + route + '" />\n        <view-id value="' + view + '" />\n    </url-mapping>\n')
    if extra:
        require(text.count('</pretty-config>') == 1, 'Unexpected PrettyFaces closing tag')
        text = text.replace('</pretty-config>', '\n' + '\n'.join(extra) + '</pretty-config>', 1)
    ET.fromstring(text)
    return text


def update_footer(text):
    pattern = r'<(?P<tag>span|a)(?P<attrs>[^>]*\bdata-footer-text=[\"\x27]documents[\"\x27][^>]*)>(?P<label>[^<]*)</(?P=tag)>'
    matches = list(re.finditer(pattern, text))
    require(len(matches) == 1, 'Expected one Documents footer marker; review the live footer manually')
    match = matches[0]
    attrs = re.sub(r'\s+href=([\"\x27]).*?\1', '', match['attrs'])
    def remove_pending(found):
        classes = [value for value in found[2].split() if value != 'uard-footer__pending']
        return ' class=' + found[1] + ' '.join(classes) + found[1] if classes else ''
    attrs = re.sub(r'\s+class=([\"\x27])(.*?)\1', remove_pending, attrs)
    replacement = '<a href="/documents.xhtml"' + attrs + '>' + match['label'] + '</a>'
    return text[:match.start()] + replacement + text[match.end():]


def header_patch(text):
    from reference_materials import update_header, MENU_ICONS
    result = update_header(text)
    caption = re.search(r'(<a\b(?=[^>]*\bid="uard-guides-menu")[^>]*>)(.*?)(</a>)', result, re.S)
    require(caption is not None, 'Native Help anchor is absent')
    content, count = re.subn(r'(<h:outputText\b[^>]*\bvalue=")[^"]*(")', lambda m: m[1] + "#{bundle['org.header.guides.help']}" + m[2], caption[2], count=1)
    require(count == 1, 'Unexpected native Help caption')
    result = result[:caption.start()] + caption[1] + content + caption[3] + result[caption.end():]
    css = (PACKAGE / 'payload/application/resources/css/uard/reference-menu.css').read_bytes()
    result = re.sub(r'/resources/css/uard/reference-menu\.css(?:\?v=[a-f0-9]+)?', '/resources/css/uard/reference-menu.css?v=' + digest(css)[:12], result)
    ET.fromstring(result)
    require(result.count('uard-guides__icon') == len(MENU_ICONS), 'Unexpected Help icon count')
    return result


def prepare(args):
    manifest = check_package()
    cfg = load_config(args.config)
    work = Path(args.work_dir).absolute()
    app = Path(cfg['app_dir'])
    protected = [app, Path(cfg['language_dir'])] + [Path(p) for p in cfg['alias_dirs'].values()]
    if Path(cfg['footer_file']).parent != Path('/'):
        protected.append(Path(cfg['footer_file']).parent)
    require(not any(contained(work.resolve(), root) for root in protected), 'Use a private work directory outside all web/language roots')
    require(not work.exists(), 'Use a new work directory; existing plans/backups are retained')
    items = {}
    def add(path, data, category, default_owner=None):
        path = Path(path)
        require(not path.is_symlink(), 'Review symbolic link first: ' + str(path))
        before = file_info(path)
        if before and before['sha256'] == digest(data):
            return
        require(str(path) not in items, 'Duplicate target: ' + str(path))
        meta = dict(before or dict(default_owner or file_info(app / 'dataverse_header.xhtml'), mode=0o644))
        meta.pop('sha256', None)
        items[str(path)] = {'path': str(path), 'data': data, 'before': before, 'meta': meta, 'category': category}
    for entry in manifest['files']:
        source = local_file(PACKAGE / 'payload/application', entry['path'])
        add(local_file(app, entry['path']), source.read_bytes(), 'application')
    header = app / 'dataverse_header.xhtml'
    add(header, header_patch(header.read_bytes().decode('utf-8')).encode('utf-8'), 'merge-header')
    pretty = app / 'WEB-INF/pretty-config.xml'
    add(pretty, update_pretty(pretty.read_bytes().decode('utf-8')).encode('utf-8'), 'merge-routes')
    from reference_materials import merge_bundle
    labels = read_json(PACKAGE / 'merge/labels.json')
    packaged = app / 'WEB-INF/classes/propertyFiles/Bundle.properties'
    require(packaged.is_file(), 'Packaged English fallback was not found')
    bundles = [(packaged, 'en')]
    language_dir = Path(cfg['language_dir'])
    if (language_dir / 'Bundle.properties').is_file():
        bundles.append((language_dir / 'Bundle.properties', 'en'))
    uk_bundles = [language_dir / name for name in ['Bundle_uk.properties', 'Bundle_ua.properties'] if (language_dir / name).is_file()]
    require(uk_bundles, 'No active Bundle_uk.properties or Bundle_ua.properties found in language_dir')
    bundles.extend((path, 'uk') for path in uk_bundles)
    for path, language in bundles:
        add(path, merge_bundle(path.read_bytes().decode('utf-8'), language, labels[language]).encode('utf-8'), 'merge-translations')
    footer = Path(cfg['footer_file'])
    add(footer, update_footer(footer.read_bytes().decode('utf-8')).encode('utf-8'), 'merge-footer')
    for name, directory in cfg['alias_dirs'].items():
        alias = Path(directory)
        owner = file_info(alias / 'index.html') or file_info(header)
        for entry in manifest['files']:
            if entry['path'].startswith(name + '/'):
                relative = entry['path'].split('/', 1)[1]
                source = local_file(PACKAGE / 'payload/application', entry['path'])
                add(local_file(alias, relative), source.read_bytes(), 'alias', owner)
    work.mkdir(parents=True, mode=0o700)
    work.chmod(0o700)
    prepared = work / 'prepared'
    prepared.mkdir(mode=0o700)
    entries = []
    diff = []
    for index, item in enumerate(items.values()):
        data = item.pop('data')
        key = str(index)
        destination = prepared / key
        destination.write_bytes(data)
        destination.chmod(0o600)
        entry = dict(item, prepared=key, sha256=digest(data), action='REPLACE' if item['before'] else 'ADD')
        entries.append(entry)
        target = Path(item['path'])
        if item['category'].startswith('merge'):
            old = target.read_bytes().decode('utf-8').splitlines(keepends=True)
            new = data.decode('utf-8').splitlines(keepends=True)
            diff.extend(difflib.unified_diff(old, new, fromfile=str(target), tofile=str(target) + ' (prepared)'))
    plan = {'schema': 1, 'package_commit': manifest['source_commit'], 'config': cfg, 'entries': entries}
    save_json(work / 'plan.json', plan)
    (work / 'changes.diff').write_text(''.join(diff), encoding='utf-8')
    (work / 'changes.diff').chmod(0o600)
    listing = 'ACTION\tKIND\tPREPARED FILE\tTARGET\n' + ''.join(e['action'] + '\t' + e['category'] + '\tprepared/' + e['prepared'] + '\t' + e['path'] + '\n' for e in entries)
    (work / 'files.tsv').write_text(listing, encoding='utf-8')
    (work / 'files.tsv').chmod(0o600)
    print(listing, end='')
    print('Prepared only. Review files.tsv and changes.diff; production files were not written.')


def load_plan(work):
    work = Path(work).resolve()
    plan = read_json(work / 'plan.json')
    require(plan['schema'] == 1, 'Unsupported plan')
    check_package()
    manifest = read_json(PACKAGE / 'manifest.json')
    require(plan['package_commit'] == manifest['source_commit'], 'Plan belongs to another package')
    for entry in plan['entries']:
        prepared = local_file(work / 'prepared', entry['prepared'])
        require(prepared.is_file() and digest(prepared.read_bytes()) == entry['sha256'], 'Prepared file changed: ' + entry['path'])
    return work, plan


def atomic(path, data, meta):
    missing = []
    parent = path.parent
    while not parent.exists():
        missing.append(parent)
        parent = parent.parent
    for directory in reversed(missing):
        directory.mkdir(mode=0o755)
        os.chown(directory, meta['uid'], meta['gid'])
    temp = path.with_name(path.name + '.uard-instructions-next')
    require(not temp.exists(), 'Temporary target already exists: ' + str(temp))
    try:
        with temp.open('xb') as stream:
            stream.write(data)
            stream.flush()
            os.fsync(stream.fileno())
        os.chown(temp, meta['uid'], meta['gid'])
        os.chmod(temp, meta['mode'])
        os.replace(temp, path)
    finally:
        if temp.exists():
            temp.unlink()


def restore_entry(work, entry):
    target = Path(entry['path'])
    if entry['before'] is None:
        if target.exists():
            target.unlink()
    else:
        atomic(target, (work / 'originals' / entry['prepared']).read_bytes(), entry['before'])


def apply(args):
    work, plan = load_plan(args.work_dir)
    require(not (work / 'installed.json').exists() and not (work / 'originals').exists(), 'Plan already applied; use a new plan or rollback')
    # Check every preimage before touching the first destination.
    for entry in plan['entries']:
        require(file_info(Path(entry['path'])) == entry['before'], 'Target changed after preparation: ' + entry['path'])
    originals = work / 'originals'
    originals.mkdir(mode=0o700)
    for entry in plan['entries']:
        if entry['before']:
            backup = originals / entry['prepared']
            backup.write_bytes(Path(entry['path']).read_bytes())
            backup.chmod(0o600)
    save_json(work / 'install-state.json', {'state': 'applying'})
    applied = []
    try:
        for entry in plan['entries']:
            target = Path(entry['path'])
            require(file_info(target) == entry['before'], 'Target changed during installation: ' + entry['path'])
            atomic(target, (work / 'prepared' / entry['prepared']).read_bytes(), entry['meta'])
            applied.append(entry)
        for entry in plan['entries']:
            require(file_info(Path(entry['path'])) == dict(entry['meta'], sha256=entry['sha256']), 'Installed bytes/metadata mismatch: ' + entry['path'])
    except BaseException:
        # Also restore an atomic write interrupted just before it was journaled.
        for entry in reversed(plan['entries']):
            current = file_info(Path(entry['path']))
            if current == dict(entry['meta'], sha256=entry['sha256']):
                restore_entry(work, entry)
            else:
                require(current == entry['before'], 'Manual recovery needed after concurrent edit: ' + entry['path'])
        save_json(work / 'install-state.json', {'state': 'automatically-restored'})
        raise
    save_json(work / 'installed.json', {'installed_files': len(applied), 'package_commit': plan['package_commit']})
    print('Installed', len(applied), 'planned files. Backups:', originals)


def rollback(args):
    work, plan = load_plan(args.work_dir)
    require((work / 'installed.json').is_file() or (work / 'install-state.json').is_file(), 'No started installation in this work directory')
    require(not (work / 'rolled-back.json').exists(), 'Already rolled back')
    for entry in plan['entries']:
        current = file_info(Path(entry['path']))
        require(current == dict(entry['meta'], sha256=entry['sha256']) or current == entry['before'], 'Do not overwrite a later edit: ' + entry['path'])
        if entry['before']:
            backup = work / 'originals' / entry['prepared']
            require(backup.is_file() and digest(backup.read_bytes()) == entry['before']['sha256'], 'Backup mismatch')
    for entry in reversed(plan['entries']):
        if file_info(Path(entry['path'])) != entry['before']:
            restore_entry(work, entry)
    save_json(work / 'rolled-back.json', {'restored_files': len(plan['entries'])})
    print('Restored only planned files. Newly created empty directories were retained.')


class CatalogParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.materials = []
        self.menu = 0
        self.footer = False

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        classes = attrs.get('class', '').split()
        if tag == 'a' and 'uard-documents__link' in classes:
            self.materials.append(attrs['href'])
        if tag == 'a' and 'uard-guides__link' in classes:
            self.menu += 1
        if tag == 'a' and attrs.get('data-footer-text') == 'documents' and attrs.get('href') == '/documents.xhtml':
            self.footer = True


def verify(args):
    manifest = check_package()
    base = args.base_url.rstrip('/')
    require(urllib.parse.urlsplit(base).scheme in ['http', 'https'], 'Expected an HTTP(S) base URL')
    opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(http.cookiejar.CookieJar()))
    def fetch(path):
        url = urllib.parse.urljoin(base + '/', path.lstrip('/'))
        with opener.open(url, timeout=30) as response:
            require(response.status == 200, 'Unexpected HTTP status: ' + url)
            return response.read(), response.headers.get('Content-Type', '')
    info = json.loads(fetch('/api/info/version')[0].decode('utf-8'))
    require(info.get('data', {}).get('version') == '6.12', 'The target does not report Dataverse 6.12')
    parser = CatalogParser()
    parser.feed(fetch('/documents.xhtml')[0].decode('utf-8'))
    expected = CatalogParser()
    expected.feed((PACKAGE / 'payload/application/uard/content/documents.uk.xhtml').read_text(encoding='utf-8'))
    from reference_materials import MENU_ICONS
    require(len(parser.materials) == len(set(parser.materials)) == len(expected.materials), 'Unexpected catalog destination count')
    require(parser.menu == len(MENU_ICONS) and parser.footer, 'Updated Help/footer is not rendered; reload the server view/bundle cache')
    for path in parser.materials:
        fetch(path)
    for entry in manifest['files']:
        path = entry['path']
        if path.endswith('.xhtml'):
            continue
        data, mime = fetch('/' + path)
        require(digest(data) == entry['sha256'], 'Public bytes differ (check Apache alias/cache): /' + path)
        if path.endswith('.pdf'):
            require('pdf' in mime.lower() and data.startswith(b'%PDF'), 'Unexpected PDF response: ' + path)
    print('Verified Dataverse 6.12,', len(parser.materials), 'destinations,', parser.menu, 'Help links, footer and all public payload hashes at', base)


def build_war(args):
    work, plan = load_plan(args.work_dir)
    require((work / 'installed.json').is_file() and not (work / 'rolled-back.json').exists(), 'Install this plan before archiving')
    for entry in plan['entries']:
        require(file_info(Path(entry['path'])) == dict(entry['meta'], sha256=entry['sha256']), 'Installed file changed: ' + entry['path'])
    app = Path(plan['config']['app_dir'])
    output = Path(args.output).absolute()
    require(not contained(output.resolve(), app) and not output.exists(), 'Choose a new WAR path outside the application')
    with zipfile.ZipFile(output, 'x', compression=zipfile.ZIP_DEFLATED, compresslevel=6, strict_timestamps=False) as archive:
        for path in sorted(app.rglob('*')):
            require(not path.is_symlink(), 'Review application symlink before archiving: ' + str(path))
            if path.is_file():
                archive.write(path, path.relative_to(app).as_posix())
    with zipfile.ZipFile(output) as archive:
        require(archive.testzip() is None, 'WAR CRC verification failed')
    output.chmod(0o600)
    print(digest(output.read_bytes()) + '  ' + str(output))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest='command', required=True)
    commands.add_parser('check-package')
    plan = commands.add_parser('plan')
    plan.add_argument('--config', required=True)
    plan.add_argument('--work-dir', required=True)
    for name in ['apply', 'rollback', 'build-war']:
        command = commands.add_parser(name)
        command.add_argument('--work-dir', required=True)
        if name == 'build-war':
            command.add_argument('--output', required=True)
    command = commands.add_parser('verify')
    command.add_argument('--base-url', required=True)
    args = parser.parse_args()
    if args.command == 'check-package':
        manifest = check_package()
        print('Package OK:', len(manifest['files']), 'application files; source', manifest['source_commit'])
    elif args.command == 'plan':
        prepare(args)
    elif args.command == 'apply':
        apply(args)
    elif args.command == 'rollback':
        rollback(args)
    elif args.command == 'verify':
        verify(args)
    else:
        build_war(args)


if __name__ == '__main__':
    try:
        main()
    except (Exception, KeyboardInterrupt) as error:
        print('ERROR:', error, file=sys.stderr)
        sys.exit(1)
