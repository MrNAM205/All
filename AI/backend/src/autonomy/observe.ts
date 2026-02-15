// src/autonomy/observe.ts

import os from "os";
import { drainEvents } from "./events";
import { getPreferences } from "../operatorLogic/preferences";
import { getPatterns } from "../operatorLogic/patterns";
import { getStats } from "../operatorLogic/stats";

export async function observe() {
  return {
    timestamp: Date.now(),
    events: drainEvents(),
    system: {
      load: os.loadavg(),
      memory: {
        free: os.freemem(),
        total: os.totalmem()
      }
    },
    operatorLogic: {
      preferences: getPreferences(),
      patterns: getPatterns(),
      stats: getStats()
    }
  };
}
