import React from "react";
import { Composition } from "remotion";
import { BridgeShort, BRIDGE_FRAMES } from "./bridge/Bridge";
import { BarberToon, BARBER_FRAMES } from "./barber/Barber";
import { PizzaShort, PIZZA_FRAMES } from "./pizza/Pizza";
import { PizzaPreview, previewFrames } from "./pizza/Preview";
import { ElevatorShort, ELEV_FRAMES } from "./elevator/Elevator";
import { ElevatorPreview, previewFrames as elevFrames } from "./elevator/Preview";
export const Root: React.FC = () => <>
  <Composition id="PizzaShort" component={PizzaShort} durationInFrames={PIZZA_FRAMES} fps={30} width={1080} height={1920} />
  <Composition id="PizzaPreview" component={PizzaPreview} durationInFrames={previewFrames().length} fps={30} width={1080} height={1920} />
  <Composition id="ElevatorShort" component={ElevatorShort} durationInFrames={ELEV_FRAMES} fps={30} width={1080} height={1920} />
  <Composition id="ElevatorPreview" component={ElevatorPreview} durationInFrames={elevFrames().length} fps={30} width={1080} height={1920} />
  <Composition id="BridgeShort" component={BridgeShort} durationInFrames={BRIDGE_FRAMES} fps={30} width={1080} height={1920} />
  <Composition id="BarberToon" component={BarberToon} durationInFrames={BARBER_FRAMES} fps={30} width={1080} height={1920} />
</>;
