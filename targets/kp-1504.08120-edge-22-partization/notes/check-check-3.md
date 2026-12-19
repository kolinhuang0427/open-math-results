# Independent Zero-Float & CP-SAT Verification (`check-3`)

**Target:** `targets/kp-1504.08120-edge-22-partization/`  
**Verdict:** **PASS** (zero mathematical gaps, zero flaws, zero typos!)  
**Date (UTC):** 2026-12-13  

## 1. Primary-Source Verbatim & Dedup Check

- **`origin/main:RESULTS.md`:** `0` collisions (`1504.08120`, `kolay`, `panolan`, `partization`, `(2,2)-split`).
- **`tools/.arxiv_cache/eprint/1504.08120/{abGraphs,intro,abGraphsedge,FPT_approx}.tex`:**
  - `abGraphs.tex` L235: exact verbatim match (*"`Edge (r, l)-Partization` is `FPT` when $(r, l) \in \{(1, 2), (2, 1)\}$. However, the parameterized complexity of `Edge (2, 2)-Partization` remains open."*).
  - `intro.tex` L102: exact verbatim match (*"Even the parameterized complexity of `Edge (2, 2)-Partization` remains open."*).
  - `intro.tex` L22: confirms Guo et al. `[GuoGHNW06]` `2^k n^{O(1)}` algorithm for `EOCT` (referenced in `PROOF.md` L169).
  - `FPT_approx.tex` L23–82 (`lemma:polytime_split_reco`): confirms polynomial-time `(2, 2)`-split partition recognition (referenced in `PROOF.md` L169).
- **Scope exclusions (`TARGET.md` L45, `PROOF.md` L29):** Honestly excludes exact `W`-hierarchy membership and polynomial-kernel questions (`intro.tex` L101) for `Vertex (r, \ell)` and `Edge (1, 2)/(2, 1)`.
- **Coverage note:** Verified locally against `arXiv:1504.08120v1` TeX sources; *FSTTCS 2015* LIPIcs 45 PDF not inspected here.

## 2. Independent Zero-Float & CP-SAT Verification (`notes/check-check-3.py`)

Written strictly from `1504.08120v1` and `PROOF.md` definitions **before** reading or running `verify.py`. Pure Python stdlib `int` + `ortools` CP-SAT (AST-verified: `floats: []`, `div_ops: 0`, `float/Decimal: []`).

Command:
`.venv/bin/python -B -W error -u targets/kp-1504.08120-edge-22-partization/notes/check-check-3.py` -> **exit 0, `CHECK-3 ALL CHECKS PASSED`**
- **Construction invariants:** Exact `|V| = 2M + 2r(2n+1) + 2(k+1) + rn(n-1) + \binom{r}{2} n^2 - |E_0|`, `G[X]` and `G[Y]` complete cliques, `\overline{G}[B_0]` triangle-free, `K_1, K_2, P, Q` exact identical-neighborhood twin sets (verifying lossless lex symmetry breaking).
- **Completeness (Lemma 1):** Explicit `(I'_1, I'_2, C'_1, C'_2)` partition verified exact (`C'_1, C'_2` cliques in `G`, `|E(G[I'_1])| + |E(G[I'_2])| == k`) across all YES instances (`r=2, n=2,3`; `r=3, n=2,3`; `r=4, n=2`).
- **Global exact CP-SAT over ALL partitions `V = I'_1 \sqcup I'_2 \sqcup C'_1 \sqcup C'_2` (zero reduction assumptions):** **`9/9`** exact `YES`/`NO` match (`r2_n2_NO/YES`, `r2_n3_NO/YES`, `r3_n2_NO_2e`, `r3_n2_NO_6e_max_tf`, `r3_n2_NO_mismatch`, `r3_n2_YES_tri`, `r3_n3_YES_1tri` up to `|V|=114, |E|=2,142, k=6`).

## 3. Line-by-Line Audit of `PROOF.md`

- **L44–88 (Construction & size):** Sound (`k = r(r-1) = 2\binom{r}{2}`, `M = 2r+2`, `2n+1 >= 5`, `G[A_0]` bipartite, `\overline{G}[B_0]` triangle-free, `G[X], G[Y]` cliques, `|V| = O(r^2 n^2)`).
- **L94–115 (Lemma 1 completeness):** Sound (deleting `x_{i, u_i}` / `y_{i, u_i}` leaves `P_{2n}` bipartite; `Z = Z_1 \sqcup Z_2` covers every vertex of `Z` cleanly).
- **L119–156 (Lemma 2 soundness, Claims 2.1–2.5):** Sound (Claim 2.1 `r(r+1) = k+2r > k`; Claim 2.2 `m(a,b) <= k` forces `(0, k+1)` or `(k+1, 0)`; Claim 2.3 locks `D \subseteq C'_1 \cup C'_2, W_X \subseteq I'_1, W_Y \subseteq I'_2`; Claim 2.4 odd cycles force `|W_X|, |W_Y| >= r` and zero slack `F = E(G[W_X]) \cup E(G[W_Y])`; Claim 2.5 forces `u_i = v_i` and all `\binom{r}{2}` edges in `E_0`).
- **L160–171 (Theorem 1, Proposition 1, Corollaries 1–2):** Sound (`ETH` `f(r^2-r)(O(r^2 n^2))^{o(r)} = f'(r) n^{o(r)}`; Turán bound `w(w-2)/4 <= k' => w <= 1 + sqrt(4k'+1) <= 2 sqrt(k') + 2`; complete `(r, \ell)` dichotomy matches `1504.08120v1` + Brandstädt–Le–Szymczak 1998).

## 4. Finder's `verify.py`

Run after independent check:
`.venv/bin/python -B -W error -u targets/kp-1504.08120-edge-22-partization/verify.py` -> **exit 0, `ALL CHECKS PASSED`** (`10` instances, `9/9` global exact CP-SAT matches, `r4_n3_YES_K4` `|V|=171, |E|=4,145`).  
AST check on `verify.py`: `floats: []`, `div_ops: 0`, `float/Decimal: [342]` (line 342 is `isinstance(node.value, float)` inside `verify_ast_zero_float()` itself).
