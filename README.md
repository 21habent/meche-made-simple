# Statics video channel

Makes narrated mechanical engineering lessons with Kokoro (voice) and ffmpeg (video).

1. `bash setup.sh` - run once, installs tools and downloads the voice (about 350 MB)
2. `bash make.sh` - makes the video in `output/`

- `lessons/` - the words the narrator says
- `1_voice.py` - script to speech, plus captions
- `2_animate.py` - draws the pictures
- `3_combine.sh` - joins voice and pictures
