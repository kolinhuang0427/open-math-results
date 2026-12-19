# Independent Check Report (`check-2`): `thomason-1511.00270-path-realize`

- **Checker:** `check-2`
- **Checked UTC:** `2026-12-12T05:06Z`
- **Verdict:** **PASS** (0 defects, 0 nits; primary-source fidelity PASS on `arXiv:1511.00270v1`; Theorem 1 and Remark L84 audited line-by-line; independent zero-float exact verifier PASS; `arXiv:2510.09128v2` attribution cleanly disclosed for Gate 2 / triage novelty check)
- **Author's `verify.py` read?** **No** — verifier [`check-2-verify.py`](check-2-verify.py) was written from scratch directly from `arXiv:1511.00270v1` (`problemcollection.tex`) and [`PROOF.md`](../PROOF.md).

## 1. Primary-Source Fidelity Check (`arXiv:1511.00270v1`)

Inspected `problemcollection.tex` §8.2 L770–795 (unpacked from `arXiv:1511.00270.src`):
- **Verbatim match:** Andrew Thomason (by proxy) problem at L778–786 matches [`TARGET.md`](../TARGET.md) and [`PROOF.md`](../PROOF.md) verbatim.
- **Note on simplicity:** As disclosed in `TARGET.md` L27 / `PROOF.md` L11, "graph" means finite simple graph (no loops, no parallel edges), which is used in the final step `s_{t,i} = s_{t,j}` contradiction (L81).
- **Attribution note (for Gate 2 / triage):** [`TARGET.md`](../TARGET.md) L33 and [`PROOF.md`](../PROOF.md) L19 explicitly credit the `(o, m_x, s_{t,i}, w_t)` gadget to Bodirsky & Guzmán-Pro (`arXiv:2510.09128v2`, Dec 2026, line-graph sandwich problem).
- **Proof audit:** `NP` membership (`|V| <= 2|E|`, `k <= |E|`), `Monotone NAE-3-SAT <=_L PATH-REAL` (length `2` and `3`, distinct edge elements per sequence, handles repeated variables inside a triple), completeness (distinct 2-element sets, 3-/4-vertex simple paths), soundness (pigeonhole on `|w_t| = 2` + simplicity), and the length-`<= 4` general line-graph sandwich remark (L84) are all 100% sound.

## 2. Independent Mechanical Verification

Pure Python stdlib (zero floats):
1. Built `(E, P)` from scratch and verified path lengths `2, 3`, distinctness, counts `1 + |U| + 4|T|` and `|U| + 6|T|`, and constructive simple-graph witnesses for all `5` SAT instances (incl. repeated-variable `(0,0,1)`, `K_4^{(3)}`, `K_5^{(3)} - e`, and `4`-var cycle).
2. Ran an independent general endpoint-pair backtracking solver (assigning `2`-element vertex subsets directly with zero `NAE` branching) on all `|T| <= 4` instances (matching `NAE` truth identically, incl. UNSAT `(0,0,0)` and `K_4^{(3)}` SAT), verified `K_5^{(3)}` non-2-colourable, and verified the L84 length-4 non-edge encoding forces disjoint endpoints.

### Exact Command & Output

```text
$ .venv/bin/python -B -W error -u targets/thomason-1511.00270-path-realize/notes/check-2-verify.py
CHECK PASS: Monotone NAE-3-SAT -> PATH-REAL (len 2,3) verified across 7 instances (sat=5, unsat=2; constructive witnesses, exact backtracking on |T|<=4, K_5^(3) non-2-col, and L84 len-4 remark)
PASS
```

Exit code: `0` (4.5s; zero warnings).
