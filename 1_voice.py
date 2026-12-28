"""STEP 1: turn the written script into speech, and note when each sentence starts."""
import json, sys, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
VOICE, SPEED = "am_michael", 1.0     # <- change the narrator or the pace here
lines = json.load(open("lessons/fbd_script.json"))
k = Kokoro("models/kokoro-v1.0.onnx", "models/voices-v1.0.bin")
sr = 24000; parts = [np.zeros(int(.3*sr), np.float32)]; t = .3; cues = []
for l in lines:
    a, sr = k.create(l["text"], voice=VOICE, speed=SPEED, lang="en-us")
    a = a.astype(np.float32); d = len(a)/sr
    cues.append(dict(id=l["id"], text=l["text"], start=t, end=t+d))
    gap = np.zeros(int(l["gap"]*sr), np.float32); parts += [a, gap]; t += d + len(gap)/sr
sf.write("build/voice.wav", np.concatenate(parts), sr)
json.dump(dict(total=t, cues=cues), open("build/cues.json", "w"), indent=1)
def ts(s): ms=round(s*1000); return f"{ms//3600000:02}:{ms//60000%60:02}:{ms//1000%60:02},{ms%1000:03}"
with open("output/fbd_sample.srt", "w") as f:   # captions to upload to YouTube
    for i, c in enumerate(cues, 1): f.write(f"{i}\n{ts(c['start'])} --> {ts(c['end'])}\n{c['text']}\n\n")
print("total seconds", round(t, 2))
