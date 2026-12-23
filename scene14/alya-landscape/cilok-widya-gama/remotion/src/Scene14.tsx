import React from 'react';
import {
  AbsoluteFill,
  Audio,
  Easing,
  Img,
  interpolate,
  Sequence,
  staticFile,
  useCurrentFrame,
  useVideoConfig,
} from 'remotion';
import shotsJson from './shots.json';

type Move =
  | 'push' | 'slowpush' | 'pull' | 'slowpull'
  | 'panR' | 'panL' | 'up' | 'down' | 'static' | 'punch';

type Shot = {
  id: number;
  img: string;
  from: number;
  to: number;
  move: Move;
  grade: 'warm' | 'cool' | null;
  dissolveIn: boolean;
  section: string;
  vo: string; // penanda dialog dari storyboard (tidak ditampilkan)
  arah: string; // ARAH VISUAL
  caption: string; // caption Bahasa Indonesia
};

const shots = shotsJson as Shot[];
const DISSOLVE = 10; // frame

const camera = (move: Move, p: number, frame: number) => {
  const e = Easing.inOut(Easing.cubic)(p);
  let scale = 1, x = 0, y = 0; // x/y dalam % (geser bidang)
  switch (move) {
    case 'push': scale = 1 + 0.1 * e; break;
    case 'slowpush': scale = 1 + 0.05 * e; break;
    case 'pull': scale = 1.1 - 0.1 * e; break;
    case 'slowpull': scale = 1.05 - 0.05 * e; break;
    case 'panR': scale = 1.1; x = 3.6 - 7.2 * e; break;
    case 'panL': scale = 1.1; x = -3.6 + 7.2 * e; break;
    case 'down': scale = 1.1; y = 3.6 - 7.2 * e; break;
    case 'up': scale = 1.1; y = -3.6 + 7.2 * e; break;
    case 'static': scale = 1.02 + 0.01 * e; break;
    case 'punch': {
      const q = Math.min(1, p / 0.18);
      scale = 1 + 0.16 * (1 - Math.pow(1 - q, 3));
      const s = Math.max(0, 1 - p / 0.35) * 1.2;
      x = Math.sin(frame * 2.44) * s;
      y = Math.cos(frame * 1.88) * s;
      break;
    }
  }
  return {scale, x, y};
};

const Panel: React.FC<{shot: Shot; length: number}> = ({shot, length}) => {
  const frame = useCurrentFrame();
  const p = Math.min(1, Math.max(0, frame / length));
  const {scale, x, y} = camera(shot.move, p, frame);
  const filter =
    shot.grade === 'warm'
      ? 'sepia(0.25) saturate(1.1) brightness(1.03)'
      : shot.grade === 'cool'
      ? 'hue-rotate(-12deg) saturate(0.85) brightness(0.95)'
      : undefined;
  return (
    <AbsoluteFill style={{overflow: 'hidden', backgroundColor: 'black'}}>
      <Img
        src={staticFile(shot.img)}
        style={{
          width: '100%',
          height: '100%',
          objectFit: 'cover',
          transform: `translate(${x}%, ${y}%) scale(${scale})`,
          filter,
        }}
      />
      {shot.grade ? (
        <AbsoluteFill
          style={{background: 'radial-gradient(ellipse at center, transparent 45%, rgba(0,0,0,0.45) 100%)'}}
        />
      ) : null}
    </AbsoluteFill>
  );
};

export const Scene14: React.FC<{showCaptions?: boolean}> = ({showCaptions = true}) => {
  const frame = useCurrentFrame();
  const {durationInFrames} = useVideoConfig();
  const fade = interpolate(
    frame,
    [0, 8, durationInFrames - 20, durationInFrames - 1],
    [0, 1, 1, 0],
    {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'},
  );

  return (
    <AbsoluteFill style={{backgroundColor: 'black'}}>
      <AbsoluteFill style={{opacity: fade}}>
        {shots.map((shot, i) => {
          const next = shots[i + 1];
          // shot sebelumnya diperpanjang selama dissolve ke shot berikutnya
          const tail = next?.dissolveIn ? DISSOLVE : 0;
          const length = shot.to - shot.from;
          return (
            <Sequence key={shot.id} from={shot.from} durationInFrames={length + tail} name={`SHOT ${String(shot.id).padStart(3, '0')}`}>
              <DissolveIn enabled={shot.dissolveIn}>
                <Panel shot={shot} length={length} />
              </DissolveIn>
            </Sequence>
          );
        })}
      </AbsoluteFill>
      {showCaptions
        ? shots.map((shot) => (
            <Sequence key={`cap-${shot.id}`} from={shot.from + 2} durationInFrames={Math.max(1, shot.to - shot.from - 4)} name={`CAP ${shot.id}`}>
              <AbsoluteFill style={{justifyContent: 'flex-end', alignItems: 'center', paddingBottom: 64, paddingLeft: 120, paddingRight: 120}}>
                <div
                  style={{
                    fontFamily: 'Poppins, Inter, sans-serif',
                    fontWeight: 700,
                    fontSize: 56,
                    lineHeight: 1.2,
                    color: 'white',
                    textAlign: 'center',
                    WebkitTextStroke: '3px black',
                    paintOrder: 'stroke fill',
                    textShadow: '0 3px 6px rgba(0,0,0,0.6)',
                  }}
                >
                  {shot.caption}
                </div>
              </AbsoluteFill>
            </Sequence>
          ))
        : null}
      <Audio src={staticFile('vo.mp3')} />
    </AbsoluteFill>
  );
};

const DissolveIn: React.FC<{enabled: boolean; children: React.ReactNode}> = ({enabled, children}) => {
  const frame = useCurrentFrame();
  const opacity = enabled
    ? interpolate(frame, [0, DISSOLVE], [0, 1], {extrapolateRight: 'clamp'})
    : 1;
  return <AbsoluteFill style={{opacity}}>{children}</AbsoluteFill>;
};
