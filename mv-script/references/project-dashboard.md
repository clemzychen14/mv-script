# Browser director dashboard

Copy the [dashboard template](../assets/project-dashboard.html) to the project root as `project_dashboard.html` and fill the `project-data` JSON block. Create it for new writable projects and when the user requests it for an existing project. Refresh an existing dashboard as you continue the project. To upgrade a dashboard, carry its JSON into the current template and keep its recorded approvals and file links. Link the dashboard from the project index if one exists.

Refresh affected records after a saved deliverable or decision. Use the adopted shot plan, asset index, animatic timing sheet, and [handoff media index](generation-package.md) as sources. Keep shot IDs and order consistent with those files. Keep the dashboard and all project data in the project folder.

## When to update the dashboard

| Project event | What to record |
| --- | --- |
| Start or resume a project | Set the project name and date, link available source inventories, and show the current next action. On resume, compare the saved snapshot with the adopted project files and decisions. Reuse existing entries and preserve recorded approvals. |
| Save source analysis or creative proposals | Link the song and lyric timing analysis, reference comparison, and proposals that exist. If the main reference, concept, or visual style needs a choice, put the decision and relevant comparison links in the next action. |
| Save or approve a script, style, or asset set | Link the script, record its current runtime and timing basis when available, and link approved style examples and the asset index. Record what is pending review and which missing character, prop, or scene assets block planned shots. |
| Save or revise the shot plan or storyboard images | Populate the shot table from the shot plan in edit order. Preserve shot IDs, register the original frame and the matching project storyboard panels, link their source index, and mark missing or review items. Candidate reference cuts alone are insufficient to populate the shot table. |
| Save or adopt a still-frame animatic | Link review drafts from the animatic stage. Once a version is adopted, set the preview and timing sheet in the versions panel and update shot timecodes and jump targets together. Use the current adopted version until the replacement is accepted. |
| Save prompts or prepare the generation package | Use the clip input sheets and media index to record the shot-to-clip mapping, edit and generation durations, actual uploads in order, prompts, and prerequisites. Link the adopted package and expanded media index. A ready package can still contain downstream steps that wait for an accepted output. |
| Review an output or revise earlier work | Update only the affected shots and stages. Record output acceptance separately, clear a blocker when its prerequisite is met, and flag downstream materials that need updating. Replace or clear a resolved next action. |

Verify the new links against the project folder and use a fresh `project.updatedAt` after saving the changes. If no project files or decisions changed, use the existing snapshot and record any verification that is needed.

## Share a read-only LAN preview

Run [share_dashboard.py](../scripts/share_dashboard.py) on the host that owns the project using Python 3.9 or later. Run it from the repository or installed skill directory. From the repository, for example:

```sh
python3 mv-script/scripts/share_dashboard.py mv_project/my-mv --bind 192.168.1.25
```

Replace the example address with the host's IPv4 address on the intended local network. Devices on that network can open the printed link in their browser. On the host, reload the local `project_dashboard.html` and use **LAN sharing** to copy the current link. The link contains a session-specific access token. Use it with people on the trusted local network and keep `.lan-share/` out of work packages and version control. Keep the host running and stop the server with Ctrl+C to revoke the link. The default address `127.0.0.1` is useful for previewing on the host.

By default the session shares the dashboard record and automatically previews new image, video, and audio files registered in the dashboard after sharing starts. Uploads become eligible once the dashboard saves their record. Refresh the shared page on the same link to see them. Add `--recorded-media` to include the media recorded and available at launch, or repeat `--include` for individual existing files, including selected Markdown, text, PDF, or ZIP files. Use `--no-follow-new` to disable automatic sharing of new media. Use the regular local page on the host for uploads, replacements, and deletion.

Use `--follow-category characters --follow-category references` to continuously share existing and new media in those categories. Combine it with `--follow-new` to also share newly registered media in other categories while keeping existing files outside the selected categories private. Automatically shared media becomes unavailable if it is removed from the dashboard record or project folder, unless a separate explicit file grant still applies. For a managed local session, `--resume-session <session.json>` can reuse its link after the previous server stops if the host IP is still the same. The private media baseline lets that link continue sharing files added during the same session after a restart.

## Upload, replace, delete, and restore assets

Open the local dashboard in Chrome or Edge and select the folder containing the current dashboard from **Assets**. Grant read and write access to that project folder. The list includes media from `assets/`, `storyboard_images/`, `source_media/`, and project-relative media registered elsewhere in the dashboard. To list additional known assets in the saved snapshot, add an optional top-level `assets` array with the same file records as a stage.

The dashboard remembers the selected folder for that page in the current browser profile. On reload or reopening, it checks the existing write permission and reconnects automatically when permission is still granted. If permission is needed again, select **Renew permission** to use the remembered folder. Select the new project folder if the dashboard or files moved, or if browser storage was cleared. If the browser cannot remember a directory, select it after reopening.

The library groups media by use: characters, scenes and backgrounds, props, storyboards, references, music and audio, previews and outputs, or other. Find files by name or type and open supported images from their thumbnails. Set an optional `category` on an asset record when its purpose is known. Use `characters`, `scenes`, `props`, `storyboards`, `references`, `audio`, `outputs`, or `other`. Otherwise, the dashboard uses the project folders and recorded shot usage, and treats ambiguous files as other. An identified package copy takes its category from its source. The old-version filter can be combined with any type.

**Upload assets** copies one or more selected media files into `assets/uploads/` and lists them in the dashboard. **Replace** uses a file of the same media type, and shows the paths and recorded shot references it will update. The new version is saved alongside the previous file. The dashboard updates its shot records, recorded project Markdown links, and the relevant Markdown or text files and media copies in the adopted expanded work package.

Set the optional top-level `handoff` to the active expanded package folder, its optional ZIP, and the source-to-package copies, for example `{"folder":"generation_package_v02","archive":"generation_package_v02.zip","copies":[{"source":"assets/characters/C01.png","path":"generation_package_v02/assets/identity.png"}]}`. Use literal project-relative paths. Register derived crops or different assets as separate sources. For an older dashboard, an expanded-package index under `versions.package.files` locates the package and byte-identical copies can be matched from its contents.

When a replacement updates an expanded package that has an adopted ZIP, the dashboard writes and links a new ZIP, retaining the earlier archive. The browser export uses stored ZIP32 entries and excludes superseded package media listed in `handoff.retiredCopies`. If the expanded folder is unavailable or its export exceeds ZIP32 limits, the dashboard marks `handoff.needsRepack`. Rebuild and verify the ZIP from the current links before handoff, update the archive link, and clear the flag.

### Track image revisions

On each saved image edit, including edits made outside the browser, update the project's asset index and dashboard together. Group verified revisions of one image only. Give each view, pose, alternate design, independent shot and render pass its own sequence. Use the same group when revising an earlier image again. Original user references, package copies and source footage stay separate.

Record each generated file once in `assets` with a stable `revisionGroup` and a unique positive integer `revision`. For example, use `{"path":"assets/characters/C01_front_v05.png","revisionGroup":"C01-front","revision":5,"lifecycle":"current"}`. The dashboard's **Replace** action records the sequence automatically for project images. An unrelated upload starts separately.

Keep the two newest available revisions in each sequence. Set the newest to `current` and its immediate predecessor to `previous`. At v3, v1 becomes `retired`. At v5, v1 through v3 are retired and v4 and v5 stay protected. Count actual revisions even if numbers skip. Adoption remains a separate project decision. Keep a real link to any older adopted version still in use.

When refreshing existing records, verify the edit history from the asset index, generation notes and user decisions. Reconcile stale stage lists, shot details, next actions and version lists. Remove links whose only purpose was to record how an older edit was made. If a history link is still displayed for a recent version, tag that `files` entry with `role: "revision-history"` so the dashboard can remove it as the sequence advances. Keep provenance in `note`. Move an obsolete `retainReason` there only after confirming it described past derivation alone. Verify ambiguous relationships before grouping or unlinking them.

Preserve actual shot inputs, current generation or editing dependencies, package references, original design anchors and explicit holds. Keep those links distinct from history entries even when both target the same file. Review the **Unused old versions** filter after saving. Marking eligibility never removes files. Only a separately confirmed deletion removes them.

### Delete unused old versions and restore previously recycled files

Use the **Unused old versions** filter in **Assets**. Add `lifecycle` to records in the optional top-level `assets` array, using `current`, `previous`, `reference`, or `retired`. Record a version as retired after confirming it was superseded. Check the current asset index, storyboard, prompt inputs, and handoff before making it eligible for cleanup. A filename or date alone is insufficient to establish status or eligibility.

For a retired version kept for historical comparison, record the context in `note`. Comparison notes appear on asset cards and leave unused retired versions eligible for deletion. Use `retainReason` for a production dependency, such as a source image needed to recreate the current version, or for a version the user explicitly wants protected. A retention reason or a recorded active stage, shot, version, or handoff reference blocks deletion. When refreshing an older dashboard, move a retention reason to `note` only after verifying that it describes comparison alone and that current production does not depend on the asset.

**Delete permanently** opens the project folder permission prompt when needed, then names the file in a separate confirmation. The dashboard verifies that the saved record and selected file are current before removing the file directly from the project. Historical links to the file will stop working. **Restore** remains available for existing entries from `.mv-dashboard-trash/` when their original paths are free. Browsers without writable folder selection can still view the saved snapshot and run supported read-only checks.

**Delete unused old assets** shows the eligible count for the current category and search. Review the paths and confirm once for the batch. The dashboard skips protected and referenced assets, including registered source and copy paths in earlier handoffs. If a file changes before confirmation, review the selection again. A failure during removal can leave a partial result. Check the reported count and rescan the project before retrying.

On the next project update, reconcile missing files with the dashboard, asset index, and affected handoff records. Treat the dashboard's reference list as the references it has recorded. Markdown source records and relative paths outside the dashboard need their own check before updating them.

### Manage work packages

Register the active package in `handoff` and keep previous packages in the `handoffHistory` array with the same fields. Include each existing media index and ZIP in `versions.package.files`. Give each package its own directory with `音画素材索引.md` at its root. Keep unrelated files and source originals outside the directory. The **Work packages** list also discovers top-level folders with this index and matching ZIPs when the user connects the project folder.

**Delete ZIP only** removes the chosen archive and its dashboard links. **Delete entire package** lists all files in the expanded folder, its associated archive, and the affected shot IDs. After confirmation, the local dashboard deletes those files permanently, clears their links, and flags affected required entries for review. Review external documents separately. LAN previews have no deletion controls.

## Preview images and Markdown

Click an image or Markdown link to preview it in the dashboard. Use **Close** or Escape to return to the stage or shot. Links opened from within a Markdown preview also have a **Previous preview** button. **Open original** opens the file separately. To render local Markdown, the dashboard needs read access through project folder selection or selection of the specific Markdown file. Common headings, tables, lists, links, and fenced code blocks are rendered in place.

## Overview and stages

Set `language` to `zh` or `en`. Use the actual project directory basename in `project.folder` and an ISO date or timestamp in `project.updatedAt`. Add `nextAction` when there is a specific decision or deliverable the user should open next. Give it a short action title, an optional note, and the relevant links. Its optional `stage` is a stage ID used for fallback notes and links. Remove or replace the next action once it is resolved.

Set `project.scriptDurationSeconds` to the current script runtime in seconds when it is known. When the figure covers selected source footage, set `project.scriptDurationBasis` to `source` and use `project.scriptDurationNote` to explain any pending joins or edits. Update the runtime when a revised script or animatic establishes new timing. Without a recorded script runtime, the dashboard labels a complete sum of known shots as **Shot durations combined**. If a shot duration is missing, the total stays pending.

List the relevant stages in workflow order. Upcoming stages collapse automatically. Distinguish a decision about direction from a draft awaiting acceptance. For a narrow request, include only the relevant stages. Keep `shots` empty until there is a shot plan. The dashboard shows that the shot plan is pending.

## Shot list and handoff

Use the adopted shot IDs in `shots[].id` and list shots in edit order. Add a `group` for a music section, or `scene` for scene grouping. Use `title` for the intended on-screen action and `note` for essential details. Set `timing` to the edit timecode range, or label it as source timecode when that is all the plan has. Record `cutSeconds` for the shot length and `generationSeconds` for the model clip length, along with `generationMinSeconds` when confirmed for the selected model. The dashboard puts the shot length in its own column and shows any generation duration separately. For older shot records without `cutSeconds`, it can calculate a duration from a clear clock range such as `00:03.000 to 00:05.500`. Use `clip` to associate a shot with its named generation clip when the plan uses different IDs or groups multiple edits into a generated clip.

Register the source frame in `storyboard.files` with `role: "reference"`, and the current project storyboard image with `role: "storyboard"`. The dashboard displays both in the shot row when available. Use `storyboard-alternate` for an explicitly recorded alternative. For a storyboard sheet, add `panels` to its file entry, in playback order. Each panel is an array of four image-relative values `[left, top, width, height]` from 0 to 1. The upper-right panel of a regular 2×2 sheet is `[0.5, 0, 0.5, 0.5]`. Confirm the panel boundaries against the actual sheet, and recheck them when replacing the sheet. An individual shot image needs no crop. Clicking a panel enlarges it and links to the whole sheet. Existing dashboards can still use `thumbnail` for the source frame and the first matching image in the storyboard record for the project version. The LAN viewer shows the images included in its sharing scope.

Each shot has independent `storyboard`, `inputs`, `prompt` and `output` records. For multi-step generation, use `tasks` with an ID and title per step. `dependsOn` lists earlier task IDs or the four built-in field names within the same shot. Referenced steps must be recorded as `complete` and retain their required files before dependent work is considered unblocked. For a dependency outside the shot, record `blocked` with the reason and update it when cleared. Give the four built-in records and additional tasks their own links when they have different inputs or outputs.

Use the same files and upload order as the handoff media index. On inputs or steps, put files with `role: "upload"` in model upload order. Use `editing` for editing-only materials and `reference` for contextual links when useful. Preserve the working package as the portable handoff artifact.

## Adopted versions and animatic

When an adopted item exists, add it to `versions.storyboard`, `versions.animatic`, or `versions.package`. Record the version label and link the actual deliverable. Indicate an animatic video with `role: "preview"` when several files are linked. The page previews browser-supported local video and keeps a separate link to the source. Set each shot's `animaticStart` in seconds and `animaticVersion` to the matching adopted version to enable a jump to that shot. Update both values when the animatic timing changes.

## Status and file checks

| Status | When to use it |
| --- | --- |
| `complete` | The requested work is complete or its output is explicitly accepted, as applicable |
| `ready` | The input or deliverable is ready for its next intended use |
| `working` | Work is underway |
| `review` | A draft or output exists and awaits review or approval |
| `decision` | A creative or production choice is open |
| `blocked` | Work awaits a named prerequisite |
| `missing` | A known required file or input is absent |
| `pending` | Work is upcoming or its state has yet to be verified |
| `skipped` | The item is outside scope or does not apply |

Each record may include a note and a `files` array. Use literal project-relative paths with forward slashes. List actual files, or mark a known expected path with `"present": false`. Use a note when the path is unknown. Mark contextual files with `"required": false` when their absence should leave the status unchanged. Escape any literal `<` as `\u003c` when embedding JSON in HTML.

The browser initially shows the saved snapshot. Selecting the project folder checks the recorded paths for that session. A found file previously recorded as missing can become ready for review, while a missing required file is flagged. File checks cannot approve a decision, a draft, or a generation step.

Before delivery, open the dashboard, compare it with the current project, and check representative links and timecode jumps.

## Example

```json
{
  "language": "en",
  "project": {"title": "Working title", "folder": "working-title", "updatedAt": "2026-01-01"},
  "nextAction": {"stage": "trial", "title": "Review the opening cut"},
  "stages": [
    {
      "id": "trial",
      "title": "Animatic review",
      "status": "review",
      "files": [{"label": "Opening cut notes", "path": "animatic/review.md"}]
    }
  ],
  "versions": {
    "animatic": {
      "version": "v02",
      "status": "complete",
      "files": [{"path": "animatic/song_cut_v02.mp4", "role": "preview"}]
    }
  },
  "shots": [
    {
      "id": "S01.01",
      "group": "Verse 1",
      "title": "The lead enters the hallway",
      "timing": "00:02.50 to 00:05.00",
      "cutSeconds": 2.5,
      "generationSeconds": 4,
      "generationMinSeconds": 4,
      "clip": "P01",
      "animaticStart": 2.5,
      "animaticVersion": "v02",
      "storyboard": {"status": "complete", "files": [{"path": "storyboard_images/S01_01.png", "role": "storyboard"}]},
      "inputs": {
        "status": "ready",
        "files": [
          {"path": "assets/characters/C01.png", "role": "upload"},
          {"path": "analysis/source_excerpt.mp4", "role": "upload"},
          {"path": "audio/final_mix.wav", "role": "editing", "required": false}
        ]
      },
      "prompt": {"status": "ready", "files": [{"path": "package/P01/prompt.md"}]},
      "output": {"status": "pending"},
      "tasks": [
        {
          "id": "base",
          "title": "White-model pass",
          "status": "review",
          "files": [{"path": "package/P01/white_model.mp4"}]
        },
        {"id": "replace", "title": "Character replacement", "status": "pending", "dependsOn": ["base"]}
      ]
    }
  ]
}
```
