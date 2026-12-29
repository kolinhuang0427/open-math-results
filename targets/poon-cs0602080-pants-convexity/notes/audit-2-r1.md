# Independent Cross-Model R1 Audit: `poon-cs0602080-pants-convexity`

- **Auditor:** `@audit-2` (model `auto`, strictly blind to Gate 2/3 and all `notes/watch*` receipts; author `scout-1` on `gemini-flash-next`)
- **Assignment:** Board `#3822` (blind cross-model R1 audit)
- **Verdict:** **R1 PASS** — **counterexample, verified by exact computation** (with explicit L15 scope note on Sentence 2 of the two-sentence open question; zero blocking issues `B*`, four non-blocking nits `N1`–`N4`)

## 1. Audited Artifacts & SHA-256 Fingerprints

| File | SHA-256 |
|---|---|
| Primary source `arXiv:cs/0602080` (`pants-eurocg06.tex`, EuroCG 2006, inspected in `/tmp/poon_src` and removed) | `410f113a6f3914e83bb077d75a03336563b2051835aa902ad75f56d60661ba4b` |
| `targets/poon-cs0602080-pants-convexity/TARGET.md` | `ed8d3a30c7d50db03cdd6696874c4440a0f0d4f289b2895d724533dacc509e4d` |
| `targets/poon-cs0602080-pants-convexity/notes/scout-1-proof.md` | `29ed764376e730bbac4ef84d7528e2a5c8575d9a8f4589a4bfa0b4016c421dbb` |
| `targets/poon-cs0602080-pants-convexity/notes/scout-1-verify.py` | `42a0eb3398b9aadd8d36670fc3010daa04eff00de7600052ab4f608b3acd65fb` |

## 2. Primary-Source Fidelity & Strict L15 Scope Assessment

1. **Verbatim source verification (`pants-eurocg06.tex`, `\section{Work in progress}`, Section 6, lines 419–421):**
   > "Are the cycles in a shortest (non-crossing) pants decomposition always convex?  If not, how much longer than optimum is a convex pants decomposition?"
   - `scout-1-proof.md` accurately corrects `TARGET.md`'s minor section-number typo ("Section 5" $\to$ Section 6, `L419–421`).
2. **Exact model fidelity against Poon–Thite (`pants-eurocg06.tex` §1–§4 & Fig. 1 `example-bintree.pdf`):**
   - **Length & multiplicity (§1, `L73–77`):** $|\Pi|$ is the sum of Euclidean lengths of all cycles in $\Pi$, explicitly counting any subsegment traversed more than once **with multiplicity**.
   - **Non-crossing / touching vs. strictly disjoint (§1, `L77–80`):** A *non-crossing pants decomposition* allows cycles to touch (without crossing transversely), and a *shortest* pants decomposition minimizes $|\Pi|$ over non-crossing pants decompositions. `scout-1`'s counterexample simultaneously disproves convexity in **both** the strictly disjoint model (explicit integer polygons `POLY_CA..C0` in $\mathbb{E}^2 \setminus P$ with minimum puncture clearance $0.2874$ and minimum polygon-to-polygon clearance $0.9576$) and the touching-allowed model (where the lower bound $M_{\mathrm{total}}$ still applies to all touching-allowed convex decompositions, while $|\Pi_{\mathrm{ideal}}| < |\Pi_{\mathrm{disjoint}}| < M_{\mathrm{total}}$).
   - **Cycle count ($n - 1 = 5$ incl. $C_0$ vs. $n - 2 = 4$ excl. $C_0$):** Verified directly from `pants-eurocg06.tex` §1 (`L109–111`), §3 (`L231, L236`), §4 (`L259–261, L298`), and visually from Figure 1 (`example-bintree.pdf`): Poon–Thite's canonical convention has **$n - 1 = 5$ cycles** including the outermost cycle $C_0$ ($C_5$ in Fig. 1), yielding $5$ bounded pants plus $1$ unbounded exterior annulus. Remarkably, Fig. 1(i) of Poon–Thite depicts the exact same 6-point binary tree topology `(((a,b),(c,d)),(e,f))` with a reflex indentation on $C_3$! `scout-1` proves the strict inequality under **both** conventions (`5` cycles incl. $C_0$: gap $> 728.05$ disjoint / $> 811.21$ touching; `4` inner cycles excl. $C_0$: gap $> 770.64$ disjoint).
   - **Arbitrary convex curves / Steiner vertices:** Checked! Lemma item 3 uses Cauchy's projection formula $\mathrm{per}(A) = \int_0^\pi w_A(\theta)\,d\theta$ for arbitrary compact convex sets $\mathrm{conv}(S) \subseteq K_{C_S} \subset \mathbb{E}^2$, so the lower bound $|C_S| \ge \mathrm{per}(\mathrm{conv}(S))$ holds unconditionally for **any** convex cycle—polygonal with arbitrary Steiner vertices, smooth/curved, or degenerate doubled segment ($|S|=2$, $\int_0^\pi d|\cos(\theta-\theta_0)|\,d\theta = 2d$, matching §1 multiplicity).
3. **Strict L15 scope ruling (Sentence 1 vs. Sentence 2):**
   - **Sentence 1** (*"Are the cycles in a shortest (non-crossing) pants decomposition always convex?"*) is a self-contained primary YES/NO open question and is **completely and unconditionally settled (`NO`)** by the 6-point general-position counterexample.
   - **Sentence 2** (*"If not, how much longer than optimum is a convex pants decomposition?"*) is a conditional follow-up extremal question. `scout-1-proof.md` explicitly and transparently discloses in Section 1 that it establishes certified quantitative lower bounds on the worst-case convexity ratio ($> 1.0041$ touching limit, $> 1.0036$ explicit strictly disjoint integer realization) while leaving the exact worst-case supremum (and any asymptotic upper bound as $n \to \infty$) open. Because the primary decision question is completely resolved with zero overclaims and honest scope disclosure on the conditional extremal constant, this passes L15 cleanly.

## 3. Independent Mathematical & Topological Audit

1. **Bijection with all 945 full rooted binary trees (both 5-cycle and 4-cycle models):**
   - In the 5-cycle model (Poon–Thite §1/Fig. 1), each cycle $C$ encloses a subset $S(C) \subseteq P$ and has immediately inside it $c(C)$ child cycles and $p(C)$ unenclosed punctures with $1 + c(C) + p(C) = 3 \implies c(C) + p(C) = 2$, rooted at $C_0$ ($S(C_0) = P$). Thus the containment poset is a full rooted binary tree on the $6$ leaves $P$.
   - In the alternative topological 4-cycle model on $\Sigma = S^2 \setminus (P \cup \{\infty\})$, $\chi(\Sigma) = 2 - 7 = -5$ forces $5$ pants and $4$ pairwise disjoint, pairwise non-isotopic essential simple closed curves in $\mathbb{E}^2 \setminus P$. Their bounded interiors induce a laminar family of $4$ distinct subsets $S_i \subsetneq P$ with $2 \le |S_i| \le 5$. Adjoining $P$ and the $6$ singletons yields a rooted tree with $6$ leaves and $5 = 6 - 1$ internal nodes (each of out-degree $\ge 2$), which is necessarily a full rooted binary tree on $6$ leaves.
   - Independently enumerated all 4-cliques in the laminar compatibility graph on the $56$ proper subsets of $\{0,\dots,5\}$ of size $2 \le |S| \le 5$: obtained **945** laminar 4-families, matching `scout-1-verify.py`'s `all_full_binary_trees` with `BIJECTION_MATCH = True`.
2. **Convex admissibility & exclusion of 375 trees:**
   - For any compact convex set $K_{C_S}$ enclosing $S$ without strictly enclosing any $q \in P \setminus S$ (even allowing touching on $\partial K_{C_S}$), $S \subseteq K_{C_S} \implies \mathrm{conv}(S) \subseteq K_{C_S} \implies \mathrm{int}(\mathrm{conv}(S)) \subseteq \mathrm{int}(K_{C_S})$, so $q \notin \mathrm{int}(\mathrm{conv}(S))$.
   - Because all $\binom{6}{3} = 20$ triples of $P$ are non-collinear (`COLLINEAR_TRIPLES = 0`), no $q \in P \setminus S$ can lie on $\partial(\mathrm{conv}(S))$, and no subset of size $\ge 3$ has a degenerate hull.
   - Independently verified all **11** convex-invalid subsets (`[0,1,2]`, `[0,2,3]`, `[0,3,5]`, `[1,2,5]`, `[1,3,5]`, `[0,1,2,3]`, `[0,1,2,5]`, `[0,1,3,5]`, `[0,2,3,5]`, `[1,2,3,5]`, `[0,1,2,3,5]`, every one containing $p_4$ strictly in its interior) exclude exactly $375$ of the $945$ trees, leaving **$570$** relaxed-valid trees (and **$465$** when sibling convex-hull disjointness is additionally enforced, confirming `scout-1-proof.md`'s parenthetical remark on line 90).
3. **Independent exact geometry & 60-digit Decimal cross-check:**
   - Verified all 5 disjoint polygons (`CA, CB, C2, C1, C0`) using exact `fractions.Fraction` segment-intersection and Dan Sunday signed winding numbers: all 5 are strictly simple CCW (`area2 = 26004, 26004, 60404, 338189222, 640866284`), enclose exact subsets `[0,1], [2,3], [4,5], [0,1,2,3], [0,1,2,3,4,5]`, `C1` is strictly reflex at `(0, 104)` ($\mathrm{cross} = -2120848 < 0$), and all 10 polygon pairs have strictly disjoint boundaries with the exact nesting/exteriority relations of `(((0,1),(2,3)),(4,5))`.
   - Verified all 17 `SQRT_WITNESSES` match `math.isqrt(d * 10**12)` identically.
   - 60-digit `Decimal` totals match every pure-integer bound in `scout-1-verify.py`:
     - `DISJ_INNER = 126883.4096445502` ($\le 126883.409652$)
     - `DISJ_TOTAL = 197862.1308352171` ($\le 197862.130844$)
     - `IDEAL_TOTAL = 197778.9648009255` ($\le 197778.964804$)
     - `MIN_CVX_INNER = 127654.0569608910` ($\ge 127654.056956$)
     - `MIN_CVX_TOTAL = 198590.1827333520` ($\ge 198590.182726$), uniquely tied between `((0,1),((2,3),(4,5)))` and `(((0,1),(4,5)),(2,3))`
     - Exact ratios: `IDEAL = 1.0041016391 > 1.0041`, `DISJ = 1.0036795919 > 1.0036`, `INNER_DISJ = 1.0060736649`.

## 4. Verifier Execution & External AST Audit

- **Command:** `.venv/bin/python -B -W error -u targets/poon-cs0602080-pants-convexity/notes/scout-1-verify.py`
- **Exit code:** `0`
- **Verbatim stdout:**
  ```text
  AST_SELF_AUDIT=PASS nodes=4456 imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub']
  WITNESSES=17 SCALE=1000000 TREES_ALL=945 TREES_RELAXED_VALID=570 COLLINEAR_TRIPLES=0
  NC_DISJOINT_INNER_UP=126883409652 NC_DISJOINT_TOTAL_UP=197862130844 IDEAL_TOTAL_UP=197778964804
  MIN_CVX_INNER_LOW=127654056956 MIN_CVX_TOTAL_LOW=198590182726 BEST_CVX_TREE=((0,1),((2,3),(4,5)))
  GAP_DISJOINT_INNER=770647304 GAP_DISJOINT_TOTAL=728051882 GAP_IDEAL_TOTAL=811217922
  RATIO_IDEAL_GT_1_0041=PASS RATIO_DISJOINT_GT_1_0036=PASS
  ALL_CHECKS_PASSED
  ```
- **Independent external AST check:** `imports=['ast', 'sys'] floats=0 divs=0 asserts=0` (every check uses explicit `if ...: fail(...)`, zero float literals, zero division/floor-div/modulo/power operators).
- **Code inspection:** Verified `verify_sqrt_witnesses`, `seg_cross_or_touch`, `check_simple_ccw_polygon`, `point_strictly_inside_poly` (half-open horizontal ray casting with exact `cross(lo, hi, p) > 0` sign), `check_strictly_inside`/`check_strictly_exterior`, `convex_hull`, `strictly_inside_convex_ccw`, and `all_full_binary_trees` line by line; no bugs or edge-case defects found.

## 5. Findings (Blocking vs. Non-Blocking)

- **Blocking issues (`B*`):** None.
- **Non-blocking nits (`N*`):**
  - **N1 (Touching-limit verification completeness in `scout-1-verify.py`):** `scout-1-verify.py` checks `IDEAL_C1` simplicity/reflexivity and computes `IDEAL_TOTAL_UP`, without explicitly verifying `IDEAL_C0` or the $t \to 0^+$ disjoint perturbation converging to `IDEAL_CYCLES`. Independently confirmed both (`IDEAL_C0` is strictly convex CCW, and scaling the vertex offsets of `POLY_CA..C0` around their anchor points in $P$ by $t \in \{10^{-1}, 10^{-3}, 10^{-6}\}$ preserves simplicity, CCW orientation, exact containment, and strict pairwise disjointness); moreover, the strictly disjoint integer witness `POLY_CA..C0` alone suffices to disprove convexity.
  - **N2 (Unverified parenthetical estimate `≈ 1.004237` in §1):** Section 1 mentions `"up to ≈ 1.004237 in the 6-point trapezoid family as y_4 -> 0+"`. This remark is not verified by `scout-1-verify.py`; for the fixed trapezoid coordinates of §2, taking $y_4 \to 0^+$ actually *lowers* the ratio to `1.0040187` (vs. `1.0041016` at $y_4 = 100$), while varying $(x_1, y_1, y_5)$ in the 6-point trapezoid family reaches at least `1.004468` (e.g., at `(7000, 9500, -15000)`). Both certified bounds (`> 1.0041` touching, `> 1.0036` disjoint) are exact.
  - **N3 (Minor expository phrasing in §2 Intuition, L29):** Quoting single-segment lengths (`≈ 10440.31 each`) for the legs $\{p_0, p_1\}, \{p_2, p_3\}$ in the same sentence as the doubled cycle length (`2 · 15100 = 30200`) for $\{p_4, p_5\}$ is mildly inconsistent; each leg's 2-point cycle length is $2 \times 10440.31 \approx 20880.61$. (`scout-1-verify.py` doubles all 2-point cycles accurately.)
  - **N4 (Explicit 4-cycle bijection justification & L15 scope):** Section 3's Lemma item 1 explicitly states the 5-internal-node binary tree correspondence for the $5$-cycle model; the optional 4-cycle model (excluding $C_0$) inherits the exact same 945-tree enumeration via Euler characteristic ($\chi(S^2 \setminus (P \cup \{\infty\})) = -5$, proved in §3 above). As properly disclosed in §1, Sentence 2's exact worst-case ratio / upper bound remains open.
