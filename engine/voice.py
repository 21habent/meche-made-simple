"""STEP 1: words -> speech.  Usage: python3 engine/voice.py truss
Letters in {curly brackets} are read out as letter names, e.g. {AB} -> "ay bee"."""
import hashlib, json, os, re, sys
from multiprocessing import Pool
import numpy as np, soundfile as sf
VOICE, SPEED, SR, LEAD = "am_michael", 1.0, 24000, .3
LET = dict(A="ˈeɪ", B="bˈiː", C="sˈiː", D="dˈiː", E="ˈiː", F="ˈɛf",
           G="dʒˈiː", H="ˈeɪtʃ", I="ˈaɪ", J="dʒˈeɪ", K="kˈeɪ", L="ˈɛl", M="ˈɛm", T="tˈiː")
K = None
def init():
    global K
    import onnxruntime as ort
    from kokoro_onnx import Kokoro
    o = ort.SessionOptions(); o.intra_op_num_threads = 2
    K = Kokoro.from_session(ort.InferenceSession("models/kokoro-v1.0.onnx", o, providers=["CPUExecutionProvider"]), "models/voices-v1.0.bin")
def phon(text):
    out = ""
    for p in re.split(r"(\{[A-MT]+\}[.,?]?)", text):
        m = re.match(r"\{([A-MT]+)\}([.,?]?)", p)
        if m: out += " " + " ".join(LET[c] for c in m[1]) + m[2] + " "
        elif p.strip(" "):
            q = p.strip(); out += " " + (q if q in ",.?" else K.tokenizer.phonemize(q, "en-us")) + " "
    out = re.sub(r"\s+([,.?])", r"\1", re.sub(r"\s+", " ", out)).strip()
    return out.replace("kˈɪlənˌuː", "kˈɪloʊnˌuː")
def path(text): return "build/voice_cache/" + hashlib.md5(f"{VOICE}{SPEED}{text}".encode()).hexdigest() + ".wav"
def make(text):
    if not os.path.exists(path(text)):
        a, sr = K.create(phon(text), voice=VOICE, speed=SPEED, is_phonemes=True); assert sr == SR
        sf.write(path(text), a, sr)
def ts(s): ms = round(s*1000); return f"{ms//3600000:02}:{ms//60000%60:02}:{ms//1000%60:02},{ms%1000:03}"
if __name__ == "__main__":
    name = sys.argv[1]; L = json.load(open(f"lessons/{name}/script.json")); os.makedirs(f"build/{name}", exist_ok=True); os.makedirs("build/voice_cache", exist_ok=True)
    with Pool(2, init) as p: p.map(make, [l[1] for l in L], chunksize=1)
    t = LEAD; parts = [np.zeros(int(LEAD*SR), np.float32)]; cues = []
    for i, text, gap in L:
        a, _ = sf.read(path(text), dtype="float32"); g = np.zeros(int(gap*SR), np.float32); d = len(a)/SR
        cues.append(dict(id=i, text=re.sub(r"[{}]", "", text), start=t, end=t+d)); parts += [a, g]; t += d+len(g)/SR
    sf.write(f"build/{name}/voice.wav", np.concatenate(parts), SR)
    json.dump(dict(total=t, cues=cues), open(f"build/{name}/cues.json", "w"), indent=1)
    n = 0   # captions, split into short lines
    with open(f"output/{name}.srt", "w") as f:
        for c in cues:
            ph = []; 
            for s in re.split(r"(?<=[.?,]) ", c["text"]):
                if ph and len(ph[-1])+len(s) < 75: ph[-1] += " "+s
                else: ph.append(s)
            tot = sum(map(len, ph)); u = c["start"]
            for s in ph:
                v = u+(c["end"]-c["start"])*len(s)/tot; n += 1; f.write(f"{n}\n{ts(u)} --> {ts(v)}\n{s}\n\n"); u = v
    print("total", round(t/60, 2), "min")
