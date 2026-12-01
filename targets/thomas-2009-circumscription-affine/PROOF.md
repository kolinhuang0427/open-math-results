# Proof: Circumscriptive Inference of an Affine $B$-Formula is in $\mathrm{P}$

**Status:** Complete proof and deterministic polynomial-time algorithm with exact zero-float mechanical verification ([`verify.py`](verify.py)).

## 1. Theorem Statement

Let $B$ be a finite set of Boolean functions satisfying $\mathrm{L}_2 \subseteq [B] \subseteq \mathrm{L}$ in Post's lattice (that is, $[B] \in \{\mathrm{L}_2, \mathrm{L}_0, \mathrm{L}_1, \mathrm{L}_3, \mathrm{L}\}$). Then the propositional circumscriptive inference problem for sets of $B$-formulae with a $B$-formula query—given a finite set $\Gamma \subseteq \mathcal{L}(B)$, a formula $\varphi \in \mathcal{L}(B)$, and a partition $(P, Q, Z)$ of $V = \mathrm{Vars}(\Gamma \cup \{\varphi\})$, decide whether $\Gamma \models_{(P,Z)} \varphi$—belongs to $\mathrm{P}$ (sharpening the known bounds from $\oplus\mathrm{L}$-hard and in $\mathrm{coNP}$ to $\mathrm{P}$).

This resolves the open classification gap in Michael Thomas (*LPNMR 2009* / *Theory of Computing Systems* **50**(3):401–419, 2012), restated in `arXiv:1009.1990v1` (`nml_survey.tex` `L933–939`), `arXiv:1006.4923v1` (`abduction.tex` `L1613`), and `arXiv:2603.05055v1` (`main.tex` `L2316–2320`).

## 2. Structural Insight: Why Clauses Are $\mathrm{coNP}$-Complete While $B$-Formulae Collapse to $\mathrm{P}$

When $\varphi$ is a clause, its negation $\neg\varphi$ is a conjunction of literals of arbitrary length, cutting out an affine subspace of arbitrary codimension; Durand–Hermann (2003) and Thomas (2009/2012) show that testing whether a general affine subspace contains a $(P,Z)$-minimal model of $\Gamma$ is $\mathrm{NP}$-complete.

By contrast, when $[B] \subseteq \mathrm{L}$, **every** formula $\psi \in \mathcal{L}(B)$ evaluates over $\mathbb{F}_2$ to a **single affine linear function** $c_\psi^T x \oplus e_\psi$. Thus $\neg\varphi$ cuts $\mathrm{Sol}(\Gamma)$ by **at most a single hyperplane** (codimension $\le 1$). When this hyperplane slices the minimization subspace $W$ into a codimension-$1$ subspace $W' = W \cap L'$, every column basis $I$ of a generator matrix $G_W$ of $W$ makes $W'|_I$ a hyperplane in $\mathbb{F}_2^I$. Consequently, avoiding $W \setminus \{0\}$ while lying in the counterexample coset decomposes into at most $|P|+1$ independent **unweighted $\mathbb{F}_2$-linear matroid intersection** tests, each decidable in deterministic polynomial time (Edmonds 1970).

---

## 3. Complete Proof

Let $(\Gamma, \varphi, P, Q, Z)$ be an instance with $V = \mathrm{Vars}(\Gamma \cup \{\varphi\})$, $n = |V|$, and $m = |P|$. Identify truth assignments $\sigma : V \to \{0,1\}$ with vectors $x \in \mathbb{F}_2^V$ and $\sigma \cap P$ with $\mathrm{supp}(\pi_P(x)) \subseteq P$.

### Step 1: Translation to $\mathbb{F}_2$-Linear Algebra
Since $B$ is a finite subset of the affine clone $\mathrm{L}$, each connective $g \in B$ of arity $r$ satisfies $g(y_1,\dots,y_r) \equiv c_g \oplus \bigoplus_{j \in I_g} y_j \pmod 2$ for a fixed finite pair $(c_g, I_g)$. Evaluating the syntax trees of $\varphi$ and every $\psi \in \Gamma$ bottom-up over $\mathbb{F}_2^V \times \mathbb{F}_2$ in deterministic polynomial time yields a matrix $A \in \mathbb{F}_2^{s \times n}$, vector $b \in \mathbb{F}_2^s$, row vector $c \in \mathbb{F}_2^n$, and scalar $d \in \mathbb{F}_2$ such that:
- $\sigma \models \Gamma \iff A x = b$ over $\mathbb{F}_2$,
- $\sigma \models \varphi \iff c^T x = d$ over $\mathbb{F}_2$.

Define the complementary (counterexample) problem: $\Gamma \not\models_{(P,Z)} \varphi$ iff there exists $x \in \mathbb{F}_2^n$ such that $Ax = b$, $c^T x = d \oplus 1$, and $x$ is $(P,Z)$-minimal in $\mathrm{Sol}(Ax = b)$.

### Step 2: Characterization of $(P,Z)$-Minimality on $\pi_P(\mathrm{Sol}(Ax=b))$
Let $K = \ker(A) \subseteq \mathbb{F}_2^n$, $K_Q = \{w \in K : \pi_Q(w) = 0\}$, and define the linear subspaces of $\mathbb{F}_2^P$:
$$L_P := \pi_P(K), \qquad W := \pi_P(K_Q) \subseteq L_P.$$
**Lemma 1.** *An assignment $x \in \mathrm{Sol}(Ax=b)$ is $(P,Z)$-minimal in $\mathrm{Sol}(Ax=b)$ if and only if for every $w \in W \setminus \{0\}$, $\mathrm{supp}(w) \not\subseteq \mathrm{supp}(\pi_P(x))$. Equivalently, if $G_W \in \mathbb{F}_2^{k \times m}$ has rows forming a basis of $W$ ($k = \dim W$), then $x$ is $(P,Z)$-minimal iff $P \setminus \mathrm{supp}(\pi_P(x))$ contains a column basis $I \subseteq P$ of $G_W$ (meaning $|I| = k$ and $\mathrm{rank}_{\mathbb{F}_2}(G_W[:, I]) = k$).*

*Proof.* Every $y \in \mathrm{Sol}(Ax=b)$ with $\pi_Q(y) = \pi_Q(x)$ has the form $y = x \oplus \tilde{w}$ for some $\tilde{w} \in K_Q$. Now $\pi_P(y) \subsetneq \pi_P(x)$ (as indicator sets, i.e., $\mathrm{supp}(\pi_P(x) \oplus \pi_P(\tilde{w})) \subsetneq \mathrm{supp}(\pi_P(x))$) holds if and only if $\pi_P(\tilde{w}) \neq 0$ and $\mathrm{supp}(\pi_P(\tilde{w})) \subseteq \mathrm{supp}(\pi_P(x))$. Letting $w = \pi_P(\tilde{w}) \in W$, we see $x$ fails $(P,Z)$-minimality iff $\exists w \in W \setminus \{0\}$ with $\mathrm{supp}(w) \subseteq \mathrm{supp}(\pi_P(x))$. Letting $S = P \setminus \mathrm{supp}(\pi_P(x)) = \{i \in P : x_i = 0\}$, the condition $\mathrm{supp}(w) \subseteq \mathrm{supp}(\pi_P(x))$ says $w|_S = 0$. Thus avoiding $W \setminus \{0\}$ means the restriction map $W \to \mathbb{F}_2^S$, $w \mapsto w|_S$, has trivial kernel, which holds iff $\mathrm{rank}(G_W[:, S]) = k$, i.e., $S$ contains a column basis $I$ of $G_W$. $\square$

### Step 3: Trivial Cases
Solve via Gaussian elimination over $\mathbb{F}_2$:
1. If $V' := \{x \in \mathbb{F}_2^n : Ax = b,\; c^T x = d \oplus 1\}$ is empty, no counterexample exists, so $\Gamma \models_{(P,Z)} \varphi$ (`True`).
2. Otherwise pick $x_0' \in V'$, set $u_0 := \pi_P(x_0')$, and check if $m = |P| = 0$: if so, $x_0'$ is trivially $(P,Z)$-minimal, so return `False`.
3. Compute a basis of $K_P := \{w \in K : \pi_P(w) = 0\}$. If $K_P \not\subseteq \ker(c)$ (i.e., $\exists w \in K_P$ with $c^T w = 1$), then for **every** $p \in \pi_P(\mathrm{Sol}(Ax=b))$ there is an extension $x \in \mathrm{Sol}(Ax=b)$ with $\pi_P(x) = p$ and $c^T x = d \oplus 1$; picking a minimal-weight vector in $\pi_P(\mathrm{Sol}(Ax=b))$ (or any vector minimizing $|p|$) yields a $(P,Z)$-minimal element in $V'$, so return `False`.
4. Henceforth $K_P \subseteq \ker(c)$, so on $\mathrm{Sol}(Ax=b)$, $c^T x$ depends solely on $\pi_P(x)$, and $\pi_P(V') = u_0 + L'$ where $L' := \pi_P(K \cap \ker(c)) \subseteq L_P$.
5. Compute a basis of $W$ and test whether $W \subseteq L'$. If $W \subseteq L'$ (including $W = \{0\}$), then taking any vector $p \in u_0 + W$ of minimal Hamming weight (which cannot exceed any vector $p \oplus w$ for $w \in W \setminus \{0\}$, so avoids $W \setminus \{0\}$) satisfies $p \in u_0 + W \subseteq u_0 + L' = \pi_P(V')$, giving a $(P,Z)$-minimal element of $V'$; return `False`.

### Step 4: Reduction of the Remaining Case to Matroid Intersection
In the sole remaining case, $V' \neq \emptyset$, $K_P \subseteq \ker(c)$, and $W \not\subseteq L'$. Since $\dim(L_P / L') \le 1$, we have $\dim(L_P / L') = 1$, $W' := W \cap L'$ has dimension $k - 1$ inside $W$ ($k = \dim W \ge 1$), and choosing any $w_0 \in W \setminus L'$ gives $W = W' \oplus \mathrm{span}(w_0)$. Fix an ordered basis $G_{W'} \in \mathbb{F}_2^{(k-1) \times m}$ of $W'$, and choose a complement $T \subseteq L'$ such that $L' = W' \oplus T$, with basis $t_1, \dots, t_r \in \mathbb{F}_2^m$ ($0 \le r \le m - k + 1$).

By Lemma 1, $\Gamma \not\models_{(P,Z)} \varphi$ iff there exist a column basis $I \subseteq P$ of $A_0 := \binom{G_{W'}}{w_0}$ (which spans $W$) and vectors $v \in W'$, $t \in T$ such that $(u_0 \oplus v \oplus t)|_I = 0$, equivalently:
$$\exists I \subseteq P \text{ with } |I| = k,\; \det_{\mathbb{F}_2}(A_0[:, I]) = 1,\; \text{and } u_0|_I \in (W'|_I) + (T|_I).$$

**Lemma 2.** *Define $(r+1)$ matrices $B_0, B_1, \dots, B_r \in \mathbb{F}_2^{k \times m}$ by*
$$B_0 := \begin{pmatrix} G_{W'} \\ w_0 \oplus u_0 \end{pmatrix}, \qquad B_j := \begin{pmatrix} G_{W'} \\ t_j \end{pmatrix} \quad (1 \le j \le r).$$
*Then a subset $I \subseteq P$ of size $k$ satisfies $\det_{\mathbb{F}_2}(A_0[:, I]) = 1$ and $u_0|_I \in (W'|_I) + (T|_I)$ if and only if there exists $j \in \{0, 1, \dots, r\}$ such that $I$ is a common basis (equivalently, common independent set of size $k$) of the two $\mathbb{F}_2$-linear matroids $M(A_0)$ and $M(B_j)$ (i.e., $\det_{\mathbb{F}_2}(A_0[:, I]) = \det_{\mathbb{F}_2}(B_j[:, I]) = 1$).*

*Proof.* Fix any $I \subseteq P$ of size $k$ with $\det_{\mathbb{F}_2}(A_0[:, I]) = 1$. Since $A_0 = \binom{G_{W'}}{w_0}$ is nonsingular on $I$, the first $k-1$ rows $G_{W'}[:, I]$ are linearly independent, so $H_I := W'|_I$ is a hyperplane (dimension $k-1$) of $\mathbb{F}_2^I$, and $w_0|_I \notin H_I$. Hence there is a unique nonzero linear functional $n_I \in (\mathbb{F}_2^I)^*$ with $\ker(n_I) = H_I$, which necessarily satisfies $n_I(w_0|_I) = 1$, and for any $y \in \mathbb{F}_2^I$:
$$n_I(y) = 1 \iff y \notin H_I \iff \det_{\mathbb{F}_2}\!\begin{pmatrix} G_{W'}[:, I] \\ y \end{pmatrix} = 1.$$
Now $H_I + T|_I$ is a subspace containing the hyperplane $H_I$, so $H_I + T|_I = \mathbb{F}_2^I$ if $T|_I \not\subseteq H_I$ (i.e., $\exists j \in \{1,\dots,r\}$ with $t_j|_I \notin H_I \iff \det(B_j[:, I]) = 1$), and otherwise $H_I + T|_I = H_I$, in which case $u_0|_I \in H_I + T|_I \iff u_0|_I \in H_I \iff n_I(u_0|_I) = 0$. By linearity of the determinant in the last row (and $n_I(w_0|_I) = 1$),
$$\det_{\mathbb{F}_2}(B_0[:, I]) = \det_{\mathbb{F}_2}\!\begin{pmatrix} G_{W'}[:, I] \\ w_0|_I \oplus u_0|_I \end{pmatrix} = \det_{\mathbb{F}_2}(A_0[:, I]) \oplus \det_{\mathbb{F}_2}\!\begin{pmatrix} G_{W'}[:, I] \\ u_0|_I \end{pmatrix} = 1 \oplus n_I(u_0|_I).$$
Thus $\det_{\mathbb{F}_2}(B_0[:, I]) = 1 \iff n_I(u_0|_I) = 0 \iff u_0|_I \in H_I$. Combining both cases, $u_0|_I \in H_I + T|_I$ holds iff $\det_{\mathbb{F}_2}(B_j[:, I]) = 1$ for at least one $j \in \{0, 1, \dots, r\}$. Since $M(A_0)$ has rank $k$ and each $M(B_j)$ has rank $\le k$, a subset $I$ has $\det(A_0[:, I]) = \det(B_j[:, I]) = 1$ iff $I$ is a common independent set of size $k$ in $M(A_0)$ and $M(B_j)$. $\square$

### Step 5: Complexity Analysis
Evaluating the syntax trees of $\Gamma \cup \{\varphi\}$ bottom-up over $\mathbb{F}_2^V \times \mathbb{F}_2$ to construct $(A, b, c, d)$ takes $O((|\Gamma| + |\varphi|) n)$ time (or $O(|\Gamma| + |\varphi| + s n)$ via top-down parity accumulation over active inputs $j \in I_g$). Computing $V'$, $K_P$, $W$, $W'$, and $T$ by Gaussian elimination over $\mathbb{F}_2$ takes $O((s + n) n^2)$ time. There are $r + 1 \le m + 1$ pairs $(M(A_0), M(B_j))$, each on ground set size $m \le n$ with rank $k \le m$, and Edmonds' unweighted matroid intersection algorithm finds a maximum common independent set of two $\mathbb{F}_2$-linear matroids using at most $k$ augmentations, each taking $O(m k^2 + m^2)$ bit operations over $\mathbb{F}_2$, contributing $(r+1) \cdot k \cdot O(m k^2 + m^2) = O(n^5)$ total. Thus the entire algorithm decides $\Gamma \models_{(P,Z)} \varphi$ in deterministic polynomial time $O((|\Gamma| + |\varphi|) n + s n^2 + n^5)$. $\square$
