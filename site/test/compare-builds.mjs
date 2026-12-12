// Compares two builds of the site, to see what a change did to the output.
//   node site/test/compare-builds.mjs <before _site> <after _site> [--show <path>]
// Build both with the same LIGHTHOUSE_NOW so that dated blocks agree. Commit
// hashes (the footer, and source links pinned to a commit) are normalised.
// Prints removed, added and changed files. The exit status is 1 when a file
// present before is missing after: a URL must never disappear.
import fs from "node:fs";
import path from "node:path";

const [before, after, ...rest] = process.argv.slice(2);
if (!before || !after) {
  console.error("usage: node compare-builds.mjs <before> <after> [--show <path>]");
  process.exit(2);
}
const show = rest[0] === "--show" ? rest[1] : "";

function files(root) {
  const out = [];
  const visit = (dir) => {
    for (const e of fs.readdirSync(path.join(root, dir), { withFileTypes: true })) {
      const rel = dir ? `${dir}/${e.name}` : e.name;
      if (e.isDirectory()) visit(rel);
      else out.push(rel);
    }
  };
  visit("");
  return new Set(out);
}

// The parts of a page that change with every commit, not with the change being compared.
const normalise = (text) => text
  .replace(/\/(blob|tree|commit)\/[0-9a-f]{7,40}\b/g, "/$1/<rev>")
  .replace(/<time datetime="[^"]*">[^<]*<\/time>, at commit <a href="[^"]*">[0-9a-f]+<\/a>/g, "<built>")
  .replace(/(sw\.js|lighthouse-[a-z]+-)[0-9a-f]{8,}/g, "$1<hash>")
  .replace(/\?v=[0-9a-f]{10}/g, "?v=<hash>")
  .replace(/\b[0-9a-f]{40}\b/g, "<rev>");

const a = files(before);
const b = files(after);
const removed = [...a].filter((f) => !b.has(f)).sort();
const added = [...b].filter((f) => !a.has(f)).sort();
const changed = [...a].filter((f) => b.has(f) && /\.(html|xml|json|js|css|webmanifest)$/.test(f))
  .filter((f) => normalise(fs.readFileSync(path.join(before, f), "utf8")) !== normalise(fs.readFileSync(path.join(after, f), "utf8")))
  .sort();

if (show) {
  const lines = (root) => normalise(fs.existsSync(path.join(root, show)) ? fs.readFileSync(path.join(root, show), "utf8") : "").split(/(?=<(?:p|li|h[1-6]|div|section|article|dt|dd|entry|meta|link|nav)\b)/);
  const x = lines(before);
  const y = lines(after);
  const setY = new Set(y);
  const setX = new Set(x);
  for (const l of x) if (!setY.has(l)) console.log(`- ${l.trim().slice(0, 400)}`);
  for (const l of y) if (!setX.has(l)) console.log(`+ ${l.trim().slice(0, 400)}`);
  process.exit(0);
}

const group = (list) => {
  const counts = new Map();
  for (const f of list) {
    const key = f.split("/").slice(0, f.startsWith("studies/") || f.startsWith("notes/") ? 2 : 1).join("/");
    counts.set(key, (counts.get(key) || 0) + 1);
  }
  return [...counts].sort((p, q) => q[1] - p[1]).map(([k, n]) => `${n} ${k}`).join(", ");
};
console.log(`before ${a.size} files, after ${b.size}`);
console.log(`removed ${removed.length}${removed.length ? ":\n  " + removed.join("\n  ") : ""}`);
console.log(`added ${added.length}${added.length ? ":\n  " + added.slice(0, 50).join("\n  ") + (added.length > 50 ? `\n  … ${added.length - 50} more` : "") : ""}`);
console.log(`changed ${changed.length}${changed.length ? ` (${group(changed)})` : ""}`);
if (changed.length && changed.length <= 60) console.log("  " + changed.join("\n  "));
process.exit(removed.length ? 1 : 0);
