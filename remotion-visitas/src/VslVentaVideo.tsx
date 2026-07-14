import {
  AbsoluteFill,
  staticFile,
  useCurrentFrame,
  useVideoConfig,
  interpolate,
} from "remotion";
import { Video } from "@remotion/media";
import { EXPO } from "./crece/theme";
import captionsData from "./vsl-captions.json";
import { VslCaptions, type Caption } from "./vsl/VslCaptions";
import {
  BrandLowerThird,
  TitleReveal,
  ValueStack,
  TopBadge,
  PriceCard,
  WhatsappCTA,
  EmphasisText,
} from "./vsl/overlays";

const CAPTIONS = captionsData as Caption[];

// Video fuente: 1920x1080 · 30fps · 126.67s
export const VSL_VENTA_FPS = 30;
export const VSL_VENTA_DURATION = Math.round(126.67 * VSL_VENTA_FPS);

const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;

// ── Coreografía de zoom (timeline verificado) ──────────────────
// Push-ins lentos (≤1.05) que dan sensación multicam. Las discontinuidades
// entre tramos contiguos (p. ej. 1.03→1.045 en 38s) son CORTES secos a propósito;
// los tramos con easing son transiciones suaves (pull-out del reveal, etc.).
// [from, to, escalaInicio, escalaFin, suavizar]
const ZOOM: [number, number, number, number, boolean][] = [
  [0, 20.61, 1.0, 1.035, true], // HOOK: push-in lentísimo
  [20.61, 38, 1.0, 1.03, true], // corte → honestidad (push suave)
  [38, 50.82, 1.045, 1.05, false], // corte → agitación (más cerrado)
  [50.82, 51.73, 1.05, 1.0, true], // PULL-OUT al revelar el producto
  [51.73, 80.14, 1.0, 1.0, false], // STACK de valor: plano fijo
  [80.14, 88.5, 1.04, 1.05, false], // corte → urgencia
  [88.5, 89.3, 1.05, 1.0, true], // pull-out suave → garantía
  [89.3, 108, 1.0, 1.0, false], // GARANTÍA: plano fijo, abierto
  [108, 118, 1.0, 1.035, true], // PRECIO: push-in al anclar la cifra
  [118, 119.6, 1.035, 1.02, true], // asentar antes del CTA
  [119.6, 126.67, 1.02, 1.045, true], // CTA: push cálido y cercano
];

const vslZoom = (t: number): number => {
  for (const [a, b, s0, s1, ease] of ZOOM) {
    if (t < b)
      return interpolate(t, [a, b], [s0, s1], ease ? { ...clamp, easing: EXPO } : clamp);
  }
  return 1.045;
};

export const VslVentaVideo: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const t = frame / fps;
  const zoom = vslZoom(t);

  return (
    <AbsoluteFill style={{ backgroundColor: "#000" }}>
      {/* ── Video base (con su audio) + zoom coreografiado ── */}
      <AbsoluteFill style={{ overflow: "hidden" }}>
        <Video
          src={staticFile("vsl-venta.mp4")}
          style={{
            width: "100%",
            height: "100%",
            transform: `scale(${zoom})`,
            transformOrigin: "50% 34%",
          }}
        />
      </AbsoluteFill>

      {/* Scrim superior sutil para legibilidad de badges/lower-third */}
      <AbsoluteFill
        style={{
          background:
            "linear-gradient(180deg, rgba(0,0,0,0.32) 0%, rgba(0,0,0,0) 26%)",
          pointerEvents: "none",
        }}
      />

      {/* ── Overlays de momento (un elemento a la vez, espaciados) ── */}

      {/* 0:05 · Lower-third de marca (apertura) */}
      <BrandLowerThird
        t={t}
        show={5}
        hide={8}
        name="Lina Toro"
        sub="Jabonería artesanal"
      />

      {/* 0:20 · Badge de honestidad (ancla de confianza) */}
      <TopBadge t={t} show={20.4} hide={25.2} text="Voy a ser sincera" variant="sage" />

      {/* 0:40 · Énfasis del dolor real: no sabes venderlos */}
      <EmphasisText
        t={t}
        show={40.6}
        hide={45.2}
        text="Pero no sabes venderlos"
        highlight="venderlos"
        side="right"
      />

      {/* 0:51 · REVEAL del producto (hero) */}
      <TitleReveal
        t={t}
        show={50.7}
        hide={57}
        eyebrow="El método completo"
        title="La Ruta Jabonera"
        tagline="7 días para crear tu negocio"
      />

      {/* 1:01–1:19 · Stack de valor acumulativo (un solo elemento que crece) */}
      <ValueStack
        t={t}
        show={61}
        hide={79.6}
        title="Lo que recibes"
        items={[
          { at: 61.3, label: "Paso a paso completo, sin guardarme nada" },
          { at: 65.0, label: "Calculadora para tu precio justo" },
          { at: 69.1, label: "Clase final EN VIVO: cómo venderlos" },
          { at: 75.4, label: "Kit de etiquetas listas para usar", bonus: true },
        ]}
      />

      {/* 1:20 · Urgencia: fecha de inicio */}
      <TopBadge
        t={t}
        show={80}
        hide={83}
        text="Empezamos lunes 29"
        icon="★"
        variant="gold"
      />

      {/* 1:24 · Bonos por decidir primero */}
      <EmphasisText
        t={t}
        show={84.2}
        hide={88}
        text="Bonos para quienes deciden primero"
        highlight="Bonos"
        side="left"
      />

      {/* 1:38 · Garantía / riesgo cero */}
      <TopBadge
        t={t}
        show={98.3}
        hide={100.6}
        text="Garantía total · Riesgo cero"
        icon="🛡️"
        variant="sage"
      />

      {/* 1:50 · Tarjeta de precio (climax de valor) */}
      <PriceCard
        t={t}
        show={110.3}
        hide={116.4}
        eyebrow="Tu inversión hoy"
        price="$29 USD"
        alt="≈ 100.000 COP"
        tagline="Es una ganga"
      />

      {/* 2:00 · CTA WhatsApp (flecha hacia el botón de la página) */}
      <WhatsappCTA
        t={t}
        show={119.6}
        hide={126.67}
        text="Escríbenos por WhatsApp"
        sub="El botón está aquí abajo · Te veo dentro"
      />

      {/* ── Subtítulos quemados palabra-por-palabra (siempre) ── */}
      <VslCaptions captions={CAPTIONS} t={t} />
    </AbsoluteFill>
  );
};
