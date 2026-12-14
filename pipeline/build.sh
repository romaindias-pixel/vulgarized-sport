#!/bin/bash
# usage: build.sh <video folder> <output.mp4>   (SKIP=1 reuses rendered scenes)
set -e
cd "$1"
[ "$SKIP" = 1 ] || { rm -rf parts; mkdir -p parts; }
[ "$SKIP" = 1 ] || python3 -c "from tl import BOUND; print('\n'.join(str(k) for k in sorted(BOUND) if k+1 in BOUND))" | xargs -P 2 -I{} python3 render.py {}
(cd parts && ls scene_*.mp4 | sed "s/.*/file '&'/") > parts/list.txt
ffmpeg -y -loglevel error -f concat -safe 0 -i parts/list.txt -c copy parts/video.mp4
ffmpeg -y -loglevel error -i parts/video.mp4 -i audio/mix.wav -map 0:v -map 1:a -c:v copy -af "loudnorm=I=-14:TP=-1.5:LRA=11" -c:a aac -b:a 192k -ar 48000 -shortest "$2.tmp.mp4"
mv "$2.tmp.mp4" "$2"
echo "BUILT $2"
