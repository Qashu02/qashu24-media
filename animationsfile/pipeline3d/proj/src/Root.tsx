import React from 'react';
import {Composition, registerRoot} from 'remotion';
import {Scene} from './Scene';
import {DUR, FPS} from './story';

const Root: React.FC = () => <Composition id="Bean" component={Scene} durationInFrames={DUR} fps={FPS} width={1440} height={2560} />;
registerRoot(Root);
