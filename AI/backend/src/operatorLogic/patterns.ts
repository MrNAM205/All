// src/operatorLogic/patterns.ts

import fs from "fs";
import path from "path";

const PATTERNS_PATH = path.join(__dirname, "storage", "patterns.json");

export interface Pattern {
  id: string;
  description: string;
  createdAt: number;
}

let cachedPatterns: Pattern[] | null = null;

function loadPatternsFromDisk(): Pattern[] {
  try {
    if (!fs.existsSync(PATTERNS_PATH)) {
      fs.writeFileSync(PATTERNS_PATH, JSON.stringify([], null, 2));
      return [];
    }
    const raw = fs.readFileSync(PATTERNS_PATH, "utf8");
    const parsed = JSON.parse(raw);
    return Array.isArray(parsed) ? parsed : [];
  } catch {
    return [];
  }
}

function savePatternsToDisk(patterns: Pattern[]) {
  fs.writeFileSync(PATTERNS_PATH, JSON.stringify(patterns, null, 2));
}

export function getPatterns(): Pattern[] {
  if (!cachedPatterns) {
    cachedPatterns = loadPatternsFromDisk();
  }
  return cachedPatterns;
}

export function addPattern(description: string) {
  const patterns = getPatterns();
  const pattern: Pattern = {
    id: `${Date.now()}-${Math.random().toString(16).slice(2)}`,
    description,
    createdAt: Date.now()
  };
  patterns.push(pattern);
  savePatternsToDisk(patterns);
}
