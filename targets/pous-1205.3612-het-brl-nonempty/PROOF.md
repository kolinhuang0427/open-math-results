# Proof: Heterogeneous vs. Homogeneous Binary Relations for Bounded Residuated Lattices (`arXiv:1205.3612`, *LMCS* `8(2:13):1–21`, p. 17)

**Target:** Damien Pous, *Untyping Typed Algebras and Colouring Cyclic Linear Logic*, *Logical Methods in Computer Science* **8**(2:13):1–21 (2012) *(PDF footer prints `8(2:12)` by typo; canonical DOI `10.2168/LMCS-8(2:13)2012`, `arXiv:1205.3612v2`)*, §3.4 (p. 17, after Remark 3.12):

> *We do not know whether relations on empty sets are required to get such a counter-example in the model of binary relations. In other words, for the signature of bounded residuated lattices, does the equational theory of heterogeneous binary relations on non-empty sets reduce to the equational theory of homogeneous binary relations?*

---

## 1. Definitions (Matching Pous 2012, §3.1 & §3.4)

The signature of **bounded residuated lattices** is $\Sigma_{\mathrm{BRL}} = \{\cdot, 1, \vee, \wedge, 0, \top, \backslash, /\}$ with typing rules:
- $\Gamma(x) = (n, m) \implies \Gamma \vdash x : n \to m$,
- $\Gamma \vdash 1 : n \to n$, $\quad \Gamma \vdash 0 : n \to m$, $\quad \Gamma \vdash \top : n \to m$,
- $\Gamma \vdash a : n \to m,\; \Gamma \vdash b : m \to p \implies \Gamma \vdash a \cdot b : n \to p$,
- $\Gamma \vdash a, b : n \to m \implies \Gamma \vdash a \vee b : n \to m,\; \Gamma \vdash a \wedge b : n \to m$,
- $\Gamma \vdash c : n \to m,\; \Gamma \vdash a : n \to p \implies \Gamma \vdash a \backslash c : p \to m$,
- $\Gamma \vdash c : n \to m,\; \Gamma \vdash b : p \to m \implies \Gamma \vdash c / b : n \to p$.

In the model of **heterogeneous binary relations**, each type object $n$ is interpreted as a set $A_n$, and each term of type $n \to m$ denotes a subset of $A_n \times A_m$:
- $1_{A_n} = \{(a, a) : a \in A_n\}$, $\; 0_{A_n, A_m} = \emptyset$, $\; \top_{A_n, A_m} = A_n \times A_m$,
- $R \vee S = R \cup S$, $\; R \wedge S = R \cap S$,
- $R \cdot S = \{(a, c) \in A_n \times A_p \mid \exists b \in A_m,\, (a, b) \in R \wedge (b, c) \in S\}$,
- $T \backslash R = \{(i, j) \in A_p \times A_m \mid \forall k \in A_n,\, (k, i) \in T \to (k, j) \in R\}$ (for $T \subseteq A_n \times A_p,\, R \subseteq A_n \times A_m$),
- $R / T = \{(i, j) \in A_n \times A_p \mid \forall k \in A_m,\, (j, k) \in T \to (i, k) \in R\}$ (for $R \subseteq A_n \times A_m,\, T \subseteq A_p \times A_m$).

A typed equation $\Gamma \vdash s = t : n \to m$ is **valid in homogeneous binary relations** iff it holds whenever all type objects are interpreted as the same set $X$ (equivalently, the untyped equation $\emptyset \vdash s = t$ holds in $\mathcal{P}(X \times X)$ for every set $X$ — empty, finite, or infinite). It is **valid in heterogeneous binary relations on non-empty sets** iff it holds for every assignment of non-empty sets $n \mapsto A_n$ ($A_n \neq \emptyset$) and every well-typed valuation of variables.

---

## 2. Theorem 1 (Answer: NO — Counterexample on Non-Empty Sets)

*For the signature $\Sigma_{\mathrm{BRL}} = \{\cdot, 1, \vee, \wedge, 0, \top, \backslash, /\}$ (and even for the subsignature $\{\cdot, 1, \wedge, 0, \top, \backslash\}$), the equational theory of heterogeneous binary relations on non-empty sets does **not** reduce to the equational theory of homogeneous binary relations.*

**Explicit counterexample.** Let $\Gamma = \{x \mapsto (B, B),\, z \mapsto (A, B)\}$ (with two type objects $A, B$) and consider the typed equation $\Gamma \vdash L(x, z) = 0 : A \to B$, where:
$$L(x, z) \;:=\; (\top \backslash 1) \cdot z \cdot (x \wedge 1) \cdot \top \cdot ((x \wedge 1) \backslash 0).$$
With explicit type subscripts on constants:
$$L(x, z) = (\top_{A, A} \backslash 1_A) \cdot z \cdot (x \wedge 1_B) \cdot \top_{B, B} \cdot ((x \wedge 1_B) \backslash 0_{B, B}).$$

**Typing check:**
- $\Gamma \vdash \top_{A, A} \backslash 1_A : A \to A$ (since $\Gamma \vdash \top : A \to A$ and $\Gamma \vdash 1 : A \to A$);
- $\Gamma \vdash z : A \to B$;
- $\Gamma \vdash x \wedge 1_B : B \to B$ (since $\Gamma \vdash x : B \to B$ and $\Gamma \vdash 1 : B \to B$);
- $\Gamma \vdash \top_{B, B} : B \to B$;
- $\Gamma \vdash (x \wedge 1_B) \backslash 0_{B, B} : B \to B$ (since $\Gamma \vdash x \wedge 1_B : B \to B$ and $\Gamma \vdash 0 : B \to B$);
- composing gives $\Gamma \vdash L(x, z) : A \to B$, and $\Gamma \vdash 0_{A, B} : A \to B$.

*(Note: both $A$ and $B$ appear in $\Gamma$; one may also eliminate $z$ by setting $z := \top_{A, B}$, yielding a 1-variable counterexample $(\top \backslash 1) \cdot \top \cdot (x \wedge 1) \cdot \top \cdot ((x \wedge 1) \backslash 0) = 0$.)*

### Part A: Validity in all homogeneous binary relation models

Let $X$ be **any** set (empty, finite, or infinite), interpret $A = B = X$, and let $x, z \subseteq X \times X$ be arbitrary. Set $u := x \cap 1_X \subseteq 1_X$. We split on $|X|$:

1. **Case $|X| = 0$ ($X = \emptyset$):** Every relation on $X$ is $\emptyset$, so $L(x, z) = \emptyset = 0_X$.
2. **Case $|X| = 1$ ($X = \{p\}$):** Then $1_X = \{(p, p)\}$, so $u \subseteq \{(p, p)\}$ is either $\emptyset$ or $\{(p, p)\}$.
   - If $u = \emptyset$, the factor $u$ in $L(x, z)$ is $\emptyset$, so $L(x, z) = \emptyset$.
   - If $u = \{(p, p)\}$, then
     $$u \backslash \emptyset = \{(i, j) \in X \times X \mid \forall k \in X,\, (k, i) \in \{(p, p)\} \to \text{false}\} = \emptyset$$
     (taking $k = p$, since $(p, p) \in u$), so the factor $u \backslash 0_X$ is $\emptyset$ and $L(x, z) = \emptyset$.
3. **Case $|X| \ge 2$:** Pick two distinct elements $p, q \in X$ ($p \neq q$). We claim $\top_X \backslash 1_X = \emptyset$. Indeed, take any $(i, j) \in X \times X$:
   - If $j \neq q$, choose $k = q$: then $(q, i) \in \top_X$ and $(q, j) \notin 1_X$.
   - If $j = q$, choose $k = p$: then $(p, i) \in \top_X$ and $(p, q) \notin 1_X$ (as $p \neq q$).
   In either case $(i, j) \notin \top_X \backslash 1_X$. Thus $\top_X \backslash 1_X = \emptyset$, so $L(x, z) = \emptyset$.

Hence $L(x, z) = 0$ holds identically in $\mathcal{P}(X \times X)$ for every set $X$.

### Part B: Failure on non-empty heterogeneous binary relations

Set $A = \{0\}$ ($|A| = 1 \neq 0$) and $B = \{0, 1\}$ ($|B| = 2 \neq 0$), with $z = \{(0, 0)\} \subseteq A \times B$ and $x = \{(0, 0)\} \subseteq B \times B$ (or $z = \top_{A, B}$). Compute each factor step by step:
1. $\top_{A, A} = 1_A = \{(0, 0)\}$, so $\top_{A, A} \backslash 1_A = \{(0, 0)\}$ (for $(i, j) = (0, 0)$, the only $k \in A$ is $0$ and $(0, 0) \in 1_A$).
2. $(\top_{A, A} \backslash 1_A) \cdot z = \{(0, 0)\} \cdot \{(0, 0)\} = \{(0, 0)\}$ (or $\{(0, 0), (0, 1)\}$ if $z = \top_{A, B}$).
3. $u := x \cap 1_B = \{(0, 0)\}$.
4. $u \cdot \top_{B, B} = \{(0, 0)\} \cdot (B \times B) = \{(0, 0), (0, 1)\}$.
5. $u \backslash 0_{B, B} = \{(i, j) \in B \times B \mid \forall k \in B,\, (k, i) \in \{(0, 0)\} \to \text{false}\} = \{(1, 0), (1, 1)\}$ (since for $i = 0$, $k = 0$ gives $(0, 0) \in u$; for $i = 1$, no $k \in B$ satisfies $(k, 1) \in u$).
6. Combining:
   $$L(x, z) = \{(0, 0)\} \cdot \{(0, 0), (0, 1)\} \cdot \{(1, 0), (1, 1)\} = \{(0, 0), (0, 1)\} = \top_{A, B} \neq \emptyset = 0_{A, B}.$$
   (Since $(0, 0) \in \{(0, 0)\}$, $(0, 1) \in \{(0, 0), (0, 1)\}$, and $(1, j) \in \{(1, 0), (1, 1)\}$ for both $j \in \{0, 1\}$.)

Therefore $\Gamma \vdash L(x, z) = 0 : A \to B$ fails on the non-empty heterogeneous sets $A = \{0\}, B = \{0, 1\}$. $\square$

### Corollary ($0$-free variant)

Over $\{\cdot, 1, \vee, \wedge, \top, \backslash\}$ (with no $0$ and no $/$), let $\Gamma = \{x \mapsto (B, B),\, y \mapsto (B, B),\, z \mapsto (A, B)\}$ and set
$$L'(x, y, z) := (\top_{A, A} \backslash 1_A) \cdot z \cdot (x \wedge 1_B) \cdot \top_{B, B} \cdot ((x \wedge 1_B) \backslash y).$$
Then the equation $L'(x, y, z) \vee (\top_{A, B} \cdot y) = \top_{A, B} \cdot y$ (i.e., $L'(x, y, z) \le \top_{A, B} \cdot y$) holds in every homogeneous model (for $|X| = 0$ and $|X| \ge 2$, $L' = \emptyset$; for $|X| = 1$ with $u = \{(p, p)\}$, $u \backslash y = y$ and $L' = \{(p, p)\} \cdot z \cdot \{(p, p)\} \cdot \top_X \cdot y \subseteq \top_X \cdot y$), yet fails for $A = \{0\}, B = \{0, 1\}, z = x = \{(0, 0)\}, y = \emptyset$ (where $L' = \{(0, 0), (0, 1)\} \not\subseteq \emptyset = \top_{A, B} \cdot y$).

---

## 3. Theorem 2 (Exact Boundary — YES for the $1$-Free Fragment)

*For the $1$-free signature $\Sigma_{\mathrm{BRL}}^{-1} = \{\cdot, \vee, \wedge, 0, \top, \backslash, /\}$ (even augmented with converse ${}^\smile$), a typed equation $\Gamma \vdash s = t : n_0 \to m_0$ holds for all heterogeneous binary relations on non-empty sets **if and only if** the untyped equation $\emptyset \vdash s = t$ holds for all homogeneous binary relations.*

*Proof.* The $(\Rightarrow)$ direction is immediate by setting all type objects equal to the same non-empty set $X$ (and note that on $X = \emptyset$, every equation holds trivially since $s = t = \emptyset$).

For $(\Leftarrow)$, assume $\emptyset \vdash s = t$ holds in $\mathcal{P}(X \times X)$ for every set $X$. Fix a typing derivation of $\Gamma \vdash s, t : n_0 \to m_0$, let $I$ be the finite set of all type objects appearing in that derivation, let $\{A_i\}_{i \in I}$ be any family of **non-empty** sets, and let $\nu$ be any well-typed assignment of relations $\nu(x) \subseteq A_{n_x} \times A_{m_x}$ to the variables in $s, t$.

Form the finite Cartesian product $X := \prod_{i \in I} A_i$ (no Axiom of Choice required; $X \neq \emptyset$ because every $A_i \neq \emptyset$). For every $i \in I$, the coordinate projection $\pi_i : X \to A_i$ is **surjective**. For every pair $(i, j) \in I^2$, define the lifting map $\mathrm{lift}_{i,j} : \mathcal{P}(A_i \times A_j) \to \mathcal{P}(X \times X)$ by
$$\mathrm{lift}_{i,j}(R) := \{(p, q) \in X \times X \mid (\pi_i(p), \pi_j(q)) \in R\}.$$
Define the homogeneous valuation $\nu_X(x) := \mathrm{lift}_{n_x, m_x}(\nu(x)) \subseteq X \times X$. By structural induction, for every subterm $e$ in the derivation with type $i \to j$, we have $\llbracket e \rrbracket_X = \mathrm{lift}_{i,j}(\llbracket e \rrbracket_A)$:
- **Variable $x$:** by definition of $\nu_X$.
- **$0$ and $\top$:** $\mathrm{lift}_{i,j}(\emptyset) = \emptyset = 0_X$ and $\mathrm{lift}_{i,j}(A_i \times A_j) = X \times X = \top_X$.
- **$\vee, \wedge$:** immediate from boolean preservation of preimage under $(\pi_i, \pi_j)$.
- **Composition $e_1 \cdot e_2$ ($e_1 : i \to k$, $e_2 : k \to j$):** let $R_1 = \llbracket e_1 \rrbracket_A$, $R_2 = \llbracket e_2 \rrbracket_A$.
  $$(p, q) \in \mathrm{lift}_{i,k}(R_1) \cdot \mathrm{lift}_{k,j}(R_2) \iff \exists r \in X,\, (\pi_i(p), \pi_k(r)) \in R_1 \wedge (\pi_k(r), \pi_j(q)) \in R_2.$$
  By surjectivity of $\pi_k : X \to A_k$, this holds iff $\exists b \in A_k,\, (\pi_i(p), b) \in R_1 \wedge (b, \pi_j(q)) \in R_2$, i.e., $(p, q) \in \mathrm{lift}_{i,j}(R_1 \cdot R_2)$.
- **Left residual $e_1 \backslash e_2$ ($e_1 : k \to i$, $e_2 : k \to j$):** let $T = \llbracket e_1 \rrbracket_A$, $R = \llbracket e_2 \rrbracket_A$.
  $$(p, q) \in \mathrm{lift}_{k,i}(T) \backslash \mathrm{lift}_{k,j}(R) \iff \forall r \in X,\, (\pi_k(r), \pi_i(p)) \in T \to (\pi_k(r), \pi_j(q)) \in R.$$
  By surjectivity of $\pi_k : X \to A_k$, this holds iff $\forall a \in A_k,\, (a, \pi_i(p)) \in T \to (a, \pi_j(q)) \in R$, i.e., $(p, q) \in \mathrm{lift}_{i,j}(T \backslash R)$.
- **Right residual $e_2 / e_1$ ($e_2 : i \to k$, $e_1 : j \to k$):** symmetrically, using surjectivity of $\pi_k : X \to A_k$.
- *(Bonus: converse $e^\smile$ for $e : i \to j$ gives $\mathrm{lift}_{i,j}(R)^\smile = \{(q, p) : (\pi_i(p), \pi_j(q)) \in R\} = \mathrm{lift}_{j,i}(R^\smile)$.)*

Applying the hypothesis on $X$ yields $\mathrm{lift}_{n_0, m_0}(\llbracket s \rrbracket_A) = \llbracket s \rrbracket_X = \llbracket t \rrbracket_X = \mathrm{lift}_{n_0, m_0}(\llbracket t \rrbracket_A)$. Since $(\pi_{n_0}, \pi_{m_0}) : X \times X \to A_{n_0} \times A_{m_0}$ is surjective, $\mathrm{lift}_{n_0, m_0}$ is injective, so $\llbracket s \rrbracket_A = \llbracket t \rrbracket_A$. $\square$

*(Remark: This cleanly explains why Pous's $1$-free equation $y \cdot (\top \backslash x) \le \top \cdot x$ in Remark 3.12 held on all non-empty sets, and pinpoints the multiplicative identity $1$ as the exact feature separating the two regimes.)*

---

## 4. Verification Summary

[verify.py](verify.py) (zero floats, zero `/`, AST-clean, exit `0` under `.venv/bin/python -B -W error -u`) exhaustively verifies:
1. Theorem 1 counterexample $L(x, z) = 0$ (and 1-variable version $z = \top_{A, B}$): holds for all $x, z \subseteq X \times X$ at $|X| = 0$ ($1$), $|X| = 1$ ($4$), and $|X| = 2$ ($256$), plus $\top_X \backslash 1_X = \emptyset$ directly for $|X| = 2, 3, 4, 5$ and all $512$ relations $x$ at $|X| = 3$ with $z = \top$; fails on $A = \{0\}, B = \{0, 1\}, x = z = \{(0, 0)\}$ (and $z = \top_{A, B}$), producing $\{(0, 0), (0, 1)\} \neq \emptyset$.
2. Corollary ($0$-free variant $L'(x, y, z) \le \top_{A, B} \cdot y$): holds for all $(x, y, z)$ at $|X| = 0$ ($1$), $|X| = 1$ ($8$), $|X| = 2$ ($4{,}096$), fails on $A = \{0\}, B = \{0, 1\}, x = z = \{(0, 0)\}, y = \emptyset$.
3. Theorem 2 ($1$-free Cartesian-product lift): exact equality for $0, \top, \vee, \wedge, \cdot, \backslash, /, {}^\smile$ and injectivity on $A = \{0\}, B = \{0, 1\}, C = \{0, 1, 2\}$ (and check that $1_A$ does NOT lift to $1_X$!).
