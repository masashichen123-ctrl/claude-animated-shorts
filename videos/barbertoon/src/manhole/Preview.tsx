// preview only: plays a list of chosen frames in one page (inputProps.frames), so the world is built once
import { getInputProps } from "remotion";
export { ManholeShort as ManholePreview } from "./Manhole";
export const previewFrames = () => ((getInputProps() as { frames?: number[] }).frames ?? [0]);
