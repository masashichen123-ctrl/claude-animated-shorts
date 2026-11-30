import React from "react";
import { Composition, registerRoot } from "remotion";
import { PigShort, PIG_FRAMES } from "./videos/pig/Pig";
const Root: React.FC = () => (<>
  <Composition id="PigShort" component={PigShort} durationInFrames={PIG_FRAMES} fps={30} width={1080} height={1920} />
</>);
registerRoot(Root);
