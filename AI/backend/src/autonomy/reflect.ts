// src/autonomy/reflect.ts

import { recordRoutingDecision } from "../operatorLogic/stats";

export async function reflect(observation: any, thoughts: string, plan: any) {
  // Learn from routing decisions in this cycle
  for (const ev of observation.events || []) {
    if (ev.type === "request_out" && ev.routedTo) {
      if (ev.routedTo === "local" || ev.routedTo === "gemini") {
        recordRoutingDecision(ev.routedTo);
      }
    }
  }

  return {
    timestamp: Date.now(),
    summary: "Cycle complete",
    eventsSeen: observation.events.length,
    operatorLogicUsed: {
      preferences: observation.operatorLogic.preferences.routingHints.length,
      patterns: observation.operatorLogic.patterns.length,
      stats: observation.operatorLogic.stats
    },
    thoughts,
    plan
  };
}
