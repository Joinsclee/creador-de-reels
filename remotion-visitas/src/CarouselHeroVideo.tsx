import {
  AbsoluteFill,
  staticFile,
  useCurrentFrame,
  useVideoConfig,
  interpolate,
  Easing,
} from "remotion";
import { Video } from "@remotion/media";
import { loadFont as loadCormorant } from "@remotion/google-fonts/CormorantGaramond";
import { loadFont as loadLora } from "@remotion/google-fonts/Lora";
import { loadFont as loadCormorantSC } from "@remotion/google-fonts/CormorantSC";

const { fontFamily: cormorant } = loadCormorant("normal", { weights: ["400", "500", "600"] });
loadCormorant("italic", { weights: ["400", "500"] });
const { fontFamily: lora } = loadLora("normal", { weights: ["400", "500"] });
const { fontFamily: csc } = loadCormorantSC("normal", { weights: ["600"] });

const C = {
  cream: "#F5EFE6",
  gold: "#B8943E",
  sageLight: "#DCE2CB",
};

// subrayado ondulado dorado (igual que en los slides estáticos)
const UL =
  "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 120 10' preserveAspectRatio='none'%3E%3Cpath d='M2 6 Q 30 1 60 5 T 118 5' fill='none' stroke='%23E7C15C' stroke-width='4'/%3E%3C/svg%3E";

export type Seg = { t: string; hl?: boolean; em?: boolean };
export type CarouselHeroProps = { video: string; tag: string; hook: Seg[]; size: number };

export const CAROUSEL_HERO_DURATION = 240; // 8s
export const CAROUSEL_HERO_FPS = 30;

export const CAROUSEL_HERO_CONFIGS = {
  postre: {
    video: "postre.mp4",
    tag: "Jabón cheesecake · Frutos rojos",
    size: 84,
    hook: [{ t: "Esto no se come. " }, { t: "Es un jabón.", em: true }],
  },
  cromo: {
    video: "cromo.mp4",
    tag: "Jabón Susurro del Sol · Atardecer",
    size: 76,
    hook: [
      { t: "Hay un jabón que te cambia el ánimo " },
      { t: "en la ducha.", hl: true },
    ],
  },
} satisfies Record<string, CarouselHeroProps>;

export const CarouselHeroVideo = ({ video, tag, hook, size }: CarouselHeroProps) => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  const t = frame / fps;

  const ease = (start: number, dur: number) =>
    interpolate(t, [start, start + dur], [0, 1], {
      extrapolateLeft: "clamp",
      extrapolateRight: "clamp",
      easing: Easing.out(Easing.cubic),
    });
  const up = (p: number, px = 22) => (1 - p) * px;

  const gradP = ease(0.0, 0.7);
  const tagP = ease(0.3, 0.6);
  const ornP = ease(0.55, 0.5);
  const hookP = ease(0.7, 0.75);
  const swipeP = ease(1.15, 0.6);
  const footP = ease(0.35, 0.6);
  const scale = interpolate(frame, [0, durationInFrames], [1.05, 1.13]);

  return (
    <AbsoluteFill style={{ backgroundColor: "#1a1610" }}>
      <AbsoluteFill style={{ overflow: "hidden" }}>
        <Video
          src={staticFile(video)}
          style={{
            position: "absolute",
            left: 0,
            top: -285,
            width: 1080,
            height: 1920,
            objectFit: "cover",
            transform: `scale(${scale})`,
            transformOrigin: "center center",
          }}
        />
      </AbsoluteFill>

      <AbsoluteFill
        style={{
          opacity: gradP,
          background:
            "linear-gradient(to bottom, rgba(22,20,16,.45) 0%, rgba(22,20,16,.14) 22%, rgba(22,20,16,0) 44%, rgba(22,20,16,.5) 68%, rgba(22,20,16,.92) 100%)",
        }}
      />

      <div
        style={{
          position: "absolute",
          top: 92,
          left: 96,
          display: "flex",
          alignItems: "center",
          gap: 16,
          opacity: tagP,
          fontFamily: csc,
          textTransform: "uppercase",
          letterSpacing: "0.14em",
          fontSize: 32,
          fontWeight: 600,
          color: C.cream,
        }}
      >
        <span style={{ width: 46, height: 2, background: C.gold, display: "inline-block" }} />
        {tag}
      </div>

      <div
        style={{
          position: "absolute",
          left: 96,
          right: 96,
          bottom: 150,
          display: "flex",
          flexDirection: "column",
          gap: 26,
        }}
      >
        <div
          style={{
            opacity: ornP,
            transform: `translateY(${up(ornP, 14)}px)`,
            color: C.gold,
            letterSpacing: "0.4em",
            fontSize: 30,
            fontFamily: lora,
          }}
        >
          ✦ · ✦ · ✦
        </div>
        <div
          style={{
            opacity: hookP,
            transform: `translateY(${up(hookP)}px)`,
            fontFamily: cormorant,
            fontWeight: 400,
            fontSize: size,
            lineHeight: 1.06,
            color: C.cream,
            textShadow: "0 2px 22px rgba(0,0,0,.6)",
          }}
        >
          {hook.map((s, i) =>
            s.hl ? (
              <span
                key={i}
                style={{
                  backgroundImage: `url("${UL}")`,
                  backgroundRepeat: "no-repeat",
                  backgroundPosition: "left bottom",
                  backgroundSize: "100% 0.34em",
                  paddingBottom: "0.14em",
                }}
              >
                {s.t}
              </span>
            ) : s.em ? (
              <span key={i} style={{ fontFamily: cormorant, fontStyle: "italic" }}>
                {s.t}
              </span>
            ) : (
              <span key={i}>{s.t}</span>
            )
          )}
        </div>
        <div
          style={{
            opacity: swipeP,
            transform: `translateY(${up(swipeP, 12)}px)`,
            fontFamily: cormorant,
            fontStyle: "italic",
            fontSize: 36,
            color: C.sageLight,
          }}
        >
          Desliza →
        </div>
      </div>

      <div
        style={{
          position: "absolute",
          bottom: 64,
          left: 96,
          opacity: footP,
          fontFamily: csc,
          textTransform: "uppercase",
          letterSpacing: "0.18em",
          fontSize: 24,
          fontWeight: 600,
          color: C.cream,
          display: "flex",
          alignItems: "center",
          gap: 12,
        }}
      >
        <span style={{ color: C.gold, fontFamily: lora }}>✦</span> SAVIAS
      </div>
    </AbsoluteFill>
  );
};
