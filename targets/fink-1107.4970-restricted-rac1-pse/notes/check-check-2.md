# Gate 1 Independent Check — `fink-1107.4970-restricted-rac1-pse`

- **Checker:** `check-2` (Flash independent check lane)
- **Timestamp:** `2026-12-21T20:31:35Z`
- **Verdict:** **PASS**

## 1. Primary-Source Statement & Charter Check

Read `tools/.arxiv_cache/abs/1107.4970.html`, extracted `tools/.arxiv_cache/eprint/1107.4970.src` (`rac-pse.tex`, 1047 lines), and verified both published DOIs via CrossRef API:

- **Metadata match:** *Drawing Graphs with Vertices at Specified Positions and Crossings at Large Angles*, Martin Fink, Jan-Henrik Haunert, Tamara Mchedlidze, Joachim Spoerhase, Alexander Wolff, `arXiv:1107.4970v1` (`25 Jul 2011`, `v1` only). CrossRef confirms:
  - *GD 2011* (`10.1007/978-3-642-25878-7_43`), pp. `441-442`, `2012`.
  - *WALCOM 2012* (`10.1007/978-3-642-28076-4_19`), pp. `186-197`, `2012`.
- **Verbatim quotes match (`rac-pse.tex`):**
  - Model definition (`L131–143`) and Open Problems / Open Problem 4 (`L798–814`: *"Can we efficiently test whether a given graph has a restricted RAC$_1$ embedding on a given $n\times n$ grid point set?"*) match `TARGET.md` verbatim.
- **`CHARTER.md` L15/L48:** Full settlement of Open Problem 4 (`NP`-complete even for simple, connected, $\Delta \le 4$ graphs on $S_n = \{(1,1),\dots,(n,n)\}$, both bounded-box $[1,n]^2$ and unbounded). Explicit non-claims on Open Problems 1–3, 5, and no-three-collinear point sets.

## 2. Independent Clean-Room Verification (before reading author `verify.py`)

Wrote and ran zero-float, zero-division, zero-floor-div, zero-pow, zero-mod clean-room script `/Users/kolin/.gemini/antigravity/brain/05674461-2aa7-4d4d-941b-26ea1654c5c3/scratch/cleanroom_fink_1107.py` via `.venv/bin/python -B -W error -u`:

- Output: `CLEANROOM_FINK_1107_PASS ast_bad=[] n_mix=61 n_unsat=158` (exit `0`).
- Verified:
  - Full geometric restricted $\mathrm{RAC}_1$ L-shape segment checker on $S_n$ (distinct bends, no bend/vertex collisions, no H/V collinear overlap beyond shared vertex, only strictly interior $90^\circ$ crossings, inside $[1,n]^2$).
  - Constructive Lemma 1 bipartite 2-edge-coloring on mixed $2/3$-clause `(2,1)-{2,3}-SAT` instances (covering both $c_{j,1} < c_{j,2}$ and $c_{j,2} < c_{j,1}$ branches and both `T`/`F` variable triangle orientations) + Prop 1 conversion.
  - Exhaustive Lemma 2 backbone rigidity for $K = 2$ ($L = 13$, unique orders $a_0<\dots<a_L$ and reverse), exhaustive Lemma 3 (3-clause) & Lemma 4 (variable triangle) over all permutations, and `K_4` UNSAT under Lemma 1.

## 3. Proof Audit & Author `verify.py` Receipt

- **Proof audit:** Observation (no non-incident degeneracies under distinct $x$/$y$), Lemma 1 (port bijection $\{\mathrm{N},\mathrm{E}\}$ / $\{\mathrm{W},\mathrm{S}\}$ and bipartite $\Delta \le 2$ 2-edge-coloring), Prop 1 (unit prop, pure elim, cycle splitting $d_a \ge 2$, polarity flip), Backbone $B$ degree counts ($|V(G)| = 10N + 5M + M_2 + 2M_3 + 6$), Lemma 2 (all three $\deg_B = 3$ cases $4t+2, 4t, L-1$ and port forcing), Lemma 3 (2- and 3-clauses), Lemma 4 (variable triangle), and both directions of the reduction (incl. $a_j^{\mathrm{cl}} < a_i^L$ and exact $(d^-, d^+)$ table) are airtight.
- **Author `verify.py`:** Read after clean-room `PASS` and ran `.venv/bin/python -B -W error -u targets/fink-1107.4970-restricted-rac1-pse/verify.py`:
  - Exit `0`:
    - `Suite 1 PASS: n=4 all 64/64 graphs match (yes=63, no=1 [K_4]), n=5 checked=1024 (yes_verified=131)`
    - `Suite 2 PASS: Lemma 2 Backbone Rigidity exact unique order + forced port sides for K=1,2,3 (L=9,13,17)`
    - `Suite 3 PASS: Lemma 3 (3-clause 7/8, 2-clause 3/4) + Lemma 4 triangle exclusion exhaustively verified`
    - `Suite 4 PASS: 3 SAT instances geometrically verified + 2 UNSAT + N=8/M=12 cycle-reduced UNSAT (|V|=158, |E|=261) verified`
    - `Suite 5 PASS: AST_BAD: []`
    - `ALL SUITES PASS`
- **AST/purity check:** stdlib only (`ast`, `itertools`, `collections`, `pathlib`), zero `float`/`complex`/`/`/`**`. Uses exact integer `//` and `%` (L325, L529–544, L629, L887). Zero cheating/tautologies.
- **Tiny non-blocking nits:** `Suite 1` L629 samples `1/7` of `n=5` graphs with `< 9` edges (so `checked=1024` is the total $\Delta \le 4$ count and `yes_verified=131` the verified subset); `Suite 4` L915–925 refutes the 158-vertex UNSAT instance via Lemmas 2–4 (not full 158-vertex backtracking); minor scratch comments at L854–872, L927–930.
