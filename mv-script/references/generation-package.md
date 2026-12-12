# Video generation handoff package

Start from adopted clip prompts and their index. Verify target model, mode, edit order, original shot IDs, and reference versions. Cover all clips for a complete handoff and the specified subset for partial work. If prompts and mappings already exist, proceed directly to packaging.

## Organize prompts and inputs

Save copy-ready prompts by clip. Use `prompt.txt` for a single operation, with separately named files for multiple stages. Preserve the adopted language, line breaks, model fields, reference labels, and timestamp syntax. In `inputs.md`, record model and version, mode, requested duration, aspect ratio, audio treatment, and verified parameters. Follow [Clip timing](video-prompts.md) to map source windows, local clip time, and final placement.

In `inputs.md`, map each actual model input slot or label to its package-relative path and purpose, such as first frame, last frame, identity, environment, camera motion, or lip-sync audio. Note whether the original song is added in post. Include it under `edit/` if needed. Use actual single-shot image files where the model calls for separate first and last frames. The multipanel sheet can accompany those files for review.

Copy the image, video, and audio files needed for the handoff into `assets/`. Preserve original files and versions. Include one package copy of assets shared across clips and link that copy. Use asset IDs for different files with the same name. Verify that relative paths resolve within the package. Put an adopted [animatic](still-frame-edit.md) timing sheet under `edit/` and link it. Include a script breakdown, preview, or editing master when it serves the handoff.

## Stage dependencies and acceptance

For clips with multiple generation, replacement, or compositing operations, list each operation's inputs, prompt or editing instructions, upload order and slots, outputs, acceptance checks, and trim range in `inputs.md`. For direct footage reuse, give the source window and final placement. Give model-assisted cleanup its own prompt and protection instructions.

If the adopted workflow calls for a motion pass with a neutral stand-in (白模) or another motion reference, specify that stage first. State how to check action, framing, internal cuts, scale, contacts, and occlusion. Record the accepted output when available and list it with clean images and identity references for the replacement stage. For continuous clips, identify any accepted last frame needed downstream. Independent cleanup and compositing can proceed according to their own dependencies.

Track input readiness and output acceptance separately. Mark Input ready when the required files exist and identify missing upstream or external inputs. Mark an existing result Awaiting review or Accepted according to the actual check. Describe what the next operator can start and which clips still await earlier outputs.

## Media index

Deliver a separate `音画素材索引.md` in the package root. This media index is the entry point for each shot's task, ordered uploads, and prompt and media links. Use one row per handoff clip in final edit order. Cover generation, footage reuse, layered composites, and cleanup. List all original shot IDs in a combined clip and retain the same original ID across clips split from one shot.

| Clip and shot IDs | Content and task | Final edit and source window | Generation duration and trim | Operations and inputs | Prompts and input sheets |
| --- | --- | --- | --- | --- | --- |
| Clip ID and original shot IDs | One sentence about the action, composition, or protected elements, with its operation | Final in/out and actual source range where applicable | Requested duration, expected keep range, and any internal cuts | Ordered labels, direct file links, purposes, pending inputs, and source link for reused footage | Link prompts, edit instructions, or `inputs.md` |

Summarize actual uploads from each `inputs.md` and group them by stage. For outputs awaiting an earlier stage, record the dependency and status and add the link once the file exists. List edit-only audio and review references separately from the ordered model uploads.

Link to the actual images, video, and audio with paths relative to the index, including any trimmed files prepared for upload. If the environment supports dragging the linked assets into an upload tool, test a representative file. If the links only open files, show how to locate and drag them from Finder or the file manager. Deliver the expanded index link and ZIP when the host exposes them.

Refresh the project's [director dashboard](project-dashboard.md) from the verified media index and input sheets. Use the same shot IDs, clip IDs, ordered uploads, and approval dependencies. Link the expanded media index and adopted package from the dashboard so the packaged files and shot overview agree.

Record the active package folder and source-to-copy paths in the dashboard's [handoff record](project-dashboard.md#upload-replace-delete-and-restore-assets). When adopting a new package, move the previous record into `handoffHistory`. Register the index and archive of each available package in the [package list](project-dashboard.md#manage-work-packages). This lets a dashboard replacement update the copied asset and retarget its index and clip input links. Export and verify a fresh ZIP if the dashboard marks a prior archive stale.

## Package layout

Use the adopted clip numbering and order. Include the files actually needed by the handoff.

```text
generation_package_v01/
  index.md
  音画素材索引.md
  clips/
    V01/
      prompt.txt
      inputs.md
    V02/
      prompt.txt
      inputs.md
  assets/
    C01_sheet_v01.png
    V01_start.png
    V02_start.png
  edit/
    shot_timing.md
```

In the package's `index.md`, give the project, version, target model and mode, usage, and a direct link to the media index. A recipient should be able to find clips in order, copy prompts, and open actual uploads after extraction. Clip-specific settings belong in each input sheet.

## Verify and deliver

Before compression, check shot coverage and intentionally reserved areas, final edit ranges, prompt labels, modes, and files. Compare stage order, ordered inputs, dependencies, and links in the index to the input sheets. Confirm all paths work from the extracted directory. Check each stage's output duration and upload constraints against verified model specifications. Confirm the keep range falls within the expected output and maps to the final edit at the intended frame rate. Fill missing items from adopted media when possible and mark remaining dependencies accurately.

When archiving is available, create a ZIP at the selected location or under the project root as `generation_package_v01.zip`. Verify that it opens, includes all listed content, and preserves relative paths. Deliver a folder with the same layout when that is what the user wants or the host supports. For revisions, update affected clips and references, recheck the index, and save a new version. Report the package path, covered clips, and outstanding tasks. Actual video generation follows this handoff.
