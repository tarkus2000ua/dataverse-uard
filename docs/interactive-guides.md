# Interactive curator and researcher guides

Target: Dataverse 6.12. Updated 2026-12-14.

The existing native **Help / Допомога** header dropdown
contains its written and video guide links followed by:

| Ukrainian label | English UI label | Destination |
| --- | --- | --- |
| Інструкція куратора | Curator instructions | `/curator-guide/` |
| Інструкція дослідника | Researcher instructions | `/researcher-guide/` |

The destinations are Ukrainian in either UI locale, declared with `hreflang="uk"`.
The links use the current context path, ordinary anchors, `target="_blank"`
and `rel="noopener"`. The existing written-guide expression and native
authentication, permissions, support and locale controls are unchanged.

## Source and hosting

- Header: `src/main/webapp/dataverse_header.xhtml`.
- UI labels: `org.header.guides.curator` and `org.header.guides.researcher`
  in the packaged English fallback and external English/Ukrainian bundles.
- Standalone HTML/PDF pages on UaRD2: `/var/www/uard2-curator-guide/` and
  `/var/www/uard2-researcher-guide/`, served by existing Apache aliases.

The menu change does not import or modify those standalone pages. Other
installations must provide equivalent routes before using the links.
Keep the target server's active `ua`/`uk` filenames; do not replace its bundles
with complete local copies.

## Verification and deployment

Deployed to [UaRD2](https://uard2.dntb.gov.ua/) on 2026-12-14 from the
working-tree source on `codex/interactive-guide-menu`, based on `1e107eccce`.
The source change is committed locally after deployment; the user's scope is
no push, no task-branch deletion, and no integration into the maintained baseline.

Release and rollback directory:
`/home/designer/uard-releases/interactive-guide-menu-20261214.1ACLqK/`.

Only four server files changed: the native header, its packaged English fallback,
and `/dv/langBundles/Bundle.properties` / `Bundle_uk.properties`. The header was
merged into the server-specific version; only the two new keys were added to
each remote bundle. Existing conditional written-guide rendering, all other
native JSF behavior, file ownership/modes and the working `uk` locale were retained.
The existing `payara_domain1.service` restarted successfully; the version API
reports Dataverse 6.12.

The audit checked 2,126 files across the application, language directory,
configured stylesheet and both standalone guide directories. Exactly the four
planned files changed. The two standalone guides and their PDF files were retained.
`before-changes.tar`, `before.json`, `plan.json`, `installed.json` and
`verified.json` contain the rollback inputs and preservation audit.

The maintained application artifact is `dataverse-interactive-guide-menu-after.war`.
SHA-256: `0336372c8a2c5efd50d503c5ccf32576abab1800ba09d1f05b4e4706e25e5eb6`.
Keep it with the merged external bundles in this release's `updates/` directory;
the guide HTML/PDF still require their separate Apache aliases.

Validation passed: XHTML parsing, exact preservation of the rest of the local
header, bundle consistency and whitespace checks; origin/public HTTPS rendering;
anonymous browser clicks through both Ukrainian menu items to the correct guides;
and native Ukrainian -> English -> Ukrainian switching with both labels in
each locale. The links retain `_blank`, `noopener` and Ukrainian destination tags.

Local FRD was not run: this isolated worktree is not mounted in the existing
shared development container. Running that deployment helper would target an
unrelated checkout. Runtime verification used the explicitly requested UaRD2
target; no development container or database was recreated.

Rollback: stop `payara_domain1.service`, restore the four original files from
`before-changes.tar` with their recorded ownership/modes, then start the same
service and recheck the version/menu. No database or Apache restore is needed.


## Help caption follow-up (2026-12-14)

The dropdown caption is now **Допомога** in Ukrainian and **Help** in English,
using the new `org.header.guides.help` key. The generic `header.guides.user`
entry is retained. All four destinations, the menu ID and dropdown behavior
are unchanged.

Applied to UaRD2 with a narrow merge of the header and one new key in each
of the packaged English and external English/Ukrainian bundles. The service
`payara_domain1.service` restarted successfully. Audit: 2126 files checked,
exactly four planned files changed with ownership/modes retained.

Release and rollback: `/home/designer/uard-releases/help-menu-20261214.iv0dWA/`.
Maintained WAR: `dataverse-help-menu-after.war`.
SHA-256: `64f2e3917448f49363c5c5b6255ed07fb2bae93735c373afda15a55eaf956ea0`.
Restore the four files from this release's `before-changes.tar` and restart
the same service to roll back. No database/Apache change is involved.

XHTML parsing, a one-expression-only header diff, public HTTPS and the native
Ukrainian -> English -> Ukrainian menu caption check passed. Local FRD was
not run for the same shared-container/worktree reason documented above.
This follow-up remains a local commit on the retained task branch, without push.


## Curator role discussion draft (historical; superseded 15 December 2026)

The original 30-page PDF dated 12 December 2026 is published without editing at
`/curator-guide/uard-curator-role-draft-20261212.pdf`. Its Ukrainian link title
is **Роль та обов’язки куратора**, with a separate visible status
**Проєкт для обговорення** in both requested locations:

- Help dropdown, immediately after the interactive curator guide;
- the interactive curator page, before its workflow diagram.

English UI uses Curator role and responsibilities / Draft for discussion;
the PDF remains Ukrainian with `hreflang="uk"`. This historical label was removed at the user’s request on 15 December 2026,
when the replacement 31-page document was supplied. Its editorial comments and
placeholders have deliberately not been changed or interpreted as site policy.

Versioned original: `customization/curator-guide/uard-curator-role-draft-20261212.pdf`.
SHA-256: `a41324d200fbb3d2c07f510a419c35d1eb45e007a0677d91546e81d1a340cfd9`.
To add the standalone link reproducibly without replacing the rest of that page:

```bash
python3 scripts/customization/add-curator-role-document.py /path/to/curator-guide/index.html
```

This patcher is idempotent; it inserts the discussion-draft link before `<main>`.
It does not modify the seven checks, steps, interactivity or A4 PDF. Deploy the
original document beside the standalone HTML using the filename above.

UaRD2 release/rollback: `/home/designer/uard-releases/curator-role-draft.dlhnOk/`.
The existing Payara service restarted and Dataverse reports 6.12. Audit:
2127 files checked, exactly six planned changes (header, three bundles,
standalone HTML and the added PDF). Existing file ownership/modes were retained.
The maintained WAR is `dataverse-curator-role-draft-after.war` with SHA-256
`1462fdd767182f13933a74e6e7e26d3ab5c28c9298c450ba61e543af606793ea`. The standalone updated HTML and PDF are companion files
in this release, served by the existing Apache alias; they are not inside the WAR.

Verified: XML/whitespace checks, patcher idempotence, original PDF byte identity,
public HTTPS links and PDF download, and visible draft labels in both locations.
Local FRD was not run for the shared-container/worktree reason recorded above.

Rollback: stop Payara, restore the five existing files from `before-changes.tar`,
remove only the PDF added by this release, then start the same service. The release
helper guards that removal by its expected hash. No database/Apache change is needed.
Source remains a local commit on the retained branch; no push is authorized.


## Final guide pages and additional reference PDFs (15 December 2026)

See [the current resource catalog and deployment record](reference-materials.md).
The new 31-page curator role document replaces the previous 30-page attachment;
visible links use `uard-curator-role.pdf`, and the legacy URL serves the new file.
Discussion/prototype/revision labels were removed from our HTML and regenerated
one-page A4s. Supplied source PDFs were not edited. The standalone HTML, A4s and
public copies are now versioned and served from the WAR on local development;
UaRD2's existing Apache aliases are kept synchronized. This supersedes the older
notes saying the guides require separately supplied aliases or retain draft status.
The Help dropdown now has three labeled groups and nine destinations, and the
footer catalog has twelve materials. Both local and UaRD2 deployments were checked.
Source changes are included in the subsequent user-requested local catalog commit
on the retained task branch, without push, merge or branch deletion.


## Shared homepage theme (15 December 2026)

The curator and researcher interactive pages now use the homepage/catalog palette
and Arial / Helvetica Neue typography. Light-blue preparation panels remain distinct
from the recurring work; selected numbered nodes retain their strong right border,
rounded corners and thick 7px arrows. Desktop explanations stay sticky. Container
corners remain square. Positive/risk result colors retain their semantic meaning.
The curator role attachment link has proper spacing between its title and PDF size.

The canonical screen-only theme is `customization/interactive-guides/theme.css`.
`build-reference-materials.py` embeds its maintained style block into both canonical
HTML pages before copying the 11 public assets into the WAR. `--check` verifies the
embedded theme and output equality, alongside stylesheet content-hash URLs.
The guide HTML remains self-contained when served through the existing Apache
aliases. Existing content, route markup and both scripts in each page were checked
byte-for-byte outside style blocks; the A4 files and print CSS are unchanged.

Local targeted FRD redeployment completed. UaRD2 release/rollback:
`/home/designer/uard-releases/guide-styles-20261215.UfTPDV/`.
The existing Payara service restarted for the native menu's compiled view cache.
Audit confirmed four local / six remote planned files, out of 2,079 / 2,146 checked;
all unrelated bytes and existing file ownership/modes were preserved. The remote
changes are the header, scoped menu CSS and two guide HTML pages in both the WAR
and existing Apache aliases. No database, authorization or Apache configuration changed.
Maintained WAR: `dataverse-guide-styles-after.war`, SHA-256
`327e0c5dbf221c1cc6673d69ed0e7f13d5202e6287d93998f27b4f15cb680bb4`.
Rollback: stop `payara_domain1.service`, run the release's
`sudo python3 deploy.py remote rollback`, then restart the same service. The helper
checks installed hashes and restores only planned files.

Browser checks confirmed the new fonts/colors, sticky detail panels, square
containers, retained arrow width, step selection and a live seven-check counter.
The theme does not change the existing responsive breakpoints or print styles.
Source content/script checks and the resource/footer build checks passed. The
follow-up is committed separately from the catalog on the retained task branch,
without push or merge.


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
