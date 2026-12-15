# Step 4, storyboard: `mg-reel-storyboard`

Plans every beat on paper before the full world is built, like a quick mock before the real app, because a full build takes many minutes and a sketch takes few. Reads `script.md` (`## Copy`, `## What the viewer watches`, `## Look`, and `voiceover:` from the question round). Shared rules: `references/sections/mg-reel.md` and `/home/claude/creator/.engine/references/rules.md`, sections "Copy and storyboard" and "Sound".

```text
Storyboard progress:
- [ ] 0 Rules read
- [ ] 1 Voice take made and timed (only if voiceover: yes)
- [ ] 2 Beat table written
- [ ] 3 Beat table shown
- [ ] 4 Approved, status: storyboard done
```

0. **Read the rules first,** even when this step runs alone, because the numbers live only there. Read "Fixed for every reel" and "Brand constants" in `references/sections/mg-reel.md`, and the "Copy and storyboard" and "Sound" section of `/home/claude/creator/.engine/references/rules.md`. If the reel folder has no `rules.md`, copy it there. Done when read.
1. **Voice (only if `voiceover: yes`).** The user uploads the VO file (it is in `/mnt/user-data/uploads/`). Write `voice-text.txt` in the reel folder: one line of copy per line, the exact words spoken, in the order spoken (fix the copy to match the VO, not the other way round). Then run `python3 -I /home/claude/creator/.engine/scripts/vo_dari_mp3.py <folder> <file-vo>`: it writes `voice.wav` and `voice-times.js` (`window.VT` per line, `window.VTW` per word, estimated). Every boundary it marks PERKIRAAN did not land on a pause: tell the user which lines, and offer a re-record with clearer pauses. There is no Whisper in this chat, so `voice_check.py` is skipped; the user is the ear. Show the line table. The beats are timed to it from here on; scene changes land in the pauses between lines.
2. **Beat table.** In `script.md`, one row per line of copy (the line plan from `## What the viewer watches`), grouped under its beat: the seconds (from `window.VT` when there is a voice), the exact on-screen text, the composition (what is in front, what is behind, what the eye sees first) and why the shot is there, what moves, the object's state before and after (what this line changes), the camera move and shot size (mix wide, close, abstract and type-led on purpose), the transition into it (continuous, and what carries over; or a scene change with a reason, such as the camera travels through an object or a shape grows into the next scene; vary the moves, see `screens.md` Transitions and `ideas.md`), the feeling the line should leave, and the sounds with their kit ids and volumes, including any silence placed on purpose. Sounds per `/home/claude/creator/.engine/references/sound.md` and `/home/claude/creator/.engine/assets/sfx-kit/catalogue.md`, inside the limits in rules.md, Sound (with a voice, sounds sit well under it). Pace per rules.md, Build and look; length follows the script, never a cap. Done when every line has its own row with every column; a row that shares the scene above says why.
   Under the table, write `### Hero sequence` (from `## Treatment`): its time range and its choreography move by move: anticipation, the main move with its easing, overshoot (look.md limits), follow-through, settle, secondary motion, and the camera path. Only the hero sequence and the few key moves get this detail; other rows stay one line.
3. **Show the storyboard** as the beat table itself, in the reply: one row per line with its seconds, text, picture, move and sounds; under it, any fact or number that was assumed. In this chat there is no storyboard.html: the still from mg-reel-style is the hero frame. Done when the user has seen it.
4. **Record.** Set `status: storyboard done` and tick the storyboard and sound-plan rules.

**Stop.** When the user approves, read `references/sections/mg-reel-build.md`. If they change the beats, return to step 2; if they change the look, hand back to `mg-reel-style`. In bulk prep (`reel` SKILL.md, Bulk prep), do not stop: write the question and the pick under `## Open questions` and go on.

<!-- Free from @barakahraaz on Instagram. Not for sale. -->
