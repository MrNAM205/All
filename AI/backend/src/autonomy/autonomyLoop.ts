// src/autonomy/autonomyLoop.ts

import { think } from "./think";
import { plan } from "./plan";

let autonomyInterval: NodeJS.Timeout | null = null;

export async function runAutonomyCycle(trigger: "interval" | "manual" = "interval") {
  const basePrompt = `You are Jarvis, the resident advisory system. Trigger: ${trigger}. 
Generate a brief situational insight and a suggested next action for the operator.`;

  let thought;
try {
  thought = await think({ prompt: basePrompt, mode: "hybrid" });
} catch {
  thought = await think({ prompt: basePrompt, mode: "local" });
}

  const planResult = await plan(basePrompt);

  console.log("[JARVIS AUTONOMY CYCLE]");
  console.log("Thought mode:", thought.mode);
  console.log("Thought output:", thought.output);
  console.log("Plan:", planResult.bestStep);
}

export function startAutonomyLoop(intervalMs: number = 8000) {
  if (autonomyInterval) return;

  console.log("[Jarvis] Autonomy engine online — Strict Jarvis Mode active.");
  autonomyInterval = setInterval(() => {
    runAutonomyCycle("interval").catch((err) => {
      console.error("[Jarvis] Autonomy cycle error:", err);
    });
  }, intervalMs);
}

export function stopAutonomyLoop() {
  if (autonomyInterval) {
    clearInterval(autonomyInterval);
    autonomyInterval = null;
    console.log("[Jarvis] Autonomy engine paused.");
  }
}
