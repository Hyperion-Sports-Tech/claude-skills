#!/usr/bin/env python3
"""revisar_es.py - revisión automática de prosa en español de Chile.

Encuentra lo que se puede buscar con patrones:

  variedad     palabras y formas de España, del Río de la Plata o de México
  calco        frases hechas del inglés traducidas literalmente
  falso-amigo  palabras que existen en español y significan otra cosa
  inflado      vocabulario de folleto
  molde        aperturas, cierres, conectores y ganchos de plantilla
  frase        contraste negativo, pregunta que se contesta sola, gerundio colgante
  formato      números, fechas y títulos con convención del inglés
  conteos      rayas, dos puntos de remate, punto y coma, ritmo de frases

Tres niveles:
  GRAVE     cambiar siempre (otra variedad, calcos fuertes)
  REVISAR   depende del contexto; el script solo avisa
  CONTEO    cifras del texto completo, con una referencia

No reemplaza la lectura. La estructura del texto (moraleja repetida, molde,
epílogo) no se puede detectar así; para eso está la pasada 2 del skill.

Uso:
  python3 revisar_es.py borrador.md
  python3 revisar_es.py a.md b.md
  cat borrador.md | python3 revisar_es.py -
  python3 revisar_es.py --json borrador.md      salida para máquinas
  python3 revisar_es.py --strict borrador.md    sale con 1 si hay algún GRAVE
  python3 revisar_es.py --lector latam b.md     lector fuera de Chile: no avisa
                                                por palabras de otros países de
                                                la región
  python3 revisar_es.py --permitir-voseo b.md   solo si el usuario pidió voseo
                                                de forma explícita

Para silenciar una línea, agrégale el texto `revisar-ignorar`.
"""

import argparse
import json
import re
import statistics
import sys

I = re.IGNORECASE

# (nivel, familia, etiqueta, patrón, sugerencia, flags, solo_cl)
# solo_cl=True: la regla solo corre cuando el lector es chileno.
R = []


def regla(nivel, familia, etiqueta, patron, sugerencia, flags=I, solo_cl=False):
    R.append((nivel, familia, etiqueta, re.compile(patron, flags), sugerencia, solo_cl))


# ---------------------------------------------------------------- variedad
regla("GRAVE", "variedad", "España: vosotros", r"\b(vosotr[oa]s|vuestr[oa]s?)\b", "ustedes, su")
regla("GRAVE", "variedad", "España: pronombre os", r"(?<![\w-])[Oo]s(?![\w-])", "les, los, las", flags=0)
regla("GRAVE", "variedad", "España: verbo en vosotros",
      r"\b(?!dieciséis\b|veintiséis\b)\w+(áis|éis)\b|\bsois\b", "forma de ustedes (tienen, pueden, son)")
regla("GRAVE", "variedad", "España: imperativo en vosotros",
      r"\b(mirad|tened|haced|venid|sabed|pensad|recordad|contad|decid|escribid|probad|disfrutad|descubrid|apuntad|seguid)\b",
      "miren, tengan, hagan…")
regla("GRAVE", "variedad", "Río de la Plata: voseo",
      r"\b(vos|tenés|querés|podés|sabés|hacés|decís|venís|andá|mirá|hacé|vení|probá|entrá|"
      r"fijate|contame|pasame|avisame|decime|escribime|mandame|"
      r"registrate|inscribite|sumate|anotate|suscribite|enterate|animate|acercate|quedate)\b|(?<![A-Z])\bsos\b",
      "tú: tienes, quieres, mira, cuéntame, regístrate", flags=0)
regla("GRAVE", "variedad", "España: léxico",
      r"\b(ordenador(es)?|mola[ns]?|guay|zumos?|patatas?|chaval(es)?|curr(ar|o|a)|vídeos?|"
      r"enfad\w+|aparca\w+)\b|\ben plan\b|\ba por\b",
      "computador, bacán, jugo, papa, video, enojarse, estacionar, ir por")
regla("GRAVE", "variedad", "España: vale",
      r"(^|[¡¿,.;:]\s*)vale\s*[,.!?]|¿vale\?", "ya, bueno, perfecto, ¿te parece?")
regla("GRAVE", "variedad", "España: coger", r"\bcog(er|e|es|en|emos|í|ió|ieron|iendo|ido)\b|\bcoj(a|as|an|amos)\b",
      "tomar, agarrar")
regla("REVISAR", "variedad", "España: el móvil, el portátil",
      r"\b(el|tu|su|mi|un|al|del|los|tus|sus|mis)\s+(móvil(es)?|portátil(es)?)\b", "celular, notebook")
regla("REVISAR", "variedad", "España: interfaz",
      r"\b(introduce|introduzca)\s+(tu|su|el|la|los|las|un|una)\b|\b(pulsa|pulse|pincha|pinche)\b|"
      r"\b(date|darse|dar|dado|dese) de alta\b|\bcesta\b|\bficheros?\b|\bgastos de envío\b",
      "ingresa, haz clic, regístrate, carro de compras, archivo, costo de envío")
regla("REVISAR", "variedad", "España: echar un vistazo", r"\bech\w+ un vistazo\b", "revisar, darle una mirada")
regla("REVISAR", "variedad", "España: pretérito compuesto",
      r"\b(he|has|ha|hemos|han)\s+(?!sido\b)\w+(ado|ido|to|cho|so)\b",
      "pretérito simple para acciones terminadas (hablé, lanzamos). Se queda si el período sigue abierto")
regla("GRAVE", "variedad", "España: deporte",
      r"\b(míster|penaltis?|derbi|derbis|taquillas?|equipaci(ón|ones)|centrocampistas?|guardametas?|"
      r"melés?|placajes?|placar|placó|talonador(es)?|baloncesto)\b|\bgolpes? de castigo\b|\bfarolillo rojo\b",
      "DT, penal, clásico, boletería, camiseta, volante, arquero, scrum, tackle, hooker, básquetbol")
regla("REVISAR", "variedad", "España o México: deporte (según contexto)",
      r"\b(aficionad[oa]s?|afición|patrocin\w+|plantillas?|porter[oa]s?|vestuarios?|jornadas?|prórrogas?|"
      r"ensayos?)\b|\bterreno de juego\b|\bfuera de juego\b|\bsaques? de esquina\b|\bcampo de juego\b",
      "hincha, hinchada, auspiciador o sponsor, plantel, arquero, camarín, fecha, alargue, try, cancha, offside, córner",
      solo_cl=True)
regla("GRAVE", "variedad", "México: léxico",
      r"\b(platic\w+|ahorita|chamba|playeras?|padrísim\w+|órale)\b|\bchec(ar|a|as|o|amos|an|ó|aron|ando)\b",
      "conversar, ahora, trabajo, camiseta, revisar", solo_cl=True)
regla("REVISAR", "variedad", "Otro país: léxico (según lector)",
      r"\b(computadoras?|boletos?|alquil\w+|laptops?|remeras?)\b|\bcarros?\b(?!\s+de\s+compra)",
      "computador, entrada, arriendo, notebook, polera, auto", solo_cl=True)

# ------------------------------------------------------------------- calco
CALCOS = [
    (r"\bal final del día\b", "al final, a fin de cuentas"),
    (r"\b(al|a un|a otro|del) (siguiente|próximo) nivel\b", "di qué mejora"),
    (r"\b(desbloque|desat)\w+\b[^.]{0,30}\bpotencial\b|\bliber\w+\b[^.]{0,20}\bpotencial\b", "aprovechar, sacarle partido"),
    (r"\bcambi\w+ (de|el|las reglas del) juego\b", "di qué cambia"),
    (r"\bhac\w+ la diferencia\b", "marcar la diferencia"),
    (r"\bmov\w+ la aguja\b", "notarse, cambiar el resultado"),
    (r"\ben el corazón de\b", "en el centro de, la base de"),
    (r"\bnaveg\w+ (los|las|por los|por las|estos|estas|un|una) (desafíos|retos|complejidad\w*|cambios|incertidumbre)\b", "enfrentar, manejar"),
    (r"\b(sumerg|adentr)\w+\b", "revisar, ver, entrar"),
    (r"\bvamos a desglosar\w*\b", "veámoslo por partes, o nada"),
    (r"\ben el mundo (actual|de hoy|acelerado|digital)\b|\ben la era (digital|de la)\b|\ben un mundo (cada vez|donde)\b", "borra la frase"),
    (r"\btom\w+ ventaja de\b", "aprovechar"),
    (r"\ben la misma página\b", "alineados, de acuerdo"),
    (r"\bfuera de la caja\b", "buscar otra forma"),
    (r"\bes por (eso|esto|ello) que\b", "por eso"),
    (r"\b(aquí|acá|ahí) es donde entra\b|\bes aquí donde\b", "reformula"),
    (r"\bya seas?\b[^.,;]{1,40}\bo\b", "elige un lector"),
    (r"\bhac\w+ sentido\b", "tener sentido (por escrito)"),
    (r"\bjueg\w+ un (rol|papel)\b|\bjugar un (rol|papel)\b", "cumplir un rol, tener un papel"),
    (r"\ben adición a\b", "además de"),
    (r"\ben orden (a|de)\b", "para"),
    (r"\btan pronto como sea posible\b", "lo antes posible, apenas pueda"),
    (r"\bespero que (este|el presente) (correo|mensaje|mail|email)\b|\bespero que te encuentres\b|\bespero que se encuentre\b", "Espero que estés bien, o directo al tema"),
    (r"\bno dud(es|e|en) en\b", "Cualquier duda, me avisas"),
    (r"\b(déja(me|nos)(lo)?|haz(me|nos)(lo)?|ház(me|nos)lo|déjanos) saber\b", "avísame, me cuentas"),
    (r"\bsiént(ete|ase|anse) libres? de\b", "si quieres…, o nada"),
    (r"\b(emocionad|entusiasmad|orgullos|encantad)[oa]s? de (anunciar|compartir|contar|presentar)\w*\b", "Les cuento que…"),
    (r"\bno pued\w+ esperar (a|para)\b", "tengo muchas ganas de"),
    (r"\bespero con ansias\b|\bmirando hacia adelante\b", "Quedo atento, Nos vemos el…"),
    (r"\bpor favor encuentr\w+ adjunt\w+\b|\bencontrarás adjunt\w+\b", "Te adjunto…"),
    (r"\bsegún nuestra conversación\b", "Como conversamos"),
    (r"\bgracias por (tu|su) tiempo y consideración\b", "Gracias"),
    (r"\b(mis )?mejores (deseos|saludos)\b", "Saludos, Un abrazo"),
    (r"\bhonrad[oa]s? y humild\w+\b|\bme siento humild\w+\b", "Es un honor, Gracias a…"),
    (r"\baprendizajes clave\b|\blecciones aprendidas\b", "lo que aprendí, o cuenta el caso"),
    (r"\besto es lo que (necesitas|debes|tienes que) saber\b|\btodo lo que (necesitas|debes|tienes que) saber\b", "borra y dilo"),
]
for pat, sug in CALCOS:
    regla("GRAVE", "calco", "calco del inglés", pat, sug)

regla("REVISAR", "calco", "calco suave (molesta si se repite)",
      r"\bcuando se trata de\b|\bel hecho de que\b|\ben términos de\b|\bte permite\b|\bles permite\b|\bnos permite\b|"
      r"\btener un impacto\b|\bpon\w+ el foco en\b|\bcomo resultado\b",
      "di la cosa directamente")

# ------------------------------------------------------------- falso amigo
FALSOS = [
    (r"\beventualmente\b", "con el tiempo, tarde o temprano"),
    (r"\basum\w+ que\b", "suponer que"),
    (r"\baplic\w+ (a|para) (un|una|el|la|este|esta|ese|esa) (trabajo|cargo|puesto|fondo|beca|programa|vacante|concurso)\b", "postular a"),
    (r"\bremov\w+\b|\bremuev\w+\b", "sacar, quitar, eliminar"),
    (r"\bdramáticamente\b", "mucho, de golpe"),
    (r"\bvirtualmente\b", "casi, prácticamente"),
    (r"\bdefinitivamente\b", "sin duda, claro (en español es 'para siempre')"),
    (r"\bfacilidades\b", "instalaciones (si era 'facilities')"),
    (r"\blocaci(ón|ones)\b", "lugar, sede"),
    (r"\bbill(ón|ones)\b", "mil millones (si era 'billion')"),
    (r"\bcomprensiv[oa]s?\b", "completo (si era 'comprehensive')"),
    (r"\brealiz\w+ que\b", "darse cuenta de que"),
]
for pat, sug in FALSOS:
    regla("REVISAR", "falso-amigo", "posible falso amigo", pat, sug)

# ----------------------------------------------------------------- inflado
INFLADO = (
    r"\b(potenci(ar|a|an|amos|ando|ó)|impuls(ar|a|an|amos|ando)|foment\w+|brind\w+|empoder\w+|apalanc\w+|"
    r"optimiz\w+|utiliz\w+|visualiz\w+|ecosistemas?|sinergias?|paradigmas?|panorama|holístic\w+|robust\w+|"
    r"disruptiv\w+|innovador(a|es|as)?|revolucionari\w+|transformador(a|es|as)?|crucial(es)?|"
    r"inquebrantable|vibrante|indeleble|epítome)\b|"
    r"\bsoluci(ón|ones) integral(es)?\b|\bde (vanguardia|clase mundial|primer nivel|última generación)\b|"
    r"\ba (tu|su) medida\b|\badaptad[oa]s? a (tus|sus) necesidades\b|\bsin fricci(ón|ones)\b|\bsin esfuerzo\b|"
    r"\bexperiencias? (única|inolvidable|inmersiva|sin igual)s?\b|\bpilar(es)? fundamental(es)?\b|\bpiedra angular\b|"
    r"\bpunto de inflexión\b|\bun antes y un después\b|\bmotor de cambio\b|\bpunta de lanza\b|\bde punta a punta\b|"
    r"\bpropuesta de valor\b|\b(aport|gener|agreg|entreg)\w+ valor\b|\bllev\w+ a cabo\b|\babraz\w+ (el|la|los|las)\b|"
    r"\b(el|tu|su|nuestro) viaje\b"
)
regla("REVISAR", "inflado", "vocabulario inflado", INFLADO, "la palabra corriente, o el dato concreto")

# ------------------------------------------------------------------- molde
regla("REVISAR", "molde", "apertura de plantilla",
      r"\b(hoy en día|cabe (destacar|mencionar|señalar)|es importante (destacar|señalar|mencionar|notar|tener en cuenta)|"
      r"vale la pena (destacar|mencionar|señalar)|no es ningún secreto|como todos sabemos|no cabe duda|resulta evidente|"
      r"a lo largo de los años|en este contexto|lo cierto es que)\b",
      "borra y parte por la idea")
regla("REVISAR", "molde", "cierre de plantilla",
      r"\b(en definitiva|en resumen|en conclusión|en última instancia|como hemos visto|para terminar|para concluir|"
      r"dicho esto|todo esto nos lleva|el futuro está en|es hora de dar)\b",
      "termina en la última idea útil")
regla("REVISAR", "molde", "conector de informe",
      r"\b(asimismo|adicionalmente|no obstante|por consiguiente|por ende|en este sentido|en esta línea|de esta manera|"
      r"de este modo|en aras de|a su vez|ahora bien)\b",
      "además, pero, por eso, así, o nada")
regla("REVISAR", "molde", "gancho o empatía de plantilla",
      r"\blo que nadie te (cuenta|dice)\b|\by aquí viene lo\b|\bspoiler\b|¿la mejor parte\?|\bno lo vas a creer\b|"
      r"\bsigue leyendo\b|\bimagina(te)? (que|por un momento|esto)\b|\bdéjame contarte\b|\bsé lo que estás pensando\b|"
      r"\bno estás sol[oa]\b|\btodos hemos estado ahí\b|\bla buena noticia es que\b|\bguía definitiva\b|"
      r"\by tú,? ¿?qué opinas\b|\bte leo en (los )?comentarios\b",
      "da el dato")
regla("REVISAR", "molde", "énfasis de relleno",
      r"\b(sin duda|sin lugar a dudas|realmente|verdaderamente|sumamente|genuinamente|honestamente|sinceramente|"
      r"literalmente|básicamente|simplemente|indudablemente)\b|\bjueg\w+ un papel (clave|fundamental)\b|"
      r"\bcobr\w+ (especial )?relevancia\b",
      "bórralo, salvo que contraste de verdad")

# ------------------------------------------------------------------- frase
regla("REVISAR", "frase", "contraste negativo",
      r"\bno (se trata|es|son|era|fue|hablamos|estamos hablando)( solo| sólo| simplemente| únicamente| solamente)?( de)?\b"
      r"[^.!?\n]{2,90}?[,;:.]\s+(sino|es|son|se trata de|era|fue)\b|"
      r"\bno (solo|sólo|solamente|únicamente)\b[^.!?\n]{2,90}?\bsino\b|"
      r"\bmás que (un|una|el|la)\b[^.!?\n]{2,60}?,\s+(es|son)\b|\bva(n)? más allá de\b",
      "di directamente lo que es")
regla("REVISAR", "frase", "pregunta que se contesta sola",
      r"¿[^?\n]{1,45}\?\s+[A-ZÁÉÍÓÚÑ][^.!?\n]{1,60}[.!]",
      "afirma: 'Las ventas subieron 30%'")
regla("REVISAR", "frase", "gerundio colgante",
      r",\s+(\w+ándo|\w+iéndo|\w+ando|\w+iendo|\w+yendo)(se|lo|la|los|las|le|les|nos)?\b[^.!?\n]{0,90}[.!?]",
      "verbo conjugado: '… y se consolidó', '… y superamos la meta'")
regla("REVISAR", "frase", "sujeto explícito repetible",
      r"\b[Nn]osotros (somos|creemos|ofrecemos|sabemos|entendemos|ayudamos|trabajamos|queremos|podemos|estamos|tenemos)\b",
      "sin 'nosotros', salvo contraste", flags=0)
regla("REVISAR", "frase", "adjetivo antepuesto de folleto",
      r"\b(un|una|nuestr[oa]|su|tu|el|la)\s+(innovador[a]?|potente|poderos[oa]|increíble|revolucionari[oa]|"
      r"dedicad[oa]|apasionad[oa]|emocionante|robust[oa]|excepcional|inigualable)\s+\w+",
      "adjetivo después del sustantivo, o di qué hace")
regla("REVISAR", "frase", "pasiva con ser",
      r"\b(fue|fueron|es|son|será|serán|ha sido|han sido|sea|sean)\s+\w+(ad|id)[oa]s?\s+por\b",
      "voz activa: 'El club lanzó…'")

# ----------------------------------------------------------------- formato
regla("REVISAR", "formato", "miles con coma o decimales con punto",
      r"(?<![\d.,])\d{1,3},\d{3}(?![\d])|(?<![\d.,])\d+\.\d{1,2}\s?%", "12.500 · 3,5%", solo_cl=False)
regla("REVISAR", "formato", "hora en formato de 12 horas", r"\b\d{1,2}(:\d{2})?\s?(AM|PM|am|pm|a\.m\.|p\.m\.)(?!\w)", "19:30", flags=0)
regla("REVISAR", "formato", "mes o día con mayúscula en medio de la frase",
      r"(?<=[a-záéíóúñ,] )(Enero|Febrero|Marzo|Abril|Mayo|Junio|Julio|Agosto|Septiembre|Octubre|Noviembre|Diciembre|"
      r"Lunes|Martes|Miércoles|Jueves|Viernes|Sábado|Domingo)\b",
      "minúscula: 8 de octubre, el jueves", flags=0)
regla("REVISAR", "formato", "abreviatura K o M para cifras", r"(?<![\w])[$]?\d+([.,]\d+)?\s?[kK]\b", "3 mil, 70.000", flags=0)

EMOJI = re.compile("[\U0001F300-\U0001FAFF☀-➿⬀-⯿\U0001F1E6-\U0001F1FF]")
URL = re.compile(r"https?://\S+|www\.\S+")
CODIGO_INLINE = re.compile(r"`[^`]*`")
ENLACE_MD = re.compile(r"\]\([^)]*\)")
MENOR = {"de", "del", "la", "el", "los", "las", "y", "o", "a", "en", "con", "por", "para", "un", "una", "que", "se",
         "tu", "su", "al", "e", "u", "sin", "es", "lo", "tus", "sus", "mi", "como", "más", "no", "ni"}


def limpiar(linea):
    linea = URL.sub(" ", linea)
    linea = CODIGO_INLINE.sub(" ", linea)
    linea = ENLACE_MD.sub("]", linea)
    return linea


def es_titulo_ingles(texto):
    palabras = re.findall(r"[A-Za-zÁÉÍÓÚÑáéíóúñü]+", texto)
    if len(palabras) < 3:
        return False
    resto = [p for p in palabras[1:] if p.lower() not in MENOR and not p.isupper()]
    if len(resto) < 2:
        return False
    mayus = sum(1 for p in resto if p[0].isupper())
    return mayus / len(resto) >= 0.75


def dos_puntos_de_remate(linea):
    """Cuenta dos puntos en prosa corrida: frase, dos puntos, más texto en la misma línea."""
    s = linea.strip()
    if not s or s.startswith(("#", "|", ">", "- **", "* **")):
        return 0
    s = re.sub(r"\d{1,2}:\d{2}", " ", s)                       # horas
    s = re.sub(r"^\s*([-*•]|\d+[.)])\s+", "", s)                # viñeta
    s = re.sub(r"^\*\*[^*]{1,60}:\*\*|^\*\*[^*]{1,60}\*\*:", "", s)  # etiqueta en negrita
    s = re.sub(r"^(Hola|Estimad[oa]s?|Querid[oa]s?|Buen[oa]s? (días|tardes|noches))\b[^:]{0,40}:", "", s, flags=I)
    s = re.sub(r"^[^:]{1,25}:\s", "", s) if re.match(r"^[A-ZÁÉÍÓÚÑ][\wáéíóúñ ]{0,24}:\s", s) and len(s.split(":")[0].split()) <= 3 else s
    n = 0
    for m in re.finditer(r":\s+\S", s):
        antes = s[:m.start()]
        if len(antes.split()) >= 4:
            n += 1
    return n


def frases_de(texto):
    texto = re.sub(r"\s+", " ", texto)
    partes = re.split(r"(?<=[.!?…])\s+(?=[\"“«¿¡A-ZÁÉÍÓÚÑ0-9])", texto)
    return [p.strip() for p in partes if len(re.findall(r"\w+", p)) > 0]


def revisar(texto, lector="cl", permitir_voseo=False):
    hallazgos = []
    lineas = texto.split("\n")
    en_codigo = False
    prosa = []          # (n, línea limpia) solo párrafos, para ritmo
    cont = {"rayas": 0, "dos_puntos_remate": 0, "punto_y_coma": 0, "exclamaciones": 0, "emojis": 0,
            "hashtags": 0, "negritas": 0, "a_traves_de": 0, "puedes": 0, "mente": 0, "apertura_faltante": 0,
            "titulos_estilo_ingles": 0}
    aperturas = []
    for n, cruda in enumerate(lineas, 1):
        if cruda.strip().startswith("```"):
            en_codigo = not en_codigo
            continue
        if en_codigo or "revisar-ignorar" in cruda:
            continue
        linea = limpiar(cruda)
        if not linea.strip():
            continue
        es_tabla = linea.lstrip().startswith("|")
        es_titulo = bool(re.match(r"^\s{0,3}#{1,6}\s", linea))
        for nivel, familia, etiqueta, pat, sug, solo_cl in R:
            if solo_cl and lector != "cl":
                continue
            if permitir_voseo and etiqueta == "Río de la Plata: voseo":
                continue
            for m in pat.finditer(linea):
                frag = m.group(0).strip()
                if not frag:
                    continue
                hallazgos.append({"nivel": nivel, "familia": familia, "regla": etiqueta, "linea": n,
                                  "texto": frag[:90], "sugerencia": sug})
        cont["rayas"] += len(re.findall(r"—|\s–\s|(?<=\w)\s-\s(?=\w)", linea)) if not es_tabla else 0
        cont["punto_y_coma"] += linea.count(";") if not es_tabla else 0
        cont["exclamaciones"] += linea.count("!")
        cont["emojis"] += len(EMOJI.findall(linea))
        cont["hashtags"] += len(re.findall(r"(?<!\w)#[A-Za-zÁÉÍÓÚÑáéíóúñ]\w+", linea)) if not es_titulo else 0
        cont["negritas"] += len(re.findall(r"\*\*[^*]+\*\*", linea))
        cont["a_traves_de"] += len(re.findall(r"\ba través de\b", linea, I))
        cont["puedes"] += len(re.findall(r"\b(puedes|pueden|podrás|podrán)\b", linea, I))
        cont["mente"] += len(re.findall(r"\b\w{4,}mente\b", linea, I))
        if not es_tabla:
            cont["dos_puntos_remate"] += dos_puntos_de_remate(linea)
        for signo, abre in (("?", "¿"), ("!", "¡")):
            falta = linea.count(signo) - linea.count(abre)
            if falta > 0:
                cont["apertura_faltante"] += falta
                hallazgos.append({"nivel": "GRAVE", "familia": "formato", "regla": "falta signo de apertura",
                                  "linea": n, "texto": linea.strip()[:90], "sugerencia": f"agrega {abre}"})
        titulo = re.sub(r"^\s{0,3}#{1,6}\s+", "", linea).strip() if es_titulo else None
        if titulo is None and re.match(r"^\s*(Asunto|Título|Titular|Subject)\s*:\s*", linea, I):
            titulo = re.sub(r"^\s*\w+\s*:\s*", "", linea).strip()
        if titulo and es_titulo_ingles(titulo):
            cont["titulos_estilo_ingles"] += 1
            hallazgos.append({"nivel": "GRAVE", "familia": "formato", "regla": "título con mayúscula en cada palabra",
                              "linea": n, "texto": titulo[:90], "sugerencia": "mayúscula solo al inicio y en nombres propios"})
        if not es_tabla and not es_titulo and not re.match(r"^\s*([-*•]|\d+[.)])\s", linea):
            prosa.append((n, linea.strip()))
            m = re.match(r"^(Además|Sin embargo|Por lo tanto|Por otro lado|Por otra parte|Asimismo|No obstante|"
                         r"En este sentido|Por eso|Ahora bien|Adicionalmente|Finalmente|En primer lugar|En segundo lugar|"
                         r"Por último)\b", linea.strip())
            aperturas.append(m.group(1) if m else None)

    palabras = len(re.findall(r"[A-Za-zÁÉÍÓÚÑáéíóúñü0-9]+", " ".join(limpiar(l) for l in lineas)))
    # ritmo
    largos = []
    rachas_cortas = []
    for n, linea in prosa:
        fr = frases_de(linea)
        ls = [len(re.findall(r"[\wáéíóúñü]+", f)) for f in fr]
        largos.extend(ls)
        racha = 0
        for i, largo in enumerate(ls):
            racha = racha + 1 if largo < 8 else 0
            if racha == 3:
                rachas_cortas.append({"linea": n, "texto": " ".join(fr[i - 2:i + 1])[:110]})
    rio = sum(1 for x in largos if x > 40)
    ritmo = {
        "frases": len(largos),
        "largo_promedio": round(statistics.mean(largos), 1) if largos else 0,
        "desviacion": round(statistics.pstdev(largos), 1) if len(largos) > 1 else 0,
        "rachas_de_3_frases_cortas": len(rachas_cortas),
        "frases_de_mas_de_40_palabras": rio,
    }
    for r in rachas_cortas:
        hallazgos.append({"nivel": "REVISAR", "familia": "frase", "regla": "tres frases cortas seguidas",
                          "linea": r["linea"], "texto": r["texto"], "sugerencia": "une al menos dos con coma o conjunción"})
    con_conector = [a for a in aperturas if a]
    cont["parrafos_que_parten_con_conector"] = len(con_conector)
    cont["parrafos"] = len(aperturas)
    compuesto = sum(1 for h in hallazgos if h["regla"] == "España: pretérito compuesto")
    cont["preterito_compuesto"] = compuesto

    por_mil = (lambda x: round(x * 1000 / palabras, 1)) if palabras else (lambda x: 0)
    avisos = []
    if cont["rayas"]:
        avisos.append(f"rayas: {cont['rayas']} (referencia: 0)")
    if por_mil(cont["dos_puntos_remate"]) > 2 and cont["dos_puntos_remate"] > 1:
        avisos.append(f"dos puntos en prosa corrida: {cont['dos_puntos_remate']} ({por_mil(cont['dos_puntos_remate'])} por mil palabras; referencia: hasta 2)")
    if cont["punto_y_coma"] > 1:
        avisos.append(f"punto y coma: {cont['punto_y_coma']} (referencia: 0 o 1)")
    if cont["a_traves_de"] > 1:
        avisos.append(f"'a través de': {cont['a_traves_de']} (prueba con, por, en, mediante)")
    if palabras and cont["puedes"] * 100 / palabras > 1.2 and cont["puedes"] > 2:
        avisos.append(f"'puedes/pueden': {cont['puedes']} (calco de 'you can' cuando se repite)")
    if palabras and cont["mente"] * 100 / palabras > 1.5 and cont["mente"] > 3:
        avisos.append(f"adverbios en -mente: {cont['mente']}")
    if compuesto > 2:
        avisos.append(f"pretérito compuesto: {compuesto} (en Chile lo normal es el simple para acciones terminadas)")
    if ritmo["frases"] >= 6 and ritmo["desviacion"] < 4:
        avisos.append(f"frases de largo muy parejo (promedio {ritmo['largo_promedio']}, desviación {ritmo['desviacion']})")
    if rio:
        avisos.append(f"frases de más de 40 palabras: {rio}")
    if len(aperturas) >= 3 and len(con_conector) / len(aperturas) > 0.4:
        avisos.append(f"párrafos que parten con conector: {len(con_conector)} de {len(aperturas)}")
    if cont["emojis"]:
        avisos.append(f"emojis: {cont['emojis']} (solo si el usuario los usa)")
    if cont["hashtags"] > 3:
        avisos.append(f"hashtags: {cont['hashtags']} (referencia: hasta 3)")

    graves = sum(1 for h in hallazgos if h["nivel"] == "GRAVE")
    revisar_n = sum(1 for h in hallazgos if h["nivel"] == "REVISAR")
    return {"palabras": palabras, "graves": graves, "por_revisar": revisar_n,
            "graves_por_100_palabras": round(graves * 100 / palabras, 2) if palabras else 0,
            "hallazgos": hallazgos, "conteos": cont, "ritmo": ritmo, "avisos": avisos}


def informe(nombre, r):
    out = [f"== {nombre} · {r['palabras']} palabras · {r['graves']} graves · {r['por_revisar']} por revisar"]
    for nivel in ("GRAVE", "REVISAR"):
        grupo = [h for h in r["hallazgos"] if h["nivel"] == nivel]
        if not grupo:
            continue
        out.append("")
        out.append(f"{nivel}")
        vistos = {}
        for h in grupo:
            vistos.setdefault((h["familia"], h["regla"], h["sugerencia"]), []).append(h)
        for (familia, etiqueta, sug), hs in vistos.items():
            out.append(f"  [{familia}] {etiqueta} → {sug}")
            for h in hs[:8]:
                out.append(f"      línea {h['linea']}: {h['texto']}")
            if len(hs) > 8:
                out.append(f"      … y {len(hs) - 8} más")
    out.append("")
    out.append("CONTEO")
    if r["avisos"]:
        for a in r["avisos"]:
            out.append(f"  {a}")
    else:
        out.append("  nada fuera de referencia")
    rt = r["ritmo"]
    out.append(f"  ritmo: {rt['frases']} frases, promedio {rt['largo_promedio']} palabras, desviación {rt['desviacion']}")
    if not r["graves"] and not r["por_revisar"] and not r["avisos"]:
        out.append("")
        out.append("Sin hallazgos de patrón. Falta la lectura y la pasada de estructura.")
    return "\n".join(out)


def main():
    ap = argparse.ArgumentParser(description="Revisión automática de prosa en español de Chile.")
    ap.add_argument("archivos", nargs="+", help="archivos de texto o markdown; '-' para la entrada estándar")
    ap.add_argument("--json", action="store_true", help="salida en JSON")
    ap.add_argument("--strict", action="store_true", help="sale con código 1 si hay hallazgos GRAVE")
    ap.add_argument("--lector", choices=["cl", "latam"], default="cl",
                    help="cl (por defecto): lector chileno. latam: lector de otro país de la región")
    ap.add_argument("--permitir-voseo", action="store_true",
                    help="no marca el voseo; úsalo solo si el usuario lo pidió de forma explícita")
    a = ap.parse_args()
    resultados = {}
    for ruta in a.archivos:
        texto = sys.stdin.read() if ruta == "-" else open(ruta, encoding="utf-8").read()
        resultados[ruta] = revisar(texto, a.lector, a.permitir_voseo)
    if a.json:
        print(json.dumps(resultados, ensure_ascii=False, indent=2))
    else:
        print("\n\n".join(informe(k, v) for k, v in resultados.items()))
    if a.strict and any(v["graves"] for v in resultados.values()):
        sys.exit(1)


if __name__ == "__main__":
    main()
