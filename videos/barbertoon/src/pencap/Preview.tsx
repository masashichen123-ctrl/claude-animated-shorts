// preview only: plays a list of chosen frames in one page (inputProps.frames), so the world is built once
import { getInputProps } from "remotion";
export { PencapShort as PencapPreview } from "./Pencap";
export const previewFrames = () => ((getInputProps() as { frames?: number[] }).frames ?? [0]);
