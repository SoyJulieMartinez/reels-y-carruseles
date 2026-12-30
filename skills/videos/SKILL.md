---
name: videos
description: Edita videos verticales ya grabados (portada, subtítulos, textos, acercamientos y sonido parejo) y crea videos animados sin mostrar la cara, con la marca de la persona o de su cliente. Usar con «editá este video», «ponele subtítulos», «haceme un reel», «haceme un video animado», «qué tipo de edición uso».
---

# Videos

Creada por Julie Martínez (@soyjuliemartinez). Hablá de vos, en simple. No nombres código ni archivos salvo que pregunten.

## 1. La marca primero
Buscá `Documents/marcas/<nombre>/ficha/mapa-de-negocio.md` y `brand-kit.md`. Si falta alguna o no dice `Estado: aprobado`, frená y seguí la skill `empezar-un-cliente`. Para una prueba alcanza con colores y letras: marcala como PRUEBA.

## 2. Preparar la computadora (una vez)
Las herramientas usan `uv`, que instala solo lo demás. Probá `uv --version`. Si falta, explicá que es un programa gratuito y pedí permiso: Windows `winget install -e --id astral-sh.uv`; Mac `brew install uv` o el instalador oficial de docs.astral.sh/uv. Después hay que abrir de nuevo la terminal. Hace falta Chrome o Edge para las animaciones.

## 3. Qué necesita
- **Ya grabó:** editar (paso 4).
- **No quiere aparecer:** animar (paso 5).
- **No sabe qué tipo de edición:** leé `tipos-de-edicion.md` y proponé 3 según lo que dice el video.

Trabajá en `piezas/<fecha>-<tema>/`. El original no se toca. Cada versión va con nombre nuevo.

## 4. Editar un video
`SKILL` es la carpeta de este archivo.
1. `uv run "SKILL/transcribir.py" video.mp4 palabras.json`. La primera vez baja unos 500 MB: avisá.
2. Leé lo transcripto y corregí nombres, marcas y palabras mal oídas en `palabras.json`, sin cambiar los tiempos. Lo que dudes, preguntalo.
3. Copiá `plan-ejemplo.json` como `plan.json` y completalo con la marca. Elegí:
   - **Portada:** una frase corta que diga de qué se trata, desde el primer cuadro.
   - **Acercamientos:** cuando cambia la idea, cada 3 a 6 segundos, entre 1 y 1.2.
   - **Textos:** 2 a 4 en todo el video, solo en lo importante.
4. `uv run "SKILL/editar.py" plan.json --prueba` y **mirá `prueba.jpg`**: ¿la cara queda libre?, ¿se lee?, ¿hay algo cortado? Si la cara no está en el centro, cambiá la altura (`y`) de los textos.
5. Mostrá la prueba y esperá el sí. Después, el mismo comando sin `--prueba`.

### Cuando pide algo más elaborado
`KIT` es la carpeta principal de este plugin (dos niveles arriba de `SKILL`). Leé `KIT/docs/en-tu-computadora.md` para los comandos.

| Quiere… | Leé en `KIT/docs/` |
|---|---|
| Listas que se tildan, tarjetas con capturas, placas, fondo desenfocado, barra de comentario | `reels.md` y `motor.md` |
| Letras detrás de ella, órbitas y otros efectos que siguen la cara | `../efectos/GUIA.md` (51 efectos) |
| Sonidos, transiciones, o pide por código (F03, SND-pop) | `biblioteca-de-recursos.md` |
| Ver tres estilos antes de elegir, o trae una referencia | `referencias.md` y `opciones-de-edicion.md` |
| Grabar mejor, o el video tiene problemas | `grabacion.md` |
| Convertir el video en carruseles | `del-reel-a-carruseles.md` |

Usá el editor del plan para lo simple y el motor completo para esto. No mezcles los dos en una misma pieza. Las palabras transcriptas tampoco se comparten: cada uno tiene su formato.

No cortes silencios ni partes sin que lo pidan. No cambies lo que dice. No bajes música: usá la que traiga la persona, con permiso de uso. Nada importante arriba de los 220 px ni debajo de los 1500: Instagram lo tapa.

## 5. Crear un video animado
1. **Guion:** de 60 a 80 palabras para unos 30 segundos. Empieza por el problema, desarrolla una idea y termina con una acción. Mostralo y esperá el sí.
2. **Voz:** lo mejor es que la persona se grabe con el celular. Una voz artificial se usa solo si lo pide. Nunca imites la voz de alguien sin su permiso.
3. **Estilo:** plastilina, papel, vidrio, pizarra, bordado, ventanas antiguas… Elegí uno y mantenelo. Escribí primero cómo es: materiales, luz, colores de la marca y movimiento.
4. Copiá `animacion-base.html`, que es solo el mecanismo, y dibujá las escenas en ese estilo. Con voz, transcribila y hacé coincidir cada escena con lo que se dice. Algo cambia en pantalla cada 3 segundos, más o menos.
5. `uv run "SKILL/animar.py" animacion.html video-v1.mp4 --audio voz.mp3 --prueba`, mirá los cuadros y mostralos. Con el sí, sin `--prueba`.

Si hacen falta imágenes, generalas sin texto, con permiso. Los personajes son propios: no copies mascotas ni personajes de otros.

## 6. Antes de entregar
Sacá cuadros del video final y revisalos. Controlá duración, textos, datos y precios contra las fichas. No podés oír el resultado: pedile a la persona que lo escuche entero antes de publicar. No publiques nada sin un pedido claro.
