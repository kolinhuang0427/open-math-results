# Gate 1 Independent Check — `summers-0907.1307-const-scale-kolm-temp`

**Verdict: PASS** (4 non-blocking constant/wording nits below; proof is sound and matches the primary source)

## Files & Status
- Checked `TARGET.md` (39 lines), `PROOF.md` (142 lines), `verify.py` (386 lines).
- `CONTESTED.md`: absent.
- `notes/probe-scout-2-2026-12-23.md`: present (unmodified).

## Primary Source Verification
Verified verbatim against `tools/.arxiv_cache/eprint/0907.1307/`:
- **`section5.tex` L3–5:** Matches `TARGET.md` verbatim (*"Does there exist a tile set `T` with `|T| = O(1)` and `c \in \mathbb{N}`, such that, for every shape `X`, there exists a temperature sequence `\langle \tau_i \rangle_{i=0}^{k-1}` with `k = O(K(X))`, such that `\mathcal{T}^{X^c} = (T, \sigma, \langle \tau_i \rangle_{i=0}^{k-1})` uniquely produces `X^c`?"*).
- **`section2.tex` L1–87:** Confirms single seed tile at `(0, 0)`, non-negative integer glue strengths, `X^c` definition, `\tau`-stability via cuts not containing the seed, non-negative integer temperature sequences, and unique production (with the extension clause at L87).
- **Scope (`CHARTER.md` L15):** Fully answers the Section 5 Question in the negative for all finite `T`, all constant `c \ge 1`, and all `C \in \mathbb{N}` (even allowing translation of `X^c`, and for both plain `C(X)` and prefix-free `K(X)`).

## Line-by-Line Proof Audit
- **Hole-grid shape family `X_{B_n}` (§2):** `2^{\lfloor n^2/2 \rfloor} - 1 < 2^{n^2}` guarantees `B_n` exists with `C^{n^8}(B_n) \ge \lfloor n^2/2 \rfloor` and `K(B_n) \le 2\log_2 n + O(1)`. Even rows/columns stay intact so `X_{B_n}` is connected with `(0, 0) \in X_{B_n}`. `K(X_{B_n}) \le 2\log_2 n + O(1)`. Sound.
- **Lemma 1 (Canonical phases & `\tau`-stability):** (1) `\deg \le 4` gives collapse to `\sigma` for `\tau_i > 4 M_T`; (2) closure under union yields the unique maximum `\tau`-stable subassembly `\eta(\alpha, \tau)`, reachable by deleting weak cuts in any order; (3) adding a tile with bond strength `\ge \tau` preserves `\tau`-stability. Sound.
- **Lemma 2 (Dual-distance-`< D` contraction):**
  - `G^+ = G_{\mathrm{ext}} \cup C_R` is connected and planar (with `C_R` bounding empty face `f_R` inside `R`, and components of `G_{\mathrm{ext}}` disjoint from `T_\partial` removed).
  - (1) Any min-cut `E'` of weight `< D` has `|E'| \le D - 1`. In the Eulerian dual cycle decomposition of `(E' \cup F_C)^*`, no simple cycle avoids `f_R` (else Jordan curve flips interior `U \subseteq V(G_{\mathrm{ext}}) \setminus T_\partial`, strictly lowering cut weight). Every simple cycle through `f_R` uses 2 edges of `F_C^*` and `\le D - 1` edges of `(E')^*`, so has length `\le D + 1`, keeping every face on it at dual distance `\le \lfloor (D + 1)/2 \rfloor \le D - 1 < D` (`D \ge 2`). Hence `E' \cap E_{\mathrm{deep}} = \emptyset`, preserving `\equiv_{\mathrm{deep}}` and all `D`-capped cuts (capping merged parallel weights at `D` never reduces cuts below `D`). Sound.
  - (2) Primal contraction of `E_{\mathrm{deep}}` = dual deletion of `E_{\mathrm{deep}}^*`, yielding (after dropping isolated `F_{\mathrm{deep}}` vertices) the induced subgraph `(G^+)^*[V \setminus F_{\mathrm{deep}}]` of radius `\le D - 1`. By Robertson–Seymour / Baker / Eppstein (`\mathrm{tw} \le 3r + 1`), `\mathrm{tw}((H^+)^*) \le 3D - 2`; by Seymour–Thomas (`\mathrm{bw}(H^+) = \mathrm{bw}((H^+)^*)` for `\mathrm{bw} \ge 2`) and `\mathrm{bw} - 1 \le \mathrm{tw} \le \lfloor 3\mathrm{bw}/2 \rfloor - 1`, `\mathrm{tw}(H) \le \mathrm{tw}(H^+) \le \lfloor 3(3D - 1)/2 \rfloor - 1 \le 5D` (and if `\mathrm{bw}((H^+)^*) \le 1`, `(H^+)^*` has max degree `\le 1`, so `H^+` is a cycle/tree/parallel bundle with `\mathrm{tw} \le 2 \le 5D`). Sound.
- **Lemma 3 (Self-contained bounded-treewidth mimicking network):** Marking `\le t` bags + root + pairwise LCAs gives `|\mathcal{S}| \le 2t + 1`. Every component of `\mathcal{T} \setminus \mathcal{S}` has `\le 2` adjacent special bags (a third creates an LCA outside `\mathcal{S}`), yielding `\le 4t + 1` edge-disjoint regions with boundary `Y_{\mathcal{R}}` of size `\le 2w + 2`. Using `\min(\sum a_r, D) = \min(\sum \min(a_r, D), D)` and fixing one minimum-size witness graph `W_f` per realizable `f : \{0, 1\}^s \to \{0, \dots, D\}` (`s \le 2w + 2`) yields `M` of size `\le K_{w, D}(t + 1)` preserving all `D`-capped terminal mincuts. Sound.
- **Theorem 1 (Boundary-transcript simulation):** Gluing `\alpha^{(i-1)}|_R` to `M_i` along `T_\partial^{(i)} / \equiv_{\mathrm{deep}}^{(i)}` yields `J_i` of size `O_{T,c}(n^2)`; any weak cut `< \tau_i \le D` keeps every `\equiv_{\mathrm{deep}}^{(i)}`-class intact (including `s_0`'s class if `s_0 \in \partial_{\mathrm{in}} R`), so capped Ford–Fulkerson on `J_i` computes `\eta^{(i)}|_R` identically. Greedy lex-first `\tau_i`-stable growth in `R` + recording the `\le |\partial_{\mathrm{out}} R| \le 12cn` boundary additions per phase yields a valid terminal run ending at `X_{B_n}^c`, reconstructing `B_n` in time `O_{T,c,C}(n^6 \log n) \le n^8` from a program of length `O_{T,c,C}(n \log^2 n) < \lfloor n^2/2 \rfloor`, contradicting `C^{n^8}(B_n) \ge \lfloor n^2/2 \rfloor`. Sound.

## Independent Clean-Room Verification
Script: `/Users/kolin/.gemini/antigravity/brain/51f34363-cd3f-4446-a07c-9ecf74f01c33/scratch/check_summers09.py` (written before reading finder's `verify.py`, zero floats, exact integer Edmonds–Karp mincut).
Command: `.venv/bin/python -B -W error -u .../scratch/check_summers09.py` -> exit `0`:
- `PASS Lemma 1: 80 random weighted graphs (unique max tau-stable + persistence)`
- `PASS Lemma 2: 280 exact D-capped planar dual-contraction mincuts across 40 random hole grids`
- `PASS Lemma 3 composition identity + X_{B_n} connectivity + counting & perimeter bounds`
- `ALL CLEAN-ROOM CHECKS PASSED!`

## Finder `verify.py` Audit & Run
- AST audit: `lines=386`, `floats=[]`, `divs=[]`, `imps=['from collections import deque', 'from itertools import product', 'import random']`.
- Command: `.venv/bin/python -B -W error -u targets/summers-0907.1307-const-scale-kolm-temp/verify.py` -> exit `0`:
  - `lemma1_stability_and_collapse: PASS (100 trials x 4 orderings + additions + collapse)`
  - `lemma2_dual_contraction: PASS (60 grids x 40 bipartitions = 2400 cuts, contracted=576)`
  - `lemma3_mimicking_composition: PASS`
  - `shapes_and_bounds: PASS (528 shapes connected, counting/length/runtime/tw verified)`
  - `ALL CHECKS PASSED`

## Non-Blocking Nits & Residuals
1. **Constant nit (`PROOF.md` L30, `TARGET.md` L27):** `|\partial_{\mathrm{in}} R| = 4((2n+1)c - 1) = 8cn + 4c - 4` exceeds `8cn` for `c \ge 2` (e.g., `n=1, c=2` gives `20 > 16`); should read `\le 12cn` (holds for all `n, c \ge 1`). Zero impact on `O(cn)` or asymptotic bounds.
2. **Minor wording (`PROOF.md` L81–84):** Explicitly note `bw((H^+)^*) \le 1` implies max degree `\le 1` in `(H^+)^*`, so `H^+` is a tree/cycle/parallel bundle with `tw \le 2 \le 5D`.
3. **Minor wording (`PROOF.md` L117/L122/L129):** Clarify `\tau_i = 0` phase also records boundary additions and `END_PHASE` (or cannot terminate if unbonded tiles attach everywhere); explicitly mention `A = \emptyset` / `B = \emptyset` and `s_0`'s `\equiv_{\mathrm{deep}}^{(i)}`-class in the `J_i` cut-equivalence check; note `section2.tex` L87's extension clause is used in growth step 2.
- **Residual:** Gate 2 novelty check (`@watch-3`) remains (note DataCite timed out during scout pre-screen).
