import React from 'react';
import {Composition} from 'remotion';
import {DURATION_IN_FRAMES, FPS, HEIGHT, WIDTH} from './config/constants';
import {MainFilm, MainFilmProps} from './MainFilm';

const defaultProps: MainFilmProps = {
  titleBn: '',
  titleEndFrame: 105,
  dialogueByClause: {},
  insertLines: {},
};

export const RemotionRoot: React.FC = () => {
  return (
    <Composition
      id="MainFilm"
      component={MainFilm as unknown as React.FC<Record<string, unknown>>}
      durationInFrames={DURATION_IN_FRAMES}
      fps={FPS}
      width={WIDTH}
      height={HEIGHT}
      defaultProps={defaultProps as unknown as Record<string, unknown>}
    />
  );
};
