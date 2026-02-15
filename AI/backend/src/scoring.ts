// src/scoring.ts

export function scoreTask(prompt: string): number {
  // Simple placeholder scoring — replace with your real scoring logic
  return Math.min(100, Math.max(0, prompt.length % 100));
}
