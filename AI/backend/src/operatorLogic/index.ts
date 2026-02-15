import fs from "fs";
import path from "path";

const base = path.join(__dirname, "storage");

export function loadJSON(file: string) {
  const full = path.join(base, file);
  if (!fs.existsSync(full)) return null;
  return JSON.parse(fs.readFileSync(full, "utf8"));
}

export function saveJSON(file: string, data: any) {
  const full = path.join(base, file);
  fs.writeFileSync(full, JSON.stringify(data, null, 2), "utf8");
}
