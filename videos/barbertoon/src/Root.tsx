import React from "react";
import { Composition } from "remotion";
import { BridgeShort, BRIDGE_FRAMES } from "./bridge/Bridge";
import { BarberToon, BARBER_FRAMES } from "./barber/Barber";
export const Root: React.FC = () => <>
  <Composition id="BridgeShort" component={BridgeShort} durationInFrames={BRIDGE_FRAMES} fps={30} width={1080} height={1920} />
  <Composition id="BarberToon" component={BarberToon} durationInFrames={BARBER_FRAMES} fps={30} width={1080} height={1920} />
</>;
