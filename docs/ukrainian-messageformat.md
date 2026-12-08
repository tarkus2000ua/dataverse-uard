# Ukrainian MessageFormat apostrophes and greetings

Updated 2026-12-08. Target: Dataverse 6.12, uard2.

The Ukrainian UI bundle now doubles ASCII apostrophes in 50 parameterized
messages. Java `MessageFormat` treats a single apostrophe as a quoting delimiter;
an apostrophe in a word or an HTML attribute could therefore prevent later `{n}`
arguments from being substituted. Doubled apostrophes render as one apostrophe
while preserving substitution. Existing doubled apostrophes are retained.
Plain labels without parameters and typographic apostrophes are unchanged.

All six Ukrainian greetings previously containing `Привіт` now use `Вітаємо`.
The changes overlap in two messages, for 54 updated entries altogether.
No parameter positions, translations, links or punctuation are otherwise changed.

Source: `customization/lang/Bundle_ua.properties`. The reviewed before/after
manifest is `customization/translations/uk-messageformat.json`. Use the existing
`scripts/customization/apply-bundle-update.py` to merge only these entries into
the active uard2 `/dv/langBundles/Bundle_uk.properties`, preserving other server
translations and the existing `uk` locale. Never replace that file with the
entire local bundle; unrelated local and server translations differ.

Validation:

```bash
java scripts/customization/tests/UkrainianMessageFormatCheck.java
python3 -m unittest discover -s scripts/customization/tests -p 'test_apply_bundle_update.py'
git diff --check
```

The standalone Java check formats the actual Ukrainian templates with distinct
argument markers and checks exact output, including apostrophes and HTML links.
It also rejects remaining unescaped apostrophes in parameterized messages and
checks all six greetings. No email is sent.

External language-bundle changes require no Maven build or application WAR
replacement. Restart the existing `payara_domain1.service` after the atomic
bundle installation to clear its resource-bundle cache. Retain the original
bundle with its owner/mode and an audit of the language directory for rollback.
Restore that one file and restart the same service if rollback is required.

## Confirmed deployment to uard2

Deployed 2026-12-08 and verified at 15:23 Europe/Kyiv. Source commit:
`851a1af325b77f0a0dcb3bfbde936e37be00e7d1`.

Release and rollback files are retained at:
`/home/designer/uard-releases/uk-messageformat-20261208T132119Z/`.
The directory contains `before-langBundles.tar`, the original
`Bundle_uk.before.properties`, the reviewed manifest and updated bundle,
the Java check, installation/verification scripts, and `before.json`,
`installed.json` and `verified.json` audit records.

Only `/dv/langBundles/Bundle_uk.properties` was atomically replaced, using
administrative access to its protected directory and retaining its original
owner/group/mode (`designer:designer`, `0644`). All 54 reviewed entries were
merged without conflicts. The installed SHA-256 is
`852adb6fcdf22c9673182707720611b5bbc00dee8fd611e9cbbbc07944aa3469`.
All other 64 language files match their pre-installation content and metadata.

After restarting `payara_domain1.service`, the Java check passed against the
installed file: 52 apostrophe templates, six greetings, 3,044 keys. The five
local bundle-update tests passed. Both loopback and public version APIs return
Dataverse 6.12; the homepage, login and `/search/advanced.xhtml` return HTTP 200
locally and through public HTTPS. No real SMTP message was sent.

No WAR, Java/XHTML code, database or locale settings were deployed by this change.
