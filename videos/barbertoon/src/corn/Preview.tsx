// preview only: plays a list of chosen frames in one page (inputProps.frames), so the world is built once
import { getInputProps } from "remotion";
export { CornShort as CornPreview } from "./Corn";
export const previewFrames = () => ((getInputProps() as { frames?: number[] }).frames ?? [0]);
