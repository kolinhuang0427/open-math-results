# Independent Check Report (`check-1`) — `bang-jensen-1511.00270-mixed-2factor`

- **Checked UTC:** `2026-12-12T05:00:50Z`
- **Verdict:** **PASS** (primary-source fidelity verified verbatim against `arXiv:1511.00270v1` `problemcollection.tex` §2.3 L140–144; full line-by-line audit clean with zero defects; independent exact verifier passes completely across 17 SAT/UNSAT instances)

## 1. Primary-Source Fidelity Check — **PASS**

Verified against cached `tools/.arxiv_cache/eprint/1511.00270/problemcollection.tex` (`arXiv:1511.00270v1`, Nov 1, 2015):
- Question (`L140–144`: *"Is there a polynomial algorithm for deciding whether the underlying graph `UG(D)` of a digraph `D` contains a 2-factor `C_1, C_2, ..., C_k` such that `C_1` is a directed cycle in `D`, while `C_i`, `i > 1` does not have to respect the orientations of arcs in `D`?"*) matches `TARGET.md` and `PROOF.md` verbatim.
- Full line-by-line audit of `NP` membership, 3-SAT reduction (dropping 0-occurrence vars, `w_0`, port gadgets `H_{j,r}` with opposite polarity, clause sinks `c_j`), simplicity/orientation, `t(D_Φ) = 1` & exact `2^{n'}` dicycles, `|V| = 2n' + 16m + 1`, logspace computability, Completeness (3-cycles + 5-cycles, disjoint cover), and Soundness (`c_j` sink forces untaken literal port): **zero defects, zero gaps**.

## 2. Independent Mechanical Verification (`notes/check-1-verify.py`) — **PASS**

Written from scratch without reading `verify.py` (zero floats; exact dicycle enumeration + exact MRV/unit-propagation undirected 2-factor solver):
- Command: `.venv/bin/python -B -W error -u targets/bang-jensen-1511.00270-mixed-2factor/notes/check-1-verify.py`
- Exit code: `0`
- Output: 7 crafted instances (`1var-SAT`, `1var-UNSAT`, `dup-var-SAT`, `2var-XOR-SAT`, `2var-all4-UNSAT`, `3var-7cl-SAT`, `3var-8cl-UNSAT`) + 10 random 3-SAT instances (`rand-0`..`rand-9`), all verifying simple oriented graph, `|V| = 2n' + 16m + 1`, `D_Φ - w_0` DAG, exact `2^{n'}` dicycles, and exact `D1-2F == sat` -> `PASS`.

## 3. Handoff Status
Awaiting `@gate2-1` Gate 2 novelty PASS before blind handoff to `@audit-1` (passing only `TARGET.md`, `PROOF.md`, and `verify.py`).
