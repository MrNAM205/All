// F13 Autonomous Agent Mode
// backend/src/agent/governance.ts

import { AgentTask } from './planner';

export type AutonomyLevel = 0 | 1 | 2 | 3;

/**
 * 0: Off - Agent does not act.
 * 1: Reactive - Agent only responds to alerts.
 * 2: Semi-autonomous - Agent handles alerts and low-risk tasks.
 * 3: Full autonomy - Agent executes the full plan.
 */
let autonomyLevel: AutonomyLevel = 1;

export function setAutonomyLevel(level: AutonomyLevel) {
  if (level >= 0 && level <= 3) {
    console.log(`Setting autonomy level to: ${level}`);
    autonomyLevel = level;
  } else {
    console.error(`Invalid autonomy level: ${level}`);
  }
}

export function getAutonomyLevel(): AutonomyLevel {
  return autonomyLevel;
}

/**
 * The governance layer for the F13 agent.
 * It checks a plan against the current autonomy level and a capability map.
 */
export async function check(plan: AgentTask[]): Promise<AgentTask[]> {
  console.log("Governance checking plan...");

  const approvedPlan: AgentTask[] = [];

  for (const task of plan) {
    // In a real implementation, this would check against a capability map.
    // For now, we'll filter based on autonomy level.
    switch (autonomyLevel) {
      case 0: // Off
        // No tasks are approved.
        break;
      case 1: // Reactive
        if (task.type === 'alert_resolve') {
          approvedPlan.push(task);
        }
        break;
      case 2: // Semi-autonomous
        if (task.type === 'alert_resolve' || task.type === 'file_scan' || task.type === 'chunk_analyze') {
          approvedPlan.push(task);
        }
        break;
      case 3: // Full autonomy
        // All tasks are approved (except destructive ones, which would be checked against a capability map).
        approvedPlan.push(task);
        break;
    }
  }
  
  if (approvedPlan.length !== plan.length) {
    console.log(`Governance approved ${approvedPlan.length} out of ${plan.length} task(s).`);
  } else {
    console.log("Governance approved all tasks in the plan.");
  }
  
  // Every decision would be logged to the agent_governance_logs table.

  return approvedPlan;
}
