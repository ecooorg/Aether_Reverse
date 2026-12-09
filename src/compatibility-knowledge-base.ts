/** Complete built-in sourced compatibility knowledge across Windows/Linux/Mac/Android. */
import type { SourcedDataTable } from './legacy-types.js';
import { validateSourcedDataTable } from './legacy-tables.js';
import { allBuiltinCompatTables } from './legacy-compat-tables.js';
import { allLinuxCompatTables } from './legacy-linux-tables.js';
import { allBuiltinMacCompatTables } from './legacy-mac-tables.js';
import { allAndroidCompatTables } from './legacy-android-tables.js';
import { analyzeKnowledgeContradictions, listKnowledgeFacts, type KnowledgeFact } from './unified-compatibility.js';
export type CompatibilityFamily = 'windows' | 'linux' | 'mac' | 'android';
export interface CompatibilityKnowledgeRecord {
    id: string;
    family: CompatibilityFamily;
    table: string;
    fact: string;
    source: string;
    license: string;
    retrievedAt: string;
    contentHash?: string;
    signature?: string;
    data?: Record<string, unknown>;
}
export interface CompatibilityKnowledgeBaseReport {
    schemaVersion: '1.0';
    tableCount: number;
    entryCount: number;
    familyCounts: Record<CompatibilityFamily, number>;
    tables: Array<{
        family: CompatibilityFamily;
        name: string;
        tableVersion: string;
    }>;
    records: CompatibilityKnowledgeRecord[];
    structuredClaims: KnowledgeFact[];
    contradictions: ReturnType<typeof analyzeKnowledgeContradictions>;
    validationErrors: string[];
    limitations: string[];
}
/** Return every built-in sourced table in stable platform/table order. */
export function allSourcedCompatibilityTables(): Array<{
    family: CompatibilityFamily;
    table: SourcedDataTable;
}> {
    return [
        ...allBuiltinCompatTables().map(table => ({ family: 'windows' as const, table })),
        ...allLinuxCompatTables().map(table => ({ family: 'linux' as const, table })),
        ...allBuiltinMacCompatTables().map(table => ({ family: 'mac' as const, table })),
        ...allAndroidCompatTables().map(table => ({ family: 'android' as const, table })),
    ];
}
/**
 * Build a deterministic KB snapshot. Only explicitly structured claim keys are
 * compared for contradictions; prose is retained as source material, never parsed.
 */
export function buildCompatibilityKnowledgeBase(): CompatibilityKnowledgeBaseReport {
    const sourced = allSourcedCompatibilityTables();
    const validationErrors: string[] = [];
    const ids = new Set<string>();
    const familyCounts: Record<CompatibilityFamily, number> = {
        windows: 0, linux: 0, mac: 0, android: 0,
    };
    const records: CompatibilityKnowledgeRecord[] = [];
    const structuredClaims = listKnowledgeFacts();
    for (const { family, table } of sourced) {
        const validation = validateSourcedDataTable(table);
        if (!validation.ok)
            validationErrors.push(`${family}/${table.name}: ${validation.errors.join('; ')}`);
        for (const entry of table.entries) {
            if (ids.has(entry.id))
                validationErrors.push(`duplicate_knowledge_id:${entry.id}`);
            ids.add(entry.id);
            familyCounts[family]++;
            records.push({
                id: entry.id,
                family,
                table: table.name,
                fact: entry.fact,
                source: entry.source,
                license: entry.license,
                retrievedAt: entry.retrievedAt,
                ...(entry.contentHash ? { contentHash: entry.contentHash } : {}),
                ...(entry.signature ? { signature: entry.signature } : {}),
                ...(entry.data ? { data: { ...entry.data } } : {}),
            });
            const data = entry.data;
            if (data && typeof data.claimKey === 'string'
                && typeof data.scopeKey === 'string'
                && typeof data.claimValue === 'string') {
                structuredClaims.push({
                    id: entry.id, family, fact: entry.fact, source: entry.source,
                    license: entry.license, retrievedAt: entry.retrievedAt,
                    scope: table.name, confidence: 0.5,
                    claimKey: data.claimKey, scopeKey: data.scopeKey, claimValue: data.claimValue,
                });
            }
        }
    }
    return {
        schemaVersion: '1.0',
        tableCount: sourced.length,
        entryCount: records.length,
        familyCounts,
        tables: sourced.map(({ family, table }) => ({
            family, name: table.name, tableVersion: table.tableVersion,
        })),
        records,
        structuredClaims,
        contradictions: analyzeKnowledgeContradictions(structuredClaims),
        validationErrors,
        limitations: [
            'Documentary compatibility facts are not proof that a runtime is installed or executable.',
            'Cross-platform contradictions are emitted only for records with explicit claimKey, scopeKey and claimValue.',
            'Unstructured source prose is never interpreted as a machine-verifiable claim.',
            'Environment image provenance and real family-specific oracle trials remain separate acceptance work.',
        ],
    };
}
