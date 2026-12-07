import { execFileSync } from 'node:child_process';
import path from 'node:path';

const root = process.cwd();
const corpus = path.join(root, 'tests/reverse/grounding-corpus');
const cli = path.join(root, 'dist/cli-main.js');
const expected = path.join(corpus, 'expected.json');
const cwd = '/workspace/tests/reverse/grounding-corpus';

if (process.env.REVERSE_MODE !== 'CONTROLLED_EXECUTION'
    || process.env.REVERSE_COMMAND_ALLOWLIST !== 'node'
    || process.env.REVERSE_CWD_ROOT !== cwd) {
    throw new Error('Controlled Docker environment does not match the exact G0 allowlist.');
}

function invoke(args) {
    const output = execFileSync(process.execPath, [cli, ...args, '--json'], {
        cwd: root,
        env: process.env,
        encoding: 'utf8',
        maxBuffer: 1024 * 1024
    });
    return JSON.parse(output.trim());
}

const benchmark = invoke([
    'benchmark', '--command', 'node', '--arg', 'stable-output.mjs',
    '--cwd', cwd, '--timeout', '5000', '--repeat', '10',
    '--label', 'G0-05-runner-noise'
]);
const stats = benchmark.findings?.[0];
if (benchmark.status !== 'completed' || !stats
    || stats.repetitionsCompleted !== 10 || stats.successfulRuns !== 10) {
    throw new Error('Controlled Docker benchmark did not complete ten successful repetitions: '
        + JSON.stringify(benchmark));
}
const cv = stats.meanDurationMs > 0
    ? (stats.stddevMs / stats.meanDurationMs) * 100
    : null;

const validation = invoke([
    'validate', '--command', 'node', '--arg', 'stable-output.mjs',
    '--cwd', cwd, '--expected', expected, '--timeout', '5000', '--repeat', '1'
]);
const validationPassed = validation.status === 'completed'
    && validation.findings?.[0]?.passed === true;
if (!validationPassed) {
    throw new Error('Controlled Docker validation failed: ' + JSON.stringify(validation));
}

console.log('AETHER_GROUND_BENCHMARK_RESULT=' + JSON.stringify({
    repetitions: stats.repetitionsCompleted,
    successfulRuns: stats.successfulRuns,
    meanDurationMs: stats.meanDurationMs,
    medianDurationMs: stats.medianDurationMs,
    stddevMs: stats.stddevMs,
    coefficientVariationPct: cv,
    environmentNoiseDetected: stats.environmentNoiseDetected ?? null
}));
console.log('AETHER_GROUND_VALIDATE_RESULT=' + JSON.stringify({
    status: validation.status,
    passed: validationPassed,
    checks: validation.findings[0].checks
}));
