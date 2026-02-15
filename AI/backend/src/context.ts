// src/context.ts

import { getPreferences } from "./operatorLogic/preferences";

export interface RequestContext {
  preferences: ReturnType<typeof getPreferences>;
  timestamp: string;
}

export function buildRequestContext(): RequestContext {
  const preferences = getPreferences();
  const timestamp = new Date().toISOString();

  return {
    preferences,
    timestamp,
  };
}
