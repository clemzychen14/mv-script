<h1 align="center">MV Script · Music Video Preproduction Agent Skill</h1>

<p align="center">
  <strong>Develop original or reference-driven music videos from songs, lyrics, footage, and character art.</strong>
  Go from music and reference analysis to a script, visual assets, storyboards, and a still-frame animatic. Deliver shot prompts and a production handoff package, and track decisions, assets, and versions in the browser dashboard.
</p>

<p align="center">
  <a href="LICENSE"><img alt="License: MIT" src="https://img.shields.io/badge/License-MIT-007ec6"></a>
  <a href="https://github.com/clemzychen14/mv-script/actions/workflows/validate.yml"><img alt="GitHub Actions: Validate skill" src="https://github.com/clemzychen14/mv-script/actions/workflows/validate.yml/badge.svg?branch=main"></a>
  <a href="#browser-director-dashboard"><img alt="Browser director dashboard" src="https://img.shields.io/badge/Browser-Dashboard-007ec6"></a>
  <a href="mv-script/SKILL.md"><img alt="Agent Skill" src="https://img.shields.io/badge/Agent-Skill-e35d91"></a>
</p>

<p align="center">
  <a href="README.md">中文说明</a> · <a href="INSTALL.md">Installation</a> · <a href="docs/validation.md">Validation notes</a>
</p>

Use the skill in Chinese or English. Scripts, storyboards, and handoff notes follow your language by default. Video prompts follow the selected model's guidance.

## What it does

Start with a song, lyrics, reference footage, or character art. For an open brief, the skill develops two or three concepts for review. Turn a chosen concept into a scene script, then request a shot list when needed. An adaptation can start from the existing cut and the shots you want to change.

When a reference video is provided, its section structure, editing pace, action beats, pauses, and climax organization guide the new work. These relationships are mapped to the target song, with timing changes explained. Original stories can share the reference structure while differing in character choices or conceptual mechanisms.

Use the host's image tools to develop character sheets, background artwork, and storyboard frames. Edit those frames against the song in an animatic to check pacing and cut points. The adopted timing informs the per-clip prompts, settings, and references in the production handoff package.

Each handoff package includes a media index with the task and timing for each shot, the ordered inputs for each operation, and links to the actual files and prompts inside the extracted package. [Handoff package format](mv-script/references/generation-package.md)

For a project that follows an existing cut, use the adopted storyboard to identify which shots to reuse, rebuild, replace, composite, or clean up. Track source windows, generation timing, and final edit placement separately. Use existing footage to test difficult shots, and document dependencies and acceptance checks for multi-stage work. [Shot breakdown](mv-script/references/storyboard-format.md)

Keep quick cuts on the music timeline. Flag short shots that need generation, then check the chosen model and input mode for supported durations. Plan which shots to generate together and which clips to trim, and record the requested duration and the range to keep in the handoff. [Clip planning](mv-script/references/video-prompts.md)

For animation and mixed-media projects, establish the visual style at the outset. Use adopted references when available. If the look is still open, compare reference frames, character and environment tests, or a representative composite before producing assets and storyboards in batches. Check each image and panel against the approved style and nearby shots, including images produced in the same batch. [Visual asset workflow](mv-script/references/visual-assets.md)

## Install

```sh
git clone https://github.com/clemzychen14/mv-script.git
cd mv-script
python3 install_skill.py
```

The Codex destination is `~/.agents/skills/mv-script/`. Existing installations are inspected and backed up, with SHA256 verification before replacement. Backups live outside the skill discovery directory. No global configuration is changed.

For the standard Claude Code skill directory:

```sh
python3 install_skill.py --host claude
```

You can also copy the inner `mv-script/` directory into a project's `.agents/skills/`. Preserve an existing installation first. Claude Code execution has not been tested on a live installation.

## Use

Mention `$mv-script` or select MV Script in a compatible host:

```text
Use $mv-script to follow this reference video's structure and rhythm, combine it with my song and character images, and propose three original MV concepts first.
```

Continue with a selected direction, request a complete scene script, or ask for a storyboard. Revision requests can be limited to a specific scene, character, or chorus while preserving confirmed material elsewhere.

The workflow adapts to the input. Lyrics alone support concepts and an ordered script; readable images support visible character or scene descriptions. Missing audio evidence is marked as unknown rather than replaced with invented BPM, song sections, or lyric timestamps. Shot counts and durations are not fixed to a grid or a 15 second segment rule.

A new, independent MV task starts by creating its own folder under `mv_project/` unless you specify a location. Analysis, copies of adopted assets, scripts, storyboards, animatics, prompts, and work packages all live in that folder. Revisions and follow-up tasks reuse the existing project folder. When organizing existing projects, the skill verifies affected file references and updates the project index. [Project organization](mv-script/references/project-organization.md)

## Browser director dashboard

The skill creates `project_dashboard.html` at the root of each new project and refreshes the dashboard when you continue an existing project. Open it directly in a browser. If an existing project has no dashboard, you can ask the skill to build one from its current deliverables.

![Director dashboard showing project stages, storyboard panels, shot lengths and production status for three shots from Hypnosis](docs/images/dashboard-en.jpg)

*Three shots from the short cut of Hypnosis (《催眠》). The panels and timings come from the project. Progress and next steps are illustrative.*

| Stage | What the dashboard shows |
| --- | --- |
| Analysis and direction | Saved song analysis, lyric timing, and reference comparisons. Open decisions about the main reference, concept, or visual style appear under **Next up**. |
| Script and visual assets | The current script, adopted character and scene references, and assets that are missing or awaiting review. |
| Storyboard and animatic | Filter shots by ID, section, or status. Compare the reference frame and the current storyboard panels in the same row, and click to enlarge. Once an animatic is adopted, jump to a shot's playback position. |
| Prompts and handoff | See edit and generation durations, linked files in upload order, prompts, prerequisites, the package, and its media index. |

The skill refreshes the dashboard after saving deliverables or recording decisions. **Check project files** verifies recorded paths. Approvals follow the project record. To resume, ask “Open this project's director dashboard and show me the next decision.” [Dashboard workflow and template](mv-script/references/project-dashboard.md)

The asset library groups files by use, including characters, scenes, props, storyboards, and references. Filter by type, search by filename, or open an image from its thumbnail.

In Chrome or Edge, select the project folder under **Assets** and grant permission on first use. The dashboard reconnects in the same browser while permission remains valid. Use **Renew permission** if the browser asks again. Upload new media or replace an asset and update its shot and expanded handoff links. The dashboard saves a new ZIP when it can rebuild the previous export, or flags the archive for rebuilding.

The dashboard keeps the two most recent revisions of each image. At v5, it keeps v5 and v4 and drops links to v1 through v3 that only recorded past edits. Older images become eligible for cleanup unless a shot, work package, other production dependency or explicit hold still requires them. No files are deleted automatically.

Filter for **Unused old versions** to remove individual files or select **Delete unused old assets** to review and permanently delete eligible files matching the current category and search. The dashboard skips protected files and recorded dependencies. You can still restore files moved to the project recycle folder by an earlier version. [Asset management](mv-script/references/project-dashboard.md#upload-replace-delete-and-restore-assets)

**Work packages** lists each package with its media index, ZIP, and linked shot count. Delete just the ZIP or the entire package. Review the affected shots and file list before confirming permanent removal. The dashboard updates its links after deletion. LAN previews stay read-only.

Open images and Markdown documents in the dashboard's viewer. Grant read access to the project folder or the individual Markdown file. Select **Close** or press Escape to return. [Previewing files](mv-script/references/project-dashboard.md#preview-images-and-markdown)

The dashboard shows the current script runtime and each shot's duration, with model clip lengths shown separately. For a phone or computer on the same local network, start a read-only share and copy its link from **LAN sharing** on the host's local dashboard. Newly registered images, video, and audio are shared on the same link by default. Choose which existing files to include, and refresh the page for current content. Stopping the server revokes the link. [LAN sharing](mv-script/references/project-dashboard.md#share-a-read-only-lan-preview)

## Visual assets

You can start with a clear photograph, an illustration, or partial views and add materials as you go. Once the script is settled, identify the three-view character sheets, separate face close-ups, key props, and scene images the shots will need. Adopt usable references and create the missing images required by the script.

```text
Create a front, side, and back character sheet from this reference. Preserve the visible face design, hair, outfit, colors, and accessories. Identify unseen details as creative additions.

Create an unoccupied background from this scene reference, preserving its visible layout, materials, and lighting. Identify reconstructed occluded areas.

Use the selected character sheet and background as image references for the storyboard.
```

Character sheets preserve visible anchors while treating unseen views as proposed design, not recovered facts. Background requests can retain the original setting, develop a new one from its style, or create requested camera and lighting variants. Generated files, reference roles, selected versions, and creative additions are recorded under `assets/characters/`, `assets/scenes/`, and `assets/index.md`. Later storyboard calls pass the actual selected images to the image tool.

[Visual asset workflow](mv-script/references/visual-assets.md)

## Storyboard images

After a shot table is confirmed, ask for storyboard images. You can also explicitly authorize a current draft directly. Generate individual shots or multi-panel pages, preserving character appearance, wardrobe, props, spatial direction, and the shot IDs. Panel count follows the content and does not require a nine-panel grid.

```text
Generate storyboard images from this shot table. Keep the character and scene details consistent, group shots by scene, and provide the actual images with a shot index.
```

The workflow calls an available image tool, inspects the results, and saves real image files under the project's `storyboard_images/` directory. It does not stop at prompts or placeholder cards. A full set is completed when requested, while preview requests stay limited to the requested scope. If no image tool is available, that limitation is reported. See the [image workflow](mv-script/references/storyboard-images.md). Only necessary text and image references are supplied to the image tool; full audio or video files are not additionally uploaded.

## Still-frame edit

Place individual storyboard frames on a timeline with the target song to review shot lengths, cuts, and pauses. For complex sequences, use existing footage and layers to test motion timing and occlusion locally. Record adopted changes in the shot timeline for the prompt and handoff stages. [Preview editing workflow](mv-script/references/still-frame-edit.md)

## Host capabilities and audio analysis

The skill uses the host's built-in media understanding, image, editing, and file capabilities. The available capabilities determine which parts of the workflow can be verified.

For songs, put each lyric line, its timing evidence, and concurrent energy changes on one timeline. Use supplied timed lyrics or the host's audio understanding, if available. Record measured values only when the host provides them, and use qualitative listening observations where appropriate. [Audio and lyric analysis](mv-script/references/audio-lyrics-analysis.md)

## 《催眠》 MV short-cut case study

### Adapting the reference structure

The short cut uses the updated version of 《催眠》 from start to finish at its original speed. Its eight sections follow the reference through a lit arcade, a night drive, a red stage, a moment of levitation and eye contact, a confrontation, a green tunnel, and a city finale. The arcade and driving sequences use fewer shots to leave time for the character to approach the stage and for the full turn and arm extension in the tunnel. Her smile in the opening close-up returns in the finale after the confrontation.

In section 5, from 00:29.00 to 00:55.12, the protagonist rises from her chair and glides toward the stage. The singer reaches out, and the two hold each other's gaze. At 00:48.00, the edit moves from their faces to streaking lights inside the car, then to the driver's smile behind sunglasses and a rush of red and gold lights. That sequence follows the reference at approximately 02:25 to 02:30. The edit returns to the red hall at 00:55.12 as the encounter is interrupted.

### Selecting visual assets

| Asset | Purpose |
| --- | --- |
| C01 protagonist | The front, side, and back views guide proportions and red-and-black wardrobe. The supplied front-facing photo anchors her identity, with additional angles for comparison. The character state sheet tracks her sunglasses, collar, and abrasion. |
| P01 personal items and V01 silver convertible | The item references track sunglasses, gloves, and wardrobe details. The silver exterior and black interior carry through the roadside, driving, and return shots. |
| E03 red hall and E04 green tunnel | The hall reference establishes the layout of the curtains, tables, chairs, and stage. The tunnel reference establishes the overhead lights, arch depth, and red-orange highlights. |

| E03 red hall, stage and reverse views | E04 green tunnel, base and effect lighting |
| --- | --- |
| ![The red hall from the stage and audience sides](docs/images/cuimian/red-hall.jpg) | ![The green tunnel with and without red-orange highlights](docs/images/cuimian/green-tunnel.jpg) |

### Storyboard and still-frame edit

| Shot | Time in the full edit | Action and cut |
| --- | --- | --- |
| S05.05 | 00:44.32 to 00:48.00 | Hold on the two characters' gaze in profile before cutting to the lights inside the car. |
| S05.06 | 00:48.00 to 00:50.44 | Start the return to the night drive with light trails seen from inside the car. |
| S07.02 | 01:11.52 to 01:20.56 | Give the turn, arm extension, cross-step, and weight shift 9.04 seconds in one medium-wide shot. |
| S08.03 to S08.04 | 01:33.40 to 01:40.60 | Cut on the same reaching gesture from a close view to a low-angle full-body shot at 01:37.20. |

The storyboard reuses panels where the composition still fits and adds frames for the short cut. Section 5 has two storyboard pages and a 26.12-second still-frame preview. The full-song revision expands the city finale to six shots while keeping the earlier shot order and the original-speed audio. The revised edit has 34 shots and 33 cuts, with 2,705 frames at 25 fps (108.20 seconds) against 108.191625 seconds of audio.

![Four storyboard panels covering S05.05 to S05.08](docs/images/cuimian/stage-to-night-drive.jpg)

*Read left to right, top to bottom. The cut moves from eye contact in the red hall to the car's light trails, the smile behind sunglasses, and the red and gold light array.*

### Preparing the generation handoff

The handoff package contains a shot execution table, per-shot prompts, input order, and the actual reference files. For S07.02, the 9.04-second excerpt from 01:11.52 to 01:20.56 starts at zero in the clip's WAV file.

![Four storyboard panels covering S06.05 and S07.01 to S07.03](docs/images/cuimian/tunnel-storyboard.jpg)

*The lower-left panel shows S07.02 at the arm extension and cross-step.*

| Input | Role |
| --- | --- |
| Image 1 | The supplied front-facing photo anchors the protagonist's face. |
| Images 2, 3, and 4 | Show the opening pose, the arm extension and cross-step, and the return to a forward-facing stance. |
| Video 1 | Provides the shoulder-led turn and arm extension as motion reference. |
| Audio 1 | Contains the excerpt for this shot at its original speed. |

The Wan3 PE prompt calls for a continuous medium-wide shot with a gentle lateral camera move and room for the hands and feet. The shifted tie, absent sunglasses, and dry abrasion carry through the shot. The still-frame preview, execution table, and input package are complete. Performance, motion continuity, and lip sync remain to be checked on generated footage.

## Validation

```sh
python3 -m pip install -r requirements-dev.txt
python3 validation/check_package.py
python3 validation/test_inspect_media.py
```

Repository checks cover configuration, relative references, and the separate media diagnostics tool. The 《催眠》 case study records the checks performed on its still-frame edit and handoff package. [Validation](docs/validation.md)

The installable skill is the inner `mv-script/` directory. Repository documentation and development checks remain outside it. Generated media and local reports containing workstation paths are excluded from version control.
