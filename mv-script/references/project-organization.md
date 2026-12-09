# MV project organization

## Start or continue a project

Create a root folder at the start of any independent new MV task, including a stand-alone request for analysis, storyboards, or prompts. Use the user's designated project location first. By default, create a sibling folder for the work under `mv_project/` in the current workspace. If the title is pending, use the song or a short working name. Disambiguate separate projects with the same title. Reuse the folder as materials arrive.

Use the same root for follow-ups, revisions, longer and shorter cuts, and local tests for the same project. Check the path the user gave, the project index, or the root already adopted this turn. Verify the project and version before writing when names are ambiguous. Honor chat-only delivery requests. If the host cannot create folders or save files, report what can actually be delivered.

Keep the project's analyses, script, inputs, storyboards, previews, prompts, expanded handoff, and ZIP in its root and subfolders. For external inputs, copy the needed accessible files into `source_media/` or the corresponding asset folder and record provenance. Preserve the originals in place. Record the source and pending status for inputs that cannot be copied. Link to actual generated or adopted files, using project-relative paths where possible. Create folders and documents as their stage needs them.

```text
mv_project/
  README.md
  催眠/
    project_dashboard.html
    source_media/
    mv_script_short_20261114.md
    assets/
    storyboard_images/
  another-mv/
    mv_script.md
    assets/
    storyboard_images/
```

A parent `README.md` can link to project entry points. Update an existing working index. Add the [director dashboard](project-dashboard.md) to each new writable project root. Link it from the project entry point alongside the adopted script, asset index, storyboard, animatic, and handoff where available.

## Adopted versions and shot status

When a project has several versions, check its entry point for the current storyboard, keyframes, timing sheet, and handoff. Follow the user-specified version. Use filenames and modification times to locate candidates. Resolve conflicting pointers using approval records and mark unresolved versions as pending.

Track revisions by existing shot ID. Update affected storyboards, keyframes, previews, prompts, and packages, then check project links and version labels. Identify adopted and historical versions. Record storyboard approval, model input readiness, and dynamic output acceptance separately and based on evidence.

If a progress sheet or board exists, match shot order, timing, and additions or removals to the approved storyboard. Retain applicable shot IDs, user statuses, notes, and attachments. Set new shots to their actual status. When only the order changes, update the order. Update an external board only within the authorized sync scope.

## Organize existing folders

Inventory the scope the user named. Use script titles, asset indexes, storyboards, and packages to identify each project's files. Preserve internal folder relationships. Map old to new paths and check destination collisions, shared assets, and cross-project references. Leave unclear files in place and ask only about ambiguities that affect the move.

When the user requests actual organization, follow the mapping and move complete subfolders where practical. Keep both versions under distinct paths if names collide. Shared assets can remain in an established location with updated references. Preserve original materials, historical versions, and handoff packages. Changes to scope, including deleting, overwriting, or rewriting creative work, require separate authorization.

Compare inventories before and after the move, and verify sizes or hashes for relocated originals and packages. Check existing Markdown links, project indexes, prompts, and asset records. Relink editor-managed references with the appropriate tool or mark them as pending. Change affected references only and verify that new links open. If files are missing, overwritten, or newly broken, recover or repair them using the move map before reporting the new structure and any open issues. Verify ignored or untracked project folders directly.

## Repository and handoff

The public skill repository can hold general guides and authorized case excerpts. Keep songs, identity references, full previews, and project packages in their project folders. Build the handoff from the actual inputs in [Generation package](generation-package.md).
