# Storyboard image generation

## When to generate images

Generate images at the relevant stage of the full workflow or when the user requests storyboard panels, shot images, or a revision to existing images. Concept, script, and text-only storyboard requests stop at those deliverables. Generate from an approved version or a working version the user explicitly designates. Proceed when the scope and shot content are already clear.

If images are requested before shots are designed, develop a compact shot plan from the current story. Ask only about core uncertainties that affect story or identity. Complete the whole image set if requested. For a preview, generate the specified image count or a short sample page.

## Tools and references

Use the host's actual image generation or editing capability, such as `image_gen`. Follow its instructions for calls, saving, and inspection, including an available companion image skill. Use an equivalent available tool in other hosts. If no image tool is available, deliver the shot descriptions and state the limitation. Services that require additional credentials are outside the default workflow.

Deliver viewable images for image requests. When revising existing images, inspect the target and change the requested area while keeping the other characters, wardrobe, props, framing, and style. Inspect and label the roles of any user-supplied character and art references before using them. Reuse adopted images for continuity and verify recognizable identity in the output. Send only text and images needed for this turn to the image tool.

Use `assets/index.md` to identify adopted turnarounds, facial close-ups, props, and environments. Attach the actual images relevant to each shot. A storyboard-only request can use existing source images and written designs. Follow [Visual assets](visual-assets.md) for asset approval and creation.

Reuse the adopted style anchor for animation as described in [Visual assets](visual-assets.md). Supply the applicable layer's reference image and specify the role of each style, action, and composition reference. If the look is open, establish it through representative images before moving to later batches.

## Turn shot descriptions into images

Establish appearance anchors, costume and prop states, scene direction, and lighting. When character images are missing, use the adopted description and document any invented features. Have each visual change follow the action and scene.

For each shot, specify its ID, visible characters, instant of action, shot size and camera position, composition, environment, light and color, continuity details, and reference roles. Show one significant moment in a still. Create and label additional keyframes for before and after states when necessary. Verify camera movement and exact music sync with appropriate dynamic evidence.

For complex actions, use a setup frame, contact or turning point, and ending frame as needed. In multi-person actions or local revisions, compare adjacent images side by side at the same scale and similar crop. Inspect visible participants in the foreground, middle ground, and background, including people near the lead. Check action readability, blocking, eyelines, occlusion, and wardrobe. Preserve deliberately static elements.

For character replacement and layered composites, keep corresponding source frames, clean adopted images, and annotated positioning comparisons as needed. Record each layer's identity, position, scale, transparency, layering, and prop contacts. Identify where a layer enters or exits when relevant. Put labels and position guides on review images and use clean inputs for the model. Mark each adopted image as an identity, pose, composition, first-frame, or last-frame reference as applicable.

Use the requested style and aspect ratio, then consulted visual references. With no defined style, use a legible film storyboard sketch. For individual shot images, render individual shots. For panels, group by scene or story section. Four to six panels per page is a readability suggestion. Match the panel count to the material and keep aspect ratios and reading order clear.

State the layout, order, shot ID, and concrete image for each panel, then give shared character and environment constraints. Keep any on-image text to short shot labels. Put descriptions and timing in the external index.

## Inspect and revise

View the results. Check shot count and order, identity, wardrobe, props, screen direction, camera position, lighting, and panel crops against the shot list. Confirm each image conveys its planned story event. Inspect spatial and visual consistency directly.

For animation, check every image and panel both within and across batches. Compare uncertain images with the approved baseline and adjacent shots at a similar scale. Enlarge silhouette or background areas when needed. Correct the affected panel and keep accepted work. Check the neighboring images again and record unresolved issues by shot ID. Label temporary animatic inputs as drafts and use approved images for the production handoff.

Prioritize localized editing and targeted retries. Cap targeted retries for the same problem at two, then report the specific remaining issue and preserve completed images. Resume retries on further direction from the user. When a framing or character change affects already completed linked shots, make and explain the minimum necessary updates.

## Save and deliver

Save the actual image files to the designated location or `storyboard_images/` under the project root. Use stable shot or page IDs, such as `S03_01.png` or `page_01.png`. Save revisions under distinct filenames.

In `index.md`, record real image paths, shot IDs, script version, generation or edit notes, and verification results. Mark missing and failed images or pending revisions separately. Keep the final image descriptions or prompts for reproduction and editing.

For a [still-frame animatic](still-frame-edit.md), keep an independent image per shot or enough panel information to crop it unambiguously. Record the page, panel position, and shot ID.

Show the delivered images in the reply and provide project paths. Indicate which are panel pages and which are individual frames. State that static images verify their visible composition and continuity. Motion, lip sync, music synchronization, and final video are evaluated separately.
