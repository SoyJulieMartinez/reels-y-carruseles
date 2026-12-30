"""Piezas que comparten editar.py y animar.py."""
import os, re, shutil, subprocess, urllib.parse, urllib.request
def ffmpeg():
    f = shutil.which("ffmpeg")
    if f and " ass " in subprocess.run([f, "-hide_banner", "-filters"], capture_output=True, text=True).stdout: return f
    import imageio_ffmpeg
    return imageio_ffmpeg.get_ffmpeg_exe()
def datos(ff, video):
    t = subprocess.run([ff, "-hide_banner", "-i", video], capture_output=True, text=True, encoding="utf8", errors="replace").stderr
    m = re.search(r"Duration: (\d+):(\d+):([\d.]+)", t)
    if not m: raise SystemExit(f"No pude leer el video: {video}")
    return {"dur": int(m[1]) * 3600 + int(m[2]) * 60 + float(m[3]), "audio": "Audio:" in t, "hdr": bool(re.search("arib-std-b67|smpte2084", t))}
def fuente(nombre, peso, italica, carpeta):
    """Baja una letra de Google Fonts, una sola vez."""
    os.makedirs(carpeta, exist_ok=True)
    f = os.path.join(carpeta, re.sub(r"\W", "", nombre) + f"-{peso}{'i' if italica else ''}.ttf")
    if not os.path.exists(f):
        u = "https://fonts.googleapis.com/css2?family=" + urllib.parse.quote_plus(nombre) + (f":ital,wght@1,{peso}" if italica else f":wght@{peso}")
        try:
            css = urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/4.0"}), timeout=30).read().decode()
            url = re.search(r"url\((https://[^)]+)\)", css)[1]
            with open(f, "wb") as s: s.write(urllib.request.urlopen(url, timeout=60).read())
        except Exception as e: raise SystemExit(f"No encontré la letra «{nombre}» ({peso}{' cursiva' if italica else ''}) en Google Fonts: {e}")
    return f
def familia(f):
    from fontTools.ttLib import TTFont
    n = TTFont(f)["name"]; return n.getDebugName(1)
