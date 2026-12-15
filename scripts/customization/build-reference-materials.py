#!/usr/bin/env python3
"""Build reference assets, their shared screen theme and stylesheet cache keys."""
from pathlib import Path
import argparse
import hashlib
import json
import re
import shutil

ROOT = Path(__file__).resolve().parents[2]

def assets():
    entries = json.loads((ROOT / 'customization/reference-materials/assets.json').read_text(encoding='utf-8'))
    for item in entries:
        source = ROOT / item['source']
        destination = ROOT / 'src/main/webapp' / item['destination']
        assert source.is_file(), source
        yield source, destination

def stylesheet_keys(check):
    for name, page_name in [('documents', 'documents.xhtml'), ('reference-menu', 'dataverse_header.xhtml')]:
        css = ROOT / f'src/main/webapp/resources/css/uard/{name}.css'
        page = ROOT / 'src/main/webapp' / page_name
        digest = hashlib.sha256(css.read_bytes()).hexdigest()[:12]
        text = page.read_text(encoding='utf-8')
        path = f'/resources/css/uard/{name}.css'
        pattern = re.escape(path) + r'(?:\?v=[a-f0-9]+)?'
        assert len(re.findall(pattern, text)) == 1, page
        updated = re.sub(pattern, path + '?v=' + digest, text)
        if check:
            assert updated == text, f'Rebuild reference materials to refresh {page_name}'
        elif updated != text:
            page.write_text(updated, encoding='utf-8')

def guide_theme(check):
    theme = (ROOT / 'customization/interactive-guides/theme.css').read_text(encoding='utf-8')
    markup = '<style id="uard-screen-theme">' + theme + '</style>'
    pattern = r'<style id="uard-screen-theme">.*?</style>'
    for role in ['curator', 'researcher']:
        page = ROOT / f'customization/interactive-guides/{role}/index.html'
        text = page.read_text(encoding='utf-8')
        count = len(re.findall(pattern, text, re.S))
        assert count <= 1
        if count:
            updated = re.sub(pattern, lambda _: markup, text, flags=re.S)
        else:
            assert text.count('</head>') == 1
            updated = text.replace('</head>', markup + '</head>', 1)
        if check:
            assert updated == text, f'Rebuild the shared theme in {page}'
        elif updated != text:
            page.write_text(updated, encoding='utf-8')

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    stylesheet_keys(args.check)
    guide_theme(args.check)
    count = 0
    for source, destination in assets():
        if args.check:
            assert destination.is_file() and hashlib.sha256(source.read_bytes()).digest() == hashlib.sha256(destination.read_bytes()).digest(), destination
        else:
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(source, destination)
        count += 1
    print(('Verified' if args.check else 'Built') + f' {count} public reference assets, shared theme and stylesheet keys.')
