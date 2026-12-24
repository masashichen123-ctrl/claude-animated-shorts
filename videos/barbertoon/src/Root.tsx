import React from "react";
import { Composition } from "remotion";
import { BridgeShort, BRIDGE_FRAMES } from "./bridge/Bridge";
import { BarberToon, BARBER_FRAMES } from "./barber/Barber";
import { PizzaShort, PIZZA_FRAMES } from "./pizza/Pizza";
import { PizzaPreview, previewFrames } from "./pizza/Preview";
import { ElevatorShort, ELEV_FRAMES } from "./elevator/Elevator";
import { ElevatorPreview, previewFrames as elevFrames } from "./elevator/Preview";
import { PiggyShort, PIGGY_FRAMES } from "./piggy/Piggy";
import { PiggyPreview, previewFrames as piggyFrames } from "./piggy/Preview";
import { PencapShort, PENCAP_FRAMES } from "./pencap/Pencap";
import { CoinShort, COIN_FRAMES } from "./coin/Coin";
import { KeysShort, KEYS_FRAMES } from "./keys/Keys";
import { CornShort, CORN_FRAMES } from "./corn/Corn";
import { CornPreview, previewFrames as cornFrames } from "./corn/Preview";
import { KeysPreview, previewFrames as keysFrames } from "./keys/Preview";
import { CoinPreview, previewFrames as coinFrames } from "./coin/Preview";
import { ManholeShort, MANHOLE_FRAMES } from "./manhole/Manhole";
import { PencapPreview, previewFrames as pencapFrames } from "./pencap/Preview";
import { ManholePreview, previewFrames as manholeFrames } from "./manhole/Preview";
export const Root: React.FC = () => <>
  <Composition id="PizzaShort" component={PizzaShort} durationInFrames={PIZZA_FRAMES} fps={30} width={1080} height={1920} />
  <Composition id="PizzaPreview" component={PizzaPreview} durationInFrames={previewFrames().length} fps={30} width={1080} height={1920} />
  <Composition id="ElevatorShort" component={ElevatorShort} durationInFrames={ELEV_FRAMES} fps={30} width={1080} height={1920} />
  <Composition id="ElevatorPreview" component={ElevatorPreview} durationInFrames={elevFrames().length} fps={30} width={1080} height={1920} />
  <Composition id="PiggyShort" component={PiggyShort} durationInFrames={PIGGY_FRAMES} fps={30} width={1080} height={1920} />
  <Composition id="PiggyPreview" component={PiggyPreview} durationInFrames={piggyFrames().length} fps={30} width={1080} height={1920} />
  <Composition id="PencapShort" component={PencapShort} durationInFrames={PENCAP_FRAMES} fps={30} width={1080} height={1920} />
  <Composition id="CornShort" component={CornShort} durationInFrames={CORN_FRAMES} fps={30} width={1080} height={1920} />
  <Composition id="CornPreview" component={CornPreview} durationInFrames={cornFrames().length} fps={30} width={1080} height={1920} />
  <Composition id="KeysShort" component={KeysShort} durationInFrames={KEYS_FRAMES} fps={30} width={1080} height={1920} />
  <Composition id="KeysPreview" component={KeysPreview} durationInFrames={keysFrames().length} fps={30} width={1080} height={1920} />
  <Composition id="CoinShort" component={CoinShort} durationInFrames={COIN_FRAMES} fps={30} width={1080} height={1920} />
  <Composition id="CoinPreview" component={CoinPreview} durationInFrames={coinFrames().length} fps={30} width={1080} height={1920} />
  <Composition id="ManholeShort" component={ManholeShort} durationInFrames={MANHOLE_FRAMES} fps={30} width={1080} height={1920} />
  <Composition id="PencapPreview" component={PencapPreview} durationInFrames={pencapFrames().length} fps={30} width={1080} height={1920} />
  <Composition id="ManholePreview" component={ManholePreview} durationInFrames={manholeFrames().length} fps={30} width={1080} height={1920} />
  <Composition id="BridgeShort" component={BridgeShort} durationInFrames={BRIDGE_FRAMES} fps={30} width={1080} height={1920} />
  <Composition id="BarberToon" component={BarberToon} durationInFrames={BARBER_FRAMES} fps={30} width={1080} height={1920} />
</>;
