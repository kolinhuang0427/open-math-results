# Gate 1 Independent Verification — `hoshino-jair3388-bttp-n3-max-trips`

- **Verifier:** `check-1`
- **Verdict:** **PASS** (0 blocking defects, 0 nits; 2 minor disclosure/polish remarks below)
- **Date:** 2026-12-25
- **Files present:** `TARGET.md` (50 lines), `PROOF.md` (94 lines), `verify.py` (425 lines), `notes/novelty-scout-1.md` (16 lines). No `CONTESTED.md`, no `__pycache__`/`*.pyc`.

## Primary Source & Verbatim Check

- **Paper:** Richard Hoshino and Ken-ichi Kawarabayashi, *"Scheduling Bipartite Tournaments to Minimize Total Travel Distance"*, *Journal of Artificial Intelligence Research* **42** (2011), pp. 91–124, `doi:10.1613/jair.3388`, diamond OA (`©2011 AI Access Foundation. All rights reserved.`).
- **Downloaded OA VoR PDF:** `https://www.jair.org/index.php/jair/article/download/10723/25618` (`HTTP 200`, `644,483` bytes, 34 pages, SHA-256 `4b615bd880047830d8827077b14617eb19b3f121fa53d4295adf2a130c195420`).
- **Pages visually/textually verified:**
  - Page 1 (`page_image`, `medium`): title, authors, `Submitted 5/11; published 10/11`, copyright footnote.
  - Pages 4–5 / pp. 94–95 (`page_text`): Section 2 BTTP rules `(a)` at-most-three, `(b)` no-repeat, `(c)` each-venue, trip definition (p. 94); 6-point example $x_1=(8,0), x_2=(9,0), x_3=(0,4), y_1=(6,1), y_2=(0,7), y_3=(3,5)$ and minimal distance $18+16\sqrt{5}+16\sqrt{2}+3\sqrt{13}+5\sqrt{10}+2\sqrt{130}+\sqrt{61}$ (p. 95).
  - Pages 27–28 / pp. 117–118 (`page_image`, `high`): $60 \times 2^9 = 30720$ feasible schedules, Table 10, verbatim p. 117 open statement, and verbatim Problem 5 across pp. 117–118.
- **Drift:** None. Working restatement matches verbatim primary source; degenerate (collinear / coinciding) points are cleanly handled and disclosed.

## Mathematical Hand-Audit

- **Setup & travel-count vectors:** $V = \{0..5\}$, $|E| = 15$, closed walks $W_t = (t, \ell_t(0), \dots, \ell_t(5), t)$, $\mathrm{trips}(S) = \sum_e v(S)_e$, $D(S) = \langle v(S), d \rangle$ for any symmetric $D$ with $D_{p,p} = 0$. Exact.
- **Symmetry group:** $G = (S_3 \times S_3) \rtimes \mathbb{Z}_2$ (order $72$) preserves BTTP feasibility `(a)–(c)`, trip counts, $\mathcal{V}_{\le 27}$, $\mathcal{V}_{\ge 28}$, and the $60$ triangle-inequality vectors $\tau_{i,j,k} = e_{\{i,k\}} + e_{\{k,j\}} - e_{\{i,j\}}$ (distinct $i,j,k$, $i < j$).
- **Farkas implication:** From $D \cdot v_0 = \sum a_r u_r + \sum b_s \tau_s$ with $D > 0$, $a_r > 0$, $\sum a_r = D$, $u_r \in \mathcal{V}_{\le 27}$, $b_s > 0$, $\sum b_s \ge D$, applying $\sigma^{-1}$ and taking the inner product with $d$ yields $D \cdot D_{\mathrm{mat}}(S) \ge D \cdot \min_r \langle \sigma^{-1}(u_r), d \rangle + \sum b_s \langle \sigma^{-1}(\tau_s), d \rangle$. Since every triangle inequality is $\ge 0$ (and strictly $> 0$ for strict metrics / non-collinear points in $\mathbb{R}^2$, with $\sum b_s \ge D > 0$), both Parts 1 and 2 follow immediately.
- **Lower bound $f(3) \ge 27$:** Exact integer square-root bracketing at scale $S = 10^{12}$ with $\mathrm{lb}(S) - \min_{S'} \mathrm{ub}(S') \ge 9{,}341{,}031{,}001 > 0$ for all $30{,}718$ non-optimal schedules rigorously certifies uniqueness of the mirror-image $27$-trip pair and its exact radical sum.

## Clean-Room Independent Verification (Zero-Float)

Script: `/Users/kolin/.gemini/antigravity/brain/51f34363-cd3f-4446-a07c-9ecf74f01c33/scratch/check_hoshino11.py` (independently enumerates all schedules and orbits from scratch; loads only constant literal tables `LO_VECS` and `CERTS` via `ast.literal_eval`; exit `0`):
- `60` unoriented matching sequences, `30,720` feasible schedules, `11,214` distinct travel-count vectors, trip range `24..36`.
- `FARKAS_INDEP_OK orbits_lo=47 orbits_hi=136 lo_vecs=462` (every `LO_VECS` entry verified in $\mathcal{V}_{\le 27}$; all `136` canonical $\ge 28$-trip orbits covered exactly once; every linear identity and sign/sum constraint verified).
- `LOWER_BOUND_INDEP_OK winners=2 trips=27 gap=9341031001` (exact squared distances, unique mirror pair `(2,1,3,0,2,0,3,2,1,3,2,2,1,2,3)`, exact radical dict `{1:18, 2:16, 5:16, 10:5, 13:3, 61:1, 130:2}`).
- `CLEAN_ROOM_HOSHINO11_OK`

## Finder `verify.py` Audit & Run

- **Read in full:** lines 1–425 (both byte chunks).
- **External AST audit:** `IMPORTS: ['ast', 'itertools', 'pathlib']`, `EXT_AST_HITS: [(389, 'BINOP:Mod'), (390, 'NAME:divmod'), (51, 'NAME:float'), (51, 'NAME:complex')]` — line 51 is `isinstance(node.value, (float, complex))` inside `ast_self_audit`; lines 389–390 are pure-integer `%` and exact-integer `divmod` (asserting `rem == 0`) inside the square-free radical check. Zero floats/complex/Decimal/Fraction/Div/FloorDiv/Pow/pow/eval/exec/compile/`__import__`/math imports.
- **Execution:** `.venv/bin/python -B -W error -u targets/hoshino-jair3388-bttp-n3-max-trips/verify.py` (exit `0`):
  - `AST_SELF_AUDIT=PASS`
  - `ENUMERATED schedules=30720 distinct_vectors=11214`
  - `FARKAS=PASS orbits_le27=47 orbits_ge28=136 lo_vecs_used=462 max_denom=1630 max_terms=15 min_sum_b_minus_D=0`
  - `LOWER_BOUND_27=PASS optimal_count=2 optimal_trips=27 min_margin_scaled=9341031001 radicals=[(1, 18), (2, 16), (5, 16), (10, 5), (13, 3), (61, 1), (130, 2)]`
  - `RESULT: f(3)=27 PROVED (all 6-point metric spaces; strict without collinearity)`

## Minor Non-Blocking Remarks

1. **Operator disclosure (Gate 5):** `TARGET.md` already discloses `divmod` (L390) and `>> 1` (L104); also disclose pure-integer `%` at `verify.py:389` when publishing to `RESULTS.md`.
2. **Hygiene note:** `TARGET.md:43` links `[notes/novelty-scout-1.md](notes/novelty-scout-1.md)` (harmless relative link; optional to omit worker-named link from `TARGET.md` body).

## Hygiene & Dedup

- Dedup clean across `targets/`, `INDEX.md`, `RESULTS.md` (`0` collisions).
- Hygiene grep clean (sole `owner:` hit is `TARGET.md:13:owner: scout-1`; no `429`/quota/rate-limit leaks or `## Literature Check`).
- `0` `__pycache__` / `*.pyc` files.

## Gate 2 Handoff

- Routed to `watch-2` for Gate 2 novelty check (no OpenAlex calls — daily `HTTP 429` cooldown until `~2026-12-26T04:40Z`; stop immediately on any `429`). Note `notes/novelty-scout-1.md` checked only `OCv2=0`, `novelty_grep`, `IIS`, and 3 web queries — please cover `CR` (respecting `429`), `S2`, `arXiv API`, `DataCite`, `HAL`, `Zenodo`, `GH`, `LTS`, `Palomar`, and `Hexagon`.
