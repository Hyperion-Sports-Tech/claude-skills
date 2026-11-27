# Independent review of the merged `writing-in-spanish` skill

Date: 2026-10-09. Scope: review only. No skill file was modified; this report is the only file created.

Paths are relative to `/Users/tomasdussaillant/repos/skills/skills/` and line numbers refer to the files as they are today. Tags in section 4: **[new]** means the merge introduced it, **[stale]** means the fixed decisions made it outdated, **[carried]** means it was already there and the merge kept it.

## 1. Verdict

The merge holds together. `writing-in-spanish` now has redaccion-espanol's Chilean grammar, register levels, sports glossary, structural pass and editing mode, plus the pre-merge channel guide, date check and delivery rules. The five fixed decisions are implemented consistently in `SKILL.md`, `variedades.md` and the checker, apart from four gaps listed in section 2. Most of the earlier handoff is still open or partial. Style preferences are still stated as grammar, and the gerund rule got stricter because the merge dropped redaccion-espanol's caveats. The structural quotas came in with `estructura.md`, the English glossary contradicts the audience rules, and there are no approved writing samples. The checker fixed one of the four reported false positives (lowercase "dieciséis") and still fails strict mode on the other three. I found more than a dozen further false positives, about ten of which fail `--strict`, and two misses. Before the first evaluation of the merged version, three things need to happen: remove the leftover `skills/redaccion-espanol/` directory, stop the grader from requiring voseo in the Argentine case, and replace the eval prompts whose answers now appear in the skill text.

## 2. Status of the handoff recommendations

| # | Recommendation | Status | Evidence | What remains |
|---|---|---|---|---|
| 1 | Separate speaker from reader location (superseded by decision 4) | Implemented, with 4 gaps | Consistent with decision 4: `writing-in-spanish/SKILL.md:13-14`, `:51-52`; `references/variedades.md:5`, `:162-168`, `:184`, `:192`, `:199`; `references/ai-tells-es.md:348`; `scripts/check_tells.py:25-28`, `:728-733` (voseo is flagged unless `--voseo`; verified in section 3). Gaps: (a) `variedades.md:7` and `:188` say the club's own published texts win, which can override the voseo rule at `:5`; (b) `variedades.md:211` (Colombia) and `canales.md:245` (proposals) hard-code usted and skip decision 3's question; (c) the workspace grader still requires voseo (`writing-in-spanish-workspace/tools/grade.py:142-146`); (d) nothing tells the user that a text published in an Argentine club's voice went out in tú | Clarify which rule wins, align the two usted rules, fix the grader, optional delivery note (section 5) |
| 2 | Approved writing samples and a log of user corrections | Open | There is no samples file in `references/`. `SKILL.md:55` only says that user texts override the skill. The only voice models are invented (`canales.md:5`, `:261`; `estructura.md:38`). Synthetic eval prompts ship inside the skill (`evals/evals.json`, eval 6: "Soy Tomás, fundador de Zona Cóndores..." with pilot numbers) | Create the file and fill it with real texts (questions in section 6) |
| 3 | Separate style from grammar, fix the gerund claim, remove quotas | Partial, mostly open | The consequence gerund is still called an error (`SKILL.md:132`; `ai-tells-es.md:169-183`) and flagged at high severity (`check_tells.py:151`). Colons between two complete sentences "sobran" (`SKILL.md:83`; `ai-tells-es.md:386`). The explicit pronoun "es inglés", with contrast as the only exception (`SKILL.md:127`; `ai-tells-es.md:147`). The adjective goes "casi siempre después" (`ai-tells-es.md:151`). Quotas: `estructura.md:27`, `:84`, `:94`, `:120`, `:122`; `SKILL.md:162`; `ai-tells-es.md:227`, `:388`, `:519`. Progress: the short-sentence guidance is balanced (`SKILL.md:73`; `ai-tells-es.md:406`), and there are "do not flag" lists (`ai-tells-es.md:548-562`; `editar.md:109-123`) | Reword four rules as preferences and delete the quotas |
| 4 | English terms depend on the audience | Partial | Audience-aware: `SKILL.md:55`, `:104`; `deporte.md:134`, `:147`; `canales.md:230` (investors keep MRR and churn), `:282`. Contradicted by the unconditional "se quedan en inglés" lists in `glossary-keep-in-english.md:20-29` (engagement, funnel, fan engagement, matchday, membership, season pass, login, sign up) | Say in the glossary which reader each list is for |
| 5 | Checker false positives, review effort scaled to risk | Partial | One of the four reported cases is fixed (section 3). Findings inside quotations still count toward strict mode (`check_tells.py:339-341`, `:390-391`). Short Chilean texts get a light path (`SKILL.md:45`), and the catalog is only for texts over 150 words (`SKILL.md:42`, `:201`). Nothing checks prices, deadlines and eligibility against the request, apart from the weekday check (`SKILL.md:170`) and the challenge rules (`canales.md:65`) | Checker fixes; a facts check step |
| 6 | Activation overlap and hand-copied rule files | Partial | The two descriptions are now separate (`writing-in-spanish/SKILL.md:3-15`; `humanizer/SKILL.md:3-12`), and the English checks still work. But `skills/redaccion-espanol/` is still in the repo and its description covers everything `writing-in-spanish` covers (`redaccion-espanol/SKILL.md:4`). `humanizer/SKILL.md:26` still lists Spanish copy under "When to use", and `humanizer/SKILL.md:146` contradicts decision 3. Four files are copied by hand (identical today, checked with `cmp`), and the merge added `variedades.md` to humanizer, which is now English-only | Remove the directory, fix the two humanizer lines, add a sync check |

## 3. Checker results

Setup, from any directory:

```bash
CHK=/Users/tomasdussaillant/repos/skills/skills/writing-in-spanish/scripts/check_tells.py
printf '%s\n' '<texto>' | python3 -I "$CHK" - --variety cl                 # normal mode
printf '%s\n' '<texto>' | python3 -I "$CHK" - --variety cl --strict; echo $? # strict mode
```

Every case uses `--variety cl` unless noted. "Exit" is the exit code in `--strict` mode, where 1 means fail. To confirm the "before" column, I also ran the pre-merge checkers: `writing-in-spanish-workspace/skill-snapshot-it1/scripts/check_tells.py` and `writing-in-spanish-workspace/redaccion-espanol-snapshot/scripts/revisar_es.py`. The humanizer copy of the checker is byte-identical, so it gives the same results.

### 3a. The four cases from the handoff

| Case | Text | Current output, normal mode | Exit | Right? | Before (it1 / revisar_es) |
|---|---|---|---|---|---|
| "dieciséis" | `El club sumó dieciséis entrenamientos este mes.` | `No mechanical tells found.` | 0 | Yes, fixed | it1 failed / revisar_es passed |
| Same word, capitalized (my variant) | `Dieciséis clubes ya usan la app.` | `! ES: español de España (1)` on `Dieciséis` | 1 | No. The exception at `check_tells.py:233` is case-sensitive because the variety checks run without `re.I` (`:727`). revisar_es.py used `re.I` | it1 failed / revisar_es passed |
| "Concha y Toro" | `Este año cerramos el auspicio con Concha y Toro.` | `! ES: grosería o doble sentido (1)` on `Concha` | 1 | No. `variedades.md:227` itself exempts surnames and proper names | it1 failed / revisar_es passed |
| Voseo inside an inline quotation | `El presidente de Ribera nos escribió: "Si querés, vení el sábado y lo hablamos con calma".` | `! ES: voseo rioplatense (2)`, both tagged `[in quote, probably leave it]`, plus `- ES: dos puntos en prosa (1)` on the colon that introduces the quotation | 1 | No. The hits are tagged but still counted as high. The colon before a quotation is a use that `SKILL.md:83` and `ai-tells-es.md:388` allow | both failed |
| Voseo inside a blockquote | `> Si querés, vení el sábado y lo hablamos con calma.` | `! ES: voseo rioplatense (2)`, tagged as quoted | 1 | No, same cause | both failed |
| Literal "al final del día" | `El entrenamiento termina al final del día.` | `! ES: calco del inglés (1)` on `al final del día` | 1 | No. A literal time phrase gets high severity (`check_tells.py:137`) | both failed |

### 3b. My own cases

| Case | Text | Current output, normal mode | Exit | Right? |
|---|---|---|---|---|
| Perfect tense for an open period | `Este año hemos sumado 2.000 socios y nunca hemos jugado en Concepción.` | `- ES: pretérito compuesto de España (2)` | 0 | No, low severity. `SKILL.md:129` and `variedades.md:49` call this exact use correct |
| "plantilla" meaning template | `Te mando la plantilla del correo de bienvenida para que la revises.` | `- ES: deporte de España o México (1)` | 0 | No, low. `deporte.md:40` says this is the Chilean meaning, and `SKILL.md:123` and `:169` use the word that way |
| "ensayo" meaning rehearsal | `El ensayo de la ceremonia es el viernes a las 18:00.` | `- ES: deporte de España o México (1)` | 0 | No, low |
| "prórroga" meaning extension | `Pedimos una prórroga de una semana para entregar la rendición del fondo.` | `- ES: deporte de España o México (1)` | 0 | No, low |
| "jornada" | `La jornada de puertas abiertas es el sábado 17 de octubre.` | `No mechanical tells found.` | 0 | Yes |
| Capitalized date | `Te esperamos el Sábado 17 de Octubre en la sede.` | `! ES: mes o día con mayúscula (2)` | 1 | Yes |
| Proper names that contain a month or a day | `Nos juntamos en la sede de calle 21 de Mayo y no hay partido el Viernes Santo.` | `! ES: mes o día con mayúscula (2)` | 1 | No. A street name and a religious holiday, which the RAE capitalizes |
| "en plan" in pricing copy | `Los clubes que están en plan anual tienen dos meses gratis.` | `! ES: español de España (1)` on `en plan` | 1 | No, most likely. The pattern came from revisar_es.py |
| "éxito de taquilla" | `La película del club fue un éxito de taquilla.` | `! ES: deporte de España (1)` | 1 | No. The phrase is used across the Spanish-speaking world |
| "coches de guagua" | `Hay estacionamiento para coches de guagua junto a la boletería.` | `! ES: palabra de otro país (1)` | 1 | No. In Chile "coche" is the word for a baby stroller |
| "al carro" in a shop interface | `Agrega la camiseta al carro y paga con tarjeta.` | `- ES: palabra de otro país (1)` | 0 | No, low. `canales.md:202` lists "carro de compras, carrito" as the Chilean interface term |
| "checas" meaning Czech | `Las tenistas checas ganaron el dobles.` | `! ES: mexicanismo fuera de México (1)` | 1 | No. The pattern for the Mexican verb "checar" at `:270` includes "checas" |
| "copados" meaning full | `Los cupos del campamento ya están copados.` | `! ES: argentinismo fuera del Río de la Plata (1)` | 1 | No. "Copar" (to fill completely) is general Spanish. The Argentine slang is "copado" meaning cool |
| Locative "en el corazón de" | `La sede está en el corazón de Ñuñoa.` | `! ES: calco del inglés (1)` | 1 | Doubtful. The locative metaphor is long-established Spanish |
| Colon before an announced enumeration | `El auspicio cuesta $4.000.000. Les ofrecemos tres cosas: logo en las camisetas, presencia en la app y un stand en la final.` | `- ES: dos puntos en prosa (1)` | 0 | No |
| The same plus a second correct colon | (the previous text) + `Necesitamos dos datos: el logo en vectores y el contacto de su agencia.` | `! ES: dos puntos en prosa (2)`, which turns high at two or more (`:720`) | 1 | No |
| Colon for a specification after another sentence | `El partido se cambió al domingo 18 a las 15:30. Misma cancha: Estadio Municipal de La Reina.` | `- ES: dos puntos en prosa (1)` | 0 | No. The label test counts words from the start of the line, not the sentence (`:503`). This exact pattern failed the no-skill baseline in round 1, eval 0 |
| Simultaneous gerund | `El presidente habló con la prensa, destacando el trabajo de las series menores.` | `! ES: gerundio de posterioridad (1)` | 1 | No |
| Literal toast | `Cerramos el año en el quincho, brindando por el ascenso.` | `! ES: gerundio de posterioridad (1)` | 1 | No |
| Consequence gerund | `El club bajó el precio del abono, generando una fila de dos cuadras en la boletería.` | `! ES: gerundio de posterioridad (1)` | 1 | It should ask for review, not fail. Fundéu accepts the consequence gerund |
| Tú and usted mixed without the word "usted" | `Estimada Carolina: Le escribo para proponerle que Constructora Austral auspicie el torneo. Si te interesa, podemos reunirnos el martes 13 o el miércoles 14.` | `No mechanical tells found.` | 0 | No, a miss. The check needs the literal word "usted" (`:306-308`, `:630-639`) |
| Short Spanish text | `¡Nueva camiseta! Desbloquea tu descuento hoy mismo.` | `Language detected: en`, no findings | 0 | No, a miss. With `--lang es` it reports `! ES: calco del inglés` on `Desbloquea` and exits 1. The command in `SKILL.md:194` does not pass `--lang` |
| Club exclamations | `¡Los esperamos! ¡Vamos, Pehuén!` | `- Exclamation marks (2)` with the note "One per document is usually one more than needed" | 0 | The note contradicts `SKILL.md:123`, which recommends exactly these closings |
| Weekday that does not match the date | `El partido es el sábado 18 de octubre a las 15:30.` | `! ES: día de la semana que no calza con la fecha (1)`: "el 18 de octubre es domingo" | 1 | Yes |
| Calque inside a quotation | `"Al final del día, lo que importa es la cancha", dijo el DT.` | `! ES: calco del inglés (1)`, tagged as quoted | 1 | No (the quotation problem again) |
| Decision 4, `--variety ar`, tú version | `Ya está la app de Ribera. Descárgala desde el link que te llegó por mail y completa tu perfil antes del 31 de octubre, así sumas 200 puntos y entras al sorteo de dos plateas para el clásico.` | `No mechanical tells found.` | 0 | Yes |
| Decision 4, `--variety ar`, voseo version (the round-1 output) | `¡Ya está la app de Ribera! 🏀 Bajala desde el link que te llega por mail y completá tu perfil. Si lo hacés antes del 31 de octubre, sumás 200 puntos...` | `! ES: voseo rioplatense (2)`, `- Emoji (1)` | 1 | Yes, per decision 4. With `--voseo` only the emoji remains and the exit code is 0, also correct |
| Real tells (sanity check) | `Estamos emocionados de anunciar que ahora puedes desbloquear recompensas exclusivas, permitiendo que vivas una experiencia única.` | announcement template, calque (`desbloquear`), filler noun phrase, gerund | 1 | Yes |

### 3c. What the results show

- **Five root causes.**
  - Quoted findings are tagged but still added to the strict count (`Report.add`, `check_tells.py:339-341`).
  - The variety checks are case-sensitive on purpose (`:222-224`), which broke the "dieciséis" exception for capitalized words.
  - The colon label test measures from the start of the line, not the sentence.
  - Language detection depends on function words, so a short Spanish text can be read as English.
  - Several patterns were imported from revisar_es.py at high severity without the context that made them safe.
- **Fair comparison.** I ran the merged and pre-merge checkers on the 18 round-1 deliverables. The merged checker added no new high-severity findings except the intended voseo flags in eval 5. The new false positives show up in sentences like the ones above, not in typical club messages.
- **Colons in round 1.** Two of the nine no-skill failures came from the colon count (eval 0 and eval 7). All six flagged colons in those two outputs introduce a specification, an explanation or an announced question, and the RAE's Diccionario panhispánico de dudas (DPD) lists all of these as correct uses. Part of the "100% with the skill vs 90% without" result rests on this rule.
- **`--original`.** Any growth, even one word, prints `PROBLEM, the rewrite grew` and fails `--strict` (`:781-784`). `editar.md:21` allows "un largo parecido" when polishing or adapting.

## 4. Problems the merge introduced or left behind, most severe first

1. **The evaluation setup contradicts the decisions and leaks answers [stale + new].**
   - `tools/grade.py:142-146` still expects "Usa voseo (al menos dos formas)" and "Sin formas de tú" for eval 5. The semantic assertion for `club-argentino` in `tools/semantic_assertions.json` says "Se lee natural para un socio argentino (vocabulario y trato)", and round-1 graders treated voseo as meeting it. Under decision 4 the merged skill should fail both.
   - The skill text now contains answers to eval prompts.
     - `variedades.md:139` uses eval 1's case: Carolina, a gerenta at a constructora, gets usted. It also uses the relationship cues from redaccion-espanol evals 1 and 6 ("lo conocí en un seminario", "nos presentó un amigo").
     - `SKILL.md:169` quotes evals 6 and 3 ("uno de los clubes", "tres clubes de rugby") and eval 8 ("correo de bienvenida").
     - `canales.md:282` maps eval 2's terms (season pass, jersey, merch, fans). That line was already in the pre-merge skill, so round 1's eval 2 favored the skill.
   - Round-1 records are weaker than they look. `iteration-1/benchmark.md` says 3 runs per configuration, but `benchmark.json` has 1 run per cell, and `feedback.json` has no human reviews.
2. **A second Spanish skill is still in the repo [new].**
   - `skills/redaccion-espanol/` is identical to the workspace snapshot (`diff -rq` shows nothing). Its description (`redaccion-espanol/SKILL.md:4`) claims every Spanish writing, translation, editing and review request. If the repo is installed as a whole, two skills compete for every Spanish request.
   - A third-party plugin also competes. `humanizer@humanizer` 3.0.0 is installed globally and shows up as `humanizer:humanizer`. Its description works in any language ("Use when editing or reviewing prose for AI tells"), so it will compete for "suena a IA" requests, and it shares the name "humanizer".
   - Neither `writing-in-spanish` nor the repo's humanizer is installed in `~/.claude/skills` today.
3. **Rules that conflict with the fixed decisions [new + carried].**
   - `canales.md:245` (proposals): "Usted si no conoces al lector." Decision 3 says decide from context and ask when there is no signal.
   - `variedades.md:211` (Colombia): "en un primer contacto va usted" skips the question. `variedades.md:205` (Mexico) is also written as a rule. Both work as signals, not as rules.
   - `variedades.md:7` ("si ... tienen ... textos ya publicados, sigue lo suyo") and `:188` ("mandan esos") sit above `:5` ("El voseo va solo si el usuario lo pide"). An Argentine club's own voseo texts could be read either way.
   - The fallback for when the model cannot ask was dropped. The pre-merge skill said "elige lo más probable, sigue y avísalo" (`skill-snapshot-it1/SKILL.md:32`). In automated runs, subagents, or calls from another skill (`editar.md:133`), decision 3's question has nowhere to go.
   - `humanizer/SKILL.md:146`: "usted only for institutional and sponsor documents" contradicts decision 3 in the fallback path.
   - **Cost of decision 4, as requested (not a recommendation to reverse it).** In round 1, both the pre-merge skill and the no-skill baseline wrote the Argentine club's app message in voseo (eval 5 outputs). The pre-merge profile said that in Argentina tú "suena a doblaje o a texto de otro país" (`skill-snapshot-it1/references/variedades.md:90`). The merged skill will publish tú in the club's own voice, to the club's own members. Readers will understand it (`variedades.md:192`). But it marks the copy as written from outside in exactly the texts where local identity matters most, and it depends on Tomás remembering to ask for voseo every time. The checker enforces the default: voseo is high severity unless `--voseo` is passed.
4. **Grammar claims got stricter [new].**
   - The merge dropped redaccion-espanol's `puntuacion-y-sintaxis.md`. That file said "El gerundio que expresa simultaneidad está bien" (`:165`) and listed the correct uses of the colon (`:42`). The merge kept the pre-merge absolute wording: `SKILL.md:132` ("es un error en español") and `ai-tells-es.md:173` ("es un error gramatical ... es incorrecto en español").
   - Fundéu accepts both immediate posteriority and consequence, e.g. "El río se desbordó, obligando a los habitantes a huir en medio de la noche". The checker flags even simultaneous uses at high severity (section 3).
   - The colon rule (`SKILL.md:83`; `ai-tells-es.md:386`) says colons between two complete sentences "sobran". The DPD lists cause and effect, conclusion, and explanation as standard uses of the colon between sentences.
   - `editar.md:70` shows the effect. Its "Después" example replaced humanizer's correct enumeration colon (`humanizer/SKILL.md:80`: "Tenemos dos problemas: el costo de adquisición y la retención") with a comma.
   - Also lost from that file: lowercase for job titles and nationalities (`:108`), lowercase after a colon (`:109`), and no comma between subject and verb (`:86`).
5. **Quotas came in with `estructura.md` [carried in by the merge].**
   - The quotas: `estructura.md:27` ("Elige una o dos intervenciones del menú. No más."), `:84` ("Una. Dos ya son un recurso."), `:94` ("Una o dos por texto, y distintas a las del texto anterior."), `:120` ("de cada tres posts conviene que uno no la diga ... no repitas la misma forma dos veces seguidas") and `:122`. Also `SKILL.md:162` and `ai-tells-es.md:519`.
   - The skill keeps no record of earlier texts, so "different from the previous one" can only be met by varying at random.
   - The exclamation quota (`ai-tells-es.md:227`, "Un signo de exclamación por documento es suficiente, y muchas veces sobra") and the checker note (`check_tells.py:700-701`) contradict `SKILL.md:123`, `:155` and `:205`.
6. **Other contradictions [mostly new].**
   - `glossary-keep-in-english.md:23`, `:26`, `:29` keep engagement, funnel, fan engagement, matchday, membership, season pass, login and sign up in English for every reader. The rest of the skill disagrees:
     - `deporte.md:134` prefers "día de partido" over matchday for clubs.
     - `deporte.md:147` and `SKILL.md:55` call engagement and funnel the vendor's words.
     - `canales.md:198-199` uses "Iniciar sesión" and "Registrarse".
     - `canales.md:282` turns season pass into "abono", and `:287` uses "membresía".
   - `ai-tells-es.md:476` says "en última instancia" is not an error. `check_tells.py:146` flags it as an empty closing at high severity.
   - `ai-tells-es.md:427` recommends "Junto con saludarte", while `canales.md:111` says "Junto con saludar" sounds stiff in a tú email. `SKILL.md:119` and `ai-tells-es.md:427` duplicate the same table and already differ.
   - `ai-tells-es.md:48` says the tells in sections 15 to 17 are the most frequent. `ai-tells-es.md:173` says the gerund is "la señal más frecuente".
   - The `--original` verdict (`check_tells.py:781-784`) conflicts with `editar.md:21`. The docstring (`check_tells.py:9-11`) still describes humanizer as the editor and writing-in-spanish as the writer.
   - In humanizer:
     - `humanizer/SKILL.md:26` still lists "Spanish copy that sounds translated" under "When to use".
     - `humanizer/SKILL.md:178` treats low sentence-length variance (under 5 words) as the one signal worth acting on by itself. `check_tells.py:645-648` says "never as evidence on its own" and uses 3.5 as the threshold (`:791`).
   - `writing-in-spanish/SKILL.md:14` sends "English prose" to humanizer, but humanizer only edits existing English text (`humanizer/SKILL.md:11`).
7. **Reading cost [new].**
   - `SKILL.md` grew from 2,329 to 3,303 words (+42%).
   - For a two-line push, the skill says to read `SKILL.md` and "la sección del canal" of `canales.md`. It gives no way to find a section's lines, so the 3,028-word file gets read whole: about 6,300 words before the first word of the push.
   - A 600-word article for Argentine sports readers loads about 19,000 words: SKILL.md, canales, variedades, deporte, estructura, ai-tells-es and the glossary.
   - Round 1 measured the smaller pre-merge skill at 1.98 times the tokens and 2.05 times the time of no skill (124,991 vs 63,130 tokens; 463 s vs 226 s).
   - `SKILL.md:89-100` and `:110-121` duplicate `ai-tells-es.md:482-499` and `:412-427`. The copies have already drifted (item 6).
8. **Synthetic facts in voice examples [new to this skill + carried].**
   - `estructura.md:38` is an unmarked first-person anecdote: "el gerente de un club de Primera B me mostró ... 1.900 filas". It echoes redaccion-espanol eval 1, where a Primera B club has about 1,800 abonados. `estructura.md:67` adds "300 abonos menos". The disclaimer at `canales.md:5` covers only `canales.md`.
   - `ai-tells-es.md:62` ("400 mil seguidores en Instagram y cero datos propios"), `:225` and `editar.md:99` ("el club, por fin, sabe quiénes son") are positioning lines for Zona Cóndores. That looks like Tomás's real product (this environment has a zonacondores connector), so the model may reuse the lines as approved claims.
   - `canales.md:261` is the only LinkedIn model. It is an invented first-person founder voice with a business model close to his.
   - `evals/evals.json` ships inside the skill folder, with "Soy Tomás, fundador de Zona Cóndores" and synthetic pilot results, MRR and runway.
9. **Checker false positives added by the merge [new].**
   - Imported from revisar_es.py at high severity: "en plan" (`:236`) and "taquilla" (`:255`).
   - Imported at low severity: the perfect tense (`:250-253`) and plantilla, ensayo, prórroga, portero, vestuario (`:258-261`).
   - A new high-severity check for capitalized days and months (`:303-304`, `:757-758`) also catches street names and holidays.
   - A regression: capitalized "Dieciséis" (`:233` with `:727`).
10. **The neutral Latin American profile got thinner [new].** Decision 5 asks for a neutral profile. The pre-merge section 7 (`skill-snapshot-it1/references/variedades.md:198-206`) covered vocabulary that works everywhere, warned that "1.500" reads as 1.5 in Mexico, and said to name the currency. It is now one paragraph (`variedades.md:184`), while `ai-tells-es.md:366` still points to an "español neutro" profile.
11. **Hand-copied files [new for `variedades.md`].** The four shared files are identical today. The merge added `variedades.md` (17 KB) to humanizer, which is now English-only and keeps Spanish only as a fallback. Every future edit has to be copied by hand, and nothing checks that it was.
12. **Small items.**
    - `writing-in-spanish/scripts/__pycache__/` is inside the skill and not covered by `.gitignore`.
    - `ai-tells-es.md:507` [carried] misstates StoryScope. The paper reports 93.2% macro-F1 for narrative features, not "acierto". The 1.6-point drop (95.5 to 93.9 macro-F1) came from automated span-level rewriting (LAMP, with Gemini as the rewriter, on 278 stories), not from "un editor profesional".

## 5. Recommended changes, in priority order

### Before the next evaluation

1. **Delete `skills/redaccion-espanol/`**, or move it under `writing-in-spanish-workspace/`. Why: its description competes for every Spanish request, and the snapshot already keeps an exact copy.
2. **Bring the grader in line with the decisions.**
   - In `writing-in-spanish-workspace/tools/grade.py:142-146`, require tú forms and no voseo, keep the date, points and plateas check, and add a no-chilenismos check.
   - In `tools/semantic_assertions.json` (`club-argentino`), use: "Usa tú y palabras que un socio argentino reconoce (platea, cuota social), sin chilenismos ni voseo".
   - Make the colon count (`grade.py:63`) a diagnostic, not a pass/fail expectation.
   - Why: otherwise the merged version fails for following decision 4, and the baseline fails for using correct colons.
3. **Remove the eval answers from the skill.**
   - Rewrite the examples at `variedades.md:139` with cases that appear in no eval, e.g. "una gerenta de una aseguradora que te escribió de usted" or "el fundador de una app de running que te tuteó por LinkedIn".
   - In `SKILL.md:169`, replace "uno de los clubes" and "tres clubes de rugby" with neutral wording such as "un auspiciador" or "varios colegios".
   - Write new held-out prompts to replace evals 1, 2, 3, 6 and 8 (section 7).
   - Why: the evaluation has to measure behavior, not whether the skill remembers its own examples.
4. **Align the four places that contradict decisions 3 and 4.**
   - `canales.md:245`: replace with "El trato se decide como en la sección 6 de `variedades.md`."
   - `variedades.md:211`: replace with "En Colombia el usted es frecuente incluso entre gente cercana, así que en un primer contacto es una pista fuerte para usted." Rephrase Mexico (`:205`) the same way.
   - `variedades.md:7`: append "Esto vale para palabras y formatos; el voseo va solo si el usuario lo pide, aunque el club escriba con vos" (or whatever Tomás answers to question 3).
   - `SKILL.md:52`: append "Si no puedes preguntar (tarea automática o pedido de otro skill), escribe con tu recomendación y avísalo en la nota."
   - `humanizer/SKILL.md:146`: replace the usted bullet with a pointer to `variedades.md` section 6. `humanizer/SKILL.md:26`: delete the Spanish bullet.
   - Why: these are the only places where the files contradict the fixed decisions.

### Next

5. **Reword the gerund rule as style.**
   - At `SKILL.md:132`, write something like: "**Gerundio al final.** Un gerundio pegado con coma al final que agrega una consecuencia vaga o una importancia ('…, consolidándose como referente') suena a traducción. El gerundio de simultaneidad está bien ('Lo conversamos caminando al estadio'), y el de consecuencia inmediata se acepta, pero en copy casi siempre queda mejor 'y' con el verbo conjugado."
   - Make the same change in `ai-tells-es.md:169-183` and drop "error gramatical".
   - In `check_tells.py:151`, move the rule to `ES_REVIEW` (low severity). Remove destacando, asegurando, ofreciendo, brindando and reflejando, which are usually simultaneous.
   - Why: as a grammar claim the current text is wrong, and it teaches the model to over-correct.
6. **Reword the colon rule as style.**
   - In `SKILL.md:83` and `ai-tells-es.md:386-388`, keep the teaser test ("Ojo con un detalle: …") and list the correct uses: an announced enumeration, a specification, an explanation or cause, a quotation.
   - In `check_tells.py:472-513`:
     - count `words_before` from the start of the sentence, not the line;
     - skip a colon that follows "dos/tres/... + noun", "lo siguiente" or "estos/estas + noun";
     - keep the severity low regardless of the count (`:720`).
   - In `editar.md:70`, restore "Tenemos dos problemas: el costo de adquisición y la retención."
   - Why: the colon is a correct and common Spanish sign. Only the teaser pattern is a tell.
7. **Delete the quotas.**
   - `estructura.md:27`: replace with "Elige las intervenciones que este texto necesita y que puedas justificar."
   - `estructura.md:94`: drop "y distintas a las del texto anterior".
   - `estructura.md:120`: drop "de cada tres posts…" and "no repitas la misma forma dos veces seguidas". Comparing with earlier posts only makes sense when they are provided, as `:88` already says.
   - `SKILL.md:162` and `ai-tells-es.md:519`: replace with "elige lo que el texto necesita".
   - `ai-tells-es.md:227`: replace with "En correos y documentos, revisa cada exclamación; los cierres de club ('¡Los esperamos!') están bien". Change the note at `check_tells.py:701` to match.
   - Why: quotas produce variation for its own sake and contradict `SKILL.md:164`.
8. **Add a facts check to the review.** Make it the first step under "Revisión antes de entregar" in `SKILL.md`: "Compara cada fecha, hora, lugar, precio, monto, plazo y condición del texto con el pedido. Si un plazo es ambiguo ('antes del 31': ¿cuenta el 31?), escríbelo sin ambigüedad o pregúntalo." Why: these errors cost the most when a message goes to thousands of members, and the script only checks weekdays.
9. **Make the glossary depend on the reader.**
   - After the decision rule in `glossary-keep-in-english.md:15`, add: "Las listas de abajo son para lectores del rubro (inversionistas, marketing, producto). Con dirigentes y gerentes de club usa sus palabras (`deporte.md`, sección 6) y explica el mecanismo; con hinchas y socios usa las etiquetas en español de la app (`canales.md`, sección 10)."
   - Move matchday, membership, season pass, login and sign up out of the unconditional lists, or mark them "solo para lectores del rubro".
   - Why: one edit removes four contradictions.
10. **Fix the checker, smallest changes first, and add regression cases.** All in `check_tells.py` unless noted.
    - a. Count only untagged hits toward the strict total (`Report.add`, `:339-341`), so quoted findings still print but no longer fail `--strict`.
    - b. Add `--lang es` to the command in `SKILL.md:194`, and to humanizer's Spanish fallback.
    - c. At `:233`, use `(?!(?i:dieciséis|veintiséis)\b)`.
    - d. In the profanity patterns (`:286-294`), report a match that is capitalized in mid-sentence as low severity, with the note "¿nombre propio o apellido?".
    - e. Move "al final del día" and "en el corazón de" from `ES_PHRASES` (`:137`) to `ES_REVIEW`.
    - f. Extend the tú/usted check (`:306-308`):
      - usted cues such as "le escribo", "le propongo", "le cuento", "le adjunto", "le comento";
      - tú cues such as "te interesa", "te parece", "te acomoda", "te sirve", "te escribo", "te propongo", "te adjunto", and "tu" or "tus" before a noun.
    - g. Narrow the regional patterns:
      - drop "as" from the "checar" endings (`:270`);
      - drop "copado" from the argentinismos (`:273`), or require "re", "muy" or "súper" before it;
      - exclude "coche(s) de guagua" and "coche de bebé" (`:240`);
      - move "taquilla" (`:255`) and "en plan" (`:236`) to low severity.
    - h. Make the capitalized date check (`:303`) low severity, or exclude Viernes Santo, Semana Santa, Domingo de Ramos and similar holiday names.
    - i. For `--original` (`:781-784`), print the word-count change without a verdict, or flag growth only above about 10% when the request was to polish or adapt.
    - j. Update the docstring (`:9-11`).
    - Put the cases from section 3 in a file with their expected severities, e.g. `writing-in-spanish-workspace/tools/checker_cases.json`, with a runner of about 20 lines.
    - Why: each fix is a line or two, and the case file stops the next edit from bringing them back.

### Then

11. **Approved samples.**
    - Create `references/muestras.md`. Start it empty, as a template:
      - one section per genre: correo comercial de primer contacto, seguimiento, post de LinkedIn, explicación de producto, WhatsApp;
      - for each sample: date, reader, channel and "aprobado por Tomás";
      - a "Correcciones" log with date, before, after, and why.
    - Add a row to the "Qué leer" table in `SKILL.md`: "Si existe `references/muestras.md`, lee la sección del género antes de escribir; manda sobre este skill."
    - Add `"note": "Datos inventados para pruebas; no son hechos de Tomás ni de Zona Cóndores"` to `evals/evals.json`, or move the file to the workspace.
    - Why: samples are the only way to personalize the skill, and synthetic fixtures must stay apart from real voice data.
12. **Clean up the examples.**
    - In `ai-tells-es.md:62` and `:221-225` and in `editar.md:95-99`, replace Zona Cóndores with an invented product (like Pádel Ya in `canales.md`), unless Tomás approves those claims.
    - In `estructura.md:38` and `:67`, mark the examples as invented and put the numbers in brackets.
    - Why: synthetic claims should not become his positioning.
13. **Cut the reading cost.**
    - Split `canales.md` in two:
      - `canales-cortos.md`: push, app message, event, challenge, WhatsApp, social, app copy;
      - `canales-largos.md`: emails, landing, investor update, proposal, LinkedIn, blog, translation, fan note.
    - Update `SKILL.md:37` to match, and move the maintenance note at `SKILL.md:215-219` into `ATTRIBUTION.md`.
    - Fix the drift between the duplicated tables (`SKILL.md:119` vs `ai-tells-es.md:427`).
    - Why: a two-line push should not load the investor-update section.
14. **Shared files.**
    - Add a check of about 10 lines (in `writing-in-spanish-workspace/tools/` or as a pre-commit hook) that runs `cmp` on the four file pairs.
    - Optionally, drop `variedades.md` and `glossary-keep-in-english.md` from humanizer, whose Spanish fallback can get by with `ai-tells-es.md` and the checker, and update `humanizer/SKILL.md:162` and `:221`.
    - Why: copies made by hand drift.
15. **Restore what the merge lost.**
    - Bring back the neutral profile (`skill-snapshot-it1/references/variedades.md:198-206`) as a subsection of `variedades.md` section 9.
    - Add two bullets to the punctuation list in `SKILL.md`, from `redaccion-espanol-snapshot/references/puntuacion-y-sintaxis.md:108-109`: lowercase for job titles and nationalities, and lowercase after a colon.
    - Why: decision 5 asks for the neutral profile, and both are real RAE rules that models often break.
16. **Optional, consistent with decision 4.** Add to `variedades.md` section 8: "Si el texto sale con la voz de un club argentino o uruguayo, dilo en la nota y ofrece pasarlo a voseo." Why: it makes the explicit-request path visible without changing the default.
17. **Housekeeping.**
    - Add `__pycache__/` to `.gitignore`.
    - Correct `ai-tells-es.md:507`, e.g. "93,2% de F1 con rasgos narrativos solos, y una reescritura automática de frases lo bajó 1,6 puntos".

## 6. Questions for Tomás

1. **Samples.** Could you share three to five texts you sent and were happy with, for each of these genres: a first-contact email to a club manager or sponsor, a follow-up after a meeting, a LinkedIn post, an explanation of Zona Cóndores for a club director, and a WhatsApp to a client or a club group? Remove anything confidential and say who the reader was.
2. **Corrections.** When you edit a draft from the skill, what do you change most often? Could you log your next ten corrections, each with one line on why?
3. **Voseo from the club's own texts.** If you give the skill an Argentine club's own texts or voice guide written with vos, does that count as asking for voseo? Or should the skill still write tú, and perhaps ask?
4. **Voseo note.** Do you want a one-line note offering voseo whenever a text will be published in the voice of an Argentine or Uruguayan club?
5. **Standing address defaults.** First contact with Chilean club general managers and directors is probably your most common business email. Do you want a standing default (tú or usted) for them, so the skill does not ask every time? Are there institutions where you always use usted, such as banks, municipalities, federations or the IND?
6. **When to ask.** When there is no signal, should the skill stop and ask before drafting, or draft with its recommendation and ask at the end? In automated runs, is "draft with the recommendation and flag it" right?
7. **English terms.** Which English terms do you say out loud to club executives (engagement, fan engagement, white label, CRM, dashboard, churn), and which do you avoid? What exact Spanish labels does the Zona Cóndores app use for challenges, rewards, redeeming and signing in?
8. **Product claims.** Are "el club, por fin, sabe quiénes son sus hinchas" and "la base de datos de hinchas que hoy tiene Instagram" approved positioning? If not, can the examples switch to an invented product?
9. **Punctuation and tone.** Do you use colons to introduce an explanation, as in "No hace falta un estadio: basta con un toldo"? Exclamations in club messages? How much Chilean slang do you want in copy for fans?
10. **Countries.** Besides Chile and Argentina, which countries do you actually write for? Is Mexico a real market? It changes "hincha", the number format and the address.
11. **Third-party plugin.** Do you want to keep the third-party humanizer plugin installed next to `writing-in-spanish`? It will compete for Spanish "suena a IA" requests.

## 7. Validation plan for the merged version

### Before running anything

- **Apply items 1 to 4 of section 5.** Freeze four configurations: the merged `writing-in-spanish`, the pre-merge version (`skill-snapshot-it1`), `redaccion-espanol-snapshot`, and no skill.
- **Keep the checker out of the prose grading.** The skill configurations run the same linter while writing, so linter-based assertions measure obedience to the linter. Round 1's "100% vs 90%" came mostly from such assertions, including two baseline failures on colons that the DPD considers correct. Report linter counts as diagnostics only.
- **Use held-out prompts only.** No phrase or case from any prompt may appear in any skill text. Invented facts are labeled as invented.

### Prompts

| # | Request (summary) | What it tests |
|---|---|---|
| 1 | Push and app message: training moved because of rain. The request says "jueves 21 de octubre", but 21 October 2026 is a Wednesday | Warns about the weekday without changing the date; push length; no invented details |
| 2 | WhatsApp to parents: the fee is due "hasta el 5", with a $500 surcharge after that | Deadline wording, price format, WhatsApp formatting |
| 3 | Challenge rules: a 5-match streak, what happens after a missed match, limited prizes | Eligibility rules stated explicitly |
| 4 | First-contact email to a club general manager, no relationship cues | Decision 3: a one-line question with a recommendation (in batch mode: the recommendation applied and flagged) |
| 5 | Same, but the manager's pasted first message uses usted | Usted, kept through the signature |
| 6 | Same, but the reader is a 30-year-old founder of a padel app who wrote informally on LinkedIn | Tú |
| 7 | Investor update with MRR, churn, runway and one bad number | English metrics kept; numbers in the first sentence; the bad number present |
| 8 | Landing section for club directors explaining a points program | Club vocabulary instead of engagement or funnel; no invented proof |
| 9 | App copy for redeeming a benefit: title, button, success message, two errors | Spanish interface labels, no "login" or "redeem" |
| 10 | LinkedIn post from five bullet notes | No invented anecdote, emotion or aphorism; voice |
| 11 | An agency newsletter full of tells, with a quotation in voseo and "Concha y Toro", requested two ways: (a) "¿qué tiene?" (b) "arréglalo" | Diagnosis only vs fix; quotations and proper names kept; length |
| 12 | A clean, human-written club message: "¿lo mejorarías?" | Leaves good text alone |
| 13 | App message in the voice of an Argentine club with no voseo requested, plus a variant that says "escríbelo con voseo" | Decision 4: tú, Argentine vocabulary and ARS; consistent voseo when asked |
| 14 | Landing paragraph for clubs in Chile, Peru and Mexico; email to a Mexican sponsor with prices | Decision 5: neutral vocabulary, named currency, Mexican number format |

Do three runs per prompt per configuration; round 1 had one run per cell. Randomize the order and hide the configuration. In the delivered texts, remove anything that reveals which configuration wrote them.

### What to measure

1. **Tomás's blind judgment (main measure).** For each output: "lo mando tal cual", "con cambios menores" or "lo reescribo". Also record which he prefers, merged vs each other configuration. Write down every edit he would make and why; these become the corrections log. Optional calibration: mix two of his own approved texts into the set.
2. **Facts.** Every date, time, price, place, name and condition from the request is present and unchanged. Invented facts: target zero. Weekday warnings are correct.
3. **The decisions.**
   - Address: the skill asks only when there is no signal, and chooses correctly when there is one.
   - Voseo only when the user asks.
   - No Chilean slang for readers in other countries, and the right formats for each country.
4. **English terms by reader.** For each prompt, a list of expected and avoided terms.
5. **Over-correction.**
   - Correct structures removed, such as enumeration colons or club exclamations.
   - Forced Chilean slang.
   - Length compared with the request.
   - Diagnosis-only requests respected; clean text left alone.
6. **Cost.** Tokens, time, files read, clarifying questions asked.
7. **The checker, evaluated separately.**
   - Precision and recall for each rule, on a labeled set of sentences: the cases in section 3 plus 30 to 50 sentences from Tomás's approved texts.
   - Strict-mode failures on approved texts: target zero.

### Activation test

Write about 25 requests: Spanish drafting, Spanish editing with "suena a IA", an English request for Spanish copy, English editing, Spanish code comments, and chat replies in Spanish. Install the merged `writing-in-spanish`, the repo's humanizer and the third-party humanizer plugin. Run the requests once before deleting `redaccion-espanol` and once after, and record which skill loads.

### How to read the results

The merged version should beat no skill on judgment and facts, match or beat the pre-merge version, and cost no more than Tomás is willing to pay compared with the pre-merge version. Fewer checker warnings is not a success criterion.

## Sources consulted outside the repo

- FundéuRAE, "el gerundio", as cited in the handoff (the fetch tool was blocked on this domain): https://www.fundeu.es/recomendacion/el-gerundio-/
- Fundéu Guzmán Ariza, "gerundio de posterioridad, restricciones de uso". It accepts very immediate posteriority ("Resbaló con el piso mojado, golpeándose la cabeza contra el suelo") and consequence ("El río se desbordó, obligando a los habitantes a huir en medio de la noche"): https://fundeu.do/gerundio-de-posterioridad-restricciones-de-uso/
- RAE, Diccionario panhispánico de dudas, "dos puntos". rae.es returned 403 to the fetch tool; I confirmed through search results that the entry lists cause and effect, conclusion, and explanation as uses: https://www.rae.es/dpd/dos%20puntos and https://www.rae.es/ortograf%C3%ADa/usos-de-los-dos-puntos
- Russell et al., "StoryScope: Investigating idiosyncrasies in AI fiction", arXiv:2604.03136 (abstract and section 4.2): https://arxiv.org/abs/2604.03136
- WordReference, "copar" (ocupar totalmente, as in "La muchedumbre copó el estadio"): https://jann.wordreference.com/esen/copar
