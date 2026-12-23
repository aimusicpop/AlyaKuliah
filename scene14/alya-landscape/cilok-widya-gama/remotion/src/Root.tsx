import {Composition} from 'remotion';
import {Scene14} from './Scene14';
import shots from './shots.json';

const FPS = 25;
const DURATION = shots[shots.length - 1].to; // = panjang MP3 VO (342,32 dtk)

export const RemotionRoot: React.FC = () => (
  <Composition
    id="Scene14"
    component={Scene14}
    durationInFrames={DURATION}
    fps={FPS}
    width={1920}
    height={1080}
    defaultProps={{showCaptions: true}}
  />
);
