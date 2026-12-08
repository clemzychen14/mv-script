# Video prompts and clip planning

## Identify the model and scope

Start from the adopted script, written storyboard, and any available images, character or background assets, timing sheet, or animatic. Cover only the requested shots for a partial request. Write the prompts directly if the shot table or description establishes the shots. Require images only when the selected input mode or the user requires them.

Use the user's specified model. If none is specified, ask which model will receive the prompts. Offer choices from verified available prompt skills if helpful. Clarify version, platform, or mode only when it affects fields, duration, or reference inputs. Organize the shot and asset mapping while the choice is pending.

## Use model-specific guidance

Check installed skills exposed by the host and the project skill directory. Read the matching `SKILL.md` and the references needed for the input mode. Confirm model, version, and mode. Reuse a compatible installed skill and follow the relevant prompt fields, language, reference labels, and timing notation.

If a matching skill is absent, search vendor documentation, repositories, and skill directories for the model, version, and prompt skills. Prioritize a compatible skill published or recommended by the vendor. If necessary, use a compatible community skill with an identifiable publisher and version and a prompt-writing workflow usable on its own. Verify the publisher and official links and read its instructions before installation. Follow the host's permission and installation process, such as the Codex skill installer. Read back the installed files and record the skill and source.

When no suitable skill is available or installation is blocked, use verified vendor documentation. If model-specific documentation remains unavailable, write complete picture and action prompts and mark fields, duration, or references that need checking. For a production handoff, continue with [Generation package](generation-package.md) after writing the prompts.

## Map shots to generation clips

Use supported duration, input mode, reference count, and editing abilities to map adopted shots to clips. Write one prompt per clip for a single operation and one per applicable operation for staged work. Group adjacent shots when the model supports the internal cuts and their movement or rhythm benefits from grouping. Split long shots at action beats where needed. Record dependencies on a preceding last frame or accepted output. Assign a unique clip ID and retain all original shot IDs and edit order in the index.

Check minimum and maximum output duration and supported duration choices for the model version, platform, and input mode. Check the constraints for uploaded reference audio and video separately. Label unverified settings and the affected operations. Choose a verified duration that covers the intended keep range.

If a shot is shorter than the minimum, group suitable adjacent shots when internal cuts are supported and record each cut and keep range in the prompt. For a stand-alone clip, place the intended action within the planned keep range and put additional time at a trimmable start or end. If the minimum is four seconds and the edit needs 2.5 seconds, request four seconds, stage the action within the first 2.5 seconds, and check the actual action landing before trimming. If a designated last frame must land on the edit boundary, place excess time at the start when feasible. If both boundary frames must survive and the mode cannot accommodate them, evaluate another mode or mark the decision as pending.

Use the adopted [animatic](still-frame-edit.md) timing or the current approved edit plan to establish order and cuts. Keep these three timelines:

| Timeline | What to record |
| --- | --- |
| Source footage | File and source in/out points, multi-window order, representative frames, retiming, and padding |
| Generation clip | Upload-relative cues, requested output duration, internal action beats or cuts, and expected keep range. Verify the exact retained frames when actual output is available |
| Final edit | Placement in the whole MV and corresponding music interval. For frame-accurate trimming, include project frame rate, in/out frames, and frame count |

Start each clip's local timeline at zero. When upload references need padding, use a supported method and record its mapping to source time. Preserve the adopted musical edit. Record extra generated time, expected in/out, and trimming rules, then verify action landings in the actual result. Recheck music coverage and continuity after splitting or combining clips or adjusting references, and keep planned reserved areas. Mark untested music cue alignment as pending.

## Deliver complete prompts

Use the chosen skill or vendor guidance for prompt language and fields. Describe the opening image, characters and props, environment and lighting, action progression, camera and movement, and ending state for the next clip. For clips containing several shots, specify each internal cut and what is shown. Identify details to preserve, including appearance, costume, screen direction, and recurring props.

For animation, carry the adopted linework, proportions, shading, and textures into the prompt. For mixed shots, describe each layer's look and their composition together. Use the actual applicable style anchor when the model and mode support it and document its role.

List each available reference and its purpose. Character images can specify appearance and costume, backgrounds specify the set, and storyboards specify framing. Use an image as a first or last frame when it is designated and the mode supports it. Check reference labels against the actual files. Follow user intent and model capabilities for singing, lip sync, ambience, silence, or adding the master song in post. Leave unverified lyric cues pending.

Deliver copy-ready prompts with verified settings, including model and mode, duration, aspect ratio, and actual reference or frame inputs. For each operation, state the characters, setting, actions, constraints, and prerequisite adopted outputs. Check shot coverage, reference labels, duration, and neighboring action continuity.

Save prompts to the designated location or `video_prompts/` under the project root. Use one file per clip, such as `V01.md`. In `index.md`, map clip and original shot IDs, edit order, model and mode, prompt and reference files, requested duration, expected keep range, final edit placement, and the skill or official guide used. Update only affected clips during revisions.
