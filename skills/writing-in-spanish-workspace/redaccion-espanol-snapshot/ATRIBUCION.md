# Atribución y licencias

Este skill adapta ideas y material de tres proyectos públicos. El texto se reescribió para el español de Chile y las listas se rehicieron, pero la deuda intelectual es de ellos.

| Fuente | Licencia | Qué se tomó |
|---|---|---|
| [NulightJens/humanizer-stack](https://github.com/NulightJens/humanizer-stack) | MIT (con material de terceros, ver abajo) | La idea de dos pasadas (superficie y estructura), las seis preguntas de la pasada estructural, el menú de intervenciones, la calibración por género, los hábitos de Claude y la idea de un revisor automático. |
| [fernandotellado/ai-skills](https://github.com/fernandotellado/ai-skills), skill `humanizar-texto-es` | GPL-2.0-or-later según el skill (el repositorio publica GPL-3.0) | Las categorías del léxico, la prueba del punto, la cadena del rebote entre raya, dos puntos y punto y seguido, la explicación del *comma splice*, los casos de dos puntos en prosa y la regla de mayúsculas en títulos. |
| [finestructure-ai/humanizer-multilingual](https://github.com/finestructure-ai/humanizer-multilingual) | MIT | El diagnóstico de fondo (sintaxis del inglés con palabras en español), las familias de señales, decidir la variedad antes de escribir, los niveles de severidad y la lista de falsos positivos. La línea promocional que ese skill agrega a sus resultados no se incluyó. |

Fuentes de esas fuentes:

- [blader/humanizer](https://github.com/blader/humanizer) (MIT), base de la pasada de superficie de `humanizer-stack`.
- [Wikipedia: Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing), de WikiProject AI Cleanup (CC BY-SA 4.0).
- Russell, Rajendhran, Pham, Iyyer y Wieting (2026), "StoryScope: Investigating idiosyncrasies in AI fiction", arXiv:2604.03136. La pasada estructural se apoya en ese estudio según lo resume `humanizer-stack`. El estudio trata de ficción, y su aplicación a textos de trabajo es una inferencia.

Material propio de este skill: todo lo relativo al español de Chile y de Latinoamérica (`references/variedades.md`), el glosario de deporte (`references/deporte.md`) y el revisor `scripts/revisar_es.py`.

## Si este skill se publica

Para uso privado no hay nada que hacer. Si algún día se comparte fuera de la empresa, hay dos cosas que revisar antes: la GPL del skill de Fernando Tellado, que pide publicar las obras derivadas bajo la misma licencia, y la CC BY-SA del catálogo de Wikipedia, que pide atribución y compartir igual. Esto no es asesoría legal.
