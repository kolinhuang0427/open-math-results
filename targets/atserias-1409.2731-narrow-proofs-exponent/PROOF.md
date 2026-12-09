# Tree-Like $\mathrm{LS}$ and $\mathrm{LS}^+$ Lower Bounds and a Sharp Degree-2 vs. Degree-4 Phase Transition for Relativized Pigeonhole Formulas

## Problem Settled & Primary Source

This document settles **Open Problem 2** from Section 6 (*Concluding Remarks*) of:

> **Primary source:** Albert Atserias, Massimo Lauria, and Jakob Nordström, *"Narrow Proofs May Be Maximally Long"*, *Proceedings of the 29th IEEE Conference on Computational Complexity (CCC 2014)* / *ACM Transactions on Computational Logic (ToCL)* 17(3), Article 19 (2016), [`arXiv:1409.2731v1`](https://arxiv.org/abs/1409.2731v1), §6 (`concludingremarks.tex`, lines 65–69):
>
> *"For tree-like Lovász-Schrijver ($\mathrm{LS}$), however, we believe that our formulas should be hard (and that the method of proof should be similar, with long paths in the refutation tree playing the role of long monomials). In view of the Lasserre upper bound, for tree-like $\mathrm{LS}^+$ we do not know what to believe."*

We settle **both** questions negatively for the standard syntactic Lovász–Schrijver calculi $\mathrm{LS}$ and $\mathrm{LS}^+$ (Grigoriev–Hirsch–Pasechnik 2002; Pudlák 1999) and for their static counterparts $\text{static }\mathrm{LS}$ and $\text{static }\mathrm{LS}^+$ (i.e., $\mathrm{SA}+\mathrm{Squares}$ of linear polynomials):

1. **Tree-like $\mathrm{LS}$ (and tree-like $\mathrm{LS}_d$ for any $2 \le d \le \infty$, and static $\mathrm{LS}$):** Both the 3-CNF formula $\mathrm{ERPHP}_n^{k, k-1}$ and the 4-CNF formula $\mathrm{RPHP}_n^{k, k-1}$ of Atserias–Lauria–Nordström (2014) require size at least $\bigl(\frac{n}{2k\log_2 n}\bigr)^k = n^{\Omega(k)}$ (Theorem 1).
2. **Tree-like $\mathrm{LS}^+$ (and static $\mathrm{LS}^+$):** Despite the polynomial-size constant-rank Lasserre refutations of $\mathrm{ERPHP}_n^{k, k-1}$, both $\mathrm{ERPHP}_n^{k, k-1}$ and $\mathrm{RPHP}_n^{k, k-1}$ remain maximally hard for tree-like $\mathrm{LS}^+$ and static $\mathrm{LS}^+$, requiring size at least $\frac{1}{2}\bigl(\frac{n}{58k\log_2 n}\bigr)^{k-2} = n^{\Omega(k)}$ (Theorem 2).
3. **Sharp Degree-2 vs. Degree-4 Phase Transition:** We sharpen the Lasserre upper bound of Atserias–Lauria–Nordström (2014, Lemma 5.2) from rank $9$ (size $O(k^3 n^2)$) down to **rank $4$ and size $O(k n^2)$** on both $\mathrm{RPHP}_n^{k, k-1}$ and the literal 3-CNF $\mathrm{ERPHP}_n^{k, k-1}$ (Theorem 3). Thus the complexity collapse from $n^{\Omega(k)}$ to $\mathrm{poly}(n,k)$ occurs sharply between squares of **linear** polynomials (static $\mathrm{LS}_2^+$ / tree-like $\mathrm{LS}^+$) and squares of **quadratic** polynomials (rank-4 Lasserre / static $\mathrm{LS}_4^+$), yielding an unconditional exponential separation on an explicit 3-CNF family (Corollary 4).

**Scope clarity.** Two separate caveats are noted up front:
- Our lower bounds apply to the standard stepwise/syntactic tree-like $\mathrm{LS}$, $\mathrm{LS}^+$, and $\mathrm{LS}_d$ calculi (GHP02 §2.3; Pudlák 1999) and to static $\mathrm{LS}$ and static $\mathrm{LS}^+$ (GHP02 §2.5), with or without twin variables, arbitrary fan-in conical combinations, and arbitrary real coefficients. See Remark 2.3 for the distinction with projected round-based $N$-cut trees.
- Open Problem 1 in `arXiv:1409.2731v1` §6 (`concludingremarks.tex` L25–48, closing the $N^{w/2}$ vs. $N^w$ exponent gap for general Resolution on width-$w$ $O(1)$-CNFs) is a distinct question and is not claimed here.

---

## 1. Main Results

Throughout, $[m] := \{1, \dots, m\}$, $\binom{S}{k}$ denotes the family of $k$-element subsets of $S$, and $\log_2$ denotes base-2 logarithm. All lower bounds hold for arbitrary real coefficients (with no bit-size restriction) and count the **number of leaves** in a tree-like derivation (or **number of summands** in a static derivation), which is a lower bound on both proof length and bit-size.

### Theorem 1 (Tree-Like $\mathrm{LS}$, Tree-Like $\mathrm{LS}_d$, and Static $\mathrm{LS}$ Lower Bound)
*Let $n$ and $k$ be integers satisfying $2 \le k \le \frac{n}{4\log_2 n}$ (which implies $n \ge 44$). Every static $\mathrm{LS}$ refutation — and hence every tree-like $\mathrm{LS}$ or tree-like $\mathrm{LS}_d$ ($2 \le d \le \infty$) refutation, with or without twin variables — of $\mathrm{RPHP}_n^{k,k-1}$ or $\mathrm{ERPHP}_n^{k,k-1}$ (with $k \ge 3$, or $k = 2$ using the already-2-clause `(Qdef)` $\bar{r}_v \lor q_{v,1}$) has summand/leaf-size at least*
$$S \;\ge\; \left(\frac{n}{2 k \log_2 n}\right)^k.$$
*In particular, whenever $k = O(n^c)$ for a constant $c < 1$, both $\mathrm{ERPHP}_n^{k,k-1}$ (3-CNF, $N = \Theta(n^2)$ variables, Resolution width $w = 2k+1$) and $\mathrm{RPHP}_n^{k,k-1}$ (4-CNF, $N = \Theta(kn)$ variables, Resolution width $w = 2k+1$) require tree-like $\mathrm{LS}$ and static $\mathrm{LS}$ refutation size $n^{\Omega(k)} = N^{\Omega(w)}$.*

### Theorem 2 (Tree-Like $\mathrm{LS}^+$ and Static $\mathrm{LS}^+$ Lower Bound)
*Let $n$ and $k$ be integers satisfying $3 \le k \le \frac{n}{128\log_2 n}$ (which implies $n \ge 4683$). Every static $\mathrm{LS}^+$ refutation — and hence every tree-like $\mathrm{LS}^+$ refutation, with or without twin variables — of $\mathrm{ERPHP}_n^{k,k-1}$ or $\mathrm{RPHP}_n^{k,k-1}$ has summand/leaf-size at least*
$$S \;\ge\; \frac{1}{2}\left(\frac{n}{58 k \log_2 n}\right)^{k-2}.$$
*In particular, for every constant $c < 1$ and $k = O(n^c)$ ($k \ge 3$), both $\mathrm{ERPHP}_n^{k,k-1}$ and $\mathrm{RPHP}_n^{k,k-1}$ require tree-like $\mathrm{LS}^+$ and static $\mathrm{LS}^+$ refutation size $n^{\Omega(k)} = N^{\Omega(w)}$.*

### Theorem 3 (Sharp Degree-2 vs. Degree-4 Phase Transition: Rank-4 Lasserre Upper Bound)
*For all integers $n > k \ge 3$ with $n \ge 4$, both $\mathrm{RPHP}_n^{k,k-1}$ and the literal 3-CNF formula $\mathrm{ERPHP}_n^{k,k-1}$ admit explicit Lasserre (static $\mathrm{LS}_4^+$) refutations of **rank $4$** and expanded monomial size $O(k n^2)$ (which is linear in the formula size $\Theta(k n^2)$).*

### Corollary 4 (Unconditional Exponential Separation on Explicit 3-CNFs)
*Setting $k := \lfloor \sqrt{n} \rfloor$ in $\mathrm{ERPHP}_n^{k,k-1}$ yields an explicit family of unsatisfiable 3-CNF formulas on $N = \Theta(n^2)$ variables with $O(N^{5/4})$ clauses such that:*
1. *Lasserre refutes $\mathrm{ERPHP}_n^{k,k-1}$ in rank $4$ and size $O(N^{5/4})$;*
2. *every tree-like $\mathrm{LS}^+$ and every static $\mathrm{LS}^+$ refutation of $\mathrm{ERPHP}_n^{k,k-1}$ requires size $2^{\Omega(N^{1/4} \log N)}$.*

---

## 2. Exact Definitions

### 2.1 Relativized Pigeonhole Formulas $\mathrm{RPHP}_n^{k,k-1}$ and $\mathrm{ERPHP}_n^{k,k-1}$

We follow `arXiv:1409.2731v1` §3 (`narrowproofs.tex`, equations (3.1a)–(3.1e) and (3.2a)–(3.2j)) verbatim. Fix integers $n > k \ge 2$ (for 3-CNF splitting of $p$-clauses, $n \ge 4$).

**Formula $\mathrm{RPHP}_n^{k,k-1}$ (wide / 4-CNF encoding).** The variables are $p_{u,v}$ ($u \in [k], v \in [n]$), $r_v$ ($v \in [n]$), and $q_{v,w}$ ($v \in [n], w \in [k-1]$). The clauses are:
$$\begin{aligned}
\text{(Pdef)} &\quad p_{u,1} \lor p_{u,2} \lor \dots \lor p_{u,n} && (u \in [k]), \\
\text{(Pinj)} &\quad \bar{p}_{u,v} \lor \bar{p}_{u',v} && (u,u' \in [k],\, u \neq u',\, v \in [n]), \\
\text{(Pimg)} &\quad \bar{p}_{u,v} \lor r_v && (u \in [k],\, v \in [n]), \\
\text{(Qdef)} &\quad \bar{r}_v \lor q_{v,1} \lor \dots \lor q_{v,k-1} && (v \in [n]), \\
\text{(Qinj)} &\quad \bar{r}_v \lor \bar{r}_{v'} \lor \bar{q}_{v,w} \lor \bar{q}_{v',w} && (v,v' \in [n],\, v \neq v',\, w \in [k-1]).
\end{aligned}$$
If `(Pdef)` and `(Qdef)` are split into 3-clauses via extension variables $y_{u,v}$ ($u \in [k], v \in \{2,\dots,n-2\}$) and $z_{v,w}$ ($v \in [n], w \in [k-3]$ for $k \ge 4$) while leaving `(Qinj)` as 4-clauses, one obtains the 4-CNF version on $N = O(kn)$ variables. If only `(Pdef)` is split via $y_{u,v}$ (for bounded $k$, or leaving `(Qdef)` wide), no $z_{v,w}$ variables are introduced.

**Formula $\mathrm{ERPHP}_n^{k,k-1}$ (3-CNF encoding, `narrowproofs.tex` (3.2a)–(3.2j)).** For $n \ge 4$ and $k \ge 2$ (with $k \ge 3$ in `narrowproofs.tex`; when $k = 2$, `(Qdef)` is already the 2-clause $\bar{r}_v \lor q_{v,1}$ and no $z_{v,w}$ variables are needed), introduce extension variables $y_{u,v}$ ($u \in [k], v \in \{2, \dots, n-2\}$), $z_{v,w}$ ($v \in [n], w \in [k-3]$ when $k \ge 4$; none when $k \le 3$), and $r_{v,v'}$ ($v,v' \in [n], v \neq v'$ — whether indexed by ordered pairs $v \neq v'$ as in `narrowproofs.tex` (3.2i)–(3.2j) or unordered pairs $v < v'$, every argument below holds identically). The clauses are:
$$\begin{aligned}
\text{(PdefA)} &\quad p_{u,1} \lor p_{u,2} \lor y_{u,2} && (u \in [k]), \\
\text{(PdefB)} &\quad \bar{y}_{u,v} \lor p_{u,v+1} \lor y_{u,v+1} && (u \in [k],\, v \in \{2,\dots,n-3\}), \\
\text{(PdefC)} &\quad \bar{y}_{u,n-2} \lor p_{u,n-1} \lor p_{u,n} && (u \in [k]), \\
\text{(QdefA)} &\quad \bar{r}_v \lor q_{v,1} \lor z_{v,1} \quad (\text{or } \bar{r}_v \lor q_{v,1} \lor q_{v,2} \text{ if } k=3;\ \bar{r}_v \lor q_{v,1} \text{ if } k=2) && (v \in [n]), \\
\text{(QdefB)} &\quad \bar{z}_{v,w} \lor q_{v,w+1} \lor z_{v,w+1} && (v \in [n],\, w \in [k-4]), \\
\text{(QdefC)} &\quad \bar{z}_{v,k-3} \lor q_{v,k-2} \lor q_{v,k-1} && (v \in [n],\, \text{when } k \ge 4), \\
\text{(Pinj)} &\quad \bar{p}_{u,v} \lor \bar{p}_{u',v} && (u \neq u' \in [k],\, v \in [n]), \\
\text{(Pimg)} &\quad \bar{p}_{u,v} \lor r_v && (u \in [k],\, v \in [n]), \\
\text{(Rpair)} &\quad \bar{r}_v \lor \bar{r}_{v'} \lor r_{v,v'} && (v \neq v' \in [n]), \\
\text{(Qinj3)} &\quad \bar{r}_{v,v'} \lor \bar{q}_{v,w} \lor \bar{q}_{v',w} && (v \neq v' \in [n],\, w \in [k-1]).
\end{aligned}$$
Total variables: $N = \Theta(n^2)$; total clauses: $\Theta(k n^2)$; Resolution width: $2k+1$ (`arXiv:1409.2731v1`, Theorem 3.1).

For each $v \in [n]$, we say that the variables $\{q_{v,w} : w \in [k-1]\} \cup \{z_{v,w} : w \in [k-3]\}$ **mention pigeon $v$**. (Note: $r_v, r_{v,v'}, p_{u,v}, y_{u,v}$ do *not* count as mentioning pigeon $v$, exactly as in `narrowproofs.tex` §3.) For any polynomial or clause $F$, let $V(F) \subseteq [n]$ denote the set of pigeons mentioned by variables occurring in $F$.

### 2.2 Semialgebraic Translation and Proof Systems

Following `arXiv:1409.2731v1` §2 (`preliminaries.tex` L248–385) and Grigoriev–Hirsch–Pasechnik (2002, §2.3 & §2.5), each clause $C = \bigvee_{i \in P} x_i \lor \bigvee_{j \in N} \bar{x}_j$ over Boolean variables $X = \{x_1,\dots,x_N\}$ (identifying $\top = 1, \bot = 0$) is translated into the linear polynomial inequality
$$A_C(x) := \sum_{i \in P} x_i + \sum_{j \in N} (1 - x_j) - 1 \;\ge\; 0.$$
Notice that for every $\tau \in \{0,1\}^X$, $A_C(\tau) \ge 0$ if and only if $\tau$ satisfies $C$. The set of **initial and Boolean axioms** $\mathcal{A}(F)$ consists of:
- $A_C(x) \ge 0$ for each clause $C \in F$;
- $x_i \ge 0$, $1 - x_i \ge 0$, $1 \ge 0$, $x_i^2 - x_i \ge 0$, and $x_i - x_i^2 \ge 0$ for each $x_i \in X$.

*(Twin variables.)* Optionally, one may adjoin twin variables $\bar{X} = \{\bar{x}_1,\dots,\bar{x}_N\}$ together with the axioms $\bar{x}_i \ge 0$, $1 - \bar{x}_i \ge 0$, $\bar{x}_i^2 - \bar{x}_i \ge 0$, $\bar{x}_i - \bar{x}_i^2 \ge 0$, $1 - x_i - \bar{x}_i \ge 0$, and $-1 + x_i + \bar{x}_i \ge 0$.

**Definition 2.1 (Dynamic $\mathrm{LS}$, $\mathrm{LS}^+$, and $\mathrm{LS}_d$; GHP02 §2.3–2.4, Pudlák 1999).**
A derivation in $\mathrm{LS}_d$ ($2 \le d \le \infty$; with $\mathrm{LS} = \mathrm{LS}_2$) is a directed acyclic graph whose nodes are labeled by polynomial inequalities $P(x) \ge 0$ of degree at most $d$:
- **Leaves:** Elements of $\mathcal{A}(F)$ (plus twin axioms if twin variables are allowed).
- **Conical combination:** From premises $P_1 \ge 0, \dots, P_t \ge 0$ (arbitrary fan-in $t \ge 1$) and nonnegative reals $\alpha_1, \dots, \alpha_t \ge 0$, infer $\sum_{r=1}^t \alpha_r P_r \ge 0$.
- **Lift (multiplication):** From a premise $f \ge 0$ with $\deg(f) \le d - 1$ (for $\mathrm{LS} = \mathrm{LS}_2$, $\deg(f) \le 1$, i.e., $f$ is linear) and a variable $x_i \in X$ (or $\bar{x}_i \in \bar{X}$), infer $x_i f \ge 0$ or $(1 - x_i) f \ge 0$ (or $\bar{x}_i f \ge 0$, $(1 - \bar{x}_i) f \ge 0$).

The system **$\mathrm{LS}^+$** extends $\mathrm{LS} = \mathrm{LS}_2$ by allowing leaves of the form $\ell(x)^2 \ge 0$, where $\ell$ is any **linear** polynomial ($\deg(\ell) \le 1$) with real coefficients. A **refutation** derives $-1 \ge 0$ at its unique root. A refutation is **tree-like** if its derivation DAG is a rooted tree (every derived inequality is used as a premise at most once). Its **leaf-size** $S$ is the number of leaves of the tree (clearly $S \le |T| \le \text{bit-size}(T)$).

**Definition 2.2 (Static $\mathrm{LS}$, Static $\mathrm{LS}^+$, and Lasserre; GHP02 §2.5, ALN14 §2).**
A **static $\mathrm{LS}^+$** refutation (also called $\mathrm{SA}+\mathrm{Squares}$ of linear polynomials) of $F$ is a formal polynomial identity in $\mathbb{R}[X]$:
$$-1 \;=\; \sum_{u \in L_{\mathrm{ax}}} \beta_u \, M_u(x) \, A_u(x) \;+\; \sum_{u \in L_{\mathrm{sq}}} \beta_u \, M_u(x) \, \big(\ell_u(x)\big)^2, \tag{1}$$
where $\beta_u \ge 0$, each $M_u(x) = \prod_{i \in P_u} x_i^{a_{u,i}} \prod_{j \in N_u} (1 - x_j)^{b_{u,j}}$ is a finite (possibly empty, equal to $1$) product of factors $x_i$ and $(1 - x_j)$ with positive integer exponents $a_{u,i}, b_{u,j} \ge 1$, each $A_u \in \mathcal{A}(F)$, and each $\ell_u \in \mathbb{R}[X]$ has $\deg(\ell_u) \le 1$. A **static $\mathrm{LS}$** refutation is one with $L_{\mathrm{sq}} = \emptyset$. The **summand-size** is $S := |L_{\mathrm{ax}}| + |L_{\mathrm{sq}}|$.

A **Lasserre** refutation (ALN14 `preliminaries.tex` L275, L306–385) has the exact same form (1) except that $\ell_u$ may be a polynomial of arbitrary degree; its **rank** is $\max_{u} \deg(M_u A_u \text{ or } M_u \ell_u^2)$ (the maximum degree of the expanded summands) and its **size** is the sum over all $u$ of the number of monomials in the expansion of each summand.

**Remark 2.3 (Scope of tree-like $\mathrm{LS}$ / $\mathrm{LS}^+$ formulations).**
Definition 2.1 is the standard syntactic Lovász–Schrijver calculus of Grigoriev–Hirsch–Pasechnik (2002, §2.3) and Pudlák (1999), and matches the exact picture in `arXiv:1409.2731v1` §6 (*"with long paths in the refutation tree playing the role of long monomials"*): each lift step multiplies a single premise by one literal $x_i$ or $(1 - x_i)$, so each root-to-leaf path in a tree-like refutation produces one conjunction $M_u$. In an alternative projected round-based formulation (where every node of a derivation tree is a *linear* inequality derived by a single $N$-cut or $N_+$-cut, and a single child linear inequality $f_u$ may be multiplied by a nonnegative linear combination $Q_{v,u}(x) = \alpha_0 + \sum_i \alpha_i x_i + \sum_i \beta_i(1-x_i)$ without duplicating $f_u$'s subtree), unwinding $Q_{v,u}$ along a path of depth $d$ can create $(2N)^d$ summands; proving $n^{\Omega(k)}$ size lower bounds for that projected round-based tree model on $\mathrm{ERPHP}_n^{k,k-1}$ does not follow from Lemma 1 and remains open.

---

## 3. Tree Unwinding (Lemma 1)

### Lemma 1 (Unwinding Tree-Like $\mathrm{LS}_d$ and $\mathrm{LS}^+$)
*Every tree-like $\mathrm{LS}^+$ refutation $T$ of $F$ (with or without twin variables) having $S$ leaves yields a static $\mathrm{LS}^+$ refutation (1) of $F$ without twin variables of summand-size at most $S$. Similarly, every tree-like $\mathrm{LS}_d$ ($2 \le d \le \infty$) refutation with $S$ leaves yields a static $\mathrm{LS}$ refutation without twin variables of summand-size at most $S$.*

**Proof.** We first prove by structural induction on subtrees $T_v$ rooted at node $v \in T$ that the polynomial $P_v$ labeling $v$ satisfies the formal identity
$$P_v \;=\; \sum_{u \in \mathrm{Leaves}_{\mathrm{ax}}(T_v)} \beta_{v,u} \, M_{v,u} \, A_u \;+\; \sum_{u \in \mathrm{Leaves}_{\mathrm{sq}}(T_v)} \beta_{v,u} \, M_{v,u} \, \ell_u^2,$$
where $\beta_{v,u} \ge 0$, $M_{v,u}$ is the product of all lift multipliers along the unique path from $v$ to leaf $u$, and the leaf set of $T_v$ is partitioned into axiom leaves $\mathrm{Leaves}_{\mathrm{ax}}(T_v)$ and square leaves $\mathrm{Leaves}_{\mathrm{sq}}(T_v)$ (empty for $\mathrm{LS}_d$).
- *Base case ($v$ is a leaf):* Take $\beta_{v,v} = 1$ and $M_{v,v} = 1$.
- *Conical combination ($P_v = \sum_{r=1}^t \alpha_r P_{c_r}$, $\alpha_r \ge 0$):* Because $T$ is a tree, the subtrees $T_{c_1}, \dots, T_{c_t}$ have pairwise disjoint leaf sets. Multiplying the inductive identity for $T_{c_r}$ by $\alpha_r \ge 0$ and summing over $r \in [t]$ preserves nonnegativity of $\beta_{v,u} = \alpha_r \beta_{c_r, u}$ and sets $M_{v,u} = M_{c_r, u}$.
- *Lift ($P_v = \lambda \cdot P_c$ with $\lambda \in \{x_i, 1 - x_i, \bar{x}_i, 1 - \bar{x}_i\}$):* Multiplying the inductive identity for $T_c$ by $\lambda$ replaces each $M_{c,u}$ by $\lambda \cdot M_{c,u} = M_{v,u}$ and leaves the leaf sets and $\beta_{v,u}$ unchanged.

Applying this to the root ($P_{\mathrm{root}} = -1$) gives a static identity with $|L_{\mathrm{ax}}| + |L_{\mathrm{sq}}| = S$. Finally, if twin variables $\bar{X}$ occur, apply the ring homomorphism $\Phi : \mathbb{R}[X \cup \bar{X}] \to \mathbb{R}[X]$ fixing $X$ and sending $\bar{x}_i \mapsto 1 - x_i$. Under $\Phi$:
- $\Phi(-1) = -1$;
- $\Phi(\bar{x}_i) = 1 - x_i$ and $\Phi(1 - \bar{x}_i) = x_i$, so every $\Phi(M_u)$ remains a product of factors $x_i$ and $(1 - x_j)$;
- $\Phi(\pm(1 - x_i - \bar{x}_i)) = 0$ (such summands drop out);
- $\Phi(\pm(\bar{x}_i^2 - \bar{x}_i)) = \pm((1-x_i)^2 - (1-x_i)) = \pm(x_i^2 - x_i) \in \mathcal{A}(F)$;
- $\Phi(\bar{x}_i) = 1 - x_i \in \mathcal{A}(F)$ and $\Phi(1 - \bar{x}_i) = x_i \in \mathcal{A}(F)$;
- every linear polynomial $\ell_u(x, \bar{x})$ maps to a linear polynomial $\Phi(\ell_u) \in \mathbb{R}[X]$.

Thus we obtain a valid static $\mathrm{LS}^+$ (resp. static $\mathrm{LS}$) refutation without twin variables of summand-size at most $S$. $\square$

---

## 4. Core Spectral and Conditioning Lemmas on $\mathrm{PHP}_{k'}^{k'-1}$

To defeat arbitrary linear squares $(\ell_u(x))^2$ in Theorem 2, we analyze the quadratic form induced by the Atserias–Lauria–Nordström partial-injection pseudoexpectation on $\mathrm{PHP}_{k'}^{k'-1}$. The key algebraic fact is that although this quadratic form is **not** positive semidefinite (indeed, $\mathrm{PHP}_{k'}^{k'-1}$ has a rank-2 $\mathrm{LS}^+$ refutation via $(1 - \sum_v q_{v,w})^2$), its **negativity is completely controlled by the two smallest-energy pigeons** — no matter how arbitrarily large the weights of the remaining $k'-2$ pigeons are.

### Lemma 2 (Column SOS Inequality)
*For every integer $k' \ge 3$ and all real numbers $x_1, \dots, x_{k'} \in \mathbb{R}$,*
$$\sum_{i=1}^{k'} x_i^2 - \frac{1}{k' - 1}\left(\sum_{i=1}^{k'} x_i\right)^2 \;\ge\; -2 \, x_{k'-1} x_{k'}. \tag{2}$$

**Proof.** Let $j := k' - 2 \ge 1$, $S := \sum_{i=1}^j x_i$, and $T := x_{k'-1} + x_{k'}$. By the algebraic identity $\sum_{i=1}^j x_i^2 - \frac{S^2}{j} = \frac{1}{j} \sum_{1 \le a < b \le j} (x_a - x_b)^2$ and $x_{k'-1}^2 + x_{k'}^2 + 2 x_{k'-1} x_{k'} = T^2$, we have identically
$$\begin{aligned}
\sum_{i=1}^{k'} x_i^2 - \frac{(S + T)^2}{j + 1} + 2 x_{k'-1} x_{k'}
&= \frac{1}{j} \sum_{1 \le a < b \le j} (x_a - x_b)^2 + \frac{S^2}{j} + T^2 - \frac{(S + T)^2}{j + 1} \\
&= \frac{1}{j} \sum_{1 \le a < b \le j} (x_a - x_b)^2 + \frac{(S - j T)^2}{j(j + 1)} \;\ge\; 0.
\end{aligned}$$
Indeed, expanding the second term gives $\frac{S^2 - 2 j S T + j^2 T^2}{j(j+1)} = \bigl(\frac{1}{j} - \frac{1}{j+1}\bigr) S^2 - \frac{2}{j+1} S T + \bigl(1 - \frac{1}{j+1}\bigr) T^2$. $\square$

### Lemma 3 (Two-Smallest Centered Row Energy Lower Bound on $\mathrm{PHP}_{k'}^{k'-1}$)
*Let $k' \ge 3$, let $B$ be a set of $k'$ pigeons, and let $W$ be a set of $m := k' - 1 \ge 2$ holes. Let $\widetilde{\mathbb{E}}_{B,W}$ be the linear functional on polynomials of degree at most $2$ in $\{q_{v,w} : v \in B, w \in W\}$ defined by:*
$$\widetilde{\mathbb{E}}_{B,W}[1] = 1, \quad \widetilde{\mathbb{E}}_{B,W}[q_{v,w}] = \widetilde{\mathbb{E}}_{B,W}[q_{v,w}^2] = \frac{1}{m},$$
$$\widetilde{\mathbb{E}}_{B,W}[q_{v,w} q_{v',w'}] = \begin{cases} \dfrac{1}{m(m-1)} & \text{if } v \neq v' \text{ and } w \neq w', \\[6pt] 0 & \text{if } (v = v', w \neq w') \text{ or } (v \neq v', w = w'). \end{cases}$$
*For any $C \in \mathbb{R}$ and any matrix $(\beta_{v,w})_{v \in B, w \in W} \in \mathbb{R}^{B \times W}$, let $Q := \sum_{v \in B} \sum_{w \in W} \beta_{v,w} q_{v,w}$, and for each $v \in B$ define the centered row energy*
$$W_{v,W}^{\mathrm{cent}} := \sum_{w \in W} \big(\beta_{v,w} - \bar{\beta}_{v,W}\big)^2, \qquad \bar{\beta}_{v,W} := \frac{1}{m} \sum_{w \in W} \beta_{v,w}.$$
*Then for every pair of distinct pigeons $v^*, v^{**} \in B$,*
$$\widetilde{\mathbb{E}}_{B,W}\big[(C + Q)^2\big] \;\ge\; -\frac{1}{k' - 2}\Big(W_{v^*, W}^{\mathrm{cent}} + W_{v^{**}, W}^{\mathrm{cent}}\Big). \tag{3}$$

**Proof.** For each $v \in B$ and $w \in W$, write $\beta_{v,w} = \bar{\beta}_{v,W} + \tilde{\beta}_{v,w}$, so that $\sum_{w \in W} \tilde{\beta}_{v,w} = 0$ and $\sum_{w \in W} \tilde{\beta}_{v,w}^2 = W_{v,W}^{\mathrm{cent}}$. Define $C' := C + \sum_{v \in B} \bar{\beta}_{v,W}$ and $\tilde{Q} := \sum_{v \in B} \sum_{w \in W} \tilde{\beta}_{v,w} q_{v,w}$. Observe that for every $v \in B$, the polynomial $\Delta_v := \sum_{w \in W} q_{v,w} - 1$ satisfies:
- $\widetilde{\mathbb{E}}_{B,W}[\Delta_v] = m \cdot \frac{1}{m} - 1 = 0$;
- $\widetilde{\mathbb{E}}_{B,W}[\Delta_v \, q_{v,w'}] = \frac{1}{m} - \frac{1}{m} = 0$ for all $w' \in W$;
- $\widetilde{\mathbb{E}}_{B,W}[\Delta_v \, q_{v',w'}] = (m-1)\cdot \frac{1}{m(m-1)} - \frac{1}{m} = 0$ for all $v' \neq v$ and $w' \in W$.

Hence $\Delta_v$ is orthogonal to every linear polynomial (including $1$ and every $q_{v',w'}$) under the bilinear form $(f,g) \mapsto \widetilde{\mathbb{E}}_{B,W}[fg]$. Since $C + Q = C' + \tilde{Q} + \sum_{v \in B} \bar{\beta}_{v,W} \Delta_v$, it follows that
$$\widetilde{\mathbb{E}}_{B,W}\big[(C + Q)^2\big] = \widetilde{\mathbb{E}}_{B,W}\big[(C' + \tilde{Q})^2\big] = (C')^2 + 2 C' \widetilde{\mathbb{E}}_{B,W}[\tilde{Q}] + \widetilde{\mathbb{E}}_{B,W}[\tilde{Q}^2].$$
First, $\widetilde{\mathbb{E}}_{B,W}[\tilde{Q}] = \frac{1}{m} \sum_{v \in B} \sum_{w \in W} \tilde{\beta}_{v,w} = 0$. Second, since $\sum_{w' \in W \setminus \{w\}} \tilde{\beta}_{v',w'} = -\tilde{\beta}_{v',w}$ for every $v' \in B$ and $w \in W$, we compute directly:
$$\begin{aligned}
\widetilde{\mathbb{E}}_{B,W}[\tilde{Q}^2]
&= \frac{1}{m} \sum_{v \in B} \sum_{w \in W} \tilde{\beta}_{v,w}^2 + \frac{1}{m(m-1)} \sum_{\substack{v,v' \in B \\ v \neq v'}} \sum_{w \in W} \tilde{\beta}_{v,w} \!\left(\sum_{w' \in W \setminus \{w\}} \tilde{\beta}_{v',w'}\right) \\
&= \frac{1}{m} \sum_{w \in W} \sum_{v \in B} \tilde{\beta}_{v,w}^2 - \frac{1}{m(m-1)} \sum_{w \in W} \left[\left(\sum_{v \in B} \tilde{\beta}_{v,w}\right)^2 - \sum_{v \in B} \tilde{\beta}_{v,w}^2\right] \\
&= \frac{1}{m - 1} \sum_{w \in W} \left[\sum_{v \in B} \tilde{\beta}_{v,w}^2 - \frac{1}{m} \left(\sum_{v \in B} \tilde{\beta}_{v,w}\right)^2\right].
\end{aligned}$$
Applying Lemma 2 to each column $(\tilde{\beta}_{v,w})_{v \in B}$ with $v^*, v^{**}$ placed in the final two positions, together with $(C')^2 \ge 0$, $m - 1 = k' - 2$, and $-2ab \ge -(a^2 + b^2)$, yields
$$\widetilde{\mathbb{E}}_{B,W}\big[(C + Q)^2\big] \;\ge\; \frac{1}{k'-2} \sum_{w \in W} (-2 \tilde{\beta}_{v^*,w} \tilde{\beta}_{v^{**},w}) \;\ge\; -\frac{1}{k'-2} \sum_{w \in W} \big(\tilde{\beta}_{v^*,w}^2 + \tilde{\beta}_{v^{**},w}^2\big) \;=\; -\frac{W_{v^*,W}^{\mathrm{cent}} + W_{v^{**},W}^{\mathrm{cent}}}{k'-2}. \quad \square$$

**Sub-hole monotonicity.** For any vector $\tilde{\beta}_v = (\tilde{\beta}_{v,1}, \dots, \tilde{\beta}_{v,k-1}) \in \mathbb{R}^{k-1}$, define its full centered energy $W_v := \sum_{w=1}^{k-1} (\tilde{\beta}_{v,w} - \mu_v)^2$, where $\mu_v := \frac{1}{k-1}\sum_{w=1}^{k-1} \tilde{\beta}_{v,w}$. For every non-empty subset $W \subseteq [k-1]$, since $\bar{\beta}_{v,W}$ minimizes $c \mapsto \sum_{w \in W} (\tilde{\beta}_{v,w} - c)^2$ over $c \in \mathbb{R}$,
$$W_{v,W}^{\mathrm{cent}} = \sum_{w \in W} (\tilde{\beta}_{v,w} - \bar{\beta}_{v,W})^2 \;\le\; \sum_{w \in W} (\tilde{\beta}_{v,w} - \mu_v)^2 \;\le\; \sum_{w=1}^{k-1} (\tilde{\beta}_{v,w} - \mu_v)^2 = W_v. \tag{4}$$

### Lemma 4 (Multilinearization and Conditioning of the Partial-Injection Functional)
*Fix $V^* \in \binom{[n]}{k}$ ($k \ge 2$). Let $X_{V^*} := \bigcup_{v \in V^*} \big(\{q_{v,w} : w \in [k-1]\} \cup \{z_{v,w} : w \in [k-3]\}\big)$ (with no $z$-variables if $k \le 3$ or for $\mathrm{RPHP}$). Let $\mu : \mathbb{R}[X_{V^*}] \to \mathbb{R}[X_{V^*}]$ be the $\mathbb{R}$-linear multilinearization map acting on monomials by $\mu\bigl(\prod_{x \in X_{V^*}} x^{d_x}\bigr) := \prod_{x : d_x \ge 1} x$. For each set $S \subseteq V^*$ with $|S| \le k - 1$ and each injection $\psi : S \hookrightarrow [k-1]$, let $\eta_\psi \in \{0,1\}^{X_S}$ be the $\{0,1\}$-assignment setting $q_{v,w}(\eta_\psi) := \mathbf{1}[\psi(v) = w]$ and $z_{v,w}(\eta_\psi) := \mathbf{1}[\psi(v) > w]$.*

*Define the linear functional $a_{V^*}$ on the subspace $\mathcal{V}_{k-1} \subseteq \mathbb{R}[X_{V^*}]$ of polynomials whose every monomial mentions at most $k - 1$ pigeons of $V^*$ by setting, for each multilinear monomial $m$ with $S_m := V(m) \subseteq V^*$ ($|S_m| \le k - 1$),*
$$a_{V^*}(m) := \mathbb{E}_{\psi : S_m \hookrightarrow [k-1]}\big[m(\eta_\psi)\big]$$
*(uniform over all $\frac{(k-1)!}{(k-1-|S_m|)!}$ injections $\psi : S_m \hookrightarrow [k-1]$). Then:*
1. *(Well-definedness and evaluation on arbitrary powers):* *For every polynomial $F \in \mathcal{V}_{k-1}$, we have $\mu(F) \in \mathcal{V}_{k-1}$, and if all variables of $F$ lie in $X_S$ for a single set $S \subseteq V^*$ with $|S| \le k - 1$, then $a_{V^*}(\mu(F)) = \mathbb{E}_{\psi : S \hookrightarrow [k-1]}[F(\eta_\psi)]$. In particular, if $F(\eta_\psi) \ge 0$ for all $\psi : S \hookrightarrow [k-1]$, then $a_{V^*}(\mu(F)) \ge 0$.*
2. *(Conditioning on $A \subseteq V^*$ with $|A| \le k - 3$):* *Assume $k \ge 3$, let $A \subseteq V^*$ satisfy $|A| \le k - 3$, and set $B := V^* \setminus A$ ($k' := |B| \ge 3$). Let $M \in \mathbb{R}[X_A]$ be a product of factors $x$ and $(1 - x)$ ($x \in X_A$), let $L(q_{V^*}, z_{V^*}) = c_0 + \sum_{v \in V^*} \bigl(\sum_{w=1}^{k-1} \beta_{v,w} q_{v,w} + \sum_{w=1}^{k-3} \gamma_{v,w} z_{v,w}\bigr)$ be linear, and let $\sigma^2 \ge 0$. For each $v \in V^*$ and $w \in [k-1]$, set $\tilde{\beta}_{v,w} := \beta_{v,w} + \sum_{j=1}^{\min(w-1, k-3)} \gamma_{v,j}$ and $W_v := \sum_{w=1}^{k-1} (\tilde{\beta}_{v,w} - \mu_v)^2$. Then $P := M \cdot (L^2 + \sigma^2) \in \mathcal{V}_{k-1}$, and for every pair of distinct pigeons $v^*, v^{**} \in B$,*
$$a_{V^*}(\mu(P)) \;\ge\; a_{V^*}(\mu(M)) \cdot \left(\sigma^2 - \frac{W_{v^*} + W_{v^{**}}}{k' - 2}\right), \qquad \text{with } a_{V^*}(\mu(M)) \ge 0. \tag{5}$$

**Proof.**
*(1)* For any monomial $m$ (multilinear or not), $V(\mu(m)) = V(m) = S_m$, so $F \in \mathcal{V}_{k-1} \implies \mu(F) \in \mathcal{V}_{k-1}$. Moreover, if $S_m \subseteq S$ with $|S| \le k - 1$, then the restriction of a uniform injection $\psi : S \hookrightarrow [k-1]$ to $S_m$ is a uniform injection from $S_m$ to $[k-1]$, and on $\{0,1\}$-assignments we have $\mu(m)(\eta_\psi) = m(\eta_\psi)$ (since $b^d = b$ for all $b \in \{0,1\}$ and $d \ge 1$). Extending by linearity over the monomials of $F$ proves (1).

*(2)* Every monomial of $P = M \cdot (L^2 + \sigma^2)$ is a product $m_A \cdot m_B$, where $m_A$ is a monomial on $X_A$ and $m_B$ is a monomial of degree at most $2$ on $X_B$. Hence $S_B := V(m_B) \subseteq B$ has $|S_B| \le 2$, so $|A \cup S_B| \le (k - 3) + 2 = k - 1$, which shows $P \in \mathcal{V}_{k-1}$.

For any such monomial $m_A \cdot m_B$, sampling a uniform injection $\psi : A \cup S_B \hookrightarrow [k-1]$ is identical to first sampling a uniform injection $\phi : A \hookrightarrow [k-1]$ and then, conditioned on $\phi$, sampling a uniform injection $\psi' : S_B \hookrightarrow W_\phi$, where $W_\phi := [k-1] \setminus \phi(A)$ has size $k' - 1 \ge 2$. Therefore,
$$a_{V^*}(\mu(m_A m_B)) = \mathbb{E}_{\phi : A \hookrightarrow [k-1]} \Big[ m_A(\eta_\phi) \cdot \mathbb{E}_{\psi' : S_B \hookrightarrow W_\phi} \big[ m_B(\eta_{\psi'}) \big] \Big].$$
Crucially, for every fixed $\phi : A \hookrightarrow [k-1]$ and every injection $\psi' : S_B \hookrightarrow W_\phi$, we have $q_{v,w}(\eta_{\psi'}) = 0$ for all $w \notin W_\phi$, and for every $v \in S_B$ and $w \in [k-3]$,
$$z_{v,w}(\eta_{\psi'}) = \mathbf{1}[\psi'(v) > w] = \sum_{j = w+1}^{k-1} \mathbf{1}[\psi'(v) = j] = \sum_{\substack{j \in W_\phi \\ j > w}} q_{v,j}(\eta_{\psi'}).$$
Likewise, for $v \in A$, $\sum_{w=1}^{k-1} \beta_{v,w} q_{v,w}(\eta_\phi) + \sum_{w=1}^{k-3} \gamma_{v,w} z_{v,w}(\eta_\phi) = \tilde{\beta}_{v, \phi(v)}$. Setting $C_\phi := c_0 + \sum_{v \in A} \tilde{\beta}_{v, \phi(v)}$ and $Q_\phi := \sum_{v \in B} \sum_{w \in W_\phi} \tilde{\beta}_{v,w} q_{v,w}$, it follows by linearity over all monomials $m_A m_B$ in $P$ that
$$a_{V^*}(\mu(P)) = \mathbb{E}_{\phi : A \hookrightarrow [k-1]} \Big[ M(\eta_\phi) \cdot \Big( \widetilde{\mathbb{E}}_{B, W_\phi}\big[(C_\phi + Q_\phi)^2\big] + \sigma^2 \Big) \Big].$$
For every $\phi : A \hookrightarrow [k-1]$, we have $M(\eta_\phi) \in \{0,1\}$ (hence $M(\eta_\phi) \ge 0$), and by Lemma 3 and sub-hole monotonicity (4),
$$\widetilde{\mathbb{E}}_{B, W_\phi}\big[(C_\phi + Q_\phi)^2\big] + \sigma^2 \;\ge\; \sigma^2 - \frac{W_{v^*, W_\phi}^{\mathrm{cent}} + W_{v^{**}, W_\phi}^{\mathrm{cent}}}{k' - 2} \;\ge\; \sigma^2 - \frac{W_{v^*} + W_{v^{**}}}{k' - 2}.$$
Multiplying by $M(\eta_\phi) \ge 0$, taking $\mathbb{E}_\phi[\cdot]$, and observing $\mathbb{E}_\phi[M(\eta_\phi)] = a_{V^*}(\mu(M)) \ge 0$ by (1) establishes (5). $\square$

---

## 5. Proof of Theorem 1 (Tree-Like $\mathrm{LS}$, Tree-Like $\mathrm{LS}_d$, and Static $\mathrm{LS}$)

By Lemma 1, it suffices to prove the lower bound for a static $\mathrm{LS}$ refutation (1) with $L_{\mathrm{sq}} = \emptyset$ and summand-size $S = |L_{\mathrm{ax}}|$:
$$-1 \;=\; \sum_{u \in L_{\mathrm{ax}}} \beta_u \, M_u(x) \, A_u(x). \tag{6}$$
Fix integers $n, k$ satisfying $2 \le k \le \frac{n}{4 \log_2 n}$. Since $n \ge 8 \log_2 n$, we have $n \ge 44$ and $\log_2 n > 5.4$. Set $D_{\mathrm{LS}} := k + \lceil k \log_2 n \rceil$. Note that $D_{\mathrm{LS}} + 2 \le k + k \log_2 n + 3 \le 2 k \log_2 n \le \frac{n}{2}$ (as $\log_2 n > 5.4 > 1 + \frac{3}{2} \ge 1 + \frac{3}{k}$).

**Random restriction $\rho$.** Sample $V^* \in \binom{[n]}{k}$ uniformly at random (write $V^* = \{v_1 < v_2 < \dots < v_k\}$), and independently sample $b_v \sim \mathrm{Unif}(\{0,1\})$ for each $v \in [n] \setminus V^*$. Define the partial assignment $\rho$ by:
- $r_v = 1$ for $v \in V^*$, and $r_v = 0$ for $v \in [n] \setminus V^*$;
- $r_{v,v'} = r_v \land r_{v'}$ for all $v \neq v' \in [n]$;
- $p_{u, v_u} = 1$ and $p_{u, v} = 0$ for all $u \in [k]$ and $v \neq v_u$;
- $y_{u, v} = 1$ for $v < v_u$ and $y_{u, v} = 0$ for $v \ge v_u$ ($u \in [k], v \in \{2,\dots,n-2\}$);
- for $v \in [n] \setminus V^*$: $q_{v,w} = b_v$ ($w \in [k-1]$) and $z_{v,w} = b_v$ ($w \in [k-3]$);
- for $v \in V^*$: leave $q_{v,w}$ and $z_{v,w}$ unset.

**Clause verification under $\rho$.** We verify directly that for every $A \in \mathcal{A}(F)$ and every $S \subseteq V^*$ with $|S| \le k - 1$ containing $V(A) \cap V^*$, we have $A|_\rho(\eta_\psi) \ge 0$ for all $\psi : S \hookrightarrow [k-1]$:
- `(Pdef)` / `(PdefA/B/C)`, `(Pinj)`, `(Pimg)`, `(Rpair)`: all variables are set by $\rho$ so as to satisfy each clause (for `(PdefA/B/C)`: $p_{u,1} \lor p_{u,2} \lor y_{u,2}$ is satisfied by $p_{u,v_u}=1$ if $v_u \le 2$ and by $y_{u,2}=1$ if $v_u \ge 3$; $\bar{y}_{u,v} \lor p_{u,v+1} \lor y_{u,v+1}$ is satisfied by $y_{u,v+1}=1$ if $v < v_u - 1$, by $p_{u,v+1}=1$ if $v = v_u - 1$, and by $\bar{y}_{u,v}=1$ if $v \ge v_u$; $\bar{y}_{u,n-2} \lor p_{u,n-1} \lor p_{u,n}$ is satisfied by $\bar{y}_{u,n-2}=1$ if $v_u \le n-2$ and by $p_{u,v_u}=1$ if $v_u \ge n-1$). Hence $A|_\rho$ is a nonnegative integer constant.
- `(Qdef)` / `(QdefA/B/C)` for $v \notin V^*$: $r_v = 0$ satisfies `(Qdef)` and `(QdefA)`, while $q_{v,w} = z_{v,w} = b_v$ satisfies `(QdefB)` and `(QdefC)` (if $b_v = 0$ then $\bar{z}_{v,w} = 1$; if $b_v = 1$ then $q_{v,w+1} = 1$).
- `(Qdef)` / `(QdefA/B/C)` for $v \in V^*$: $r_v = 1$, and on $\eta_\psi$ (where $q_{v,w} = \mathbf{1}[\psi(v)=w], z_{v,w} = \mathbf{1}[\psi(v)>w]$), every clause is satisfied.
- `(Qinj)` / `(Qinj3)` for $v \neq v'$: if $\{v, v'\} \not\subseteq V^*$, then $r_v \land r_{v'} = 0$ (and $r_{v,v'} = 0$), so the clause is already satisfied for all $\{0,1\}$-values of $q_{v,w}, q_{v',w}$; if $v, v' \in V^*$, then $v, v' \in S$ and $\psi(v) \neq \psi(v')$ satisfies $1 - q_{v,w} - q_{v',w} \ge 0$.
- Boolean axioms $x_i, 1-x_i, 1, \pm(x_i^2 - x_i)$: satisfied on all $\{0,1\}$-values.

**Bad events and union bound.** For each summand $u \in L_{\mathrm{ax}}$:
- *Case 1 ($|V(M_u)| > D_{\mathrm{LS}}$):* Choose a fixed subset $T_u \subseteq V(M_u)$ of size $D_{\mathrm{LS}}$ and, for each $v \in T_u$, pick one factor $\ell_v \in \{q_{v,w}, 1-q_{v,w}, z_{v,w}, 1-z_{v,w}\}$ dividing $M_u$. Conditioned on any $V^*$, we have $|T_u \setminus V^*| \ge D_{\mathrm{LS}} - k \ge k \log_2 n$. For each $v \in T_u \setminus V^*$, independently $\Pr_{b_v}[\ell_v|_\rho = 0] = \frac{1}{2}$. Hence
  $$\Pr_\rho\big[M_u|_\rho \not\equiv 0\big] \;\le\; 2^{-(D_{\mathrm{LS}} - k)} \;\le\; 2^{-k \log_2 n} \;=\; \frac{1}{n^k} \;<\; \left(\frac{2 k \log_2 n}{n}\right)^k.$$
- *Case 2 ($|V(M_u)| \le D_{\mathrm{LS}}$):* Let $U_u^{\mathrm{ax}} := V(M_u) \cup V(A_u)$. Since every axiom $A_u \in \mathcal{A}(F)$ mentions at most $2$ pigeons, $|U_u^{\mathrm{ax}}| \le D_{\mathrm{LS}} + 2 \le 2 k \log_2 n$. Using $\frac{R - j}{n - j} \le \frac{R}{n}$ for $0 \le j \le k - 1$ whenever $R \le n$,
  $$\Pr_\rho\big[V^* \subseteq U_u^{\mathrm{ax}}\big] = \frac{\binom{|U_u^{\mathrm{ax}}|}{k}}{\binom{n}{k}} = \prod_{j=0}^{k-1} \frac{|U_u^{\mathrm{ax}}| - j}{n - j} \;\le\; \left(\frac{|U_u^{\mathrm{ax}}|}{n}\right)^k \;\le\; \left(\frac{2 k \log_2 n}{n}\right)^k.$$

Suppose for contradiction that $S < \left(\frac{n}{2 k \log_2 n}\right)^k$. By the union bound over all $u \in L_{\mathrm{ax}}$, there exists a deterministic $\rho$ in the support of the distribution such that every $u$ with $|V(M_u)| > D_{\mathrm{LS}}$ satisfies $M_u|_\rho \equiv 0$, and every $u$ with $|V(M_u)| \le D_{\mathrm{LS}}$ satisfies $|(V(M_u) \cup V(A_u)) \cap V^*| \le k - 1$. Applying $\rho$ to the formal identity (6), then applying $a_{V^*} \circ \mu$ (which is linear and well-defined on every surviving summand by Lemma 4(1)), we get
$$-1 \;=\; a_{V^*}(\mu(-1)) \;=\; \sum_{\substack{u \in L_{\mathrm{ax}} \\ |V(M_u)| \le D_{\mathrm{LS}}}} \beta_u \, a_{V^*}\!\left(\mu\big((M_u A_u)|_\rho\big)\right) \;\ge\; 0,$$
since for each surviving $u$, setting $S_u := (V(M_u) \cup V(A_u)) \cap V^*$ ($|S_u| \le k - 1$), every $\psi : S_u \hookrightarrow [k-1]$ satisfies $M_u|_\rho(\eta_\psi) \in \{0,1\}$ and $A_u|_\rho(\eta_\psi) \ge 0$, so $a_{V^*}(\mu((M_u A_u)|_\rho)) = \mathbb{E}_\psi[(M_u A_u)|_\rho(\eta_\psi)] \ge 0$. This contradiction proves Theorem 1. $\square$

---

## 6. Proof of Theorem 2 (Tree-Like $\mathrm{LS}^+$ and Static $\mathrm{LS}^+$)

By Lemma 1, fix a static $\mathrm{LS}^+$ refutation (1) of $F \in \{\mathrm{ERPHP}_n^{k,k-1}, \mathrm{RPHP}_n^{k,k-1}\}$ with summand-size $S = |L_{\mathrm{ax}}| + |L_{\mathrm{sq}}|$. Fix integers $n, k$ with $3 \le k \le \frac{n}{128 \log_2 n}$. Since $n \ge 384 \log_2 n$, we have $n \ge 4683$ and $\log_2 n > 12.1$.

Set
$$D := k + \lceil 3 k \log_2 n \rceil, \qquad M := \lceil 8 k \log_2 n \rceil.$$
Since $k \ge 3$ and $\log_2 n > 12$, we check directly:
- $D \le k + 3 k \log_2 n + 1 < 4 k \log_2 n$, and $D + 2 < 4 k \log_2 n$;
- $M \le 8 k \log_2 n + 1 < 9 k \log_2 n$, and $M / 4 \ge 2 k \log_2 n > 24 k > 2(k - 1)$;
- $D + M + k - 2 < 14 k \log_2 n \le \frac{14}{128} n < n$, so $n - D > M + k - 2$.

Partition $L := L_{\mathrm{ax}} \cup L_{\mathrm{sq}}$ into $L_{\mathrm{wide}} := \{u \in L : |V(M_u)| > D\}$ and $L_{\mathrm{narrow}} := \{u \in L : |V(M_u)| \le D\}$.

### 6.1 Effective Linear Weights for Square Summands

For each $u \in L_{\mathrm{narrow}} \cap L_{\mathrm{sq}}$, write its linear polynomial $\ell_u(x)$ as
$$\ell_u(x) \;=\; \ell_u^{(p,r,y)}(p, r, r_{\cdot,\cdot}, y) \;+\; \sum_{v=1}^n \left(\sum_{w=1}^{k-1} \beta_{u,v,w} q_{v,w} + \sum_{w=1}^{k-3} \gamma_{u,v,w} z_{v,w}\right),$$
(with $\gamma_{u,v,w} = 0$ if $k=3$ or for $\mathrm{RPHP}$). For every $v \in [n]$ and $w \in [k-1]$, define the effective coefficient $\tilde{\beta}_{u,v,w} := \beta_{u,v,w} + \sum_{j=1}^{\min(w-1, k-3)} \gamma_{u,v,j}$, its mean $\mu_{u,v} := \frac{1}{k-1}\sum_{w=1}^{k-1} \tilde{\beta}_{u,v,w}$, and its centered energy
$$W_{u,v} := \sum_{w=1}^{k-1} \big(\tilde{\beta}_{u,v,w} - \mu_{u,v}\big)^2 \;\ge\; 0.$$
Let $R_u := [n] \setminus V(M_u)$. Since $|R_u| \ge n - D > M + k - 2$, sort $R_u$ in non-increasing order of $W_{u,v}$ (breaking ties by vertex index):
$$W_{u, r_1} \ge W_{u, r_2} \ge \dots \ge W_{u, r_{|R_u|}} \ge 0,$$
and define the **heavy set**
$$H_u := \{r_1, r_2, \dots, r_{M + k - 2}\} \;\subseteq\; R_u.$$
Note that $H_u$ and $V(M_u)$ are disjoint, and $|V(M_u) \cup H_u| \le D + M + k - 2 \le 14 k \log_2 n$.

### 6.2 Two-Stage Randomized Restriction and Averaging

**Stage 1 (random partial restriction $\rho_1$).** Sample:
1. $V^* \in \binom{[n]}{k}$ uniformly at random;
2. independently for each $v \in [n] \setminus V^*$, a fair coin $g_v \sim \mathrm{Unif}(\{0,1\})$, setting $S_{\mathrm{fix}} := \{v \in [n] \setminus V^* : g_v = 1\}$ and $S_{\mathrm{free}} := \{v \in [n] \setminus V^* : g_v = 0\}$;
3. independently for each $v \in S_{\mathrm{fix}}$, a uniform bit $b_v \sim \mathrm{Unif}(\{0,1\})$.

Set $r_v, r_{v,v'}, p_{u,v}, y_{u,v}$ exactly as in Section 5; set $q_{v,w} = z_{v,w} = b_v$ for all $v \in S_{\mathrm{fix}}$; and leave $(q_{v,w}, z_{v,w})$ unset for all $v \in V^* \cup S_{\mathrm{free}}$.

**Stage 2 (finite product distribution $\Sigma_{\mathrm{free}}$ on $S_{\mathrm{free}}$).** Given a fixed Stage-1 outcome $\rho_1 = (V^*, S_{\mathrm{fix}}, b_{\mathrm{fix}})$, let $\Sigma_{\mathrm{free}}$ be the finite product distribution over assignments $\sigma_{\mathrm{free}}$ to $X_{S_{\mathrm{free}}}$ obtained by sampling $t_v \sim \mathrm{Unif}([k-1])$ independently for each $v \in S_{\mathrm{free}}$ and setting
$$q_{v,w} := \mathbf{1}[t_v = w] \quad (w \in [k-1]), \qquad z_{v,w} := \mathbf{1}[t_v > w] \quad (w \in [k-3]).$$

**Clause satisfaction & Stage-2 variance.**
- For every $v \in S_{\mathrm{free}}$ and every $t_v \in [k-1]$, we have $r_v = 0$ and $r_{v,v'} = 0$, and the one-hot assignment satisfies every `(Qdef)` / `(QdefA/B/C)` clause for $v$ (for `(QdefB)`: if $t_v \le w$ then $\bar{z}_{v,w} = 1$; if $t_v = w+1$ then $q_{v,w+1} = 1$; if $t_v > w+1$ then $z_{v,w+1} = 1$; similarly for `(QdefC)`). Thus for **every** realization $\sigma_{\mathrm{free}} \in \mathrm{supp}(\Sigma_{\mathrm{free}})$, every axiom $A \in \mathcal{A}(F)$ satisfies $A|_{\rho_1, \sigma_{\mathrm{free}}}(\eta_\psi) \ge 0$ for all injections $\psi : S \hookrightarrow [k-1]$ with $V(A) \cap V^* \subseteq S$ ($|S| \le k-1$).
- For every $u \in L_{\mathrm{narrow}} \cap L_{\mathrm{sq}}$ and every $v \in S_{\mathrm{free}}$, let $X_{u,v}(t_v) := \sum_{w=1}^{k-1} \beta_{u,v,w} \mathbf{1}[t_v = w] + \sum_{w=1}^{k-3} \gamma_{u,v,w} \mathbf{1}[t_v > w] = \tilde{\beta}_{u,v,t_v}$. Under $t_v \sim \mathrm{Unif}([k-1])$, its mean is $\mu_{u,v}$ and its variance is **identically**
  $$\mathrm{Var}_{t_v}\big(X_{u,v}(t_v)\big) \;=\; \frac{1}{k - 1} \sum_{w=1}^{k-1} \big(\tilde{\beta}_{u,v,w} - \mu_{u,v}\big)^2 \;=\; \frac{W_{u,v}}{k - 1}. \tag{7}$$

### 6.3 Exact Probability Bounds for Stage-1 Bad Events

We first record an elementary binomial-intersection inequality: for any fixed set $U \subseteq [n]$ of size $R \le n$ and any $1 \le \ell \le k$, union-bounding over all $\binom{R}{\ell}$ subsets $I \in \binom{U}{\ell}$ and using $\frac{k - j}{n - j} \le \frac{k}{n}$ ($0 \le j \le \ell - 1$) together with $e^\ell = \sum_{r \ge 0} \frac{\ell^r}{r!} > \frac{\ell^\ell}{\ell!}$ gives
$$\Pr_{V^* \in \binom{[n]}{k}}\big[|U \cap V^*| \ge \ell\big] \;\le\; \binom{R}{\ell} \frac{\binom{n-\ell}{k-\ell}}{\binom{n}{k}} \;\le\; \frac{R^\ell}{\ell!} \left(\frac{k}{n}\right)^\ell \;\le\; \left(\frac{e k R}{\ell n}\right)^\ell. \tag{8}$$
Note also the exact rational bound $e = \sum_{j=0}^8 \frac{1}{j!} + \sum_{j \ge 9} \frac{1}{j!} < \sum_{j=0}^8 \frac{1}{j!} + \frac{2}{9!} < \frac{272}{100}$ (verified in `verify.py`).

Define the Stage-1 bad events:
1. **For $u \in L_{\mathrm{wide}}$ ($|V(M_u)| > D$):** $\mathcal{E}_u^{(1)} := \{M_u|_{\rho_1} \not\equiv 0\}$.
   Fix a subset $T_u \subseteq V(M_u)$ of size $D$ and one witness literal factor $\ell_v$ in $M_u$ per $v \in T_u$. Conditioned on any $V^*$, we have $|T_u \setminus V^*| \ge D - k \ge 3 k \log_2 n$. Independently for each $v \in T_u \setminus V^*$, the event that $\ell_v$ is *not* set to $0$ in Stage 1 has probability $\Pr[g_v = 0] + \Pr[g_v = 1 \text{ and } \ell_v(b_v) = 1] = \frac{1}{2} + \frac{1}{4} = \frac{3}{4}$. Since $\bigl(\frac{3}{4}\bigr)^3 = \frac{27}{64} < \frac{1}{2}$,
   $$\Pr[\mathcal{E}_u^{(1)}] \;\le\; \left(\frac{3}{4}\right)^{D - k} \;\le\; \left(\frac{27}{64}\right)^{k \log_2 n} \;<\; \left(\frac{1}{2}\right)^{k \log_2 n} \;=\; \frac{1}{n^k}.$$

2. **For $u \in L_{\mathrm{narrow}} \cap L_{\mathrm{ax}}$:** $\mathcal{E}_u^{\mathrm{ax}} := \{V^* \subseteq V(M_u) \cup V(A_u)\}$.
   Since $|V(M_u) \cup V(A_u)| \le D + 2 \le 4 k \log_2 n$, as in Section 5:
   $$\Pr[\mathcal{E}_u^{\mathrm{ax}}] \;=\; \frac{\binom{|V(M_u) \cup V(A_u)|}{k}}{\binom{n}{k}} \;\le\; \left(\frac{4 k \log_2 n}{n}\right)^k.$$

3. **For $u \in L_{\mathrm{narrow}} \cap L_{\mathrm{sq}}$:** define three sub-events:
   - $\mathcal{E}_u^{(2)} := \{|V(M_u) \cap V^*| \ge k - 2\}$. By (8) with $R = D < 4 k \log_2 n$, $\ell = k - 2$, $\frac{k}{k-2} \le 3$ (as $k \ge 3$), and $3 \cdot 4 \cdot e < 12 \cdot \frac{272}{100} = 32.64 < 33$:
     $$\Pr[\mathcal{E}_u^{(2)}] \;<\; \left(\frac{33 k \log_2 n}{n}\right)^{k-2}.$$
   - $\mathcal{E}_u^{(3a)} := \{|(V(M_u) \cup H_u) \cap V^*| \ge k - 1\}$. By (8) with $R = |V(M_u) \cup H_u| \le 14 k \log_2 n$, $\ell = k - 1$, $\frac{k}{k-1} \le \frac{3}{2}$, and $\frac{3}{2} \cdot 14 \cdot e < 21 \cdot \frac{272}{100} = 57.12 < 58$:
     $$\Pr[\mathcal{E}_u^{(3a)}] \;<\; \left(\frac{58 k \log_2 n}{n}\right)^{k-1}.$$
   - $\mathcal{E}_u^{(3b)} := \{|H_u \setminus V^*| \ge M \text{ and } |(H_u \setminus V^*) \cap S_{\mathrm{free}}| < M/4\}$.
     Conditioned on any $V^*$ with $|H_u \setminus V^*| \ge M$, pick a fixed $M$-element subset $H'_u \subseteq H_u \setminus V^*$. The count $Z := |H'_u \cap S_{\mathrm{free}}|$ is distributed as $\mathrm{Bin}(M, \frac{1}{2})$ (since $g_v \sim \mathrm{Unif}(\{0,1\})$ independently on $[n] \setminus V^*$). Applying Markov's inequality to $2^{-Z}$ gives
     $$\Pr\big[Z \le M/4 \;\big|\; V^*\big] \;=\; \Pr\big[2^{-Z} \ge 2^{-M/4} \;\big|\; V^*\big] \;\le\; 2^{M/4} \, \mathbb{E}[2^{-Z}] \;=\; 2^{M/4} \left(\frac{1 + \frac{1}{2}}{2}\right)^M \;=\; \left(2^{1/4} \cdot \frac{3}{4}\right)^M.$$
     Since $M \ge 8 k \log_2 n$ and $\bigl(2^{1/4} \cdot \frac{3}{4}\bigr)^8 = \frac{4 \cdot 3^8}{4^8} = \frac{6561}{16384} < \frac{1}{2}$,
     $$\Pr[\mathcal{E}_u^{(3b)}] \;<\; \left(\frac{1}{2}\right)^{k \log_2 n} \;=\; \frac{1}{n^k}.$$

**Total per-summand failure probability.** Write $B := \bigl(\frac{58 k \log_2 n}{n}\bigr)^{k-2}$. Since $k \le \frac{n}{128 \log_2 n}$, we have $\frac{58 k \log_2 n}{n} \le \frac{58}{128} < \frac{1}{2}$. Also $\frac{1}{n^k} = \frac{1}{n^2 \cdot (58 k \log_2 n)^{k-2}} \cdot B < \frac{1}{4} B$. Hence every $u \in L_{\mathrm{ax}} \cup L_{\mathrm{sq}}$ has total bad-event probability strictly less than
$$\left(\frac{33}{58}\right)^{k-2} B + \frac{1}{2} B + \frac{1}{4} B \;<\; 2 B \;=\; 2\left(\frac{58 k \log_2 n}{n}\right)^{k-2}.$$

### 6.4 Finishing the Proof of Theorem 2

Assume for contradiction that $S < \frac{1}{2}\bigl(\frac{n}{58 k \log_2 n}\bigr)^{k-2}$. By the union bound over all $S$ summands, there exists a deterministic Stage-1 outcome $\rho_1 = (V^*, S_{\mathrm{fix}}, b_{\mathrm{fix}})$ for which **none** of the bad events $\mathcal{E}_u^{(1)}, \mathcal{E}_u^{\mathrm{ax}}, \mathcal{E}_u^{(2)}, \mathcal{E}_u^{(3a)}, \mathcal{E}_u^{(3b)}$ occur.

For every realization $\sigma_{\mathrm{free}} \in \mathrm{supp}(\Sigma_{\mathrm{free}})$:
- every $u \in L_{\mathrm{wide}}$ has $M_u|_{\rho_1, \sigma_{\mathrm{free}}} \equiv 0$;
- every $u \in L_{\mathrm{narrow}} \cap L_{\mathrm{ax}}$ has $|(V(M_u) \cup V(A_u)) \cap V^*| \le k - 1$, so $(M_u A_u)|_{\rho_1, \sigma_{\mathrm{free}}} \in \mathcal{V}_{k-1}$;
- every $u \in L_{\mathrm{narrow}} \cap L_{\mathrm{sq}}$ has $|V(M_u) \cap V^*| \le k - 3$, so $(M_u \ell_u^2)|_{\rho_1, \sigma_{\mathrm{free}}} \in \mathcal{V}_{k-1}$.

Therefore, restricting the formal identity (1) by $(\rho_1, \sigma_{\mathrm{free}})$, applying the linear map $a_{V^*} \circ \mu$, and taking the finite-sum expectation $\mathbb{E}_{\sigma_{\mathrm{free}} \sim \Sigma_{\mathrm{free}}}[\cdot]$ of both sides yields
$$-1 \;=\; \sum_{u \in L_{\mathrm{narrow}} \cap L_{\mathrm{ax}}} \beta_u \, \mathbb{E}_{\sigma_{\mathrm{free}}}\Big[a_{V^*}\!\left(\mu\big((M_u A_u)|_{\rho_1, \sigma_{\mathrm{free}}}\big)\right)\Big] \;+\; \sum_{u \in L_{\mathrm{narrow}} \cap L_{\mathrm{sq}}} \beta_u \, \mathbb{E}_{\sigma_{\mathrm{free}}}\Big[a_{V^*}\!\left(\mu\big((M_u \ell_u^2)|_{\rho_1, \sigma_{\mathrm{free}}}\big)\right)\Big]. \tag{9}$$

We show every summand on the right-hand side of (9) is nonnegative:
1. **Axiom summands ($u \in L_{\mathrm{narrow}} \cap L_{\mathrm{ax}}$):** For every $\sigma_{\mathrm{free}}$, by §6.2 and Lemma 4(1) on $S_u = (V(M_u) \cup V(A_u)) \cap V^*$ ($|S_u| \le k - 1$), we have $a_{V^*}(\mu((M_u A_u)|_{\rho_1, \sigma_{\mathrm{free}}})) \ge 0$, so its expectation over $\sigma_{\mathrm{free}}$ is $\ge 0$.
2. **Square summands ($u \in L_{\mathrm{narrow}} \cap L_{\mathrm{sq}}$):** Let $A := V(M_u) \cap V^*$ ($|A| \le k - 3$) and $B := V^* \setminus A$ ($k' := |B| \ge 3$). Because $\mathcal{E}_u^{(3a)}$ did not occur and $H_u \subseteq R_u = [n] \setminus V(M_u)$ is disjoint from $A$:
   $$|A| + |H_u \cap B| = |(V(M_u) \cup H_u) \cap V^*| \le k - 2 \implies |H_u \cap B| \le k - 2 - |A| = k' - 2.$$
   Consequently:
   - at least $2$ distinct pigeons $v^*, v^{**} \in B$ lie in $R_u \setminus H_u$, so $W_{u, v^*} \le W_{u, r_{M+k-2}}$ and $W_{u, v^{**}} \le W_{u, r_{M+k-2}}$;
   - $|H_u \setminus V^*| = |H_u| - |H_u \cap B| \ge (M + k - 2) - (k' - 2) = M + |A| \ge M$.
   Because $\mathcal{E}_u^{(3b)}$ did not occur, the set $W_{\mathrm{free}} := S_{\mathrm{free}} \setminus V(M_u)$ (which contains $(H_u \setminus V^*) \cap S_{\mathrm{free}}$ since $H_u \cap V(M_u) = \emptyset$) contains at least $M/4 > 2(k-1)$ elements of $H_u$, each having $W_{u,v} \ge W_{u, r_{M+k-2}}$.

   Partition $S_{\mathrm{free}} = U_{\mathrm{free}} \sqcup W_{\mathrm{free}}$ with $U_{\mathrm{free}} := S_{\mathrm{free}} \cap V(M_u)$, and write $\sigma_{\mathrm{free}} = (\sigma_{\mathrm{in}}, \sigma_{\mathrm{out}})$ accordingly. For any fixed $\sigma_{\mathrm{in}}$ on $U_{\mathrm{free}}$:
   - $M := M_u|_{\rho_1, \sigma_{\mathrm{in}}}$ is independent of $\sigma_{\mathrm{out}}$; if $M \equiv 0$ then the inner expectation is $0$; otherwise $M \in \mathbb{R}[X_A]$ is a product of factors $x$ and $(1 - x)$ with $x \in X_A$;
   - $\ell_u|_{\rho_1, \sigma_{\mathrm{in}}, \sigma_{\mathrm{out}}} = L_{\sigma_{\mathrm{in}}}(q_{V^*}, z_{V^*}) + \sum_{v \in W_{\mathrm{free}}} \big(X_{u,v}(t_v) - \mu_{u,v}\big)$, where all constants from $\rho_1$, $\sigma_{\mathrm{in}}$, and $\sum_{v \in W_{\mathrm{free}}} \mu_{u,v}$ are absorbed into the constant term of the linear polynomial $L_{\sigma_{\mathrm{in}}}$.
   Since $\{X_{u,v}(t_v) - \mu_{u,v}\}_{v \in W_{\mathrm{free}}}$ are independent mean-zero random variables on the finite product space $\prod_{v \in W_{\mathrm{free}}} [k-1]$, expanding the square coefficient-by-coefficient and using (7) gives the exact polynomial identity
   $$\mathbb{E}_{\sigma_{\mathrm{out}}}\!\left[\big(\ell_u|_{\rho_1, \sigma_{\mathrm{in}}, \sigma_{\mathrm{out}}}\big)^2\right] \;=\; \big(L_{\sigma_{\mathrm{in}}}\big)^2 + \sigma_u^2, \qquad \sigma_u^2 := \sum_{v \in W_{\mathrm{free}}} \frac{W_{u,v}}{k - 1}.$$
   Moreover,
   $$\sigma_u^2 \;\ge\; \sum_{v \in (H_u \setminus V^*) \cap S_{\mathrm{free}}} \frac{W_{u,v}}{k - 1} \;\ge\; \frac{M/4}{k - 1} \, W_{u, r_{M+k-2}} \;\ge\; 2 \, W_{u, r_{M+k-2}} \;\ge\; \frac{W_{u, v^*} + W_{u, v^{**}}}{k' - 2}$$
   (using $k' \ge 3 \implies k' - 2 \ge 1$). Therefore, by linearity of $a_{V^*} \circ \mu$ over the finite sum $\mathbb{E}_{\sigma_{\mathrm{out}}}[\cdot]$ and Lemma 4(2):
   $$\mathbb{E}_{\sigma_{\mathrm{out}}}\Big[a_{V^*}\!\left(\mu\big((M_u \ell_u^2)|_{\rho_1, \sigma_{\mathrm{in}}, \sigma_{\mathrm{out}}}\big)\right)\Big] \;=\; a_{V^*}\!\left(\mu\big(M \cdot (L_{\sigma_{\mathrm{in}}}^2 + \sigma_u^2)\big)\right) \;\ge\; 0.$$
   Averaging over $\sigma_{\mathrm{in}}$ shows that every square summand in (9) is $\ge 0$.

Thus (9) yields $-1 \ge 0$, a contradiction. This proves Theorem 2. $\square$

---

## 7. Proof of Theorem 3 and Corollary 4 (Rank-4 Lasserre Upper Bound)

We construct an explicit rank-4 Lasserre refutation (Definition 2.2 / `arXiv:1409.2731v1` §2) of the literal 3-CNF formula $\mathrm{ERPHP}_n^{k,k-1}$ (and hence also of $\mathrm{RPHP}_n^{k,k-1}$) for all $n > k \ge 3$ ($n \ge 4$).

Recall the elementary quadratic identity (ALN14 `lasserreupperbound.tex`, eq. (5.1)): for any commuting expressions $z_1, \dots, z_m$,
$$\sum_{\substack{i,j \in [m] \\ i \neq j}} (1 - z_i - z_j) z_j \;+\; (m - 2) \sum_{i=1}^m (z_i^2 - z_i) \;+\; \left(1 - \sum_{i=1}^m z_i\right)^2 \;=\; 1 - \sum_{i=1}^m z_i. \tag{10}$$
*(Direct check: the quadratic terms on the LHS are $-\sum_{i \neq j} z_i z_j - (m-1)\sum_i z_i^2 + (m-2)\sum_i z_i^2 + \sum_i z_i^2 + \sum_{i \neq j} z_i z_j = 0$, the linear terms are $(m-1)\sum_i z_i - (m-2)\sum_i z_i - 2\sum_i z_i = -\sum_i z_i$, and the constant term is $1$.)*

### Part A: Deriving $\sum_{v=1}^n r_v - k \ge 0$ in Rank $3$ and Size $O(n k^2)$
For each fixed $v \in [n]$:
1. Apply (10) to $z_u := p_{u,v}$ ($u \in [k]$) and multiply every summand by $r_v$:
   $$\sum_{\substack{u,u' \in [k] \\ u \neq u'}} r_v p_{u',v} \underbrace{(1 - p_{u,v} - p_{u',v})}_{\text{(Pinj)}} \;+\; (k - 2) \sum_{u=1}^k r_v (p_{u,v}^2 - p_{u,v}) \;+\; r_v \left(1 - \sum_{u=1}^k p_{u,v}\right)^2 \;=\; r_v - \sum_{u=1}^k r_v p_{u,v}.$$
   Every summand is a valid Lasserre term of degree at most **$3$**.
2. Add, for each $u \in [k]$, the degree-2 terms
   $$(1 - r_v)\underbrace{(r_v - p_{u,v})}_{\text{(Pimg)}} \;+\; (r_v^2 - r_v) \;=\; r_v p_{u,v} - p_{u,v}.$$
   Summing (1) and (2) cancels $\sum_{u=1}^k r_v p_{u,v}$ and gives $r_v - \sum_{u=1}^k p_{u,v}$.
3. Sum over all $v \in [n]$, and for each $u \in [k]$ add the telescoping sum of the literal 3-CNF clauses `(PdefA/B/C)` (degree $1$):
   $$(p_{u,1} + p_{u,2} + y_{u,2} - 1) + \sum_{v=2}^{n-3} (-y_{u,v} + p_{u,v+1} + y_{u,v+1}) + (-y_{u,n-2} + p_{u,n-1} + p_{u,n}) \;=\; \sum_{v=1}^n p_{u,v} - 1.$$
   Summing over $u \in [k]$ yields identically $\sum_{v=1}^n r_v - k$. The total expanded monomial size of Part A is $O(n k^2 + k n) = O(k n^2)$ (since $k < n$).

### Part B: Deriving $k - 1 - \sum_{v=1}^n r_v \ge 0$ in Rank $4$ and Size $O(k n^2)$
For each fixed hole $w \in [k-1]$:
1. For each ordered pair $(\ell, j)$ with $\ell \neq j \in [n]$, take the following valid degree-$\le 4$ Lasserre terms using the literal 3-CNF clauses `(Rpair)` ($1 - r_\ell - r_j + r_{\ell,j}$) and `(Qinj3)` ($2 - r_{\ell,j} - q_{\ell,w} - q_{j,w}$):
   $$\begin{aligned}
   & q_{\ell,w} r_j q_{j,w} \underbrace{(1 - r_\ell - r_j + r_{\ell,j})}_{\text{(Rpair)}} \;+\; q_{\ell,w} r_j q_{j,w} \underbrace{(2 - r_{\ell,j} - q_{\ell,w} - q_{j,w})}_{\text{(Qinj3)}} \\
   &\quad + r_j q_{j,w} (q_{\ell,w}^2 - q_{\ell,w}) + r_j q_{\ell,w} (q_{j,w}^2 - q_{j,w}) + q_{\ell,w} q_{j,w} (r_j^2 - r_j) \\
   &\quad + q_{\ell,w} (r_\ell - r_\ell^2) + r_\ell^2 (q_{\ell,w} - q_{\ell,w}^2).
   \end{aligned}$$
   The first two terms sum to $q_{\ell,w} r_j q_{j,w} (3 - r_\ell - r_j - q_{\ell,w} - q_{j,w})$, the next three Boolean terms cancel the $+3 q_{\ell,w} r_j q_{j,w} - q_{\ell,w}^2 r_j q_{j,w} - q_{\ell,w} r_j q_{j,w}^2 - q_{\ell,w} r_j^2 q_{j,w}$ terms leaving $-r_\ell q_{\ell,w} r_j q_{j,w}$, and the last two Boolean terms sum to $r_\ell q_{\ell,w} - r_\ell^2 q_{\ell,w}^2$. Thus the entire block expands identically to
   $$(1 - r_\ell q_{\ell,w} - r_j q_{j,w}) \, r_\ell q_{\ell,w} \qquad (\text{all summands of degree } \le 4).$$
   *(For $\mathrm{RPHP}_n^{k,k-1}$, the first two terms are replaced by the single degree-4 term $q_{\ell,w} r_j q_{j,w}(3 - r_\ell - r_j - q_{\ell,w} - q_{j,w})$.)*
2. For each $\ell \in [n]$, write the Boolean identity $(n - 2)\big((r_\ell q_{\ell,w})^2 - r_\ell q_{\ell,w}\big)$ as the degree-4 Lasserre sum
   $$(n - 2) q_{\ell,w}^2 (r_\ell^2 - r_\ell) \;+\; (n - 2) r_\ell (q_{\ell,w}^2 - q_{\ell,w}).$$
3. Add the degree-4 square $\bigl(1 - \sum_{\ell=1}^n r_\ell q_{\ell,w}\bigr)^2$.

Summing (1), (2), and (3) over all $\ell, j$ applies (10) to $z_\ell := r_\ell q_{\ell,w}$ ($m = n$) and yields identically $1 - \sum_{\ell=1}^n r_\ell q_{\ell,w}$.
4. Sum over all $w \in [k-1]$ to obtain $k - 1 - \sum_{v=1}^n \sum_{w=1}^{k-1} r_v q_{v,w}$. Finally, for each $v \in [n]$, multiply each of the literal 3-CNF clauses `(QdefA/B/C)` by $r_v$ (degree $2$) and add $(r_v^2 - r_v)$:
   $$r_v \!\left(\sum_{w=1}^{k-1} q_{v,w} - r_v\right) + (r_v^2 - r_v) \;=\; \sum_{w=1}^{k-1} r_v q_{v,w} - r_v.$$
   Summing over $v \in [n]$ and adding to $k - 1 - \sum_{v,w} r_v q_{v,w}$ yields identically $k - 1 - \sum_{v=1}^n r_v$.

Adding Part A and Part B yields identically $\bigl(\sum_v r_v - k\bigr) + \bigl(k - 1 - \sum_v r_v\bigr) = -1$. Every summand has expanded degree at most **$4$**. The total expanded monomial size is $O(k n^2)$ (dominated by the $(k-1) n(n-1)$ degree-4 terms of size $O(1)$ each and the $(k-1)$ squares $\bigl(1 - \sum_{\ell=1}^n r_\ell q_{\ell,w}\bigr)^2$ of $O(n^2)$ monomials each). This proves Theorem 3.

**Proof of Corollary 4.** Take $k := \lfloor \sqrt{n} \rfloor$ for sufficiently large $n$ (so $3 \le k \le \frac{n}{128\log_2 n}$). Then $\mathrm{ERPHP}_n^{k,k-1}$ has $N = \Theta(n^2)$ variables and $O(k n^2) = O(N^{5/4})$ clauses. Theorem 3 gives a rank-4 Lasserre refutation of size $O(k n^2) = O(N^{5/4})$, while Theorem 2 gives a tree-like $\mathrm{LS}^+$ and static $\mathrm{LS}^+$ size lower bound of $\frac{1}{2}\bigl(\frac{n}{58 \sqrt{n} \log_2 n}\bigr)^{\lfloor \sqrt{n} \rfloor - 2} = 2^{\Omega(\sqrt{n} \log n)} = 2^{\Omega(N^{1/4} \log N)}$. $\square$

---

## 8. Mechanical Verification & Status

All core algebraic, spectral, conditioning, unwinding, and numerical components are independently verified with exact rational and symbolic arithmetic (pure Python stdlib, zero floating-point operations, zero `ast.Div`, zero negative `ast.Pow`, AST-audited) by running:

```bash
.venv/bin/python -B -W error -u targets/atserias-1409.2731-narrow-proofs-exponent/verify.py
```

The script verifies:
- **Suite 0:** AST purity audit of `verify.py`.
- **Suite 1:** Exact SOS identity of Lemma 2 for $k' = 3, \dots, 12$ (including adversarial $10^6$ weights).
- **Suite 2:** Exact column-decoupled quadratic form identity, all-pairs centered row-energy bound of Lemma 3 ($k' = 3, \dots, 7$), and sub-hole monotonicity (4).
- **Suite 3:** Exact conditioning identity of Lemma 4 (including non-multilinear $M$ with higher powers), one-hot Stage-2 variance (7), and Stage-1/Stage-2 clause satisfaction for $\mathrm{ERPHP}_n^{k,k-1}$.
- **Suite 4:** Exact formal polynomial identity $= -1$ and degree $\le 4$ for Theorem 3 on literal 3-CNF $\mathrm{ERPHP}_n^{k,k-1}$ at $(k,n) \in \{(3,4),(3,5),(4,5),(4,6)\}$.
- **Suite 5:** Exact rational proofs of all constants in Theorems 1 and 2 ($e < 272/100$, $(3/4)^3 = 27/64 < 1/2$, $4(3/4)^8 = 6561/16384 < 1/2$, $12e < 33$, $21e < 58$, and parameter inequalities).
- **Suite 6:** Explicit tree unwinding (Lemma 1) on tree-like $\mathrm{LS}$ with twin variables and tree-like $\mathrm{LS}^+$ refuting $\mathrm{PHP}_3^2$.

**Status label:** Written proof with exact-arithmetic mechanical verification of all core algebraic/symbolic lemmas and Rank-4 upper bound; pending independent check, blind Pro audit, and Gate 3 novelty check (not peer-reviewed).
