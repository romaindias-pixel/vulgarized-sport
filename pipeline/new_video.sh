#!/bin/bash
# usage: new_video.sh <folder>  -> creates a video folder linked to the pipeline files
set -e
P=$(cd "$(dirname "$0")" && pwd)
mkdir -p "$1/audio" "$1/prev"
for f in lib.py tl.py make_voice.py render.py preview.py sportbanner.py common.py thumbkit.py follow.py; do cp "$P/$f" "$1/$f"; done
ln -sfn "$P/models" "$1/models"
echo "folder ready: $1 (run every script from inside this folder; write script_data.py, scenes.py, sfx.py, thumb.py)"
