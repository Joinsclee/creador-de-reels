import { AbsoluteFill, Sequence, interpolate, staticFile, useVideoConfig } from "remotion";
import { Video } from "@remotion/media";
import { JAKARTA, SERIF } from "./fonts";
import { JC } from "./theme";
import { Asterisk } from "./Asterisk";
import { PixelRobot } from "./PixelRobot";

const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;

const CORAL = "#D9826B";
const CREAM_BG = "#F7F1E4";

// Ventanas de las title cards de la intro (alineadas a palabras del audio)
export const CARD_A = { show: 4.52, hide: 7.0 };
export const CARD_B = { show: 13.45, hide: 16.58 };
export const CARD_C = { show: 16.42, hide: 19.68 };

export const inIntroCard = (t: number) =>
  (t >= CARD_A.show && t < CARD_A.hide) ||
  (t >= CARD_B.show && t < CARD_B.hide) ||
  (t >= CARD_C.show && t < CARD_C.hide);

type TimedWord = { t: string; at: number };

// Palabras que van apareciendo conforme se dicen (acumulativas, como en las
// title cards del video de referencia)
const Accumulate: React.FC<{
  words: TimedWord[];
  t: number;
  style: React.CSSProperties;
  shownColor: string;
  popColor?: string;
}> = ({ words, t, style, shownColor, popColor }) => (
  <div style={{ display: "flex", flexWrap: "wrap", justifyContent: "center", columnGap: "0.28em", rowGap: 6, ...style }}>
    {words.map((w, i) => {
      const visible = t >= w.at;
      if (!visible) return null;
      const pop = interpolate(t - w.at, [0, 0.12], [0.86, 1], clamp);
      const isLast = i === words.length - 1 || t < (words[i + 1]?.at ?? Infinity);
      return (
        <span
          key={i}
          style={{
            display: "inline-block",
            transform: `scale(${pop})`,
            transformOrigin: "center bottom",
            color: isLast && popColor ? popColor : shownColor,
          }}
        >
          {w.t}
        </span>
      );
    })}
  </div>
);

// Wrapper: entrada con focus-pull (blur→nítido) y salida desenfocándose,
// como las transiciones de las cards del video de referencia.
const CardShell: React.FC<{
  t: number;
  show: number;
  hide: number;
  background: string;
  children: React.ReactNode;
}> = ({ t, show, hide, background, children }) => {
  if (t < show || t > hide + 0.05) return null;
  const inBlur = interpolate(t - show, [0, 0.22], [14, 0], clamp);
  const outBlur = interpolate(t, [hide - 0.28, hide], [0, 16], clamp);
  const opacity = Math.min(
    interpolate(t - show, [0, 0.12], [0, 1], clamp),
    interpolate(t, [hide - 0.16, hide + 0.04], [1, 0], clamp)
  );
  const scale = interpolate(t - show, [0, 0.25], [1.05, 1], clamp);
  return (
    <AbsoluteFill style={{ background, opacity }}>
      <AbsoluteFill
        style={{
          filter: `blur(${Math.max(inBlur, outBlur)}px)`,
          transform: `scale(${scale})`,
          justifyContent: "center",
          alignItems: "center",
        }}
      >
        {children}
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

const GoldCorners: React.FC = () => (
  <>
    <div
      style={{
        position: "absolute",
        width: 900,
        height: 700,
        left: -300,
        bottom: -360,
        background: "radial-gradient(circle, rgba(242,194,75,0.4) 0%, transparent 62%)",
      }}
    />
    <div
      style={{
        position: "absolute",
        width: 800,
        height: 640,
        right: -260,
        top: -320,
        background: "radial-gradient(circle, rgba(245,158,11,0.28) 0%, transparent 60%)",
      }}
    />
  </>
);

// Card A — "la IA no tiene historia, tú sí." con robots pixel coral
const ROW_A1: TimedWord[] = [
  { t: "Piensa", at: 4.55 },
  { t: "una", at: 4.7 },
  { t: "cosa:", at: 4.8 },
  { t: "la", at: 4.95 },
  { t: "inteligencia", at: 5.05 },
  { t: "artificial", at: 5.4 },
];
const ROW_A2: TimedWord[] = [
  { t: "no", at: 5.7 },
  { t: "tiene", at: 5.8 },
  { t: "historia,", at: 5.95 },
  { t: "tú", at: 6.3 },
  { t: "sí.", at: 6.45 },
];

const CardRobots: React.FC<{ t: number }> = ({ t }) => {
  const band = interpolate(t, [5.75, 6.1], [0, 1], clamp);
  return (
    <CardShell t={t} show={CARD_A.show} hide={CARD_A.hide} background={CREAM_BG}>
      <GoldCorners />
      <PixelRobot t={t} appear={4.62} size={150} style={{ left: 110, top: 100 }} />
      <PixelRobot t={t} appear={4.78} size={120} flip style={{ right: 130, top: 130 }} />
      <PixelRobot t={t} appear={4.94} size={135} flip style={{ left: 150, bottom: 120 }} />
      <PixelRobot t={t} appear={5.1} size={165} style={{ right: 110, bottom: 95 }} />
      <div style={{ maxWidth: 1180, textAlign: "center" }}>
        <Accumulate
          words={ROW_A1}
          t={t}
          shownColor={JC.ink}
          style={{
            fontFamily: JAKARTA,
            fontWeight: 800,
            fontSize: 64,
            lineHeight: 1.15,
            letterSpacing: "-0.015em",
          }}
        />
        <div
          style={{
            position: "relative",
            display: "inline-block",
            marginTop: 18,
            padding: "10px 38px 16px",
          }}
        >
          <div
            style={{
              position: "absolute",
              inset: 0,
              background: JC.gold,
              borderRadius: 14,
              transform: `scaleX(${band})`,
              transformOrigin: "left center",
            }}
          />
          <Accumulate
            words={ROW_A2}
            t={t}
            shownColor={JC.ink}
            style={{
              position: "relative",
              fontFamily: SERIF,
              fontStyle: "italic",
              fontSize: 88,
              lineHeight: 1.1,
            }}
          />
        </div>
      </div>
    </CardShell>
  );
};

// Card B — mock de tarjeta de YouTube sobre fondo oscuro con puntos dorados
const ROW_B: TimedWord[] = [
  { t: "te", at: 13.55 },
  { t: "lo", at: 13.62 },
  { t: "he", at: 13.7 },
  { t: "puesto", at: 13.8 },
  { t: "aquí", at: 14.1 },
  { t: "en", at: 14.3 },
  { t: "YouTube", at: 14.4 },
  { t: "en", at: 14.8 },
  { t: "abierto", at: 14.9 },
];

const CardYouTube: React.FC<{ t: number }> = ({ t }) => {
  const { fps } = useVideoConfig();
  const cardPop = interpolate(t, [14.35, 14.6], [0, 1], clamp);
  const drift = Math.sin(t * 0.6) * 8;
  const progress = interpolate(t, [CARD_B.show, CARD_B.hide], [0, 1], clamp);
  return (
    <CardShell t={t} show={CARD_B.show} hide={CARD_B.hide} background="#0F0F12">
      <div
        style={{
          position: "absolute",
          inset: 0,
          backgroundImage:
            "radial-gradient(circle, rgba(242,194,75,0.55) 1.3px, transparent 1.4px)",
          backgroundSize: "30px 30px",
          backgroundPosition: `${drift}px 0px`,
          opacity: 0.22,
        }}
      />
      <div
        style={{
          position: "absolute",
          width: 1000,
          height: 800,
          left: "50%",
          top: "50%",
          transform: "translate(-50%, -50%)",
          background: "radial-gradient(circle, rgba(245,158,11,0.16) 0%, transparent 65%)",
        }}
      />
      <div
        style={{
          opacity: cardPop,
          transform: `scale(${0.9 + cardPop * 0.1}) rotate(-1.5deg)`,
          background: "#1A1A1F",
          border: "1px solid rgba(255,255,255,0.12)",
          borderRadius: 24,
          padding: "30px 40px",
          width: 1080,
          boxShadow: "0 40px 110px -28px rgba(0,0,0,0.85)",
          display: "flex",
          alignItems: "center",
          gap: 36,
        }}
      >
        <div
          style={{
            position: "relative",
            width: 440,
            height: 248,
            borderRadius: 18,
            overflow: "hidden",
            flexShrink: 0,
            background: "#000",
            boxShadow: "0 12px 36px -10px rgba(0,0,0,0.7)",
          }}
        >
          {/* Extracto real del video anterior reproduciéndose (loom del esquema) */}
          <Sequence from={Math.round(CARD_B.show * fps)} layout="none">
            <Video
              src={staticFile("jc-prev-clip.mp4")}
              muted
              style={{
                position: "absolute",
                inset: 0,
                width: "100%",
                height: "100%",
                objectFit: "cover",
              }}
            />
          </Sequence>
          {/* barra de progreso roja estilo YouTube */}
          <div
            style={{
              position: "absolute",
              left: 0,
              right: 0,
              bottom: 0,
              height: 6,
              background: "rgba(255,255,255,0.28)",
            }}
          >
            <div style={{ height: "100%", width: `${progress * 100}%`, background: "#FF0033" }} />
          </div>
          {/* badge "EN VIVO"-style de marca YouTube */}
          <div
            style={{
              position: "absolute",
              top: 12,
              left: 12,
              display: "flex",
              alignItems: "center",
              gap: 7,
              background: "rgba(0,0,0,0.62)",
              borderRadius: 8,
              padding: "5px 11px",
              fontFamily: JAKARTA,
            }}
          >
            <div
              style={{
                width: 22,
                height: 16,
                borderRadius: 5,
                background: "#FF0033",
                display: "flex",
                alignItems: "center",
                justifyContent: "center",
              }}
            >
              <div
                style={{
                  width: 0,
                  height: 0,
                  borderTop: "4px solid transparent",
                  borderBottom: "4px solid transparent",
                  borderLeft: "7px solid #fff",
                  marginLeft: 1,
                }}
              />
            </div>
            <span style={{ color: "#fff", fontWeight: 700, fontSize: 15, letterSpacing: "0.02em" }}>
              YouTube
            </span>
          </div>
        </div>
        <div style={{ fontFamily: JAKARTA }}>
          <div style={{ fontWeight: 800, fontSize: 40, color: "#F1F1F1", lineHeight: 1.22 }}>
            Deja de usar IA solo para crear contenido
          </div>
          <div style={{ fontWeight: 600, fontSize: 24, color: "rgba(241,241,241,0.6)", marginTop: 12 }}>
            Cristhian Fonseca · YouTube
          </div>
        </div>
      </div>
      <Accumulate
        words={ROW_B}
        t={t}
        shownColor={JC.cream}
        popColor={JC.gold}
        style={{
          position: "absolute",
          left: 0,
          right: 0,
          bottom: 150,
          fontFamily: JAKARTA,
          fontWeight: 800,
          fontSize: 56,
          letterSpacing: "-0.015em",
          textShadow: "0 3px 12px rgba(0,0,0,0.7)",
        }}
      />
    </CardShell>
  );
};

// Card C — fondo crema con asteriscos coral dibujados a mano
const ROW_C1: TimedWord[] = [
  { t: "cómo", at: 17.7 },
  { t: "hacer", at: 17.95 },
  { t: "una", at: 18.1 },
  { t: "buena", at: 18.25 },
];
const ROW_C2: TimedWord[] = [
  { t: "estrategia", at: 18.45 },
  { t: "de", at: 18.8 },
  { t: "comunicación", at: 18.95 },
];

const CardEstrategia: React.FC<{ t: number }> = ({ t }) => {
  const band = interpolate(t, [18.45, 18.85], [0, 1], clamp);
  const sway = Math.sin(t * 1.1) * 5;
  const intro = interpolate(t, [16.7, 16.95], [0, 1], clamp);
  return (
    <CardShell t={t} show={CARD_C.show} hide={CARD_C.hide} background={CREAM_BG}>
      <GoldCorners />
      <Asterisk size={170} color={CORAL} style={{ left: 120, top: -40, transform: `rotate(${sway}deg)` }} />
      <Asterisk size={120} color={CORAL} style={{ right: 90, top: 160, transform: `rotate(${-sway * 1.4}deg)` }} />
      <Asterisk size={230} color={CORAL} style={{ left: 280, bottom: -70, transform: `rotate(${sway * 0.8}deg)` }} />
      <Asterisk size={95} color={CORAL} style={{ right: 230, bottom: 110, transform: `rotate(${-sway}deg)` }} />
      <div style={{ maxWidth: 1180, textAlign: "center" }}>
        <div
          style={{
            fontFamily: JAKARTA,
            fontWeight: 700,
            fontSize: 36,
            color: "rgba(7,10,19,0.55)",
            opacity: intro,
            marginBottom: 14,
          }}
        >
          para que puedas entender
        </div>
        <Accumulate
          words={ROW_C1}
          t={t}
          shownColor={JC.ink}
          style={{
            fontFamily: JAKARTA,
            fontWeight: 800,
            fontSize: 72,
            lineHeight: 1.12,
            letterSpacing: "-0.015em",
          }}
        />
        <div
          style={{
            position: "relative",
            display: "inline-block",
            marginTop: 16,
            padding: "10px 40px 16px",
          }}
        >
          <div
            style={{
              position: "absolute",
              inset: 0,
              background: JC.gold,
              borderRadius: 14,
              transform: `scaleX(${band})`,
              transformOrigin: "left center",
            }}
          />
          <Accumulate
            words={ROW_C2}
            t={t}
            shownColor={JC.ink}
            style={{
              position: "relative",
              fontFamily: SERIF,
              fontStyle: "italic",
              fontSize: 84,
              lineHeight: 1.1,
            }}
          />
        </div>
      </div>
    </CardShell>
  );
};

export const IntroCards: React.FC<{ t: number }> = ({ t }) => (
  <>
    <CardRobots t={t} />
    <CardYouTube t={t} />
    <CardEstrategia t={t} />
  </>
);
