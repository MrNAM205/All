// src/autonomy/plan.ts

import { scoreTask } from "../scoring";

export interface PlanStep {
  id: string;
  description: string;
  score: number;
}

export interface PlanResult {
  steps: PlanStep[];
  bestStep: PlanStep | null;
}

export async function plan(prompt: string): Promise<PlanResult> {
  const candidates = [
    "Analyze the request and identify the main objective.",
    "Gather any relevant context or prior data.",
    "Propose a concrete next action for the operator.",
  ];

  const steps: PlanStep[] = candidates.map((description, index) => {
    const score = scoreTask(`${prompt} :: ${description}`);
    return {
      id: `step-${index + 1}`,
      description,
      score,
    };
  });

  const bestStep =
    steps.length > 0
      ? steps.reduce((a, b) => (b.score > a.score ? b : a), steps[0])
      : null;

  return { steps, bestStep };
}

