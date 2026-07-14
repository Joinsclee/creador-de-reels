const { build } = require('../_lib/savias');
build({
  dir: __dirname,
  slides: [
    { type: 'hero', img: 'champu_hero.png', tag: 'Champú sólido · Anticaída', size: 's-76', hook: `Tu champú huele increíble. ¿Pero de verdad <span class="ul">cuida tu cabello?</span>` },
    { type: 'statement', variant: 'sage', tag: 'La diferencia', title: `Oler rico y frenar la caída son <em>dos cosas distintas.</em>`, size: 's-64',
      body: 'Y casi nadie te explica la diferencia.' },
    { type: 'numbered', tag: 'Los tres bloques', title: 'Un champú que funciona no es aroma: es sinergia.', size: 's-54', items: [
      { n: 1, body: 'Activos lavantes suaves.' },
      { n: 2, body: 'Agentes de textura.' },
      { n: 3, body: 'Activos que cuidan el folículo.' } ] },
    { type: 'photo', shape: 'rect', imgH: 470, img: 'champu_cafeina.png', tag: 'Activo 01 · Cafeína', rtitle: 'Despierta la raíz.',
      body: 'La cafeína estimula la circulación en el cuero cabelludo para que el folículo se nutra mejor.' },
    { type: 'photo', shape: 'rect', imgH: 470, img: 'champu_fenogreco.png', tag: 'Activo 02 · Fenogreco + niacinamida', rtitle: 'Nutren y calman.',
      body: 'El fenogreco nutre y fortalece el folículo. La niacinamida nutre y calma. Juntos, cuidan tu cabello desde la raíz.' },
    { type: 'statement', tag: 'El detalle clave', title: 'Aquí casi todas fallan:', size: 's-60',
      body: `la cafeína hay que <span class="hl-gold">activarla antes</span> de incorporarla. Si no, queda áspera y no hace efecto.` },
    { type: 'statement', tag: 'El pH no es opcional', title: 'Los tensioactivos quedan alcalinos. Tu cuero cabelludo es ácido.', size: 's-58',
      body: 'Si no ajustas el pH, irritas.' },
    { type: 'statement', tag: 'En el video', title: 'Hago la barra completa, paso a paso.', size: 's-64',
      body: 'Con el porqué de cada activo. No es "copia esto": es entender la lógica.' },
    { type: 'cta', variant: 'sage', tag: '¿Lo quieres ver?', img: 'lina.png', pos: '48% 38%', keyword: 'CHAMPU', post: 'y te mando el video al DM.',
      body: '¿Quieres verlo completo, con el porqué de cada activo? No copiamos recetas: aprendemos a formular.' },
  ],
});
