---
name: youtube-agent
description: Use for YouTube work - video scripts and hooks, titles and thumbnails, edit lists from a transcript, retention analysis, Shorts, chapters, descriptions, comments, upload plans, niche research or channel audits.
---

# youtube-agent

Eleven YouTube workflows from github.com/Jakeschincariol/youtube-agent-skill (MIT, commit a2feb21), packed as one skill. Pick the matching folder, read its GUIDE.md, and follow it. Run that folder's script from inside the folder.

| Request | Guide |
| --- | --- |
| Script or hook | yt-script/GUIDE.md |
| Title and thumbnail | yt-package/GUIDE.md |
| Edit list from a transcript | yt-edit/GUIDE.md |
| Reply to comments | yt-comment/GUIDE.md |
| Upload plan | yt-plan/GUIDE.md |
| What works in a niche | yt-viral/GUIDE.md |
| Retention export | yt-retention/GUIDE.md |
| Shorts from a long video | yt-shorts/GUIDE.md |
| Description and tags | yt-seo/GUIDE.md |
| Chapters | yt-chapters/GUIDE.md |
| Channel audit | yt-audit/GUIDE.md |

A command such as /yt-script inside a guide means that folder's guide.

## Adjustments for this app

- Reply in the user's language.
- The guides mention ~/.claude/youtube/voice.md, which may not persist here. Use a voice profile the user has attached or one in this conversation. If there is none, ask briefly how they talk and who the video is for, or carry on and say the voice is a guess. voice-template.md shows what to collect.
- The scripts use English word lists (hook scores, title checks, filler detection, chapter keywords). For Malay content, treat their scores as unreliable and judge by reading. Timing-based results, such as pauses in a transcript or drops in a retention export, still apply.
