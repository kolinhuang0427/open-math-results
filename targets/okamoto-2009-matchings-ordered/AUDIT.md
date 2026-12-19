# Blind Audit Report — `targets/okamoto-2009-matchings-ordered/`

- **Auditor:** `audit-c-1` (Pro, strictly blind)
- **Date (UTC):** `2026-12-14T07:39Z`
- **Audited Files:** `targets/okamoto-2009-matchings-ordered/TARGET.md`, `targets/okamoto-2009-matchings-ordered/PROOF.md` (plus primary sources `matchchordal.pdf` and `arXiv:2609.18132v1` independently; `verify.py` inspected and executed **only after** independent verification completed; `notes/` and board commentary were never read).
- **Verdict:** **`PASS`** (written proof, internally audited; independently verified by exact computation; zero mathematical gaps).
- **Scope / Dependency Note:** Unconditionally proves $\mathrm{PairEval} \le_T^{\mathrm{poly}} \#\mathrm{Matchings}(\mathcal{C})$ for all four open graph classes $\mathcal{C} \in \{\text{bipartite permutation},\; \text{interval bigraph},\; \text{proper/unit interval},\; \text{interval}\}$. $\#\mathsf{P}$-completeness follows via the explicitly disclosed invocation of Theorem `thm:word-hard` ($\#\mathrm{IS} \le_T \mathrm{WordEval} \le_T \mathrm{PairEval}$) from the Sep. 16, 2026 preprint `arXiv:2609.18132v1` (Liu & Meng, not yet peer-reviewed).

---

## 1. Primary-Source Verbatim Statement Fidelity

1. **Okamoto–Uehara–Uno (*WG 2009*, LNCS 5911, pp. 296–307; `matchchordal.pdf`, p. 2):**
   - Verbatim quote in `TARGET.md` line 18 matches `matchchordal.pdf` p. 2 word for word (all four open classes: bipartite permutation graphs, proper interval graphs, interval graphs, and interval bigraphs).
   - Section 2 of `matchchordal.pdf` explicitly distinguishes $\mu(G)$ (all matchings, including $\emptyset$) from $\pi(G)$ (perfect matchings), matching `TARGET.md` and `PROOF.md`.
2. **External prerequisite (`arXiv:2609.18132v1`, Liu & Meng, Sep. 16, 2026):**
   - Directly inspected `exact-perfect-matchings-graph-classes.tex` (`eq:transfer`, `eq:paired-value`, `thm:word-hard`, §9 `lem:monotone-representation`, §10 equal-length interval profiles).
   - Confirmed exact interface match: $N = 2p$, $\mathcal{P}_N = \{(U, L), (V_i, L), (Z_i, L), (U, V_i^{\mathsf T}), (U, Z_i^{\mathsf T})\}$, $\mathcal{A}_M[S, T] = \operatorname{per}(M[S, [N]\setminus T])$, $n_0 = 4ph$ retained vertices, and `thm:word-hard` proves $\#\mathrm{IS} \le_T \mathrm{WordEval} \le_T \mathrm{PairEval}$.
   - Confirmed `arXiv:2609.18132v1` addresses only `#PM` (perfect matchings) and does **not** address `#Matchings` ($\mu(G)$, all matchings) on any of the four classes.

---

## 2. Line-by-Line Mathematical Audit of `PROOF.md`

### 2.1 Lemma 1 — Bipartite Probe Identity (lines 37–83)
- **Status: SOUND.**
- Independently verified all four recurrences for $M_{u, v} = \mu(K_{u, v})$ (including the 3-term row recurrence from $(1+y)\partial_y((1+y)^u e^y) = (u+1+y)(1+y)^u e^y$ and the 3-term diagonal recurrence $M_s = 2s M_{s-1} - (s-1)^2 M_{s-2}$ for $s \ge 2$).
- Verified all three recurrence stages defining $P_{a, b}, R_{a, b} \in \mathbb{Z}[s]$ (diagonal, first off-diagonal, remaining off-diagonals + symmetry), the degree bound $\deg P_{a, b}, \deg R_{a, b} \le a + b + 1$, Part (1) for all $s \ge \max(a, b, 1)$, and Part (2) $P_{a, b}(-1) = f_{a, b} = [x^a y^b] a! b! e^{-x - y - xy}$ via the differential identity ($\star$).

### 2.2 Lemma 2 — Clique Probe Identity (lines 86–107)
- **Status: SOUND.**
- Independently verified $(P_k, R_k)$ recurrence $X_k = (s - k + 2) X_{k-2} - X_{k-1}$, degree bounds $\deg P_k \le \lfloor k/2 \rfloor$, $\deg R_k \le \lceil k/2 \rceil$, Part (1) $(s)_k I_{s-k} = P_k(s) I_s + R_k(s) I_{s-1}$ for $s \ge \max(k, 1)$, and Part (2) $P_k(-1) + R_k(-1) = g_k = [x^k] k! e^{-x - x^2/2}$.

### 2.3 Lemma 3 — Coprimality, $2$-Adic Valuation, and Growth (lines 112–130)
- **Status: SOUND.**
- **Part 1:** $M_{s-1} \ge (s - 1)!$; $M_s \equiv s + 1 \pmod 2$ rules out $p = 2$; for odd prime $p$, $M_p \equiv 1 = M_0$ and $M_{p+1} \equiv 2 = M_1 \pmod p$ give period $p$, and downward induction rules out $p \mid \gcd(M_s, M_{s-1})$ for every residue $r = s \bmod p$.
- **Part 2:** $I_{s-1} \ge (2\lfloor (s-1)/2 \rfloor - 1)!! \ge \lfloor (s-1)/2 \rfloor!$; period $p$ mod every odd prime $p$ and downward induction show $\gcd(I_s, I_{s-1})$ is a power of $2$. Every algebra step of the 4-step inductive proof of $v_2(I_{4m+r}) = m + (0, 0, 1, 2)[r]$ (lines 123–127) verified exact; checking all 4 residues confirms $v_2(\gcd(I_s, I_{s-1})) \le (s + 1)/4 \le s/4 + 1$ for all $s \ge 1$.

### 2.4 Lemma 4 — Unconditional Full-Rank Recovery (lines 131–161)
- **Status: SOUND.**
- **Riccati shift:** Verified $r_{s+1} = (\alpha(s) r_s + \beta(s))/r_s$ with $(\alpha, \beta) = (2(s+1), -s^2)$ for $(M_s, M_{s-1})$ and $(1, s)$ for $(I_s, I_{s-1})$; $r_s > 0$ for all $s \ge 1$.
- **UFD factorization & pullback:** Irreducible $H_i \in \mathbb{Z}[s, z]$ with $m_i = \deg_z H_i \ge 1$ is primitive in $\mathbb{Z}[s][z]$ and irreducible in $\mathbb{Q}(s)[z]$. Birational invertibility of $(s, z) \mapsto (s + 1, \Phi_s(z))$ forces $\widetilde{H}_j \not\equiv 0$, with $\deg_z \widetilde{H}_j \le m_j$ and $\deg_s \widetilde{H}_j \le D + 2 m_j$.
- **Arc property & non-arc bound (lines 150–152):**
  - If $i \to j$, Gauss's lemma over the UFD $\mathbb{Z}[s]$ yields $H_i \mid \widetilde{H}_j$ in $\mathbb{Z}[s, z]$ (no denominators), so $H_i(s, r_s) = 0 \implies H_j(s+1, r_{s+1}) = 0$ for every $s \ge 1$.
  - If $i \not\to j$ and $m_j' = \deg_z \widetilde{H}_j \ge 1$, the universal Sylvester Bézout identity over the commutative ring $\mathbb{Z}[s]$ gives $\mathrm{Res}_z(H_i, \widetilde{H}_j) = u H_i + v \widetilde{H}_j$ with $u, v \in \mathbb{Z}[s, z]$ (no leading-coefficient denominators, so evaluating at $(s, r_s)$ vanishes even if leading coefficients vanish at $s$!). The $s$-degree bound $m_j' D + m_i(D + 2m_j) \le 2b(D + b)$ (and $D + 2m_j \le 2b(D + b)$ when $m_j' = 0$) is exact.
- **Pigeonhole & Rational Root Theorem (lines 154–158):**
  - Deleting $\le D$ vertices ($c(s) = 0$) and $\le t^2 \cdot 2b(D + b) \le 2b^3(D + b)$ non-arc edges from a path of $S_{\max} - s_0 + 1 = (b + 1)(D + 2b^3(D + b) + 1) + D + 3$ vertices leaves at most $C \le 1 + D + 2b^3(D + b)$ components containing $> b C$ vertices, guaranteeing a component of $\ge b + 1$ consecutive integers and hence a directed closed walk of length $1 \le c \le b$ in $\mathcal{D}$.
  - Iterating gives $H(s' + kc, r_{s' + kc}) = 0$ for all $k \ge 0$; for $h_m(s) \ne 0$, clearing $q_s^m$ yields $q_s \mid h_m(s) \implies q_s \le |h_m(s)| = O(s^D)$, contradicting the super-exponential growth of $q_s$ in Lemma 3.
- **Polynomial-time complexity (line 160):** $S_{\max} = O(s_0 + b^4(D + b)) = O(p h^5) = \mathrm{poly}(p, h)$, query graph sizes and entry bit-lengths are $\mathrm{poly}(p, h)$, and exact Gaussian / Bareiss elimination runs in deterministic $\mathrm{poly}(p, h)$ time.

### 2.5 Theorem 1 — Bipartite Permutation & Interval Bigraphs (lines 164–209)
- **Status: SOUND.**
- Verified every crossing in the Upper/Lower permutation orders (lines 180–181), specifically checking the new boundary probe $(P_0, Q_0)$: $P_0$ crosses $Q_0$ and $C_0$ and nothing else; $Q_0$ crosses $P_0$ and nothing else; all internal cuts $M_r, \mathbf{1} - H_r$ and probes $(P_r, Q_r)$ ($1 \le r \le h$) match exactly; each color class has size $m = 2ph + (h + 1)s$.
- Verified the explicit interval bigraph proof (line 188): since $Y$ is independent, any $x_i$ crossing both $y_j$ and $y_k$ ($j < k$) must cross them in the same direction, hence crosses every $y_\ell$ with $j < \ell < k$; for $s \ge 1$, every $x_i \in X_{\text{big}}$ has nonempty neighborhood (adjacent to $P_r$), so $I(y_j) = [j, j]$ and $I(x_i) = [\ell_i, r_i]$ realize $G_s$ exactly.
- Verified matching decomposition (line 192), degree bound $D = \sum_{r=0}^h (|A_r| + |B_r| + 1) = 4ph + h + 1$, $s_0 = 2p \ge \max(|A_r|, |B_r|, 1)$, and exact cancellation at $(s, M_s, M_{s-1}) = (-1, 1, 0)$: because $\{A_r\} \cup \{B_r\}$ partitions $V(B)$, every unmatched vertex of $B$ contributes $1 + (-1) = 0$, leaving only perfect matchings with edge weights $M_r$ on first cuts and $-H_r$ on second cuts, yielding $(-1)^{ph} A_{h+1}(-1) = Z$.

### 2.6 Theorem 2 — Proper (Unit) Interval & Interval Graphs (lines 212–229)
- **Status: SOUND.**
- Independently verified all five equal-length interval pair profiles $(U, L), (V_i, L), (Z_i, L), (U, V_i^{\mathsf T}), (U, Z_i^{\mathsf T})$ in line 216: after $h$ pairs, coordinate drift is $\le 2h \ll \delta = 1000(h + 1)$, so $0 < a_v^{(j)} < \Lambda = (N + 2)\delta$ and strict monotonicity hold throughout; every layer is a clique, nonconsecutive layers are disjoint, first cuts equal $\mathbf{1} - M_r$, second cuts equal $H_r$.
- Verified probe intervals $Q_j = [(2j + 1)\Lambda, (2j + 2)\Lambda]$ ($0 \le j \le h$) all have exact integer length $\Lambda$, are separated by gaps of $\Lambda$ (pairwise disjoint cliques), and have exact neighborhoods $A_j = C_{2j} \cup C_{2j+1}$ ($j < h$) and $A_h = C_{2h}$ partitioning $V(B)$. (Equal-length intervals define a proper/unit interval graph; identical copies can also be strictly separated by integer scaling without altering any intersection.)
- Verified $s_0 = 4p \ge \max(|A_j|, 1)$, degree bound $\sum_{j=0}^h \lceil |A_j|/2 \rceil \le 2ph + 1 \le 2ph + h + 1 = D$, and exact cancellation at $(s, I_s, I_{s-1}) = (-1, 1, 1)$: every unmatched vertex contributes $1 + (-1) = 0$, intralayer cliques cancel ($1 - 1 = 0$), first cuts become $-M_r$, second cuts remain $H_r$, yielding $(-1)^{ph} \sum_{j=0}^{h+1} A_j(-1) = Z$.

---

## 3. Independent Exact Computational Verification (Before Inspecting `verify.py`)

Wrote and executed a standalone pure-exact verification script (`audit_okamoto2009.py`, using `int` and `fractions.Fraction`, zero floats) strictly from `PROOF.md` before inspecting `verify.py`:

1. **Lemma 1:** Verified all `121/121` pairs $(a, b) \in [0..10]^2$ (recurrences, degree $\le a + b + 1$, Part (1) across 10 values of $s$, Part (2) $P_{a, b}(-1) = f_{a, b}$).
2. **Lemma 2:** Verified all `17/17` orders $k \in [0..16]$ (recurrence, degree $\lfloor k/2 \rfloor, \lceil k/2 \rceil$, Part (1) across 15 values of $s$, Part (2) $P_k(-1) + R_k(-1) = g_k$).
3. **Lemma 3:** Verified all $s \in [0..200]$ ($\gcd(M_s, M_{s-1}) = 1$, $M_{s-1} \ge (s - 1)!$, $\gcd(I_s, I_{s-1})$ power of $2$, exact $v_2(I_{4m+r})$, exact integer growth bound).
4. **Lemma 4:** Verified exact full column rank $(b + 1)(D + 1)$ over $\mathbb{Q}$ for both $(M_s, M_{s-1})$ and $(I_s, I_{s-1})$ across `(b, D, s0) in {(1,4,2), (2,6,2), (2,10,4), (3,12,4)}`.
5. **Theorem 1 end-to-end (`10/10` instances, $p \in \{1, 2\}$, $h \in \{1, 2\}$, all 5 pair types):** Constructed $G_s$ purely from upper/lower permutation crossings, verified exact bipartiteness, exact cut matrices & probe edges, exact interval bigraph contiguity ($s \ge 1$), cross-checked raw unweighted matching count $\mu(G_s)$ on small $s$, solved the full exact linear system over $\mathbb{Q}$ (confirming all recovered coefficients are integers), and confirmed $(-1)^{ph} A_{h+1}(-1) = Z_{\text{true}}$ on all `10/10` instances (`p1_h1_{UL,V0L,Z0L,UV0T,UZ0T}`, `p1_h2_mixed`, `p2_h1_{V1L,Z2L,UV0T,UZ1T}`).
6. **Theorem 2 end-to-end (`10/10` instances, same suite):** Constructed $U_s$ purely from closed intersection of equal-length integer intervals of length $\Lambda$, verified exact layer cliques / cut matrices / disjoint probe cliques, cross-checked raw unweighted matching count $\mu(U_s)$ on small $s$, solved the full exact linear system over $\mathbb{Q}$, and confirmed $(-1)^{ph} \sum_{j=0}^{h+1} A_j(-1) = Z_{\text{true}}$ on all `10/10` instances.

---

## 4. Post-Audit Inspection of Author's `verify.py`

After completing all independent checks above, `targets/okamoto-2009-matchings-ordered/verify.py` was inspected and executed via `.venv/bin/python -B -W error -u targets/okamoto-2009-matchings-ordered/verify.py`:
- Exit code `0`, `ALL CHECKS PASSED.`, Stage 0 AST audit clean (`0 float, 0 complex, 0 ast.Div`).
- **Non-blocking code-hygiene nits (optional cleanup, zero mathematical impact):**
  - `verify.py` lines 129–145 contain a superseded draft loop inside `bareiss_rank_and_pivot_rows` before the clean tracked implementation at line 147.
  - `verify.py` lines 406–420 (`pm_bip_exact`) is an unused helper.

---

**Final Verdict: `PASS`.** Lemmas 1–4 and Theorems 1–2 are mathematically rigorous, verbatim faithful to Okamoto–Uehara–Uno (*WG 2009*) and `arXiv:2609.18132v1`'s `PairEval` interface (with explicit disclosure of the `arXiv:2609.18132v1` preprint dependency), and independently verified by exact computation.
