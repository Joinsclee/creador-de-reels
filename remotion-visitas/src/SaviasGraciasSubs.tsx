import { CaptionedVideo, Caption } from "./CaptionedVideo";
import captions from "./savias-gracias-captions.json";

// VSL "Gracias SAVIAS" = 57.333s exactos (1720 frames @30fps)
export const SAVIAS_GRACIAS_DURATION = Math.round(57.333333 * 30);

export const SaviasGraciasSubs = () => (
  <CaptionedVideo videoFile="savias-gracias.mp4" captions={captions as Caption[]} />
);
