import { loadFont } from "@remotion/fonts";
import { staticFile } from "remotion";
import type { Tone } from "./schema";

// Fonts are bundled in public/fonts (SIL OFL) so renders are offline and deterministic.
const fonts: [string, string, string][] = [
  ["Inter", "400", "inter-latin-400-normal.woff2"],
  ["Inter", "600", "inter-latin-600-normal.woff2"],
  ["Inter", "800", "inter-latin-800-normal.woff2"],
  ["Anton", "400", "anton-latin-400-normal.woff2"],
];
for (const [family, weight, file] of fonts) {
  loadFont({ family, weight, url: staticFile(`fonts/${file}`), format: "woff2" });
}

export const body = "Inter, sans-serif";
export const display = "Anton, Impact, sans-serif";

export const C = {
  bg:      "#0d0a06",
  bg2:     "#1c1208",
  panel:   "rgba(245,166,35,0.07)",
  line:    "rgba(245,166,35,0.10)",
  text:    "#f4f0e8",
  dim:     "#9a8e78",
  up:      "#2fd27a",
  down:    "#ff4d5e",
  accent:  "#f5a623",
  neutral: "#f5a623",
};

export const toneColor = (t: Tone = "neutral") => C[t];
