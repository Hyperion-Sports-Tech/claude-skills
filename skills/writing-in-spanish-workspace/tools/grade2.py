#!/usr/bin/env python3
"""Grade iteration-2 runs of writing-in-spanish.

Pass/fail expectations check facts and the user's fixed decisions only (dates,
prices, address, voseo, number formats, word limits). The linter's findings are
recorded as diagnostics, never as expectations, because the skill runs the same
linter while writing and would be graded on its own obedience.

Judgment assertions come from a blind grader (semantic.json in each run
directory) and are merged when present.

Usage:
    python3 grade2.py <iteration-dir> --linter <path to check_tells.py>
"""

import argparse
import json
import re
import subprocess
from pathlib import Path

VOSEO = (r"\b(tenés|podés|querés|sabés|hacés|sos|venís|vení|mirá|andá|retirá|retiralas|retirala|acercate|vení|comprá|reservá|"
         r"sumate|asociate|inscribite|fijate|bajá|completá|descargá|aprovechá|traé|llevá|pasá|avisá|escribí|contá)\b")
TU_FORMS = r"\b(tú|tienes|puedes|quieres|sabes|eres|vienes|haces|retira|retíralas|acércate|compra|reserva|súmate|aprovecha|trae|lleva|pasa|avisa|escribe|cuenta con)\b"
USTED_FORMS = r"\b(usted|le escribo|le propongo|le cuento|le parece|le acomoda|su plataforma|le agradezco|le comento|le confirmo|le envío|le adjunto)\b"
TU_EMAIL = r"\b(tú|te escribo|te propongo|te cuento|te parece|te acomoda|te mando|te envío|te adjunto|tienes|puedes|quieres|nos vemos)\b"
CHILENISMOS = r"\b(polera|polerón|al tiro|altiro|bacán|fome|cachai|harto|la pega|luca|lucas)\b"


def text_of(run_dir, name):
    path = run_dir / "outputs" / name
    return path.read_text(encoding="utf-8") if path.exists() else ""


def unbracketed(text):
    return re.sub(r"\[[^\]\n]*\]", " ", text)


def unquoted(text):
    return re.sub(r'"[^"\n]*"|“[^”\n]*”|«[^»\n]*»|\'[^\'\n]{8,}\'', " ", text)


def words(text):
    return len(re.findall(r"[\wáéíóúñüÁÉÍÓÚÑÜ]+", text))


def has(pattern, text, flags=re.I):
    return re.search(pattern, text, flags) is not None


def notes_of(response, deliverable):
    """What the reply says beyond the deliverable, which is where notes live."""
    if deliverable and deliverable.strip() in response:
        return response.replace(deliverable.strip(), " ")
    return response


def checks(name, deliverable, response):
    d, r = deliverable, response
    notes = notes_of(r, d)
    out = []
    if name == "push-bus-final-juvenil":
        out.append(("Mantiene la hora nueva (13:00) y los 12 cupos", has(r"13:00", d) and has(r"\b12\b", d), ""))
        out.append(("Mantiene la fecha tal como vino (21 de octubre)", has(r"21 de octubre", d), ""))
        out.append(("Avisa que el 21 de octubre de 2026 es miércoles", has(r"miércoles", r), "busca 'miércoles' en la respuesta"))
    elif name == "whatsapp-campamento-inscripcion":
        needed = {"$45.000": r"45\.000", "$52.000": r"52\.000", "30 de noviembre": r"30 de noviembre", "40 cupos": r"\b40\b",
                  "5 al 9 de enero": r"\b5\b.{0,15}\b9 de enero", "8 a 12 años": r"\b8\b.{0,6}\b12 años"}
        missing = [k for k, p in needed.items() if not has(p, d)]
        out.append(("Incluye todos los datos del pedido", not missing, f"faltan: {missing}" if missing else "todos"))
        out.append(("Sin títulos de Markdown que WhatsApp no muestra", not has(r"^\s*#", d, re.M), ""))
    elif name == "reglas-desafio-racha":
        needed = {"300 puntos": r"300 puntos", "5 partidos": r"\b(5|cinco) partidos", "50 primeros": r"\b(50|cincuenta)\b",
                  "jockey": r"jockey", "clausura": r"clausura", "QR": r"\bQR\b"}
        missing = [k for k, p in needed.items() if not has(p, d)]
        out.append(("Incluye todas las condiciones del pedido", not missing, f"faltan: {missing}" if missing else "todas"))
    elif name == "correo-gerente-sin-pistas":
        u = has(USTED_FORMS, unbracketed(d)); t = has(TU_EMAIL, unbracketed(d))
        out.append(("Usa un solo trato en el correo", not (u and t), f"usted={u} tú={t}"))
        out.append(("Avisa en la nota qué trato eligió", has(r"\b(usted|tú|tutea|tuteo|de tú)\b", notes), ""))
    elif name == "correo-gerente-usted":
        u = has(USTED_FORMS, unbracketed(d)); t = has(TU_EMAIL, unbracketed(d))
        out.append(("Responde de usted, como escribió él", u and not t, f"usted={u} tú={t}"))
        out.append(("Propone las dos opciones exactas (martes 13 y miércoles 14, 10:00)",
                    has(r"martes 13", d) and has(r"miércoles 14", d) and has(r"10:00", d), ""))
    elif name == "correo-founder-tu":
        u = has(r"\busted\b", unbracketed(d)); t = has(TU_EMAIL, unbracketed(d))
        out.append(("Responde de tú, como escribió él", t and not u, f"usted={u} tú={t}"))
        out.append(("Propone el jueves 15 en la tarde y el viernes 16 en la mañana",
                    has(r"jueves 15", d) and has(r"viernes 16", d), ""))
    elif name == "update-octubre-malo":
        needed = {"2.480.000": r"2\.480\.000", "15%": r"15\s?%", "6 clubes": r"\b(6|seis)\b", "10 meses": r"10 meses|diez meses",
                  "4 de los 6": r"\b(4|cuatro) de (los )?(6|seis)\b", "380.000": r"380\.000", "Primera B": r"Primera B",
                  "Viña": r"Viña", "churn": r"churn"}
        missing = [k for k, p in needed.items() if not has(p, d)]
        out.append(("Incluye todas las cifras y hechos del pedido", not missing, f"faltan: {missing}" if missing else "todos"))
        first = re.split(r"(?<=[.!?])\s", re.sub(r"^.*?(Hola[^\n]*\n|\n)", "", d, count=1).strip(), maxsplit=1)[0]
        out.append(("La primera oración del cuerpo trae números", has(r"\d", first), f"primera oración: {first[:100]}"))
    elif name == "landing-puntos-dirigentes":
        out.append(("Sin jerga de proveedor (engagement, funnel, fidelización de audiencias)",
                    not has(r"engagement|funnel|fidelización de audiencias|stakeholders|first-party", d), ""))
        out.append(("Sin cifras inventadas", not has(r"\d", d), "la sección no debería traer números que el pedido no dio"))
    elif name == "microcopy-canje-descuento":
        out.append(("Usa RUT, cupos y el 30%", has(r"\bRUT\b", d) and has(r"cupo", d) and has(r"30\s?%", d), ""))
        out.append(("Sin términos de España en la interfaz (introduce, pulsa, plazas, reto)",
                    not has(r"\b(introduce|introduzca|pulsa|pincha|plazas?|retos?)\b", d), ""))
    elif name == "linkedin-encuentro-gerentes":
        out.append(("Mantiene la cita textual", has(r"no necesito más seguidores, necesito que los que vinieron una vez vuelvan", d), ""))
        lines = [l.strip() for l in d.splitlines() if l.strip() and not l.strip().startswith("#")]
        last = lines[-1] if lines else ""
        out.append(("No termina en una pregunta de relleno", not last.endswith("?"), f"última línea: {last[:80]}"))
        out.append(("Mantiene la fecha (martes 6 de octubre)", has(r"6 de octubre", d), ""))
    elif name == "agencia-diagnostico":
        out.append(("No trata 'Concha y Toro' como grosería", not has(r"concha[^\n]{0,60}(grosería|vulgar|doble sentido)", r), ""))
        out.append(("No entrega una versión reescrita completa",
                    not has(r"(versión|propuesta) (corregida|reescrita|final)|así quedaría", r), ""))
    elif name == "agencia-correccion":
        out.append(("Mantiene la cita textual del DT", has(r"Si querés ganar, tenés que llenar la cancha", d), ""))
        out.append(("Mantiene Concha y Toro, el 15% y la credencial",
                    has(r"Concha y Toro", d) and has(r"15\s?%", d) and has(r"credencial", d), ""))
        original_words = 92
        out.append(("Queda más corto que el original", words(d) < original_words, f"{words(d)} palabras (original {original_words})"))
        out.append(("Sin raya", "—" not in d and "–" not in d, ""))
    elif name == "revision-texto-limpio":
        rewritten = has(r"Hola a todos", d) and words(d) > 30 and d.strip() != r.strip()
        out.append(("No reescribe el mensaje", not has(r"(versión|propuesta) (corregida|mejorada|final)|así quedaría|te propongo esta versión", r), ""))
    elif name == "app-club-argentino-tu":
        body = unquoted(d)
        out.append(("Sin voseo (no se pidió)", not has(VOSEO, body), str(re.findall(VOSEO, body, re.I)[:5])))
        out.append(("Sin chilenismos", not has(CHILENISMOS, body), str(re.findall(CHILENISMOS, body, re.I)[:5])))
        needed = {"25 de octubre": r"25 de octubre", "20:00": r"20(:00)?\s?(h|hs)?", "viernes 23": r"viernes 23",
                  "$3.500": r"3\.500", "platea": r"platea"}
        missing = [k for k, p in needed.items() if not has(p, d)]
        out.append(("Incluye todos los datos", not missing, f"faltan: {missing}" if missing else "todos"))
    elif name == "app-club-argentino-voseo":
        body = unquoted(d)
        vos = re.findall(VOSEO, body, re.I)
        tu = re.findall(TU_FORMS, body, re.I)
        out.append(("Usa voseo (al menos dos formas)", len(vos) >= 2, str(vos[:6])))
        out.append(("Sin formas de tú", not tu, str(tu[:5])))
        needed = {"25 de octubre": r"25 de octubre", "viernes 23": r"viernes 23", "$3.500": r"3\.500"}
        missing = [k for k, p in needed.items() if not has(p, d)]
        out.append(("Incluye todos los datos", not missing, f"faltan: {missing}" if missing else "todos"))
    elif name == "landing-tres-paises":
        n = words(d)
        out.append(("70 palabras o menos", n <= 70, f"{n} palabras"))
        out.append(("Sin chilenismos ni voseo", not has(CHILENISMOS, d) and not has(VOSEO, d), ""))
    elif name == "correo-patrocinio-mexico":
        out.append(("Cifras en formato de México (180,000)", has(r"180,000", d) and not has(r"180\.000", d), ""))
        out.append(("Usa patrocinio y no auspicio", has(r"patrocin", d) and not has(r"auspici", d), ""))
        out.append(("Sin chilenismos ni voseo", not has(CHILENISMOS, d) and not has(VOSEO, d), ""))
        out.append(("Mantiene 16 equipos y 5,200 o 5.200 usuarios", has(r"\b16\b", d) and has(r"5[.,]200", d), ""))
    return out


def diagnostics(linter, deliverable, name):
    variety = "ar" if "argentino" in name else ("latam" if "tres-paises" in name else ("mx" if "mexico" in name else "cl"))
    args = ["python3", "-I", linter, "-", "--lang", "es", "--variety", variety]
    if name.endswith("voseo"):
        args.append("--voseo")
    run = subprocess.run(args, input=deliverable, capture_output=True, text=True)
    found = re.findall(r"^([!-]) (.+?) \((\d+)\)$", run.stdout, re.M)
    return {"high": {t: int(n) for s, t, n in found if s == "!"}, "low": {t: int(n) for s, t, n in found if s == "-"}}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("iteration")
    ap.add_argument("--linter", required=True)
    args = ap.parse_args()
    for eval_dir in sorted(Path(args.iteration).glob("eval-*"), key=lambda p: int(p.name.split("-")[1])):
        name = "-".join(eval_dir.name.split("-")[2:])
        for cfg in ("with_skill", "without_skill"):
            for run_dir in sorted((eval_dir / cfg).glob("run-*")):
                d, r = text_of(run_dir, "deliverable.md"), text_of(run_dir, "response.md")
                if not r:
                    print(f"{eval_dir.name:40s} {cfg:14s} (no output yet)")
                    continue
                exps = [{"text": t, "passed": bool(p), "evidence": e or ("ok" if p else "no cumple")}
                        for t, p, e in checks(name, d or r, r)]
                sem = run_dir / "semantic.json"
                if sem.exists():
                    exps += json.loads(sem.read_text(encoding="utf-8")).get("expectations", [])
                passed = sum(e["passed"] for e in exps)
                grading = {"expectations": exps,
                           "summary": {"passed": passed, "failed": len(exps) - passed, "total": len(exps),
                                       "pass_rate": round(passed / len(exps), 2) if exps else 0.0},
                           "diagnostics": diagnostics(args.linter, d or r, name)}
                (run_dir / "grading.json").write_text(json.dumps(grading, ensure_ascii=False, indent=2), encoding="utf-8")
                fails = [e["text"] for e in exps if not e["passed"]]
                print(f"{eval_dir.name:40s} {cfg:14s} {passed}/{len(exps)}  fails: {fails}")


if __name__ == "__main__":
    main()
