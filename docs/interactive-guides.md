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
