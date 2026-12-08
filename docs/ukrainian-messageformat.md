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
