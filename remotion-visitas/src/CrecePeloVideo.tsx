import React from "react";
import { AbsoluteFill, Sequence, staticFile, useCurrentFrame, interpolate } from "remotion";
import { Video } from "@remotion/media";
import { FONTS, SceneDurContext, EXPO } from "./crece/theme";
import {
  IntroTitle,
  IntroCaptions,
  Roadmap,
  FichaFormula,
  StepChip,
  TipSolub,
  CTACalc,
  PHCard,
  PHScale,
  PHConfirm,
  Usage,
  CTAFinal,
} from "./crece/scenes";
import { TonicoVsShampoo } from "./crece/TonicoVsShampoo";

// Video base: 1920x1080 · 30fps · 23683 frames (≈13:09)
export const CRECE_FPS = 30;
export const CRECE_DURATION = 23683;

const s = (sec: number) => Math.round(sec * CRECE_FPS);

// Acercamientos (push-ins) sobre el video base durante TODA la intro (0–35s),
// con cortes en los límites de frase para dar energía tipo multicam y un push
// lento durante el roadmap. Después se asienta a 1.0 para el resto del video.
const introZoom = (t: number) => {
  if (t >= 35) return 1;
  if (t < 4.0) return interpolate(t, [0, 4.0], [1.0, 1.03], { easing: EXPO });
  if (t < 8.7) return interpolate(t, [4.0, 8.7], [1.1, 1.12]); // corte → punch-in en el hook
  if (t < 14.5) return interpolate(t, [8.7, 14.5], [1.0, 1.04], { easing: EXPO }); // corte → abierto (título)
  if (t < 33) return interpolate(t, [14.5, 33], [1.06, 1.1], { easing: EXPO }); // push lento (roadmap)
  return interpolate(t, [33, 35], [1.0, 1.03], { easing: EXPO }); // corte → abierto y se asienta
};

// Overlay = <Sequence> posicionado por segundos (fromSec→toSec) que además
// expone su duración local a las escenas (para sus animaciones de salida).
const Ov: React.FC<{
  from: number;
  to: number;
  name: string;
  children: React.ReactNode;
}> = ({ from, to, name, children }) => {
  const f = s(from);
  const d = s(to) - f;
  return (
    <Sequence from={f} durationInFrames={d} name={name}>
      <SceneDurContext.Provider value={d}>{children}</SceneDurContext.Provider>
    </Sequence>
  );
};

export const CrecePeloVideo: React.FC = () => {
  const frame = useCurrentFrame();
  const zoom = introZoom(frame / CRECE_FPS);
  return (
    <AbsoluteFill style={{ backgroundColor: "#000", fontFamily: FONTS.body }}>
      {/* ── Video base con su audio (con acercamientos en la intro) ── */}
      <AbsoluteFill style={{ overflow: "hidden" }}>
        <Video
          src={staticFile("crece-pelo.mp4")}
          style={{ width: "100%", height: "100%", transform: `scale(${zoom})`, transformOrigin: "57% 38%" }}
        />
      </AbsoluteFill>

      {/* 0 · Subtítulos selectivos del hook · 0:00 → 0:38 */}
      <Ov from={0} to={38} name="00 · Subtítulos hook">
        <IntroCaptions />
      </Ov>

      {/* 1 · Título de apertura (reveal tras el hook) · 0:09 → 0:14 */}
      <Ov from={8.8} to={14} name="01 · Título">
        <IntroTitle />
      </Ov>

      {/* 2 · Roadmap — qué vas a aprender · 0:15 → 0:33 */}
      <Ov from={15} to={33} name="02 · Roadmap">
        <Roadmap />
      </Ov>

      {/* 3 · Shampoo → Tónico — storyboard full-screen paso a paso · 0:39 → 1:00 */}
      <Ov from={39} to={60} name="03 · Shampoo → Tónico">
        <TonicoVsShampoo />
      </Ov>

      {/* 4 · Ficha de la fórmula (reveal rápido y desaparece) · 1:11 → 1:29 */}
      <Ov from={71} to={89} name="04 · Ficha de la fórmula">
        <FichaFormula />
      </Ov>

      {/* 5 · Pasos del proceso (chips) */}
      <Ov from={182} to={199} name="05a · Paso 01">
        <StepChip n="01" label="Disolver la niacinamida" />
      </Ov>
      <Ov from={201} to={231} name="05b · Paso 02">
        <StepChip n="02" label="Añadir los extractos" />
      </Ov>

      {/* 6 · Tip solubilizante · 4:10 → 4:45 */}
      <Ov from={250} to={285} name="06 · Tip solubilizante">
        <TipSolub />
      </Ov>

      <Ov from={289} to={334} name="05c · Paso 03">
        <StepChip n="03" label="Solubilizar los aceites" />
      </Ov>
      <Ov from={340} to={374} name="05d · Paso 04">
        <StepChip n="04" label="Integrar todo a la base" />
      </Ov>

      {/* 7 · CTA Calculadoras ★ · 6:31 → 6:54 */}
      <Ov from={391} to={414} name="07 · CTA Calculadoras">
        <CTACalc />
      </Ov>

      {/* 8 · pH — concepto "el paso clave" · 8:15 → 8:52 */}
      <Ov from={495} to={532} name="08 · pH 4,5–5,0">
        <PHCard />
      </Ov>
      {/* 8b · Escala de pH legible (la cámara difumina la tira real) · 9:06 → 10:00 */}
      <Ov from={546} to={600} name="08b · Escala de pH">
        <PHScale />
      </Ov>
      {/* 8c · pH 5 logrado · 10:30 */}
      <Ov from={630} to={648} name="08c · pH 5 logrado">
        <PHConfirm />
      </Ov>

      {/* 9 · Modo de uso · 12:15 → 12:32 */}
      <Ov from={735} to={752} name="09 · Modo de uso">
        <Usage />
      </Ov>

      {/* 10 · CTA Final — comunidad SAVIAS + método EVA ★ (se mantiene al final) */}
      <Ov from={752} to={CRECE_DURATION / CRECE_FPS} name="10 · CTA Final">
        <CTAFinal />
      </Ov>
    </AbsoluteFill>
  );
};
