# Disproof of the KRW Formula-Size Conjecture with Constant Loss (`IIS-O-7010` / `TCS-0017` / Wigderson Conjecture 5.13)

## 1. Exact Statement, Attribution, and Scope

### 1.1 Primary Statement

We refute the **constant-loss formula-size version of the Karchmer–Raz–Wigderson (KRW) conjecture**, displayed as **Conjecture 5.13** in Avi Wigderson, *Mathematics and Computation* (draft 27 March 2018, p. 68; draft 6 August 2019, p. 53), indexed as **`TCS-0017`** in the TCS500 Atlas (`vaclavrozhon/atlas`, `Atlas500/GroupA/Circuits.lean`, commit `e920544`, lines 76–90) and as **`IIS-O-7010`** on `isitsolved.com`:

> **Conjecture (`IIS-O-7010` / `TCS-0017` / Wigderson Conjecture 5.13).**
> *Does there exist an absolute constant $\alpha > 0$ such that for every pair of positive integers $n, m$ and every pair of nonconstant total Boolean functions $f \colon \{0,1\}^n \to \{0,1\}$ and $g \colon \{0,1\}^m \to \{0,1\}$,*
> $$\operatorname{FS}_{\mathrm{DM}}(g \circ f) \;\ge\; \alpha \cdot \operatorname{FS}_{\mathrm{DM}}(g) \cdot \operatorname{FS}_{\mathrm{DM}}(f)?$$

Here:
- **Block composition** $g \circ f \colon \{0,1\}^{mn} \to \{0,1\}$ takes $m$ disjoint consecutive $n$-bit blocks $x^{(0)}, \dots, x^{(m-1)} \in \{0,1\}^n$ (with $x^{(i)}_j := x_{i n + j}$ for $0 \le i < m$, $0 \le j < n$) and outputs
  $$(g \circ f)(x) \;=\; g\bigl(f(x^{(0)}), \dots, f(x^{(m-1)})\bigr).$$
- **De Morgan formula leaf size** $\operatorname{FS}_{\mathrm{DM}}(h)$ (denoted $L(h)$ in Wigderson and `fs r h` in `AtlasA.TCS0017`) is the minimum number of variable-leaf occurrences in a rooted binary tree of binary $\wedge, \vee$ gates, unary $\neg$ gates, variable leaves, and optional constants $0, 1$ (contributing $0$ leaves) that computes $h \colon \{0,1\}^r \to \{0,1\}$ exactly on all $2^r$ inputs.
- **Nonconstant** means there exist $x, y \in \{0,1\}^r$ with $h(x) \ne h(y)$.
- In the equivalent integer formulation of `AtlasA.TCS0017` (`Atlas500/GroupA/Circuits.lean`, lines 88–90), the conjecture asserts:
  $$\exists D \in \mathbb{N},\; D \ge 1 \;\land\; \forall n, m \ge 1,\; \forall \text{ nonconstant } f, g,\quad \operatorname{FS}_{\mathrm{DM}}(g) \cdot \operatorname{FS}_{\mathrm{DM}}(f) \;\le\; D \cdot \operatorname{FS}_{\mathrm{DM}}(g \circ f).$$

### 1.2 Main Result

**Theorem 1 (Disproof of `IIS-O-7010` / `TCS-0017` / Wigderson Conjecture 5.13).**
*The answer is **NO** (`¬ AtlasA.TCS0017`). For every integer $k \ge 1$, let $n = 2^k \ge 2$ and let $T_2^n \colon \{0,1\}^n \to \{0,1\}$ be the threshold-2 function*
$$T_2^n(z_0, \dots, z_{n-1}) \;=\; \begin{cases} 1 & \text{if } \sum_{i=0}^{n-1} z_i \ge 2, \\ 0 & \text{otherwise.} \end{cases}$$
*Then $T_2^n$ is a nonconstant total Boolean function satisfying:*
1. *(Lower bound on $T_2^n$)* $\operatorname{FS}_{\mathrm{DM}}(T_2^n) \ge k \cdot 2^k = n \log_2 n$ (in fact $\operatorname{FS}_{\mathrm{DM}}(T_2^n) = k \cdot 2^k$);
2. *(Upper bound on $T_2^n \circ T_2^n$)* $\operatorname{FS}_{\mathrm{DM}}(T_2^n \circ T_2^n) \le 36 k \cdot 4^k = 36 n^2 \log_2 n$, witnessed by a constant-free, negation-free (monotone) binary De Morgan formula.

*Consequently, for every $k \ge 1$,*
$$\frac{\operatorname{FS}_{\mathrm{DM}}(T_2^{2^k} \circ T_2^{2^k})}{\operatorname{FS}_{\mathrm{DM}}(T_2^{2^k}) \cdot \operatorname{FS}_{\mathrm{DM}}(T_2^{2^k})} \;\le\; \frac{36 k \cdot 4^k}{(k \cdot 2^k)^2} \;=\; \frac{36}{k} \;\xrightarrow{k \to \infty}\; 0.$$
*In particular, for every $\alpha > 0$ (respectively, every integer $D \ge 1$), taking $k = \lfloor 36/\alpha \rfloor + 1$ (respectively, $k = 36 D + 1$) and $n = m = 2^k$, $f = g = T_2^n$ yields $\operatorname{FS}_{\mathrm{DM}}(g \circ f) < \alpha \cdot \operatorname{FS}_{\mathrm{DM}}(g) \cdot \operatorname{FS}_{\mathrm{DM}}(f)$ (respectively, $\operatorname{FS}_{\mathrm{DM}}(g)\cdot \operatorname{FS}_{\mathrm{DM}}(f) > D \cdot \operatorname{FS}_{\mathrm{DM}}(g \circ f)$).*

### 1.3 Prior-Art Attribution and What Remains Open

- **Attribution to Pudlák (1992):** Karchmer, Raz, and Wigderson (1995, *Comput. Complex.* 5(3/4):191–204, §4, p. 196, Ref. `[17] P. Pudlák, Personal communication, 1992`) credit **Pavel Pudlák (1992)**—stated there without proof or leaf-size consequence—for showing that $f = g = T_2^n$ yields an unbounded additive **depth** saving $D(T_2^n \circ T_2^n) \le 2 D(T_2^n) - \log_2 \log_2 n$. Since $D(T_2^n) = \log_2 n + \log_2 \log_2 n \pm O(1)$ and every depth-$d$ formula has at most $2^d$ leaves, a depth upper bound of $2\log_2 n + \log_2 \log_2 n + O(1)$ already hints at an $O(n^2 \log n)$ leaf-size upper bound. The choice of $f = g = T_2^n$ is therefore explicitly credited to Pudlák (1992). However, Pudlák's proof was never published, Wigderson's Conjecture 5.13 (`TCS-0017` / `IIS-O-7010`) remained open with no published disproof, and `TCS-0017` explicitly notes that depth-loss examples do not by themselves establish a leaf-size refutation. Here we give a complete, elementary, self-contained leaf-size disproof—including both an explicit $36 n^2 \log_2 n$ monotone De Morgan formula existence construction (via pure finite counting, also yielding a self-contained proof of Pudlák's depth remark) and a fully rigorous non-monotone lower bound for $\operatorname{FS}_{\mathrm{DM}}(T_2^n)$ (strengthening Krichevskii's 1964 lemma to close an omission in the textbook induction of Jukna 2012, Lemma 6.44).
- **Convention robustness:** Because our upper-bound formula $\Phi$ contains **zero constants and zero negations**, Theorem 1 holds verbatim both when constant leaves cost $0$ (as in `TCS-0017` / `AtlasA.TCS0017`) and when constant leaves are charged $1$ or disallowed; it also refutes the **monotone** constant-loss formula-size conjecture $\operatorname{FS}_+(g \circ f) \ge \alpha \operatorname{FS}_+(g)\operatorname{FS}_+(f)$ since $\operatorname{FS}_+(T_2^n) \ge \operatorname{FS}_{\mathrm{DM}}(T_2^n) \ge n\log_2 n$.
- **What is NOT resolved:** This result refutes **only** the constant-loss formula-size formulation (`IIS-O-7010` / `TCS-0017` / Wigderson Conjecture 5.13). The original **KRW Depth Conjecture** allowing $O(\log n)$ or $\operatorname{polylog}(n)$ additive depth loss (which suffices for $\mathrm{P} \not\subseteq \mathrm{NC}^1$), Wigderson footnote 54's super-constant-slack and random-function variants, and the open problem $\mathrm{KW}_{\mathrm{XOR}_m} \diamond \mathrm{KW}_f$ (`arXiv:2410.10189v3`, §1.1) all remain **OPEN**.
- **Verification label:** Written proof with exact pure-stdlib zero-float computational verification (`verify.py`); internal audit only, not external peer review.

---

## 2. Preliminaries and Normalization (Lemma 1)

Let $U$ be a finite set of variable indices. For $x \in \{0,1\}^U$ and $i \in U$, write $x_i \in \{0,1\}$ for the $i$-th bit. Let $0^U \in \{0,1\}^U$ be the all-zero vector; for $i \in U$, let $e_i \in \{0,1\}^U$ be the indicator vector of $\{i\}$; for distinct $u, v \in U$, let $e_u + e_v \in \{0,1\}^U$ be the indicator vector of $\{u, v\}$.

A **general De Morgan formula** $F$ over $U$ is a rooted binary tree generated inductively by:
- constants $\mathbf{0}, \mathbf{1}$ (leaf size $L(\mathbf{0}) = L(\mathbf{1}) = 0$),
- variables $x_i$ for $i \in U$ (leaf size $L(x_i) = 1$),
- unary negation $\neg G$ (leaf size $L(\neg G) = L(G)$),
- binary conjunction $G \wedge H$ and disjunction $G \vee H$ (leaf size $L(G) + L(H)$).

A De Morgan formula $F$ over $U$ is **normalized** if all negations appear only at leaves (i.e., leaves are literals $x_i$ or $\overline{x_i}$ for $i \in U$, and internal nodes are binary $\wedge$ or $\vee$), AND either $F \in \{\mathbf{0}, \mathbf{1}\}$ (constant, $L(F) = 0$) or $F$ contains no constant leaves at all (*constant-free*, so $L(F) \ge 1$). For any normalized formula $F$, let $V(F) \subseteq U$ denote the set of variables occurring (positively or negatively) as leaves of $F$.

**Lemma 1 (Normalization, Constant Elimination, and Zero-Restriction).**
1. *For every general De Morgan formula $F$ over $U$, there exists a normalized De Morgan formula $F'$ over $U$ computing the same Boolean function $\{0,1\}^U \to \{0,1\}$ with $L(F') \le L(F)$.*
2. *Let $F$ be a constant-free normalized De Morgan formula over $U$ and let $S \subseteq V(F)$. Replacing every leaf $x_i$ ($i \in S$) by $\mathbf{0}$ and every leaf $\overline{x_i}$ ($i \in S$) by $\mathbf{1}$, and then normalizing by constant elimination, produces a normalized De Morgan formula $F|_{S \leftarrow 0}$ over $U$ such that:*
   - *(i) $V(F|_{S \leftarrow 0}) \subseteq V(F) \setminus S$;*
   - *(ii) $L(F|_{S \leftarrow 0}) \le L(F) - |S|$;*
   - *(iii) $F|_{S \leftarrow 0}(x) = F(x)$ for every $x \in \{0,1\}^U$ satisfying $x_i = 0$ for all $i \in S$.*

*Proof.*
**(1)** First push all negations to the leaves via the De Morgan identities $\neg(G \wedge H) \equiv (\neg G) \vee (\neg H)$, $\neg(G \vee H) \equiv (\neg G) \wedge (\neg H)$, $\neg(\neg G) \equiv G$, $\neg \mathbf{0} \equiv \mathbf{1}$, $\neg \mathbf{1} \equiv \mathbf{0}$. By structural induction, this yields a semantically equivalent negation-normal-form (NNF) formula $F_{\mathrm{nnf}}$ with exact same leaf count $L(F_{\mathrm{nnf}}) = L(F)$.
Next, eliminate constants bottom-up by defining $\mathrm{elim}(F_{\mathrm{nnf}})$ structurally:
- $\mathrm{elim}(\mathbf{c}) = \mathbf{c}$ for $\mathbf{c} \in \{\mathbf{0}, \mathbf{1}\}$, and $\mathrm{elim}(\ell) = \ell$ for any literal $\ell$;
- for $G \wedge H$, let $G' = \mathrm{elim}(G)$ and $H' = \mathrm{elim}(H)$: return $\mathbf{0}$ if $G' = \mathbf{0}$ or $H' = \mathbf{0}$; return $H'$ if $G' = \mathbf{1}$; return $G'$ if $H' = \mathbf{1}$; otherwise return $G' \wedge H'$;
- for $G \vee H$, let $G' = \mathrm{elim}(G)$ and $H' = \mathrm{elim}(H)$: return $\mathbf{1}$ if $G' = \mathbf{1}$ or $H' = \mathbf{1}$; return $H'$ if $G' = \mathbf{0}$; return $G'$ if $H' = \mathbf{0}$; otherwise return $G' \vee H'$.

By structural induction, $F' := \mathrm{elim}(F_{\mathrm{nnf}})$ is normalized, computes the same function as $F_{\mathrm{nnf}}$, introduces no new variables ($V(F') \subseteq V(F_{\mathrm{nnf}})$), and satisfies $L(F') \le L(F_{\mathrm{nnf}}) = L(F)$ (each reduction either yields $0$ or drops one subformula).

**(2)** Since $F$ is constant-free, let $c_F(i) \ge 0$ be the number of leaves of $F$ labeled $x_i$ or $\overline{x_i}$, so $L(F) = \sum_{i \in U} c_F(i)$ and $c_F(i) \ge 1$ for every $i \in S \subseteq V(F)$. Let $\widetilde{F}$ be the NNF formula obtained by replacing every leaf $x_i$ ($i \in S$) with $\mathbf{0}$ and every leaf $\overline{x_i}$ ($i \in S$) with $\mathbf{1}$. Then $\widetilde{F}$ contains no variables from $S$, agrees with $F$ on every $x \in \{0,1\}^U$ with $x_i = 0$ ($\forall i \in S$), and has leaf size
$$L(\widetilde{F}) \;=\; \sum_{i \in U \setminus S} c_F(i) \;=\; L(F) - \sum_{i \in S} c_F(i) \;\le\; L(F) - |S|.$$
Setting $F|_{S \leftarrow 0} := \mathrm{elim}(\widetilde{F})$ preserves semantics, satisfies $V(F|_{S \leftarrow 0}) \subseteq V(\widetilde{F}) \subseteq V(F) \setminus S$, and gives $L(F|_{S \leftarrow 0}) \le L(\widetilde{F}) \le L(F) - |S|$. $\square$

---

## 3. Non-Monotone Lower Bound $\operatorname{FS}_{\mathrm{DM}}(T_2^{2^k}) \ge k \cdot 2^k$ (Lemmas 2–3)

For a Boolean function $f \colon \{0,1\}^U \to \{0,1\}$, define its **weight-2 acceptance graph** on vertex set $U$ by
$$E_f \;:=\; \bigl\{\{u, v\} \subseteq U : u \ne v \text{ and } f(e_u + e_v) = 1\bigr\}.$$
A **disjoint-biclique cover** of a graph $E \subseteq \binom{U}{2}$ is a finite list $\mathcal{C} = ((P_1, Q_1), \dots, (P_s, Q_s))$ of pairs of disjoint subsets of $U$ ($P_r \cap Q_r = \emptyset$ for all $1 \le r \le s$) such that for every edge $\{u, v\} \in E$, there exists $r \in \{1, \dots, s\}$ with either $(u \in P_r \land v \in Q_r)$ or $(v \in P_r \land u \in Q_r)$. Its **total weight** is
$$W(\mathcal{C}) \;:=\; \sum_{r=1}^s \bigl(|P_r| + |Q_r|\bigr).$$

### 3.1 Strengthened Krichevskii Biclique-Cover Extraction

> **Remark on rigor.** In Jukna's textbook proof of Krichevskii's 1964 lemma (*Boolean Function Complexity*, Lemma 6.44), the induction assumes $f(0^U) = 0$ and restricts $G$ by setting $x_i = 0$ for $i \in I_g$ in the $F = G \wedge H$ case, which fails to preserve $G_0(0^U) = 0$ whenever $G(0^U) = 1$ and $H(0^U) = 0$. Dropping the condition $f(0^U) = 0$ entirely and restricting the variable domains to $U \setminus A$ and $U \setminus B$ resolves all four combinations of $(G(0^U), H(0^U))$ uniformly and extracts the disjoint-biclique cover directly in one induction.

**Lemma 2 (Strengthened Krichevskii Extraction).**
*Let $U$ be a finite set and let $F$ be a normalized De Morgan formula over $U$ computing $f \colon \{0,1\}^U \to \{0,1\}$ such that $f(e_i) = 0$ for every $i \in U$ (with $f(0^U) \in \{0,1\}$ arbitrary). Then there exists a disjoint-biclique cover $\mathcal{C}$ of $E_f$ on $U$ with $W(\mathcal{C}) \le L(F)$.*

*Proof.*
We proceed by strong induction on $L(F) \in \mathbb{N}$, simultaneously for all finite sets $U$.

- **Case $|U| \le 1$.** Then $\binom{U}{2} = \emptyset$, so $E_f = \emptyset$. The empty cover $\mathcal{C} = ()$ ($s = 0$) covers $\emptyset$ with weight $0 \le L(F)$.

Henceforth assume $|U| \ge 2$.

- **Base case $L(F) = 0$.** Since $F$ is normalized, $F \in \{\mathbf{0}, \mathbf{1}\}$. Because $U \ne \emptyset$ and $f(e_i) = 0$ for any $i \in U$, we cannot have $F = \mathbf{1}$; thus $F = \mathbf{0}$, $E_f = \emptyset$, and $\mathcal{C} = ()$ has weight $0 = L(F)$.

- **Base case $L(F) = 1$.** Since $F$ is normalized and constant-free, $F$ is a single literal $x_k$ or $\overline{x_k}$ ($k \in U$). If $F = x_k$, then $f(e_k) = 1$; if $F = \overline{x_k}$, pick any $j \in U \setminus \{k\}$ (using $|U| \ge 2$), giving $f(e_j) = 1$. Both contradict $f(e_i) = 0$ for all $i \in U$. Thus $L(F) = 1$ cannot occur.

- **Inductive step $L(F) \ge 2$.** Since $F$ is constant-free, either $F = G \vee H$ or $F = G \wedge H$, where $G, H$ are constant-free normalized formulas over $U$ computing $g, h \colon \{0,1\}^U \to \{0,1\}$, with $L(G) \ge 1$, $L(H) \ge 1$, and $L(G) + L(H) = L(F)$ (hence $L(G) < L(F)$ and $L(H) < L(F)$).

  - **Subcase 1 ($F = G \vee H$).** For every $i \in U$, $0 = f(e_i) = g(e_i) \vee h(e_i)$, so $g(e_i) = h(e_i) = 0$. By the induction hypothesis applied to $(U, G)$ and $(U, H)$, there exist disjoint-biclique covers $\mathcal{C}_G$ of $E_g$ and $\mathcal{C}_H$ of $E_h$ with $W(\mathcal{C}_G) \le L(G)$ and $W(\mathcal{C}_H) \le L(H)$. Since $E_f = E_g \cup E_h$, the concatenation $\mathcal{C} := \mathcal{C}_G \mathbin{\Vert} \mathcal{C}_H$ covers $E_f$ with weight $W(\mathcal{C}) \le L(G) + L(H) = L(F)$.

  - **Subcase 2 ($F = G \wedge H$).** Define
    $$A \;:=\; \{i \in U : g(e_i) = 1\}, \qquad B \;:=\; \{i \in U : h(e_i) = 1\}.$$
    For every $i \in U$, $g(e_i) \wedge h(e_i) = f(e_i) = 0$, so $A \cap B = \emptyset$. Set
    $$A_G \;:=\; A \cap V(G), \qquad B_H \;:=\; B \cap V(H), \qquad \bar{A} \;:=\; U \setminus A, \qquad \bar{B} \;:=\; U \setminus B.$$
    Note $A_G \cap B_H \subseteq A \cap B = \emptyset$. Form the restricted normalized formulas
    $$G_1 \;:=\; G|_{A_G \leftarrow 0}, \qquad H_1 \;:=\; H|_{B_H \leftarrow 0}.$$
    By Lemma 1(2):
    - $V(G_1) \subseteq V(G) \setminus A_G = V(G) \setminus A \subseteq \bar{A}$, so $G_1$ is a normalized De Morgan formula over the variable set $\bar{A}$, and $L(G_1) \le L(G) - |A_G| \le L(G) < L(F)$.
    - For any input $y \in \{0,1\}^{\bar{A}}$, let $\tilde{y} \in \{0,1\}^U$ extend $y$ by $0$ on $A$. Since $\tilde{y}_i = 0$ for all $i \in A_G \subseteq A$ and $V(G_1) \subseteq \bar{A}$, Lemma 1(2)(iii) gives $G_1(y) = G_1(\tilde{y}) = g(\tilde{y})$.
    - In particular, for every $i \in \bar{A}$, $G_1(e_i^{\bar{A}}) = g(e_i^U) = 0$ (since $i \notin A$); and for all distinct $u, v \in \bar{A}$, $G_1(e_u^{\bar{A}} + e_v^{\bar{A}}) = g(e_u^U + e_v^U)$.
    - Symmetrically, $H_1$ is a normalized De Morgan formula over $\bar{B}$ with $L(H_1) \le L(H) - |B_H| \le L(H) < L(F)$, $H_1(e_i^{\bar{B}}) = h(e_i^U) = 0$ for all $i \in \bar{B}$, and $H_1(e_u^{\bar{B}} + e_v^{\bar{B}}) = h(e_u^U + e_v^U)$ for all distinct $u, v \in \bar{B}$.

    Applying the induction hypothesis to $(\bar{A}, G_1)$ and $(\bar{B}, H_1)$ yields disjoint-biclique covers $\mathcal{C}_1$ of $E_{G_1}$ (consisting of pairs of disjoint subsets of $\bar{A} \subseteq U$) and $\mathcal{C}_2$ of $E_{H_1}$ (pairs of disjoint subsets of $\bar{B} \subseteq U$) with
    $$W(\mathcal{C}_1) \;\le\; L(G_1) \;\le\; L(G) - |A_G|, \qquad W(\mathcal{C}_2) \;\le\; L(H_1) \;\le\; L(H) - |B_H|.$$
    Define $\mathcal{C} := \mathcal{C}_1 \mathbin{\Vert} \mathcal{C}_2 \mathbin{\Vert} ((A_G, B_H))$. Every pair in $\mathcal{C}$ consists of disjoint subsets of $U$ (since $A_G \cap B_H = \emptyset$), and its total weight satisfies
    $$W(\mathcal{C}) \;=\; W(\mathcal{C}_1) + W(\mathcal{C}_2) + |A_G| + |B_H| \;\le\; \bigl(L(G) - |A_G|\bigr) + \bigl(L(H) - |B_H|\bigr) + |A_G| + |B_H| \;=\; L(F).$$
    Finally, we check that $\mathcal{C}$ covers every edge $\{u, v\} \in E_f$. Since $f(e_u + e_v) = 1$, both $g(e_u + e_v) = 1$ and $h(e_u + e_v) = 1$.
    1. If $\{u, v\} \subseteq \bar{A}$, then $G_1(e_u^{\bar{A}} + e_v^{\bar{A}}) = g(e_u + e_v) = 1$, so $\{u, v\} \in E_{G_1}$ is covered by $\mathcal{C}_1$.
    2. If $\{u, v\} \subseteq \bar{B}$, then $H_1(e_u^{\bar{B}} + e_v^{\bar{B}}) = h(e_u + e_v) = 1$, so $\{u, v\} \in E_{H_1}$ is covered by $\mathcal{C}_2$.
    3. Otherwise, $\{u, v\}$ meets both $A$ and $B$. Since $A \cap B = \emptyset$, without loss of generality $u \in A$ and $v \in B$.
       Because $v \in B$ and $A \cap B = \emptyset$, we have $v \notin A$, so $g(e_v) = 0$. Since $g(e_u + e_v) = 1 \ne 0 = g(e_v)$ and the vectors $e_u + e_v$ and $e_v$ differ only at coordinate $u$, $G$ depends on variable $x_u$, forcing $u \in V(G)$ and hence $u \in A \cap V(G) = A_G$.
       Symmetrically, $u \in A \implies u \notin B \implies h(e_u) = 0 \ne 1 = h(e_u + e_v) \implies v \in V(H)$, hence $v \in B \cap V(H) = B_H$.
       Therefore $(u, v) \in A_G \times B_H$, so $\{u, v\}$ is covered by $(A_G, B_H) \in \mathcal{C}$. $\square$

### 3.2 Exact Integer Lower Bound on Biclique Covers of $K_n$

**Lemma 3 (Hansel–Katona–Szemerédi Exact Discrete Bound).**
*Let $k \ge 1$ and $n = 2^k$. Every disjoint-biclique cover $\mathcal{C} = ((P_1, Q_1), \dots, (P_s, Q_s))$ of the complete graph $K_n = \binom{[n]}{2}$ (where $[n] = \{0, \dots, n-1\}$) has total weight $W(\mathcal{C}) \ge k \cdot 2^k$.*

*Proof.*
For each $i \in [n]$, let $d_i := |\{r \in \{1, \dots, s\} : i \in P_r \cup Q_r\}| \in \{0, \dots, s\}$. Since $P_r \cap Q_r = \emptyset$ for every $r$, $|P_r| + |Q_r| = |P_r \cup Q_r|$ and therefore
$$W \;:=\; W(\mathcal{C}) \;=\; \sum_{r=1}^s |P_r \cup Q_r| \;=\; \sum_{i=0}^{n-1} d_i.$$

**Step 1 (Kraft-type exact counting).** For every binary vector $\sigma = (\sigma_1, \dots, \sigma_s) \in \{0,1\}^s$, define
$$I(\sigma) \;:=\; \bigl\{i \in [n] : \forall r \in \{1, \dots, s\},\; (\sigma_r = 0 \Rightarrow i \notin P_r) \land (\sigma_r = 1 \Rightarrow i \notin Q_r)\bigr\}.$$
We claim $|I(\sigma)| \le 1$ for every $\sigma \in \{0,1\}^s$. Indeed, if distinct $i, j \in [n]$ both belonged to $I(\sigma)$, then since $\mathcal{C}$ covers $K_n$ there would exist $r$ separating them, say $i \in P_r$ and $j \in Q_r$; then $\sigma_r = 0$ would exclude $i$ from $I(\sigma)$ while $\sigma_r = 1$ would exclude $j$ from $I(\sigma)$, a contradiction.

Now double-count the finite set $S_{\mathrm{inc}} := \{(i, \sigma) \in [n] \times \{0,1\}^s : i \in I(\sigma)\}$:
- Summing over $\sigma \in \{0,1\}^s$ gives $|S_{\mathrm{inc}}| = \sum_{\sigma \in \{0,1\}^s} |I(\sigma)| \le 2^s$.
- Fix $i \in [n]$. For each $r \in \{1, \dots, s\}$: if $i \notin P_r \cup Q_r$, both values $\sigma_r \in \{0,1\}$ are permitted (2 choices); if $i \in P_r$, then $i \notin Q_r$ (by disjointness) so only $\sigma_r = 1$ is permitted (1 choice); if $i \in Q_r$, then $i \notin P_r$ so only $\sigma_r = 0$ is permitted (1 choice). Thus $|\{\sigma \in \{0,1\}^s : i \in I(\sigma)\}| = 2^{s - d_i}$.

Equating the two counts yields $\sum_{i=0}^{n-1} 2^{s - d_i} \le 2^s$. Setting $M := \max(s, k) \ge \max_i d_i$ and multiplying by $2^{M - s} \ge 1$ gives the nonnegative-exponent integer inequality
$$\sum_{i=0}^{n-1} 2^{M - d_i} \;\le\; 2^M.$$

**Step 2 (Discrete integer exchange).** Suppose for contradiction that $W < k \cdot 2^k$. Consider the nonempty finite set of tuples $(d'_0, \dots, d'_{n-1}) \in \{0, \dots, M\}^n$ satisfying $\sum_{i=0}^{n-1} d'_i = W$ and $\sum_{i=0}^{n-1} 2^{M - d'_i} \le 2^M$, and choose one minimizing $\sum_{i=0}^{n-1} (d'_i)^2$.

We claim $\max_i d'_i - \min_i d'_i \le 1$. Otherwise there exist $a, b \in [n]$ with $d'_a \ge d'_b + 2$. Replacing $(d'_a, d'_b)$ by $(d'_a - 1, d'_b + 1)$ keeps all entries in $\{0, \dots, M\}$, preserves $\sum d'_i = W$, strictly decreases $\sum (d'_i)^2$ by $2(d'_a - d'_b - 1) \ge 2$, and changes $\sum 2^{M - d'_i}$ by
$$\bigl(2^{M - d'_a + 1} + 2^{M - d'_b - 1}\bigr) - \bigl(2^{M - d'_a} + 2^{M - d'_b}\bigr) \;=\; 2^{M - d'_a} - 2^{M - d'_b - 1} \;<\; 0$$
(because $d'_a \ge d'_b + 2 \implies M - d'_a \le M - d'_b - 2 < M - d'_b - 1$), so the power sum remains $\le 2^M$, contradicting minimality of $\sum (d'_i)^2$.

Let $q := \min_i d'_i$. If $q \ge k$, then $W = \sum_{i=0}^{n-1} d'_i \ge k \cdot 2^k$, contradicting $W < k \cdot 2^k$. Hence $q \le k - 1$, and by $\max_i d'_i \le q + 1 \le k$ we have $d'_i \le k$ for every $i \in [n]$ and $d'_{i_0} \le k - 1$ for at least one $i_0 \in [n]$. Since $M \ge k$,
$$\sum_{i=0}^{n-1} 2^{M - d'_i} \;\ge\; (2^k - 1)\cdot 2^{M - k} + 2^{M - (k - 1)} \;=\; (2^k + 1)\cdot 2^{M - k} \;>\; 2^k \cdot 2^{M - k} \;=\; 2^M,$$
contradicting $\sum_{i=0}^{n-1} 2^{M - d'_i} \le 2^M$. Thus $W \ge k \cdot 2^k$. $\square$

**Corollary 4 (Lower Bound for $T_2^{2^k}$).**
*For every integer $k \ge 1$ and $n = 2^k$, $\operatorname{FS}_{\mathrm{DM}}(T_2^n) \ge k \cdot 2^k$ (in fact $\operatorname{FS}_{\mathrm{DM}}(T_2^n) = k \cdot 2^k$).*

*Proof.*
Let $F$ be any general De Morgan formula computing $T_2^n$. By Lemma 1(1), there is a normalized De Morgan formula $F'$ computing $T_2^n$ with $L(F') \le L(F)$. Since $T_2^n(e_i) = 0$ for all $i \in [n]$ and $E_{T_2^n} = \binom{[n]}{2} = K_n$, Lemma 2 gives a disjoint-biclique cover $\mathcal{C}$ of $K_n$ with $W(\mathcal{C}) \le L(F')$, and Lemma 3 gives $W(\mathcal{C}) \ge k \cdot 2^k$. Thus $L(F) \ge k \cdot 2^k$, so $\operatorname{FS}_{\mathrm{DM}}(T_2^n) \ge k \cdot 2^k$. (The matching upper bound $\operatorname{FS}_{\mathrm{DM}}(T_2^n) \le k \cdot 2^k$ is given by $\bigvee_{b=0}^{k-1} \bigl((\bigvee_{i \in [n] : \mathrm{bit}_b(i)=1} x_i) \wedge (\bigvee_{i \in [n] : \mathrm{bit}_b(i)=0} x_i)\bigr)$.) $\square$

---

## 4. Upper Bound $\operatorname{FS}_{\mathrm{DM}}(T_2^{2^k} \circ T_2^{2^k}) \le 36 k \cdot 4^k$ (Lemma 5)

Fix $k \ge 1$ and $n = 2^k \ge 2$. Write inputs to $T_2^n \circ T_2^n \colon \{0,1\}^{n^2} \to \{0,1\}$ as $x = (x_{i, j})_{i, j \in [n]}$ where $x_{i, j}$ occupies coordinate $i n + j$ (block $i \in [n]$, position $j \in [n]$). By definition,
$$(T_2^n \circ T_2^n)(x) = 1 \;\iff\; \exists\, (i_1, i_2, j_1, j_2, r_1, r_2) \in \mathcal{W} \text{ such that } x_{i_1, j_1} = x_{i_1, j_2} = x_{i_2, r_1} = x_{i_2, r_2} = 1,$$
where
$$\mathcal{W} \;:=\; \bigl\{(i_1, i_2, j_1, j_2, r_1, r_2) \in [n]^6 : i_1 < i_2,\; j_1 < j_2,\; r_1 < r_2\bigr\}, \qquad |\mathcal{W}| \;=\; \binom{n}{2}^3.$$
Since $n = 2^k \ge 2$, we have $1 \le |\mathcal{W}| = \bigl(\frac{n(n-1)}{2}\bigr)^3 < \bigl(\frac{n^2}{2}\bigr)^3 = 2^{6k - 3} < 2^{6k}$.

Call a triple of subsets $(A, B, C) \in \mathcal{P}([n])^3$ **proper** if all six sets $A, [n]\setminus A, B, [n]\setminus B, C, [n]\setminus C$ are nonempty. For every proper triple $(A, B, C)$, define the constant-free, negation-free (monotone) binary De Morgan formula
$$G_{A, B, C}(x) \;:=\; \left(\bigvee_{i \in A} \left(\left(\bigvee_{j \in B} x_{i, j}\right) \wedge \left(\bigvee_{j \in [n] \setminus B} x_{i, j}\right)\right)\right) \;\wedge\; \left(\bigvee_{i \in [n] \setminus A} \left(\left(\bigvee_{r \in C} x_{i, r}\right) \wedge \left(\bigvee_{r \in [n] \setminus C} x_{i, r}\right)\right)\right),$$
where each multi-way $\bigvee$ over a nonempty finite set is parenthesized as a balanced binary $\vee$-tree.

**Lemma 5 (Read-Once Triple-Cut Covering Formula).**
*For every integer $k \ge 1$ and $n = 2^k$, there exists a constant-free, negation-free binary De Morgan formula $\Phi$ computing $T_2^n \circ T_2^n$ with leaf size $L(\Phi) \le 36 k \cdot 4^k$. Consequently, $\operatorname{FS}_{\mathrm{DM}}(T_2^{2^k} \circ T_2^{2^k}) \le 36 k \cdot 4^k$.*

*Proof.*
**Step 1 (Leaf count and soundness of a single gadget).**
Fix any proper triple $(A, B, C) \in \mathcal{P}([n])^3$. In $G_{A, B, C}$, every row $i \in A$ contributes $|B| + (n - |B|) = n$ leaves and every row $i \in [n] \setminus A$ contributes $|C| + (n - |C|) = n$ leaves; hence $G_{A, B, C}$ is read-once with exact leaf count
$$L(G_{A, B, C}) \;=\; |A| \cdot n + (n - |A|) \cdot n \;=\; n^2 \;=\; 4^k.$$
Moreover, $G_{A, B, C}$ has zero false positives: if $G_{A, B, C}(x) = 1$, then the left conjunct yields $i_1 \in A$, $j_1 \in B$, $j_2 \in [n] \setminus B$ with $x_{i_1, j_1} = x_{i_1, j_2} = 1$ (so $j_1 \ne j_2$, giving $T_2^n(x^{(i_1)}) = 1$), and the right conjunct yields $i_2 \in [n] \setminus A$, $r_1 \in C$, $r_2 \in [n] \setminus C$ with $x_{i_2, r_1} = x_{i_2, r_2} = 1$ (so $r_1 \ne r_2$, giving $T_2^n(x^{(i_2)}) = 1$). Since $A \cap ([n] \setminus A) = \emptyset$, $i_1 \ne i_2$, hence $(T_2^n \circ T_2^n)(x) = 1$.

**Step 2 (Exact witness-covering count).**
Say that a triple $(A, B, C) \in \mathcal{P}([n])^3$ **covers** a witness $w = (i_1, i_2, j_1, j_2, r_1, r_2) \in \mathcal{W}$ if at least one of the following two conditions holds:
- $(E_1(w))$: $i_1 \in A$, $i_2 \notin A$, $|\{j_1, j_2\} \cap B| = 1$, and $|\{r_1, r_2\} \cap C| = 1$;
- $(E_2(w))$: $i_2 \in A$, $i_1 \notin A$, $|\{r_1, r_2\} \cap B| = 1$, and $|\{j_1, j_2\} \cap C| = 1$.

Observe two immediate facts for any fixed $w \in \mathcal{W}$:
1. Any triple $(A, B, C)$ satisfying $E_1(w)$ or $E_2(w)$ is automatically **proper** (each of $A, B, C$ contains one element of a distinct pair and omits the other), and for every $x \in \{0,1\}^{n^2}$ with $x_{i_1, j_1} = x_{i_1, j_2} = x_{i_2, r_1} = x_{i_2, r_2} = 1$, we have $G_{A, B, C}(x) = 1$ (under $E_1(w)$, row $i_1 \in A$ satisfies the left conjunct via $\{j_1, j_2\}$ and row $i_2 \notin A$ satisfies the right conjunct via $\{r_1, r_2\}$; under $E_2(w)$, row $i_2 \in A$ satisfies the left conjunct via $\{r_1, r_2\}$ and row $i_1 \notin A$ satisfies the right conjunct via $\{j_1, j_2\}$).
2. In $\mathcal{P}([n])^3$ (of cardinality $(2^n)^3 = 8^n$), the number of triples satisfying $E_1(w)$ is exactly
   $$2^{n-2} \cdot \bigl(2 \cdot 2^{n-2}\bigr) \cdot \bigl(2 \cdot 2^{n-2}\bigr) \;=\; 2^{3n - 4}$$
   (since $i_1 \ne i_2$, $j_1 \ne j_2$, $r_1 \ne r_2$), and symmetrically the number satisfying $E_2(w)$ is also $2^{3n - 4}$. Because $E_1(w)$ requires $i_1 \in A$ while $E_2(w)$ requires $i_1 \notin A$, the two sets are disjoint. Thus exactly
   $$2 \cdot 2^{3n - 4} \;=\; 2^{3n - 3} \;=\; 8^{n - 1}$$
   triples cover $w$, and exactly $8^n - 8^{n - 1} = 7 \cdot 8^{n - 1}$ triples fail to cover $w$.

**Step 3 (Existence of a $36k$-triple covering family via exact finite counting).**
Set $T := 36 k$, and let $\Omega := (\mathcal{P}([n])^3)^T$ ($|\Omega| = 8^{nT}$). For each $w \in \mathcal{W}$, let $\mathrm{Bad}(w) \subseteq \Omega$ be the set of $T$-tuples $((A_1, B_1, C_1), \dots, (A_T, B_T, C_T))$ such that no $(A_t, B_t, C_t)$ covers $w$. By Step 2,
$$|\mathrm{Bad}(w)| \;=\; \bigl(7 \cdot 8^{n - 1}\bigr)^T \;=\; 7^{36k} \cdot 8^{(n - 1)\cdot 36k}.$$
Summing over all $w \in \mathcal{W}$ gives
$$\left|\bigcup_{w \in \mathcal{W}} \mathrm{Bad}(w)\right| \;\le\; \sum_{w \in \mathcal{W}} |\mathrm{Bad}(w)| \;=\; \binom{n}{2}^3 \cdot 7^{36k} \cdot 8^{(n - 1)\cdot 36k} \;<\; 2^{6k} \cdot 7^{36k} \cdot 8^{(n - 1)\cdot 36k}.$$
Now verify the exact integer inequality
$$2 \cdot 7^6 \;=\; 2 \cdot 117{,}649 \;=\; 235{,}298 \;<\; 262{,}144 \;=\; 8^6.$$
Raising both sides to the $6k$-th power ($6k \ge 6$) yields $2^{6k} \cdot 7^{36k} < 8^{36k}$, and multiplying by $8^{(n - 1) \cdot 36k}$ gives
$$\left|\bigcup_{w \in \mathcal{W}} \mathrm{Bad}(w)\right| \;<\; 8^{36k} \cdot 8^{(n - 1)\cdot 36k} \;=\; 8^{n \cdot 36k} \;=\; |\Omega|.$$
Hence there exists a $T$-tuple $((A_1, B_1, C_1), \dots, (A_T, B_T, C_T)) \in \Omega$ covering every witness $w \in \mathcal{W}$.

**Step 4 (Assembly of $\Phi$).**
Let $S_{\mathrm{prop}} := \{t \in \{1, \dots, T\} : (A_t, B_t, C_t) \text{ is proper}\}$. Because $|\mathcal{W}| \ge 1$ and every triple covering a witness is proper, $1 \le |S_{\mathrm{prop}}| \le T = 36 k$. Define the constant-free, negation-free binary De Morgan formula
$$\Phi(x) \;:=\; \bigvee_{t \in S_{\mathrm{prop}}} G_{A_t, B_t, C_t}(x)$$
(with a balanced binary $\vee$-tree). By Step 1, $L(\Phi) = |S_{\mathrm{prop}}| \cdot n^2 \le 36 k \cdot 4^k$, and $\Phi(x) = 1 \implies (T_2^n \circ T_2^n)(x) = 1$. Conversely, if $(T_2^n \circ T_2^n)(x) = 1$, there exists a witness $w \in \mathcal{W}$ whose four entries are $1$ in $x$; by Step 3 some $t \in \{1, \dots, T\}$ covers $w$, hence $t \in S_{\mathrm{prop}}$ and $G_{A_t, B_t, C_t}(x) = 1$ by Step 2, so $\Phi(x) = 1$. Thus $\Phi$ computes $T_2^n \circ T_2^n$ identically, proving $\operatorname{FS}_{\mathrm{DM}}(T_2^{2^k} \circ T_2^{2^k}) \le 36 k \cdot 4^k$. $\square$

*(Remark on Pudlák's depth gap: With balanced binary $\vee$-trees, each proper gadget $G_{A, B, C}$ has depth $\le \lceil \log_2 n \rceil + 1 + \lceil \log_2 n \rceil + 1 = 2k + 2$, and the outer $\bigvee$ over $|S_{\mathrm{prop}}| \le 36 k$ gadgets adds $\lceil \log_2(36k) \rceil \le \lceil \log_2 k \rceil + 6$, giving $D(T_2^{2^k} \circ T_2^{2^k}) \le 2k + \lceil \log_2 k \rceil + 8$. On the other hand, since a binary formula of depth $d$ has at most $2^d$ leaves, Corollary 4 implies $D(T_2^{2^k}) \ge \log_2(k \cdot 2^k) = k + \log_2 k$. Thus $D(T_2^{2^k} \circ T_2^{2^k}) \le 2 D(T_2^{2^k}) - \log_2 k + 9$, providing a self-contained proof of Pudlák's 1992 depth-gap remark in KRW95 §4 as a byproduct.)*

---

## 5. Proof of Theorem 1

Suppose for contradiction that `IIS-O-7010` / `TCS-0017` / Wigderson Conjecture 5.13 holds with some absolute constant $\alpha > 0$ (equivalently, in `AtlasA.TCS0017`, with some integer $D \ge 1$ where $\alpha = 1/D$). Choose the integer
$$k \;:=\; \lfloor 36 / \alpha \rfloor + 1 \;\ge\; 1$$
(for `AtlasA.TCS0017`, $k := 36 D + 1 \ge 37$), so that $\alpha k > 36$ (respectively, $36 D < k$). Set $n = m = 2^k \ge 2$ and $f = g = T_2^n \colon \{0,1\}^n \to \{0,1\}$.

1. Both $f$ and $g$ are nonconstant total Boolean functions on $n \ge 2$ variables: $T_2^n(0^n) = 0 \ne 1 = T_2^n(1^n)$.
2. By Corollary 4, $\operatorname{FS}_{\mathrm{DM}}(g) \ge k \cdot 2^k$ and $\operatorname{FS}_{\mathrm{DM}}(f) \ge k \cdot 2^k$, hence
   $$\operatorname{FS}_{\mathrm{DM}}(g) \cdot \operatorname{FS}_{\mathrm{DM}}(f) \;\ge\; k^2 \cdot 4^k.$$
3. By Lemma 5,
   $$\operatorname{FS}_{\mathrm{DM}}(g \circ f) \;\le\; 36 k \cdot 4^k.$$
4. Combining (2) and (3) with $\alpha k > 36$ (respectively $36 D < k$):
   $$\alpha \cdot \operatorname{FS}_{\mathrm{DM}}(g) \cdot \operatorname{FS}_{\mathrm{DM}}(f) \;\ge\; \alpha k^2 \cdot 4^k \;>\; 36 k \cdot 4^k \;\ge\; \operatorname{FS}_{\mathrm{DM}}(g \circ f),$$
   respectively
   $$D \cdot \operatorname{FS}_{\mathrm{DM}}(g \circ f) \;\le\; 36 D \cdot k \cdot 4^k \;<\; k^2 \cdot 4^k \;\le\; \operatorname{FS}_{\mathrm{DM}}(g) \cdot \operatorname{FS}_{\mathrm{DM}}(f),$$
   contradicting the conjectured inequality. Therefore no such constant $\alpha > 0$ (or integer $D \ge 1$) exists. $\blacksquare$
