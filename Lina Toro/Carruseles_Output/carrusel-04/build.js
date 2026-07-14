const { build } = require('../_lib/savias');
const pilar = (n, tag, head, lines) => ({ type: 'numbered', tag, items: [{ n, head, lines }] });
build({
  dir: __dirname,
  slides: [
    { type: 'hero', img: 'portada.png', tag: 'Costear para vender', size: 's-72', hook: `Si cobras tus jabones solo por la materia prima, estás <span class="ul">perdiendo dinero.</span>` },
    { type: 'statement', variant: 'sage', tag: 'El error', title: `El error que <span class="ul">quiebra</span> negocios artesanales:`, size: 's-64',
      body: 'Pensar que si producir un jabón te costó $1, lo vendes en $2 y ganas el doble. Así ignoras los gastos que de verdad sostienen tu marca. Hoy vamos a ordenarlos.' },
    pilar(1, 'Pilar 01', 'La materia prima (al gramo)', [
      { v: 'No calcules "a ojo". Desglosa el costo exacto de cada gramo de base, cada gota de fragancia, colorante y aditivo de ese lote.' },
      { k: 'Tip pro', v: 'Si compras al por mayor, tu costo por gramo baja y tu ganancia sube.' } ]),
    pilar(2, 'Pilar 02', 'Los costos ocultos y el empaque', [
      { v: 'Todo lo que viste al jabón cuesta: film, etiqueta, caja y bolsa de entrega.' },
      { k: 'El secreto', v: 'Suma un porcentaje por luz, agua y desgaste de utensilios. Eso también es gasto.' } ]),
    pilar(3, 'Pilar 03', 'Tu mano de obra (tu tiempo vale)', [
      { v: 'Tú no trabajas gratis. Asígnate un sueldo por hora. Si un lote de 10 jabones te toma 2 horas entre formular, verter, desmoldar y empacar, ese tiempo va en el costo. Tu talento se paga.' } ]),
    pilar(4, 'Pilar 04', 'El margen de ganancia', [
      { v: 'Una cosa es tu sueldo por hacerlo (mano de obra) y otra la ganancia que le queda a tu empresa para reinvertir, comprar moldes y crecer.' },
      { k: 'Mínimo sano', v: 'Nunca menos del 30% sobre el costo total de producción.' } ]),
    { type: 'list', tag: 'La fórmula', title: `La estructura de un <span class="hl-gold">precio real</span>`, mark: '', items: [
      'Costo de materia prima por unidad', '+  Costo de empaque y etiquetas', '+  Mano de obra por unidad',
      '+  Costos proporcionales (luz / agua)', '=  Costo total de producción', '×  Factor por canal: minorista 2.5-3 · mayorista 1.5' ] },
    { type: 'photo', shape: 'rect', imgH: 440, img: 'catalog.png', tag: 'El puente', rtitle: 'Empieza por los números',
      body: 'La diferencia entre quien se estanca gastando en insumos y quien construye una marca real desde casa es el conocimiento y la estrategia detrás de cada producto.' },
    { type: 'cta', variant: 'sage', tag: 'Evento gratis', img: 'lina_ad7.png', pos: '48% 38%',
      body: 'En el evento te enseño mi calculadora para que costees tus jabones con un par de clics.', keyword: 'EVENTO' },
  ],
});
