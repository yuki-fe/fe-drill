"""声の行ごとに文字起こしして、台本と並べる。
    python asr_lines.py <作業フォルダ>          全部の行
    python asr_lines.py <作業フォルダ> --risky  あやしい行だけ（2026-11-10〜。ふつうはこちら）
あやしい行 = 練習問題・答え合わせ・まとめ（id が q・x・k）、
asr_risk.txt の言葉（聞き取りで読み違いが見つかった言葉）がある行、大きな数（万・億・乗）やマイナスがある行"""
import json, sys, types, wave, os, re
try:
    import av  # noqa
except ImportError:
    sys.modules["av"] = types.ModuleType("av")
import numpy as np
from faster_whisper import WhisperModel

ep = sys.argv[1]
risky = "--risky" in sys.argv[2:]
lines = json.load(open(os.path.join(ep, "lines.json"), encoding="utf-8"))
if risky:
    rp = os.path.join(os.path.dirname(os.path.abspath(__file__)), "asr_risk.txt")
    words = [w.strip() for w in open(rp, encoding="utf-8") if w.strip() and not w.startswith("#")]
    def pick(L):
        t = L["text"]
        return (L["id"][0] in "qxk"
                or any(w in t for w in words) or re.search(r"[0-9０-９][万億乗]|マイナス|−", t))
    lines = [L for L in lines if pick(L)]
    print(f"# あやしい行だけ: {len(lines)} 行", flush=True)
model = WhisperModel("large-v3-turbo", device="cpu", compute_type="int8")
for L in lines:
    w = wave.open(os.path.join(ep, "voices", L["id"] + ".wav"))
    sr, n, ch = w.getframerate(), w.getnframes(), w.getnchannels()
    a = np.frombuffer(w.readframes(n), dtype=np.int16).astype(np.float32) / 32768
    if ch > 1: a = a.reshape(-1, ch).mean(1)
    if sr != 16000:
        a = np.interp(np.arange(0, len(a), sr / 16000), np.arange(len(a)), a).astype(np.float32)
    segs, _ = model.transcribe(a, language="ja", beam_size=int(os.environ.get("ASR_BEAM", "1")))
    print(L["id"], "台本:", L["text"])
    print(L["id"], "認識:", "".join(s.text for s in segs), flush=True)
