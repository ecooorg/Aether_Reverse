import test from 'node:test';
import assert from 'node:assert/strict';
import { buildCompatibilityKnowledgeBase, allSourcedCompatibilityTables } from '../dist/compatibility-knowledge-base.js';

test('compatibility knowledge base includes sourced tables from all four platform families', () => {
    const report = buildCompatibilityKnowledgeBase();
    assert.equal(report.schemaVersion, '1.0');
    assert.deepEqual(Object.keys(report.familyCounts).sort(), ['android', 'linux', 'mac', 'windows']);
    assert.ok(report.tableCount >= 8);
    assert.ok(report.entryCount >= 20);
    assert.equal(allSourcedCompatibilityTables().length, report.tableCount);
    assert.deepEqual(report.validationErrors, []);
    assert.ok(report.records.every(item => item.id && item.fact && item.source && item.license && item.retrievedAt));
});

test('compatibility contradictions are based on explicit structured claims', () => {
    const report = buildCompatibilityKnowledgeBase();
    assert.ok(report.structuredClaims.every(item =>
        typeof item.claimKey === 'string'
        && typeof item.scopeKey === 'string'
        && typeof item.claimValue === 'string'
    ));
    assert.ok(Array.isArray(report.contradictions.contradictions));
    assert.ok(report.limitations.some(item => item.includes('prose is never interpreted')));
});
