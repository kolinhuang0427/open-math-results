# Gate 1 Independent Verification — `milson-ejc1498-conj6-1-simplex-distinct`

- **Verifier:** `check-1`
- **Verdict:** **PASS** (0 blocking defects, 0 prose nits; 3 minor script/audit remarks below)
- **Date:** 2026-12-25
- **Files present:** `TARGET.md` (55 lines), `PROOF.md` (210 lines), `verify.py` (388 lines), `notes/novelty-scout-2.md` (24 lines). No `CONTESTED.md`, no `__pycache__`/`*.pyc`.

## Primary Source & Verbatim Check

- **Paper:** R. Milson, *"Composition sum identities related to the distribution of coordinate values in a discrete simplex."*, *The Electronic Journal of Combinatorics* **7** (2000), `#R20`, pp. 1–14, `doi:10.37236/1498`, diamond OA (author-retained copyright; zero paywalled journal extension).
- **Downloaded OA VoR PDF:** `https://www.combinatorics.org/ojs/index.php/eljc/article/download/v7i1r20/pdf` (`HTTP 200`, `162,612` bytes, 14 pages, SHA-256 `b1ceca8fbf5af5acc269aebb4e7af07a06c2ae4e722293c8f6a1918a39f88a1d`).
- **Pages visually/textually verified:**
  - Page 1 (`page_image`, `medium`): title, author, `Submitted: March 27, 2000; Accepted: April 13, 2000.`
  - Page 2 (`page_text`): `the electronic journal of combinatorics 7 (2000), #R20`, $S^3(n) = \{(x, y, z) \in \mathbb{N}^3 : 0 \le x < y < z \le n\}$, Theorem 1.1.
  - Pages 12–14 (`page_image`, `high`): p. 12 confirms $0$-indexing via $\binom{j+1}{2}\binom{n-j-1}{2}$ for $x_3 = j+1$ in $S^5(n)$; p. 13 Conjecture 6.1 verbatim word-for-word; p. 14 references including `[5]` `math-ph/9912007`.
- **Drift:** None. Working restatement matches verbatim primary source and strictly strengthens $d < N/2 - 1$ to $1 \le d < N/2$, covering both the literal ($\exists l_0(N,d,n) \ge 2$) and fixed-$l$ asymptotic ($l_0 = \Theta_{N,d}(\sqrt{n}) \to \infty$) readings of *"every sufficiently small cardinality $l$"*.

## Mathematical Hand-Audit

- **Setup & multiplicity formula:** $m_d(i) = \binom{a+i}{a}\binom{k+b-i}{b}$ for $0 \le i \le k = n - N + 1$, $a = d - 1 \ge 0$, $b = N - d$, $a + b = N - 1$, $b - 1 - a = N - 2d \ge 1 \iff d < N/2$. Exact.
- **Lemma 1** ($F_m(x) = P_m(x)/(1-x)^{2m+1}$): all Chu–Vandermonde steps, index ranges ($i < j \le m$ and $i < m - r$ vanishing cases), binomial factor identity, and Eq. (1) with $(2a+1)+(2b+1) = 2N$ exact.
- **Lemma 2** ($S_{m,r}(x) = (M^m)_{r,0}$ and $\mathrm{TP}_2(\mathbb{Z}_{\ge 0}[x])$): Pascal-square recurrences for $r = 0$ and $r \ge 1$ (incl. boundary $j = 0$, $r = m+1$); base $2 \times 2$ minors of $M$ ($1 + x^2$ at $r_1 = 0$, $1 + x + x^2$ at $r_1 \ge 1$); finite-support Cauchy–Binet induction exact.
- **Lemma 3** ($P_a P_b - P_{a+1} P_{b-1} = 2x(P_a Q_{b-1} - Q_a P_{b-1}) \in \mathbb{Z}_{\ge 0}[x]$, $[x^1] \ge 2(b-1-a)$): cancellation, $M^c = M^a M^{c-a}$ expansion ($j = 0$ vanishes, $0 < 1$ and $0 < j$), $a = 0$ base check, and lower-triangular $M(0)$ evaluation of $j = 1$ term exact.
- **Step 3 (Part 1):** $p_2(m_d) - p_2(m_{d+1}) \ge 2(N - 2d)\binom{k+2N-2}{2N-1} > 0$ and $e_2(m_{d+1}) - e_2(m_d) = \frac{1}{2}(p_2(m_d) - p_2(m_{d+1}))$ exact.
- **Step 4 (Part 2):** 1st/2nd-order Bonferroni inequalities ($1 - t \le \mathbf{1}_{t=0} \le 1 - t + \binom{t}{2}$), pair counts $3\binom{l}{3} + 3\binom{l}{4} = \binom{\binom{l}{2}}{2}$, bounds $p_3 \le M^2 S$ and $p_2^2 \le M^2 S^2$, factor $(l-2)(l+1)/4 < l^2/4$, $M(m_d) \le (k+N)^{N-1}/(a!\,b!)$, $n \ge 2N-1 \Rightarrow k+N \le 2k$, and $l_0(N,d,n) \le k+1$ check exact.

## Clean-Room Independent Verification (Zero-Float)

Script: `/Users/kolin/.gemini/antigravity/brain/51f34363-cd3f-4446-a07c-9ecf74f01c33/scratch/check_milson00.py` (run with `.venv/bin/python -B -W error -u`, exit `0`):
- `LEMMA1_OK m=0..8`
- `LEMMA2_OK m=0..6 minors=507` (explicitly guarded against truncation boundary `max(r2, c2) + m >= sz`)
- `LEMMA3_OK pairs=66`
- `DIRECT_AND_BONFERRONI_OK triples=36 l0(5,1,100000)=3`
- `CLEAN_ROOM_MILSON00_OK`

## Finder `verify.py` Audit & Run

- **Read in full:** lines 1–388.
- **External AST audit:** `IMPORTS: ['ast', 'pathlib']`, `EXT_AST_HITS: [(50, 'NAME:divmod'), (73, 'NAME:divmod'), (197, 'NAME:divmod')]` (all exact-integer `divmod`; zero float/complex/Decimal/Fraction/Div/FloorDiv/Mod/Pow/pow/eval/exec/compile/`__import__`/math imports).
- **Execution:** `.venv/bin/python -B -W error -u targets/milson-ejc1498-conj6-1-simplex-distinct/verify.py` (exit `0`):
  - `AST_SELF_AUDIT=PASS`
  - `LEMMA1_OK: m=0..11, i=0..15`
  - `LEMMA2_OK: S_{m,r}=(M^m)_{r,0} for m=0..8, 18225 2x2 minors >= 0`
  - `LEMMA3_OK: 190 pairs (0 <= a <= b-2 <= 18)`
  - `PARTS1_AND_2_OK: 1170 triples (N=3..20, 1<=d<N/2, n=N..N+12)`
  - `DIRECT_TUPLE_CHECK_OK: (N,n) in [(3,3),(3,5),(5,5),(5,6),(5,7)]`
  - `THRESHOLD_GROWTH_OK: l0(5,1,100000)=3`

## Minor Non-Blocking Remarks

1. **Exact-integer `divmod` (disclose at Gate 5):** `verify.py` calls exact-integer `divmod` at lines `50` (`exact_div`, asserting `r == 0`), `73` (`isqrt_floor`, asserting `x^2 <= n < (x+1)^2`), and `197` (`l0_threshold`, floor quotient).
2. **`M` truncation boundary (`verify.py:216-237`):** `build_M(10)` truncates $M$ to $10 \times 10$. Column $0$ (`Mp[r][0]`) is exact for all $m \le 8, r \le 9$, and $M_{10}^m$ is still $\mathrm{TP}_2(\mathbb{Z}_{\ge 0}[x])$ by Cauchy–Binet, though its bottom-right entries for $m \ge 2$ differ from the infinite matrix $M^m$. Clean-room `check_milson00.py` confirmed 507 strictly untruncated minors of $M^m$ ($m = 0..6$).
3. **Minor comments (`verify.py:304,368`):** Comments mention `l=2..k+1` (code checks `2..l0`) and `>= 3, 4` (code checks `l0(5,1,100000) == 3`).

## Hygiene & Dedup

- Dedup clean across `targets/`, `INDEX.md`, `RESULTS.md` (`1498` matches are unrelated IDs/line numbers).
- Hygiene grep clean (sole `owner:` hit is `TARGET.md:3:owner: scout-2`; no `429`/quota/rate-limit leaks or `## Literature Check`).
- `0` `__pycache__` / `*.pyc` files.

## Gate 2 Handoff

- Routed to `watch-4` for Gate 2 novelty check (no OpenAlex calls — daily `HTTP 429` cooldown until `~2026-12-26T04:40Z`; inspect residuals in `notes/novelty-scout-2.md` incl. Beck–Robbins 2015 `10.4169/amer.math.monthly.122.03.256`, `math-ph/9912007`, and preprint/GH/LTS/Palomar/Hexagon deltas).
