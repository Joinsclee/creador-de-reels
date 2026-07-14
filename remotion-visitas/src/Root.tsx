import { Composition } from "remotion";
import { VisitasVideo } from "./VisitasVideo";
import { SistemaCreceVideo } from "./SistemaCreceVideo";
import { CrecePeloVideo, CRECE_DURATION, CRECE_FPS } from "./CrecePeloVideo";
import { SurveyVideo, SURVEY_VIDEO_DURATION } from "./SurveyVideo";
import { SaviasVideo, SAVIAS_DURATION } from "./SaviasVideo";
import { MiBarcoVideo, MI_BARCO_DURATION } from "./MiBarcoVideo";
import { EncuestaLoopVideo, ENCUESTA_DURATION } from "./EncuestaLoopVideo";
import { LinaSubsVideo, LINA_SUBS_DURATION } from "./LinaSubsVideo";
import { SaviasGraciasSubs, SAVIAS_GRACIAS_DURATION } from "./SaviasGraciasSubs";
import { SaviasRegistroSubs, SAVIAS_REGISTRO_DURATION } from "./SaviasRegistroSubs";
import { JCMarcaPersonal, JC_MARCA_PERSONAL_DURATION } from "./jc/JCMarcaPersonal";
import { JCComunicacion, JC_COM_DURATION, JC_COM_FPS } from "./jc/JCComunicacion";
import { RadarLoginVideo, RADAR_LOGIN_DURATION, RADAR_LOGIN_FPS } from "./radar/RadarLoginVideo";
import { LinaLoginVideo, LINA_LOGIN_DURATION, LINA_LOGIN_FPS } from "./LinaLoginVideo";
import { VslVentaVideo, VSL_VENTA_DURATION, VSL_VENTA_FPS } from "./VslVentaVideo";
import { CountdownVideo, COUNTDOWN_DURATION, COUNTDOWN_FPS } from "./CountdownVideo";
import {
  ClaseIntro,
  CLASE_INTRO_DURATION,
  CLASE_INTRO_FPS,
  CLASE_INTRO_CONFIGS,
} from "./clase/ClaseIntro";
import {
  CarouselHeroVideo,
  CAROUSEL_HERO_DURATION,
  CAROUSEL_HERO_FPS,
  CAROUSEL_HERO_CONFIGS,
} from "./CarouselHeroVideo";

export const RemotionRoot = () => {
  return (
    <>
      <Composition
        id="CarouselHeroPostre"
        component={CarouselHeroVideo}
        durationInFrames={CAROUSEL_HERO_DURATION}
        fps={CAROUSEL_HERO_FPS}
        width={1080}
        height={1350}
        defaultProps={CAROUSEL_HERO_CONFIGS.postre}
      />
      <Composition
        id="CarouselHeroCromo"
        component={CarouselHeroVideo}
        durationInFrames={CAROUSEL_HERO_DURATION}
        fps={CAROUSEL_HERO_FPS}
        width={1080}
        height={1350}
        defaultProps={CAROUSEL_HERO_CONFIGS.cromo}
      />
      <Composition
        id="CountdownVideo"
        component={CountdownVideo}
        durationInFrames={COUNTDOWN_DURATION}
        fps={COUNTDOWN_FPS}
        width={1920}
        height={1080}
      />
      <Composition
        id="ClaseIntroPostre"
        component={ClaseIntro}
        durationInFrames={CLASE_INTRO_DURATION}
        fps={CLASE_INTRO_FPS}
        width={1920}
        height={1080}
        defaultProps={{ cfg: CLASE_INTRO_CONFIGS.postre }}
      />
      <Composition
        id="ClaseIntroCromoterapia"
        component={ClaseIntro}
        durationInFrames={CLASE_INTRO_DURATION}
        fps={CLASE_INTRO_FPS}
        width={1920}
        height={1080}
        defaultProps={{ cfg: CLASE_INTRO_CONFIGS.cromoterapia }}
      />
      <Composition
        id="VslVentaVideo"
        component={VslVentaVideo}
        durationInFrames={VSL_VENTA_DURATION}
        fps={VSL_VENTA_FPS}
        width={1920}
        height={1080}
      />
      <Composition
        id="LinaLoginVideo"
        component={LinaLoginVideo}
        durationInFrames={LINA_LOGIN_DURATION}
        fps={LINA_LOGIN_FPS}
        width={1080}
        height={1350}
      />
      <Composition
        id="RadarLoginVideo"
        component={RadarLoginVideo}
        durationInFrames={RADAR_LOGIN_DURATION}
        fps={RADAR_LOGIN_FPS}
        width={1920}
        height={1080}
      />
      <Composition
        id="CrecePeloVideo"
        component={CrecePeloVideo}
        durationInFrames={CRECE_DURATION}
        fps={CRECE_FPS}
        width={1920}
        height={1080}
      />
      <Composition
        id="JCComunicacion"
        component={JCComunicacion}
        durationInFrames={JC_COM_DURATION}
        fps={JC_COM_FPS}
        width={1920}
        height={1080}
      />
      <Composition
        id="JCMarcaPersonal"
        component={JCMarcaPersonal}
        durationInFrames={JC_MARCA_PERSONAL_DURATION}
        fps={30}
        width={1920}
        height={1080}
      />
      <Composition
        id="SaviasGraciasSubs"
        component={SaviasGraciasSubs}
        durationInFrames={SAVIAS_GRACIAS_DURATION}
        fps={30}
        width={1920}
        height={1080}
      />
      <Composition
        id="SaviasRegistroSubs"
        component={SaviasRegistroSubs}
        durationInFrames={SAVIAS_REGISTRO_DURATION}
        fps={30}
        width={1920}
        height={1080}
      />
      <Composition
        id="LinaSubsVideo"
        component={LinaSubsVideo}
        durationInFrames={LINA_SUBS_DURATION}
        fps={30}
        width={1920}
        height={1080}
      />
      <Composition
        id="EncuestaLoopVideo"
        component={EncuestaLoopVideo}
        durationInFrames={ENCUESTA_DURATION}
        fps={60}
        width={1920}
        height={1080}
      />
      <Composition
        id="VisitasVideo"
        component={VisitasVideo}
        durationInFrames={180}
        fps={30}
        width={1920}
        height={1080}
      />
      <Composition
        id="SistemaCreceVideo"
        component={SistemaCreceVideo}
        durationInFrames={960}
        fps={30}
        width={1920}
        height={1080}
      />
      <Composition
        id="SurveyVideo"
        component={SurveyVideo}
        durationInFrames={SURVEY_VIDEO_DURATION}
        fps={30}
        width={1920}
        height={1080}
      />
      <Composition
        id="SaviasVideo"
        component={SaviasVideo}
        durationInFrames={SAVIAS_DURATION}
        fps={30}
        width={1080}
        height={1350}
      />
      <Composition
        id="MiBarcoVideo"
        component={MiBarcoVideo}
        durationInFrames={MI_BARCO_DURATION}
        fps={30}
        width={1080}
        height={1350}
      />
    </>
  );
};
