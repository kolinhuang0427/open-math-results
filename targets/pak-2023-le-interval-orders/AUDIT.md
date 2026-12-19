# Audit Report: `pak-2023-le-interval-orders`

## Verdict: **VERIFIED (PASS)**

The proof in [`PROOF.md`](PROOF.md) is **mathematically complete, completely self-contained, and correct**. It proves:
- **Theorem 1:** Counting linear extensions (`#LE`) restricted to finite **interval orders** (even when given with explicit strict, positive-length, pairwise-distinct integer interval representations) is **$\#\mathsf{P}$-complete** under polynomial-time Turing reductions, resolving the open question of Chan & Pak (*EMS Surv. Math. Sci.*, `doi:10.4171/emss/97`, `arXiv:2311.02743v2`, `LEsurvey11.tex` L4111–4114).
- **Corollary 1:** As an intermediate self-contained step (Lemmas 1–2), counting perfect matchings (`#PM`) in balanced convex bipartite graphs (given with explicit row intervals) is $\#\mathsf{P}$-complete.
- **Theorem 2:** Counting linear extensions of **height-$2$ interval orders** (Ferrers posets) is in $\mathsf{FP}$ via an exact dynamic program using $O(n^3)$ integer arithmetic operations and polynomial bit complexity.

The proof has **zero unrefereed preprint dependencies** (reduces directly from Valiant's 1979 $\#\mathsf{P}$-completeness of the $0\text{--}1$ permanent, `doi:10.1016/0304-3975(79)90044-6`), honestly attributes Hodges–Yin (`arXiv:2612.11453v2`) and Liu–Meng (`arXiv:2609.18132v1`) in a remark, and cleanly discloses that unbounded-height semiorders remain open (§5). No mathematical gaps or broken edge cases were found; only two tiny non-blocking editorial notes are listed in Section 5.

---

## 1. Primary Source & Citation Verification

- **Verbatim source check:** Downloaded `arXiv:2311.02743v2` (`LEsurvey11.tex`) and confirmed L4111–4114 verbatim: *"We are not aware if the number of linear extension of interval order has been studied or conjectured to be $\SP$-complete."*
- **Crossref DOI verification (`200 OK` on all 5 peer-reviewed references):**
  1. Brightwell & Winkler, *Order* **8**(3):225–242 (1991), `doi:10.1007/BF00383444` — exact.
  2. Chan & Pak, *EMS Surv. Math. Sci.* (2025), `doi:10.4171/emss/97` — exact.
  3. Dittmer & Pak, *Electron. J. Combin.* **27**(4):`#P48` (2020), `doi:10.37236/8552` — exact.
  4. Fishburn, *J. Math. Psych.* **7**(1):144–149 (1970), `doi:10.1016/0022-2496(70)90062-3` — exact.
  5. Valiant, *Theoret. Comput. Sci.* **8**(2):189–201 (1979), `doi:10.1016/0304-3975(79)90044-6` — exact.
- **Novelty:** Web search confirmed no prior `#LE` complexity result for interval orders (`arXiv:2611.23653v1` Nov. 2026 is a general $O^*(2.829^n)$ poly-space algorithm).

---

## 2. Line-by-Line Mathematical Audit

### Section 3 — Theorem 1 (`#LE` on Interval Orders is $\#\mathsf{P}$-Complete)
- **Membership in $\#\mathsf{P}$:** Immediate (Brightwell–Winkler 1991).
- **Lemma 1 (Parsimonious Degree-$\le 3$ Split & Orientation Bijection, L45–64):**
  - Degree-0 check immediately catches $\mathrm{per}(A) = 0$.
  - Splitting $v$ of degree $d \ge 4$ into $v_1$ ($|N_1|=2$), $v_2$ ($|N_2|=d-2 \ge 2$), and opposite-side vertex $m$ preserves simplicity, balance, minimum degree $\ge 1$, strictly drops $\Phi(H) = \sum_w \max(0, \deg_H(w) - 3)$ by $1$ (so $\le 2N^2$ splits), and induces a 1-to-1 bijection between perfect matchings before and after the split.
  - Setting $b_u = 1$ ($u \in V_1^0$) and $b_v = \deg_{G_0}(v) - 1$ ($v \in V_2^0$) satisfies $0 \le b_w \le 2$, $0 \le \deg(w) - b_w \le 2$, $\sum_w b_w = |E_0|$, and $g_b(G_0) = \#\mathrm{PM}(G_0) = \mathrm{per}(A)$ via orienting $M$ from $V_2^0 \to V_1^0$ and $E_0 \setminus M$ from $V_1^0 \to V_2^0$.
  - Adjoining an isolated edge $\{x, y\}$ ($b_x = 1, b_y = 0$) when $|V_1^0|$ is odd makes $\sum_{u \in V_1} b_u$ even while preserving all conditions and $g_b(G) = \mathrm{per}(A)$. **Airtight.**
- **Lemma 2 (Orientations $\to$ Convex Bipartite `#PM`, L68–101):**
  - Site capacities $c_p \in \{1, 2\}$ across $S = 2sM$ sites give total capacity $3sM = J$ (using $\sum_w b_w = |E|$), $a_p \ge 0$ (using $b_v \le 2$), and nonempty edge intervals $\{2su + 1, \dots, 2sv\}$ (since $u \in V_1$ precedes $v \in V_2$).
  - Substitution $y_w = \epsilon_w P_{2sw}$ ($\epsilon_u = -1$ on $V_1$, $\epsilon_v = +1$ on $V_2$) maps $y_u + y_v = P_{2sv} - P_{2su}$.
  - Reverse-order coefficient extraction $p = S, \dots, 1$ yields $[x_1^{c_1} \cdots x_S^{c_S}] \prod_q P_q^{d_q(\beta)} = \prod_{p=1}^S \binom{R_p(\beta)}{c_p}$ with $R_p(\beta) = c_p + \sum_{w : 2sw \ge p} (\beta_w - b_w)$, independent of prior choices.
  - For $\beta = b$, every factor is $1$ and sign is $(-1)^{\sum_{u \in V_1} b_u} = +1$ (Lemma 1(3)), contributing $+g_b(G)$.
  - For $\beta \neq b$, at the largest index $v$ with $\beta_v \neq b_v$, $\Delta = \beta_v - b_v$: if $\Delta < 0$ the term vanishes; if $\Delta > 0$, Lemma 1(1) forces $\Delta \in \{1, 2\}$, contributing $\binom{2}{1}^s = 2^s$ ($\Delta = 1$) or $\binom{4}{2}^s = 6^s$ ($\Delta = 2$), hence $2^s$ divides every $\beta \neq b$ term!
  - Column expansion into $K = 3sM$ columns yields nonempty contiguous neighborhoods $[\ell_i, r_i]$ and exact multiplicity $\prod_p c_p! = 2^{sM}$, so $\#\mathrm{PM}(B) / 2^{sM} \equiv g_b(G) \pmod{2^s}$. **Airtight.**
- **Lemma 3 ($(K+1)$-Query Reduction `#PM` $\to$ Interval-Order `#LE`, L105–141):**
  - Verified pairwise distinctness of all $2(Kt + K + 1)$ integer endpoints and strictly positive interval lengths $\ge 1$ for all $K \ge 1, t \ge 1$ (using $D = 4(K+1)$, checking $t = 1$ with empty slot chains and boundary $r_i = \ell_{i'}$ vs. $r_i = \ell_{i'} - 1$).
  - Verified exact order relations (1)–(3) and exact independence across slots conditioned on $\phi : \{0, \dots, K-1\} \to \{0, \dots, K-1\}$ with $\phi(i) \in [\ell_i, r_i]$, yielding $F(t) = \#\mathrm{LE}(P_t) = \sum_\phi \prod_{j=0}^{K-1} t^{\overline{|\phi^{-1}(j)|}} \in \mathbb{Z}[t]$ of degree $\le K$.
  - Evaluating at $t = -1$: $(-1)^{\overline{0}} = 1, (-1)^{\overline{1}} = -1, (-1)^{\overline{k}} = 0$ ($k \ge 2$) filters precisely to bijections $\phi$ (perfect matchings of $B$), giving $F(-1) = (-1)^K \#\mathrm{PM}(B)$.
  - Verified exact pure-integer Lagrange weights $\prod_{r \neq t} \frac{-1 - r}{t - r} = (-1)^{t-1} t \binom{K+2}{t+1} \in \mathbb{Z}$ for all $t \in \{1, \dots, K+1\}$.
  - Verified polynomial time and polynomial bit-length of all queries, oracle responses ($O(N^6 \log^3 N)$ bits), and weights ($O(N^3 \log N)$ bits), plus $2^s > N! \ge \mathrm{per}(A)$ recovering $\mathrm{per}(A)$ exactly. **Airtight.**

### Section 4 — Theorem 2 (Height-$2$ Interval Orders in $\mathsf{FP}$)
- Partitioning into $B = \{y : \exists x \prec y\}$ and $A = X \setminus B$ (including isolated elements) yields a strictly nested chain of upper sets $B = U_1 \supsetneq \dots \supsetneq U_k \supseteq \emptyset$ (guaranteed by $(C_2+C_2)$-freeness; $U_1 = \bigcup_{a \in A} U(a) = B$ always, and $k = 1, U_1 = \emptyset$ handles antichains cleanly).
- Checked base case ($i = 1$: $\mathrm{dp}_1[b_1] = a_1! b_1!$) and both insertion subcases for $A_i$ ($\max(A_i) < \ell$ giving $(N_{i-1} - s)^{\overline{a_i}}$, and $\max(A_i) > \ell$ giving $a_i (N_{i-1} - y + 1)^{\overline{a_i - 1}}$, telescoping to $(N_{i-1} + 1)^{\overline{a_i}}$) followed by $B_i$ insertion strictly after $\ell'$ (all $y$ suffix elements belong to $B_1 \cup \dots \cup B_{i-1}$, incomparable to $B_i$, giving $(y + 1)^{\overline{b_i}}$).
- Exact complexity $O(n^3)$ integer arithmetic operations (even improvable to $O(n^2)$ via suffix sums) and polynomial bit complexity. **Airtight.**

---

## 3. Independent Computational Verification

Before inspecting `verify.py`, an independent pure-integer/`Fraction` stdlib-only verifier (`audit_pak2023_verify.py`, AST-verified `AST_BAD: []` with zero floats, zero complex numbers, zero `ast.Div`, executed under `python3 -B -W error -u`) was written from `PROOF.md` alone and passed 100%:

1. **Lemma 1:** 26 $(0, 1)$-matrices (including `[0]`, `[1]`, $J_4$, $J_5$ triggering degree-4/5 splits, random $2..4$) verified for exact Ryser permanence and conditions (1)–(3), plus 13 brute-force $2^{|E|}$ orientation checks matching $\mathrm{per}(A)$.
2. **Lemma 2:** 18 term-by-term polynomial expansion checks verifying directly that $\beta = b$ contributes $+g_b(G)$ and **every** $\beta \neq b$ term is divisible by $2^s$ ($s = 1, 2, 3$); 3 exact Ryser `#PM(B) == 2^{sM} * #Alloc` checks; and $2^{\text{bit\_length}(N!)} > N!$ for $N = 1..50$.
3. **Lemma 3:** Exact `Fraction` Lagrange weight verification for all $K = 1..20$; 11/11 convex bipartite graphs ($K = 1, 2, 3$, including duplicate rows, `#PM = 0`, $K_{3,3}$) recovered via exact bitmask `#LE(P_t)` DP (with distinct-endpoint, positive-length, and $(C_2 + C_2)$-freeness checks); plus full end-to-end `A=[[1]] -> K=12 -> P_1..P_13`.
4. **Theorem 2:** 127/127 height-$2$ interval orders (antichains $n = 1..7$, complete bipartite $K_{a, b}$, Ferrers $F_1..F_5 = [1, 5, 57, 1145, 35505]$, and shuffled random instances with isolated elements) matched exact bitmask `#LE(P)` DP.

---

## 4. Audit of Author's `verify.py`

After the independent verifier passed, [`verify.py`](verify.py) was inspected and run under `python3 -B -W error -u`:
- Exited with code `0`, passing all 5 suites (including built-in Suite 5 AST check: `floats=0, complex=0, ast.Div=0`, pure stdlib `['ast', 'collections', 'itertools', 'math', 'pathlib', 'random']`; `math` used exclusively for integer `comb`/`factorial`).

---

## 5. Minor Non-Blocking Notes

1. **Endpoint upper bound $+1$ typo (`PROOF.md` L151):** States *"every integer endpoint lies in $[0, 4(K+1)(K+1)K]$"*, whereas the rightmost barrier $I(w_K) = [DtK, DtK + 1]$ at $t = K + 1$ has right endpoint $4(K+1)^2 K + 1$ (still $O(\log N)$ bits).
2. **Cosmetic test label (`verify.py` L619):** Labels `[[1, 1], [1, 1]]` at $s = 3$ as `"deg0_col"` (a true zero-column matrix `[[1, 0], [1, 0]]` is tested in Suite 1 L565).
