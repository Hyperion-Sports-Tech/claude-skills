# Editar y revisar un texto que ya existe

Para cuando el usuario trae un texto en español y pide revisarlo, arreglarlo, acortarlo, humanizarlo o adaptarlo a otro país. El método viene del skill `humanizer` de este repositorio, que sigue a cargo de los textos en inglés.

## Índice

1. Qué te piden
2. Antes de tocar nada
3. La regla que manda
4. Las tres pasadas
5. Lo que no se toca
6. Lo que no se marca
7. Cómo entregar
8. Antes de devolver

## 1. Qué te piden

| Pedido | Qué haces |
|---|---|
| Diagnóstico ("¿qué tiene?", "¿suena bien?", "revísalo antes de mandarlo") | Marca los problemas con la cita exacta, del más grave al más leve, y no reescribas salvo que te lo pidan. |
| Pulir o naturalizar ("arréglalo", "suena traducido", "que suene chileno") | Corrige las señales y deja lo demás como está: los datos, la voz del autor y un largo parecido. |
| Acortar o humanizar ("suena a IA", "hazlo más corto", "suena a folleto") | Haz las tres pasadas de la sección 4. El resultado tiene que ser más corto que el original. |
| Adaptar a un país ("pásalo a chileno", "esto va para México") | Cambia las palabras, los formatos y lo que no viaja según `variedades.md`, y deja el contenido igual. |

Si el pedido no deja claro cuál de los cuatro es, "arréglalo" se lee como pulir, y "suena a IA" como acortar y humanizar.

## 2. Antes de tocar nada

**Decide si lo necesita.** Si el texto está limpio, dilo y no lo reescribas. Una o dos señales débiles (un "además", un trío, una raya suelta) no justifican una reescritura. La escala de gravedad está en la sección 0 de `ai-tells-es.md`.

**Contesta dos preguntas, en una línea cada una.** Quién lee esto y qué hace después de leerlo. Qué es lo único que tiene que sobrevivir si se corta todo lo demás. Si el texto no permite contestarlas, pregúntale al usuario, porque dos frases de contexto ahorran tres pasadas a ciegas.

**Respeta la voz del autor.** Si el texto es del usuario y tiene un giro propio, una muletilla o un término en inglés que usa siempre, eso es su voz y se queda. Lo que se corrige es lo que suena a plantilla o a traducción, no lo que suena a él.

## 3. La regla que manda

No agregues ningún dato, ni un número, un nombre, una fecha, un precio, una cita, un cliente o una anécdota. Un documento para un inversionista con una cifra inventada es peor que uno aburrido.

Cuando la versión nueva necesita un dato que el original no tiene, deja un marcador visible en vez de rellenarlo:

> Cerramos el trimestre con [falta dato: socios activos] socios activos, [falta dato: % de crecimiento] más que en marzo.

El usuario completa los corchetes. Los marcadores quedan en el texto entregado y se mencionan en las notas.

## 4. Las tres pasadas

Primero cortar, después poner lo importante arriba y recién al final sacar las huellas. El orden importa, porque limpiar un párrafo que después vas a borrar es trabajo perdido, y subir la conclusión al principio suele dejar a la vista otro tercio del texto que solo estaba para retrasarla. El texto no puede ser más largo que la decisión que sostiene.

### Pasada 1, cortar

Pon cada oración frente a lo que el lector va a hacer después de leer. Si la sacas y el lector decidiría lo mismo, se queda fuera.

Se borran apenas aparecen:

- El preámbulo que anuncia el tema en vez de decirlo ("En este documento repasaremos", "A continuación detallamos").
- La oración que repite el título que tiene justo encima.
- Las secciones de "desafíos y oportunidades" que no nombran ningún problema concreto.
- Las cautelas apiladas ("podría potencialmente", "en cierta medida", "creemos que probablemente").
- Los comentarios sobre el propio texto ("Cabe destacar que", "Es importante mencionar que").
- El adjetivo que está haciendo el trabajo de un número.

No se borran nunca los números, nombres, fechas, citas, enlaces, precios ni el texto legal, tampoco el pedido, ni una advertencia que es cierta y sostiene algo. La advertencia que sobra es la que corrige una exageración que el mismo texto acaba de hacer.

**Antes**

> Durante los últimos meses hemos estado trabajando intensamente en consolidar nuestra propuesta de valor. Es importante destacar que, si bien el crecimiento ha sido positivo, existen desafíos que debemos considerar. Como toda empresa en etapa temprana, enfrentamos retos típicos del sector, incluyendo la adquisición de usuarios y la retención a largo plazo.

**Después**

> Tenemos dos problemas: el costo de adquisición y la retención. [falta dato: CAC del trimestre frente al anterior] [falta dato: retención a 90 días]

Tres oraciones de colchón quedaron en un hecho y dos preguntas, y las preguntas son lo útil, porque ahora el usuario sabe qué le falta al documento.

### Pasada 2, lo importante primero

La falla aquí es de estructura y no de palabras, porque la conclusión quedó al final cuando el modelo fue llegando a ella. Se arregla rearmando el texto con una forma fija, no buscando frases para prohibir.

**Para inversionistas, auspiciadores, socios comerciales o un directorio:**

1. Primera oración con el resultado o el pedido, y su número.
2. Segunda oración con el dato que lo hace creíble.
3. Al medio, la evidencia, incluido el peor número y no solo los buenos.
4. Al final, qué quieres, de quién y para cuándo.

**Para copy de marketing o de producto:**

1. Primera línea con lo que gana el lector, en sus palabras.
2. Segunda línea con el mecanismo o la prueba de que funciona.
3. Cierre con una sola acción.

En los dos casos los números ganan a los adjetivos. "Creció 3 veces" en vez de "creció significativamente", y si no hay número, lo simple dicho en simple o un marcador.

**Antes**

> Sumérgete en el vertiginoso mundo del fan engagement. Zona Cóndores es una solución integral que revoluciona la manera en que los clubes se conectan con sus hinchas, permitiendo crear experiencias únicas, memorables y personalizadas. ¡Descubre todo lo que podemos hacer por ti!

**Después**

> Con Zona Cóndores, el club tiene su propia app con desafíos, puntos y recompensas para sus hinchas. Los hinchas juegan y el club, por fin, sabe quiénes son.

### Pasada 3, sacar las huellas

Ahora sí, las señales de frase y de palabra en lo que quedó. Usa las secciones del SKILL.md, el script con `--original` para ver cuánto se acortó y, en textos de más de 150 palabras, el catálogo `ai-tells-es.md`. Para posts, artículos y columnas agrega la pasada de `estructura.md`.

## 5. Lo que no se toca

Números, nombres, fechas, citas, precios, enlaces, bloques de código, metadatos, lenguaje legal o regulatorio, y cualquier frase que el texto está citando en vez de usar. Si el original cita a alguien diciendo "una solución integral", la cita se queda.

## 6. Lo que no se marca

Las señales se parecen a la escritura correcta, y por eso hay que saber qué no prueba nada por sí solo:

- La gramática limpia y el estilo parejo. Escribir bien no es una señal.
- Un "sin embargo", un "además" o una raya. Lo que delata es la acumulación, no el caso suelto.
- Las comillas curvas solas, porque Word, Google Docs y macOS las ponen sin ayuda.
- Una oración corta para dar énfasis. Se marca la ráfaga de fragmentos, no uno.
- El vocabulario formal en un documento que tiene que ser formal.
- Un descargo, un alcance o una advertencia legal de verdad.
- La repetición deliberada para dar ritmo.
- Fórmulas locales como "Junto con saludar", "Quedo atento" o "¡Los esperamos!".
- Todo lo escrito antes de diciembre de 2022.

Ante la duda, busca varias señales juntas en el mismo párrafo.

## 7. Cómo entregar

**Diagnóstico.** Los problemas agrupados por tipo (variedad, calcos, vocabulario, puntuación, estructura), del más grave al más leve, cada uno con la cita del texto. Sin reescribir, salvo que te lo pidan. Si está limpio, dilo en una línea.

**Corrección.** Primero el texto corregido, listo para copiar. Después una lista corta de lo que cambiaste, agrupada por tipo y con lo más grave primero, para que el usuario aprenda a ver el patrón. Al final, los marcadores que quedaron.

**Archivo.** Haz la reescritura completa, escribe en el archivo solo el texto final y deja intactos el código, los metadatos, los datos y los destinos de los enlaces. El resumen va en el chat.

**Pedido de otro skill o de una tarea automática.** Solo el texto final.

## 8. Antes de devolver

- ¿Hacía falta cambiarlo?
- ¿Cambió o apareció algún dato, nombre o fecha? Si es así, devuélvelo a como estaba.
- Si te pidieron acortar, ¿quedó más corto?
- En documentos de negocio, ¿la primera oración trae el resultado o el pedido?
- ¿El script quedó limpio, o cada marca que queda es una que decidiste mantener?
- Léelo en voz alta. Donde te trabas, reescribe el párrafo en torno a su idea en vez de parchar la frase.
