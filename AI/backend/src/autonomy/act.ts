// src/autonomy/act.ts

import fs from "fs";
import path from "path";

const LOG_PATH = path.join(__dirname, "suggestions.log");

export function act(plan: any) {
  const suggestions = {
    timestamp: Date.now(),
    nextActions: plan.nextActions || [],
    operatorSuggestions: plan.operatorSuggestions || [],
    jarvisFocus: plan.jarvisFocus || []
  };

  // Console output
  console.log("\n[JARVIS ADVISORY]");
  console.log(JSON.stringify(suggestions, null, 2));

  // Log file
  fs.appendFileSync(LOG_PATH, JSON.stringify(suggestions, null, 2) + "\n\n");

  return suggestions;
}
