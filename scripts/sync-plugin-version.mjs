import fs from 'node:fs';

const checkOnly = process.argv.includes('--check');
const pkg = JSON.parse(fs.readFileSync('package.json', 'utf8'));
const version = pkg.version;

const pluginPath = '.claude-plugin/plugin.json';
const marketplacePath = '.claude-plugin/marketplace.json';
const skillPath = 'skills/brandit/SKILL.md';

const plugin = JSON.parse(fs.readFileSync(pluginPath, 'utf8'));
const marketplace = JSON.parse(fs.readFileSync(marketplacePath, 'utf8'));
const skillContent = fs.readFileSync(skillPath, 'utf8');
const skillVersionMatch = skillContent.match(/^(\s*version:\s*)([^\r\n]+)/m);
const skillVersion = skillVersionMatch ? skillVersionMatch[2].trim() : null;

const mismatches = [];
if (plugin.version !== version) {
  mismatches.push(`${pluginPath}: ${plugin.version} !== ${version}`);
}
if (marketplace.plugins?.[0]?.version !== version) {
  mismatches.push(
    `${marketplacePath}: ${marketplace.plugins?.[0]?.version} !== ${version}`
  );
}
if (skillVersion !== version) {
  mismatches.push(`${skillPath}: ${skillVersion} !== ${version}`);
}

if (checkOnly) {
  if (mismatches.length > 0) {
    console.error('Version mismatch detected:\n' + mismatches.join('\n'));
    process.exit(1);
  }
  console.log(`All manifests are in sync at v${version}.`);
  process.exit(0);
}

plugin.version = version;
fs.writeFileSync(pluginPath, JSON.stringify(plugin, null, 2) + '\n');

if (marketplace.plugins?.[0]) {
  marketplace.plugins[0].version = version;
  fs.writeFileSync(marketplacePath, JSON.stringify(marketplace, null, 2) + '\n');
}

if (skillVersionMatch) {
  const updatedSkill = skillContent.replace(
    /^(\s*version:\s*)([^\r\n]+)/m,
    `$1${version}`
  );
  fs.writeFileSync(skillPath, updatedSkill);
}

console.log(`Synced all manifests to v${version}.`);
