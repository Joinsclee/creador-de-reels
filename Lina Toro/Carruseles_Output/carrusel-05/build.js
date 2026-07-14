const { build } = require('../_lib/savias');
build({
  dir: __dirname,
  slides: [
    { type: 'hero', img: 'portada.png', tag: 'Jabón de arroz', size: 's-72', hook: `Jabón de arroz: el secreto de la belleza asiática que estás <span class="ul">formulando mal.</span>` },
    { type: 'statement', variant: 'sage', tag: 'La problemática', title: '¿Por qué la cosmética comercial no logra ese efecto porcelana?', size: 's-58',
      body: 'Porque la llenan de detergentes sintéticos que barren la barrera cutánea. La verdadera magia asiática no está en un laboratorio industrial: está en la pureza de la botánica y el respeto por la piel.' },
    { type: 'numbered', tag: 'Lo que la ciencia respalda', title: 'Tres beneficios reales:', size: 's-52', items: [
      { n: 1, head: 'Renovación celular', lines: [{ v: 'El almidón de arroz es un micro-exfoliante suave que retira células muertas sin agredir (efecto satinado).' }] },
      { n: 2, head: 'Nutrición profunda', lines: [{ v: 'Los lípidos y proteínas de la leche restauran la suavidad sin sensación grasosa.' }] },
      { n: 3, head: 'Calmante de barrera', lines: [{ v: 'Ideal para piel sensible o expuesta a la polución, por las propiedades antiinflamatorias del almidón.' }] } ] },
    { type: 'table', tag: 'La fórmula', title: `La fórmula <span class="hl-gold">precisa</span> (105g)`, rows: [
      { k: 'Base de glicerina blanca', v: '100g' }, { k: 'Almidón de arroz', v: '3g' }, { k: 'Leche en polvo', v: '2g' } ],
      tnote: 'Mantén los aditivos bajo el 5% para que el jabón no pierda estructura.' },
    { type: 'statement', tag: 'Paso 1 · La base', title: 'Preparación de la base', size: 's-64',
      body: 'Corta la base blanca en cubos uniformes para un derretido homogéneo. Funde a baño maría o microondas a baja potencia.', close: 'Regla de oro: que nunca hierva (máx. 70 °C).' },
    { type: 'statement', tag: 'Paso 2 · Los polvos', title: 'La clave de los polvos', size: 's-64',
      body: 'Nunca lances la leche en polvo directo a la base caliente (hace grumos). Hidrata los 2g de leche en mínima agua destilada tibia hasta una pasta fluida. Añade el almidón a esa mezcla.' },
    { type: 'statement', tag: 'Paso 3 · Enmoldado', title: 'Sinergia y enmoldado', size: 's-64',
      body: 'Incorpora la mezcla de leche y almidón a la base derretida fuera del fuego. Remueve suave para evitar burbujas. Vierte y pulveriza un toque de alcohol para un acabado perfecto.' },
    { type: 'statement', variant: 'sage', tag: 'El error', title: `El error que <span class="ul">arruina</span> este jabón:`, size: 's-64',
      body: 'Excederte con la leche en polvo pensando que "mientras más, mejor". En bases pre-saponificadas, el exceso de lácteos acelera la oxidación y resta dureza. Formular con criterio es respetar los porcentajes.' },
    { type: 'quote', quote: 'Este es el producto estrella con el que el 80% de las alumnas que empiezan desde cero logran sus primeras ventas.',
      sub: 'No necesitas ser química para crear cosmética de alto nivel. Necesitas un método claro.' },
    { type: 'cta', variant: 'sage', tag: 'Evento gratis', img: 'lina_cg9.png', pos: '50% 40%',
      body: 'Guarda este post para tener la ficha técnica a la mano en tu mesa de formulación.', keyword: 'EVENTO', post: 'si quieres aprender a crear tus recetas con criterio.' },
  ],
});
