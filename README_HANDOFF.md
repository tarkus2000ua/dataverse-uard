# UaRD - continuation handoff

Updated 2026-11-26. Target: Dataverse 6.12. This file describes the current
implementation and supersedes earlier dated checkpoints. It does not select a
new task or authorize a remote application deployment.

## Help/resources publication checkpoint (16 December 2026)

This checkpoint supersedes the older guide-task no-push/local-only notes below.
The user clarified **UaRD2**, authorized publication and separate commits, and
explicitly requested push. The thematic implementation is on retained
`codex/interactive-guide-menu`; integrate/push `custom/6.12` and keep this branch.
UaRD2 now serves the short methodological recommendations, updated curator-role
PDF/title, bilingual footer feedback, hidden global Add Data shortcut and cleaned
video introductions. Preserve the main checkout's unrelated branch/index/work.
Deployment/rollback: `/home/designer/uard-releases/help-resources-20261216.y9fbFl`; full verification and WAR hash are in
`docs/reference-materials.md`. Main production was not modified.

## Licensing task checkpoint (2026-11-26)

The licensing implementation belongs to the maintained `custom/6.12` baseline.
It was prepared independently in the existing `tmp/geospatial-uk-translations`
WSL worktree. Local Dataverse now defaults new datasets to CC BY 4.0 through
its native license API; the selected data license remains editable.
The terms fragment separately states a fixed CC0 1.0
metadata policy in en/ua/uk, with no metadata-license input or API field.
See [licensing](docs/licensing.md) for installation, tests, template precedence
and the temporary local preview overlay. Preserve all unrelated primary-checkout
work; its source files were not changed. The task excludes the private/generated
`work/` release material. After publication, retire the temporary
`codex/dataset-metadata-licenses` branch and keep this worktree on `custom/6.12`.
At the user's subsequent request, the four UI files and CC BY 4.0 default were
installed on uard2 on 2026-11-26 at 14:38 Europe/Kyiv. Public HTTPS and native
UK -> EN -> UK checks passed; see the deployment/rollback record in licensing.md.

## Repository and required reading

Repository: /home/andrey/projects/dataverse in WSL Ubuntu.
Windows: \\wsl.localhost\Ubuntu\home\andrey\projects\dataverse.
Keep the repository in the WSL Linux filesystem and use WSL Git/build tools.
Do not copy/sync the checkout into a Windows repository.

Read AGENTS.md, CODEX_CONTEXT.md, DEV_SETUP.md, CUSTOMIZATION_STRATEGY.md,
GIT_STRATEGY.md, I18N_AND_CONTENT.md, and these feature references:
- docs/upstream-modifications.md
- docs/resource-assets.md
- docs/homepage-navigation.md
- docs/homepage-collections.md
- docs/homepage-clusters.md
- docs/homepage-knowledge-areas.md
- docs/new-pc-setup.md
- docs/frd-troubleshooting.md
- docs/custom-footer.md
- docs/custom-about.md
- docs/custom-system.md
- docs/ecosystem-pages.md
- docs/operator-pages.md
- docs/policies-page.md
- docs/publication-email-language.md
- docs/orcid-login.md
- docs/ukrainian-collection-terminology.md
- docs/local-user-guide.md
- docs/remote-deployment.md (newest incremental sections supersede baseline notes)

Product/design context: docs/uard-requirements.md and docs/customization-plan.md.
Treat older implementation notes as history; inspect the actual source/runtime.

## Git state and preservation

Maintained branch: custom/6.12. Start independent tasks on codex/<task> from
this updated baseline; see GIT_STRATEGY.md. The former feature chain, including
contact styling (0ee582bbbc) and Turnstile (e5e1424bbf), has been consolidated
without rewriting commits. Completed codex/ feature branches are retired.

The original upstream release remains available as tag v6.12. The develop branch
continues to track upstream/develop; it is not the UaRD feature baseline.
Origin: git@github.com:tarkus2000ua/dataverse-uard.git.
Upstream: https://github.com/IQSS/dataverse.git.

This branch includes the preceding feature commits:
- e39d0c13b1 - Keep Dataverse product name in navbar logo.
- 2e7f9d430a - Add local Ukrainian guide with direct chapter URLs.
- 891a82c41b - Use collection terminology in Ukrainian UI.
- db72d6afe8 - Customize ORCID login page for UaRD.

The 2026-11-01 publication also includes the restored login-to-guide link,
the installed Ukrainian translation baseline, migrated-environment FRD helpers,
and updated project documentation. Inspect git log/status and origin tracking
for exact final revisions and publication status. The user explicitly requested
committing the necessary project changes and pushing this feature branch;
that request does not authorize remote deployment or future unrelated pushes.

Preserve work intentionally excluded from publication:
- Staged customization/branding/custom-header.html: unused local placeholder.
  The local :HeaderCustomizationFile setting is absent; do not activate it.
- Untracked customization/homepage/assets/: original design materials.
- Untracked dataverse.zip: local source/archive input, not a deployment artifact.
- Any additional staged, unstaged or untracked user work found by git status.

Use explicit path selection or a separate Git index so unrelated staged work
never enters a commit accidentally. Do not reset or discard it.

## Verified local environment

Windows 11, WSL2 Ubuntu, Docker Desktop, Java 21 and Maven.
Local application: http://localhost:8080; version API reports 6.12.
Existing running containers: dev_dataverse (gdcc/dataverse:unstable),
dev_postgres (postgres:17), dev_solr (solr:9.8.0).
The exploded application is target/dataverse, mounted at
/opt/payara/deployments/dataverse. Branding and language mounts are
/var/www/dataverse/branding and /var/www/dataverse/lang.

The compose override supplies dataverse.lang.directory through JAVA_TOOL_OPTIONS.
Keep it when merging other JVM options. Existing data and Payara configuration
come from the migrated environment; Git does not contain the database, uploaded
logos or dataset files. Compose still reports the pre-existing unset STORAGE_DIR
and obsolete version warnings; they were not changed in this publication.

Do not reset, rebuild or recreate Docker volumes/databases without explicit
approval. Do not run startup/seed commands to test documentation. See
frd-troubleshooting.md before addressing stale bind mounts.

## Current UI and localization

- Custom bilingual homepage and footer use generated branding fragments and the
  real native Dataverse shell. The hero's attribution is now a repository button.
- Native navbar authentication, notifications, permissions, search, Add Data,
  support and locale switching remain JSF-backed.
- The default orange-icon logo displays the product name Dataverse in every
  locale. Only its wordmark uses a literal product name; collection labels still
  use the localized bundle.dataverse value, Колекція in Ukrainian.
- Reviewed Ukrainian container terminology uses колекція, підколекція and
  батьківська колекція. The 275-entry manifest and nontechnical report are in
  customization/translations and docs/reports. Action labels remain infinitives:
  Додати, Видалити, Редагувати, Опублікувати, Пов’язати.
- My Data collection tooltips use the native translated label. Keep its XHTML,
  JavaScript and Nunjucks presentation changes together.
- The active Ukrainian baseline was supplied from the remote installation and
  installed locally on 2026-10-22. Its current 3027 entries include later reviewed
  changes; this is not a claim that the entire bundle was reviewed for 6.12.
- Native locale remains authoritative: local English en and Ukrainian legacy ua.
  Keep the server's working ua/uk code and bundle filename during deployment.
- ORCID login retains the concise UaRD explanation, native support command and
  sign-in button. org.login.orcid.blurb now includes a new-tab /guide/ learn-more
  link in English and Ukrainian, with rel=noopener and the existing {3} support
  parameter. Other OAuth, builtin and Shibboleth behavior is retained.
- Publication email locale propagation is documented separately; do not change
  SMTP, authentication or workflow settings for UI translation work.

## Informational pages

All wrappers below use dataverse_template.xhtml and editorial fragments under
src/main/webapp/uard/content. Longer editorial content stays separate from UI keys.

| Public route | Link location | Content |
| --- | --- | --- |
| /about.xhtml | Footer | about.uk.xhtml and about.en.xhtml |
| /system.xhtml | Native top-menu About | system.uk.xhtml |
| /eosc.xhtml | Footer | eosc.uk.xhtml |
| /openaire.xhtml | Footer | openaire.uk.xhtml |
| /re3data.xhtml | Footer | re3data.uk.xhtml |
| /fair.xhtml | Footer | fair.uk.xhtml |
| /contacts.xhtml | Footer | contacts.uk.xhtml |
| /about-dntb.xhtml | Footer | about-dntb.uk.xhtml |
| /policies.xhtml | Footer | policies.uk.xhtml |

About selects English for native locale en and Ukrainian for ua/uk/fallback,
including metadata. The other supplied articles remain Ukrainian in either UI
locale, with lang/hreflang=uk. Policies keeps supplied pending-approval wording,
9 main items and 14 nested items; groups 7-9 use regular weight.

The native Featured Dataverses API supplies institution cards and their original
logos, with native image fallbacks. Theme IDs are not collection IDs; use the
native logoOwnerId and theme.logo resolution, preserving aspect ratio and
fallbacks. Do not hardcode stored IDs or logo filenames.
Knowledge areas A-K and fifteen clusters use
canonical English facet values under the remote /dataverse/uard alias; local
metadata/root differences remain a separate QA consideration.

## Ukrainian User Guide

Editable template/fragments/images: customization/guide/.
Builder: scripts/customization/build-guide.py.
Public generated output: src/main/webapp/guide/.

Deploy generated output, never the editable customization/guide/index.html:
the source template contains {{guideContent}} and {{guideTitle}} placeholders.
Each generated chapter is a complete static page with sidebar/title/footer.

Routes: /guide/ and /guide/{account,find-use-data,dataverse-management,
dataset-management,tabular-data-ingest,appendix}.html. index.html and welcome.html
also work as complete introductions. Existing heading IDs provide shareable
section anchors. Normal links support reload, Back/Forward, new tabs and no-JS use.

One PrettyFaces mapping forwards /guide/ to /guide/index.html. Keep all existing
mappings. Four supplied translated JPGs are copied into guide/pics/ unchanged;
other supplied illustrations retain their external documentation URLs.
Styling reuses native Bootstrap. The supplied text explicitly cites Dataverse
6.6; this work did not review/rewrite its instructions for every 6.12 feature.

Mixed native .xhtml routes, static .html chapters and the /guide/ entry are
intentional. Clean /about/ and /system/ aliases remain unimplemented.

## Local workflow and settings

For the existing running environment use ./scripts/dev/dev-frd.sh. It compiles,
syncs the exploded application and calls dev-deploy-frd.sh; it does not recreate
containers. The deployment helper verifies both sides of the bind mount, propagates
errors and cleans its temporary development password file.

dev-start-frd.sh is the full build/start workflow. It refreshes only the application
container after rebuilding the exploded directory and bounds readiness polling.
Do not run it as a routine check against the working migrated instance.

Mounted branding HTML/CSS updates on refresh. Changed resources/XHTML use FRD.
Build and validate generated content before deploying it:

```bash
python3 scripts/customization/build-guide.py
python3 scripts/customization/build-guide.py --check
python3 scripts/customization/build-homepage.py --check
python3 scripts/customization/build-footer.py --check
./scripts/dev/dev-frd.sh
```

For changed homepage/footer JS, follow the resource-first workflow in
resource-assets.md before publishing fragments that reference new asset versions.

Current local hooks:
- :HomePageCustomizationFile=/var/www/dataverse/branding/custom-homepage.html
- :FooterCustomizationFile=/var/www/dataverse/branding/custom-footer.html
- :StyleCustomizationFile=/var/www/dataverse/branding/custom-stylesheet.css
- :NavbarAboutUrl=http://localhost:8080/system.xhtml
- :NavbarGuidesUrl=http://localhost:8080/guide/

Keep the trailing slash in NavbarGuidesUrl for first-visit JSF session-ID URLs.
HeaderCustomizationFile and LogoCustomizationFile are absent locally.
Settings are stored in the database and do not travel with Git.

## Remote deployment and current limits

Production: https://uard.dntb.gov.ua/.
Current test deployment target: https://uard2.dntb.gov.ua/.
The API visibility release was deployed to uard2 on 2026-11-10.
See [the uard2 release record](docs/api-launch-visibility.md#запис-розгортання-на-uard2).
Production deployments are tracked separately.
Actual active Payara path, admin port, configured language filename and final
remote file state still require confirmation. A user screenshot showed the guide
source placeholder on uard2; correct generated files were supplied, but successful
replacement has not been independently verified.

On the target server, `asadmin list-applications --long` and
`asadmin get 'applications.application.*.location'` identify the deployment.
Use the enabled application, not a source checkout or an old deployment copy.

Incremental file map:
- Guide: generated guide/ directory plus the /guide/ PrettyFaces mapping;
  set :NavbarGuidesUrl=https://uard2.dntb.gov.ua/guide/ for the test server.
- Logo: one-line wordmark change in active dataverse_header.xhtml.
- Login guide link: merge org.login.orcid.blurb into active English and Ukrainian
  external bundles; reload through the normal Payara process to clear caches.
- Collection terminology: reviewed bundle entries and the three My Data files;
  see the manifest/merge helper and nontechnical table.

Full bundle replacement is allowed when the user chooses it, after backing up
and preserving remote-only translations. Use current customization/lang files;
rename the Ukrainian upload only to match the server's existing ua/uk filename.
Older ORCID ZIPs predate the restored documentation link. No login XHTML change
is needed for this last bundle-only update. Keep application patches/resources
in the maintained remote artifact so later deployments retain them.

Do not upload dev startup scripts, local credentials, design archives or a stale
local target WAR. No database import, schema/metadata update, Solr reset or volume
recreation is part of these presentation updates. See remote-deployment.md.

## Support dialog checkpoint (2026-11-02)

The native support/contact dialog now has scoped UaRD styling in the external
stylesheet: pale-blue title bar, navy text, blue primary action, visible focus,
mobile labels and scrollable content. That styling checkpoint left the native
view unchanged; the subsequent Turnstile integration adds native view hooks.
The Ukrainian contact.header apostrophe is corrected. BrandingUtil supports
optional org.support.team.root and org.contact.header.root entries so generated
names read Підтримка UaRD and Зв’язатися з підтримкою UaRD, using the actual root
collection name. Explicit support-email personal names and other locales retain
their existing behavior. No mail/authentication/database setting was changed.

BrandingUtilTest passed (22 tests), local FRD succeeded, and native UA -> EN -> UA
checks confirmed the names. Desktop/375px/320px dialog layouts, focus and cancel
were checked without sending mail. See docs/support-form.md and the latest
upstream-modifications.md section for deployment scope.

Cloudflare Turnstile is integrated locally with official dummy keys; see
docs/turnstile-local.md for the implementation/configuration and verification.
The existing Payara domain selects turnstile with hostname=localhost and explicit
test-mode=true; other installations default to math. The contact-only properties
were set through asadmin, not Compose, and may need restoring after container
recreation. No containers were restarted/recreated. Real keys and remote
deployment remain separate work for uard2; no remote change has been made.
The widget's red test-only banner is expected with dummy keys. No support mail
was sent, and successful delivery tests use a mocked mail service.

## Verification and open work

Completed local checks include FRD deployment, native UA -> EN -> UA logo checks,
complete guide pages and direct section URLs, navigation/refresh/Back/Forward,
no-JavaScript and 375px layouts, translated image bytes, XHTML parsing and builders.
The restored login text passes Java 21 MessageFormat/link checks with the native
support placeholder. Mounted bundles match updated sources; builtin login and
/guide/ return HTTP 200. Isolated FRD and translation-merge regression tests pass.

Local ORCID is unconfigured; its final rendered layout and OAuth callback still
need checking on an existing ORCID-enabled server. Full authenticated QA and
all native Ukrainian translations are not claimed complete.

Other open work: English editorial copy for Ukrainian-only articles and guide;
real documents/institutions/statistics footer destinations; remote taxonomy QA;
approved bilingual stored institution names. No next feature is selected.

For the next user request, inspect actual Git/runtime state, preserve unrelated
work, and implement only the requested scope. Do not infer remote deployment
success or permission to change data from a source-code push.

## Video guides and User Guide submenu (2026-11-19)

The bilingual `/video-guides.xhtml` page contains three supplied silent screencasts
with native HTML video controls. The header User Guide entry is now a Bootstrap
dropdown for the written guide and video guides, using native bundle labels.
Player backgrounds are transparent and corners are square.

The feature was deployed to uard2 on November 19 at 13:34 Europe/Kyiv, preserving
the server's `uk` locale, existing guide bindings, translations and stylesheet.
The exact release, WAR checksum, backups, checks and rollback are recorded in
[video guides](docs/video-guides.md) and [remote deployment](docs/remote-deployment.md#confirmed-uard2-video-guides-deployment-2026-11-19).


## Interactive guide menu links (2026-12-14)

The native User Guide dropdown also links to the Ukrainian interactive curator
and researcher guides at `/curator-guide/` and `/researcher-guide/`.
These routes are served separately by Apache on UaRD2. Preserve the two new
`org.header.guides.*` labels in the packaged and external bundles.
See [implementation, verification and deployment](docs/interactive-guides.md).
The user requested a local task commit only: do not push or delete the task branch.

The UaRD2 deployment and browser UK -> EN -> UK checks passed. The remote audit
confirmed exactly four changed files out of 2,126 checked; rollback files and the
updated maintained WAR are recorded in `docs/interactive-guides.md`.

The guides dropdown caption is now Help / Допомога via `org.header.guides.help`.
The rename was deployed to UaRD2 and recorded as a separate local task commit;
the four guide links and the retained branch remain unchanged. See the follow-up
deployment/rollback entry in `docs/interactive-guides.md`.

The curator role PDF is now linked from Help and before the standalone curator
workflow, with the replacement 31-page PDF and no discussion badge. The unchanged attachment and
idempotent HTML patcher are versioned; see `docs/interactive-guides.md` for
deployment/rollback and byte-identity verification. See the 15 December update.


## Documents catalog in the footer

The native bilingual `/documents.xhtml` page now groups twelve public reference
materials by researcher/curator/shared use. The Documents footer entry is now a
link. The curator role PDF uses the replacement document without a draft badge; the static PNG
diagram is now hosted beside the existing curator guide. UaRD2 deployment,
preservation audit and UK/EN/mobile/footer-navigation checks passed; see
`docs/reference-materials.md`. Work continues on the retained local
`codex/interactive-guide-menu` branch without push.


## Reference PDFs on local and UaRD2 (15 December 2026)

Three PDF instructions and the FAIR methodological recommendations are available
from grouped Help and `/documents.xhtml` on both hosts. The curator role attachment
is the supplied new 31-page file, with a stable URL and backward-compatible old URL.
Our interactive HTML and A4s no longer show prototype/revision/discussion labels.
Canonical sources and generated WAR resources are on `codex/interactive-guide-menu`.
Local targeted FRD deployment and UaRD2 restart, file-preservation audits, original
PDF hashes and bilingual/mobile browser checks passed. See `docs/reference-materials.md`.
The main shared checkout remains on its unrelated branch, with its existing work
preserved; only four mounted bundle/footer source files were narrowly updated for
local parity. Include this feature's sources before a later full FRD rebuild.
The user subsequently requested a local commit only; do not push, merge or remove the retained branch.


## Icon-based document catalog (15 December 2026)

The approved two-role layout now uses native icons, complete linked rows and shared
reference tiles. Its palette/type match the live homepage. Both local development
and UaRD2 were deployed and checked, including UK/EN, 320px overflow and unchanged
PDF/destination checks. Runtime changes are limited to four catalog files, recorded
in `docs/reference-materials.md`. The source stylesheet cache key is maintained by
`build-reference-materials.py`. The reference-PDF addition and this redesign are
committed locally on `codex/interactive-guide-menu`; keep it, without merge or push.


## Help menu and guide styling (15 December 2026)

Help now uses nine native icons, five PDF badges and two dividers, without visible
section headings. The curator/researcher pages share the homepage palette and font;
their route behavior, sticky desktop panel, numbered nodes, arrows, checks and A4s
are retained. Shared theme source/build checks and local/UaRD2 deployment audits
are in `docs/interactive-guides.md`. This follow-up is a separate local commit from
catalog commit `e1c3ebd793`, on `codex/interactive-guide-menu`; retain the branch and
do not push or merge. The main shared checkout and its unrelated index/working files
were verified unchanged from this task's start.


## Production instructions transport prepared (15 December 2026)

A self-contained production package is prepared from reference content `c5793285bf`.
It has 16 public files, administrator instructions, original PDF provenance,
checksums and a plan/apply/verify/rollback helper preserving the production menu,
footer, translations and email-only institution route. Existing production written
and four-video guides were verified read-only and are retained. Installer tests
passed on isolated production-like fixtures, including failure recovery and file
metadata preservation. See `docs/reference-materials.md` and
`scripts/deploy/instructions-package/README.md`. Production installation is for the
administrator; no production files or settings were changed. Package preparation
sources remain reviewable on the retained feature branch; no new commit/push requested.


## Manual instructions transport

A separate manual archive is prepared at the user's request: 16 files to copy,
seven exact fragments for the existing header/routes/bundles/footer, a Ukrainian
README, provenance and SHA-256. There are no installer scripts inside it. Use the
manual README for this variant; the earlier automated package is unchanged.
Production-like XML, native action bindings, written-guide expression, translation
keys and payload equality were checked. No running installation was modified.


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
