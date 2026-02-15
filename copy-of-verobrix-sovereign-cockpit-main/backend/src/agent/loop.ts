// F13 Autonomous Agent Mode
// backend/src/agent/loop.ts

import { getWorkingContext } from './memory';
import { collectTriggers } from './events';
import { evaluate, AgentTask } from './planner';
import { run as runAction } from './actions';
import { check as checkPlan } from './governance';

class AgentLoop {
  private intervalId: NodeJS.Timeout | null = null;
  private isRunning: boolean = false;

  start() {
    if (this.isRunning) {
      console.log("Agent loop is already running.");
      return;
    }
    console.log("Starting agent loop...");
    this.isRunning = true;
    this.intervalId = setInterval(() => {
      this.tick();
    }, 2000); // Runs every 2 seconds
  }

  stop() {
    if (!this.isRunning || !this.intervalId) {
      console.log("Agent loop is not running.");
      return;
    }
    console.log("Stopping agent loop...");
    this.isRunning = false;
    clearInterval(this.intervalId);
    this.intervalId = null;
  }

  getStatus() {
    return {
      isRunning: this.isRunning,
    };
  }

  private async tick() {
    console.log("Agent Loop Tick");
    const context = await getWorkingContext();
    const triggers = await collectTriggers(context);

    if (triggers.length > 0) {
      console.log(`Agent observed ${triggers.length} trigger(s).`);
      const plan: AgentTask[] = await evaluate(context, triggers);

      if (plan.length > 0) {
        const approvedPlan = await checkPlan(plan);
        
        if (approvedPlan.length > 0) {
          console.log('Agent is executing an approved plan:');
          for (const task of approvedPlan) {
            await runAction(task);
          }
        }
      }
    }
  }
}

export const agentLoop = new AgentLoop();