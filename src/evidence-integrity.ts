import { createHmac, timingSafeEqual } from 'node:crypto';
import { result } from './core-types.js';
import { EvidenceEngine, type ResearchSession } from './evidence-engine.js';
const GENESIS = '0'.repeat(64);
const SHA256_HEX = /^[a-f0-9]{64}$/;
/** Recompute and verify the hash chain via EvidenceEngine rules. */
export function verifyHashChain(session: ResearchSession) {
    return new EvidenceEngine().verifyResearchSession(session);
}
/** HMAC-SHA256 signature over the terminal chain hash using REVERSE_EVIDENCE_KEY. */
export function signSession(session: ResearchSession, key = process.env.REVERSE_EVIDENCE_KEY): ResearchSession {
    const chain = verifyHashChain(session);
    const terminal = session.entries?.length
        ? session.entries[session.entries.length - 1].hash
        : GENESIS;
    if (!key || !chain.valid) {
        return {
            ...session,
            integrity: {
                valid: chain.valid,
                checkedEntries: chain.checkedEntries,
                errors: [
                    ...chain.errors,
                    ...(!key ? ['No REVERSE_EVIDENCE_KEY set; signature omitted.'] : []),
                    ...(!chain.valid ? ['Cannot sign an invalid research-session hash chain.'] : [])
                ]
            }
        };
    }
    const sig = createHmac('sha256', key).update(terminal).digest('hex');
    return {
        ...session,
        integrity: {
            valid: chain.valid,
            checkedEntries: chain.checkedEntries,
            errors: chain.errors,
            signature: sig,
            algorithm: 'hmac-sha256',
            terminalHash: terminal
        }
    };
}
export function verifySessionSignature(session: ResearchSession, key = process.env.REVERSE_EVIDENCE_KEY) {
    const chain = verifyHashChain(session);
    const integrity = session.integrity;
    if (!key) {
        return result(session.session_id, 'verify_evidence_integrity', [{
                chainValid: chain.valid,
                signatureValid: false,
                signed: false
            }], {
            status: 'partial',
            limitations: [
                'REVERSE_EVIDENCE_KEY not set; cannot verify signature.',
                ...chain.errors
            ],
            coverage: {
                examined: true,
                complete: false,
                notes: [`checkedEntries=${chain.checkedEntries}`]
            }
        });
    }
    const actualTerminal = session.entries?.length
        ? session.entries[session.entries.length - 1].hash
        : GENESIS;
    const claimedTerminal = integrity?.terminalHash;
    const terminalHashMatches = claimedTerminal === undefined || claimedTerminal === actualTerminal;
    const algorithm = integrity?.algorithm ?? 'hmac-sha256';
    const algorithmValid = algorithm === 'hmac-sha256';
    const actual = integrity?.signature;
    const signatureWellFormed = typeof actual === 'string' && SHA256_HEX.test(actual);
    const expect = createHmac('sha256', key).update(actualTerminal).digest();
    let signatureValid = false;
    if (chain.valid && terminalHashMatches && algorithmValid && signatureWellFormed) {
        try {
            signatureValid = timingSafeEqual(Buffer.from(actual!, 'hex'), expect);
        }
        catch {
            signatureValid = false;
        }
    }
    const valid = chain.valid && terminalHashMatches && algorithmValid && signatureValid;
    const limitations = [
        ...(!chain.valid ? ['Research-session hash chain is invalid.'] : []),
        ...(!terminalHashMatches ? ['Signed terminal hash does not match the verified hash chain.'] : []),
        ...(!algorithmValid ? ['Unsupported evidence signature algorithm.'] : []),
        ...(!signatureValid ? ['Signature missing, malformed or mismatch.'] : []),
        ...chain.errors
    ];
    return result(session.session_id, 'verify_evidence_integrity', [{
            chainValid: chain.valid,
            terminalHashMatches,
            signatureValid,
            signed: signatureWellFormed,
            algorithm
        }], {
        status: valid ? 'completed' : 'partial',
        limitations,
        coverage: {
            examined: true,
            complete: valid,
            notes: [`checkedEntries=${chain.checkedEntries}`]
        }
    });
}
