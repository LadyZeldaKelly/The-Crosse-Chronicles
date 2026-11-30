import { Composition } from "remotion";
import { Frederick, FREDERICK_FRAMES, FPS } from "./Frederick";

export const RemotionRoot: React.FC = () => {
  return (
    <>
      <Composition id="Frederick" component={Frederick} durationInFrames={FREDERICK_FRAMES} fps={FPS} width={1920} height={1080} />
    </>
  );
};
