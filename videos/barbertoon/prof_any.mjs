// usage: node prof.mjs <a-b> <concurrency> '<postJSON>' [out]
import { bundle } from "@remotion/bundler";
import { renderMedia, selectComposition } from "@remotion/renderer";
import path from "node:path";
const [range, conc = "1", post = "{}", out = "out/prof.mp4", scale = "1"] = process.argv.slice(2);
const [a, b] = range.split("-").map(Number);
const browserExecutable = "/opt/pw-browsers/chromium-1243/chrome-linux64/chrome";
const chromiumOptions = { gl: "swangle" };
const inputProps = { post: JSON.parse(post) };
const serveUrl = await bundle({ entryPoint: path.resolve("src/index.ts"), publicDir: path.resolve("public") });
const composition = await selectComposition({ serveUrl, id: process.env.COMP, browserExecutable, chromiumOptions, inputProps, timeoutInMilliseconds: 600000 });
const t0 = Date.now(); let last = -1;
await renderMedia({ composition, serveUrl, codec: "h264", crf: 16, outputLocation: out, frameRange: [a, b], concurrency: Number(conc), scale: Number(scale),
  browserExecutable, chromiumOptions, inputProps, timeoutInMilliseconds: 600000,
  onProgress: ({ renderedFrames }) => { if (renderedFrames !== last) { last = renderedFrames; console.log(`frames ${renderedFrames} t=${((Date.now() - t0) / 1000).toFixed(1)}s`); } } });
console.log("done", ((Date.now() - t0) / 1000).toFixed(1));
