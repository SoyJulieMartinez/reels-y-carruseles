"""Transiciones de video para el motor (kit/reel.py) y para las vistas previas de la biblioteca.

Se usan con r.transicion(t, tipo) en el momento del corte (tiempo original del video):

    quemado      destello naranja de película quemada (el "Burn" de CapCut)
    flash        destello blanco
    zoom         golpe de zoom hacia adelante y vuelta
    desenfoque   la imagen se desenfoca y vuelve a enfocar
    barrido      barrido horizontal rápido (whip)
    glitch       separación de color con ruido digital
"""
import os
import subprocess

import numpy as np
from PIL import Image

TIPOS = {
    "quemado": 0.9,
    "flash": 0.45,
    "zoom": 0.5,
    "desenfoque": 0.5,
    "barrido": 0.35,
    "glitch": 0.3,
}
CACHE = os.path.expanduser("~/.cache/kit-transiciones")


def _quemado(W, H, dur):
    """Clip RGBA de película quemada: manchas cálidas que cruzan la imagen y se apagan."""
    os.makedirs(CACHE, exist_ok=True)
    out = os.path.join(CACHE, f"quemado_{W}x{H}_{int(dur * 100)}.mov")
    if os.path.exists(out):
        return out
    w, h, n = W // 4, H // 4, int(round(dur * 30))
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    tmp = os.path.join(CACHE, "q_frames"); os.makedirs(tmp, exist_ok=True)
    rng = np.random.default_rng(7)
    blobs = [(rng.uniform(-0.5, 0.1), rng.uniform(0.0, 1.0), rng.uniform(0.18, 0.4), rng.uniform(0.9, 1.6)) for _ in range(6)]
    for i in range(n):
        p = i / max(1, n - 1)
        env = np.sin(np.pi * p) ** 1.3
        f = np.zeros((h, w), np.float32)
        for x0, y0, r, v in blobs:
            cx = (x0 + 1.3 * p * v) * w; cy = y0 * h
            f += np.exp(-(((xx - cx) / (r * 1.6 * w)) ** 2 + ((yy - cy) / (r * 0.9 * w)) ** 2))
        f = np.clip(f * env * 1.1, 0, 1.6)
        core = np.clip(f - 0.9, 0, 1)
        r_ = np.clip(0.35 + f, 0, 1); g_ = np.clip(f * 0.5 + core * 0.7, 0, 1); b_ = np.clip(f * 0.12 + core * 0.6, 0, 1)
        a_ = np.clip(f * 0.82 + 0.10 * env, 0, 0.95)
        img = (np.dstack([r_, g_, b_, a_]) * 255).astype(np.uint8)
        Image.fromarray(img, "RGBA").save(os.path.join(tmp, f"{i:03d}.png"))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", "30", "-i", os.path.join(tmp, "%03d.png"),
                    "-vf", f"scale={W}:{H}:flags=bicubic", "-c:v", "qtrle", "-pix_fmt", "argb", out], check=True)
    return out


def filtros(lista, ultimo, n_entradas, W, H, R=lambda x: x):
    """lista = [(t, tipo, dur)] en tiempo original. Devuelve (líneas de filtro, entradas extra, etiqueta final).
    n_entradas = cuántas entradas -i hay antes de estas."""
    fc, ins, last = [], [], ultimo
    env = lambda T, h: f"max(0\\,1-abs(t-{T:.3f})/{h:.3f})"
    zooms = []
    for i, (t, tipo, dur) in enumerate(lista):
        dur = dur or TIPOS[tipo]; T = R(t); a, b = T - dur / 2, T + dur / 2
        if tipo == "quemado":
            idx = n_entradas + ins.count("-i")
            ins += ["-itsoffset", f"{max(0, a):.3f}", "-i", _quemado(W, H, dur)]
            fc.append(f"[{idx}:v]format=rgba[qm{i}]")
            fc.append(f"[{last}][qm{i}]overlay=0:0:eof_action=pass[tr{i}]")
        elif tipo == "flash":
            fc.append(f"color=white:s={W}x{H}:r=30:d={dur:.3f},format=rgba,fade=t=in:st=0:d={dur * 0.3:.3f}:alpha=1,"
                      f"fade=t=out:st={dur * 0.3:.3f}:d={dur * 0.7:.3f}:alpha=1,setpts=PTS+{max(0, a):.3f}/TB[fl{i}]")
            fc.append(f"[{last}][fl{i}]overlay=0:0:eof_action=pass[tr{i}]")
        elif tipo == "zoom":
            zooms.append((T, dur / 2)); continue
        elif tipo == "desenfoque":
            fc.append(f"[{last}]gblur=sigma=22:enable='between(t,{a:.3f},{b:.3f})'[tr{i}]")
        elif tipo == "barrido":
            fc.append(f"[{last}]scroll=h=0.09:enable='between(t,{a:.3f},{b:.3f})',"
                      f"gblur=sigma=45:sigmaV=0.5:steps=2:enable='between(t,{a:.3f},{b:.3f})'[tr{i}]")
        elif tipo == "glitch":
            fc.append(f"[{last}]rgbashift=rh=-28:bh=28:gv=10:enable='between(t,{a:.3f},{b:.3f})',"
                      f"noise=alls=35:allf=t:enable='between(t,{a:.3f},{b:.3f})'[tr{i}]")
        else:
            raise ValueError(f"transición desconocida: {tipo} (opciones: {', '.join(TIPOS)})")
        last = f"tr{i}"
    if zooms:
        z = "+".join(f"0.28*{env(T, h)}" for T, h in zooms)
        fc.append(f"[{last}]zoompan=z='1+{z.replace('abs(t-', 'abs(in/30-')}':d=1:"
                  f"x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':s={W}x{H}:fps=30[trz]")
        last = "trz"
    return fc, ins, last
