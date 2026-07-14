
# Extraction Techniques — Detailed Examples
 
This file contains worked examples for each of the 8 extraction techniques (A-H) used by `atomic-idea-extractor`. Each technique is illustrated with:
- A snippet of transcript (what the founder said)
- The extracted atomic idea
- The reasoning (why this is atomic, what scores it gets, what angle it fits)
These examples are calibrated against real LATAM infoproduct content (jabonería, finanzas espirituales, marca personal, productividad). Use them to anchor your judgment when extracting.
 
---
 
## Technique A — Hot take detection
 
**What you're looking for**: strong claims that contradict mainstream wisdom in the niche.
 
**Trigger phrases in spoken Spanish**:
- "la verdad es que…"
- "te voy a decir algo que no te va a gustar…"
- "todo el mundo dice X pero…"
- "el problema real es…"
- "mira, lo que pasa es…"
- "voy a ser honesta/honesto con vos…"
- "es que nadie te dice esto…"
- "yo sé que esto no es popular pero…"
**Example 1 — SAVIAS context**
 
Transcript snippet:
> "Y mira, te lo voy a decir como es: la mayoría de los cursos de jabonería que ves en redes son estafas con factura. Te dan una receta, te dejan sola, y cuando tu jabón sale con manchas blancas, no tenés a quién preguntarle. Eso no es enseñar. Eso es vender PDFs."
 
Extracted atomic idea:
- `idea_text`: "La mayoría de los cursos de jabonería en redes son estafas con factura: te entregan una receta y te dejan sola cuando algo sale mal. Enseñar formulación es un proceso continuo de criterio, no un PDF descargable."
- `angle_primary`: autoridad
- `angle_secondary`: dolor
- `controversy_score`: 0.85 (ataca directamente una práctica común del nicho)
- `specificity_score`: 0.6 (claim general pero con detalle "manchas blancas")
- `novelty_score`: 0.7 (hot take recurrente pero bien articulado en este pilar)
**Example 2 — HUMANOX context**
 
Transcript snippet:
> "Mira, los gurús del dinero te dicen que ahorrar el 10% es la clave. Pero yo te digo: si vos no sabés POR QUÉ querés ese dinero, podés ahorrar el 50% y seguir sintiéndote miserable. La fórmula no es ahorrar más, es entender para qué."
 
Extracted atomic idea:
- `idea_text`: "El consejo financiero estándar de 'ahorra el 10%' es incompleto: sin claridad sobre el propósito del dinero, podés acumular riqueza y seguir vacío. La pregunta no es cuánto, es para qué."
- `angle_primary`: autoridad
- `angle_secondary`: dolor
- `controversy_score`: 0.7
- `specificity_score`: 0.5
- `novelty_score`: 0.75
---
 
## Technique B — Specific story detection
 
**What you're looking for**: named people, specific numbers, concrete events, dated occurrences.
 
**Trigger patterns**:
- Names: "Camila", "una alumna que se llama", "doña Marta"
- Numbers: "47 alumnas", "el martes pasado", "el 2019", "USD 12,000"
- Specific events: "cuando cerré Infinite", "el día que…", "después del live"
**Example — SAVIAS context**
 
Transcript snippet:
> "Te cuento. Cuando arranqué el primer taller presencial, vinieron 8 mujeres. Pero entre ellas había tres señoras de más de 60 años. Y una de ellas me dijo, después de hacer su primer jabón con sosa: 'Lina, hoy recordé que sí soy capaz de aprender cosas nuevas'. Esa frase me quebró."
 
Extracted atomic idea:
- `idea_text`: "En el primer taller presencial, una alumna mayor de 60 años descubrió que era capaz de aprender algo técnico nuevo después de hacer su primer jabón con sosa. La transformación no fue el jabón — fue su autoimagen."
- `angle_primary`: transformacion
- `angle_secondary`: premio
- `specificity_score`: 0.9 (taller específico, edad concreta, frase verbatim)
- `controversy_score`: 0.2 (no provoca pushback)
- `novelty_score`: 0.6 (historia ancla recurrente pero potente)
- `voice_anchors_used`: [anchor_story_01]
---
 
## Technique C — Method/framework detection
 
**What you're looking for**: explicit explanation of methodology steps, principles, or proprietary frameworks.
 
**Example — SAVIAS context (Método EVA)**
 
Transcript snippet:
> "El método EVA tiene tres pasos: Entender, Verificar, Aplicar. La gente se obsesiona con la parte de Aplicar — quiere ya hacer su jabón. Pero si saltas Entender, vas a copiar recetas toda la vida. Y si saltas Verificar, vas a sacar lotes inconsistentes. La fortaleza está en el orden."
 
This contains MULTIPLE atomic ideas (one per step + one about the order):
 
- Idea about Entender: "El paso 'Entender' del Método EVA es el que más se salta porque parece teoría. Pero sin él, la jabonera nunca sabe POR QUÉ funciona una fórmula — solo cumple instrucciones."
- Idea about Verificar: "El paso 'Verificar' (medir, calcular, validar) es lo que separa una jabonera artesanal de una formuladora con criterio."
- Idea about Aplicar: "El paso 'Aplicar' es donde la mayoría empieza y donde la mayoría se atasca, porque sin Entender y Verificar, lo que aplican es una receta, no una decisión."
- Meta-idea sobre el orden: "El Método EVA no funciona si saltás un paso. El orden Entender → Verificar → Aplicar es lo que evita que copies recetas o saques lotes inconsistentes."
All four are valid atomic ideas, all `angle_primary: autoridad`, todas con `voice_anchors_used: [methodology_eva]`.
 
---
 
## Technique D — Pain enumeration
 
**What you're looking for**: explicit problems the founder identifies in their audience.
 
**Example — Ovejas Voladoras context**
 
Transcript snippet:
> "Las profesionales del conocimiento que llegan a mi mentoría tienen tres dolores recurrentes. El primero: están agotadas pero no saben por qué — facturan bien pero no descansan. El segundo: el contenido se les hace una carga, no un activo. Y el tercero: sienten que la IA las está dejando atrás pero no saben por dónde empezar."
 
Extract THREE atomic ideas:
 
- Idea 1 — `angle_primary: dolor`: "Las profesionales del conocimiento exitosas suelen tener un agotamiento que no se resuelve con vacaciones: facturan bien pero el descanso no llega. La causa no es trabajar mucho — es que el modelo de negocio mismo cobra peaje emocional."
- Idea 2 — `angle_primary: dolor`: "Producir contenido se vuelve una carga cuando se hace por inercia (publicar para no desaparecer) en vez de hacerlo por sistema (publicar para activar el embudo). La diferencia es de horas-hombre y de salud mental."
- Idea 3 — `angle_primary: dolor`, `angle_secondary: noticia`: "Muchas profesionales del conocimiento sienten que la IA las está dejando atrás, no por falta de capacidad técnica, sino porque nadie les enseñó cómo integrarla a su flujo de trabajo sin reemplazar lo que las hace únicas."
---
 
## Technique E — Transformation arc
 
**What you're looking for**: before/after stories, ya sea del founder o de un alumno.
 
Each beat is its own atomic idea:
- The "before" state (typically `angle_primary: dolor`)
- The trigger/moment of change (typically `angle_primary: transformacion`)
- The "after" state (typically `angle_primary: premio`)
- The lesson/principle extracted (typically `angle_primary: autoridad`)
**Example — SAVIAS context**
 
Transcript snippet:
> "Camila llegó a EVA Lab con miedo de tocar la sosa. Después de tres meses, no solo tenía su primera línea de jabones de manteca de cacao, sino que ya estaba vendiendo en un mercado artesanal local. Lo que cambió no fue su capacidad técnica — eso lo aprendió rápido. Lo que cambió fue su confianza. Cuando entendió por qué la sosa no es peligrosa si la respetás, la barrera invisible se cayó."
 
Extract:
 
- Idea (before): "El miedo a la sosa es la barrera invisible que impide que muchas mujeres latinas se consideren formuladoras de verdad — no por la sustancia, sino por la cultura de 'eso es peligroso, dejalo a los expertos'."
- Idea (trigger): "El cambio no llega cuando alguien aprende la técnica. Llega cuando entiende el mecanismo: por qué la sosa hace lo que hace. Ese instante convierte a una alumna en formuladora."
- Idea (after): "Camila pasó de no atreverse a tocar sosa a tener línea propia y vender en mercados locales en 3 meses. La diferencia no fue talento — fue acompañamiento estructurado con criterio científico."
- Idea (principle): "Enseñar formulación con énfasis en el porqué (no en la receta) acelera a la alumna porque le devuelve agencia: ya no copia, ya no consulta, ya no pregunta. Decide."
---
 
## Technique F — Counter-intuitive principle
 
**What you're looking for**: framings de "no es X, es Y", "la mayoría cree X pero en realidad Y".
 
**Example — HUMANOX context**
 
Transcript snippet:
> "La gente cree que para tener libertad financiera tenés que tener mucho dinero. Pero la libertad no es una cifra — es la distancia entre lo que necesitás y lo que generás. Hay personas que ganan USD 50,000 al mes y son esclavas. Y personas que ganan USD 2,000 al mes y duermen tranquilas."
 
Extracted atomic idea:
- `idea_text`: "La libertad financiera no es una cifra alcanzada — es la distancia sostenida entre lo que necesitás vivir y lo que tu sistema genera. USD 50,000 al mes pueden ser esclavitud; USD 2,000 pueden ser libertad. La métrica importa menos que la relación."
- `angle_primary`: autoridad
- `angle_secondary`: noticia
- `controversy_score`: 0.6
- `novelty_score`: 0.8
- `specificity_score`: 0.75 (cifras concretas)
---
 
## Technique G — Numbered claims
 
**What you're looking for**: cualquier porcentaje, cifra, ratio.
 
Cada claim numerado es anclable, especifico, y de alta utilidad para hooks de reels.
 
**Examples (assorted)**:
 
- "El 90% de las jaboneras nuevas usan medidas en taza..." → atomic idea con `specificity_score: 0.9`
- "Después de 47 alumnas..." → atomic idea sobre el patrón observado
- "En mis 12 años en cosmética..." → atomic idea de autoridad temporal
- "El 80% de las consultas que recibo..." → atomic idea de pain enumeration
---
 
## Technique H — Confession/vulnerability
 
**What you're looking for**: cuando el founder admite algo que se equivocó, le costó, lo avergonzó.
 
Estas suelen ser las atomic ideas más resonantes para `transformacion` y aperturas de pieza emocional.
 
**Example — SAVIAS context**
 
Transcript snippet:
> "Yo tardé años en darme cuenta de algo. Tenía mi primera marca, Infinite. Y un día entendí que estaba enseñando recetas como todos los demás. No estaba haciendo lo que decía hacer. Tuve que cerrar Infinite para nacer SAVIAS. Y eso me costó mucho dinero y mucho ego."
 
Extracted atomic idea:
- `idea_text`: "Cerrar la primera marca para nacer en otra cuesta dinero y ego. Pero seguir vendiendo algo que ya no representás cuesta más a largo plazo: tu autoridad, tu autenticidad, tu energía. La coherencia es cara, pero la incoherencia es más cara."
- `angle_primary`: transformacion
- `angle_secondary`: autoridad
- `controversy_score`: 0.4
- `specificity_score`: 0.7
- `novelty_score`: 0.8
- `voice_anchors_used`: [anchor_story_03]   # historia del cierre de Infinite
---
 
## When in doubt: the atomic test
 
Ask yourself: **"If I gave this idea to two different writers, would they both produce content that hits the same point?"**
 
- If yes → it's atomic. Extract it.
- If no, because each would interpret it differently → it's a topic, not an idea. Sharpen it or drop it.
If you can't sharpen it past the topic stage in 30 seconds, drop it. There are usually 30+ candidate ideas in a 20-min pillar; you can afford to be picky.
 