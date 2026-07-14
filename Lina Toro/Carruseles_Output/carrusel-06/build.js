const { build } = require('../_lib/savias');
const sin = (img, tag, head, accion, porque) => ({ type: 'photo', img, tag, rtitle: head,
  lines: [{ k: 'Acción', v: accion }, { k: 'Por qué', v: porque }] });
build({
  dir: __dirname,
  slides: [
    { type: 'hero', img: 'portada.png', tag: 'Jabón de lavanda', size: 's-72', hook: `Más allá del aroma: eleva tu jabón de lavanda a <span class="ul">nivel profesional.</span>` },
    { type: 'statement', variant: 'sage', tag: 'El enfoque', title: `La lavanda no es solo <em>"un color bonito".</em>`, size: 's-64',
      body: 'La cosmética comercial usa fragancias sintéticas pesadas que irritan. En la natural usamos la lavanda por su capacidad de calmar el sistema nervioso a través de la piel y el olfato. Para una pieza de autor, hay que saber combinarla.' },
    sin('syn_avena.png', 'Sinergia 01 · Confort', 'Lavanda & Avena', 'Calmante, reparadora y relajante.', 'La avena aporta betaglucanos que reparan la barrera cutánea; la lavanda reduce el estrés. Ideal para la ducha nocturna.'),
    sin('syn_mandarina.png', 'Sinergia 02 · Bienestar', 'Lavanda & Mandarina', 'Calma profunda antes de dormir.', 'El frescor cítrico de la mandarina reduce la ansiedad mental mientras la lavanda relaja el cuerpo.'),
    sin('syn_manzanilla.png', 'Sinergia 03 · Escudo', 'Lavanda & Manzanilla', 'Desinflamatoria y ultra-respetuosa.', 'El bisabolol de la manzanilla potencia el efecto calmante de la lavanda. Para pieles reactivas, secas o irritadas.'),
    { type: 'table', tag: 'La fórmula base', title: `Fórmula base <span class="hl-gold">profesional</span> (100g)`, rows: [
      { k: 'Base de glicerina', v: '100g' }, { k: 'Aceite esencial de lavanda', v: '1g' }, { k: 'Aditivo botánico en polvo', v: '2g' } ],
      tnote: 'Respetar el límite de aceites esenciales garantiza un jabón seguro que retiene su aroma sin alterar la base.' },
    { type: 'statement', tag: 'El paso crítico', title: 'Cuida los activos con la temperatura', size: 's-58',
      body: 'Funde la base sin que hierva (máx. 70 °C). Espera a que baje a 50-52 °C antes de añadir los aceites esenciales: si la base está hirviendo, los componentes volátiles de la lavanda y la mandarina se evaporan.' },
    { type: 'list', tag: 'Integración', title: 'Cómo integrar los aditivos:', items: [
      'Avena: molida muy fina para que no sedimente al fondo del molde.', 'Manzanilla: extracto glicerinado o polvo micronizado.', 'Mezcla con movimientos suaves y envolventes para evitar burbujas.' ] },
    { type: 'quote', quote: 'Ofrecer un concepto de bienestar, y no solo un jabón que limpia, es lo que te permite crear una marca de autor.',
      sub: 'Tus clientes no compran lavanda: compran el ritual de descanso que esa barra les regala.' },
    { type: 'cta', variant: 'sage', tag: 'Evento gratis', img: 'lina_new.png', pos: '50% 42%',
      body: 'Guarda esta mini guía con las 3 sinergias exclusivas para tu próximo día de producción.', keyword: 'EVENTO' },
  ],
});
