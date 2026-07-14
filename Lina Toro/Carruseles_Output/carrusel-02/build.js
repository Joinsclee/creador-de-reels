const { build } = require('../_lib/savias');
build({
  dir: __dirname,
  slides: [
    { type: 'hero', img: 'portada.png', tag: 'Jelly Soaps · Guía', size: 's-80', hook: `Aprende a hacer <em>jelly soaps</em> que <span class="ul">sí duran.</span>` },
    { type: 'list', variant: 'sage', tag: 'Por qué venden', title: `¿Por qué son el producto <span class="ul">estrella</span> para vender?`, items: [
      'Elásticos, divertidos y transforman la rutina del baño.',
      'Bajo costo, alto margen.',
      'Hoy te doy la fórmula exacta para que queden firmes y no se derritan.' ] },
    { type: 'list', tag: 'Paso 1 · Tu mesa', title: 'Antes de encender el fuego, ten listo:', items: [
      'Moldes de silicona', 'Vaso de vidrio resistente al calor', 'Espátulas de silicona' ] },
    { type: 'table', tag: 'Paso 2 · La fórmula', title: `Fórmula <span class="hl-gold">maestra</span> (100g)`, rows: [
      { k: 'Jabón líquido de Castilla', v: '40g' }, { k: 'Gelatina sin sabor', v: '15g' },
      { k: 'Agua destilada', v: '37g' }, { k: 'Glicerina vegetal', v: '5g' },
      { k: 'Fragancia cosmética', v: '2g' }, { k: 'Conservante', v: '1g' } ],
      tnote: 'El conservante es obligatorio (la fórmula lleva mucha agua). Colorantes cosméticos a elección.' },
    { type: 'numbered', tag: 'Paso 3 · Hidratación y fusión', items: [
      { n: 1, body: 'Espolvorea la gelatina (15g) sobre el agua destilada (37g) a temperatura ambiente. Déjala reposar 5 minutos hasta que se hidrate por completo.' },
      { n: 2, body: 'Lleva el vaso a baño maría suave hasta que esté líquida, transparente y sin grumos.' } ] },
    { type: 'numbered', tag: 'Paso 4 · Integración', items: [
      { n: 3, body: 'Retira del fuego, añade el jabón de Castilla y la glicerina. Mueve en forma concéntrica y muy suave para no generar espuma.' },
      { n: 4, body: 'Añade el colorante y mezcla hasta homogeneizar el tono.' } ] },
    { type: 'numbered', tag: 'Paso 5 · Toque final y frío', items: [
      { n: 5, body: 'Cuando baje un poco la temperatura, añade la fragancia y el conservante (así proteges el aroma y su eficacia).' },
      { n: 6, body: 'Vierte en los moldes y refrigera 2-3 horas hasta que solidifique. Desmolda con cuidado.' } ] },
    { type: 'photo', shape: 'rect', imgH: 440, img: 'jelly_packed.png', tag: 'El puente', rtitle: 'Crear productos innovadores destaca.',
      body: 'Los clientes buscan experiencias. Dejar de seguir recetas genéricas y formular con criterio propio es lo que te permite construir un negocio rentable desde casa.' },
    { type: 'cta', variant: 'sage', tag: 'Evento gratis', img: 'lina_new.png', pos: '50% 42%',
      body: 'En el evento te enseño a seleccionar tus ingredientes con criterio, para crear jabones y cosmética para vender desde casa, aunque empieces desde cero.', keyword: 'EVENTO' },
  ],
});
