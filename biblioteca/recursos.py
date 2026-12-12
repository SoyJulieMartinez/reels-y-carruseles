"""Biblioteca de recursos: la fuente única de todo lo que el sistema sabe hacer.

    python3 biblioteca/generar.py

genera biblioteca/biblioteca-de-recursos.html (para elegir, sin ejemplos) y docs/biblioteca-de-recursos.md
(para Claude: qué es cada código y con qué herramienta se hace).

Cada recurso: (código, nombre, para qué / cuándo, cómo se hace).
"""

SECCIONES = []


def seccion(clave, titulo, intro, grupos, multiple=True):
    SECCIONES.append({"clave": clave, "titulo": titulo, "intro": intro, "grupos": grupos, "multiple": multiple})


M = "motor"           # kit/reel.py
E = "efectos/"        # efectos/scripts/fx.py
H = "HyperFrames"     # setup.sh --todo
S = "earshot"         # setup.sh --todo
C = "kit/carrusel.py"

# ───────────────────────── RITMO ─────────────────────────
seccion("ritmo", "Ritmo de la edición", "Cuánto cambia la pantalla. Elegí una opción.", [
    ("", [
        ("R1", "Tranquilo", "Subtítulos y 2 o 3 momentos destacados. Para historias, reflexiones y temas sensibles.", "motor: subtítulos + 2–3 recursos en las frases más fuertes"),
        ("R2", "Dinámico", "Un recurso cada 5 a 7 segundos. El equilibrio para la mayoría de los reels.", "motor + 2–4 efectos"),
        ("R3", "Muy dinámico", "Algo cambia cada 2 o 3 segundos: títulos, etiquetas, efectos, placas y sonidos. Para captar atención y vender.", "motor + 8–12 efectos alternados, sin repetir el mismo recurso seguido (ejemplo: ejemplos/reel_dinamico.py)"),
        ("R4", "Solo subtítulos", "Nada más que tus subtítulos con tu estilo.", "motor: r.hook + r.subtitulos"),
    ]),
], multiple=False)

# ───────────────────────── TIPOS DE VIDEO ─────────────────────────
FORMATOS = [
    ("A cámara + subtítulos", "Hablás a cámara con subtítulos dinámicos. La base de casi todo.", "motor: r.subtitulos"),
    ("Tipografía cinética", "Títulos que aparecen mezclando tipografías, tamaños y pesos.", "motor: r.titulo / r.texto"),
    ("Pantalla dividida arriba/abajo", "Vos en una mitad y la demo, el producto o el b-roll en la otra.", "efectos: split-headline o broll-split; o ffmpeg vstack"),
    ("Pantalla dividida izquierda/derecha", "Dos videos o imágenes lado a lado.", "ffmpeg hstack + motor encima"),
    ("Tarjetas flotantes", "Capturas, fotos, flyers o reseñas que entran sobre el video.", "motor: r.tarjeta"),
    ("Pantalla verde", "Vos recortada delante de una web, captura o noticia.", "efectos (máscara mediapipe) + fondo"),
    ("Imagen en imagen", "El contenido grande y vos en un recuadro (al menos 35 % del ancho).", "ffmpeg overlay + motor"),
    ("B-roll con voz en off", "Tomas de apoyo (manos, lugar, proceso) con tu voz encima.", "cortes con ffmpeg + motor; necesita tus tomas"),
    ("Placa a pantalla completa", "Fondo de color de tu marca con una frase grande.", "motor: r.placa + r.texto"),
    ("Fondo desenfocado + contenido", "El video sigue desenfocado y con texto, lista o tarjeta encima.", "motor: r.desenfoque / r.checklist"),
    ("Lista con íconos", "Ítems que entran uno por uno, cada uno con su ícono.", "motor: r.checklist con íconos"),
    ("Paso a paso numerado", "01 · 02 · 03 mientras lo explicás.", "motor: r.texto / efectos: lineup"),
    ("Grabación de pantalla con zoom", "Tu compu o celular con acercamientos y resaltados.", "HyperFrames (agent-cursor, browser-device-stage) o ffmpeg zoompan"),
    ("Mockup de dispositivo", "Tu web, app o post dentro de un celular o laptop.", "HyperFrames: browser-device-stage / app-showcase"),
    ("Antes y después", "Un barrido que revela el cambio.", "efectos: swipe / HyperFrames: before-after-wipe"),
    ("Collage o mosaico", "Grilla de 3 o 4 clips o fotos que se arma.", "ffmpeg xstack / HyperFrames"),
    ("Marco editorial o revista", "Tu video enmarcado con títulos tipo revista.", "efectos: cover-star (look=editorial)"),
    ("Solo texto sobre clip estético", "Texto que se lee sobre un clip lindo, sin hablar a cámara.", "motor sobre tu b-roll"),
    ("Entrevista o dos personas", "Cortes entre cámaras y nombre en un zócalo.", "cortes + motor: zócalo"),
    ("Testimonio o prueba social", "Captura de un mensaje o reseña, con estrellas.", "motor: r.tarjeta + íconos estrella"),
    ("Datos animados", "Números que suben, barras o porcentajes.", "efectos: liquid-glass-graph / HyperFrames: data-chart"),
    ("Reacción o dueto", "Otro video arriba y vos abajo reaccionando.", "ffmpeg vstack + motor"),
    ("Carrusel en video", "Secuencia de fotos o placas con transición.", "kit/carrusel.py + ffmpeg"),
    ("Zócalo de identificación", "Tu nombre y rol en una franja con tu estilo.", "motor: r.placa parcial + r.texto / HyperFrames: lt-clean-bar"),
    ("Ranking", "Posiciones 3, 2, 1 que se revelan mientras las nombrás.", "motor: r.texto / HyperFrames"),
    ("Verdadero o falso", "Afirmaciones que aparecen y vuelan a su categoría.", "HyperFrames"),
    ("A vs B en columnas", "Dos columnas de conceptos; al final una se apaga.", "motor: r.texto en dos columnas"),
    ("Burbujas de chat o comentarios", "Mensajes tipo WhatsApp alrededor tuyo.", "efectos: messages"),
    ("Caja de comentario como CTA", "Un campo de comentario que escribe tu palabra clave y se envía.", "motor: r.barra_comentario / efectos: comment-box"),
    ("Fondo con patrón + video enmarcado", "Patrón de tu marca con el video grande encima.", "ffmpeg overlay + motor"),
    ("Placa de serie", "\"EPISODIO 02\" con estilo fijo, para contenido en serie.", "motor: r.placa + r.texto"),
    ("Voz en off o vlog", "Clips del día con tu voz grabada aparte y textos cortos.", "cortes + motor"),
    ("Título detrás de tu silueta", "El texto queda entre el fondo y vos.", "efectos: backdrop-word / huge-strike"),
    ("Vos recortada sobre fondo de marca", "Sin tu fondo real, sobre un fondo gráfico.", "efectos (máscara) + placa"),
    ("Fotos tipo Polaroid", "Fotos con marco blanco que entran inclinadas.", "motor: r.tarjeta con rot"),
    ("Círculo con texto curvo", "Tu video en un círculo con texto alrededor.", "ffmpeg geq + ASS"),
    ("Plano cinematográfico", "Bandas negras arriba y abajo, color de cine.", "ffmpeg drawbox + efectos: moody"),
    ("Reloj, capítulo o contador", "Hora que avanza, placa de capítulo o número que sube.", "efectos: countdown-flip / motor"),
    ("Checklist animado", "Ítems que se tildan de a uno.", "motor: r.checklist / efectos: todo, checklist"),
    ("Antes y después con cortina", "Una cortina que se desliza y revela el después.", "HyperFrames: before-after-wipe"),
    ("Tablero", "Alternás cámara con pantallas que explican un proceso.", "HyperFrames + motor"),
    ("Lista por pasos que se acumula", "Filas de color que se apilan a medida que las nombrás.", "motor: r.texto / r.placa"),
    ("Énfasis tipográfico", "Una frase chica de contexto y la palabra clave enorme.", "motor: r.titulo"),
    ("Anuncio dinámico", "Títulos, destacados y CTA con ritmo rápido. Para lanzamientos y promos.", "motor + efectos"),
    ("POV", "Un título de apertura fijo y subtítulos breves, nada más.", "motor: r.hook + r.subtitulos"),
]
seccion("formatos", "Tipos de video", "La estructura general del reel. Podés combinar 2 o 3.", [
    ("", [(f"F{i:02d}", n, d, c) for i, (n, d, c) in enumerate(FORMATOS, 1)]),
])

# ───────────────────────── HOOK ─────────────────────────
seccion("hook", "El hook (portada del reel)", "Lo primero que se ve, completo desde el primer cuadro, porque también es la portada en tu feed.", [
    ("Cómo se ve", [
        ("H1", "Editorial", "Frase chica + palabra protagonista en tu tipografía de acento, con la misma palabra gigante y transparente detrás.", "motor: r.hook(..., fantasma=)"),
        ("H2", "Impacto", "Palabra protagonista en mayúsculas, grande y contundente.", "motor: r.hook(..., mayus=True)"),
        ("H3", "Contraste", "Fondo desenfocado y oscuro con el texto claro encima.", "motor: r.desenfoque + r.hook(modo='sobre_oscuro')"),
        ("H4", "Hook + acercamiento", "El texto quieto y la cámara que se acerca de golpe en la palabra clave.", "motor: r.hook + efectos: lean-in"),
        ("H5", "Detrás de vos", "La palabra clave gigante detrás de tu cabeza.", "efectos: backdrop-word desde el cuadro 0 (revisar la portada)"),
    ]),
    ("Qué dice (si no tenés hook)", [
        ("HF1", "Contraste", "\"Todos hacen X. Yo hago Y.\"", "texto: proponer 3 hooks y que elija"),
        ("HF2", "Error común", "\"El error que hace que…\"", "texto"),
        ("HF3", "Promesa concreta", "\"En 30 segundos vas a saber…\"", "texto"),
        ("HF4", "Pregunta directa", "\"¿Te pasa que…?\"", "texto"),
        ("HF5", "Resultado primero", "\"Así pasé de X a Y.\"", "texto"),
        ("HF6", "Curiosidad", "\"Nadie habla de esto…\"", "texto"),
    ]),
])

# ───────────────────────── SUBTÍTULOS ─────────────────────────
seccion("subtitulos", "Subtítulos", "Siempre grandes y legibles. Elegí el estilo.", [
    ("", [
        ("S6", "Dos tipografías + clic", "Las palabras aparecen de a una con un clic suave: las de apoyo chicas y la palabra clave grande en cursiva, debajo.", "motor: r.subtitulos_mixtos(palabras_json, clave={...}) — sonido='paleta:click' (sonido=None sin clic)"),
        ("S1", "2 o 3 palabras, la que se dice resaltada", "El estilo más usado: bloques cortos y la palabra activa en tu color.", "motor: subtitulos (palabras=3, resaltar_activa=true)"),
        ("S2", "Palabra por palabra", "Una palabra por vez, muy dinámico.", "motor: subtitulos (palabras=1)"),
        ("S3", "En mayúsculas", "Todo en mayúsculas, más contundente.", "motor: subtitulos (mayusculas=true)"),
        ("S4", "Palabras clave en cursiva de acento", "Las palabras importantes cambian a tu tipografía de acento y tu color.", "motor: subtitulos(enfasis={...})"),
        ("S5", "Bajo el mentón", "Cerca de la cara, donde se mira.", "motor: subtitulos y≈1250"),
        ("S6", "En el pecho o más abajo", "Para cuando hay muchos elementos arriba.", "motor: subtitulos y≈1400 (sin pasar la zona segura)"),
        ("S7", "Sin subtítulos", "Solo si hay títulos que cuentan todo.", "no llamar a r.subtitulos"),
    ]),
])

# ───────────────────────── TEXTOS Y TÍTULOS ─────────────────────────
seccion("textos", "Títulos y textos en pantalla", "Recursos del motor, siempre con tus tipografías y colores.", [
    ("", [
        ("T01", "Título escalonado", "Dos líneas pegadas: una frase de apoyo y la palabra protagonista en otra tipografía, corrida a un costado.", "motor: r.titulo"),
        ("T02", "Palabra fantasma", "La palabra protagonista gigante y transparente detrás del título.", "motor: r.titulo(fantasma=) / r.fantasma"),
        ("T03", "Etiquetas flotantes", "Pastillas con texto que entran girando, una por cada cosa que nombrás.", "motor: r.chip"),
        ("T04", "Placa a pantalla completa", "Fondo liso de tu color con una frase grande.", "motor: r.placa + r.texto"),
        ("T05", "Fondo desenfocado + lista", "Tu video desenfocado con una lista que se tilda.", "motor: r.checklist"),
        ("T06", "Lista con íconos", "Cada ítem con su ícono (ver Íconos).", "motor: r.checklist con íconos"),
        ("T07", "Tarjeta con captura o foto", "Una captura, foto o flyer flotando con sombra.", "motor: r.tarjeta"),
        ("T08", "Caja de comentario CTA", "Un comentario que escribe tu palabra clave y se envía.", "motor: r.barra_comentario"),
        ("T09", "Zócalo con tu nombre", "Nombre y rol en una franja.", "motor: r.placa parcial + r.texto"),
        ("T10", "Número o dato grande", "Una cifra protagonista (\"6 h\", \"+300\").", "motor: r.texto en tipografía de acento"),
        ("T11", "Etiqueta de sección", "\"[ EJEMPLO ]\", \"[ PASO 2 ]\" arriba de un bloque.", "motor: r.checklist(etiqueta=) / r.texto"),
    ]),
])

# ───────────────────────── EFECTOS ─────────────────────────
EF = [
    # (fx, nombre, descripción, grupo)
    ("lean-in", "Acercamiento de golpe", "La cámara se acerca rápido en una palabra.", "Cámara y color"),
    ("slow-push", "Acercamiento lento de cine", "Se acerca despacio a tu cara mientras el fondo se desenfoca.", "Cámara y color"),
    ("locked-on", "Esquinas de enfoque", "Esquinas tipo cámara se enganchan a tu cara y te siguen.", "Cámara y color"),
    ("over-the-shoulder-zoom", "Zoom a la esquina con gráfico", "La cámara va a una esquina y aparece un gráfico que sube.", "Cámara y color"),
    ("moody", "Color ambiente", "Gradación de color: moody, blanco y negro, cálido, frío o pop.", "Cámara y color"),
    ("spotlight", "Foco de luz", "Se apagan las luces y quedás iluminada, con una palabra que brilla detrás.", "Cámara y color"),
    ("glitter-spotlight", "Foco dorado con brillos", "Rayos dorados detrás de tu cabeza y una palabra con brillo.", "Cámara y color"),
    ("timeline", "Look de edición", "Color rojo de cine con línea de tiempo y REC.", "Cámara y color"),
    ("rabbit-hole", "Túnel giratorio", "La imagen se mete dentro de sí misma girando.", "Cámara y color"),
    ("dot-reveal", "Imagen de puntos", "Tu imagen se arma con puntos de luz y después aparece completa.", "Cámara y color"),
    ("swipe", "Antes y después deslizante", "Una barra que pasa y cambia el look.", "Cámara y color"),
    ("backdrop-word", "Palabra gigante detrás de vos", "Una palabra enorme cae detrás de tu cabeza.", "Texto detrás de vos"),
    ("huge-strike", "Palabra tachada", "Una palabra gigante detrás tuyo y una línea roja que la tacha.", "Texto detrás de vos"),
    ("crayon-write", "Palabra escrita con crayón", "Un crayón escribe la palabra detrás tuyo y la subraya.", "Texto detrás de vos"),
    ("led-sign", "Cartel de luces", "Se baja la luz y un cartel luminoso se escribe detrás tuyo.", "Texto detrás de vos"),
    ("red-collage", "Collage rojo", "Vos en blanco y negro, una palabra roja gigante y tres frases que golpean.", "Texto detrás de vos"),
    ("pastel-word", "Palabra en fondo pastel", "Fondo lavanda, palabra gigante detrás y una tarjeta de perfil que te siguen.", "Texto detrás de vos"),
    ("match-cut", "Recortes de noticias", "Páginas de noticias que cortan sobre una palabra en un recuadro rojo.", "Texto detrás de vos"),
    ("cover-star", "Tapa de revista", "Te convertís en la tapa de una revista, con título detrás tuyo.", "Texto detrás de vos"),
    ("headline-box", "Titular en caja", "Acercamiento con un titular de dos líneas, la segunda en una caja.", "Títulos"),
    ("split-headline", "Titular que te empuja abajo", "Una tarjeta con titular baja y te deja en la mitad de abajo.", "Títulos"),
    ("tape-label", "Cinta con frase", "Una cinta con tu frase sobre el pecho.", "Títulos"),
    ("reject-stamp", "Sello", "Un sello grande cae sobre la pantalla.", "Títulos"),
    ("pause-point", "Pausa con flecha", "Congela la imagen y te señala con una flecha dibujada.", "Títulos"),
    ("scribble", "Garabatos de marcador", "Dibujos de marcador alrededor tuyo.", "Títulos"),
    ("select-resize", "Número que se agranda", "Un recuadro de selección agarra un número y lo agranda.", "Títulos"),
    ("the-bill", "Ticket impreso", "Tus instrucciones salen impresas como un ticket.", "Títulos"),
    ("todo", "Tarjeta de tareas", "Una tarjeta al costado que se va tildando mientras hablás.", "Listas y pasos"),
    ("checklist", "Lista que gira y se tilda", "Cada paso gira y se pone en verde.", "Listas y pasos"),
    ("apple-toggles", "Interruptores", "Una tarjeta de ajustes que prende sus interruptores de a uno.", "Listas y pasos"),
    ("lineup", "Fichas numeradas en abanico", "Fichas con números que se abren arriba de tu cabeza.", "Listas y pasos"),
    ("countdown-flip", "Cuenta regresiva", "Un reloj 3, 2, 1 arriba de tu cabeza.", "Listas y pasos"),
    ("tier-list", "Tabla de ranking", "Una tabla S/A/B donde algo sube al primer puesto.", "Listas y pasos"),
    ("shortcut-rain", "Lluvia de teclas", "Teclas de teclado que llueven detrás tuyo.", "Listas y pasos"),
    ("comment-box", "Comentario que se escribe", "Una barra de comentario escribe una palabra y la publica.", "Redes y prueba social"),
    ("tap", "Botón Seguir", "Aparece un botón Seguir que cambia a Siguiendo.", "Redes y prueba social"),
    ("messages", "Notificaciones de mensajes", "Mensajes que aparecen uno tras otro.", "Redes y prueba social"),
    ("liquid-glass-graph", "Gráfico que sube", "Una tarjeta de vidrio con un gráfico y un número que crece.", "Redes y prueba social"),
    ("reel-frame", "Tu video como reel", "El video se achica a una tarjeta de reel.", "Redes y prueba social"),
    ("noise", "Reels que se apilan", "Tus reels se apilan detrás tuyo.", "Redes y prueba social"),
    ("orbit", "Reels en órbita", "Tus reels giran alrededor de tu cabeza.", "Redes y prueba social"),
    ("carousel-spin", "Carrusel 3D de reels", "Tus reels giran a tu alrededor y se frenan.", "Redes y prueba social"),
    ("phone-fan", "Celulares en abanico", "Tus reels se abren como un abanico de celulares.", "Redes y prueba social"),
    ("fan-build", "Portadas en abanico", "Las portadas de tus reels se reparten detrás tuyo.", "Redes y prueba social"),
    ("profile-wall", "Pared de tu perfil", "Tu grilla llena la pared mientras un contador sube.", "Redes y prueba social"),
    ("place-in-grid", "Vos en tu grilla", "Te achicás al centro de tu grilla y aparecen tus reels alrededor.", "Redes y prueba social"),
    ("headline-wall", "Pared de titulares", "Titulares sobre vos que se apilan detrás.", "Redes y prueba social"),
    ("check-pills", "Pastillas que se marcan", "Fondo cuadriculado con pastillas que un cursor marca.", "Redes y prueba social"),
    ("broll-split", "Toma de apoyo arriba", "B-roll arriba con una etiqueta de precio y vos abajo.", "Redes y prueba social"),
    ("glass-widgets", "Widgets de vidrio", "Widgets esmerilados que flotan alrededor de tu cabeza.", "Redes y prueba social"),
    ("uninstall", "Desinstalar con glitch", "Una barra de desinstalación que rompe la imagen.", "Redes y prueba social"),
    ("wave-trim", "Onda de voz que se recorta", "Un panel con tu voz donde se recortan los silencios.", "Redes y prueba social"),
]
grupos_ef = {}
for fx, n, d, g in EF:
    grupos_ef.setdefault(g, []).append((f"E-{fx}", n, d, f"efectos: {fx.replace('glitter-spotlight', 'spotlight (look=sparkle)')}"))
seccion("efectos", "Efectos", "Siguen tu cara y nunca la tapan. Se adaptan a tus colores cuando el efecto lo permite.",
        list(grupos_ef.items()))

# ───────────────────────── TRANSICIONES ─────────────────────────
seccion("transiciones", "Transiciones y movimiento", "Cómo se pasa de un momento al otro. Tocá ▶ Ver para mirar cómo queda.", [
    ("Transiciones al cortar", [
        ("TR-quemado", "Quemado", "Destello cálido de película quemada que tapa el corte (el «Burn» de CapCut). Para cambios de tema con onda.", "motor: r.transicion(t, 'quemado')"),
        ("TR-flash", "Flash blanco", "Un destello blanco rápido. Limpio y luminoso.", "motor: r.transicion(t, 'flash')"),
        ("TR-zoom", "Zoom de golpe", "La imagen se acerca y vuelve en el corte. Da energía.", "motor: r.transicion(t, 'zoom')"),
        ("TR-desenfoque", "Desenfoque", "La imagen se desenfoca y vuelve a enfocar. Suave, para videos tranquilos.", "motor: r.transicion(t, 'desenfoque')"),
        ("TR-barrido", "Barrido rápido", "Un movimiento horizontal veloz, como girar la cámara.", "motor: r.transicion(t, 'barrido')"),
        ("TR-glitch", "Glitch de color", "Los colores se separan con ruido digital. Para temas de tecnología.", "motor: r.transicion(t, 'glitch')"),
    ]),
    ("Otros movimientos", [
        ("X01", "Corte seco", "Sin transición: lo más limpio y profesional.", "por defecto"),
        ("X02", "Acercamiento de golpe", "La cámara salta hacia vos en el cambio.", "efectos: lean-in"),
        ("X03", "Acercamiento lento", "Empuje suave de cine.", "efectos: slow-push"),
        ("X04", "Barrido", "Una barra que pasa y cambia la imagen.", "efectos: swipe / HyperFrames: before-after-wipe"),
        ("X05", "Flash editorial", "Un destello blanco con aire de revista.", "HyperFrames: editorial-flash-overlay"),
        ("X06", "Glitch", "Un salto digital con interferencia.", "HyperFrames (bloques de glitch) / efectos: uninstall"),
        ("X07", "Congelar en el golpe", "La imagen se congela un instante en el momento justo.", "HyperFrames: beat-freeze-cut"),
        ("X08", "Separación de color", "Los colores se separan como un efecto óptico.", "HyperFrames: chromatic-radial-split"),
        ("X09", "Zoom cinematográfico", "Un zoom amplio que lleva a la siguiente escena.", "HyperFrames: cinematic-zoom"),
        ("X10", "Entrada desenfocada", "El texto o la imagen aparecen desde desenfocado.", "HyperFrames: blur-in"),
        ("X11", "Letras que suben", "Las letras entran de abajo hacia arriba.", "HyperFrames: bottom-up-letters"),
        ("X12", "Sacudida de cámara", "Un temblor corto para dar impacto.", "HyperFrames: camera-shake"),
        ("X13", "Túnel giratorio", "La imagen se mete en sí misma.", "efectos: rabbit-hole"),
        ("X14", "Grano de película", "Textura de cine encima de todo el video.", "HyperFrames: grain-overlay"),
    ]),
])

# ───────────────────────── SONIDOS ─────────────────────────
seccion("sonidos", "Sonidos", "Tocá ▶ para escucharlos. Los que tienen nombre de CapCut son tus favoritos: buscalos en CapCut con ese nombre. La versión Libre se puede usar y compartir.", [
    ("Aparición de elementos", [
        ("SND-pop", "Pop", "Aparece una etiqueta, un emoji o un sticker. En CapCut: «pop! (tapping the mouth)».", "motor: r.sonido(t, 'paleta:pop') — libre en biblioteca/sonidos/libres/pop.mp3; en CapCut: buscar \"pop! (tapping the mouth)\""),
        ("SND-pop-suave", "Pop suave", "Más delicado, para marcas tranquilas.", "motor: r.sonido(t, 'paleta:pop-suave') — libre en biblioteca/sonidos/libres/pop-suave.mp3 (earshot: 'a soft pop')"),
        ("SND-burbuja", "Burbuja", "Pop redondo y divertido.", "motor: r.sonido(t, 'paleta:burbuja') — libre en biblioteca/sonidos/libres/burbuja.mp3 (earshot: 'a bubble pop')"),
        ("SND-acento-tierno", "Acento tierno", "Stickers y detalles lindos. En CapCut: «Cute accent sounds».", "motor: r.sonido(t, 'paleta:acento-tierno') — libre en biblioteca/sonidos/libres/acento-tierno.mp3; en CapCut: buscar \"Cute accent sounds\""),
        ("SND-guino", "Guiño", "Guiño o humor, un momento pícaro. En CapCut: «Cartoon-style wink».", "motor: r.sonido(t, 'paleta:guino') — libre en biblioteca/sonidos/libres/guino.mp3; en CapCut: buscar \"Cartoon-style wink\""),
        ("SND-chasquido", "Chasquido de dedos", "\"Así de fácil\": un cambio instantáneo. En CapCut: «Finger Snap».", "motor: r.sonido(t, 'paleta:chasquido') — libre en biblioteca/sonidos/libres/chasquido.mp3; en CapCut: buscar \"Finger Snap\""),
        ("SND-brillo", "Brillo", "Un destello para algo especial.", "motor: r.sonido(t, 'paleta:brillo') — libre en biblioteca/sonidos/libres/brillo.mp3 (earshot: 'a sparkle shine')"),
        ("SND-toque", "Toque", "Un toque suave, como tocar la pantalla.", "motor: r.sonido(t, 'paleta:toque') — libre en biblioteca/sonidos/libres/toque.mp3 (earshot: 'a soft tap')"),
        ("SND-beep", "Beep", "Señalar un dato o tapar una palabra. En CapCut: «Beep (short)».", "motor: r.sonido(t, 'paleta:beep') — libre en biblioteca/sonidos/libres/beep.mp3; en CapCut: buscar \"Beep (short)\""),
    ]),
    ("Transiciones", [
        ("SND-woosh", "Woosh", "Transición suave o un título que entra. En CapCut: «Woosh».", "motor: r.sonido(t, 'paleta:woosh') — libre en biblioteca/sonidos/libres/woosh.mp3; en CapCut: buscar \"Woosh\""),
        ("SND-swoosh", "Swoosh", "Cambio de escena rápido. En CapCut: «Swoosh(1094921)».", "motor: r.sonido(t, 'paleta:swoosh') — libre en biblioteca/sonidos/libres/swoosh.mp3; en CapCut: buscar \"Swoosh(1094921)\""),
        ("SND-swish-rapido", "Swish rápido", "Varios elementos que entran rápido, uno atrás del otro. En CapCut: «Rapid swish».", "motor: r.sonido(t, 'paleta:swish-rapido') — libre en biblioteca/sonidos/libres/swish-rapido.mp3; en CapCut: buscar \"Rapid swish\""),
        ("SND-woosh-choque", "Woosh con choque", "Transición dramática con impacto. En CapCut: «Crashing woosh».", "motor: r.sonido(t, 'paleta:woosh-choque') — libre en biblioteca/sonidos/libres/woosh-choque.mp3; en CapCut: buscar \"Crashing woosh\""),
        ("SND-whoosh-grande", "Whoosh grande", "Barrido potente para un cambio importante.", "motor: r.sonido(t, 'paleta:whoosh-grande') — libre en biblioteca/sonidos/libres/whoosh-grande.mp3 (earshot: 'a big cinematic whoosh')"),
        ("SND-zoom", "Zoom", "Acompañar un zoom o un acercamiento. En CapCut: «Gust zoom sound».", "motor: r.sonido(t, 'paleta:zoom') — libre en biblioteca/sonidos/libres/zoom.mp3; en CapCut: buscar \"Gust zoom sound\""),
        ("SND-cambio-de-escena", "Cambio de escena", "Cambio de tema con aire de película. En CapCut: «Cinematic/scene change».", "motor: r.sonido(t, 'paleta:cambio-de-escena') — libre en biblioteca/sonidos/libres/cambio-de-escena.mp3; en CapCut: buscar \"Cinematic/scene change\""),
        ("SND-deslizar", "Deslizar", "Un dedo que desliza.", "motor: r.sonido(t, 'paleta:deslizar') — libre en biblioteca/sonidos/libres/deslizar.mp3 (earshot: 'a swipe')"),
        ("SND-papel", "Papel", "Una hoja que se da vuelta.", "motor: r.sonido(t, 'paleta:papel') — libre en biblioteca/sonidos/libres/papel.mp3 (earshot: 'a paper page turn')"),
        ("SND-bajada", "Bajada", "Sonido que baja, para cerrar o relajar.", "motor: r.sonido(t, 'paleta:bajada') — libre en biblioteca/sonidos/libres/bajada.mp3 (earshot: 'a downlifter')"),
        ("SND-ola-en-reversa", "Ola en reversa", "Crece hacia el corte.", "motor: r.sonido(t, 'paleta:ola-en-reversa') — libre en biblioteca/sonidos/libres/ola-en-reversa.mp3 (earshot: 'a reverse swell')"),
    ]),
    ("Tensión e impacto", [
        ("SND-riser", "Subida de tensión", "Tensión que sube antes de revelar algo. En CapCut: «RISER_01».", "motor: r.sonido(t, 'paleta:riser') — libre en biblioteca/sonidos/libres/riser.mp3; en CapCut: buscar \"RISER_01\""),
        ("SND-riser-cinematico", "Subida de cine", "Suspenso de película: intro o gran revelación. En CapCut: «riser cinematic looming».", "motor: r.sonido(t, 'paleta:riser-cinematico') — libre en biblioteca/sonidos/libres/riser-cinematico.mp3; en CapCut: buscar \"riser cinematic looming\""),
        ("SND-titulo-pelicula", "Título de película", "Título de apertura tipo película. En CapCut: «Movie title».", "motor: r.sonido(t, 'paleta:titulo-pelicula') — libre en biblioteca/sonidos/libres/titulo-pelicula.mp3; en CapCut: buscar \"Movie title\""),
        ("SND-acento-largo", "Acento mágico", "Remarcar un momento importante. En CapCut: «Sound effects of long…».", "motor: r.sonido(t, 'paleta:acento-largo') — libre en biblioteca/sonidos/libres/acento-largo.mp3; en CapCut: buscar \"Sound effects of long…\""),
        ("SND-golpe", "Golpe", "Golpe seco para remarcar una palabra.", "motor: r.sonido(t, 'paleta:golpe') — libre en biblioteca/sonidos/libres/golpe.mp3 (earshot: 'a hit impact')"),
        ("SND-golpe-grave", "Golpe grave", "Un golpe profundo que se siente.", "motor: r.sonido(t, 'paleta:golpe-grave') — libre en biblioteca/sonidos/libres/golpe-grave.mp3 (earshot: 'a sub drop')"),
        ("SND-boom", "Boom", "Impacto de cine.", "motor: r.sonido(t, 'paleta:boom') — libre en biblioteca/sonidos/libres/boom.mp3 (earshot: 'a cinematic boom')"),
        ("SND-sello", "Sello", "Un sello que cae.", "motor: r.sonido(t, 'paleta:sello') — libre en biblioteca/sonidos/libres/sello.mp3 (earshot: 'a stamp thump')"),
        ("SND-firma-de-marca", "Firma de marca", "Cierre corto, tipo logo.", "motor: r.sonido(t, 'paleta:firma-de-marca') — libre en biblioteca/sonidos/libres/firma-de-marca.mp3 (earshot: 'a short logo sting')"),
    ]),
    ("Respuestas y reacciones", [
        ("SND-correcto", "Respuesta correcta", "Acierto, ✅, \"así sí\". En CapCut: «Right answer».", "motor: r.sonido(t, 'paleta:correcto') — libre en biblioteca/sonidos/libres/correcto.mp3; en CapCut: buscar \"Right answer\""),
        ("SND-incorrecto", "Respuesta incorrecta", "Error o mito, ❌, \"así no\". En CapCut: «Wrong answer».", "motor: r.sonido(t, 'paleta:incorrecto') — libre en biblioteca/sonidos/libres/incorrecto.mp3; en CapCut: buscar \"Wrong answer\""),
        ("SND-buzzer", "Buzzer de error", "Error fuerte, \"esto no se hace\". En CapCut: «Buzzer sound».", "motor: r.sonido(t, 'paleta:buzzer') — libre en biblioteca/sonidos/libres/buzzer.mp3; en CapCut: buscar \"Buzzer sound\""),
        ("SND-frenazo-disco", "Frenazo de disco", "\"Pará todo\": un giro en la historia. En CapCut: «Sound when the record (scratch)».", "motor: r.sonido(t, 'paleta:frenazo-disco') — libre en biblioteca/sonidos/libres/frenazo-disco.mp3; en CapCut: buscar \"Sound when the record (scratch)\""),
        ("SND-exito", "Éxito", "Algo salió bien.", "motor: r.sonido(t, 'paleta:exito') — libre en biblioteca/sonidos/libres/exito.mp3 (earshot: 'a success sound')"),
        ("SND-ding", "Ding", "Campanita clara.", "motor: r.sonido(t, 'paleta:ding') — libre en biblioteca/sonidos/libres/ding.mp3 (earshot: 'a soft success chime')"),
        ("SND-me-gusta", "Me gusta", "Tres notas rápidas y alegres.", "motor: r.sonido(t, 'paleta:me-gusta') — libre en biblioteca/sonidos/libres/me-gusta.mp3 (earshot: 'a like twinkle')"),
        ("SND-notificacion", "Notificación", "Aviso de mensaje nuevo.", "motor: r.sonido(t, 'paleta:notificacion') — libre en biblioteca/sonidos/libres/notificacion.mp3 (earshot: 'a notification')"),
    ]),
    ("Pantalla y escritura", [
        ("SND-click-mouse", "Clic de mouse", "Clic en pantalla, en un botón o en \"link en la bio\". En CapCut: «Mouse click sound».", "motor: r.sonido(t, 'paleta:click-mouse') — libre en biblioteca/sonidos/libres/click-mouse.mp3; en CapCut: buscar \"Mouse click sound\""),
        ("SND-click", "Clic", "Seleccionar o tildar una opción. En CapCut: «click».", "motor: r.sonido(t, 'paleta:click') — libre en biblioteca/sonidos/libres/click.mp3; en CapCut: buscar \"click\""),
        ("SND-interruptor", "Interruptor", "Un switch que se prende.", "motor: r.sonido(t, 'paleta:interruptor') — libre en biblioteca/sonidos/libres/interruptor.mp3 (earshot: 'a toggle switch on')"),
        ("SND-tipeo", "Tipeo", "Texto que aparece letra por letra, un chat o un buscador. En CapCut: «Typing Click sound».", "motor: r.sonido(t, 'paleta:tipeo') — libre en biblioteca/sonidos/libres/tipeo.mp3; en CapCut: buscar \"Typing Click sound\""),
        ("SND-tecla", "Tecla", "Una palabra o un dato que aparece. En CapCut: «Typing Single sound».", "motor: r.sonido(t, 'paleta:tecla') — libre en biblioteca/sonidos/libres/tecla.mp3; en CapCut: buscar \"Typing Single sound\""),
        ("SND-lapiz", "Lápiz", "Escritura a mano.", "motor: r.sonido(t, 'paleta:lapiz') — libre en biblioteca/sonidos/libres/lapiz.mp3 (earshot: 'a pen writing')"),
        ("SND-camara", "Cámara de fotos", "Foto o captura de pantalla. En CapCut: «[Camera] Sound effect».", "motor: r.sonido(t, 'paleta:camara') — libre en biblioteca/sonidos/libres/camara.mp3; en CapCut: buscar \"[Camera] Sound effect\""),
        ("SND-obturador", "Obturador", "Pantallazo rápido. En CapCut: «click (camera shutter)».", "motor: r.sonido(t, 'paleta:obturador') — libre en biblioteca/sonidos/libres/obturador.mp3; en CapCut: buscar \"click (camera shutter)\""),
        ("SND-datos", "Datos y métricas", "Números, métricas o resultados. En CapCut: «Data analysis».", "motor: r.sonido(t, 'paleta:datos') — libre en biblioteca/sonidos/libres/datos.mp3; en CapCut: buscar \"Data analysis\""),
        ("SND-enviar", "Enviar", "Mensaje que sale.", "motor: r.sonido(t, 'paleta:enviar') — libre en biblioteca/sonidos/libres/enviar.mp3 (earshot: 'a message sent swoosh')"),
        ("SND-recibir", "Recibir", "Mensaje que llega.", "motor: r.sonido(t, 'paleta:recibir') — libre en biblioteca/sonidos/libres/recibir.mp3 (earshot: 'a message received')"),
        ("SND-caja-registradora", "Caja registradora", "Para ventas y precios.", "motor: r.sonido(t, 'paleta:caja-registradora') — libre en biblioteca/sonidos/libres/caja-registradora.mp3 (earshot: 'a cash register')"),
    ]),
    ("Festejo y música", [
        ("SND-aplausos", "Aplausos", "Logros, testimonios o cierre con festejo. En CapCut: «Cheers and applause».", "motor: r.sonido(t, 'paleta:aplausos') — libre en biblioteca/sonidos/libres/aplausos.mp3; en CapCut: buscar \"Cheers and applause\""),
        ("SND-musica-divertida", "Música divertida", "Música divertida de fondo (usar un tramo). En CapCut: «Funny video \"Carmen…\"».", "motor: r.sonido(t, 'paleta:musica-divertida') — libre en biblioteca/sonidos/libres/musica-divertida.mp3; en CapCut: buscar \"Funny video \"Carmen…\"\""),
    ]),
    ("Ambiente", [
        ("SND-vaso", "Toque de vidrio", "Un toque suave en una copa.", "motor: r.sonido(t, 'paleta:vaso') — libre en biblioteca/sonidos/libres/vaso.mp3 (earshot: 'a light tap on a glass')"),
        ("SND-puerta", "Puerta", "Una puerta que se abre.", "motor: r.sonido(t, 'paleta:puerta') — libre en biblioteca/sonidos/libres/puerta.mp3 (earshot: 'a door opening')"),
        ("SND-toc-toc", "Toc toc", "Golpe en la puerta.", "motor: r.sonido(t, 'paleta:toc-toc') — libre en biblioteca/sonidos/libres/toc-toc.mp3 (earshot: 'knocking on a door')"),
        ("SND-reloj", "Reloj", "Tic tac.", "motor: r.sonido(t, 'paleta:reloj') — libre en biblioteca/sonidos/libres/reloj.mp3 (earshot: 'a clock ticking')"),
        ("SND-pasos", "Pasos", "Pasos que se acercan.", "motor: r.sonido(t, 'paleta:pasos') — libre en biblioteca/sonidos/libres/pasos.mp3 (earshot: 'footsteps')"),
        ("SND-lluvia", "Lluvia", "De fondo, para un clima íntimo.", "motor: r.sonido(t, 'paleta:lluvia') — libre en biblioteca/sonidos/libres/lluvia.mp3 (earshot: 'rain')"),
        ("SND-viento", "Viento", "Viento suave de fondo.", "motor: r.sonido(t, 'paleta:viento') — libre en biblioteca/sonidos/libres/viento.mp3 (earshot: 'wind')"),
        ("SND-agua", "Agua", "Gotas de agua.", "motor: r.sonido(t, 'paleta:agua') — libre en biblioteca/sonidos/libres/agua.mp3 (earshot: 'water drip')"),
    ]),
    ("Otras opciones", [
        ("SND-descripto", "Un sonido que describo", "Escribí cuál querés en el campo de notas (\"una caja registradora\", \"aplausos\").", "earshot: descripción traducida al inglés"),
        ("SND-ninguno", "Sin efectos de sonido", "Solo tu voz (y tu música, si la pasás).", "no llamar a r.sonido"),
    ]),
])

# ───────────────────────── ÍCONOS ─────────────────────────
ICONOS = [("check", "Tilde"), ("estrella", "Estrella"), ("objetivo", "Objetivo"), ("personas", "Personas"),
          ("crecimiento", "Crecimiento"), ("corazon", "Corazón"), ("chat", "Chat"), ("reloj", "Reloj"),
          ("casa", "Casa"), ("idea", "Idea"), ("dinero", "Dinero"), ("camara", "Cámara"),
          ("calendario", "Calendario"), ("ubicacion", "Ubicación"), ("flecha", "Flecha"), ("rayo", "Rayo"),
          ("celular", "Celular"), ("regalo", "Regalo")]
seccion("iconos", "Íconos", "Para listas en reels y carruseles. Se dibujan con tus colores.", [
    ("", [(f"I-{k}", n, "", f"kit/iconos.py: '{k}'") for k, n in ICONOS]),
])

# ───────────────────────── COLOR ─────────────────────────
seccion("color", "Color y look del video", "El tono general de la imagen.", [
    ("", [
        ("L1", "Natural", "Tu video tal cual, solo corregido.", "sin gradación"),
        ("L2", "Cálido", "Tonos más dorados y cercanos.", "efectos: moody grade=warm"),
        ("L3", "Frío", "Tonos más azulados y limpios.", "efectos: moody grade=cool"),
        ("L4", "Blanco y negro", "En momentos puntuales, para dramatizar.", "efectos: moody grade=bw"),
        ("L5", "Moody", "Contraste suave y oscuro, más íntimo.", "efectos: moody grade=moody"),
        ("L6", "Pop", "Colores más vivos y saturados.", "efectos: moody grade=pop"),
        ("L7", "Cine", "Bandas negras arriba y abajo.", "ffmpeg drawbox + moody"),
    ]),
])

# ───────────────────────── CIERRE ─────────────────────────
seccion("cierre", "Cierre y llamado a la acción", "Siempre una sola acción.", [
    ("", [
        ("C1", "Comentá una palabra", "\"Escribime JORNADA\" con la caja de comentario que se escribe sola.", "motor: r.titulo + r.barra_comentario"),
        ("C2", "Seguime", "El botón Seguir que cambia a Siguiendo.", "efectos: tap"),
        ("C3", "Guardalo", "\"Guardalo para cuando…\"", "motor: r.titulo"),
        ("C4", "Compartilo", "\"Mandáselo a alguien que…\"", "motor: r.titulo"),
        ("C5", "Link en la bio", "\"Link en mi bio\" con tu usuario.", "motor: r.titulo + r.texto"),
        ("C6", "Escribime por mensaje", "\"Escribime al DM\".", "motor: r.titulo / efectos: messages"),
        ("C7", "Placa final de marca", "Placa con tu color, tu nombre y tu usuario.", "motor: r.placa + r.texto"),
    ]),
])

# ───────────────────────── CARRUSELES ─────────────────────────
seccion("carruseles", "Carruseles: composiciones", "Para cada placa. Tu texto no se cambia: esto es solo diseño.", [
    ("Composiciones de placa", [
        ("CA", "Texto grande con aire", "Una frase fuerte sola.", "carrusel: tipo texto"),
        ("CB", "Texto + tu foto fundida", "Para cercanía e historias.", "carrusel: tipo foto"),
        ("CC", "Cita con comillas grandes", "Frases tuyas o testimonios.", "carrusel: tipo cita"),
        ("CD", "Lista con íconos o números", "Consejos y beneficios.", "carrusel: tipo lista (iconos)"),
        ("CE", "Comparación", "Antes/después, así sí / así no.", "carrusel: tipo comparacion"),
        ("CF", "Dato grande", "Un número protagonista.", "carrusel: tipo dato"),
        ("CG", "Mockup de celular o laptop", "Para mostrar tu trabajo.", "a mano en el HTML del carrusel"),
        ("CH", "Chat", "Conversación tipo WhatsApp.", "carrusel: tipo chat"),
        ("CI", "Captura enmarcada", "Reseñas y comentarios reales.", "a mano en el HTML del carrusel"),
        ("CJ", "Franja de color detrás de la frase", "Para destacar una idea.", "carrusel: ==frase=="),
        ("CK", "Paso a paso numerado", "Tutoriales.", "carrusel: tipo pasos"),
        ("CL", "Placa respiro", "Una frase corta entre placas cargadas.", "carrusel: tipo respiro"),
        ("CM", "Pregunta grande", "Para generar comentarios.", "carrusel: tipo pregunta"),
        ("CN", "Foto de fondo desenfocada", "Portadas y cierres.", "carrusel: tipo fondo_foto"),
        ("CO", "Checklist con tildes", "Requisitos y listas.", "carrusel: tipo lista (tildes)"),
    ]),
    ("Portada", [
        ("CP1", "Portada con tu foto", "Título arriba y tu foto fundida abajo.", "carrusel: portada con foto"),
        ("CP2", "Portada solo texto", "Título grande sobre tu color.", "carrusel: portada sin foto"),
        ("CP3", "Portada pregunta", "Una pregunta directa como gancho.", "carrusel: pregunta como placa 1"),
    ]),
    ("Destacados dentro del texto", [
        ("CX1", "Palabra en cursiva de acento", "Una palabra en tu tipografía de acento y tu color.", "carrusel: *palabra*"),
        ("CX2", "Franja de color", "Una frase con una franja detrás.", "carrusel: ==frase=="),
        ("CX3", "Negrita", "Una palabra más pesada.", "carrusel: **palabra**"),
    ]),
])


def todos():
    for s in SECCIONES:
        for _, items in s["grupos"]:
            for it in items:
                yield s, it
