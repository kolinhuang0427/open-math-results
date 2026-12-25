# Gate 1 Independent Verification — `adamus-dmtcs459-conjb-balanced-bipartite`

- **Verifier:** `check-1`
- **Verdict:** **PASS** (0 blocking defects; 2 trivial verbatim/metadata nits + 1 operator remark below)
- **Date:** 2026-12-25
- **Files present:** `TARGET.md` (56 lines), `COUNTEREXAMPLE.md` (78 lines), `verify.py` (301 lines), `notes/novelty-scout-3.md` (36 lines). No `CONTESTED.md`, no `__pycache__`/`*.pyc`.

## Primary Source & Verbatim Check

- **Paper:** Janusz Adamus and Lech Adamus, *"Ore and Erdős type conditions for long cycles in balanced bipartite graphs"*, *Discrete Mathematics & Theoretical Computer Science (DMTCS)*, Vol. 11:2 (2009), pp. 57–69 (PDF running header prints `57–70`), `doi:10.46298/dmtcs.459`, `hal-00988209`, diamond OA / HAL Authorisation v1.
- **Downloaded OA VoR PDF:** `https://hal.science/hal-00988209v1/document` (redirects to `inria.hal.science`, `HTTP 200`, `240,366` bytes, 15 pp. incl. HAL cover, SHA-256 `a3b7c5a8980215d2e631d8beac300be2efef4ca8be0ed6cd4cd52e750ea5095a`).
- **Pages visually verified (`page_image`):**
  - Pages 1–2 (`medium`): HAL cover (`pp. 57–69`, submitted 7 May 2014); journal p. 57 header (`DMTCS vol. 11:2, 2009, 57–70`, `received February 12, 2009, revised June 15, 2009, accepted June 16, 2009`).
  - Pages 3–4 (`high`): journal p. 58 Conjecture A (explicitly `2-connected`), **Conjecture B** (no `2-connected` hypothesis), Remark 1.5; p. 59 Example 1.6, Example 1.7, §2 notation (simple undirected graphs, no connectivity assumption).
  - Page 6 (`medium`): journal p. 61 Conjecture 3.2, Example 3.3, Example 3.4, Theorem B ($k = 1$).
- **Verbatim nit:** PDF p. 58 prints `k \in \mathbb{Z}` (same typo as Conjecture 3.2 on p. 61), whereas `TARGET.md:23` and `COUNTEREXAMPLE.md:5` quote `k \in \mathbb{N}`. Since $k \ge r \ge 2$ satisfies both, this is non-blocking; polish to `k \in \mathbb{Z}` `[sic]` before publication.

## Mathematical Hand-Audit

- **Family $G(n, k, r)$ ($r \ge 2, k \ge r, n \ge 2k + 2r$):** $X = A \cup B$, $Y = C \cup D$, $|A| = k+1 \ge 3$, $|B| = n-k-1 \ge 5$, $|C| = r \ge 2$, $|D| = n-r \ge 6$, fixed $y_0 \in C$, $E = (A \times C) \cup (B \times D) \cup (B \times \{y_0\})$. Simple, connected, balanced bipartite of order $2n$.
- **Degrees:** $d(A) = r$, $d(B) = n - r + 1 > r$, $d(C \setminus \{y_0\}) = k + 1 > r$, $d(y_0) = n > r$, $d(D) = n - k - 1 > r$. Hence $\delta(G) = r \ge r$.
- **Edge count:** $\|G\| = (k+1)r + (n-k-1)(n-r+1) = n^2 - nk - nr + 2kr + 2r - k - 1$. Subtracting $n(n-k-r)+r(k+r) = n^2 - nk - nr + kr + r^2$ gives $(r - 1)(k - r + 1) \ge 1 > 0$. Exact.
- **Cut-vertex cycle bound:** Removing $y_0$ separates $A \cup (C \setminus \{y_0\})$ from $B \cup D$. Every simple cycle lies in $A \cup C$ (length $\le 2r < 2(n-k)$) or $B \cup D \cup \{y_0\}$ (length $\le 2(n-k-1) = 2n-2k-2 < 2n-2k$). Thus no $C_{2n-2k}$ (or longer) exists.
- **Smallest instance $G(8, 2, 2)$:** Order $16$, $\delta = 2$, $\|G\| = 41 > 40$, max cycle length $10 < 12$. Exact.
- **`G_0` remark (`verify.py:248-269`):** Confirmed `cyc14 = (16,9,0,8,3,10,4,11,5,12,6,13,7,17)` is a valid simple 14-cycle in $G_0$.

## Clean-Room Independent Verification (Zero-Float)

Script: `/Users/kolin/.gemini/antigravity/brain/51f34363-cd3f-4446-a07c-9ecf74f01c33/scratch/check_adamus09.py` (exit `0`):
- `G822_RAW_EXACT_OK |E|=41 thresh=40 delta=2 max_cyc=10` (raw un-decomposed exact DFS)
- `FAMILY_OK count=336` ($2 \le r \le 8, r \le k \le 12, 2k+2r \le n \le 2k+2r+5$)
- `CLEAN_ROOM_ADAMUS09_OK`

## Finder `verify.py` Audit & Run

- **Read in full:** lines 1–301.
- **External AST audit:** `IMPORTS: ['ast', 'sys']`, `EXT_AST_HITS: [(244, 'BINOP:Mod'), (269, 'BINOP:Mod')]` (pure-integer `%` for cycle wrap-around; zero floats/complex/Decimal/Fraction/Div/FloorDiv/Pow/pow/round/divmod/eval/exec/compile/`__import__`).
- **Execution:** `.venv/bin/python -B -W error -u targets/adamus-dmtcs459-conjb-balanced-bipartite/verify.py` (exit `0`):
  - `AST_SELF_AUDIT=PASS`
  - `G_8_2_2_EXACT_OK |E|=41>40 delta=2 conn=True max_cyc=10<12`
  - `G_10_3_2_EXACT_OK |E|=62>60 delta=2 conn=True max_cyc=12<14`
  - `FAMILY_GRID_OK instances=420`
  - `G0_C14_CHECK_OK`
  - `ALL_CHECKS_PASSED`

## Minor Non-Blocking Nits / Remarks

1. **Verbatim nit (`TARGET.md:23`, `COUNTEREXAMPLE.md:5`):** VoR p. 58 writes `k \in \mathbb{Z}` (quoted as `k \in \mathbb{N}`); polish to `k \in \mathbb{Z}` `[sic]`.
2. **Metadata remark (`TARGET.md:5,14`):** PDF p. 57 header prints `57–70` while HAL/DMTCS metadata says `57–69`.
3. **Operator disclosure (Gate 5):** Disclose pure-integer `%` at `verify.py:244,269`.

## Hygiene & Dedup

- Dedup clean (`targets/adamus-0711.4394-long-cycle-conjecture` is a different single-author non-bipartite paper).
- Hygiene grep clean (sole `owner:` hit is `TARGET.md:3:owner: scout-3`; no `429`/quota/rate-limit leaks or `## Literature Check`).
- `0` `__pycache__` / `*.pyc` files.

## Gate 2 Handoff

- Routed to `watch-1` for Gate 2 novelty check (no OpenAlex calls — daily `HTTP 429` cooldown until `~2026-12-26T04:40Z`; note prior `adamus-0711.4394` G2 log recorded `OA: cit=8` vs `S2=6` on `dmtcs.459`, so flag the 2 unindexed citers as a G3/post-cooldown residual!). Also check `CR` (respect `429`), `DataCite` (timed out for `scout-3`), paywalled `10.1016/j.disc.2026.115276` (Zhou & Cai 2026 *DM*), `GH`, `LTS`, `Palomar`, and `Hexagon`.
