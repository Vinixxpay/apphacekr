import React from 'react';import{Composition,registerRoot}from'remotion';import{Main}from'./Main.jsx';
const Root=()=> <Composition id="TruqueDoBixo3D" component={Main} durationInFrames={1800} fps={30} width={1080} height={1920}/>;registerRoot(Root);
