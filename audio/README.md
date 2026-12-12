# Poem audio

Recited poems the owner supplied on Dec 12, 2026, cut into 20-second sections. Each clip starts at
the beginning of a line, is levelled to about -16 LUFS, mono, and fades out at its end.

- `index.csv`  one row per clip: id, poem, the work's name, the reciter where the source file
  named one, where the section starts in the source recording, and its length.
- `<id>.m4a`  the clips.
- `pick.py`  chooses the clip for a video and logs it in `used.csv`. Read its header.
- `used.csv`  date, tag, clip. Commit it with the day's other files so the rotation carries on.

Rules
- Voice only. Never add music, instruments or melodic tones around a clip.
- A clip is background sound. Do not transcribe, translate, quote or summarise the poem on screen
  or in a caption, and do not describe what it says. Captions stay as the README of each kit says.
- Do not name a reciter or poet anywhere unless `index.csv` gives the name.
- To add recordings the owner sends: cut 20-second mono sections that start on a line, level them
  the same way, add the files and their `index.csv` rows. To retire a clip, delete its row.
