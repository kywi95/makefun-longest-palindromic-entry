import * as fs from "fs";
const name = fs.readdirSync("/input")[0];
const text = fs.readFileSync("/input/" + name, "utf8");
const lines = text.split("\n");
if (lines[lines.length - 1] === "") lines.pop();
function longest(s: string): number {
  if (!s) return 0;
  const t = "#" + [...s].join("#") + "#";
  const p = new Array(t.length).fill(0);
  let c = 0, r = 0, best = 0;
  for (let i = 0; i < t.length; i++) {
    if (i < r) p[i] = Math.min(r - i, p[2 * c - i]);
    while (i - p[i] - 1 >= 0 && i + p[i] + 1 < t.length && t[i - p[i] - 1] === t[i + p[i] + 1]) p[i]++;
    if (i + p[i] > r) { c = i; r = i + p[i]; }
    if (p[i] > best) best = p[i];
  }
  return best;
}
fs.mkdirSync("/output", { recursive: true });
fs.writeFileSync("/output/" + name.replace(/\.in$/, ".out"), lines.map(longest).join("\n") + "\n");
