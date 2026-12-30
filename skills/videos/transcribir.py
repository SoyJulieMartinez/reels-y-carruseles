# /// script
# requires-python = ">=3.10,<3.14"
# dependencies = ["faster-whisper", "imageio-ffmpeg"]
# ///
"""Pasa la voz de un video a palabras con su tiempo. Uso: uv run transcribir.py video.mp4 palabras.json
La primera vez baja el modelo de voz (unos 500 MB). El video no sale de la computadora."""
import json, sys
sys.stdout.reconfigure(encoding="utf-8", errors="replace"); sys.stderr.reconfigure(encoding="utf-8", errors="replace")
from faster_whisper import WhisperModel
video, salida = sys.argv[1:3]
partes, _ = WhisperModel("small", device="cpu", compute_type="int8").transcribe(video, language="es", word_timestamps=True)
pal = [[round(w.start, 2), round(w.end, 2), w.word.strip()] for s in partes for w in (s.words or [])]
with open(salida, "w", encoding="utf8") as f:
    f.write("[\n" + ",\n".join(json.dumps(p, ensure_ascii=False) for p in pal) + "\n]\n")
print(len(pal), "palabras:", " ".join(p[2] for p in pal))
