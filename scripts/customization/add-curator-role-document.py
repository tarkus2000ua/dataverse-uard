"""Add the curator role PDF link before a standalone curator workflow."""
from pathlib import Path
import argparse

FILENAME = 'uard-curator-role.pdf'
MARKUP = '''<aside class="note" id="curator-role-document" aria-label="Документ про роль куратора" style="margin:0 0 24px"><a href="uard-curator-role.pdf" target="_blank" rel="noopener" hreflang="uk"><strong>Роль та обов’язки куратора</strong></a><span class="muted">PDF · 31 с.</span></aside>'''

def add_document_link(page):
    if 'id="curator-role-document"' in page:
        assert MARKUP in page, 'Unexpected existing role document block'
        return page
    assert page.count('<main>') == 1, 'Expected one main workflow'
    return page.replace('<main>', MARKUP + '\n<main>', 1)

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('html', type=Path)
    args = parser.parse_args()
    page = args.html.read_text(encoding='utf-8')
    args.html.write_text(add_document_link(page), encoding='utf-8')
