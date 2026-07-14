const { build } = require('../_lib/savias');
const err = (n, tag, head, problema, correccion, variant) => ({ type: 'numbered', tag, variant, items: [
  { n, head, lines: [{ k: 'El problema', v: problema }, { k: 'La corrección', v: correccion }] } ] });
build({
  dir: __dirname,
  slides: [
    { type: 'hero', img: 'portada.png', tag: '5 Errores · Glicerina', size: 's-76', hook: `Los 5 errores que <span class="ul">arruinan</span> tus jabones de glicerina.` },
    err(1, 'Error 01', 'Sobrecalentar la base', 'Si dejas que la base hierva, pierde su estructura: el jabón cambia de color, de olor y se deshidrata.', 'Nunca pases de los 70 °C.', 'sage'),
    err(2, 'Error 02', 'Batir con furia', 'El jabón de glicerina atrapa el aire con facilidad. Si agitas como batiendo huevos, lo llenas de burbujas internas imposibles de quitar.', 'Mezcla en forma concéntrica, despacio y rozando el fondo. La paciencia es clave.'),
    err(3, 'Error 03', 'Añadir fragancias en caliente', 'Las fragancias y aceites esenciales son volátiles (termolábiles). Si los añades con la base muy caliente, el aroma simplemente se evapora.', 'Espera a que baje. El punto ideal para incorporar aromas es entre 48 °C y 50 °C.'),
    err(4, 'Error 04', 'No cubrir el jabón con film', 'La base es altamente higroscópica: absorbe la humedad del ambiente. Si la dejas al aire, empieza a "sudar" y se arruina su estética.', 'Apenas desmoldes, envuelve herméticamente en film plástico de cocina.'),
    err(5, 'Error 05', 'No verificar el % de aditivos', 'Saturar la base con plantas, aceites o arcillas "a ojo" rompe el equilibrio. El jabón pierde espuma, queda blando o escupe los aceites.', 'Trabaja siempre entre 1% y 5% máximo de aditivos sobre el peso de la base. Menos es más.'),
    { type: 'check', tag: 'Check-list', title: `Tu <span class="hl-gold">control diario</span>`, items: [
      'Controlar la fusión (menos de 70 °C)', 'Mezclar lento (cero espuma)', 'Fragancias en frío (48-50 °C)', 'Empaque inmediato (film plástico)', 'Aditivos medidos (máx. 5%)' ] },
    { type: 'photo', shape: 'rect', imgH: 440, img: 'perfect_batch.png', tag: 'El puente', rtitle: 'De un pasatiempo a un negocio',
      body: 'La diferencia está en dejar de adivinar por qué fallan tus lotes y empezar a dominar los procesos. Cuando entiendes la lógica detrás de cada paso, tus productos logran calidad comercial inmediata.' },
    { type: 'cta', variant: 'sage', tag: 'Evento gratis', img: 'lina_cg9.png', pos: '50% 40%',
      body: 'En el evento te enseño a entender cada proceso para que hagas tus jabones con criterio y los vendas desde casa, aunque empieces desde cero.', keyword: 'EVENTO' },
  ],
});
