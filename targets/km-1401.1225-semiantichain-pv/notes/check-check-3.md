# Independent Zero-Float, Unichain-Cover, Exact Dual & Raw RC2 Verification (`check-3`)

**Target:** `targets/km-1401.1225-semiantichain-pv/`  
**Verdict:** **PASS** (zero gaps, zero flaws, zero typos!)  
**Date (UTC):** 2026-12-13  

## 1. Primary-Source Verbatim & Dedup Check

- **Untruncated `origin/main:RESULTS.md` & `ls targets/`:** `0` collisions (`1401.1225`, `semiantichain`, `unichain`, `saks-west`, `knauer matecki`, `bosek felsner`).
- **Verbatim match (`tools/.arxiv_cache/eprint/1401.1225/full-semi-uni-arxiv.tex` L789–794):** Exact match (*"How hard are the optimization problems of determining the size of a largest semiantichain or a smallest unichain covering for a given $P \times Q$? What is the complexity of deciding whether $P \times Q$ satisfies the Saks-West Conjecture? In particular, what can be said about the above questions in the case that $Q$ is the poset $V$ from Figure~\ref{fig:bad-exm}."*).
- **Scope exclusions (`TARGET.md` L16, `PROOF.md` §4 L343–346):** Honestly excludes computing `theta(G_P □ G_Q)` in general, the fixed-`V` specialization `Q = V`, and the induced-exclusion characterization of `d`-decomposability (`L783–787`).

## 2. Independent Zero-Float Verification (`notes/check-check-3.py`)

Written strictly from `1401.1225v1` and `PROOF.md` **before** reading or running `verify.py`. Pure Python stdlib `int`/`Fraction` + `pysat` `RC2`/`Cadical195` (AST-verified: `floats: []`, `div_ops: 0`, `float/Decimal: []`).

Command:
`.venv/bin/python -B -W error -u targets/km-1401.1225-semiantichain-pv/notes/check-check-3.py` -> **exit 0, `CHECK-3 ALL CHECKS PASSED`**
- **Lemma 2.1 (Explicit Unichain Covers):** Verified `U_2` (`209` unichains, `41` horizontal matchings + `168` vertical chains) covers all `580` points of `W_{4,3,2,1} x H_2`, and `U_3` (`124` unichains from `21` chains) covers all `370` points of `W_{4,3,2,1} x H_3^int`, cell-by-cell.
- **Lemma 2.2 (Exact `Fraction` Fractional Dual):** Verified `f(q, r) in {0, 1/3, 1/2, 1}` sums to `1` at every vertex, `<= 1` on EVERY maximal chain of `H_2` and `H_3(a, b, c)` (including attachment chains `a < A_1, b < A_2, c < A_3`), and totals `209` on `H_2` and `124` on `H_3^int`.
- **Lemma 2.3 (`H_2` Characterization):** Exhaustive `RC2/Cadical195` across ALL `25/25` pairs `(c(x), c(xb)) in {0..4}^2` confirms `W <= 209` and `W == 209 <=> (c(x), c(xb)) in {(1, 2), (2, 1)}`.
- **Lemma 2.4 (`H_3` Characterization):** Exhaustive `RC2/Cadical195` across ALL `8/8` triples `(c(a), c(b), c(c)) in {1, 2}^3` confirms `W_int <= 124` and `W_int == 124 <=> (c(a), c(b), c(c)) != (1, 1, 1)`.
- **Theorem 1 (`Claim 1.1`, `MIS` reduction `W_{3,2,1} x Q(G)`):** Exact `alpha = 2n + 249m + alpha(G)` verified via `RC2/Cadical195` on `K_2` (`254`), `P_3` (`506`), `C_3` (`754`), `C_4` (`1006`), `K_4` (`1503`), **AND** direct **RAW product graph** `G_{W_{3,2,1}} □ G_{Q(K_2)}` (`588` vertices, zero Prop. 1 shortcut) -> `alpha = 254 == 254`!

## 3. Line-by-Line Audit of `PROOF.md`

- **L34–49 (Props. 1–2):** Sound.
- **L55–124 (Theorem 1 & Claim 1.1):** Sound (`|Q(G)| = n + 96m`, height `2`, Stages 1–3 every single case & net-change bound verified; `APX`-hardness via `Delta <= 4` L-reduction).
- **L130–332 (Theorem 2, Lemmas 2.1–2.4):** Sound (`NP` membership via `(S, U)` with `|S| = |U|`; zero cross-gadget transitivity & height `4`; exact `theta = 209n + 124m` identically; Lemmas 2.3–2.4 complementary slackness & deviation accounting verified airtight).

## 4. Finder's `verify.py`

Run after independent check:
`.venv/bin/python -B -W error -u targets/km-1401.1225-semiantichain-pv/verify.py` -> **exit 0, `ALL STAGES PASSED 100.000%`** (Stage 0 AST purity, Stage 1a raw `588`-v product + `6/6` graphs, Stage 2 `H_2`/`H_3`, Stage 3 `6/6` end-to-end `3-SAT -> Saks-West`, Stage 4 `P_9 x V` exact gap `12 < 25/2 < 13`).  
AST check on `verify.py`: `floats: []`, `div_ops: 0`, `float/Decimal: [51]` (line 51 is `isinstance(node.value, float)` inside `check_self_ast()` itself).
