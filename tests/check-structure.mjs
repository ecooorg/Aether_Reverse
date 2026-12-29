#!/usr/bin/env node
// Repository integrity checks: nested paths are supported; imports must remain inside src/.
import { readdirSync, readFileSync, existsSync, realpathSync, statSync } from 'node:fs';
import path from 'node:path';
import { execFileSync } from 'node:child_process';

const built = process.argv.includes('--built');
const errors = [];
const IGNORE = new Set([
  'node_modules', '.git', 'dist', 'dist-tests', '.reverse', 'coverage',
  'ci-logs', '.tmp-pack', '.tmp-consumer', 'reports', '.stryker-tmp', 'archive'
]);

function walk(dir, acc = []) {
  for (const entry of readdirSync(dir, { withFileTypes: true })) {
    if (IGNORE.has(entry.name) || entry.isSymbolicLink()) continue;
    const file = path.join(dir, entry.name);
    if (entry.isDirectory()) walk(file, acc);
    else if (entry.isFile()) acc.push({ p: file });
  }
  return acc;
}
const files = walk('.');

// 1. Markdown links
for (const { p } of files.filter(file => file.p.endsWith('.md'))) {
  const text = readFileSync(p, 'utf8').replace(/```[\s\S]*?```/g, '');
  for (const match of text.matchAll(/\[[^\]]*\]\(([^)\s]+)\)/g)) {
    const href = match[1].split('#')[0];
    if (!href || /^[a-z][a-z0-9+.-]*:/i.test(href)) continue;
    if (!existsSync(path.join(path.dirname(p), href))) {
      errors.push(`${p}: broken link -> ${match[1]}`);
    }
  }
}

// 2. Recursive src import graph; ../ is allowed only while it remains inside src/.
const srcDir = 'src';
if (existsSync(srcDir)) {
  const srcRoot = realpathSync(path.resolve(srcDir));
  const sources = files.filter(file => file.p.startsWith(srcDir + path.sep)
    && file.p.endsWith('.ts'));
  for (const { p: file } of sources) {
    const text = readFileSync(file, 'utf8');
    for (const match of text.matchAll(
      /(?:from\s+|import\(\s*|export\s+\*\s+from\s+)['"]([.]{1,2}\/[^'"]+)['"]/g
    )) {
      const base = path.resolve(path.dirname(file), match[1]);
      const candidates = path.extname(base) === '.js'
        ? [base.slice(0, -3) + '.ts']
        : path.extname(base) ? [base] : [base + '.ts', path.join(base, 'index.ts')];
      const target = candidates.find(candidate =>
        existsSync(candidate) && statSync(candidate).isFile()
      );
      if (!target) {
        errors.push(`${file}: unresolved import ${match[1]}`);
        continue;
      }
      const resolved = realpathSync(target);
      const relative = path.relative(srcRoot, resolved);
      if (relative === '..' || relative.startsWith('..' + path.sep) || path.isAbsolute(relative)) {
        errors.push(`${file}: import leaves src/: ${match[1]}`);
      }
    }
  }
}

// 3. package.json targets
const pkg = JSON.parse(readFileSync('package.json', 'utf8'));
for (const file of pkg.files ?? []) {
  if (file === 'dist' && !built) continue;
  if (!existsSync(file)) errors.push(`package.json "files" lists "${file}" but it does not exist`);
}
if (built) {
  const targets = [
    ...Object.values(pkg.bin ?? []), pkg.exports?.['.']?.default,
    pkg.exports?.['.']?.types, pkg.main
  ].filter(Boolean);
  for (const target of targets) {
    if (!existsSync(target)) errors.push(`package.json points at missing file: ${target}`);
  }
}
for (const script of Object.values(pkg.scripts ?? {})) {
  for (const match of String(script).matchAll(/(?:node|tsx)\s+((?:dist|src|tests)\/[\w./*-]+)/g)) {
    if (!match[1].includes('*') && !existsSync(match[1])
      && !(match[1].startsWith('dist') && !built)) {
      errors.push(`package.json script references missing ${match[1]}`);
    }
  }
}
for (const workflow of files.filter(file => file.p.startsWith('.github')
  && /\.ya?ml$/.test(file.p))) {
  for (const match of readFileSync(workflow.p, 'utf8').matchAll(/node\s+(tests\/[\w./-]+)/g)) {
    if (!existsSync(match[1])) errors.push(`${workflow.p} references missing ${match[1]}`);
  }
}

// 4. Queue policy: NEXT.md points to the one source of the state of work and keeps no list (Owner decision 2026-12-29).
const nextPlan = readFileSync('NEXT.md', 'utf8');
try {
  execFileSync(process.execPath, ['.github/scripts/agents-core-check.mjs', 'AGENTS.md'], { stdio: 'pipe' });
} catch (error) {
  errors.push(`AGENTS.md Shared Core check failed: ${String(error.stderr || error.message).trim()}`);
}
if (!nextPlan.includes('AETHER_PROGRESS.json')) errors.push('NEXT.md does not point to AETHER_PROGRESS.json');
if (/^\s*- \[[ x]\]/m.test(nextPlan)) errors.push('NEXT.md keeps a second list of tasks');
if (!nextPlan.includes('evolution_enabled: false') || !nextPlan.includes('test_evolution_enabled: false')) {
  errors.push('NEXT.md must preserve both disabled self-evolution safety flags');
}

// 5. G6 readiness UI accessibility and privacy contract.
const readinessHtml = readFileSync('aether-ui/readiness.html', 'utf8');
const readinessJs = readFileSync('aether-ui/readiness.js', 'utf8');
for (const required of ['role="status"', 'id="readiness-grid"', 'id="refresh-readiness"', 'readiness-banner']) {
  if (!readinessHtml.includes(required)) errors.push(`aether-ui/readiness.html missing ${required}`);
}
if (!readinessJs.includes('textContent') || readinessJs.includes('.innerHTML')) {
  errors.push('aether-ui/readiness.js must render untrusted GitHub data with textContent, not innerHTML');
}
if (readinessJs.includes('aether/state/') || readinessJs.includes('memory.db')) {
  errors.push('G6 public readiness UI must not request private Aether state');
}

if (errors.length) {
  for (const error of errors) console.log(`::error title=Repository structure::${error}`);
  console.error(`${errors.length} problem(s)`);
  process.exit(1);
}
console.log(`structure OK: ${files.length} files checked${built ? ' (including built targets)' : ''}`);


