const { build } = require('../_lib/savias');
const top = (img, tag, rtitle, body) => ({ type: 'photo', shape: 'rect', imgH: 430, img, tag, rtitle, body });
const mez = (tag, head, body, variant, bigTag) => ({ type: 'statement', variant, tag, title: head, size: 's-58', body, bigTag });
build({
  dir: __dirname,
  slides: [
    { type: 'hero', img: 'portada.png', tag: 'Top 5 · Aceites esenciales', size: 's-76', hook: `Que tus jabones no huelan igual que <span class="ul">el del súper.</span>` },
    { type: 'statement', variant: 'sage', tag: 'El enfoque', title: '¿Por qué aceites esenciales y no esencias sintéticas?', size: 's-58',
      body: 'Las fragancias sintéticas baratas solo aportan olor (y muchas veces irritan la piel). Los aceites esenciales puros perfuman con elegancia, interactúan con el sistema nervioso y son 100% naturales.' },
    top('oil_lavender.png', 'Top 01', 'Lavanda: el rey indiscutible', 'Calmante del sistema nervioso y regenerador cutáneo. Alivia el estrés a través del aroma y reconforta pieles sensibles o estresadas en la ducha.'),
    top('oil_geranium.png', 'Top 02', 'Geranio: bienestar y equilibrio', 'Regulador cutáneo y equilibrante emocional. Aroma floral sofisticado, con propiedades astringentes que tonifican y equilibran la piel con respeto.'),
    top('oil_bergamot.png', 'Top 03', 'Bergamota: el cítrico sofisticado', 'Eleva el estado de ánimo y refresca. Ideal para limpiar pieles corporales con tendencia grasa gracias a su acción antiséptica.'),
    top('oil_cedar.png', 'Top 04', 'Cedro: nota de fondo', 'Fijador natural del aroma y activador circulatorio. Su aroma amaderado aporta solidez y calma; evita que las notas cítricas se evaporen rápido.'),
    top('oil_vanilla.png', 'Top 05', 'Vainilla: el confort absoluto', 'Reduce la ansiedad y aporta calidez. Su absoluto natural abraza la piel; ideal para combatir la fatiga mental y regalar un momento de mimo.'),
    mez('Sinergia 01 · Ritual dulce', 'Vainilla + Geranio + Bergamota', 'Una mezcla floral-dulce reconfortante: la bergamota abre el aroma, el geranio aporta el corazón floral y la vainilla abraza el fondo. Para un jabón premium de cuidado diario.', undefined, true),
    mez('Sinergia 02 · Descanso profundo', 'Lavanda + Cedro + Bergamota', 'El aroma definitivo para la ducha nocturna: la lavanda reduce la prisa mental, el cedro enraíza el cuerpo y la bergamota alivia las tensiones del día. Herbácea y amaderada.'),
    mez('Sinergia 03 · Fuerza elegante', 'Geranio + Cedro + Bergamota', 'Unisex, madura, fresca y revitalizante: el cedro fija y aporta carácter terroso, la bergamota da chispa y el geranio equilibra. Ideal para activar el cuerpo por las mañanas.'),
    { type: 'statement', variant: 'sage', tag: 'Regla de oro', title: `El secreto para <span class="ul">fijar el aroma</span>`, size: 's-64',
      body: 'Los aceites esenciales son volátiles. Si los agregas con la base por encima de 50-52 °C, los evaporas y quemas tu inversión.', close: 'Añádelos justo antes de verter en el molde.' },
    { type: 'quote', quote: 'El aroma es el primer conector emocional con tu cliente. Diseñar tus propias sinergias transforma un jabón común en una experiencia inolvidable.',
      sub: 'Quien aprende a combinar con criterio deja de competir por precio y empieza a vender por valor de autor.' },
    { type: 'cta', variant: 'sage', tag: 'Evento gratis', img: 'lina_new.png', pos: '50% 42%',
      body: 'Guarda esta mini guía con las 3 sinergias exclusivas para tu próximo día de producción.', keyword: 'EVENTO' },
  ],
});
