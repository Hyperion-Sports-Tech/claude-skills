#!/usr/bin/env python3
"""Flag the mechanical signs of AI writing in a Markdown or plain text file.

This is a lint, not a gate. It finds what a regex can find (dashes, colons used
as a dramatic pause, Title Case headings, stock phrases, words and verb forms
from another country, weekdays that do not match their date, word count) so the
agent can spend its attention on judgment instead of scanning punctuation.

Two skills ship an identical copy of this file: `writing-in-spanish` (Spanish
writing and editing) and `humanizer` (English editing, with Spanish only as a
fallback). Change one, copy it to the other.

Code blocks, inline code, YAML frontmatter and link URLs are masked before any
check runs, so snippets never get flagged. Findings inside blockquotes or
quotation marks are tagged, because those are usually someone else's words.

Usage:
    python3 check_tells.py OUTPUT.md
    python3 check_tells.py OUTPUT.md --original SOURCE.md
    python3 check_tells.py OUTPUT.md --variety ar
    python3 check_tells.py OUTPUT.md --variety ar --voseo
    python3 check_tells.py - --variety cl < draft.md
    python3 check_tells.py OUTPUT.md --lang es --strict

Varieties name the reader's country: cl (Chile, the default), ar (Argentina),
uy (Uruguay), mx (Mexico), co (Colombia), pe (Peru), latam (one text for several
countries at once). The writer is always Chilean, so voseo is flagged unless the
user asked for it (--voseo). Add "revisar-ignorar" to a line to skip it.
"""

import argparse
import datetime
import re
import statistics
import sys
from pathlib import Path

MAX_EXAMPLES = 6  # per check, so a noisy file still prints a readable report


# ---------------------------------------------------------------------------
# Masking
#
# Every mask replaces characters with spaces rather than deleting them. Line and
# column numbers stay true to the original file, which is the whole point of
# reporting line numbers at all.
# ---------------------------------------------------------------------------

def _blank(match):
    return re.sub(r"[^\n]", " ", match.group(0))


def mask_uncheckable(text):
    """Blank out the regions where our rules do not apply."""
    # YAML frontmatter, only when it opens on line 1
    text = re.sub(r"\A---\n.*?\n---\n", _blank, text, count=1, flags=re.S)
    # Fenced code blocks. Indented blocks are left alone on purpose: four space
    # indentation is also how nested list prose is written, and masking real
    # sentences is worse than missing a tell inside a snippet.
    text = re.sub(r"^(```|~~~).*?^\1[^\n]*$", _blank, text, flags=re.S | re.M)
    # Inline code
    text = re.sub(r"`[^`\n]+`", _blank, text)
    # Link and image targets, keeping the visible label
    text = re.sub(r"(\[[^\]]*\])\([^)\n]*\)",
                  lambda m: m.group(1) + " " * (len(m.group(0)) - len(m.group(1))),
                  text)
    # Bare URLs
    text = re.sub(r"<?https?://\S+>?", _blank, text)
    # Lines the author marked as intentional
    text = re.sub(r"^.*revisar-ignorar.*$", _blank, text, flags=re.M)
    return text


def blockquote_lines(text):
    """Line numbers that sit inside a blockquote."""
    return {i for i, line in enumerate(text.split("\n"), 1)
            if line.lstrip().startswith(">")}


QUOTE_SPAN = re.compile(r'"[^"\n]{2,400}"|“[^”\n]{2,400}”|«[^»\n]{2,400}»')


def quoted_spans(text):
    """Character ranges inside inline quotation marks.

    Somebody else's words are not the writer's problem. A quoted "solución
    integral" stays exactly as it was said, so findings that land inside a
    quotation get tagged rather than dropped: the agent still sees them and
    decides.
    """
    return [(m.start(), m.end()) for m in QUOTE_SPAN.finditer(text)]


# ---------------------------------------------------------------------------
# Language
# ---------------------------------------------------------------------------

ES_MARKERS = re.compile(r"\b(de|la|que|el|en|los|del|las|para|con|por|una|más|como)\b", re.I)
EN_MARKERS = re.compile(r"\b(the|of|and|to|in|is|for|that|with|are|this|from)\b", re.I)


def detect_language(text):
    es = len(ES_MARKERS.findall(text))
    en = len(EN_MARKERS.findall(text))
    if es == en == 0:
        return "en"
    return "es" if es >= en else "en"


# ---------------------------------------------------------------------------
# Phrase catalogs
#
# Each entry is (label, pattern). Patterns are matched case insensitively. Keep
# these to phrases that are almost always a tell: anything ambiguous belongs in
# the reference docs where a human reads it in context, not in a linter.
#
# A pattern that starts with ¿ or ¡ must not start with \b: there is no word
# boundary between a space and an opening mark, so \b¿ never matches.
# ---------------------------------------------------------------------------

ES_PHRASES = [
    ("apertura de catálogo", r"en (el|un) (vertiginoso|cambiante|competitivo) (mundo|panorama|entorno)"),
    ("apertura de catálogo", r"en (la era digital|un mundo cada vez más|el mundo de hoy|el mundo actual|el mundo acelerado)"),
    ("apertura de catálogo", r"\bhoy en día\b"),
    ("evita el verbo ser", r"se (posiciona|consolida|erige|perfila|sitúa) como"),
    ("meta-comentario", r"(cabe (destacar|mencionar|señalar)|es importante (destacar|mencionar|señalar|notar)|vale la pena (destacar|mencionar|señalar))"),
    ("calco no solo/sino", r"no (solo|sólo|se trata solo de|es solo)\b[^.\n]{0,80}\bsino"),
    ("verbo inflado", r"\b(revolucion(a|ar|ando)|transform(a|ar|ando) la (manera|forma)|potenci(a|ar|ando)|empoder(a|ar|ando))\b"),
    ("sustantivo comodín", r"\b(solución integral|herramienta poderosa|experiencias? (únicas?|inolvidables?|increíbles?|inigualables?)|propuesta de valor|abanico de posibilidades|pilar fundamental|en constante evolución|a la vanguardia)\b"),
    ("adjetivo comodín", r"\b(innovador(a|es|as)?|disruptiv[oa]s?|robust[oa]s?|memorable|de vanguardia|vibrantes?)\b"),
    ("gancho de marketing", r"(\b(sumérge(te|nse)|embárca(te|nse)|adéntra(te|nse)|descubre cómo|prepárate para|al (siguiente|próximo) nivel)\b|¿estás list[oa]s?)"),
    ("anuncio traducido", r"\b(estamos |estoy )?(muy |súper )?(emocionad|entusiasmad|orgullos|encantad)[oa]s? de (anunciar|presentar|contar|compartir)"),
    ("anuncio traducido", r"\btenemos (una )?(gran|excelente|increíble|buena) noticia"),
    ("urgencia de plantilla", r"\bno (te|se) (lo |la |los |las )?(pierdas|pierdan|quedes|queden) (afuera|fuera)?"),
    ("calco del inglés", r"\bdesbloque(a|ar|ás|an|en|es|ando|ó|aste)\b"),
    ("calco del inglés", r"\bhace(r|n)? sentido\b"),
    ("calco del inglés", r"\b(cambi\w+ (de|el) juego|cambia(r|n)? las reglas del juego|mov\w+ la aguja|tom\w+ ventaja de|en la misma página|fuera de la caja|es por (eso|esto|ello) que|en adición a|en orden (a|de)|tan pronto como sea posible)\b"),
    ("calco del inglés", r"\bnaveg\w+ (los|las|por los|por las|estos|estas) (desafíos|retos|cambios|complejidad\w*)\b"),
    ("calco del inglés", r"\b(siént(ete|ase|anse) libres?|no dud(es|e|en) en)\b"),
    ("calco del inglés", r"\bespero que (este|el|el presente) (correo|mensaje|mail|email) (te|le|los|las|les) encuentre\b"),
    ("calco del inglés", r"\bjuega(n)? un (rol|papel) (clave|fundamental|crucial|importante|vital)\b"),
    ("calco de correo o LinkedIn", r"\b(déja(me|nos)(lo)? saber|haz(me|nos) saber|házmelo saber|me pongo en contacto contigo para|solo quería hacer seguimiento|según nuestra conversación|por favor encuentr\w+ adjunt\w+|encontrarás adjunt\w+|espero con ansias|gracias por (tu|su) tiempo y consideración|(mis )?mejores (deseos|saludos)|no pued\w+ esperar (a|para)|honrad[oa]s? y humild\w+|me siento humild\w+|aprendizajes clave|lecciones aprendidas)\b"),
    ("gancho de intriga", r"(¿la mejor parte\?|¿lo mejor( de todo)?\?|\blo mejor de todo( es)?\s*:|\by eso no es todo\b|\bspoiler\b|\blo que nadie te (cuenta|dice)\b|\bsé lo que estás pensando\b|\by aquí viene lo\b|\bno lo vas a creer\b|\bsigue leyendo\b|\bdéjame contarte\b|\bno estás sol[oa]\b|\btodos hemos estado ahí\b)"),
    ("llamado de relleno", r"(¿y tú,? qué opinas\?|\bte leo en (los )?comentarios\b|\bcuéntame en (los )?comentarios\b)"),
    ("titular de relleno", r"\b(todo lo que (necesitas|debes|tienes que) saber|esto es lo que (necesitas|debes|tienes que) saber|guía (definitiva|completa))\b"),
    ("cierre vacío", r"\b(en resumen|en conclusión|en definitiva|en síntesis|en última instancia|como hemos visto|para concluir|todo esto nos lleva|sin duda alguna|el futuro (es|se ve) prometedor|es hora de dar el salto)\b"),
    ("fuente vaga", r"\b(los expertos (coinciden|afirman|señalan)|diversos estudios|según informes del sector|está demostrado que)\b"),
    ("burocratismo", r"\b(el mismo|la misma) (contiene|permite|incluye|se|es)\b"),
    ("burocratismo", r"\b(con el fin de|mediante el uso de|a través de la cual|en el marco de|a nivel de)\b"),
    ("falso rango", r"\bdesde\b[^.\n]{0,60}\bhasta\b[^.\n]{0,60}\bpasando por\b"),
]

# Worth a look but not a verdict: each depends on context, so they report as
# low severity and the agent decides.
ES_REVIEW = [
    ("gerundio al final", r",\s*(permitiendo|logrando|garantizando|generando|impulsando|consolidando|posicionando|fortaleciendo|convirtiéndo(se|lo|la)|consolidándose|posicionándose)\b"),
    ("calco según el contexto", r"\b(al final del día|en el corazón de)\b"),
    ("calco suave (molesta si se repite)", r"\b(cuando se trata de|el hecho de que|en términos de|tener un impacto|pon\w+ el foco en|como resultado)\b"),
    ("posible falso amigo", r"\b(eventualmente|dramáticamente|virtualmente|definitivamente|facilidades|locaci(ón|ones)|bill(ón|ones)|comprensiv[oa]s?)\b"),
    ("posible falso amigo", r"\basum\w+ que\b|\brealiz\w+ que\b|\bremov\w+\b|\bremuev\w+\b"),
    ("posible falso amigo", r"\baplic\w+ (a|para) (un|una|el|la|este|esta|ese|esa) (trabajo|cargo|puesto|fondo|beca|programa|vacante|concurso)\b"),
    ("vocabulario inflado", r"\b(impuls(ar|a|an|amos|ando)|foment\w+|apalanc\w+|optimiz\w+|ecosistemas?|sinergias?|paradigmas?|holístic\w+|revolucionari\w+|transformador(a|es|as)?|crucial(es)?|inquebrantable|indeleble|epítome)\b"),
    ("vocabulario inflado", r"\b(de (clase mundial|primer nivel|última generación)|a (tu|su) medida|adaptad[oa]s? a (tus|sus) necesidades|sin fricci(ón|ones)|sin esfuerzo|piedra angular|punto de inflexión|un antes y un después|motor de cambio|punta de lanza|(aport|gener|agreg|entreg)\w+ valor|abraz\w+ (el|la) (cambio|tecnología|futuro))\b"),
    ("viaje como metáfora", r"\b(el|tu|su|nuestro) viaje (de|hacia|con)\b"),
    ("apertura de plantilla", r"\b(no es ningún secreto|como todos sabemos|no cabe duda|resulta evidente|a lo largo de los años|en este contexto|lo cierto es que)\b"),
    ("contraste negativo", r"\bno (se trata|es|son|era|fue)( solo| sólo| simplemente| únicamente| solamente)?( de)?\b[^.!?\n]{2,90}?[,;:.]\s+(es|son|se trata de|era|fue)\b|\bmás que (un|una|el|la)\b[^.!?\n]{2,60}?,\s+(es|son)\b|\bva(n)? más allá de\b"),
    ("pregunta que se contesta sola", r"¿[^?\n]{1,45}\?\s+[A-ZÁÉÍÓÚÑ][^.!?\n]{1,60}[.!]"),
    ("adjetivo antepuesto de folleto", r"\b(un|una|nuestr[oa]|su|tu|el|la)\s+(innovador[a]?|potente|poderos[oa]|increíble|revolucionari[oa]|dedicad[oa]|apasionad[oa]|emocionante|robust[oa]|excepcional|inigualable)\s+\w+"),
    ("pasiva con ser", r"\b(fue|fueron|es|son|será|serán|ha sido|han sido|sea|sean)\s+\w+(ad|id)[oa]s?\s+por\b"),
]

REVIEW_NOTES = {
    "gerundio al final": ("Si agrega una consecuencia vaga o una importancia ('…, consolidándose como referente'), "
                          "cámbialo por 'y' con el verbo conjugado. El de simultaneidad o consecuencia inmediata está bien."),
    "calco según el contexto": "Es calco en sentido figurado. 'Termina al final del día' o 'en el corazón de Ñuñoa' están bien.",
}

# Checked with a threshold: one of these is ordinary writing, four is a cadence.
ES_PILEUPS = [
    ("conector de apertura", r"(?:^|(?<=[.!?»])\s)(Además|Asimismo|Por otro lado|En este sentido|Dicho esto|No obstante|Por consiguiente|Por su parte|En efecto),", 3, "high"),
    ("conector de informe", r"\b(asimismo|adicionalmente|no obstante|por consiguiente|por ende|en este sentido|en esta línea|de esta manera|de este modo|en aras de|a su vez|ahora bien)\b", 2, "low"),
    ("énfasis de relleno", r"\b(sin duda|sin lugar a dudas|realmente|verdaderamente|sumamente|genuinamente|honestamente|sinceramente|literalmente|básicamente|simplemente|indudablemente)\b|\bcobr\w+ (especial )?relevancia\b", 2, "low"),
    ("registro de documento traducido",
     r"\b(realiz(a|an|ar|amos|ó|aron|ará|ado|ada|ados|adas)|efectu\w+|llev(ar|a|amos|ó|aron) a cabo|utiliz\w+|brind\w+|proporcion(a|an|ar|amos|ó)|inici(ar|a|amos|ó|aron)|finaliz\w+|adquir\w+|visualiz\w+|posteriormente|previamente)\b",
     3, "low"),
]

# Subject pronouns that a Spanish verb already carries. Contrast is the
# legitimate use ("nosotros ponemos la app; ustedes, los premios"), which is why
# this one is low severity.
ES_PRONOUNS = r"\b[Nn]osotros\s+(creemos|ofrecemos|sabemos|entendemos|queremos|tenemos|somos|estamos|hacemos|buscamos|trabajamos|ponemos|podemos|nos encargamos|ayudamos)\b|(?:^|(?<=[.!?]\s))[Tt]ú\s+\w+"

EN_PHRASES = [
    ("inflated importance", r"\b(stands as|serves as|is a testament to|plays a (vital|crucial|pivotal|key) role|underscor\w+ the importance|marking a (pivotal|significant) (moment|shift)|evolving landscape|indelible mark)\b"),
    ("sales language", r"\b(boasts|nestled|in the heart of|breathtaking|must-visit|groundbreaking|renowned for its|commitment to excellence)\b"),
    ("vague source", r"\b(industry reports (suggest|indicate)|experts (agree|argue|say)|observers have noted|studies have shown that)\b"),
    ("stock section", r"\b(despite (its|these) (success|challenges)|future outlook|challenges and legacy)\b"),
    ("not X but Y", r"\bit'?s not (just|merely|only) (a|an|about)\b[^.\n]{0,60},? it'?s\b"),
    ("false depth", r"\b(the real question is|at its core|what really matters|the heart of the matter)\b"),
    ("announcing", r"\b(let'?s (dive|explore|break this down)|here'?s what you need to know|without further ado|now let'?s look at)\b"),
    ("fake candor", r"(^|[.!?]\s)(Honestly\?|Look,|Here'?s the thing|Let'?s be honest|Real talk)"),
    ("unraised objection", r"\b(don'?t get me wrong|to be clear,|this isn'?t (really|mainly) about|i'?m not (saying|arguing))\b"),
    ("fake alternative", r"\b(a tempting (approach|option) would be|one might be tempted to|it would be easy to just)\b"),
    ("chatbot residue", r"\b(i hope this helps|let me know if|would you like me to|great question|you'?re absolutely right)\b"),
    ("cutoff disclaimer", r"\b(as of my last (update|training)|while specific details are (not|limited)|based on available information|maintains a low profile)\b"),
    ("filler", r"\b(in order to|due to the fact that|at this point in time|it is important to note that|has the ability to)\b"),
    ("hedge stack", r"\b(could potentially|might arguably|it'?s also possible that)\b"),
    ("generic ending", r"\b(the future looks bright|exciting times (lie )?ahead|a step in the right direction)\b"),
]

EN_PILEUPS = [
    ("overused word", r"\b(delve|tapestry|interplay|showcase[sd]?|foster(ing|s)?|underscore[sd]?|pivotal|vibrant|crucial|intricate|garner(ed|s)?|enduring)\b", 3),
    ("opening connector", r"(?:^|(?<=[.!?”])\s)(Additionally|Moreover|Furthermore|Consequently|However|Notably),", 3),
]

EMOJI = re.compile(
    "[\U0001F300-\U0001FAFF\U00002600-\U000027BF\U0001F1E6-\U0001F1FF⬀-⯿️]"
)


# ---------------------------------------------------------------------------
# Varieties
#
# The writer is Chilean. --variety names the reader's country, which decides
# which words read foreign and which formats apply; it never switches the
# grammar to the reader's. Voseo is checked separately because it is only
# written when the user asks for it (--voseo).
#
# These patterns are case sensitive on purpose: "os" and "sos" are vosotros and
# voseo forms in lowercase, and an operating system or a distress call in
# capitals.
# ---------------------------------------------------------------------------

VARIETIES = ("cl", "ar", "uy", "mx", "co", "pe", "latam")
ALL = VARIETIES

VARIETY_CHECKS = [
    ("ES: español de España",
     r"\b([Vv]osotr[oa]s|[Vv]uestr[oa]s?|os|sois|vais|ordenador(es)?|zumos?|patatas?|guay|mola[ns]?|curr(ar|o|a)|chaval(es)?|vídeos?|enfad\w+|aparca\w+)\b"
     r"|\b(?!(?i:dieciséis|veintiséis)\b)\w+(áis|éis)\b"
     r"|\b(mirad|tened|haced|venid|sabed|pensad|recordad|contad|decid|escribid|probad|disfrutad|descubrid|apuntad|seguid)\b"
     r"|\b(el|un|los|mi|tu|su)\s+móvil(es)?\b"
     r"|\b[Aa] por\b"
     r"|(?:^|(?<=[.!?]\s))¡?[Vv]ale(?=[,.!?])",
     "En Latinoamérica: ustedes, les, su, computador, jugo, papas, video, enojarse, estacionar, ir por, ya o listo.",
     "high", ALL),
    ("ES: palabra de otro país", r"\b[Cc]oches?\b(?!\s+de\s+(guagua|bebé|niños?))",
     "Coche es de España (en México también se usa). En Chile y el Cono Sur, auto.",
     "high", ("cl", "ar", "uy", "co", "pe", "latam")),
    ("ES: palabra de otro país", r"\b[Aa]lquil(er|eres|ar|amos|a|an)\b",
     "En Chile y Colombia, arriendo y arrendar.", "low", ("cl", "co")),
    ("ES: palabra de otro país", r"\b([Cc]omputadoras?|[Bb]oletos?|[Ll]aptops?|[Rr]etos?)\b",
     "En Chile: computador, entrada, notebook, desafío.", "low", ("cl",)),
    ("ES: interfaz de España",
     r"\b(introduce|introducir|introduzca)\s+(tu|su|el|la|los|las|un|una)\b|\b([Pp]ulsa|[Pp]ulse|[Pp]incha)\b|\b(date|darse|dar|dado|dese) de alta\b|\bcesta\b|\bficheros?\b|\bgastos de envío\b",
     "En Chile: ingresa, haz clic o toca, regístrate, carro de compras, archivo, costo de envío.", "low", ALL),
    ("ES: deporte de España",
     r"\b(míster|penaltis?|derbis?|equipaci(ón|ones)|centrocampistas?|guardametas?|melés?|placajes?|placar|placó|talonador(es)?|baloncesto)\b|\bgolpes? de castigo\b|\bfarolillo rojo\b",
     "En Chile: DT, penal, clásico, boletería, camiseta, volante, arquero, scrum, tackle, hooker, básquetbol. Ver deporte.md.",
     "high", ALL),
    ("ES: posible español de España", r"\ben plan\b|\btaquillas?\b",
     "Según el contexto: 'en plan' es jerga de España y en un estadio chileno se dice boletería ('éxito de taquilla' está bien).",
     "low", ALL),
    ("ES: deporte de España o México",
     r"\b([Aa]ficionad[oa]s?|[Aa]fición|[Pp]atrocin\w+|[Pp]lantillas?|[Pp]orter[oa]s?|[Vv]estuarios?|[Pp]rórrogas?|[Ee]nsayos?)\b|\bterreno de juego\b|\bfuera de juego\b|\bsaques? de esquina\b|\bcampo de juego\b",
     "En Chile: hincha, hinchada, auspiciador o sponsor, plantel, arquero, camarín, alargue, try, cancha, offside, córner. Depende del contexto.",
     "low", ("cl",)),
    ("ES: voseo chileno",
     r"\b(tenís|querís|podís|sabís|estái|estai|cachai|cachái|erís|hacís)\b",
     "Es oral. No se escribe, salvo en un diálogo o si el usuario lo pide.",
     "high", ALL),
    ("ES: chilenismo fuera de Chile",
     r"\b(poleras?|polerones|polerón|al tiro|altiro|bacán|bacanes|cachai|fome|la pega)\b|\bqued\w+ de (juntar\w*|ver\w*|llamar\w*|hablar|mandar\w*|conversar)\b",
     "Fuera de Chile no se entiende igual.", "high", ("ar", "uy", "mx", "co", "pe", "latam")),
    ("ES: mexicanismo fuera de México",
     r"\b(playeras?|platic(ar|amos|a|an|ó)|chec(ar|amos|ó)|ahorita|chamba|padrísim[oa]s?|chid[oa]s?|chamarras?|rent(ar|amos|an)|órale)\b",
     "Suena a México.", "high", ("cl", "ar", "uy", "co", "pe", "latam")),
    ("ES: argentinismo fuera del Río de la Plata",
     r"\b(remeras?|camperas?|laburo|laburar|che)\b",
     "Suena a Argentina o Uruguay.", "high", ("cl", "mx", "co", "pe", "latam")),
    ("ES: coger", r"\b[Cc]og(er|e|es|en|emos|ió|ieron|ido|iendo|erlo|erla|elo|ela)\b",
     "En casi toda Latinoamérica es grosería. Usa tomar o agarrar.", "high",
     ("cl", "ar", "uy", "mx", "pe", "latam")),
]

VOSEO = (r"\b([Vv]os|tenés|podés|querés|sabés|hacés|decís|sos|venís|mirá|andá|vení|hacé|probá|entrá|[Ss]umate|[Aa]sociate|[Ii]nscribite|[Rr]egistrate"
         r"|[Aa]notate|[Ss]uscribite|[Ee]nterate|[Aa]nimate|[Aa]cercate|[Qq]uedate|[Cc]ontame|[Pp]asame|[Aa]visame|[Dd]ecime|[Ee]scribime|[Mm]andame"
         r"|[Dd]escargá|[Cc]ompletá|[Pp]articipá|[Hh]acete|[Ff]ijate|[Cc]ontanos|[Ee]scribinos|[Bb]ajá|[Ee]legí|[Gg]aná|[Aa]provechá)\b")
TU_IN_VOSEO = (r"\b([Tt]ú|tienes|puedes|quieres|sabes|eres|vienes|haces|necesitas|[Ss]úmate|[Úú]nete|[Ii]nscríbete|[Rr]egístrate"
               r"|[Aa]sóciate|[Hh]azte|[Dd]escárga(la|lo)|[Cc]ompleta tu|[Dd]escarga la)\b")

TABOO = {
    "cl": r"\b([Pp]icos?|[Cc]onchas?|[Cc]hucha|weón|weon|huevón|huevon|la raja)\b",
    "ar": r"\b([Cc]onchas?|[Pp]ijas?|[Cc]ajeta|boludos?|pelotudos?)\b",
    "uy": r"\b([Cc]onchas?|[Pp]ijas?|boludos?|pelotudos?)\b",
    "mx": r"\b([Pp]inches?|ching\w+|[Pp]ollas?|pendej\w+|culer\w+)\b",
    "co": r"\b([Pp]ollas?|gonorrea|marica)\b",
    "pe": r"\b([Cc]onchas?|huevón|huevon|cojud\w+)\b",
}
TABOO["latam"] = "|".join(TABOO.values())
TABOO_NOTE = ("Grosería o doble sentido en este país. Revisa references/variedades.md. "
              "En Chile, por ejemplo, hora punta y no hora pico.")

EN_THOUSANDS = r"\b\d{1,3}(,\d{3})+\b"
ES_THOUSANDS_IN_MX = r"\$\s?\d{1,3}(\.\d{3})+\b"
EN_DECIMAL_PERCENT = r"(?<![\d.,])\d+\.\d{1,2}\s?%"
EN_TIME = r"\b\d{1,2}(:\d{2})?\s?(am|pm|AM|PM)\b"
K_ABBREVIATION = r"(?<![\w])[$]?\d+([.,]\d+)?\s?[kK]\b"
CAPITALIZED_DATE = (r"(?<=[a-záéíóúñ,] )(Enero|Febrero|Marzo|Abril|Mayo|Junio|Julio|Agosto|Septiembre|Setiembre|Octubre|Noviembre|Diciembre|"
                    r"Lunes|Martes|Miércoles|Jueves|Viernes|Sábado|Domingo)\b")

# The low-severity sports words (plantilla, ensayo, prórroga) are ordinary words
# outside sport, so that check only runs when the text is about sport.
SPORTS_CONTEXT = r"\b(partidos?|cancha|club(es)?|equipos?|torneos?|campeonato|hinchas?|try|scrum|goles?|estadio|plantel|liga|rugby|fútbol|básquet\w*|árbitro)\b"

PERFECT_TENSE = r"\b([Hh]e|[Hh]as|[Hh]a|[Hh]emos|[Hh]an)\s+(?!sido\b)\w+(ado|ido|to|cho|so)\b"
# The perfect tense is right for a period that is still open ("este año hemos
# sumado", "nunca hemos jugado"); only finished actions take the simple past.
OPEN_PERIOD = r"\b(este año|este mes|esta semana|esta temporada|en lo que va|hasta ahora|hasta hoy|nunca|siempre|todavía|aún|ya|desde|últimamente|alguna vez|varias veces)\b"

USTED = r"\b[Uu]sted\b|\b[Ll]e (escribo|propongo|cuento|adjunto|comento|parece|acomoda|interesa|invito)\b"
TU_SINGULAR = (r"\b([Tt]ú|tienes|puedes|quieres|eres|estás|sabes|vienes|haces|necesitas)\b"
               r"|\b[Tt]e (esperamos|invitamos|contamos|escribimos|recordamos|mandamos|interesa|parece|acomoda|sirve|escribo|propongo|adjunto|cuento)\b")

# ---------------------------------------------------------------------------
# Checks
# ---------------------------------------------------------------------------

class Report:
    """Findings grouped by title.

    Several patterns share one label on purpose (a catalog opening has half a
    dozen shapes), so add() merges into an existing section instead of printing
    the same heading three times.
    """

    def __init__(self):
        self.order = []
        self.data = {}
        self.high = 0

    def add(self, title, hits, note=None, severity="high", min_hits=1):
        # min_hits encodes the rule the reference docs repeat: one "however" is
        # not a tell, a pile of them is. Below the threshold we stay quiet
        # rather than sending the agent to rewrite an innocent sentence.
        if len(hits) < min_hits:
            return
        if title not in self.data:
            self.order.append(title)
            self.data[title] = [[], note, severity]
        self.data[title][0].extend(hits)
        if note and not self.data[title][1]:
            self.data[title][1] = note
        if severity == "high":
            self.data[title][2] = "high"
            # Quoted words are someone else's: they print, but they do not fail --strict.
            self.high += sum(1 for hit in hits if not hit[2])

    def render(self):
        if not self.order:
            return "No mechanical tells found.\n"
        out = []
        for title in self.order:
            hits, note, severity = self.data[title]
            hits = sorted(hits, key=lambda h: h[0])
            marker = "!" if severity == "high" else "-"
            out.append(f"{marker} {title} ({len(hits)})")
            if note:
                out.append(f"    {note}")
            for line_no, snippet, tag in hits[:MAX_EXAMPLES]:
                suffix = f"  [{tag}]" if tag else ""
                out.append(f"    L{line_no}: {snippet}{suffix}")
            if len(hits) > MAX_EXAMPLES:
                out.append(f"    ... and {len(hits) - MAX_EXAMPLES} more")
            out.append("")
        return "\n".join(out)


CONTEXT = 30  # characters of surrounding line shown around a match


def find_pattern(text, pattern, quoted, flags=re.I, spans=()):
    """Return (line, snippet, tag) for every match.

    The snippet shows the matched text between double brackets with a little
    context around it. Showing the whole line is useless when a paragraph trips
    five different rules and every finding prints the same eighty characters.
    """
    line_starts = [0]
    for i, char in enumerate(text):
        if char == "\n":
            line_starts.append(i + 1)
    lines = text.split("\n")

    hits = []
    for match in re.finditer(pattern, text, flags):
        line_no = text.count("\n", 0, match.start()) + 1
        line = lines[line_no - 1]
        col = match.start() - line_starts[line_no - 1]
        matched = match.group(0).strip()
        before = line[max(0, col - CONTEXT):col].lstrip()
        after = line[col + len(match.group(0)):col + len(match.group(0)) + CONTEXT].rstrip()
        prefix = "..." if col - CONTEXT > 0 else ""
        suffix = "..." if col + len(match.group(0)) + CONTEXT < len(line) else ""
        snippet = f"{prefix}{before}[[{matched}]]{after}{suffix}".strip()
        in_quote = line_no in quoted or any(s <= match.start() < e for s, e in spans)
        hits.append((line_no, snippet, "in quote, probably leave it" if in_quote else None))
    return hits


# Function words that give Title Case away instantly when capitalized mid-heading.
CONNECTORS = {"y", "e", "o", "u", "de", "del", "la", "el", "los", "las", "en", "para",
              "con", "por", "un", "una", "al", "the", "of", "and", "in", "for", "to",
              "a", "an", "on", "at", "or", "with"}


def check_headings(text, quoted):
    """Title Case headings. Spanish and English both want sentence case here.

    A line that is bold from end to end counts as a heading too, because that is
    how chat-formatted drafts mark their section titles.
    """
    hits = []
    for line_no, line in enumerate(text.split("\n"), 1):
        m = re.match(r"^(#{1,6})\s+(.*)$", line) or re.match(r"^\s*(\*\*|__)([^*_\n]+)\1\s*$", line)
        if not m:
            continue
        rest = re.findall(r"[A-Za-zÁÉÍÓÚÑÜáéíóúñü']+", m.group(2))[1:]
        if not rest:
            continue
        # A capitalized connector is decisive: "Desafíos Y Oportunidades",
        # "Resultados Del Trimestre". Proper nouns never look like this.
        if any(w[0].isupper() and w.lower() in CONNECTORS for w in rest):
            hits.append((line_no, line.strip(), None))
            continue
        content = [w for w in rest if len(w) > 3 and w.lower() not in CONNECTORS]
        if len(content) >= 2 and sum(1 for w in content if w[0].isupper()) / len(content) >= 0.6:
            hits.append((line_no, line.strip(), None))
    return hits


def check_opening_marks(text, quoted, spans):
    """Spanish questions and exclamations that never opened.

    Works per sentence rather than per line, so "Hola. ¿Cómo estás?" stays clean
    while "Como funciona?" on the same line still gets caught.
    """
    hits = []
    pos = 0
    for line_no, line in enumerate(text.split("\n"), 1):
        for chunk in re.finditer(r"[^\n.?!]{0,120}[?!](?!\[)", line):
            body = chunk.group(0)
            if "¿" in body or "¡" in body:
                continue
            in_quote = line_no in quoted or any(s <= pos + chunk.start() < e for s, e in spans)
            snippet = body.strip()
            if len(snippet) > 70:
                snippet = "..." + snippet[-67:]
            hits.append((line_no, f"[[{snippet}]]",
                         "in quote, probably leave it" if in_quote else None))
        pos += len(line) + 1
    return hits


WORD = re.compile(r"[\wáéíóúñüÁÉÍÓÚÑÜ$%]+")
LIST_MARKER = re.compile(r"^\s*(?:[-*+]|\d+[.)])\s+")
LABEL = re.compile(r"^\s*(?:\*\*|__|\*|_)?([^:\n]{1,40}?)(?:\*\*|__|\*|_)?\s*:(?:\*\*|__|\*|_)?\s*")


def strip_label(line):
    """Remove a short leading label ("Asunto:", "**Push**:", "Título:").

    Returns (remainder, had_label). A label is three words or fewer with no
    sentence punctuation, which separates "Fecha: domingo 18" from the dramatic
    "Ojo con un detalle: la inscripción cierra el jueves".
    """
    body = LIST_MARKER.sub("", line)
    m = LABEL.match(body)
    if m and not re.search(r"[.!?]", m.group(1)):
        # A bold label is a label even when it runs longer: "**Llamado a la
        # acción:** uno solo". Plain text needs to be short to count as one.
        is_bold = body.lstrip().startswith(("**", "__"))
        if len(WORD.findall(m.group(1))) <= (6 if is_bold else 3):
            return body[m.end():], True
    return body, False


def check_prose_colons(text, quoted, spans):
    """Colons inside running prose, the two-beat pause of machine Spanish.

    The model learned to avoid the em dash and now builds the same pause with a
    colon: "Ojo con un detalle: la inscripción cierra el jueves." Most colons in
    prose are correct Spanish, though, so this only points at candidates, and the
    legitimate ones are skipped: a colon that ends a line, short labels (also
    after another sentence), titles, announced enumerations, quotations, times
    like 15:30 and the salutation of a letter.
    """
    hits = []
    offset = 0
    for line_no, line in enumerate(text.split("\n"), 1):
        line_start = offset
        offset += len(line) + 1
        stripped = line.strip()
        if not stripped or stripped.startswith(("#", "|", ">")):
            continue
        body, had_label = strip_label(line)
        plain = re.sub(r"[*_]", "", body).strip()
        # A short line without sentence punctuation is a title, even after a label
        if not re.search(r"[.!?…]\s*$", plain) and len(WORD.findall(plain)) <= 12:
            continue
        body_start = line.find(body) if body else 0
        # Gap markers like [falta dato: hora] carry a colon by design.
        searchable = re.sub(r"\[[^\]\n]*\]", lambda g: " " * len(g.group(0)), body)
        for m in re.finditer(r":", searchable):
            before, after = body[:m.start()], body[m.end():]
            if re.search(r"\d\s*$", before) and re.match(r"\s*\d", after):
                continue  # 15:30, 3:1
            if not WORD.search(re.sub(r"[*_]", "", after)):
                continue  # ends the line
            sentence_before = re.split(r"[.!?…]\s+", before)[-1]
            words_before = WORD.findall(re.sub(r"[*_]", "", sentence_before))
            if len(words_before) <= 3:
                continue  # a label, even after another sentence ("Misma cancha: …")
            if re.search(r"\b(dos|tres|cuatro|cinco|seis|siete|ocho|nueve|diez|varias|varios|estas|estos|siguientes?)\s+\w+\s*$"
                         r"|\blo siguiente\s*$", sentence_before, re.I):
                continue  # an announced enumeration ("Les ofrecemos tres cosas: …")
            if re.match(r"\s*[\"“«]", after):
                continue  # introduces a quotation
            tail = re.split(r"[.!?…]", after, maxsplit=1)[0]
            if len(WORD.findall(tail)) < 3:
                continue
            start = max(0, m.start() - 35)
            snippet = ("..." if start else "") + body[start:m.start()] + "[[:]]" + body[m.end():m.end() + 35]
            pos = line_start + body_start + m.start()
            in_quote = line_no in quoted or any(s <= pos < e for s, e in spans)
            hits.append((line_no, snippet.strip(), "in quote, probably leave it" if in_quote else None))
    return hits


def short_sentence_runs(text, max_words=8, min_run=3):
    """Three or more short sentences in a row in the same block of prose.

    That is English rhythm. Spanish joins the sentences that talk about the same
    thing with a comma, "y", "pero", "porque" or "que". Blank lines do not break
    a block, because one short sentence per paragraph is the same habit. Lines
    without closing punctuation (titles, signatures, labels) and lists do.
    """
    blocks, current = [], []
    for line_no, line in enumerate(text.split("\n"), 1):
        s = line.strip()
        if not s:
            continue
        body, had_label = strip_label(s)
        plain = re.sub(r"[*_]", "", body).strip()
        is_list = bool(LIST_MARKER.match(s))
        is_bold_title = bool(re.match(r"^(\*\*|__).*(\*\*|__)$", s))
        ends_like_prose = bool(re.search(r"[.!?…]\s*$", plain))
        if s.startswith(("#", "|", ">")) or is_list or is_bold_title or had_label or not ends_like_prose:
            if current:
                blocks.append(current)
                current = []
            continue
        for sentence in re.split(r"(?<=[.!?…])\s+", plain):
            if sentence.strip():
                current.append((line_no, sentence.strip()))
    if current:
        blocks.append(current)

    hits = []
    for block in blocks:
        run = []
        for item in block + [(None, None)]:
            line_no, sentence = item
            # An exclamation is a sign-off ("¡Nos vemos el domingo!"), not a
            # piece of chopped prose, so it ends the run instead of extending it.
            if (sentence is not None and not sentence.endswith("!")
                    and len(WORD.findall(sentence)) <= max_words):
                run.append(item)
                continue
            if len(run) >= min_run:
                joined = " / ".join(s for _, s in run)
                if len(joined) > 140:
                    joined = joined[:137] + "..."
                hits.append((run[0][0], joined, None))
            run = []
    return hits


WEEKDAYS = {"lunes": 0, "martes": 1, "miércoles": 2, "miercoles": 2, "jueves": 3,
            "viernes": 4, "sábado": 5, "sabado": 5, "domingo": 6}
WEEKDAY_NAMES = ["lunes", "martes", "miércoles", "jueves", "viernes", "sábado", "domingo"]
MONTHS = {"enero": 1, "febrero": 2, "marzo": 3, "abril": 4, "mayo": 5, "junio": 6, "julio": 7,
          "agosto": 8, "septiembre": 9, "setiembre": 9, "octubre": 10, "noviembre": 11,
          "diciembre": 12}
DATE_RE = re.compile(
    r"\b(lunes|martes|mi[ée]rcoles|jueves|viernes|s[áa]bado|domingo)\s+(\d{1,2})\b"
    r"(?:\s+de\s+(enero|febrero|marzo|abril|mayo|junio|julio|agosto|septiembre|setiembre|octubre|noviembre|diciembre))?"
    r"(?:\s+(?:de|del)\s+(\d{4}))?", re.I)


def infer_year(today, month, day):
    """The year a date without one most likely refers to.

    Club messages talk about the coming weeks, so a date more than three months
    in the past is read as next year's.
    """
    try:
        candidate = datetime.date(today.year, month, day)
    except ValueError:
        return today.year
    return today.year + 1 if (today - candidate).days > 90 else today.year


def check_dates(text, today, year=None):
    """Weekdays that do not match their date ("sábado 18 de octubre").

    Mental calendar arithmetic is exactly where a model slips, and in a club
    message a wrong weekday sends people to the stadium on the wrong day.
    Returns (precise, loose): precise findings had a month to check against;
    loose ones had only a day number and were checked against this month and
    the next.
    """
    precise, loose = [], []
    for m in DATE_RE.finditer(text):
        weekday_name, day, month_name, given_year = m.groups()
        weekday = WEEKDAYS[weekday_name.lower()]
        day = int(day)
        line_no = text.count("\n", 0, m.start()) + 1
        if month_name:
            month = MONTHS[month_name.lower()]
            y = int(given_year) if given_year else (year or infer_year(today, month, day))
            try:
                date = datetime.date(y, month, day)
            except ValueError:
                precise.append((line_no, f"[[{m.group(0)}]] no existe", None))
                continue
            if date.weekday() != weekday:
                precise.append((line_no, f"[[{m.group(0)}]]: en {y} el {day} de {month_name.lower()} "
                                         f"es {WEEKDAY_NAMES[date.weekday()]}", None))
        else:
            matches = False
            for k in (0, 1):
                month = (today.month - 1 + k) % 12 + 1
                y = today.year + (today.month - 1 + k) // 12
                try:
                    matches = matches or datetime.date(y, month, day).weekday() == weekday
                except ValueError:
                    pass
            if not matches:
                loose.append((line_no, f"[[{m.group(0)}]]: no calza con este mes ni con el próximo", None))
    return precise, loose


def check_mixed_address(text):
    """Tú and usted in the same text, the register slip a reader notices first."""
    usted = [m.start() for m in re.finditer(USTED, text)]
    tu = [m.start() for m in re.finditer(TU_SINGULAR, text)]
    if not usted or not tu:
        return []
    first_usted = text.count("\n", 0, usted[0]) + 1
    first_tu = text.count("\n", 0, tu[0]) + 1
    return [(min(first_usted, first_tu),
             f"usted en L{first_usted} y tú en L{first_tu} ({len(usted)} usted, {len(tu)} tú)", None)]


def check_perfect_tense(text, quoted, spans):
    """Perfect tense for a finished action, the Peninsular habit.

    Skips matches with an open-period marker earlier in the same sentence.
    """
    hits = []
    for hit, match in zip(find_pattern(text, PERFECT_TENSE, quoted, flags=re.M, spans=spans),
                          re.finditer(PERFECT_TENSE, text, re.M)):
        sentence_start = max(text.rfind(c, 0, match.start()) for c in ".!?\n") + 1
        if re.search(OPEN_PERIOD, text[sentence_start:match.end()], re.I):
            continue
        hits.append(hit)
    return hits


STREET_BEFORE = r"(calle|avenida|av\.|pasaje|plaza|metro|estación)\s+\d{1,2}\s+de\s+$"
HOLIDAY_AFTER = r"(Santo|Santa|de Ramos|de Pascua)\b"


def check_capitalized_dates(text, quoted, spans):
    """Days and months capitalized mid-sentence, skipping streets and holidays.

    "calle 21 de Mayo" and "Viernes Santo" are proper names and keep the capital.
    """
    hits = []
    for hit, match in zip(find_pattern(text, CAPITALIZED_DATE, quoted, flags=0, spans=spans),
                          re.finditer(CAPITALIZED_DATE, text)):
        before = text[max(0, match.start() - 30):match.start()]
        after = text[match.end():match.end() + 12].lstrip()
        if re.search(STREET_BEFORE, before, re.I) or re.match(HOLIDAY_AFTER, after):
            continue
        hits.append(hit)
    return hits


def split_proper_names(hits):
    """Separate profanity hits that look like proper names or surnames.

    A capitalized word in mid-sentence ("Concha y Toro", "la familia Concha")
    is probably a name, so it is reported apart and at low severity.
    """
    likely_names, others = [], []
    for line_no, snippet, tag in hits:
        m = re.search(r"\[\[(.+?)\]\]", snippet)
        word = m.group(1) if m else ""
        prefix = snippet[:m.start()].rstrip() if m else ""
        mid_sentence = bool(prefix) and not re.search(r"[.!?¡¿:]$|^\.\.\.$", prefix)
        if word[:1].isupper() and mid_sentence:
            likely_names.append((line_no, snippet, tag))
        else:
            others.append((line_no, snippet, tag))
    return likely_names, others


def sentence_stats(text):
    """Mean and spread of sentence length in words.

    Human prose alternates short and long sentences and LLM prose tends toward an
    even mid-length cadence, but the overlap is wide. Treat this as one weak
    signal among many, never as evidence on its own.
    """
    prose = re.sub(r"^\s*[#>|].*$", "", text, flags=re.M)  # drop headings, quotes, tables
    parts = [s.strip() for s in re.split(r"(?<=[.!?…])\s+", prose) if s.strip()]
    lengths = [len(re.findall(r"[\w'’-]+", s)) for s in parts]
    lengths = [n for n in lengths if n >= 3]
    if len(lengths) < 5:
        return None
    return statistics.mean(lengths), statistics.pstdev(lengths), len(lengths)


def word_count(text):
    return len(re.findall(r"[\w'’-]+", text))


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def read_input(path):
    if path == "-":
        return sys.stdin.read()
    return Path(path).read_text(encoding="utf-8")


def analyze(path, lang=None, original=None, variety="cl", year=None, today=None, voseo=False):
    raw = read_input(path)
    text = mask_uncheckable(raw)
    quoted = blockquote_lines(raw)
    lang = lang or detect_language(text)
    today = today or datetime.date.today()

    report = Report()
    spans = quoted_spans(text)

    def scan(pattern, flags=re.I):
        return find_pattern(text, pattern, quoted, flags=flags, spans=spans)

    report.add("Em and en dashes", scan(r"[—–]"),
               "Replace with a comma, a period or parentheses. In Spanish, not with a colon either.")
    report.add("Double hyphen used as a dash", scan(r"\S\s--\s\S"))
    report.add("Curly double quotes", scan(r"[“”]"),
               "Only a tell alongside others. Switch to straight quotes if the document uses them.",
               severity="low")
    report.add("Emoji", scan(EMOJI.pattern, flags=0),
               "Fine in moderation on social media and WhatsApp. In email, documents and the web, none.",
               severity="low")
    report.add("Title Case headings", check_headings(text, quoted),
               "Use sentence case. Spanish capitalizes only the first word and proper nouns.")
    # The colon lands inside or outside the bold depending on who wrote it.
    report.add("List items with a bold label",
               scan(r"^\s*[-*+]\s+\*\*[^*\n]{1,60}\*\*\s*:|^\s*[-*+]\s+\*\*[^*\n]{1,60}:\s*\*\*", flags=re.M),
               "Usually a paragraph in disguise. Consider writing it as prose.")
    report.add("Exclamation marks", scan(r"!(?!\[)"),
               "In emails and documents, check each one. In Spanish club messages, closings like '¡Los esperamos!' are fine.",
               severity="low", min_hits=2)

    if lang == "es":
        for label, pattern in ES_PHRASES:
            report.add(f"ES: {label}", scan(pattern, flags=re.I | re.M))
        for label, pattern in ES_REVIEW:
            report.add(f"ES: {label}", scan(pattern, flags=re.I | re.M),
                       REVIEW_NOTES.get(label, "Depende del contexto. Revisa el caso y decide."), severity="low")
        for label, pattern, threshold, severity in ES_PILEUPS:
            report.add(f"ES: {label}", scan(pattern, flags=re.I | re.M if severity == "low" else re.M),
                       "Uno solo no es señal. Varios seguidos son ritmo de modelo.",
                       severity=severity, min_hits=threshold)
        report.add("ES: pronombre de sujeto", scan(ES_PRONOUNS, flags=re.M),
                   "El verbo ya dice quién. Deja el pronombre solo si contrasta.", severity="low")

        colons = check_prose_colons(text, quoted, spans)
        report.add("ES: dos puntos en prosa", colons,
                   "Revisa solo si es una pausa de intriga ('Ojo con un detalle: …'). Los dos puntos que anuncian "
                   "una explicación, una causa, una especificación o una cita son correctos.",
                   severity="low")
        report.add("ES: ritmo entrecortado", short_sentence_runs(text),
                   "Tres o más oraciones cortas seguidas. Une las que hablan de lo mismo.",
                   severity="low")

        about_sport = re.search(SPORTS_CONTEXT, text, re.I)
        for label, pattern, note, severity, applies in VARIETY_CHECKS:
            if variety in applies and (label != "ES: deporte de España o México" or about_sport):
                report.add(label, scan(pattern, flags=re.M), note, severity=severity)
        report.add("ES: pretérito compuesto de España", check_perfect_tense(text, quoted, spans),
                   "En Chile lo terminado va en pretérito simple (hoy lanzamos). El compuesto queda para lo que sigue abierto.",
                   severity="low")
        if voseo:
            report.add("ES: tú en un texto con voseo", scan(TU_IN_VOSEO, flags=re.M),
                       "El usuario pidió voseo: sostenlo en todo el texto (tenés, completá, sumate).")
        else:
            report.add("ES: voseo rioplatense", scan(VOSEO, flags=re.M),
                       "El voseo va solo si el usuario lo pide (y entonces se corre con --voseo). Por defecto, tú.")
        if variety in TABOO:
            likely_names, others = split_proper_names(scan(TABOO[variety], flags=re.M))
            report.add("ES: grosería o doble sentido", others, TABOO_NOTE)
            report.add("ES: ¿nombre propio o apellido?", likely_names,
                       "Con mayúscula a mitad de frase suele ser un nombre (Concha y Toro). Si lo es, déjalo.",
                       severity="low")
        report.add("ES: mezcla de tú y usted", check_mixed_address(text),
                   "Elige un trato y sostenlo hasta la firma.")

        report.add("ES: falta signo de apertura", check_opening_marks(text, quoted, spans),
                   "En español ¿ y ¡ son obligatorios.")
        report.add("ES: coma antes de y/o", scan(r",\s+(y|o|e|u)\s+\w"),
                   "El español no lleva coma serial al cerrar una enumeración. Revisa cada caso: entre oraciones independientes sí es correcta.",
                   severity="low")
        if variety == "mx":
            report.add("ES: formato de cifras", scan(ES_THOUSANDS_IN_MX),
                       "En México la coma separa miles y el punto, decimales: $1,500.00.", severity="low")
        elif variety != "pe":
            report.add("ES: formato de cifras en inglés", scan(EN_THOUSANDS),
                       "El punto separa miles y la coma, decimales: 42.000 y 3,5%.")
        if variety not in ("mx", "pe"):
            report.add("ES: decimal con punto", scan(EN_DECIMAL_PERCENT),
                       "En Chile la coma separa los decimales: 3,5%.", severity="low")
        report.add("ES: hora en formato inglés", scan(EN_TIME, flags=0),
                   "En Chile se escribe 19:00 o 7 de la tarde.", severity="low")
        report.add("ES: cifra abreviada con K", scan(K_ABBREVIATION, flags=0),
                   "En un texto para clientes, 3 mil o 70.000.", severity="low")
        report.add("ES: mes o día con mayúscula", check_capitalized_dates(text, quoted, spans),
                   "Días y meses van en minúscula: sábado 17 de octubre. Los nombres de calles y feriados la mantienen.",
                   severity="low")

        precise, loose = check_dates(text, today, year)
        report.add("ES: día de la semana que no calza con la fecha", precise,
                   "Avísale al usuario. No cambies la fecha por tu cuenta.")
        report.add("ES: día de la semana sin mes", loose,
                   "Sin mes no se puede confirmar. Revisa la fecha.", severity="low")
    else:
        for label, pattern in EN_PHRASES:
            report.add(f"EN: {label}", scan(pattern, flags=re.I | re.M))
        for label, pattern, threshold in EN_PILEUPS:
            report.add(f"EN: {label}", scan(pattern, flags=re.M),
                       "One is ordinary writing. Several in a row is the tell.",
                       min_hits=threshold)

    print(f"File: {path}")
    print(f"Language detected: {lang}" + (f", variety: {variety}" + (", voseo" if voseo else "") if lang == "es" else ""))

    words = word_count(text)
    if original:
        src = word_count(mask_uncheckable(read_input(original)))
        delta = words - src
        pct = (delta / src * 100) if src else 0
        # Shortening is the goal when the request was to cut; polishing or
        # adapting may keep the length, so only real growth is a problem.
        if pct > 10:
            verdict = "PROBLEM, the rewrite grew more than 10%"
            report.high += 1
        else:
            verdict = "shorter" if delta < 0 else "about the same length"
        print(f"Words: {src} -> {words} ({delta:+d}, {pct:+.0f}%)  {verdict}")
    else:
        print(f"Words: {words}")

    stats = sentence_stats(text)
    if stats:
        mean, spread, n = stats
        flag = "  <- worth a look, the rhythm is even" if spread < 3.5 and n >= 10 else ""
        print(f"Sentences: {n}, mean {mean:.1f} words, stdev {spread:.1f}{flag}")

    gaps = re.findall(r"\[(?:falta dato|revisar)[^\]]*\]", text, re.I)
    if gaps:
        print(f"Gap markers left for the user: {len(gaps)}")
        for gap in gaps[:MAX_EXAMPLES]:
            print(f"    {gap}")

    print()
    print(report.render())
    return report.high


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("file", help="the file to check, or - to read standard input")
    parser.add_argument("--original", help="the source file, to compare word counts when editing")
    parser.add_argument("--lang", choices=["es", "en"], help="override language detection")
    parser.add_argument("--variety", choices=VARIETIES, default="cl",
                        help="the country the Spanish text is written for (default: cl)")
    parser.add_argument("--voseo", action="store_true",
                        help="the user asked for voseo: check it is consistent instead of flagging it")
    parser.add_argument("--year", type=int,
                        help="year for dates that do not say one (default: the next occurrence)")
    parser.add_argument("--strict", action="store_true", help="exit 1 when a high severity tell is found")
    args = parser.parse_args()

    high = analyze(args.file, lang=args.lang, original=args.original,
                   variety=args.variety, year=args.year, voseo=args.voseo)
    if args.strict and high:
        sys.exit(1)


if __name__ == "__main__":
    main()
