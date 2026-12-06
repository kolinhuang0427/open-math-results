# Adversarial Audit Report: `targets/ueno-0902.2146-clique-lp-formula`

- **Auditor:** `audit-38` (blind hostile Pro adversarial audit)
- **Target:** `targets/ueno-0902.2146-clique-lp-formula` — Kenya Ueno, *"A Stronger LP Bound for Formula Size Lower Bounds via Clique Constraints"*, `arXiv:0902.2146v1` (STACS 2009 / *Theor. Comput. Sci.* 434 (2012), 87–97)
- **Files audited:** `TARGET.md`, `PROOF.md`, `verify.py`, and primary source archive `tools/.arxiv_cache/eprint/0902.2146.src` (`Ueno_new.tex`, `Intro.tex`, `LP_bound.tex`, `Majority.tex`, `URecMAJ.tex`, `BRecMAJ.tex`, `Ueno_new.bbl`). Blindness strictly preserved (zero files inside `notes/` read, zero author board posts consulted).
- **Verdict:** **`PASS`**

---

## Executive Summary

The candidate proof in [`PROOF.md`](PROOF.md) **correctly, completely, and unconditionally** proves a quadratic upper bound
$$\mathrm{LP}_{\mathrm{clique}}(M_f) \le \mathrm{LP}_{\mathrm{clique}}(\mathrm{NEQ}_n) \le W(T_n) \le \begin{cases} 2 & (n = 1), \\ \tfrac{3}{2} n^2 & (n \ge 2), \end{cases}$$
for every $n \ge 1$ and every Boolean function $f : \{0,1\}^n \to \{0,1\}$ under the non-monotone Karchmer–Wigderson communication matrix $M_f$, thereby negatively resolving Ueno's 2009 open question (`Ueno_new.tex`, Section 6, lines 45–46) for Ueno's Clique-LP technique (`LP_bound.tex`, Section 3). Every mathematical step — universal restriction (Lemma 1), tree-coherent parity partition distinctness and exact cover (Lemma 2), the core bilinear structural induction for the clique bound $|Q| \le 2^{n-1}$ (Lemma 3), the closed-form weight recurrence and product limit (Lemma 4 & Theorem 1), the $\mathrm{PARITY}_n$ lower bound and exponential/stretched-exponential integrality gaps to $C^D$ (Corollary 1), the $n=4$ non-coherent counterexample (Section 5.1), and the exact rational Lovász-$\vartheta$ Gram certificate and rank-$3$ separations at $n=3$ (Lemma 5 & Theorem 2) — survived line-by-line adversarial scrutiny and independent computational re-verification.

Five minor, strictly editorial/expository nits (zero mathematical errors) are documented in Section 5 below for optional polish.

---

## 1. Primary-Source Fidelity (`arXiv:0902.2146v1`)

All definitions and quotations were verified verbatim against `tools/.arxiv_cache/eprint/0902.2146.src`:

| Item | Primary Source Location | Audit Finding |
|---|---|---|
| Open Question 1 verbatim quote | `Ueno_new.tex`, lines 45–46 | Exact verbatim match: *"Whether our technique (or its extensions) can break the $4 n^2$ barrier and improve the best formula size lower bound remains open."* |
| Non-monotone communication matrix $M_f$ | `Intro.tex`, lines 170–182 | Exact match: $X = f^{-1}(1)$, $Y = f^{-1}(0)$, cell $(x,y)$ carries $\{i : x_i \neq y_i\}$; nonempty rectangle $A \times B$ is monochromatic iff $\exists i, b$ with $x_i = b$ on $A$, $y_i = 1-b$ on $B$. Also verified that Ueno's submatrix restrictions (`LP_bound.tex` line 52, `Majority.tex` line 11, `URecMAJ.tex` line 19) are submatrices $X_0 \times Y_0 \subseteq X \times Y \subseteq \mathrm{NEQ}_n$, so Lemma 1 bounds them identically. |
| $\mathrm{LP}_{\mathrm{KKN}}$ & $\mathrm{LP}_{\mathrm{clique}}$ primal/dual | `LP_bound.tex`, lines 8–28 | Exact match: primal $\min \sum_r x_r$ s.t. $\sum_{r \ni c} x_r = 1$ ($\forall c$), $\sum_{r \in q} x_r \le 1$ ($\forall$ clique $q$ in rectangle intersection graph $G(M)$, adjacent iff $r_1 \cap r_2 \neq \emptyset$), $x_r \ge 0$; dual $\max \sum_c w_c + \sum_q z_q$ s.t. $\sum_{c \in r} w_c + \sum_{q \ni r} z_q \le 1$, $z_q \le 0$. |
| Weak duality direction | `PROOF.md`, lines 57–59 | **Correct.** Primal is a minimization LP and Ueno's lower-bound dual is a maximization LP; exhibiting a primal-feasible $x$ gives an unconditional upper bound $\mathrm{LP}^*_{\mathrm{clique}}(M_f) = \mathrm{LP}_{\mathrm{clique}}(M_f) \le \sum_r x_r$. Checked algebraic sign of $z_q \le 0$ multiplying $1 \ge \sum_{r \in q} x_r$. |
| Extensions ($\mathrm{LP}_{\mathrm{TH}}$, $\mathrm{LP}_{\mathrm{rank}}$) | `Intro.tex` lines 32–34; `BRecMAJ.tex` lines 5–15; `GLS88` §9.3 | Exact match. Orthonormal representations assign unit vectors with $\langle u_v, u_w \rangle = 0$ on non-edges, giving valid inequalities $\sum_v \langle c, u_v \rangle^2 x_v \le 1$ on $\mathrm{STAB}(G)$. Rank constraints are $\sum_{r \in g} x_r \le \alpha(g)$. |
| Consistency with Ueno's proved bounds | `LP_bound.tex`, `Majority.tex`, `URecMAJ.tex`, `BRecMAJ.tex` | Fully consistent: $L(\mathrm{MAJ}_3) = 5 \le W(T_3) = 12.5$; $L(\mathrm{MAJ}_{2l+1}) \ge \frac{(l+1)^2}{1-\epsilon(l)} \sim \frac{1}{4} n^2 < \frac{3}{2} n^2$; $L(\mathrm{UREC}_3^h) = 4h+1 = 2n-1 < \frac{3}{2} n^2$; `BRecMAJ` is monotone and uses rank constraints. |
| Scope honesty & novelty | `PROOF.md` lines 22–25; literature search (2009–2026) | Accurately distinguishes what is settled (Clique-LP on non-monotone $M_f$) from what remains open (general-$n$ asymptotic behavior of $\mathrm{LP}_{\mathrm{TH}}$ and $\mathrm{LP}_{\mathrm{rank}}$, and monotone $L_m(\mathbf{BRecMAJ}_3^h)$). Literature check across Ueno's TCS 2012, MFCS 2010 / IJFCS 2013, IEICE 2015, and IIS 2015 survey found no prior $O(n^2)$ barrier proof for Clique-LP. |

*(Also checked labeled vs. unlabeled monochromatic rectangles $(r, i)$ vs. $r$: merging or selecting one coordinate per $r$ yields identical values for $\mathrm{LP}_{\mathrm{KKN}}$, $\mathrm{LP}_{\mathrm{clique}}$, $\mathrm{LP}_{\mathrm{TH}}$, and $\mathrm{LP}_{\mathrm{rank}}$, and empty rectangle $\emptyset$ has no effect since $x_\emptyset = 0$ is optimal and imposes no nontrivial dual constraint.)*

---

## 2. Line-by-Line Mathematical Audit

### Lemma 1 (Universal Restriction $\mathrm{LP}_{\mathrm{clique}}(M_f) \le \mathrm{LP}_{\mathrm{clique}}(\mathrm{NEQ}_n)$) — **VALID**
- Constant functions ($X = \emptyset$ or $Y = \emptyset$): $M_f$ has empty cell set, $x \equiv 0$ is feasible with value $0 \le \mathrm{LP}_{\mathrm{clique}}(\mathrm{NEQ}_n)$.
- Non-constant functions ($X, Y \neq \emptyset$): $X \cap Y = \emptyset \implies X \times Y \subseteq \mathrm{NEQ}_n$ with identical cell label sets $\{i : x_i \neq y_i\}$.
- For any $R = A \times B \in \mathcal{R}(\mathrm{NEQ}_n)$ with $R \cap (X \times Y) \neq \emptyset$, $R \cap (X \times Y) = (A \cap X) \times (B \cap Y)$ is nonempty, combinatorial, and retains the same monochromatic coordinate $i$, so it lies in $\mathcal{R}(M_f)$.
- Merging fibers $x^{(f)}_r = \sum_{R \cap (X \times Y) = r} x_R$ preserves nonnegativity and exact cell cover $\sum_{r \ni c} x^{(f)}_r = \sum_{R \ni c} x_R = 1$ (since $R \mapsto R \cap (X \times Y)$ partitions $\{R : c \in R\}$ into disjoint fibers).
- **Clique embedding check:** For any clique $q \in \mathcal{Q}(M_f)$, its preimage $Q = \{R \in \mathcal{R}(\mathrm{NEQ}_n) : R \cap (X \times Y) \in q\}$ is pairwise intersecting: for distinct $R_1, R_2 \in Q$ with restrictions $r_1, r_2 \in q$, either $r_1 = r_2 \neq \emptyset \implies r_1 \subseteq R_1 \cap R_2$, or $r_1 \neq r_2 \implies \emptyset \neq r_1 \cap r_2 \subseteq R_1 \cap R_2$. Thus $Q \in \mathcal{Q}(\mathrm{NEQ}_n)$ and $\sum_{r \in q} x^{(f)}_r = \sum_{R \in Q} x_R \le 1$.
- Dropping rectangles disjoint from $X \times Y$ only decreases or preserves the nonnegative sum $\sum_R x_R$.

### Lemma 2 (Tree-Coherent Parity Partitions $\mathcal{F}(T)$) — **VALID**
- **Partition (Part 1):** Checked all four blocks in Case 3 ($I_1, I_2 \neq \emptyset$) for $(\langle I_1, x_1 \rangle, \langle I_1, y_1 \rangle) \in \{(0,1),(1,0),(0,0),(1,1)\}$: every sign and complement ($1 - \epsilon$) matches $\langle I_1, x_1 \rangle \oplus \langle I_2, x_2 \rangle = \epsilon$, $\langle I_1, y_1 \rangle \oplus \langle I_2, y_2 \rangle = 1 - \epsilon$. All factors $E_{I_j, a}(V_j)$ are nonempty since $I_j \neq \emptyset$, and every resulting rectangle is monochromatic in $\mathrm{NEQ}(V)$ (hence covers zero diagonal cells $(x,x)$).
- **Distinctness & decomposition (Part 2):**
  - $\mathcal{E}(U)$ has $2^{|U|+1} - 1$ pairwise distinct elements: $E_\emptyset(U)$ has row-set size $2^{|U|} > 2^{|U|-1}$ (valid for all $|U| \ge 1$, including $|U|=1$), and for nonempty $J, J'$, $\{z \oplus z' : z, z' \in H_{J, a}(U)\} = H_{J, 0}(U)$ (verified including $|U|=1$) whose $\mathbb{F}_2$-orthogonal complement is $\{0, J\}$, uniquely recovering $(J, a)$.
  - $\mathcal{F}_L(T) \cap \mathcal{F}_R(T) = \emptyset$: every $R_1 \boxtimes C_2 \in \mathcal{F}_L(T)$ contains a $V_2$-diagonal pair $(z_2, z_2)$, whereas every $C_1 \boxtimes R_2 \in \mathcal{F}_R(T)$ satisfies $x_2 \neq y_2$.
  - Verified both inclusions $\mathcal{F}(T) = \mathcal{F}_L(T) \sqcup \mathcal{F}_R(T)$, unique factor recovery via coordinate projection, and exact multiplicity $1$ across all nonempty $I \subseteq V$ and $\epsilon \in \{0,1\}$ (with $\epsilon = \epsilon_1 \oplus a_2$ in $\mathcal{F}_L$ and $\epsilon = a_1 \oplus \epsilon_2$ in $\mathcal{F}_R$).
  - Exact cardinality recurrence $|\mathcal{F}(T)| = (2^{n_2+1}-1)|\mathcal{F}(T_L)| + (2^{n_1+1}-1)|\mathcal{F}(T_R)|$.
- **Exact cover (Part 3):** For every $(x, y) \in \mathrm{NEQ}(V)$, $d = x \oplus y \neq 0$, so $\langle I, d \rangle = 1$ on exactly $2^{n-1}$ nonempty subsets $I \subseteq V$. Since $\mathcal{F}(T) = \bigsqcup_{\emptyset \neq I \subseteq V} \mathcal{P}_I(T)$ and each $\mathcal{P}_I(T)$ partitions $P_I(V)$, every cell $(x,y) \in \mathrm{NEQ}(V)$ belongs to exactly $2^{n-1}$ rectangles in $\mathcal{F}(T)$ (and diagonal cells belong to $0$), giving $\sum_{R \ni c} 2^{-(n-1)} = 1$.

### Lemma 3 (Tree-Coherent Clique Bound $|Q| \le 2^{n-1}$) — **VALID (Core Proof Verified)**
Every step of the structural induction on $T = (T_L, T_R)$ ($n_1, n_2 \ge 1$) was checked for loopholes:
- **Base case ($n = 1$):** $\mathcal{F}(T) = \{\{0\} \times \{1\}, \{1\} \times \{0\}\}$ are disjoint, so $|Q| \le 1 = 2^0$.
- **Claim 1 ($|Q_L| \le a_1 b_2$, $|Q_R| \le b_1 a_2$):** For any $R = R_1 \boxtimes C_2, \widetilde{R} = \widetilde{R}_1 \boxtimes \widetilde{C}_2 \in Q_L$, clique adjacency gives $(R_1 \cap \widetilde{R}_1) \boxtimes (C_2 \cap \widetilde{C}_2) \neq \emptyset$, so $R_1 \cap \widetilde{R}_1 \neq \emptyset$ and $C_2 \cap \widetilde{C}_2 \neq \emptyset$. Since $\mathcal{P}_{I_1}(T_L)$ is pairwise disjoint (Lemma 2(1)), the same $I_1$ forces $R_1 = \widetilde{R}_1$ (even for distinct $I_2, \widetilde{I}_2$); and since $E_{I_2,0}(V_2) \cap E_{I_2,1}(V_2) = \emptyset$, the same $I_2$ forces $C_2 = \widetilde{C}_2$. Thus $R_1 \boxtimes C_2 \mapsto (I_1, I_2)$ is injective from $Q_L$ into $\mathcal{A}_1 \times \mathcal{B}_2$.
- **Claim 2 ($a_1 \le 2^{n_1-1}$, $a_2 \le 2^{n_2-1}$):** Crucially, $Q_1 := \{R_1(I_1) : I_1 \in \mathcal{A}_1\} \subseteq \mathcal{F}(T_L)$ has cardinality $a_1$ (by pairwise disjointness of $\mathcal{P}_{I_1}(T_L)$ across $I_1$, Lemma 2(2)) and is itself a clique in $G(\mathrm{NEQ}(V_1))$ (for any $I_1, I'_1 \in \mathcal{A}_1$, their lifts $R_1(I_1) \boxtimes C_2, R_1(I'_1) \boxtimes \widetilde{C}_2 \in Q_L$ intersect, forcing $R_1(I_1) \cap R_1(I'_1) \neq \emptyset$). The induction hypothesis on $T_L$ (universally quantified over cliques of arbitrary size) directly yields $a_1 = |Q_1| \le 2^{n_1-1}$, and symmetrically $a_2 \le 2^{n_2-1}$. Therefore **both** factors $(2^{n_1-1} - a_1) \ge 0$ and $(2^{n_2-1} - a_2) \ge 0$ are unconditionally nonnegative.
- **Claim 3 ($\mathcal{A}_1 \cap \mathcal{B}_1 = \emptyset$, $\mathcal{A}_2 \cap \mathcal{B}_2 = \emptyset$):** Any $I_1 \in \mathcal{A}_1 \cap \mathcal{B}_1$ is nonempty and would give intersecting $R_1 \subseteq P_{I_1}(V_1)$ ($\langle I_1, x_1 \rangle \neq \langle I_1, y_1 \rangle$) and $E_{I_1, a'_1}(V_1)$ ($\langle I_1, x_1 \rangle = \langle I_1, y_1 \rangle$), impossible.
- **Claim 4 (Bilinear inequality):** Disjointness in $2^{V_j}$ (note $\emptyset$ may lie in $\mathcal{B}_j$) gives $b_1 \le 2^{n_1} - a_1$ and $b_2 \le 2^{n_2} - a_2$. With $a_1, a_2 \ge 0$,
  $$|Q| = |Q_L| + |Q_R| \le a_1(2^{n_2}-a_2) + (2^{n_1}-a_1)a_2 = 2^{n_1+n_2-1} - 2(2^{n_1-1}-a_1)(2^{n_2-1}-a_2) \le 2^{n-1},$$
  an exact algebraic identity that also holds when $Q_L = \emptyset$ or $Q_R = \emptyset$. For any clique $q \in \mathcal{Q}(\mathrm{NEQ}(V))$, $Q = q \cap \mathcal{F}(T)$ is a clique in $\mathcal{F}(T)$, so $\sum_{r \in q} x_r = |Q| \cdot 2^{-(n-1)} \le 1$.

### Lemma 4 & Theorem 1 (Weight Recurrence and Quadratic Barrier) — **VALID**
- Dividing the Lemma 2(2) recurrence by $2^{n-1} = 2^{n_1+n_2-1}$ gives $W(T) = (2 - 2^{-n_2}) W(T_L) + (2 - 2^{-n_1}) W(T_R)$ with $W(\text{leaf}) = 2$.
- Verified all exact small values $W(T_1) = 2$, $W(T_2) = 6$, $W(T_3) = \frac{25}{2}$, $W(T_4) = 21$, $W(T_5) = \frac{265}{8}$, $W(T_6) = \frac{375}{8}$, $W(T_7) = \frac{2035}{32}$.
- Strong induction for $W(T_n) \le \frac{3}{2} n^2 - \frac{1}{2}$ ($n \ge 4$): base cases $n \in \{4,5,6,7\}$ verified; for $n \ge 8$, $n_1, n_2 \ge 4$ and $n_1^2 + n_2^2 \le \frac{1}{2}(n^2 + 1)$, giving $W(T_n) < 2 W(T_{n_1}) + 2 W(T_{n_2}) \le 3(n_1^2 + n_2^2) - 2 \le \frac{3}{2} n^2 - \frac{1}{2}$. Combined with $W(T_2) = 6 = \frac{3}{2}\cdot 2^2$ and $W(T_3) = \frac{25}{2} < \frac{27}{2}$, this gives $W(T_n) \le \frac{3}{2} n^2 < 4n^2$ for all $n \ge 2$ and $W(T_1) = 2 < 4$.
- Power-of-two product formula $W(T_{2^k})/4^k = 2 \prod_{j=0}^{k-1} (1 - 2^{-(2^j+1)})$ verified algebraically; 50-digit decimal evaluation gives $1.2689913252\ldots \approx 1.268991$.

### Corollary 1 (Pinning & Integrality Gaps) — **VALID**
- **Part 1:** Verified $\mathrm{PARITY}_n$ KKN95 dual $w(x,y) = \frac{2n}{2^{n-1}} - \frac{n^2}{4^{n-1}}$ ($d_H=1$), $-\frac{n^2}{4^{n-1}}$ ($d_H \ge 3$): every monochromatic rectangle $A \times B$ on coordinate $i$ has at most $\min(|A|,|B|)$ distance-$1$ pairs (all of form $(x, x \oplus e_i)$), so $|A||B| \ge m_1^2$ and $\sum_{A \times B} w \le 1 - (1 - m_1 n / 2^{n-1})^2 \le 1$; total dual value is $2n^2 - n^2 = n^2$.
- **Part 2:** Exact identity $(J_N - I_N)(\frac{1}{N-1} J_N - I_N) = I_N$ for $N = 2^n \ge 2$ proves $\mathrm{rank}_{\mathbb{R}}(J_N - I_N) = 2^n \le C^D(\mathrm{NEQ}_n)$, giving ratio $\ge \frac{2^{n+1}}{3n^2}$.
- **Part 3:** Verified Aho–Ullman–Yannakakis halving protocol ($\mathrm{Row}(t, U) \cap \mathrm{Col}(t, U) = \{t\} \implies |\mathrm{Row}| + |\mathrm{Col}| \le |U| + 1$; checked both even and odd $|U|$ that failure of Alice's test forces $|\mathrm{Col}(t^*, U)| \le \lfloor(|U|+1)/2\rfloor$; $\lfloor(2^k+1)/2\rfloor = 2^{k-1}$ gives $\le \lceil \log_2 s \rceil$ rounds of $\le 1 + \lceil \log_2 s \rceil$ bits, hence $L(f) \le 2^{\lceil \log_2 s \rceil(1 + \lceil \log_2 s \rceil)}$). Verified Catalan/Shannon counting bound $2 + \sum_{\ell=1}^L \frac{1}{8}(16n)^\ell \le (16n)^L$ for $L \ge 1$ and the asymptotic deduction $C^D(M_f) \ge 2^{\sqrt{n} - O(1)}$ for a $1 - 2^{-2^{n-1}}$ fraction of $f$. *(See minor nit #2 below regarding $L_0 = 0$ at $n = 2, 3$.)*

### Section 5, Lemma 5, and Theorem 2 (Sharpness, $\mathrm{LP}_{\mathrm{TH}}$ at $n=3$, Rank-$3$ Violations) — **VALID**
- **Section 5.1 ($n=4$ non-coherent counterexample):** Verified via independent Bron–Kerbosch enumeration that all $180$ rectangles produced by the per-$I$ split trees are pairwise distinct (every rectangle has exact weight $\frac{1}{8}$), cover all $240$ cells of $\mathrm{NEQ}_4$ with exact weight $1$, and admit $128$ maximal cliques of size $9$ and weight $\frac{9}{8} > 1$.
- **Lemma 5:**
  - Part 1: Tensor product $w_0 = c \otimes v_0$, $w_r = u_r \otimes v_r$ makes $\{w_r\}$ pairwise orthogonal (each distinct pair is either adjacent, zeroing $\langle v_r, v_{r'} \rangle$, or non-adjacent, zeroing $\langle u_r, u_{r'} \rangle$); Bessel's inequality directly yields $\sum_r \langle c, u_r \rangle^2 x_r \le 1$. Completely self-contained and airtight.
  - Part 2: Extending any orthonormal representation $\{u_r\}$ of $G(M_f)$ by fresh mutually orthogonal unit vectors $e_R \perp E$ for rectangles missing $X \times Y$ produces a valid orthonormal representation $\{\widetilde{u}_R\}$ of $G(\mathrm{NEQ}_n)$ (distinct disjoint $R_1, R_2$ hitting $X \times Y$ have nonempty disjoint, hence distinct non-adjacent, restrictions $r_1, r_2$ in $G(M_f)$), giving $\mathrm{LP}_{\mathrm{TH}}(M_f) \le \mathrm{LP}_{\mathrm{TH}}(\mathrm{NEQ}_n)$.
- **Theorem 2:**
  - Parsed the $16 \times 16$ integer matrix $M$ directly out of `PROOF.md`'s LaTeX block and confirmed an exact $16 \times 16$ match with `M_int` in `verify.py`.
  - Independently verified the exact rational factorization $P Y P^T = L D L^T$ over $\mathbb{Q}$ (exact rank $7$, exact positive diagonal pivots $(1, \frac{3}{16}, \frac{1}{6}, \frac{5}{32}, \frac{3}{20}, \frac{1}{12}, \frac{1}{16})$) and confirmed via `numpy.linalg.eigvalsh` on both the $16 \times 16$ matrix $Y$ (`min eigval = -1.13e-16`, 7 positive eigenvalues) and the full $67 \times 67$ Gram matrix $Y_{66}$ indexed by $\{0\} \cup \mathrm{supp}(x^{\mathrm{sym}})$ (`min eigval = -1.07e-15`, rank $7$, zero on all intersecting rectangle pairs).
  - Independently verified via brute-force enumeration over all subsets that $\alpha(g_{13}) = 3 < \frac{13}{4}$ and $\alpha(g_{15}) = 3 < \frac{13}{4}$ (with $g_{15}$ weights $12 \times \frac{1}{4} + 3 \times \frac{1}{12} = \frac{13}{4}$).
  - Independently proved the parenthetical claim $C^D(\mathrm{NEQ}_3) = 14$ using symmetry-broken HiGHS MILP (all $11$ symmetry orbits of monochromatic rectangles of area $\ge 5$ are proven infeasible for $\sum x \le 13$, while $2 + 6 + 6 = 14$ is achieved).

---

## 3. Independent Mechanical & Adversarial Verification

1. **Official verifier run:**
   `.venv/bin/python -W error -u targets/ueno-0902.2146-clique-lp-formula/verify.py`
   → **`EXIT=0`**, printed `[Suite 0] AST_ZERO_FLOAT_AND_TRUEDIV_OK (pure stdlib verified)` through `[Suite 6] PASS` and `ALL_CHECKS_PASS`.
2. **Independent strict AST inspection of `verify.py`:** Confirmed zero `float`/`complex` constants or identifiers, zero `ast.Div` nodes, zero dynamic execution calls (`eval`, `exec`, `__import__`, `compile`), pure Python stdlib imports only.
3. **Independent box-product re-implementation of Section 4.1 & full-graph clique stress tests:**
   - Verified **all** ordered rooted full binary tree shapes for $n = 1$ (1 tree), $n = 2$ (1 tree), $n = 3$ (2 trees), and $n = 4$ (5 trees): exact full-graph $\omega(\mathcal{F}(T)) = 2^{n-1}$ in every case.
   - Verified **full rectangle intersection graphs** (not just pattern graphs!) for all 3 unlabeled binary tree topologies at $n = 5$:
     - balanced $T_5$ (`|F| = 530`): exact full-graph $\omega = 16$;
     - caterpillar $T_5$ (`|F| = 602`): exact full-graph $\omega = 16$;
     - 1–4 balanced $T_5$ (`|F| = 566`): exact full-graph $\omega = 16$.
   - Verified exact pattern-graph $\omega = 32 = 2^{6-1}$ on balanced $T_6$ ($n = 6$, 192 distinct patterns), which upper-bounds the full-graph clique number.
   - Verified all four Lemma 3 internal invariants ($|Q_L| \le a_1 b_2$, $|Q_R| \le b_1 a_2$, $a_1 \le 2^{n_1-1}$, $a_2 \le 2^{n_2-1}$, $\mathcal{A}_1 \cap \mathcal{B}_1 = \emptyset$, $\mathcal{A}_2 \cap \mathcal{B}_2 = \emptyset$) directly on all $104$ maximal cliques of $T_3$ and $500$ sampled maximal cliques of $T_4$.
4. **Independent exact LP/MILP spot checks via HiGHS (`scipy.optimize`):**
   - $\mathrm{NEQ}_1$: $\mathrm{LP}_{\mathrm{KKN}} = C^D = 2 = W(T_1)$.
   - $\mathrm{NEQ}_2$: $\mathrm{LP}_{\mathrm{KKN}} = \mathrm{LP}_{\mathrm{clique}} = C^D = 6 = W(T_2)$ (exact over all $32$ rectangles and $12$ maximal cliques).
   - $\mathrm{NEQ}_3$: $\mathrm{LP}_{\mathrm{KKN}} = \frac{32}{3} \approx 10.6667 \in [9, 12.5]$; $C^D(\mathrm{NEQ}_3) = 14$ (all $11$ symmetry orbits of area $\ge 5$ proven infeasible for $\le 13$).
   - Ueno's $\mathrm{MAJ}_3$ benchmark: both full $4 \times 4$ $M_{\mathrm{MAJ}_3}$ and $3 \times 3$ minterm/maxterm submatrix satisfy $\mathrm{LP}_{\mathrm{KKN}} = 4.5$, $\mathrm{LP}_{\mathrm{clique}} = 5.0$, while restricting $x^{\mathrm{sym}}$ gives weights $6.25$ and $6.0$ respectively ($\ge 5$, $\le 12.5$).

---

## 4. Non-Blocking Editorial Nits (For Optional Polish Only)

None of the following affect correctness, completeness, or the `PASS` verdict:

1. **Local variable shadowing (`PROOF.md`, line 203, Lemma 3 Claim 3):** $a_1 \in \{0, 1\}$ is reused as the parity bit in $E_{I_1, a_1}(V_1)$ after $a_1 := |\mathcal{A}_1|$ was fixed on line 191. Renaming the parity bit to $a'_1$ (matching line 182) avoids ambiguity.
2. **Small-$n$ index in Corollary 1(3) proof (`PROOF.md`, line 271):** The step invoking $(16n)^{L_0}$ for $L_0 = \lfloor 2^{n-1}/\log_2(16n) \rfloor$ uses the $L \ge 1$ bound from line 270, which requires $L_0 \ge 1$, i.e., $n \ge 4$ rather than $n \ge 2$ (at $n = 2, 3$, $L_0 = 0$, though the stated inequality still happens to hold numerically for all non-constant $f$ and the theorem itself is asymptotic in $n$).
3. **Internal scratch-note reference (`PROOF.md`, Theorem 2(2) parenthetical):** Mentions `notes/scout-1-probe.md` for $C^D(\mathrm{NEQ}_3) = 14$. Although we independently proved $C^D(\mathrm{NEQ}_3) = 14$ and the remark is unused in any proof, a standalone `PROOF.md` should avoid citing `notes/` files.
4. **Terminology ("non-monotone Boolean function"):** In §1, §2.1, Theorem 1, and Corollary 1(3), writing "Boolean function $f : \{0,1\}^n \to \{0,1\}$ (for the non-monotone communication matrix $M_f$)" is more precise than "non-monotone Boolean function $f$", since Lemma 1 and Theorem 1 apply equally to monotone Boolean functions (like $\mathrm{MAJ}_n$) when bounding their non-monotone De Morgan formula size $L(f)$.
5. **Two tiny typos in Section 6 (`PROOF.md`, Suite 1 & Suite 2 summaries):** "monotonicity" $\to$ "monochromaticity" (Suite 1 summary), and "`MAJ_3`" $\to$ "`MAJ_4`" / $\mathrm{TH}_3^4$ among the $n = 4$ benchmarks (Suite 2 summary, matching `tt_maj4` in `verify.py` line 429).

---

## 5. Final Verdict

**`PASS`** — The proof in `PROOF.md` and exact verifier `verify.py` establish Theorem 1, Corollary 1, and Theorem 2 rigorously, completely, and with full primary-source fidelity to Ueno (`arXiv:0902.2146v1`). No mathematical flaws or hidden assumptions were found despite exhaustive theoretical and computational adversarial testing.
