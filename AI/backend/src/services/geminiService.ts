// src/services/geminiService.ts

import {
  GoogleGenerativeAI,
  GenerateContentResult,
} from "@google/generative-ai";

const apiKey = process.env.GEMINI_API_KEY || "";
const offline = !apiKey;

let genAI: GoogleGenerativeAI | null = null;

if (!offline) {
  genAI = new GoogleGenerativeAI(apiKey);
}

export async function runGeminiRequest(prompt: string): Promise<string> {
  if (offline || !genAI) {
    return `[GEMINI OFFLINE MODE]\nNo API key detected. Using local-only fallback.`;
  }

  try {
    // NEW v1 MODEL NAME
    const model = genAI.getGenerativeModel({
      model: "gemini-1.5-pro-latest",
    });

    // NEW v1 REQUEST FORMAT
    const result: GenerateContentResult = await model.generateContent({
      contents: [
        {
          role: "user",
          parts: [{ text: prompt }],
        },
      ],
    });

    const response = await result.response;
    return response.text();
  } catch (err: any) {
    return `[GEMINI ERROR — FALLBACK ACTIVATED]\n${String(err)}`;
  }
}
