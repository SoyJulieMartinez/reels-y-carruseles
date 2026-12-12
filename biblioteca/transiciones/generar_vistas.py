"""Vistas previas de las transiciones para la biblioteca:  python3 biblioteca/transiciones/generar_vistas.py"""
import os, subprocess, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(AQUI)))
from kit.transiciones import TIPOS, filtros  # noqa: E402
from PIL import Image, ImageDraw, ImageFont  # noqa: E402

W, H = 540, 960
F = os.path.expanduser("~/.cache/kit-fuentes")
def fuente(nombre, tam):
    for f in os.listdir(F):
        if nombre in f: return ImageFont.truetype(os.path.join(F, f), tam)
    return ImageFont.load_default()

def escena(nombre, fondo, tinta, texto, sub):
    im = Image.new("RGB", (W * 2, H * 2), fondo); d = ImageDraw.Draw(im)
    for k in range(9):
        x = 120 + (k % 3) * 400; y = 300 + (k // 3) * 560
        d.ellipse((x, y, x + 180, y + 180), outline=tinta, width=6)
    d.text((W, H - 60), texto, font=fuente("cormorantgaramond-500i", 230), fill=tinta, anchor="mm")
    d.text((W, H + 150), sub, font=fuente("poppins-600", 64), fill=tinta, anchor="mm")
    p = f"/tmp/{nombre}.png"; im.save(p); return p

a = escena("esc_a", "#f4efe9", "#2f2a2b", "Antes", "escena 1")
b = escena("esc_b", "#a9666b", "#f4efe9", "Después", "escena 2")
base = "/tmp/tr_base.mp4"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-framerate", "30", "-t", "1.2", "-i", a, "-loop", "1", "-framerate", "30", "-t", "1.2", "-i", b,
                "-filter_complex",
                f"[0:v]scale={W*1.1:.0f}:-2,zoompan=z='1.0+0.0015*on':d=1:s={W}x{H}:fps=30[a];"
                f"[1:v]scale={W*1.1:.0f}:-2,zoompan=z='1.06-0.0015*on':d=1:s={W}x{H}:fps=30[b];[a][b]concat=n=2:v=1[v]",
                "-map", "[v]", "-r", "30", "-pix_fmt", "yuv420p", base], check=True)
for tipo in TIPOS:
    fc, ins, last = filtros([(1.2, tipo, None)], "0:v", 1, W, H)
    out = os.path.join(AQUI, f"{tipo}.mp4")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", base, *ins, "-filter_complex", ";".join(fc) + f";[{last}]format=yuv420p[vo]",
                    "-map", "[vo]", "-t", "2.4", "-c:v", "libx264", "-preset", "veryfast", "-crf", "26", "-movflags", "+faststart", out], check=True)
    print("ok", tipo)
