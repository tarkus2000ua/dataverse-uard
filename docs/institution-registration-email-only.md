# Temporary university registration by email

Branch: `codex/university-registration-email-only`. Keep it separate and unmerged.
This preserves the simplified version prepared for production UaRD on 2026-11-27.
The full database-backed implementation remains on `codex/university-registration`.

## Behavior

All institution/contact fields and authority/data-processing consent are required.
The logo is a public HTTP(S) URL. The page prepares a text summary and opens the
existing Dataverse Support dialog. The user reviews it and sends it using the
native button, sender validation and any configured challenge. Nothing is written
to the institution-application table. No new Java code or database migration is
included in this branch. Delivery depends on the target's existing support/system
mail address and SMTP configuration. A native success message does not establish
inbox receipt.

The native Dataverse locale selects English or Ukrainian. UI translations remain
separate Facelets files, avoiding ResourceBundle class-loader caching. The page
uses the existing native template/header/footer and shared branding CSS.

## Files and installation

Deploy these five files from `src/main/webapp`, preserving their paths:

```text
institution-registration-email.xhtml
layout.xhtml
labels.en.xhtml
labels.uk.xhtml
resources/js/uard/institution-registration-email.js
```

The four XHTML files belong in the application root, matching the final working
production layout. The supported homepage/footer branding links point to
`/institution-registration-email.xhtml`; the invitation remains after all three
carousels. Build and deploy the branding fragments with the existing builders.
Do not replace the native Dataverse header with static branding content.

No Payara restart is needed for a complete first installation of these new web
files. Existing Facelets may be cached: use a new entry filename when changing
already loaded templates on a server with refresh disabled, and version renamed
dependencies too when their contents change. After adding previously missing
files, allow the server's resource-cache TTL to expire before rechecking.

## Validation and deployment record

Seven client tests cover validation, native-dialog refresh, all fields/consent,
logged-in senders, double clicks, unavailable support and timeout recovery:

```bash
node --test scripts/customization/tests/institution-registration-email.test.cjs
python3 scripts/customization/build-homepage.py --check
python3 scripts/customization/build-footer.py --check
```

The same templates were checked on local Dataverse without restarting Payara.
On production UaRD, the final root-level layout returned HTTP 200 in both
languages. One fictional application was submitted on 2026-11-27 with reference
`UARD-EMAIL-TEST-20261127-01`; Dataverse displayed its native sent confirmation.
Inbox receipt was not independently checked. The original transport ZIP and
local HTTP/session artifacts stay outside Git.
