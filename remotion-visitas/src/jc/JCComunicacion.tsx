import { AbsoluteFill, staticFile, useCurrentFrame, useVideoConfig, interpolate } from "remotion";
import { Video } from "@remotion/media";
import rawData from "./comunicacion-data.json";
import type { JCData } from "./types";
import { JAKARTA } from "./fonts";
import { KineticCaptions, findActiveLine } from "./KineticCaptions";
import { DotsGlow } from "./DotsGlow";
import { Sticker } from "./Sticker";
import { CTABanner } from "./CTABanner";
import { ComunicacionIntroCards, inComIntroCard } from "./com/ComunicacionIntroCards";
import { ChipList } from "./com/ChipList";
import { TriangleGraphic } from "./com/TriangleGraphic";
import { FlywheelCLEE } from "./com/FlywheelCLEE";
import { HoursMeter } from "./com/HoursMeter";
import { PainGainClaim } from "./com/PainGainClaim";
import { CommentCta } from "./com/CommentCta";

const DATA = rawData as JCData;

// Video fuente: 1920x1080 · 30fps · 811.98s (explainer de pizarra, toma continua)
export const JC_COM_FPS = 30;
export const JC_COM_DURATION = Math.round(811.98 * JC_COM_FPS);

const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;

// ── Zoom multicam: push-in a la cara / reencuadre a la pizarra / wide ──
// Cristhian está a la DERECHA del cuadro; la pizarra ocupa el centro-izquierda.
const ORIGIN = { face: "60% 34%", whiteboard: "42% 44%", wide: "50% 40%" } as const;
type Target = keyof typeof ORIGIN;

// [from, to, scaleFrom, scaleTo, target]
const ZOOM: [number, number, number, number, Target][] = [
  [0, 4.5, 1, 1.045, "face"],
  [7, 9, 1, 1, "wide"],
  [9, 13.4, 1, 1.04, "whiteboard"],
  [19.7, 23.4, 1, 1.045, "face"],
  [23.5, 42, 1.04, 1.04, "whiteboard"],
  [43, 54, 1, 1.035, "face"],
  [80, 101, 1.03, 1.03, "whiteboard"],
  [110.5, 124, 1, 1.045, "face"],
  [150.2, 166, 1, 1.05, "face"],
  [180, 192, 1, 1.04, "face"],
  [228.3, 238, 1, 1.04, "face"],
  [238, 256, 1.03, 1.03, "whiteboard"],
  [316, 330, 1, 1.04, "whiteboard"],
  [353.5, 373, 1, 1.05, "face"],
  [378, 395, 1, 1.035, "whiteboard"],
  [473, 485, 1, 1.045, "face"],
  [497, 508, 1, 1.04, "face"],
  [527, 556, 1, 1.035, "whiteboard"],
  [557.5, 575, 1, 1.05, "face"],
  [592, 605, 1, 1.04, "whiteboard"],
  [670, 682, 1, 1.04, "face"],
  [712, 724, 1, 1.04, "face"],
  [763, 805, 1, 1.05, "face"],
  [805, 811.9, 1.05, 1.06, "face"],
];

const zoomAt = (t: number): { scale: number; origin: string } => {
  for (const [a, b, s0, s1, tg] of ZOOM) {
    if (t >= a && t < b) return { scale: interpolate(t, [a, b], [s0, s1], clamp), origin: ORIGIN[tg] };
  }
  return { scale: 1, origin: ORIGIN.wide };
};

// ── Schedules de overlays ──
const STICKERS: { at: number; dur: number; text: string; sub?: string }[] = [
  { at: 23.5, dur: 7, text: "El Triángulo de los Negocios", sub: "Producto · Ventas · Audiencia" },
  { at: 80.2, dur: 6.5, text: "El Volante CLEE", sub: "Crear · Lanzar · Eficientar · Escalar" },
  { at: 110.7, dur: 6, text: "Paso 1 · ATRAER", sub: "Mercado amplio del dinero" },
  { at: 150.4, dur: 5.5, text: "Paso 2 · EDUCAR", sub: "7 horas contigo = confianza" },
  { at: 228.5, dur: 5.5, text: "Paso 3 · INVITAR", sub: "Agenda una llamada" },
  { at: 353.7, dur: 6, text: "Paso 4 · CONVERTIR", sub: "Transformación → Resultados" },
  { at: 378.1, dur: 6, text: "Casos de Éxito = el volante gira" },
  { at: 473.3, dur: 3, text: "Marca Personal OMNICANAL" },
  { at: 508.3, dur: 5.5, text: "Series de Contenido", sub: "6 vídeos de una temática" },
];

const CHIP_GROUPS: {
  id: string; show: number; hide: number; title: string; numbered?: boolean;
  side?: "left" | "right";
  items: { at: number; label: string; icon?: string }[];
}[] = [
  {
    id: "canales", show: 238.1, hide: 256, title: "DÓNDE MONTAR LA AUTORIDAD",
    items: [
      { at: 238.1, label: "YouTube", icon: "▶️" },
      { at: 243, label: "Landing + recurso", icon: "🧲" },
      { at: 250.4, label: "Comunidad Skool / GHL", icon: "👥" },
      { at: 253, label: "WhatsApp", icon: "💬" },
    ],
  },
  {
    id: "productos", show: 316.2, hide: 331, title: "TIPOS DE PRODUCTO", numbered: false,
    items: [
      { at: 316.2, label: "DIY · hazlo tú", icon: "🧑‍💻" },
      { at: 320, label: "DWY · hecho contigo", icon: "🤝" },
      { at: 323.5, label: "DFY · llave en mano", icon: "🔑" },
    ],
  },
  {
    id: "omnicanal", show: 476.4, hide: 499, title: "OMNICANAL",
    items: [
      { at: 476.4, label: "Instagram", icon: "📸" },
      { at: 480, label: "TikTok", icon: "🎵" },
      { at: 484, label: "LinkedIn", icon: "💼" },
      { at: 497.2, label: "YouTube · PILAR", icon: "▶️" },
    ],
  },
  {
    id: "3ctas", show: 592, hide: 682, title: "EL CTA EN 3", side: "right",
    items: [
      { at: 598.9, label: "Mini aplicación (lead magnet)", icon: "📱" },
      { at: 630, label: "Comunidad Skool", icon: "👥" },
      { at: 668, label: "Agendar llamada", icon: "📞" },
    ],
  },
];

const COMMENT_CTAS: { at: number; dur: number; label: string }[] = [
  { at: 189.1, dur: 4.5, label: "Comenta y te explico el MOVIMIENTO" },
  { at: 546.1, dur: 5, label: "Comenta la palabra y te envío el vídeo" },
  { at: 714, dur: 4.5, label: "Comenta y te explico el EMBUDO" },
];

const CLEE_ITEMS = [
  { at: 86.3, letter: "C", word: "Crear" },
  { at: 89.1, letter: "L", word: "Lanzar" },
  { at: 92.2, letter: "E", word: "Eficientar" },
  { at: 99.8, letter: "E", word: "Escalar" },
];

export const JCComunicacion: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const t = frame / fps;
  const { scale, origin } = zoomAt(t);

  const isIntro = t < 20;
  const introLine = isIntro && !inComIntroCard(t) ? findActiveLine(DATA.introLines, t) : null;
  const activeMoment = DATA.moments.find((m) => t >= m.from - 0.2 && t < m.to + 0.2);

  return (
    <AbsoluteFill style={{ backgroundColor: "#000", fontFamily: JAKARTA }}>
      {/* ── Video base con zoom multicam ── */}
      <AbsoluteFill style={{ overflow: "hidden" }}>
        <Video
          src={staticFile("jc-comunicacion-h264.mp4")}
          style={{ width: "100%", height: "100%", transform: `scale(${scale})`, transformOrigin: origin }}
        />
      </AbsoluteFill>

      {/* ── INTRO: glow + cards + captions kinéticos + nombre ── */}
      {isIntro ? <DotsGlow t={t} /> : null}
      <ComunicacionIntroCards t={t} />
      {introLine ? <KineticCaptions lines={DATA.introLines} t={t} variant="intro" /> : null}
      <Sticker
        t={t}
        show={7.2}
        hide={11}
        text="CRISTHIAN FONSECA"
        sub="Marca Personal · JoinsClee"
        position={{ left: 120, bottom: 130 }}
        rotate={-2.5}
      />

      {/* ── Diagramas limpios (reemplazan la pizarra ilegible) ── */}
      <TriangleGraphic
        t={t}
        show={24.5}
        hide={42}
        side="left"
        highlightIdx={2}
        vertices={[
          { at: 29.1, letter: "P", label: "Producto" },
          { at: 31.3, letter: "V", label: "Ventas" },
          { at: 34.0, letter: "A", label: "Audiencia", sub: "tiene problemas" },
        ]}
      />
      <FlywheelCLEE t={t} show={81} hide={101} side="left" items={CLEE_ITEMS} spinSpeed={14} />
      <HoursMeter t={t} show={156} hide={166} confianzaAt={163.2} side="left" />
      <FlywheelCLEE
        t={t}
        show={378}
        hide={395}
        side="left"
        spinSpeed={130}
        glow
        items={CLEE_ITEMS.map((it) => ({ ...it, at: 378 }))}
      />
      <PainGainClaim t={t} show={562} hide={575} />

      {/* ── Stickers de sección ── */}
      {STICKERS.map((s, i) => (
        <Sticker
          key={i}
          t={t}
          show={s.at}
          hide={s.at + s.dur}
          text={s.text}
          sub={s.sub}
          position={{ left: 0, right: 0, top: 104, marginInline: "auto", width: "fit-content" }}
        />
      ))}

      {/* ── Listas (chips) ── */}
      {CHIP_GROUPS.map((g) => (
        <ChipList key={g.id} t={t} show={g.show} hide={g.hide} title={g.title} items={g.items} numbered={g.numbered ?? true} side={g.side ?? "left"} />
      ))}

      {/* ── Captions kinéticos puntuales del cuerpo ── */}
      {activeMoment ? <KineticCaptions lines={activeMoment.lines} t={t} variant="overlay" /> : null}

      {/* ── CTAs de comentario ── */}
      {COMMENT_CTAS.map((c, i) => (
        <CommentCta key={i} t={t} show={c.at} hide={c.at + c.dur} label={c.label} />
      ))}

      {/* ── CTA final ── */}
      <CTABanner t={t} show={763} hide={811.9} text="AGENDA TU LLAMADA" big />
    </AbsoluteFill>
  );
};
