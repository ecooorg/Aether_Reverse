# Retired legacy target: arena_target

**Status: RETIRED — DO NOT USE.**

`arena_target/` is a historical compatibility artifact from the previous
one-opponent-copy Arena workflow. It is not a canonical target, is not synchronized,
and must not receive new proposals or accepted changes.

The only canonical experimental snapshots are:

- `twin_genesis/` — pinned source copy of Aether_Genesis.
- `twin_revers/` — pinned source copy of Aether_Reverse.

Both Genesis and Reverse process the same strategic packages against both twins.
This produces four independent executor/target lanes. See
`docs/STRATEGIC_EVOLUTION_INJECTIONS.md` and the canonical Aether
`docs/SIIE_FOUR_LANE_EVOLUTION.md`.

This directory is retained temporarily as a legacy code snapshot only. Its historical MANIFEST.json and APPLIED.json metadata are preserved privately in ecooorg/Aether-data under archive/superseded-docs/Aether_Reverse/arena_target/. Legacy sync/apply workflows are disabled. Do not restore them or redirect them to live source trees.
