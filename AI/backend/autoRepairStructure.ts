import fs from "fs";
import path from "path";

const ROOT = path.join(__dirname, "src");

const REQUIRED_STRUCTURE: Record<string, string[]> = {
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

function ensureDir(dirPath: string) {
  if (!fs.existsSync(dirPath)) {
    fs.mkdirSync(dirPath, { recursive: true });
    console.log(`📁 Created directory: ${dirPath}`);
  }
}

function ensureFile(filePath: string, defaultContent: string = "") {
  if (!fs.existsSync(filePath)) {
    fs.writeFileSync(filePath, defaultContent, "utf8");
    console.log(`📄 Created file: ${filePath}`);
  }
}

function autoRepair() {
  console.log("🔧 Auto‑repairing AI Cockpit backend structure...\n");

  for (const folder in REQUIRED_STRUCTURE) {
    const files = REQUIRED_STRUCTURE[folder];

    for (const file of files) {
      const relativePath = folder ? `${folder}/${file}` : file;
      const fullPath = path.join(ROOT, relativePath);

      const dir = path.dirname(fullPath);
      ensureDir(dir);

      // JSON defaults
      if (relativePath.endsWith("preferences.json")) {
        ensureFile(fullPath, "[]");
      } else if (relativePath.endsWith("patterns.json")) {
        ensureFile(fullPath, "[]");
      } else if (relativePath.endsWith("stats.json")) {
        ensureFile(fullPath, "{}");
      } else {
        // TS file defaults
        ensureFile(fullPath, "// Auto‑generated placeholder\n");
      }
    }
  }

  console.log("\n----------------------------------------");
  console.log("✅ Auto‑repair complete — your backend structure is now correct.");
  console.log("----------------------------------------\n");
}

autoRepair();
