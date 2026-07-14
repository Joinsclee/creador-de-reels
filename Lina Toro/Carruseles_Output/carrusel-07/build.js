const { build } = require('../_lib/savias');
const base = (img, tag, rtitle, body, bigTag) => ({ type: 'photo', shape: 'rect', imgH: 460, img, tag, rtitle, body, bigTag });
build({
  dir: __dirname,
  slides: [
    { type: 'hero', img: 'portada.png', tag: 'Bases de glicerina', size: 's-72', hook: `No todas las bases de glicerina son iguales: elige según tu <span class="ul">diseño.</span>` },
    { type: 'statement', variant: 'sage', tag: `El mito del "todo vale"`, title: `El error #1 al empezar: comprar la base <span class="ul">más barata.</span>`, size: 's-60',
      body: 'Muchas bases comerciales traen detergentes sintéticos agresivos. Si quieres crear cosmética que de verdad cuide la barrera cutánea, el primer paso es saber leer e identificar tu base.' },
    { type: 'statement', tag: 'Tu prioridad', title: '1. Base vegetal y sin SLS', size: 's-64',
      body: 'Busca siempre bases 100% vegetales y libres de SLS (Sodium Lauryl Sulfate), un tensioactivo barato pero muy irritante. Bases limpias = jabón corporal seguro para pieles sensibles.' },
    base('base_white.png', 'Base blanca u opaca', 'El lienzo pastel', 'Ideal para acabados minimalistas, mate o tonos pastel cremosos (por el dióxido de titanio). Perfecta para proyectos con aditivos en polvo como la avena o las arcillas.', true),
    base('base_clear.png', 'Base transparente', 'Colores vivos y luz', 'Para tonos muy vivos y efectos creativos. Sin opacantes, los colorantes muestran toda su pureza y luminosidad. Excelente para capas y veteados.'),
    base('base_crystal.png', 'Base cristal', 'El arte del encapsulado', 'Exclusiva para encapsular botánicos, logos u objetos. Actúa como un verdadero "vidrio" que no distorsiona el interior, a diferencia de la transparente común.'),
    { type: 'table', tag: 'Decisión rápida', title: `Guía de <span class="hl-gold">selección</span>`, rows: [
      { k: 'Tonos pastel', v: 'Blanca' }, { k: 'Tonos vivos', v: 'Transparente' }, { k: 'Inclusiones / objetos', v: 'Cristal' } ],
      tnote: 'Blanca: ideal para aditivos en polvo · Transparente: máxima luminosidad · Cristal: evita el efecto niebla.' },
    { type: 'statement', tag: 'Almacenamiento', title: 'Cuidado al guardar', size: 's-60',
      body: 'Las bases ricas en glicerina vegetal tienden a "sudar" (atraen humedad). Sea cual sea la que elijas: al desmoldar tus jabones, envuélvelos de inmediato en film de grado alimentario para proteger tu trabajo.' },
    { type: 'quote', quote: 'Saber elegir la materia prima correcta separa a quien improvisa de quien construye una marca de cosmética respetada.',
      sub: 'Tus clientes notarán la diferencia en la espuma y en la suavidad de su piel desde el primer uso.' },
    { type: 'cta', variant: 'sage', tag: 'Evento gratis', img: 'lina_cg14.png', pos: '50% 33%',
      body: 'Guarda esta mini guía de selección como tu machete técnico para tu próxima compra de insumos.', keyword: 'EVENTO' },
  ],
});
