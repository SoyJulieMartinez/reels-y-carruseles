# /// script
# requires-python = ">=3.10,<3.14"
# dependencies = ["imageio-ffmpeg", "fonttools"]
# ///
"""Edita un video vertical a partir de un plan. Uso: uv run editar.py plan.json [--prueba]
--prueba hace solo una hoja de imágenes (prueba.jpg) para revisar antes del video final. El original no se toca."""
import json, os, subprocess, sys
sys.stdout.reconfigure(encoding="utf-8", errors="replace"); sys.stderr.reconfigure(encoding="utf-8", errors="replace")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import datos, familia, ffmpeg, fuente
ruta = os.path.abspath(sys.argv[1]); os.chdir(os.path.dirname(ruta))
with open(ruta, encoding="utf8") as f: P = json.load(f)
M, FF = P["marca"], ffmpeg(); D = datos(FF, P["video"]); dur = min(P.get("hasta") or D["dur"], D["dur"])
ft, fx = [fuente(M[k]["letra"], M[k].get("peso", p), M[k].get("cursiva", False), "letras") for k, p in (("titulo", 400), ("texto", 600))]
T, X = familia(ft), familia(fx)
def col(h, a="00"): h = h.lstrip("#"); return f"&H{a}{h[4:6]}{h[2:4]}{h[0:2]}".upper()
def ts(s): s = max(0, s); return f"{int(s // 3600)}:{int(s % 3600 // 60):02d}:{s % 60:05.2f}"
def limpia(t): return t.replace("\\", "").replace("{", "(").replace("}", ")").replace("\n", "\\N")
SOMBRA = r"\bord12\blur18\3a&H40&\shad0"  # halo suave, sin borde duro
claro, oscuro, acento = col(M["claro"]), col(M["oscuro"]), col(M["acento"]); S = P.get("subtitulos", {}); ev, mirar = [], [0.05]
def linea(a, b, estilo, texto, capa=1): ev.append(f"Dialogue: {capa},{ts(a)},{ts(min(b, dur))},{estilo},,0,0,0,,{texto}")
# Portada: está completa desde el primer cuadro, porque es lo que se ve en el perfil
if h := P.get("portada"):
    y = h.get("y", 300); linea(0, h["hasta"], "Portada", rf"{{\an5\pos(540,{y}){SOMBRA}}}{limpia(h['texto'])}", 3); mirar.append(h["hasta"] / 2)
# Textos grandes en momentos elegidos
for t in P.get("textos", []):
    linea(t["de"], t["a"], "Caja" if t.get("caja", True) else "Texto", rf"{{\an5\pos(540,{t.get('y', 420)})\fad(120,120){'' if t.get('caja', True) else SOMBRA}}}{limpia(t['texto'])}", 4); mirar.append((t["de"] + t["a"]) / 2)
# Subtítulos de pocas palabras
if S.get("palabras"):
    with open(S["palabras"], encoding="utf8") as f: W = [w for w in json.load(f) if w[0] < dur]
    n, g = S.get("por_vez", 3), []
    for i, w in enumerate(W):
        g.append(w); sig = W[i + 1] if i + 1 < len(W) else None
        if len(g) >= n or not sig or w[2][-1:] in ".,?!:;…" or sig[0] - w[1] > .5 or len(" ".join(x[2] for x in g)) > 17:
            fin = min(sig[0], w[1] + .4) if sig else w[1] + .3
            for k, x in enumerate(g):  # la palabra que suena va en color
                a, b = x[0], g[k + 1][0] if k + 1 < len(g) else fin
                if b > a: linea(a, b, "Sub", rf"{{\an5\pos(540,{S.get('y', 1330)})}}" + " ".join((r"{\c" + col(M["resalte"]) + "&}" + limpia(q[2]) + r"{\c" + claro + "&}") if q is x else limpia(q[2]) for q in g), 2)
            if len(mirar) < 9: mirar.append((g[0][0] + fin) / 2)
            g = []
est = lambda n, fam, tam, c, borde, cb, modo=1, sombra=0: f"Style: {n},{fam},{tam},{c},{c},{cb},{cb if modo == 3 else '&H80000000'},0,0,0,0,100,100,0,0,{modo},{borde},{sombra},5,80,80,0,1"
tt = P.get("tamanos", {})
with open("textos.ass", "w", encoding="utf8") as f:
    f.write("[Script Info]\nScriptType: v4.00+\nPlayResX: 1080\nPlayResY: 1920\nWrapStyle: 0\nScaledBorderAndShadow: yes\n\n[V4+ Styles]\nFormat: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\n" + "\n".join([
        est("Portada", T, tt.get("portada", 176), claro, 5, oscuro, 1, 3), est("Texto", T, tt.get("texto", 120), claro, 5, oscuro, 1, 3), est("Caja", X, tt.get("caja", 92), claro, 22, acento, 3), est("Sub", X, tt.get("subtitulos", 108), claro, 5, oscuro, 1, 2)]) + "\n\n[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n" + "\n".join(ev) + "\n")
v = []
if D["hdr"]: v.append("zscale=t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,tonemap=hable,zscale=t=bt709:m=bt709:r=tv")  # iPhone HDR a color normal
v += ["fps=30", "scale=1080:1920:force_original_aspect_ratio=increase", "crop=1080:1920", "setsar=1"]
if Z := P.get("acercamientos"):  # [segundo, tamaño]: 1 = normal, 1.15 = más cerca
    e = "1"
    for s, z in Z: e = f"if(gte(it,{s}),{max(1, z)},{e})"
    v.append(f"zoompan=z='{e}':x='(iw-iw/zoom)/2':y='(ih-ih/zoom)*{P.get('altura_cara', .35)}':d=1:s=1080x1920:fps=30")
v += ["ass=textos.ass:fontsdir=letras", "format=yuv420p"]; v = ",".join(v)
if "--prueba" in sys.argv:
    q = sorted({round(min(m, dur - .1) * 30) for m in mirar}); cols = min(5, len(q)); filas = -(-len(q) // cols)
    c = ["-vf", v + ",select='" + "+".join(f"eq(n,{x})" for x in q) + f"',scale=360:-2,tile={cols}x{filas}", "-frames:v", "1", "-update", "1", "-an", "prueba.jpg"]; sale = "prueba.jpg"
else:
    sale = P["salida"]
    if os.path.exists(sale): raise SystemExit(f"Ya existe {sale}. Poné otro nombre para no pisarlo.")
    os.makedirs(os.path.dirname(sale) or ".", exist_ok=True)
    c = ["-vf", v] + (["-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", "48000", "-c:a", "aac", "-b:a", "192k"] if D["audio"] else []) + ["-c:v", "libx264", "-preset", "medium", "-crf", "19", "-movflags", "+faststart", sale]
r = subprocess.run([FF, "-y", "-v", "error", "-t", str(dur), "-i", P["video"]] + c, capture_output=True, text=True, encoding="utf8", errors="replace")
if r.returncode or not os.path.exists(sale): raise SystemExit("Falló la edición:\n" + r.stderr[-1500:])
print("Listo:", os.path.abspath(sale), f"({dur:.1f} s)")
