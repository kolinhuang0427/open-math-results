# Negative Resolution of Beame–Pitassi–Segerlind's Automatizability and Separation-Oracle Conjectures for Semantic $\mathrm{LS}_k$ ($\mathrm{Th}(k)$) under LWE

**Target:** `targets/beame-segerlind-tr05-053-semantic-lsk-oracle`  
**Primary Source:** Paul Beame, Toniann Pitassi, and Nathan Segerlind, *"Lower bounds for Lovász-Schrijver systems and beyond, using multiparty communication complexity"*, ECCC Report No. 53 (May 3, 2005), §1 (pp. 1–3), §2.2 (pp. 3–5), and §5 *"Discussion"* (p. 19, lines 1021–1028); conference version *ICALP 2005*, LNCS 3580, pp. 1176–1188 (`doi:10.1007/11523468_95`); journal version *SIAM Journal on Computing* **37**(3):845–869 (2007) (`doi:10.1137/060654645`).  
**Status & Label:** Conditional proof under standard Decision-LWE (Regev, *JACM* 56(6), 2009), with all finite-parameter algebraic constructions, 3-CNF encodings, syntactic tree-like $\mathrm{CP}$ (Chvátal rank 2) and tree-like $\mathrm{CP}_2 \subseteq \mathrm{Th}(2)$ (total rank 3) refutations, and Leftover Hash Lemma identities mechanically checked by an independent pure-stdlib exact-arithmetic verifier (`verify.py`).

---

## 1. Exact Problem Statement and Overview of Results

### 1.1 Verbatim Problem Statement

In ECCC `TR05-053` §5 (*"Discussion"*, p. 19, lines 1022–1028), Beame, Pitassi, and Segerlind pose two open questions:

> *"There are a couple of interesting open problems related to our work beyond the natural problem of the communication complexity of $\mathrm{DISJ}_k$. First, does semantic $\mathrm{LS}_k$ have a separation oracle, as $\mathrm{LS}$ does? This is closely related to whether or not $\mathrm{LS}_k$ is automatizable and we conjecture that the answer to both questions is negative. Secondly, is it possible to extend our lower bounds to other tautologies that would imply inapproximability results for polynomial-time $\mathrm{LS}_k$-based algorithms? (For example, if we could prove superpolynomial lower bounds for tree-like $\mathrm{LS}_k$ proofs of random 3CNF formulas, this would imply inapproximability results for $\mathrm{LS}_k$-based linear programming algorithms for MaxSAT [5].)"*

This proof settles **the first open problem and both halves of its negative conjecture** (automatizability and separation oracles for semantic $\mathrm{LS}_k = \mathrm{Th}(k)$) **conditionally under the standard Learning with Errors (Decision-LWE) assumption** against classical or quantum polynomial-size circuits. The second open problem (random 3-CNF lower bounds for tree-like semantic $\mathrm{LS}_k$) is **not** addressed here and remains open for semantic $\mathrm{Th}(k)$ (while Pitassi and Segerlind, *STOC 2009* / *SICOMP* **41**(1):128–159, 2012, `doi:10.1137/100816833`, resolved it for syntactic tree-like $\mathrm{LS}_+$).

### 1.2 Summary of Main Theorems

Let $\mathrm{CP}$ denote syntactic Cutting Planes (`TR05-053` §2.2, p. 3, lines 130–135), let $\mathrm{Th}(k)$ denote semantic $\mathrm{LS}_k$ (`TR05-053` §2.2, pp. 4–5, lines 185–205), and let $\mathrm{CP}_2$ denote **degree-2 syntactic Cutting Planes** (Definition 2.2 below: a Cook–Reckhow syntactic proof system over multilinear degree-$\le 2$ integer inequalities combining nonnegative integer linear combinations, syntactic Lovász–Schrijver lifts of degree-$\le 1$ inequalities, and degree-$\le 2$ Chvátal–Gomory division). Every tree-like $\mathrm{CP}$ refutation is a tree-like $\mathrm{Th}(1)$ refutation, and every tree-like $\mathrm{CP}_2$ refutation is a tree-like semantic $\mathrm{Th}(k)$ (= semantic $\mathrm{LS}_k$) refutation for every $k \ge 2$.

- **Theorem 1 (Tree-like $\mathrm{CP}$ Regev Refutations and Non-Weak-Automatability of $\mathrm{tree\text{-}CP}$, $\mathrm{CP}$, and $\mathrm{Th}(k)$ under LWE).**  
  For every $n \ge 2$ with prime modulus $q \in [100n^3, 200n^3)$, $m = (n+1)\lceil \log_2 q \rceil + 2n = \Theta(n \log n)$, and $B = n$, there is a deterministic polynomial-time map sending any Regev public-key ciphertext $z = (A, u, c_1, c_2)$ to a 3-CNF $\alpha_z(x)$ of $O(n^2 \log^2 n)$ variables and clauses such that:
  1. If $z$ is an encryption of $0$ ($z \sim \mathcal{D}_0$), then $\alpha_z(x)$ is satisfiable.
  2. If $z$ is an encryption of $1$ ($z \sim \mathcal{D}_1$) whose LWE error vector satisfies $\|e^*\|_\infty \le B$ (probability $\ge 1 - 2m e^{-\pi n/16}$), then $\alpha_z(x)$ admits a **strictly tree-like syntactic Cutting Planes ($\mathrm{CP}$) refutation** of $O(n^2 \log^2 n)$ lines, bit-size $O(n^3 \log^4 n)$, **Chvátal rank $2$**, depth $O(\log n)$, and integer coefficients bounded by $O(n^7 \log n)$ ($O(\log n)$ bits).

  Consequently, assuming Decision-LWE$(n, m, q, \bar{\Psi}_\alpha)$ (with $\alpha q = 3\sqrt{n}$, reducing from worst-case $\tilde{O}(n^{7/2})$-$\mathrm{GapSVP}$ and $\mathrm{SIVP}$ by Regev [Reg09, Theorem 1.1]) is hard for $\mathsf{P}/\mathsf{poly}$ (resp. $\mathsf{BQP}/\mathsf{poly}$):
  - **(Corollary 1.1)** The canonical disjoint $\mathsf{NP}$ pair $(\mathrm{SAT}^*, \mathrm{REF}_{\mathrm{tree\text{-}CP}})$ is inseparable by $\mathsf{P}/\mathsf{poly}$ (resp. $\mathsf{BQP}/\mathsf{poly}$).
  - **(Corollary 1.2)** **No** Cook–Reckhow proof system simulating tree-like $\mathrm{CP}$ — in particular `tree-CP`, `CP`, `CP_2`, `LS + CP`, $\mathrm{CP}_k$, and every Cook–Reckhow subsystem of semantic $\mathrm{Th}(k)$ ($k \ge 1$) simulating `tree-CP` — is **weakly automatable** by classical, randomized, or quantum polynomial-time algorithms (or non-uniform circuits). Since `CP` admits feasible interpolation [Pud97, Kra97], this separates feasible interpolation from weak automatability for `tree-CP` and `CP` under LWE.
  - **(Corollary 1.3)** By Pudlák [Pud03] and Atserias–Bonet [AB04], no proof system with feasible interpolation (including `CP`, syntactic `LS`/`LS_+`, and Resolution) has uniform polynomial-size proofs of the reflection principle of `tree-CP`.

- **Theorem 2 (Failure of Classical and Quantum Non-Uniform Feasible Interpolation for Tree-like $\mathrm{CP}_2$ and Semantic $\mathrm{Th}(k)$, $k \ge 2$, under LWE).**  
  For every $n \ge 2$, there is an explicit, unconditionally unsatisfiable **split 3-CNF**
  $$\Phi_n(x, y, z) \;=\; A_n(x, z) \;\wedge\; B_n(y, z)$$
  of $O(n^2 \log^3 n)$ variables and clauses, where $x, y, z$ are pairwise disjoint and **all** of $z = (A, u, c_1, c_2)$ are shared propositional variables, such that:
  1. For every valid Regev encryption of $0$, $A_n(x, z)$ is satisfiable; for every valid Regev encryption of $1$ with $\|e^*\|_\infty \le B$, $B_n(y, z)$ is satisfiable.
  2. $\Phi_n(x, y, z)$ admits an explicit, uniformly constructible, **strictly tree-like syntactic $\mathrm{CP}_2$ refutation** (hence a tree-like semantic $\mathrm{Th}(k)$ = $\mathrm{LS}_k$ refutation for **every $k \ge 2$**) of $O(n^2 \log^3 n)$ lines, polynomial bit-size $O(n^4 \log^7 n)$, **total rank $3$** (one Chvátal–Gomory round, one Lovász–Schrijver lift round, and one final degree-2 Chvátal–Gomory division by $q$), depth $O(\log n)$, and polynomially bounded integer coefficients ($O(\log n)$ bits).

  Consequently (**Corollary 2.1**), under Decision-LWE against $\mathsf{P}/\mathsf{poly}$ (resp. $\mathsf{BQP}/\mathsf{poly}$), **tree-like $\mathrm{CP}_2$** — and therefore $\mathrm{CP}_2$, tree-like semantic $\mathrm{Th}(k)$, and DAG-like semantic $\mathrm{Th}(k)$ for **every $k \ge 2$** (as well as $\mathsf{TC}^0$-Frege, Frege, and Extended Frege) — **does not admit classical, randomized, or quantum (even non-uniform) feasible interpolation**. The core technical ingredient is an elementary **6-line syntactic tree-like Lovász–Schrijver associativity lemma** (Lemma 4.2) deriving $ps = rq$ in degree $2$ from $p = r \wedge a$ (in $A_n$) and $q = a \wedge s$ (in $B_n$).

- **Theorem 3 (Negative Resolution of the Semantic $\mathrm{LS}_k$ Separation-Oracle Question).**  
  We classify all natural formalizations of the semantic $\mathrm{LS}_k$ separation-oracle question in `TR05-053` §5 (Section 7.1) and prove the non-trivial polyhedral consequence of Theorem 1 (Section 7.2): for **any** sound rational polytope tightening operator $\mathcal{O}$ on $[0,1]^N$ preserving polynomial facet complexity with $\mathrm{conv}(P \cap \{0,1\}^N) \subseteq \mathcal{O}(P) \subseteq \mathrm{CG}(P)$ (including Chvátal–Gomory closure $\mathrm{CG}$, split closure, degree-$k$ Chvátal closure, and any rank-1 semantic $\mathrm{LS}_k$ closure containing $\mathrm{CG}$), deciding non-emptiness of $\mathcal{O}^2(P(\alpha_z))$ on 3-CNF polytopes $P(\alpha_z)$ (under the promise that either $P \cap \{0,1\}^N \neq \emptyset$ or $\mathrm{CG}^2(P) = \emptyset$) — and deciding non-emptiness of $\mathcal{O}(Q_z)$ on explicit $O(n \log n)$-variable low-weight polytopes $Q_z$ (under the promise that either $Q_z \cap \{0,1\}^{N_0} \neq \emptyset$ or $\mathrm{CG}^1(Q_z) = \emptyset$) — is Decision-LWE-hard. By Grötschel–Lovász–Schrijver [GLS88, Theorem 6.4.9], **no such operator $\mathcal{O}$ admits a polynomial-time deterministic (or low-error randomized/quantum, with per-query error $\le 1/(3T)$ across $T = \mathrm{poly}(n)$ adaptive queries) strong separation oracle** analogous to Lovász–Schrijver [LS91, Theorem 1.4] for $N(P)$, unless Decision-LWE is broken.

### 1.3 Positioning Against Prior and Concurrent Literature

- **Feasible interpolation and weak automatability:** Krajíček–Pudlák [KP98], Bonet–Pitassi–Raz [BPR00], and Bonet–Domingo–Gavaldà–Maciel–Pitassi [BDG+04] ruled out feasible interpolation and weak automatability for Extended Frege, $\mathsf{TC}^0$-Frege, and $\mathsf{AC}^0$-Frege under factoring / Diffie–Hellman. Arteche–Carenini–Gray [ACG24] (*CCC 2024*, `arXiv:2402.10351v2`) ruled out quantum feasible interpolation and weak quantum automatability for $\mathsf{TC}^0$-Frege under LWE (and $\mathsf{AC}^0$-Frege under subexponential LWE) by formalizing Micciancio's injective one-way function in Soltys–Cook's linear algebra theory $\mathsf{LA}_{\mathbb{Q}}$. Theorem 2 lowers the non-interpolation barrier all the way from $\mathsf{TC}^0$-Frege down to **tree-like $\mathrm{CP}_2 \subseteq \text{tree-like }\mathrm{Th}(2)$**, with an entirely elementary Regev-PKE proof avoiding matrix inverses, dual bases, and Banaszczyk transference. This also contrasts sharply with syntactic $\mathrm{LS}$ and $\mathrm{LS}_+$ (which admit feasible interpolation by Pudlák [Pud99] and Dash [Das01, Das05]) and Cutting Planes $\mathrm{CP}$ (which admits feasible interpolation by Pudlák [Pud97] and Krajíček [Kra97]): adding just two degree-2 Chvátal–Gomory division steps at the root of a syntactic tree-like $\mathrm{LS}$ derivation breaks feasible interpolation under LWE.
- **Strong non-automatability:** Göös–Koroth–Mertz–Pitassi [GKMP20] (*STOC 2020*, `arXiv:2004.08037`) proved $\mathsf{NP}$-hardness of *strongly* automating DAG-like $\mathrm{CP}$ (and Gap-Hitting-Set hardness for `tree-CP`), leaving *weak* automatability of `CP`/`tree-CP` and feasible interpolation of $\mathrm{Th}(k)$ open.
- **Concurrent rank-1 CG feasibility / separation hardness (`arXiv:2610.10911v2` and `arXiv:2610.34053v1`):** Eisenbrand [Eis99] proved $\mathsf{NP}$-hardness of separation over $\mathrm{CG}(P)$ on general polytopes; Cornuéjols–Lee–Li [CLL20] proved $\mathsf{NP}$-completeness of deciding $\mathrm{CG}(P) = \emptyset$ without a rank promise; Wei–Xu–Yu [WXY26] (`arXiv:2610.34053v1`, Oct 2026) proved strong $\mathsf{NP}$-hardness of separation over the rank-1 CG closure of the integer quadratic moment hull. Most importantly, concurrent work by **Alberto Del Pia [Del26]** (`arXiv:2610.10911v2`, Oct 2026, *"0/1 integer programming over polytopes of Chvátal rank one is as hard as lattice problems"*) proves the **stronger Chvátal-rank-1** Decision-LWE (and worst-case BDD) hardness of 0/1 integer feasibility on 3-CNF SAT polytopes $P(F)$ under the promise $P(F)' = P(F)_I$ (via Banaszczyk's transference theorem, unimodular dual bases, and CRT residue encodings), which already implies LWE-hardness of rank-1 CG separation via [GLS88, Theorem 6.4.9]. Accordingly, we do **not** claim Theorem 3 as the first LWE-hardness of constant-round CG feasibility or separation; rather, Theorem 3 complements [Del26] within our unified Regev-PKE framework and gives a complete taxonomy of Beame–Pitassi–Segerlind's semantic $\mathrm{LS}_k$ separation-oracle question, while our primary novel contributions are **Theorem 2** (failure of classical and quantum non-uniform feasible interpolation for tree-like $\mathrm{CP}_2$ and semantic $\mathrm{Th}(k)$, $k \ge 2$, which is completely absent from [Del26]) and **Theorem 1** (explicit polynomial-size, polynomial-coefficient, $O(\log n)$-depth **tree-like syntactic $\mathrm{CP}$** refutations yielding canonical-pair inseparability in $\mathsf{P}/\mathsf{poly}$ and $\mathsf{BQP}/\mathsf{poly}$, non-weak-automatability of `tree-CP`/`CP`/`Th(k)`, and reflection-principle unprovability).

---

## 2. Preliminaries: Proof Systems, Feasible Interpolation, and LWE

### 2.1 Semantic $\mathrm{Th}(k)$ (`TR05-053` §2.2) and Syntactic $\mathrm{CP}$, $\mathrm{CP}_2$

Following `TR05-053` §2.2 (pp. 3–5, lines 128–205):

- A **$k$-threshold formula** over Boolean variables $x_1, \dots, x_N$ is an integer linear inequality $\sum_{S} c_S \prod_{v \in S} x_v \ge r$, where $c_S, r \in \mathbb{Z}$ and each $S \subseteq [N]$ satisfies $1 \le |S| \le k$ (multilinear monomials of degree $\le k$; constant terms are absorbed into $r$). Its **bit-size** is $\sum_{S : c_S \neq 0} \mathrm{bits}(c_S) + \mathrm{bits}(r)$ (plus variable indices).
- A CNF clause $\bigvee_{v \in P} x_v \vee \bigvee_{v \in Q} \neg x_v$ ($P \cap Q = \emptyset$) translates into the $1$-threshold inequality $\sum_{v \in P} x_v - \sum_{v \in Q} x_v \ge 1 - |Q|$.
- A **semantic $\mathrm{Th}(k)$ (semantic $\mathrm{LS}_k$) refutation** of an unsatisfiable CNF $F$ is a sequence of $k$-threshold formulas $L_1, \dots, L_M$ with $L_M = (0 \ge 1)$, where each $L_j$ is either a clause inequality of $F$ or is **semantically entailed** over $\{0,1\}^N$ by two earlier formulas $L_i, L_{i'}$ ($i, i' < j$). The refutation is **tree-like** if every line other than initial clause inequalities is used as an antecedent at most once. The **size** of a refutation is the sum of the bit-sizes of all its lines.

We define two explicit Cook–Reckhow syntactic subsystems of semantic $\mathrm{Th}(1)$ and semantic $\mathrm{Th}(2)$:

**Definition 2.1 (Cutting Planes, $\mathrm{CP}$).**  
Lines are $1$-threshold formulas $\sum_{v=1}^N c_v x_v \ge r$ ($c_v, r \in \mathbb{Z}$). Initial axioms are the clause inequalities of $F$ together with the Boolean axioms $x_v \ge 0$ and $-x_v \ge -1$ ($v \in [N]$). Inference rules are:
1. **(Scaling / Nonnegative Linear Combination):** From $p_1(x) \ge r_1$ and $p_2(x) \ge r_2$ and integers $c_1, c_2 \in \mathbb{Z}_{\ge 0}$, infer $c_1 p_1(x) + c_2 p_2(x) \ge c_1 r_1 + c_2 r_2$ (including unary scaling $c_1 p_1(x) \ge c_1 r_1$).
2. **(Chvátal–Gomory Division):** From $\sum_v c_v x_v \ge r$ and an integer $d \ge 1$ dividing every $c_v$, infer $\sum_v (c_v / d) x_v \ge \lceil r / d \rceil$.

The **Chvátal rank** of a $\mathrm{CP}$ proof is the maximum number of division steps on any leaf-to-root path.

**Definition 2.2 (Degree-2 Cutting Planes, $\mathrm{CP}_2$).**  
Lines are multilinear $2$-threshold formulas $\sum_{1 \le |S| \le 2} c_S x^S \ge r$ ($c_S, r \in \mathbb{Z}$). Axioms are the clause inequalities of $F$ and Boolean axioms $x_v \ge 0$, $-x_v \ge -1$. Inference rules are:
1. **(Scaling / Nonnegative Linear Combination):** As in $\mathrm{CP}$, over multilinear degree-$\le 2$ inequalities.
2. **(Syntactic Lovász–Schrijver Lift):** From a degree-$\le 1$ inequality $p(x) \ge r$ and a literal $\ell \in \{x_v, 1 - x_v\}$, infer $\mathrm{ml}(\ell \cdot (p(x) - r)) \ge 0$, where $\mathrm{ml}(\cdot)$ reduces every square $x_v^2 \mapsto x_v$ and absorbs the constant term into the RHS.
3. **(Degree-$\le 2$ Chvátal–Gomory Division):** From $\sum_{1 \le |S| \le 2} c_S x^S \ge r$ and an integer $d \ge 1$ dividing every $c_S$, infer $\sum_{1 \le |S| \le 2} (c_S / d) x^S \ge \lceil r / d \rceil$.

The **CG rank** (resp. **LS rank**, **total rank**) of a $\mathrm{CP}_2$ proof is the maximum number of division steps (resp. lift steps, division + lift steps) on any leaf-to-root path.

**Proposition 2.3 (Soundness and Embedding into Semantic $\mathrm{Th}(k)$).**  
1. Both $\mathrm{CP}$ and $\mathrm{CP}_2$ (tree-like and DAG-like) are Cook–Reckhow propositional proof systems (every rule is verifiable in deterministic polynomial time in the bit-length of the participating lines).
2. Every tree-like $\mathrm{CP}$ refutation of size $S$ is a tree-like semantic $\mathrm{Th}(1)$ refutation of size $O(S)$, and every tree-like $\mathrm{CP}_2$ refutation of size $S$ is a tree-like semantic $\mathrm{Th}(k)$ refutation of size $O(S)$ for every $k \ge 2$.

*Proof.* Every inference rule of $\mathrm{CP}_2$ has fan-in at most $2$ and is sound over $\{0,1\}^N$: scaling/lincomb preserves nonnegativity; for any $x \in \{0,1\}^N$, $\ell(x) \in \{0,1\}$ and $x_v^2 = x_v$, so $p(x) \ge r \implies \mathrm{ml}(\ell(p - r))(x) \ge 0$; and for any $x \in \{0,1\}^N$, $\sum (c_S/d) x^S \in \mathbb{Z}$, so $d \sum (c_S/d) x^S \ge r \implies \sum (c_S/d) x^S \ge \lceil r / d \rceil$. Unary $\mathrm{CP}_2$ inferences (`scale`, `lift`, `divide`) embed into the strictly fan-in-2 semantic $\mathrm{Th}(k)$ rule by pairing the single premise $L_i$ with any initial clause $C_1$ of $F$ (initial clauses are exempt from single-use in `TR05-053` §2.2), preserving strict tree-likeness. Likewise, if Boolean axioms $x_v \ge 0$ or $-x_v \ge -1$ are not counted as initial leaves of `TR05-053` §2.2, each such leaf is semantically entailed over $\{0,1\}^N$ in one step by $(C_1, C_1)$, preserving strict tree-likeness and increasing size by at most a factor of $2$. $\square$

### 2.2 Weak Automatability and Feasible Interpolation (Classical and Quantum)

Following Bonet–Pitassi–Raz [BPR00], Atserias–Bonet [AB04], Pudlák [Pud03], and Arteche–Carenini–Gray [ACG24, Definitions 3.1–3.7]:

- A Cook–Reckhow proof system $P$ is **weakly automatable** (by deterministic, randomized, or quantum polynomial-time algorithms — or non-uniform polynomial-size circuit families) if there exists a Cook–Reckhow proof system $Q$ polynomially simulating $P$ (for some polynomial $p_Q$, every unsatisfiable CNF $\varphi$ with a $P$-refutation of size $s$ has a $Q$-refutation of size $\le p_Q(|\varphi| + s)$) and an algorithm (resp. circuit family) $\mathcal{A}$ that, given any unsatisfiable $\varphi$ and size parameter $1^s$, outputs a valid $Q$-refutation of $\varphi$ with probability $\ge 2/3$ in time (resp. size) $\mathrm{poly}(|\varphi| + s)$ whenever $S_P(\varphi) \le s$. (For expected-time machines as in [ACG24, Def. 3.1], truncating at $3\times$ expected time achieves success probability $\ge 2/3$ by Markov's inequality.)
- The **canonical disjoint $\mathsf{NP}$ pair** of a Cook–Reckhow proof system $P$ is $(\mathrm{SAT}^*, \mathrm{REF}_P)$ where $\mathrm{SAT}^* = \{(\varphi, 1^s) : \varphi \in \mathrm{SAT}\}$ and $\mathrm{REF}_P = \{(\varphi, 1^s) : S_P(\varphi) \le s\}$.
- A proof system $P$ (even semantic, not necessarily Cook–Reckhow!) has **(non-uniform) classical (resp. quantum) feasible interpolation** if there exists a polynomial $p$ such that for every unsatisfiable split CNF $\Phi(x, y, z) = A(x, z) \wedge B(y, z)$ (with $x, y, z$ pairwise disjoint) admitting a $P$-refutation of bit-size $S$, there exists a classical (resp. quantum) circuit $C_\Phi(z)$ of size $\le p(S)$ such that for every assignment $z \in \{0,1\}^{|z|}$:
  - if $A(x, z)$ is satisfiable, then $\Pr[C_\Phi(z) = 0] \ge 2/3$;
  - if $B(y, z)$ is satisfiable, then $\Pr[C_\Phi(z) = 1] \ge 2/3$.

### 2.3 Decision-LWE and Regev's Public-Key Encryption Parameters

For any security parameter $n \ge 2$, fix the explicit deterministic parameters:
$$q = q(n) := \text{smallest prime } \ge 100 n^3, \qquad L_q := \lceil \log_2 q \rceil, \qquad m := (n + 1) L_q + 2 n, \qquad B := n, \qquad \alpha := \frac{3\sqrt{n}}{q}.$$

**Lemma 2.4 (Parameter Inequalities).**  
For every integer $n \ge 2$:
1. $100 n^3 \le q < 200 n^3$, $q$ is an odd prime computable in deterministic $\mathrm{poly}(n)$ time, and $L_q < 3 \log_2 n + 9$.
2. $4 m B + 2 < q$, hence $\lfloor q/2 \rfloor - 2 m B \ge 1$, $\lfloor q/2 \rfloor + 2 m B \le q - 1$, and $d_{\mathrm{base}} := \lfloor q/2 \rfloor - m B > 0$.
3. $2^m \ge q^{n+1} \cdot 2^{2n}$.
4. $\alpha q = 3\sqrt{n} > 2\sqrt{n}$ and $\alpha \in (0, 1)$.

*Proof.*
(1) By Bertrand's postulate there is a prime in $[100 n^3, 200 n^3)$; trial division up to $\sqrt{200 n^3} = O(n^{3/2})$ finds the smallest such prime deterministically in $\mathrm{poly}(n)$ time. Since $q < 200 n^3 < 2^8 n^3$, $\log_2 q < 3\log_2 n + 8$, hence $L_q = \lceil \log_2 q \rceil < 3 \log_2 n + 9$.  
(2) For $n = 2$: $100 \cdot 2^3 = 800$, $q = 809$, $L_q = 10$, $m = 3 \cdot 10 + 4 = 34$, $B = 2$, and $4 m B + 2 = 274 < 809$. For $n \ge 3$: using $\ln x \le x/e$, $\log_2 n = \frac{\ln n}{\ln 2} \le \frac{n}{e \ln 2} < 0.531 n$, so $L_q < 3\log_2 n + 9 < 1.6 n + 3 n = 4.6 n$. Also $n + 1 \le \frac{4}{3} n$, so $m = (n+1)L_q + 2n < \frac{4}{3}(4.6) n^2 + \frac{2}{3} n^2 = 6.8 n^2$. Hence $4 m B + 2 = 4 m n + 2 < 27.2 n^3 + 2 < 100 n^3 \le q$. Since $q$ is odd, $\lfloor q/2 \rfloor = (q-1)/2$, so $4 m B + 2 < q \implies 2 m B \le \lfloor q/2 \rfloor - 1$, yielding $\lfloor q/2 \rfloor - 2mB \ge 1$, $\lfloor q/2 \rfloor + 2mB \le 2\lfloor q/2 \rfloor - 1 = q - 2 \le q - 1$, and $d_{\mathrm{base}} = \lfloor q/2 \rfloor - mB > mB > 0$.  
(3) Since $q \le 2^{L_q}$, $q^{n+1} 2^{2n} \le 2^{(n+1)L_q + 2n} = 2^m$.  
(4) $\alpha q = 3\sqrt{n} > 2\sqrt{n}$, and $(3\sqrt{n})^2 = 9n < (100 n^3)^2 \le q^2$, so $\alpha < 1$. $\square$

Let $\chi = \bar{\Psi}_\alpha$ be Regev's discretized Gaussian on $\mathbb{Z}_q$ [Reg09]: draw $X \sim \mathcal{N}(0, \alpha^2/(2\pi))$ and output $\lfloor q X \rceil \bmod q$ (centered in $(-\lfloor q/2 \rfloor, \lfloor q/2 \rfloor]$). The **Decision-LWE$(n, m, q, \chi)$** assumption states that no polynomial-size classical (resp. quantum) circuit family distinguishes $(A, A s + e \bmod q)$ from $(A, u)$ — where $A \leftarrow \mathbb{Z}_q^{m \times n}$, $s \leftarrow \mathbb{Z}_q^n$, $u \leftarrow \mathbb{Z}_q^m$ are uniform and $e \leftarrow \chi^m$ — with non-negligible advantage $1/\mathrm{poly}(n)$. Since $q \le \mathrm{poly}(n)$ is prime and $\alpha q = 3\sqrt{n} > 2\sqrt{n}$, Regev [Reg09, Theorem 1.1 & Lemma 4.2] proves that breaking Decision-LWE$(n, m, q, \bar{\Psi}_\alpha)$ yields a quantum polynomial-time algorithm for worst-case $\tilde{O}(n/\alpha) = \tilde{O}(n^{7/2})$-$\mathrm{GapSVP}$ and $\mathrm{SIVP}$ (and classical worst-case reductions follow via [BLPRS13]).

Define Regev's PKE ciphertext distributions on $\mathbb{Z}_q^{m \times n} \times \mathbb{Z}_q^m \times \mathbb{Z}_q^n \times \mathbb{Z}_q$: sample $A \leftarrow \mathbb{Z}_q^{m \times n}$, $s \leftarrow \mathbb{Z}_q^n$, $e \leftarrow \chi^m$, $r \leftarrow \{0,1\}^m$, set $u = (As + e) \bmod q$ and $c_1 = (r^T A) \bmod q$, and set:
- **$\mathcal{D}_0$ ($\mathrm{Enc}(0)$):** $c_2 = (r^T u) \bmod q$;
- **$\mathcal{D}_1$ ($\mathrm{Enc}(1)$):** $c_2 = (r^T u + \lfloor q/2 \rfloor) \bmod q$.

**Lemma 2.5 (Gaussian Tail Bound and Self-Contained IND-CPA Reduction to Decision-LWE).**
1. *(Tail bound)* $\Pr_{e \leftarrow \chi^m}[\|e\|_\infty > B] \le 2 m \exp(-\pi n / 16)$.
2. *(Leftover Hash Lemma)* For uniform $M \leftarrow \mathbb{Z}_q^{m \times (n+1)}$ and uniform $r \leftarrow \{0,1\}^m$, the statistical distance between $(M, r^T M \bmod q)$ and $(M, U_{\mathbb{Z}_q^{n+1}})$ is at most $2^{-n-1}$.
3. *(Distinguisher reduction)* Suppose a (classical, randomized, or quantum; uniform or non-uniform) circuit $\mathcal{D}_n$ satisfies $\Pr[\mathcal{D}_n(\mathcal{D}_1) = 1] - \Pr[\mathcal{D}_n(\mathcal{D}_0) = 1] \ge \delta(n)$. Then there is a single circuit $R_n$ (making one call to $\mathcal{D}_n$ plus $O(m n \log^2 n)$ elementary gates) distinguishing Decision-LWE$(n, m, q, \chi)$ from uniform with advantage at least $\frac{1}{2}(\delta(n) - 2^{-n})$.

*Proof.*
(1) Write $Y = q X \sim \mathcal{N}(0, \sigma^2)$ with $\sigma = \frac{\alpha q}{\sqrt{2\pi}} = \frac{3\sqrt{n}}{\sqrt{2\pi}}$. If $|Y| \le n - \frac{1}{2}$, then $|\lfloor Y \rceil| \le n < \lfloor q/2 \rfloor$, so its centered mod-$q$ representative satisfies $|e_i| \le n = B$. Since $n \ge 2 \implies n - \frac{1}{2} \ge \frac{3}{4} n$, writing $Z = Y/\sigma \sim \mathcal{N}(0,1)$ and $t = \frac{3n/4}{\sigma} = \sqrt{\frac{\pi n}{8}}$, the moment-generating-function Markov bound $\Pr[Z > t] = \Pr[e^{t Z} > e^{t^2}] \le e^{t^2/2 - t^2} = e^{-t^2/2}$ gives $\Pr[|e_i| > n] \le \Pr[|Z| > t] \le 2 e^{-t^2/2} = 2 e^{-\pi n/16}$. A union bound over $i \in [m]$ gives (1).  
(2) Let $p_M(y) = \Pr_r[r^T M \equiv y \pmod q]$. For $r \neq r' \in \{0,1\}^m$, $r - r' \in \{-1,0,1\}^m \setminus \{0\}$ is nonzero modulo the odd prime $q$, so $(r - r')^T M \bmod q$ is uniform on $\mathbb{Z}_q^{n+1}$ and equals $0$ with probability $q^{-(n+1)}$. Hence
$$\mathbb{E}_M\!\left[\sum_{y \in \mathbb{Z}_q^{n+1}} \bigl(p_M(y) - q^{-(n+1)}\bigr)^2\right] = \Pr_{M,r,r'}[(r-r')^T M \equiv 0 \pmod q] - q^{-(n+1)} = 2^{-m}\bigl(1 - q^{-(n+1)}\bigr) \le 2^{-m}.$$
By Cauchy–Schwarz and Jensen's inequality,
$$\mathrm{SD}\bigl((M, r^T M \bmod q), (M, U_{\mathbb{Z}_q^{n+1}})\bigr) = \frac{1}{2}\,\mathbb{E}_M\!\left[\sum_y \bigl|p_M(y) - q^{-(n+1)}\bigr|\right] \le \frac{1}{2}\sqrt{q^{n+1} \cdot 2^{-m}} \le 2^{-n-1},$$
using Lemma 2.4(3).  
(3) Define hybrids $H_0 = \mathcal{D}_0$, $H_1 = (A, u_{\mathrm{unif}}, r^T A, r^T u_{\mathrm{unif}})$, $H_2 = (A, u_{\mathrm{unif}}, r^T A, r^T u_{\mathrm{unif}} + \lfloor q/2 \rfloor)$, $H_3 = \mathcal{D}_1$ (all mod $q$). By (2) and translation invariance of $U_{\mathbb{Z}_q^{n+1}}$, $\mathrm{SD}(H_1, H_2) \le \mathrm{SD}(H_1, U) + \mathrm{SD}(U, H_2) \le 2^{-n}$. On input $(A, u)$, define $R_n(A, u)$ as follows: sample $r \leftarrow \{0,1\}^m$ and $b \leftarrow \{0,1\}$, set $z = (A, u, r^T A \bmod q, (r^T u + b\lfloor q/2 \rfloor) \bmod q)$, run $a \leftarrow \mathcal{D}_n(z)$, and output $1$ iff $a = b$. Then
$$\Pr[R_n(\mathrm{LWE}) = 1] = \tfrac{1}{2}\Pr[\mathcal{D}_n(H_3)=1] + \tfrac{1}{2}\bigl(1 - \Pr[\mathcal{D}_n(H_0)=1]\bigr),$$
$$\Pr[R_n(\mathrm{Unif}) = 1] = \tfrac{1}{2}\Pr[\mathcal{D}_n(H_2)=1] + \tfrac{1}{2}\bigl(1 - \Pr[\mathcal{D}_n(H_1)=1]\bigr).$$
Subtracting gives $\Pr[R_n(\mathrm{LWE}) = 1] - \Pr[R_n(\mathrm{Unif}) = 1] = \frac{1}{2}(\Pr[\mathcal{D}_n(H_3)=1] - \Pr[\mathcal{D}_n(H_0)=1]) - \frac{1}{2}(\Pr[\mathcal{D}_n(H_2)=1] - \Pr[\mathcal{D}_n(H_1)=1]) \ge \frac{1}{2}(\delta(n) - 2^{-n})$. $\square$

---

## 3. 3-CNF Arithmetic Gadgets and Rank-1 Tree-Like $\mathrm{CP}$ Derivations

All propositional formulas in Sections 5 and 6 are pure 3-CNFs built from the following constant-size gadgets, each with an explicit **Chvátal rank-1, tree-like syntactic $\mathrm{CP}$** linear-equality derivation.

**Lemma 3.1 (7-Clause 3-CNF Half-Adder).**  
For Boolean variables $a, b, u, v$, define $\mathrm{HA}(a, b; u, v)$ as the 7 clauses of width $\le 3$:
$$(a \vee \neg v),\;\; (b \vee \neg v),\;\; (\neg a \vee \neg b \vee v),\;\; (a \vee b \vee \neg u),\;\; (\neg u \vee \neg v),\;\; (\neg a \vee u \vee v),\;\; (\neg b \vee u \vee v).$$
Then:
1. A $0/1$ assignment $(a, b, u, v)$ satisfies $\mathrm{HA}(a, b; u, v)$ if and only if $a + b = u + 2 v$.
2. Both $a + b - u - 2v \ge 0$ and $-a - b + u + 2v \ge 0$ have strictly tree-like syntactic $\mathrm{CP}$ derivations of **Chvátal rank $1$**, $O(1)$ lines, and coefficients $\le 6$ from $\mathrm{HA}(a, b; u, v)$:
   - **Direction $+1$:**
     $$2(a - v \ge 0) + 2(b - v \ge 0) + 1(a + b - u \ge 0) + 2(-u - v \ge -1) \;=\; (3a + 3b - 3u - 6v \ge -2) \xrightarrow{\div 3} a + b - u - 2v \ge \lceil -2/3 \rceil = 0.$$
   - **Direction $-1$:**
     $$1(-a + u + v \ge 0) + 1(-b + u + v \ge 0) + 1(-a - b + v \ge -1) + 1(v \ge 0) \;=\; (-2a - 2b + 2u + 4v \ge -1) \xrightarrow{\div 2} -a - b + u + 2v \ge \lceil -1/2 \rceil = 0.$$

*Proof.* Every $(a, b, u, v) \in \{0,1\}^4$ with $a + b = u + 2v$ (namely $(0,0,0,0), (0,1,1,0), (1,0,1,0), (1,1,0,1)$) satisfies all 7 clauses by direct inspection. Conversely, the two explicit rank-1 $\mathrm{CP}$ derivations above show by soundness that every satisfying assignment satisfies $a + b - u - 2v \ge 0$ and $-a - b + u + 2v \ge 0$, hence $a + b = u + 2v$. $\square$

**Lemma 3.2 (4-Clause Disjoint-OR and 18-Clause 3-CNF Full Adder).**  
1. For Boolean variables $v_1, v_2, c'$, define $\mathrm{DOR}(v_1, v_2; c')$ as the 4 clauses $(v_1 \vee v_2 \vee \neg c')$, $(\neg v_1 \vee c')$, $(\neg v_2 \vee c')$, $(\neg v_1 \vee \neg v_2)$. It is satisfied on $\{0,1\}^3$ iff $v_1 + v_2 = c'$ and $v_1 v_2 = 0$. Moreover, $v_1 + v_2 - c' \ge 0$ is an input clause (rank $0$), and
   $$1(c' - v_1 \ge 0) + 1(c' - v_2 \ge 0) + 1(-v_1 - v_2 \ge -1) \;=\; (-2v_1 - 2v_2 + 2c' \ge -1) \xrightarrow{\div 2} -v_1 - v_2 + c' \ge 0$$
   is a tree-like $\mathrm{CP}$ derivation of **Chvátal rank $1$**.
2. For Boolean variables $a, b, c_{\mathrm{in}}, s, c_{\mathrm{out}}$, introduce internal variables $u, v_1, v_2$ and define the 18-clause 3-CNF $\mathrm{FA}(a, b, c_{\mathrm{in}}; s, c_{\mathrm{out}}) := \mathrm{HA}(a, b; u, v_1) \wedge \mathrm{HA}(u, c_{\mathrm{in}}; s, v_2) \wedge \mathrm{DOR}(v_1, v_2; c_{\mathrm{out}})$. For every $(a, b, c_{\mathrm{in}}) \in \{0,1\}^3$, setting $u = (a + b) \bmod 2$, $v_1 = \lfloor (a + b)/2 \rfloor$, $s = (u + c_{\mathrm{in}}) \bmod 2$, $v_2 = \lfloor (u + c_{\mathrm{in}})/2 \rfloor$, and $c_{\mathrm{out}} = v_1 + v_2$ satisfies $v_1 v_2 = 0$ (since $v_1 = 1 \implies a = b = 1 \implies u = 0 \implies u + c_{\mathrm{in}} \le 1 \implies v_2 = 0$) and satisfies all 18 clauses. Adding the derivations of $\mathrm{HA}(a, b; u, v_1)$, $\mathrm{HA}(u, c_{\mathrm{in}}; s, v_2)$, and $2 \cdot \mathrm{DOR}(v_1, v_2; c_{\mathrm{out}})$ cancels $u, v_1, v_2$ identically, yielding strictly tree-like $\mathrm{CP}$ derivations of both directions of $a + b + c_{\mathrm{in}} - s - 2 c_{\mathrm{out}} = 0$ of **Chvátal rank $1$**. $\square$

**Lemma 3.3 (Width-$W$ Ripple-Carry Adder, Multi-Operand Summation, and Auxiliary Encodings).**  
For any bit-width $W \ge 1$ and $W$-bit binary vectors $X = (X_0, \dots, X_{W-1})$, $Y = (Y_0, \dots, Y_{W-1})$ (writing $\mathrm{val}(X) := \sum_{t=0}^{W-1} 2^t X_t$):
1. *(Constant bit)* A fresh variable $z$ with unit clause $(\neg z)$ (resp. $(z)$) enforces $z = 0$ (resp. $z = 1$) and yields both $z - b \ge 0$ and $b - z \ge 0$ ($b \in \{0,1\}$) in Chvátal rank $0$ via the unit clause and a Boolean axiom.
2. *(Width-$W$ ripple-carry adder)* Chain $W$ full adders $\mathrm{FA}(X_t, Y_t, C_t; Z_t, C_{t+1})$ ($t = 0, \dots, W-1$) with constant-bit $C_0 = 0$ and no-overflow unit clause $(\neg C_W)$. Whenever $\mathrm{val}(X) + \mathrm{val}(Y) < 2^W$, the unique binary sum and carries satisfy all $18W + 2$ clauses. Conversely, taking the balanced binary-tree linear combination $\sum_{t=0}^{W-1} 2^t (\pm (X_t + Y_t + C_t - Z_t - 2 C_{t+1}) \ge 0)$ cancels all internal carries $C_1, \dots, C_{W-1}$ identically, and cancelling $C_0$ (via $C_0 = 0$) and $2^W C_W$ (via $C_W \ge 0$ for sign $+1$, and $-C_W \ge 0$ for sign $-1$) yields strictly tree-like $\mathrm{CP}$ derivations of both directions of $\mathrm{val}(X) + \mathrm{val}(Y) - \mathrm{val}(Z) = 0$ in **Chvátal rank $1$**, $O(W)$ lines, depth $O(\log W)$, and coefficients $\le O(2^W)$.
3. *(Chained $K$-term sum, constant-times-bit, pad-shift, and bitwise equality)*
   - Summing $K \ge 1$ width-$W$ bit vectors via $K-1$ ripple-carry adders uses $O(KW)$ clauses and derives both directions of $\sum_{i=1}^K \mathrm{val}(X^{(i)}) - \mathrm{val}(Z) = 0$ in **Chvátal rank $1$**, $O(KW)$ lines, depth $O(\log(KW))$, and coefficients $\le O(K 2^W)$.
   - Representing $C \cdot b$ (for integer constant $0 \le C < 2^W$ and bit $b$) by putting $b$ in bit position $t$ whenever bit $t$ of $C$ is $1$ and a constant-$0$ variable otherwise, or shifting an $L$-bit vector left by $s$ positions (`pad_shift`), uses $O(W)$ unit clauses and derives both directions of the exact linear identity in **Chvátal rank $0$**.
   - Bitwise equality $\mathrm{EQ}(X, Y) := \bigwedge_{t=0}^{W-1} ((X_t \vee \neg Y_t) \wedge (\neg X_t \vee Y_t))$ derives both directions of $\mathrm{val}(X) - \mathrm{val}(Y) = 0$ in **Chvátal rank $0$**. $\square$

---

## 4. Degree-2 Syntactic Lovász–Schrijver Lemmas

The following two elementary syntactic $\mathrm{LS}$ derivations (each using **only** degree-1 lifts and additions, with **CG rank $0$** and **LS rank $1$**) are the engine of Theorem 2.

For Boolean variables $a, b, p$, let $\mathrm{AND}(a, b; p)$ denote the three 3-CNF clauses encoding $p = a \wedge b$:
$$C_1:\; (a \vee \neg p)\;\; [a - p \ge 0], \qquad C_2:\; (b \vee \neg p)\;\; [b - p \ge 0], \qquad C_3:\; (p \vee \neg a \vee \neg b)\;\; [p - a - b \ge -1].$$

**Lemma 4.1 (3-Line Syntactic $\mathrm{LS}$ Linearization of an AND Gate).**  
From $\mathrm{AND}(a, b; p)$ and Boolean axioms, both $p - a b \ge 0$ and $a b - p \ge 0$ admit strictly tree-like $\mathrm{CP}_2$ derivations of **CG rank $0$** and **LS rank $1$**:
1. **($p - a b \ge 0$):** Lift $C_3$ ($p - a - b \ge -1$) by $a$ to obtain $\mathrm{ml}(a(p - a - b + 1)) = a p - a b \ge 0$ (using $a^2 = a$); lift $(p \ge 0)$ by $(1 - a)$ to obtain $p - a p \ge 0$; add them to obtain $p - a b \ge 0$.
2. **($a b - p \ge 0$):** Lift $C_1$ ($a - p \ge 0$) by $b$ to obtain $a b - b p \ge 0$; lift $C_2$ ($b - p \ge 0$) by $(1 - b)$ to obtain $\mathrm{ml}((1 - b)(b - p)) = b - b^2 - p + b p = b p - p \ge 0$; add them to obtain $a b - p \ge 0$. $\square$

**Lemma 4.2 (6-Line Syntactic Tree-Like $\mathrm{LS}$ Associativity Lemma).**  
Suppose $p, q, r, a, s$ are Boolean variables subject to $\mathrm{AND}(r, a; p)$ and $\mathrm{AND}(a, s; q)$:
- From $\mathrm{AND}(r, a; p)$: $(A_1)\; r - p \ge 0$, $(A_2)\; a - p \ge 0$, $(A_3)\; p - r - a \ge -1$.
- From $\mathrm{AND}(a, s; q)$: $(B_1)\; a - q \ge 0$, $(B_2)\; s - q \ge 0$, $(B_3)\; q - a - s \ge -1$.

Then both $p s - r q \ge 0$ and $r q - p s \ge 0$ admit strictly tree-like $\mathrm{CP}_2$ derivations of **CG rank $0$**, **LS rank $1$**, and $O(1)$ lines:

- **Direction $+1$ ($p s - r q \ge 0$):**
  1. Lift $(A_3)$ ($p - r - a \ge -1$) by $q$:
     $$\mathrm{ml}\bigl(q(p - r - a + 1)\bigr) \;=\; p q - r q - a q + q \;\ge\; 0.$$
  2. Lift $(B_1)$ ($a - q \ge 0$) by $(1 - a)$:
     $$\mathrm{ml}\bigl((1 - a)(a - q)\bigr) \;=\; a - a^2 - q + a q \;=\; a q - q \;\ge\; 0.$$
  3. Lift $(B_2)$ ($s - q \ge 0$) by $p$:
     $$\mathrm{ml}\bigl(p(s - q)\bigr) \;=\; p s - p q \;\ge\; 0.$$
  4. Sum (1) + (2) + (3):
     $$(p q - r q - a q + q) + (a q - q) + (p s - p q) \;=\; p s - r q \;\ge\; 0.$$

- **Direction $-1$ ($r q - p s \ge 0$):** By exact symmetry exchanging $(p, r)$ with $(q, s)$:
  1. Lift $(B_3)$ by $p$: $p q - a p - p s + p \ge 0$.
  2. Lift $(A_2)$ by $(1 - a)$: $a p - p \ge 0$.
  3. Lift $(A_1)$ by $q$: $r q - p q \ge 0$.
  4. Sum (1) + (2) + (3): $r q - p s \ge 0$.

*Proof.* Every step is a single syntactic $\mathrm{LS}$ lift of a degree-1 input clause followed by two additions; all cancellations ($+pq - pq = 0$, $-aq + aq = 0$, $+q - q = 0$, and symmetrically for $ap, p, pq$) are exact polynomial identities after $a^2 = a$. Every premise is used once. $\square$

---

## 5. Proof of Theorem 1: Tree-Like $\mathrm{CP}$ Refutations and Non-Weak-Automatability

Fix $n \ge 2$ and parameters $(q, L_q, m, B, \alpha)$ as in Section 2.3. Let $L_m := \lceil \log_2 m \rceil$ and $W := \lceil \log_2(2 m q + q + 1) \rceil = O(\log n)$.

### 5.1 Construction of the Regev Ciphertext 3-CNF $\alpha_z(x)$

Given $z = (A, u, c_1, c_2) \in \mathbb{Z}_q^{m \times n} \times \mathbb{Z}_q^m \times \mathbb{Z}_q^n \times \mathbb{Z}_q$ (representatives in $\{0, \dots, q-1\}$), define $\alpha_z(x)$ over variables $r = (r_1, \dots, r_m)$, $k_1 = (k_{1,j,b})_{j \in [n], 0 \le b < L_m}$, $k_2 = (k_{2,b})_{0 \le b < L_m}$, and ripple-carry adder auxiliaries as the conjunction of the width-$W$ 3-CNF encodings (via Lemma 3.3) of the $n + 1$ integer equations:
$$E^{(1)}_j(x) := \sum_{i=1}^m A_{ij} r_i - c_{1,j} - q \sum_{b=0}^{L_m - 1} 2^b k_{1,j,b} = 0 \qquad (j = 1, \dots, n),$$
$$E^{(2)}(x) := \sum_{i=1}^m u_i r_i - c_2 - q \sum_{b=0}^{L_m - 1} 2^b k_{2,b} = 0.$$
More explicitly, for each $j \in [n]$, we encode each term $A_{ij} r_i$ via `const_times_bit`, sum the $m$ width-$W$ vectors into $\mathrm{LHS}_j$, encode $c_{1,j}$ via `const_int` and each $(q \cdot 2^b) k_{1,j,b}$ via `const_times_bit`, sum these $L_m + 1$ vectors into $\mathrm{RHS}_j$, and assert $\mathrm{EQ}(\mathrm{LHS}_j, \mathrm{RHS}_j)$; analogously for $E^{(2)}(x)$. Since each equation uses $O((m + L_m) W) = O(n \log^2 n)$ variables and 3-clauses, $\alpha_z(x)$ has $O(n^2 \log^2 n)$ variables and clauses and is constructible from $z$ in deterministic polynomial time.

### 5.2 Satisfiability on $\mathcal{D}_0$

If $z \sim \mathcal{D}_0$, then there exists $r_0 \in \{0,1\}^m$ with $c_{1,j} = (\sum_{i=1}^m A_{ij} r_{0,i}) \bmod q$ ($j \in [n]$) and $c_2 = (\sum_{i=1}^m u_i r_{0,i}) \bmod q$. Since $0 \le \sum_{i=1}^m A_{ij} r_{0,i} \le m(q-1)$ and $0 \le c_{1,j} \le q-1$, the integer $k_{1,j}^* := (\sum_{i=1}^m A_{ij} r_{0,i} - c_{1,j})/q$ satisfies $0 \le k_{1,j}^* \le m - 1 < 2^{L_m}$, and similarly $k_2^* := (\sum_{i=1}^m u_i r_{0,i} - c_2)/q \in \{0, \dots, m - 1\}$. Moreover, $\sum_{i=1}^m A_{ij} r_{0,i} \le m(q-1) < 2^W$ and $\sum_{i=1}^m u_i r_{0,i} \le m(q-1) < 2^W$, so no ripple-carry adder overflows, and setting all auxiliary sum/carry bits deterministically satisfies every clause of $\alpha_z(x)$.

### 5.3 Tree-Like Syntactic $\mathrm{CP}$ Refutation of Chvátal Rank 2 on $\mathcal{D}_1$

Suppose $z = (A, u, c_1, c_2)$ is generated under $\mathcal{D}_1$ with secret key $s^* \in \{0, \dots, q-1\}^n$, error vector $e^* \in \{-B, \dots, B\}^m$ ($\|e^*\|_\infty \le B$), and randomness $r_0 \in \{0,1\}^m$. Then there exist integers $w_1^*, \dots, w_m^* \in \mathbb{Z}$ such that
$$\sum_{j=1}^n A_{ij} s_j^* + e_i^* - u_i = q w_i^* \qquad (i = 1, \dots, m).$$
Define $d^* := \lfloor q/2 \rfloor + \sum_{i=1}^m r_{0,i} e_i^*$. Because $c_1 \equiv r_0^T A \pmod q$ and $c_2 \equiv r_0^T u + \lfloor q/2 \rfloor \pmod q$,
$$c_2 - \sum_{j=1}^n c_{1,j} s_j^* - d^* \;\equiv\; r_0^T u + \lfloor q/2 \rfloor - r_0^T A s^* - \lfloor q/2 \rfloor - r_0^T e^* \;=\; r_0^T(u - A s^* - e^*) \;\equiv\; 0 \pmod q,$$
so there exists an integer $k_3^* \in \mathbb{Z}$ satisfying $c_2 - \sum_{j=1}^n c_{1,j} s_j^* = d^* + q k_3^*$. Note that since $|r_0^T e^*| \le m B$,
$$\lfloor q/2 \rfloor - m B \;\le\; d^* \;\le\; \lfloor q/2 \rfloor + m B.$$

Define the homogeneous integer linear form
$$L_0(x) := \sum_{i=1}^m w_i^* r_i - \sum_{j=1}^n s_j^* \sum_{b=0}^{L_m-1} 2^b k_{1,j,b} + \sum_{b=0}^{L_m-1} 2^b k_{2,b}.$$
Then algebraically,
$$E^{(2)}(x) - \sum_{j=1}^n s_j^* E^{(1)}_j(x) \;=\; \sum_{i=1}^m (u_i - \sum_{j=1}^n A_{ij} s_j^*) r_i + q \sum_{j=1}^n s_j^* k_{1,j} - q k_2 - c_2 + \sum_{j=1}^n c_{1,j} s_j^* \;=\; \sum_{i=1}^m e_i^* r_i - q L_0(x) - d^* - q k_3^*.$$

We now construct the strictly tree-like $\mathrm{CP}$ refutation of $\alpha_z(x)$ in two disjoint subtrees:

- **Subtree 1 (deriving $-L_0(x) \ge k_3^* + 1$):**
  1. Using Lemma 3.3, derive $E^{(2)}(x) \ge 0$ and (for every $j \in [n]$ with $s_j^* > 0$) $-E^{(1)}_j(x) \ge 0$, each in Chvátal rank $1$ and $O(m W)$ lines.
  2. Combine $1 \cdot (E^{(2)}(x) \ge 0) + \sum_{j : s_j^* > 0} s_j^* \cdot (-E^{(1)}_j(x) \ge 0)$ via a balanced binary tree of nonnegative integer linear combinations (note $s_j^* \ge 0$!). This yields:
     $$\sum_{i=1}^m e_i^* r_i - q L_0(x) \;\ge\; d^* + q k_3^*.$$
  3. Cancel $\sum_{i=1}^m e_i^* r_i$ using Boolean axioms: add $e_i^*(-r_i \ge -1)$ for each $i$ with $e_i^* > 0$ and $(-e_i^*)(r_i \ge 0)$ for each $i$ with $e_i^* < 0$. Writing $P_+ := \sum_{i : e_i^* > 0} e_i^* \le m B$, this cancels every $e_i^* r_i$ term and produces:
     $$-q L_0(x) \;\ge\; d^* - P_+ + q k_3^*.$$
     Since $d^* - P_+ \ge (\lfloor q/2 \rfloor - m B) - m B = \lfloor q/2 \rfloor - 2 m B \ge 1$ (by Lemma 2.4(2)) and $d^* - P_+ \le \lfloor q/2 \rfloor + m B < q$, dividing by $q$ (Chvátal–Gomory division, **rank $2$**) yields:
     $$-L_0(x) \;\ge\; \left\lceil \frac{d^* - P_+ + q k_3^*}{q} \right\rceil \;=\; k_3^* + 1.$$

- **Subtree 2 (deriving $L_0(x) \ge -k_3^*$):**
  1. Using fresh copies of the Lemma 3.3 derivations, derive $-E^{(2)}(x) \ge 0$ and (for every $j \in [n]$ with $s_j^* > 0$) $E^{(1)}_j(x) \ge 0$ in Chvátal rank $1$.
  2. Combine $1 \cdot (-E^{(2)}(x) \ge 0) + \sum_{j : s_j^* > 0} s_j^* \cdot (E^{(1)}_j(x) \ge 0)$ to obtain $-\sum_{i=1}^m e_i^* r_i + q L_0(x) \ge -d^* - q k_3^*$.
  3. Add $e_i^*(r_i \ge 0)$ for $e_i^* > 0$ and $(-e_i^*)(-r_i \ge -1)$ for $e_i^* < 0$ (with $P_- := \sum_{i : e_i^* < 0} (-e_i^*) \le m B$) to obtain:
     $$q L_0(x) \;\ge\; -(d^* + P_-) - q k_3^*.$$
     Since $0 < d^* + P_- \le (\lfloor q/2 \rfloor + m B) + m B = \lfloor q/2 \rfloor + 2 m B \le q - 1$ (by Lemma 2.4(2)), dividing by $q$ (**rank $2$**) yields:
     $$L_0(x) \;\ge\; \left\lceil \frac{-(d^* + P_-) - q k_3^*}{q} \right\rceil \;=\; -k_3^*.$$

- **Root:** Adding $(-L_0(x) \ge k_3^* + 1)$ and $(L_0(x) \ge -k_3^*)$ yields $0 \ge 1$.

**Size, rank, depth, and coefficient bounds:** Each of the $n + 1$ equations is derived twice (once per subtree) in $O(m W)$ lines, giving $O(n m W) = O(n^2 \log^2 n)$ total lines; using balanced binary-tree linear combinations, the depth is $O(\log(n m W)) = O(\log n)$ and the Chvátal rank is **exactly $2$**. Every intermediate line has at most $O(m W) = O(n \log^2 n)$ nonzero variables (during ripple-adder cancellation, and $O(m + n L_m) = O(n \log n)$ at the root), and every coefficient and RHS has magnitude at most $O(q \cdot 2^W + n q^2) = O(n^7 \log n)$ ($O(\log n)$ bits). Thus the total bit-size of the tree-like $\mathrm{CP}$ refutation is $S_1(n) = O(n^3 \log^4 n) = \mathrm{poly}(n)$.

### 5.4 Proofs of Corollaries 1.1, 1.2, and 1.3

- **Proof of Corollary 1.1:** Suppose a polynomial-size classical (or quantum) circuit family $\{D_N\}$ separates $(\mathrm{SAT}^*, \mathrm{REF}_{\mathrm{tree\text{-}CP}})$: $D_N(\varphi, 1^s)$ rejects with probability $\ge 2/3$ when $\varphi \in \mathrm{SAT}$ and accepts with probability $\ge 2/3$ when $S_{\mathrm{tree\text{-}CP}}(\varphi) \le s$. Given a Regev ciphertext $z$ of security parameter $n$, construct $\alpha_z$ and pad the unary parameter $s = s(z) \ge S_1(n)$ so that the pair $(\alpha_z, 1^{s(z)})$ has a fixed total encoding length $N(n) = \mathrm{poly}(n)$ depending only on $n$ (removing any dependence of $|\alpha_z|$ on the Hamming weight of $z$), and run the single circuit $D_{N(n)}(\alpha_z, 1^{s(z)})$. For $z \sim \mathcal{D}_0$, $\alpha_z \in \mathrm{SAT}$, so it accepts with probability $\le 1/3$. For $z \sim \mathcal{D}_1$, with probability $\ge 1 - 2 m e^{-\pi n/16}$ we have $\|e^*\|_\infty \le B$ and hence $S_{\mathrm{tree\text{-}CP}}(\alpha_z) \le S_1(n) \le s(z)$, so it accepts with probability $\ge \frac{2}{3}(1 - 2 m e^{-\pi n/16})$. By Lemma 2.5(3), this yields a polynomial-size classical (resp. quantum) circuit distinguishing Decision-LWE$(n, m, q, \chi)$ with advantage $\ge \frac{1}{6} - \mathrm{negl}(n)$. $\square$
- **Proof of Corollary 1.2:** If a Cook–Reckhow proof system $Q$ polynomially simulates `tree-CP` (with simulation polynomial $p_Q$) and is automatable by a classical, randomized, or quantum polynomial-time algorithm (or circuit family) $\mathcal{A}$, then on input $(\varphi, 1^s)$, run $\mathcal{A}(\varphi, 1^{p_Q(|\varphi|+s)})$ and accept iff $Q$'s polynomial-time verifier $V_Q$ accepts the output as a valid $Q$-refutation of $\varphi$. By soundness of $Q$, this accepts $\varphi \in \mathrm{SAT}$ with probability $0$; when $S_{\mathrm{tree\text{-}CP}}(\varphi) \le s$, it accepts with probability $\ge 2/3$. Thus $(\mathrm{SAT}^*, \mathrm{REF}_{\mathrm{tree\text{-}CP}})$ is separated in $\mathsf{P}/\mathsf{poly}$ (resp. $\mathsf{BQP}/\mathsf{poly}$), contradicting Corollary 1.1. $\square$
- **Proof of Corollary 1.3:** By Pudlák [Pud03] and Atserias–Bonet [AB04, Theorem 4], if the reflection principle of a Cook–Reckhow proof system $P$ admits uniformly constructible polynomial-size refutations in any proof system $Q$ having feasible interpolation, then $(\mathrm{SAT}^*, \mathrm{REF}_P)$ is polynomially separable (and $P$ is weakly automatable). Applying this to $P = \mathrm{tree\text{-}CP}$ contradicts Corollary 1.1 under Decision-LWE. $\square$

---

## 6. Proof of Theorem 2: Failure of Feasible Interpolation for Tree-Like $\mathrm{CP}_2$ and $\mathrm{Th}(k)$ ($k \ge 2$)

Fix $n \ge 2$ and parameters $(q, L_q, m, B, \alpha)$ as in Section 2.3. Define the auxiliary bit-widths:
$$L_m := \lceil \log_2 m \rceil, \quad L_B := \lceil \log_2(2 B + 1) \rceil, \quad L_w := \lceil \log_2(n q + 3) \rceil, \quad L_d := \lceil \log_2(2 m B + 1) \rceil, \quad L_{k_3} := \lceil \log_2(n q + 4) \rceil,$$
and shift constants $d_{\mathrm{base}} := \lfloor q/2 \rfloor - m B > 0$ and $C_{\mathrm{shift}} := n q + 2$, together with adder bit-widths (all $O(\log n)$):
$$W_1 := \lceil \log_2(2 m \cdot 2^{L_q} + q \cdot 2^{L_m} + 1) \rceil, \qquad W_2 := \lceil \log_2(n \cdot 2^{2 L_q} + 2^{L_B} + 2q + 2^{L_q} + B + q \cdot 2^{L_w} + 1) \rceil,$$
$$W_3 := \lceil \log_2(2^{L_q} + q C_{\mathrm{shift}} + n \cdot 2^{2 L_q} + q + 2^{L_d} + q \cdot 2^{L_{k_3}} + 1) \rceil, \qquad W_B := L_B + 1, \qquad W_d := L_d + 1.$$

### 6.1 Construction of the Split 3-CNF $\Phi_n(x, y, z) = A_n(x, z) \wedge B_n(y, z)$

**Shared variables $z$:** Binary encodings of $A = (A_{i,j,a})_{i \in [m], j \in [n], 0 \le a < L_q}$, $u = (u_{i,a})_{i \in [m], 0 \le a < L_q}$, $c_1 = (c_{1,j,a})_{j \in [n], 0 \le a < L_q}$, and $c_2 = (c_{2,a})_{0 \le a < L_q}$. Write $A_{ij} := \sum_a 2^a A_{i,j,a}$, $u_i := \sum_a 2^a u_{i,a}$, $c_{1,j} := \sum_a 2^a c_{1,j,a}$, $c_2 := \sum_a 2^a c_{2,a}$. Note $|z| = (m n + m + n + 1) L_q = O(n^2 \log^2 n)$.

**Left formula $A_n(x, z)$ (uses ONLY variables in $x \cup z$):**  
The $x$-variables consist of $r = (r_i)_{i \in [m]}$, $k_1 = (k_{1,j,b})_{j \in [n], 0 \le b < L_m}$, $k_2 = (k_{2,b})_{0 \le b < L_m}$, product bits $p_{i,j,a}$ ($i \in [m], j \in [n], 0 \le a < L_q$) and $g_{i,a}$ ($i \in [m], 0 \le a < L_q$), plus ripple-carry adder auxiliaries. The clauses of $A_n(x, z)$ are:
1. For all $i \in [m], j \in [n], 0 \le a < L_q$: $\mathrm{AND}(r_i, A_{i,j,a}; p_{i,j,a})$.
2. For each $j \in [n]$, the width-$W_1$ 3-CNF adder encoding (Lemma 3.3) of
   $$E^{(1)}_j(x, z) := \sum_{i=1}^m \sum_{a=0}^{L_q - 1} 2^a p_{i,j,a} - c_{1,j} - q k_{1,j} = 0.$$
3. For all $i \in [m], 0 \le a < L_q$: $\mathrm{AND}(r_i, u_{i,a}; g_{i,a})$.
4. The width-$W_1$ 3-CNF adder encoding of
   $$E^{(2)}_{\mathrm{lin}}(x, z) := \sum_{i=1}^m \sum_{a=0}^{L_q - 1} 2^a g_{i,a} - c_2 - q k_2 = 0.$$

**Right formula $B_n(y, z)$ (uses ONLY variables in $y \cup z$):**  
The $y$-variables consist of $s = (s_{j,b})_{j \in [n], 0 \le b < L_q}$ (representing $s_j = \sum_b 2^b s_{j,b}$), shifted error bits $\tilde{e}_i = (\tilde{e}_{i,b})_{0 \le b < L_B}$ and slacks $\delta_i = (\delta_{i,b})_{0 \le b < L_B}$ ($i \in [m]$, representing $e_i := \tilde{e}_i - B$), shifted quotient bits $\tilde{w}_i = (\tilde{w}_{i,b})_{0 \le b < L_w}$ ($i \in [m]$, representing $w_i := \tilde{w}_i - 2$), shifted decryption-gap bits $\tilde{d} = (\tilde{d}_b)_{0 \le b < L_d}$ and slack $\gamma = (\gamma_b)_{0 \le b < L_d}$ (representing $d := d_{\mathrm{base}} + \tilde{d}$), shifted quotient bits $\tilde{k}_3 = (\tilde{k}_{3,b})_{0 \le b < L_{k_3}}$ (representing $k_3 := \tilde{k}_3 - C_{\mathrm{shift}}$), product bits $q_{i,j,a,b}$ ($i \in [m], j \in [n], 0 \le a, b < L_q$) and $h_{j,a,b}$ ($j \in [n], 0 \le a, b < L_q$), plus ripple-carry adder auxiliaries. The clauses of $B_n(y, z)$ are:
1. Range checks (width $W_B$): $\tilde{e}_i + \delta_i = 2 B$ for all $i \in [m]$; and (width $W_d$): $\tilde{d} + \gamma = 2 m B$.
2. For all $i \in [m], j \in [n], 0 \le a, b < L_q$: $\mathrm{AND}(A_{i,j,a}, s_{j,b}; q_{i,j,a,b})$.
3. For each $i \in [m]$, the width-$W_2$ 3-CNF adder encoding of (all summands nonnegative!)
   $$E^{(3)}_i(y, z) := \sum_{j=1}^n \sum_{a=0}^{L_q-1} \sum_{b=0}^{L_q-1} 2^{a+b} q_{i,j,a,b} + \tilde{e}_i + 2 q - u_i - B - q \tilde{w}_i = 0.$$
   (Notice that $2^b \sum_{a=0}^{L_q-1} 2^a q_{i,j,a,b}$ is encoded by `pad_shift` of the $L_q$-bit vector $(q_{i,j,0,b}, \dots, q_{i,j,L_q-1,b})$ shifted left by $b$ into width $W_2$.)
4. For all $j \in [n], 0 \le a, b < L_q$: $\mathrm{AND}(c_{1,j,a}, s_{j,b}; h_{j,a,b})$.
5. The width-$W_3$ 3-CNF adder encoding of (all summands nonnegative!)
   $$E^{(4)}_{\mathrm{lin}}(y, z) := c_2 + q C_{\mathrm{shift}} - \sum_{j=1}^n \sum_{a=0}^{L_q-1} \sum_{b=0}^{L_q-1} 2^{a+b} h_{j,a,b} - d_{\mathrm{base}} - \tilde{d} - q \tilde{k}_3 = 0.$$

**Strict split property and formula size:** By construction, every clause of $A_n(x, z)$ mentions only variables in $x \cup z$, every clause of $B_n(y, z)$ mentions only variables in $y \cup z$, $x \cap y = x \cap z = y \cap z = \emptyset$, and every clause has width $\le 3$. Counting clauses: $A_n$ has $O(m n L_q + n m W_1) = O(n^2 \log^2 n)$ clauses, and $B_n$ is dominated by the $m$ equations $E^{(3)}_i$ (each summing $n L_q + 2$ width-$W_2$ terms), giving $O(m n L_q W_2) = O(n^2 \log^3 n)$ variables and clauses in total.

### 6.2 Completeness of $A_n$ on $\mathcal{D}_0$ and $B_n$ on $\mathcal{D}_1$

1. **Valid $\mathrm{Enc}(0)$ ($z \sim \mathcal{D}_0$):** Set $r = r_0$, $k_{1,j} = (\sum_i A_{ij} r_{0,i} - c_{1,j})/q \in \{0, \dots, m - 1\} \subseteq [0, 2^{L_m}-1]$, $k_2 = (\sum_i u_i r_{0,i} - c_2)/q \in \{0, \dots, m - 1\}$, $p_{i,j,a} = r_{0,i} \wedge A_{i,j,a}$, $g_{i,a} = r_{0,i} \wedge u_{i,a}$. Every sum in $A_n$ is strictly less than $2^{W_1}$, so no adder overflows and $A_n(x, z)$ is satisfied.
2. **Valid $\mathrm{Enc}(1)$ ($z \sim \mathcal{D}_1$) with $\|e^*\|_\infty \le B$:** Set $s = s^* \in [0, q-1]^n$, $\tilde{e}_i = e_i^* + B \in [0, 2B]$, $\delta_i = 2B - \tilde{e}_i \in [0, 2B]$, $d^* = \lfloor q/2 \rfloor + \sum_i r_{0,i} e_i^*$, $\tilde{d} = d^* - d_{\mathrm{base}} \in [0, 2 m B]$, $\gamma = 2 m B - \tilde{d} \in [0, 2 m B]$, $q_{i,j,a,b} = A_{i,j,a} \wedge s_{j,b}^*$, and $h_{j,a,b} = c_{1,j,a} \wedge s_{j,b}^*$. Check the exact integer quotient ranges:
   - For $w_i^* := (\sum_j A_{ij} s_j^* + e_i^* - u_i)/q \in \mathbb{Z}$:
     $$-2 q \;<\; -(q - 1) - B \;\le\; q w_i^* \;\le\; n(q-1)^2 + B \;<\; n q^2$$
     (since $B = n < q - 1$ and $n(q-1)^2 + B = n q^2 - 2nq + 2n < n q^2$), so $w_i^* \in \{-1, \dots, n q - 1\}$ and $\tilde{w}_i^* := w_i^* + 2 \in \{1, \dots, n q + 1\} \subseteq [0, 2^{L_w} - 1]$.
   - For $k_3^* := (c_2 - \sum_j c_{1,j} s_j^* - d^*)/q \in \mathbb{Z}$:
     $$-q(n q + 1) \;<\; -n(q-1)^2 - (\lfloor q/2 \rfloor + m B) \;\le\; q k_3^* \;\le\; (q - 1) - d_{\mathrm{base}} \;<\; q$$
     (since $\lfloor q/2 \rfloor + m B < q$ and $d_{\mathrm{base}} > 0$), so $k_3^* \in \{-n q, \dots, 0\}$ and $\tilde{k}_3^* := k_3^* + C_{\mathrm{shift}} \in \{2, \dots, n q + 2\} \subseteq [0, 2^{L_{k_3}} - 1]$.
   All sums are strictly less than $2^{W_2}$ (resp. $2^{W_3}$, $2^{W_B}$, $2^{W_d}$), so no adder overflows and $B_n(y, z)$ is satisfied.

### 6.3 Tree-Like Syntactic $\mathrm{CP}_2$ Refutation of $\Phi_n(x, y, z)$ (Total Rank 3)

We now construct an explicit, uniformly generated, strictly tree-like $\mathrm{CP}_2$ refutation of $\Phi_n(x, y, z)$ (which by soundness also establishes unconditional unsatisfiability of $\Phi_n(x, y, z)$ for **all** $z \in \{0,1\}^{|z|}$, including malformed $z$ with entries $\ge q$!).

Define the pure degree-2 multilinear polynomial (with zero constant term):
$$M_0(x, y) := \sum_{i=1}^m r_i \tilde{w}_i - 2 \sum_{i=1}^m r_i - \sum_{j=1}^n k_{1,j} s_j + k_2 + \tilde{k}_3.$$
(Note that every $r_i, k_{1,j,b}, k_{2,b} \in x$ and every $\tilde{w}_{i,b}, s_{j,b}, \tilde{k}_{3,b} \in y$, so $M_0$ is automatically multilinear of degree $2$!)

**Step A (Core degree-2 bilinear identity $R(x, y) = 0$).**  
For each sign $\sigma \in \{+1, -1\}$, we derive the degree-2 inequality $\sigma \cdot R(x, y) \ge 0$, where
$$R(x, y) := \sum_{i=1}^m r_i (\tilde{e}_i - B) - d_{\mathrm{base}} - \tilde{d} - q M_0(x, y) + q C_{\mathrm{shift}},$$
using **CG rank $1$**, **LS rank $1$**, and **total rank $2$** as follows:
1. For each $i \in [m]$: derive $\sigma E^{(3)}_i(y, z) \ge 0$ in tree-like $\mathrm{CP}$ (CG rank $1$, Lemma 3.3), then apply a syntactic $\mathrm{LS}$ lift by $r_i$ (LS rank $1$), giving
   $$\sigma \left( \sum_{j,a,b} 2^{a+b} r_i q_{i,j,a,b} + r_i \tilde{e}_i + 2 q r_i - r_i u_i - B r_i - q r_i \tilde{w}_i \right) \ge 0.$$
2. For each $j \in [n]$ and $0 \le b < L_q$: derive a fresh tree-like $\mathrm{CP}$ copy of $(-\sigma) E^{(1)}_j(x, z) \ge 0$ (CG rank $1$), apply an $\mathrm{LS}$ lift by $s_{j,b}$ (LS rank $1$), and scale by $2^b$, giving
   $$\sigma \left( -\sum_{i,a} 2^{a+b} p_{i,j,a} s_{j,b} + 2^b c_{1,j} s_{j,b} + q \cdot 2^b k_{1,j} s_{j,b} \right) \ge 0.$$
3. For every $(i, j, a, b) \in [m] \times [n] \times \{0, \dots, L_q-1\}^2$: apply the **6-line Syntactic $\mathrm{LS}$ Associativity Lemma (Lemma 4.2)** to $\mathrm{AND}(r_i, A_{i,j,a}; p_{i,j,a})$ (in $A_n$) and $\mathrm{AND}(A_{i,j,a}, s_{j,b}; q_{i,j,a,b})$ (in $B_n$), scaled by $2^{a+b}$ (CG rank $0$, LS rank $1$):
   $$\sigma \cdot 2^{a+b} (p_{i,j,a} s_{j,b} - r_i q_{i,j,a,b}) \ge 0.$$
4. Derive $\sigma E^{(2)}_{\mathrm{lin}}(x, z) \ge 0$ in tree-like $\mathrm{CP}$ (CG rank $1$), and for each $i \in [m], 0 \le a < L_q$ apply **Lemma 4.1** to $\mathrm{AND}(r_i, u_{i,a}; g_{i,a})$ scaled by $2^a$ to derive $\sigma \cdot 2^a (r_i u_{i,a} - g_{i,a}) \ge 0$ (CG rank $0$, LS rank $1$). Their sum cancels every $g_{i,a}$ and gives
   $$\sigma \left( \sum_{i=1}^m r_i u_i - c_2 - q k_2 \right) \ge 0.$$
5. Derive $\sigma E^{(4)}_{\mathrm{lin}}(y, z) \ge 0$ in tree-like $\mathrm{CP}$ (CG rank $1$), and for each $j \in [n], 0 \le a, b < L_q$ apply **Lemma 4.1** to $\mathrm{AND}(c_{1,j,a}, s_{j,b}; h_{j,a,b})$ scaled by $2^{a+b}$ to derive $\sigma \cdot 2^{a+b} (h_{j,a,b} - c_{1,j,a} s_{j,b}) \ge 0$ (CG rank $0$, LS rank $1$). Their sum cancels every $h_{j,a,b}$ and gives
   $$\sigma \left( c_2 + q C_{\mathrm{shift}} - \sum_{j=1}^n c_{1,j} s_j - d_{\mathrm{base}} - \tilde{d} - q \tilde{k}_3 \right) \ge 0.$$
6. Sum all terms from (1)–(5) via a balanced binary tree of additions:
   - $\sum_{i,j,a,b} 2^{a+b} r_i q_{i,j,a,b}$ from (1) and $-\sum_{i,j,a,b} 2^{a+b} p_{i,j,a} s_{j,b}$ from (2) cancel identically with (3);
   - $-\sum_i r_i u_i$ from (1) cancels with $+\sum_i r_i u_i$ from (4);
   - $+\sum_j c_{1,j} s_j$ from (2) cancels with $-\sum_j c_{1,j} s_j$ from (5);
   - $-c_2$ from (4) cancels with $+c_2$ from (5);
   leaving **exactly** $\sigma \cdot R(x, y) \ge 0$!

**Step B (Bounding $\sum_i r_i(\tilde{e}_i - B)$ and $\tilde{d}$, and final degree-2 Chvátal–Gomory division by $q$).**  
We build two disjoint subtrees for the upper and lower bounds on $q M_0(x, y)$:

- **Subtree 1 (deriving $-M_0(x, y) \ge -C_{\mathrm{shift}} + 1$):**
  1. Start with $+R(x, y) \ge 0$ from Step A ($\sigma = +1$):
     $$\sum_{i=1}^m r_i \tilde{e}_i - B \sum_{i=1}^m r_i - \tilde{d} - q M_0(x, y) \;\ge\; d_{\mathrm{base}} - q C_{\mathrm{shift}}.$$
  2. For each $i \in [m]$: from the range-check gadget $\tilde{e}_i + \delta_i = 2 B$ (Lemma 3.3, CG rank $1$) plus $\sum_b 2^b (\delta_{i,b} \ge 0)$, derive $2 B - \tilde{e}_i \ge 0$. Apply a syntactic $\mathrm{LS}$ lift by $r_i$ (LS rank $1$) to obtain $2 B r_i - r_i \tilde{e}_i \ge 0$, and add $B(-r_i \ge -1)$ to obtain $B r_i - r_i \tilde{e}_i \ge -B$.
  3. Add $\sum_{b=0}^{L_d - 1} 2^b (\tilde{d}_b \ge 0)$ (giving $\tilde{d} \ge 0$).
  4. Summing (1)–(3) cancels all $r_i \tilde{e}_i$, $B r_i$, and $\tilde{d}$ terms identically, leaving:
     $$-q M_0(x, y) \;\ge\; d_{\mathrm{base}} - m B - q C_{\mathrm{shift}} \;=\; (\lfloor q/2 \rfloor - 2 m B) - q C_{\mathrm{shift}}.$$
     Since $1 \le \lfloor q/2 \rfloor - 2 m B < q$ (Lemma 2.4(2)), applying **degree-2 Chvátal–Gomory division by $q$** (CG rank $2$, LS rank $1$, **total rank $3$**) yields:
     $$-M_0(x, y) \;\ge\; -C_{\mathrm{shift}} + 1.$$

- **Subtree 2 (deriving $M_0(x, y) \ge C_{\mathrm{shift}}$):**
  1. Start with a fresh copy of $-R(x, y) \ge 0$ from Step A ($\sigma = -1$):
     $$-\sum_{i=1}^m r_i \tilde{e}_i + B \sum_{i=1}^m r_i + \tilde{d} + q M_0(x, y) \;\ge\; -d_{\mathrm{base}} + q C_{\mathrm{shift}}.$$
  2. For each $i \in [m]$: lift $\tilde{e}_i = \sum_b 2^b \tilde{e}_{i,b} \ge 0$ by $r_i$ (LS rank $1$) to get $r_i \tilde{e}_i \ge 0$, and add $B(-r_i \ge -1)$ to get $r_i \tilde{e}_i - B r_i \ge -B$.
  3. From the range-check gadget $\tilde{d} + \gamma = 2 m B$ (Lemma 3.3, CG rank $1$) plus $\gamma \ge 0$, derive $-\tilde{d} \ge -2 m B$.
  4. Summing (1)–(3) cancels all $r_i \tilde{e}_i$, $B r_i$, and $\tilde{d}$ terms identically, leaving:
     $$q M_0(x, y) \;\ge\; q C_{\mathrm{shift}} - (d_{\mathrm{base}} + 3 m B) \;=\; q C_{\mathrm{shift}} - (\lfloor q/2 \rfloor + 2 m B).$$
     Since $0 < \lfloor q/2 \rfloor + 2 m B \le q - 1$ (Lemma 2.4(2)), applying **degree-2 Chvátal–Gomory division by $q$** (**total rank $3$**) yields:
     $$M_0(x, y) \;\ge\; C_{\mathrm{shift}}.$$

- **Root:** Adding $(-M_0(x, y) \ge -C_{\mathrm{shift}} + 1)$ and $(M_0(x, y) \ge C_{\mathrm{shift}})$ yields $0 \ge 1$.

**Proof complexity bounds:** In each of the two subtrees, $E^{(3)}_i$ ($i \in [m]$) takes $O(m n L_q W_2) = O(n^2 \log^3 n)$ lines, $E^{(1)}_j$ ($j \in [n]$, duplicated $L_q$ times for $b = 0, \dots, L_q-1$) takes $O(n L_q \cdot m W_1) = O(n^2 \log^3 n)$ lines, and Lemma 4.2 over all $(i, j, a, b)$ takes $O(m n L_q^2) = O(n^2 \log^3 n)$ lines. Thus the entire refutation $\Pi_n$ is strictly tree-like, uniformly constructible in deterministic polynomial time, has $O(n^2 \log^3 n)$ lines, depth $O(\log n)$, CG rank $2$, LS rank $1$, **total rank $3$**, max sparsity $O(m n L_q^2) = O(n^2 \log^3 n)$ monomials per line, max coefficient magnitude $O(2^{W_3} + n q^2 + 2^{L_q} q m) = O(n^7 \log n)$ ($O(\log n)$ bits), and total bit-size $S_2(n) = O(n^4 \log^7 n) = \mathrm{poly}(n)$.

### 6.4 Proof of Corollary 2.1 (Failure of Feasible Interpolation for Tree-Like $\mathrm{CP}_2$ and $\mathrm{Th}(k)$, $k \ge 2$)

Let $P$ be any proof system (syntactic or semantic) simulating tree-like $\mathrm{CP}_2$ — in particular tree-like $\mathrm{CP}_2$, DAG-like $\mathrm{CP}_2$, tree-like semantic $\mathrm{Th}(k)$, or DAG-like semantic $\mathrm{Th}(k)$ for any $k \ge 2$ (by Proposition 2.3), as well as $\mathsf{TC}^0$-Frege, Frege, and Extended Frege. Suppose $P$ admits (non-uniform) classical (resp. quantum) feasible interpolation. Then from the $\mathrm{poly}(n)$-size $P$-refutation of $\Phi_n(x, y, z) = A_n(x, z) \wedge B_n(y, z)$, there exists a polynomial-size classical (resp. quantum) circuit $C_n(z)$ such that:
- for every $z \sim \mathcal{D}_0$: $A_n(x, z)$ is satisfiable (Section 6.2), so $\Pr[C_n(z) = 1] \le 1/3$;
- for every $z \sim \mathcal{D}_1$ with $\|e^*\|_\infty \le B$: $B_n(y, z)$ is satisfiable (Section 6.2), so $\Pr[C_n(z) = 1] \ge 2/3$.

By Lemma 2.5(1), $\Pr[C_n(\mathcal{D}_1) = 1] - \Pr[C_n(\mathcal{D}_0) = 1] \ge \frac{2}{3}(1 - 2 m e^{-\pi n/16}) - \frac{1}{3} = \frac{1}{3} - \mathrm{negl}(n)$. By Lemma 2.5(3), this yields a polynomial-size classical (resp. quantum) circuit distinguishing Decision-LWE$(n, m, q, \chi)$ from uniform with advantage $\ge \frac{1}{6} - \mathrm{negl}(n)$, breaking LWE. (If $P$ has *uniform* feasible interpolation, since $\Pi_n$ is uniformly constructible in deterministic polynomial time, this breaks LWE uniformly.) $\square$

---

## 7. Proof of Theorem 3: Separation Oracles for Semantic $\mathrm{LS}_k$

### 7.1 Taxonomy of Formalizations of `TR05-053` §5's Separation-Oracle Question

Beame, Pitassi, and Segerlind (`TR05-053` §1 p. 2 lines 69–71; §5 p. 19 lines 1023–1025) recall that Lovász–Schrijver [LS91, Theorem 1.4] gives a polynomial-time separation oracle for $N(P)$ (yielding $n^{O(d)}$-time optimization over $N^d(P)$), and ask: *"does semantic $\mathrm{LS}_k$ have a separation oracle, as $\mathrm{LS}$ does?"* Because `TR05-053` §2.2 defines semantic $\mathrm{LS}_k = \mathrm{Th}(k)$ as a *proof system* rather than explicitly naming a single polytope closure operator, we record every natural formalization:

1. **Single-step semantic $\mathrm{Th}(k)$ verification:** Deciding whether a candidate $k$-threshold inequality $L_3$ is semantically entailed over $\{0,1\}^N$ by two premises $L_1, L_2$ is trivially $\mathsf{coNP}$-complete even for $k = 1$ (testing whether $a^T x \ge b$ and $-a^T x \ge -b$ entail $0 \ge 1$ is literally the complement of 0-1 Equality Knapsack).
2. **Unbounded-fan-in 1-round semantic closure:** The intersection of all $k$-threshold inequalities semantically valid on $P \cap \{0,1\}^N$ equals $\mathrm{conv}(P \cap \{0,1\}^N)$ (already for $k = 1$), whose separation is trivially $\mathsf{NP}$-hard via 3-SAT.
3. **Lifted degree-$k$ polytope ($k \ge 2$, round 0):** Separating over the convex hull of degree-$\le k$ monomial vectors $\{(x^S)_{1 \le |S| \le k} : x \in \{0,1\}^N\}$ is the Boolean Quadric / Multilinear Polytope separation problem, classically $\mathsf{NP}$-hard via Max-Cut [Pad89] (and the rank-1 CG closure of the integer quadratic moment hull is strongly $\mathsf{NP}$-hard by Wei–Xu–Yu [WXY26]).
4. **Fan-in-2 constant-round semantic $\mathrm{Th}(k)$ projected to $[0,1]^N$ on 3-CNFs:** Any inequality derived in $r = O(1)$ fan-in-2 semantic steps from a 3-CNF depends on at most $2^r$ clauses (hence at most $3 \cdot 2^r = O(1)$ variables) and is therefore trivially separable in $N^{O(2^r)}$ time by brute force over $2^{3\cdot 2^r}$-sized subcubes.
5. **The non-trivial polyhedral lift-and-project question (analogous to [LS91, Theorem 1.4]):** Does there exist a polynomial-time strong separation oracle (converting a strong separation oracle for a rational polytope $P \subseteq [0,1]^N$ into one for $\mathcal{O}(P)$) for a sound rational polytope tightening operator $\mathcal{O}$ at least as strong as one round of Chvátal–Gomory cuts — i.e., $\mathrm{conv}(P \cap \{0,1\}^N) \subseteq \mathcal{O}(P) \subseteq \mathrm{CG}(P)$ — noting that `TR05-053` §1 (p. 2, line 96) states *"Chvátal's Cutting Planes proof system is a special case of $\mathrm{LS}_1$"* and $\mathrm{LS}_1 \subseteq \mathrm{LS}_2 \subseteq \cdots \subseteq \mathrm{LS}_k$?

### 7.2 LWE-Hardness of Strong Separation Oracles (3-CNF Rank 2 and Direct Polytope Rank 1)

**Theorem 3 (No Polynomial-Time Strong Separation Oracle under Decision-LWE).**  
Let $\mathcal{O}$ be any rational polytope tightening operator on $[0,1]^N$ that preserves polynomial facet complexity (if $P \subseteq [0,1]^N$ has facet complexity $\varphi$, then $\mathcal{O}(P)$ has facet complexity $\mathrm{poly}(N, \varphi)$) and satisfies
$$\mathrm{conv}(P \cap \{0,1\}^N) \;\subseteq\; \mathcal{O}(P) \;\subseteq\; \mathrm{CG}(P)$$
for every rational polytope $P \subseteq [0,1]^N$. (This holds for $\mathrm{CG}$, split closure, degree-$k$ Chvátal closure, and any polynomial-bit-length rank-1 semantic $\mathrm{LS}_k$ operator containing $\mathrm{CG}$.)

1. *(3-CNF polytopes, 2 rounds)* For the 3-CNF LP polytope $P(\alpha_z) \subseteq [0,1]^N$ of Theorem 1 ($N = O(n^2 \log^2 n)$, facet complexity $\varphi = O(N)$):
   - if $z \sim \mathcal{D}_0$, then $\mathcal{O}^2(P(\alpha_z)) \neq \emptyset$ (it contains an integral vertex in $\{0,1\}^N$);
   - if $z \sim \mathcal{D}_1$ and $\|e^*\|_\infty \le B$, then $\mathcal{O}^2(P(\alpha_z)) \subseteq \mathrm{CG}^2(P(\alpha_z)) = \emptyset$.
   Hence deciding non-emptiness of $\mathcal{O}^2(P(\alpha_z))$ (even under the promise that $P \cap \{0,1\}^N \neq \emptyset$ or $\mathrm{CG}^2(P) = \emptyset$) is Decision-LWE-hard against classical and quantum polynomial-size circuits.
2. *(Low-weight direct polytopes, 1 round)* For the explicit $N_0$-variable polytope $Q_z \subseteq [0,1]^{N_0}$ ($N_0 = m + (n+1) L_m = O(n \log n)$, $O(\log n)$-bit coefficients) defined directly by the $n + 1$ linear equations $E^{(1)}_j(r, k_1) = 0$ ($j \in [n]$) and $E^{(2)}(r, k_2) = 0$:
   - if $z \sim \mathcal{D}_0$, then $\mathcal{O}(Q_z) \neq \emptyset$;
   - if $z \sim \mathcal{D}_1$ and $\|e^*\|_\infty \le B$, then $\mathcal{O}(Q_z) \subseteq \mathrm{CG}^1(Q_z) = \emptyset$.
   Hence deciding non-emptiness of $\mathcal{O}(Q_z)$ (even under the promise that $Q \cap \{0,1\}^{N_0} \neq \emptyset$ or $\mathrm{CG}^1(Q) = \emptyset$) is Decision-LWE-hard.
3. *(No strong separation oracle)* Consequently, under Decision-LWE, **$\mathcal{O}$ admits no polynomial-time deterministic (or low-error randomized/quantum, with per-query error $\le 1/(3T)$ across $T = \mathrm{poly}(n)$ adaptive queries) strong separation oracle** (mapping a strong separation oracle for $P$ to one for $\mathcal{O}(P)$).

*Proof.*
(1) Every step in Subtrees 1 and 2 of Section 5.3 prior to the final division by $q$ has Chvátal rank $\le 1$, so the inequalities $-q L_0(x) \ge d^* - P_+ + q k_3^*$ and $q L_0(x) \ge -(d^* + P_-) - q k_3^*$ are valid on $\mathrm{CG}^1(P(\alpha_z)) \supseteq \mathcal{O}(P(\alpha_z))$. Dividing both by $q$ produces $-L_0(x) \ge k_3^* + 1$ and $L_0(x) \ge -k_3^*$, which are valid on $\mathrm{CG}^2(P(\alpha_z)) \supseteq \mathcal{O}^2(P(\alpha_z))$ and sum to $0 \ge 1$. Hence $\mathcal{O}^2(P(\alpha_z)) = \emptyset$. Conversely, when $z \sim \mathcal{D}_0$, $\alpha_z$ has a $0/1$ satisfying assignment $x^* \in P(\alpha_z) \cap \{0,1\}^N \subseteq \mathcal{O}^2(P(\alpha_z))$.  
(2) On $Q_z$, the equalities $E^{(1)}_j = 0$ and $E^{(2)} = 0$ are already input constraints (Chvátal rank $0$), so the single division by $q$ puts $-L_0(x) \ge k_3^* + 1$ and $L_0(x) \ge -k_3^*$ directly into $\mathrm{CG}^1(Q_z)$, giving $\mathcal{O}(Q_z) \subseteq \mathrm{CG}^1(Q_z) = \emptyset$ when $z \sim \mathcal{D}_1$ and $\|e^*\|_\infty \le B$, while $Q_z \cap \{0,1\}^{N_0} \neq \emptyset$ when $z \sim \mathcal{D}_0$.  
(3) Suppose $\mathcal{O}$ had a polynomial-time deterministic (or randomized/quantum, with per-query failure probability $\le 1/(3T)$ over the $T = \mathrm{poly}(n)$ adaptive oracle calls made by [GLS88, Theorem 6.4.9], e.g. negligible error) strong separation oracle $\mathrm{SSEP}_{\mathcal{O}}$. For $Q_z$ (which has trivial strong separation oracle by evaluating its $2(n+1) + 2 N_0$ explicit linear inequalities), $\mathrm{SSEP}_{\mathcal{O}}$ provides a strong separation oracle for the well-described rational polytope $\mathcal{O}(Q_z)$ of facet complexity $\mathrm{poly}(N_0)$ (and similarly, composing $\mathrm{SSEP}_{\mathcal{O}}$ twice gives one for $\mathcal{O}^2(P(\alpha_z))$). By Grötschel–Lovász–Schrijver [GLS88, Theorem 6.4.9] (which reduces strong non-emptiness to strong separation in oracle-polynomial time for every well-described rational polyhedron, **without** requiring full-dimensionality), and a union bound over the $T$ adaptive queries (total failure probability $\le 1/3$), we decide non-emptiness of $\mathcal{O}(Q_z)$ (and $\mathcal{O}^2(P(\alpha_z))$) in polynomial time with success probability $\ge 2/3$, breaking Decision-LWE by Lemma 2.5(3). $\square$

*(Attribution note: As noted in Section 1.3, concurrent work by Del Pia [Del26, `arXiv:2610.10911v2`] proves the stronger rank-1 LWE-hardness of 0/1 feasibility directly on 3-CNF SAT polytopes, which also implies part (3) via [GLS88, Theorem 6.4.9]; our Theorem 3 recovers the polyhedral impossibility directly from our Regev-PKE formulas alongside the novel proof-complexity results of Theorems 1 and 2.)*

---

## 8. Scope, Limitations, and Mechanical Verification

### 8.1 What Is Not Established

1. **Cryptographic assumption:** Theorems 1, 2, and 3 are conditional on Decision-LWE$(n, m, q, \bar{\Psi}_\alpha)$ (polynomial modulus $q = \Theta(n^3)$, $\alpha q = 3\sqrt{n}$), not on $\mathsf{P} \neq \mathsf{NP}$. Note that separating $(\mathrm{SAT}^*, \mathrm{REF}_{\mathrm{tree\text{-}CP}})$ lies in $\mathsf{NP} \cap \mathsf{coNP}$ on instances promised to be either satisfiable or short-refutable, so $\mathsf{NP}$-hardness of weak automatability is unlikely without collapsing $\mathsf{PH}$.
2. **Unverified semantic proof search:** Corollary 1.2 rules out *weak automatability* (any Cook–Reckhow system simulating `tree-CP` having an automating algorithm) and any solver that rejects satisfiable formulas. For an *unverified* algorithm outputting arbitrary garbage on satisfiable formulas and outputting uncheckable semantic $\mathrm{Th}(k)$ proofs on unsatisfiable formulas, ruling it out requires always-unsatisfiable instances with superpolynomial lower bounds for $\mathrm{Th}(k)$, which remains a major open problem for DAG-like $\mathrm{Th}(k)$ ($k \ge 2$).
3. **`TR05-053` §5 Question 2:** Superpolynomial lower bounds for tree-like semantic $\mathrm{LS}_k = \mathrm{Th}(k)$ refutations of random 3-CNFs remain open.

### 8.2 Exact Mechanical Verification (`verify.py`)

The standalone pure-stdlib exact-arithmetic verifier `targets/beame-segerlind-tr05-053-semantic-lsk-oracle/verify.py` (zero floating-point arithmetic, zero `random`, zero third-party packages; verified clean under `.venv/bin/python -B -W error -u`) independently checks:
1. **Suite 1:** All exact parameter inequalities of Lemma 2.4 for every $n \in \{2, \dots, 150\}$.
2. **Suite 2:** Exhaustive truth tables and exact tree-like syntactic derivations for all 3-CNF gadgets (Lemmas 3.1, 3.2, 4.1) and the **6-line Syntactic $\mathrm{LS}$ Associativity Lemma (Lemma 4.2)** on all $2^5 = 32$ assignments.
3. **Suite 3 (Theorem 1):** Complete 3-CNF generation, SAT witness verification on `Enc(0)`, and independent line-by-line syntactic verification of the **tree-like $\mathrm{CP}$ refutation (Chvátal rank $2$, strict fan-out $\le 1$, final line $0 \ge 1$)** on `(n=2, m=6, q=67, B=2)` (12,053 steps, depth 21, max coeff 14 bits), `(n=3, m=10, q=101, B=2)` (30,861 steps, depth 24, max coeff 16 bits), and the full asymptotic $n = 2$ regime `(n=2, m=34, q=809, B=2)` (91,037 steps, depth 29, max coeff 24 bits).
4. **Suite 4 (Theorem 2):** Complete split 3-CNF $\Phi_n(x, y, z) = A_n(x, z) \wedge B_n(y, z)$ generation with ALL of $z = (A, u, c_1, c_2)$ as propositional variables, independent check of strict $x$/$y$/$z$ disjointness, SAT witness checks on both deterministic and extremal boundary Regev instances, and independent line-by-line syntactic verification of the **tree-like $\mathrm{CP}_2$ ($\subseteq \mathrm{Th}(2)$) refutation (CG rank $2$, LS rank $1$, total rank $3$, strict fan-out $\le 1$, multilinear degree $\le 2$, final line $0 \ge 1$)** on `(n=2, m=5, q=53, B=2)` (144,529 steps, depth 35, max coeff 16 bits) and `(n=3, m=6, q=73, B=2)` (301,076 steps, depth 40, max coeff 18 bits).
5. **Suite 5 (Theorem 3 & LHL):** Exact Chvátal rank-1 refutations of $Q_z$ on `(n=3, m=10, q=101, B=2)` (53 steps, max coeff 17 bits) and `(n=2, m=34, q=809, B=2)` (133 steps, max coeff 25 bits), plus exhaustive exact-`Fraction` verification of the Leftover Hash Lemma collision identity over all $3^6 = 729$ matrices in $\mathbb{F}_3^{3 \times 2}$.

---

## References

- **[AB04]** A. Atserias and M. L. Bonet, *On the automatizability of resolution and related propositional proof systems*, Information and Computation 189(2):182–201, 2004.
- **[ACG24]** N. Arteche, G. Carenini, and M. Gray, *Quantum automating $\mathsf{TC}^0$-Frege is LWE-hard*, CCC 2024 / ECCC TR24-029 / `arXiv:2402.10351v2` (rev. 2025).
- **[BDG+04]** M. L. Bonet, C. Domingo, R. Gavaldà, A. Maciel, and T. Pitassi, *Non-automatizability of bounded-depth Frege proofs*, Computational Complexity 13(1–2):47–68, 2004.
- **[BLPRS13]** Z. Brakerski, A. Langlois, C. Peikert, O. Regev, and D. Stehlé, *Classical hardness of learning with errors*, STOC 2013, pp. 575–584.
- **[BPR00]** M. L. Bonet, T. Pitassi, and R. Raz, *On interpolation and automatization for Frege systems*, SIAM J. Comput. 29(6):1939–1967, 2000.
- **[BPS05/07]** P. Beame, T. Pitassi, and N. Segerlind, *Lower bounds for Lovász-Schrijver systems and beyond, using multiparty communication complexity*, ECCC TR05-053 (May 2005); ICALP 2005, LNCS 3580:1176–1188 (`doi:10.1007/11523468_95`); *SIAM J. Comput.* 37(3):845–869, 2007 (`doi:10.1137/060654645`).
- **[CLL20]** G. Cornuéjols, D. Lee, and Y. Li, *On the rational polytopes with Chvátal rank 1*, Mathematical Programming 179(1–2), 2020.
- **[Das01/05]** S. Dash, *On the matrix cuts of Lovász and Schrijver and their use in integer programming*, PhD thesis, Rice University, 2001; *Exponential lower bounds on the lengths of some classes of branch-and-cut proofs*, Math. Oper. Res. 30(3):678–700, 2005.
- **[Del26]** A. Del Pia, *0/1 integer programming over polytopes of Chvátal rank one is as hard as lattice problems*, `arXiv:2610.10911v2` (Oct 23, 2026).
- **[Eis99]** F. Eisenbrand, *On the membership problem for the elementary closure of a polyhedron*, Combinatorica 19(2):297–300, 1999.
- **[GKMP20]** M. Göös, S. Koroth, I. Mertz, and T. Pitassi, *Automating cutting planes is NP-hard*, STOC 2020, pp. 68–77 (`arXiv:2004.08037`).
- **[GLS88]** M. Grötschel, L. Lovász, and A. Schrijver, *Geometric Algorithms and Combinatorial Optimization*, Springer, 1988.
- **[KP98]** J. Krajíček and P. Pudlák, *Some consequences of cryptographical conjectures for $S^1_2$ and $EF$*, Information and Computation 140(1):82–94, 1998.
- **[Kra97]** J. Krajíček, *Interpolation theorems, lower bounds for proof systems, and independence results for bounded arithmetic*, J. Symbolic Logic 62(2):457–486, 1997.
- **[LS91]** L. Lovász and A. Schrijver, *Cones of matrices and set-functions and 0-1 optimization*, SIAM J. Optim. 1(2):166–190, 1991.
- **[Pad89]** M. Padberg, *The Boolean quadric polytope: some characteristics, facets and relatives*, Math. Program. 45:139–172, 1989.
- **[PS12]** T. Pitassi and N. Segerlind, *Exponential lower bounds and integrality gaps for tree-like Lovász–Schrijver procedures*, SIAM J. Comput. 41(1):128–159, 2012 (`doi:10.1137/100816833`).
- **[Pud97]** P. Pudlák, *Lower bounds for resolution and cutting plane proofs and monotone computations*, J. Symbolic Logic 62(3):981–998, 1997.
- **[Pud99]** P. Pudlák, *On the complexity of the propositional calculus*, in *Sets and Proofs*, Logic Colloquium '97, Cambridge Univ. Press, pp. 197–218, 1999.
- **[Pud03]** P. Pudlák, *On reducibility and symmetry of disjoint NP pairs*, Theoretical Computer Science 295(1–3):323–339, 2003.
- **[Reg09]** O. Regev, *On lattices, learning with errors, random linear codes, and cryptography*, J. ACM 56(6):34:1–34:40, 2009.
- **[WXY26]** L. Wei, T. Xu, and K. Yu, *On the Chvátal–Gomory closure of integer quadratic programs*, `arXiv:2610.34053v1` (Oct 25, 2026).
