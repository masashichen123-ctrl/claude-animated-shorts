// node pv.mjs <outPrefix> <frames,...> [scale] [workers]: fast stills; bundle once, each worker keeps one page open
import { bundle } from "@remotion/bundler";
import { renderFrames, selectComposition } from "@remotion/renderer";
import path from "node:path"; import fs from "node:fs";
const [prefix, list, scale = "0.375", workers = "4"] = process.argv.slice(2), all = list.split(",").map(Number), n = Math.min(Number(workers), all.length);
const browserExecutable = "/opt/pw-browsers/chromium-1243/chrome-linux64/chrome", chromiumOptions = { gl: "swangle" };
const t0 = Date.now(), serveUrl = await bundle({ entryPoint: path.resolve("src/index.ts"), publicDir: path.resolve("public") });
console.log("bundle", (Date.now() - t0) / 1000);
const size = Math.ceil(all.length / n);
await Promise.all(Array.from({ length: n }, async (_, k) => {
  const frames = all.slice(k * size, (k + 1) * size); if (!frames.length) return;
  const inputProps = { frames, post: JSON.parse(process.env.POST || "{}") }, o = { serveUrl, inputProps, browserExecutable, chromiumOptions, timeoutInMilliseconds: 300000 };
  const composition = await selectComposition({ ...o, id: process.env.COMP || "PizzaPreview" }), dir = `${prefix}tmp${k}`; fs.mkdirSync(dir, { recursive: true });
  await renderFrames({ ...o, composition, outputDir: dir, imageFormat: "jpeg", jpegQuality: 88, scale: Number(scale), concurrency: 1, onStart: () => {}, onFrameUpdate: () => {},
    onBrowserLog: (l) => { if (l.type === "error") console.log(l.text.slice(0, 300)); } });
  fs.readdirSync(dir).sort().forEach((x, i) => fs.renameSync(path.join(dir, x), `${prefix}${frames[i]}.jpg`)); fs.rmdirSync(dir);
}));
fs.rmSync(serveUrl, { recursive: true, force: true });
console.log("done", (Date.now() - t0) / 1000);
