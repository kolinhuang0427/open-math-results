# Independent Zero-Float Verification (`check-3`)

**Target:** `targets/madelaine-1303.0041-nl-in-l/`  
**Verdict:** **PASS** (mathematical proof airtight; **1 required editorial cleanup before publishing:** remove draft self-correction lines `PROOF.md` L108–113!)  
**Date (UTC):** 2026-12-13  

## 1. Primary-Source Verbatim Check (`tools/.arxiv_cache/eprint/1303.0041/CSRcycles_final-ext.tex`)

- **Conjecture (`TARGET.md` L13, `PROOF.md` L5 vs `CSRcycles_final-ext.tex` L357):** Exact verbatim match (*"Finally, we conjecture that none of the NL cases are NL-hard, and that most likely our dichotomy can be perfected to L/ Pspace-complete."*).
- **Completeness of `NL` case list (`thm:over4` L293 & Theorem 2 L302–307):**
  - `m = 3`: `C_{001}`, `C_{011}`, `C_{111}` — all covered (`C_{000}` is `PSPACE`-C).
  - `m = 4`: `C_{0000}`, `C_{0001}`, `C_{0011}`, `C_{0111}` — all covered (`C_{0101}` and `C_{1111}` are `PSPACE`-C).
  - `m >= 5` even (`m = 2k, k >= 3`): `C_{0^{2k}}`, `C_{0^{2k-1}1}` — all covered.
  - `m >= 5` odd (`m = 2i+1, i >= 2`): `C_{0^{2i}1}`, `C_{0^{2i-1}11}` — all covered.
- **Scope note:** Honestly proves the first clause (`NL` cases are all in `L`, hence not `NL`-hard unless `L = NL`) and excludes the second clause (`PSPACE`-completeness of `prop:odds`, `prop:evens`, `prop:evens2`).
- **Coverage note:** Verified locally against `arXiv:1303.0041v1` (`CSRcycles_final-ext.tex`); LNCS *CSR 2013* proceedings PDF not inspected here.

## 2. Independent Zero-Float Script (`notes/check-check-3.py`)

Written strictly from `CSRcycles_final-ext.tex` and `PROOF.md` definitions **before** reading or running `verify.py`. Pure Python stdlib `int` arithmetic (AST-verified: `floats: []`, `div_ops: 0`, `float/Decimal: []`).

Command:
`.venv/bin/python -B -W error -u targets/madelaine-1303.0041-nl-in-l/notes/check-check-3.py` -> **exit 0, `CHECK-3 ALL CHECKS PASSED`**

Checks performed:
1. **`C_{0111}` 64-entry Hubie polymorphism (L178):** Idempotent, all 3 binary maps with `c = 3` surjective (all L179 witnesses match), preserves all `11^3 = 1,331` edge triples.
2. **Lemma 3 (`pmaj_loop0` on `P_{0^k 1}`):** Majority axioms + all `(2k+1)^3` edge triples verified exhaustively for `k = 1..6` (`27, 125, 343, 729, 1331, 2197` triples).
3. **Lemma 6 & cycle surjective homomorphisms:** Verified `h : (P_{0^k 1})^2 ->> Q_k`, `(P_{0^k 1})^2 ->> C_{0^{2k-1}1} ->> P_{0^k 1}`, `(P_{0^i 1})^2 ->> C_{0^{2i}1} -> C_{0^{2i-1}11} ->> P_{0^i 1}` for `k, i = 2..10`, and `(K_2)^k ->> C_{0^{2k}} ->> K_2` for `k = 2..5`.
4. **Logspace decision algorithms vs exact recursive minimax QCSP evaluator** (with equalities, self-loops, reversed edges, `0/1/2/3+` universals): `1,230/1,230` exact matches (`C_{001}` 160, `C_{011}` 160, `C_{0000}/K_2` 160, `C_{0011}` 200, `C_{0111}` 160, `P_{01}` 160, `P_{001}` 140, `P_{0001}` 90).

## 3. Line-by-Line Audit of `PROOF.md`

- **L25–30 (Lemma 1 equality elimination in `L`):** Sound (`USTCON` computes min reachable index; `|B| >= 2` handles two universals or `E < A`; `L^L = L`).
- **L42–66 (Lemma 2 `2`-collapsibility & blowup `G_S`):** Sound for both majority and idempotent Hubie (`c`) variants; causality preserved because `\tau^{(i)}(u)` depends only on `\tau(u)`; `|V(G_S)| <= |B|^2 n` implicitly computable in `O(log n)` space.
- **L74–99 (Lemma 3 `pmaj_loop0`):** Sound across all subcases (`s >= 2`, `s = 1`, `s = 0`).
  - *Tiny phrasing note at L89:* Add `(since b_2 \ne b_1 = 1)` right after `Otherwise b_2 \ge 2`.
- **L101–128 (Lemma 4 walk characterization & L130–131 Corollary 5):** Math at L114–126 and L130–131 is completely sound (range, extension, Cases A/B/C incl. self-loops, and `O(k log n) = O(log n)` walk enumeration for `0 <= L <= 2k`).
  - **REQUIRED EDITORIAL CLEANUP at L108–113:** Draft self-correction lines (`d_p(v) := min ... Wait — check the orientation! ... STOP AND CATCH: ...`) are still left inside `PROOF.md`! Delete L108–113 (and remove trailing `!` at L117) before blind audit / publication.
- **L139–160 (Lemma 6 & Case 2 reductions):** Sound (`h` surjective & preserves all edges; `C_{0^{2k-1}1}`, `C_{0^{2i}1}`, `C_{0^{2i-1}11}`, `C_{0^{2k}}` reductions and `QCSP(K_2)` `USTCON` conditions (a)–(b) exact).
- **L164–184 (Case 3 small cycles):** Sound (`C_{111}`, `C_{011}`, `C_{001}`, `C_{0011}` (i)–(iii), and `C_{0111}` Hubie `c=3` + `G[R]` `USTCON` (i)–(ii)).

## 4. Finder's `verify.py`

Run after independent check:
`.venv/bin/python -B -W error -u targets/madelaine-1303.0041-nl-in-l/verify.py` -> **exit 0, `PASS (all polymorphisms, surjective homomorphisms, and exact QCSP L algorithms verified)`**.  
AST check on `verify.py`: `div_ops: 0`, `float/Decimal: []`, `floats: [444, 448]` (inspected: solely `rng.random() < 0.7` and `rng.random() < 0.4` for random test-instance generation, zero floating point in any mathematical check).
