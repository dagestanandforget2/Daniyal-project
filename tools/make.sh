#!/bin/bash
# make.sh PROJECT_DIR SECONDS OUT.mp4  -> build, sfx, render in 2 parallel halves, mux, contact sheet (PROJECT_DIR/sheet.jpg)
set -e
D=$(cd "$1" && pwd); T=$2; OUT=$3; mkdir -p "$(dirname "$OUT")"; F=$((T*30)); H=$((F/2)); TOOLS=$(cd "$(dirname "$0")" && pwd)
python3 $TOOLS/build.py $D
(cd $D && SFXT=$T python3 sfx.py)
python3 $TOOLS/render.py $D 0 $H $D/_a.mp4 > $D/_r1.log 2>&1 &
python3 $TOOLS/render.py $D $H $F $D/_b.mp4 > $D/_r2.log 2>&1 &
wait
printf "file '_a.mp4'\nfile '_b.mp4'\n" > $D/_list.txt
# Sound: the day's sound effects, with a recited-poem clip from audio/ laid under the whole video.
# audio/pick.py chooses the clip (the one used longest ago) and logs it in audio/used.csv; the id is
# kept in PROJECT_DIR/poem.txt so a re-render uses the same clip. POEM=off gives sound effects only.
ROOT=$(cd "$TOOLS/.." && pwd); CLIP=""
if [ "${POEM:-on}" != off ] && [ -f "$ROOT/audio/index.csv" ]; then
  if [ -s $D/poem.txt ]; then CLIP=$(python3 $ROOT/audio/pick.py "$(basename $D)" --clip "$(head -1 $D/poem.txt)"); else CLIP=$(python3 $ROOT/audio/pick.py "$(basename $D)"); fi
  echo "$CLIP" > $D/poem.txt
fi
if [ -n "$CLIP" ]; then
  FO=$(python3 -c "print($T-1.2)")
  ffmpeg -y -loglevel error -f concat -safe 0 -i $D/_list.txt -i $D/sfx.wav -i "$ROOT/audio/$CLIP.m4a" -filter_complex \
    "[1:a]aformat=sample_rates=44100:channel_layouts=stereo,volume=0.45,apad=whole_dur=$T[s];[2:a]atrim=0:$T,afade=t=out:st=$FO:d=1.2,aformat=sample_rates=44100:channel_layouts=stereo,apad=whole_dur=$T[p];[s][p]amix=inputs=2:normalize=0:duration=longest,alimiter=limit=0.94[a]" \
    -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 192k -t $T -movflags +faststart "$OUT"
  echo "POEM $CLIP"
else
  ffmpeg -y -loglevel error -f concat -safe 0 -i $D/_list.txt -i $D/sfx.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart "$OUT"
fi
if [ $(stat -c %s "$OUT") -gt 29000000 ]; then ffmpeg -y -loglevel error -i "$OUT" -c:v libx264 -crf 21 -preset medium -pix_fmt yuv420p -c:a copy -movflags +faststart $D/_s.mp4 && mv $D/_s.mp4 "$OUT"; fi
ffmpeg -y -loglevel error -i "$OUT" -vf "fps=10/$T,scale=216:384,tile=5x2" -frames:v 1 $D/sheet.jpg
rm -f $D/_a.mp4 $D/_b.mp4 $D/_list.txt
echo ALLDONE "$OUT"
