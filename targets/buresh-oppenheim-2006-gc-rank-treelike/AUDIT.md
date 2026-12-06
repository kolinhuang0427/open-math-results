# Blind Adversarial Audit Report: `buresh-oppenheim-2006-gc-rank-treelike`

- **Auditor:** `audit-32` (strictly blind Pro adversarial auditor, `CHARTER.md` Gate 2/3)
- **Date (UTC):** `2026-12-06`
- **Target:** `targets/buresh-oppenheim-2006-gc-rank-treelike`
- **Files Audited:** `CHARTER.md`, `TARGET.md`, `PROOF.md`, `verify.py`
- **Blindness Attestation:** Strictly blind. Did **not** list, open, or inspect any files inside `notes/`, and did **not** consult prior board posts or author summaries. No modifications were made to `PROOF.md`, `verify.py`, or `TARGET.md`, and zero scratch files were written to the target folder.
- **Primary Sources Verified Against:**
  - A. Atserias, M. L. Bonet, and J. Levy, *"On Chvátal Rank and Cutting Planes Proofs"*, ECCC TR03-041 (June 2003), §§1–5.
  - J. Buresh-Oppenheim, N. Galesi, S. Hoory, A. Magen, and T. Pitassi, *"Rank Bounds and Integrality Gaps for Cutting Planes Procedures"*, *Theory of Computing* 2(4):65–90 (2006) (preliminary version *FOCS* 2003), §§1–2.
  - P. Beame, N. Fleming, R. Impagliazzo, A. Kolokolova, D. Pankratov, T. Pitassi, and R. Robere, *"Stabbing Planes"*, *ITCS* 2018 (LIPIcs Vol. 94, pp. 10:1–10:22; full version ECCC TR17-151).
  - N. Fleming, M. Göös, R. Impagliazzo, T. Pitassi, R. Robere, L.-Y. Tan, and A. Wigderson, *"On the Power and Limitations of Branch and Cut"*, *CCC* 2021 / `arXiv:2102.05019v2`, §§1–3.

---

## Executive Verdict: **PASS**

Every theorem, lemma, algebraic identity, and inequality in `PROOF.md` (**Lemmas 3.1, 3.2, 4.1, 5.1, 5.2; Theorems 1 and 2; Corollary 3**) is **mathematically sound and complete**. All adversarial attempts — line-by-line symbolic scrutiny, quantifier-order attacks on the adaptive buffer selection in Lemma 5.2 Step 3, boundary checks at $k = 0$ and $k = T - 1$, Fischetti–Lodi exact MILP Chvátal-cut separation on both $P_b$ and $\tilde{P}_b$, and grouped-variable LP stress tests up to exact $b = 40$ ($N \approx 1.30 \times 10^{11}$) and $k = 1$ razor-edge cuts ($\mathrm{RHS} - C \cdot y = 0.01$) — failed to break any claim.

There are **no mathematical gaps**. Five minor, non-blocking citation/exposition/docstring errata were identified (itemized in Section 4 below) and should optionally be polished before external release, but none affects the validity of Theorems 1–2 or Corollary 3.

---

## 1. Primary-Source Match & Scope Honesty

1. **Problem Statement Fidelity:**
   - Atserias–Bonet–Levy (ECCC TR03-041, §1 p. 3 & §5 p. 11) explicitly pose Question 1: *"What remains as an interesting open problem is whether rank lower bounds imply length lower bounds for tree-like cutting planes refutations"* / *"Do rank lower bounds give tree-like size lower bounds? Probably not either."*
   - BGHMP06 (*ToC* 2(4):65–90, §2 Definitions 2.2, 2.5, 2.6, 2.8) and Fleming et al. (`arXiv:2102.05019v2`, §2 Definition 2.1) formulate Cutting Planes (`CP`), Gomory–Chvátal closure $P' = P^{(1)}$ & rank $\mathrm{rank}_{\mathrm{GC}}(P)$, and Stabbing Planes (`SP`) on general unsatisfiable systems of integer linear inequalities over $\mathbb{R}^n$ and on **0/1 Boolean linear inequality systems** in $[0, 1]^N$ (with box axioms $0 \le x_i \le 1$).
2. **Definition Equivalence Checked:**
   - **Cutting Planes (`Tree-CP`):** `PROOF.md` §2 uses positive integer scalar multiplication, addition, and integer division by $k \in \mathbb{Z}_{\ge 1}$ dividing every LHS coefficient with floor rounding of the RHS ($\le$ convention, equivalent to $\lceil \cdot \rceil$ in $\ge$ convention via negation), deriving $0 \le -1$, with every derived line used at most once. This matches TR03-041 Definition 1, BGHMP06 §2, and Fleming et al. §2 verbatim (in fact `PROOF.md` does not even need weakening).
   - **Gomory–Chvátal Closure $P^{(1)}$:** Defined for compact rational polytopes via $\bigcap_{c \in \mathbb{Z}^n} \{x \mid c \cdot x \le \lfloor \max_{z \in P} c \cdot z \rfloor\}$. Equivalent to BGHMP06 Definition 2.8 ($\ge$ convention via $a = -c$) and to Fleming et al. Definition 2.1 (coprime $c$, since scaling by $g \in \mathbb{Z}_{\ge 1}$ satisfies $g \lfloor M \rfloor \le \lfloor g M \rfloor$). Since $P$ is rational, $P^{(1)} \subseteq P$ holds automatically, and for $u \in P$,
     $$u \in P^{(1)} \iff \forall c \in \mathbb{Z}^n,\; c \cdot u \le \lfloor \max_{z \in P} (c \cdot z) \rfloor \iff \forall c \in \mathbb{Z}^n,\; \max_{z \in P} (c \cdot z) \ge \lceil c \cdot u \rceil.$$
     In particular, $c \cdot u > \lfloor \max_{z \in P} (c \cdot z) \rfloor$ implies $0 \le \max_{z \in P} (c \cdot z) - c \cdot u < 1$. Verified.
   - **ABL03 Lemma 11 (`GC`-rank $\le$ `CP` height):** Verified against TR03-041 p. 8 Lemma 11.
   - **Stabbing Planes (`SP`) depth:** Verified against Beame et al. (*ITCS* 2018, Definition 3 & Theorem 13) and also directly via an explicit `SP` refutation of $\tilde{P}_b$ (see Section 2.4 below).
3. **Scope Honesty:**
   - `PROOF.md` (§1 lines 38–40) and `TARGET.md` (line 41) honestly and explicitly distinguish:
     - **Settled (in the negative):** Question 1 for general unsatisfiable rational polytopes (**Theorem 1**) and for 0/1 Boolean linear inequality systems in $[0, 1]^N$ with small polynomial coefficients $\le O(N^{1/8})$ (**Theorem 2**).
     - **Explicitly left open:** The restriction of Question 1 specifically to **CNF clause encodings** (initial $\{-1, 0, +1\}$ clause inequalities) and **Question 2** (`arXiv:2102.05019v2` superpolynomial/exponential `Tree-CP` lower bounds for bounded-degree Tseitin CNF formulas).

---

## 2. Line-by-Line Mathematical Audit

### 2.1. Section 3 — Lemmas 3.1 & 3.2
- **Lemma 3.1 (Elementary Exponential Bounds):** All four claims verified analytically:
  1. $\ln(1 + 1/b) = \int_b^{b+1} t^{-1}\,dt > (b+1)^{-1} \implies \rho^{b+1} > e \implies \rho^{(b+1)^2} > e^{b+1}$, and $(b+1)^2 - 1 = b(b+2) > b(b+1) \implies \rho^{(b+1)^2 - 1} > e^b$.
  2. For $b \ge 30$, $8 b r_0 \le 4.8 b^2 (b+1)^2 < 5(b+1)^4$ and $(b+1)^3 \ge 31^3 = 29791 > 25200 = 5 \cdot 7!$, giving $\rho^{(b+1)^2} > e^{b+1} > (b+1)^7 / 5040 > 8 b r_0$.
  3. For $b \ge 40$, $8 b r_0 \le \frac{6}{5} b^2 (b+1)^2 < \frac{6}{5} (b+1)^4$ and $(b+1)^2 \ge 41^2 = 1681 > 864 = \frac{6}{5} \cdot 6!$, giving $\rho^{(b+1)^2} > e^{b+1} > (b+1)^6 / 720 > 8 b r_0$.
  4. For $b \ge 5$, $\rho^{(b+1)^2 - 1} > e^b > b^2/2 > 2 b$.
- **Lemma 3.2 (Integral Affine Functoriality):** Sound for all compact rational polytopes $Q$ (including $Q = \emptyset$, where $Q^{(k)} = \emptyset$ holds vacuously; if $v \in Q^{(1)}$ then $Q \neq \emptyset$ so $\max_{v' \in Q}$ is attained). In the $k = 1$ step, $A^T c \in \mathbb{Z}^{r'}$ and $c \cdot d \in \mathbb{Z}$ give $\max_{x \in \Phi(Q)} (c \cdot x) = c \cdot d + \max_{v' \in Q} ((A^T c) \cdot v') \ge c \cdot d + \lceil (A^T c) \cdot v \rceil = \lceil c \cdot \Phi(v) \rceil$. Because $Q^{(k)}$ is compact (closed subset of compact $Q$) and $\Phi$ is continuous, the induction $k \to k + 1$ holds unconditionally by monotonicity of $(\cdot)^{(1)}$.

### 2.2. Section 4 — Theorem 1 (Rational Polytopes $P_b \subseteq [0, M_0]^{r_0}$, $b \ge 30$)
- **§4.1 Caterpillar `Tree-CP` Refutation:**
  - Constraint count of $P_b$: $2 r_0$ box bounds ($0 \le x_t \le M_0$) + $1$ ($x_1 \le b - 1$) + $(r_0 - 1)$ chain bounds ($b x_t - (b+1) x_{t-1} \le 0$) + $1$ ($-x_{r_0} \le -b$) $= 3 r_0 + 1$.
  - Every step $t = 2, \dots, r_0$ scales $x_{t-1} \le b - 1$ by $b + 1 \ge 1$ to $(b+1) x_{t-1} \le b^2 - 1$, adds the axiom leaf $b x_t - (b+1) x_{t-1} \le 0$ to cancel $x_{t-1}$ and get $b x_t \le b^2 - 1$, and divides by $b \ge 1$ (which divides the sole LHS coefficient $b$) with floor rounding $\lfloor (b^2 - 1)/b \rfloor = b - 1$. Final addition with $-x_{r_0} \le -b$ yields $0 \le -1$.
  - Strictly tree-like (each derived line has out-degree $1$, root has out-degree $0$); box axioms are unused (valid, as a refutation may use any subset of axioms).
  - Exact counts: $r_0 + 1$ axiom leaves, $3(r_0 - 1) + 1 = 3 r_0 - 2$ inference nodes ($r_0 - 1$ divisions), $4 r_0 - 1$ total tree nodes, max coefficient $b + 1$, max intermediate RHS $b^2 - 1$. Soundness implies $P_b \cap \mathbb{Z}^{r_0} = \emptyset$.
- **§4.2 Lemma 4.1 (One-Round Containment for $U$):**
  - *Step 1 (Feasibility & Slacks):* $\Phi(v) = (v_1 + 4, \dots, v_1 + 4, v_1 + 4, v_2 + 4, \dots, v_{r'} + 4) \in \mathbb{R}^r$ is integral affine ($A \in \{0,1\}^{r \times r'}$, $d = 4 \mathbf{1}$). Checked all five slack classes: $s_\alpha \ge 4$, $s_\mu \ge 8 > 4$, $u_t \ge 4$, $M - u_t \ge 8 b r_0$, and $s_{\lambda, t} = u_1 \ge 4$ ($2 \le t \le L + 1$) and $s_{\lambda, t} = 4 + ((b+1)v_{t-L-1} - b v_{t-L}) \ge 4$ ($L + 2 \le t \le r$).
    - *Minor non-blocking typing nitpick:* Line 97 defines $U(a_L, a_R, b, M, r)$ with precondition $M \ge a_R$, while Lemma 4.1 line 121 assumes $M \ge 8 b r_0 + 4 + a_R$, giving $M' = M - 8 b r_0 - 4 \ge a_R$ (rather than $M' \ge a'_R = a_R + 4$). When $M \in [8 b r_0 + 4 + a_R,\, 8 b r_0 + 7 + a_R]$, $Q$ is simply empty so $\Phi(Q) = \emptyset \subseteq P^{(1)}$ holds vacuously; in §4.3 (line 203), $M_{j+1} \ge M_T = 2 b > \frac{7}{5} b \ge a_R^{(T)} \ge a_R^{(j+1)}$ always holds with wide margin.
  - *Step 2 (LP Duality):* Strong LP duality on nonempty compact $P$ yields Eqs. (1)–(3) identically. Verified every sign in $A^T y = c$ and the complementary-slackness identity $\mathrm{RHS} - c \cdot u < 1$, yielding $\alpha + \mu + B + \Gamma + \Lambda < 1/4$ and $\Gamma < 1/(8 b r_0)$.
  - *Step 3 (Zero Sum & Pigeonhole $m^*$):* Net coefficient of every $\lambda_t$ in $\sum_{t=1}^r c_t$ is $b - (b+1) = -1$, so $|\sum_{t=1}^r c_t| < 1/4 \implies \sum_{t=1}^r c_t = 0$. On the window $m \in \{L_1 + 1, \dots, L_1 + L_2\} \subseteq \{2, \dots, L\}$ (size $L_2 = 4(b+1)^2$, with $m + 1 \le L + 1 \le r - 1$), swapping sums and using $\sum_{j=0}^\infty \rho^{-j} = b + 1$ yields Eq. (4) with strict inequality $< \frac{1}{16(b+1)}$. Suffix sum over $t = m^* + 1, \dots, r$ (at least 2 terms) has magnitude $< \frac{1}{16(b+1)} + \frac{1}{4} < 1$, forcing Eq. (5): $\sum_{t=m^*+1}^r c_t = \sum_{t=1}^{m^*} c_t = 0$.
  - *Step 4 (Potential $F(m)$ & Tail Collapse):* Induction for Eq. (6) verified at $m = 1$, $2 \le m \le r - 1$, and $m = r$ (where $\lambda_{r+1} = \mu/(b+1)$). Eq. (7) holds strictly for all $m \ge L_1 + 1$ (even if $\alpha = 0$, since $\Gamma < 1/(8 b r_0)$ is strict). Bounds $b F(r) < \frac{5}{32 r_0} < \frac{1}{16}$ and $|F(m^*)| < \frac{1}{16(b+1)}$ (using $5(b+1) < 2 b r_0$) are exact. The telescoping identity Eq. (8), $\sum_{m=m^*+1}^r F(m) = b F(m^*) - b F(r)$, is exact given $\sum_{m > m^*} c_m = 0$. If $k \in \{m^* + 1, \dots, r\}$ is the least index with $c_k \neq 0$, then $|F(k-1)| \le |F(m^*)| < \frac{1}{16(b+1)}$, ruling out $c_k \ge 1$ via (7) and forcing $F(k) < -\frac{15}{16}$ when $c_k \le -1$, which yields the contradiction $-\frac{1}{8} < \sum_{m > m^*} F(m) < -\frac{15}{16} + r_0 \cdot \frac{1}{4 r_0} = -\frac{11}{16}$. Hence $c_m = 0$ for all $m > m^*$.
  - *Step 5 (Contradiction):* Since $m^* \le L < L + 1$, $u_1 = \dots = u_{m^*}$, so $c \cdot u = u_1 \sum_{t=1}^{m^*} c_t = 0 \in \mathbb{Z}$, forcing $\lfloor \mathrm{RHS} \rfloor \ge 0 = c \cdot u$. Airtight.
- **§4.3 Iteration & Non-Emptiness of $Q_T$:** All parameter inequalities verified across $b \ge 30$ ($a_L^{(T-1)} \ge 13 \ge 9$, $r_{T-1} \ge L + 2$, $M_T = 2b > \frac{7}{5}b \ge a_R^{(T)}$, $a_L^{(T)} \ge 5$, and $a_L^{(T)} \rho^{r_T - 1} > 10 b > a_R^{(T)}$ via Lemma 3.1(4)). Backwards induction via Lemma 3.2 yields $(\Phi_0 \circ \dots \circ \Phi_{T-1})(Q_T) \subseteq P_b^{(T)}$, and $v_t = \min(a_R^{(T)}, a_L^{(T)} \rho^{t-1}) \in Q_T$ proves $P_b^{(T)} \neq \emptyset$, so $\mathrm{rank}_{\mathrm{GC}}(P_b) \ge T + 1$.

### 2.3. Section 5 — Theorem 2 (0/1 Boolean Linear Inequality Systems $\tilde{P}_b \subseteq [0, 1]^N$, $b \ge 40$)
- **§5.1 Caterpillar `Tree-CP` Refutation of $\tilde{P}_b$:**
  - Substituting $x_t(y) = \sum_{j=1}^{M_0} y_{t,j}$ into the §4.1 caterpillar uses ONLY the $r_0 + 1$ non-box axioms (zero box axioms $0 \le y_{t,j} \le 1$ needed, certifying $\tilde{P}_b \cap \mathbb{Z}^N = \emptyset$ and hence $\tilde{P}_b \cap \{0, 1\}^N = \emptyset$).
  - At every division step, every nonzero coefficient of $b x_t(y) \le b^2 - 1$ is exactly $b$, so division by $b$ is syntactically valid and yields $x_t(y) \le b - 1$.
  - Exact node count: $4 r_0 - 1 = \Theta(b^3) = \Theta(N^{3/8})$ (sublinear in $N = r_0 M_0 = \Theta(b^8)$), max coefficient magnitude $b + 1 = O(N^{1/8})$.
  - *Sparse vs. dense bit-size note:* Total nonzero entries across all $4 r_0 - 1$ lines is $\Theta(r_0 M_0) = \Theta(N)$, giving $O(N \log N)$ bit-size in sparse encoding (as stated in lines 29, 225). Under a dense encoding charging $\Omega(N)$ bits per line for zero coefficients, bit-size is $O(r_0 N) = O(N^{11/8})$, which remains polynomial and preserves the polynomial separation $\mathrm{rank}_{\mathrm{GC}}(\tilde{P}_b) = \Omega((\text{dense bit-size})^{1/11})$.
- **§5.2 Nested Family $\tilde{K}_0 \supseteq \dots \supseteq \tilde{K}_T$ & Lemma 5.1:**
  - At $k = 0$, $\mathcal{J}_0 = \{(\emptyset, \dots, \emptyset)\}$ and $\tilde{K}_0 = \tilde{H}_0(\emptyset, \dots, \emptyset) = \tilde{P}_b$. Since $\mathcal{J}_k$ is finite ($k B \le T B < M_0$), each $\tilde{K}_k$ is a compact rational polytope in $[0, 1]^N$.
  - **Lemma 5.1 ($\tilde{K}_T \neq \emptyset$):** For $b \ge 40$ and $T = \lfloor b/40 \rfloor$, $a_L^{(T)} = b - 1 - 32 T \ge \frac{b}{5} - 1 \ge 7$, $r_T = T(b+1)^2 \ge (b+1)^2$, and Lemma 3.1(4) gives $a_L^{(T)} \rho^{r_T - 1} > 14 b > b$. Checked every constraint of $P_T$ for $u_t = 16 T + v_{\max(1, t - T L)}$ and every coordinate bound for $y_{t,j} = \frac{16}{B} \in (0, 1)$ ($j \in J_t$) and $y_{t,j} = \frac{v_{\max(1, t - T L)}}{2b} \in [0, 1/2]$ ($j \notin J_t$), with exact layer sum $T B \cdot \frac{16}{B} + 2 b \cdot \frac{u_t - 16 T}{2 b} = u_t$. Airtight.
- **§5.3 Lemma 5.2 (One-Round 0/1 Containment $\tilde{K}_{k+1} \subseteq \tilde{K}_k^{(1)}$):**
  - *Reduction to generators:* Valid because $\tilde{K}_k^{(1)}$ is convex.
  - *Step 1 (Feasibility & Slacks $\ge 16$):* Verified Eq. (9) ($u_t \ge 16(k+1)$) and all slacks $s_\alpha, s_\mu, s_{\lambda, t} \ge 16$ (including boundary index $t = (k+1)L + 1$ where $u_{(k+1)L} = u_{(k+1)L + 1}$ holds by definition of $P_{k+1}$). Also confirmed independently that $P_{k+1} \subseteq P_k$ holds unconditionally (not just via (9)) because $b u_t - (b+1) u_{t-1} \le -16(k+1) \iff b(u_t - 16(k+1)) \le (b+1)(u_{t-1} - 16(k+1))$ forces $u_t > 16(k+1)$ backwards from $u_{r_0} \ge b + 16(k+1)$.
  - *Step 2 (LP Dual on $\tilde{H}_k(J)$ & Consequences 1–4):* Verified every primal/dual term of $\max \{C \cdot z \mid z \in \tilde{H}_k(J)\}$ for both $k = 0$ ($s_0 = 0$) and $k \ge 1$ ($s_0 = k L \ge 2$). Note omitting redundant $0 \le z_{t,j} \le 1$ on $j \in J_t$ (where $z_{t,j} = \frac{16}{B} \in (0, 1)$) leaves $\tilde{H}_k(J)$ unchanged, and the equality multipliers $\psi_t, \phi_{t,j}$ cancel identically in Eq. (11). Checked all four consequences using $c_t = \lfloor w_t + \frac{1}{2} \rfloor$ ($c_t - w_t \in (-\frac{1}{2}, \frac{1}{2}]$) and $B = 32 b r_0 \ge 128 \implies 1 - \frac{16}{B} \ge \frac{7}{8}$:
    1. At most 2 indices in $J_t^{\mathrm{new}}$ satisfy $C_{t,j} > c_t$ (each contributes $\ge \frac{7}{16}$).
    2. Strictly fewer than $B/8$ indices in $J_t^{\mathrm{new}}$ satisfy $C_{t,j} < c_t$ (each contributes $\ge 8/B$). Together, $> \frac{7}{8} B - 2$ indices in $J_t^{\mathrm{new}}$ satisfy $C_{t,j} = c_t$.
    3. $\sum_{t=1}^{r_0} \eta_t^+ < \frac{1}{16 b r_0}$ (since $\frac{49}{64} B > \frac{B}{2} = 16 b r_0$).
    4. $\sum_{t=1}^{r_0} \eta_t^- < \frac{1}{16}$ (all $B$ indices in $J_t^{\mathrm{new}}$ contribute $\ge \frac{16}{B} \eta_t^-$ whenever $\eta_t^- > 0$).
  - *Step 3 (Adaptive Selection of $J \subseteq J^{(k+1)}$):* Crucially checked quantifier order! The putative violating cut $C \in \mathbb{Z}^N$ is fixed **first**, so $\max_{z \in \tilde{H}_k(J)} (C \cdot z) - C \cdot y < 1$ holds simultaneously for **every** $J \subseteq J^{(k+1)}$ in $\mathcal{J}_k$, while the dual vector and rounded coefficients $c_t(J)$ are allowed to depend arbitrarily on $J$. Both contradiction subcases (mode frequency $\ge B/2$ vs. $< B/2$) properly derive a contradiction against Step 2(1)–(2) for the constructed test choice $J$ without ever assuming $c_{t_0}(J)$ is independent of $J$. Thus every layer has $> (k + \frac{1}{2}) B > k B$ indices in $J_t^{(k+1)}$ equal to mode $m_t$. Fixing $J_t \subseteq \{j \in J_t^{(k+1)} \mid C_{t,j} = m_t\}$ of size $k B$ leaves $> B/2$ copies of $m_t$ in $J_t^{\mathrm{new}}$; intersecting with the $\ge \frac{7}{8} B - 2 > B/2$ copies of $c_t(J)$ forces $c_t(J) = m_t$ for all $t$, giving Eq. (12): $D_{t,j} = C_{t,j} - c_t = 0$ on $J_t$. At $k = 0$, $J_t = \emptyset$ and (12) is vacuous. Completely airtight.
  - *Step 4 (Collapsed Chain & Layer-Sum Collapse):* Verified telescoping of $\psi_1, \dots, \psi_{s_0}$ in $\tilde{w}_1 = \sum_{t=1}^{s_0+1} w_t = \alpha - (b+1)\lambda_{s_0+2}$, exact chain Eq. (14), total sum $\sum_{i=1}^{r_k} \tilde{c}_i = 0$, pigeonhole index $i^* \in \{L_1 + 1, \dots, L\}$ giving Eq. (15) ($< \frac{1}{32(b+1)}$), suffix sum Eq. (16), potential Eq. (17), upper bound Eq. (18) ($< \frac{1}{8 b r_0}$, strict via $\frac{17}{256} < \frac{1}{8}$), boundary checks at $k = T - 1$ ($r_k = L + T(b+1)^2 > L + 1$, $s_0 + i^* \le T L < T L + 1$), and tail collapse contradiction $-\frac{3}{32} < \sum_{i > i^*} F(i) < -\frac{27}{32}$. Hence $c_t = 0$ for all $t > s_0 + i^*$, and since $u_1 = \dots = u_{s_0 + i^*}$, Eq. (19) gives $\sum_{t=1}^{r_0} c_t u_t = 0$.
  - *Step 5 (Integral-Value Witness $y^* \in \tilde{H}_k(J)$):* Verified exact partition $[M_0] = J_t \sqcup P_t \sqcup N_t \sqcup Z_t^{\mathrm{new}} \sqcup (Z_t \setminus Z_t^{\mathrm{new}})$. Crucially, $P_t$ and $N_t$ cover **all** non-frozen indices $[M_0] \setminus J_t$ (including arbitrary non-buffer coordinates with wildly asymmetric weights $C_{t,j}$!). Because Eq. (10) holds on all $j \notin J_t$, every $j \in P_t$ has $\gamma_{t,j} \ge 1/2$ and every $j \in N_t$ has $\beta_{t,j} \ge 1/2$, forcing $\Delta_t^+ < 2$ and $\Delta_t^- < 2$ from Eq. (11). Meanwhile $|Z_t^{\mathrm{new}}| \ge \frac{7}{8} B - 2 > 100$ (in fact $> 1.1 \times 10^7$ for $b \ge 40$) and $S_t^{\mathrm{free}} \in [13, 16]$, so $S_t^{\mathrm{target}} = S_t^{\mathrm{free}} - \Delta_t^+ + \Delta_t^- \in (11, 18) \subset (0, |Z_t^{\mathrm{new}}|)$ and $\tau_t \in (0, 1)$. Thus $y^* \in [0, 1]^N$, $y^*_{t,j} = \frac{16}{B}$ on $J_t$, $x(y^*) = x(y) = u \in P_k$ (so $y^* \in \tilde{H}_k(J) \subseteq \tilde{K}_k$), and
    $$\left\lfloor \max_{z \in \tilde{K}_k} (C \cdot z) \right\rfloor \ge \lfloor C \cdot y^* \rfloor = \lfloor D^+ \rfloor = D^+ \ge C \cdot y$$
    (since $D^+ \in \mathbb{Z}_{\ge 0}$ and $C \cdot y \le D^+$ by (12), (19), (20)), contradicting $C \cdot y > \lfloor \max_{z \in \tilde{K}_k} (C \cdot z) \rfloor$. Airtight.
- **§5.4 Completing Theorem 2:** Immediate from Lemma 5.2, monotonicity of $(\cdot)^{(1)}$, and Lemma 5.1.

### 2.4. Corollary 3 (Non-Balancing & Stabbing Planes Depth)
- Items 1 & 2 follow directly from Theorem 2 and ABL03 Lemma 11.
- **Item 3 (`SP` depth $O(\log N)$ on $\tilde{P}_b$):** Mathematically **TRUE**, both by Beame et al. (*ITCS* 2018, **Theorem 13** — note the citation number erratum below!) AND by a direct self-contained `SP` binary search on the layer index $t \in [1, r_0]$:
  - Maintain an interval $[l, h] \subseteq [1, r_0]$ with $x_l(y) \le b - 1$ and $x_h(y) \ge b$ (initially $l = 1, h = r_0$).
  - At each internal node, query $m = \lfloor (l + h)/2 \rfloor$ via the $\{0, 1\}$-coefficient `SP` query $x_m(y) \le b - 1$ vs. $x_m(y) \ge b$, recursing on $[m, h]$ or $[l, m]$.
  - After depth $\lceil \log_2(r_0 - 1) \rceil = O(\log N)$, each leaf has $x_{t-1}(y) \le b - 1$ and $x_t(y) \ge b$; combining $1 \cdot (b x_t(y) - (b+1) x_{t-1}(y) \le 0) + (b+1) \cdot (x_{t-1}(y) \le b - 1) + b \cdot (-x_t(y) \le -b)$ yields $0 \le -1$ directly! (Verified programmatically for $b \in \{30, 40, 80\}$: depths $13, 14, 17$.)

---

## 3. Mechanical, AST, & Adversarial Stress-Test Audit

### 3.1. Execution & Independent AST Audit of `verify.py`
- **Command:** `.venv/bin/python -W error -u targets/buresh-oppenheim-2006-gc-rank-treelike/verify.py`
- **Result:** Exit code `0`, all 5 checks printed `[PASS]`:
  - Check 1: AST hygiene
  - Check 2: Syntactic `Tree-CP` verifier (Theorem 1 up to $b = 30, r_0 = 17298$; Theorem 2 explicit 0/1 instances)
  - Check 3: Exact integer power & parameter inequalities (Thm 1 $b = 30..80$, Thm 2 $b = 40..100$)
  - Check 4: Exact rational identities
  - Check 5: Explicit exact rational witnesses ($Q_T$ at $b = 30$, $\tilde{K}_T$ at $b = 40$, toy Step 5 $y^*$)
- **Independent AST Check:** Confirmed imports are strictly pure Python stdlib (`__future__`, `ast`, `fractions`, `pathlib`, `random`); **zero** `ast.Div` (`/`), **zero** float literals, **zero** `float`/`complex`/`Decimal` names or calls, **zero** `eval`/`exec`/`compile`/`truediv`/`from_float`.

### 3.2. Independent In-Memory Adversarial Stress Tests
All scripts were run purely in-memory (`python -c`), leaving zero scratch files in the repository:
1. **Exact Rational Verification of Eq. (11) (which `verify.py` omitted in code):** Verified `RHS_H - C.y == slack_eq11` identically in `fractions.Fraction` arithmetic across random dual multipliers $(\alpha, \mu, \lambda, \psi, \beta, \gamma, \phi)$ for $k \in \{0, 1, 2\}$ ($s_0 = 0$ and $s_0 > 0$). **PASS.**
2. **Fischetti–Lodi Exact MILP GC-Cut Separation Attack on Theorem 1 (Lemma 4.1):**
   - Formulated the exact dual-separation MILP minimizing $d^T y - k$ over $c \in [-5, 5]^r \cap \mathbb{Z}^r$, $k \in \mathbb{Z}$, $y \ge 0$ subject to $A^T y = c$ and $c \cdot u \ge k + 10^{-2}$ (any optimum $< 1$ yields a counterexample GC cut).
   - *Control test* on boundary point of $U(1, 2, 2, 5, 10)$: MILP immediately found violating cut $c = [5, 5, 0, \dots, 0, -5]$ with $d^T y - k = 0.50 < 1$, confirming the attack works.
   - *Exact Lemma 4.1 regime* ($b = 2, L_1 = 24, L_2 = 36, r = 72$, satisfying $(3/2)^{24} > 8 b r$, with 6 fractional coordinates in $u = \Phi(v)$): HiGHS proved **global optimality** at $d^T y - k = 1.000000$ ($c = 0, k = -1$). **Zero violating GC cuts exist.**
3. **Fischetti–Lodi MILP GC-Cut Separation Attack on Theorem 2 ($\tilde{P}_b \subseteq [0, 1]^N$):**
   - *Control test* on boundary point of $\tilde{P}_2$ ($r = 4, M_0 = 4$): MILP immediately found asymmetric violating cut $C_1 = [3, 3, 3, 2]$ ($d^T \text{dual} - k = 0.50 < 1$).
   - *Interior-slack asymmetric test* on $\tilde{P}_{10}$ ($r = 14, M_0 = 20, N = 280$, asymmetric coordinates per layer): 10s MILP search over $[-2, 2]^{280}$ yielded best $d^T \text{dual} - k = 1.000000$ (zero violations).
4. **Grouped-Variable HiGHS LP Attacks on Theorem 2 (Exact $b = 40$ and $k = 1$ Adaptive-$J$):**
   - Exact $b = 40$ ($T = 1, k = 0, r_0 = 10086, M_0 = 12910160, N \approx 1.30 \times 10^{11}$): 5 multi-layer wildly asymmetric cuts tested via exact LP over $\tilde{P}_{40}$ — **0 violations**.
   - Adaptive-$J$ $k = 1$ instance ($b = 70, L = 120, r_0 = 440$, all Lemma 5.2 slacks $\ge 16$, asymmetric free & buffer coordinates): 100 random/structured asymmetric LP cuts — **0 violations**.
   - **Razor-edge cuts ($\mathrm{RHS} - C \cdot y \in \{0.01, 0.02\} < 1$)** on $k = 1$ (single-coordinate cuts on $y_{t,j} \in \{0.99, 0.01\}$, prefix-cancelling cuts + asymmetric free weights, huge-coefficient prefix cuts $c_1 = 1000, c_{2L} = -1000$): all 6 razor-edge cuts satisfied $\lfloor \mathrm{RHS} \rfloor \ge D^+ \ge C \cdot y$ exactly as predicted by Step 5 (`C.y = 0.99 <= rhs = 1.00`, `C.y = 0.98 <= rhs = 1.00`, `C.y = -0.01 <= rhs = 0.00`). **0 violations.**
5. **Explicit `SP` Binary-Search Refutation Verification:** Verified exact leaf Farkas certificates ($0 \le -1$) and depths $13, 14, 17$ for $b = 30, 40, 80$. **PASS.**

---

## 4. Minor Non-Blocking Errata (Polish Recommendations)

None of the following affects the mathematical correctness of Theorems 1–2 or Corollary 3, and none warrants rejection, but they are recorded for accuracy and future cleanup:

1. **Citation theorem number in `PROOF.md` Corollary 3(3) (line 36):** Cites `"Beame et al., ITCS 2018, Theorem 11"` for `"every size-S Tree-CP refutation yields a depth-O(log S) SP refutation"`. In Beame et al. (*ITCS* 2018), **Theorem 11** is the rank-preserving simulation (`rank <= 2d`, size `O(s)`); the depth-balancing simulation (`size s Tree-CP -> depth O(log s) SP`) is **Theorem 13** (and **Theorem 4.4** in ECCC TR17-151).
2. **Citation definition number in `PROOF.md` §1 (lines 6, 15):** Cites `"Buresh-Oppenheim et al. 2006 Definition 4"`; in *Theory of Computing* 2(4):65–90 (2006) this is **Definition 2.5** (it was numbered Definition 4 in the preliminary *FOCS* 2003 / Toronto manuscript).
3. **Minor domain precondition in `PROOF.md` Lemma 4.1 (line 121):** Line 97 states $M \ge a_R$ when introducing $U(a_L, a_R, b, M, r)$, whereas line 121 assumes $M \ge 8 b r_0 + 4 + a_R$, giving $M' \ge a_R$ rather than $M' \ge a'_R = a_R + 4$. Changing line 121 to $M \ge 8 b r_0 + 8 + a_R$ aligns both lines cleanly (already satisfied with large slack in §4.3, and vacuous when $Q = \emptyset$).
4. **Sparse vs. dense bit-size convention in `PROOF.md` (lines 21, 29, 225):** Explicitly note that $O(b^3 \log b)$ (Theorem 1) and $O(N \log N)$ (Theorem 2) refer to **sparse** inequality encodings (storing nonzero terms); under dense encoding charging $\Omega(N)$ bits per line, Theorem 2's bit-size is $O(N^{11/8})$, still polynomial. (Also, Theorem 2 line 28 includes `-b` in the coefficient set `{-(b+1), -b, -1, 0, 1, b, b+1}`, which is a valid superset even though `-b` does not actually appear.)
5. **Docstring/log fidelity discrepancies in `verify.py`:**
   - Docstring line 7 says Theorem 1 `Tree-CP` is checked `for b in {30, 35, 40}`, while line 225 runs `for b in (10, 20, 30)`.
   - Docstring line 12, comment line 389, and print line 432 state Check 4 verifies `Eq. (11)`, whereas lines 389–431 verify `w_t` telescoping and Eqs. (14)/(17) without explicitly checking `RHS_H - C.y` for Eq. (11). (Independently verified in exact `Fraction` arithmetic during this audit.)
   - Docstring lines 9–10 state exact integer power checks across `b in [40..100]` (Thm 2); lines 289–295 test direct integer powers for `b in [40..65]` and exact polynomial sufficient bounds from Lemma 3.1(3) for `b in [66..100]`.
