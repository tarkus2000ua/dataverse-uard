# Responsive CSL citation dialog

Target: Dataverse 6.12. Source branch: `codex/citation-mobile`, based on
`73b588f422ce07df88768cf9408d521ef8947c50`. The deployed payload was prepared
before its Git publication.

The external `customization/branding/custom-stylesheet.css` overrides only the
native CSL dialog and its style selector. The dialog fits the viewport, its
title can wrap alongside the close control, and the citation has one block
border with wrapping text/DOIs. The expanded style list matches the selector's
width: the dialog uses 90vw, capped at the viewport minus 32px; the list follows
that width minus the dialog's 32px content inset. This keeps the window broad
on desktops/tablets and contained on phones. Its filter and option text stay
within that width.

There are no Java, XHTML, localization, authentication or citation-generation
changes. The same CSS block is applied to the main checkout's mounted branding
file while preserving its existing registration-logo rules. Branding changes
take effect on page refresh without Maven/FRD or application restart.

## Deployment to uard2, 2026-12-06

Only `/dv/design/custom-stylesheet.css` was changed over the explicitly requested
SSH connection, port 20124, user `designer`, host `212.111.197.42`.
The first install was at 22:00 Europe/Kyiv; the dropdown-width follow-up was
installed at 22:18. At the user's request, the fixed 600px width was replaced
with 90vw at 22:25, with matching dropdown width. Release directories:

- `/home/designer/uard-releases/citation-mobile-20261206T195727Z/`
- `/home/designer/uard-releases/citation-mobile-dropdown-20261206T200500Z/`
- `/home/designer/uard-releases/citation-mobile-wide-20261206T202451Z/`

Each contains the exact CSS payload, installation helper, original stylesheet,
merged stylesheet and audit records. Installation was atomic and retained
owner/group/mode. Existing stylesheet bytes outside this feature, other design
files and the configured stylesheet setting were preserved. Payara was not
restarted. The application still reports version 6.12 and serves the installed
block in the dataset page.

Final stylesheet SHA-256:
`05e2f2f0a6ec9979a252b1ed6e11fde6c8c61e036a339b6c10e5f29ce79bf6eb`.
Final CSS block SHA-256:
`70c91f4616f50e4cb89b00e449dc18a12b87778be78f50db5a903600da8b6f5e`.

The initial block was checked locally at 320px for citation wrapping, style
switching and closing, and loaded on the public HTTPS dataset page. The user
requested the dropdown and wide-dialog follow-ups and will perform their visual
verification; no browser checks were run for these follow-ups. Task whitespace
and deployment helper syntax checks passed. The later Git publication does not
change the deployed payload or trigger another deployment.

## Ukrainian labels, 2026-12-06

The requested labels are now `Стилі цитування`, `Переглянути стилі цитування`
and `Оберіть стиль цитування`. Source changes affect only three keys in
`customization/lang/Bundle_ua.properties`. On uard2, those exact keys were merged
into the existing `/dv/langBundles/Bundle_uk.properties`, retaining its native
`uk` locale and all other translations.

Deployment completed at 22:37 Europe/Kyiv. Release/rollback directory:
`/home/designer/uard-releases/citation-labels-20261206T203513Z/`.
It contains the original and updated bundle, metadata, installation helper and
receipt. The final bundle SHA-256 is
`65e04067c3eec3856346910521e6687ea9feda114889d645860b417fc876d31a`.
`payara_domain1.service` restarted to clear bundle caches. The version API
returned 6.12 and the dataset HTML contained the new menu and dialog title.
Other bundles, the stylesheet and the language setting retained their original
hashes/values. No browser checks were performed, as requested.

To roll back these labels, restore the release's `before-Bundle_uk.properties`
to the original path with metadata from `before.json`, then restart the same
Payara service. Merge only the three original values if later translations
have changed. No WAR or database restore is needed.

## CSS rollback

The latest release's `before-custom-stylesheet.css` restores the fixed-width
version. The second release's backup restores the first version;
the first release's backup restores the stylesheet before all citation changes.
Restore the selected backup atomically to `/dv/design/custom-stylesheet.css`,
preserving the owner/group/mode recorded in its `before.json`. If later CSS
changes have been installed, remove/replace only this feature block instead of
overwriting those changes. Refresh the page; no app/database restore is needed.
