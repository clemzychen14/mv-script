# Reference structure and rhythm

## Default use

When the user supplies a reference video, use its structure and rhythm as the starting point for the new MV. This applies to full references and excerpts. Follow a narrower user request for art direction or selected shots, and honor a separately specified structure. Develop characters, events, settings, and motifs for the target project. Different proposals can share the same structural pattern.

For an explicitly specified shot order or shot-by-shot adaptation, follow [Storyboard format](storyboard-format.md) to map source shots to the edit. Mark footage reuse, character replacement, compositing, and new generation. Start with shots whose reference scope is settled.

## Map the reference from evidence

Describe how sections are ordered, alternate, recur, and turn. Locate shifts between performance and narrative, when characters begin to act, information reveals, the visual climax, and the ending. Look for the reference's actual organizing pattern, including sustained slow pacing, loops, or an anticlimax.

Record editing rhythm and movement within shots separately. Identify changes in shot length, dense and sparse passages, preparation and execution of actions, reactions and pauses, and the return of motifs. A long take can feel busy because of performance, camera movement, or action within the frame.

Use accessible footage, continuous frames, or verified cuts as timing evidence. Record the coverage of sparse samples and inspect key ranges more closely when possible. Mark pacing judgments as pending when footage is unavailable. User descriptions can support a provisional structure.

Separate observed actions and holds from interpretations of emotion. An observed pause may suggest mounting tension. Attribute cuts to musical accents or vocal entries only when the reference audio supports that reading.

| Reference section and location | Section function or action relationship | Evidence of cutting and in-shot rhythm | Emotional reading and confidence | Target song section | What carries over and what changes |
| --- | --- | --- | --- | --- | --- |
| Source ID and verified time or section order | Setup, alternation, repetition, or turning point | Verified changes and pending measurements | Basis and uncertainty | Target placement and evidence | Adopted pattern, change, and reason |

Use a concise structural map. A concept proposal only needs enough detail to make the reference structure intelligible.

## Build a candidate cut list

Use a reliable existing shot list or the host's cut detection when available. PySceneDetect is optional. If `scenedetect` is already available and can read the video, it can export candidate cuts. Otherwise, continue from accessible footage, continuous frames, or stills and state the coverage.

Use `detect-adaptive` to screen for hard cuts. For fast montage, a detection minimum of `0.25s` is a starting point. Adjust it after checking the actual shots and false positives, and inspect nearby frames for faster cuts. Use a readable project file and write outputs to a new detection folder inside the project. For long sources, export the CSV first and sample images only where needed.

```sh
scenedetect -i "reference.mp4" -o "analysis/shot_detection/v01" \
  detect-adaptive --min-scene-len 0.25s list-scenes --skip-cuts save-images
```

Keep the original CSV and record the source, analyzed range, detector version, and settings. If analyzing a copy of an excerpt, record its offset within the source. Mark source in/out points, candidate or verified status, and representative frames as needed. Check frame numbering and boundary conventions before converting the CSV to an edit timeline. In 0.7.4, `End Frame` includes the final frame and `End Timecode` identifies the next shot's start or the end of the source. Review neighboring frames or playback around fast cuts, flashes, whip pans, and dissolves. Add missed cuts and document corrections. Use representative frames for composition and continuous footage for acting and camera movement.

Use the reviewed shot list to measure shot lengths, cut density, and holds over verified ranges. Mark unreviewed cuts as candidates. Add the useful details to the reference map and use audible evidence to assess beats, vocal entries, or music synchronization.

[PySceneDetect CLI documentation](https://www.scenedetect.com/docs/latest/cli.html)

## Map to the target song

If both use the same song, verify edit version, playback rate, and origin before carrying section and rhythm anchors across. Matching titles or total durations alone leave synchronization unverified.

For a different song or duration, carry over the reference's order, section functions, changes in density, action beats, and the relationships between holds and climaxes. Assign new times from actual changes in the target song. Uniform scaling can distort holds, actions, and climaxes. Explain how additions or compression preserve the organizing logic.

If the target track is unavailable, build a provisional section order from the reference and record its source. Keep target BPM, sections, and synchronization pending. Label exact target timings as design times until verified.

Translate actions, such as preparation, pause, execution, and reaction, into actions appropriate to the new story. Reinterpret motifs and emotions in the same way. Follow the scope when the user explicitly specifies actions or shot correspondence.

## Multiple references

Use the nominated main reference for the structure and the others for local pacing or art direction. If none is nominated and the references fit together, identify the structural reference and the others' roles. Ask about priority when conflicting structures would change the edit.

## Carry the mapping into deliverables

State the inherited structure, pacing, and major changes in the proposals. Keep reference sections in the script outline and important time anchors in storyboard editing or production notes. Check section order, changing density, action beats, holds, and ending against the adopted reference. Protect explicitly requested passages during revisions.
