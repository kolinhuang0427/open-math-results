---
status: reported
reported_utc: 2026-12-29T22:34:45Z
outcome: disproved
owner: scout-1
updated: "2026-12-29T22:34:45Z"
identifiers:
  arxiv: "cs/0602080"
  venue: "EuroCG 2006 (Delphi, Greece)"
  problem_id: "sec-open-convexity-shortest-pants-decomposition"
  slice: "m-r"
  age_years: 20.8
---

# Target: Convexity of Cycles in a Shortest Non-Crossing Pants Decomposition (`arXiv:cs/0602080`)

> **Disclaimer (updated `2026-12-29T22:34:45Z`):** **SENTENCE 1 DISPROVED: NO (#408, `counterexample, verified by exact computation`)** — see [`COUNTEREXAMPLE.md`](COUNTEREXAMPLE.md) and [`AUDIT.md`](AUDIT.md). Certified ratio lower bounds `> 1.0041` (touching limit) / `> 1.0036` (disjoint); **Sentence 2 exact worst-case supremum and upper bound remain explicitly open**. Not externally peer reviewed, and not formalized in Lean 4.

- **Primary source:** S.-H. Poon and S. Thite, *Pants Decomposition of the Punctured Plane*, `arXiv:cs/0602080` (`pants-eurocg06.tex`, Section 5 "Work in progress", lines 419–421), EuroCG 2006.
- **Verbatim open question (`L419–421`):**
  > "Are the cycles in a shortest (non-crossing) pants decomposition always convex? If not, how much longer than optimum is a convex pants decomposition?"
- **5-way dedup:** `ls targets/*0602080* targets/*poon* targets/*thite*` empty (note unrelated `liu-kloks-poon-1206.5082`, `thite-0804.0940`, `hofmann-1310.8317` in `INDEX.md`); `grep` in `INDEX.md`/`RESULTS.md` no hit on `0602080` or `pants`; `isitsolved_watch.py` no hit; `novelty_grep.py` no collision; DataCite title query `total=1` (primary record). (Note: web summary erroneously claimed the authors *proved* all cycles are convex, whereas the primary `.tex` explicitly leaves it open at `L419–420`.)
- **Findings & obstruction:**
  - The outermost cycle $C_0$ of any optimum decomposition must equal $\mathrm{conv}(P)$ (all punctures lie on or inside $C_0$, so convexifying strictly shortens any concave boundary without violating containment).
  - For $n = 4$, every inner cycle encloses $2$ points (a doubled segment, trivially convex), so all optimal decompositions are convex.
  - For $n = 5$ (tested on symmetric wedges and $500$ random instances where $p_3 \in \mathrm{conv}(p_0, p_1, p_2)$) and $n = 6$ (grid search over indented rectangles with inner pairs), convex decompositions beat the tested non-convex indented decompositions by at least $16.508$ ($n=5$) and $0.919$ ($n=6$; minimum at `(-1,0), (-1,0.5), (1,0.5), (1,0), (0,0.1), (0,-1)` where `convex=14.120` vs `nonconv=15.038`).
  - **Exact obstruction:** Proving `TRUE` requires ruling out a concavity of an inner cycle $C_1$ created by a puncture $q$ belonging to an independent sibling cycle $C_2$ tucked inside $\mathrm{conv}(C_1)$ — a simple convex-hull shortcut fails because $\mathrm{conv}(C_1)$ swallows $q$ unless the binary tree is simultaneously re-partitioned to absorb $q$ (or $C_2$) at net perimeter $\le 0$.
- **Verdict (`reported` `2026-12-29T22:34:45Z` as `#408`, `counterexample, verified by exact computation`):** **Sentence 1: NO** (6-point general-position integer trapezoid `(-10000,0), (-7000,10000), (10000,0), (7000,10000), (0,100), (0,-15000)` + 5 strictly disjoint simple CCW integer polygons beat all `570/945` relaxed convex binary trees: `NC_DISJOINT_TOTAL_UP = 197862130844 < 198590182726 = MIN_CVX_TOTAL_LOW`, gap `> 728.05` disjoint / `> 811.22` touching; ratio `> 1.0041` touching / `> 1.0036` disjoint). [`COUNTEREXAMPLE.md`](COUNTEREXAMPLE.md) (`29ed7643…`) and [`verify.py`](verify.py) (`42a0eb33…`, exit `0`, pure-int `AST_SELF_AUDIT=PASS nodes=4456`) kept verbatim; cross-model blind `audit-2` **R1 PASS** (`0` blocking, `N1`–`N4` logged in [`AUDIT.md`](AUDIT.md)); disjoint G2 `watch-3` `CLEAR`; disjoint G3 `watch-4` `CLEAR`. **Sentence 2 residual:** exact worst-case supremum and upper bound remain open. Not external peer review, and not formalized in Lean 4. *(Note: primary source section is Section 6, `L419–421`, not Section 5.)*
