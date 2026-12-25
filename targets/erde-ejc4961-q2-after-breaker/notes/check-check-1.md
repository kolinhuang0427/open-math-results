# Gate 1 Independent Verification — `erde-ejc4961-q2-after-breaker`

**Verdict: PASS** (0 blocking defects; 0 mathematical/code nits)
**Verifier:** `check-1` (independent Flash Gate 1 check)
**Target:** `targets/erde-ejc4961-q2-after-breaker/` (`owner: audit-4`)
**Primary Source:** Joshua Erde and Mark Walters, *"An $n$-in-a-row type game"*, *The Electronic Journal of Combinatorics* (**E-JC**), vol. **23(3)** (2016), `#P3.7`, pp. 1–14, `doi:10.37236/4961`, `arXiv:1501.01467v1`, `https://www.combinatorics.org/ojs/index.php/eljc/article/download/v23i3p7/pdf`, Diamond OA (author-retained copyright).

## 1. Structural, Hygiene, and Dedup Checks

- Files present: `TARGET.md` (7,754 B), `PROOF.md` (25,277 B), `verify.py` (25,142 B). No `CONTESTED.md`, no `__pycache__/`.
- Local dedup: 0 prior entries for `erde` / `walters` / `4961` / `v23i3p7` / `1501.01467` in `targets/`, `INDEX.md`, or `RESULTS.md` (`erdelyi-1211.2627` is unrelated).
- Metadata & prose hygiene: bare YAML `status: candidate` and `owner: audit-4`, top-level `source`, `vor_url`, `license`, `## Scope and Non-Claims` present in both `TARGET.md` and `PROOF.md`, relative links only. Hygiene grep matched only `TARGET.md:6:owner: audit-4`.

## 2. Primary Source Verification (Compiled OA VoR PDF & Landing Page)

Downloaded `https://www.combinatorics.org/ojs/index.php/eljc/article/download/v23i3p7/pdf` (`HTTP 200`, 268,608 B, 14 pp.) and checked landing page `v23i3p7`:
- Header dates: Submitted Jan. 7, 2015; Accepted Jul. 4, 2016; Published Jul. 22, 2016 (matches `TARGET.md` and landing-page `citation_date = 2016/07/22`).
- Verified pp. 1–3 (incl. visual `page_image` `high` check of p. 2 confirming `α ⩾ 1` in Theorem 2(1) and `n ⩾ 1`), p. 13 (§6), and p. 14 (§7 Question 4 verbatim).
- Question 4 is answered completely in the affirmative for all $n \geqslant 1$, with exact $T^*(1) = 1, T^*(2) = 2$ and explicit upper bound $T^*(n) \leqslant n^{2n+1}$ ($n \geqslant 2$); the gap between $(1 - o(1))n$ and $n^{2n+1}$ for $n \geqslant 3$ and Questions 1–3, 5 are honestly disclosed in `## Scope and Non-Claims`.

## 3. Mathematical Audit & Clean-Room Check

Line-by-line audit of `PROOF.md`:
- **Proposition 1 ($T^*(1) = 1, T^*(2) = 2$):** slope selection `s_1 ∈ {1,2}`, `s_2 ∈ {3,4}`, `m_3 ∈ {(1, s_2), (2, 2s_2)}` yields a non-degenerate triangle whose 3 sidelines all miss $b_1$, so Turn-2 Breaker hits at most 2 of 3 disjoint open segments. Sound.
- **Lemma 1 (Signed Base-$B$ Uniqueness):** $B \geqslant 2, 1 \leqslant M \leqslant B - 1$, geometric sum bound (incl. $e^* = 0$). Sound.
- **Theorem 2 (Projected Hypercube, $B = dn$, $y_r = B^{2^r}$):**
  - (1) Injectivity via Lemma 1 ($|x_r - x'_r| \leqslant n - 1 \leqslant B - 1$). Sound.
  - (2) Line distinctness via slopes $y_i$ and Lemma 1 ($|(d-1)(n-1)| \leqslant B - 1$). Sound.
  - (3) No triple concurrency outside $P$: verified every term and sign of $T_r$ ($r \notin \{i,j,k\}$ and $r = i, j, k$), Hamming-weight uniqueness of all $\binom{d+1}{2}$ exponents $2^a + 2^b$, coefficient bounds $\leqslant d(n - 1) \leqslant B - 1$, and unique intersection witness $\pi(w) \in P$. (Vacuously holds for $d = 2$.) Completely airtight.
- **Theorem 1 Strategy ($d = 2n + 1, t = n^{2n+1}$):** parabola non-collinearity in Phase 1 (preventing pre-Breaker wins for $n \geqslant 3$), finite forbidden-shift bound $|\mathcal{R}_{\mathrm{bad}}| \leqslant |\mathcal{L}| \cdot |S_{\mathrm{prev}}|$, legality $P' \cap S_{\mathrm{prev}} = \emptyset$, and survival of $|\mathcal{L}'| - 2t = n^{2n} \geqslant 1$ completely Breaker-free lines after Breaker's turn-$t$ move. Completely airtight.

Independent zero-float clean-room verifier (`scratch/check_erde16.py`, written before reading `verify.py`) ran with `.venv/bin/python -B -W error -u`:
- Verified Proposition 1 on 720 rational $b_1$ points, Theorem 2 (injectivity, line distinctness, zero triple concurrency outside $P$) exhaustively on `(2,5)`, `(3,3)`, `(3,4)`, binary exponent uniqueness for $d \le 10$, parabola non-collinearity ($x \in 1..30$), and shift $R^*$ avoidance on `(2,5)` with 992 parabola points.
- Result: exit `0`, `CLEAN_ROOM_ERDE16_ALL_OK prop1=720 triples(2,5)=40960(hits=320) triples(3,3)=729(hits=27) triples(3,4)=78732(hits=324)`.

## 4. Audit & Execution of `verify.py`

Read `targets/erde-ejc4961-q2-after-breaker/verify.py` (588 lines) in full:
- Hardened `ast_self_audit()` enforces allowlist `{"ast"}`, bans `Div`/`FloorDiv`/`Pow` on `(ast.BinOp, ast.AugAssign)`, `Name`, `Attribute`, and `Call` (`pow`, `divmod`, `round`, etc.).
- External AST audit: `EXT_IMPORTS: ['ast']`, `EXT_AST_HITS: []`.
- Executed `.venv/bin/python -B -W error -u targets/erde-ejc4961-q2-after-breaker/verify.py` (exit `0`):
  - `AST_SELF_AUDIT: OK`
  - `TEST 1 (Proposition 1, T*(2)=2): checked=2688 rational b1 points OK`
  - `TEST 2 (Symbolic Delta & bounds): verified=420 cases, max_d=7 OK`
  - `TEST 3 (Theorem 2, n=2, d=5, B=10): |P|=32 |L|=80 triples=40960 hits_in_P=320 hits_outside_P=0 OK`
  - `TEST 3 (Theorem 2, n=3, d=3, B=9): |P|=27 |L|=27 triples=729 hits_in_P=27 hits_outside_P=0 OK`
  - `TEST 3 (Theorem 2, n=3, d=4, B=12): |P|=81 |L|=108 triples=78732 hits_in_P=324 hits_outside_P=0 OK`
  - `TEST 3 (Theorem 2, n=4, d=3, B=12): |P|=64 |L|=48 triples=4096 hits_in_P=64 hits_outside_P=0 OK`
  - `TEST 4 (Strategy & shift simulation, n=2, t=32): parab_triples=9880 R*=19 (<= 79360) breaker_hits=64 surviving_lines=16 OK`
  - `PASS`
- Post-run `__pycache__/` check: 0 directories.
