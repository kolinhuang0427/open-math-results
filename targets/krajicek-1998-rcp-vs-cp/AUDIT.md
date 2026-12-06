# Adversarial Blind Audit Report (`audit-36`) — `targets/krajicek-1998-rcp-vs-cp`

- **Auditor:** `audit-36` (strictly blind Pro adversarial auditor; did not inspect `notes/` or pre-audit board messages)
- **Date (UTC):** `2026-12-06` (Pass 1 & Pass 2)
- **Audited Artifacts:** [`TARGET.md`](TARGET.md), [`PROOF.md`](PROOF.md), [`verify.py`](verify.py) (`sha256: 6dfcd7ec0c6cc5364c571f9333d89d15244358aba2d7f15ff4f21573e86f05ac`)
- **Primary Sources Checked:** Krajíček (*JSL* 1998); Cook–Coullard–Turán (1987); Hirsch–Kojevnikov (ECCC TR03-012, 2003); Dash (ECCC TR08-084 / *ORL* 2010); Filmus–Hrubeš–Lauria (*STACS* 2016); Beame et al. (`arXiv:1710.03219` rev. 3, Mar 2023); Dadush–Tiwari (*CCC* 2020, `arXiv:2006.04124`); Göös–Koroth–Mertz–Pitassi (*FOCS* 2020, `arXiv:2004.08037`); Basu–Conforti–Di Summa–Jiang (`arXiv:2011.05474v4`); Fleming et al. (`arXiv:2102.05019v2`, *CCC* 2021); Gläser–Pfetsch (*SODA* 2024, `arXiv:2308.04320`).

---

## Overall Verdict (Pass 2): **PASS** *(Ready for Gate 3 Novelty Verification)*

- **Pass 1 Verdict (`2026-12-06T07:59Z`):** **FAIL** — Core Theorems 1–2, Lemmas 4.1–4.3, Corollary 4, and `verify.py` passed full mathematical and adversarial computational scrutiny, but two blocking overclaims were flagged in Corollary 3 (`L&P` claimed mutually quasi-polynomially equivalent to `CP`/`SP`/`Split-Cut` when only one-way `L&P` $\le_{\mathrm{qp}}$ `CP` was proved) and Corollary 5 (`(weakly) automatable` claimed under $\mathbf{P} \neq \mathbf{NP}$ from GKMP'20, which is invalid because $\mathcal{A}(\varphi)$ is always unsatisfiable), plus 5 minor boundary/wording slips.
- **Pass 2 Verdict (`2026-12-06T08:05Z`):** **PASS** — Re-inspected the entirety of updated `TARGET.md` and `PROOF.md` (lines 1–312) and re-ran `verify.py` (`EXIT=0`, `KRAJICEK_1998_RCP_VS_CP_VERIFY_PASS`). Every blocking defect and every minor edge-case slip from Pass 1 has been completely and rigorously resolved with zero regressions.

---

## 1. Pass 2 Resolution Verification (All Pass 1 Issues Closed)

1. **Blocking Defect 1 (Corollary 3 & `TARGET.md` line 51 — Lift-and-Project `L&P`) — RESOLVED:**
   - `PROOF.md` lines 46–49 & 282–287 now cleanly split Corollary 3 into:
     - **Part 1:** Mutual quasi-polynomial equivalence (in both proof length and Cook–Reckhow bit-size, with explicit polynomial bit-size justification in every direction) among `{CP, unrestricted SP, unrestricted Tree-R(CP), Split-Cut, GMI, MIR}` on all unsatisfiable CNFs and polynomial-bit-size 0/1 polytopes $P \subseteq [0, 1]^n$;
     - **Part 2:** One-way quasi-polynomial simulation `L&P` $\le_{\mathrm{qp}}$ `CP` (and hence by each system in Part 1) in length and Cook–Reckhow bit-size, explicitly stating that Chvátal–Gomory cuts are not a special case of `L&P` cuts and that no converse simulation $\mathrm{CP} \le_{\mathrm{qp}} \mathrm{L\&P}$ is claimed.
   - `TARGET.md` line 51 matches Corollary 3 accurately.
2. **Blocking Defect 2 (Corollary 5 — `(weakly)` automatability) — RESOLVED:**
   - `PROOF.md` lines 57 & 301 delete `(weakly)` and `(weak)` completely, proving $\mathbf{NP}$-hardness of approximating minimum unrestricted `SP` / `Tree-R(CP)` proof size within $2^{N^\varepsilon}$ and non-automatability of unrestricted `SP` and `Tree-R(CP)` unless $\mathbf{P} = \mathbf{NP}$ (explicitly verifying the $\mathrm{poly}(N)$-cutoff decision procedure checks whether a valid `SP` / `Tree-R(CP)` refutation is output).
3. **Minor Edge-Case Slips (§2 of Pass 1) — ALL RESOLVED:**
   - **Theorem 1 (`PROOF.md` lines 22, 25):** Explicitly assumes $n \ge 1$ and integer $A \in \mathbb{Z}^{m \times n}, d \in \mathbb{Z}^m$, and specifies *signed standard basis vector $\pm e_{i_0}$* for Case B.
   - **Lemma 4.2 (`PROOF.md` line 234):** Explicitly handles the improper-face case $F = P$ (whose complementary halfspace is empty, so negating places $\emptyset$ on the left) and gives a complete convexity proof that if $F \subsetneq P$ is a nonempty proper face then $a_0 \cdot x \ge b_0$ is valid on $P$ (if $a_0 \cdot x_1 < b_0$ and $x_2 \in P \setminus F$, then $x_0 = \theta x_1 + (1 - \theta) x_2 \in F$ for $\theta \in (0, 1)$, contradicting the face property since $x_2 \notin F$).
   - **Lemma 4.3 (`PROOF.md` lines 241–244, 266–269) & Theorem 2 (`PROOF.md` lines 33, 37–41, 272–275):** Explicitly state $n \ge 1$ and integer $A \in \mathbb{Z}^{m \times n}, d \in \mathbb{Z}^m$; replace $L \mapsto L + 1$, $\log n \mapsto \log(n + 1)$, $\log s \mapsto \log(s + 1)$, $\log(ns) \mapsto \log(ns + 1)$, and $\log S \mapsto \log(S + 1)$, making all bounds literally valid even at the boundary $n = 1$, $s = 1$, $L = 0$.
   - **Honest Scope Note (`PROOF.md` lines 61–64, `TARGET.md` lines 54–56):** Accurately states that polynomial (vs. quasi-polynomial) simulation of `SP`/`SP*` by `CP` and unconditional superpolynomial lower bounds for unrestricted DAG-like `R(CP)` remain open.

---

## 2. Detailed Audit of Mathematical Proofs (All PASSED)

### 2.1. Theorem 1 & Remark 1.1 (Section 3 of `PROOF.md`)
Every step checked line-by-line and adversarially tested:
- **Coordinate reflection & negation/swap:** Negating $(a, b) \mapsto (-a, -b - 1)$ swaps $P_L, P_R$ identically and preserves sparsity $k_0$ and $\|a\|_\infty$. Setting $\tilde{x}_i = x_i$ ($a_i \ge 0$), $1 - x_i$ ($a_i < 0$) and $\tilde{b} = b + \sum_{i \in I_-} \tilde{a}_i$ yields the exact affine identity $\tilde{a} \cdot \tilde{x} = a \cdot x + \sum_{i \in I_-} \tilde{a}_i$ and maps $0 \le \tilde{x}_i \le 1$ bijectively onto the box inequalities $0 \le x_i \le 1$.
- **Case A ($\tilde{b} < 0$ or $\tilde{b} \ge \sum_{i \in S} \tilde{a}_i$, including $k_0 = 0$):** Exact pure-integer conic certificates derive $(-a) \cdot x \le -(b+1)$ or $a \cdot x \le b$ from box axioms alone (empty sum for $k_0 = 0$).
- **Case B ($k_0 = 1$, $R = 1$, $0 \le \tilde{b} < \tilde{a}_{i_0}$):** Single facelike query $(\tilde{x}_{i_0} \le 0, \tilde{x}_{i_0} \ge 1)$ handles both positive and negative signs with exact conic certificates and leaf count $|T'_L| + |T'_R| \le s B^{\log_2 s}$. Exhaustively confirmed $W = k_0 R = 1$ genuinely violates Claim 3.1(2) (72 violations for $M \in [2, 5]$), confirming Case B is mathematically necessary.
- **Case C ($k_0 \ge 2$ on $[0, 1]^n$; $W = k_0 R \ge 2$ on $[0, R]^n$):**
  - Claim 3.1(1)–(3) verified algebraically and exhaustively: $L_M = 0$, $0 \le L_{t-1} - 2 L_t \le W$, $L_{t-1} > 0 \implies L_{t-1} - 2 L_t \ge 1$ (using $W \ge 2$), and $1 \le (\tilde{b} + 1) - L_0 \le W$.
  - Stage Invariant holds inductively across $t = M, \dots, 0$.
  - Facelike certificates at every spine node $q_{t, j}$ derive $-\tilde{a}^{(t-1)} \cdot \tilde{x} \le -j$ with exact integer equality in all three subcases ($j > 2 L_t$, $j = L_t = 0$, and $j = 2 L_t$ with $L_t > 0$ via $2(-\tilde{a}^{(t)} \cdot \tilde{x} \le -L_t) + \sum r_i^{(t-1)}(-\tilde{x}_i \le 0)$).
  - Left-child containment in $P_L$: at stage $t \ge 1$, $2^{t-1}(\tilde{a}^{(t-1)} \cdot \tilde{x} \le j) + \sum_{i \in S} \rho_i^{(t-1)}(\tilde{x}_i \le R)$ evaluates in $x$-coordinates to exact LHS $a \cdot x$ and RHS $\le b - k_0 R < b$ ($I_-$ terms cancel identically). At stage $t = 0$, $j \le \tilde{b}$ directly gives $a \cdot x \le b$, and after $j = \tilde{b}$ the bottom-most right edge is identically $a \cdot x \ge b + 1$.
  - Recursion & leaf count: $T_L$ and $T_R$ are subtrees of $T$, so neither sparsity $k$ nor bit-length $\ell$ grows across recursive calls; $T'_L$ and $T'_R$ are compiled first and attached below the $K \le W(M+1) \le k R (\ell+1)$ spine nodes, giving $|T'| = K |T'_L| + |T'_R| \le s_L B^{1 + \log_2 s_L} + s_R B^{\log_2 s_R} \le s B^{\log_2 s}$ since $s_L \le s / 2$.
  - Monotonicity & certificate substitution (Remark 2.1): verified valid even when $a \cdot x \le b$ recurs (or is negated) inside $T_L$, and verified geometrically on polytopes $P \subseteq [0, 1]^n$ without explicit box axioms.

### 2.2. Lemmas 4.1–4.3 & Theorem 2 (Section 4 of `PROOF.md`)
- **Lemma 4.1 (Schrijver 1980):** Verified LP strong duality, $\tilde{y} = y + (z_0 - \lambda) w \ge 0$, exact LHS $c - z_0 a_0 \in \mathbb{Z}^n$, strict RHS $< (e - z_0 b_0) + 1$, and containment.
- **Lemma 4.2 (Facelike $\to$ Pathlike):** Verified improper/proper face convexity reduction and induction giving $L \le s' - 1$ CG cuts.
- **Lemma 4.3 (Pathlike $\to$ Syntactic `CP`):** Verified extreme-point dual BFS ($|S_i| \le n$), Cook–Coullard–Turán fractional-part reduction preserving $Q_i \subseteq P_i$, entry bound $M_i \le (n+1)^i M_0$, Cramer + Hadamard denominator bound $D_i \le (\sqrt{n} M_{i-1})^n$, final Farkas step with $D_* \le (\sqrt{n+1} M_L)^{n+1}$ (the all-$1$s row $\mathbf{1}^\top \lambda = 1$ is necessarily included in any nonsingular $|S_*| \times |S_*|$ submatrix $B_*$), line count $\le 2nL + 2n + 2$ derived ($\le 3nL + 3n + 3$ total), bit-size $\mathrm{poly}(L + 1, n, B_{\mathrm{in}})$, and addition-only binary-doubling simulation.
- **Primary-source verification of Theorem 2(2)–(3):**
  - **Dadush–Tiwari (*CCC* 2020, Theorem 1; `arXiv:2006.04124`, quoted verbatim in Gläser–Pfetsch `arXiv:2308.04320` Thm 1):** Confirmed exact hypotheses ($P \subseteq B_1^n(R)$ integer-free polytope; $P \subseteq [0, 1]^n \implies R = n$) and exact bounds ($s_1 \le (4n + 5) s$, $\max\{\|a_u\|_\infty, |b_u|\} \le (10 n^2)^{(n+2)^2} \implies \ell_1 \le (n+2)^2 \lceil \log_2(10 n^2) \rceil + 1 = O(n^2 \log(n + 1))$).
  - **Beame et al. (`arXiv:1710.03219` rev. 3, `SPEqualstRCP.tex`):** Independently re-verified structural induction converting any size-$s$ `Tree-R(CP)` refutation (arbitrary clause width and arbitrary weights) into an `SP` refutation of $O(s)$ leaves using only inequalities already appearing in the `Tree-R(CP)` proof (zero bit-length increase).

### 2.3. Corollaries 3, 4, and 5 (Section 5 of `PROOF.md`)
- **Corollary 3:** Both Part 1 (mutual quasi-polynomial equivalence of `CP`, unrestricted `SP`, unrestricted `Tree-R(CP)`, Split-Cut, GMI, MIR in length and Cook–Reckhow bit-size) and Part 2 (one-way `L&P` $\le_{\mathrm{qp}}$ `CP`) are rigorously proved.
- **Corollary 4:** Verified log-inversion $O(n^2 s) \cdot (O(n^3 \log n))^{\log_2((4n+5) s)} \ge 2^{\Omega(n^\alpha)} \implies s \ge 2^{\Omega(n^\alpha / \log n)}$, Clique-Coloring sharpening ($2^{\Omega(r^{1/3} / \log^{4/3} r)} = 2^{\Omega(n^{1/6} / \log^{4/3} n)}$), random $\Theta(\log n)$-CNFs ($2^{n^{\Omega(1)}}$), and Filmus–Hrubeš–Lauria (*STACS* 2016, Theorem 12 & Corollary 13) verbatim from primary PDF for the unconditional exponential separation of Semantic `CP` from unrestricted `SP` and `Tree-R(CP)`.
- **Corollary 5:** Verified directly against Göös–Koroth–Mertz–Pitassi (*FOCS* 2020, `arXiv:2004.08037`, Theorem 1): $N = m^{O(1)}$, YES-case Resolution/`SP`/`Tree-R(CP)` size $\le N^{c_0}$, NO-case `CP` lower bound $2^{m^\delta}$ lifting via Theorem 2(2) to $2^{\Omega(N^{\varepsilon_0})}$, giving $\mathbf{NP}$-hardness of $2^{N^\varepsilon}$-approximation and non-automatability of unrestricted `SP` and `Tree-R(CP)` unless $\mathbf{P} = \mathbf{NP}$.

---

## 3. Mechanical & Independent Adversarial Testing of `verify.py`

1. **Exact Pass 2 re-run:** `.venv/bin/python -W error -u targets/krajicek-1998-rcp-vs-cp/verify.py` exited with code `0` and printed `KRAJICEK_1998_RCP_VS_CP_VERIFY_PASS: ALL VERIFICATION SUITES PASS`.
2. **Independent AST inspection:** Confirmed pure stdlib imports (`__future__`, `ast`, `dataclasses`, `fractions`, `math`, `pathlib`, `typing`), zero `ast.Div` (`/`), zero float constants, zero `float`/`eval`/`exec`/`random` calls. Confirmed `assert_theorem1_leaf_bound` is a strictly stronger sound exact-integer check.
3. **Independent in-memory adversarial tests (zero files written):**
   - **Test A (Remark 1.1 with $k_0 = 1, R \in \{2, 3, 5, 10\}$):** Compiled positive and negative single-variable splits to Certified Facelike `SP` and primitive Syntactic `CP`; independently verified every certificate and `CP` rule. **PASSED.**
   - **Test B (Depth-3 genuinely nested asymmetric non-facelike huge-weight mixed-sign `SP` trees, 10-bit & 25-bit, where every leaf strictly requires ALL ancestor splits and $x^* = (\tfrac12, \tfrac12, \tfrac12) \in P$):** Compiled to Certified Facelike `SP` (754 leaves at 10-bit, 4035 leaves at 25-bit, within Theorem 1 bound with zero coefficient increase) and to primitive Syntactic `CP` (6053 lines at 10-bit); independently verified. **PASSED.**
   - **Test C (Repeated & negated ancestor-descendant queries):** Root split $(a, b)$ repeated and negated at descendants with leaves using both parent and child edges. Compiled to Certified Facelike `SP` (208 leaves) and Syntactic `CP` (29 lines); independently verified. **PASSED.**
   - **Test D (Necessity of Case B):** Exhaustively confirmed $W = k_0 R = 1$ violates Claim 3.1(2) (72 counterexamples for $M \in [2, 5]$). **PASSED.**
   - **Test E (Tilted fractional triangle strictly inside $(0, 1)^2$ with NO box axioms in $A x \le d$):** Verified geometrically by exact `Fraction` polygon clipping that all 61 internal nodes of the Theorem 1 output are genuinely facelike on $P$ and all 62 leaves are empty. **PASSED.**
   - **Test G ($s = 1$ trivial tree and box-axiom root queries $(x_i \le 1, x_i \ge 2)$ and $(-x_i \le 0, -x_i \ge 1)$):** Both FL and CP verified. **PASSED.**
   - **Test H (Depth-4 forced right-to-left swap at every level):** Compiled 5-leaf tree with $s_R < s_L$ at every internal node to 142-leaf Certified Facelike `SP` and 969-line Syntactic `CP`; independently verified. **PASSED.**
