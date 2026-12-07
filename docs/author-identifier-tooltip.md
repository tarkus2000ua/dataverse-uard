# Author identifier tooltip

Dataverse 6.12 now uses ORCID as the only example in the author identifier-type
tooltip, in English and Ukrainian. Only
`datasetfieldtype.authorIdentifierScheme.description` changes. Identifier choices,
the metadata schema and existing dataset values remain unchanged.

Local source changes are in the packaged English `citation.properties` and the
external `customization/lang/citation_ua.properties`. The upstream modification
record is updated. Local fast redeploy and task whitespace checks passed.

## uard2 deployment, 2026-12-07

Deployment completed at 08:56 Europe/Kyiv. Release/rollback directory:
`/home/designer/uard-releases/author-identifier-tooltip-20261207T065351Z/`.

Only the same description key was changed in three existing server files:
`/dv/langBundles/citation.properties`, `/dv/langBundles/citation_uk.properties`
and the deployed application's `WEB-INF/classes/propertyFiles/citation.properties`.
Server-specific content in those files was preserved. The existing
`payara_domain1.service` was stopped before installing the files and started
afterward to clear resource-bundle caches.

The release retains original/updated files, ownership/mode metadata, the deploy
helper and `installed.json`. The audit confirmed 2123 other application,
branding and language files were unchanged; the locale setting was preserved.
The version API returned 6.12 and the dataset page loaded. No browser checks were
performed. Git publication is separate from this deployment.

For rollback, stop the same service, restore the three `before-*.properties`
files to the paths recorded in `before.json` with their original metadata, then
start the service. If later translations have changed, restore only this key's
former values instead of overwriting later changes. No database restore is needed.
