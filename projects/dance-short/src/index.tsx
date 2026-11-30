import React from "react";
import { Composition, registerRoot } from "remotion";
import { DanceShort, DANCE_FRAMES } from "./videos/dance/Dance";
const Root: React.FC = () => (<>
  <Composition id="DanceShort" component={DanceShort} durationInFrames={DANCE_FRAMES} fps={30} width={1080} height={1920} />
</>);
registerRoot(Root);
