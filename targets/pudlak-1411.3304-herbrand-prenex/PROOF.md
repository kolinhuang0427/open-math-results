# Complete Resolution of Pudlák's Problem 1 on Provability vs. Polynomial Reducibility of Herbrand Consistency Search

## 1. Primary Source, Verbatim Statement, and Main Results

- **Primary source:** Pavel Pudlák, *"On the complexity of finding falsifying assignments for Herbrand disjunctions"*, [`arXiv:1411.3304v1`](https://arxiv.org/abs/1411.3304v1), published in *Archive for Mathematical Logic* **54**(7–8), 769–783 (2015), `DOI:10.1007/s00153-015-0439-6` (local TeX source: `tools/.arxiv_cache/eprint/1411.3304/hcon.tex`).

### Verbatim Problem Statement (`hcon.tex`, §6 Conclusions, `problem1`, L920–931)

> **Problem 1.** Let $\Phi$ and $\Psi$ be consistent sentences in prenex forms. Suppose that $\Phi \vdash \Psi$. Is then $\mathrm{HCS}(\Psi)$ polynomially reducible to $\mathrm{HCS}(\Phi)$?
>
> We have only been able to solve the problem in two special cases: for universal sentences $\Psi$ and for existential sentences $\Psi$. If the answer is negative, then the concept of Herbrand consistency is not well-behaved. In such a case it would be better to compare the provability of $\Phi \to \Psi$ with the reducibility of $\mathrm{HCS}(\Psi)$ to $\mathrm{HCS}(\alpha)$ for all prenex sentences $\alpha$ derivable from $\Phi$.

### Definitions (`hcon.tex`, §2 Preliminaries, L141–252)

We work in first-order logic without equality, with constants and function symbols (`hcon.tex`, L141). (Every model constructed in Section 3 interprets the binary predicate symbol `=` as true set-theoretic identity, so Theorem 1 and Corollary 1.1 hold identically in first-order logic *with* built-in equality as well.)

- **Skolemization (`L160–172`):** For a sentence in prenex form $\Phi = \forall\bar{x}\exists\bar{y}\forall\bar{z}\exists\bar{u}\dots\,\phi(\bar{x},\bar{y},\bar{z},\bar{u},\dots)$, its Skolemization $Sk(\Phi)$ replaces each existentially quantified variable by a fresh Skolem function symbol applied to all preceding universally quantified variables:
  $$
  Sk(\Phi) \;:=\; \forall\bar{x}\forall\bar{z}\dots\,\phi\big(\bar{x},\bar{f}(\bar{x}),\bar{z},\bar{g}(\bar{x},\bar{z}),\dots\big).
  $$
- **Herbrand Consistency Search (`Definition 1`, `L178–191`):** Let $\Phi$ be a consistent prenex sentence, and let $\phi(x_1,\dots,x_k)$ be the quantifier-free matrix of $Sk(\Phi)$. The total polynomial search problem $\mathrm{HCS}(\Phi) \in \mathrm{TFNP}$ asks: given terms $\tau_{ij}$ ($i=1,\dots,n$; $j=1,\dots,k$) in the language of $\phi$, find a propositional truth assignment to the atomic subformulas occurring in $\bigwedge_{i=1}^n \phi(\tau_{i1},\dots,\tau_{ik})$ making this conjunction true. We also denote by $\mathrm{HCS}_{\mathrm{DAG}}(\Phi)$ the strictly stronger variant in which the input terms $\tau_{ij}$ may be represented as a compressed directed acyclic graph (DAG / term circuit) of shared subterms.
- **Polynomial reducibility (`L242–252`):** A total polynomial search problem $R \in \mathrm{TFNP}$ is *polynomially reducible* to $S \in \mathrm{TFNP}$ ($R \le_p S$) if $R$ is solvable in deterministic polynomial time with an oracle returning a valid solution to $S$ on each queried instance, and *many-one polynomially reducible* ($R \le_m^p S$) if one oracle query suffices. As Pudlák remarks (`L249–252`), if $\mathrm{P}=\mathrm{NP}$ (indeed, if $\mathrm{TFNP}=\mathrm{FP}$), every search problem trivially reduces to every other one; hence any negative resolution of Problem 1 must assume a complexity separation (at minimum $\mathrm{TFNP} \neq \mathrm{FP}$).

### Summary of Main Theorems

We completely resolve Problem 1 by establishing the exact complexity characterization (`Problem 1 has a positive answer` $\iff \mathrm{TFNP} = \mathrm{FP}$) **and** pinning down the exact quantifier-prefix threshold in the prenex hierarchy ($\Sigma_2$ is unconditionally YES; $\Pi_2$ already separates $\mathrm{FP}$ from all of $\mathrm{TFNP}$ even for logically equivalent sentences $\Phi \dashv\vdash \Psi$ and even under DAG-encoded terms):

> **Theorem 1 (Strong Negative Separation at $\Pi_1 \dashv\vdash \Pi_2$, Tree and DAG Terms).**
> For every total polynomial search problem $R \in \mathrm{TFNP}$, there exist **logically equivalent** consistent sentences $\Phi$ (universal, $\Pi_1$) and $\Psi$ ($\forall^6\exists$, $\Pi_2$) in the same finite first-order signature (so $\Phi \vdash \Psi$ and $\Psi \vdash \Phi$, both without and with built-in equality) such that:
> 1. $\mathrm{HCS}(\Phi) \in \mathrm{FP}$ unconditionally—in fact, $\mathrm{HCS}_{\mathrm{DAG}}(\Phi) \in \mathrm{FP}$ even when input terms are encoded as compressed term DAGs; and
> 2. $R$ is many-one polynomially reducible to $\mathrm{HCS}(\Psi)$ ($R \le_m^p \mathrm{HCS}(\Psi)$).

> **Corollary 1.1 (Exact Equivalence for Pudlák's Problem 1).**
> The following statements are equivalent:
> 1. $\mathrm{TFNP} = \mathrm{FP}$.
> 2. Pudlák's Problem 1 has a positive answer: for all consistent prenex sentences $\Phi, \Psi$ with $\Phi \vdash \Psi$, $\mathrm{HCS}(\Psi) \le_p \mathrm{HCS}(\Phi)$.
> 3. For all logically equivalent consistent prenex sentences $\Phi \in \Pi_1$ and $\Psi \in \Pi_2$ ($\Phi \dashv\vdash \Psi$), $\mathrm{HCS}(\Psi) \le_p \mathrm{HCS}(\Phi)$ (likewise for $\mathrm{HCS}_{\mathrm{DAG}}$).
>
> In particular, assuming the weakest possible hypothesis $\mathrm{TFNP} \neq \mathrm{FP}$ (implied by $\mathrm{PLS} \neq \mathrm{FP}$, $\mathrm{PPAD} \neq \mathrm{FP}$, $\mathrm{PPA} \neq \mathrm{FP}$, $\mathrm{PPP} \neq \mathrm{FP}$, one-way permutations, collision-resistant hashing, or hardness of factoring), **the answer to Problem 1 is NO**, already for logically equivalent $\Pi_1 \dashv\vdash \Pi_2$ sentences and even under DAG term encoding.

> **Theorem 2 (Sharp Quantifier Threshold — Full $\Sigma_2$ Positive Theorem).**
> Let $\Phi$ be any consistent prenex sentence and let $\Psi = \exists y_1\dots\exists y_q\,\forall x_1\dots\forall x_p\,\psi(\bar{y},\bar{x})$ be any consistent $\Sigma_2$ sentence such that $\Phi \vdash \Psi$. Then $\mathrm{HCS}(\Psi)$ is many-one polynomially reducible to $\mathrm{HCS}(\Phi)$ ($\mathrm{HCS}(\Psi) \le_m^p \mathrm{HCS}(\Phi)$), for both tree-encoded and DAG-encoded input terms.

Theorem 2 strictly generalizes Pudlák's Proposition (`hcon.tex`, §4, L698–728), which handled only non-interacting $\Sigma_2$ sentences of the form $\exists\bar{y}\forall\bar{x}\,(\phi(\bar{x}) \land \alpha(\bar{y}))$. Together, Theorems 1 and 2 yield a complete classification of Problem 1 across the prenex hierarchy:

| Prenex class of $\Psi$ (given consistent prenex $\Phi \vdash \Psi$) | Is $\mathrm{HCS}(\Psi) \le_p \mathrm{HCS}(\Phi)$? | Reference |
|---|---|---|
| $\Pi_1$ ($\forall^*$) | **YES** unconditionally ($\le_m^p$) | Pudlák (2015), Prop. 4.1 |
| $\Sigma_1$ ($\exists^*$) | **YES** unconditionally (finite) | Pudlák (2015), §4 |
| $\Sigma_2$ ($\exists^*\forall^*$) | **YES** unconditionally ($\le_m^p$, trees & DAGs) | **Theorem 2** |
| $\Pi_2$ ($\forall^*\exists^*$) and higher | **YES $\iff \mathrm{TFNP} = \mathrm{FP}$** (NO under $\mathrm{TFNP}\neq\mathrm{FP}$, even for $\Phi \dashv\vdash \Psi$ & DAGs) | **Theorem 1 & Corollary 1.1** |

---

## 2. Linear-Witness Padding and Explicit Turing Machine Formalization

To avoid any dependence on polynomial arithmetic inside $\Phi$, we first pad an arbitrary $R \in \mathrm{TFNP}$ to have linear witness length $|y| \le |w|$.

### Lemma 2.1 (Linear-Witness Padding and Normalized Single-Tape Verifier)
Let $R \in \mathrm{TFNP}$ be any total polynomial search problem, given by a polynomial-time computable binary relation $R(w_0, y)$ and a polynomial $p_R(m) \ge 1$ such that for every $w_0 \in \{0,1\}^*$ there exists $y \in \{0,1\}^{\le p_R(|w_0|)}$ with $R(w_0, y)$. Define $R_{\mathrm{pad}} \subseteq \{0,1\}^* \times \{0,1\}^*$ by:
- $R_{\mathrm{pad}}(w, y)$ holds iff $|y| \le |w|$ and:
  - if $w$ contains at least one `1`, writing $w = w_0 1 0^k$ (splitting at the rightmost `1`), and $|w| \ge p_R(|w_0|)$, then $R(w_0, y)$ holds;
  - otherwise, $y = \varepsilon$ (the empty string).

Then:
1. $R_{\mathrm{pad}} \in \mathrm{TFNP}$ with witness length bound $|y| \le |w|$ for all $w \in \{0,1\}^*$, and $R \le_m^p R_{\mathrm{pad}}$ via the map $w_0 \mapsto w_0 1 0^{p_R(|w_0|)}$.
2. There exist a constant $d \ge 6$, a polynomial $q(n) \ge n + 1$, and a deterministic one-way-infinite single-tape Turing machine $M$ whose cells (indexed $j = 0,1,2,\dots$) hold $d$ Boolean registers $(Q_1,\dots,Q_d)$ per cell, satisfying:
   - **Initial configuration for $(w, y) \in \{0,1\}^n \times \{0,1\}^m$:** at step $i=0$, for every cell $j \ge 0$:
     - $Q_1(0,j) = 1 \iff (j < n \land w_j = 1)$;
     - $Q_2(0,j) = 1 \iff j = n$ (end-of-$w$ marker);
     - $Q_3(0,j) = 1 \iff (j < m \land y_j = 1)$;
     - $Q_4(0,j) = 1 \iff j = m$ (end-of-$y$ marker);
     - $Q_5(0,j) = 1 \iff j = 0$ (head-present marker);
     - $Q_k(0,j) = 0$ for all $k \in \{6,\dots,d\}$ (reject flag $Q_6$ and state/work registers initialized to $0$).
   - **Local transition:** At each step $i \to i+1$, cell $(i+1,0)$ is given by fixed Boolean functions $\rho_1,\dots,\rho_d$ of the $2d$ bits of cells $(i,0)$ and $(i,1)$, and for every $j \ge 0$, cell $(i+1, j+1)$ is given by fixed Boolean functions $\psi_1,\dots,\psi_d$ of the $3d$ bits of cells $(i,j)$, $(i,j+1)$, and $(i,j+2)$.
   - **Behavior on arbitrary initial $(Q_3, Q_4)$ registers:** Starting from any initial tape where $Q_1, Q_2, Q_5, Q_6, \dots, Q_d$ match $w \in \{0,1\}^n$ as above and $Q_3(0,\cdot), Q_4(0,\cdot) \in \{0,1\}^{\mathbb{N}}$ are **arbitrary**:
     - $M$ first scans $Q_2$ to locate $n$, then scans $Q_4$ across cells $0, 1, \dots, n$ to find the **smallest** index $m \le n$ with $Q_4(0, m) = 1$.
     - If no such $m \le n$ exists, $M$ immediately enters its rejecting state $q_{\mathrm{rej}}$ (setting $Q_6 = 1$ at the head cell) within $q(n)$ steps.
     - If such $m \le n$ exists, let $y := (Q_3(0,0), \dots, Q_3(0, m-1)) \in \{0,1\}^m$ (ignoring $Q_3, Q_4$ at all cells $> m$). $M$ decides $R_{\mathrm{pad}}(w, y)$ within total time $T_M(n) \le q(n)$ steps (visiting only cells $0 \le j \le q(n)$), entering $q_{\mathrm{acc}}$ (leaving $Q_6 = 0$ everywhere) if $R_{\mathrm{pad}}(w, y)$ holds, and entering $q_{\mathrm{rej}}$ (setting $Q_6 = 1$ at the head cell) if $\neg R_{\mathrm{pad}}(w, y)$.
     - **Freezing after halt:** Once $M$ reaches either $q_{\mathrm{acc}}$ or $q_{\mathrm{rej}}$, every cell's $d$ registers remain permanently unchanged at all subsequent steps $i \ge T_M(n)$.

*Proof.* Totality of $R_{\mathrm{pad}}$ is immediate: if $w = w_0 1 0^k$ with $|w| \ge p_R(|w_0|)$, pick $y \in \{0,1\}^{\le p_R(|w_0|)} \subseteq \{0,1\}^{\le |w|}$ with $R(w_0, y)$; otherwise pick $y = \varepsilon$ (length $0 \le |w|$). Given $w_0 \in \{0,1\}^m$, the padded string $w = w_0 1 0^{p_R(m)}$ has length $m + 1 + p_R(m) \ge p_R(m)$, rightmost `1` after $w_0$, and polynomial length in $m$, so any $y$ with $R_{\mathrm{pad}}(w, y)$ satisfies $R(w_0, y)$. Standard single-tape simulation of the polynomial-time decider for $R_{\mathrm{pad}}$ using $d$ Boolean registers per tape square (encoding the finite tape alphabet, head bit $Q_5$, reject bit $Q_6$, and finite-control state bits inside cells holding $Q_5=1$, with self-looping halting transitions in $q_{\mathrm{acc}}$ and $q_{\mathrm{rej}}$) immediately yields properties (2) in time $q(n) = \mathrm{poly}(n)$. $\square$

---

## 3. Proof of Theorem 1 and Corollary 1.1

Fix an arbitrary $R \in \mathrm{TFNP}$ and let $R_{\mathrm{pad}}$, $M$, $d \ge 6$, and polynomial $q(n) \ge n+1$ be given by Lemma 2.1.

### 3.1. Signature and Explicit Sentences $\Phi \in \Pi_1$ and $\Psi \in \Pi_2$

Define the finite first-order signature $\mathcal{L}$ consisting of:
- **Constants:** $0$, $\Lambda$;
- **Unary function symbols:** $S$, $f_0$, $f_1$, $\ell$, $c_0$, $c_1$;
- **Ternary function symbol:** $F$;
- **Unary relation symbols:** $\mathrm{Num}$, $A$;
- **Binary relation symbols:** $=$, $P$, $\mathrm{Step}$;
- **Ternary relation symbols:** $\mathrm{Reach}$, $Q_1, \dots, Q_d$.

Let $x, r, u, v, s, t$ be six distinct variables, write $z := F(x, r, u)$, and write $G := \mathrm{Reach}(r, u, \ell(x))$. Define $\phi(x, r, u, v, s, t)$ to be the conjunction of the following quantifier-free axioms:

1. **Equality and numeric-domain axioms:**
   - (1a) $r = r$
   - (1b) $r = s \to s = r$
   - (1c) $(r = s \land s = t) \to r = t$
   - (1d) $s = t \to S(s) = S(t)$
   - (1e) $\mathrm{Num}(0)$
   - (1f) $\mathrm{Num}(s) \to \mathrm{Num}(S(s))$
   - (1g) $\mathrm{Num}(\ell(x))$
2. **Successor axioms:**
   - (2a) $\neg(0 = S(t))$
   - (2b) $(\mathrm{Num}(s) \land \mathrm{Num}(t) \land \neg(s = t)) \to \neg(S(s) = S(t))$
3. **Binary-word axioms:**
   - (3a) $\ell(\Lambda) = 0$
   - (3b) $\neg P(\Lambda, t)$
   - (4a) $\ell(f_0(x)) = S(\ell(x))$
   - (4b) $\neg P(f_0(x), \ell(x))$
   - (4c) $\neg(s = \ell(x)) \to \big(P(f_0(x), s) \equiv P(x, s)\big)$
   - (5a) $\ell(f_1(x)) = S(\ell(x))$
   - (5b) $P(f_1(x), \ell(x))$
   - (5c) $\neg(s = \ell(x)) \to \big(P(f_1(x), s) \equiv P(x, s)\big)$
   - (5d) $(s = t \land P(x, s)) \to P(x, t)$
4. **Branching choice-tree and reachability axioms:**
   - (B1) $A(u) \to \mathrm{Step}(u, c_0(u))$
   - (B2) $\neg A(u) \to \mathrm{Step}(u, c_1(u))$
   - (B3) $\mathrm{Reach}(r, r, 0)$
   - (B4) $\big(\mathrm{Reach}(r, u, s) \land \mathrm{Step}(u, v)\big) \to \mathrm{Reach}(r, v, S(s))$
   - (B5) $\big(s = t \land \mathrm{Reach}(r, u, s)\big) \to \mathrm{Reach}(r, u, t)$
5. **Guarded Turing machine computation axioms (with $z = F(x, r, u)$ and $G = \mathrm{Reach}(r, u, \ell(x))$):**
   - (6a) $G \to \big(Q_1(z, 0, t) \equiv P(x, t)\big)$
   - (6b) $G \to \big(Q_2(z, 0, t) \equiv \ell(x) = t\big)$
   - (7a) $G \to Q_5(z, 0, 0)$
   - (7b) $G \to \neg Q_5(z, 0, S(t))$
   - (8) $G \to \neg Q_k(z, 0, t)$ for $k = 6, \dots, d$
   - (9a) $(G \land \mathrm{Num}(s)) \to \big(Q_k(z, S(s), 0) \equiv \rho_k(z, s)\big)$ for $k = 1, \dots, d$, where $\rho_k(z, s)$ is the fixed Boolean transition formula of $M$ at cell $0$ in the $2d$ atoms $Q_j(z, s, 0), Q_j(z, s, S(0))$ ($j = 1, \dots, d$)
   - (9b) $(G \land \mathrm{Num}(s) \land \mathrm{Num}(t)) \to \big(Q_k(z, S(s), S(t)) \equiv \psi_k(z, s, t)\big)$ for $k = 1, \dots, d$, where $\psi_k(z, s, t)$ is the fixed Boolean transition formula of $M$ at cell $S(t)$ in the $3d$ atoms $Q_j(z, s, t), Q_j(z, s, S(t)), Q_j(z, s, SS(t))$ ($j = 1, \dots, d$)
   - (10) $G \to \neg Q_6(z, s, t)$.

Now define the two prenex sentences in $\mathcal{L}$:
$$
\Phi \;:=\; \forall x\,\forall r\,\forall u\,\forall v\,\forall s\,\forall t\;\phi(x, r, u, v, s, t) \qquad (\Pi_1),
$$
$$
\Psi \;:=\; \forall x\,\forall r\,\forall u\,\forall v\,\forall s\,\forall t\,\exists y\;\big(\phi(x, r, u, v, s, t) \land \mathrm{Step}(u, y)\big) \qquad (\Pi_2).
$$
The Skolemization of $\Psi$ introduces a single fresh 6-ary Skolem function symbol $g$:
$$
Sk(\Psi) \;=\; \forall x\,\forall r\,\forall u\,\forall v\,\forall s\,\forall t\;\big(\phi(x, r, u, v, s, t) \land \mathrm{Step}(u, g(x, r, u, v, s, t))\big).
$$

### Lemma 3.1 (Logical Equivalence $\Phi \dashv\vdash \Psi$)
In first-order logic without equality (and therefore also with built-in equality), $\Phi \vdash \Psi$ and $\Psi \vdash \Phi$.

*Proof.*
- **$\Phi \vdash \Psi$:** Assume $\Phi$, and let $x, r, u, v, s, t$ be arbitrary. Universal instantiation gives $\phi(x, r, u, v, s, t)$, which includes conjuncts (B1) $A(u) \to \mathrm{Step}(u, c_0(u))$ and (B2) $\neg A(u) \to \mathrm{Step}(u, c_1(u))$. By excluded middle $A(u) \lor \neg A(u)$:
  - if $A(u)$ holds, taking witness $y := c_0(u)$ gives $\phi(x, r, u, v, s, t) \land \mathrm{Step}(u, y)$;
  - if $\neg A(u)$ holds, taking witness $y := c_1(u)$ gives $\phi(x, r, u, v, s, t) \land \mathrm{Step}(u, y)$.
  Hence $\exists y\,(\phi(x, r, u, v, s, t) \land \mathrm{Step}(u, y))$. Universal generalization over $x, r, u, v, s, t$ yields $\Psi$.
- **$\Psi \vdash \Phi$:** Assume $\Psi$, and let $x, r, u, v, s, t$ be arbitrary. From $\exists y\,(\phi(x, r, u, v, s, t) \land \mathrm{Step}(u, y))$, since $y$ does not occur free in $\phi(x, r, u, v, s, t)$, existential elimination yields $\phi(x, r, u, v, s, t)$. Universal generalization yields $\Phi$. $\square$

### Lemma 3.2 (Parameterized Exact Models $\mathcal{M}_b$ and Consistency)
For every total function $b : \{0,1\}^* \to \{0,1\}$, define an $\mathcal{L}$-structure $\mathcal{M}_b$ on the single-sorted tagged domain
$$
U \;:=\; \big(\{\mathrm{NUM}\} \times \mathbb{N}\big) \;\sqcup\; \big(\{\mathrm{STR}\} \times \{0,1\}^*\big) \;\sqcup\; \big(\{\mathrm{NODE}\} \times \{0,1\}^*\big) \;\sqcup\; \big(\{\mathrm{TAB}\} \times \big((\{0,1\}^* \times \{0,1\}^*) \cup \{\bot\}\big)\big).
$$
Define the three projection maps on all of $U$:
- $\nu(\mathrm{NUM}, m) := m$, and $\nu(a) := 0$ for all $a \notin \{\mathrm{NUM}\} \times \mathbb{N}$;
- $\sigma(\mathrm{STR}, w) := w$, and $\sigma(a) := \varepsilon$ for all $a \notin \{\mathrm{STR}\} \times \{0,1\}^*$;
- $\pi(\mathrm{NODE}, \alpha) := \alpha$, and $\pi(a) := \varepsilon$ for all $a \notin \{\mathrm{NODE}\} \times \{0,1\}^*$.

Interpret the symbols of $\mathcal{L}$ on $U$ as follows:
- **Constants & unary functions:**
  $$
  0^{\mathcal{M}_b} := (\mathrm{NUM}, 0), \qquad
  \Lambda^{\mathcal{M}_b} := (\mathrm{STR}, \varepsilon), \qquad
  S^{\mathcal{M}_b}(a) := (\mathrm{NUM}, \nu(a)+1),
  $$
  $$
  f_0^{\mathcal{M}_b}(a) := (\mathrm{STR}, \sigma(a)\cdot 0), \qquad
  f_1^{\mathcal{M}_b}(a) := (\mathrm{STR}, \sigma(a)\cdot 1), \qquad
  \ell^{\mathcal{M}_b}(a) := (\mathrm{NUM}, |\sigma(a)|),
  $$
  $$
  c_0^{\mathcal{M}_b}(a) := (\mathrm{NODE}, \pi(a)\cdot 0), \qquad
  c_1^{\mathcal{M}_b}(a) := (\mathrm{NODE}, \pi(a)\cdot 1).
  $$
- **Choice, Step, and Reach relations:** Define the deterministic step function $\mathrm{succ}_b : U \to U$ by $\mathrm{succ}_b(a) := c_{b(\pi(a))}^{\mathcal{M}_b}(a) = (\mathrm{NODE}, \pi(a) \cdot b(\pi(a)))$, and its $m$-fold iterate $\mathrm{succ}_b^0(a) := a$, $\mathrm{succ}_b^{m+1}(a) := \mathrm{succ}_b(\mathrm{succ}_b^m(a))$. Set:
  - $A^{\mathcal{M}_b}(a) \iff b(\pi(a)) = 0$;
  - $\mathrm{Step}^{\mathcal{M}_b}(a_1, a_2) \iff a_2 = \mathrm{succ}_b(a_1)$;
  - $\mathrm{Reach}^{\mathcal{M}_b}(a_1, a_2, a_3) \iff \exists m \in \mathbb{N}\;\big(a_3 = (\mathrm{NUM}, m) \land a_2 = \mathrm{succ}_b^m(a_1)\big)$.
- **Computation function $F$:** For $a_1, a_2, a_3 \in U$, let $w := \sigma(a_1) \in \{0,1\}^*$:
  - if $\mathrm{Reach}^{\mathcal{M}_b}(a_2, a_3, (\mathrm{NUM}, |w|))$ holds, let $y^*(w) \in \{0,1\}^{\le |w|}$ be the length-lexicographically first string satisfying $R_{\mathrm{pad}}(w, y^*(w))$ (which exists by Lemma 2.1(1)), and set $F^{\mathcal{M}_b}(a_1, a_2, a_3) := (\mathrm{TAB}, (w, y^*(w)))$;
  - otherwise, set $F^{\mathcal{M}_b}(a_1, a_2, a_3) := (\mathrm{TAB}, \bot)$.
- **Remaining relations:**
  - $=^{\mathcal{M}_b}$ is **true set-theoretic identity** on $U$: $(a_1 =^{\mathcal{M}_b} a_2) \iff a_1 = a_2$;
  - $\mathrm{Num}^{\mathcal{M}_b}(a) \iff a \in \{\mathrm{NUM}\} \times \mathbb{N}$;
  - $P^{\mathcal{M}_b}(a_1, a_2) \iff \exists w \in \{0,1\}^*\,\exists j \in \mathbb{N}\,\big(a_1 = (\mathrm{STR}, w) \land a_2 = (\mathrm{NUM}, j) \land j < |w| \land w_j = 1\big)$;
  - for $k \in \{1,\dots,d\}$, $Q_k^{\mathcal{M}_b}(a_1, a_2, a_3)$ holds iff $a_1 = (\mathrm{TAB}, (w, y))$ (not $\bot$), $a_2 = (\mathrm{NUM}, i)$, $a_3 = (\mathrm{NUM}, j)$, and register $k$ of cell $(i, j)$ in the run of $M$ on $(w, y)$ equals $1$.

Then $\mathcal{M}_b \models \Phi$ for **every** $b : \{0,1\}^* \to \{0,1\}$. In particular, $\Phi$ and $\Psi$ are consistent (and $\mathcal{M}_b$ expands to a model of $Sk(\Psi)$ via $g^{\mathcal{M}_b}(x, r, u, v, s, t) := \mathrm{succ}_b(u)$).

*Proof.* We check every axiom of $\phi(x, r, u, v, s, t)$ for arbitrary $x, r, u, v, s, t \in U$:
- **(1a)–(1d), (5d), (B5):** All hold identically because $=^{\mathcal{M}_b}$ is true identity on $U$.
- **(1e)–(1g):** $0^{\mathcal{M}_b}, S^{\mathcal{M}_b}(s), \ell^{\mathcal{M}_b}(x)$ all lie in $\{\mathrm{NUM}\} \times \mathbb{N}$.
- **(2a):** $S^{\mathcal{M}_b}(t) = (\mathrm{NUM}, \nu(t)+1)$ has second coordinate $\ge 1$, hence differs from $0^{\mathcal{M}_b} = (\mathrm{NUM}, 0)$ for all $t \in U$.
- **(2b):** If $\mathrm{Num}(s)$ and $\mathrm{Num}(t)$ hold with $s \neq t$, then $s = (\mathrm{NUM}, a)$ and $t = (\mathrm{NUM}, a')$ with $a \neq a'$, so $a+1 \neq a'+1$, hence $S(s) \neq S(t)$.
- **(3a)–(3b):** $\ell(\Lambda) = (\mathrm{NUM}, |\varepsilon|) = (\mathrm{NUM}, 0) = 0$; $P(\Lambda, t)$ is false for all $t$ since $|\varepsilon| = 0$.
- **(4a)–(4c), (5a)–(5c):** Let $w = \sigma(x)$, so $\ell(x) = (\mathrm{NUM}, |w|)$ and $f_\beta(x) = (\mathrm{STR}, w\cdot\beta)$ for $\beta \in \{0,1\}$. Then $\ell(f_\beta(x)) = (\mathrm{NUM}, |w|+1) = S(\ell(x))$, and at position $\ell(x) = (\mathrm{NUM}, |w|)$ the $|w|$-th bit of $w\cdot\beta$ is $\beta$, giving $\neg P(f_0(x), \ell(x))$ and $P(f_1(x), \ell(x))$. Now suppose $s \neq \ell(x)$:
  - If $s \notin \{\mathrm{NUM}\} \times \mathbb{N}$, then both $P(f_\beta(x), s)$ and $P(x, s)$ are false.
  - If $s = (\mathrm{NUM}, j)$ with $j \neq |w|$:
    - when $j > |w|$, we have $j \ge |w|+1 = |w\cdot\beta|$, so both $P(f_\beta(x), s)$ and $P(x, s)$ are false;
    - when $j < |w|$: note that $j < |w|$ implies $|w| > 0$, which forces $x = (\mathrm{STR}, w)$ (since $\sigma(a) = \varepsilon$ for all non-`STR` elements $a$!). Hence bit $j$ of $w\cdot\beta$ equals bit $j$ of $w$, so $P(f_\beta(x), s) \equiv P(x, s)$.
- **(B1)–(B2):** If $A(u)$ holds, $b(\pi(u)) = 0$, so $\mathrm{succ}_b(u) = c_0(u)$ and $\mathrm{Step}(u, c_0(u))$ holds. If $\neg A(u)$ holds, $b(\pi(u)) = 1$, so $\mathrm{succ}_b(u) = c_1(u)$ and $\mathrm{Step}(u, c_1(u))$ holds.
- **(B3)–(B4):** $\mathrm{succ}_b^0(r) = r$ gives $\mathrm{Reach}(r, r, 0)$. If $\mathrm{Reach}(r, u, s)$ and $\mathrm{Step}(u, v)$ hold, then $s = (\mathrm{NUM}, m)$ with $u = \mathrm{succ}_b^m(r)$ and $v = \mathrm{succ}_b(u) = \mathrm{succ}_b^{m+1}(r)$, while $S(s) = (\mathrm{NUM}, m+1)$, giving $\mathrm{Reach}(r, v, S(s))$.
- **(6a)–(10):** Assume the guard $G = \mathrm{Reach}(r, u, \ell(x))$ holds. Letting $w = \sigma(x)$, we have $z = F(x, r, u) = (\mathrm{TAB}, (w, y^*(w)))$ where $R_{\mathrm{pad}}(w, y^*(w))$ holds, so $M$ accepts $(w, y^*(w))$ and never sets $Q_6 = 1$ at any $(i, j) \in \mathbb{N}^2$.
  - **(6a):** If $t \notin \{\mathrm{NUM}\} \times \mathbb{N}$, both $Q_1(z, 0, t)$ and $P(x, t)$ are false. If $t = (\mathrm{NUM}, j)$, $Q_1(z, 0, t)$ holds iff $j < |w|$ and $w_j = 1$; since $j < |w| \implies |w| > 0 \implies x = (\mathrm{STR}, w)$, this is identical to $P(x, t)$ (even when $x \notin \{\mathrm{STR}\} \times \{0,1\}^*$, where $|w| = 0$ and both sides are false).
  - **(6b):** If $t \notin \{\mathrm{NUM}\} \times \mathbb{N}$, $Q_2(z, 0, t)$ is false and $\ell(x) = (\mathrm{NUM}, |w|) \neq t$. If $t = (\mathrm{NUM}, j)$, $Q_2(z, 0, t)$ holds iff $j = |w|$, i.e., $\ell(x) = t$.
  - **(7a)–(7b), (8):** At step $0$, $Q_5(z, 0, 0)$ holds; since $S(t) = (\mathrm{NUM}, \nu(t)+1)$ has index $\ge 1$, $Q_5(z, 0, S(t))$ is false for all $t \in U$; and for $k \in \{6,\dots,d\}$, $Q_k(z, 0, t)$ is false for all $t \in U$.
  - **(9a)–(9b):** When $\mathrm{Num}(s)$ holds, $s = (\mathrm{NUM}, i)$, so $S(s) = (\mathrm{NUM}, i+1)$, and cell $(i+1, 0)$ satisfies $\rho_k$ by Lemma 2.1(2) (including all $i \ge T_M(|w|)$ by freezing after halt). When $\mathrm{Num}(s) \land \mathrm{Num}(t)$ holds, $s = (\mathrm{NUM}, i)$ and $t = (\mathrm{NUM}, j)$, so $S(s) = (\mathrm{NUM}, i+1)$, $S(t) = (\mathrm{NUM}, j+1)$, $SS(t) = (\mathrm{NUM}, j+2)$, and cell $(i+1, j+1)$ satisfies $\psi_k$ by Lemma 2.1(2).
  - **(10):** Since $M$ accepts $(w, y^*(w))$, $Q_6(z, s, t)$ is false for all $s, t \in U$.

Finally, setting $g^{\mathcal{M}_b}(x, r, u, v, s, t) := \mathrm{succ}_b(u)$ satisfies $\mathrm{Step}(u, g(x,r,u,v,s,t))$ identically, proving $\mathcal{M}_b \models Sk(\Psi)$, hence consistency of $\Phi$ and $\Psi$. $\square$

### Lemma 3.3 (Binary-Tree Halving Lemma)
Let $S \subseteq \{0,1\}^*$ be any nonempty finite set of binary strings. For each $\alpha \in \{0,1\}^*$, define its subtree count
$$
N_S(\alpha) \;:=\; \big|\{\beta \in S : \alpha \text{ is a prefix of } \beta\}\big|,
$$
and define the halving choice function $b_S : \{0,1\}^* \to \{0,1\}$ by
$$
b_S(\alpha) \;:=\; \begin{cases} 0 & \text{if } N_S(\alpha\cdot 0) \le N_S(\alpha\cdot 1), \\ 1 & \text{if } N_S(\alpha\cdot 1) < N_S(\alpha\cdot 0). \end{cases}
$$
Then for every $\alpha_0 \in \{0,1\}^*$ and every $m \ge 0$, letting $\alpha_{j+1} := \alpha_j \cdot b_S(\alpha_j)$ for $j = 0,\dots,m-1$:
$$
\alpha_m \in S \quad \Longrightarrow \quad 2^m \le |S|.
$$

*Proof.* For every $\alpha \in \{0,1\}^*$, the sets $\{\beta \in S : \alpha 0 \preceq \beta\}$ and $\{\beta \in S : \alpha 1 \preceq \beta\}$ are disjoint subsets of $\{\beta \in S : \alpha \preceq \beta\}$, so
$$
N_S(\alpha 0) + N_S(\alpha 1) \;\le\; N_S(\alpha).
$$
By definition of $b_S(\alpha)$,
$$
N_S(\alpha \cdot b_S(\alpha)) \;=\; \min\big(N_S(\alpha 0),\, N_S(\alpha 1)\big) \;\le\; \frac{N_S(\alpha 0) + N_S(\alpha 1)}{2} \;\le\; \frac{N_S(\alpha)}{2}.
$$
Starting from $N_S(\alpha_0) \le |S|$, induction on $j = 0, 1, \dots, m$ yields $N_S(\alpha_m) \le |S| / 2^m$. If $\alpha_m \in S$, then $\alpha_m$ is a prefix of itself, so $N_S(\alpha_m) \ge 1$. Therefore $1 \le |S| / 2^m$, i.e., $2^m \le |S|$. $\square$

### Lemma 3.4 ($\mathrm{HCS}_{\mathrm{DAG}}(\Phi) \in \mathrm{FP}$)
There is a deterministic polynomial-time algorithm solving $\mathrm{HCS}_{\mathrm{DAG}}(\Phi)$ (and hence $\mathrm{HCS}(\Phi)$).

*Proof.* Suppose we are given an instance of $\mathrm{HCS}_{\mathrm{DAG}}(\Phi)$ of total input size $L$: a DAG specifying terms $\tau_{i,1},\dots,\tau_{i,6}$ ($i=1,\dots,n$) in $\mathcal{L}$. Let $G'$ be the set of all distinct subterms occurring anywhere in the expanded formula $\bigwedge_{i=1}^n \phi(\tau_{i,1},\dots,\tau_{i,6})$, ordered bottom-up (topologically, so every child precedes its parent). Since $\phi$ is a fixed quantifier-free formula of constant size $O(1)$ and each input tuple $(\tau_{i,1},\dots,\tau_{i,6})$ adds at most $O(1)$ new DAG nodes (from constants and function symbols in $\phi$), we have
$$
L' \;:=\; |G'| \;=\; O(L).
$$

We compute a satisfying truth assignment by evaluating every $\tau \in G'$ in the specific model $\mathcal{M}_{b_{S_{G'}}}$ of Lemma 3.2 (with all free variables mapped to $(\mathrm{NUM}, 0)$) in four polynomial-time passes:

- **Pass 1 (Tag and projection evaluation without evaluating $F$):** Traverse $\tau \in G'$ bottom-up to compute $\mathrm{tag}(\tau) \in \{\mathrm{NUM}, \mathrm{STR}, \mathrm{NODE}, \mathrm{TAB}\}$ and the projections $(\nu(\tau), \sigma(\tau), \pi(\tau))$:
  - every free variable $v$ and the constant $0$ get tag `NUM`, $\nu=0, \sigma=\varepsilon, \pi=\varepsilon$;
  - $\Lambda$ gets tag `STR`, $\nu=0, \sigma=\varepsilon, \pi=\varepsilon$;
  - $S(\tau')$ gets tag `NUM`, $\nu = \nu(\tau')+1$, $\sigma=\varepsilon, \pi=\varepsilon$;
  - $f_\beta(\tau')$ gets tag `STR`, $\sigma = \sigma(\tau')\cdot\beta$, $\nu=0, \pi=\varepsilon$;
  - $\ell(\tau')$ gets tag `NUM`, $\nu = |\sigma(\tau')|$, $\sigma=\varepsilon, \pi=\varepsilon$;
  - $c_\beta(\tau')$ gets tag `NODE`, $\pi = \pi(\tau')\cdot\beta$, $\nu=0, \sigma=\varepsilon$;
  - $F(\tau_x, \tau_r, \tau_u)$ gets tag `TAB`, $\nu=0, \sigma=\varepsilon, \pi=\varepsilon$.

  Observe crucially that the tag and all three projections $(\nu, \sigma, \pi)$ of $F(\tau_x, \tau_r, \tau_u)$ are **independent** of its `TAB` payload! Thus Pass 1 has zero circularity. Moreover, because every function symbol affecting $\nu$, $\sigma$, or $\pi$ is unary and increases $\max(\nu, |\sigma|, |\pi|)$ by at most $+1$ per DAG node, every $\tau \in G'$ satisfies
  $$
  \nu(\tau) \le L', \qquad |\sigma(\tau)| \le L', \qquad |\pi(\tau)| \le L'.
  $$
  Pass 1 runs in $O((L')^2)$ time.

- **Pass 2 (Halving set $S_{G'}$ and choice function $b_{S_{G'}}$):** Form the finite set
  $$
  S_{G'} \;:=\; \{\pi(\tau) : \tau \in G'\} \;\subseteq\; \{0,1\}^{\le L'},
  $$
  which is nonempty (since $G'$ is nonempty, or the empty conjunction is trivially satisfied) and satisfies $|S_{G'}| \le L'$. Let $b := b_{S_{G'}}$ be the halving choice function of Lemma 3.3. For any $\alpha \in \{0,1\}^{\le L'}$, computing $b(\alpha)$ scans $S_{G'}$ in $O((L')^2)$ time.

- **Pass 3 (Bottom-up evaluation of exact values $\tau^{\mathcal{M}_b} \in U$):** Traverse $\tau \in G'$ in bottom-up topological order. For every non-$F$ term $\tau$, its exact value $\tau^{\mathcal{M}_b} \in U$ is already completely determined by Pass 1. For $\tau = F(\tau_x, \tau_r, \tau_u)$, its strict subterms $\tau_x, \tau_r, \tau_u \in G'$ already have their full values $\tau_x^{\mathcal{M}_b}, \tau_r^{\mathcal{M}_b}, \tau_u^{\mathcal{M}_b} \in U$ computed. Let $w := \sigma(\tau_x)$ and $m := |w|$. We test $\mathrm{Reach}^{\mathcal{M}_b}(\tau_r^{\mathcal{M}_b}, \tau_u^{\mathcal{M}_b}, (\mathrm{NUM}, m))$:
  - If $m = 0$: test exact equality $\tau_u^{\mathcal{M}_b} = \tau_r^{\mathcal{M}_b}$ (time $O(L')$). Note $2^0 = 1 \le |S_{G'}|$.
  - If $m \ge 1$: check whether $\mathrm{tag}(\tau_u) = \mathrm{NODE}$, $|\pi(\tau_u)| = |\pi(\tau_r)| + m$, and $\pi(\tau_r)$ is a prefix of $\pi(\tau_u)$. If not, $\mathrm{Reach}$ is immediately false. Otherwise, starting from $\alpha_0 := \pi(\tau_r)$, compute $\alpha_{j+1} = \alpha_j \cdot b(\alpha_j)$ for $j = 0,\dots,m-1$ (aborting early if $\alpha_{j+1}$ fails to match the corresponding prefix of $\pi(\tau_u)$) and check $\alpha_m = \pi(\tau_u)$. (Each check takes at most $m \cdot O((L')^2) \le O((L')^3)$ time.)

  Now suppose $\mathrm{Reach}^{\mathcal{M}_b}(\tau_r^{\mathcal{M}_b}, \tau_u^{\mathcal{M}_b}, (\mathrm{NUM}, m))$ evaluates to **true**!
  - If $m = 0$, then $2^m = 1 \le |S_{G'}| \le L'$.
  - If $m \ge 1$, then $\alpha_m = \pi(\tau_u) \in S_{G'}$ (since $\tau_u \in G'$), so by **Lemma 3.3**,
    $$
    2^{|w|} \;=\; 2^m \;\le\; |S_{G'}| \;\le\; L'.
    $$
  Therefore, enumerating all $y \in \{0,1\}^{\le |w|}$ in length-lexicographical order inspects at most $\sum_{k=0}^{|w|} 2^k < 2^{|w|+1} \le 2L'$ candidates! For each candidate $y$, deciding $R_{\mathrm{pad}}(w, y)$ via $M$ runs in time $\mathrm{poly}(|w|) = \mathrm{poly}(\log L')$. Thus we find $y^*(w)$ and set $F^{\mathcal{M}_b}(\tau_x, \tau_r, \tau_u) := (\mathrm{TAB}, (w, y^*(w)))$ in time $O(L' \cdot \mathrm{poly}(\log L')) = \mathrm{poly}(L')$. If $\mathrm{Reach}$ is false, we set $F^{\mathcal{M}_b}(\tau_x, \tau_r, \tau_u) := (\mathrm{TAB}, \bot)$ in $O(1)$ time.

- **Pass 4 (Evaluating all atomic subformulas):** Every term $\tau \in G'$ now has its exact value $\tau^{\mathcal{M}_b} \in U$, and every non-$\bot$ tableau $(\mathrm{TAB}, (w, y^*(w)))$ appearing among $\{\tau^{\mathcal{M}_b} : \tau \in G'\}$ satisfies $2^{|w|} \le L'$, hence $|w| \le \log_2 L'$. For every atomic formula occurring in $\bigwedge_{i=1}^n \phi(\tau_{i,1},\dots,\tau_{i,6})$:
  - `=`, `Num`, `P`, `A`, `Step`, and `Reach` are evaluated directly from $\tau^{\mathcal{M}_b}$ in time $O((L')^3)$;
  - $Q_k(a_1, a_2, a_3)$ is false unless $a_1 = (\mathrm{TAB}, (w, y^*(w)))$, $a_2 = (\mathrm{NUM}, i)$, $a_3 = (\mathrm{NUM}, j)$, in which case we simulate $M$ on $(w, y^*(w))$ for $\min(i, q(|w|))$ steps (using Lemma 2.1(2) freezing after halt; cells $j > q(|w|)$ are never modified from step $0$) in time $\mathrm{poly}(|w|) = \mathrm{poly}(\log L')$.

Since $\mathcal{M}_b \models \Phi$ by Lemma 3.2 and syntactically identical atomic formulas have identical argument values in $\mathcal{M}_b$, the output truth assignment is well-defined and satisfies $\bigwedge_{i=1}^n \phi(\tau_{i,1},\dots,\tau_{i,6})$. The total runtime is $\mathrm{poly}(L') = \mathrm{poly}(L)$. $\square$

### Lemma 3.5 (Many-One Reduction $R \le_m^p \mathrm{HCS}(\Psi)$)
$R$ is many-one polynomially reducible to $\mathrm{HCS}(\Psi)$.

*Proof.* By Lemma 2.1(1) ($R \le_m^p R_{\mathrm{pad}}$), it suffices to show $R_{\mathrm{pad}} \le_m^p \mathrm{HCS}(\Psi)$. Let $w = (w_0,\dots,w_{n-1}) \in \{0,1\}^n$ be an arbitrary input to $R_{\mathrm{pad}}$. Set $T := q(n) \ge n+1$ (the halting bound of $M$ from Lemma 2.1(2)) and $M_{\mathrm{cone}} := 2T$.

Define the following terms in the language of $Sk(\Psi)$:
- **Numerals:** $\bar{k} := S^k(0)$ for $0 \le k \le M_{\mathrm{cone}} + 1$ (each of string length $O(T)$).
- **Word prefix terms:** $\tau_0 := \Lambda$ and $\tau_{l+1} := f_{w_l}(\tau_l)$ for $0 \le l \le n-1$; write $\tau_w := \tau_n$ (string length $O(n)$).
- **Skolem step chain:** Abbreviate $G_{\mathrm{step}}(u) := g(0, 0, u, 0, 0, 0)$, and define
  $$
  \gamma_0 := 0, \qquad \gamma_{k+1} := G_{\mathrm{step}}(\gamma_k) \quad (0 \le k \le n-1).
  $$
  Each application of $G_{\mathrm{step}}(\cdot)$ adds $O(1)$ symbols, so $|\gamma_k| = O(k) \le O(n)$ for all $0 \le k \le n$.

Construct the polynomial-size instance $\mathcal{F}_w$ of $\mathrm{HCS}(\Psi)$ consisting of the conjunction of $Sk(\Psi)(x, r, u, v, s, t)$ instantiated on the following $O(T^2)$ 6-tuples $(x, r, u, v, s, t)$:
1. **Step chain ($n$ tuples):** $(0, 0, \gamma_k, 0, 0, 0)$ for $0 \le k \le n-1$.
2. **Reachability chain ($n+1$ tuples):** $(0, \gamma_0, 0, 0, 0, 0)$ and $(0, \gamma_0, \gamma_k, \gamma_{k+1}, \bar{k}, 0)$ for $0 \le k \le n-1$.
3. **Numeral arithmetic ($O(T^2)$ tuples):** $(0, \bar{i}, 0, 0, \bar{j}, \bar{i})$ and $(0, \bar{j}, 0, 0, \bar{i}, \bar{j})$ for all $0 \le i, j \le M_{\mathrm{cone}}$.
4. **Word encoding ($O(n \cdot T)$ tuples):** For each $0 \le l \le n$:
   - if $l < n$: $(\tau_l, \ell(\tau_{l+1}), 0, 0, S(\ell(\tau_l)), \overline{l+1})$, $(\tau_l, \ell(\tau_l), 0, 0, \bar{l}, \bar{l})$, $(\tau_l, \bar{l}, 0, 0, \ell(\tau_l), \ell(\tau_l))$, $(\tau_{l+1}, 0, 0, 0, \ell(\tau_l), \bar{l})$, and $(\tau_{l+1}, 0, 0, 0, \bar{l}, \ell(\tau_l))$;
   - for $l = n$: $(\tau_n, \ell(\tau_n), 0, 0, \bar{n}, \bar{n})$ and $(\tau_n, \bar{n}, 0, 0, \ell(\tau_n), \ell(\tau_n))$;
   - for all $0 \le j \le M_{\mathrm{cone}}$: $(\tau_l, \bar{j}, 0, 0, \ell(\tau_l), \bar{l})$, $(\tau_l, \ell(\tau_l), 0, 0, \bar{j}, \bar{l})$, $(\tau_l, \bar{j}, 0, 0, \bar{l}, \ell(\tau_l))$, $(\tau_l, 0, 0, 0, \ell(\tau_l), \bar{j})$, and $(\tau_l, 0, 0, 0, \bar{j}, \ell(\tau_l))$.
5. **Reachability equality transfer ($2$ tuples):** $(\tau_w, \gamma_0, \gamma_n, 0, \bar{n}, \ell(\tau_w))$ and $(\tau_w, \ell(\tau_w), 0, 0, \bar{n}, \bar{n})$.
6. **Guarded computation light cone ($(T+1)(M_{\mathrm{cone}}+1) = O(T^2)$ tuples):** $(\tau_w, \gamma_0, \gamma_n, 0, \bar{i}, \bar{j})$ for all $0 \le i \le T$ and $0 \le j \le M_{\mathrm{cone}}$.

Clearly $\mathcal{F}_w$ has $O(T^2)$ conjuncts and total string size $O(T^3) = \mathrm{poly}(n)$, and is constructible in deterministic polynomial time. Let $A$ be **any** propositional truth assignment satisfying $\mathcal{F}_w$, and abbreviate $z_w := F(\tau_w, \gamma_0, \gamma_n)$. We verify four claims forced on $A$:

- **Claim A (Numeral distinctness):** For all $0 \le i, j \le M_{\mathrm{cone}}$, $A(\mathrm{Num}(\bar{i})) = 1$, $A(\bar{i} = \bar{i}) = 1$, and $A(\bar{i} = \bar{j}) = 0$ whenever $i \neq j$.
  *Proof of Claim A.* From Group 3: (1e) gives $\mathrm{Num}(\bar{0})$, and (1f) inductively gives $\mathrm{Num}(\bar{k})$ for all $0 \le k \le M_{\mathrm{cone}}$; (1a) gives $\bar{i} = \bar{i}$. We prove $\neg(\bar{i} = \bar{j})$ for $i \neq j$ by induction on $\min(i, j)$: if $i = 0 < j$, (2a) at $t = \overline{j-1}$ gives $\neg(\bar{0} = \bar{j})$; if $j = 0 < i$, (2a) and (1b) give $\neg(\bar{i} = \bar{0})$; if $i, j \ge 1$, the induction hypothesis $\neg(\overline{i-1} = \overline{j-1})$ together with $\mathrm{Num}(\overline{i-1}), \mathrm{Num}(\overline{j-1})$ and (2b) gives $\neg(\bar{i} = \bar{j})$. $\square$

- **Claim B (Word encoding):** For every $0 \le l \le n$, $A(\ell(\tau_l) = \bar{l}) = A(\bar{l} = \ell(\tau_l)) = 1$, $A(\ell(\tau_l) = \bar{j}) = A(\bar{j} = \ell(\tau_l)) = 0$ for all $j \in \{0,\dots,M_{\mathrm{cone}}\} \setminus \{l\}$, and $A(P(\tau_l, \bar{j})) = 1 \iff (j < l \land w_j = 1)$ for all $0 \le j \le M_{\mathrm{cone}}$.
  *Proof of Claim B.* By induction on $l = 0, \dots, n$:
  - Base $l = 0$: (3a) gives $\ell(\Lambda) = \bar{0}$, (1b) gives $\bar{0} = \ell(\Lambda)$, and (3b) gives $\neg P(\Lambda, \bar{j})$ for all $0 \le j \le M_{\mathrm{cone}}$. For $j \neq 0$, if $\ell(\Lambda) = \bar{j}$ (or $\bar{j} = \ell(\Lambda)$), symmetry (1b) and transitivity (1c) with $\ell(\Lambda) = \bar{0}$ would yield $\bar{j} = \bar{0}$, contradicting Claim A.
  - Step $l \to l+1$: By IH, $\ell(\tau_l) = \bar{l}$. By (1d), $S(\ell(\tau_l)) = \overline{l+1}$; by (4a)/(5a), $\ell(\tau_{l+1}) = S(\ell(\tau_l))$; by transitivity (1c), $\ell(\tau_{l+1}) = \overline{l+1}$, and by (1b), $\overline{l+1} = \ell(\tau_{l+1})$. As in the base case, Claim A plus (1b)–(1c) yields $\neg(\ell(\tau_{l+1}) = \bar{j})$ and $\neg(\bar{j} = \ell(\tau_{l+1}))$ for all $j \neq l+1$.
    - At $j = l$: if $w_l = 1$, (5b) gives $P(\tau_{l+1}, \ell(\tau_l))$ and congruence (5d) with $\ell(\tau_l) = \bar{l}$ gives $P(\tau_{l+1}, \bar{l})$; if $w_l = 0$, (4b) gives $\neg P(\tau_{l+1}, \ell(\tau_l))$ and contrapositive of (5d) with $\bar{l} = \ell(\tau_l)$ gives $\neg P(\tau_{l+1}, \bar{l})$.
    - At $j \neq l$: since $\neg(\bar{j} = \ell(\tau_l))$, (4c)/(5c) gives $P(\tau_{l+1}, \bar{j}) \equiv P(\tau_l, \bar{j})$, which matches the IH. $\square$

- **Claim C (Skolem reachability guard):** $A(\mathrm{Reach}(\gamma_0, \gamma_n, \ell(\tau_w))) = 1$.
  *Proof of Claim C.* Group 1 instantiates the extra Skolem conjunct $\mathrm{Step}(u, g(x,r,u,v,s,t))$ at $(0, 0, \gamma_k, 0, 0, 0)$, giving $A(\mathrm{Step}(\gamma_k, \gamma_{k+1})) = 1$ for all $0 \le k \le n-1$. Group 2 supplies (B3) $\mathrm{Reach}(\gamma_0, \gamma_0, \bar{0})$ and $n$ applications of (B4) $\mathrm{Reach}(\gamma_0, \gamma_k, \bar{k}) \land \mathrm{Step}(\gamma_k, \gamma_{k+1}) \to \mathrm{Reach}(\gamma_0, \gamma_{k+1}, \overline{k+1})$, yielding $A(\mathrm{Reach}(\gamma_0, \gamma_n, \bar{n})) = 1$. Finally, Claim B gives $A(\bar{n} = \ell(\tau_w)) = 1$, so Group 5 via (B5) yields $A(\mathrm{Reach}(\gamma_0, \gamma_n, \ell(\tau_w))) = 1$. $\square$

- **Claim D (Light-cone soundness and witness extraction):** Consider the initial tape whose registers $Q_1, Q_2, Q_5, Q_6, \dots, Q_d$ encode $w$ as in Lemma 2.1(2) and whose registers $Q_3(0, j), Q_4(0, j)$ equal $A(Q_3(z_w, \bar{0}, \bar{j}))$ and $A(Q_4(z_w, \bar{0}, \bar{j}))$ for $0 \le j \le M_{\mathrm{cone}}$ (and $0$ for $j > M_{\mathrm{cone}}$). By induction on $i = 0, 1, \dots, T$:
  > For every $0 \le j \le 2T - i$ and every $k \in \{1,\dots,d\}$, $A(Q_k(z_w, \bar{i}, \bar{j}))$ equals the true value of register $k$ at cell $(i, j)$ in the run of $M$ on this initial tape.

  *Proof of Claim D.* By Claim C, the guard $G = \mathrm{Reach}(\gamma_0, \gamma_n, \ell(\tau_w))$ evaluates to $1$ under $A$; by Claim A, $\mathrm{Num}(\bar{i})$ and $\mathrm{Num}(\bar{j})$ evaluate to $1$ for all $0 \le i \le T$ and $0 \le j \le 2T$.
  - Base $i = 0$ ($0 \le j \le 2T$): Group 6 instantiates (6a), (6b), (7a), (7b), and (8) for $t = \bar{j}$. By Claim B, $A(Q_1(z_w, \bar{0}, \bar{j})) = A(P(\tau_w, \bar{j})) = \mathbf{1}[j < n \land w_j = 1]$ and $A(Q_2(z_w, \bar{0}, \bar{j})) = A(\ell(\tau_w) = \bar{j}) = \mathbf{1}[j = n]$; (7a)–(7b) fix $Q_5(0, 0) = 1$ and $Q_5(0, j) = 0$ for $1 \le j \le 2T$ (using $t = \overline{j-1}$); (8) fixes $Q_k(0, j) = 0$ for $k = 6,\dots,d$; and $Q_3, Q_4$ match by definition.
  - Step $i \to i+1$ ($0 \le i < T$):
    - For $j = 0$: Group 6 instantiates (9a) at $s = \bar{i}$, pinning $(i+1, 0)$ from $(i, 0)$ and $(i, 1)$. Since $1 \le 2T - i$, both cells lie in the IH range.
    - For $1 \le j \le 2T - (i+1)$: let $j' := j - 1 \in \{0, \dots, 2T - i - 2\}$. Group 6 instantiates (9b) at $(s, t) = (\bar{i}, \overline{j'})$, pinning $(i+1, j'+1) = (i+1, j)$ from $(i, j')$, $(i, j'+1)$, and $(i, j'+2) = (i, j+1)$. Since $j+1 \le 2T - i$, all three cells lie in the IH range.

  Now, by Lemma 2.1(2), $M$ halts within $T = q(n)$ steps while visiting only cells $0 \le j \le T$. If either (i) $A(Q_4(z_w, \bar{0}, \bar{j})) = 0$ for all $0 \le j \le n$, or (ii) letting $m \le n$ be the smallest index with $A(Q_4(z_w, \bar{0}, \bar{m})) = 1$ and $y := (A(Q_3(z_w, \bar{0}, \bar{0})), \dots, A(Q_3(z_w, \bar{0}, \overline{m-1})))$, we had $\neg R_{\mathrm{pad}}(w, y)$, then $M$ would enter $q_{\mathrm{rej}}$ at some step $i^* \le T$ and some cell $j^* \le i^* \le T \le 2T - i^*$, setting register $Q_6$ at $(i^*, j^*)$ to $1$. By Claim D, this forces $A(Q_6(z_w, \overline{i^*}, \overline{j^*})) = 1$, contradicting Group 6's instance of Axiom (10) $\neg Q_6(z_w, \overline{i^*}, \overline{j^*})$!

Therefore, reading $m := \min\{j \in \{0,\dots,n\} : A(Q_4(z_w, \bar{0}, \bar{j})) = 1\}$ and $y_j := A(Q_3(z_w, \bar{0}, \bar{j}))$ ($0 \le j < m$) from $A$ in $O(n)$ time is guaranteed to yield $y \in \{0,1\}^{\le n}$ satisfying $R_{\mathrm{pad}}(w, y)$. This completes the many-one polynomial reduction $R \le_m^p R_{\mathrm{pad}} \le_m^p \mathrm{HCS}(\Psi)$ and hence the proof of Theorem 1. $\square$

### Proof of Corollary 1.1
- **$(1) \Rightarrow (2)$:** If $\mathrm{TFNP} = \mathrm{FP}$, then for all consistent prenex sentences $\Phi, \Psi$, we have $\mathrm{HCS}(\Psi) \in \mathrm{TFNP} = \mathrm{FP}$, so $\mathrm{HCS}(\Psi) \le_p \mathrm{HCS}(\Phi)$ trivially (with $0$ oracle queries).
- **$(2) \Rightarrow (3)$:** Immediate specialization.
- **$(3) \Rightarrow (1)$:** Let $R \in \mathrm{TFNP}$ be arbitrary, and let $\Phi \in \Pi_1$, $\Psi \in \Pi_2$ be the logically equivalent sentences given by Theorem 1. By (3), $\mathrm{HCS}(\Psi) \le_p \mathrm{HCS}(\Phi)$. By Theorem 1 and transitivity of $\le_p$,
  $$
  R \;\le_m^p\; \mathrm{HCS}(\Psi) \;\le_p\; \mathrm{HCS}(\Phi) \;\in\; \mathrm{FP},
  $$
  so $R \in \mathrm{FP}$. (The identical chain holds for $\mathrm{HCS}_{\mathrm{DAG}}$ since $\mathrm{HCS}_{\mathrm{DAG}}(\Phi) \in \mathrm{FP}$ and $R \le_m^p \mathrm{HCS}(\Psi) \le_m^p \mathrm{HCS}_{\mathrm{DAG}}(\Psi)$.) Since $R \in \mathrm{TFNP}$ was arbitrary, $\mathrm{TFNP} = \mathrm{FP}$. $\square$

---

## 4. Proof of Theorem 2 (Full $\Sigma_2$ Positive Theorem)

Let $\Phi$ be a consistent prenex sentence and let $\Psi = \exists y_1\dots\exists y_q\,\forall x_1\dots\forall x_p\,\psi(\bar{y}, \bar{x})$ be a consistent $\Sigma_2$ sentence such that $\Phi \vdash \Psi$. We prove $\mathrm{HCS}(\Psi) \le_m^p \mathrm{HCS}(\Phi)$ (both for tree-encoded and DAG-encoded input terms).

**Step 1 (Reduction to universal $\Phi$ and edge cases).** Choose the fresh Skolem function symbols of $Sk(\Phi)$ disjoint from the signature of $\Psi$. Since $Sk(\Phi) \vdash \Phi \vdash \Psi$ and $\mathrm{HCS}(Sk(\Phi)) = \mathrm{HCS}(\Phi)$ (identical up to fixed renaming of Skolem symbols), we may assume without loss of generality that $\Phi = \forall \bar{u}\,\phi(\bar{u})$ is universal (`hcon.tex`, L558–560). If $q = 0$, $\Psi$ is universal ($\Pi_1$) and Pudlák's Proposition 4.1 (`hcon.tex`, L552–601) applies; if $p = 0$, $\Psi$ is existential ($\Sigma_1$) and $\mathrm{HCS}(\Psi)$ is a finite problem (`hcon.tex`, L642–644). Assume henceforth $p, q \ge 1$.

**Step 2 (Herbrandization and topological ordering of witness tuples).** Since $\Phi \vdash \Psi$, the sentence
$$
\forall \bar{u}\,\phi(\bar{u}) \;\to\; \exists \bar{y}\,\forall \bar{x}\,\psi(\bar{y}, \bar{x})
\;\equiv\;
\exists \bar{y}\,\forall \bar{x}\,\exists \bar{u}\,\big(\phi(\bar{u}) \to \psi(\bar{y}, \bar{x})\big)
$$
is logically valid. Introducing fresh $q$-ary Herbrand function symbols $\bar{h} = (h_1, \dots, h_p)$ for $\forall \bar{x}$ yields the valid existential sentence
$$
\vdash\; \exists \bar{y}\,\exists \bar{u}\,\big(\phi(\bar{u}) \to \psi(\bar{y}, \bar{h}(\bar{y}))\big).
$$
By Herbrand's Theorem, there exist a fixed finite number $m \ge 1$ of $q$-tuples of terms $\bar{t}_1, \dots, \bar{t}_m$ and $N \ge 1$ tuples of terms $\bar{u}_1, \dots, \bar{u}_N$ in the language $\mathcal{L}(\Phi, \Psi, \bar{h})$ such that
$$
\Big(\bigwedge_{j=1}^N \phi(\bar{u}_j)\Big) \;\to\; \bigvee_{r=1}^m \psi\big(\bar{t}_r,\, \bar{h}(\bar{t}_r)\big) \tag{$\star$}
$$
is a **propositional tautology**. Deduplicate any syntactically identical tuples among $\bar{t}_1, \dots, \bar{t}_m$ (preserving tautologyhood). For each tuple $\bar{t}_r = (t_{r,1}, \dots, t_{r,q})$, define its max-component size $|\bar{t}_r| := \max_{1 \le b \le q} |t_{r,b}|$ (where $|t|$ denotes the number of symbol occurrences in term $t$), and sort $\bar{t}_1, \dots, \bar{t}_m$ in non-decreasing order of $|\bar{t}_r|$.

*Key Ordering Property:* Whenever a term $h_a(\bar{t}_{r'})$ ($1 \le a \le p$, $1 \le r' \le m$) occurs as a subterm of any component $t_{r,b}$ of $\bar{t}_r$, every component $t_{r', c}$ of $\bar{t}_{r'}$ is a strict proper subterm of $h_a(\bar{t}_{r'})$ and hence of $t_{r,b}$, so $|t_{r', c}| < |t_{r,b}| \le |\bar{t}_r|$ for all $c = 1,\dots,q$. Therefore $|\bar{t}_{r'}| < |\bar{t}_r|$, which forces **$r' < r$**!

**Step 3 (Syntactic substitution maps $\theta_{\vec{i}}$).** Let an instance of $\mathrm{HCS}(\Psi)$ be given. Here $Sk(\Psi) = \forall \bar{x}\,\psi(\bar{c}, \bar{x})$ with fresh constants $\bar{c} = (c_1,\dots,c_q)$, and the input consists of $n$ $p$-tuples of terms $\bar{\sigma}_i(\bar{c}) = (\sigma_{i,1}(\bar{c}), \dots, \sigma_{i,p}(\bar{c}))$ ($i = 1,\dots,n$) in $\mathcal{L}(\psi) \cup \{\bar{c}\}$ of total size $L$ (if $n = 0$, return the empty assignment). For any term $\eta(\bar{c})$ and any $q$-tuple of terms $\bar{\tau} = (\tau_1,\dots,\tau_q)$, write $\eta[\bar{\tau}/\bar{c}]$ for the simultaneous substitution of $\tau_b$ for $c_b$ ($b=1,\dots,q$).

For each $m$-tuple of indices $\vec{i} = (i_1, \dots, i_m) \in \{1,\dots,n\}^m$, define a map $\theta_{\vec{i}}$ on the syntactic terms occurring in ($\star$) by structural recursion on term size $|t|$:
- for any variable or constant $a$: $\theta_{\vec{i}}(a) := a$;
- for any function symbol $f \notin \{h_1,\dots,h_p\}$: $\theta_{\vec{i}}(f(s_1,\dots,s_k)) := f(\theta_{\vec{i}}(s_1), \dots, \theta_{\vec{i}}(s_k))$;
- for $h_a(\bar{s})$ ($1 \le a \le p$):
  - if $\bar{s}$ is syntactically equal to $\bar{t}_r$ for the (unique!) index $r \in \{1,\dots,m\}$:
    $$
    \theta_{\vec{i}}\big(h_a(\bar{t}_r)\big) \;:=\; \sigma_{i_r, a}\big[\theta_{\vec{i}}(\bar{t}_r) / \bar{c}\big];
    $$
  - otherwise ($\bar{s} \notin \{\bar{t}_1,\dots,\bar{t}_m\}$):
    $$
    \theta_{\vec{i}}\big(h_a(\bar{s})\big) \;:=\; h_a\big(\theta_{\vec{i}}(\bar{s})\big).
    $$

Check three immediate properties of $\theta_{\vec{i}}$:
1. **Well-definedness & triangular dependence:** Because $\bar{t}_1,\dots,\bar{t}_m$ are pairwise syntactically distinct and every recursive call evaluates $\theta_{\vec{i}}$ on strictly smaller subterms, $\theta_{\vec{i}}$ is uniquely well-defined. By the Key Ordering Property, every $h_a(\bar{t}_{r'})$ appearing inside $\bar{t}_r$ has $r' < r$; hence $\theta_{\vec{i}}(\bar{t}_r)$ depends **only on the prefix $(i_1,\dots,i_{r-1})$** (in particular, $\theta_{\vec{i}}(\bar{t}_1)$ is independent of $\vec{i}$). We therefore write $\bar{t}_r^*(i_1,\dots,i_{r-1}) := \theta_{\vec{i}}(\bar{t}_r)$.
2. **Tautology preservation:** Because ($\star$) is a propositional tautology (in logic without equality) and $\theta_{\vec{i}}$ is a well-defined function on syntactic terms (hence maps identical atomic formulas of ($\star$) to identical atomic formulas!), applying $\theta_{\vec{i}}$ to every atomic formula in ($\star$) yields the propositional tautology
   $$
   \Big(\bigwedge_{j=1}^N \phi\big(\theta_{\vec{i}}(\bar{u}_j)\big)\Big) \;\to\; \bigvee_{r=1}^m \psi\Big(\bar{t}_r^*(i_1,\dots,i_{r-1}),\; \bar{\sigma}_{i_r}\big[\bar{t}_r^*(i_1,\dots,i_{r-1}) / \bar{c}\big]\Big). \tag{$\star_{\vec{i}}$}
   $$
3. **Polynomial size bound (both trees and DAGs):** Since $m, N$ and the maximum symbol count $K$ of terms in ($\star$) are constants depending only on $\Phi \vdash \Psi$:
   - for **tree-encoded terms**, substituting terms of size $\le M$ for $\bar{c}$ inside $\sigma_{i,a}(\bar{c})$ produces size $\le L \cdot M + L$; by induction on $r$, $|\theta_{\vec{i}}(\bar{t}_r)| \le O(L^{r-1})$ and $|\theta_{\vec{i}}(\bar{u}_j)| \le O(L^m)$;
   - for **DAG-encoded terms**, substituting DAG nodes of size $\le M$ for $\bar{c}$ inside the DAG of $\bar{\sigma}_i$ adds at most $L$ new nodes, so $|\theta_{\vec{i}}(\bar{t}_r)|_{\mathrm{DAG}} = O(r \cdot L)$ and $|\theta_{\vec{i}}(\bar{u}_j)|_{\mathrm{DAG}} = O(m \cdot L)$.

**Step 4 (Single oracle query and $m$-round witness extraction).** Form the single conjunction
$$
\mathcal{F} \;:=\; \bigwedge_{\vec{i} \in \{1,\dots,n\}^m} \bigwedge_{j=1}^N \phi\big(\theta_{\vec{i}}(\bar{u}_j)\big),
$$
which has $N \cdot n^m = \mathrm{poly}(L)$ conjuncts and total size $\mathrm{poly}(L)$. As in Pudlák's Proposition 4.1 (`hcon.tex`, L595–600), let $\rho$ replace each maximal subterm of $\mathcal{F}$ whose outermost function symbol is not in $\mathcal{L}(\Phi)$ by a distinct fresh variable (assigning the same variable to syntactically identical maximal subterms); then $\rho$ is injective on atomic formulas of $\mathcal{F}$, and $\rho(\mathcal{F})$ is a valid polynomial-size instance of $\mathrm{HCS}(\Phi)$.

Make **one** query to the oracle for $\mathrm{HCS}(\Phi)$ on $\rho(\mathcal{F})$, obtaining a satisfying truth assignment $A_0$. Pull back via $A(\alpha) := A_0(\rho(\alpha))$ for every atom $\alpha$ occurring in $\mathcal{F}$, and extend $A$ to all atoms occurring in $\bigcup_{\vec{i}, r, i} \mathrm{Atoms}\big(\psi(\bar{t}_r^*(i_1,\dots,i_{r-1}), \bar{\sigma}_i[\bar{t}_r^*(i_1,\dots,i_{r-1})/\bar{c}])\big)$ by setting any unassigned atom to $\mathrm{FALSE}$. Notice that $A$ satisfies $\mathcal{F}$.

Now perform the deterministic $m$-step extraction walk ($r = 1, 2, \dots, m$):
- At round $r$, given the already-determined indices $(i_1,\dots,i_{r-1})$, evaluate $\bigwedge_{i=1}^n \psi(\bar{t}_r^*(i_1,\dots,i_{r-1}),\, \bar{\sigma}_i[\bar{t}_r^*(i_1,\dots,i_{r-1})/\bar{c}])$ under $A$:
  - **If it evaluates to $\mathrm{TRUE}$:** stop and set $\bar{\tau}^* := \bar{t}_r^*(i_1,\dots,i_{r-1})$.
  - **If it evaluates to $\mathrm{FALSE}$:** choose the first $i_r \in \{1,\dots,n\}$ such that $A$ falsifies $\psi(\bar{t}_r^*(i_1,\dots,i_{r-1}),\, \bar{\sigma}_{i_r}[\bar{t}_r^*(i_1,\dots,i_{r-1})/\bar{c}])$, and proceed to round $r+1$.

This walk **must** stop at some round $r \in \{1,\dots,m\}$: otherwise it constructs a complete tuple $\vec{i} = (i_1,\dots,i_m) \in \{1,\dots,n\}^m$ for which $A$ falsifies every disjunct on the right-hand side of ($\star_{\vec{i}}$) while satisfying the left-hand side $\bigwedge_{j=1}^N \phi(\theta_{\vec{i}}(\bar{u}_j))$ (a subconjunction of $\mathcal{F}$), contradicting the propositional tautology ($\star_{\vec{i}}$).

Finally, define the truth assignment $A'$ on every atomic subformula $\gamma(\bar{c})$ occurring in $\bigwedge_{i=1}^n \psi(\bar{c}, \bar{\sigma}_i(\bar{c}))$ by
$$
A'\big(\gamma(\bar{c})\big) \;:=\; A\big(\gamma[\bar{\tau}^* / \bar{c}]\big).
$$
Since syntactically identical atomic formulas map to syntactically identical atomic formulas under $[\bar{\tau}^* / \bar{c}]$, $A'$ is well-defined; and by the stopping condition at $\bar{\tau}^*$, $A'$ satisfies $\bigwedge_{i=1}^n \psi(\bar{c}, \bar{\sigma}_i(\bar{c}))$. Since $m$ is constant, the entire reduction runs in deterministic polynomial time using a single oracle query to $\mathrm{HCS}(\Phi)$, proving $\mathrm{HCS}(\Psi) \le_m^p \mathrm{HCS}(\Phi)$. $\square$

---

## 5. Independent Computational Verification

The companion exact zero-float script [`verify.py`](file:///Users/kolinhuang/Documents/open-math/targets/pudlak-1411.3304-herbrand-prenex/verify.py) instantiates the entire Theorem 1 construction on the concrete total polynomial search problem $\mathrm{DIVT}$ (Discrete Intermediate Value Theorem on $\{0,1\}^n$ with an explicit 8-register single-tape Turing machine $M$) and tests both Theorem 1 and Theorem 2 end-to-end:

1. **Suite 1 (Concrete $\mathrm{TFNP}$ machine $M$):** Verifies totality of $\mathrm{DIVT}$ and exact correctness and freezing behavior of the 8-register single-tape Turing machine $M$ across all $160$ pairs $(w, m)$ for $w \in \{0,1\}^{\le 4}$ and $m \in \{0,\dots,|w|+1\}$.
2. **Suite 2 (Syntax & Herbrand Equivalence $\Phi \dashv\vdash \Psi$):** Verifies exact free variables of $\Phi \in \Pi_1$ and $Sk(\Psi)$ and exhaustively checks the propositional Herbrand tautology underlying $\Phi \dashv\vdash \Psi$.
3. **Suite 3 (Poly-Time $\mathrm{HCS}_{\mathrm{DAG}}(\Phi)$ Halving Solver):** Implements the exact 4-pass solver of Lemma 3.4, verifying the Halving Lemma invariant $2^{|\sigma(x)|} \le |S_{G'}| \le L'$ and full clause satisfaction on four adversarial DAGs (deep depth-12 chain, mixed-sort nested $F$-terms, complete depth-4 binary tree with actual $F$-firing, and a shared DAG with exponential tree size), plus full axiom soundness on $2{,}880$ mixed-sort tuples of $\mathcal{M}_b$.
4. **Suite 4 (End-to-End Reduction $R_{\mathrm{DIVT}} \le_m^p \mathrm{HCS}(\Psi)$):** For all $15$ inputs $w \in \{0,1\}^{\le 3}$, builds the exact Tseitin CNF of $\mathcal{F}_w$ from Lemma 3.5, verifies that every valid witness pattern is satisfied by the Skolem model of $Sk(\Psi)$, and proves via pure unit-propagation refutation that **all $106$ invalid witness patterns are unsatisfiable** (even leaving all unconstrained bits and tape cells $> |w|$ completely free).
5. **Suite 5 (Theorem 2 — Full $\Sigma_2$ Many-One Reduction):** Exhaustively verifies the single-query $\Sigma_2$ Herbrand KPT reduction across all satisfying adversarial $\mathrm{HCS}(\Phi)$ oracle responses on interactive $m=2$ (both monotone and non-monotone XOR) and $m=3$ examples with nested $\bar{c}$-terms.
6. **Suite 6 (AST Zero-Float Audit):** Confirms via Python AST inspection that `verify.py` uses strictly exact integer/Boolean arithmetic with zero floating-point constants, casts, or true divisions.

Reproduce via:
```bash
python3 /Users/kolinhuang/Documents/open-math/targets/pudlak-1411.3304-herbrand-prenex/verify.py
```
