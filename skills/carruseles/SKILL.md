---
name: carruseles
description: Escribe y diseña carruseles de Instagram con la marca de la persona o de su cliente, eligiendo entre más de 100 formatos, y entrega las placas en PNG listas para subir. Usar con «haceme un carrusel», «carrusel con el formato…», «qué formato uso», «convertí esto en carrusel», «diseñá estas placas».
---

# Carruseles

Creada por Julie Martínez (@soyjuliemartinez). Hablá de vos, en simple. No nombres código ni archivos salvo que pregunten.

## 1. La marca primero
Buscá `Documents/marcas/<nombre>/ficha/mapa-de-negocio.md` y `brand-kit.md`. Si falta alguna o no dice `Estado: aprobado`, frená y seguí la skill `empezar-un-cliente`. Si la persona solo quiere probar, pedí qué vende, a quién, colores y letras, y marcá la pieza como PRUEBA.

## 2. El formato
Leé `formatos.md`. Si ya eligió uno, usalo. Si no, proponé 3 que sirvan al objetivo, con una línea de por qué cada uno, y que elija. No repitas el formato de la última pieza de esa marca (mirá `piezas/`).

## 3. Los textos
Mostralos placa por placa y esperá el sí antes de diseñar.
- Portada: hasta 10 palabras, que se entienda sola y nombre algo que le pasa a la clienta.
- Una idea por placa, hasta 35 palabras. Si no entra, se divide.
- Cada placa tiene que enseñar o mostrar algo. Nada de relleno.
- Cierre con una sola acción, la del mapa de negocio.
- Usá las palabras de la persona. Ejemplos de servicios.
- Nunca inventes cifras, precios, casos, testimonios ni resultados. Si falta un dato, preguntalo.
- Si la persona trae sus textos, no los cambies: solo avisá si ves un error.

## 4. El diseño
Creá `piezas/<fecha>-<tema>/` y copiá ahí `base.html` como `carrusel.html`. Cambiá colores y letras por los del brand kit, y armá cada placa a medida del formato: `base.html` es el lienzo, no un diseño para repetir.
- 1080 × 1350, margen de 90 px. Título de portada de 90 a 130 px, títulos de 60 a 84, textos de 32 a 40. Nada por debajo de 30.
- El texto se escribe siempre en HTML, nunca adentro de una imagen generada.
- Variá la composición entre placas. No pongas dos fondos iguales seguidos, salvo que el formato lo pida.
- La cara no se tapa con texto. Sobre una foto, oscurecé la zona donde va la letra.
- Evitá lo que delata a la IA: degradados violetas, emojis como íconos, todas las placas con la misma tarjeta, títulos chiquitos arriba del título.
- Fotos: solo de la carpeta de la marca y con permiso anotado. Guardalas junto al carrusel.
- Si el formato necesita objetos o ilustraciones y no los hay, preguntá antes de generarlos.

Si trae una referencia o duda del estilo, leé `referencias.md`. Si quiere sacar el carrusel de un video suyo, `del-reel-a-carruseles.md`. Para más composiciones de placa, `carruseles.md`. Están en `docs/`, en la carpeta principal de este plugin (dos niveles arriba de esta skill).

## 5. Exportar y revisar
Desde la carpeta de la pieza:
```bash
bash "<carpeta de esta skill>/exportar.sh" carrusel.html
```
Usa el Chrome o Edge de la computadora y no instala nada. Deja `placas/placa-01.png`, etc., y avisa si algún texto se sale, es muy chico o queda encima de otro.

Después **mirá cada PNG**: letras cortadas, contraste, caras tapadas, erratas, tildes, precios y nombres contra las fichas. Corregí y volvé a exportar antes de mostrar.

## 6. Entregar
Mostrá las placas y un texto para Instagram con la voz de la marca. Decí qué falta confirmar. Los cambios se piden así: placa, qué y cómo. Guardá la versión anterior antes de pisarla. No publiques nada sin un pedido claro.
