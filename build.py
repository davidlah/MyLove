# Genera index.html a partir de las hojas de abajo.
# Uso: python3 build.py
# El HTML resultante NO depende de JavaScript (el visor de archivos del iPhone no lo ejecuta):
# el paso de hojas se hace con radios + CSS. El JS solo agrega el deslizar con el dedo si está disponible.

import html, math, pathlib, re

NOMBRE = "LAURA RUIZ"
TOTAL_HOJAS = 11

HOJAS = [
    {
        "titulo": "Hoy comenzamos tu regalo de cumpleaños",
        "parrafos": [
            "Estuve pensando mucho tiempo qué te podría dar y llegué a una conclusión: te quería dar algo que no se pudiera comprar, y que fuera en varias fases, para ir compensando todos esos cumpleaños en los que no estuve para decirte te amo, animarte y celebrar contigo tu existencia, que es demasiado importante para mí.",
            "Laura Ruiz… 9 letras… 9 días faltan para tu cumple. 9 días donde te voy a recordar lo importante que eres para mí.",
            "Cada día lleva una letra y una palabra que comienza por esa letra. Por ejemplo, hoy la L… mañana la A, y así… hasta llegar a tu cumpleaños.",
        ],
    },
    {
        "letra": "L",
        "palabra": "Luz",
        "imagen": "img/luz.jpg",
        "alt": "Laura sonriendo con los ojos cerrados entre los árboles",
        "foco": "50% 50%",
        "parrafos": [
            "La palabra de hoy es Luz (estaba muy difícil con la L, sorry jaja).",
            "## ¿Por qué luz?",
            "Luz. Si tuviera que resumir en una sola palabra todo lo que eres y todo lo que provocas en mí, no dudaría un segundo en elegir esa. Porque hay personas que iluminan un instante, y luego estás tú, que llegaste para cambiar por completo la claridad de mi vida.",
            "Tienes la sonrisa más hermosa que existe, una de esas que no solo se ven, sino que se sienten y lo transforman todo a su alrededor. No importa qué tan pesado haya sido el mundo afuera ni qué momento esté atravesando yo por dentro; basta tu sola presencia para que el ruido se calme y el alma me vuelva a sonreír. Tienes ese don inexplicable de tomar el día más gris, más oscuro o más difícil, y convertirlo en un lugar alegre, cálido y lleno de sentido con apenas mirarme o estar cerca.",
        ],
    },
    {
        "letra": "A",
        "palabra": "Auténtica",
        "imagen": "img/autentica.jpg",
        "alt": "Laura sacando la lengua, con su coctel Felicidad",
        "foco": "50% 30%",
        "parrafos": [
            "Auténtica. Pocas palabras podrían hacerle tanta justicia a quien eres, porque en un mundo que suele repetirse, llenarse de apariencias y parecerse demasiado, tú tienes la virtud de ser completamente irrepetible. Eres una mujer extraordinariamente hermosa, de esas que roban el aliento con solo llegar; pero lo que de verdad cautiva es todo lo que guardas detrás de esa belleza: tu manera genuina de pensar, de sentir y de habitar la vida siendo siempre fiel a ti misma.",
            "Me fascina escucharte porque contigo ninguna conversación es vacía ni pasajera. Siempre tienes algo interesante por decir, una idea distinta, un comentario inesperado o una forma tan propia de mirar las cosas que me atrapa y me deja queriendo oírte un rato más. Y al mismo tiempo, tienes esa magia tan tuya de sacarme una sonrisa o hacerme reír a carcajadas sin importar qué tan difícil, pesado o extraño esté siendo el momento; basta un instante contigo para que todo vuelva a sentirse ligero.",
            "No hay nadie como tú. De verdad, no existe nadie capaz de hacerme sentir tan bonito como lo haces tú con tus gestos, tu ternura, tus palabras y esa manera tan sincera de querer. A tu lado me siento cuidado, valorado y profundamente feliz, como si entre tanta gente hubiera encontrado justo el lugar donde quiero quedarme.",
            "Gracias por existir sin disfraces ni imitaciones… gracias por ser tan real, tan inolvidable y tan auténtica.",
        ],
    },
    {
        "letra": "U",
        "palabra": "Unión",
        "imagen": "img/union.jpg",
        "alt": "Nuestras manos entrelazadas, con el anillo",
        "parrafos": [
            "Más que una joya, ese anillo lleva el valor de mi palabra y es mi manera de recordarte siempre lo inmensamente importante que eres para mí.",
            "Es mi promesa sincera de estar siempre ahí para ti, en las buenas y en las difíciles; de cuidarte con ternura, mimarte en los pequeños detalles y hacerte sentir profundamente amada cada día. Porque elegir nuestra unión fue elegir caminar contigo y asegurarme de que nunca te falte un lugar seguro donde ser feliz.",
        ],
    },
    {
        "letra": "R",
        "palabra": "Relaxing time",
        "imagen": "img/relaxing.jpg",
        "alt": "Laura y yo sonriendo en el spa",
        "foco": "50% 50%",
        "parrafos": [
            "Relaxing time. En medio de la rutina, de las carreras del día y de todo lo que a veces nos exige la vida, tú eres ese respiro que lo calma todo. Eres mi descanso favorito, esa mujer tan hermosa, dulce y especial capaz de bajarle el volumen al ruido de mi mente con un solo abrazo y recordarme lo bonito que se siente simplemente estar en paz.",
        ],
    },
    {
        "letra": "A",
        "palabra": "Adrenalina",
        "imagen": "img/adrenalina.jpg",
        "alt": "Laura y yo con nuestros amigos",
        "foco": "50% 50%",
        "parrafos": [
            "Adrenalina. Porque así como contigo encuentro la paz más bonita, también descubro la emoción más viva de existir. Quiero que nunca se nos olvide que en esta vida no todo es calma, deberes ni rutina. También es demasiado importante divertirnos, dejarnos llevar, reírnos a carcajadas y coleccionar historias que nos hagan latir el corazón más rápido y nos dejen la sonrisa puesta por días.",
        ],
    },
    {
        "letra": "R",
        "palabra": "Road Trip",
        "imagen": "img/roadtrip.jpg",
        "alt": "Atardecer en la carretera, camino a casa",
        "aspecto": "4 / 3",
        "parrafos": [
            "La verdad es que contigo descubrí que el verdadero viaje nunca depende del mapa ni de la distancia. Mi plan favorito en el mundo no es una ciudad, ni una playa, ni un lugar lejano: mi plan favorito en el mundo siempre está en donde estés tú. No importa si salimos hacia lo desconocido o si simplemente nos sentamos sin rumbo fijo; basta tu presencia para que cualquier esquina se vuelva especial y cualquier camino tenga sentido.",
            "Sueño con seguir sumando kilómetros a tu historia, descubrir paisajes nuevos, perdernos sin mirar el reloj y llenar la vida de anécdotas que algún día recordaremos riéndonos. Porque lo que más quiero es conocer el mundo entero contigo de mi mano, compartiendo cada horizonte y teniendo la certeza de que, vaya a donde vaya, no hay mejor aventura ni mejor destino que estar a tu lado.",
        ],
    },
    {
        "letra": "U",
        "palabra": "Un lugar seguro",
        "imagen": "img/lugar-seguro.jpg",
        "alt": "Luces cálidas y una noche de juegos",
        "foco": "50% 50%",
        "parrafos": [
            "Un lugar seguro. Porque a tu lado comprendí que un hogar no está hecho de paredes ni de direcciones en un mapa, sino de la persona que te da paz en medio de cualquier tormenta. No importa el lugar en el que estemos ni qué tan lejos o cambiante sea el camino; tú siempre serás mi lugar seguro, ese rincón del mundo al que mi alma regresa para respirar tranquila, bajar la guardia y sentirse completamente en calma. Y así como tú eres ese refugio para mí, lo que más anhelo es ser siempre el tuyo: el abrazo que te sostenga cuando te sientas cansada y la certeza de que jamás tendrás que enfrentarlo todo sola.",
            "Mi mayor deseo es amarte con el alma entera, cuidarte en cada detalle, mimarte sin medida y protegerte durante toda mi vida. Quiero ser ese abrigo constante en los días grises, la mano firme que no te suelta cuando algo se pone difícil y el cariño sincero que nunca te hace dudar de lo valiosa que eres.",
        ],
    },
    {
        "letra": "I",
        "palabra": "Inspiradora",
        "imagen": "img/inspiradora.jpg",
        "alt": "Laura y yo sonriendo en una selfie",
        "foco": "50% 50%",
        "parrafos": [
            "Inspiradora. Porque desde que llegaste a mi vida te convertiste en mi musa, en esa fuerza tranquila pero imparable que despierta mis ganas de ir siempre más allá. No necesitas dar discursos ni hacer grandes esfuerzos para motivarme; me basta mirarte, escuchar cómo sueñas y sentir tu forma tan genuina de querer para que algo dentro de mí se encienda y me empuje a dar lo mejor.",
            "Eres mi motivo para salir adelante incluso en los días en que el cansancio pesa o el camino se pone cuesta arriba, porque contigo entendí que cualquier reto se vuelve más grande cuando uno tiene un propósito claro y alguien tan valiosa al lado. Me inspiras a ser mejor persona, a crecer, a no conformarme y a pulir cada parte de mí; no por obligación, sino porque tú mereces siempre mi mejor versión. Eres mi musa para ir tras mis metas, para levantarme cuando dudo, para cuidar lo que somos… eres, en definitiva, mi impulso para todo.",
        ],
    },
    {
        "letra": "Z",
        "palabra": "Omar Courtz",
        "imagen": "img/omar-courtz.jpg",
        "alt": "Entradas para Omar Courtz en Medellín, 2027",
        "foco": "50% 50%",
        "aspecto": "2 / 1",
        "parrafos": [
            "Ya es la última letra, pero no el último mensaje lindo. Esta me costó un montón porque quería algo con peso de verdad: una palabra o una actividad que nos uniera más o que tuviera un significado especial para compartir contigo.",
            "Aunque si lo pienso bien, sí lo tiene. Hoy no habrá palabra ni actividad; hoy es solo la Z de Omar Courtz, jajaja. Pero igual le encontré su sentido: esta Z es la excusa perfecta para recordarte que no importa el día, la fecha ni el lugar, siempre te voy a querer hacer sentir especial y amada. Solo porque eres la mujer que amo y a la que quiero dedicarle el resto de mis días.",
            "A la que quiero ver al despertar y también al acostarme. A la que quiero ver sonreír, llorar por un video de TikTok, llenarse de energía con una canción y hasta enojarse cuando suelto un comentario fuera de lugar.",
            "Te amo con todo lo que soy y amo todo lo que eres.",
        ],
    },
    {
        "titulo": "Feliz no cumpleaños",
        "pie": "Sin letra",
        "acceso": True,
        "parrafos": [
            "Ya no hay letras, ya no hay palabras del día, y tampoco estás cumpliendo años. Pasó la fecha, se apagaron las velas, y aun así quiero escribirte, porque contigo nunca hizo falta una ocasión.",
            "Estas semanas te dije que eras mi Luz, mi mujer auténtica, mi unión, mi momento de relajarme, mi adrenalina, mi compañera de ruta, mi lugar seguro y mi inspiración. Y todo eso sigue siendo cierto hoy, y lo será mañana. Las letras se acabaron, pero lo que significaban no.",
            "Tú sigues siendo mi centro de atención, igual que ayer y que hace un mes. No por un día especial, sino porque eres la mujer que amo. Quiero hacerte feliz los 365 días del año: los días fáciles, los pesados, los de risa. Y también los días en que simplemente estés cansada y necesites que alguien te abrace sin preguntar nada.",
            "Quiero compartir mi vida contigo, con todo lo que eso trae: lo grande, lo pequeño y lo cotidiano.",
            "Así que esta carta no tiene letra ni palabra, ni un motivo. Solo dice lo que ya sabes: te elijo hoy, mañana y todos los días que vengan.",
            "Te amo, Laura. Con todo lo que soy.",
        ],
    },
]

# ---------------------------------------------------------------------------

e = html.escape
letras_nombre = [c for c in NOMBRE if c != " "]
reveladas = sum(1 for h in HOJAS if h.get("letra"))


def portada():
    acc = [k for k, h in enumerate(HOJAS, 1) if h.get("acceso")]
    nuevo = (f'<label class="cover-new" for="p{acc[-1]}"><b>¡NUEVO!</b>Feliz no cumpleaños &rarr;</label>' if acc else "")
    i, spans = 0, []
    for c in NOMBRE:
        if c == " ":
            spans.append('<span class="gap"></span>')
        else:
            spans.append(f'<span class="{"on" if i < reveladas else ""}">{c}</span>')
            i += 1
    return f"""
      <div class="frame">
        <small>Un regalo en {len(letras_nombre)} días</small>
        <h1>Para Laura</h1>
        <div class="sub">una carta, una hoja a la vez</div>
        <div class="letters">{''.join(spans)}</div>
        {nuevo}
      </div>
      <div class="hint">toca la portada o las flechas &rarr;</div>"""


def hoja(h, n):
    chars = sum(len(p) for p in h["parrafos"]) + (120 if h.get("letra") else 60) + (450 if h.get("imagen") else 0)
    largo = sum(len(p) for p in h["parrafos"]) + (350 if h.get("imagen") else 0) > 900
    k = max(0.93, min(1.05, math.sqrt(900 / chars)))  # escala de letra para que quepa sin scroll
    if h.get("letra"):
        dia = sum(1 for x in HOJAS[:n] if x.get("letra"))
        head = f"""
        <div class="letter-head">
          <div class="letter-day">Día {dia} de {len(letras_nombre)}</div>
          <div class="letter-badge">{e(h['letra'])}</div>
          <div class="letter-word">{e(h['palabra'])}</div>
        </div>
        <div class="ornament">✦ ✦ ✦</div>"""
        pie = f"{e(h['letra'])} · {e(h['palabra'])}"
    elif h.get("acceso"):
        head = f'<div class="tagbox"><span class="tag">✦ Carta nueva ✦</span></div><h2 class="shine">{e(h["titulo"])}</h2><div class="ornament">♥ ✦ ♥ ✦ ♥</div>'
        pie = h.get("pie", "Para ti")
    else:
        head = f'<h2>{e(h["titulo"])}</h2><div class="ornament">✦ ✦ ✦</div>'
        pie = h.get("pie", "Para ti")
    foto = (
        f'<figure class="photo"><img src="{e(h["imagen"])}" alt="{e(h.get("alt", ""))}" loading="lazy" style="object-position:{e(h.get("foco", "50% 58%"))};aspect-ratio:{e(h.get("aspecto", "1 / 1"))}"></figure>'
        if h.get("imagen") else ""
    )
    body = foto + "".join(
        f"<h3>{e(p[3:])}</h3>" if p.startswith("## ") else f"<p>{e(p)}</p>"
        for p in h["parrafos"]
    )
    fx = ""
    if h.get("acceso"):
        icons = ["❤", "✦", "💗", "✨", "🎉", "💖", "❤", "✦", "🎈", "💗", "✨", "💖"]
        fx = '<div class="fx">' + "".join(
            f'<i style="left:{(7 + 8 * j) % 94}%;font-size:{14 + (j * 5) % 14}px;animation-duration:{7 + (j * 3) % 6}s;animation-delay:{-(j * 1.7) % 9:.1f}s">{ic}</i>'
            for j, ic in enumerate(icons)
        ) + "</div>"
    return f"""
      {fx}<div class="inner"><div class="content" style="--k:{k:.3f}">{head}{body}</div></div>
      <div class="footer"><span>{pie}</span>{'<span class="more">desliza ↓</span>' if largo else ''}<span>Hoja {n} de {TOTAL_HOJAS}</span></div>""", pie


def proxima():
    sig = letras_nombre[reveladas] if reveladas < len(letras_nombre) else ""
    return f"""
      <div class="inner"><div class="content soon-c">
        <div class="big">Continuará…</div>
        <div>La siguiente hoja llega mañana.<br>Guárdame un espacio en tu día.</div>
        {f'<div class="next">{sig}</div>' if sig else ''}
      </div></div>"""


paginas = [("cover", portada(), "Portada")]
for i, h in enumerate(HOJAS, 1):
    contenido, _ = hoja(h, i)
    paginas.append(("nuevo" if h.get("acceso") else "", contenido, f"{i} / {TOTAL_HOJAS}"))
if len(HOJAS) < TOTAL_HOJAS:
    paginas.append(("soon", proxima(), "Mañana"))

N = len(paginas)

radios = "\n".join(
    f'<input type="radio" name="pg" id="p{i}" class="st"{" checked" if i == 0 else ""}>' for i in range(N)
)

pages_html = []
for i, (cls, contenido, _) in enumerate(paginas):
    nxt = f'<label for="p{i+1}" class="tap"></label>' if i == 0 else ""
    pages_html.append(
        f'<div class="page pg{i} {cls}" style="z-index:{N - i}">'
        f'<div class="face front">{contenido}{nxt}</div></div>'
    )

navs = []
for i, (_, _, etiqueta) in enumerate(paginas):
    prev = f'<label for="p{i-1}" class="arrow">&#10094;</label>' if i > 0 else '<span class="arrow off">&#10094;</span>'
    nxt = f'<label for="p{i+1}" class="arrow">&#10095;</label>' if i < N - 1 else '<span class="arrow off">&#10095;</span>'
    navs.append(f'<div class="nav nav{i}">{prev}<div class="counter">{etiqueta}</div>{nxt}</div>')

# reglas CSS: en el estado k, las hojas 0..k-1 están volteadas; se muestra el nav k
flip_sel = ",\n".join(f"#p{k}:checked ~ .book .pg{j}" for k in range(N) for j in range(k))
nav_sel = ",\n".join(f"#p{k}:checked ~ .controls .nav{k}" for k in range(N))

acc = [i for i, h in enumerate(HOJAS, 1) if h.get("acceso")]
btn = (
    f'<label class="letter-btn" for="p{acc[-1]}" aria-label="Ir a la carta nueva"><b>&#9993;</b><i>Feliz no<br>cumpleaños</i></label>'
    if acc else ""
)

plantilla = pathlib.Path(__file__).with_name("plantilla.html").read_text(encoding="utf-8")
salida = (
    plantilla.replace("/*FLIP*/", flip_sel)
    .replace("/*NAV*/", nav_sel)
    .replace("<!--LASTBTN-->", btn)
    .replace("<!--RADIOS-->", radios)
    .replace("<!--PAGES-->", "\n".join(pages_html))
    .replace("<!--NAVS-->", "\n".join(navs))
)
pathlib.Path(__file__).with_name("index.html").write_text(salida, encoding="utf-8")
print(f"OK: {N} páginas ({len(HOJAS)} hojas)")
