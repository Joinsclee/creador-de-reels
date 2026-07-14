import {
  AbsoluteFill,
  Sequence,
  staticFile,
  useCurrentFrame,
  useVideoConfig,
  interpolate,
} from "remotion";
import { Video } from "@remotion/media";
import rawData from "./jc-data.json";
import type { JCData } from "./types";
import { JAKARTA } from "./fonts";
import { KineticCaptions, findActiveLine } from "./KineticCaptions";
import { DotsGlow } from "./DotsGlow";
import { Sticker } from "./Sticker";
import { LeverChips, LEVER_SHOW, LEVER_HIDE } from "./LeverChips";
import { QuoteCard, QUOTE_SHOW, QUOTE_HIDE } from "./QuoteCard";
import { CTABanner } from "./CTABanner";
import { IntroCards, inIntroCard } from "./IntroCards";
import { CtaChips } from "./CtaChips";

const DATA = rawData as JCData;

// Duración real del video fuente: 666.31s
export const JC_MARCA_PERSONAL_DURATION = Math.round(666.31 * 30);

// Corte talking head → screencast de Miro en el video original
const CUT = 44.6;

const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;

// Stickers de sección (estilo "Semana 3" del video de referencia)
const STICKERS: { at: number; text: string; sub?: string }[] = [
  { at: 45.4, text: "Comunicación & Marca Personal" },
  { at: 63.8, text: "Punto Cero → Tu Buyer Persona" },
  { at: 151.0, text: "Investigación", sub: "Competencia · Referentes · Encuestas" },
  { at: 251.0, text: "El Triángulo de los Negocios" },
  { at: 322.5, text: "La Ley 4 · 7 · 11", sub: "7 horas contigo antes de comprar" },
  { at: 450.0, text: "El Poder del Apalancamiento" },
  { at: 579.5, text: "Marca Personal = La Historia que Cuentas" },
];
const STICKER_SECS = 7.5;

// CTAs de "agenda tu consultoría"
const CTAS: { show: number; hide: number; text: string; big?: boolean }[] = [
  { show: 384.0, hide: 399.4, text: "Agenda tu consultoría" },
  { show: 549.0, hide: 560.2, text: "Agenda tu consultoría" },
  { show: 659.3, hide: 666.2, text: "AGENDA TU LLAMADA", big: true },
];

export const JCMarcaPersonal = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const t = frame / fps;

  // Ventana de <Sequence> (en frames) a partir de segundos. El margen es
  // deliberadamente generoso: cada overlay define sus bordes exactos de
  // entrada/salida con su propia lógica de `t`; la Sequence solo controla el
  // montaje (perf) y crea una pista visible en el timeline del Studio.
  const win = (fromSec: number, toSec: number) => ({
    from: Math.floor(fromSec * fps),
    durationInFrames: Math.ceil((toSec - fromSec) * fps) + 2,
  });

  const isIntro = t < CUT;

  // Punch-ins de la intro: escala alternada por línea activa (corte seco,
  // como los punch-ins del video de referencia)
  let videoScale = 1;
  if (isIntro) {
    const line = findActiveLine(DATA.introLines, t);
    if (line) {
      const idx = DATA.introLines.indexOf(line);
      videoScale = idx % 2 === 1 ? 1.045 : 1;
    }
  }

  // Flash blanco en la transición intro → screencast
  const flash = interpolate(t, [44.42, 44.6, 44.88], [0, 0.92, 0], clamp);

  const activeMoment = DATA.moments.find((m) => t >= m.from - 0.2 && t < m.to + 0.2);

  return (
    <AbsoluteFill style={{ backgroundColor: "#000", fontFamily: JAKARTA }}>
      <AbsoluteFill
        style={{
          transform: `scale(${videoScale})`,
          transformOrigin: "50% 38%",
        }}
      >
        <Video
          src={staticFile("jc-marca-personal.mp4")}
          style={{ width: "100%", height: "100%" }}
        />
      </AbsoluteFill>

      {isIntro ? (
        <>
          {!inIntroCard(t) ? (
            <>
              <DotsGlow t={t} />
              <KineticCaptions lines={DATA.introLines} t={t} variant="intro" />
            </>
          ) : null}
          <IntroCards t={t} />
          <CtaChips t={t} />
          <Sequence {...win(26.3, 31.6 + 0.4)} layout="none">
            <Sticker
              t={t}
              show={26.3}
              hide={31.6}
              text="CRISTHIAN FONSECA"
              sub="Estratega · Marcas Personales"
              position={{ left: 120, bottom: 130 }}
              rotate={-2.5}
            />
          </Sequence>
        </>
      ) : (
        <>
          {STICKERS.map((s, i) => (
            <Sequence key={i} {...win(s.at, s.at + STICKER_SECS + 0.4)} layout="none">
              <Sticker
                t={t}
                show={s.at}
                hide={s.at + STICKER_SECS}
                text={s.text}
                sub={s.sub}
                position={{ left: 0, right: 0, top: 104, marginInline: "auto", width: "fit-content" }}
              />
            </Sequence>
          ))}

          {activeMoment ? (
            <KineticCaptions lines={activeMoment.lines} t={t} variant="overlay" />
          ) : null}

          <Sequence {...win(LEVER_SHOW, LEVER_HIDE + 0.4)} layout="none">
            <LeverChips t={t} />
          </Sequence>

          <Sequence {...win(QUOTE_SHOW, QUOTE_HIDE)} layout="none">
            <QuoteCard t={t} words={DATA.quoteWords} />
          </Sequence>

          {CTAS.map((c, i) => (
            <Sequence key={i} {...win(c.show, c.hide)} layout="none">
              <CTABanner
                t={t}
                show={c.show}
                hide={c.hide}
                text={c.text}
                big={c.big}
              />
            </Sequence>
          ))}
        </>
      )}

      {flash > 0 ? (
        <AbsoluteFill style={{ background: "#fff", opacity: flash }} />
      ) : null}
    </AbsoluteFill>
  );
};
