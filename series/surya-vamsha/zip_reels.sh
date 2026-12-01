#!/bin/bash
# Wait until episodes A..B have all their reels, then write fresh captions and zip each episode.
cd "$(dirname "$0")"
A=$1; B=$2
until [ -f reels/Ep$(printf %02d $B)/captions.txt ] || { [ $B -eq 46 ] && ! pgrep -f "make_reels.py make" >/dev/null; }; do sleep 60; done
for e in $(seq $A $B); do
  E=$(printf %02d $e)
  python3 make_reels.py captions $e $e >/dev/null
  rm -f reels-zips/reels-ep$E.zip
  (cd reels && zip -q -r ../reels-zips/reels-ep$E.zip Ep$E -x "*.part.mp4" "*/.*")
  cp reels/Ep$E/captions.txt reels-zips/ep$E-captions.txt
done
ls -la reels-zips | tail -n +4
