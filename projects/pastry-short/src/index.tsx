import React from "react";
import { Composition, registerRoot } from "remotion";
import { PastryShort, PASTRY_FRAMES } from "./videos/pastry/Pastry";
const Root: React.FC = () => (<>
  <Composition id="PastryShort" component={PastryShort} durationInFrames={PASTRY_FRAMES} fps={30} width={1080} height={1920} />
</>);
registerRoot(Root);
