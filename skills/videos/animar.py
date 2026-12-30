# /// script
# requires-python = ">=3.10,<3.14"
# dependencies = ["imageio-ffmpeg", "playwright", "fonttools"]
# ///
"""Convierte una animación hecha en HTML en un video vertical. Uso: uv run animar.py animacion.html salida.mp4 [--audio voz.mp3] [--prueba]
La página define DURACION (segundos) y pinta(t), que dibuja el segundo t. --prueba deja ocho cuadros en prueba.jpg."""
import os, subprocess, sys
sys.stdout.reconfigure(encoding="utf-8", errors="replace"); sys.stderr.reconfigure(encoding="utf-8", errors="replace")
from pathlib import Path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import ffmpeg
from playwright.sync_api import sync_playwright
a = sys.argv[1:]; audio = a[a.index("--audio") + 1] if "--audio" in a else None; html, sale = a[0], a[1]; FF = ffmpeg(); prueba = "--prueba" in a
if prueba: sale = str(Path(html).with_name("prueba.jpg"))
elif os.path.exists(sale): raise SystemExit(f"Ya existe {sale}. Poné otro nombre para no pisarlo.")
with sync_playwright() as p:
    for canal in ("chrome", "msedge", None):
        try: b = p.chromium.launch(channel=canal, args=["--allow-file-access-from-files"]); break
        except Exception: b = None
    if not b: raise SystemExit("Falta Google Chrome o Microsoft Edge.")
    g = b.new_page(viewport={"width": 1080, "height": 1920}); errores = []; g.on("pageerror", lambda e: errores.append(str(e)))
    g.goto(Path(html).resolve().as_uri(), wait_until="networkidle"); g.evaluate("document.fonts.ready.then(()=>1)")
    try: dur = float(g.evaluate("DURACION")); g.evaluate("pinta(0)")
    except Exception as e: raise SystemExit(f"La página tiene que definir DURACION y pinta(t). {errores or e}")
    n = 8 if prueba else round(dur * 30); t = [dur * (i + .5) / 8 for i in range(8)] if prueba else [i / 30 for i in range(n)]
    c = [FF, "-y", "-v", "error", "-f", "image2pipe", "-framerate", "30", "-c:v", "mjpeg", "-i", "-"]
    c += ["-vf", "scale=360:-2,tile=4x2", "-frames:v", "1", "-update", "1", sale] if prueba else (["-i", audio, "-c:a", "aac", "-b:a", "192k", "-af", "apad", "-shortest"] if audio else []) + ["-t", str(dur), "-vf", "scale=out_range=tv,format=yuv420p", "-c:v", "libx264", "-crf", "18", "-movflags", "+faststart", sale]
    f = subprocess.Popen(c, stdin=subprocess.PIPE)
    for i, s in enumerate(t):
        g.evaluate("s=>pinta(s)", s); f.stdin.write(g.screenshot(type="jpeg", quality=95))
        if i and i % 150 == 0: print(f"{i} de {n} cuadros", flush=True)
    f.stdin.close(); mal = f.wait(); b.close()
if errores: print("AVISO, errores en la página:", errores[:3])
if mal: raise SystemExit("Falló el video.")
print("Listo:", os.path.abspath(sale), f"({dur:.1f} s)")
