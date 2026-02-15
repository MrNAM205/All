// src/operatorLogic/preferences.ts

import fs from "fs";
import path from "path";

const PREF_PATH = path.join(__dirname, "storage", "preferences.json");

export type RoutingForce = "local" | "cloud";

export interface RoutingHintRule {
  keyword: string;
  force: RoutingForce;
}

export interface Preferences {
  routingHints: RoutingHintRule[];
}

let cachedPreferences: Preferences | null = null;

function loadPreferencesFromDisk(): Preferences {
  try {
    if (!fs.existsSync(PREF_PATH)) {
      fs.writeFileSync(PREF_PATH, JSON.stringify({ routingHints: [] }, null, 2));
      return { routingHints: [] };
    }
    const raw = fs.readFileSync(PREF_PATH, "utf8");
    const parsed = JSON.parse(raw);
    return {
      routingHints: parsed.routingHints || []
    };
  } catch {
    return { routingHints: [] };
  }
}

function savePreferencesToDisk(prefs: Preferences) {
  fs.writeFileSync(PREF_PATH, JSON.stringify(prefs, null, 2));
}

export function getPreferences(): Preferences {
  if (!cachedPreferences) {
    cachedPreferences = loadPreferencesFromDisk();
  }
  return cachedPreferences;
}

export function addRoutingHint(rule: RoutingHintRule) {
  const prefs = getPreferences();
  const existingIndex = prefs.routingHints.findIndex(
    r => r.keyword.toLowerCase() === rule.keyword.toLowerCase()
  );
  if (existingIndex >= 0) {
    prefs.routingHints[existingIndex] = rule;
  } else {
    prefs.routingHints.push(rule);
  }
  savePreferencesToDisk(prefs);
}

export function getRoutingHint(input: { prompt: string }): { force: RoutingForce } | null {
  const prefs = getPreferences();
  const lower = input.prompt.toLowerCase();

  for (const rule of prefs.routingHints) {
    if (lower.includes(rule.keyword.toLowerCase())) {
      return { force: rule.force };
    }
  }

  return null;
}

