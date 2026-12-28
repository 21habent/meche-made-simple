#!/bin/bash
# STEP 3: join the drawn parts, add the voice at an even, YouTube-friendly loudness, save one MP4.
set -e
ffmpeg -y -loglevel error -f concat -safe 0 -i build/parts.txt -i build/voice.wav -map 0:v -map 1:a \
  -c:v copy -af "loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000" -c:a aac -b:a 192k -shortest -movflags +faststart output/fbd_sample.mp4
echo "Done: output/fbd_sample.mp4"
