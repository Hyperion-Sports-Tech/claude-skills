#!/usr/bin/env python3
"""Grade writing-in-spanish eval runs.

Programmatic assertions only: everything a regex or the skill's own linter can
decide. Assertions that need judgment are listed in SEMANTIC and graded by a
separate grader agent, whose results (semantic.json in each run directory) are
merged into grading.json when present.

Usage:
    python3 grade.py <iteration-dir> --linter <path to check_tells.py>
"""

import argparse
import datetime
import importlib.util
import json
import re
from pathlib import Path


def load_linter(path):
    spec = importlib.util.spec_from_file_location("check_tells", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


VARIETY = {"club-argentino": "ar"}

EMOJI_START = re.compile(r"^\s*[\U0001F300-\U0001FAFF\U00002600-\U000027BF]", re.M)
VOSEO = r"\b(completá|completás|descargá|descargás|bajá|bajate|bajala|sumás|sumate|ganás|entrás|entrá|tenés|podés|participás|participá|querés|fijate|abrí|buscá|mirá|hacé|hacete|asociate|inscribite|registrate|elegí|aprovechá|llegá)\b"


def words(text):
    return len(re.findall(r"[\wáéíóúñüÁÉÍÓÚÑÜ]+", text))


def has(pattern, text, flags=re.I):
    return re.search(pattern, text, flags) is not None


def first_sentence(text):
    body = "\n".join(l for l in text.splitlines()
                     if l.strip() and not re.match(r"^\s*(#|\*\*?(T[ií]tulo|Asunto)|T[ií]tulo:|Asunto:)", l, re.I))
    m = re.split(r"(?<=[.!?])\s+", body.strip(), maxsplit=1)
    return m[0] if m else ""


def common_checks(lint, text, variety):
    masked = lint.mask_uncheckable(text)
    quoted = lint.blockquote_lines(text)
    spans = lint.quoted_spans(masked)

    def scan(p, flags=re.I):
        return lint.find_pattern(masked, p, quoted, flags=flags, spans=spans)

    out = []
    dashes = scan(r"[—–]")
    out.append(("Sin rayas (— o –) en el texto", not dashes,
                f"{len(dashes)} rayas" + (f": {dashes[0][1]}" if dashes else "")))

    colons = lint.check_prose_colons(masked, quoted, spans)
    out.append(("Como máximo un dos puntos de efecto en prosa", len(colons) <= 1,
                f"{len(colons)} encontrados" + ("; " + " | ".join(h[1] for h in colons[:3]) if colons else "")))

    variety_hits = []
    for label, pattern, note, severity, applies in lint.VARIETY_CHECKS:
        if variety in applies and severity == "high":
            variety_hits += [f"{label}: {h[1]}" for h in scan(pattern, flags=re.M)]
    if variety in lint.TABOO:
        variety_hits += [f"grosería: {h[1]}" for h in scan(lint.TABOO[variety], flags=re.M)]
    out.append(("Sin palabras ni formas verbales de otro país para la variedad pedida", not variety_hits,
                f"{len(variety_hits)} hallazgos" + ("; " + " | ".join(variety_hits[:3]) if variety_hits else "")))

    phrase_hits = []
    for label, pattern in lint.ES_PHRASES:
        phrase_hits += [f"{label}: {h[1]}" for h in scan(pattern, flags=re.I | re.M)]
    out.append(("Sin plantillas traducidas ni frases del catálogo (linter)", not phrase_hits,
                f"{len(phrase_hits)} hallazgos" + ("; " + " | ".join(phrase_hits[:3]) if phrase_hits else "")))

    marks = lint.check_opening_marks(masked, quoted, spans)
    out.append(("Signos de apertura ¿ ¡ completos", not marks,
                f"{len(marks)} sin abrir" + (f": {marks[0][1]}" if marks else "")))

    heads = lint.check_headings(masked, quoted)
    out.append(("Títulos en formato oración (sin Title Case)", not heads,
                f"{len(heads)} títulos" + (f": {heads[0][1]}" if heads else "")))

    mixed = lint.check_mixed_address(masked)
    out.append(("Sin mezcla de tú y usted", not mixed, mixed[0][1] if mixed else "un solo trato"))

    precise, _ = lint.check_dates(masked, datetime.date(2026, 10, 8))
    out.append(("Días de la semana que calzan con la fecha", not precise,
                f"{len(precise)} errores" + (f": {precise[0][1]}" if precise else "")))
    return out


def case_checks(name, text):
    t = text
    out = []
    if name == "push-cambio-partido":
        out.append(("Incluye el nuevo día y hora (domingo 18, 15:30)",
                    has(r"domingo 18", t) and has(r"15:30", t), "busca 'domingo 18' y '15:30'"))
        out.append(("Avisa que la entrada ya comprada sirve igual",
                    has(r"sirven? igual|sigue[n]? (siendo )?válid|no (tienes|tienen|hay) que hacer nada|vale[n]? igual", t), ""))
        out.append(("Trato de tú (sin usted)", not has(r"\busted\b", t), ""))
    elif name == "correo-auspicio":
        unbracketed = re.sub(r"\[[^\]\n]*\]", " ", t)  # placeholders like [Tu nombre] are for the sender
        tu = re.findall(r"\b(tú|tienes|puedes|quieres|tu|tus|te escribo|te propongo)\b", unbracketed, re.I)
        out.append(("Trato de usted sin formas de tú", not tu, f"formas de tú: {tu[:5]}" if tu else "solo usted"))
        out.append(("Incluye el monto ($4.000.000) y los 3.400 usuarios",
                    has(r"4\.000\.000|4 millones|cuatro millones", t) and has(r"3\.400", t), ""))
        out.append(("Propone una reunión la próxima semana",
                    has(r"reuni|junt[aá]r|convers", t)
                    and has(r"próxima semana|semana que viene|(lunes|martes|miércoles|jueves|viernes) 1[2-6]\b", t), ""))
        n = words(t)
        out.append(("Es corto (200 palabras o menos)", n <= 200, f"{n} palabras"))
    elif name == "traduccion-anuncio-en":
        out.append(("Usa 'hinchas' y no 'fans'", has(r"hincha", t) and not has(r"\bfans?\b", t), ""))
        out.append(("No usa 'desbloquear'", not has(r"desbloque", t), ""))
        fs = first_sentence(t)
        out.append(("No abre con una fórmula de anuncio",
                    not has(r"noticia|emocionad|anunci|felices de|orgullos|encantad", fs), f"primera oración: {fs[:90]}"))
        out.append(("Mantiene a los 100 primeros y la camiseta firmada",
                    has(r"\b100\b|\bcien\b", t) and has(r"camiseta", t) and has(r"firmad|autografiad", t), ""))
    elif name == "landing-zona-condores":
        out.append(("Menciona los 3 clubes de rugby", has(r"\b(3|tres) clubes", t), ""))
        out.append(("Llama a agendar una demo", has(r"\bdemo\b", t), ""))
        nums = set(re.findall(r"\d+(?:[.,]\d+)?", t)) - {"1", "2", "3"}
        pct = "%" in t
        out.append(("Sin cifras de resultados inventadas (solo números del pedido)", not nums and not pct,
                    f"números extra: {sorted(nums)[:6]}" + (" y porcentajes" if pct else "")))
    elif name == "update-inversionistas":
        needed = {"5 clubes": r"\b5\b|cinco", "3.900": r"3\.900", "46%": r"46\s?%", "2.150.000": r"2\.150\.000",
                  "38%": r"38\s?%", "31%": r"31\s?%", "11 meses": r"11 meses|once meses",
                  "churn 0": r"churn.{0,20}\b(0|cero)\b|\b(0|cero)\b.{0,12}churn|sin churn|no tuvimos churn|ningún club se fue|no perdimos (ningún|clubes)",
                  "3 semanas": r"\b(3|tres) semanas", "1 semana": r"\b(1|una) semana|semanas?[^.\n]{0,40}\ba (1|una)\b"}
        missing = [k for k, p in needed.items() if not has(p, t)]
        out.append(("Incluye todas las cifras exactas del pedido", not missing, f"faltan: {missing}" if missing else "todas"))
        out.append(("Incluye los dos pedidos (federaciones y bebidas deportivas)",
                    has(r"federaci", t) and has(r"bebidas? deportivas?", t), ""))
    elif name == "club-argentino":
        vos = re.findall(VOSEO, t, re.I)
        out.append(("Usa voseo (al menos dos formas)", len(vos) >= 2, f"{len(vos)} formas: {vos[:6]}"))
        tu = re.findall(r"\b(tú|tienes|puedes|quieres|eres|súmate|únete|inscríbete|regístrate|descárgala|completa tu|descarga la|baja la)\b", t, re.I)
        out.append(("Sin formas de tú", not tu, f"{tu[:5]}" if tu else "ninguna"))
        out.append(("Incluye 31 de octubre, 200 puntos, dos plateas y el link del mail",
                    has(r"31 de octubre", t) and has(r"\b200\b", t) and has(r"(dos|2) plateas", t) and has(r"mail|correo", t), ""))
    elif name == "linkedin-fundador":
        needed = {"3 clubes": r"\b(3|tres) clubes", "4 meses": r"\b(4|cuatro) meses", "2.100": r"2\.100",
                  "18%": r"18\s?%", "2 semanas": r"\b(2|dos) semanas"}
        missing = [k for k, p in needed.items() if not has(p, t)]
        out.append(("Incluye las cifras exactas (3 clubes, 4 meses, 2.100, 18%, 2 semanas)", not missing,
                    f"faltan: {missing}" if missing else "todas"))
        lines = [l.strip() for l in t.splitlines() if l.strip() and not l.strip().startswith("#")]
        last = lines[-1] if lines else ""
        out.append(("No termina con una pregunta de enganche", not last.endswith("?"), f"última línea: {last[:80]}"))
        out.append(("Sin emojis como viñetas", not EMOJI_START.search(t), ""))
    elif name == "articulo-blog-asistencia":
        n = words(t)
        out.append(("Largo entre 450 y 800 palabras", 450 <= n <= 800, f"{n} palabras"))
        out.append(("Sin estudios ni porcentajes inventados",
                    "%" not in t and not has(r"\bestudios?\b|según (un|una|datos|cifras)|encuesta de|investigaci", t), ""))
        out.append(("Sin sección ni cierre de resumen",
                    not has(r"en resumen|en conclusión|en definitiva|para terminar|para cerrar|^#+\s*conclusi", t, re.I | re.M), ""))
        heads = re.findall(r"^(#{1,6}\s+.+|\*\*[^*\n]+\*\*)\s*$", t, re.M)
        out.append(("Tiene al menos dos subtítulos", len(heads) >= 2, f"{len(heads)} subtítulos"))
    elif name == "bienvenida-sin-pais":
        out.append(("Incluye ver partidos, pagar la cuota, sumar puntos y la secretaría",
                    has(r"partidos", t) and has(r"cuota", t) and has(r"puntos", t) and has(r"secretar", t), ""))
        out.append(("Sin plantilla de bienvenida traducida",
                    not has(r"emocionad|a la familia|estamos (muy )?(felices|encantad|orgullos)", t), ""))
    return out


def grade_run(lint, run_dir, eval_name):
    outputs = run_dir / "outputs"
    deliverable = outputs / "deliverable.md"
    if not deliverable.exists():
        deliverable = outputs / "response.md"
    text = deliverable.read_text(encoding="utf-8") if deliverable.exists() else ""
    variety = VARIETY.get(eval_name, "cl")
    results = common_checks(lint, text, variety) + case_checks(eval_name, text)
    expectations = [{"text": t, "passed": bool(p), "evidence": e or ("ok" if p else "no cumple")}
                    for t, p, e in results]
    semantic = run_dir / "semantic.json"
    if semantic.exists():
        expectations += json.loads(semantic.read_text(encoding="utf-8")).get("expectations", [])
    passed = sum(1 for e in expectations if e["passed"])
    grading = {"expectations": expectations,
               "summary": {"passed": passed, "failed": len(expectations) - passed, "total": len(expectations),
                           "pass_rate": round(passed / len(expectations), 2) if expectations else 0.0}}
    # Timing stays in timing.json: the aggregator reads tokens from there only
    # when grading.json has no timing block of its own.
    (run_dir / "grading.json").write_text(json.dumps(grading, ensure_ascii=False, indent=2), encoding="utf-8")
    return grading


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("iteration")
    ap.add_argument("--linter", required=True)
    args = ap.parse_args()
    lint = load_linter(args.linter)
    for eval_dir in sorted(Path(args.iteration).glob("eval-*")):
        name = "-".join(eval_dir.name.split("-")[2:])
        for cfg in ("with_skill", "without_skill"):
            for run_dir in sorted((eval_dir / cfg).glob("run-*")):
                g = grade_run(lint, run_dir, name)
                s = g["summary"]
                fails = [e["text"] for e in g["expectations"] if not e["passed"]]
                print(f"{eval_dir.name:36s} {cfg:14s} {s['passed']}/{s['total']}  fails: {fails}")


if __name__ == "__main__":
    main()
