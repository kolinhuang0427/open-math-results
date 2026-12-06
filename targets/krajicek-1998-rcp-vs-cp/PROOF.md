# Cutting Planes Quasi-Polynomially Simulates Unrestricted Stabbing Planes and Tree-Like `R(CP)`

- **Target:** [`targets/krajicek-1998-rcp-vs-cp/TARGET.md`](TARGET.md)
- **Primary Sources:**
  - J. Krajíček, *"Discretely Ordered Modules as a First-Order Extension of the Cutting Planes Proof System"*, *J. Symbolic Logic* 63(4):1582–1596 (1998) (introduces `R(CP)` and `Tree-R(CP)`).
  - P. Beame, N. Fleming, R. Impagliazzo, A. Kolokolova, D. Pankratov, T. Pitassi, and R. Robere, *"Stabbing Planes"*, *ITCS* 2018 / `arXiv:1710.03219` / ECCC TR17-151 rev. 3 (2023) (establishes `SP` $\equiv_p$ `Tree-R(CP)` and poses Open Problem 5: extending the `CP` simulation of `SP*` to arbitrary coefficients).
  - N. Fleming, M. Göös, R. Impagliazzo, T. Pitassi, R. Robere, L.-Y. Tan, and A. Wigderson, *"On the Power and Limitations of Branch and Cut"*, *CCC* 2021 / `arXiv:2102.05019v2` / *Theory of Computing* (2026) (establishes `CP` $\equiv_p$ Facelike `SP` and simulates bounded-weight `SP*` in `CP` with size $s (c n)^{\log_2 s}$, leaving unrestricted `SP` open).
  - D. Dadush and S. Tiwari, *"On the Complexity of Branching Proofs"*, *CCC* 2020, Theorem 1 (bounds `SP` coefficient bit-lengths on $B_1^n(R)$).
  - M. Gläser and M. E. Pfetsch, *"Sub-Exponential Lower Bounds for Branch-and-Bound with General Disjunctions via Interpolation"*, *SODA* 2024 / `arXiv:2308.04320` (proves sub-exponential lower bounds for unrestricted `SP` via quasi-feasible monotone real interpolation).
  - M. Göös, S. Koroth, I. Mertz, and T. Pitassi, *"Automating Cutting Planes is NP-Hard"*, *FOCS* 2020 / `arXiv:2004.08037`.
- **Exact Verification Script:** [`verify.py`](verify.py) (pure Python stdlib, zero floating-point literals/calls, zero `ast.Div` `/` operators, zero `random`).

---

## 1. Main Results and Exact Scope

Fleming et al. (*CCC* 2021, `arXiv:2102.05019v2`, Theorem 1.2) showed that Cutting Planes (`CP`) quasi-polynomially simulates **bounded-weight** Stabbing Planes (`SP*`): an `SP` refutation of an $n$-variable CNF (or polytope in $[0, 1]^n$) with $s$ leaves and maximum query coefficient magnitude $c$ yields a `CP` refutation of size $s (c n)^{\log_2 s}$. Because this bound is **linear in the coefficient magnitude $c$**, it becomes exponential as soon as query weights are exponential ($c = 2^{\Theta(n)}$, i.e., linear bit-length), leaving open whether `CP` can efficiently (even quasi-polynomially) simulate **unrestricted (unbounded-weight) Stabbing Planes (`SP`, equivalently `Tree-R(CP)`)** (`arXiv:2102.05019v2` §1 & §5; `arXiv:1710.03219` rev. 3 Open Problem 5).

We resolve this unbounded-weight barrier unconditionally via a **Bit-Truncation Facelike Decomposition**: by peeling off the smaller subtree across $\ell = \lfloor \log_2 \max(c, 1) \rfloor + 1$ dyadic precision levels $\tilde{a}^{(t)} = \lfloor \tilde{a} / 2^t \rfloor$ using at most $k \le n$ facelike hyperplanes per bit, we replace the magnitude factor $c$ by its **bit-length $\ell = O(\log c)$**.

> **Theorem 1 (Constructive Bit-Truncation Facelike Decomposition on $[0, 1]^n$).**
> Let $n \ge 1$ and let $P = \{x \in \mathbb{R}^n \mid A x \le d\} \subseteq [0, 1]^n$ be an integer-infeasible rational polytope in the unit hypercube ($A \in \mathbb{Z}^{m \times n}, d \in \mathbb{Z}^m$; in particular, the standard linear encoding of any unsatisfiable CNF formula or any unsatisfiable 0/1 linear system with $0 \le x_i \le 1$ valid on $P$). Suppose $P$ has a Stabbing Planes (`SP`) refutation $T$ with $s \ge 1$ leaves, maximum query sparsity $k := \max(\{0\} \cup \{|\mathrm{supp}(a_u)| : u \text{ internal in } T\}) \le n$, and maximum query coefficient bit-length $\ell := \max(\{1\} \cup \{\lfloor \log_2 \|a_u\|_\infty \rfloor + 1 : u \text{ internal in } T,\; a_u \neq 0\})$. Set $B := \max(1,\; k(\ell + 1))$. Then $P$ admits a **Facelike Stabbing Planes** refutation $T'$ satisfying:
> 1. **Leaf count:**
>    $$|T'| \;\le\; s \cdot B^{\log_2 s} \;\le\; s \cdot \bigl(n(\ell + 1)\bigr)^{\log_2 s}.$$
> 2. **Zero coefficient blowup:** Every query vector of $T'$ is obtained by a coordinatewise bit-shift $\pm \lfloor |a_{u,i}| / 2^t \rfloor$ of a query vector of $T$ (or is a signed standard basis vector $\pm e_{i_0}$ when $|\mathrm{supp}(a_u)| = 1$), so $\max_{v \in T'} \|a'_v\|_\infty \le \max_{u \in T} \|a_u\|_\infty$.
> 3. **Constructive pure-integer certificates:** When the $2n$ box inequalities $0 \le x_i \le 1$ are axioms of $P$ and $T$ is a certified `SP` refutation (equipped with nonnegative integer Farkas certificates at its leaves), $T'$ is constructed explicitly with nonnegative integer conic certificates witnessing both the facelike condition at every internal node and LP-infeasibility at every leaf.

*Remark 1.1 (Integer Box $[0, R]^n$).* More generally, if $P \subseteq [0, R]^n$ for an integer $R \ge 1$, the identical bit-truncation construction with $L_t := \max(0, \lfloor \tilde{b}/2^t \rfloor - k R + 1)$ gives a Facelike `SP` refutation of leaf count at most $s \cdot \max(1, k R (\ell + 1))^{\log_2 s}$. For all CNFs and 0/1 polytopes, $R = 1$.

Combining Theorem 1 with a completely self-contained compilation from Facelike `SP` to Syntactic `CP` (via Schrijver's Lemma, Cook–Coullard–Turán fractional-part multiplier reduction, Carathéodory's Theorem, and Hadamard's determinant bound), together with Dadush–Tiwari's coefficient-bit-length theorem (`CCC` 2020, Theorem 1) and Beame et al.'s polynomial equivalence `SP` $\equiv_p$ `Tree-R(CP)` (`arXiv:1710.03219`), we obtain:

> **Theorem 2 (Quasi-Polynomial Simulation of Unrestricted `SP` and `Tree-R(CP)` by Syntactic `CP`).**
> Let $n \ge 1$ and let $P = \{x \in \mathbb{R}^n \mid A x \le d\} \subseteq [0, 1]^n$ be an unsatisfiable 0/1 rational polytope given by integer inequalities $A \in \mathbb{Z}^{m \times n}, d \in \mathbb{Z}^m$ (standard after clearing rational denominators) with input entries bounded in bit-length by $B_{\mathrm{in}} \ge 1$ (for a CNF formula on $n$ variables, $B_{\mathrm{in}} = O(\log(n + 1))$).
> 1. **Bit-size / bounded-bit-length simulation (fully self-contained):** If $P$ has an `SP` refutation $T$ with $s \ge 1$ leaves and query coefficient bit-length at most $\ell$ (note that $\ell \le \mathrm{bitsize}(T)$ automatically for every `SP` refutation), then $P$ admits a **Syntactic Cutting Planes (`CP`)** refutation with:
>    - at most $L \le s \cdot \max(1, n(\ell + 1))^{\log_2 s} - 1$ Chvátal–Gomory cuts (Pathlike `SP` steps);
>    - at most $2 n L + 2 n + 2$ derived syntactic `CP` lines (at most $3 n L + 3 n + 3$ total lines including axiom introductions), using positive integer scaling, addition, and integer division with rounding;
>    - maximum intermediate coefficient/RHS bit-length $O\bigl(n (L + 1) \log(n + 1) + n B_{\mathrm{in}}\bigr)$, and total Cook–Reckhow bit-size $\mathrm{poly}(L + 1, n, B_{\mathrm{in}}) = (n \cdot s \cdot \ell \cdot B_{\mathrm{in}})^{O(\log(s + 1))}$.
>    (Even under addition-only `CP` without primitive scalar multiplication, simulating scalar multiplications by binary doubling keeps the line count $O\bigl(n^2 (L + 1)^2 \log(n + 1) + n^2 (L + 1) B_{\mathrm{in}}\bigr)$ and total bit-size $\mathrm{poly}(L + 1, n, B_{\mathrm{in}})$.)
> 2. **Unrestricted leaf-count simulation (completely independent of weights in $T$):** For **any** `SP` refutation $T$ of $P \subseteq [0, 1]^n$ with $s \ge 1$ leaves and **arbitrary unbounded integer coefficients**, applying Dadush–Tiwari (*CCC* 2020, Theorem 1) yields an `SP` refutation of $P$ with $s_1 \le (4n + 5) s$ leaves and query bit-length $\ell_1 \le (n + 2)^2 \lceil \log_2(10 n^2) \rceil + 1 = O(n^2 \log(n + 1))$, whence Theorem 1 and Part 1 yield a Syntactic `CP` refutation of $P$ with at most
>    $$O(n) \cdot (4n + 5) s \cdot \bigl(O(n^3 \log(n + 1))\bigr)^{\log_2((4n+5) s)} \;=\; (n s)^{O(\log(n s + 1))}$$
>    lines and Cook–Reckhow bit-size $(n s B_{\mathrm{in}})^{O(\log(n s + 1))}$.
> 3. **Unrestricted `Tree-R(CP)`:** By Beame et al. (`arXiv:1710.03219`, Theorem 5.1 / `thm:SPEqualstRCP`), every `Tree-R(CP)` refutation of $P \subseteq [0, 1]^n$ of size $s$ (and bit-length $\ell$) converts directly to an `SP` refutation of leaf count $O(s)$ (with no increase in query bit-length $\ell$). Hence **Syntactic `CP` quasi-polynomially simulates unrestricted (unbounded-weight) `SP` and unrestricted `Tree-R(CP)`** on all unsatisfiable CNF formulas and all unsatisfiable 0/1 polytopes $P \subseteq [0, 1]^n$.

Theorem 2 immediately yields three structural corollaries:

> **Corollary 3 (Quasi-Polynomial Equivalence of `CP`, Unrestricted `SP`, `Tree-R(CP)`, and Split-Cut Proofs on $[0, 1]^n$, and Simulation of `L&P`).**
> On all unsatisfiable CNF formulas and all polynomial-bit-size unsatisfiable 0/1 polytopes $P \subseteq [0, 1]^n$:
> 1. Syntactic `CP`, unrestricted (unbounded-weight) `SP`, unrestricted `Tree-R(CP)`, and unrestricted Split-Cut / GMI / MIR cutting-plane refutations are **mutually quasi-polynomially equivalent** (in both proof length and Cook–Reckhow bit-size). In particular, no exponential (or super-quasipolynomial) separation can exist between any of these systems and `CP` on CNFs or 0/1 polytopes.
> 2. Furthermore, Syntactic `CP` (and hence each of the systems in Part 1) **quasi-polynomially simulates** unrestricted (arbitrary-weight) Lift-and-Project (`L&P`) cutting-plane refutations on $[0, 1]^n$ (in both proof length and Cook–Reckhow bit-size). *(No converse simulation of `CP` by `L&P` is claimed; whether `L&P` quasi-polynomially simulates `CP` on 0/1 polytopes or CNFs remains open.)*

> **Corollary 4 (Universal Lifting of All Super-Quasipolynomial `CP` Lower Bounds to Unrestricted `SP` & `Tree-R(CP)`).**
> For any family of unsatisfiable 0/1 polytopes (or CNF formulas) $P_n \subseteq [0, 1]^n$, if every Syntactic `CP` refutation of $P_n$ requires length at least $S(n)$, then every unrestricted `SP` (or `Tree-R(CP)`) refutation of $P_n$ requires leaf count $s$ satisfying $O(n^2 s) \cdot (O(n^3 \log n))^{\log_2((4n+5) s)} \ge S(n)$. In particular, every exponential `CP` lower bound $S(n) = 2^{\Omega(n^\alpha)}$ ($\alpha > 0$) automatically lifts to a $2^{\Omega(n^\alpha / \log n)}$ lower bound on unrestricted `SP` and `Tree-R(CP)`. Consequences include:
> 1. *Short, unified reproof and sharpening of Gläser–Pfetsch (*SODA* 2024, `arXiv:2308.04320`):* Lifting Pudlák's (*JSL* 1997) $2^{\Omega((r / \log r)^{1/3})}$ `CP` lower bound for Clique-Coloring ($n = \Theta(r^2)$ variables) and Hrubeš–Pudlák (*CCC* 2017) / Fleming–Pitassi–Pudlák–Robere (*FOCS* 2017) $2^{n^{\Omega(1)}}$ `CP` lower bounds for random $\Theta(\log n)$-CNFs immediately yields $2^{\Omega(r^{1/3} / \log^{4/3} r)} = 2^{\Omega(n^{1/6} / \log^{4/3} n)}$ and $2^{n^{\Omega(1)}}$ lower bounds for unrestricted `SP` and `Tree-R(CP)`.
> 2. *Unconditional exponential separation of Semantic `CP` from unrestricted `SP` and `Tree-R(CP)`:* Lifting Filmus–Hrubeš–Lauria (*STACS* 2016, Theorem 12 & Corollary 13) yields an unsatisfiable CNF $F(\mathrm{Clique}_r \land \mathrm{Color}_r)$ — and a single unsatisfiable polynomial-bit-length 0/1 linear equation $\sum_{i=1}^n a_i x_i = b$ — with $O(\mathrm{poly}(n))$-line Semantic `CP` refutations (even $1$ semantic step for the single equation) that requires size $2^{\Omega(r^{1/3} / \log^{4/3} r)}$ in unrestricted `SP` and `Tree-R(CP)`. (Unlike the complexity-theoretic `NP != coNP` argument, this separation is completely unconditional.)

> **Corollary 5 (Automating Unrestricted Stabbing Planes and `Tree-R(CP)` is $\mathbf{NP}$-Hard).**
> Combining Theorem 2 with Göös–Koroth–Mertz–Pitassi (*FOCS* 2020, Theorem 1), there is a constant $\varepsilon > 0$ such that approximating the minimum unrestricted `SP` (or `Tree-R(CP)`) refutation size (leaf count or bit-size) of an $N$-variate unsatisfiable CNF formula within a factor of $2^{N^\varepsilon}$ is $\mathbf{NP}$-hard. In particular, unrestricted `SP` and `Tree-R(CP)` are not automatable in polynomial time unless $\mathbf{P} = \mathbf{NP}$.

*(Notice that Göös–Koroth–Mertz–Pitassi's `CP` lower bound uses multi-party simplex-DAG lifting rather than two-party monotone circuits, so Gläser–Pfetsch's monotone interpolation theorem did not lift it to `SP`; Theorem 2 lifts it directly!)*

### Honest Scope Note (Relation to `TARGET.md` Questions 1 & 2)

- **Question 1 of [`TARGET.md`](TARGET.md):** Asked whether `CP` polynomially simulates unbounded-weight `Tree-R(CP)` (= `SP`), noting that `arXiv:2102.05019v2` only simulated bounded-weight `SP*` quasi-polynomially and conjectured a separation when weights are unbounded. Theorems 1–2 **completely eliminate the unbounded-weight barrier** of `arXiv:2102.05019v2` and `arXiv:1710.03219` Open Problem 5 by establishing a **quasi-polynomial simulation for all unrestricted `SP` and `Tree-R(CP)` proofs** on $[0, 1]^n$, ruling out any super-quasipolynomial or exponential separation. Whether the quasi-polynomial blowup $(n(\ell+1))^{\log_2 s}$ can be reduced to **polynomial** — which is already open even for bounded-weight `SP*` vs `CP` (`arXiv:2102.05019v2` §5) — remains open.
- **Question 2 of [`TARGET.md`](TARGET.md):** Asked for unconditional superpolynomial size lower bounds for unrestricted DAG-like `R(CP)` or unbounded-weight `SP` (= `Tree-R(CP)`). During our novelty verification, we found that the **unbounded-weight `SP` (= `Tree-R(CP)`)** lower-bound half was previously resolved by Gläser–Pfetsch (*SODA* 2024, `arXiv:2308.04320`, via quasi-feasible monotone real interpolation); our Corollary 4 gives a concise reproof, exponent sharpening, and universal extension to all `CP` lower bounds. Unconditional superpolynomial size lower bounds for **unrestricted DAG-like `R(CP)`** remain open.

---

## 2. Preliminaries: Cutting Planes, Stabbing Planes, and Facelike / Pathlike Subsystems

Throughout, we write integer linear inequalities over $x = (x_1, \dots, x_n) \in \mathbb{R}^n$ in the form
$$a \cdot x \;\le\; d, \qquad a \in \mathbb{Z}^n,\;\; d \in \mathbb{Z}.$$
(This is identical to the $\ge$ convention via $(-a) \cdot x \ge -d$, with integer floor rounding $\lfloor d/D \rfloor = -\lceil (-d)/D \rceil$.) The $2n$ unit-cube **box axioms** for $[0, 1]^n$ are $x_i \le 1$ and $-x_i \le 0$ ($i \in [n]$).

### 2.1. Syntactic Cutting Planes (`CP`)

Let $\mathcal{F} = \{a_1 \cdot x \le d_1, \dots, a_m \cdot x \le d_m\}$ be a system of integer linear inequalities defining $P = \{x \in \mathbb{R}^n : A x \le d\}$, with maximum input entry magnitude $M_0 := \max_{j \in [m]} \max(\|a_j\|_\infty, |d_j|, 1) \le 2^{B_{\mathrm{in}}}$. A **Syntactic Cutting Planes (`CP`) derivation** from $\mathcal{F}$ is a sequence of integer linear inequalities $L_1, \dots, L_r$ where each $L_t$ is either an axiom in $\mathcal{F}$ or derived from earlier lines by one of:
1. **Positive integer scaling:** from $a \cdot x \le d$ and $\alpha \in \mathbb{Z}_{\ge 1}$, derive $(\alpha a) \cdot x \le \alpha d$;
2. **Addition:** from $a \cdot x \le d$ and $a' \cdot x \le d'$, derive $(a + a') \cdot x \le d + d'$;
3. **Integer division with rounding:** from $a \cdot x \le d$ and $D \in \mathbb{Z}_{\ge 1}$ dividing every coordinate of $a$, derive $(a / D) \cdot x \le \lfloor d / D \rfloor$.

A `CP` **refutation** derives $0 \cdot x \le -1$. Its **length** is $r$ and its **Cook–Reckhow bit-size** is the total binary encoding length of all coefficients and right-hand sides appearing in $L_1, \dots, L_r$.

For any polytope $Q \subseteq \mathbb{R}^n$, an integer inequality $c \cdot x \le e$ ($c \in \mathbb{Z}^n, e \in \mathbb{Z}$) is a **Chvátal–Gomory (CG) cut** for $Q$ if $Q \cap \{x \in \mathbb{R}^n : c \cdot x \ge e + 1\} = \emptyset$ (when $Q$ is compact and nonempty, this is equivalent to $\max_{x \in Q} (c \cdot x) < e + 1$).

### 2.2. Stabbing Planes (`SP`), Certified `SP`, Facelike `SP`, and Pathlike `SP`

A **Stabbing Planes (`SP`) refutation** of $P = \{x \in \mathbb{R}^n : A x \le d\}$ is a finite rooted full binary tree $T$ such that:
- Each internal node $u$ of $T$ is associated with an integer split disjunction $(a_u \cdot x \le b_u,\; a_u \cdot x \ge b_u + 1)$ ($a_u \in \mathbb{Z}^n$, $b_u \in \mathbb{Z}$); its left outgoing edge is labeled with $a_u \cdot x \le b_u$ and its right outgoing edge is labeled with $(-a_u) \cdot x \le -(b_u + 1)$.
- For every node $v$ of $T$, let $\mathcal{P}_v$ be the system consisting of $\mathcal{F}$ together with all edge inequalities on the root-to-$v$ path, and let $P_v := \{x \in \mathbb{R}^n : x \text{ satisfies } \mathcal{P}_v\}$ be the associated polytope. For every leaf $w$ of $T$, $P_w = \emptyset$.

The **size** (leaf count) $|T|$ is the number of leaves of $T$ (since $T$ is a full binary tree, it has $|T| - 1$ internal nodes and $2|T| - 1$ total nodes). In a **certified `SP` refutation**, every leaf $w$ is equipped with a **Farkas certificate**: a nonnegative integer combination $\sum_{I \in \mathcal{P}_w} \lambda_I \cdot I$ ($\lambda_I \in \mathbb{Z}_{\ge 0}$) evaluating to $0 \cdot x \le -K$ for some integer $K \ge 1$.

Following Fleming et al. (`arXiv:2102.05019v2`, Definitions 3.1–3.2):
- An internal query $(a_u \cdot x \le b_u,\; a_u \cdot x \ge b_u + 1)$ at node $u$ (polytope $P_u$) is **facelike** if at least one of $P_u \cap \{a_u \cdot x \le b_u\}$ or $P_u \cap \{a_u \cdot x \ge b_u + 1\}$ is empty or a face of $P_u$. In particular, if $a_u \cdot x \ge b_u$ (i.e., $(-a_u) \cdot x \le -b_u$) is LP-valid on $P_u$, then $P_u \cap \{a_u \cdot x \le b_u\} = P_u \cap \{a_u \cdot x = b_u\}$ is either empty or a face of $P_u$ (and symmetrically if $a_u \cdot x \le b_u + 1$ is LP-valid on $P_u$). A **certified Facelike `SP` refutation** attaches to each internal node $u$ an explicit nonnegative integer conic combination of $\mathcal{P}_u$ deriving either $(-a_u) \cdot x \le -b_u$ or $a_u \cdot x \le b_u + 1$ (or stronger RHS).
- An internal query is **pathlike** if at least one of $P_u \cap \{a_u \cdot x \le b_u\}$ or $P_u \cap \{a_u \cdot x \ge b_u + 1\}$ is empty (so the non-empty child is obtained by adding a single CG cut). A Pathlike `SP` refutation of length $L$ is identically a sequence of $L$ CG cuts $P = P_0 \vdash P_1 \vdash \dots \vdash P_L = \emptyset$.

*Remark 2.1 (Monotonicity of Facelike `SP`).* If $T$ is a (certified) Facelike `SP` refutation of a polytope $Q_1$, and $Q_2 \subseteq Q_1$, then $T$ is also a valid Facelike `SP` refutation of $Q_2$: every inequality LP-valid on $Q_1 \cap \text{path}(u)$ remains LP-valid on $Q_2 \cap \text{path}(u) \subseteq Q_1 \cap \text{path}(u)$, and every empty leaf $Q_1 \cap \text{path}(w) = \emptyset$ satisfies $Q_2 \cap \text{path}(w) = \emptyset$. Moreover, if $Q_2$ is obtained by replacing a single defining inequality $I^*$ of $Q_1$ with inequalities from which $I^*$ (or a stronger inequality with the same LHS and smaller-or-equal RHS) follows via a nonnegative integer conic certificate $\mathcal{C}^*$, then substituting $\mathcal{C}^*$ for every occurrence of $I^*$ in all internal facelike certificates and leaf Farkas certificates of $T$ preserves every certificate validity with zero LP recomputation.

---

## 3. Proof of Theorem 1 (Bit-Truncation Facelike Decomposition)

We prove Theorem 1 by strong induction on the leaf count $s = |T| \ge 1$.

### 3.1. Base Case ($s = 1$)

If $s = 1$, $T$ consists of a single leaf witnessing $P = \emptyset$. Then $T' := T$ is vacuously a (certified) Facelike `SP` refutation of $P$ with $|T'| = 1 = 1 \cdot B^{\log_2 1}$ leaves and no internal queries.

### 3.2. Inductive Step ($s \ge 2$)

Let the root query of $T$ be $(a \cdot x \le b,\; a \cdot x \ge b + 1)$ ($a \in \mathbb{Z}^n, b \in \mathbb{Z}$), with left subtree $T_L$ refuting $P_L := P \cap \{a \cdot x \le b\}$ ($s_L = |T_L|$ leaves) and right subtree $T_R$ refuting $P_R := P \cap \{a \cdot x \ge b + 1\}$ ($s_R = |T_R|$ leaves), where $s_L + s_R = s$ and $s_L, s_R \ge 1$.

By negating $(a, b) \mapsto (-a, -b - 1)$ and swapping $T_L$ and $T_R$ if necessary (which preserves the support size $|\mathrm{supp}(a)|$ and coefficient magnitude $\|a\|_\infty$), we may assume without loss of generality that
$$s_L \;\le\; \frac{s}{2}, \qquad s_R \;=\; s - s_L \;<\; s.$$
Notice that $P_L \subseteq P \subseteq [0, 1]^n$ and $P_R \subseteq P \subseteq [0, 1]^n$. By the induction hypothesis applied to $(P_L, T_L)$ and $(P_R, T_R)$, there exist (certified) Facelike `SP` refutations $T'_L$ of $P_L$ and $T'_R$ of $P_R$ satisfying:
$$|T'_L| \;\le\; s_L \cdot B^{\log_2 s_L}, \qquad |T'_R| \;\le\; s_R \cdot B^{\log_2 s_R},$$
with all query vectors obtained as coordinatewise right-shifts of query vectors in $T_L, T_R$ (or unit vectors).

Let $S := \{i \in [n] : a_i \neq 0\}$ and $k_0 := |S| \le k$. Partition $S = I_+ \sqcup I_-$ where $I_+ := \{i \in S : a_i > 0\}$ and $I_- := \{i \in S : a_i < 0\}$. Define the nonnegative vector $\tilde{a} \in \mathbb{Z}_{\ge 0}^n$, the reflected coordinates $\tilde{x} \in [0, 1]^n$, and the shifted threshold $\tilde{b} \in \mathbb{Z}$ by:
$$\tilde{a}_i \;:=\; |a_i| \quad (i \in [n]), \qquad \tilde{x}_i \;:=\; \begin{cases} x_i & \text{if } a_i \ge 0, \\ 1 - x_i & \text{if } a_i < 0, \end{cases} \qquad \tilde{b} \;:=\; b + \sum_{i \in I_-} \tilde{a}_i.$$
Observe the exact affine identity on $\mathbb{R}^n$:
$$\tilde{a} \cdot \tilde{x} \;=\; \sum_{i \in I_+} a_i x_i + \sum_{i \in I_-} (-a_i)(1 - x_i) \;=\; a \cdot x + \sum_{i \in I_-} \tilde{a}_i.$$
Hence for every $x \in \mathbb{R}^n$:
$$a \cdot x \le b \;\Longleftrightarrow\; \tilde{a} \cdot \tilde{x} \le \tilde{b}, \qquad\text{and}\qquad a \cdot x \ge b + 1 \;\Longleftrightarrow\; \tilde{a} \cdot \tilde{x} \ge \tilde{b} + 1.$$
More generally, for any $c \in \mathbb{Z}_{\ge 0}^n$ supported on $S$ and any $j \in \mathbb{Z}$, the inequality $c \cdot \tilde{x} \le j$ translates directly to the integer linear inequality
$$\sum_{i \in I_+} c_i x_i - \sum_{i \in I_-} c_i x_i \;\le\; j - \sum_{i \in I_-} c_i,$$
whose integer negation is identically $c \cdot \tilde{x} \ge j + 1$. Moreover, on $[0, 1]^n$, the box inequalities $0 \le \tilde{x}_i \le 1$ are simply rearrangements of the box axioms $0 \le x_i \le 1$: specifically, $-\tilde{x}_i \le 0$ is $-x_i \le 0$ for $i \in I_+$ and $x_i \le 1$ for $i \in I_-$, while $\tilde{x}_i \le 1$ is $x_i \le 1$ for $i \in I_+$ and $-x_i \le 0$ for $i \in I_-$.

We now handle the boundary and small-sparsity cases first, and then the main dyadic bit-truncation construction.

#### Case A: Trivial Boundaries ($\tilde{b} < 0$ or $\tilde{b} \ge \sum_{i \in S} \tilde{a}_i$)
*(This includes $k_0 = 0$, i.e. $a = 0$, since $\sum_{i \in \emptyset} \tilde{a}_i = 0$.)*
- **If $\tilde{b} < 0$:** Summing $\sum_{i \in S} \tilde{a}_i (-\tilde{x}_i \le 0)$ yields $-\tilde{a} \cdot \tilde{x} \le 0$, i.e., $(-a) \cdot x \le \sum_{i \in I_-} \tilde{a}_i = \tilde{b} - b \le -(b + 1)$. Thus $P \subseteq P_R$ (with an explicit pure-integer conic certificate deriving $a \cdot x \ge b + 1$ from the box axioms). By Remark 2.1, substituting this certificate into $T'_R$ gives a certified Facelike `SP` refutation $T'$ of $P$ with $|T'| = |T'_R| \le s_R B^{\log_2 s_R} \le s B^{\log_2 s}$.
- **If $\tilde{b} \ge \sum_{i \in S} \tilde{a}_i$:** Summing $\sum_{i \in S} \tilde{a}_i (\tilde{x}_i \le 1)$ yields $\tilde{a} \cdot \tilde{x} \le \sum_{i \in S} \tilde{a}_i \le \tilde{b}$, i.e., $a \cdot x \le b$. Thus $P \subseteq P_L$, and substituting this certificate into $T'_L$ gives a certified Facelike `SP` refutation $T'$ of $P$ with $|T'| = |T'_L| \le s_L B^{\log_2 s_L} \le s B^{\log_2 s}$.

#### Case B: $k_0 = 1$ and $0 \le \tilde{b} < \tilde{a}_{i_0}$ (Single-Variable Split)
Suppose $S = \{i_0\}$ with $0 \le \tilde{b} < \tilde{a}_{i_0}$. Consider the single root query $(\tilde{x}_{i_0} \le 0,\; \tilde{x}_{i_0} \ge 1)$:
- **Facelike:** The box axiom $-\tilde{x}_{i_0} \le 0$ proves $\tilde{x}_{i_0} \ge 0$ on $P$, so the left child $P \cap \{\tilde{x}_{i_0} \le 0\}$ is empty or a face of $P$.
- **Left child containment:** Multiplying $\tilde{x}_{i_0} \le 0$ by $\tilde{a}_{i_0} \ge 1$ gives $\tilde{a}_{i_0} \tilde{x}_{i_0} \le 0 \le \tilde{b}$, i.e., $a \cdot x \le b$ (so $P \cap \{\tilde{x}_{i_0} \le 0\} \subseteq P_L$).
- **Right child containment:** Multiplying $-\tilde{x}_{i_0} \le -1$ by $\tilde{a}_{i_0} \ge 1$ gives $-\tilde{a}_{i_0} \tilde{x}_{i_0} \le -\tilde{a}_{i_0} \le -(\tilde{b} + 1)$, i.e., $a \cdot x \ge b + 1$ (so $P \cap \{\tilde{x}_{i_0} \ge 1\} \subseteq P_R$).

Attaching $T'_L$ (with $a \cdot x \le b$ substituted) on the left and $T'_R$ (with $a \cdot x \ge b + 1$ substituted) on the right yields a certified Facelike `SP` refutation $T'$ of $P$ with
$$|T'| \;=\; |T'_L| + |T'_R| \;\le\; s_L B^{\log_2 s_L} + s_R B^{\log_2 s_R} \;\le\; (s_L + s_R) B^{\log_2 s} \;=\; s \cdot B^{\log_2 s}.$$

#### Case C: $k_0 \ge 2$ and $0 \le \tilde{b} < \sum_{i \in S} \tilde{a}_i$ (Main Dyadic Bit-Truncation Construction)
Let $M := \lfloor \log_2(\max_{i \in S} \tilde{a}_i) \rfloor + 1$. Then $1 \le M \le \ell$, and $1 \le \tilde{a}_i \le 2^M - 1$ for every $i \in S$. Consequently,
$$0 \;\le\; \tilde{b} \;\le\; \sum_{i \in S} \tilde{a}_i - 1 \;\le\; k_0 (2^M - 1) - 1 \;<\; k_0 \cdot 2^M.$$
For every integer $t \in \{0, 1, \dots, M\}$, define the **bit-truncated vector** $\tilde{a}^{(t)} \in \mathbb{Z}_{\ge 0}^n$ and the **target lower bound** $L_t \in \mathbb{Z}_{\ge 0}$ by:
$$\tilde{a}^{(t)}_i \;:=\; \left\lfloor \frac{\tilde{a}_i}{2^t} \right\rfloor \quad (i \in [n]), \qquad\qquad L_t \;:=\; \max\!\left(0,\;\; \left\lfloor \frac{\tilde{b}}{2^t} \right\rfloor - k_0 + 1\right).$$
Observe that $\tilde{a}^{(M)} = 0 \in \mathbb{Z}^n$, $\tilde{a}^{(0)} = \tilde{a}$, and for every $t \in \{1, \dots, M\}$ and $i \in [n]$:
$$\tilde{a}^{(t-1)}_i \;=\; 2 \, \tilde{a}^{(t)}_i + r^{(t-1)}_i, \qquad\text{where } r^{(t-1)}_i \in \{0, 1\} \text{ (and } r^{(t-1)}_i = 0 \text{ for } i \notin S\text{)}. \tag{1}$$
Likewise, write $\tilde{a}_i = 2^{t-1} \tilde{a}^{(t-1)}_i + \rho^{(t-1)}_i$ where $\rho^{(t-1)}_i := \tilde{a}_i \bmod 2^{t-1} \in \{0, 1, \dots, 2^{t-1} - 1\}$ for $i \in S$ (and $\rho^{(t-1)}_i = 0$ for $i \notin S$).

We establish three elementary arithmetic properties of the sequence $(L_t)_{t=0}^M$:

**Claim 3.1 (Properties of $L_t$).**
1. *(Base at $t = M$):* $L_M = 0$.
2. *(Step gap at every bit $t \in \{1, \dots, M\}$):* $0 \le L_{t-1} - 2 L_t \le k_0$. Moreover, if $L_{t-1} > 0$, then $L_{t-1} - 2 L_t \ge 1$.
3. *(Final gap at $t = 0$):* $1 \le (\tilde{b} + 1) - L_0 \le k_0$.

*Proof of Claim 3.1.*
1. Since $\tilde{b} < k_0 \cdot 2^M$, we have $\lfloor \tilde{b} / 2^M \rfloor \le k_0 - 1$, so $\lfloor \tilde{b} / 2^M \rfloor - k_0 + 1 \le 0$ and thus $L_M = 0$.
2. Write $\lfloor \tilde{b} / 2^{t-1} \rfloor = 2 \lfloor \tilde{b} / 2^t \rfloor + \beta_{t-1}$ with $\beta_{t-1} \in \{0, 1\}$. We consider three exhaustive subcases:
   - If $L_{t-1} = 0$: then $\lfloor \tilde{b} / 2^{t-1} \rfloor \le k_0 - 1$, whence $\lfloor \tilde{b} / 2^t \rfloor \le \lfloor (k_0 - 1)/2 \rfloor \le k_0 - 1$, so $L_t = 0$ and $L_{t-1} - 2 L_t = 0 \in [0, k_0]$.
   - If $L_{t-1} > 0$ and $L_t = 0$: then $\lfloor \tilde{b} / 2^t \rfloor \le k_0 - 1$, so $\lfloor \tilde{b} / 2^{t-1} \rfloor \le 2(k_0 - 1) + 1 = 2 k_0 - 1$. Hence $1 \le L_{t-1} = \lfloor \tilde{b} / 2^{t-1} \rfloor - k_0 + 1 \le k_0$, giving $1 \le L_{t-1} - 2 L_t = L_{t-1} \le k_0$.
   - If $L_{t-1} > 0$ and $L_t > 0$: then
     $$L_{t-1} - 2 L_t \;=\; \left(\left\lfloor \frac{\tilde{b}}{2^{t-1}} \right\rfloor - k_0 + 1\right) - 2\left(\left\lfloor \frac{\tilde{b}}{2^t} \right\rfloor - k_0 + 1\right) \;=\; \beta_{t-1} + k_0 - 1 \;\in\; \{k_0 - 1, k_0\}.$$
     Since $k_0 \ge 2$, we have $1 \le k_0 - 1 \le L_{t-1} - 2 L_t \le k_0$.
3. Since $\tilde{b} \ge 0$, if $L_0 = 0$ then $\tilde{b} \le k_0 - 1$, so $1 \le \tilde{b} + 1 - L_0 = \tilde{b} + 1 \le k_0$; if $L_0 > 0$ then $L_0 = \tilde{b} - k_0 + 1$, so $(\tilde{b} + 1) - L_0 = k_0 \ge 2$. $\square$

We now construct a **right-leaning spine** of facelike `SP` queries starting from $Q_{\mathrm{cur}} := P$, maintaining the following **Stage Invariant** at the start of each stage $t \in \{M, M - 1, \dots, 0\}$:
- If $L_t = 0$: no inequality is needed beyond the box axioms.
- If $L_t > 0$: the most recently added right-branch edge on the spine is identically $\tilde{a}^{(t)} \cdot \tilde{x} \ge L_t$.

At $t = M$, $L_M = 0$ by Claim 3.1(1), so the invariant holds vacuously.

**Bit-Refinement Stages ($t = M, M - 1, \dots, 1$):**
For $j = 2 L_t,\; 2 L_t + 1,\; \dots,\; L_{t-1} - 1$ (by Claim 3.1(2), this loop executes $L_{t-1} - 2 L_t \in [0, k_0]$ iterations, and executes at least one iteration whenever $L_{t-1} > 0$):
- At the current spine node $Q$, make the query:
  $$q_{t, j} \;:=\; \Bigl(\tilde{a}^{(t-1)} \cdot \tilde{x} \;\le\; j,\;\;\;\; \tilde{a}^{(t-1)} \cdot \tilde{x} \;\ge\; j + 1\Bigr).$$
- **Exact Facelike Certificate (Left Face):** We certify that $\tilde{a}^{(t-1)} \cdot \tilde{x} \ge j$ holds on $Q$ (so the left child $Q \cap \{\tilde{a}^{(t-1)} \cdot \tilde{x} \le j\}$ is empty or a face of $Q$):
  - If $j > 2 L_t$: the immediately preceding right edge on the spine is $\tilde{a}^{(t-1)} \cdot \tilde{x} \ge j$ (multiplier $1$).
  - If $j = 2 L_t$ and $L_t = 0$ (so $j = 0$): summing $\sum_{i \in S} \tilde{a}^{(t-1)}_i (-\tilde{x}_i \le 0)$ gives $-\tilde{a}^{(t-1)} \cdot \tilde{x} \le 0 = -j$.
  - If $j = 2 L_t$ and $L_t > 0$: by the Stage Invariant, the previous right edge on the spine is $-\tilde{a}^{(t)} \cdot \tilde{x} \le -L_t$. By (1), combining $2(-\tilde{a}^{(t)} \cdot \tilde{x} \le -L_t) + \sum_{i \in S} r^{(t-1)}_i (-\tilde{x}_i \le 0)$ yields $-\tilde{a}^{(t-1)} \cdot \tilde{x} \le -2 L_t = -j$.
- **Exact Left-Child Containment in $P_L$:** Because the loop executes only when $L_{t-1} > 2 L_t \ge 0$, we have $L_{t-1} = \lfloor \tilde{b} / 2^{t-1} \rfloor - k_0 + 1$ and $j \le L_{t-1} - 1 = \lfloor \tilde{b} / 2^{t-1} \rfloor - k_0$. Combining $2^{t-1}$ times the left-edge inequality $\tilde{a}^{(t-1)} \cdot \tilde{x} \le j$ with $\sum_{i \in S} \rho^{(t-1)}_i (\tilde{x}_i \le 1)$ yields the exact LHS $\tilde{a} \cdot \tilde{x}$ and RHS:
  $$2^{t-1} j + \sum_{i \in S} \rho^{(t-1)}_i \;\le\; 2^{t-1}\left(\left\lfloor \frac{\tilde{b}}{2^{t-1}} \right\rfloor - k_0\right) + (2^{t-1} - 1) k_0 \;=\; 2^{t-1} \left\lfloor \frac{\tilde{b}}{2^{t-1}} \right\rfloor - k_0 \;\le\; \tilde{b} - k_0 \;<\; \tilde{b}.$$
  Translating back to $x$-coordinates gives $a \cdot x \le b - k_0 < b$. Therefore $Q \cap \{\tilde{a}^{(t-1)} \cdot \tilde{x} \le j\} \subseteq P_L$, and by Remark 2.1 we attach a copy of $T'_L$ (with $a \cdot x \le b$ replaced by this explicit pure-integer conic certificate) to the left child of $q_{t, j}$.
- Advance to the right child $Q \leftarrow Q \cap \{\tilde{a}^{(t-1)} \cdot \tilde{x} \ge j + 1\}$.

At the end of stage $t$, if $L_{t-1} > 0$, Claim 3.1(2) ensures the loop ran at least once and ended at $j = L_{t-1} - 1$, so the last right edge is identically $\tilde{a}^{(t-1)} \cdot \tilde{x} \ge L_{t-1}$, preserving the Stage Invariant for $t - 1$.

**Final Stage ($t = 0$, where $\tilde{a}^{(0)} = \tilde{a}$):**
For $j = L_0,\; L_0 + 1,\; \dots,\; \tilde{b}$ (by Claim 3.1(3), this executes $(\tilde{b} + 1) - L_0 \in [1, k_0]$ iterations):
- Query $q_{0, j} := (\tilde{a} \cdot \tilde{x} \le j,\; \tilde{a} \cdot \tilde{x} \ge j + 1)$.
- **Facelike certificate:** If $j > L_0$ or $L_0 > 0$, the immediately preceding right edge on the spine is $\tilde{a} \cdot \tilde{x} \ge j$ (by the Stage Invariant at $t = 0$); if $j = L_0 = 0$, $\sum_{i \in S} \tilde{a}_i (-\tilde{x}_i \le 0)$ proves $\tilde{a} \cdot \tilde{x} \ge 0$.
- **Left-child containment:** Since $j \le \tilde{b}$, the left edge $\tilde{a} \cdot \tilde{x} \le j$ directly implies $\tilde{a} \cdot \tilde{x} \le \tilde{b}$, i.e., $a \cdot x \le b$ (with multiplier $1$). Attach $T'_L$ (with $a \cdot x \le b$ substituted by the left edge) to the left child.
- Advance to the right child $Q \leftarrow Q \cap \{\tilde{a} \cdot \tilde{x} \ge j + 1\}$.

After the final iteration $j = \tilde{b}$, the bottom-most right edge is identically $\tilde{a} \cdot \tilde{x} \ge \tilde{b} + 1$, i.e., $a \cdot x \ge b + 1$. Thus the bottom-most right polytope is contained in $P_R$, and we attach **one single copy** of $T'_R$ there (using its existing certificates unchanged).

### 3.3. Leaf-Count Recurrence and Coefficient Bound

In Case C, the total number of spine queries is
$$K \;=\; \sum_{t=1}^{M} (L_{t-1} - 2 L_t) + (\tilde{b} + 1 - L_0) \;\le\; M k_0 + k_0 \;=\; k_0 (M + 1) \;\le\; k(\ell + 1) \;=\; B.$$
Each of the $K$ spine nodes attaches a copy of $T'_L$ to its left child, and the bottom-most right child attaches one copy of $T'_R$. Hence the leaf count of the resulting Facelike `SP` refutation $T'$ satisfies:
$$|T'| \;=\; K \cdot |T'_L| + |T'_R| \;\le\; B \cdot s_L B^{\log_2 s_L} + s_R B^{\log_2 s_R}.$$
Since $s_L \le s / 2$ implies $\log_2 s_L \le \log_2 s - 1$, and $s_R < s$ implies $\log_2 s_R < \log_2 s$ (with $B \ge 1$), we obtain:
$$|T'| \;\le\; s_L \cdot B^{1 + (\log_2 s - 1)} + s_R \cdot B^{\log_2 s} \;=\; (s_L + s_R) B^{\log_2 s} \;=\; s \cdot B^{\log_2 s}.$$
Finally, every spine query vector has coordinates $\pm \lfloor |a_i| / 2^{t-1} \rfloor$ with $|\pm \lfloor |a_i| / 2^{t-1} \rfloor| \le |a_i|$, establishing zero coefficient blowup and completing the proof of Theorem 1. $\square$

---

## 4. Proof of Theorem 2 (Self-Contained Compilation to Syntactic `CP` and Unrestricted Simulation)

To prove Theorem 2 completely self-containedly — establishing **both** line count and Cook–Reckhow bit-size bounds — we prove three concise lemmas converting any Facelike `SP` refutation of $P \subseteq [0, 1]^n$ into a Syntactic `CP` refutation.

### Lemma 4.1 (Schrijver's Face-Lifting Lemma, 1980)
Let $P = \{x \in \mathbb{R}^n : A x \le d\} \subseteq \mathbb{R}^n$ be a compact rational polytope ($A \in \mathbb{Z}^{m \times n}, d \in \mathbb{Z}^m$), let $a_0 \in \mathbb{Z}^n, b_0 \in \mathbb{Z}$ be such that $a_0 \cdot x \ge b_0$ is valid on $P$, and let $F := P \cap \{a_0 \cdot x \le b_0\} = P \cap \{a_0 \cdot x = b_0\}$ be nonempty. Suppose $c \cdot x \le e$ ($c \in \mathbb{Z}^n, e \in \mathbb{Z}$) is a Chvátal–Gomory cut for $F$, i.e., $\max_{x \in F} (c \cdot x) < e + 1$. Then there exists $z_0 \in \mathbb{Z}_{\ge 0}$ such that
$$(c - z_0 a_0) \cdot x \;\le\; e - z_0 b_0$$
is a Chvátal–Gomory cut for $P$, and $P \cap \{(c - z_0 a_0) \cdot x \le e - z_0 b_0\} \cap \{a_0 \cdot x \le b_0\} \subseteq F \cap \{c \cdot x \le e\}$.

**Proof.**
Since $F = \{x : A x \le d,\; a_0 \cdot x \le b_0\}$ is nonempty and compact with $\max_{x \in F}(c \cdot x) < e + 1$, LP strong duality yields $y \in \mathbb{R}_{\ge 0}^m$ and $\lambda \in \mathbb{R}_{\ge 0}$ such that
$$y^\top A + \lambda a_0 \;=\; c, \qquad y^\top d + \lambda b_0 \;<\; e + 1.$$
Similarly, since $(-a_0) \cdot x \le -b_0$ is valid on $P \neq \emptyset$, LP strong duality yields $w \in \mathbb{R}_{\ge 0}^m$ such that $w^\top A = -a_0$ and $w^\top d \le -b_0$. Set $z_0 := \lceil \lambda \rceil \in \mathbb{Z}_{\ge 0}$ and $\delta := z_0 - \lambda \in [0, 1)$, and let $\tilde{y} := y + \delta w \in \mathbb{R}_{\ge 0}^m$. Then:
$$\tilde{y}^\top A \;=\; (c - \lambda a_0) - (z_0 - \lambda) a_0 \;=\; c - z_0 a_0 \;\in\; \mathbb{Z}^n,$$
$$\tilde{y}^\top d \;\le\; y^\top d - (z_0 - \lambda) b_0 \;=\; (y^\top d + \lambda b_0) - z_0 b_0 \;<\; (e - z_0 b_0) + 1.$$
Hence $(c - z_0 a_0) \cdot x \le e - z_0 b_0$ is a CG cut for $P$. Finally, for any $x \in F$ satisfying $(c - z_0 a_0) \cdot x \le e - z_0 b_0$, adding $z_0 (a_0 \cdot x \le b_0)$ (using $z_0 \ge 0$) gives $c \cdot x \le e$. $\square$

### Lemma 4.2 (Facelike `SP` to Pathlike `SP`, cf. Fleming et al. 2021 Lemma 3.5)
Let $P \subseteq \mathbb{R}^n$ be a compact rational polytope admitting a Facelike `SP` refutation $T'$ with $s' \ge 1$ leaves. Then $P$ admits a Pathlike `SP` refutation (sequence of CG cuts $P = P_0 \vdash P_1 \vdash \dots \vdash P_L = \emptyset$) of length $L \le s' - 1$.

**Proof.**
We induct on $s' \ge 1$. For $s' = 1$, $P = \emptyset$ and $L = 0 = s' - 1$. For $s' \ge 2$, if $P = \emptyset$ take $L = 0$; otherwise $P \neq \emptyset$. Let the root query of $T'$ be $(a_0 \cdot x \le b_0,\; a_0 \cdot x \ge b_0 + 1)$ with left subtree $T'_L$ ($s'_L$ leaves) and right subtree $T'_R$ ($s'_R$ leaves, $s'_L + s'_R = s'$). Because the root query is facelike on $P \neq \emptyset$, at least one of $P \cap \{a_0 \cdot x \le b_0\}$ and $P \cap \{a_0 \cdot x \ge b_0 + 1\}$ is empty or a face of $P$. If one of these two children equals the improper face $P$ itself, then the complementary halfspace child is empty (as $\{a_0 \cdot x \le b_0\} \cap \{a_0 \cdot x \ge b_0 + 1\} = \emptyset$). Hence, by negating $(a_0, b_0) \mapsto (-a_0, -b_0 - 1)$ if needed, we may assume that $F := P \cap \{a_0 \cdot x \le b_0\}$ is either empty or a **proper** face of $P$. In either case, $a_0 \cdot x \ge b_0$ is valid on $P$: if $F = \emptyset$ then $a_0 \cdot x > b_0$ on all of $P$, while if $F \subsetneq P$ is a nonempty proper face and some $x_1 \in P$ satisfied $a_0 \cdot x_1 < b_0$, then picking $x_2 \in P \setminus F$ (so $a_0 \cdot x_2 > b_0$) would place a point $x_0 = \theta x_1 + (1 - \theta) x_2 \in P$ ($0 < \theta < 1$) on the hyperplane $a_0 \cdot x_0 = b_0$ — hence $x_0 \in F$ — contradicting the face property of $F$ since $x_2 \notin F$.

- If $F = \emptyset$: then $a_0 \cdot x \ge b_0 + 1$ is a single CG cut for $P$, giving $P_1 := P \cap \{a_0 \cdot x \ge b_0 + 1\}$. By the induction hypothesis on $(P_1, T'_R)$, $P_1$ is refuted in at most $s'_R - 1$ CG cuts, for a total of at most $1 + (s'_R - 1) = s'_R \le s' - 1$ CG cuts.
- If $F \neq \emptyset$: by the induction hypothesis on $(F, T'_L)$, there is a sequence of $t \le s'_L - 1$ CG cuts $F = F_0 \vdash F_1 \vdash \dots \vdash F_t = \emptyset$. Starting from $P_0 := P$, apply Lemma 4.1 iteratively for $r = 1, \dots, t$: as long as $P_{r-1} \cap \{a_0 \cdot x \le b_0\} \neq \emptyset$, since $P_{r-1} \cap \{a_0 \cdot x \le b_0\} \subseteq F_{r-1}$ and $a_0 \cdot x \ge b_0$ remains valid on $P_{r-1} \subseteq P$, the $r$-th CG cut of $F_{r-1}$ lifts to a single CG cut of $P_{r-1}$ giving $P_{r-1} \vdash P_r$ with $P_r \cap \{a_0 \cdot x \le b_0\} \subseteq F_r$. After at most $t \le s'_L - 1$ CG cuts, we reach $P_{t'} \subseteq P$ ($t' \le t$) with $P_{t'} \cap \{a_0 \cdot x \le b_0\} = \emptyset$. Applying one CG cut $a_0 \cdot x \ge b_0 + 1$ produces $P_{t'+1} := P_{t'} \cap \{a_0 \cdot x \ge b_0 + 1\} \subseteq P \cap \{a_0 \cdot x \ge b_0 + 1\}$. Finally, by the induction hypothesis on $(P \cap \{a_0 \cdot x \ge b_0 + 1\},\; T'_R)$ and monotonicity of CG cuts under polytope inclusion, $P_{t'+1}$ is refuted in at most $s'_R - 1$ CG cuts. The total number of CG cuts is at most
  $$t' + 1 + (s'_R - 1) \;\le\; (s'_L - 1) + 1 + (s'_R - 1) \;=\; s'_L + s'_R - 1 \;=\; s' - 1. \qquad \square$$

### Lemma 4.3 (Pathlike `SP` to Syntactic `CP` with Polynomial Bit-Size)
Let $n \ge 1$ and let $P = \{x \in \mathbb{R}^n : A x \le d\} \subseteq \mathbb{R}^n$ be a compact rational polytope defined by integer inequalities $A \in \mathbb{Z}^{m \times n}, d \in \mathbb{Z}^m$ with maximum entry magnitude $M_0 \le 2^{B_{\mathrm{in}}}$ ($B_{\mathrm{in}} \ge 1$). If $P$ admits a sequence of $L \ge 0$ CG cuts $P = P_0 \vdash P_1 \vdash \dots \vdash P_L = \emptyset$, then $P$ admits a **Syntactic `CP` refutation** with:
1. at most $2 n L + 2 n + 2$ derived lines (and at most $3 n L + 3 n + 3$ total lines including axiom introductions), using scaling, addition, and division;
2. maximum coefficient/RHS bit-length $O\bigl(n (L + 1) \log(n + 1) + n B_{\mathrm{in}}\bigr)$ and total Cook–Reckhow bit-size $O\bigl(n^3 (L + 1)^2 \log(n + 1) + n^3 (L + 1) B_{\mathrm{in}}\bigr) = \mathrm{poly}(L + 1, n, B_{\mathrm{in}})$.
3. Under addition-only `CP` (simulating scaling by binary doubling), at most $O\bigl(n^2 (L + 1)^2 \log(n + 1) + n^2 (L + 1) B_{\mathrm{in}}\bigr)$ lines and total bit-size $\mathrm{poly}(L + 1, n, B_{\mathrm{in}})$.

**Proof.**
Write $P_i = P_{i-1} \cap \{c_i \cdot x \le e_i\}$ for $i = 1, \dots, L$. We inductively maintain a list $H_i$ of derived integer inequalities defining a polytope $Q_i \subseteq P_i$, starting from $H_0 := \{A x \le d\}$ ($Q_0 = P_0$), with maximum coefficient/RHS magnitude $M_i := \max_{(a, b) \in H_i} \max(\|a\|_\infty, |b|, 1)$ satisfying $M_i \le (n + 1)^i M_0$.

At step $i \in \{1, \dots, L\}$, if $Q_{i-1} = \emptyset$, stop early with $i_* := i - 1$. Otherwise $Q_{i-1}$ is nonempty and compact, and since $Q_{i-1} \subseteq P_{i-1}$, we have $\max_{x \in Q_{i-1}} (c_i \cdot x) < e_i + 1$. The dual LP $\min \{b_{H_{i-1}}^\top \lambda : A_{H_{i-1}}^\top \lambda = c_i,\; \lambda \ge 0\}$ is feasible and bounded below over the pointed domain $\mathbb{R}_{\ge 0}^{|H_{i-1}|}$, so it attains its minimum at an extreme point (basic feasible solution) $\lambda^* \ge 0$. Its support $S_i := \{j : \lambda^*_j > 0\}$ has size $r := |S_i| \le n$, and the vectors $\{a_j : j \in S_i\}$ are linearly independent.

Apply **fractional-part reduction** (Cook–Coullard–Turán 1987): write $\lambda^*_j = \lfloor \lambda^*_j \rfloor + \{\lambda^*_j\}$ with $\{\lambda^*_j\} \in [0, 1)$, and set
$$c'_i \;:=\; \sum_{j \in S_i} \{\lambda^*_j\} a_j \;=\; c_i - \sum_{j \in S_i} \lfloor \lambda^*_j \rfloor a_j \;\in\; \mathbb{Z}^n, \qquad e''_i \;:=\; \left\lfloor \sum_{j \in S_i} \{\lambda^*_j\} d_j \right\rfloor \;\in\; \mathbb{Z}.$$
Observe:
1. *(Dominance):* Since $\sum_{j \in S_i} \lambda^*_j d_j < e_i + 1$, we have $\sum_{j \in S_i} \{\lambda^*_j\} d_j < (e_i - \sum_{j \in S_i} \lfloor \lambda^*_j \rfloor d_j) + 1$, so $e''_i \le e_i - \sum_{j \in S_i} \lfloor \lambda^*_j \rfloor d_j$. For every $x \in Q_{i-1} \cap \{c'_i \cdot x \le e''_i\}$, adding $\sum_{j \in S_i} \lfloor \lambda^*_j \rfloor (a_j \cdot x \le d_j)$ yields $c_i \cdot x \le e_i$. Thus $Q_i := Q_{i-1} \cap \{c'_i \cdot x \le e''_i\} \subseteq P_{i-1} \cap \{c_i \cdot x \le e_i\} = P_i$. In particular, if $\{\lambda^*_j\} = 0$ for all $j \in S_i$ (which includes $S_i = \emptyset$), then $c'_i = 0$ and $e''_i = 0$, so $c_i \cdot x \le e_i$ is already LP-valid on $Q_{i-1}$; we simply set $H_i := H_{i-1}$ and $Q_i := Q_{i-1} \subseteq P_i$ using $0$ new `CP` lines.
2. *(Entry magnitude bound):* Otherwise, let $S'_i := \{j \in S_i : \{\lambda^*_j\} > 0\}$ ($1 \le |S'_i| \le r \le n$). Since $0 < \{\lambda^*_j\} < 1$ on $S'_i$,
   $$\|c'_i\|_\infty \;\le\; \sum_{j \in S'_i} \|a_j\|_\infty \;\le\; n M_{i-1}, \qquad |e''_i| \;\le\; \sum_{j \in S'_i} |d_j| + 1 \;\le\; n M_{i-1} + 1 \;\le\; (n + 1) M_{i-1},$$
   so $M_i \le (n + 1) M_{i-1} \le (n + 1)^i M_0$.
3. *(Cramer / Hadamard denominator bound):* Because $\{a_j : j \in S'_i\}$ are linearly independent, the $|S'_i| \times n$ integer matrix $A_{S'_i}$ contains an invertible $|S'_i| \times |S'_i|$ submatrix $B_i$ with entries bounded by $M_{i-1}$. By Cramer's rule applied to $B_i^\top \mu = (c'_i)|_{\text{cols}}$, the unique solution $\mu = (\{\lambda^*_j\})_{j \in S'_i}$ satisfies $D_i \{\lambda^*_j\} \in \{1, \dots, D_i - 1\}$ for the positive integer $D_i := |\det(B_i)|$ (note $D_i \ge 2$ since $0 < \{\lambda^*_j\} < 1$), and Hadamard's inequality gives
   $$D_i \;=\; |\det(B_i)| \;\le\; \bigl(\sqrt{|S'_i|} \, M_{i-1}\bigr)^{|S'_i|} \;\le\; \bigl(\sqrt{n} \, M_{i-1}\bigr)^n.$$
   Forming $\sum_{j \in S'_i} (D_i \{\lambda^*_j\}) (a_j \cdot x \le d_j)$ in at most $2 |S'_i| - 1 \le 2 n - 1$ derived `CP` steps (scaling + additions, introducing at most $|S'_i| \le n$ axioms) and dividing by $D_i$ derives $c'_i \cdot x \le \lfloor \sum_{j \in S'_i} \{\lambda^*_j\} d_j \rfloor = e''_i$ in at most $2 n$ derived `CP` lines, with intermediate coefficients bounded by $n D_i M_{i-1} \le n (\sqrt{n} M_L)^n M_L$.

When the loop finishes (either early at $Q_{i_*} = \emptyset$ or at $i_* = L$ where $Q_L \subseteq P_L = \emptyset$), the system $H_{i_*}$ is LP-infeasible. The dual LP $\min \{b_{H_{i_*}}^\top \lambda : A_{H_{i_*}}^\top \lambda = 0,\; \sum \lambda_j = 1,\; \lambda \ge 0\}$ attains a negative minimum at an extreme point $\lambda^* \ge 0$ whose support $S_*$ has size $1 \le |S_*| \le n + 1$ with linearly independent rows $\{(a_j, 1) : j \in S_*\} \subseteq \mathbb{Z}^{n+1}$. Applying Cramer's rule and Hadamard's inequality to a nonsingular $|S_*| \times |S_*|$ submatrix $B_*$ (entries bounded by $M_L$) yields $D_* := |\det(B_*)| \le (\sqrt{n + 1} \, M_L)^{n + 1}$ and positive integers $u_j := D_* \lambda^*_j \le D_*$ such that $\sum_{j \in S_*} u_j a_j = 0$ and $\sum_{j \in S_*} u_j d_j = -K$ for some integer $K \ge 1$. Forming this conic combination in at most $2 n + 1$ derived `CP` lines (introducing at most $n + 1$ axioms) and dividing by $K$ (if $K \ge 2$) derives $0 \cdot x \le -1$.

Counting lines and bits:
- Total `CP` lines: at most $2 n L + 2 n + 2$ derived lines (and at most $3 n L + 3 n + 3$ total lines including axiom introductions), i.e., $O(n(L + 1))$ lines.
- Since $M_L \le (n + 1)^L M_0 \le (n + 1)^L 2^{B_{\mathrm{in}}}$, every intermediate integer in the entire derivation (including the final Farkas bound $D_* \le (\sqrt{n + 1} \, M_L)^{n + 1}$ at $L = 0$) has bit-length at most
  $$O\bigl((n + 1) \log(\sqrt{n + 1} \, M_L)\bigr) \;=\; O\bigl(n (L + 1) \log(n + 1) + n B_{\mathrm{in}}\bigr).$$
- Each line stores $n + 1$ integers, so the total Cook–Reckhow bit-size is $O\bigl(n (L + 1) \cdot n \cdot (n (L + 1) \log(n + 1) + n B_{\mathrm{in}})\bigr) = O\bigl(n^3 (L + 1)^2 \log(n + 1) + n^3 (L + 1) B_{\mathrm{in}}\bigr)$.
- Under addition-only `CP`, replacing each scalar multiplication by $\alpha < D_i$ (or $\le D_*$) with binary doubling uses at most $2 \lfloor \log_2 \alpha \rfloor = O\bigl(n (L + 1) \log(n + 1) + n B_{\mathrm{in}}\bigr)$ additions per active premise, giving $O\bigl(n^2 (L + 1)^2 \log(n + 1) + n^2 (L + 1) B_{\mathrm{in}}\bigr)$ lines and still $\mathrm{poly}(L + 1, n, B_{\mathrm{in}})$ total bit-size. $\square$

### Proof of Theorem 2
1. **Part 1:** Immediate from Theorem 1 (yielding a Facelike `SP` refutation with $s' \le s \cdot \max(1, n(\ell + 1))^{\log_2 s}$ leaves), Lemma 4.2 (yielding $L \le s' - 1$ CG cuts), and Lemma 4.3 (yielding the Syntactic `CP` refutation with line count $\le 2 n L + 2 n + 2$ and bit-size $\mathrm{poly}(L + 1, n, B_{\mathrm{in}})$). Note that if $T$ has Cook–Reckhow bit-size $S$, then $s \le S$ and $\ell \le S$, so $L + 1 \le S (n(S + 1))^{\log_2 S}$ and total `CP` bit-size is $(n S B_{\mathrm{in}})^{O(\log(S + 1))}$ with zero external dependencies.
2. **Part 2:** Let $T$ be any `SP` refutation of $P \subseteq [0, 1]^n$ with $s \ge 1$ leaves and arbitrary unbounded coefficients. Since $P \subseteq [0, 1]^n \subseteq B_1^n(n) := \{x \in \mathbb{R}^n : \|x\|_1 \le n\}$, Dadush–Tiwari (*CCC* 2020, Theorem 1; quoted verbatim in Gläser–Pfetsch `arXiv:2308.04320`, Theorem 1) produces an `SP` refutation $T_1$ of $P$ with $s_1 \le (4 n + 5) s$ leaves and all query vectors satisfying $\|a_u\|_\infty \le (10 n^2)^{(n+2)^2}$, hence query bit-length $\ell_1 \le (n + 2)^2 \lceil \log_2(10 n^2) \rceil + 1 = O(n^2 \log(n + 1))$. Applying Part 1 to $T_1$ yields a Syntactic `CP` refutation of $P$ with at most
   $$2 n \cdot s_1 \cdot \bigl(n(\ell_1 + 1)\bigr)^{\log_2 s_1} + 2 n + 2 \;=\; O(n^2 s) \cdot \bigl(O(n^3 \log(n + 1))\bigr)^{\log_2((4n+5) s)}$$
   lines and Cook–Reckhow bit-size $(n s B_{\mathrm{in}})^{O(\log(n s + 1))}$.
3. **Part 3:** By Beame et al. (`arXiv:1710.03219`, §5.1 / Theorem `thm:SPEqualstRCP`), any `Tree-R(CP)` refutation of $P$ with $s$ lines converts by structural induction into an `SP` refutation of $P$ with $O(s)$ leaves using only inequalities appearing in the `Tree-R(CP)` proof (hence the same bit-length bound $\ell$). Applying Parts 1 and 2 completes the proof. $\square$

---

## 5. Proofs of Corollaries 3, 4, and 5

### Proof of Corollary 3
1. **Mutual quasi-polynomial equivalence of `CP`, unrestricted `SP`, `Tree-R(CP)`, and Split-Cut / GMI / MIR:**
   - Beame et al. (*ITCS* 2018; `arXiv:1710.03219` rev. 3, `CPSimulation.tex` and `SPEqualstRCP.tex`) proved that `SP` polynomially simulates `CP` (`CP` $\le_p$ `SP`) and is polynomially equivalent to `Tree-R(CP)` (`SP` $\equiv_p$ `Tree-R(CP)`, with polynomial input size $m$ for `SP` $\to$ `Tree-R(CP)`), preserving polynomial Cook–Reckhow bit-size as well as proof length (and in the `CP` $\to$ `SP` direction, every `CP` cut is also directly a Split-Cut / GMI / MIR cut).
   - Basu–Conforti–Di Summa–Jiang (`arXiv:2011.05474v4`, Theorem 1.8; also Beame et al. `arXiv:1710.03219` §4.3) proved that `SP` polynomially simulates Split-Cut, Gomory-Mixed-Integer (GMI), and Mixed-Integer-Rounding (MIR) cutting-plane refutations (in proof length, and clearing rational denominators if needed preserves polynomial bit-size; moreover, Theorem 2(2) via Dadush–Tiwari already collapses arbitrary coefficient bit-lengths back to polynomial bit-size before compiling to `CP`).
   - Conversely, Theorem 2(2)–(3) proves that Syntactic `CP` quasi-polynomially simulates unrestricted `SP` (and hence unrestricted `Tree-R(CP)`, Split-Cut, GMI, and MIR) on every polynomial-bit-size unsatisfiable 0/1 polytope $P \subseteq [0, 1]^n$ in both proof length and Cook–Reckhow bit-size. Together, these simulations establish mutual quasi-polynomial equivalence of `CP`, unrestricted `SP`, unrestricted `Tree-R(CP)`, Split-Cut, GMI, and MIR in both length and bit-size.
2. **One-way quasi-polynomial simulation of Lift-and-Project (`L&P`):** Every Lift-and-Project cut (Balas–Ceria–Cornuéjols 1993) is a split cut on an elementary variable disjunction $(x_i \le 0,\; x_i \ge 1)$, so `L&P` $\le_p$ Split-Cut $\le_p$ `SP` (preserving polynomial length and bit-size). Composing with Theorem 2(2) yields $\mathrm{L\&P} \le_{\mathrm{qp}} \mathrm{CP}$ in both proof length and Cook–Reckhow bit-size (and hence simulation by all systems in Part 1). Note that Chvátal–Gomory cuts are not a special case of `L&P` cuts, so no converse simulation $\mathrm{CP} \le_{\mathrm{qp}} \mathrm{L\&P}$ is established here. $\square$

### Proof of Corollary 4
Suppose $P_n \subseteq [0, 1]^n$ has a `CP` line-count lower bound $S(n) = 2^{\Omega(n^\alpha)}$ ($\alpha > 0$) and admits an unrestricted `SP` refutation with $s$ leaves. By Theorem 2(2),
$$C_1 n^2 s \cdot \bigl(C_2 n^3 \log n\bigr)^{\log_2((4n+5) s)} \;\ge\; S(n) \;=\; 2^{\Omega(n^\alpha)}$$
for universal constants $C_1, C_2 > 0$. Taking base-2 logarithms gives $O(\log n) \cdot \log_2((4n+5) s) \ge \Omega(n^\alpha)$, hence $\log_2 s \ge \Omega(n^\alpha / \log n)$ and $s \ge 2^{\Omega(n^\alpha / \log n)}$.
1. For Clique-Coloring on $r$ vertices ($n = \Theta(r^2)$ variables), Pudlák (*JSL* 1997) proved $S(n) \ge 2^{\Omega((r/\log r)^{1/3})}$, giving $s \ge 2^{\Omega(r^{1/3} / \log^{4/3} r)} = 2^{\Omega(n^{1/6} / \log^{4/3} n)}$. For random $\Theta(\log n)$-CNFs, Hrubeš–Pudlák (*CCC* 2017) and Fleming–Pitassi–Pudlák–Robere (*FOCS* 2017) proved $S(n) \ge 2^{n^{\Omega(1)}}$ with high probability, giving $s \ge 2^{n^{\Omega(1)}}$ with high probability.
2. For Filmus–Hrubeš–Lauria's (*STACS* 2016, Theorem 12 & Corollary 13) CNF $F(\mathrm{Clique}_r \land \mathrm{Color}_r)$ and single polynomial-bit-length equation $\sum_{i=1}^n a_i x_i = b$ ($n = \mathrm{poly}(r)$), they proved $S(n) \ge 2^{\Omega((r/\log r)^{1/3})}$ for Syntactic `CP` while giving an $O(\mathrm{poly}(r))$-line (respectively $1$-step) Semantic `CP` refutation. Applying Theorem 2(2) gives $s \ge 2^{\Omega(r^{1/3} / \log^{4/3} r)}$ for unrestricted `SP` and `Tree-R(CP)`. $\square$

### Proof of Corollary 5
By Göös–Koroth–Mertz–Pitassi (*FOCS* 2020, `arXiv:2004.08037`, Theorem 1), there is a polynomial-time algorithm $\mathcal{A}$ mapping an $m$-variate 3-CNF $\varphi$ to an unsatisfiable CNF $\mathcal{A}(\varphi)$ on $N = m^{O(1)}$ variables such that:
- if $\varphi$ is satisfiable, $\mathcal{A}(\varphi)$ has a `CP` (in fact Resolution) refutation of length $m^{O(1)}$, and therefore an `SP` (and `Tree-R(CP)`) refutation of leaf count and bit-size $m^{O(1)} \le N^{c_0}$ (by Beame et al. *ITCS* 2018);
- if $\varphi$ is unsatisfiable, every `CP` refutation of $\mathcal{A}(\varphi)$ has length at least $2^{m^{\delta}}$ for a constant $\delta > 0$. By Corollary 4 (Theorem 2(2)), every unrestricted `SP` (and `Tree-R(CP)`) refutation of $\mathcal{A}(\varphi)$ requires leaf count (hence also bit-size) at least $2^{\Omega(m^{\delta} / \log m)} = 2^{\Omega(N^{\varepsilon_0})}$ for a constant $\varepsilon_0 > 0$.

Thus distinguishing `SP`-size $\le N^{c_0}$ from `SP`-size $\ge 2^{\Omega(N^{\varepsilon_0})}$ solves 3-SAT in polynomial time, so approximating the minimum `SP` (or `Tree-R(CP)`) proof size within $2^{N^\varepsilon}$ (for any $0 < \varepsilon < \varepsilon_0$) is $\mathbf{NP}$-hard. In particular, any polynomial-time automating algorithm for unrestricted `SP` or `Tree-R(CP)` would decide 3-SAT in polynomial time (by running with a $\mathrm{poly}(N)$ cutoff and checking whether a valid `SP` / `Tree-R(CP)` refutation is output), implying $\mathbf{P} = \mathbf{NP}$. $\square$

---

## 6. Exact Computational Verification Summary

[`verify.py`](verify.py) implements the constructive Bit-Truncation Compiler of Theorem 1 and the exact Schrijver + fractional-part reduction Syntactic `CP` compiler of Lemmas 4.1–4.3 in pure Python stdlib (zero floats, zero `ast.Div` `/`, zero `random`), and independently checks in pure integer arithmetic:
1. **Suite 0 (AST Hygiene):** Verified zero float literals/identifiers, zero `ast.Div`, zero `random` imports.
2. **Suite 1 (Multi-level non-facelike exponential-weight cube shells & Tseitin($K_4$)):** Verified constructive compilation of non-facelike `SP` proofs (with mixed-sign $12$-bit, $40$-bit, and $100$-bit weights) into Certified Facelike `SP` (checking every internal facelike conic certificate and every leaf Farkas certificate in pure integer arithmetic, and confirming zero coefficient increase and $|T'| \le s \cdot (k(\ell+1))^{\log_2 s}$) AND full compilation into Syntactic `CP` (verifying every line's pure-integer axiom/conic-combination/exact-division rule ending in $0 \cdot x \le -1$).
3. **Suite 2 (Genuine split-dependent $12$-bit, $60$-bit, $200$-bit, $500$-bit, and $1000$-bit non-facelike `SP` proofs):** On unsatisfiable 0/1 polytopes where every single leaf Farkas certificate strictly uses the huge root split $(a \cdot x \le b,\; a \cdot x \ge b + 1)$ (where Fleming et al.'s bound exceeds $2^{2000}$ at $1000$ bits!), verified Certified Facelike `SP` up to $1000$-bit weights and full line-by-line Syntactic `CP` up to $200$-bit weights.
4. **Suite 3 (Sparsity $k \in \{0, 1, 2, 3, 4\}$, $[0, R]^n$ box extension $R \in \{1, 3, 7\}$, and all boundary/degenerate cases):** Verified Claim 3.1 exact gap inequalities, $k = 1$ single-query branch, $k = 2$ non-empty-loop invariant, swapped smaller right subtree, and all boundary cases ($\tilde{b} < 0$, $\tilde{b} = 0$, $\tilde{b} = \sum \tilde{a}_i - 1$, $\tilde{b} = \sum \tilde{a}_i$, $\tilde{b} > \sum \tilde{a}_i$, $a = 0$, negative-only $a$).
