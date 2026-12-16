# Documents and reference materials

Public catalog: `/documents.xhtml`. Target: Dataverse 6.12.

The Documents / Документи footer entry opens a catalog grouped by researchers,
curators and shared reference materials. The native Dataverse locale selects the
English (`en`) or Ukrainian (`ua`/`uk` and fallback) content. Native authentication,
locale switching, support actions and the configured footer remain intact.

## Published resources (15 December 2026)

| Group | Material | Public destination | Size |
| --- | --- | --- | --- |
| Researchers | Interactive instructions | `/researcher-guide/` | HTML |
| Researchers | Printable checklist | `/researcher-guide/uard-researcher-a4.pdf` | 1 A4 page |
| Researchers | ORCID registration | `/resources/docs/uard/orcid-registration.pdf` | 5 pages |
| Researchers | Dataset creation/publication | `/resources/docs/uard/dataset-creation-publication.pdf` | 15 pages |
| Researchers | Additional metadata fields | `/resources/docs/uard/dataset-additional-metadata.pdf` | 6 pages |
| Curators | Interactive instructions | `/curator-guide/` | HTML |
| Curators | Printable checklist | `/curator-guide/uard-curator-a4.pdf` | 1 A4 page |
| Curators | Workflow diagram | `/curator-guide/uard-curator-workflow-uk.png` | PNG |
| Curators | Role and responsibilities | `/curator-guide/uard-curator-role.pdf` | 31 pages |
| Shared | Written reference | `/guide/` | HTML |
| Shared | Video instructions | `/video-guides.xhtml` | Native page |
| Shared | Data management / FAIR recommendations | `/resources/docs/uard/fair-data-management.pdf` | 101 pages |

The Help / Допомога dropdown contains nine links in three groups: interactive
instructions, PDF instructions, and reference materials. PDF titles wrap within
the viewport; mobile targets are at least 44px high. Printable checklists and the
static diagram remain available in the fuller catalog.

All supplied PDFs are published unchanged. The curator role document is the new
`Роль_куратора_даних_у_НРДД_12.12.2026.docx.pdf`, SHA-256
`fc1d8e6965860acf36122a08ee1d69d7c1c084e184324c35af75eb4b02be49bd`.
The previous `/curator-guide/uard-curator-role-draft-20261212.pdf` URL now serves
the same new bytes for compatibility, while visible links use the stable filename.
Original filenames, page counts and hashes are recorded in
`customization/reference-materials/pdf/manifest.json`.

Our interactive pages and regenerated A4 checklists have no prototype/revision or
discussion labels. Dataverse 6.12 references and dataset-version instructions are
retained. Source-document contents, including any document's own edition text,
have not been rewritten. Repository policy and technical actions remain separate
within the guides; removing an editorial label does not change Dataverse behavior.

## Maintenance

- Catalog wrapper: `src/main/webapp/documents.xhtml`.
- Catalog translations: `src/main/webapp/uard/content/documents.{uk,en}.xhtml`.
- Styles: `src/main/webapp/resources/css/uard/{documents,reference-menu}.css`.
- Native Help: `dataverse_header.xhtml`, scoped `org.header.guides.*` bundle keys.
- Canonical standalone guides/A4s: `customization/interactive-guides/`.
- Canonical role PDF and PNG: `customization/curator-guide/`.
- Four canonical PDFs and provenance manifest: `customization/reference-materials/pdf/`.
- Asset map: `customization/reference-materials/assets.json`.
- Footer source: `customization/footer/links.json`.

Generate and check the versioned public application resources before a build:

```bash
python3 scripts/customization/build-reference-materials.py
python3 scripts/customization/build-reference-materials.py --check
python3 scripts/customization/build-footer.py --check
```

The 11 generated assets under `src/main/webapp` ship in a regular WAR. Two narrow
PrettyFaces mappings provide `/curator-guide/` and `/researcher-guide/` directory
URLs, matching the existing `/guide/` approach. No database or Apache configuration
change is required for a fresh installation. UaRD2 already has Apache aliases for
the two interactive guides; deploy the same guide files into those alias directories
as well as the application to keep both serving paths equal.

## Local and UaRD2 deployment

Both installations were updated on 15 December 2026. Local development uses the
existing `dev_dataverse` container and exploded WAR. Only the planned resources,
header/menu keys and two URL mappings were merged into that WAR, followed by
`./scripts/dev/dev-deploy-frd.sh`. No Maven build or broad source synchronization
was run, to preserve unrelated unfinished Java/metadata work in the mounted checkout.

Local audit checked 2,079 files and found exactly 23 planned changes. Four are
mounted source files in the main checkout: both external bundles, the footer and
its link manifest. Their unrelated content and existing staged work are preserved.
The canonical implementation stays on `codex/interactive-guide-menu`; a future
full FRD build must include this branch's source/resources, rather than rebuilding
an unrelated checkout's older header.

UaRD2 release and rollback directory:
`/home/designer/uard-releases/reference-materials-20261215.EM6fH9/`.
Payara restarted successfully. Audit checked 2,146 files and confirmed exactly 26
planned changes with all unrelated bytes and existing ownership/modes retained.
The release contains originals, the exact plan, amendments, verification output and
a maintained WAR (`dataverse-reference-materials-after.war`, SHA-256
`aba9d896ca99bc735d876b6eefdd5835aacbe6bb025416d59a162b07efe1f629`). To roll back, stop `payara_domain1.service`, run the release's
`sudo python3 deploy.py remote rollback`, then start that service. The helper
checks installed hashes before restoring/removing only task files. No database,
permission setting or Apache configuration was changed.

Validation: all 12 catalog destinations return HTTP 200 on both app runtimes; the
five supplied PDF hashes match the originals, and the legacy role link has the new
hash. Both A4s render on one page and were visually inspected. Native browser
checks covered UK -> EN -> UK on both hosts, nine Help destinations, the updated
31-page role link, guide/checklist interactivity, responsive 390px navigation and
absence of horizontal overflow. The footer contains the actual Documents link.
The public UaRD2 catalog and guide routes were verified in the browser. Both
applications report Dataverse 6.12. No push, merge or branch deletion was performed.

Earlier catalog deployment for history:
`/home/designer/uard-releases/documents-catalog.UtzeAv/`; it is superseded by this
release. Working Gemini/Claude prompts and internal QA material are not published.


## Catalog with icons (15 December 2026)

The selected “Розділи з іконками” layout is deployed on local development and UaRD2.
Two rectangular role panels contain complete clickable document rows, with formats
and page counts inside each link. Shared resources use three complete linked tiles.
The 12 destinations and their Ukrainian/English locale selection are unchanged.
Decorative icons use the Bootstrap Glyphicons and Dataverse fontcustom fonts already
loaded by the native template. They require no third-party script, CDN or new font.
Each link keeps its visible name, `noopener`, new-tab target and screen-reader cue.

Colors match the live homepage: ink `#07376b`, action `#0067ad`, muted `#355775`,
light-blue accent `#eaf5fc`, borders `#d5e6f3`, and Arial / Helvetica Neue typography.
Container corners stay square. The stylesheet is scoped to `.uard-documents`.
The build/check helper maintains a content-hash query on the catalog stylesheet URL
so an updated stylesheet is not hidden behind the browser's previous cached copy.

Only four application files changed in this visual update: the wrapper, both content
fragments and scoped CSS. Local targeted FRD redeployment completed. UaRD2 Payara
restarted to invalidate its compiled Facelets cache. Audits confirmed exactly four
planned changes out of 2,079 local / 2,146 remote files; all other bytes and existing
ownership/modes were preserved. No database, authentication, permissions, native
header/footer or global branding settings changed in this follow-up.

UaRD2 release/rollback directory:
`/home/designer/uard-releases/catalog-icons-20261215.fTLYMR/`.
Maintained archive: `dataverse-catalog-icons-after.war`, SHA-256
`df2f93a8d22fa5d737c95a5529b5343b81d2b1d998957dfddc708182a80b49ce`.
To roll back, stop `payara_domain1.service`, run the release's
`sudo python3 deploy-catalog.py remote rollback`, then restart that service.
The helper checks current hashes and restores only the four original files.

Checks passed: XHTML parsing, unique destination sets, 26 decorative icons per
locale, generated-asset/footer checks, original supplied PDF hashes and HTTP 200
for all 12 material destinations. Browser checks on both hosts confirmed native
icons/font loading, homepage colors, UK -> EN -> UK switching and readable 1280px /
320px layouts without horizontal overflow. Source and the earlier reference-PDF
addition are committed locally on the retained `codex/interactive-guide-menu`
branch at the user's request; no push, merge or branch deletion is authorized.


## Compact Help menu and matching instructions (15 December 2026)

The nine Help links now have leading native icons; the five PDF destinations also
have compact PDF badges. Two dividers preserve the three groups. Visible group
headings were removed to reduce the dropdown's height. Native Bootstrap opening,
keyboard behavior, locale selection, all destinations and the server's configured
written-guide expression are retained. No new external dependency was added.
The menu uses the same scoped palette as the catalog, with 44px minimum targets,
wrapping titles and visible focus. The native header now loads the scoped menu CSS
through a content-hash URL, maintained by the reference-materials build/check helper.
The shared guide theme and six-file UaRD2 deployment/rollback record are documented
in `docs/interactive-guides.md`. Browser checks covered nine rendered icons, five
PDF badges, two dividers, no visible group headings, UK/EN labels and no page overflow
in compact navigation. Interactive guide content, code and printable PDFs are preserved.


## Production transfer package (15 December 2026)

The production transport is built from committed content at `c5793285bf`, without
using a whole UaRD2 WAR. It contains 16 public application resources and a Python
3.9+ administrator tool. The tool prepares a private reviewable plan/diff, patches
the native header, two PrettyFaces routes, scoped EN/UK/UA labels and the existing
Documents footer marker, and optionally mirrors the two guide aliases. Existing
production-only links, permissions, application code and labels are preserved.
The original five PDFs retain their supplied hashes.

Production was inspected read-only: it already has `uard-guides-menu` with written
and video guides, a working `/guide/`, four video players, a pending Documents footer,
and `/institution-registration-email.xhtml`. The transport retains those existing
guide/video assets and the production registration route; the operator supplies
actual Payara, bundle, footer and optional alias paths in `config.prod.json`.
The admin instructions explain service/cache reload, verification, persistence in
the production WAR source and guarded rollback. No production deployment was run.

Build from the repository (no third-party Python dependency):

```bash
python3 scripts/deploy/build-instructions-package.py --ref c5793285bf \
  --output-dir /private/output/directory
python3 scripts/deploy/test-instructions-package.py \
  --package /private/output/directory/uard-instructions-production-2026-12-15 \
  --report /private/output/test-results.json
```

Maintained sources: `scripts/deploy/instructions-package/` plus the builder and
integration driver. A ZIP, archive SHA-256, internal `SHA256SUMS`, `FILES.tsv`, PDF
provenance, administrator README and test report are generated together. Tests use
an isolated Linux filesystem and the production-like email-only header/footer at
`e04336f7ff`; they cover read-only preparation, merge preservation, owners/modes,
aliases, WAR creation, full rollback, stale preimages and injected write failure.
They do not alter the running local, UaRD2 or production applications.


## Manual production transfer variant

The administrator requested manual file copying/editing without Python on the
server. A separate ZIP now contains the same 16 verified application resources in
`01-copy-to-application/`, seven copy/paste merge fragments in `02-edit-existing/`,
and a Ukrainian manual-install README, file list, PDF provenance and checksums.
It contains no Python, shell or other installation executables. Existing production
header/footer/bundles/configuration remain the base for the documented local edits.
The manual menu fragment retains the configured written-guide expression and was
assembled into the production-like header for XML/action-binding checks. Fragment
translations contain the ten actually used Help labels. The installer version of
the earlier archive remains separate; do not mix its instructions with this variant.
Maintained builder: `scripts/deploy/build-instructions-manual-package.py`;
manual README: `scripts/deploy/instructions-package/README-MANUAL.md`.


## Curator role document update (16 December 2026)

The visible title is now **Роль куратора даних / Data curator role** in Help,
the catalog and the standalone curator guide. The newly supplied PDF contains
35 pages, SHA-256 `ba785ec90401bc7725f116079f7eab9fab7c29d5096df9da2400f38bff205648`.
Both canonical and legacy URLs serve the unchanged supplied bytes. Original input
name, page count and hash are recorded in the PDF provenance manifest. Local
targeted FRD and UaRD2 deployment completed; native bundles/cache were reloaded.
UaRD2 backup and audit: `/home/designer/uard-releases/curator-role-20261216.INjixo/`.
Exactly 8 local / 11 remote task files changed; original ownership/modes and other
application files were preserved. HTTP checks confirmed new labels, 35-page metadata
and both PDF hashes. Refreshed manual/automated production archives dated 16 December
contain the same update, with a manifest content_update overlay on base c5793285bf.
Production installation remains an administrator action. No new commit/push requested.


## Abridged methodological recommendations (2026-12-16)

Added **Методичні рекомендації: скорочена версія** / **Methodological
recommendations: abridged version** to native Help and the shared reference cards
in both catalog locales. The separate full FAIR recommendations remain unchanged.
The new original PDF has 39 pages, SHA-256
`1fcb4ff74e30952c17ec740798df18d59defed4b0e1cd21bbc582dd9b650eacc`.
Original input: `Методичні рекомендації НРДД_ скорочена версія 1.0.pdf`.
Public URL: `/resources/docs/uard/methodological-recommendations-short.pdf`.
The supplied PDF is copied without content edits; its filename/version is retained
in provenance, while the link label omits a version number. Four shared cards use
a two-column grid on desktop and one column on mobile. The catalog now has 13
material destinations; Help has ten links, six PDF badges and the same two dividers.

Canonical implementation remains on `codex/interactive-guide-menu`; local preview
uses a narrow exploded-WAR update plus mounted bundle additions, followed by
`./scripts/dev/dev-deploy-frd.sh`. Backups are retained in the chat artifact folder
`short-recommendations-20261216/backups`. No full build/source synchronization,
commit, push or UaRD2/production deployment is authorized for this follow-up.
Existing production transfer ZIPs predate this addition and must be rebuilt before
using them to deliver this document. The earlier local-only feedback link remains.


## Help/resources publication on UaRD2 (16 December 2026)

The user confirmed UaRD2 as the target and authorized deployment plus separate
commits and push, superseding the earlier local-only restriction. Main production
`uard.dntb.gov.ua` was not modified. The retained implementation branch is
`codex/interactive-guide-menu`; integrate it into `custom/6.12` without deleting it.

Thematic commits: `37d8d74b6d` (35-page curator role document/title), `47b6538af2`
(feedback form below footer support), `0ad60862fc` (39-page abridged recommendations
and 2x2 reference cards), `ae8b0ad044` (manual/automated administrator transports),
`b3706c523c` (hidden global Add Data shortcut), `2a43cdd08d` (removed AI narration
intro note). Existing baseline video work was merged without rewriting history.
The new menu label is also maintained by `reference_materials.py`; transport
inventory checks now support both the original and expanded document sets.

Deployment/rollback directory: `/home/designer/uard-releases/help-resources-20261216.y9fbFl`.
The reviewed plan changes 12 application/bundle/footer files. An audit compared
2,146 files across the app, language directory, guide aliases and footer: all
unrelated bytes and original ownership/modes were retained. The curator role PDF
already matched the new 35-page original on UaRD2, so was verified rather than
rewritten. All four videos and their existing narration/locale selection remain.
Payara restarted successfully and reports Dataverse 6.12. A CRLF in the activation
helper caused its final service-status command to fail; the service was immediately
confirmed active and the retained helper was normalized to LF before delivery.
Maintained server-based WAR: `dataverse-help-resources-after.war`, SHA-256
`e4adb5e9a0b358eba774344fa250189b9acd13fdce963e11c29b9f1738f30a70`.

Checks: origin HTTP 200 for all 13 catalog destinations; ten Help links; original
SHA-256 for the new 39-page PDF and both curator-role URLs; feedback link present;
global Add Data shortcut hidden; narration sentence absent; all four original MP4
URLs respond with HTTP 206/video/mp4 to byte-range requests. Native browser checks
on public HTTPS covered the catalog, compact Help menu, UK -> EN -> UK, footer and
video introduction. A direct Python request from the workstation received a 403;
public browser verification succeeded and origin checks ran on the server. No
Cloudflare setting or browser security protection was changed.

Both the historical 16-resource and current 17-resource administrator transports
pass their isolated install/preservation/rollback/failure-recovery checks; the new
manual archive has 17 copyable files, seven fragments and no installation scripts.
These transports carry the instructions/catalog scope; this later global-menu,
video-intro and feedback follow-up is recorded by this targeted UaRD2 release.
No production installation is implied by preparing those archives.

Rollback: stop `payara_domain1.service`, run `sudo python3 /home/designer/uard-releases/help-resources-20261216.y9fbFl/deploy.py rollback`,
then start the same service. The helper restores only planned originals/removes
its one added PDF after checking installed hashes. Keep the release originals,
plan, audit, origin verification JSON and maintained WAR together.
