# Gate 1 Independent Verification — `condon-ejc5672-splitting-disjoint`

**Verdict: PASS** (0 blocking defects; 2 minor non-blocking nits)
**Verifier:** `check-1` (independent Flash Gate 1 check)
**Target:** `targets/condon-ejc5672-splitting-disjoint/` (`owner: scout-1`)
**Primary Source:** Daniel Condon, Samuel Coskey, Luke Serafin, and Cody Stockdale, *"On generalizations of separating and splitting families"*, *The Electronic Journal of Combinatorics* (**E-JC**), vol. **23**(3) (2016), `#P3.36`, pp. 1–19, `doi:10.37236/5672`, `https://www.combinatorics.org/ojs/index.php/eljc/article/download/v23i3p36/pdf`, Diamond OA (author-retained copyright).

## 1. Structural, Hygiene, and Dedup Checks

- Files present: `TARGET.md` (5,627 B), `COUNTEREXAMPLE.md` (10,275 B), `verify.py` (10,636 B). No `CONTESTED.md`, no `__pycache__/`.
- Local dedup: 0 prior entries for `condon` / `ejc5672` / `5672` / `v23i3p36` / `splitting-disjoint` in `targets/`, `INDEX.md`, or `RESULTS.md`.
- Metadata & prose hygiene: bare YAML `status: candidate` and `owner: scout-1`, `vor_url`, `license`, `## Scope and Non-Claims` present in both `TARGET.md` and `COUNTEREXAMPLE.md`, relative links only. Hygiene grep matched only `TARGET.md:3:owner: scout-1`.

## 2. Primary Source Verification (Compiled OA VoR PDF)

Downloaded `https://www.combinatorics.org/ojs/index.php/eljc/article/download/v23i3p36/pdf` (`HTTP 200`, 318,094 B, 19 pp.) and checked landing page `https://www.combinatorics.org/ojs/index.php/eljc/article/view/v23i3p36`:
- Header dates: Submitted Oct. 31, 2015; Accepted Aug. 10, 2016; Published Aug. 19, 2016 (matches `TARGET.md` and landing-page `citation_date = 2016/08/19`).
- Definitions (§1 p. 2), Theorem 25 (§3 p. 15), and final Conjecture (§3 p. 18) match `TARGET.md` and `COUNTEREXAMPLE.md` verbatim.

## 3. Mathematical Audit & Clean-Room Check

Hand-audit of `COUNTEREXAMPLE.md`:
- **`CE1` ($n=3, k \ge 7$, sizes $(3,2,2)$):** $B_1=\{1,2,4\}, B_2=\{2,3\}, B_3=\{1,3\}$ gives $2^{k-3} > 0$ vs disjoint $3 \cdot 2^{k-4}$ ($16 < 24$ at $k=7$). Sound.
- **`CE2` ($n=3, k \ge 9$, sizes $(3,3,3)$):** $B_1=\{1,2,4\}, B_2=\{2,3,5\}, B_3=\{1,3,6\}$ gives $26 \cdot 2^{k-6} > 0$ vs disjoint $27 \cdot 2^{k-6}$ ($208 < 216$ at $k=9$). Sound.
- **Infinite uniform odd ($s=2t+1, t \ge 1, k \ge 6t+3$) and even ($s=2t, t \ge 2, k \ge 6t$) families:**
  - Exact identities $2B^3 + 6A^2B - (A+B)^3 = -(A-B)^3 = -C_t^3 < 0$ (odd) and $2B'^3 + 6A'^2B' - (A'+B')^3 = -(A'-B')^3 = -C_{t-1}^3 < 0$ (even), with positivity $B, B' \ge 1$ and $\sum |B_i| \le k$. Completely airtight.
- **`CE0` ($n=3, k \ge 6$, sizes $(2,2,2)$):** unsplittable ($0 < 2^{k-3}$; $0 < 8$ at $k=6$). Sound.
- **Extension to all $n \ge 3$:** appending $n-3$ pairwise disjoint $r$-element sets multiplies both counts by $2^{k - k_0 - r(n-3)} \operatorname{sp}(r)^{n-3} > 0$. Sound.

Independent zero-float clean-room verifier (`scratch/check_condon16.py`, written before reading `verify.py`) ran with `.venv/bin/python -B -W error -u`:
- Verified `CE0` (`k=6,7`), `CE1` (`k=7,8`), `CE2` (`k=9`), exhaustive Venn-region minimality for `(2,2,2), k=6` (0 splittable CEs; unique unsplittable `CE0`) and `(3,2,2), k=7` (unique CE `CE1`), odd uniform family `t=1..8`, even uniform family `t=2..8`, and `n=3..6` extensions.
- Result: exit `0`, `CLEAN_ROOM_CONDON16_ALL_OK`.

## 4. Audit & Execution of `verify.py`

Read `targets/condon-ejc5672-splitting-disjoint/verify.py` (283 lines) in full:
- External AST audit: `IMPORTS: ['ast']`, `HITS: []`.
- Executed `.venv/bin/python -B -W error -u targets/condon-ejc5672-splitting-disjoint/verify.py` (exit `0`):
  - `AST_SELF_AUDIT=PASS`
  - `CHECK_CE0_UNSPLITTABLE=PASS (k=6: 0<8, k=7: 0<16)`
  - `CHECK_CE1_MIN_SPLITTABLE=PASS (k=7: 16<24, k=8: 32<48)`
  - `CHECK_CE2_UNIF3_SPLITTABLE=PASS (k=9: 208<216, k=10: 416<432)`
  - `CHECK_MINIMALITY_N3_222_322=PASS ((2,2,2): 0 splittable CEs; (3,2,2): 1 CE 16<24)`
  - `CHECK_UNIFORM_ODD_FAMILY=PASS (t=1..8, s=3..17, diff=-8*C_t^3)`
  - `CHECK_UNIFORM_EVEN_FAMILY=PASS (t=2..8, s=4..16, diff=-8*C_{t-1}^3, s=4 brute=208<216)`
  - `CHECK_EXT_N3_TO_6=PASS (n=3:16<24, n=4:32<48, n=5:64<96, n=6:128<192)`
  - `ALL_CHECKS_PASSED`
- Post-run `__pycache__/` check: 0 directories.

## 5. Non-Blocking Nits

1. **Minimality scope for `CE2` (`TARGET.md:40`, `COUNTEREXAMPLE.md:51`):** `n = 3, s = 3, k = 9` is proved minimal for `n = 3` (all `(2,2,2)` triples checked); excluding `n ≥ 4, s = 2` (splittable bipartite multigraphs of 2-element sets have ratio $2^{1+e-v} \ge 1$ per connected component) is not written out — add that 1-line note or qualify `CE2` as minimal for `n = 3`.
2. **Exact file size check:** note `TARGET.md` uses `vor_url` pointing directly to the PDF URL (valid) and omits a separate landing-page URL (trivial, non-blocking).
