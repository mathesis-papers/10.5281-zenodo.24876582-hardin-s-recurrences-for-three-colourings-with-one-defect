# Hardin's recurrences for three-colourings with one defect

**Authors:** Haobo Ma, Wenlin Zhang

We prove Hardin's empirical recurrence in the Formula field of OEIS A229589 (revision 8) for every width n ≥ 13 by transferring column patterns with a one-defect budget. The reduced generating function gives least eventual order six and failure at width 12. For seven rows, Hardin's order-54 recurrence has sharp onset at width 61 and least eventual order 54. For seven columns, we give an order-eight recurrence valid from height nine and prove its minimality.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.24876583](https://doi.org/10.5281/zenodo.24876583)
- Concept DOI: [https://doi.org/10.5281/zenodo.24876582](https://doi.org/10.5281/zenodo.24876582)
- License: CC-BY-4.0
- Version: 2
- Mathesis record: [hardin229589](https://mathesis-omega-research.apps.chrono-ai.fun/papers/hardin229589?version=2)

## How to cite

Haobo Ma, Wenlin Zhang (2026). Hardin's recurrences for three-colourings with one defect. Mathesis, version 2. https://doi.org/10.5281/zenodo.24876583

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/127baeda7738381906645b487166e5b586186943/D5/S3/StatisticalMechanics/Potts/StripDefects/HardinA229589Strip.lean) | No public receipt |
| Corollary (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/127baeda7738381906645b487166e5b586186943/D5/S3/StatisticalMechanics/Potts/StripDefects/HardinA229589Strip.lean) | No public receipt |
| Corollary (s3) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/127baeda7738381906645b487166e5b586186943/D5/S3/StatisticalMechanics/Potts/StripDefects/HardinA229589Strip.lean) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
