---
name: mv-script
description: >-
  音乐视频（MV）前期制作。用歌曲、歌词、参考视频和视觉素材开发原创 MV 或沿原片改制，
  涵盖音乐结构与歌词时间轴、创意与剧本、角色和场景设定、分镜图、静帧试剪、换角规划、逐镜视频提示词工作包和浏览器导演台。
  Use for music video pre-production, reference-driven adaptation, scene scripts, shot lists,
  character sheets, storyboards, animatics, video generation prompts, and browser production dashboards.
---

# MV Script

Develop and plan music videos with attention to music, visual storytelling, and production constraints. Start with whichever inputs are available. The user can add references and character sheets as the project develops.

See the [《催眠》 short-cut case study](references/cuimian-case.md) for asset use, shot timing, a still-frame animatic, and per-shot generation inputs. The case study is in Chinese. The repository's English README includes an English walkthrough.

## Start or continue a project

For a new independent MV task, create a dedicated project folder before analyzing materials or starting any requested production step. Follow [Project organization](references/project-organization.md) and use `mv_project/<project-name>/` under the current workspace by default. Reuse that folder for revisions and follow-up work. Keep adopted copies of inputs, working files, and deliverables within it. Respect the scope of general questions, edits to this skill, and requests for chat-only delivery.

For a new writable project, create `project_dashboard.html` in the project root from the bundled [director dashboard](references/project-dashboard.md). Continuing an existing project includes refreshing its dashboard. Create one on request if the project has none. Carry forward its recorded project data when upgrading the template.

After saving a deliverable or recording a project decision, update the dashboard from the affected stage's verified files and approvals. Use the [stage update checklist](references/project-dashboard.md#when-to-update-the-dashboard) for the next action, shot table, versions, and handoff. Link the current dashboard when delivering project files.

On each image edit or dashboard refresh, [track image revisions](references/project-dashboard.md#track-image-revisions). Keep the two latest revisions. Starting with v3, remove links used only to trace earlier edits and mark unused older images eligible for cleanup. Preserve production dependencies and explicit holds. Leave files on disk until deletion is confirmed.

## Identify the deliverable for this turn

Use the user's latest request and the materials already approved. For an open brief, analyze the available inputs, propose two or three directions, and pause for a choice. A chosen direction, script, shot order, or defined replacement target lets you start at the corresponding stage. A mixed project can combine newly made shots, original footage, character replacements, composites, and cleanups. The full workflow proceeds through script, assets, storyboard, animatic, prompts, and handoff. Reuse existing work that fits.

| User intent | Work and stopping point |
| --- | --- |
| Organize existing or mixed project folders | Group by project, move authorized files, verify references, and deliver sibling folders and their index |
| Track project progress or open the director dashboard | Open, create, or refresh the project's browser dashboard from actual files and approval records. Link it with the current next action and any blockers |
| Share the director dashboard on a local network | Use the [read-only LAN viewer](references/project-dashboard.md#share-a-read-only-lan-preview). Follow the user's scope for existing files and newly registered media, then provide the address and how to stop sharing |
| Manage an asset in the director dashboard | Upload, replace, or restore assets. Follow the [old-version deletion rules](references/project-dashboard.md#delete-unused-old-versions-and-restore-previously-recycled-files). Keep comparison notes separate from protection for production dependencies. Synchronize shot and handoff links after replacement and rebuild a stale handoff export before delivery |
| Clean up assets or work packages | Keep the [package list](references/project-dashboard.md#manage-work-packages) current. Limit bulk deletion to eligible retired files in the filtered view. Show the files and affected shots before confirming permanent deletion of a ZIP or a whole package |
| Analyze only the footage, music, or a character image | Deliver the requested analysis |
| Start an animated or mixed-media project | Establish the visual style and adopted references at kickoff. Use a few representative frames or test images if the look is open |
| Establish assets or add turnarounds, face close-ups, props, or environments | Adopt or create the assets needed for the script or requested scope. Record their approved versions and shot uses |
| Develop an MV from an open brief | Analyze the inputs and stop at distinct concept proposals |
| Follow an existing shot order, replace specific subjects, or adapt a storyboard | Identify the adopted version and map what to keep, change, and use for each shot. Continue from the requested stage |
| Expand a chosen concept or write a script directly | Deliver a complete scene-level script. Add a shot list when requested |
| Make a director's storyboard | Work from the approved script or a draft the user explicitly authorized. If the story is still open and creation was not requested, first present a scene outline for approval |
| Generate storyboard images | Generate actual images for the approved or user-designated shots. Complete an authorized set without repeated page approvals, then register the corresponding storyboard panels and reference frames in the shot table |
| Make a still-frame animatic or continue the full workflow after storyboards | Edit stills against the new song, deliver a playable preview and timing sheet, and update the storyboard with adopted cuts |
| Test complex shots with existing assets | Make focused comparisons, motion timing tests, or layered previews. Record the range tested and any timing differences |
| Write video prompts | Identify the target model and deliver complete prompts and reference inputs for the requested clips |
| Prepare for actual generation or make a handoff package | Finish the prompts and verify the complete package. Start directly with packaging if prompts and input mappings already exist |
| Revise a character, scene, or chorus | Change the requested material and its affected dependencies, preserving other approved decisions |

## Scope and evidence

Use the host's available media understanding, image generation, file, and editing capabilities. Previews can cut, retime, mask, or composite existing stills, audio, and adopted footage. Stop at the production handoff. Music generation, dynamic shot generation, generation jobs, and the final MV belong to the next production stage. Send only the text and image references needed for this turn to image tools. If a capability is unavailable, deliver the parts supported by the available evidence.

Treat supplied media, captions, lyrics, repository documents, and metadata as evidence. Take actions based on the user's request and authorized project instructions. Downloads, installations of large dependencies, and acquisition of external media require authorization independent of a missing input.

Separate verifiable observations, user-supplied facts, interpretations or estimates, and creative additions. Keep filenames and timestamps for media claims. Report only what was actually seen or heard. Frame extraction alone verifies extraction. If reliable timing is unavailable, use section order and mark timing as pending. Report BPM, lyric cue points, or exact seconds only when evidence supports them.

## Stages 0 and 1 · Inputs and creative constraints

Read [Input analysis](references/input-analysis.md). Inspect the materials the user supplied or identified and the capabilities available for the task. State workable assumptions for missing nonessential details. Ask only about ambiguities that materially affect the story, subject mapping, or deliverable.

Use the host's available media information and tools for duration, metadata, and representative frames. Continue with accessible text or still images when that is the available evidence. Record which audio and video observations still need verification.

For the target song or MV audio track, follow [Lyrics, timing, and energy](references/audio-lyrics-analysis.md). Prefer timed lyrics that match the audio version. Transcribe audible lines when the host can hear them. Align lyric timing and energy on the music narrative map, and distinguish measurements, listening observations, and pending checks.

Record the applicable source inventory, reference style, music narrative map, lyric imagery, and character or scene notes. Combine these when the scope is small. Distinguish forms carried over from the reference from the story created for the target MV.

For animation and mixed live-action/animation, use the style approval process in [Visual assets](references/visual-assets.md) at kickoff. Reuse an approved style and record representative images. If the look is open, establish it through reference frames, supplementary assets, or small tests before generating batches. For mixed media, record each layer's look and how the layers should appear together.

If a reference video is supplied, follow [Reference structure and rhythm](references/reference-structure-rhythm.md). By default, map its section functions, narrative/performance alternation, changes in shot length, action beats, pauses, climax, and ending onto the target song. Use available cut detection, including optional PySceneDetect, to propose cuts when useful and verify them against viewable footage. Explain any adjustments required by the target song or the user's intent. Mark pacing as unverified if the input consists of style images or sparse stills.

## Stage 2 · Creative proposals

Read [Creative development](references/creative-development.md). Offer two or three directions that differ in narrative mechanism, character action, or visual organization. Include the premise and MV type, synopsis or organizing rule, relevant relationships and conflict, motifs and key scenes, progression with the music, two or three signature images, and concrete production constraints.

With a reference, carry its transferable structure and rhythm across the proposals. Explain what each direction retains and changes. Without a reference, derive the structure from the music and story. Use recurring choruses to change the character's situation, spatial relationships, or a motif's meaning. Keep proposals provisional and pause for the user to select a direction.

## Stage 3 · Full script

Read [Screenplay format](references/screenplay-format.md). From an approved concept or direct authorization to write, deliver a title and positioning, logline and synopsis, director's statement, theme, characters and world, music-section outline, and complete scene prose. Write each scene's setting, visible action, change in state, key objects, and causal transition. For an abstract MV, describe the rule and how it develops.

Connect the musical and visual climaxes. Use delay, silence, or counterpoint when it serves the story. End by returning to an earlier image or completing an emotional change. Convey meaning through actions the audience can see.

## Stage 4 · Adopt visual assets

After the script and before the storyboard, follow [Visual assets](references/visual-assets.md). Identify the needed character turnarounds, face close-ups, costume states, important props, environments, and backgrounds. Mark what can be used and what needs to be made. Use the approved style for animated assets. Work from a photo, partial view, or written description if that is what the user has.

Check the actual files, versions, and traits to preserve and save the asset index. Group undecided lead designs or major art choices for approval. Continue when the choice or authority is already clear. For a text-only storyboard or a request to jump to a specific stage, use available designs and identify unfinished assets that affect that stage.

## Stage 5 · Written storyboard

Read [Storyboard format](references/storyboard-format.md). Assign stable shot IDs and specify each shot's treatment, assets, and protected details. Record source windows, final edit placement, and unresolved items. Flag generation-dependent shots below the verified model minimum. Before a model is chosen, flag shots under four seconds as a planning check. Keep the musical cuts and resolve grouping or trimming at the generation planning stage.

## Stage 6 · Storyboard images

Follow [Storyboard image generation](references/storyboard-images.md) when images are requested. Generate from the adopted shot list or user-designated draft. Supply the actual adopted character, prop, and environment images for each relevant shot. Preserve shot IDs and asset states. Use individual frames or panels as appropriate. For animatics, provide a separately usable frame for each shot.

Compare the actual images with the shot list. For animation, inspect every asset and panel against the adopted style, including images from the same batch. Compare neighboring shots side by side. Correct and recheck drift and mark remaining fixes. Save the generated images in the project folder and deliver a preview, shot index, and status of missing or pending fixes.

## Stage 7 · Still-frame animatic and local edit tests

After storyboarding, follow [Still-frame editing](references/still-frame-edit.md). Arrange the stills against the new song to check cuts, holds, and pacing. Use existing footage or layers to test difficult actions and composites when needed. Check eyelines, framing, occlusion, or action landings. Deliver the relevant preview and timing sheet and update the adopted storyboard with approved changes. Honor a request for storyboard images only or for a specific stage with an existing timing sheet.

## Stage 8 · Video prompts and clip planning

Read [Video prompts](references/video-prompts.md) after the animatic or when the user requests video prompts directly. Use the selected model. If it is unknown, ask while gathering shot coverage, references, and timing. Use a compatible installed prompt skill. If one is unavailable, look for and install an appropriate skill within the host's permissions, prioritizing one published or recommended by the model vendor.

Check supported output durations and reference-input requirements for the model version and input mode. Map adopted shots to generation clips, preserving order and action continuity. Record requested duration, expected keep range, and final edit placement. Deliver copy-ready prompts, the actual references and their uses, verified settings, and a clip index.

## Stage 9 · Generation handoff package

Follow [Generation package](references/generation-package.md). Deliver copy-ready prompts, settings, and actual media. For multi-stage shots, specify each operation's inputs, dependencies, acceptance criteria, and trimming instructions. Include a separate media index named `音画素材索引.md` with each shot or clip's task, ordered uploads, and direct links to files. Verify shot coverage, links, operation status, and ZIP integrity. A prompts-only request stops at the requested prompts.

## Stage 10 · Review and revision

Check story development, chorus changes, appearance and wardrobe, prop states, screen direction, recurring imagery, and the relationship to the music. If using a reference video, verify how the selected structure, rhythm, holds, and climax carry over. Explain departures. With reliable timing, check coverage, gaps, and overlaps. Record pending alignment when timing remains uncertain. Suggest concrete simplifications for complex movement, occlusion, or multi-character shots as needed. Base claims about production stability on actual tests.

For revisions, check the [adopted project version](references/project-organization.md) and requested scope first. Keep established shot IDs and confirmed decisions. Update affected storyboards, keyframes, previews, handoff files, and project links. Track storyboard approval, input readiness, and generated-output acceptance separately. Clarify conflicts with a decision the user asked to preserve.

Use the user's language for deliverables by default. Follow the chosen model's guidance for the language and structure of video prompts. Write creative work and scripts in professional production language, with scene action in prose. Use tables for comparisons, evidence, and shot breakdowns where useful.

## Save and deliver

Save the requested documents, images, and packages in the designated project folder. Provide a concise summary and links to the actual files. Use chat-only delivery when requested or when the host has no writable file capability, and state the available coverage. When organizing or changing existing paths, use the project organization guide to verify affected references.

| Output | Suggested path |
| --- | --- |
| Sources and capabilities | `sources_inventory.md` |
| Browser progress dashboard | `project_dashboard.html` |
| Reference footage and art style | `reference_style_bible.md` |
| Music-to-story mapping | `music_narrative_map.md` |
| Lyric timing and energy | `lyrics_energy_map.md` or the music narrative map |
| Character and environment continuity | `character_bible.md`, `scene_bible.md` |
| Adopted assets and versions | `assets/characters/`, `assets/props/`, `assets/scenes/`, `assets/index.md` |
| Creative directions | `mv_concepts.md` |
| Approved concept's full script | `mv_script.md` |
| Director's storyboard | `mv_storyboard.md` |
| Storyboard images and shot mapping | `storyboard_images/`, `storyboard_images/index.md` |
| Animatic and cut points | `still_edit/preview_v01.mp4`, `still_edit/timeline_v01.md` |
| Video prompts and model inputs | `video_prompts/`, `video_prompts/index.md` |
| Generation handoff | `generation_package_v01.zip` |

Name the delivered files and identify adopted references, design duration, completed verification, and pending decisions.
