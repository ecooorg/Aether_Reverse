import assert from 'node:assert/strict';
import test from 'node:test';
import { analyzeKnowledgeContradictions, type KnowledgeFact } from '../dist/unified-compatibility.js';
function fact(id: string, family: KnowledgeFact['family'], claimValue?: string, scopeKey = 'target-a'): KnowledgeFact {
    return {
        id,
        family,
        fact: 'synthetic compatibility assertion',
        source: 'test fixture',
        license: 'test',
        retrievedAt: '2026-12-09',
        scope: 'test target',
        confidence: 0.8,
        ...(claimValue ? { claimKey: 'abi', scopeKey, claimValue } : {}),
    };
}
test('structured compatibility contradictions are advisory and never choose a winner', () => {
    const report = analyzeKnowledgeContradictions([
        fact('win-x64', 'windows', 'x64'),
        fact('linux-arm', 'linux', 'arm64'),
        fact('win-x64-copy', 'windows', 'x64'),
    ]);
    assert.equal(report.status, 'advisory');
    assert.equal(report.contradictions.length, 1);
    assert.equal(report.contradictions[0].claimKey, 'abi');
    assert.equal(report.contradictions[0].scopeKey, 'target-a');
    assert.deepEqual(report.contradictions[0].factIds, ['linux-arm', 'win-x64', 'win-x64-copy']);
    assert.deepEqual(report.contradictions[0].values.map(value => value.value), ['arm64', 'x64']);
    assert.equal('winner' in report.contradictions[0], false);
});
test('same claim values and distinct scopes are not reported as contradictions', () => {
    const report = analyzeKnowledgeContradictions([
        fact('a', 'windows', 'x64', 'target-a'),
        fact('b', 'linux', 'x64', 'target-a'),
        fact('c', 'mac', 'arm64', 'target-b'),
    ]);
    assert.equal(report.contradictions.length, 0);
});
test('built-in knowledge facts use structured scopes and remain non-contradictory', () => {
    const report = analyzeKnowledgeContradictions();
    assert.equal(report.status, 'advisory');
    assert.equal(report.examinedFacts, 4);
    assert.equal(report.unstructuredFacts, 0);
    assert.equal(report.contradictions.length, 0);
    const unstructured = analyzeKnowledgeContradictions([fact('prose-only', 'windows')]);
    assert.equal(unstructured.unstructuredFacts, 1);
    assert.ok(report.limitations.some(item => item.includes('prose is not interpreted')));
});
test('contradiction analysis rejects duplicate IDs and invalid confidence', () => {
    const duplicate = fact('same', 'windows', 'x64');
    assert.throws(() => analyzeKnowledgeContradictions([duplicate, duplicate]), /duplicate/);
    assert.throws(() => analyzeKnowledgeContradictions([{ ...duplicate, id: 'bad', confidence: 2 }]), /confidence/);
});
