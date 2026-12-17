#!/bin/bash
# Wait until days A..B are rendered, then zip each day (reels + posts.txt).
cd "$(dirname "$0")"
A=$1; B=$2
until [ $(ls temples/out/day$(printf %02d $B)/*.mp4 2>/dev/null | grep -vc part) -ge 10 ] || ! pgrep -f "make_temple_reels.py make" >/dev/null; do sleep 60; done
python3 make_temple_reels.py posts_only 2>/dev/null
mkdir -p temples/zips
for d in $(seq $A $B); do D=$(printf %02d $d)
  python3 -c "import make_temple_reels as m; m.posts($d)"
  rm -f temples/zips/temples-day$D.zip
  (cd temples/out && zip -q -r ../zips/temples-day$D.zip day$D -x "*.part.mp4" "*.ass" "*.wav")
  cp temples/out/day$D/posts.txt temples/zips/day$D-posts.txt
done
ls -la temples/zips | tail -n +4
