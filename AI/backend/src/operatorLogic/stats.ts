// src/operatorLogic/stats.ts

import fs from "fs";
import path from "path";

const STATS_PATH = path.join(__dirname, "storage", "stats.json");

export interface Stats {
  totalRequests: number;
  localCount: number;
  cloudCount: number;
}

let cachedStats: Stats | null = null;

function loadStatsFromDisk(): Stats {
  try {
    if (!fs.existsSync(STATS_PATH)) {
      const initial: Stats = { totalRequests: 0, localCount: 0, cloudCount: 0 };
      fs.writeFileSync(STATS_PATH, JSON.stringify(initial, null, 2));
      return initial;
    }
    const raw = fs.readFileSync(STATS_PATH, "utf8");
    const parsed = JSON.parse(raw);
    return {
      totalRequests: parsed.totalRequests || 0,
      localCount: parsed.localCount || 0,
      cloudCount: parsed.cloudCount || 0
    };
  } catch {
    return { totalRequests: 0, localCount: 0, cloudCount: 0 };
  }
}

function saveStatsToDisk(stats: Stats) {
  fs.writeFileSync(STATS_PATH, JSON.stringify(stats, null, 2));
}

export function getStats(): Stats {
  if (!cachedStats) {
    cachedStats = loadStatsFromDisk();
  }
  return cachedStats;
}

export function recordRoutingDecision(routedTo: "local" | "gemini") {
  const stats = getStats();
  stats.totalRequests += 1;
  if (routedTo === "local") stats.localCount += 1;
  if (routedTo === "gemini") stats.cloudCount += 1;
  saveStatsToDisk(stats);
}
