# Complexity of Systems of Equations over Sets of Natural Numbers with Addition and Finite Constants (Jeż–Okhotin, STACS 2009, §6)

## Problem Statement, Exact Syntax, and Scope

**Primary source:** Artur Jeż and Alexander Okhotin, *"Equations over Sets of Natural Numbers with Addition Only"*, *26th International Symposium on Theoretical Aspects of Computer Science (STACS 2009)*, *LIPIcs* Vol. **3**, pp. 577–588 (`doi:10.4230/LIPIcs.STACS.2009.1806`, VoR PDF SHA-256 `3aad5e57720078fca4f436486e66ca39ff9321c59c1f201eb21b92905d9cfa14`), Theorem 5.6 (p. 587) and Section 6 (pp. 587–588).

**Exact syntax (§2 pp. 577–578 & Theorem 5.3 p. 587):** A system $\mathcal{E}$ consists of $m$ **unresolved** equations
$$\varphi_e(X_1, \dots, X_n) = \psi_e(X_1, \dots, X_n) \qquad (e = 1, \dots, m)$$
over subset variables $X_1, \dots, X_n \subseteq \mathbb{N} := \{0, 1, 2, \dots\}$, where $\varphi_e, \psi_e$ are nonempty formal sums built from variables $X_i$ and **finite constants** $C \subset_{\mathrm{fin}} \mathbb{N}$ using pairwise set addition $S + T := \{s + t : s \in S,\; t \in T\}$ (note $S + \emptyset = \emptyset$; equivalently, systems of equations of the form $X_a = X_b + X_c$ and $X_a = C$ where variables may appear on multiple left-hand sides). *(Note: `TARGET.md` paraphrases these as "resolved", whereas the VoR PDF pp. 577–578, 587 explicitly considers unresolved systems.)*

For a system $\mathcal{E}$, we consider the **five decision problems** of Theorem 5.6 (p. 587):
1. **`Existence`**: Does $\mathcal{E}$ have at least one solution?
2. **`Finiteness`**: Does $\mathcal{E}$ have finitely many solutions?
3. **`Uniqueness`**: Does $\mathcal{E}$ have a unique solution?
4. **`Least`**: Does $\mathcal{E}$ have a least solution under componentwise inclusion $\subseteq$?
5. **`Greatest`**: Does $\mathcal{E}$ have a greatest solution under componentwise inclusion $\subseteq$?

From Section 6 (p. 588, verbatim):
> **Theorem 6.3.** *If a system of equations using addition and finite constants has a least (greatest, unique) solution $(\dots, S_i, \dots)$, then each $S_i$ is finite (finite or co-finite, finite, respectively).*
> *Since equations with finite constants have so trivial solutions, it is natural to expect their decision problems to be much easier than in Theorem 5.6. Establishing the exact complexity of these problems is left for future work.*

We analyze both **unary encoding** of finite constants (each constant $C$ represented with size $\Theta(\sum_{c \in C}(c+1))$) and **binary encoding** of finite constants (each element of $C$ written in binary). Every upper bound proved below holds for **binary** constants (hence also unary), and every lower bound uses **strictly unary** constants (with $\max C = O(n \log n)$ and $|C| = O(n \log n)$, hence also binary); thus unary and binary encodings have the **exact same complexity** for all five problems.

---

## Main Results

Recall the standard complexity classes (with their exponential-time counterparts):
- $\mathsf{US}_{\mathrm{EXP}}$: the exponential-time analogue of Blass–Gurevich's $\mathsf{US}$ (for which `Unique-SAT` is complete): $L \in \mathsf{US}_{\mathrm{EXP}}$ iff there exists a nondeterministic $2^{\mathrm{poly}(s)}$-time Turing machine $M$ such that $x \in L \iff \#\mathrm{acc}_M(x) = 1$. Note $\mathsf{co\text{-}NEXPTIME} \subseteq \mathsf{US}_{\mathrm{EXP}} \subseteq \mathsf{DP}^{\mathrm{EXP}} := \{L_1 \cap L_2 : L_1 \in \mathsf{NEXPTIME},\; L_2 \in \mathsf{co\text{-}NEXPTIME}\}$.
- $\Theta_2^{\mathrm{EXP}} := \mathsf{EXP}^{\mathsf{NEXPTIME}}_{\parallel} = \mathsf{EXP}^{\mathsf{NEXPTIME}[\mathrm{poly}(s)]}$: deterministic exponential time with one parallel round of $2^{\mathrm{poly}(s)}$ queries to a $\mathsf{NEXPTIME}$ oracle (equivalently, $\mathrm{poly}(s)$ adaptive $\mathsf{NEXPTIME}$ queries; the exponential-time analogue of $\Theta_2^P = \mathsf{P}^{\mathsf{NP}}_{\parallel} = \mathsf{P}^{\mathsf{NP}[O(\log n)]}$).
- $\mathsf{LMod}$ (resp. $\mathsf{LMod}_{\mathrm{EXP}}$): the class of languages $L$ for which there exists a deterministic polynomial-time (resp. $2^{\mathrm{poly}(s)}$-time) verifier $V(x, w)$ on bitstrings $w \in \{0, 1\}^{\mathrm{poly}(|x|)}$ (resp. $w \in \{0, 1\}^{2^{\mathrm{poly}(|x|)}}$) such that $x \in L$ iff the witness set $\{w : V(x, w) = 1\}$ has a componentwise-least element under coordinatewise $0 \le 1$. Note that propositional $\mathrm{CWA\text{-}CONS}(\text{3-CNF})$ (deciding whether a 3-CNF formula has a least model / unique minimal model / consistent Closed World Assumption) belongs to $\mathsf{LMod}$, and $\mathsf{co\text{-}NEXPTIME} \subseteq \mathsf{US}_{\mathrm{EXP}} \subseteq \mathsf{LMod}_{\mathrm{EXP}} \subseteq \Theta_2^{\mathrm{EXP}}$.

| Decision Problem (STACS 2009 §6) | Ultimately Periodic Constants (Thm. 5.6) | Finite Constants — Unary & Binary (This Work) |
|---|---|---|
| **`Existence`** | $\Pi_1^0$-complete | **$\mathsf{NEXPTIME}$-complete** (Theorem 1) |
| **`Finiteness`** | $\Sigma_3^0$-complete | **$\mathsf{co\text{-}NEXPTIME}$-complete** (Theorem 2) |
| **`Uniqueness`** | $\Pi_2^0$-complete | **$\mathsf{US}_{\mathrm{EXP}}$-complete** (Theorem 3) |
| **`Least`** | $\Pi_2^0$-complete | **$\mathsf{US}_{\mathrm{EXP}}$-hard**, $\mathrm{CWA\text{-}CONS}(\text{3-CNF})$-hard, **$\in \mathsf{LMod}_{\mathrm{EXP}} \subseteq \Theta_2^{\mathrm{EXP}}$** (Theorem 4) |
| **`Greatest`** | $\Pi_2^0$-complete | **$\mathsf{US}_{\mathrm{EXP}}$-hard**, $\mathrm{CWA\text{-}CONS}(\text{3-CNF})$-hard, **$\in \mathsf{LMod}_{\mathrm{EXP}} \subseteq \Theta_2^{\mathrm{EXP}}$** (Theorem 4) |

- **Theorem 1 (`Existence`):** Deciding whether a system of addition-only equations over $\mathbb{N}$ with finite constants has a solution is **$\mathsf{NEXPTIME}$-complete** in both unary and binary constant encodings.
- **Theorem 2 (`Finiteness`):** Deciding whether a system of addition-only equations over $\mathbb{N}$ with finite constants has finitely many solutions is **$\mathsf{co\text{-}NEXPTIME}$-complete** in both unary and binary constant encodings.
- **Theorem 3 (`Uniqueness`):** Deciding whether a system of addition-only equations over $\mathbb{N}$ with finite constants has a unique solution is **$\mathsf{US}_{\mathrm{EXP}}$-complete** in both unary and binary constant encodings.
- **Theorem 4 (`Least` and `Greatest`):** Deciding whether a system of addition-only equations over $\mathbb{N}$ with finite constants has a least (resp. greatest) solution is **$\mathsf{US}_{\mathrm{EXP}}$-hard** (hence $\mathsf{co\text{-}NEXPTIME}$-hard) and $\mathrm{CWA\text{-}CONS}(\text{3-CNF})$-hard even with strictly unary constants, and belongs to **$\mathsf{LMod}_{\mathrm{EXP}} \subseteq \Theta_2^{\mathrm{EXP}} = \mathsf{EXP}^{\mathsf{NEXPTIME}}_{\parallel} = \mathsf{EXP}^{\mathsf{NEXPTIME}[\mathrm{poly}(s)]}$** even with binary constants.
- **Theorem 5 (Relativization Barrier for `Least`, `Greatest`, and `CWA-CONS`):** There exists an oracle $O$ such that $\mathsf{NP}^O \not\subseteq \mathsf{LMod}^O$ and $\mathsf{NEXP}^O \not\subseteq \mathsf{LMod}_{\mathrm{EXP}}^O$. Consequently, no relativizing proof can establish $\mathsf{NEXPTIME}$-, $\mathsf{DP}^{\mathrm{EXP}}$-, or $\Theta_2^{\mathrm{EXP}}$-hardness for `Least` or `Greatest` (nor $\mathsf{NP}$-, $\mathsf{DP}$-, or $\Theta_2^P$-hardness for propositional `CWA-CONS` / `Has-Least-Model`).

**Explicit Scope Disclaimer:** Theorems 1, 2, and 3 establish **exact matching completeness classes** for `Existence`, `Finiteness`, and `Uniqueness` in both unary and binary encodings. For `Least` and `Greatest`, Theorem 4 pins both problems inside the narrow band $[\mathsf{US}_{\mathrm{EXP}}, \mathsf{LMod}_{\mathrm{EXP}}] \subseteq [\mathsf{co\text{-}NEXPTIME}, \Theta_2^{\mathrm{EXP}}]$ and Theorem 5 explains via an unconditional oracle separation why closing the gap to $\Theta_2^{\mathrm{EXP}}$ (or $\mathsf{DP}^{\mathrm{EXP}}$) is blocked by relativization, mirroring the long-standing open status of propositional `CWA-CONS` between $\mathsf{US}$ and $\Theta_2^P$ (Eiter–Gottlob 1993; Gottlob–Szeider 2008 §4.4; Faber–Woltran 2009). We do **not** claim $\Theta_2^{\mathrm{EXP}}$-completeness, $\mathsf{DP}^{\mathrm{EXP}}$-completeness, or $\mathsf{US}_{\mathrm{EXP}}$-membership for `Least` or `Greatest`.

---

## Section 1: Normal Form, Integer Linear Decomposition, and Interval-Gap Lemmas

### Lemma 1.1 (Order-Preserving Binary Normal Form)
Every unresolved system $\mathcal{E}$ of bit-length $s$ (in unary or binary encoding) can be transformed in deterministic polynomial time (even logspace) into an unresolved system $\mathcal{E}'$ in **normal form** whose equations have only two shapes:
$$X_a = X_b + X_c \qquad \text{or} \qquad X_a = C \quad (C \subset_{\mathrm{fin}} \mathbb{N}),$$
with $N, M = O(s)$ variables and equations, and $\max(C) \le D_0 \le 2^s$ for every nonempty constant $C$ (setting $D_0 := 0$ if no nonempty constant appears), such that the projection onto the original variables is an **order-isomorphic bijection** between the solution posets $(\mathrm{Sol}(\mathcal{E}'), \subseteq)$ and $(\mathrm{Sol}(\mathcal{E}), \subseteq)$.

*Proof.* Introduce a single constant variable $Z_0$ with $Z_0 = \{0\}$. For every equation $\varphi_e = \psi_e$ (including variable-free constant equations), introduce a fresh constant variable $Z_C$ with equation $Z_C = C$ for each constant occurrence $C$, parenthesize each side into a binary tree of fresh auxiliary variables $W = U + V$ (replacing any single-term side $U$ by $U + Z_0$), and equate the two sides to a shared root variable $R_e$ via $R_e = U_1 + U_2$ and $R_e = V_1 + V_2$. Since set addition $(S, T) \mapsto S + T$ is single-valued and monotone under $\subseteq$, every auxiliary variable is uniquely and monotonically determined by $(X_1, \dots, X_n)$ (for variable-free equations, auxiliary variables are fixed uniquely by the constants, imposing no constraint if the equation holds and forcing $\mathrm{Sol}(\mathcal{E}') = \emptyset = \mathrm{Sol}(\mathcal{E})$ if it fails). Thus all five decision problems (`Existence`, `Finiteness`, `Uniqueness`, `Least`, `Greatest`) are preserved identically, in deterministic logspace. $\blacksquare$

From now on, in all upper-bound proofs (Sections 3–5), we work with a normal-form system $\mathcal{E}$ with $N$ variables $X_1, \dots, X_N$, $M$ equations, and maximum constant element $D_0 \le 2^s$.

### Lemma 1.2 (Self-Contained Carathéodory–Cramer Decomposition)
Let $A \in \mathbb{Z}^{R \times n}$ and $b \in \mathbb{Z}^R$ be an integer matrix and vector such that every row of $A$ has Euclidean norm at most $\beta \ge 1$ and $\|b\|_\infty \le B$.
1. **Equalities:** Every nonnegative integer solution $x \in \mathbb{N}^n$ of $A x = b$ decomposes as
   $$x = x^{(0)} + \sum_{t=1}^{k} \lambda_t u^{(t)} \qquad (k \le n,\; \lambda_t \in \mathbb{N}),$$
   where $x^{(0)} \in \mathbb{N}^n$ solves $A x^{(0)} = b$, each $u^{(t)} \in \mathbb{N}^n \setminus \{0\}$ solves $A u^{(t)} = 0$, and
   $$\|u^{(t)}\|_\infty \le \beta^n, \qquad \|x^{(0)}\|_\infty \le \beta^n \cdot n (B + 1).$$
2. **Inequalities (independent of row count $R$):** If the system $A x \le b,\; x \in \mathbb{N}^n$ is feasible, then it admits a solution $x^{(0)} \in \mathbb{N}^n$ with
   $$\|x^{(0)}\|_\infty \le \beta^n \cdot n (B + 1).$$

*Proof.* Let $P := \{y \in \mathbb{R}_{\ge 0}^n : A y = b\}$ in (1) and $P := \{y \in \mathbb{R}_{\ge 0}^n : A y \le b\}$ in (2), with recession cone $C := \{y \in \mathbb{R}_{\ge 0}^n : A y = 0\}$ in (1) and $C := \{y \in \mathbb{R}_{\ge 0}^n : A y \le 0\}$ in (2). Since $P \subseteq \mathbb{R}_{\ge 0}^n$ is pointed (contains no line), by the Minkowski–Weyl and Carathéodory theorems every $x \in P \cap \mathbb{N}^n$ writes as
$$x = v + \sum_{t=1}^{k} \alpha_t u^{(t)} \qquad (k \le n,\; \alpha_t \ge 0),$$
where $v \in \mathrm{conv}(\mathrm{Vert}(P)) \subseteq P$ is a convex combination of vertices of $P$ and each $u^{(t)}$ generates an extreme ray of $C$.
- **Vertex bound:** Any vertex $v'$ of $P$ is the unique solution of $n$ linearly independent active constraints drawn from $A y = b$ (resp. $A y \le b$) and $y_i = 0$. Deleting the coordinates forced to $0$ yields an $r \times r$ invertible integer submatrix $A'$ of $A$ ($r \le n$; if $r = 0$, $v' = 0$) solving $A' \tilde{v} = b'$. Since every row of $A'$ has Euclidean norm $\le \beta$, cofactor expansion of $\det(A'_j)$ (replacing column $j$ of $A'$ by $b'$) along column $j$ together with row-Hadamard on each $(r - 1) \times (r - 1)$ minor ($|\det(A'_{-i, -j})| \le \beta^{r-1}$, with empty $0 \times 0$ determinant $1$ when $r = 1$) gives
  $$|\det(A'_j)| = \left|\sum_{i=1}^r (-1)^{i+j} b'_i \det(A'_{-i, -j})\right| \le r B \beta^{r-1} \le n B \beta^n.$$
  Since $|\det(A')| \ge 1$ is an integer, Cramer's rule gives $\|v'\|_\infty \le n B \beta^n$ for every vertex $v' \in \mathrm{Vert}(P)$, and hence $\|v\|_\infty \le n B \beta^n$ for the convex combination $v \in \mathrm{conv}(\mathrm{Vert}(P))$.
- **Extreme ray bound:** An extreme ray of $C$ is the $1$-dimensional solution set of $n - 1$ linearly independent active constraints from $A y = 0$ (resp. $A y \le 0$) and $y_i = 0$. Deleting coordinates forced to $0$ yields a $(d - 1) \times d$ integer submatrix $M$ of $A$ ($1 \le d \le n$) of rank $d - 1$. Defining $w \in \mathbb{Z}^d$ by $w_j := (-1)^j \det(M_{-j})$ (deleting column $j$), Laplace expansion along any duplicated row of $M$ gives $M w = 0$, $w \neq 0$, and since $w$ spans an extreme ray in $\mathbb{R}_{\ge 0}^d$, either $w$ or $-w$ lies in $\mathbb{N}^d \setminus \{0\}$. Taking $u^{(t)}$ to be this nonnegative integer representative (padded with zeros), row-Hadamard gives $\|u^{(t)}\|_\infty \le \beta^{d-1} \le \beta^n$.
- **Integral rounding:** Set $\lambda_t := \lfloor \alpha_t \rfloor \in \mathbb{N}$ and $\{\alpha_t\} := \alpha_t - \lambda_t \in [0, 1)$, and define
  $$x^{(0)} := x - \sum_{t=1}^{k} \lambda_t u^{(t)} = v + \sum_{t=1}^{k} \{\alpha_t\} u^{(t)}.$$
  The first expression shows $x^{(0)} \in \mathbb{Z}^n$; since $v \in P$ by convexity, the second expression shows $x^{(0)} \ge 0$, $A x^{(0)} = b$ in (1) and $A x^{(0)} = A v + \sum \{\alpha_t\} A u^{(t)} \le b + 0 = b$ in (2), and $\|x^{(0)}\|_\infty \le \|v\|_\infty + \sum_{t=1}^k \|u^{(t)}\|_\infty \le n B \beta^n + n \beta^n = \beta^n \cdot n (B + 1)$. $\blacksquare$

### Notation for Finite/Infinite Support Decomposition
Given any solution $(X_1, \dots, X_N)$ of a normal-form system $\mathcal{E}$, partition $\{1, \dots, N\}$ into:
$$I_0 := \{i : X_i = \emptyset\}, \qquad I_{\mathrm{fin}} := \{i : 0 < |X_i| < \infty\}, \qquad I_\infty := \{i : |X_i| = \infty\}.$$
Call a partition $(I_0, I_{\mathrm{fin}}, I_\infty)$ **compatible** with $\mathcal{E}$ if:
- for every $X_a = C$: $a \in I_0 \iff C = \emptyset$, and $a \in I_{\mathrm{fin}} \iff C \neq \emptyset$ (so $a \notin I_\infty$);
- for every $X_a = X_b + X_c$: (i) $a \in I_0 \iff \{b, c\} \cap I_0 \neq \emptyset$; (ii) if $a \notin I_0$, then $a \in I_\infty \iff \{b, c\} \cap I_\infty \neq \emptyset$.

For any solution with compatible partition $(I_0, I_{\mathrm{fin}}, I_\infty)$, drop equations touching $I_0$, and partition the remaining equations into:
- $\mathcal{E}_{\mathrm{fin}}$: equations with all variables in $I_{\mathrm{fin}}$ (i.e., $X_a = C$ and $X_a = X_b + X_c$ with $a, b, c \in I_{\mathrm{fin}}$);
- $\mathcal{E}_{\mathrm{mix}}$: equations $X_a = X_b + X_c$ with $a \in I_\infty$ and $\{b, c\} \cap I_\infty \neq \emptyset$.

For each $i \in I_{\mathrm{fin}} \cup I_\infty$, write $a_i := \min(X_i) \in \mathbb{N}$ and $Y_i := X_i - a_i$ (so $0 \in Y_i$), and for $i \in I_{\mathrm{fin}}$ write $b_i := \max(Y_i) = \max(X_i) - \min(X_i) \in \mathbb{N}$. For every nonempty constant $C$, let $\tilde{C} := C - \min(C)$ and $\mathrm{diam}(C) := \max(\tilde{C}) \le D_0$. Then:
- **Min-system** $\mathcal{L}_{\min}$ on $(a_i)_{i \in I_{\mathrm{fin}} \cup I_\infty} \in \mathbb{N}^{I_{\mathrm{fin}} \cup I_\infty}$: $a_a = \min(C)$ for $X_a = C$, and $a_a = a_b + a_c$ for $X_a = X_b + X_c$. Every row has Euclidean norm $\le \sqrt{5} < 3$ (the worst case is $a_a - 2 a_b = 0$ when $b = c$) and RHS $\le D_0$. By Lemma 1.2(1), define
  $$M_a := 3^N \cdot N (D_0 + 1) \le 2^{\mathrm{poly}(s)}, \qquad H_0 := 3^N.$$
- **Diameter-system** $\mathcal{L}_{\mathrm{diam}}$ on $(b_i)_{i \in I_{\mathrm{fin}}} \in \mathbb{N}^{I_{\mathrm{fin}}}$: $b_a = \mathrm{diam}(C)$ for $X_a = C$, and $b_a = b_b + b_c$ for $X_a = X_b + X_c$ in $\mathcal{E}_{\mathrm{fin}}$.
- **Normalized set equations** $\widetilde{\mathcal{E}}_{\mathrm{fin}}$: $Y_a = \tilde{C}$ for $X_a = C$, and $Y_a = Y_b + Y_c$ for $X_a = X_b + X_c$ in $\mathcal{E}_{\mathrm{fin}}$.

### Lemma 1.3 (Interval-Gap, Prefix-Preserving Gap, and $J_{\min}$ Hole-Punching Lemmas)
Let $(Y_i)_{i \in I_{\mathrm{fin}}}$ ($0 \in Y_i$, $b_i = \max Y_i$) solve $\widetilde{\mathcal{E}}_{\mathrm{fin}}$, and let $I_{\mathrm{fin}} = S_{\mathrm{small}} \sqcup S_{\mathrm{big}}$ with $d^* := \max(\{0\} \cup \{b_i : i \in S_{\mathrm{small}}\})$ and $L := 2 d^* + D_0$.

**(a) Standard Interval-Gap:** Suppose $b_j > L$ for all $j \in S_{\mathrm{big}}$. Then no constant equation $Y_a = \tilde{C}$ has $a \in S_{\mathrm{big}}$, and no equation $Y_a = Y_b + Y_c$ has $a \in S_{\mathrm{small}}$ with $\{b, c\} \cap S_{\mathrm{big}} \neq \emptyset$ or $a \in S_{\mathrm{big}}$ with $\{b, c\} \subseteq S_{\mathrm{small}}$. Moreover, for **any** diameter vector $(b'_j)_{j \in S_{\mathrm{big}}} \in \mathbb{N}^{S_{\mathrm{big}}}$ satisfying $\mathcal{L}_{\mathrm{diam}}$ together with $(b_i)_{i \in S_{\mathrm{small}}}$ and satisfying $b'_j \ge L$ for all $j \in S_{\mathrm{big}}$, the assignment
$$Y'_i := \begin{cases} Y_i & i \in S_{\mathrm{small}}, \\ [0, b'_i] & i \in S_{\mathrm{big}} \end{cases}$$
solves $\widetilde{\mathcal{E}}_{\mathrm{fin}}$.

**(b) Prefix-Preserving Interval-Gap:** Fix any $x \in \mathbb{N}$ and suppose $b_j > 2(L + x) + 5$ for all $j \in S_{\mathrm{big}}$. Then for any $(b'_j)_{j \in S_{\mathrm{big}}}$ solving $\mathcal{L}_{\mathrm{diam}}$ with $(b_i)_{i \in S_{\mathrm{small}}}$ and satisfying $b'_j \ge 2(L + x) + 6$ for all $j \in S_{\mathrm{big}}$, the assignment
$$Y'_i := \begin{cases} Y_i & i \in S_{\mathrm{small}}, \\ (Y_i \cap [0, x]) \cup [x + 1, b'_i] & i \in S_{\mathrm{big}} \end{cases}$$
solves $\widetilde{\mathcal{E}}_{\mathrm{fin}}$ and agrees with $Y$ identically on $[0, x]$ for every $i \in I_{\mathrm{fin}}$.

**(c) $J_{\min}$ Hole-Punching:** Suppose $S_{\mathrm{big}} \neq \emptyset$ and $b_{\min} := \min_{j \in S_{\mathrm{big}}} b_j > 2 L + 5$. Let $J_{\min} := \{j \in S_{\mathrm{big}} : b_j = b_{\min}\} \neq \emptyset$ and set $p^* := L + 2$ (so $2 \le p^* \le b_{\min} - L - 4$). Then **both** assignments
$$Y^{\mathrm{full}}_i := \begin{cases} Y_i & i \in S_{\mathrm{small}}, \\ [0, b_i] & i \in S_{\mathrm{big}}, \end{cases} \qquad Y^{\mathrm{punch}}_i := \begin{cases} Y_i & i \in S_{\mathrm{small}}, \\ [0, b_i] \setminus \{p^*\} & i \in J_{\min}, \\ [0, b_i] & i \in S_{\mathrm{big}} \setminus J_{\min} \end{cases}$$
solve $\widetilde{\mathcal{E}}_{\mathrm{fin}}$, and $Y^{\mathrm{full}} \neq Y^{\mathrm{punch}}$.

*Proof.*
- **(a):** For $Y_a = \tilde{C}$, $b_a = \mathrm{diam}(C) \le D_0 \le L < b_j$ ($j \in S_{\mathrm{big}}$), so $a \in S_{\mathrm{small}}$. For $Y_a = Y_b + Y_c$, $b_a = b_b + b_c$: if $a \in S_{\mathrm{small}}$ then $b_b, b_c \le b_a \le d^* \le L$, so $b, c \in S_{\mathrm{small}}$; if $a \in S_{\mathrm{big}}$ then $b_b + b_c = b_a > L \ge 2 d^*$, so $\{b, c\} \cap S_{\mathrm{big}} \neq \emptyset$. For any equation $Y_a = Y_b + Y_c$ with $a \in S_{\mathrm{big}}$, at least one of $b, c$ (say $b$) lies in $S_{\mathrm{big}}$:
  - If $c \in S_{\mathrm{big}}$ too, $[0, b'_b] + [0, b'_c] = [0, b'_b + b'_c] = [0, b'_a]$.
  - If $c \in S_{\mathrm{small}}$, then $0, b_c \in Y_c$ with $b_c \le d^* \le L \le b'_b$. For any $z \in [0, b'_b + b_c]$: if $z \le b'_b$, write $z = z + 0$; if $z > b'_b$, write $z = (z - b_c) + b_c$ where $0 \le b'_b - b_c < z - b_c \le b'_b$. Hence $[0, b'_b] + Y_c = [0, b'_b + b_c] = [0, b'_a]$.
- **(b):** Every equation touching only $S_{\mathrm{small}}$ is untouched. Take $Y_a = Y_b + Y_c$ with $a \in S_{\mathrm{big}}$ (so at least one of $b, c$ lies in $S_{\mathrm{big}}$). Since $Y'_i \cap [0, x] = Y_i \cap [0, x]$ for all $i$ and all elements are nonnegative, $(Y'_b + Y'_c) \cap [0, x] = (Y_b + Y_c) \cap [0, x] = Y_a \cap [0, x] = Y'_a \cap [0, x]$. For $z \in [x + 1, b'_a]$ ($b'_a = b'_b + b'_c$):
  - If $b, c \in S_{\mathrm{big}}$: $[x + 1, b'_b] + \{0\} = [x + 1, b'_b]$ and $[x + 1, b'_b] + [x + 1, b'_c] = [2x + 2, b'_b + b'_c]$. Since $b'_b \ge 2x + 6 > 2x + 2$, these two intervals overlap and cover all of $[x + 1, b'_a]$.
  - If $b \in S_{\mathrm{big}}$ and $c \in S_{\mathrm{small}}$: $[x + 1, b'_b] + \{0\} = [x + 1, b'_b]$, and if $z > b'_b$ then $z - b_c \in [b'_b - b_c + 1, b'_b] \subseteq [x + 1, b'_b]$ because $b'_b - b_c \ge 2(L + x) + 6 - L = L + 2x + 6 > x$. Hence $z = (z - b_c) + b_c \in Y'_b + Y_c$.
  Thus $Y'_b + Y'_c = (Y_a \cap [0, x]) \cup [x + 1, b'_a] = Y'_a$.
- **(c):** $Y^{\mathrm{full}}$ solves $\widetilde{\mathcal{E}}_{\mathrm{fin}}$ by (a). For $Y^{\mathrm{punch}}$, check every equation $Y_a = Y_b + Y_c$ with $a \in S_{\mathrm{big}}$:
  - **Case 1 ($a \in J_{\min}$, so $b_a = b_{\min}$):** Since $b_b + b_c = b_{\min}$ and at least one of $b, c$ (say $b$) is in $S_{\mathrm{big}}$, we have $b_b \ge b_{\min}$, which forces $b_b = b_{\min}$ ($b \in J_{\min}$) and $b_c = 0$ (so $c \in S_{\mathrm{small}}$ and $Y_c = \{0\}$). Hence $Y_b^{\mathrm{punch}} + Y_c^{\mathrm{punch}} = ([0, b_{\min}] \setminus \{p^*\}) + \{0\} = Y_a^{\mathrm{punch}}$.
  - **Case 2 ($a \in S_{\mathrm{big}} \setminus J_{\min}$, so $b_a > b_{\min}$ and $Y_a^{\mathrm{punch}} = [0, b_a]$):**
    - If $b, c \in S_{\mathrm{big}}$: check $([0, b_b] \setminus \{p^*\}) + ([0, b_c] \setminus \{p^*\}) = [0, b_b + b_c]$ (if either isn't punched, the sum is even larger). For $z = p^*$: since $p^* = L + 2 \ge 2$, $1$ and $p^* - 1$ both lie in $[1, p^* - 1] \subseteq [0, b_i] \setminus \{p^*\}$, so $p^* = 1 + (p^* - 1)$. For $z \in [0, b_b] \setminus \{p^*\}$: $z = z + 0$. For $z > b_b$: if $z - b_b \neq p^*$, write $z = b_b + (z - b_b)$; if $z - b_b = p^*$, write $z = (b_b - 1) + (p^* + 1)$ (both avoid $p^*$ since $p^* < b_b - 1$ and $p^* + 1 < b_c$).
    - If $b \in J_{\min}$ and $c \in S_{\mathrm{small}}$: then $1 \le b_c = b_a - b_{\min} \le d^* \le L$, and $0, b_c \in Y_c$. Check $([0, b_{\min}] \setminus \{p^*\}) + Y_c = [0, b_{\min} + b_c]$:
      - $z \in [0, b_{\min}] \setminus \{p^*\}$: $z = z + 0$;
      - $z = p^*$: $p^* - b_c \in [2, L + 1] \subseteq [0, b_{\min}] \setminus \{p^*\}$, so $p^* = (p^* - b_c) + b_c$;
      - $z \in [b_{\min} + 1, b_{\min} + b_c]$: $z - b_c \in [b_{\min} - L + 1, b_{\min}]$, and $b_{\min} - L + 1 > L + 6 > p^*$, so $z - b_c \in [0, b_{\min}] \setminus \{p^*\}$, giving $z = (z - b_c) + b_c$.
    - If $b \in S_{\mathrm{big}} \setminus J_{\min}$ and $c \in S_{\mathrm{small}}$: $[0, b_b] + Y_c = [0, b_a]$ as in (a).
  Since $J_{\min} \neq \emptyset$ and $p^* \in [0, b_{\min}]$, $Y^{\mathrm{full}} \neq Y^{\mathrm{punch}}$. $\blacksquare$

---

## Section 2: Finite Track-16 Encoding and Parsimonious Unary-Constant Reduction

To prove all lower bounds with **strictly unary** finite constants, we replace the infinite periodic constants in Jeż–Okhotin's Track-16 encoding (*STACS 2009* §§3–5) by a **finite bounded Track-16 encoding** over an exponentially large modulus $Q = p_1 p_2 \cdots p_r$ forced via the Chinese Remainder Theorem and repeated doubling.

### 2.1 Track Notation and Doubling Builder for Arithmetic Progressions

For $t \in \{0, 1, \dots, 15\}$ and $S \subseteq \mathbb{N}$, define $\tau_t(S) := \{16 x + t : x \in S\}$ and $\tau_T(S) := \bigcup_{t \in T} \tau_t(S)$. Conversely, for $A \subseteq \mathbb{N}$ and $t \in \{0, \dots, 15\}$, define $\mathrm{track}_t(A) := \{x \in \mathbb{N} : 16 x + t \in A\}$.

For any positive integer modulus $Q \ge 4$ and any subset $S \subseteq [0, Q - 2]$, define the **finite Track-16 encoding**:
$$\sigma_Q(S) \;:=\; \{0,\; 16 Q\} \;\cup\; \tau_{\{6, 8, 9, 12\}}\bigl([0, Q - 1]\bigr) \;\cup\; \tau_{13}(S).$$
Observe immediately that $\sigma_Q$ is an **exact order-embedding**:
$$\sigma_Q(S_1) \subseteq \sigma_Q(S_2) \iff S_1 \subseteq S_2.$$

**Lemma 2.1 (Unary Repeated-Doubling Builder):** For any positive integers $a, M \ge 1$, the arithmetic progression $a \cdot [0, M] := \{0, a, 2a, \dots, M a\}$ is the **unique** solution of $O(\log M)$ equations using only the $2$-element constant $\{0, a\}$ (unary size $O(a)$).

*Proof.* Write the binary expansion of $M$ via prefixes $m_0 = 1, m_1, \dots, m_\ell = M$ where $m_{j+1} \in \{2 m_j,\; 2 m_j + 1\}$. Introduce variables $T_0, \dots, T_\ell$ with $T_0 = \{0, a\}$ and:
- $T_{j+1} = T_j + T_j$ if $m_{j+1} = 2 m_j$ (since $[0, m] + [0, m] = [0, 2m]$),
- $T_{j+1} = T_j + T_j + \{0, a\}$ if $m_{j+1} = 2 m_j + 1$ (since $[0, 2m] + \{0, 1\} = [0, 2m + 1]$).
By induction, $T_j = a \cdot [0, m_j]$ uniquely, so $T_\ell = a \cdot [0, M]$. $\blacksquare$

### 2.2 Forcing $E_0, F_0, F_1, F_2, F_3, C_0, C_1$ and Exact Operations $\cup, +$

Let $3 = p_1 < p_2 < \dots < p_r$ be the first $r$ odd primes ($r \ge 2$), and let $Q := \prod_{i=1}^r p_i \ge 15$. Using Lemma 2.1, build uniquely the finite progressions $\tau_0([0, Q - k])$ ($k \in \{1, 2, 3, 4\}$; using constant $\{0, 16\}$) and $\tau_0(p_i [0, Q/p_i - 1])$, $\tau_0(p_i [0, 2Q/p_i - 2])$ ($i = 1, \dots, r$; using constant $\{0, 16 p_i\}$). Define the finite constants
$$D_{p_i} := \{0, 16 p_i\} \cup \tau_{\{6, 8, 9, 12\}}([0, p_i - 1]), \qquad D_8 := \{0, 6, 8, 9, 12, 14, 16, 17, 20, 24\}.$$
Note $\max(D_{p_i}) = 16 p_i$, $|D_{p_i}| = 4 p_i + 2$, and $\max(D_8) = 24$.

**Lemma 2.2 (Unique Specification of $E_0 = \sigma_Q(\emptyset)$):** A subset $E_0 \subseteq \mathbb{N}$ satisfies the $r + 1$ equations
$$E_0 + \tau_0\bigl(p_i [0, Q/p_i - 1]\bigr) = D_{p_i} + \tau_0\bigl(p_i [0, 2Q/p_i - 2]\bigr) \qquad (i = 1, \dots, r), \tag{2.1}$$
$$E_0 + \{0, 8\} = \tau_0([0, Q - 1]) + D_8 \tag{2.2}$$
if and only if $E_0 = \sigma_Q(\emptyset)$.

*Proof.*
- **($\Leftarrow$):** For $E_0 = \sigma_Q(\emptyset)$: on track $0$, $\{0, Q\} + p_i [0, Q/p_i - 1] = p_i [0, 2Q/p_i - 1] = \{0, p_i\} + p_i [0, 2Q/p_i - 2]$; on each track $t \in \{6, 8, 9, 12\}$, $[0, Q - 1] + p_i [0, Q/p_i - 1] = [0, 2Q - p_i - 1] = [0, p_i - 1] + p_i [0, 2Q/p_i - 2]$; all other tracks are empty. Hence (2.1) holds. For (2.2): $\{0, 16Q\} + \{0, 8\} = \{0, 8, 16Q, 16Q + 8\}$ and $\tau_{\{6, 8, 9, 12\}}([0, Q-1]) + \{0, 8\} = \tau_{\{6, 8, 9, 12, 14\}}([0, Q-1]) \cup \tau_{\{0, 1, 4\}}([1, Q])$, whose union is $\tau_0([0, Q-1]) + \{0, 6, 8, 9, 12, 14, 16, 17, 20, 24\}$.
- **($\Rightarrow$):** By (2.1) for $i = 1$, since the RHS is finite and nonempty and $0 \in \tau_0(p_1 [0, Q/p_1 - 1])$, $E_0$ is nonempty and finite with $\min(E_0) = 0$, $\max(E_0) = 16(2Q - p_1) - 16(Q - p_1) = 16 Q$, and every element of $E_0$ has residue $\pmod{16}$ in $\{0, 6, 8, 9, 12\}$. Thus $S_0 := \mathrm{track}_0(E_0) \subseteq [0, Q]$ contains $0$ and $Q$, and $S_t := \mathrm{track}_t(E_0) \subseteq [0, Q - 1]$ for $t \in \{6, 8, 9, 12\}$. For every $i \in \{1, \dots, r\}$, track $0$ of (2.1) is $S_0 + p_i [0, Q/p_i - 1] = p_i [0, 2Q/p_i - 1]$; since $0 \in p_i [0, Q/p_i - 1]$, every $x \in S_0$ is divisible by $p_i$. Since $p_1, \dots, p_r$ are pairwise distinct primes, $Q \mid x$ for all $x \in S_0$, forcing $S_0 = \{0, Q\}$. Now inspect (2.2) track by track (where only $0, 6, 8, 9, 12$ may appear in $E_0$):
  - Track $6$: only $(6, 0)$ lands here, so $S_6 = \mathrm{track}_6(\text{RHS}) = [0, Q - 1]$.
  - Track $9$: only $(9, 0)$ lands here, so $S_9 = [0, Q - 1]$.
  - Track $12$: only $(12, 0)$ lands here, so $S_{12} = [0, Q - 1]$.
  - Track $8$: only $(0, 8)$ and $(8, 0)$ land here, giving $\{0, Q\} \cup S_8 = [0, Q]$, so $[1, Q - 1] \subseteq S_8$.
  - Track $0$: only $(0, 0)$ and $(8, 8)$ (carry $+1$) land here, giving $\{0, Q\} \cup (S_8 + 1) = [0, Q]$, forcing $1 \in S_8 + 1$ and hence $0 \in S_8$. Thus $S_8 = [0, Q - 1]$.
  Hence $E_0 = \sigma_Q(\emptyset)$. $\blacksquare$

**Lemma 2.3 (Validity and Interval Constants $F_0, F_1, F_2, F_3$):**
1. A subset $X \subseteq \mathbb{N}$ satisfies
   $$X + \{0, 4, 11\} = E_0 + \{0, 4, 11\} \tag{2.3}$$
   if and only if $X = \sigma_Q(S)$ for some $S \subseteq [0, Q - 2]$.
2. Subject to validity (2.3), the sets $F_0 := \sigma_Q([0, Q - 2])$, $F_1 := \sigma_Q([1, Q - 2])$, $F_2 := \sigma_Q([0, Q - 3])$, $F_3 := \sigma_Q([2, Q - 2])$ are **uniquely** specified by:
   $$\begin{aligned}
   F_0 + \{0, 8\} &= \tau_0([0, Q - 2]) + \bigl((D_8 + \{0, 16\}) \cup \{13, 21\}\bigr), \\
   F_1 + \{0, 8\} &= \tau_0([0, Q - 3]) + \bigl((D_8 + \{0, 16, 32\}) \cup \{29, 37\}\bigr), \\
   F_2 + \{0, 8\} &= \tau_0([0, Q - 3]) + \bigl((D_8 + \{0, 16, 32\}) \cup \{13, 21\}\bigr), \\
   F_3 + \{0, 8\} &= \tau_0([0, Q - 4]) + \bigl((D_8 + \{0, 16, 32, 48\}) \cup \{45, 53\}\bigr).
   \end{aligned}$$

*Proof.*
1. Let $R := \{0, 6, 8, 9, 12\}$. The residues $\pmod{16}$ present in $E_0 + \{0, 4, 11\}$ are $R + \{0, 4, 11\} = \mathbb{Z}_{16} \setminus \{2, 5, 14, 15\}$. For $X$ to satisfy (2.3), $X$ must be nonempty and finite with $\min X = 0$ and $\max X = 16 Q$, and every residue $r \in \mathbb{Z}_{16}$ present in $X$ must satisfy $r + \{0, 4, 11\} \subseteq \mathbb{Z}_{16} \setminus \{2, 5, 14, 15\}$, which excludes $\{1, 2, 3, 4, 5, 7, 10, 11, 14, 15\}$ and leaves precisely $r \in R \cup \{13\}$. Let $X_r := \mathrm{track}_r(X)$ ($X_r \subseteq [0, Q - 1]$ for $r > 0$). Inspecting tracks of (2.3) with unique $(r, c) \in (R \cup \{13\}) \times \{0, 4, 11\}$ preimages:
   - Track $11$: only $(0, 11) \implies X_0 = \{0, Q\}$.
   - Track $6$: only $(6, 0) \implies X_6 = [0, Q - 1]$.
   - Track $3$: only $(8, 11)$ (carry $+1$) $\implies X_8 + 1 = [1, Q] \implies X_8 = [0, Q - 1]$.
   - Track $9$: only $(9, 0) \implies X_9 = [0, Q - 1]$.
   - Track $7$: only $(12, 11)$ (carry $+1$) $\implies X_{12} + 1 = [1, Q] \implies X_{12} = [0, Q - 1]$.
   Finally, the three shifts of track $13$ land on: track $13$ via $(13, 0)$ (absorbed by $(9, 4) \mapsto [0, Q - 1]$), track $1$ via $(13, 4)$ with carry $+1$ (absorbed by $(6, 11) \mapsto [1, Q]$), and track $8$ via $(13, 11)$ with carry $+1$ (giving $X_8 \cup (X_{13} + 1) = [0, Q - 1] \iff X_{13} + 1 \subseteq [0, Q - 1] \iff X_{13} \subseteq [0, Q - 2]$). Thus (2.3) holds iff $X = \sigma_Q(S)$ for $S = X_{13} \subseteq [0, Q - 2]$.
2. For any valid $X = \sigma_Q(S)$, track $13$ of $X + \{0, 8\}$ receives contributions **only** from $(13, 0)$ (as no pair in $R \times \{0, 8\}$ sums to $13 \pmod{16}$), so $\mathrm{track}_{13}(X + \{0, 8\}) = S$, while all non-$\{5, 13\}$ tracks match $E_0 + \{0, 8\} = \tau_0([0, Q - 1]) + D_8 = \tau_0([0, Q - 1 - k]) + (D_8 + 16[0, k])$ and track $5$ receives only $(13, 8)$ (carry $+1$), giving $S + 1$. Since $\tau_{13}([a, b]) + \{0, 8\} = \tau_0([0, b - a]) + \{16 a + 13, 16 a + 21\}$, each equation uniquely forces $S$ to the stated interval. $\blacksquare$

**Lemma 2.4 (Exact Union, Constants $C_0, C_1$, and Exact Addition):** Let $Q \ge 4$, and let $Y, Z, W \subseteq [0, Q - 2]$ be arbitrary subsets (possibly empty).
1. **Union:**
   $$\sigma_Q(Y) + \sigma_Q(Z) + \{0, 2\} = \sigma_Q(W) + E_0 + \{0, 2\} \quad \Longleftrightarrow \quad Y \cup Z = W. \tag{2.4}$$
2. **Singleton constant $C_0 = \sigma_Q(\{0\})$:** Subject to validity (2.3), $C_0 = \sigma_Q(\{0\})$ is uniquely specified by
   $$C_0 + F_1 + \{0, 2\} = F_0 + E_0 + \{0, 2\} \qquad \text{and} \qquad C_0 + F_0 + \{0, 1, 14\} = F_0 + E_0 + \{0, 1, 14\}. \tag{2.5}$$
3. **Addition:**
   $$\sigma_Q(Y) + \sigma_Q(Z) + \{0, 1\} = \sigma_Q(W) + C_0 + \{0, 1\} \quad \Longleftrightarrow \quad Y + Z = W. \tag{2.6}$$
4. **Singleton constant $C_1 = \sigma_Q(\{1\})$:** Subject to validity (2.3), $C_1 = \sigma_Q(\{1\})$ is uniquely specified by
   $$C_1 + F_3 + \{0, 2\} = F_1 + E_0 + \{0, 2\} \qquad \text{and} \qquad C_1 + F_2 + \{0, 1\} = F_1 + C_0 + \{0, 1\}. \tag{2.7}$$

*Proof.* Let $R := \{0, 6, 8, 9, 12\}$. Note that in $\sigma_Q(A) + \sigma_Q(B) + K$, a triple $(r_1, r_2, c)$ contributes $\mathrm{track}_{r_1}(\sigma_Q(A)) + \mathrm{track}_{r_2}(\sigma_Q(B)) + \lfloor (r_1 + r_2 + c)/16 \rfloor$ to track $(r_1 + r_2 + c) \bmod 16$. Since $Y, Z \subseteq [0, Q - 2]$, $Y + Z \subseteq [0, 2Q - 4]$, $Y + \{0, Q\} \subseteq [0, 2Q - 2]$, and $Y + [0, Q - 1] \subseteq [0, 2Q - 3]$.
1. **Union (2.4):** Check track $13$ of $\sigma_Q(Y) + \sigma_Q(Z) + \{0, 2\}$: over $(R \cup \{13\})^2 \times \{0, 2\}$, no pair in $(R \cup \{13\})^2$ sums to $11 \pmod{16}$ (for $c = 2$), and the only pairs summing to $13 \pmod{16}$ (for $c = 0$) are $(0, 13)$ and $(13, 0)$. Hence
   $$\mathrm{track}_{13}\bigl(\sigma_Q(Y) + \sigma_Q(Z) + \{0, 2\}\bigr) = (Y \cup Z) \cup \bigl(Q + (Y \cup Z)\bigr),$$
   which uniquely determines $Y \cup Z \subseteq [0, Q - 2]$ since $[0, Q - 2]$ and $[Q, 2Q - 2]$ are disjoint. Every other triple involving $13$ is absorbed into $E_0 + E_0 + \{0, 2\}$:
   - $(13, 13, 0) = 16 + 10$ ($[1, 2Q-3]$) $\subseteq (0, 8, 2) = 10$ ($[0, 2Q-1]$);
   - $(13, 13, 2) = 16 + 12$ ($[1, 2Q-3]$) $\subseteq (0, 12, 0) = 12$ ($[0, 2Q-1]$);
   - $(13, 0, 2) = 15$ ($[0, 2Q-2]$) $\subseteq (6, 9, 0) = 15$ ($[0, 2Q-2]$);
   - $(13, 6, 0) = 16 + 3$ ($[1, 2Q-2]$) $\subseteq (9, 8, 2) = 16 + 3$ ($[1, 2Q-1]$);
   - $(13, 6, 2) = (13, 8, 0) = 16 + 5$ ($[1, 2Q-2]$) $\subseteq (12, 9, 0) = 16 + 5$ ($[1, 2Q-1]$);
   - $(13, 8, 2) = 16 + 7$ ($[1, 2Q-2]$) $\subseteq (12, 9, 2) = 16 + 7$ ($[1, 2Q-1]$);
   - $(13, 9, 0) = 16 + 6$ ($[1, 2Q-2]$) $\subseteq (12, 8, 2) = 16 + 6$ ($[1, 2Q-1]$);
   - $(13, 9, 2) = 16 + 8$ ($[1, 2Q-2]$) $\subseteq (12, 12, 0) = 16 + 8$ ($[1, 2Q-1]$);
   - $(13, 12, 0) = 16 + 9$ ($[1, 2Q-2]$) $\subseteq (0, 9, 0) = 9$ ($[0, 2Q-1]$);
   - $(13, 12, 2) = 16 + 11$ ($[1, 2Q-2]$) $\subseteq (0, 9, 2) = 11$ ($[0, 2Q-1]$).
   Thus all 15 tracks $\neq 13$ are independent of $Y, Z \subseteq [0, Q - 2]$, proving (2.4).
2. **Addition (2.6) assuming $C_0 = \sigma_Q(\{0\})$:** Check track $11$ of $\sigma_Q(Y) + \sigma_Q(Z) + \{0, 1\}$: over $(R \cup \{13\})^2 \times \{0, 1\}$, no pair in $(R \cup \{13\})^2$ sums to $11 \pmod{16}$ (for $c = 0$), and the **only** pair summing to $10 \pmod{16}$ (for $c = 1$) is $(13, 13)$ ($13 + 13 + 1 = 16 + 11$). Hence $\mathrm{track}_{11}(\sigma_Q(Y) + \sigma_Q(Z) + \{0, 1\}) = (Y + Z) + 1$, while $\mathrm{track}_{11}(\sigma_Q(W) + C_0 + \{0, 1\}) = (W + \{0\}) + 1 = W + 1$. Every other triple involving $13$ is absorbed into $E_0 + E_0 + \{0, 1\}$:
   - $(13, 13, 0) = 16 + 10$ ($[1, 2Q-3]$) $\subseteq (0, 9, 1) = 10$ ($[0, 2Q-1]$);
   - $(13, 0, 0) = 13$ ($[0, 2Q-2]$) $\subseteq (0, 12, 1) = 13$ ($[0, 2Q-1]$);
   - $(13, 0, 1) = 14$ ($[0, 2Q-2]$) $\subseteq (6, 8, 0) = 14$ ($[0, 2Q-2]$);
   - $(13, 6, 0) = 16 + 3$ ($[1, 2Q-2]$) $\subseteq (12, 6, 1) = 16 + 3$ ($[1, 2Q-1]$);
   - $(13, 6, 1) = 16 + 4$ ($[1, 2Q-2]$) $\subseteq (12, 8, 0) = 16 + 4$ ($[1, 2Q-1]$);
   - $(13, 8, 0) = 16 + 5$ ($[1, 2Q-2]$) $\subseteq (12, 8, 1) = 16 + 5$ ($[1, 2Q-1]$);
   - $(13, 8, 1) = (13, 9, 0) = 16 + 6$ ($[1, 2Q-2]$) $\subseteq (12, 9, 1) = 16 + 6$ ($[1, 2Q-1]$);
   - $(13, 9, 1) = 16 + 7$ ($[1, 2Q-2]$) $\subseteq (0, 6, 1) = 7$ ($[0, 2Q-1]$);
   - $(13, 12, 0) = 16 + 9$ ($[1, 2Q-2]$) $\subseteq (0, 9, 0) = 9$ ($[0, 2Q-1]$);
   - $(13, 12, 1) = 16 + 10$ ($[1, 2Q-2]$) $\subseteq (0, 9, 1) = 10$ ($[0, 2Q-1]$).
   Thus all 15 tracks $\neq 11$ are independent of $Y, Z \subseteq [0, Q - 2]$, proving (2.6).
3. **Constant $C_0 = \sigma_Q(\{0\})$ (2.5):** Write $C_0 = \sigma_Q(S)$ ($S \subseteq [0, Q - 2]$). By (2.4), the first equation forces $S \cup [1, Q - 2] = [0, Q - 2]$, so $0 \in S$. For the second equation, check track $11$ of $\sigma_Q(S) + F_0 + \{0, 1, 14\}$: the only triples in $(R \cup \{13\})^2 \times \{0, 1, 14\}$ hitting track $11$ are $(13, 13, 1)$ (giving $(S + [0, Q - 2]) + 1$) and $(13, 0, 14), (0, 13, 14)$ ($13 + 0 + 14 = 16 + 11$). On the RHS $F_0 + E_0 + \{0, 1, 14\}$, track $13$ of $E_0$ is empty, so track $11$ of the RHS is precisely $([0, Q - 2] + \{0, Q\}) + 1 = [1, Q - 1] \cup [Q + 1, 2Q - 1]$, which **omits $Q$**. If $S$ contained any $x \in [1, Q - 2]$, then $Q - 1 - x \in [1, Q - 2] \subseteq [0, Q - 2]$, putting $x + (Q - 1 - x) + 1 = Q$ into track $11$ of the LHS, contradiction. Thus $S = \{0\}$. Conversely, when $S = \{0\}$, $\sigma_Q(\{0\}) = E_0 \cup \{13\}$, so we only need $\{13\} + F_0 + \{0, 1, 14\} \subseteq E_0 + F_0 + \{0, 1, 14\}$. For $c \in \{0, 1\}$ every term except $(13, 13, 1) \mapsto [1, Q - 1]$ (which lies in track $11$ of RHS) is already absorbed into $E_0 + E_0 + \{0, 1\}$ by (2) above; for $c = 14$, every $(13, r, 14)$ ($r \in R \cup \{13\}$) is absorbed into $F_0 + E_0 + \{0, 1, 14\}$:
   - $(13, 0, 14) = 16 + 11$ ($\{1, Q + 1\}$) $\subseteq$ track $11$ of RHS ($[1, Q-1] \cup [Q+1, 2Q-1]$);
   - $(13, 6, 14) = 32 + 1$ ($[2, Q + 1]$) $\subseteq (9, 8, 0) = 16 + 1$ ($[1, 2Q - 1]$);
   - $(13, 8, 14) = 32 + 3$ ($[2, Q + 1]$) $\subseteq (9, 9, 1) = 16 + 3$ ($[1, 2Q - 1]$);
   - $(13, 9, 14) = 32 + 4$ ($[2, Q + 1]$) $\subseteq (12, 8, 0) = 16 + 4$ ($[1, 2Q - 1]$);
   - $(13, 12, 14) = 32 + 7$ ($[2, Q + 1]$) $\subseteq (9, 0, 14) = 16 + 7$ ($[1, 2Q]$);
   - $(13, 13, 14) = 32 + 8$ ($[2, Q]$) $\subseteq (12, 12, 0) = 16 + 8$ ($[1, 2Q - 1]$).
   Hence $C_0 = \sigma_Q(\{0\})$ uniquely satisfies (2.5).
4. **Constant $C_1 = \sigma_Q(\{1\})$ (2.7):** Write $C_1 = \sigma_Q(S)$. By (2.4) and (2.6), (2.7) is equivalent to $S \cup [2, Q - 2] = [1, Q - 2]$ (forcing $1 \in S$ and $0 \notin S$) and $S + [0, Q - 3] = [1, Q - 2]$ (forcing $\max(S) = 1$), hence $S = \{1\}$ uniquely. $\blacksquare$

### 2.3 Exact Complementation, Reversal, Mask Intersection, and Parsimonious Tiling Reduction

Inside Track-16 (writing $A \cup B$, $A + B$, and $A \subseteq B \iff A \cup B = B$ for the encoded operations of Lemma 2.4), let $K := 2^{2n}$ and choose $r := 2n + 3$ so $Q = \prod_{i=1}^r p_i \ge 3^{2n+3} > 4 K + 4$ (with $p_r = O(n \log n)$ strictly unary). From $C_0 = \sigma_Q(\{0\})$ and $C_1 = \sigma_Q(\{1\})$, build in $O(n)$ encoded equations:
- Powers of $2$: $\{2^0\} = \{1\}$, $\{2^{j+1}\} = \{2^j\} + \{2^j\}$ ($0 \le j < 2n$).
- Intervals: $I_0 = \{0\}$, $I_{j+1} = I_j \cup (I_j + \{2^j\}) = [0, 2^{j+1} - 1]$ ($0 \le j < 2n$), giving $I_{2n} = [0, K - 1]$ and $\{K - 1\} = \{2^0\} + \{2^1\} + \dots + \{2^{2n-1}\}$.
- Punctured sum universe $U_{\neq K - 1} := [0, K - 2] \cup [K, 2K - 2]$: build $[0, 2^m - 2] = \bigcup_{j=0}^{m-1} (I_j + \{2^m - 2^{j+1}\})$ in $O(m)$ steps (for $m = n$ and $m = 2n$), then $U_{\neq K - 1} = [0, K - 2] \cup ([0, K - 2] + \{K\})$. Note $2K - 2 < Q - 2$.
- Grid masks on $[0, 2^n - 1]^2$ via $p(x, y) := y \cdot 2^n + x \in [0, K - 1]$: build $2^n \cdot [0, 2^n - 1]$ and $2^n \cdot [0, 2^n - 2]$ via $n$ doublings from $\{0\} \cup \{2^n\}$, then
  $$M_{\mathrm{notR}} := [0, 2^n - 2] + 2^n [0, 2^n - 1], \qquad \overline{M}_{\mathrm{notR}} := \{2^n - 1\} + 2^n [0, 2^n - 1],$$
  $$M_{\mathrm{notT}} := [0, 2^n - 1] + 2^n [0, 2^n - 2], \qquad \overline{M}_{\mathrm{notT}} := [0, 2^n - 1] + \{K - 2^n\}.$$

**Lemma 2.5 (Exact Complementation, Reversal, and Mask Intersection):**
1. For subsets $B, \overline{B}, R, \overline{R} \subseteq [0, K - 1]$, the four equations
   $$B \cup \overline{B} = [0, K - 1], \quad R \cup \overline{R} = [0, K - 1], \quad B + \overline{R} \subseteq U_{\neq K - 1}, \quad \overline{B} + R \subseteq U_{\neq K - 1}$$
   hold if and only if $\overline{B} = [0, K - 1] \setminus B$, $R = \mathrm{rev}_K(B) := \{K - 1 - i : i \in B\}$, and $\overline{R} = \mathrm{rev}_K(\overline{B})$.
2. For any fixed partition $[0, K - 1] = M \sqcup \overline{M}$ and any $X, Y \subseteq [0, K - 1]$, the two equations $Y \subseteq M$ and $Y \cup \overline{M} = X \cup \overline{M}$ hold if and only if $Y = X \cap M$ (unique and monotone in $X$).

*Proof.*
1. For any $i \in [0, K - 1]$, let $j := K - 1 - i$. The condition $K - 1 \notin B + \overline{R}$ says $i \in B \implies j \notin \overline{R}$, which with $R \cup \overline{R} = [0, K - 1]$ implies $j \in R$. Similarly $K - 1 \notin \overline{B} + R$ with $B \cup \overline{B} = [0, K - 1]$ says $j \in R \implies i \notin \overline{B} \implies i \in B$. Thus $i \in B \iff j \in R$, and $i \in B \implies j \notin \overline{R}$ while $i \notin B \implies i \in \overline{B} \implies j \notin R \implies j \in \overline{R}$, so $\overline{R} = [0, K - 1] \setminus R$ and symmetrically $\overline{B} = [0, K - 1] \setminus B$. The converse is immediate.
2. $Y \subseteq M$ gives $Y \cap \overline{M} = \emptyset$, and intersecting $Y \cup \overline{M} = X \cup \overline{M}$ with $M$ gives $Y = X \cap M$. $\blacksquare$

**Theorem 2.6 (Parsimonious Unary-Constant Domino Tiling Reduction):** Given an instance $\mathcal{T} = (1^n, \Sigma, H, V, a_{\mathrm{init}}, a_{\mathrm{acc}})$ of $2^n \times 2^n$ Domino Tiling ($|\Sigma| = t$), one can construct in deterministic polynomial time a system $\mathcal{E}(\mathcal{T})$ of $O(n^2 \log n + t^2)$ addition-only equations using strictly unary finite constants ($\max C \le \max(72, 16 p_{2n+3}) = O(n \log n)$) such that:
1. Every solution of $\mathcal{E}(\mathcal{T})$ is finite.
2. Solutions of $\mathcal{E}(\mathcal{T})$ are in **exact $1$-to-$1$ bijection** with valid tilings of $[0, 2^n - 1]^2$ by $\mathcal{T}$.
3. Any two distinct solutions of $\mathcal{E}(\mathcal{T})$ are **componentwise incomparable** under $\subseteq$.

*Proof.* Include all setup equations for $E_0, F_0, \dots, F_3, C_0, C_1, [0, K-1], U_{\neq K-1}$, and the grid masks (all uniquely forced finite sets). For each tile $a \in \Sigma$, introduce valid Track-16 variables $X_a, \overline{X}_a, R_a, \overline{R}_a, Y_a^{\mathrm{notR}}, Y_a^{\mathrm{notT}}$ with $X_a, \overline{X}_a, R_a, \overline{R}_a \subseteq [0, K - 1]$, enforcing Lemma 2.5(1) on $(X_a, \overline{X}_a, R_a, \overline{R}_a)$ and Lemma 2.5(2) for $Y_a^{\mathrm{notR}} = X_a \cap M_{\mathrm{notR}}$ and $Y_a^{\mathrm{notT}} = X_a \cap M_{\mathrm{notT}}$. Enforce:
- **Exact partition:** $\bigcup_{a \in \Sigma} X_a = [0, K - 1]$ and $X_a + R_b \subseteq U_{\neq K - 1}$ for all $a < b$ ($K - 1 \notin X_a + \mathrm{rev}_K(X_b) \iff X_a \cap X_b = \emptyset$).
- **Boundaries:** $\{0\} \subseteq X_{a_{\mathrm{init}}}$ and $\{K - 1\} \subseteq X_{a_{\mathrm{acc}}}$.
- **Adjacency:** $(Y_a^{\mathrm{notR}} + \{1\}) + R_b \subseteq U_{\neq K - 1}$ for all $(a, b) \notin H$, and $(Y_a^{\mathrm{notT}} + \{2^n\}) + R_b \subseteq U_{\neq K - 1}$ for all $(a, b) \notin V$. (Notice $p \in Y_a^{\mathrm{notR}}$ and $p + 1 \in X_b \iff (p + 1) + (K - 1 - (p + 1)) = K - 1 \in (Y_a^{\mathrm{notR}} + \{1\}) + R_b$, and similarly for $+ 2^n$; all sums stay in $[0, 2K - 2] \subset [0, Q - 2]$.)

Every variable is uniquely determined by the partition $(X_a)_{a \in \Sigma}$, and every valid Track-16 variable is finite by (2.3). Two distinct tilings disagree at some cell $p$ (so $p \in X_a \setminus X'_a$ and $p \in X'_b \setminus X_b$), making $\sigma_Q(X_a)$ and $\sigma_Q(X'_a)$ (as well as $\sigma_Q(X_b)$ and $\sigma_Q(X'_b)$) incomparable. $\blacksquare$

**Corollary 2.7 (Unary-Constant Hardness for All Five Problems):**
1. **`Existence` is $\mathsf{NEXPTIME}$-hard** (since $2^n \times 2^n$ Domino Tiling is $\mathsf{NEXPTIME}$-complete).
2. **`Finiteness` is $\mathsf{co\text{-}NEXPTIME}$-hard**: add one fresh variable $W$ and the equation $W + \{0\} = W + \{0\}$ to $\mathcal{E}(\mathcal{T})$. If $\mathcal{T}$ has no valid tiling, the system has $0$ (finitely many) solutions; if $\mathcal{T}$ has a valid tiling, $W \subseteq \mathbb{N}$ is unconstrained, yielding $2^{\aleph_0}$ (infinitely many) solutions.
3. **`Uniqueness`, `Least`, and `Greatest` are $\mathsf{US}_{\mathrm{EXP}}$-hard** (hence $\mathsf{co\text{-}NEXPTIME}$-hard): standard Cook–Levin tableau encoding of any $2^{\mathrm{poly}(n)}$-time NTM $M$ is parsimonious into $2^{n^c} \times 2^{n^c}$ Domino Tiling; by Theorem 2.6(2)–(3), all distinct solutions of $\mathcal{E}(\mathcal{T}_M)$ are pairwise incomparable, so $\mathcal{E}(\mathcal{T}_M)$ has a unique solution $\iff$ it has a least solution $\iff$ it has a greatest solution $\iff \#\mathrm{acc}_M(x) = 1$.
4. **`Least` and `Greatest` are $\mathrm{CWA\text{-}CONS}(\text{3-CNF})$-hard** (strictly unary constants): given a 3-CNF formula $\Phi(w_1, \dots, w_n)$, take Track-16 modulus $Q = 15$ (constant!) and represent each $w_i \in \{0, 1\}$ monotonically by a valid variable $W_i \subseteq \{1\}$ ($W_i = \emptyset \leftrightarrow 0$, $W_i = \{1\} \leftrightarrow 1$, enforced by $W_i \cup \{1\} = \{1\}$). Encode each clause **without complement variables** using only monotone $\cup$ and $+$ operations:
   - $(w_a \vee w_b \vee w_c)$: $W_a \cup W_b \cup W_c = \{1\}$;
   - $(\neg w_a \vee w_b \vee w_c)$: $W_a \subseteq W_b \cup W_c$;
   - $(\neg w_a \vee \neg w_b \vee w_c)$: $W_a + W_b \subseteq W_c + \{1\}$ (since $W_a + W_b = \{2\}$ iff $w_a = w_b = 1$, else $\emptyset$);
   - $(\neg w_a \vee \neg w_b \vee \neg w_c)$: $W_a + W_b + W_c = \emptyset$ (similarly for 1- and 2-clauses by repeating literals).
   Every auxiliary variable is uniquely and monotonically determined by $(W_1, \dots, W_n)$, giving an exact order-isomorphism between satisfying assignments of $\Phi$ and solutions of $\mathcal{E}_\Phi$ (all finite). Thus $\Phi$ has a least model $\iff \mathcal{E}_\Phi$ has a least solution, and replacing every literal in $\Phi$ by its negation gives $\Phi$ has a least model $\iff \mathcal{E}_{\Phi'}$ has a greatest solution. $\blacksquare$

---

## Section 3: Exact Upper Bounds for `Existence` (Theorem 1) and `Uniqueness` (Theorem 3)

### Proof of Theorem 1 (`Existence ∈ NEXPTIME`)
By Jeż–Okhotin Lemma 6.1 (p. 587), a normal-form system $\mathcal{E}$ has a solution iff it has a **finite** solution $(X_1, \dots, X_N)$ (with $I_\infty = \emptyset$). Define the threshold sequence $T_0 := 0$ and $T_{t+1} := 6 T_t + 2 D_0 + 2$ ($t = 0, \dots, N - 1$), so $T_N \le 7^N (D_0 + 2) \le 2^{\mathrm{poly}(s)}$.

Suppose $\mathcal{E}$ has a finite solution $(X_i)$ with support $I_{\mathrm{fin}}$ ($|I_{\mathrm{fin}}| = q \le N$), minima $a_i$, diameters $b_i$, and normalized sets $Y_i = X_i - a_i$. By Lemma 1.2(1), $\mathcal{L}_{\min}$ admits a nonnegative solution $a' \in \mathbb{N}^{I_{\mathrm{fin}}}$ with $\|a'\|_\infty \le M_a \le 2^{\mathrm{poly}(s)}$. Sort $0 = b_{\pi(0)} \le b_{\pi(1)} \le \dots \le b_{\pi(q)}$.
- If $b_{\pi(q)} \le T_q \le T_N$, then $(a'_i + Y_i)$ is already a finite solution in $[0, M_a + T_N]^N$.
- Otherwise, let $t \in \{0, \dots, q - 1\}$ be the first index with $b_{\pi(t)} \le T_t$ and $b_{\pi(t+1)} > T_{t+1}$. Set $S_{\mathrm{small}} := \{\pi(1), \dots, \pi(t)\}$ ($d^* \le T_t$, $L = 2 d^* + D_0 \le 2 T_t + D_0$) and $S_{\mathrm{big}} := \{\pi(t+1), \dots, \pi(q)\}$ ($\min_{j \in S_{\mathrm{big}}} b_j > T_{t+1} > L$). Consider the linear Diophantine system on $(b'_j)_{j \in S_{\mathrm{big}}}$ and nonnegative slacks $(s_j)_{j \in S_{\mathrm{big}}}$:
  $$\mathcal{L}_{\mathrm{diam}}(b_{\mathrm{small}}, b'_{\mathrm{big}}) \quad \wedge \quad b'_j - s_j = L \qquad (j \in S_{\mathrm{big}}).$$
  This system has $2 |S_{\mathrm{big}}| \le 2 N$ variables, row Euclidean norm $\le \sqrt{5} < 3$, RHS $\le 2 T_t + D_0 \le 2 T_N + D_0$, and is feasible (witnessed by $b_{\mathrm{big}}$). By Lemma 1.2(1), it has a solution $b'_{\mathrm{big}} \in \mathbb{N}^{S_{\mathrm{big}}}$ with $L \le b'_j \le B_{\mathrm{ex}} := 3^{2N} \cdot 2 N (2 T_N + D_0 + 1) \le 2^{\mathrm{poly}(s)}$. By Lemma 1.3(a), $(a'_i + Y'_i)$ solves $\mathcal{E}$ with all elements in $[0, M_a + B_{\mathrm{ex}}]$.

Hence a nondeterministic $2^{\mathrm{poly}(s)}$-time machine simply guesses $(X_1, \dots, X_N) \in (2^{[0, M_a + B_{\mathrm{ex}}]})^N$ and checks all $M$ equations directly in deterministic time $O(M (M_a + B_{\mathrm{ex}})^2) = 2^{\mathrm{poly}(s)}$. Together with Corollary 2.7(1), `Existence` is **$\mathsf{NEXPTIME}$-complete**. $\blacksquare$

### Proof of Theorem 3 (`Uniqueness ∈ US_{EXP}`)
Define the uniqueness threshold sequence $U_0 := 0$ and $U_{t+1} := 5 U_t + 2 D_0 + 6$ ($t = 0, \dots, N - 1$), so $U_N \le 6^N (D_0 + 6) \le 2^{\mathrm{poly}(s)}$, and set $B_{\mathrm{uniq}} := M_a + U_N \le 2^{\mathrm{poly}(s)}$.

**Claim 3.1 (Unique-Solution Bound):** If $\mathcal{E}$ has a unique solution $X^*$, then $X^*$ is finite and $X^*_i \subseteq [0, B_{\mathrm{uniq}}]$ for all $i \in \{1, \dots, N\}$.

*Proof.* By Jeż–Okhotin Lemma 6.1, if $X^*$ had $I_\infty \neq \emptyset$, replacing $I_\infty \mapsto \emptyset$ would produce a second distinct solution; thus $I_\infty = \emptyset$. If some $i \in I_{\mathrm{fin}}$ had $a_i > M_a$, then by Lemma 1.2(1) the decomposition $a = a^{(0)} + \sum \lambda_t u^{(t)}$ would have some nonzero nonnegative min-ray $u^{(t)} \in \mathbb{N}^{I_{\mathrm{fin}}} \setminus \{0\}$, so $(X^*_i + u^{(t)}_i)$ would be a second distinct finite solution; thus $a_i \le M_a$. Finally, if some $i \in I_{\mathrm{fin}}$ had $b_i > U_N$, sorting diameters yields a gap index $t \in \{0, \dots, q - 1\}$ with $d^* = b_{\pi(t)} \le U_t$ and $b_{\min} = b_{\pi(t+1)} > U_{t+1} = 5 U_t + 2 D_0 + 6 > 2(2 d^* + D_0) + 5 = 2 L + 5$; by Lemma 1.3(c), $Y^{\mathrm{full}} \neq Y^{\mathrm{punch}}$ give **two distinct finite solutions** of $\mathcal{E}$, contradiction. Thus $b_i \le U_N$ and $X^*_i \subseteq [0, M_a + U_N] = [0, B_{\mathrm{uniq}}]$. $\blacksquare$

**Exact $\mathsf{US}_{\mathrm{EXP}}$ Machine $M_{\mathrm{uniq}}(\mathcal{E})$:** On input $\mathcal{E}$, $M_{\mathrm{uniq}}$ nondeterministically executes one of two branches in time $2^{\mathrm{poly}(s)}$:
- **Branch 1 (Canonical small finite solutions — $1$-to-$1$):** Guess a tuple $(X_1, \dots, X_N) \in (2^{[0, B_{\mathrm{uniq}}]})^N$ (unique binary encoding of $N(B_{\mathrm{uniq}} + 1)$ bits) and accept iff $(X_1, \dots, X_N)$ solves $\mathcal{E}$.
- **Branch 2 (Witness of any solution outside $[0, B_{\mathrm{uniq}}]^N$ — forks into $2$ accepting leaves):** Nondeterministically guess one of three certificates:
  - **(2a) Infinite solution:** Guess a compatible partition $(I_0, I_{\mathrm{fin}}, I_\infty)$ with $I_\infty \neq \emptyset$, minima $(a_i)_{I_{\mathrm{fin}} \cup I_\infty} \in [0, M_a]^{I_{\mathrm{fin}} \cup I_\infty}$ solving $\mathcal{L}_{\min}$, and finite sets $(Y_i)_{I_{\mathrm{fin}}} \subseteq [0, B_{\mathrm{ex}}]$ solving $\widetilde{\mathcal{E}}_{\mathrm{fin}}$. *(By Jeż–Okhotin Lemma 6.2 and Theorem 1, such a certificate exists iff $\mathcal{E}$ has an infinite solution: setting $X_j = [a_j, \infty)$ for $j \in I_\infty$ solves every $X_a = X_b + X_c$ in $\mathcal{E}_{\mathrm{mix}}$ since $a_a = a_b + a_c$!)*
  - **(2b) Min-ray + finite solution:** Guess a compatible partition $(I_0, I_{\mathrm{fin}}, \emptyset)$, a finite solution $(X_i) \subseteq [0, M_a + B_{\mathrm{ex}}]^N$ with exact support $(I_0, I_{\mathrm{fin}}, \emptyset)$ (i.e., $X_i = \emptyset \iff i \in I_0$), and a nonzero ray $u \in [0, H_0]^{I_{\mathrm{fin}}} \setminus \{0\}$ solving the homogeneous min-system.
  - **(2c) Large-diameter gap witness:** Guess a compatible $(I_0, I_{\mathrm{fin}}, \emptyset)$, a split $I_{\mathrm{fin}} = S_{\mathrm{small}} \sqcup S_{\mathrm{big}}$ ($S_{\mathrm{big}} \neq \emptyset$), minima $(a_i) \in [0, M_a]^{I_{\mathrm{fin}}}$ solving $\mathcal{L}_{\min}$, valid small sets $(Y_i)_{S_{\mathrm{small}}} \subseteq [0, U_N]$ solving the $S_{\mathrm{small}}$-equations of $\widetilde{\mathcal{E}}_{\mathrm{fin}}$ (with $d^* = \max_{S_{\mathrm{small}}} b_i$, $L = 2 d^* + D_0$), and diameters $(b'_j)_{S_{\mathrm{big}}} \in [2 L + 6, B'_{\mathrm{gap}}]^{S_{\mathrm{big}}}$ solving $\mathcal{L}_{\mathrm{diam}}$ with $b_{\mathrm{small}}$ (where $B'_{\mathrm{gap}} := 3^{2N} \cdot 2 N (2 L + 6 + D_0 + 1) \le 2^{\mathrm{poly}(s)}$ by Lemma 1.2(1)), checking that no equation violates the gap separation of Lemma 1.3(a).
  Whenever any certificate (2a)–(2c) verifies, **fork into two distinct accepting leaves** (`accept_L` and `accept_R`).

*Correctness of $\#\mathrm{acc}_{M_{\mathrm{uniq}}}(\mathcal{E}) = 1 \iff |\mathrm{Sol}(\mathcal{E})| = 1$:*
- If $|\mathrm{Sol}(\mathcal{E})| = 0$: Branch 1 has $0$ accepting paths; every certificate (2a)–(2c) constructs an actual solution of $\mathcal{E}$ (via Lemma 6.2, Theorem 1, or Lemma 1.3(a)), so Branch 2 also has $0$ accepting paths. Total $= 0$.
- If $|\mathrm{Sol}(\mathcal{E})| = 1$: By Claim 3.1, the unique solution lies in $[0, B_{\mathrm{uniq}}]^N$, giving **exactly $1$** accepting path in Branch 1. Meanwhile, any certificate of (2a) gives $\ge 2$ solutions (by Lemma 6.1), any certificate of (2b) gives infinitely many shifted solutions, and any certificate of (2c) gives two distinct finite solutions $Y^{\mathrm{full}} \neq Y^{\mathrm{punch}}$ by Lemma 1.3(c). Thus Branch 2 has $0$ accepting paths. Total $= 1$.
- If $|\mathrm{Sol}(\mathcal{E})| \ge 2$: Either $\ge 2$ solutions lie in $[0, B_{\mathrm{uniq}}]^N$ (Branch 1 already has $\ge 2$ accepting paths), or at least one solution lies outside $[0, B_{\mathrm{uniq}}]^N$ (either infinite $\implies$ (2a), or finite with $a_i > M_a \implies$ (2b) by Lemma 1.2(1), or finite with $b_i > U_N \implies$ (2c) by pigeonhole on $U_0, \dots, U_N$ and Lemma 1.2(1)), so Branch 2 contributes $\ge 2$ accepting paths. Total $\ge 2$.

Combined with Corollary 2.7(3), `Uniqueness` is **$\mathsf{US}_{\mathrm{EXP}}$-complete**. $\blacksquare$

---

## Section 4: Exact Upper Bound for `Finiteness` ($\mathsf{co\text{-}NEXPTIME}$-Completeness, Theorem 2)

We prove that the complement problem **`InfMany`**: *"Does normal-form $\mathcal{E}$ have infinitely many solutions?"* belongs to $\mathsf{NEXPTIME}$. Since there are at most $3^N$ partitions $(I_0, I_{\mathrm{fin}}, I_\infty)$, $\mathcal{E}$ has infinitely many solutions iff there exists a compatible partition $(I_0, I_{\mathrm{fin}}, I_\infty)$ admitting infinitely many solutions.

### 4.1 Case A: Unbounded Minima or Unbounded Finite-Component Diameters

Define the Hilbert-gap threshold sequence $W_0 := 0$ and
$$W_{t+1} := \bigl(2 N \cdot 3^N + 6\bigr)(W_t + D_0 + 5) \qquad (t = 0, \dots, N - 1),$$
so $W_N \le (2 N \cdot 3^N + 7)^N (D_0 + 5) \le 2^{\mathrm{poly}(s)}$.

**Lemma 4.1 (Exact Characterization of Unbounded Finite Part):** Fix a compatible partition $(I_0, I_{\mathrm{fin}}, I_\infty)$. There exist solutions of $\mathcal{E}$ with support $(I_0, I_{\mathrm{fin}}, I_\infty)$ taking infinitely many distinct values of $((a_i)_{I_{\mathrm{fin}} \cup I_\infty},\; (Y_i)_{I_{\mathrm{fin}}})$ if and only if at least one of the following holds (each verifiable in $\mathsf{NEXPTIME}$):
- **(A1)** $\mathcal{E}$ has at least one solution with support $(I_0, I_{\mathrm{fin}}, I_\infty)$ (checked via Lemma 6.2 + Theorem 1) **and** the homogeneous min-system $\mathcal{L}_{\min}^{\mathrm{hom}}$ on $I_{\mathrm{fin}} \cup I_\infty$ has a nonzero nonnegative ray $u \in [0, H_0]^{I_{\mathrm{fin}} \cup I_\infty} \setminus \{0\}$.
- **(A2)** There exists a split $I_{\mathrm{fin}} = S_{\mathrm{small}} \sqcup S_{\mathrm{big}}$ ($S_{\mathrm{big}} \neq \emptyset$), minima $(a_i)_{I_{\mathrm{fin}} \cup I_\infty} \in [0, M_a]^{I_{\mathrm{fin}} \cup I_\infty}$ solving $\mathcal{L}_{\min}$, valid small sets $(Y_i)_{S_{\mathrm{small}}} \subseteq [0, W_N]$ solving the $S_{\mathrm{small}}$-equations of $\widetilde{\mathcal{E}}_{\mathrm{fin}}$ (with $d^* = \max_{S_{\mathrm{small}}} b_i$, $L = 2 d^* + D_0$, and no gap-violating equation in $\mathcal{E}_{\mathrm{fin}}$), diameters $(b'_j)_{S_{\mathrm{big}}}$ solving $\mathcal{L}_{\mathrm{diam}}(b_{\mathrm{small}}, b'_{\mathrm{big}})$ with $L \le b'_j \le 3^{2N} \cdot 2 N (L + D_0 + 1)$, **and** a nonzero nonnegative homogeneous diameter ray $r \in [0, H_0]^{S_{\mathrm{big}}} \setminus \{0\}$ of $\mathcal{L}_{\mathrm{diam}}^{\mathrm{hom}}(0, r) = 0$.

*Proof.*
- **($\Leftarrow$):** Under (A1), shifting $X_i \mapsto X_i + t \cdot u_i$ ($t \in \mathbb{N}$) gives infinitely many solutions with distinct minima. Under (A2), for every $t \in \mathbb{N}$, setting $X_i^{(t)} := a_i + Y_i$ ($i \in S_{\mathrm{small}}$), $X_j^{(t)} := a_j + [0, b'_j + t \cdot r_j]$ ($j \in S_{\mathrm{big}}$), and $X_k^{(t)} := [a_k, \infty)$ ($k \in I_\infty$) solves $\mathcal{E}_{\mathrm{fin}}$ by Lemma 1.3(a) (since $b'_j + t r_j \ge L$) and solves $\mathcal{E}_{\mathrm{mix}}$ since $a_a = a_b + a_c$; as $r \neq 0$, these are pairwise distinct.
- **($\Rightarrow$):** If $((a_i), (Y_i)_{I_{\mathrm{fin}}})$ takes infinitely many values, then either $\max_i a_i$ is unbounded (so some solution has $\max_i a_i > M_a$, forcing a nonzero min-ray $u$ by Lemma 1.2(1), giving (A1)), or $\max_{i \in I_{\mathrm{fin}}} b_i$ is unbounded (so some solution has $\max_{i \in I_{\mathrm{fin}}} b_i > W_N$). In the latter case, sorting diameters yields a gap index $t \in \{0, \dots, |I_{\mathrm{fin}}| - 1\}$ with $d^* = b_{\pi(t)} \le W_t$ and every $j \in S_{\mathrm{big}} := \{\pi(t+1), \dots\}$ satisfying $b_j > W_{t+1}$. Note that the restricted diameter system $\mathcal{L}_{\mathrm{diam}}(b_{\mathrm{small}}, b_{\mathrm{big}})$ on $S_{\mathrm{big}}$ has RHS entries bounded by $2 d^* + D_0 \le 2 W_t + D_0$; by Lemma 1.2(1), its minimal base solution satisfies $\|b_{\mathrm{big}}^{(0)}\|_\infty \le 3^N \cdot N (2 W_t + D_0 + 1) < W_{t+1} < b_j$ for all $j \in S_{\mathrm{big}}$, so the decomposition $b_{\mathrm{big}} = b_{\mathrm{big}}^{(0)} + \sum \lambda_\ell r^{(\ell)}$ MUST contain a nonzero nonnegative ray $r = r^{(\ell)} \in [0, H_0]^{S_{\mathrm{big}}} \setminus \{0\}$. Also $b_j > W_{t+1} > L$, so Lemma 1.2(1) yields bounded $b'_{\mathrm{big}} \ge L$, giving (A2). $\blacksquare$

### 4.2 Case B: Pure Infinite System $(\mathrm{H})$ and Tropical Period Compression

If neither (A1) nor (A2) holds for a compatible partition $(I_0, I_{\mathrm{fin}}, I_\infty)$, then every valid solution with this support has $a_i \le M_a$ and $\max(Y_i) \le W_N$ ($i \in I_{\mathrm{fin}}$). Thus infinitely many solutions with this support exist **only if** $I_\infty \neq \emptyset$ and there exists a choice of $(a_i)_{I_{\mathrm{fin}} \cup I_\infty} \in [0, M_a]^{I_{\mathrm{fin}} \cup I_\infty}$ solving $\mathcal{L}_{\min}$ and $(Y_i)_{I_{\mathrm{fin}}} \subseteq [0, W_N]$ solving $\widetilde{\mathcal{E}}_{\mathrm{fin}}$ (which can be guessed directly in $\mathsf{NEXPTIME}$, bit-size $O(N W_N) = 2^{\mathrm{poly}(s)}$!) such that substituting $(a_i, Y_i)$ into $\mathcal{E}_{\mathrm{mix}}$ yields a system $(\mathrm{H})$ on $p := |I_\infty| \ge 1$ infinite variables $S_1, \dots, S_p \subseteq \mathbb{N}$ ($0 \in S_j$) with infinitely many solutions!

After substitution, every equation in $(\mathrm{H})$ has the form (since $k_{\max} = 2$ in normal form!):
$$S_a = S_b + S_c \qquad \text{or} \qquad S_a = S_b + A_e \qquad (0 \in A_e \subset_{\mathrm{fin}} \mathbb{N},\; \max(A_e) \le D_{\max} := W_N \le 2^{\mathrm{poly}(s)}).$$
First **collapse all bare equalities** $S_a = S_b + \{0\}$ (identifying $a$ and $b$, and dropping trivial $S_a = S_a + \{0\}$). Call the remaining equations of $(\mathrm{H})$ **nontrivial**: every nontrivial equation has a bare LHS $S_a$ and a non-bare RHS (either $S_b + S_c$, or $S_b + A_e$ with $A_e \neq \{0\}$). Define
$$V_{\mathrm{free}} := \{a \in \{1, \dots, p\} : S_a \text{ never appears as the LHS of any nontrivial equation in } (\mathrm{H})\}.$$

**Lemma 4.2 (Truncation Identity, $V_{\mathrm{free}}$ Dichotomy, and Non-Co-Finite Characterization):**
1. **Truncation Identity:** If $(S_1, \dots, S_p)$ solves $(\mathrm{H})$ with $0 \in S_j$ (allowing components to be finite or infinite), then for every $K \in \mathbb{N}$, $(S_1 \cup [K, \infty), \dots, S_p \cup [K, \infty))$ is an infinite (co-finite) solution of $(\mathrm{H})$.
2. **If $V_{\mathrm{free}} \neq \emptyset$:** $(\mathrm{H})$ always has infinitely many infinite solutions.
3. **If $V_{\mathrm{free}} = \emptyset$:** No solution $(S_1, \dots, S_p)$ of $(\mathrm{H})$ with $0 \in S_j$ can contain a full interval $[M_0, M_1] \subseteq \bigcap_{j=1}^p S_j$ with $M_1 \ge \max(2 M_0, M_0 + D_{\max}) + 1$ followed by any hole $h^* > M_1$ in any component. Consequently, $(\mathrm{H})$ has infinitely many infinite solutions **if and only if** $(\mathrm{H})$ has a **non-co-finite** solution $(S_1, \dots, S_p)$ with $0 \in S_j$ (where components may be finite or infinite, and at least one component has infinitely many holes in $\mathbb{N}$).

*Proof.*
1. Replacing each $S_j$ by $S_j \cup [K, \infty)$ leaves $[0, K - 1]$ unchanged on every side and adds all of $[K, \infty)$ to both sides (via $[K, \infty) + 0 = [K, \infty)$).
2. Pick $i_0 \in V_{\mathrm{free}}$. For every integer $M > \max(D_{\max}, 2)$, set $S_{i_0} := \mathbb{N} \setminus \{M\}$ and $S_j := \mathbb{N}$ ($j \neq i_0$). Since $i_0 \in V_{\mathrm{free}}$, every LHS equals $\mathbb{N}$. On every non-bare RHS: $(\mathbb{N} \setminus \{M\}) + (\mathbb{N} \setminus \{M\}) = \mathbb{N}$ (as $M = 1 + (M - 1)$ with $1 < M - 1 < M$), and for any $A_e \neq \{0\}$ picking $a \in A_e \setminus \{0\}$ ($1 \le a \le D_{\max} < M$) gives $M = (M - a) + a \in (\mathbb{N} \setminus \{M\}) + A_e$. Hence both sides of every equation equal $\mathbb{N}$, yielding infinitely many infinite solutions.
3. Suppose $V_{\mathrm{free}} = \emptyset$ and $[M_0, M_1] \subseteq \bigcap_{j=1}^p S_j$ with $M_1 \ge \max(2 M_0, M_0 + D_{\max}) + 1$, yet some variable has a hole $> M_1$. Let $h^* := \min\{h > M_1 : \exists j,\; h \notin S_j\}$, and pick $j_0$ with $h^* \notin S_{j_0}$. Then $[M_0, h^* - 1] \subseteq S_j$ for **all** $j = 1, \dots, p$. Since $V_{\mathrm{free}} = \emptyset$, $S_{j_0}$ is the LHS of some nontrivial equation:
   - If $S_{j_0} = S_b + S_c$: for $M_0 = 0$, $h^* \ge 2$ gives $h^* = 1 + (h^* - 1) \in S_b + S_c$; for $M_0 \ge 1$, $h^* > 2 M_0 + 1$ gives $M_0 < h^* - M_0 \le h^* - 1$, so $h^* = M_0 + (h^* - M_0) \in S_b + S_c$, contradicting $h^* \notin S_{j_0}$.
   - If $S_{j_0} = S_b + A_e$ ($A_e \neq \{0\}$): pick $a \in A_e \setminus \{0\}$ ($1 \le a \le D_{\max}$); then $M_0 < h^* - a \le h^* - 1$, so $h^* = (h^* - a) + a \in S_b + A_e$, contradiction.
   Now prove the equivalence when $V_{\mathrm{free}} = \emptyset$:
   - $(\Leftarrow)$: If $(S_1, \dots, S_p)$ solves $(\mathrm{H})$ with $0 \in S_j$ and $S_{j_0}$ has infinitely many holes $h_1 < h_2 < \dots$, then truncating via (1) at $K = h_r + 1$ yields infinitely many pairwise distinct infinite (co-finite) solutions (whose largest hole in component $j_0$ is $h_r$).
   - $(\Rightarrow)$: If $(\mathrm{H})$ has infinitely many infinite solutions, either one is already non-co-finite, or there is a sequence of co-finite solutions $S^{(k)}$ whose largest hole $h^{(k)} := \max_j \max(\mathbb{N} \setminus S_j^{(k)}) \to \infty$. By compactness of Cantor space $(2^{\mathbb{N}})^p$, extract a pointwise convergent subsequence $S^{(k_\ell)} \to S^{(\infty)}$. Since membership of $z$ in every equation depends only on $[0, z]$, $S^{(\infty)}$ solves $(\mathrm{H})$ with $0 \in S_j^{(\infty)}$. If $S^{(\infty)}$ were co-finite with $[M_0, \infty) \subseteq \bigcap_j S_j^{(\infty)}$, picking $\ell$ large enough that $S^{(k_\ell)}$ agrees with $S^{(\infty)}$ on $[0, \max(2 M_0, M_0 + D_{\max}) + 1]$ and $h^{(k_\ell)} > \max(2 M_0, M_0 + D_{\max}) + 1$ contradicts the no-run-then-hole property proved above. Thus $S^{(\infty)}$ is non-co-finite. $\blacksquare$

**Lemma 4.3 (SCC Collapse, Ultimate Periodicity, and Period-$\gcd$ Structure when $V_{\mathrm{free}} = \emptyset$):**
Assume $V_{\mathrm{free}} = \emptyset$. Form the directed dependency graph $G_{\mathrm{dep}}$ on $\{1, \dots, p\}$ with edges $b \to a$ and $c \to a$ for $S_a = S_b + S_c$, and $b \to a$ for $S_a = S_b + A_e$. Since $0 \in S_j, A_e$, every edge $v \to u$ forces $S_v \subseteq S_u$ in every solution $(S_1, \dots, S_p)$ (with $0 \in S_j$). Hence all variables in the same strongly connected component (SCC) of $G_{\mathrm{dep}}$ are equal in every solution. Collapsing each SCC to a single representative yields a system $(\mathrm{H}_{\mathrm{SCC}})$ on $q \le p$ variables whose dependency graph is a DAG, where every SCC $u \in \{1, \dots, q\}$ is the LHS of at least one nontrivial equation $S_u = S_v + S_w$ or $S_u = S_v + A_e$ ($v, w \preceq u$, $A_e \neq \{0\}$).

For **every** solution $(S_1, \dots, S_q)$ of $(\mathrm{H}_{\mathrm{SCC}})$ with $0 \in S_u$ in which **all** components $S_u$ are infinite, every $S_u$ is **ultimately periodic** with minimal period $p_u \ge 1$ and full-support residue closure $\widehat{R}_u = R_u$, where $\widehat{R}_u := \{x \bmod p_u : x \in S_u\}$ and $R_u := \{r \in \mathbb{Z}_{p_u} : S_u \text{ contains infinitely many } x \equiv r \pmod{p_u}\}$ (so $0 \in R_u$). Moreover, classifying every SCC $u$ by its nontrivial equations:
- **Type A** ($u$ has $S_u = S_u + A_e$ with $A_e \neq \{0\}$): **$p_u \mid d \le D_{\max}$** for every $d \in A_e \setminus \{0\}$.
- **Type B** ($u$ has $S_u = S_v + S_w$ or $S_u = S_v + A_e$ with $v, w \prec u$): **$p_u \mid p_v$** (and $p_u \mid p_w$ when $S_w$ is present).
- **Type C** ($u$ has $S_u = S_u + S_v$ with $v \prec u$): **$p_u \mid p_v$**.
- **Type D** ($u$ has $S_u = S_u + S_u$): $S_u$ is an infinite additive submonoid of $\mathbb{N}$ with **$p_u = \gcd(S_u)$** and $R_u = \{0\} \subseteq \mathbb{Z}_{p_u}$ (and if $u$ also has an incoming $v \prec u$, then $S_v \subseteq S_u$ implies $p_u \mid p_v$).

*Proof.* Topological induction on the DAG $G_{\mathrm{dep}}$:
- **Type A:** Pick $d \in A_e \setminus \{0\}$ ($1 \le d \le D_{\max}$). Since $S_u + d \subseteq S_u$, $S_u$ is closed under $+ d$, so every residue mod $d$ present in $S_u$ occurs infinitely often ($\widehat{R}_u = R_u$) and $p_u \mid d \le D_{\max}$.
- **Type D:** Every infinite additive submonoid $S_u \ni 0$ with $g := \gcd(S_u) \ge 1$ satisfies $S_u \subseteq g \mathbb{N}$ and is co-finite in $g \mathbb{N}$ by Schur's theorem, so $p_u = g$ and $\widehat{R}_u = R_u = \{0\} \subseteq \mathbb{Z}_g$.
- **Type B** ($S_u = S_v + S_w$ or $S_u = S_v + A_e$, $v, w \prec u$): By IH, $S_v$ is ultimately periodic with period $p_v$ and $\widehat{R}_v = R_v$. For every $x = y_v + y' \in S_u$ ($y_v \in S_v$), $y_v + t p_v \in S_v$ for all sufficiently large $t$, so $x + t p_v \in S_u$ for all sufficiently large $t$. Thus $S_u$ is ultimately periodic with $p_u \mid p_v$ and $\widehat{R}_u = R_u$.
- **Type C** ($S_u = S_u + S_v$, $v \prec u$): By IH, $S_v$ is ultimately periodic with period $p_v$ and $0 \in R_v$, so $p_v T, p_v(T + 1) \in S_v$ for large $T$. Hence $S_u$ is closed under $+ p_v T$ and $+ p_v(T + 1)$, making $S_u$ ultimately periodic with $p_u \mid \gcd(p_v T, p_v(T + 1)) = p_v$ and $\widehat{R}_u = R_u$. $\blacksquare$

**Lemma 4.4 (Modulo-Additive Identity and $W_{\mathrm{bdd}}$ Period Compression):**
Set $B_{\mathrm{bdd}} := 3^q (D_{\max} + 1)$ and $M^* := 2 B_{\mathrm{bdd}} + D_{\max} + 2 \le 2^{\mathrm{poly}(s)}$. Assume $V_{\mathrm{free}} = \emptyset$. Then $(\mathrm{H}_{\mathrm{SCC}})$ has a non-co-finite solution with $0 \in S_u$ (allowing finite components) **if and only if** there exists an integer $M \in \{2, 3, \dots, M^*\}$ and a **non-co-finite** solution $(S''_1, \dots, S''_q)$ of $(\mathrm{H}_{\mathrm{SCC}})$ with $0 \in S''_u$ and **$S''_u + M \subseteq S''_u$ for all $u \in \{1, \dots, q\}$**.

*Proof.*
- **($\Leftarrow$):** Immediate.
- **($\Rightarrow$):** First note the **Modulo-Additive Identity**: for any solution $(S_1, \dots, S_q)$ of $(\mathrm{H}_{\mathrm{SCC}})$ with $0 \in S_u$ and any integer $M \ge 1$, defining $S'_u := S_u + M \mathbb{N}$ preserves every equation of $(\mathrm{H}_{\mathrm{SCC}})$ (since $(S_b + M \mathbb{N}) + (S_c + M \mathbb{N}) = (S_b + S_c) + M \mathbb{N} = S_a + M \mathbb{N}$ and $(S_b + M \mathbb{N}) + A_e = (S_b + A_e) + M \mathbb{N} = S_a + M \mathbb{N}$), satisfies $0 \in S'_u$, and satisfies $S'_u + M \subseteq S'_u$ for all $u$.

  Now let $(S_1, \dots, S_q)$ be any non-co-finite solution of $(\mathrm{H}_{\mathrm{SCC}})$ with $0 \in S_u$. Consider three exhaustive cases:
  - **Case 0 (Some component $S_u$ is finite):** Let $F := \{u : S_u \text{ is finite}\} \neq \emptyset$. Note $F$ is downward-closed in $G_{\mathrm{dep}}$ (if $S_u$ is finite and $v \prec u$, then $S_v \subseteq S_u$ is finite). Pick a minimal element $u_0 \in F$ in the DAG $G_{\mathrm{dep}}$. Every nontrivial equation with LHS $S_{u_0}$ can use only $u_0$ on the RHS (any $v \prec u_0$ would satisfy $S_v \subseteq S_{u_0}$ and lie in $F$, contradicting minimality), and cannot have $A_e \neq \{0\}$ (which would make $S_{u_0}$ infinite). Thus $u_0$ satisfies $S_{u_0} = S_{u_0} + S_{u_0}$, and the only finite additive submonoid of $\mathbb{N}$ is $S_{u_0} = \{0\}$. Pick $q^* := M^* + 1 > M^*$ and set $S'_u := S_u + q^* \mathbb{N}$ for all $u$. Then $(S'_1, \dots, S'_q)$ solves $(\mathrm{H}_{\mathrm{SCC}})$, $S'_u + q^* \subseteq S'_u$, and **$S'_{u_0} = \{0\} + q^* \mathbb{N} = q^* \mathbb{N}$**; proceed directly to Subcase 2b below.
  - **Case 1 (All $S_u$ are infinite, and some non-co-finite $u_0$ has minimal period $p_{u_0} \in [2, D_{\max}]$):** Set $M := p_{u_0} \in [2, D_{\max}] \subseteq [2, M^*]$ and $S''_u := S_u + M \mathbb{N}$. By Lemma 4.3, $\widehat{R}_{u_0} = R_{u_0} \subsetneq \mathbb{Z}_M$, so $S_{u_0}$ misses some residue $r^* \pmod M$ completely, hence $S''_{u_0} = S_{u_0} + M \mathbb{N}$ still misses $r^* \pmod M$ completely and is non-co-finite.
  - **Case 2 (All $S_u$ are infinite, and every non-co-finite $u \in W_{\mathrm{ncf}}$ has $p_u > D_{\max}$):** Since $W_{\mathrm{ncf}}$ is downward-closed in $G_{\mathrm{dep}}$, pick a minimal element $u_0 \in W_{\mathrm{ncf}}$. By Lemma 4.3, $u_0$ cannot be Type A (which has $p_u \le D_{\max}$), and cannot have any incoming $v \prec u_0$ (which would either be co-finite with $p_v = 1 \implies p_{u_0} \mid 1$, impossible, or lie in $W_{\mathrm{ncf}}$, contradicting minimality). Thus $u_0$ is a source Type-D SCC with $q^* := p_{u_0} = \gcd(S_{u_0}) > D_{\max} \ge 1$. Set $S'_u := S_u + q^* \mathbb{N}$ for all $u$; then $(S'_1, \dots, S'_q)$ solves $(\mathrm{H}_{\mathrm{SCC}})$, $S'_u + q^* \subseteq S'_u$, and since $0 \in S_{u_0} \subseteq q^* \mathbb{N}$, we have **$S'_{u_0} = q^* \mathbb{N}$**.
    - **Subcase 2a ($q^* \le M^*$):** Done with $M := q^*$ and $S''_u := S'_u$.
    - **Subcase 2b ($q^* > M^*$ — also entered from Case 0):** For each $u \in \{1, \dots, q\}$, let $R_u := \{x \bmod q^* : x \in S'_u\} \subseteq [0, q^* - 1]$, and for each $r \in R_u$ let $h_u(r) := \min\{x \in S'_u : x \equiv r \pmod{q^*}\} = r + k_{u, r} q^*$ ($k_{u, r} \in \mathbb{N}$, with $k_{u, 0} = 0$). Build a chain $W^{(0)} \subsetneq W^{(1)} \subsetneq \dots \subsetneq W^{(t^*)}$ of variable subsets with bounds $B^{(0)} := 0$ and $B^{(t+1)} := 2 B^{(t)} + D_{\max}$ as follows:
      - Start with $W^{(0)} := \{u : R_u = \{0\}\}$ (contains $u_0$, so $|W^{(0)}| \ge 1$ and $R_u \subseteq [0, B^{(0)}]$).
      - Inductively, assuming $R_u \subseteq [0, B^{(t)}]$ for all $u \in W^{(t)}$, let $W^{(t+1)}$ be $W^{(t)}$ together with every variable $v$ appearing on one side of an equation of $(\mathrm{H}_{\mathrm{SCC}})$ whose **other** side contains only variables in $W^{(t)}$.
      Since $|W^{(0)}| \ge 1$, the chain stabilizes in $t^* \le q - 1$ steps, and at every step $t \le q - 1$:
      $$2 B^{(t)} + D_{\max} \le D_{\max} \sum_{j=0}^{q-1} 2^j < 2^q (D_{\max} + 1) < B_{\mathrm{bdd}} < M^* < q^*.$$
      Check the invariant $R_v \subseteq [0, B^{(t+1)}]$: if the other side uses only variables in $W^{(t)}$, every element $x$ of that side is a sum of at most $2$ elements from $\{S'_u : u \in W^{(t)}\}$ (or one element plus $a \in A_e$), so its remainder $\pmod{q^*}$ is literally the non-wrapping sum in $[0, 2 B^{(t)} + D_{\max}] = [0, B^{(t+1)}]$ (strictly $< q^*$!). Since $0 \in S'_w, A_e$, $S'_v$ is contained in that side, so $R_v \subseteq [0, B^{(t+1)}]$.

      Let $W_{\mathrm{bdd}} := W^{(t^*)}$ (note $u_0 \in W_{\mathrm{bdd}}$, and $R_u \subseteq [0, B_{\mathrm{bdd}}]$ for all $u \in W_{\mathrm{bdd}}$) and $W_{\mathrm{rest}} := \{1, \dots, q\} \setminus W_{\mathrm{bdd}}$. By fixed-point closure, **every** equation of $(\mathrm{H}_{\mathrm{SCC}})$ is either:
      - **Type (I):** all variables on both sides belong to $W_{\mathrm{bdd}}$; or
      - **Type (II):** **both** sides contain at least one variable from $W_{\mathrm{rest}}$.

      Now define $(S''_1, \dots, S''_q)$ with period **$M := M^* = 2 B_{\mathrm{bdd}} + D_{\max} + 2 \le 2^{\mathrm{poly}(s)}$**:
      - For $w \in W_{\mathrm{rest}}$: set $S''_w := \mathbb{N}$ (satisfies $S''_w + M \subseteq S''_w$).
      - For $u \in W_{\mathrm{bdd}}$: set $S''_u := \bigcup_{r \in R_u} \{r + k_{u, r} M + t M : t \in \mathbb{N}\}$ (note $0 \in S''_u$ since $0 \in R_u$ and $k_{u, 0} = 0$, and $S''_u + M \subseteq S''_u$).

      Verify **every** equation of $(\mathrm{H}_{\mathrm{SCC}})$ on $(S''_1, \dots, S''_q)$:
      - **Type (II) equations:** Since both sides contain a variable $w \in W_{\mathrm{rest}}$ with $S''_w = \mathbb{N}$ and all summands contain $0$, both sides equal $\mathbb{N}$.
      - **Type (I) equations:** Both sides are closed under $+ M$, so they are equal iff their minimum elements in every residue $r \in \mathbb{Z}_M$ match. For any $u, v \in W_{\mathrm{bdd}}$, any $r_1 \in R_u, r_2 \in R_v$, and any $a \in A_e$, we have $r_1 + r_2 \le 2 B_{\mathrm{bdd}} < M < q^*$ and $r_1 + a \le B_{\mathrm{bdd}} + D_{\max} < M < q^*$. Thus there is **zero wrap-around** modulo either $M$ or $q^*$:
        - $(r_1 + k_{u, r_1} M) + (r_2 + k_{v, r_2} M) = (r_1 + r_2) + (k_{u, r_1} + k_{v, r_2}) M$,
        - $(r_1 + k_{u, r_1} M) + a = (r_1 + a) + k_{u, r_1} M$.
        Consequently, for every $r \in [0, M - 1]$, the residue $r$ is attained on the LHS (resp. RHS) of $S''$ iff it is attained on the LHS (resp. RHS) of $S'$, and its quotient $\lfloor h(r)/M \rfloor$ equals the exact same minimum of $(k_{u, r_1} + k_{v, r_2})$ (resp. $k_{u, r_1}$) as $\lfloor h'(r)/q^* \rfloor$ in $S'$. Since $S'$ solves the equation, $S''$ solves it identically!
      Finally, $u_0 \in W^{(0)} \subseteq W_{\mathrm{bdd}}$ has $R_{u_0} = \{0\} \subsetneq \mathbb{Z}_M$ (as $M \ge 2$), so $S''_{u_0} = M \mathbb{N}$ is non-co-finite! $\blacksquare$

### Proof of Theorem 2 (`InfMany ∈ NEXPTIME`, hence `Finiteness` is $\mathsf{co\text{-}NEXPTIME}$-Complete)
In Case B with $V_{\mathrm{free}} = \emptyset$, by Lemma 4.2(3) and Lemma 4.4, $(\mathrm{H}_{\mathrm{SCC}})$ has infinitely many solutions iff there exists $M \in \{2, \dots, M^*\}$ ($M^* \le 2^{\mathrm{poly}(s)}$) and tropical heights $h_{u, r} \in (\mathbb{N} \cup \{\infty\})$ ($u \in \{1, \dots, q\}$, $r \in \mathbb{Z}_M$) with $h_{u, 0} = 0$, $h_{u, r} \equiv r \pmod M$ whenever $h_{u, r} < \infty$, at least one $h_{u_0, r_0} = \infty$, solving the tropical system $(\mathrm{Trop}_M)$:
- For every $S_a = S_b + S_c$ and $r \in \mathbb{Z}_M$: $h_{a, r} = \min_{r_1 + r_2 \equiv r \pmod M} (h_{b, r_1} + h_{c, r_2})$.
- For every $S_a = S_b + A_e$ and $r \in \mathbb{Z}_M$: $h_{a, r} = \min_{r_1 + a \equiv r \pmod M,\; a \in A_e} (h_{b, r_1} + a)$.

*(Check equivalence: since every $S''_u$ satisfies $S''_u + M \subseteq S''_u$, we have $x \in S''_u \iff x \ge h_{u, x \bmod M}$, so sums of sets closed under $+ M$ are closed under $+ M$ and their minimum in residue $r \pmod M$ is given identically by the $(\min, +)$ convolution above!)*

Now bound the binary bit-length of a minimal solution $(h_{u, r})$ of $(\mathrm{Trop}_M)$: fix the finite support $F := \{(u, r) : h_{u, r} < \infty\}$ ($|F| \le q M \le 2^{\mathrm{poly}(s)}$) and the winning index achieving each minimum on the RHS of every equation and residue. Substituting $h_{u, r} = r + M k_{u, r}$ ($k_{u, r} \in \mathbb{N}$), enforcing $k_{u, 0} = 0$ via the inequalities $k_{u, 0} \le 0$ (together with $k \ge 0$), and dividing every linear equality/inequality by $M$ (exact because both sides are $\equiv r \pmod M$) yields a system $A k \le b$ ($k \in \mathbb{N}^{|F|}$) where:
- every row of $A$ is $k_{u, 0} \le 0$, $k_{a, r} - k_{b, r_1} - k_{c, r_2} \le \lfloor(r_1 + r_2)/M\rfloor$, its negation (for the winning pair), or $k_{a, r} - k_{b, r_1} \le \lfloor(r_1 + a)/M\rfloor$ (and its negation) — so **every row of $A$ has at most $3$ nonzero entries in $\{-2, -1, 1, 2\}$, Euclidean norm $\le \sqrt{6} < 3$**;
- every entry of $b$ satisfies $|b_i| \le D_{\max} + 2$.

By **Lemma 1.2(2)** (which is independent of the row count!), $(\mathrm{Trop}_M)$ has a solution with every finite $k_{u, r}$ bounded by
$$\|k\|_\infty \le 3^{|F|} \cdot |F| (D_{\max} + 3) = 2^{2^{\mathrm{poly}(s)}},$$
whose **binary bit-length** is $O(|F| + \log D_{\max}) = O(q M + \log D_{\max}) = 2^{\mathrm{poly}(s)}$.

**$\mathsf{NEXPTIME}$ Algorithm for `InfMany`:** Guess a compatible partition $(I_0, I_{\mathrm{fin}}, I_\infty)$, then either:
- Verify (A1) or (A2) of Lemma 4.1 in $2^{\mathrm{poly}(s)}$ time; or
- With $I_\infty \neq \emptyset$, guess $(a_i)_{I_{\mathrm{fin}} \cup I_\infty} \in [0, M_a]$ solving $\mathcal{L}_{\min}$ and $(Y_i)_{I_{\mathrm{fin}}} \subseteq [0, W_N]$ solving $\widetilde{\mathcal{E}}_{\mathrm{fin}}$, form $(\mathrm{H})$, collapse bare equalities: if $V_{\mathrm{free}} \neq \emptyset$, accept immediately (Lemma 4.2(2)); if $V_{\mathrm{free}} = \emptyset$, collapse SCCs to $(\mathrm{H}_{\mathrm{SCC}})$, guess $M \in \{2, \dots, M^*\}$, guess $(k_{u, r}) \in (\mathbb{N} \cup \{\infty\})^{q \times \mathbb{Z}_M}$ in binary (each finite entry of bit-length $\le 3 q M + \lceil \log_2(D_{\max} + 3) \rceil + 4 = 2^{\mathrm{poly}(s)}$, total size $2^{\mathrm{poly}(s)}$ bits) with $k_{u, 0} = 0$ and at least one $k_{u_0, r_0} = \infty$, and deterministically verify $(\mathrm{Trop}_M)$: for each constant equation $S_a = S_b + A_e$, precompute $a_{\min}(r') := \min\{a \in A_e : a \equiv r' \pmod M\}$ in $O(|A_e|) = O(D_{\max})$ time, then evaluate all $M$ residues in $O(M^2)$ additions, giving total verification time $O(M' (D_{\max} + M^2) (q M + \log_2(D_{\max} + 3))) = 2^{\mathrm{poly}(s)}$.

Thus `InfMany` $\in \mathsf{NEXPTIME}$, so `Finiteness` $\in \mathsf{co\text{-}NEXPTIME}$. Combined with Corollary 2.7(2), `Finiteness` is **$\mathsf{co\text{-}NEXPTIME}$-complete**. $\blacksquare$

---

## Section 5: Tight Bounds for `Least` & `Greatest` (Theorem 4) and Relativization Barrier (Theorem 5)

### 5.1 Proof of Theorem 4(a) (`Least ∈ LMod_{EXP} ⊆ Θ_2^{EXP}`)

Define the shrink-gap threshold sequence $V_0 := 0$ and $V_{t+1} := (2 N \cdot 3^N + H_0 + 6)(V_t + D_0 + 5)$ ($t = 0, \dots, N - 1$), so $V_N \le 2^{\mathrm{poly}(s)}$, and set $B_{\mathrm{least}} := M_a + V_N \le 2^{\mathrm{poly}(s)}$.

**Lemma 5.1 (Least-Solution Element Bound):** Every least solution $L = (L_1, \dots, L_N)$ of $\mathcal{E}$ is finite and satisfies $L_i \subseteq [0, B_{\mathrm{least}}]$ for all $i \in \{1, \dots, N\}$.

*Proof.* By Jeż–Okhotin Theorem 6.3 (Lemma 6.1), $L$ is finite ($I_\infty = \emptyset$). Write $L_i = a_i + Y_i$ ($i \in I_{\mathrm{fin}}$).
1. If some $a_i > M_a$, Lemma 1.2(1) gives $a = a^{(0)} + \sum \lambda_\ell u^{(\ell)}$ with some $\lambda_{\ell_0} \ge 1$ and $u^{(\ell_0)} \in \mathbb{N}^{I_{\mathrm{fin}}} \setminus \{0\}$. Setting $L'_i := (a_i - u^{(\ell_0)}_i) + Y_i$ yields a valid finite solution; for any $i_0$ with $u^{(\ell_0)}_{i_0} \ge 1$, $\max(L'_{i_0}) < \max(L_{i_0})$, so $L \not\subseteq L'$, contradicting that $L$ is least. Thus $a_i \le M_a$.
2. If some $b_i > V_N$, sorting diameters yields a gap index $t$ with $d^* = b_{\pi(t)} \le V_t$ and every $j \in S_{\mathrm{big}}$ satisfying $b_j > V_{t+1}$. By Lemma 1.2(1), $b_{\mathrm{big}} = b_{\mathrm{big}}^{(0)} + \sum \lambda_\ell r^{(\ell)}$ with $\|b_{\mathrm{big}}^{(0)}\|_\infty \le 3^N \cdot N(2 V_t + D_0 + 1) < V_{t+1}$ and $\|r^{(\ell)}\|_\infty \le H_0$, so some $\lambda_{\ell_0} \ge 1$. Set $b'_{\mathrm{big}} := b_{\mathrm{big}} - r^{(\ell_0)}$; then every $j \in S_{\mathrm{big}}$ satisfies $b'_j \ge b_j - H_0 > 2 d^* + D_0 = L$. By Lemma 1.3(a), replacing $Y_j \mapsto [0, b'_j]$ ($j \in S_{\mathrm{big}}$) yields a valid finite solution $L'$ with $\max(L'_{j_0}) < \max(L_{j_0})$ whenever $r^{(\ell_0)}_{j_0} \ge 1$, so $L \not\subseteq L'$, contradiction! Thus $b_i \le V_N$, so $L_i \subseteq [0, B_{\mathrm{least}}]$. $\blacksquare$

**Lemma 5.2 (Bounded Finite Reduction for `Least`):** Let $P_0 := B_{\mathrm{least}} + D_0 + 2$, $P_{t+1} := 6 P_t + 2 D_0 + 6$ ($t = 0, \dots, N - 1$), $M'_a := 3^{N+1}(N + 1)(B_{\mathrm{least}} + D_0 + 2)$, and $B'_{\mathrm{least}} := M'_a + 3^{2N} \cdot 2 N (2 P_N + 2 B_{\mathrm{least}} + D_0 + 7) + B_{\mathrm{ex}} + H_0 \le 2^{\mathrm{poly}(s)}$.
1. For every $i_0 \in \{1, \dots, N\}$ and every $x \in [0, B_{\mathrm{least}}]$, deciding whether $\mathcal{E}$ has a solution $S$ with $x \notin S_{i_0}$ is in $\mathsf{NEXPTIME}$, and holds **if and only if** $\mathcal{E}$ has a finite solution $F \in (2^{[0, B'_{\mathrm{least}}]})^N$ with $x \notin F_{i_0}$.
2. $\mathcal{E}$ has a least solution **if and only if** the finite witness set $\mathcal{F} := \{F \in (2^{[0, B'_{\mathrm{least}}]})^N : F \text{ solves } \mathcal{E}\}$ has a componentwise-least element!

*Proof.*
1. By Lemma 6.1, if any solution $S$ satisfies $x \notin S_{i_0}$, pruning infinite components to $\emptyset$ yields a finite solution $F = (a_i + Y_i)$ with $x \notin F_{i_0}$.
   - If $i_0 \in I_0$: Theorem 1 yields a finite solution in $[0, M_a + B_{\mathrm{ex}}]^N \subseteq [0, B'_{\mathrm{least}}]^N$ with $F'_{i_0} = \emptyset \not\ni x$.
   - If $i_0 \in I_{\mathrm{fin}}$ and $a_{i_0} > x$: adding $a'_{i_0} - s = x + 1$ ($s \ge 0$) to $\mathcal{L}_{\min}$ yields a feasible min-vector $a'$ with $a'_{i_0} > x$ and $\|a'\|_\infty \le 3^{N+1}(N + 1)(x + D_0 + 2) \le M'_a \le B'_{\mathrm{least}} - B_{\mathrm{ex}}$, and Theorem 1 gives $Y'$ in $[0, B_{\mathrm{ex}}]$, so $x \notin F'_{i_0}$.
   - If $i_0 \in I_{\mathrm{fin}}$ and $a_{i_0} \le x$: then $y := x - a_{i_0} \in [0, x] \subseteq [0, B_{\mathrm{least}}]$ satisfies $y \notin Y_{i_0}$. Fixing $a'_{i_0} = a_{i_0}$ in $\mathcal{L}_{\min}$ gives a bounded min-solution $a'$ with $\|a'\|_\infty \le M'_a$ (Lemma 1.2(1)).
     - If $y > b_{i_0}$: since $b_{i_0} < y \le B_{\mathrm{least}} < P_0$, sorting diameters against $P_0, \dots, P_N$ automatically places $i_0 \in S_{\mathrm{small}}$ (keeping $Y'_{i_0} = Y_{i_0}$ untouched, so $b'_{i_0} = b_{i_0} < y$ and $y \notin Y'_{i_0}$), and Lemma 1.3(a) with Lemma 1.2(1) bounds $S_{\mathrm{big}}$ inside $[0, B'_{\mathrm{least}} - M'_a]$.
     - If $0 < y < b_{i_0}$: sort diameters against $P_0, \dots, P_N$. If $b_{\pi(q)} \le P_N$, $(a'_i + Y_i)$ already lies in $[0, B'_{\mathrm{least}}]^N$. Otherwise find the gap index $t$ with $d^* = b_{\pi(t)} \le P_t$ and $b_j > P_{t+1} > 2(2 d^* + D_0 + x) + 5$ for all $j \in S_{\mathrm{big}}$ (since $P_0 > x$). By Lemma 1.2(1), find $b'_{\mathrm{big}}$ solving $\mathcal{L}_{\mathrm{diam}}$ with $2(L + x) + 6 \le b'_j \le B'_{\mathrm{least}} - M'_a$; by **Lemma 1.3(b) (Prefix-Preserving Interval-Gap)**, $Y'$ solves $\widetilde{\mathcal{E}}_{\mathrm{fin}}$ and agrees with $Y$ on $[0, x]$, preserving $y \notin Y'_{i_0}$, so $x \notin a'_{i_0} + Y'_{i_0}$!
   Since $B'_{\mathrm{least}} \le 2^{\mathrm{poly}(s)}$, guessing $F \in (2^{[0, B'_{\mathrm{least}}]})^N$ and verifying $\mathcal{E}(F) \wedge (x \notin F_{i_0})$ runs in $\mathsf{NEXPTIME}$.
2. $(\Rightarrow)$: If $L^*$ is the least solution of $\mathcal{E}$, Lemma 5.1 gives $L^* \in (2^{[0, B_{\mathrm{least}}]})^N \subseteq \mathcal{F}$, so $L^*$ is the least element of $\mathcal{F}$.
   $(\Leftarrow)$: Suppose $L \in \mathcal{F}$ is the least element of $\mathcal{F}$. First note that $L$ must satisfy $L_i \subseteq [0, B_{\mathrm{least}}]$ for all $i$: otherwise, the shrinking proofs in Lemma 5.1 (subtracting a min-ray $u^{(\ell_0)}$ or diameter ray $r^{(\ell_0)}$) produce a strictly smaller-max solution $L'$ whose elements are $\le \max_i \max(L_i) \le B'_{\mathrm{least}}$, so $L' \in \mathcal{F}$ with $L \not\subseteq L'$, contradicting that $L$ is least in $\mathcal{F}$! Now take ANY solution $S$ of $\mathcal{E}$: if $L \not\subseteq S$, pick $i_0$ and $x \in L_{i_0} \subseteq [0, B_{\mathrm{least}}]$ with $x \notin S_{i_0}$; by (1), there exists $F \in \mathcal{F}$ with $x \notin F_{i_0}$, contradicting $L \subseteq F$. Thus $L$ is the least solution of $\mathcal{E}$. $\blacksquare$

By Lemma 5.2(2), **`Least` $\in \mathsf{LMod}_{\mathrm{EXP}}$** directly! Moreover, asking in ONE parallel round of $1 + N(B_{\mathrm{least}} + 1) = 2^{\mathrm{poly}(s)}$ queries to $\mathsf{NEXPTIME}$ whether $\mathcal{E}$ is solvable and (for each $i, x \le B_{\mathrm{least}}$) whether $\exists S:\; \mathcal{E}(S) \wedge x \notin S_i$, forming $L_i := \{x \le B_{\mathrm{least}} : \text{Query}(i, x) = \mathrm{NO}\}$, and deterministically checking $\mathcal{E}(L)$ decides `Least` in **$\mathsf{EXP}^{\mathsf{NEXPTIME}}_{\parallel}$**. (Recall $\mathsf{EXP}^{\mathsf{NEXPTIME}}_{\parallel} = \mathsf{EXP}^{\mathsf{NEXPTIME}[\mathrm{poly}(s)]} = \Theta_2^{\mathrm{EXP}}$: given $Q = 2^{\mathrm{poly}(s)}$ parallel $\mathsf{NEXPTIME}$ queries, binary search on the exact number $k^* \in \{0, \dots, Q\}$ of YES-queries takes $\lceil \log_2(Q + 1) \rceil = \mathrm{poly}(s)$ adaptive $\mathsf{NEXPTIME}$ queries "are at least $m$ of the $Q$ queries YES?", followed by one final $\mathsf{NEXPTIME}$ query that guesses the $k^*$ YES-queries and their witnesses to reconstruct the full answer vector and simulate the deterministic post-processing.) $\blacksquare$

### 5.2 Proof of Theorem 4(b) (`Greatest ∈ LMod_{EXP} ⊆ Θ_2^{EXP}`)

Recall $W_N \le 2^{\mathrm{poly}(s)}$ from Section 4.1, and set $B_{\mathrm{great}} := M_a + W_N \le 2^{\mathrm{poly}(s)}$.

**Lemma 5.3 (Greatest-Solution Structure):** Every greatest solution $G = (G_1, \dots, G_N)$ of $\mathcal{E}$ (with compatible partition $(I_0, I_{\mathrm{fin}}, I_\infty)$) satisfies:
1. $G_j = [a_j, \infty)$ is a **pure ray** for every $j \in I_\infty$ (by Jeż–Okhotin Lemma 6.2: $G_j \subseteq G_j + \mathbb{N} = [a_j, \infty)$, and $G$ is greatest);
2. $a_i := \min(G_i) \le M_a$ for every $i \in I_{\mathrm{fin}} \cup I_\infty$;
3. $b_i := \max(G_i) - \min(G_i) \le W_N$ (hence $G_i \subseteq [0, B_{\mathrm{great}}]$) for every $i \in I_{\mathrm{fin}}$.

*Proof.*
- **(2):** If some $a_i > M_a$, Lemma 1.2(1) yields a decomposition $a = a^{(0)} + \sum \lambda_\ell u^{(\ell)}$ with some $\lambda_{\ell_0} \ge 1$ and $u^{(\ell_0)} \in \mathbb{N}^{I_{\mathrm{fin}} \cup I_\infty} \setminus \{0\}$. Setting $G'_i := G_i - u^{(\ell_0)}_i$ yields a valid solution of $\mathcal{E}$ (note $G'_j = [a_j - u^{(\ell_0)}_j, \infty)$ for $j \in I_\infty$). Pick $i_0$ with $u^{(\ell_0)}_{i_0} \ge 1$: then $\min(G'_{i_0}) = a_{i_0} - u^{(\ell_0)}_{i_0} < a_{i_0} = \min(G_{i_0})$, so $\min(G'_{i_0}) \in G'_{i_0} \setminus G_{i_0}$, hence $G' \not\subseteq G$, contradiction!
- **(3):** If some $b_i > W_N$ ($i \in I_{\mathrm{fin}}$), by the proof of Lemma 4.1 there is a gap split $I_{\mathrm{fin}} = S_{\mathrm{small}} \sqcup S_{\mathrm{big}}$ ($S_{\mathrm{big}} \neq \emptyset$) and a nonzero nonnegative diameter ray $r \in \mathbb{N}^{S_{\mathrm{big}}} \setminus \{0\}$ of $\mathcal{L}_{\mathrm{diam}}^{\mathrm{hom}}(0, r) = 0$. Setting $G'_i := G_i$ ($i \notin S_{\mathrm{big}}$) and $G'_j := a_j + [0, b_j + r_j]$ ($j \in S_{\mathrm{big}}$) solves $\mathcal{E}_{\mathrm{fin}}$ by Lemma 1.3(a) and solves $\mathcal{E}_{\mathrm{mix}}$ since $G'_k = [a_k, \infty)$ ($k \in I_\infty$) depends only on minima $(a_i)$. For $j_0$ with $r_{j_0} \ge 1$, $\max(G'_{j_0}) > \max(G_{j_0})$, so $G' \not\subseteq G$, contradiction! $\blacksquare$

Now consider the componentwise union $G^*_i := \bigcup_{S \in \mathrm{Sol}(\mathcal{E})} S_i$ ($i = 1, \dots, N$), and the following queries:
- $Q_{\mathrm{inf}}(i)$: *"Is $G^*_i$ infinite?"* Notice $G^*_i$ is infinite **iff** either: (i) there exists a solution $S$ with $i \in I_\infty(S)$ (checked via Lemma 6.2 + Theorem 1 in $\mathsf{NEXPTIME}$), or (ii) there exists a solution with $i \in I_{\mathrm{fin}}$ and a min-ray $u$ with $u_i \ge 1$ (Lemma 4.1(A1) with $u_i \ge 1$), or (iii) there exists a Lemma 4.1(A2) diameter-gap witness with $i \in S_{\mathrm{big}}$ and a ray $r$ with $r_i \ge 1$. *(Indeed, if $G^*_i$ is infinite with no solution having $i \in I_\infty$, then either $a_i > M_a$ occurs — forcing a min-ray $u^{(\ell_0)}$ with $u^{(\ell_0)}_i \ge 1$ in $a = a^{(0)} + \sum \lambda_\ell u^{(\ell)}$ — or $b_i > W_N$ occurs — forcing $i \in S_{\mathrm{big}}$ and a diameter ray $r^{(\ell_0)}$ with $r^{(\ell_0)}_i \ge 1$ in $b_{\mathrm{big}} = b_{\mathrm{big}}^{(0)} + \sum \lambda_\ell r^{(\ell)}$!)* Thus $Q_{\mathrm{inf}}(i) \in \mathsf{NEXPTIME}$, and whenever $Q_{\mathrm{inf}}(i) = \mathrm{NO}$, **every** solution $S$ satisfies $S_i \subseteq [0, B_{\mathrm{great}}]$!
- $Q_{\mathrm{mem}}(i, x)$ (for $x \in [0, B_{\mathrm{great}}]$): *"Does there exist a solution $S$ of $\mathcal{E}$ with $x \in S_i$?"* Set $P_0^{\mathrm{g}} := B_{\mathrm{great}} + D_0 + 2$, $P_{t+1}^{\mathrm{g}} := 6 P_t^{\mathrm{g}} + 2 D_0 + 6$ ($t = 0, \dots, N - 1$), $M'_a(\mathrm{g}) := 3^{N+1}(N + 1)(B_{\mathrm{great}} + D_0 + 2)$, and $B'_{\mathrm{great}} := M'_a(\mathrm{g}) + 3^{2N} \cdot 2 N (2 P_N^{\mathrm{g}} + 2 B_{\mathrm{great}} + D_0 + 7) + B_{\mathrm{ex}} + H_0 \le 2^{\mathrm{poly}(s)}$ (note $B'_{\mathrm{great}} \ge \max(M_a + B_{\mathrm{ex}}, B_{\mathrm{great}})$). We claim $Q_{\mathrm{mem}}(i, x)$ holds iff there exists a finite/ray solution $S'$ with finite components in $[0, B'_{\mathrm{great}}]$, **ray starts $\le B_{\mathrm{great}}$**, and $x \in S'_i$:
  - If $S$ has $i \in I_\infty(S)$ (so $a_i = \min S_i \le x$): apply Lemma 1.2(1) directly to the unconstrained min-system $\mathcal{L}_{\min}$ to decompose $a = a^{(0)} + \sum \lambda_\ell u^{(\ell)}$; since $u^{(\ell)} \ge 0$, we have $a^{(0)} \le a$ coordinatewise, hence $a^{(0)}_i \le a_i \le x$ **and** $\|a^{(0)}\|_\infty \le M_a \le B_{\mathrm{great}}$ for every ray start simultaneously. Replacing $I_\infty(S)$ by pure rays $[a^{(0)}_j, \infty)$ (Lemma 6.2) and bounding $I_{\mathrm{fin}}(S)$ inside $[0, B_{\mathrm{ex}}]$ (Theorem 1) produces a valid finite/ray solution $S'$ with finite components in $[0, M_a + B_{\mathrm{ex}}] \subseteq [0, B'_{\mathrm{great}}]$, all ray starts $\le M_a \le B_{\mathrm{great}}$, and $x \in [a^{(0)}_i, \infty) = S'_i$.
  - If $S$ has $i \in I_{\mathrm{fin}}(S)$: first apply Jeż–Okhotin Lemma 6.1 to prune $I_\infty(S) \mapsto \emptyset$, yielding a **purely finite** solution (zero rays) with $x \in S_i$, and then apply the exact analogue of Lemma 5.2(1) ($M'_a(\mathrm{g})$ + Lemma 1.3(b)) to obtain a purely finite solution $S' \subseteq [0, B'_{\mathrm{great}}]^N$ (vacuously satisfying ray starts $\le B_{\mathrm{great}}$) with $x \in S'_i$.
  Thus $Q_{\mathrm{mem}}(i, x) \in \mathsf{NEXPTIME}$.

**$\mathsf{EXP}^{\mathsf{NEXPTIME}}_{\parallel}$ Algorithm for `Greatest`:** Ask in ONE parallel round: `Existence`($\mathcal{E}$), $Q_{\mathrm{inf}}(i)$ ($1 \le i \le N$), and $Q_{\mathrm{mem}}(i, x)$ ($1 \le i \le N,\; 0 \le x \le B_{\mathrm{great}}$). If `Existence` is NO, reject. For each $i$:
- If $Q_{\mathrm{inf}}(i) = \mathrm{YES}$: if $Q_{\mathrm{mem}}(i, x) = \mathrm{NO}$ for all $x \le B_{\mathrm{great}}$, reject (impossible by Lemma 5.3(2)); otherwise let $a^*_i := \min\{x \le B_{\mathrm{great}} : Q_{\mathrm{mem}}(i, x) = \mathrm{YES}\}$ and set $G_i := [a^*_i, \infty)$.
- If $Q_{\mathrm{inf}}(i) = \mathrm{NO}$: set $G_i := \{x \in [0, B_{\mathrm{great}}] : Q_{\mathrm{mem}}(i, x) = \mathrm{YES}\}$.
Deterministically check whether $(G_1, \dots, G_N)$ solves $\mathcal{E}$ (note checking $G_a = G_b + G_c$ with finite sets $\subseteq [0, B_{\mathrm{great}}]$ and pure rays $[a_j, \infty)$ takes $O(M B_{\mathrm{great}}^2) = 2^{\mathrm{poly}(s)}$ time).
- *Correctness:* If $\mathcal{E}$ has a greatest solution $G^{\max}$, then $G^{\max} = G^*$ satisfies Lemma 5.3, so $G = G^{\max}$ solves $\mathcal{E}$ and the algorithm accepts. Conversely, if $G$ solves $\mathcal{E}$, then for every solution $S$ of $\mathcal{E}$ and every $i$: if $Q_{\mathrm{inf}}(i) = \mathrm{YES}$, no solution has any element $< a^*_i$, so $S_i \subseteq [a^*_i, \infty) = G_i$; if $Q_{\mathrm{inf}}(i) = \mathrm{NO}$, every solution satisfies $S_i \subseteq [0, B_{\mathrm{great}}]$, so $S_i \subseteq G_i$. Thus $G$ is the greatest solution of $\mathcal{E}$.

**Membership `Greatest` $\in \mathsf{LMod}_{\mathrm{EXP}}$:** Flipping all bits $w \mapsto \mathbf{1} - w$, $\mathsf{LMod}_{\mathrm{EXP}}$ is identical to deciding whether a deterministic $2^{\mathrm{poly}(s)}$-time witness set $\{w \in \{0, 1\}^{2^{\mathrm{poly}(s)}} : V(\mathcal{E}, w) = 1\}$ has a **componentwise-greatest** element. Set $B''_{\mathrm{great}} := (H_0 + 1)(B'_{\mathrm{great}} + 1) \le 2^{\mathrm{poly}(s)}$. Define a candidate string $w$ to encode, for each $i \in \{1, \dots, N\}$, membership bits $(w_{i, x})_{x \in [0, B''_{\mathrm{great}}]}$ and a ray-flag bit $u_i \in \{0, 1\}$, together with one global pair of bits $(z_0, z_1) \in \{0, 1\}^2$. Let $V(\mathcal{E}, w) = 1$ iff $(w_{i, x}, u_i)_{i=1}^N$ encodes a valid finite/ray solution $S$ of $\mathcal{E}$ (where $u_i = 0$ encodes a finite set $S_i \subseteq [0, B''_{\mathrm{great}}]$ and $u_i = 1$ encodes a pure ray $S_i = [a_i, \infty)$ with $a_i \le B''_{\mathrm{great}}$ and $w_{i, x} = \mathbf{1}[x \ge a_i]$) satisfying one of the two regimes:
- **Interior regime:** every finite component satisfies $S_i \subseteq [0, B'_{\mathrm{great}}]$, every ray satisfies $a_i \le B_{\mathrm{great}}$, and $(z_0, z_1) = (1, 1)$;
- **Overflow regime:** at least one finite component has $\max(S_i) \in (B'_{\mathrm{great}}, B''_{\mathrm{great}}]$ or at least one ray has $a_i \in (B_{\mathrm{great}}, B''_{\mathrm{great}}]$, and $(z_0, z_1) \in \{(1, 0), (0, 1)\}$.

*Exact equivalence:*
- $(\Rightarrow)$: If $\mathcal{E}$ has a greatest solution $G^{\max}$, by Lemma 5.3 every finite component lies in $[0, B_{\mathrm{great}}] \subseteq [0, B'_{\mathrm{great}}]$ and every ray has $a_j \le B_{\mathrm{great}}$. Thus $w(G^{\max})$ lies in the interior regime with $(z_0, z_1) = (1, 1)$ and dominates every accepted $w(S)$: indeed, if $S$ has any finite element $x \in S_i$ with $x > B'_{\mathrm{great}}$, then $x \in G^{\max}_i$ forces $i \in I_\infty(G^{\max})$, so $G^{\max}_i = [a_i, \infty)$ has $u_i = 1 \ge 0$ and $w_{i, x} = 1$ for all $x \in [a_i, B''_{\mathrm{great}}]$.
- $(\Leftarrow)$: Suppose $w^*$ is the componentwise-greatest element of $\{w : V(\mathcal{E}, w) = 1\}$. Every overflow solution is accepted with both $(1, 0)$ and $(0, 1)$ (incomparable), so $w^*$ must lie in the interior regime, i.e., $w^* = w(G)$ with $(z_0, z_1) = (1, 1)$, all finite components of $G$ in $[0, B'_{\mathrm{great}}]$, and all rays of $G$ having $a_j \le B_{\mathrm{great}}$. Now check every component $i$:
  - If $i \in I_\infty(G)$ ($G_i = [a_i, \infty)$): no solution $S$ of $\mathcal{E}$ can contain any $x < a_i$ in $S_i$, since $Q_{\mathrm{mem}}(i, x)$ would produce an interior solution $S'$ with $x \in S'_i$, contradicting $w(S') \le w(G)$. Hence $S_i \subseteq G_i$ for all solutions $S$.
  - If $i \notin I_\infty(G)$ (so $u_i(G) = 0$ and $G_i \subseteq [0, B'_{\mathrm{great}}]$): we must have $Q_{\mathrm{inf}}(i) = \mathrm{NO}$. Indeed: (i) if any solution had $i \in I_\infty(S)$, Lemma 6.2 + Theorem 1 would produce an interior ray solution $S'$ with $u_i(S') = 1 > 0 = u_i(G)$, contradiction; (ii) if Lemma 4.1(A1) gave a min-ray $u \in [0, H_0]^{I_{\mathrm{fin}} \cup I_\infty}$ with $u_i \ge 1$ on an interior base solution $S^{(0)}$, then setting $t^* := B'_{\mathrm{great}} + 1 - \max(S^{(0)}_i) \in [1, B'_{\mathrm{great}} + 1]$ shifts $S^{(0)}$ by $t^* u$ to a valid finite/ray solution $S^{(t^*)}$ with every finite component $\le B'_{\mathrm{great}} + t^* H_0 \le B''_{\mathrm{great}}$, every ray start $\le B_{\mathrm{great}} + t^* H_0 \le B''_{\mathrm{great}}$, and $\max(S^{(t^*)}_i) > B'_{\mathrm{great}}$, so $S^{(t^*)}$ is accepted in the overflow regime with $w_{i, x} = 1$ at $x = \max(S^{(t^*)}_i) > B'_{\mathrm{great}}$ where $w(G)$ has $0$, contradiction; (iii) if Lemma 4.1(A2) gave a diameter-gap ray $r \in [0, H_0]^{S_{\mathrm{big}}}$ with $r_i \ge 1$ on an interior base solution $S^{(0)}$, the same $t^* \le B'_{\mathrm{great}} + 1$ produces an accepted overflow solution with $w_{i, x} = 1$ at $x > B'_{\mathrm{great}}$, contradiction. Since $Q_{\mathrm{inf}}(i) = \mathrm{NO}$, every solution $S$ of $\mathcal{E}$ satisfies $S_i \subseteq [0, B_{\mathrm{great}}]$, and for every $x \in S_i$, $Q_{\mathrm{mem}}(i, x)$ produces an interior solution $S'$ with $x \in S'_i$, forcing $x \in G_i$.
  Hence $G$ is the greatest solution of $\mathcal{E}$, proving **`Greatest` $\in \mathsf{LMod}_{\mathrm{EXP}}$**. $\blacksquare$

### 5.3 Proof of Theorem 5 (Relativization Barrier: $\exists O,\; \mathsf{NP}^O \not\subseteq \mathsf{LMod}^O$ and $\mathsf{NEXP}^O \not\subseteq \mathsf{LMod}_{\mathrm{EXP}}^O$)

Let $L^O := \{1^n : O \cap \{0, 1\}^n \neq \emptyset\} \in \mathsf{NP}^O$. We construct an oracle $O \subseteq \{0, 1\}^*$ in stages $k = 1, 2, \dots$ to diagonalize against all polynomial-time oracle verifiers $V_1, V_2, \dots$ (where $V_k^O(x, z)$ runs in time $q_k(|x|)$ on $z \in \{0, 1\}^{m_k(|x|)}$, with $m_k, q_k$ polynomials) deciding $L^O \in \mathsf{LMod}^O$.

**Key Diagonalization Lemma:** Fix $n, m, q \ge 1$ with $2^n > (m + 1)(q + 1)^2 \cdot (m q + q + 2)$, and let $V^A(z)$ be any deterministic oracle machine ($z \in \{0, 1\}^m$) making at most $q$ queries to $A \subseteq \{0, 1\}^n$ on each input $z$. Let $S(A) := \{z \in \{0, 1\}^m : V^A(z) = 1\}$. Then it is **impossible** that for every $A \subseteq \{0, 1\}^n$,
$$S(A) \text{ has a componentwise-least element} \quad \Longleftrightarrow \quad A \neq \emptyset.$$

*Proof.* Suppose for contradiction that the equivalence holds for all $A \subseteq \{0, 1\}^n$. Set $K := (m + 1)(q + 1)^2$. We iteratively construct $K$ pairwise disjoint nonempty subsets $A^{(1)}, \dots, A^{(K)} \subseteq \{0, 1\}^n$, each of size $|A^{(j)}| \le m q + 1$, together with $z^{(j)} \in \{0, 1\}^m$ and $Q^{(j)} := \mathrm{Queries}(V^{A^{(j)}}(z^{(j)}))$ ($|Q^{(j)}| \le q$), as follows:

At stage $j \in \{1, \dots, K\}$, define the untouched universe
$$U_j := \{0, 1\}^n \setminus \bigcup_{i=1}^{j-1} \bigl(A^{(i)} \cup Q^{(i)}\bigr).$$
Since $|\bigcup_{i < j} (A^{(i)} \cup Q^{(i)})| < K (m q + q + 1) < 2^n$, $U_j$ is nonempty. Pick any $y \in U_j$ and set $A_{j, 0} := \{y\}$. For $t = 0, 1, \dots$:
- Since $A_{j, t} \neq \emptyset$, $S(A_{j, t})$ has a least element $z_{j, t} \in \{0, 1\}^m$. Let $Q_{j, t} := \mathrm{Queries}(V^{A_{j, t}}(z_{j, t}))$ ($|Q_{j, t}| \le q$).
- Ask whether there exists a subset $B \subseteq U_j \setminus (A_{j, t} \cup Q_{j, t})$ such that the least element $z'$ of $S(A_{j, t} \cup B)$ satisfies $z' < z_{j, t}$ (strictly smaller coordinatewise).
  - If **YES**: define $B_0 := B \cap \mathrm{Queries}(V^{A_{j, t} \cup B}(z'))$ ($|B_0| \le q$), and set $A_{j, t+1} := A_{j, t} \cup B_0 \subseteq U_j$. Every query made by $V^{A_{j, t} \cup B}(z')$ receives the identical answer from $A_{j, t} \cup B_0$, so $V^{A_{j, t} \cup B_0}(z') = 1$, hence $z' \in S(A_{j, t+1})$. Since $A_{j, t+1} \neq \emptyset$, $S(A_{j, t+1})$ has a least element $z_{j, t+1} \le z' < z_{j, t}$, strictly decreasing the Hamming weight $|z_{j, t}| \in \{0, 1, \dots, m\}$.
  - If **NO**: halt the inner loop and set $(A^{(j)}, z^{(j)}, Q^{(j)}) := (A_{j, t}, z_{j, t}, Q_{j, t})$.
Since the Hamming weight $|z_{j, t}|$ can drop at most $m$ times, the loop halts with $t \le m$, so $1 \le |A^{(j)}| \le m q + 1$ and $|Q^{(j)}| \le q$. Moreover, for **every** $B \subseteq U_j \setminus (A^{(j)} \cup Q^{(j)})$, $B \cap Q^{(j)} = \emptyset$ implies $z^{(j)} \in S(A^{(j)} \cup B)$, so the least element of $S(A^{(j)} \cup B)$ is $\le z^{(j)}$, and by the halting condition cannot be $< z^{(j)}$; hence **$z^{(j)}$ is the least element of $S(A^{(j)} \cup B)$**.

Now define the undirected graph $G$ on $\{1, \dots, K\}$ with edge $\{i, j\}$ ($i < j$) iff $Q^{(j)} \cap A^{(i)} \neq \emptyset$. Because $A^{(1)}, \dots, A^{(K)}$ are pairwise disjoint and $|Q^{(j)}| \le q$, each vertex $j$ has at most $q$ neighbors $i < j$. Hence $G$ is $q$-degenerate (greedily $(q + 1)$-colorable), so $G$ contains an independent set $I = \{i_1 < i_2 < \dots < i_L\}$ of size $L \ge \lceil K / (q + 1) \rceil = (m + 1)(q + 1)$.

For any $1 \le a < b \le L$:
1. $A^{(i_b)} \subseteq U_{i_b} \subseteq U_{i_a} \setminus (A^{(i_a)} \cup Q^{(i_a)})$, so by the halting property of stage $i_a$, $z^{(i_a)}$ is the least element of $S(A^{(i_a)} \cup A^{(i_b)})$.
2. Since $\{i_a, i_b\} \notin E(G)$, $Q^{(i_b)} \cap A^{(i_a)} = \emptyset$, so $V^{A^{(i_a)} \cup A^{(i_b)}}(z^{(i_b)}) = V^{A^{(i_b)}}(z^{(i_b)}) = 1$, i.e., $z^{(i_b)} \in S(A^{(i_a)} \cup A^{(i_b)})$.
Therefore $z^{(i_a)} \le z^{(i_b)}$ for all $a < b$, forming a weakly increasing chain $z^{(i_1)} \le z^{(i_2)} \le \dots \le z^{(i_L)}$ in $\{0, 1\}^m$. Since Hamming weight takes at most $m + 1$ values $\{0, 1, \dots, m\}$, by the pigeonhole principle at least $q + 1$ elements of the chain share the same Hamming weight and are therefore **identical**:
$$z^{(r_1)} = z^{(r_2)} = \dots = z^{(r_{q+1})} =: z^* \qquad (r_1 < \dots < r_{q+1} \text{ in } I).$$

Finally, evaluate $S(\emptyset)$:
- $V^\emptyset(z^*)$ makes at most $q$ queries; since $A^{(r_1)}, \dots, A^{(r_{q+1})}$ are $q + 1$ pairwise disjoint sets, some $A^{(r_c)}$ avoids $\mathrm{Queries}(V^\emptyset(z^*))$, giving $V^\emptyset(z^*) = V^{A^{(r_c)}}(z^*) = 1$, so **$z^* \in S(\emptyset)$**.
- For every $w \in S(\emptyset)$, $V^\emptyset(w)$ makes at most $q$ queries, so some $A^{(r_d)}$ avoids $\mathrm{Queries}(V^\emptyset(w))$, giving $V^{A^{(r_d)}}(w) = V^\emptyset(w) = 1$, hence $w \in S(A^{(r_d)})$; since $z^*$ is the least element of $S(A^{(r_d)})$, **$z^* \le w$**.
Thus $z^*$ is the least element of $S(\emptyset)$, contradicting that $S(\emptyset)$ has no least element! $\blacksquare$

**Completing Theorem 5:** Standard stage-by-stage diagonalization on rapidly growing lengths $n_1 < n_2 < \dots$ (choosing $n_k$ larger than all query lengths of stages $1, \dots, k - 1$ and satisfying $2^{n_k} > (m_k(n_k) + 1)(q_k(n_k) + 1)^2 (m_k(n_k) q_k(n_k) + q_k(n_k) + 2)$) applies the Key Diagonalization Lemma to pick $O \cap \{0, 1\}^{n_k} \in 2^{\{0, 1\}^{n_k}}$ spoiling $V_k$ on $1^{n_k}$, producing $O$ with $L^O \in \mathsf{NP}^O \setminus \mathsf{LMod}^O$. Replacing polynomial bounds $(m_k(n), q_k(n))$ by exponential bounds $(2^{n^k}, 2^{n^k})$ on $L_{\mathrm{EXP}}^O := \{1^n : O \cap \{0, 1\}^{2^n} \neq \emptyset\} \in \mathsf{NEXP}^O$ (where $2^{2^n}$ strictly dominates $(2^{n^k} + 1)^5$ for sufficiently large $n$) yields an oracle $O'$ (or simultaneously diagonalizing both lists yields a single oracle $O$) with $\mathsf{NP}^O \not\subseteq \mathsf{LMod}^O$ and $\mathsf{NEXP}^O \not\subseteq \mathsf{LMod}_{\mathrm{EXP}}^O$. $\blacksquare$

---

## Independent Verification

All algebraic identities, Track-16 encodings ($E_0$, validity, $F_0$–$F_3$, $C_0$, $C_1$, Union, Addition, Complementation+Reversal, Mask Intersection), end-to-end parsimonious $2 \times 2$ Domino Tiling and monotone `3-CNF` `CWA-CONS` reductions, Lemma 1.3 (Interval-Gap, Prefix-Preserving Gap, and $J_{\min}$ Hole-Punching), Lemma 4.2–4.4 (counterexamples to naive `Finiteness`, Truncation Identity, $V_{\mathrm{free}}$ dichotomy, and $W_{\mathrm{bdd}}$ prime-period compression), and the original `scout-5` Lemmas 6.1–6.2 / Theorem 6.3 checks are mechanically verified with **pure exact integer arithmetic** (zero floating-point operations, AST-audited) by:

```bash
.venv/bin/python -B -W error -u targets/jez-okhotin-stacs2009.1806-nat-eq-finite-const-complexity/verify.py
```
