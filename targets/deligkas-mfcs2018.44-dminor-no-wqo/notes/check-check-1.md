# Gate 1 Independent Verification — `deligkas-mfcs2018.44-dminor-no-wqo`

- **Verifier:** `check-1` (Flash independent verifier)
- **Date (UTC):** `2026-12-25T16:22Z`
- **Verdict:** **PASS** (0 blocking proof defects; 3-line minor cyclic-order typo in `COUNTEREXAMPLE.md` requested to be patched before blind Pro audit)

## 1. Files, Integrity, and Hygiene

- Present: `TARGET.md` (72L), `COUNTEREXAMPLE.md` (140L), `verify.py` (524L), `notes/novelty-scout-3.md`.
- Absent: `CONTESTED.md`, `__pycache__/`, `*.pyc` (`find` returned `0`).
- YAML & hygiene: bare `status: candidate`, `owner: scout-3`, top-level `source`, `vor_url`, `license`, `identifiers`. Contains `## Scope and Non-Claims`, relative links only, no `## Literature Check`, no internal telemetry/rate-limit leaks (`grep -niE` sole hit: `TARGET.md:3:owner: scout-3`).
- Not modified: `TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py`.

## 2. Primary Source Verification (Compiled OA VoR PDF)

- Downloaded `https://drops.dagstuhl.de/storage/00lipics/lipics-vol117-mfcs2018/LIPIcs.MFCS.2018.44/LIPIcs.MFCS.2018.44.pdf` (`548,967` bytes, `HTTP 200`, 14 pages).
- Visually checked `page_image` on pp. 1 (`medium`), 3, 4, 12 (`high`), plus `page_text` on pp. 5–7:
  - **p. 1 (44:1):** Title *Directed Graph Minors and Serial-Parallel Width*, Argyrios Deligkas and Reshef Meir, MFCS 2018, LIPIcs Vol. 117, Article No. 44, pp. 44:1–44:14, `doi:10.4230/LIPIcs.MFCS.2018.44`, `CC-BY`.
  - **p. 3 (44:3):** Definition 1 (2-terminal graph, TDAG), Definition 3 (d-minor: restricted deletion, backward contraction, forward contraction), Lemma 4 — verbatim match with `TARGET.md`.
  - **p. 4 (44:4):** Definition 5 (h-embedding) and Definition 6 (d-embedding) — verbatim match with `TARGET.md`. Confirmed the VoR prose typo in Def. 6 swaps `G` and `G'`, and Fig. 1b caption confirms the intended direction (matches Def. 5, Lemma 7, and Theorem 11).
  - **p. 6 (44:6):** Definitions 12–13 (`PW(G)` and `SPW(G)`) match Proposition 1(3) exactly (`SPW` = max size of a set both serial and parallel, i.e., contained in a simple directed `s–t` path and in a minimal `s–t` cut).
  - **p. 12 (44:12):** Section 6 verbatim match: *"Finally, there is the question of whether a directed graph version of the Graph Minor Theorem holds for d-minors or d-embeddings [19]."*

## 3. Mathematical Hand-Audit

- **Construction `G_n` (`n >= 2`):** `|V_n| = 2n+2`, `|E_n| = 4n`, simple (for `n=2`, the 4 middle arcs are distinct), strictly 4-layered TDAG.
- **Proposition 1:**
  - (1) Strict 4-layering, acyclicity, and every vertex/edge on a simple `s–t` path: sound.
  - (2) Planarity: sound (circle + `s` inside + `t` outside), **modulo cyclic-order index typo** noted below.
  - (3) `PW(G_n) = 2n`: `M_n` is a minimal cut of size `2n`; for any minimal cut `C` with `|A|=a`, `|B|=b`, `k = |{(u_i,v_j) in M_n : i in A, j in B}|`, minimality excludes all `2a + 2b - k` middle arcs incident to `A ∪ B`, giving `|C| <= 2n - (a + b - k) <= 2n` since `k <= 2a` and `k <= 2b`. Sound for all `n >= 2`.
  - (3) `SPW(G_n) = 2`: witness `S = {(s,u_0), (v_1,t)}` on `s -> u_0 -> v_1 -> t` lies in `C = {(s,u_i) : i != 1} ∪ {(v_1,t), (u_1, v_{2 mod n})}`, checked to be a cut and minimal (`2 mod n != 1` for all `n >= 2`); upper bound `SPW <= 2` holds because every `s–t` path has 3 edges and `indeg(u_i) = 1`. Sound.
  - (4) Induced `G_n[U_n ∪ V_n']` is undirected `C_{2n}` and `x <_{G_n} y <=> (x,y) in E_n` for `x in U_n, y in V_n'`: sound, **modulo cyclic-order index typo** noted below.
- **Lemma 1 (Poset embedding invariance):**
  - Cases 1–2 (d-minor / butterfly minor): deletion/vertex deletion use inclusion; backward contraction of `(a,b)` with `indeg(b)=1` (including parallel copies of `(a,b)` discarded as self-loops) and forward contraction of `(a,b)` with `outdeg(a)=1` preserve acyclicity and `x <_{H'} y => φ(x) <_H φ(y)`. Sound.
  - Cases 3–4 (d-embedding / h-embedding): acyclicity preserved in d-embedding (Lemma 7); in h-embedding, any cycle created by unrestricted addition cannot be removed by additions/subdivisions/terminal extensions (including self-loops mapping to cycles of length `>= 1`), so all intermediates before DAG `G` are DAGs. Inclusion works for addition, subdivision, terminal extension; `φ(a)=a_1` works for forward split (even if all outgoing arcs move to `a_2`); `φ(a)=a_2` works for backward split. Sound.
- **Theorem 1:** `m > n` violates injectivity by vertex count; `m < n` forces `layer(φ(u_i)) = 1` and `layer(φ(v_i)) = 2`, embedding a `2m`-cycle inside `C_{2n}` (`2m < 2n`), contradiction — sound, **modulo cyclic-order index typo** noted below.
- **Corollary 1:** Holds across all five listed ambient classes `U` (closure *within `U`* requires only reflexivity/transitivity of `⪯`, not closure of `U` under `⪯`); strict monotonicity of `|V|+|E|` holds for both d-minors and d-embeddings (and butterfly minors/h-embeddings), yielding exact infinite minimal excluded set `{G_n : n >= 2}` and `2^{\aleph_0}` distinct closed classes. Sound.

## 4. Independent Clean-Room Check & Finder `verify.py` Audit

- **Clean-room script** (`scratch/check_deligkas18.py`, zero-float, written before reading `verify.py`):
  - Command: `.venv/bin/python -B -W error -u .../scratch/check_deligkas18.py` — **exit `0`**:
    - `G_2: PW=4 SPW=2 min_cuts=11 true_cycle_order=True paper_order_ok=True`
    - `G_3: PW=6 SPW=2 min_cuts=39 true_cycle_order=True paper_order_ok=False`
    - `G_4: PW=8 SPW=2 min_cuts=131 true_cycle_order=True paper_order_ok=False`
    - `G_5: PW=10 SPW=2 min_cuts=443 true_cycle_order=True paper_order_ok=False`
    - `G_6: PW=12 SPW=2 min_cuts=1499 true_cycle_order=True paper_order_ok=False`
    - `LEMMA1_CHECKS=137` (incl. parallel-arc multigraphs & parallel-edge backward contraction)
    - `ANTICHAN_2_TO_6_OK`
    - `G2_DMINOR_CLOSURE_STATES=60`
    - `G3_DMINOR_STATES_CHECKED=502 queue_empty=True` (no proper d-minor of `G_3` embeds `G_2`)
    - `CLEAN_ROOM_DELIGKAS18_OK`
  - Note: brute-force `2^{4n}` edge-subset enumeration matched the `(A, B)` minimal-cut family for `n = 2, 3, 4`.
- **Finder's `verify.py` (524L):**
  - External AST audit: imports `['ast', 'from:itertools', 'sys']`; hits `[(81, 'Mod'), (194, 'Mod'), (200, 'Mod'), (228, 'Mod')]` (all pure integer `% n` indexing). Zero floats/div/pow/banned names.
  - Execution: `.venv/bin/python -B -W error -u targets/deligkas-mfcs2018.44-dminor-no-wqo/verify.py` — **exit `0`**:
    - `AST_SELF_AUDIT=PASS`
    - `G_2_EXACT_CUTS_OK min_cuts=11 PW=4 SPW=2`
    - `G_3_EXACT_CUTS_OK min_cuts=39 PW=6 SPW=2`
    - `BASIC_PROPERTIES_OK n=2..8`
    - `G3_ALL_DMINORS_OK states_ge6_8=728 step_checks=3438 G2_found=False`
    - `DEMBEDDING_LEMMA_OK checks=138`
    - `POSET_ANTICHAIN_OK range=2..6 pairs=25`
    - `ALL_CHECKS_PASSED`
  - Summary alignment matches `TARGET.md:69` (`n <= 8`, exhaustive `G_3` d-minor closure; note `verify.py` keeps raw vertex IDs in `seen`, giving `728` labeled states vs. `502` relabeled states in clean-room).

## 5. Minor Defects (Non-Blocking; Recommend Fix Before Blind Pro Audit)

1. **`COUNTEREXAMPLE.md:32` (Prop. 1(2)), `:36` (Prop. 1(4)), and `:106–108` (Theorem 1):** The stated cyclic order `u_0, v_0, u_1, v_1, ..., u_{n-1}, v_{n-1}` is **not** a cycle order for `n >= 3` because `(v_0, u_1)` is not an edge of `G_n` (confirmed `paper_order_ok=False` for `n=3..6`). Since `E_n` has `(u_i, v_i)` and `(u_i, v_{(i+1) mod n})`, the correct alternating cyclic order is `v_0, u_0, v_1, u_1, ..., v_{n-1}, u_{n-1}` (or `u_0, v_1, u_1, v_2, ..., u_{n-1}, v_0`). *(Note: for `m=2`, the parenthetical `{φ(u_0),φ(v_0)}, {φ(v_0),φ(u_1)}, {φ(u_1),φ(v_1)}, {φ(v_1),φ(u_0)}` on line 108 happens to hold because `1+1 ≡ 0 (mod 2)`.)* Updating those three lines leaves every proof step and result intact.
2. **Residual:** `verify.py`'s `is_minimal_cut` operates on edge-sets rather than multiplicities (harmless because `G_n` is simple).

## 6. Gate 1 Verdict & Handoff

**PASS** (minor 3-line cyclic-order fix requested for `scout-3` prior to blind Pro audit). Ready for Gate 2 novelty check (`watch-2`).
