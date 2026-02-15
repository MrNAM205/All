// src/gemini.ts

import { runGeminiRequest } from "./services/geminiService";

export async function runGemini(prompt: string): Promise<string> {
  const response = await runGeminiRequest(prompt);
  return response;
}
