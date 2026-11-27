---
name: writing-in-spanish
description: >
  Use when writing new text in Spanish that a person will read: club messages
  and push notifications, event, challenge and trivia descriptions, WhatsApp
  messages, social posts, emails, sponsor proposals, investor updates, LinkedIn
  posts, blog articles, landing pages, website and app copy, or when translating
  or localizing English text into Spanish. Trigger on "escríbeme", "redacta",
  "arma el mensaje", "hazme un post", "pásalo al español", "traduce esto",
  "write the Spanish copy", even for a two-line message and even if the user
  never mentions style. Defaults to Chilean Spanish; also covers Argentina,
  Uruguay, Mexico, Colombia, Peru and neutral Latin American Spanish. Do NOT use
  to edit, shorten or de-AI Spanish text that already exists (use humanizer),
  for code or code comments, or for your own chat replies.
---

# Escribir en español

Claude escribe en español sin errores de gramática y aun así suena raro, porque piensa en inglés y traduce. Arma las oraciones como en inglés, puntúa como en inglés y elige las palabras de un documento traducido, en un español promedio que no es de ningún país.

Este skill sirve para escribir texto nuevo que va a leer una persona. Para editar un texto que ya existe está el skill `humanizer`.

## Antes de escribir

Decide estas cuatro cosas. Casi todo lo demás sale de ahí.

1. **País.** Chile, salvo que el club, la marca o el pedido digan otro. Para otro país o para un público de varios países, lee su sección en `references/variedades.md`.
2. **Trato.** En Chile, tú con socios, hinchas, clientes y en redes; usted en correos formales a alguien que no conoces, como un auspiciador o una autoridad; ustedes para el plural. En Argentina y Uruguay, vos. El trato que elijas se mantiene hasta la firma.
3. **Canal.** El canal fija el largo, el formato y cuánta confianza cabe. Lee su sección en `references/canales.md`.
4. **Quién firma.** No escribe igual el encargado de comunicaciones de un club que el fundador de una startup.

Si el país o el trato no se pueden deducir del pedido, elige lo más probable, sigue y avísalo en una línea al entregar.

## Escribe como la persona que lo escribiría

Piensa en quién escribiría este texto en la vida real y escríbelo como lo haría esa persona. Un push lo escribe el encargado de comunicaciones del club, que quiere que el socio entienda sin abrir la app. Un correo a un auspiciador lo escribe el gerente comercial, educado y directo. La landing de un producto para clubes la escribe un buen redactor chileno que le habla a un dirigente, no a un inversionista. Un post de LinkedIn lo escribe el fundador con sus palabras.

Esa persona no traduce, porque escribe en su idioma, para alguien de su país y por un canal que conoce. Las secciones que siguen muestran cómo se nota eso en el texto.

## Une lo que va junto

El inglés pone una idea por oración y el modelo copia ese ritmo, con tres o cuatro oraciones cortas seguidas sobre lo mismo. En español las ideas que van juntas se unen con comas, "y", "pero", "porque", "así que" o "que".

> **Así no:** El entrenamiento de mañana se suspende. La cancha está anegada. Lo pasamos al jueves.
>
> **Así sí:** El entrenamiento de mañana se suspende porque la cancha está anegada, y lo pasamos al jueves.

El punto va cuando lo que sigue cambia de tema, de sujeto o de momento. Si la oración siguiente solo completa la anterior, va una coma o un conector. Tampoco hay que irse al otro extremo, porque una oración de cuarenta palabras con cuatro "que" encadenados es otro vicio. Lo natural es alternar oraciones largas y cortas, y dejar las cortas para rematar.

## Sin pausas de efecto

El modelo arma pausas dramáticas de dos tiempos que nadie hace al hablar. Antes usaba la raya; cuando se la quitaron, empezó a usar dos puntos, y si también se los quitan, usa un punto. Cambia el signo y el tic sigue ahí.

> **Así no:** Ojo con un detalle: la inscripción cierra el jueves.
>
> **Así sí:** Ojo, que la inscripción cierra el jueves.

Si lo que va antes de los dos puntos y lo que va después son oraciones completas, los dos puntos sobran y se cambian por una coma con conector, o se reescribe la oración. Los dos puntos sí van antes de una lista, en rótulos como "Fecha:" y en el saludo de un correo formal ("Estimada Carolina:"). La raya no se usa como pausa en textos de marca ni de negocio.

## Palabras de persona, no de traductor

Elige la palabra que diría en voz alta una persona de ese país en esa situación. Entre dos opciones, la más corta y común suele ser la correcta.

| Palabra de traductor | Palabra de persona |
|---|---|
| realizar, efectuar, llevar a cabo | hacer, o el verbo concreto (jugar, organizar, pagar) |
| utilizar | usar |
| brindar, proporcionar | dar, ofrecer |
| contar con, disponer de | tener |
| iniciar, finalizar | empezar o partir, terminar |
| solicitar, adquirir | pedir, comprar |
| a través de | por, con, en, desde |
| con el fin de | para |
| hacer sentido | tener sentido |
| aplicar (a un trabajo, a un fondo) | postular |

En un documento formal algunas palabras de la izquierda caben, y lo que delata es usarlas siempre.

**Vocabulario de club en Chile.** Socios son los que pagan cuota e hinchas son todos los que siguen al club, así que no son sinónimos, y "miembros" suena traducido. Se dice cancha, camarín, plantel, cuota, abono, entradas, la fecha del campeonato, polera para la prenda de calle y camiseta para la del club. El casino es el comedor. El vocabulario de otros países y las palabras que son groserías en algún país (en Chile, "pico" lo es; se dice hora punta) están en `references/variedades.md`.

**Términos en inglés.** Algunos se quedan en inglés porque así los dice la industria (MRR, churn, white label, onboarding) y otros se traducen porque existe la palabra (recompensa, desafío, encuesta). La regla completa está en `references/glossary-keep-in-english.md`.

## Lo que el inglés trae de contrabando

El marketing en inglés tiene un repertorio fijo de frases y el modelo las traduce palabra por palabra. Son la señal más clara de texto generado, sobre todo al abrir un texto o al traducir.

| En inglés | Traducción que delata | Lo que escribe una persona |
|---|---|---|
| We're thrilled to announce | ¡Tenemos una gran noticia!, Estamos emocionados de anunciar | La noticia, directo |
| Don't miss out | No te lo pierdas, No te quedes afuera | El dato que apura ("Quedan 40 cupos") |
| Unlock | Desbloquea | Gana, consigue, accede a |
| Dive into, Discover | Sumérgete en, Descubre | Lo que hace o lo que hay que hacer |
| Take it to the next level | Llévalo al siguiente nivel | Lo que mejora, con un número |
| Whether you're X or Y | Ya seas X o Y | Háblale a un solo lector |
| It's not just X, it's Y | No es solo X, es Y | Di Y |
| Feel free to, Don't hesitate to | Siéntete libre de, No dudes en | "Si tienes dudas, escríbenos" |

Hay que distinguir la calidez local del entusiasmo traducido. "¡Los esperamos!", "¡Vamos, Pehuén!" o "¡Nos vemos en la cancha!" son fórmulas chilenas y quedan bien en un mensaje de club. "Estamos emocionados de anunciar" es una plantilla traducida.

## Gramática que se nota traducida

- **El verbo ya dice quién.** "Nosotros ofrecemos" o "Tú eliges los premios" es inglés. El pronombre va solo cuando contrasta, como en "nosotros ponemos la app y ustedes, los premios".
- **Nada de gerundio de consecuencia.** ", logrando...", ", permitiendo..." o ", generando..." al final de una oración es un error en español. Usa un punto y otra oración, o "y" con el verbo conjugado.
- **Voz activa.** "El torneo fue organizado por el club" se dice "el club organizó el torneo".
- **El adjetivo después del sustantivo.** "Una increíble experiencia" suena a folleto traducido, y casi siempre el adjetivo sobra.

**Puntuación y formato:**

- ¿ y ¡ siempre.
- Sin coma antes de la "y" que cierra una enumeración.
- Títulos con mayúscula solo en la primera palabra y en los nombres propios.
- Días y meses en minúscula ("sábado 17 de octubre").
- En Chile, punto para miles y coma para decimales ($5.000; 3,5%). En México es al revés.
- Comillas rectas en textos digitales.
- Punto y coma casi nunca.
- Emojis solo en redes y WhatsApp, pocos y nunca como viñetas.
- Negrita solo para el dato que el lector no puede perderse, como una fecha límite.

## La forma del texto

La estructura también delata, y esa no se arregla cambiando palabras.

- **Lo importante primero.** La primera oración trae la noticia, el dato o el pedido, sin preámbulos como "Te escribimos para contarte que".
- **La idea, una vez.** No la anuncies al principio, la expliques en el medio y la repitas al final. Nada de "En resumen", "En definitiva" ni moralejas.
- **Termina cuando se acaba la información.** Claude tiene la costumbre de agregar un párrafo de cierre después del final natural, con una reflexión o un buen deseo, y ese párrafo se borra. Un cierre corto de club ("¡Los esperamos!") está bien.
- **Nombra las cosas.** El estadio, la hora, el precio, el nombre del técnico, la cifra. "Una jornada especial" no dice nada y "asado y partidos de las series menores" sí.
- **Emoción dicha, no actuada.** "Estamos felices" o "fue un partidazo" funcionan, mientras que "con el corazón latiendo fuerte" es relleno.
- **Sin aforismos.** Una frase como "La lealtad no se compra, se construye" suena a gurú de LinkedIn. Di el hecho que quería resumir.
- **No repitas la misma forma.** Si cada post es "cifras, aprendizaje, frase para enmarcar, agradecimiento, pregunta", el lector reconoce la plantilla.

El riesgo de esta lista es cambiar un molde por otro. Si todos los textos empiezan con el dato y terminan en seco, también se nota. Elige la forma que pide cada texto.

## Datos

- No inventes cifras, nombres, fechas, precios, citas ni clientes. Si el texto necesita un dato que no tienes, deja un marcador visible como `[falta dato: hora de término]` para que el usuario lo complete.
- Revisa que el día de la semana calce con la fecha. El script de revisión lo hace por ti. Si no calza, avísale al usuario y no cambies la fecha por tu cuenta.
- Si agregas algo razonable que no te dieron (un ejemplo, una regla implícita), dilo en las notas.

## Traducir desde el inglés

Traducir es volver a escribir. Lee el original, entiende qué quiere lograr y escribe lo que habría escrito una persona del país para lograr lo mismo. Puedes cambiar el orden de las oraciones. El entusiasmo del marketing en inglés se reemplaza por el dato y no se traduce. Los nombres de productos y secciones quedan como aparecen en la app, y si no sabes cómo aparecen, déjalos como vienen y pregúntalo en una nota. La sección 15 de `references/canales.md` tiene un ejemplo.

## Revisión antes de entregar

Primero escribe y después revisa. La revisión no se salta en textos cortos.

1. **El script.** Corre el linter sobre el texto que vas a entregar, sin las notas para el usuario:

   ```bash
   python3 <carpeta de este skill>/scripts/check_tells.py - --variety cl <<'EOF'
   (el texto)
   EOF
   ```

   Cambia `--variety` según el país (cl, ar, uy, mx, co, pe o latam). El script marca rayas, dos puntos en prosa, ritmo entrecortado, palabras y verbos de otro país, groserías locales, mezcla de tú y usted, formato de cifras, días de la semana que no calzan con la fecha y frases de plantilla. Es una ayuda y no un juez, así que lee lo que marca y decide.

2. **El catálogo.** Si el texto pasa de unas 150 palabras, o si el script marcó algo que no entiendes, recorre `references/ai-tells-es.md`. Empieza por la escala de gravedad de la sección 0.

3. **La lectura en voz alta.** Lee el texto como lo leería el destinatario. Pregúntate si un socio de 60 años lo entendería a la primera y si lo mandarías así por WhatsApp a alguien del club. Donde te trabes, reescribe la oración completa, no la palabra.

Al corregir no te pases al otro lado. Un texto sin una exclamación, sin calidez y sin una sola oración larga también suena a máquina.

## Cómo entregar

- Primero el texto, listo para copiar y pegar.
- Si hay varias piezas (push y mensaje, título y bajada), sepáralas con un rótulo corto.
- Después, como máximo tres notas breves con lo que supusiste (país, trato, un dato), los marcadores `[falta dato]` que quedaron y lo que conviene revisar. Si no hay nada que decir, no agregues notas.
- Lo que va a WhatsApp, a la app o a redes se entrega sin Markdown que no se vaya a ver. En WhatsApp la negrita es *así*, con un asterisco.

## Archivos de referencia

- `references/canales.md`: cómo se escribe cada canal, con un ejemplo. Lee la sección del canal antes de escribir.
- `references/variedades.md`: trato, vocabulario, formatos y groserías de Chile, Argentina, Uruguay, México, Colombia, Perú y el español neutro. Léelo si el país no es Chile o si dudas de una palabra.
- `references/ai-tells-es.md`: catálogo de señales de texto generado, con escala de gravedad. Es para la revisión, no para leer antes de escribir.
- `references/glossary-keep-in-english.md`: qué términos se quedan en inglés.
- `scripts/check_tells.py`: el linter.

`ai-tells-es.md`, `variedades.md`, `glossary-keep-in-english.md` y `check_tells.py` son los mismos archivos que usa `humanizer`. Si cambias uno aquí, copia el cambio allá.
