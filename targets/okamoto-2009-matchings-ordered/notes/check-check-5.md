# Independent Verification Report (`check-5`) — `okamoto-2009-matchings-ordered`

**Verdict:** **PASS**  
**Checker:** `check-5` (Flash, independent pure-integer verifier)  
**Target:** `targets/okamoto-2009-matchings-ordered/` (*WG 2009*, LNCS 5911, pp. 296–307, `doi:10.1007/978-3-642-11409-0_26`)  
**UTC Time:** `2026-12-14T07:27Z`  
**Methodology:** Read `TARGET.md`, `PROOF.md`, and the cached prerequisite TeX (`tools/.arxiv_cache/eprint/2609.18132/exact-perfect-matchings-graph-classes.tex`) first without opening `verify.py`; audited every recurrence, valuation, Riccati/Sylvester/Gauss/Rational-Root argument, layer geometry, interval/permutation representation, and polynomial-time bit bound; wrote and passed `notes/check-check-5.py` from scratch (pure `int`, zero `Fraction`, zero `float`/`complex`/`ast.Div`); then inspected and ran `verify.py`.

---

## 1. Statement, Interface & Dependency Audit

- **Verbatim match:** Quotes `matchchordal.pdf` p. 2 accurately, covering all four open classes (bipartite permutation, interval bigraphs, proper/unit interval, interval).
- **Explicit prerequisite verified against cached TeX:** `arXiv:2609.18132v1` (Sep. 16, 2026 public preprint, not yet peer-reviewed) is disclosed transparently in `PROOF.md` §§1, 6. Verified `thm:word-hard` (`IS <=_T Word <=_T PairEval`, lines 2570–2583), §9 (`eq:monotone-top-block`–`eq:monotone-swaps`, `lem:monotone-representation`, lines 2699–2776), and §10 (`eq:geometric-scale`, `eq:intervals`, `tab:geometry`, `eq:probes`, lines 2966–3029) match `PROOF.md` identically.
- **`#P` membership:** Immediate for all four classes (guess edge subset, verify pairwise vertex-disjointness).

---

## 2. Step-by-Step Proof & Complexity Audit (`PROOF.md`)

- **Lemma 1 (Bipartite Probe Identity):** All four recurrences for $M_{u,v}$ (incl. 3-term row and diagonal recurrences), the defining $\mathbb{Z}[s]$ recurrences for $(P_{a,b}, R_{a,b})$, the degree bound $\deg \le a + b + 1$, and $P_{a,b}(-1) = f_{a,b} = [x^a y^b]\, a! b!\, e^{-x-y-xy}$ are exact. **No gaps.** *(Two tiny prose nits logged below at L79–80.)*
- **Lemma 2 (Clique Probe Identity):** Telephone recurrence, $\mathbb{Z}[s]$ recurrences for $(P_k, R_k)$, degree bounds $\lfloor k/2 \rfloor$ and $\lceil k/2 \rceil$, and $P_k(-1) + R_k(-1) = g_k = [x^k]\, k!\, e^{-x-x^2/2}$ are exact. **No gaps.**
- **Lemma 3 (GCDs & 2-Adic Valuation):**
  - `M_s`: $M_{s-1} \ge (s-1)!$, $M_s \equiv s + 1 \pmod 2$, periodicity mod odd primes $p$ ($M_p \equiv 1 = M_0$, $M_{p+1} \equiv 2 = M_1$), and downward induction prove $\gcd(M_s, M_{s-1}) = 1$ for all $s \ge 1$.
  - `I_s`: $I_{s-1} \ge \lfloor(s-1)/2\rfloor!$, periodicity mod odd primes $p$ ($I_p \equiv 1 = I_0$, $I_{p+1} \equiv 1 = I_1$), and downward induction prove $\gcd(I_s, I_{s-1})$ is a power of $2$. Exact inductive proof of $v_2(I_{4m+r}) = m + (0, 0, 1, 2)[r]$ checked line-by-line (incl. $I_{4m+2} = 2^{m+1}(2m+1)u + 4m I_{4m-1}$ and $I_{4m+3} = 2^{m+2}(2m+1)u + 4m(4m+3) I_{4m-1}$), giving $v_2(\gcd(I_s, I_{s-1})) \le s/4 + 1$. **No gaps.**
- **Lemma 4 (Unconditional Full-Rank Recovery):**
  - Riccati shifts $r_{s+1} = (\alpha(s) r_s + \beta(s))/r_s$ hold for both $(M_s, M_{s-1})$ and $(I_s, I_{s-1})$ with $\beta(s) \neq 0$, so $\widetilde{H}_j \in \mathbb{Z}[s, z] \setminus \{0\}$ with $\deg_z \widetilde{H}_j \le m_j$ and $\deg_s \widetilde{H}_j \le D + 2m_j$.
  - Arc property: $\mathrm{Res}_z(H_i, \widetilde{H}_j) = 0$ + irreducibility/primitivity of $H_i$ + Gauss's Lemma give $H_i \mid \widetilde{H}_j$ in $\mathbb{Z}[s, z]$, hence $H_i(s, r_s) = 0 \implies H_j(s+1, r_{s+1}) = 0$ for all $s \ge 1$.
  - Non-arc bound: Bézout identity $\mathrm{Res}_z(H_i, \widetilde{H}_j) = u H_i + v \widetilde{H}_j$ over $\mathbb{Z}[s]$ avoids all leading-coefficient edge cases unconditionally; degree bound $m_j' D + m_i(D + 2m_j) \le 2b(D + b)$ holds (and for $\deg_z \widetilde{H}_j = 0$, $D + 2m_j \le 2b(D + b)$ holds for all $b, D \ge 1$).
  - Pigeonhole: deleting $\le D$ roots of $c(s)$ and $\le 2b^3(D + b)$ non-arc edges leaves $\le 1 + D + 2b^3(D + b)$ components with $> b(1 + D + 2b^3(D + b))$ vertices, guaranteeing $b + 1$ consecutive integers and hence a directed cycle of length $1 \le c \le b$ repeating some $H = H_{i(s')}$ at $s' + kc$ for all $k \ge 0$.
  - Rational Root Theorem: $q_s \mid h_m(s)$ implies $q_s \le |h_m(s)| = O(s^D)$, contradicting the super-exponential lower bounds of Lemma 3.
  - Polynomial-time execution: $S_{\max} = \mathrm{poly}(b, D)$, bit-lengths $\mathrm{poly}(b, D)$, Bareiss solves $V_S c = y_S$ in deterministic $\mathrm{poly}(b, D)$ time. **No gaps.**
- **Theorem 1 (Bipartite Permutation & Interval Bigraphs):**
  - $\{A_r\}_{r=0}^h$ partitions $X$ ($C_0, C_2, \dots, C_{2h}$) and $\{B_r\}_{r=0}^h$ partitions $Y$ ($C_1, C_3, \dots, C_{2h-1}$).
  - Upper/lower permutation orders realize exact cuts $M_r$, $\mathbf{1} - H_r$, complete $P_r \times Q_r$, $P_r \times A_r$, $Q_r \times B_r$, and no intra-class or extra edges (checked including $P_0, Q_0$).
  - Strong ordering guarantees contiguous neighborhoods $N(x_i) = [l_i, r_i]$ with weakly increasing endpoints ($l_i \le l_{i+1}$, $r_i \le r_{i+1}$), giving an explicit proper interval bigraph representation.
  - Degree bound $D = \sum_{r=0}^h (|A_r| + |B_r| + 1) = 4ph + h + 1$, $s_0 = 2p \ge |A_r|, |B_r|$, evaluation at $(s, M_s, M_{s-1}) = (-1, 1, 0)$ yields $1 + (-1) = 0$ on every unmatched vertex, cancels $\mathbf{1} - H_r$ to $-H_r$ on all $h$ second cuts (each using $p$ edges), giving $(-1)^{ph} A_{h'}(-1) = Z$. **No gaps.**
- **Theorem 2 (Proper/Unit Interval & Interval Graphs):**
  - Equal-length intervals with $\delta = 1000(h+1)$, $\Lambda = (N+2)\delta$ realize exact intralayer cliques, first cuts $\mathbf{1} - M_r$, second cuts $H_r$, and disjoint probe cliques $Q_j$ covering the partition $A_j = C_{2j} \cup C_{2j+1}$ ($j < h$), $A_h = C_{2h}$, with zero endpoint ties (closed = open interval graph).
  - Degree bound $D = 2ph + h + 1 \ge \sum_{j=0}^h \lceil |A_j| / 2 \rceil$ (since $\sum |A_j| = 4ph$ gives $\le 2ph + (h+1)/2 \le 2ph + h + 1$), $s_0 = 4p \ge |A_j|$.
  - Evaluation at $(s, I_s, I_{s-1}) = (-1, 1, 1)$ kills every unmatched vertex ($1 + (-1) = 0$), cancels all intralayer cliques ($1 - 1 = 0$), flips $\mathbf{1} - M_r$ to $-M_r$ on all $h$ first cuts (each using $p$ edges), leaves $H_r$ untouched, giving $(-1)^{ph} \sum_{j=0}^b A_j(-1) = Z$. **No gaps.**

### Minor Non-Blocking Editorial Nits Found
1. `PROOF.md` L79: writes "applying ($\star$) (by symmetry) at $(a-1, a)$ gives $f_{a-1, a} = -f_{a, a} - a f_{a-1, a-1}$" — actually that is ($\star$) applied at **$(a, a)$** using symmetry $f_{a, a-1} = f_{a-1, a}$ (formula itself is exact).
2. `PROOF.md` L80: for $b \ge a + 2$, relation (ii) applies ($\star$) transposed at $(b-1, a)$, which requires $a \ge 1$; the $a = 0$ case holds directly from ($\star$) at $(0, b)$ and $(0, b-1)$ ($f_{0, b} = -f_{0, b-1} = -(b-1) f_{0, b-2} - b f_{0, b-1}$).
3. `PROOF.md` L152: contains a brief draft parenthetical on Sylvester leading-coefficient vanishing immediately before the completely rigorous Bézout identity $\mathrm{Res}_z(H_i, \widetilde{H}_j) = u H_i + v \widetilde{H}_j$ proof.
4. `PROOF.md` L154: reuses `c` for both the content polynomial $c(s)$ and the directed cycle length $c$.
5. `PROOF.md` L214: identical intervals for the $s$ copies of $Q_j$ are allowed in standard unit interval graphs; note that scaling $\delta$ by $(s + 4)$ and shifting copy $k$ by $+k$ yields strictly distinct integer endpoints with the exact same graph (verified in `check-check-5.py`).
6. `verify.py` uses exact `fractions.Fraction` (zero float/complex/`ast.Div`); L133–145 has a harmless leftover draft loop that `break`s before the clean implementation at L147–173.

---

## 3. Independent Check Script (`notes/check-check-5.py`)

Command:
```bash
.venv/bin/python -B -W error -u targets/okamoto-2009-matchings-ordered/notes/check-check-5.py
```
Result (exit 0, `111750 ms`):
- `[PASS] Check 0`: Self-AST purity audit (zero `float`, zero `complex`, zero `ast.Div`, zero `Fraction`/`Decimal`/`truediv`).
- `[PASS] Check 1`: Lemma 1 (`0 <= a, b <= 6`, degrees, `(s)_a(s)_b M_{s-a,s-b}` over 5 consecutive `s`, `P_{a,b}(-1) == f_{a,b}`, raw `-1/-1` weighted matching sum on `K_{a,b}` for `a,b<=3`) and Lemma 2 (`0 <= k <= 10`, degrees, `(s)_k I_{s-k}` over 6 consecutive `s`, `P_k(-1)+R_k(-1) == g_k`, raw `-1/-1` weighted matching sum on `K_k` for `k<=6`), plus raw matching counts `M_{u,v}` (`u,v<=3`) and `I_s` (`s<=6`).
- `[PASS] Check 2`: Lemma 3 for `s = 1..60`: `gcd(M_s, M_{s-1}) == 1`, `M_{s-1} >= (s-1)!`, `gcd(I_s, I_{s-1})` pure 2-power, exact `v_2(I_{4m+r})`, `4 v_2(g) <= s + 4`, exact cleared growth bound `(I_{s-1}//g)^4 * 2^{s+4} >= (j!)^4`, and both Riccati shift identities.
- `[PASS] Check 3`: Lemma 4 full column rank `(b+1)(D+1)` over `Q` via exact pure-int fraction-free elimination on 10 matrices (`(b,D,s0) in {(2,3,2),(2,5,2),(3,4,2),(3,4,4),(2,6,4)}`, both `M` and `I`).
- `[PASS] Check 4`: **Theorem 1 end-to-end** on **15 `PairEval` instances** (all 5 gate types `ord, R, D, B, E`, `h = 2` compositions, and `p = 2, N = 4`!), **21 raw matching-backtracking checks** directly on concrete `G_s` (`p=1, h=1, s=0,1,2`), explicit bipartite permutation diagram + strong ordering + proper interval bigraph representation verified on every pair, exact Bareiss recovery of `A_{h'}(-1)` from `mu(G_s)` queries matching `(-1)^{ph} A_{h'}(-1) == Z`.
- `[PASS] Check 5`: **Theorem 2 end-to-end** on **15 `PairEval` instances** (all 5 gate types, `h = 2`, and `p = 2, N = 4`!), **21 raw matching-backtracking checks** directly on concrete `U_s` (`p=1, h=1, s=0,1,2`), both equal-length and strictly distinct-endpoint unit interval representations verified (zero endpoint ties!), exact Bareiss recovery of `sum A_j(-1)` from `mu(U_s)` queries matching `(-1)^{ph} sum A_j(-1) == Z`.

---

## 4. Author's `verify.py` Run

Inspected `targets/okamoto-2009-matchings-ordered/verify.py` and ran:
```bash
.venv/bin/python -B -W error -u targets/okamoto-2009-matchings-ordered/verify.py
```
Result (exit 0):
```
[Stage 0] AST audit PASSED (0 float, 0 complex, 0 ast.Div).
[Stage 1] Lemmas 1-2 PASSED (bipartite 64/64 pairs a,b<=7; clique 13 orders k<=12).
[Stage 2] Lemma 3 PASSED (s=0..120: gcd(M_s,M_{s-1})=1, exact v_2(I_s), periodicity mod 3,5,7,11,13).
[Stage 3] Theorem 1 (Bipartite Permutation & Interval Bigraph) PASSED (7/7 PairEval cases, all 5 gate types + h=2).
[Stage 4] Theorem 2 (Proper/Unit Interval & Interval) PASSED (7/7 PairEval cases, all 5 gate types + h=2).
[Stage 5] Lemma 4 full-rank checks PASSED (all 8 (seq, b, D) matrices nonsingular over Q).
ALL CHECKS PASSED.
```

Both our independent verification (`notes/check-check-5.py`) and the author's `verify.py` pass cleanly. Zero mathematical gaps found.
