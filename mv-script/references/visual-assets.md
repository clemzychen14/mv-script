# Adopt character, prop, and environment assets

## Establish the animation style at kickoff

Use a user-specified style, approved test image, or representative source frame. Record the role of each reference. Identify which image sets the overall look and which images establish identity, motion, or composition. Proceed directly when the project already has sufficient style anchors.

If the look is still open, gather representative character and environment images or make a small number of asset tests. Prioritize differences that affect many shots.

| Method | What to compare |
| --- | --- |
| Reference comparison page | Put candidate source frames, illustrations, or tests side by side. Mark the desired linework, proportions, lighting, and texture |
| Character and prop studies | Check contour, facial features, proportions, color, shading, and surface treatment using a close-up, full-body view, or key prop |
| Environment and composite test | Test a representative wide shot or a character in an environment. Check linework, detail density, light direction, edges, and depth. Test a crowd, animal, or effect if it is central to the look |

Compare candidates at similar character positions, camera setups, and lighting where practical. Present options in the first round if a decision is needed. Adopt an already chosen look or establish one within the user's authorization. Start batch generation after the style is approved.

Record approved images and versions, rendering approach, contours and proportions, palette, shading, texture, and background detail in the existing guide or `reference_style_bible.md`. For a mix of animation, live action, or rendering styles, record per-layer style, edges, lighting, scale, and occlusion. Check a representative composite. Link the references from `assets/index.md` for assets, storyboards, and video prompts. If the look changes, verify a representative image before updating affected assets and shots.

## Check style consistency during generation

For every animation image call, supply the approved anchor for the relevant layer and distinguish its role from identity, action, or composition references. For consecutive shots, use an accepted nearby image when useful. Use a close or wide reference appropriate to the angle. Organize large batches by scene or layer and verify a representative image before continuing. Keep the adopted style version consistent across batches.

Inspect every output, including each view in turnarounds, costume pages, or environment sheets. Compare at a similar display scale with the approved anchor. Check edges and linework, proportions, color blocks and shadows, texture, and background detail. Compare with adopted neighboring shots and allow for justified differences in lighting, shot size, or depth. Apply this review within the same batch and even when prompts are identical.

If one image or panel drifts, identify the concrete difference, such as thicker edges or soft gradients replacing flat color. Edit the affected image with the approved reference and retain its correct identity, action, camera position, and layer relationships. If several outputs drift the same way, revise the shared reference set or description and validate one representative image first. Recheck repaired images against the anchor and neighbors. Mark outstanding fixes in the index and use validated versions for official storyboards and the generation handoff.

## Turn the script into an asset list

Inventory recurring or visible characters, costumes, key props, and settings by scene in the adopted script. Use scene IDs until shot numbers exist, then add the shot mapping. Keep a stable ID for the same character, object, or environment. Use states or versions for costume changes, prop changes, and lighting variants.

| Asset | What to verify |
| --- | --- |
| Characters | Separate facial close-up and front, side, and back views for major characters. Record identity reference, hair, clothes, accessories, and scene changes |
| Props | Objects that recur, receive a close-up, or affect action. Record shape, material, scale, handling, and story state |
| Environments | Reference or background for key locations. Record access points, fixed objects, character positions, orientation, and lighting |

For each edited image, update its [revision group and history links](project-dashboard.md#track-image-revisions) before adding it to the next batch. Record which earlier image informed the edit in the history notes. Keep a production link only while that image remains an input or approved reference.

In `assets/index.md`, record scene or shot IDs, original references, adopted files and versions, locked traits, creative additions, and status. Use Adopted, Draft, Needed, or Needs revision, localized to the project language. Prefer fitting existing assets, combine redundant views where they do not affect shots, and fill script-critical gaps. Gather decisions about key designs for one approval round. Proceed with authorized assets and scope unresolved choices to the affected shots.

## Inputs and scope

Start from a readable photo, illustration, half-body view, detail crop, or several partial references. Text alone can support an original design with its additions clearly identified. Expand references as the project proceeds.

For a full pre-production or complete asset request, fill the script's asset list. For an analysis, script, storyboard, or individual asset request, follow that scope. Make only the requested characters or backgrounds for a narrow request and complete an authorized set without repeated individual approvals. Keep previews scoped. Ask about identity, reference ownership, or core design ambiguity only when it changes the result. Label reasonable creative completions.

## Image tools and files

View the actual reference images and identify identity, wardrobe, layout, lighting, or style roles. Preserve original files and save generated images under separate names. Distinguish the references, edit target, and adopted outputs and attach actual images through the supported tool interface.

Use the host's available image generation or editing and any applicable companion image skill. If image tools are unavailable, deliver the design description and mark actual images as pending. Image generation may be hosted. Submit only the necessary text and image references. Keep audio, video, and external services requiring additional credentials outside a default image call. A requested asset calls for a real image when the tool can create it.

## Character sheets

Distinguish the same person, alternate costumes, and distinct characters. Keep uncertain identities separate. Where references conflict, follow the user's identity and appearance anchors. Leave sensitive attributes outside appearance inference. During a preservation request, retain the original face, clothing, and drawing style.

Summarize visible facts, locked traits, and authored details. Keep hair, facial shape, build, tailoring, colors, and accessories recognizable across views. Treat created back views, footwear, and occluded areas as proposed design.

For a full turnaround, default to a legible full-body front, side, and back sheet. Use the requested crop, view, outfit, or expression for narrower requests. Keep consistent scale, pose, identity, and wardrobe across views. Specify character left and right for asymmetries. Save the facial close-up separately and use the same identity reference to verify eyes, brow, facial outline, hairline, and distinctive traits. Reuse a suitable existing close-up.

Use a simple background with unobstructed views, including head and footwear. Put detailed notes outside the image and use short view labels. Consistent drawn proportions remain a design goal. Exact dimensions or 3D consistency need separate verification.

## Key props

Adopt or generate independently usable prop images as needed. When a character handles a prop, document relative size, orientation, and points of contact. Track state changes, such as opening, breaking, or changing hands, with scenes and continuity of shape and materials.

## Environments and clean backgrounds

Identify whether the request calls for a clean plate, a redesigned setting from a reference, or alternative camera angles or lighting in the same space. If the user simply asks for a background from an image, start with an empty version that preserves visible spatial and visual features. Label reconstructed areas.

Extract the layout, access points, fixed objects, materials, colors, light, and view. Preserve specified windows, doors, stairs, road direction, and architectural details. Identify walls, floors, or objects reconstructed behind the foreground as authored additions.

Build usable backgrounds for shot composition, with space for blocking, clear depth, and landmarks where needed. Keep clean plates free of characters, captions, and character-sheet panels. Collect several angles only when the requested environment sheet needs them. For time-of-day or angle variants, preserve fixed spatial and prop relationships and note adopted positions. Treat a new layout inspired by lighting and materials as a new design.

## Inspect and version

Inspect actual outputs. For characters, verify identifying details, clothes, accessories, asymmetries, proportions, and full views. For backgrounds, check structure, orientation, fixed objects, light, color, unwanted figures, and unwanted text. Verify 3D consistency or later shot identity separately when relevant.

Correct the affected view, character, or region and preserve adopted content. Limit targeted retries for the same issue to two, then record the remaining issue and completed coverage. Preserve original images and mark drafts as adopted only with actual approval.

## Save and use in storyboards

Use the selected location or `assets/characters/`, `assets/props/`, and `assets/scenes/` under the project root. Include IDs and versions in filenames, for example `C01_sheet_v01.png`, `C01_face_v01.png`, `P01_closed_v01.png`, and `E01_background_v01.png`. Copy or move the image files into the project folder.

Record source roles, actual paths, IDs, versions, visible anchors, creative completions, verification, and approval status in `assets/index.md`. Link the relevant version of `character_bible.md` or `scene_bible.md`. Create only needed files and keep final image descriptions for reuse and revision.

Reference adopted asset IDs and states in written storyboards and attach the actual images to image calls. Use turnarounds for build and wardrobe, close-ups for identity, props for states, and background images for space and light. Include the appropriate style anchor for animated shots. Vary pose, expression, and camera where the shot calls for it while preserving locked features. After an asset revision, recheck affected shots and synchronize their storyboard images and previews.

Deliver the actual images, project paths, and relevant design completion notes.
