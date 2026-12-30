# El motor en Windows o Mac (para Claude)

`setup.sh` está pensado para la app web. En la computadora de la persona alcanza con dos programas gratuitos. Explicá qué son y pedí permiso antes de instalar:

- **uv** (instala solo las librerías): Windows `winget install -e --id astral-sh.uv` · Mac `brew install uv`
- **ffmpeg** (procesa el video): Windows `winget install -e --id Gyan.FFmpeg` · Mac `brew install ffmpeg`

Después hay que abrir de nuevo la terminal. También hace falta Google Chrome.

## Cómo correr el motor
Trabajá en la carpeta de la pieza, nunca adentro del kit. `KIT` es la carpeta principal del plugin. En Windows escribila con `C:/…`.

```bash
export PYTHONPATH="KIT" PYTHONUTF8=1
uv run --no-project --python 3.12 --with-requirements "KIT/requirements.txt" python -m kit.transcribir crudo.mp4 palabras.json
```

Donde otro documento diga `python3 -m kit.algo` o `python3 editar.py`, usá ese mismo comienzo.

## Efectos que siguen la cara
```bash
uv run --no-project --python 3.12 --with-requirements "KIT/efectos/requirements.txt" python "KIT/efectos/scripts/fx.py" --plan plan.json crudo.mp4 salida.mp4
```
Reemplaza a `efectos/scripts/setup.sh`.

## Del brand kit a `marca.json`
El motor lee la marca de un `marca.json` como `ejemplos/marca-ejemplo.json`. Armalo desde `ficha/brand-kit.md` y guardalo al lado: fondo principal → `claro`, acento → `acento`, texto o fondo oscuro → `oscuro`, y los tonos intermedios en `acento_suave` y `medio`. Si falta alguno, proponelo y pedí el sí.
