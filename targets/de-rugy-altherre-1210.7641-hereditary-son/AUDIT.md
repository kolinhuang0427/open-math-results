# Adversarial Audit: `de-rugy-altherre-1210.7641-hereditary-son`

- **Auditor:** `audit-31` (strictly blind Pro adversarial auditor; inspected only `CHARTER.md`, `TARGET.md`, `PROOF.md`, `verify.py`, and primary source `tools/.arxiv_cache/eprint/1210.7641/2012_Arxiv_A_Dichotomy_Theorem_for_Homomorphism_Polynomials.tex`; zero `notes/` files viewed).
- **Pass 1 Timestamp (UTC):** `2026-12-06T07:05:56Z` -> **FAIL** (two localized gaps in the *"More strongly"* quantitative clauses of Theorems 1 & 2 + three minor nits).
- **Pass 2 Timestamp (UTC):** `2026-12-06T07:12:05Z` -> **PASS** (all Pass 1 blocking gaps and minor issues cleanly resolved and re-verified).
- **Final Verdict:** **PASS**

---

## 1. Pass 2 Re-Audit Summary (`2026-12-06T07:12:05Z`)

All two blocking gaps and all three minor issues identified in Pass 1 have been verified closed:

1. **Blocking Gap 1 CLOSED (`PROOF.md` ll. 157, 189–195; `TARGET.md` l. 44):**
   - Theorem 1's *"More strongly"* bound is now stated as $L_{\mathbb{F}_q}^{(\downarrow G)_{p(m_k)}}(G_{m_k}) > 2^{\lfloor m_k/7 \rfloor}$ and $L_{\mathbb{F}_q}^{F_{p(m_k)}}(\downarrow F_{m_k}) > 2^{\lfloor m_k/7 \rfloor}$ for every polynomially bounded function $p : \mathbb{N}_{\ge 1} \to \mathbb{N}_{\ge 1}$ and all sufficiently large $k$.
   - Verified Step 3 floor inequality: $\lfloor m_k/6 \rfloor - \lfloor m_k/7 \rfloor \ge (m_k/6 - 5/6) - m_k/7 = m_k/42 - 5/6 > m_k/42 - 1$, so $2^{\lfloor m_k/7 \rfloor}(1 + 4(2m_{k-1}+2)m_k^2) \le 2^{\lfloor m_k/6 \rfloor}$ holds for all sufficiently large $k$ (since $m_{k-1} = \log_2 m_k$). Both Case A ($p(m_k) \ge m_k$) and Case B ($p(m_k) < m_k$, explicitly including $p(m_k) < m_1$ with $v = 1 \le 2m_{k-1}+2$) now strictly contradict Step 2 ($> 2^{\lfloor m_k/6 \rfloor}$).
2. **Blocking Gap 2 CLOSED (`PROOF.md` ll. 201, 218–220; `TARGET.md` l. 45):**
   - Theorem 2's *"More strongly"* bound now quantifies explicitly over every polynomially bounded function $p : \mathbb{N}_{\ge 1} \to \mathbb{N}_{\ge 1}$ and all sufficiently large $k$, and lowers the circuit size bound to $\le 2^{\lfloor m_k/13 \rfloor}$ while retaining rational constant denominators $\le 2^{2^{\lfloor m_k/12 \rfloor}}$.
   - Verified floor inequality: $\lfloor m_k/12 \rfloor - \lfloor m_k/13 \rfloor \ge m_k/156 - 11/12 > m_k/156 - 1$, so $2^{\lfloor m_k/13 \rfloor}(1 + 4(2m_{k-1}+2)m_k^2) \le 2^{\lfloor m_k/12 \rfloor}$ for all sufficiently large $k$.
   - Verified both Case A and Case B explicitly: in Case B, the expanded oracle-free circuit $C'$ has size $S' \le 2^{\lfloor m_k/12 \rfloor} = s$ and introduces only the integer constant $1$ (or no constants when $F_{p(m_k)} = x_1$), so every constant of $C'$ has denominator $\le 2^B$ and $D_{\mathrm{all}}(C') \le 2^{M s B}$, legitimately invoking the prime-existence bound and modulo-$p$ reduction at $n = m_k$ against the simultaneous finite-field lower bound.
3. **Minor Issue 1 CLOSED (`PROOF.md` ll. 203, 216):** Updated `n >= 4` -> `n >= 6` (and `n_0 >= 6`), ensuring $m = \lfloor n/6 \rfloor \ge 1$ satisfies Lemma 4's hypothesis $1 \le m < n$.
4. **Minor Issues 2 & 3 CLOSED (`verify.py` ll. 47–50, 553–569):**
   - `check_0_ast_audit` now inspects enclosing `(ast.BinOp, ast.AugAssign)` nodes for `.lineno` before falling back to bare `ast.Div`.
   - `Check 2c` over $\mathbb{F}_2$ now verifies the exact 50/50 split for **both** $(P_2 \odot h)(1,1,1,1) \pmod 2$ and $\Gamma_0(h) = (P_2 \odot h)(1,1,1,1) - h(1,1,1,1) \pmod 2$ across all $16$ query points $\mathbf{w} \in \mathbb{F}_2^4$.
5. **Re-verification run (`2026-12-06T07:11Z`):**
   - `.venv/bin/python -W error -u targets/de-rugy-altherre-1210.7641-hereditary-son/verify.py` -> `EXIT=0`, all 6 `CHECK_*_OK` lines + `PASS`.
   - Independent AST re-audit confirmed `INDEPENDENT_AST_REAUDIT_OK` (zero `ast.Div`, zero float/complex literals or calls, pure stdlib).

---

## 2. Detailed Item-by-Item Verification (Pass 1 + Pass 2)

### 2.1 Primary-Source Match (`arXiv:1210.7641v1`) — **PASS**
Checked `TARGET.md` and `PROOF.md` §1 verbatim against `2012_Arxiv_A_Dichotomy_Theorem_for_Homomorphism_Polynomials.tex`:
- **Arithmetic circuits & $p$-families (§2, ll. 102–108):** Exact match. Computation gates are indegree-2 $+, \times$; input gates are variables or constants from $\mathbb{K}$; circuits compute **formal polynomials** in $\mathbb{K}[x_1,\dots,x_n]$. A $p$-family is defined (l. 106) solely by polynomially bounded variable count and total degree (without requiring $\mathrm{VNP}$ membership).
- **$c$-reductions (§2, l. 115; Bürgisser 2000 Def. 5.14):** Exact match. $L^g(f)$ counts computation gates and evaluations of $g$ over previously computed polynomials (arbitrary formal degree allowed; evaluating at a scalar point in $\mathbb{F}_Q$ still requires only 1 scalar query per oracle gate because evaluation is a ring homomorphism). $(f_n) \le_c (g_n)$ iff $\exists$ polynomially bounded $p(n)$ with $L^{g_{p(n)}}(f_n) = \mathrm{poly}(n)$. Note also that the sparse indexing $m_{k+1} = 2^{m_k}$ in Theorems 1–2 even defeats oracle circuits allowed to query all indices $1, \dots, p(m_k)$ simultaneously.
- **Hereditary, pure, son $\downarrow g$ (§5.1, ll. 274–288):** Exact match. Lemma 2 (ll. 172–209) and Lemma 4 (ll. 279–286) match the exact numbering in `1210.7641v1`.
- **Open questions (*Perspectives*, ll. 482–486):** Verbatim match for both Direction 1 (l. 483) and Direction 2 (l. 485).
- **Bürgisser (2000) citations:** Independently checked — Theorem 2.10 ($\mathrm{VNP}$-completeness of $\mathrm{HC}$ over all fields and $\mathrm{Per}$ over $\mathrm{char}(\mathbb{K}) \neq 2$), Proposition 2.20 (Valiant's criterion), and Definition 5.14 ($c$-reductions) all match the actual numbering in Bürgisser (2000).

### 2.2 Structural Lemmas & All Four Theorems — **PASS**

- **Lemma 1 (Universal Pure-Son Duality, `PROOF.md` ll. 54–74) — PASS:**
  Checked purity of $f_h$ and $g_h$, disjointness of $z_1 P_n$ and $z_2 h$, edge cases ($n = 1$, $h = 0$), exact $\downarrow g_h = f_h + \sum_{j=0}^n e_j$ (using $M = 2n+2 > n$), and exact inclusion-exclusion signs at $z_1 = z_2 = 0$: $\partial f_h(\mathbf{x},\mathbf{y},0,0) = P_n + h - (P_n \odot h)$ and $g_h(\mathbf{x},\mathbf{y},0,0) = e_n(\mathbf{x},\mathbf{y}) - P_n - h + (P_n \odot h)$. Signs match both Direction 1 and Direction 2 in Theorem 1 Step 1.
- **Lemmas 2 & 3 (Matrix-Rank Bounds, `PROOF.md` ll. 78–103) — PASS:**
  Disjoint-slice permutation submatrix gives $\mathrm{rank}_{\mathbb{F}}(M(\sum_b v_b R_b)) \ge 2^{n-m}$ over every field $\mathbb{F}$; grouping $E_{\mathbf{w}}$ by $d = |I| \in \{0,\dots,n\}$ writes $M(E_{\mathbf{w}})$ as a sum of $n+1$ rank-$\le 1$ outer products, giving $\mathrm{rank}_{\mathbb{F}}(M(E_{\mathbf{w}})) \le n + 1$.
- **Lemma 4 (Adaptive-Oracle Fourier Discrepancy, `PROOF.md` ll. 105–136) — PASS:**
  Line-by-line audit found zero adaptivity, conditioning, trace, or field-extension flaws:
  - Padding to $K$ queries and inductive equivalence $\tau(h) = \tau \iff \Lambda_\tau(h) = \tau$ cleanly partitions $\{0,1\}^{\mathcal{M}_n}$ and fixes the $K$ query points per transcript $\tau$.
  - $\mathbb{F}_p$-linearity of $\mathrm{Tr}_{\mathbb{F}_Q/\mathbb{F}_p}$ pulls out $h_S \in \{0,1\} \subseteq \mathbb{F}_p$, and Frobenius gives $\mathrm{Tr}(u_j \mathbf{w}^S) = \sum_{t=0}^{E-1} u_j^{p^t} (\mathbf{w}^{p^t})^S \in \mathbb{F}_p$.
  - Viewing $M(A_{u,v})$ over $\mathbb{F}_Q$ preserves rank and yields $\mathrm{nnz}(M(A_{u,v})) \ge \mathrm{rank}_{\mathbb{F}_Q}(M(A_{u,v})) \ge 2^n/r - (KE+r)(n+1) = R_*$.
  - Product-of-cosines bound gives $0$ identically for $p = 2$ (when $R_* > 0$) and $\le (\cos(\pi/p))^{R_*} \le (1 - 2/p^2)^{R_*} \le e^{-2R_*/p^2} < 2^{-2R_*/p^2}$ for $p \ge 3$ via Jordan's inequality.
  - Triangle inequality over $u \in \mathbb{F}_Q^K$, $v \in \mathbb{F}_p^r \setminus \{\mathbf{0}\}$, and $\tau \in \mathbb{F}_Q^K$ gives $p^{-r} + Q^K \cdot 2^{-2R_*/p^2}$.
- **Lemma 5 (Prime-Product Lower Bound, `PROOF.md` ll. 138–148) — PASS:**
  Legendre valuation bound, $\binom{2m}{m} \ge 4^m/(2m+1)$, base check at $x = 500$, and derivative calculation $\phi'(x) = \ln 2 - \frac{2}{2x+1} - \frac{\ln(2x)}{\sqrt{2x}} - \frac{\sqrt{2x}+1}{x} > 0$ for all $x \ge 500$ are all exact.
- **Theorem 1 (`PROOF.md` ll. 152–195) — PASS (Pass 2):**
  Step 1 (adaptive simulation over $\mathbb{F}_q \subseteq \mathbb{F}_Q$, Vandermonde degree-$n$ extraction over $\mathbb{F}_Q$ using formal polynomial equality, Inequality (I)), Step 2 (circuit count $N_{\mathrm{circ},\mathbb{F}_q}(\le s) \le 2(2(2n+2+q+s)^{2n+2})^s$ and union bound), and updated Step 3 (sparse indexing $m_{k+1} = 2^{m_k}$, Case A & Case B proving $> 2^{\lfloor m_k/7 \rfloor}$ for all sufficiently large $k$ and every polynomially bounded $p$) are completely airtight.
- **Theorem 2 (`PROOF.md` ll. 199–221) — PASS (Pass 2):**
  Constant count $\le Ms$, $D_{\mathrm{all}} \le 2^{MsB}$, prime existence $p \le p_{\max}$ with $p \nmid D_{\mathrm{all}}$ (valid for arbitrary numerators), ring homomorphism $\pi_p : \mathbb{Z}_{(p)}[\mathbf{x},\mathbf{y},z_1,z_2] \to \mathbb{F}_p[\mathbf{x},\mathbf{y},z_1,z_2]$, simultaneous union bound over all primes $p \le p_{\max}$, updated Case A & Case B for size $\le 2^{\lfloor m_k/13 \rfloor}$ and denominators $\le 2^{2^{\lfloor m_k/12 \rfloor}}$ for every polynomially bounded $p$ and all sufficiently large $k$, and honest scope disclaimer (l. 48) are completely airtight.
- **Lemma 6 & Theorem 4 (`PROOF.md` ll. 224–296) — PASS:**
  - Lemma 6(1)–(2): exact $p$-projections verified for all $m \ge 2$ (incl. $m = 2$, $N = 3$) and $m \ge 1$.
  - Theorem 4(a): $f_n^{(4a)}$ is homogeneous of degree $\binom{n}{2} + n - 3$ (incl. $n = 2$, $f_2^{(4a)} = 1$), pure, $\binom{n}{2}$ monomials $\implies \mathrm{VAC}_0$; exact $\mathrm{VNP}_{\mathbb{K}}$ witness formula over $\mathbb{Z}$; double Vandermonde extraction uses $n+1$ and $\binom{n}{2}+1$ distinct scalars in $\mathbb{K}$, working over **every** infinite field $\mathbb{K}$ including infinite characteristic-2 fields; $\mathrm{HC}_m \le_c \downarrow f_{(m-1)^2+2}^{(4a)}$ yields $\mathrm{VNP}_{\mathbb{K}}$-completeness in all characteristics.
  - Theorem 4(b): Kirchhoff Matrix-Tree Theorem + Berkowitz places $(T_n) \in \mathrm{VBP}_{\mathbb{K}}$; $\downarrow T_n = F_n^{\mathrm{forest}} \in \mathrm{VNP}_{\mathbb{K}}$ (Valiant's criterion); apex-at-$(-1)$ substitution $\sigma(X)$ on $K_{2n+1}$ gives $Q_n(X) = \sum_{F_0 \text{ acyclic}} (\prod_r (1 - |C_r|)) X^{F_0}$ of degree $\le 2n - 1$, whose degree-$n$ component eliminates all isolated-vertex forests and keeps **only** perfect matchings of $K_{n,n}$ with exact coefficient $(-1)^n$ (zero non-matching forest leakage); $2n$-node Vandermonde extraction proves $(\mathrm{Per}_n) \le_c (\downarrow T_n)$, hence $\mathrm{VNP}_{\mathbb{K}}$-completeness for infinite $\mathbb{K}$ with $\mathrm{char}(\mathbb{K}) \neq 2$.
  - Theorem 4(c): exact $\iff \mathrm{VP}_{\mathbb{K}} = \mathrm{VNP}_{\mathbb{K}}$ equivalence (including the necessary $(\downarrow f_n) \in \mathrm{VNP}_{\mathbb{K}}$ hypothesis on the LHS).
- **Theorem 3 (`PROOF.md` ll. 299–341) — PASS:**
  - $P_e$ has $D = n + \binom{n}{2}$ disjoint linear factors; $f_n^{(3)} = \sum_e z_e P_e$ is homogeneous of degree $D + 1$; $g_n = f_n^{(3)} + (e_D - \partial f_n^{(3)})$ is pure, multilinear, $\{0,1\}$; $\downarrow g_n = f_n^{(3)} + \sum_{j \le D} e_j \in \mathrm{VBP}_{\mathbb{K}}$ via $O(n^4)$ DP ABP.
  - Explicit $\mathrm{VNP}_{\mathbb{K}}$ membership: Case 1 indicator $\Phi_n(\alpha, \beta)$ is exact over $\mathbb{Z}$ with zero collisions; Case 2 $\partial P_e = \sum_{a=1}^D \prod_{b \neq a} L_{e,b}$ has pairwise disjoint supports across $a$ (the omitted variable block $U_a$ is uniquely recoverable from the monomial), hence exact $\{0,1\}$ coefficients in $\mathbb{Z}$ with zero collisions and $\mathrm{VP}_{\mathbb{K}}$ membership.
  - $\mathbf{z} = \mathbf{0}$, subtract from $e_D$, set $\bar{\mathbf{x}} = \mathbf{1}, \bar{\mathbf{y}} = \mathbf{1}$ recovers $\downarrow f_n^{(4a)}$ with zero collisions using 1 oracle call to $g_n$, proving $\mathrm{VNP}_{\mathbb{K}}$-completeness over every infinite field $\mathbb{K}$ (all characteristics) and exact $\iff \mathrm{VP}_{\mathbb{K}} = \mathrm{VNP}_{\mathbb{K}}$ equivalence.

---

## 3. Mechanical Audit & Independent Stress Tests (`verify.py`)

1. **Execution (Pass 2):** `.venv/bin/python -W error -u targets/de-rugy-altherre-1210.7641-hereditary-son/verify.py` exited with code `0` and printed all six `CHECK_*_OK` lines followed by `PASS`.
2. **Independent AST audit (Pass 2):** Confirmed pure stdlib only (`__future__`, `ast`, `fractions`, `itertools`, `pathlib`), **0** `ast.Div` (`/`), **0** float/complex literals, **0** `float()`/`complex()` calls, and all `**` / `pow()` calls use exact nonnegative integers or 3-argument modular exponentiation.
3. **Independent in-memory stress tests (zero scratch files created):**
   - **Lemma 4 over $\mathbb{F}_4$ ($p = 2, E = 2$):** Confirmed exact trace values lie in $\mathbb{F}_2$ and $\mathrm{nnz}(M(A_{u,1})) \ge \mathrm{rank}_{\mathbb{F}_4}(M(A_{u,1})) \ge R_* = 1$ at $n = 4, K = 1, m = 0$; also confirmed that at $n = 2, \mathbb{F}_4, K = 1$ ($R_* = -5 \le 0$), an $\mathbb{F}_4$ query can recover $\Gamma_0(h)$ with probability $64/64$ (showing the $E$ factor in $R_*$ is genuinely needed), and confirmed exact $32/64$ split for $\Gamma_0(h)$ at $n = 2, \mathbb{F}_2, K = 1$.
   - **Lemma 4 adaptive 2-query transcript partition:** Verified exact equality between direct adaptive execution and $\sum_{\tau \in \mathbb{F}_3^2} \Pr_h[\Lambda_\tau(h) = \tau \land \Gamma_0(h) = y(\tau)]$ at $n = 2, p = 3$ (20/64 hits, 64/64 partition).
   - **Theorem 4(a) in characteristic 2 ($\mathbb{F}_{16}$):** Independently implemented $\mathbb{F}_{16} = \mathbb{F}_2[t]/(t^4+t+1)$ arithmetic and verified double-Vandermonde extraction of $\mathrm{Clique}_{4, k}$ from $\downarrow f_4^{(4a)}$ for all $k = 0, \dots, 4$ in characteristic $2$.
   - **Theorem 4(b) at $n = 4$ ($K_9 \to \mathrm{Per}_4$):** Enumerated all $4$-edge acyclic subgraphs of $K_{4,4}$ and verified that under the component formula $\prod_r (1 - |C_r|)$, **exact** $24/24$ perfect matchings survive with coefficient $(-1)^4 = +1$ and zero non-matching forest leakage.
   - **Theorem 3 at $n = 4$ ($M = 26, D = 10$):** Symbolically built all $768$ monomials of $f_4^{(3)}$, verified exact disjoint union of Case 1 ($479$ monomials) and Case 2 ($4992$ monomials, all coefficient $1$, zero collisions) equals $\partial f_4^{(3)}$, and verified collision-free recovery of all $479$ monomials of $\downarrow f_4^{(4a)}$.
   - **Lemma 5 & Extended Thresholds:** Verified directly that $\prod_{p \le 1000} p$ has bit-length $1380 > 500$, and verified Theorem 1 inequalities for $n \in [164, 500]$ and Theorem 2 inequalities for $n \in [325, 600]$.

---

## 4. Final Verdict

**PASS.** Ready for Gate 3 final novelty check and publication to `RESULTS.md`.
