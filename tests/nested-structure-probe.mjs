import { execFileSync } from 'node:child_process';
import { mkdtemp, mkdir, writeFile, symlink, rm } from 'node:fs/promises';
import os from 'node:os';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const fixture = await mkdtemp(path.join(os.tmpdir(), 'reverse-nested-probe-'));
const run = (label, command, args, options = {}) => {
    try {
        execFileSync(command, args, { cwd: fixture, stdio: 'inherit', ...options });
    } catch (error) {
        throw new Error(`${label} failed: ${error.message}`);
    }
};
try {
    const files = {
        'package.json': JSON.stringify({
            name: 'reverse-nested-fixture', version: '1.0.0', type: 'module',
            files: [], scripts: {}
        }),
        'src/main.ts': 'import { answer } from "./nested/index.js";\nexport const result = answer;\n',
        'src/nested/index.ts': [
            'import { left } from "../alpha/shared.js";',
            'import { right } from "../beta/shared.js";',
            'import { deep } from "./deep/value.js";',
            'export const answer = left + right + deep;',
            ''
        ].join('\n'),
        'src/nested/deep/value.ts': 'export const deep = 39;\n',
        'src/alpha/shared.ts': 'export const left = 1;\n',
        'src/beta/shared.ts': 'export const right = 2;\n',
        'tests/nested/check.ts': 'export const checkValue: number = 1;\n',
        'tsconfig.json': JSON.stringify({
            compilerOptions: {
                target: 'ES2022', module: 'NodeNext', moduleResolution: 'NodeNext',
                rootDir: 'src', outDir: 'dist', strict: true, types: []
            },
            include: ['src/**/*.ts']
        }, null, 2),
        'biome.json': JSON.stringify({
            root: true,
            vcs: { enabled: false },
            files: { includes: ['src/*.ts', 'src/**/*.ts', 'tests/*.ts', 'tests/**/*.ts'] },
            formatter: { enabled: false },
            assist: { enabled: false },
            linter: { enabled: false }
        }, null, 2),
        'knip.json': JSON.stringify({
            entry: ['src/main.ts', 'tests/nested/check.ts'],
            project: ['src/**/*.ts', 'tests/**/*.ts']
        }, null, 2)
    };
    for (const [name, content] of Object.entries(files)) {
        const file = path.join(fixture, name);
        await mkdir(path.dirname(file), { recursive: true });
        await writeFile(file, content);
    }

    const requireTools = process.env.REVERSE_NESTED_REQUIRE_TOOLCHAIN === '1';
    const bin = name => path.join(ROOT, 'node_modules', '.bin', name);
    if (requireTools) {
        run('TypeScript recursive include', bin('tsc'), ['--project', 'tsconfig.json', '--noEmit']);
        run('Biome recursive include', bin('biome'), ['check', 'src/main.ts', 'src/nested/index.ts', 'src/nested/deep/value.ts', 'src/alpha/shared.ts', 'src/beta/shared.ts', 'tests/nested/check.ts'], {
            env: { ...process.env, BIOME_CONFIG_PATH: path.join(fixture, 'biome.json') }
        });
        run('Knip recursive project', bin('knip'), ['--config', 'knip.json']);
        run('Recursive size gate', process.execPath, [path.join(ROOT, 'tests/size-gate.mjs')], {
            env: { ...process.env, REVERSE_GATE_ROOT: fixture }
        });
        run('Recursive format gate', process.execPath, [path.join(ROOT, 'tests/format-check.mjs')], {
            env: { ...process.env, REVERSE_FORMAT_ROOT: fixture }
        });
    }

    const cycle = path.join(fixture, 'src/nested/deep/cycle');
    await symlink(path.join(fixture, 'src'), cycle, 'dir');
    run('Nested structure/import checker', process.execPath, [
        path.join(ROOT, 'tests/check-structure.mjs')
    ]);
    console.log(requireTools
        ? 'nested source fixture passed: tsc, Biome, Knip, size, format, structure'
        : 'nested source fixture passed: structure');
} finally {
    await rm(fixture, { recursive: true, force: true });
}
