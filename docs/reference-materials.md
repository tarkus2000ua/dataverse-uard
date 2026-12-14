# Documents and reference materials catalog

Public route: `/documents.xhtml`. Target: Dataverse 6.12.

The **Documents / Документи** entry in the supported custom footer now opens
a bilingual catalog of all eight user-facing reference materials. Native
Dataverse locale `en` selects the English fragment; `ua`/`uk` and fallback
select Ukrainian. The page reuses `dataverse_template.xhtml`, including native
authentication, support, locale selection and the configured footer.

## Grouping and destinations

| Group | Material | Destination |
| --- | --- | --- |
| Researchers | Interactive instructions | `/researcher-guide/` |
| Researchers | One-page A4 checklist | `/researcher-guide/uard-researcher-a4.pdf` |
| Curators | Interactive instructions | `/curator-guide/` |
| Curators | One-page A4 checklist | `/curator-guide/uard-curator-a4.pdf` |
| Curators | Static workflow diagram | `/curator-guide/uard-curator-workflow-uk.png` |
| Curators | Role and responsibilities | `/curator-guide/uard-curator-role-draft-20261212.pdf` |
| Shared reference | Written reference guide | `/guide/` |
| Shared reference | Video guide catalog | `/video-guides.xhtml` |

The role PDF retains **Проєкт для обговорення / Draft for discussion**.
English UI labels explicitly identify Ukrainian-only destinations. All material
links open a new tab with `noopener`; Ukrainian destinations use `hreflang="uk"`.
The PNG is the existing approved static diagram, copied byte-for-byte from the
curator-guide workspace into the maintained `customization/curator-guide/` assets.
The working Gemini/Claude prompts and internal QA documents are not published.

## Source and maintenance

- `src/main/webapp/documents.xhtml`: native Facelets wrapper and page metadata.
- `src/main/webapp/uard/content/documents.{uk,en}.xhtml`: editable catalog text.
- `src/main/webapp/resources/css/uard/documents.css`: scoped responsive styles.
- `customization/footer/links.json`: `documents` points to `/documents.xhtml`.
- `customization/branding/custom-footer.html`: generated footer output.
- `customization/curator-guide/uard-curator-workflow-uk.png`: original diagram.

Rebuild and check the footer after editing its source manifest:

```bash
python3 scripts/customization/build-footer.py
python3 scripts/customization/build-footer.py --check
```

Catalog fragments and CSS are ordinary source files; they require no additional
JavaScript, search service, database settings or independent language selector.
Other installations must provide the existing standalone guide/PDF aliases,
and deploy the PNG beside the curator guide, before activating the catalog.

## Confirmed UaRD2 deployment

Release/rollback directory: `/home/designer/uard-releases/documents-catalog.UtzeAv/`.
Installed four new application files (wrapper, both fragments and CSS), the PNG
under the existing `/curator-guide/` Apache alias, and one narrow change in
`/dv/design/custom-footer.html`. The server-specific footer was preserved byte
for byte except replacing its pending Documents span with the new anchor.
No complete local footer, stylesheet, translations or application build was
copied over server-specific customizations. No service restart was necessary.

Audit: 2133 files checked; exactly six planned files changed/added.
All existing permissions/ownership and unrelated file contents were retained.
Dataverse reports 6.12. The maintained archive is
`dataverse-documents-catalog-after.war`, SHA-256:
`657d0071db603da4df0b4bfdc6551acd3cd2515f66bfe16d16930f485f7b7c0a`.
The external footer and PNG remain companion files in the release; the PNG is
not inside this application archive.

Validation passed: all three XHTML files parse; both fragments have eight material
links; footer build/check is reproducible; public HTTPS returns 200 for the page,
CSS and all eight destinations. Anonymous browser checks covered the actual
homepage footer -> catalog navigation, Ukrainian -> English -> Ukrainian text,
draft status, and readable 1280px/390px layouts without horizontal overflow.
Local FRD was not run because this isolated worktree is not the shared container's
mounted checkout; runtime checks used the requested UaRD2 installation.

Rollback: restore the original external footer from `before-changes.tar`, then
remove only the five files added by this release, using the recorded plan/hashes.
The release helper guards each removal by its expected hash. No database or
Apache configuration restore is needed. Existing guide pages, PDFs, upper Help
menu and all unrelated resources remain unchanged.
