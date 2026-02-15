// src/router.ts

import express, { Request, Response } from "express";
import { runLocalModel } from "./local";
import { runGemini } from "./gemini";
import { scoreTask } from "./scoring";
import { buildRequestContext } from "./context";
import { startAutonomyLoop } from "./autonomy/autonomyLoop";

const app = express();
app.use(express.json());

startAutonomyLoop(); // Jarvis comes online when the router starts

app.post("/v1/generate", async (req: Request, res: Response) => {
  try {
    const { prompt, mode } = req.body as { prompt: string; mode?: "local" | "cloud" | "auto" };

    if (!prompt) {
      return res.status(400).json({ error: "Missing 'prompt' in request body." });
    }

    const context = buildRequestContext();
    const score = scoreTask(prompt);

    let routedTo: "local" | "cloud";
    if (mode === "local" || mode === "cloud") {
      routedTo = mode;
    } else {
      routedTo = score < 50 ? "local" : "cloud";
    }

    const output =
      routedTo === "local"
        ? await runLocalModel(prompt)
        : await runGemini(prompt);

    return res.json({
      prompt,
      routedTo,
      score,
      context,
      output,
    });
  } catch (err) {
    console.error("Error in /v1/generate:", err);
    return res.status(500).json({ error: "Internal server error." });
  }
});

export function createServer() {
  return app;
}
