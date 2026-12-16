# Video guides (Dataverse 6.12)

Local review URL: http://localhost:8080/video-guides.xhtml.
The native User Guide header dropdown contains Written guide and Video guides
(Текстовий довідник and Відеоінструкції in Ukrainian). Both open in a new tab.
The written guide retains its existing launch restriction, configured URL and
official-guide fallback; the video item opens /video-guides.xhtml on this site.

The page uses the native Dataverse template, authentication, support dialog and
locale selector. Native English selects the English editorial fragment;
legacy `ua`, standard `uk` and the fallback select Ukrainian.
The four recordings show the Ukrainian interface in both page languages.
Each now has Ukrainian and English narration. The native Dataverse locale selects
the audio language: `en` uses `-en.mp4`; Ukrainian `ua`/`uk` and the fallback use
the original `.mp4` filenames. Embedded and direct links select the same file.
No version query parameters are used.

## Files

- `src/main/webapp/dataverse_header.xhtml`: native Bootstrap User Guide dropdown.
- `src/main/webapp/video-guides.xhtml`: public Facelets wrapper and metadata.
- `src/main/webapp/uard/content/video-guides.{uk,en}.xhtml`: editorial text,
  ordering, titles and durations.
- `src/main/webapp/uard/components/video-guide.xhtml`: shared native HTML video
  player with an accessible title, controls, inline playback and a direct MP4 link.
- `src/main/webapp/resources/videos/uard/`: MP4 recordings and JPEG posters.
- `scripts/customization/build-video-guides.py`: reproducible 16:9 cropping,
  H.264 encoding and poster generation from the original MKVs.
- `src/main/webapp/WEB-INF/web.xml`: explicit MP4 MIME mapping (video/mp4).
- `customization/branding/custom-stylesheet.css`: scoped responsive layout.
- `org.videoGuides.*` and `org.header.guides.*` in the packaged English fallback
  and external English/Ukrainian bundles: player/menu UI labels, separate from
  the editorial content.

Players use `preload="none"` and do not autoplay. The browser loads the poster
before playback; the large recordings are requested when the user plays them.
Desktop has a description beside each wide player; tablet/mobile stacks them.
Players have square corners and no custom background color.
Each section supports a direct fragment link:
`#orcid-registration`, `#account-details`, `#email-confirmation`, `#dataset-creation`.

## Recordings and preparation

The first three sources are in the user's Windows Downloads/Telegram Desktop
folder. The current fourth recording is in `Downloads/`. Sources are read directly
through /mnt/c in WSL; the repository stays in WSL.

| Source recording | Ukrainian MP4 | English MP4 | Duration |
| --- | --- | --- | --- |
| 1. Реєстрація через ORCID, без API.mkv | orcid-registration.mp4 | orcid-registration-en.mp4 | 2:19 |
| 2. Зміна даних в акаунті.mkv | account-details.mp4 | account-details-en.mp4 | 0:44 |
| 3. Підтвердження адреси.mkv | email-confirmation.mp4 | email-confirmation-en.mp4 | 0:53 |
| 4. Публікація набору даних в колекції ЗВО (3 хв.).mp4 | dataset-creation.mp4 | dataset-creation-en.mp4 | 3:05 |

The original recordings contain 1280×720, 30 fps H.264/yuv420p video.
The current derivatives use `crop=1056:594:112:110`: remove 110 pixels
from the top, 112 from each side and 16 from the bottom. This removes the
browser tabs, address bar and bookmarks while keeping exactly 16:9.
The image is not stretched or resized.

Cropping requires re-encoding. The builder uses H.264/libx264, slow preset,
CRF 18, yuv420p, two-second keyframes and MP4 fast-start. The originals declare
empty AAC tracks and have no audio packets; the crop builder produces silent
intermediates. The published derivatives add their language-specific narration.
The original MKVs are unchanged and are not copied into the application.

Rebuild the first three MP4s and their matching JPEG posters with FFmpeg installed:

```bash
python3 scripts/customization/build-video-guides.py \
  --source-dir "/path/to/original-mkvs"
```

Use `--ffmpeg /path/to/ffmpeg` if the executable is not on PATH. The source
filenames are listed above. The builder prepares every output in a temporary
directory before replacing the published assets. Rebuilding crops overwrites the
Ukrainian narrated files with silent intermediates; remux narration afterwards.
The first three posters use the cropped recording at one second. The fourth
uses the new-dataset form at 10 seconds. The eight narrated MP4s total about
50.2 MiB.
No third-party video hosting, external embeds or database settings are required.

## Narration revision (2026-11-22)

The six cue scripts are maintained in `customization/guide/narration/` as
`{video-slug}.{uk,en}.json`. They follow the written account guide and the
recorded email-confirmation workflow. OpenAI `gpt-4o-mini-tts`, voice `marin`,
produced one continuous take per video and language with a calm female voice.

The approved revision places phrase boundaries inside measured pauses, preserving
every original PCM sample without fades, time stretching or pitch shifts.
Loudness uses a fixed gain only; the earlier dynamic normalization was removed.
Final files copy the cropped H.264 stream unchanged and add AAC audio at 48 kHz.
All six passed complete decode and identical compressed-video-stream checks.
The repair reused existing speech synthesis and made no further API requests.

The local FRD deployment and an anonymous native English → Ukrainian locale
round trip passed with the expected three video URLs and player language in
each locale. The original Ukrainian links and matching posters are retained.
Narration files, the shared player and the `org.videoGuides.audioLanguage`
entry in packaged/external bundles must be deployed together. API credentials,
raw takes and local review files are not application deployment inputs.

All six corrected versions were deployed to uard2 on November 22 at 19:51 UTC.
The server locale round trip and public page/video checks passed; Cloudflare
served the replacements at their stable URLs. See the
[narrated-video deployment record](remote-deployment.md#narrated-video-guides-on-uard2-2026-11-22)
for the rollback archive, updated WAR and preservation audit. The source
revision includes the six narrated MP4s, posters, cue scripts and player changes.

## Dataset creation guide (2026-12-03)

The fourth recording demonstrates required metadata, Cluster and Field of
Knowledge classification, file upload, saving a draft and publication. Its
Ukrainian and English cue scripts are `dataset-creation.{uk,en}.json` in
`customization/guide/narration/`. They follow the local written guide at
`dataset-management.html#adding-a-new-dataset` and the recorded UaRD fields.

The supplied MP4 is 1280×720/30 fps with an effectively silent AAC track. It is
cropped with the same `1056:594:112:110` filter and H.264 CRF 18 settings as the
earlier recordings. Both published files preserve all 6,439 cropped video frames
(214.633 seconds). Calm `marin` speech was generated as one continuous take per
language, then aligned at 14 verified pauses with every PCM sample retained.
Only fixed gain was applied: no fades, dynamic normalization, pitch shifts or
time stretching. Both versions passed full decoding, unchanged compressed-video
stream checks and MP4 fast-start checks. The page includes an AI-narration label.

Stable asset names are `dataset-creation.mp4`, `dataset-creation-en.mp4` and
`dataset-creation.jpg`. The existing player selects the language from Dataverse's
locale without changes to menus, settings, bundles or version query parameters.

Source work was prepared on `codex/dataset-video-guide` in an isolated WSL
worktree. The maintained source, media and cue scripts are included in
`custom/6.12`. The original checkout has unrelated work on an older branch.
Local publication ran its required FRD workflow, overlaid only the six guide
resources into `target/dataverse` and used the normal fast deployment helper.
Builds from the maintained baseline include all four guides. A rebuild from the
original older branch needs the six guide resources from `custom/6.12` reapplied
until that branch is updated.
The source recording, raw speech, API key and temporary helpers are not deployed.

Published locally and on uard2 on December 3. Full decoding, frame preservation,
local/public byte ranges and native English/Ukrainian locale checks passed.
See the [fourth-guide deployment record](remote-deployment.md#fourth-video-guide-on-uard2-2026-12-03)
for the preservation audit, exact release path and rollback artifact.

## Fourth recording replacement (2026-12-14)

The user replaced recording 04 with
`Downloads/4. Публікація набору даних в колекції ЗВО (3 хв.).mp4`.
The new recording opens an institution's collection, creates a dataset there,
fills the required fields, uploads several files, saves a draft, submits it to
a curator and checks email/account notifications. Its final state is In Review;
the narration explains that publication follows the curator's decision.
The institution shown is DNTB Ukraine, used as the collection example.

The new source has 5,562 frames at 30 fps (185.4 seconds). It uses the same
1056×594 crop and two stable MP4 filenames as the previous fourth guide.
Both cue scripts now follow the replacement recording and the written guide's
dataset-creation and submit-for-review sections. The calm `marin` voice is
retained. Speech is aligned at 14 measured pauses per language; all original
speech samples are retained, with fixed gain only and no dynamic normalization,
fades, pitch shifts or time stretching. Both versions passed full decoding,
frame preservation, unchanged compressed-video-stream and MP4 fast-start checks.
The poster is the collection's new-dataset form at 10 seconds.

The title, description and displayed duration of item 04 are updated in both
editorial fragments. The existing `#dataset-creation` anchor, original filenames,
locale selection and page route are retained. The old guide sources are backed
up locally and the remote release retains the previous media for rollback.

The replacement was published locally and on uard2 on December 14 at 14:33 UTC.
Both video versions, the updated page entry and public native locale switching
passed. The new poster is installed and served correctly at both origins, but
Cloudflare retained the previous JPEG in its four-hour cache during the public
check. Video/audio responses already match the replacement; no versioned URL or
query-string workaround was added. See the
[replacement deployment record](remote-deployment.md#fourth-video-replacement-on-uard2-2026-12-14).

## Deployment

Run `./scripts/dev/dev-frd.sh` after application/content/resource changes.
Mounted stylesheet edits update on refresh. Remote deployment preserves the
active installation's files and translation overrides.

For remote deployment, include the native header change, wrapper,
both fragments, component, MP4 MIME mapping and all twelve media assets in the
maintained application artifact.
Merge the scoped CSS, four org.videoGuides.* entries and two org.header.guides.*
entries into the target's existing
stylesheet and active language bundles, preserving remote-only changes and the
server's working ua/uk filename. Use its normal redeploy/bundle-cache reload
workflow. No new navbar setting is required.

## Initial publication checks (2026-11-19)

Required FRD deployment and XML/whitespace checks passed. The initial uncropped
MP4s fully decoded, matched the original compressed video-stream SHA-256 hashes,
put the moov index before media data, and returned HTTP 206 with video/mp4 for
byte ranges.
All three embedded players decoded and advanced playback in the browser. Native
Ukrainian/English switching selects matching metadata, articles and player labels.
Responsive checks at 320, 375, 768 and 1440 px found no horizontal overflow;
mobile/tablet stack the descriptions and players. These browser checks preceded
the User Guide dropdown integration. The header update uses the existing native
Bootstrap dropdown behavior; no additional browser checks were run.
Unrelated staged work is preserved.

## Confirmed uard2 deployment

Deployed on 2026-11-19 at 13:34 Europe/Kyiv from commit
`e5be463b4c7e84ba8899bceef3a3a89d112ae217`. The public page is
https://uard2.dntb.gov.ua/video-guides.xhtml.

The server-specific header, translations and stylesheet were merged incrementally.
The Payara service restarted successfully; public page/media checks and the
complete application/language-file preservation audit passed. The release holds
rollback backups and an updated WAR. See [the deployment record](remote-deployment.md#confirmed-uard2-video-guides-deployment-2026-11-19)
for exact paths, artifact checksum, verification and rollback.

## Crop revision (2026-11-19)

All three videos and posters now contain webpage content only, at
1056×594 (16:9). Sample frames include registration, account editing and email
confirmation. Complete decode and MP4 fast-start checks passed for all three
outputs. Browser checks were not repeated. The crops and posters were installed
on uard2 on November 19 at 13:52 Europe/Kyiv, with the original player URLs
restored by 13:59. The final origin audit confirms only six media files changed.
During the November 19 check, Cloudflare cached the earlier files for up to four
hours. The November 22 narration deployment confirmed that the public URLs now
serve the replacements. See the
[cropped-media deployment record](remote-deployment.md#cropped-video-replacement-on-uard2-2026-11-19).


## Intro note removed (16 December 2026)

The UK and EN introductions omit the AI narration sentence at the user's request.
Only the `uard-video-guides__meta` paragraph is removed. All four videos, native
locale selection, their narration tracks and controls remain unchanged. This is
separate from hiding the global Add Data navigation shortcut. Local preview and
UaRD2 use the same paragraph removal; the latter is covered by the help/resources
release recorded in `docs/reference-materials.md`.
