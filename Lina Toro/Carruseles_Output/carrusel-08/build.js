const { build } = require('../_lib/savias');
const exf = (img, tag, rtitle, body) => ({ type: 'photo', shape: 'rect', imgH: 450, img, tag, rtitle, body });
build({
  dir: __dirname,
  slides: [
    { type: 'hero', img: 'portada.png', tag: 'Exfoliantes corporales', size: 's-72', hook: `Avena, arroz o café: ¿cuál es el mejor <span class="ul">exfoliante</span> para el cuerpo?` },
    { type: 'statement', variant: 'sage', tag: 'El porqué', title: '¿Por qué y cada cuánto exfoliar el cuerpo?', size: 's-58',
      body: 'La piel del cuerpo se renueva sola cada 28 días, pero con el tiempo el proceso se ralentiza y la deja opaca y áspera.', close: 'Regla de oro: 1 vez por semana (máx. 2 en piel grasa). Sobre-exfoliar deshidrata y sensibiliza.' },
    exf('exf_rice.png', 'El arroz · suave', 'Arroz: exfoliación suave', 'Intensidad baja. El grano micronizado tiene bordes redondeados y es rico en almidón: una micro-exfoliación sedosa que retira impurezas superficiales con total delicadeza.'),
    { type: 'statement', tag: 'Arroz · para qué piel', title: '¿Para qué piel viene mejor el arroz?', size: 's-60',
      body: 'Pieles sensibles, reactivas, maduras o zonas que se irritan con facilidad. Devuelve la luminosidad natural y unifica la textura de zonas delicadas sin generar rojeces.' },
    exf('exf_oat.png', 'La avena · media', 'Avena: exfoliación media', 'Intensidad media y regulable. Da fricción mecánica moderada y, al contacto con el agua, libera betaglucanos y lípidos que reconfortan mientras retiran células muertas.'),
    { type: 'statement', tag: 'Avena · para qué piel', title: '¿Para qué piel viene mejor la avena?', size: 's-60',
      body: 'Pieles normales, secas o con descamación (esos brazos o piernas blanquecinos por resequedad). El exfoliante perfecto para el día a día: retira asperezas y devuelve elasticidad.' },
    exf('exf_coffee.png', 'El café · intenso', 'Café: exfoliación intensa', 'Intensidad alta. La borra de café es más firme y angular: una exfoliación profunda que remueve las células gruesas y estimula la microcirculación por fricción.'),
    { type: 'statement', variant: 'sage', tag: 'Café · para qué piel', title: '¿Para qué piel viene mejor el café?', size: 's-60',
      body: 'Pieles gruesas, zonas con celulitis, piernas cansadas, codos y talones agrietados.', close: 'Nunca en barrera comprometida, heridas o pieles muy finas.' },
    { type: 'quote', quote: 'En la cosmética con criterio no existe el "mejor ingrediente" absoluto: existe el ingrediente correcto para cada necesidad.',
      sub: 'Diseñar entendiendo esto transforma un pasatiempo en una marca que tus clientes recomiendan con los ojos cerrados.' },
    { type: 'cta', variant: 'sage', tag: 'Evento gratis', img: 'lina_cg9.png', pos: '50% 40%',
      body: 'Guarda esta mini guía comparativa para no dudar al elegir los activos de tu próxima producción corporal.', keyword: 'EVENTO' },
  ],
});
