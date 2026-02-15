// src/autonomy/think.ts

import { runLocalModel } from "../local";
import { runGeminiRequest } from "../services/geminiService";

export type ThinkMode =
  | "local"
  | "cloud"
  | "hybrid"
  | "local-fallback"; // added fallback mode

export interface ThinkInput {
  prompt: string;
  mode?: ThinkMode;
}

export interface ThinkResult {
  mode: ThinkMode;
  output: string;
}

export async function think(input: ThinkInput): Promise<ThinkResult> {
  const mode: ThinkMode = input.mode ?? "hybrid";

  // LOCAL ONLY
  if (mode === "local") {
    const output = await runLocalModel(input.prompt);
    return { mode: "local", output };
  }

  // CLOUD ONLY (with fallback)
  if (mode === "cloud") {
    try {
      const output = await runGeminiRequest(input.prompt);
      return { mode: "cloud", output };
    } catch {
      const fallback = await runLocalModel(input.prompt);
      return {
        mode: "local-fallback",
        output: `[CLOUD FAILED — FALLBACK ACTIVATED]\n${fallback}`,
      };
    }
  }

  // HYBRID MODE (local first, then cloud with fallback)
  const localOutput = await runLocalModel(input.prompt);

  try {
    const cloudOutput = await runGeminiRequest(input.prompt);
    return {
      mode: "hybrid",
      output: `LOCAL:\n${localOutput}\n\nCLOUD:\n${cloudOutput}`,
    };
  } catch {
    return {
      mode: "local-fallback",
      output: `LOCAL:\n${localOutput}\n\n[CLOUD FAILED — FALLBACK ACTIVATED]`,
    };
  }
}
