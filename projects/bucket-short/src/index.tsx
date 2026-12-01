import React from "react";
import { Composition, registerRoot } from "remotion";
import { BucketShort, BUCKET_FRAMES } from "./videos/bucket/Bucket";
const Root: React.FC = () => (<>
  <Composition id="BucketShort" component={BucketShort} durationInFrames={BUCKET_FRAMES} fps={30} width={1080} height={1920} />
</>);
registerRoot(Root);
