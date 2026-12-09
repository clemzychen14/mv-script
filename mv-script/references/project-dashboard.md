# Browser project dashboard

Use the [dashboard template](../assets/project-dashboard.html) when a new MV project has a writable project folder. Save a copy as `project_dashboard.html` in its root and fill the `project-data` JSON block. For an existing project, create or refresh the page on request or when continuing a project that already has one. Link the page from the project index if one exists, and include the dashboard link with the deliverables.

Refresh the data after each saved deliverable or approval, using the adopted version of the project and the actual files. Keep shot IDs, order, timing, and status aligned with the storyboard. Use the asset index, animatic timing sheet, and handoff media index as evidence when available. Preserve user-confirmed decisions and update only the affected entries.

## Project data

Use the user's language for titles, notes, and file labels. Set `language` to `zh` for the Chinese interface or `en` for English. Use the actual project folder basename in `project.folder` and an ISO date or timestamp in `project.updatedAt`.

```json
{
  "language": "en",
  "project": {"title": "Working title", "folder": "working-title", "updatedAt": "2026-01-01"},
  "stages": [
    {
      "id": "analysis",
      "title": "Song and reference",
      "status": "complete",
      "files": [{"label": "Reference analysis", "path": "analysis/reference.md"}]
    },
    {
      "id": "assets",
      "title": "Visual assets",
      "status": "working",
      "note": "The lead's look is pending approval.",
      "files": [
        {"label": "Character sheet", "path": "assets/characters/C01_sheet_v01.png"},
        {"label": "Environment reference", "path": "assets/scenes/E01_background_v01.png", "present": false}
      ]
    }
  ],
  "shots": [
    {
      "id": "S01.01",
      "scene": "S01",
      "title": "The lead enters the hallway",
      "timing": "00:02.50 to 00:05.00",
      "note": "Preserve the 2.5-second cut.",
      "storyboard": {"status": "review", "files": [{"path": "storyboard_images/S01_01.png"}]},
      "inputs": {"status": "missing", "note": "Environment reference pending."},
      "prompt": {"status": "pending"},
      "output": {"status": "pending"}
    }
  ]
}
```

Track relevant stages, such as source analysis, concepts, script, visual style, assets, written storyboard, image storyboard, animatic, prompts, and handoff. For a narrow request, include only relevant stages. Keep `shots` empty until a shot plan exists. For adopted shots, record storyboard, required inputs, prompt, and output separately. A downstream output can be tracked if the user supplies it. Use notes for unresolved decisions or dependencies.

| Status | When to use it |
| --- | --- |
| `complete` | The requested stage is complete or the output is explicitly accepted, as applicable |
| `ready` | The required file or input exists and is ready for its next use |
| `working` | Work is underway |
| `review` | A draft or output exists and awaits review or approval |
| `missing` | A known required file or input is absent |
| `pending` | Work is upcoming or its state is unverified |
| `skipped` | The item is outside scope or does not apply |

Use literal project-relative file paths with forward slashes. Record actual files only, except a known expected path may be listed with `"present": false`. Use a note for missing files whose names are unknown. Mark contextual files with `"required": false` if their absence should leave the status unchanged. Escape each literal `<` as `\u003c` when inserting JSON into the HTML. The project data contains only text, status values, and project-relative links.

## Browser checks

Open the HTML directly for the recorded snapshot. Selecting the project folder in the browser checks the presence of listed files and flags missing required inputs. File presence can move a missing item to ready for review of its contents. Approval remains tied to explicit evidence. Refresh the page after the project data is saved again.

Before sharing the dashboard, open the page, check its status against the current project, and verify representative file links. The dashboard stays in the project folder. The generation handoff still includes the [media index](generation-package.md) for ordered model inputs.
