# MechE Made Simple: video maker

Makes narrated mechanical engineering lessons with Kokoro (voice) and ffmpeg (video).

1. `bash setup.sh` - run once, installs tools and downloads the voice (about 350 MB)
2. `python3 engine/voice.py truss` - turns the script into speech and captions
3. `python3 lessons/truss/animate.py` - draws the lesson and makes `output/truss.mp4`
4. `python3 lessons/truss/thumbnail.py` - makes the thumbnail

Short: `python3 engine/voice.py truss_short`, then `python3 lessons/truss_short/animate.py` (after step 2)

Lesson 2 (method of sections): the same steps with `sections` and `sections_short`. `python3 lessons/sections/check.py` checks every answer.

Lesson 3 (zero-force members): the same steps with `zero_force` and `zero_force_short`.

Lesson 4 (beam support reactions): the same steps with `beam_reactions` and `beam_reactions_short`.

Lesson 5 (shear and moment diagrams): the same steps with `shear_moment` and `shear_moment_short`.

Lesson 6 (centroids): `centroids` and `centroids_short`. Lesson 7 (area moment of inertia): `inertia` and `inertia_short`. Lesson 8 (bending stress): `bending_stress` and `bending_stress_short`.

- `engine/` - tools shared by every lesson
- `lessons/<name>/script.json` - the words the narrator says
- `output/<name>_youtube.txt` - title, description and tags to paste into YouTube

The first sample (free-body diagrams) uses `make.sh` and the numbered files.
