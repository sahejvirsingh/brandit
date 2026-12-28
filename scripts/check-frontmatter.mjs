import fs from 'node:fs';
import path from 'node:path';

const skillsRoot = path.resolve('skills');
const skillDirs = fs
  .readdirSync(skillsRoot, { withFileTypes: true })
  .filter((d) => d.isDirectory())
  .map((d) => path.join(skillsRoot, d.name));

let failed = false;

for (const dir of skillDirs) {
  const skillFile = path.join(dir, 'SKILL.md');
  if (!fs.existsSync(skillFile)) {
    console.error(`Missing SKILL.md in ${dir}`);
    failed = true;
    continue;
  }

  const content = fs.readFileSync(skillFile, 'utf8');
  const match = content.match(/^---\r?\n([\s\S]*?)\r?\n---/);
  if (!match) {
    console.error(`Missing YAML frontmatter in ${skillFile}`);
    failed = true;
    continue;
  }

  const fm = match[1];
  const nameMatch = fm.match(/^name:\s*(.+)$/m);
  const descMatch = fm.match(/^description:\s*(.+)$/m);
  const folderName = path.basename(dir);

  if (!nameMatch || !nameMatch[1].trim()) {
    console.error(`Missing "name" in ${skillFile}`);
    failed = true;
  } else if (nameMatch[1].trim() !== folderName) {
    console.error(
      `Frontmatter name "${nameMatch[1].trim()}" does not match folder "${folderName}" in ${skillFile}`
    );
    failed = true;
  }

  if (!descMatch || descMatch[1].trim().length < 20) {
    console.error(`Missing or too-short "description" in ${skillFile}`);
    failed = true;
  }
}

if (failed) {
  process.exit(1);
}

console.log(`Frontmatter check passed for ${skillDirs.length} skill(s).`);
