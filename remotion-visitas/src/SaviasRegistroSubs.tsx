import { CaptionedVideo, Caption } from "./CaptionedVideo";
import captions from "./savias-registro-captions.json";

// VSL "Registro" = 178.724s (5362 frames @30fps)
export const SAVIAS_REGISTRO_DURATION = Math.round(178.724 * 30);

export const SaviasRegistroSubs = () => (
  <CaptionedVideo videoFile="savias-registro.mp4" captions={captions as Caption[]} />
);
