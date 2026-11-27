# Attribution

This skill was written for this repository. It draws on ideas from the projects below. Neither this skill nor the `redaccion-espanol` material merged into it copies text from the GPL-licensed source; both rewrote its ideas. If the skill is ever published outside this repository, review that source's license first, as `redaccion-espanol`'s own attribution advised.

| Source | License | What it contributed |
|---|---|---|
| [humanizer-stack](https://github.com/NulightJens/humanizer-stack) by Jens Heitmann | MIT | The two layers (words first, then structure), the structural tells (stated lessons, the epilogue habit, performed emotion, vague allusion, shape convergence) and the warning against swapping one default shape for another |
| [humanizer-multilingual](https://github.com/finestructure-ai/humanizer-multilingual) by Fine Structure | MIT | The framing "English wearing Spanish", choosing the variety before writing, the stock marketing units, and the severity scale with its clustering rule |
| [humanizar-texto-es](https://github.com/fernandotellado/ai-skills) by Fernando Tellado | GPL-3.0 | Ideas only: the rebound between dash, colon and full stop, the full-stop test, the test for a colon between two complete sentences, the optional comma after a short opening phrase, hooks and performed empathy |
| `redaccion-espanol`, a skill written for this repository in Claude Cowork | Same owner as this repository | Merged into this skill: the four sources of the problem, the Chilean grammar and vocabulary tables, business and interface terms, chilenismos by register level, email conventions, the reader's words, the sports glossary (`references/deporte.md`), the structural pass (`references/estructura.md`), false friends, email and LinkedIn calques, its review mode and several rules of its `revisar_es.py` checker, including the perfect tense and Spanish sports terms |
| [humanizer](https://github.com/blader/humanizer) by Siqi Chen, built on [Wikipedia: Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing) by WikiProject AI Cleanup | MIT, CC BY-SA 4.0 | The original catalog of tells the projects above build on |
| Russell et al. (2026), *StoryScope: Investigating idiosyncrasies in AI fiction*, arXiv:2604.03136 | Academic citation | The finding that structure alone identifies AI text and survives surface rewriting |

`references/ai-tells-es.md` extends the Spanish catalog of this repository's `humanizer` skill. The editing method in `references/editar.md` is the humanizer's, translated. The two skills share the catalog, `variedades.md`, the English glossary and the checker.

## Maintenance

`references/ai-tells-es.md`, `references/variedades.md`, `references/glossary-keep-in-english.md` and `scripts/check_tells.py` are also in the `humanizer` skill, which handles English text and keeps Spanish only as a fallback. Change one, copy it to the other, and run `writing-in-spanish-workspace/tools/check_shared.sh` to confirm the copies match. The checker's regression cases are in `writing-in-spanish-workspace/tools/checker_cases.json`.
