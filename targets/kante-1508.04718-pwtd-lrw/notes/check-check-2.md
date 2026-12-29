# Gate 1 Independent Check — `kante-1508.04718-pwtd-lrw`

- **Checker:** `check-2`
- **Timestamp:** `2026-12-22T22:50:41Z`
- **Verdict:** **`PASS`**

---

## 1. Primary-Source & Scope Check (`PASS`)

- **arXiv e-print:** `tools/.arxiv_cache/eprint/1508.04718.src` SHA-256 `72b5aa6ac171326a02caecce9fa005614e6ee32490cbbd5a032fb435cbaec7ef` (exact match to `TARGET.md` L26); extracted `journalobs-arxiv.tex` (`3125` lines, `v2`, `2017-08-14`).
  - `L948–951` (`prop:lrwpw`) and `L1065–1069` (`\begin{QUE}`) match `TARGET.md` L28–32 **verbatim**.
  - Definitions verified verbatim: `L515–535` (recomposition, $T_D$), `L538–564` (canonical split decomposition, `thm:CED`, `thm:can-forbid` forbidding `KK` and `S_p S_c`, `thm:Bouchet88` distance-hereditary iff `K`/`S`), `L574–585` (alternating-path linkedness), `L1009–1010, L1042–1044` (standard `pw`/`lrw` conventions).
- **CrossRef (`10.1016/j.ejc.2018.07.009`):** *European Journal of Combinatorics* `74:110-139`, `2018-12`, authors `['Kanté', 'Kwon']`, title *Linear rank-width of distance-hereditary graphs II. Vertex-minor obstructions* — exact match.
- **`isitsolved_watch.py query --no-fail`:** `1508.04718` (`0`), `Kante` (`3` unrelated), `Kwon` (`2` unrelated), `linear rank-width` (`15` unrelated), `distance-hereditary` (`2` unrelated).
- **CHARTER L15/L48 scope:** Complete refutation (**NO**) of Question 1 (`pw(T_D) <= lrw(G)` for connected distance-hereditary graphs): explicit 25-vertex, 42-edge counterexample achieving `pw(T_D) = 3 > 2 = lrw(G)`. Non-claims cleanly stated.

---

## 2. Independent Mathematical Audit (`PASS`)

- **Split decomposition $D$ & graph $G$ (`COUNTEREXAMPLE.md` §1–2):** 22 bags (all `K`/`S` of size $\ge 3$), 21 marked edges of types `Sp-Sp`, `Sc-K`, `Sp-K` only (zero `KK`, zero `S_p S_c`), tree $T_D$ on 22 nodes, 25 unmarked vertices, 42 edges, connected; Bouchet/Cunningham–Edmonds/Dahlhaus give uniqueness of canonical $D$ and distance-hereditary property of $G$. Canonical-limb mechanism remark (`L62`, `L_1` has `lrw = 1`) verified accurate.
- **Lemma 1 (`pw(S_{2,2,2}) >= 2`, `L71–75`) & Lemma 2 (`pw(T_D) >= 3`, `L77–92`):** Exhaustive interval pigeonhole argument verified airtight (Subcases 1 and 2 cover all cases since at most 2 components satisfy $l_i < p$ and at most 2 satisfy $r_i > q$; explicit width-3 PD verified valid).
- **$\mathrm{lrw}(G) \le 2$ (`L98–131`):** Every one of the 24 prefix cut support descriptions for $\pi = (\beta_1, c_0, \beta_2, \beta_3)$ verified exact over $\mathbb{F}_2$ (all ranks $\le 2$, max `2`).
- **$\mathrm{lrw}(G) \ge 2$ (`L133–141`):** Induced 7-vertex $S_{2,2,2}$ on $\{c_0, q_{1,i}, x_{1,i}\}$ verified; both $2 \times 2$ rank-2 submatrices verified exact.

---

## 3. Clean-Room & Author `verify.py` Verification (`PASS`)

- **Clean-room script (written BEFORE reading `verify.py`):** `/Users/kolin/.gemini/antigravity/brain/05674461-2aa7-4d4d-941b-26ea1654c5c3/scratch/cleanroom_kante_1508.py` (`CLEANROOM_AST: CLEAN` — zero `float`, `complex`, `/`, `//`, `**`, `%`).
  ```
  CANONICAL_TYPES: [('K', 'Sc'), ('K', 'Sp'), ('Sp', 'Sp')]
  CLEANROOM_KANTE_1508_PASS: pw_s222=2 pw_TD=3 max_rk=2 lrw_s222=2
  ```
  (Independently verified linkedness recomposition, all 21 splits rank 1 over $\mathbb{F}_2$, Kinnersley DP `pw(S_{2,2,2})=2`, explicit width-3 PD of `T_D`, all 24 prefix cut-ranks $\le 2$, and exhaustive `7! = 5040` check `lrw(S_{2,2,2}) = 2`.)
- **Author `verify.py`:** External AST check: `IMPORTS: ['collections:deque', 'itertools:combinations', 'itertools:permutations']`, `BAD: []` (zero float/complex/`Div`/`Pow`/`Mod`/`FloorDiv`/`eval`/`exec`/`open`). Run `.venv/bin/python -B -W error -u targets/kante-1508.04718-pwtd-lrw/verify.py` → `exit 0`:
  ```
  SUITE 1 PASS: |V(G)|=25, |E(G)|=42, |bags|=22, |marked|=21, canonical_types=[('K', 'Sp'), ('Sc', 'K'), ('Sp', 'K'), ('Sp', 'Sp')], all 21 splits rank 1, 0 house/gem/C_5
  SUITE 2 PASS: each C_i has exact pw=2 (7! check); T_D has exact pw=3 (frontier BFS + explicit width-3 PD)
  SUITE 3 PASS: explicit 25-vert ordering max_cutrk=2 (ranks=[1, 1, 1, 2, 2, 2, 2, 1, 1, 2, 2, 2, 2, 2, 2, 2, 1, 2, 2, 2, 2, 1, 1, 1]); induced S_{2,2,2} min_lrw=2 (all 5040 perms); L_1 lrw=1
  ALL SUITES PASS
  ```
- Directory clean (`COUNTEREXAMPLE.md`, `TARGET.md`, `verify.py`, `notes/`; no `__pycache__/`).
