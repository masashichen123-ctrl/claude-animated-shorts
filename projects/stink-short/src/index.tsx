import React from "react";
import { Composition, registerRoot } from "remotion";
import { StinkShort, STINK_FRAMES } from "./videos/stink/Stink";
const Root: React.FC = () => (<>
  <Composition id="StinkShort" component={StinkShort} durationInFrames={STINK_FRAMES} fps={30} width={1080} height={1920} />
</>);
registerRoot(Root);
