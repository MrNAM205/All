import fs from "fs";
import path from "path";

const ROOT = path.join(__dirname, "src");

const REQUIRED_STRUCTURE = {
  "autonomy": [
    "autonomyLoop.ts",
    "observe.ts",
    "think.ts",
    "plan.ts",
    "act.ts",
    "reflect.ts",
    "learn.ts",
    "events.ts"
  ],
  "operatorLogic": [
    "index.ts",
    "preferences.ts",
    "patterns.ts",
    "stats.ts",
    "storage/preferences.json",
    "storage/patterns.json",
    "storage/stats.json"
  ],
  "": [
    "router.ts",
    "context.ts",
    "scoring.ts",
    "local.ts",
    "gemini.ts",
    "index.ts",
    "types.ts"
  ]
};

function checkFile(relativePath: string) {
  const fullPath = path.join(ROOT, relativePath);
  return fs.existsSync(fullPath);
}

function verify() {
  console.log("🔍 Verifying AI Cockpit Backend Structure...\n");

  let allGood = true;

  for (const folder in REQUIRED_STRUCTURE) {
    const files = REQUIRED_STRUCTURE[folder];

    for (const file of files) {
      const relativePath = folder ? `${folder}/${file}` : file;
      const exists = checkFile(relativePath);

      if (exists) {
        console.log(`✔️  OK: ${relativePath}`);
      } else {
        console.log(`❌ MISSING: ${relativePath}`);
        allGood = false;
      }
    }
  }

  console.log("\n----------------------------------------");

  if (allGood) {
    console.log("✅ ALL GOOD — Your AI Cockpit backend structure is correct.");
  } else {
    console.log("⚠️  SOME FILES OR FOLDERS ARE MISSING — Review the list above.");
  }

  console.log("----------------------------------------\n");
}

verify();
