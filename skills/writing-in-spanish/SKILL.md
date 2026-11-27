---
name: writing-in-spanish
description: >
  Use when writing, translating, editing or reviewing Spanish text that someone
  else will read: club messages and push notifications, event, challenge and
  trivia descriptions, WhatsApp, social posts, notes for fans, emails, sponsor
  proposals, investor updates, LinkedIn posts, articles, landing pages, website
  and app copy. Also use when a Spanish text "suena a IA", "suena traducido",
  "suena a España" or "suena gringo", or the user asks to humanize, polish,
  shorten or review it. Trigger on "escríbeme", "redacta", "arma el mensaje",
  "pásalo al español", "traduce esto", "revísame esto" and on English requests
  like "write the Spanish copy", even for a two-line message. Defaults to
  Chilean Spanish with tú, never voseo unless asked, and adapts the words for
  readers in other Latin American countries. Do NOT use for English prose (use
  humanizer), for code or code comments, or for your own chat replies.
---

# Escribir en español

Claude escribe en español sin errores de gramática y aun así suena raro, porque piensa en inglés y traduce. Eso tiene cuatro fuentes, y conviene tenerlas separadas porque cada una se arregla distinto:

1. **Calcos.** Frases hechas del inglés traducidas palabra por palabra, como "al final del día" o "llevar al siguiente nivel".
2. **Español de otra parte, o de ninguna.** Palabras de España, de México o del Río de la Plata, o un neutro de doblaje que nadie habla.
3. **Vocabulario inflado.** "Potenciar", "brindar", "solución integral", palabras de folleto en vez de la que diría cualquier persona.
4. **Puntuación y ritmo importados.** Rayas, dos puntos de remate, frases cortas a martillazos, títulos con mayúscula en cada palabra.

A eso se suma la forma del texto, que delata aunque las palabras estén limpias.

Este skill sirve para escribir, traducir, editar y revisar textos en español que va a leer otra persona. Se usa desde la primera versión, porque limpiar al final cambia palabras sueltas y deja intacta la frase pensada en inglés.

## Qué leer

Lee solo lo que el caso pide, porque cada archivo de más alarga la respuesta sin mejorar el texto.

| Archivo | Cuándo |
|---|---|
| La sección del canal en `references/canales-cortos.md` (mensajes para socios e hinchas) o en `references/canales-largos.md` (correos, web, negocio y contenido) | Siempre que escribes un texto nuevo |
| `references/editar.md` | Si el texto ya existe y te piden revisarlo, arreglarlo, acortarlo o adaptarlo |
| La sección que corresponda de `references/variedades.md` | Si el lector no es chileno, si el texto va a varios países, o si dudas de una palabra o del trato |
| `references/deporte.md` | Si el texto usa vocabulario de deporte más allá de partido, cancha e hincha (jugadas, posiciones, rugby, el negocio del deporte) |
| `references/estructura.md` | En posts, artículos, columnas, newsletters y notas de más de unas 300 palabras |
| `references/ai-tells-es.md` | En la revisión, si el texto pasa de unas 150 palabras, si revisas un texto ajeno o si el script marcó algo que no entiendes |
| `references/glossary-keep-in-english.md` | Si dudas si un término va en inglés o en español |

Para un mensaje corto a lectores chilenos basta con este archivo, la sección del canal y el script.

## Antes de escribir

Decide estas cinco cosas antes de la primera frase y no las cambies a mitad de texto.

1. **Quién lee y dónde.** Por defecto, español de Chile en registro profesional, el de una persona chilena que escribe bien y sin adornos. Si el lector está en otro país, quien escribe sigue siendo chileno, así que el texto mantiene el tú, el ustedes y el pretérito simple, y cambian las palabras que no viajan (sección 8 de `references/variedades.md`).
2. **El trato.** Tú con hinchas, socios y clientes, en redes y en la app, y ustedes para el grupo. Usted en contratos, en cartas a autoridades y con quien le escribe de usted al usuario. Con gerentes, dirigentes o auspiciadores que el usuario no conoce, decide por el contexto (cómo le escribieron, qué tipo de institución es, cómo describe el usuario la relación) y, si no hay ninguna pista, escribe con la opción más probable y avísalo en la nota ("Lo dejé de usted por ser primer contacto; si se tutean, lo cambio"). Vosotros nunca, y vos solo si el usuario lo pide de forma explícita, aunque el club escriba con vos en sus propios textos. Un solo trato por texto.
3. **El canal.** Fija el largo, el formato y cuánta confianza cabe. Lee su sección en `references/canales-cortos.md` o en `references/canales-largos.md`.
4. **Quién firma.** No escribe igual el encargado de comunicaciones de un club que el fundador de una startup.
5. **Las palabras del lector.** Usa los términos que el lector usa en su trabajo, que no siempre son los del usuario ni los del producto. Un gerente de club habla de socios, abonos, hinchas, auspiciadores, día de partido y directorio, y un texto que le habla de "stakeholders", "funnel" o "engagement" le está hablando en otro idioma. Si el usuario tiene un glosario, una guía de voz o textos ya aprobados, eso manda sobre este skill.

**Chilenismos con medida.** El sabor chileno viene de elegir la palabra que se usa acá (hincha, cancha, computador, arriendo, cotización), del tuteo y de los tiempos verbales, más que de la jerga. Lo coloquial ("al tiro", "harto", "bacán") va solo en contenido informal para hinchas, redes o WhatsApp, uno o dos por texto. Un texto que actúa de chileno suena tan falso como uno que suena a España.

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

El modelo arma pausas dramáticas de dos tiempos que nadie hace al hablar. Antes usaba la raya; cuando se la quitaron, empezó a usar dos puntos, y si también se los quitan, usa un punto. Cambia el signo y el tic sigue ahí, así que hay que revisar los tres juntos.

> **Así no:** Ojo con un detalle: la inscripción cierra el jueves.
>
> **Así sí:** Ojo, que la inscripción cierra el jueves.

Los dos puntos son un signo correcto y común, que anuncia una enumeración, una explicación o una causa, una especificación o una cita, y que va en rótulos como "Fecha:" y en el saludo de un correo formal ("Estimado señor Pérez:"). El vicio es solo la pausa de intriga, la frase que anuncia algo para rematarlo después de los dos puntos, y esa se cambia por una coma con conector o se reescribe. La raya no se usa como pausa.

## Palabras de persona, no de traductor

Elige la palabra que diría en voz alta una persona de acá en esa situación. Entre dos opciones, la más corta y común suele ser la correcta.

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

En Chile se trabaja con muchos términos en inglés, y traducirlos a la fuerza suena peor que dejarlos. "Sponsor", "marketing", "CRM", "pricing" o "feedback" se quedan cuando el lector los usa. Otra cosa es el calco, que es una frase del inglés disfrazada con palabras en español. La prueba es preguntarse si una persona chilena de ese rubro lo diría así en una reunión. "Tenemos que revisar el pricing" pasa la prueba y "Vamos a desbloquear el potencial de tu marca" no. La regla completa está en `references/glossary-keep-in-english.md`.

## Lo que el inglés trae de contrabando

El marketing y los correos en inglés tienen un repertorio fijo de frases, y el modelo las traduce palabra por palabra. Son la señal más clara de texto generado, sobre todo al abrir y al cerrar un texto, y al traducir.

| En inglés | Traducción que delata | Lo que escribe una persona |
|---|---|---|
| We're thrilled to announce | ¡Tenemos una gran noticia!, Estamos emocionados de anunciar | La noticia directo, o "Les cuento que…" |
| Don't miss out | No te lo pierdas, No te quedes afuera | El dato que apura ("Quedan 40 cupos") |
| Unlock | Desbloquea | Gana, consigue, accede a |
| Dive into, Discover | Sumérgete en, Descubre | Lo que hace o lo que hay que hacer |
| Take it to the next level | Llévalo al siguiente nivel | Lo que mejora, con un número |
| Whether you're X or Y | Ya seas X o Y | Háblale a un solo lector |
| It's not just X, it's Y | No es solo X, es Y | Di Y |
| I hope this email finds you well | Espero que este correo te encuentre bien | "Espero que estés bien", o directo al tema |
| Feel free to, Don't hesitate to | Siéntete libre de, No dudes en | "Cualquier duda, me avisas" |
| Let me know, Please find attached | Déjame saber, Por favor encuentra adjunto | "Avísame", "Te adjunto…" |

Hay que distinguir la calidez local del entusiasmo traducido. "¡Los esperamos!", "¡Vamos, Pehuén!" o "¡Nos vemos en la cancha!" son fórmulas chilenas y quedan bien en un mensaje de club. "Estamos emocionados de anunciar" es una plantilla traducida.

## Gramática que se nota traducida

- **El verbo ya dice quién.** "Nosotros ofrecemos" o "Tú eliges los premios" suena a traducción. El pronombre va solo cuando contrasta, como en "nosotros ponemos la app y ustedes, los premios".
- **Arma la frase desde el verbo.** Di quién hace qué, con un sujeto concreto. "Nuestra plataforma permite a los clubes desbloquear el potencial de sus datos" se dice "con la plataforma, el club sabe quién es cada hincha y qué compra".
- **Pretérito simple para lo terminado.** "Hoy lanzamos la campaña", no "hoy hemos lanzado". El compuesto queda para lo que sigue abierto ("este año hemos sumado 2.000 socios"). Lo mismo con "en la mañana" en vez de "por la mañana".
- **Artículo en vez de posesivo** cuando el dueño es obvio. "El capitán levantó la mano", no "levantó su mano".
- **Menos "puedes".** "Te adjunto el informe", no "Puedes encontrar el informe adjunto".
- **Gerundio al final.** Un gerundio pegado con coma al final que agrega una consecuencia vaga o una importancia ("…, consolidándose como referente") suena a traducción. El de simultaneidad está bien ("Lo conversamos caminando al estadio") y el de consecuencia inmediata se acepta, pero en copy casi siempre queda mejor "y" con el verbo conjugado.
- **Voz activa.** "El torneo fue organizado por el club" se dice "el club organizó el torneo".
- **El adjetivo después del sustantivo.** "Una increíble experiencia" suena a folleto traducido, y casi siempre el adjetivo sobra.

**Puntuación y formato:**

- ¿ y ¡ siempre.
- Sin coma antes de la "y" que cierra una enumeración.
- Sin coma automática después de un complemento corto al inicio ("Hoy lanzamos", "En Chile se dice"). Después de una subordinada sí va ("Si no alcanzas a verlo, me avisas").
- Títulos y asuntos con mayúscula solo en la primera palabra y en los nombres propios.
- Días y meses en minúscula ("sábado 17 de octubre"), y también los cargos y las nacionalidades ("el gerente general", "los socios chilenos").
- Después de dos puntos sigue minúscula, salvo en el saludo de una carta o al empezar una cita.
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
- **Nombra las cosas que sabes.** El estadio, la hora, el precio y la cifra que vienen en el pedido van tal cual, sin cambiarlos por categorías. "Una jornada especial" no dice nada y "asado y partidos de las series menores" sí.
- **Di la cosa y no su importancia.** "Es un hito clave para el club" no informa nada, y "es la primera vez que el club vende más de 5.000 abonos" sí.
- **Emoción dicha, no actuada.** "Estamos felices" o "fue un partidazo" funcionan, mientras que "con el corazón latiendo fuerte" es relleno. Y solo emociones que el usuario contó.
- **Sin aforismos.** Una frase como "La lealtad no se compra, se construye" suena a gurú de LinkedIn. Di el hecho que quería resumir.
- **No repitas la misma forma.** Si cada post es "cifras, aprendizaje, frase para enmarcar, agradecimiento, pregunta", el lector reconoce la plantilla.

En posts, artículos y columnas, lee `references/estructura.md` y elige las intervenciones que ese texto necesite y que puedas justificar. En correos, cotizaciones y textos de interfaz basta con revisar la moraleja y lo nombrado.

El riesgo de esta lista es cambiar un molde por otro. Si todos los textos empiezan con el dato y terminan en seco, también se nota. Elige la forma que pide cada texto.

## Datos

- No inventes cifras, nombres, fechas, precios, citas, clientes, anécdotas ni sentimientos.
- Deja un marcador como `[falta dato: hora de término]` solo cuando el texto no funciona sin ese dato. Lo que el pedido dice en general ("un auspiciador", "varios colegios") se escribe así, sin pedir el nombre en un corchete, y si nombrarlo mejoraría el texto, lo dices en la nota. En plantillas que se llenan en cada envío, como una citación a asamblea, usa campos simples como `[nombre]`.
- Revisa que el día de la semana calce con la fecha. El script lo hace por ti, y si no calza, avísale al usuario y no cambies la fecha por tu cuenta.
- Si agregas algo razonable que no te dieron (un ejemplo, una regla implícita), dilo en las notas.

## Traducir desde el inglés

Traducir es volver a escribir. Lee el original, entiende qué quiere lograr y escribe lo que habría escrito una persona de acá para lograr lo mismo. Puedes cambiar el orden de las oraciones. El entusiasmo del marketing en inglés se reemplaza por el dato y no se traduce. Los nombres de productos y secciones quedan como aparecen en la app, y si no sabes cómo aparecen, déjalos como vienen y pregúntalo en una nota. Si el pedido trae un límite de palabras, cuéntalas antes de entregar. La sección de traducción de `references/canales-largos.md` tiene un ejemplo.

## Cuando el texto ya existe

Si el usuario trae un texto y pide revisarlo, arreglarlo, acortarlo, humanizarlo o adaptarlo, lee `references/editar.md`. Lo esencial es esto:

- Primero decide si lo necesita. Si está limpio, dilo y no lo reescribas.
- Si piden un diagnóstico, marca los problemas con la cita exacta y no reescribas.
- Si piden acortar o que "no suene a IA", primero se corta, después se pone lo importante arriba y recién al final se sacan las huellas. El resultado es más corto que el original.
- No agregues datos y respeta la voz del autor, porque sus giros y sus palabras en inglés se quedan.
- Entrega el texto corregido y una lista corta de lo que cambiaste, agrupada por tipo (variedad, calcos, vocabulario, puntuación, estructura), con lo más grave primero.

## Revisión antes de entregar

Primero escribe y después revisa. En un mensaje corto la revisión es liviana, pero los datos se revisan siempre.

1. **Los datos.** Compara cada fecha, hora, lugar, precio, monto, plazo y condición del texto con el pedido. Si un plazo es ambiguo ("antes del 31", ¿cuenta el 31?), escríbelo sin ambigüedad o avísalo en la nota.

2. **El script.** Córrelo sobre el texto que vas a entregar, sin las notas para el usuario:

   ```bash
   python3 <carpeta de este skill>/scripts/check_tells.py - --lang es --variety cl <<'EOF'
   (el texto)
   EOF
   ```

   Cambia `--variety` según el país del lector (cl, ar, uy, mx, co, pe o latam), agrega `--voseo` solo si el usuario pidió voseo y, si estás editando, `--original` con el archivo del texto original para ver cuánto cambió el largo. El script marca rayas, calcos, plantillas, falsos amigos, palabras y verbos de otro país, pretérito compuesto, deporte de España, groserías locales, mezcla de tú y usted, formato de cifras, días de la semana que no calzan con la fecha y, como avisos para revisar, los dos puntos y el ritmo. Es una ayuda y no un juez, así que lee lo que marca y decide. Lo que está dentro de una cita es de otra persona y se queda.

3. **El catálogo.** Si el texto pasa de unas 150 palabras, o si el script marcó algo que no entiendes, recorre `references/ai-tells-es.md`. Empieza por la escala de gravedad de la sección 0.

4. **La lectura en voz alta.** Lee el texto como lo leería el destinatario. Pregúntate si un socio de 60 años lo entendería a la primera y si lo mandarías así por WhatsApp a alguien del club. Donde te trabes, reescribe la oración completa, no la palabra.

Al corregir no te pases al otro lado. Un texto sin una exclamación, sin calidez y sin una sola oración larga también suena a máquina, y el registro formal de un contrato es una decisión, no un error.

## Cómo entregar

- Primero el texto, listo para copiar y pegar.
- Si hay varias piezas (push y mensaje, título y bajada), sepáralas con un rótulo corto.
- Después, como máximo tres notas breves con lo que supusiste (país, trato, un dato), los marcadores `[falta dato]` que quedaron y lo que conviene revisar. Si no hay nada que decir, no agregues notas.
- Sin puntajes, sin lista de reglas aplicadas y sin mencionar el skill ni el script.
- Lo que va a WhatsApp, a la app o a redes se entrega sin Markdown que no se vaya a ver. En WhatsApp la negrita es *así*, con un asterisco.

## Si falta una referencia

Si alguna referencia no está, por ejemplo porque el skill se subió como un solo archivo, lo que dice este documento alcanza para trabajar.
