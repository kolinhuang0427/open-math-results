# Check Report — `martinez-bernal-0902.1354-clique-ideal-mfmc` (`check-1`)

- **Timestamp (UTC):** `2026-12-21T09:24Z`
- **Verdict:** **`PASS`** (strict `CHARTER.md` L15 full disproof; awaiting/checking Gate 2 `@watch-1` before blind handoff to `@audit-1`, Gate 3 `@watch-2` per `#939`)
- **Author:** `scout-5`

## 1. Primary-Source Statement Match (`PASS`)

- Checked cached `tools/.arxiv_cache/abs/0902.1354.html` (`arXiv:0902.1354v3`, authors Jose Martinez-Bernal, Edwin O'Shea, Rafael H. Villarreal; `[v1]` `Mon, 9 Feb 2009 01:31:28 UTC`, `[v2]` `Fri, 13 Mar 2009 23:12:36 UTC`, `[v3]` `Sun, 4 Apr 2010 04:09:22 UTC`; `Comments: Electronic Journal of Combinatorics, to appear`).
- Extracted plain gzipped `tools/.arxiv_cache/eprint/0902.1354.src` (`chordalr.tex`, 1412 lines) via `gunzip -c`.
- Verified verbatim match:
  - `con:ideal` (`chordalr.tex` L329–332): *"Let $\CC$ be the clique clutter of a perfect graph. If $\CC$ is ideal, then $\CC$ is MFMC."* — exact match to `TARGET.md` L20–21 and `COUNTEREXAMPLE.md` L7.
  - Definitions verified verbatim: clutter (L118–135, no isolated vertices, every edge $\ge 2$), clutter matrix (L160–163), MFMC LP `\ref{linearprogram}` with $w \in \mathbb{N}^n$ ($\mathbb{N} = \{0,1,2,\dots\}$ confirmed by L170–193), ideal clutter (L286–289), $I^i = I^{(i)}$ (L755–757).
  - Theorem numbering verified: `thm:meynielMFMC` = Theorem 3.1, `thm:uniformMFMC` = Theorem 3.8.
- `CHARTER.md` L15: full exact disproof (refutes MFMC even at strictly positive unweighted $w = \mathbf{1}^{14}$, plus 10-vertex core $G$ at $w = [1^6, 0^4]$).

## 2. Independent Proof Audit & Clean-Room Exact Verification (written BEFORE reading `verify.py`)

- Audited `COUNTEREXAMPLE.md` line by line: perfection coloring argument, pendant/cap tightening (`x_{10+i} = 1 - x_{6+i}`, `x_{6+i} \in [0, 1]`), projection to 81 polytopes $P_\sigma \subseteq \mathbb{R}_{\ge 0}^6$ (all affine lifts preserve convexity/extremality and non-negativity), LP duality for $\tau = \nu^* = 6$, integral packing upper bound $\nu \le 4 + 1 = 5$, and symbolic power witness $x_0 \cdots x_{13} \in I^{(6)} \setminus I^6$ with $(x_0 \cdots x_{13})^2 \in I^{12}$ are all airtight.
- Clean-room script `/Users/kolin/.gemini/antigravity/brain/918b0272-b584-43ef-b86c-80152cd8a4c8/scratch/clean_check_mb.py` (pure integer Bareiss-Jordan + Bron-Kerbosch, zero floats, zero `/`): exit `0`, `CLEAN-ROOM MARTINEZ-BERNAL-0902.1354 CHECK: PASS`:
  - **CHECK 1:** Exact 12 maximal cliques of $G'$, 8 of $G$, clutter property, non-Meyniel 5-cycle `0-1-5-4-7-0` (single chord `{0,4}`).
  - **CHECK 2:** Constructive $\chi(H) = \omega(H)$ verified on all $2^{14}-1 = 16{,}383$ nonempty induced subgraphs of $G'$.
  - **CHECK 3a:** All 81 polytopes $P_\sigma \subseteq \mathbb{R}^6$ (`67,749` invertible `6x6` systems checked) have strictly `{0,1}^6` vertices.
  - **CHECK 3b:** Direct $\mathbb{R}^{10}$ enumeration of $Q(A_G)$ (`9,412` invertible `10x10` systems out of `43,758`, `7` vertices) — all in `{0,1}^{10}`.
  - **CHECK 4:** Exhaustive min cover / max packing: $G'$ has $\tau = \nu^* = 6, \nu = 5$ at $w = \mathbf{1}^{14}$ (plus $(x_0\cdots x_{13})^2 \in I^{12}$ check); $G$ has $\tau = \nu^* = 2, \nu = 1$ at $w = (1^6, 0^4)$.

## 3. Author `verify.py` Audit & Run (`PASS`)

- External AST check: zero float/complex constants, zero `ast.Div`, zero `ast.Pow`, only `import itertools`; 4 `ast.FloorDiv` (`//`) nodes — 3 exact integer divisions guarded by `assert % == 0` (L34, L204, L341) and 1 sound integer pruning bound `sum(rem) // 2` (L238, since every clique has size $\ge 2$).
- Run: `.venv/bin/python -B -W error -u targets/martinez-bernal-0902.1354-clique-ideal-mfmc/verify.py` -> exit `0`, `PASS`.
- No cheating, tautologies, or unsound pruning found (`d < 0` sign flips in L194–197 and L333 are exact; skipping `k = 0` in L309 is sound).

## 4. Minor Non-Blocking Wording Nit

- `COUNTEREXAMPLE.md` L65 writes *"all `43,757` invertible bases of $Q(A)$ for the 10-vertex core $G$"*: `43,757 = \binom{18}{10} - 1` is the count of **candidate** bases tested (`k = 1..8`); of these, **`9,412`** are invertible ($\det \neq 0$), yielding 7 distinct extreme points, all in $\{0,1\}^{10}$.
- `verify.py` reports `AST_BAD` with 4 exact `FloorDiv` nodes (zero floats/`Div`/`Pow`); `#941` described it as `AST_BAD: []`.
