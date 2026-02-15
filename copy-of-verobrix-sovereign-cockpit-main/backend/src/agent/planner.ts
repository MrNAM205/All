// F13 Autonomous Agent Mode
// backend/src/agent/planner.ts

export interface AgentTask {
  id: string;
  missionId: string;
  type: 'alert_resolve' | 'file_scan' | 'chunk_analyze' | 'shell' | 'landman_job';
  description: string;
  status: 'pending' | 'in_progress' | 'completed' | 'failed';
  dependencies: string[];
  result?: any;
}

/**
 * The planning engine for the F13 agent.
 * Given a context and a set of triggers, it generates a plan (a list of tasks).
 */
export async function evaluate(context: any, triggers: any[]): Promise<AgentTask[]> {
  console.log("Planner evaluating triggers...");

  const plan: AgentTask[] = [];

  // This is where the planning prompt would be generated and sent to an LLM.
  // The LLM would return a structured list of tasks.
  
  // For now, we'll use a hardcoded plan based on a trigger type.
  for (const trigger of triggers) {
    if (trigger.type === 'alert_resolve') {
      console.log("Found alert_resolve trigger. Planning resolution task.");
      plan.push({
        id: `task-${Date.now()}`,
        missionId: `mission-${Date.now()}`,
        type: 'alert_resolve',
        description: `Resolve alert: ${trigger.payload.id}`,
        status: 'pending',
        dependencies: [],
      });
    }
  }

  if (plan.length > 0) {
    console.log(`Planner created a plan with ${plan.length} task(s).`);
  } else {
    console.log("Planner found no actionable triggers.");
  }

  return plan;
}
