# Deterministic NP-Completeness of Depth-3 $\mathbb{F}_2$-Arithmetic Formula Minimization ($\mathrm{Min}\Pi_3^A$) and Structural Results on Raviv's Depth-3 Truth-Table Minimization Problems

**Target:** Netanel Raviv, *"Truth Table Minimization of Computational Models"*, `arXiv:1306.3766v1` (2013), §3.1.1 (`PaperForArchive.tex`, ll. 458–465) and §3.3 (`PaperForArchive.tex`, ll. 1493–1497): exact complexity (`P` vs. `NP`-complete) of truth-table minimization for depth-3 unate/monotone formulas ($\mathrm{MinUnate}\Pi_3$, $\mathrm{MinUnate}\Sigma_3$, $\mathrm{minMon}\Pi_3$) and depth-3 $\mathbb{F}_2$-arithmetic formulas ($\mathrm{Min}\Sigma_3^A$, $\mathrm{Min}\Pi_3^A$).

---

## Executive Summary of Results

Raviv (`arXiv:1306.3766v1`, §3.3) identifies four depth-3 truth-table minimization problems as the principal open boundary beyond depth-2 formulas: $\mathrm{Min}\Pi_3^A$, $\mathrm{Min}\Sigma_3^A$, $\mathrm{MinUnate}\Pi_3$ (with its monotone specialization $\mathrm{minMon}\Pi_3$ in §3.1.1), and $\mathrm{MinUnate}\Sigma_3$.

1. **Main Result — Theorem 1 (Deterministic $\mathrm{NP}$-Completeness of $\mathrm{Min}\Pi_3^A$):**
   We completely settle $\mathrm{Min}\Pi_3^A$ by proving that **$\mathrm{Min}\Pi_3^A$ is $\mathrm{NP}$-complete under deterministic polynomial-time many-one reductions**. The same reduction proves $\mathrm{NP}$-completeness simultaneously under:
   - **variable-leaf size excluding constants** (Raviv's primary size measure in §3.2.5 and §3.3),
   - **total monomial / bottom-$\bigwedge$-gate count**, and
   - **total node / gate count** (both with and without counting constant leaves),
   via an explicit additive leaf-size gap of at least $759 L = \Omega(\log N)$ between YES and NO instances.
   The proof introduces an exact **Antichain–Hole Partition Characterization** of $\mathrm{Min}\Pi_3^A$ (Lemma 1), a self-contained degree-4 reduction for Graph 3-Coloring (Lemma 2), and an explicit integer-arithmetic **Method of Conditional Expectations** low-agreement block code (Lemma 3) with $L$ block-guard dummy elements that eliminate all unintended truth-table points without randomness or approximation gaps.

2. **Theorem 2 (Exact Exponential $\Pi_3^A$ Lower Bounds & Barrier Status for §3.3):**
   As an immediate corollary of Lemma 1, for every $1 \le k \le n$, the explicit negated threshold function $T_k^n(x) = \mathbf{1}_{|x| < k}$ has **exact** $\Pi_3^A$ monomial count $\binom{n}{k}$ and variable-leaf size $k \binom{n}{k}$ (hence $\Theta(\sqrt{n} \cdot 2^n)$ at $k = \lfloor n/2 \rfloor$), while $\mathrm{OR}_n(x) = \mathbf{1}_{|x| \ge 1}$ has **exact** $\Pi_3^A$ variable-leaf size $n \cdot 2^{n-1}$. Together with Grigoriev–Razborov (2000) for $\Sigma_3^A$ and Pitassi–Robere (2017) for monotone formulas, this shows that Raviv's §3.3 Valiant/Kabanets–Cai lower-bound barrier remark does not obstruct deterministic $\mathrm{NP}$-completeness for any of the four §3.3 models.

3. **Theorem 3 (Companion Structural Results for $\mathrm{MinUnate}\Pi_3/\Sigma_3$ and $\mathrm{Min}\Sigma_3^A$):**
   - **(a) Exact $O(n \cdot 2^n)$ Collapse of the Unate/Monotone Depth-3 Class:** $\mathrm{MinUnate}\Pi_3 \equiv_p \mathrm{MinMon}\Pi_3 \equiv_p \mathrm{MinMon}\Sigma_3 \equiv_p \mathrm{MinUnate}\Sigma_3$ under exact size-preserving $O(n \cdot 2^n)$-time reductions (preserving variable-leaf size, bottom-gate/term count, and total gate count).
   - **(b) Two-Way Incomparability of $\mathrm{Min}\Pi_3^A$ and $\mathrm{Min}\Sigma_3^A$:** Over $\mathbb{F}_2$, $\Pi_3^A$ and $\Sigma_3^A$ are genuinely incomparable (not duals): $\Sigma_3^A(\mathrm{OR}_n) = n$ whereas $\Pi_3^A(\mathrm{OR}_n) = n \cdot 2^{n-1}$ for every $n \ge 1$ (exponential separation), while $g_2(x_1, x_2, x_3, x_4) = (1 \oplus x_1 x_2)(1 \oplus x_3 x_4)$ satisfies $\Pi_3^A(g_2) = 4 < 6 \le \Sigma_3^A(g_2) = 8$ (strict factor-of-$2$ separation in the opposite direction).
   - **(c) Resolution-Closed Dual-Rail Characterization of $\mathrm{MinMon}\Sigma_3$:** For the dual-rail monotone embedding $F_S : \{0,1\}^{2m} \to \{0,1\}$ of any $S \subseteq \{0,1\}^m$, monotone CNFs $C \le F_S$ are in exact bijection with resolution-closed (all-prime-implicate) CNFs below $\mathbf{1}_S$.

4. **Scope Honesty (Open Remainder):**
   This work completely resolves $\mathrm{Min}\Pi_3^A$ (one of the four problems in Raviv §3.3) and collapses the two unate problems plus $\mathrm{minMon}\Pi_3$ to a single equivalence class. The exact complexity (`P` vs. `NP`-complete) of $\mathrm{Min}\Sigma_3^A$ and of $\mathrm{MinUnate}\Pi_3 \equiv_p \mathrm{MinMon}\Pi_3 \equiv_p \mathrm{MinMon}\Sigma_3 \equiv_p \mathrm{MinUnate}\Sigma_3$ remains open; Section 5 details the precise structural obstructions (top-gate $\bigoplus$ inter-factor cancellation for $\mathrm{Min}\Sigma_3^A$; absence of middle-gate cancellation and $O(k^2)$ path-merging for $\mathrm{MinMon}\Sigma_3$).

---

## 1. Preliminaries, Canonical $\Pi_3^A$ Formulas, and Membership in $\mathrm{NP}$

Throughout, we identify $\{0,1\}^n$ with the power set $2^{[n]}$ (writing $a \subseteq x$ iff $a_i \le x_i$ for all $i \in [n]$, $|x| = \sum_{i=1}^n x_i$, and $\bar{x} = [n] \setminus x$) and work over $\mathbb{F}_2$ (where $\oplus$ denotes addition mod $2$ and $\land$ / juxtaposition denotes multiplication). For $T \subseteq [n]$, let $M_T(x) \triangleq \prod_{i \in T} x_i$ (with $M_\emptyset \equiv 1$). Every Boolean function $Q : \mathbb{F}_2^n \to \mathbb{F}_2$ has a unique multilinear algebraic normal form (ANF)
$$Q(x) = \bigoplus_{T \subseteq [n]} c_T M_T(x), \qquad c_T = \bigoplus_{x \subseteq T} Q(x) \in \mathbb{F}_2,$$
with support $\mathrm{supp}(Q) \triangleq \{x \in \{0,1\}^n : Q(x) = 1\}$.

**Definition 1.1 ($\Pi_3^A$ formulas and size measures; Raviv 2013, §3.2.5 & §3.3).**
A *depth-3 $\Pi_3^A$ formula* over $\mathbb{F}_2$ on variables $x_1, \dots, x_n$ is a formula of the form
$$F(x) = \bigwedge_{j=1}^r P_j(x) = \prod_{j=1}^r \left( c_{j, 0} \oplus \bigoplus_{t=1}^{m_j} \bigwedge_{i \in T_{j, t}} x_i \right),$$
where $r \ge 0$, $c_{j, 0} \in \{0, 1\}$, and each $T_{j, t}$ is a non-empty multiset of indices from $[n]$ (constants $0, 1$ may appear freely; no negation gates are used, as $\neg y = 1 \oplus y$). We consider three standard size measures:
1. **Variable-leaf size excluding constants** (Raviv's primary definition, §3.2.5): $L_{\mathrm{leaf}}(F) \triangleq \sum_{j=1}^r \sum_{t=1}^{m_j} |T_{j, t}|$.
2. **Monomial (bottom-gate) count:** $L_{\mathrm{mon}}(F) \triangleq \sum_{j=1}^r m_j$.
3. **Total node / gate count:** $L_{\mathrm{node}}(F)$ counts all variable leaves, bottom $\bigwedge$-gates (of fan-in $\ge 2$), middle $\bigoplus$-gates, and the top $\bigwedge$-gate (and $L_{\mathrm{node}}^+(F)$ additionally counts constant-$0/1$ leaves).

The decision problem $\mathrm{Min}\Pi_3^A$ (for a given size measure $L \in \{L_{\mathrm{leaf}}, L_{\mathrm{mon}}, L_{\mathrm{node}}, L_{\mathrm{node}}^+\}$) takes as input the full truth table $T_f \in \{0, 1\}^{2^n}$ of a Boolean function $f : \mathbb{F}_2^n \to \mathbb{F}_2$ and an integer $K \in \mathbb{N}$ (written in binary), and asks whether there exists a $\Pi_3^A$ formula $F$ computing $f$ with $L(F) \le K$.

**Observation 1.2 (Canonical form and membership in $\mathrm{NP}$).**
Over $\mathbb{F}_2$, $x_i \land x_i = x_i$ and $M_T \oplus M_T = 0$, while any factor $P_j \equiv 1$ may be deleted and any $0$-term in a bottom $\bigwedge$ may be deleted without increasing any of $L_{\mathrm{leaf}}, L_{\mathrm{mon}}, L_{\mathrm{node}}, L_{\mathrm{node}}^+$. Hence, for every non-constant function $f : \mathbb{F}_2^n \to \mathbb{F}_2$, every minimal $\Pi_3^A$ formula $F$ computing $f$ has the *canonical form*
$$F(x) = \prod_{j=1}^r \left( c_{j, 0} \oplus \bigoplus_{T \in \mathcal{T}_j} M_T(x) \right),$$
where $r \ge 1$ and each $\mathcal{T}_j$ is a non-empty family of distinct non-empty subsets of $[n]$. Moreover, the unique ANF of $f$ itself is a $1$-factor $\Pi_3^A$ formula with at most $2^n$ monomials and $n \cdot 2^{n-1}$ variable leaves, so for any instance $(T_f, K)$ we may immediately accept if $K \ge (n + 2) 2^n$; otherwise a witnessing canonical formula has encoding size $\mathrm{poly}(2^n)$ and can be verified on all $2^n$ inputs in $\mathrm{poly}(2^n)$ time. Thus $\mathrm{Min}\Pi_3^A \in \mathrm{NP}$ under all four size measures. $\square$

---

## 2. Exact Antichain–Hole Partition Characterization of $\mathrm{Min}\Pi_3^A$

For any set $A \subseteq \{0,1\}^n$ and $x \in \{0,1\}^n$, define the upward cone $U_a \triangleq \{x \in \{0,1\}^n : a \subseteq x\}$, the upset $U_A \triangleq \bigcup_{a \in A} U_a$, and the downward preimage
$$S_A(x) \triangleq \{a \in A : a \subseteq x\}.$$
Recall that $A$ is an *antichain* if no two distinct elements $a, b \in A$ satisfy $a \subseteq b$.

**Lemma 1 (Antichain–Hole Partition Theorem).**
Let $A \subseteq \{0,1\}^n \setminus \{\mathbf{0}\}$ be a non-empty antichain, let $H \subseteq U_A \setminus A$ be any subset (the *holes*), set $Z \triangleq U_A \setminus H$, and define $f \triangleq 1 - \mathbf{1}_Z : \mathbb{F}_2^n \to \mathbb{F}_2$ (so $f^{-1}(0) = Z$). Let $F = \prod_{j=1}^r (c_{j, 0} \oplus Q_j)$ be any canonical $\Pi_3^A$ formula computing $f$, where $Q_j = \bigoplus_{T \in \mathcal{T}_j} M_T$ with $\mathcal{T}_j \subseteq 2^{[n]} \setminus \{\emptyset\}$. Then:
1. *(Zero-constant & support properties)* For every $j \in [r]$, $c_{j, 0} = 1$ and $\mathrm{supp}(Q_j) \subseteq Z$; furthermore, $\bigcup_{j=1}^r \mathrm{supp}(Q_j) = Z$.
2. *(Monomial inclusion bounds)* For every $j \in [r]$, every $T \in \mathcal{T}_j$ satisfies $T \in U_A$; and for every $a \in A$, there exists $j \in [r]$ such that $a \in \mathcal{T}_j$. Consequently,
   $$L_{\mathrm{leaf}}(F) \ge \sum_{a \in A} |a| \qquad \text{and} \qquad L_{\mathrm{mon}}(F) \ge |A|.$$
3. *(Exact equality characterization)* The following are equivalent:
   - (i) $L_{\mathrm{leaf}}(F) = \sum_{a \in A} |a|$;
   - (ii) $L_{\mathrm{mon}}(F) = |A|$;
   - (iii) $\mathcal{T}_1, \dots, \mathcal{T}_r$ form a **partition** $A = \mathcal{T}_1 \sqcup \dots \sqcup \mathcal{T}_r$ (with $Q_j = \bigoplus_{a \in \mathcal{T}_j} M_a$) satisfying:
     - **(C1) Even on holes:** for every $h \in H$ and every $j \in [r]$, $|\mathcal{T}_j \cap S_A(h)|$ is **even**;
     - **(C2) Odd on zeros:** for every $x \in Z$, there exists $j \in [r]$ such that $|\mathcal{T}_j \cap S_A(x)|$ is **odd**.

*Proof.*
(1) Because $A \subseteq \{0,1\}^n \setminus \{\mathbf{0}\}$, we have $\mathbf{0} \notin U_A$, so $\mathbf{0} \notin Z$ and $f(\mathbf{0}) = 1$. Since $F(\mathbf{0}) = \prod_{j=1}^r c_{j, 0} = 1$, we must have $c_{j, 0} = 1$ for every $j \in [r]$. Thus $F(x) = \prod_{j=1}^r (1 \oplus Q_j(x)) = 1 - \mathbf{1}_{\bigcup_j \mathrm{supp}(Q_j)}(x)$, which equals $1 - \mathbf{1}_Z(x)$ if and only if $\mathrm{supp}(Q_j) \subseteq Z$ for every $j$ and $\bigcup_{j=1}^r \mathrm{supp}(Q_j) = Z$.

(2) Fix $j \in [r]$ and let $T_0 \in \mathcal{T}_j$ be any inclusion-minimal element of $\mathcal{T}_j$. Evaluating $Q_j$ at $x = T_0$ gives $Q_j(T_0) = \bigoplus_{T \in \mathcal{T}_j} \mathbf{1}_{T \subseteq T_0} = 1$, because only $T = T_0$ satisfies $T \subseteq T_0$. Thus $T_0 \in \mathrm{supp}(Q_j) \subseteq Z \subseteq U_A$. Every $T \in \mathcal{T}_j$ contains some inclusion-minimal $T_0 \in \mathcal{T}_j$, so $T \supseteq T_0 \in U_A$, whence $T \in U_A$ (as $U_A$ is an upset).

Next, fix any $a \in A$. Because $H \subseteq U_A \setminus A$, we have $a \in Z = \bigcup_{j=1}^r \mathrm{supp}(Q_j)$, so there exists $j \in [r]$ with $Q_j(a) = 1$. Since $A$ is an antichain and $Z \subseteq U_A$, no $x \subsetneq a$ lies in $Z$; hence $Q_j(x) = 0$ for all $x \subsetneq a$. By Möbius inversion over $\mathbb{F}_2$, the coefficient of $M_a$ in $Q_j$ is
$$c_{j, a} = \bigoplus_{x \subseteq a} Q_j(x) = Q_j(a) = 1,$$
so $a \in \mathcal{T}_j$. Therefore $\bigcup_{j=1}^r \mathcal{T}_j \supseteq A$. Since every $T \in \mathcal{T}_j$ is non-empty ($|T| \ge 1$), summing over $j \in [r]$ gives $L_{\mathrm{mon}}(F) = \sum_{j=1}^r |\mathcal{T}_j| \ge |A|$ and $L_{\mathrm{leaf}}(F) = \sum_{j=1}^r \sum_{T \in \mathcal{T}_j} |T| \ge \sum_{a \in A} |a|$.

(3) Since every $T \in \mathcal{T}_j$ has $|T| \ge 1$ and every $a \in A$ occurs at least once across $\mathcal{T}_1, \dots, \mathcal{T}_r$, equality $L_{\mathrm{leaf}}(F) = \sum_{a \in A} |a|$ holds iff equality $L_{\mathrm{mon}}(F) = |A|$ holds iff $\mathcal{T}_1, \dots, \mathcal{T}_r$ are pairwise disjoint subsets of $A$ with $\bigsqcup_{j=1}^r \mathcal{T}_j = A$ (no $a \in A$ is duplicated and no $T \notin A$ appears). For such a partition, $Q_j(x) = \bigoplus_{a \in \mathcal{T}_j} \mathbf{1}_{a \subseteq x} = |\mathcal{T}_j \cap S_A(x)| \bmod 2$ for every $x \in \{0,1\}^n$. In particular, $Q_j(x) = 0$ automatically whenever $x \notin U_A$ (since $S_A(x) = \emptyset$). Therefore $\mathrm{supp}(Q_j) \subseteq Z = U_A \setminus H$ holds for all $j$ iff (C1) holds, and $\bigcup_{j=1}^r \mathrm{supp}(Q_j) = Z$ holds iff (C2) holds. $\blacksquare$

**Parity-vector view.** Given a partition $A = T_1 \sqcup \dots \sqcup T_r$ (equivalently a coloring $c : A \to [r]$), define for any subset $S \subseteq A$ its parity vector $\pi(S) \triangleq \sum_{a \in S} e_{c(a)} \in \mathbb{F}_2^r$, where $e_j$ is the $j$-th standard basis vector. Then:
- **(C1) at $h \in H$** is $\pi(S_A(h)) = \mathbf{0}$;
- **(C2) at $x \in Z$** is $\pi(S_A(x)) \ne \mathbf{0}$.
Note that if $|S_A(x)|$ is odd, then $\sum_{j=1}^r \pi(S_A(x))_j = |S_A(x)| \bmod 2 = 1$, so $\pi(S_A(x)) \ne \mathbf{0}$ holds unconditionally for every partition of $A$.

---

## 3. Auxiliary Combinatorial Ingredients (Lemmas 2 and 3)

### 3.1. Self-Contained Reduction to Max-Degree-4 Graph 3-Coloring

**Lemma 2.** *Graph 3-Coloring restricted to simple graphs $G = (V, E)$ with maximum degree $\Delta(G) \le 4$ and $|V| \ge 3$ is $\mathrm{NP}$-complete under deterministic polynomial-time many-one reductions.*

*Proof.* (Cf. Garey–Johnson–Stockmeyer 1976, Theorem 2.1; we include a self-contained $5$-vertex splitter proof.) Consider the $5$-vertex gadget $J = K_2 + \overline{K_3}$ on $\{a, b, x, y_1, y_2\}$ with edges $\{(a, b)\} \cup \{(a, u), (b, u) : u \in \{x, y_1, y_2\}\}$. Its vertex degrees are $\deg_J(a) = \deg_J(b) = 4$ and $\deg_J(x) = \deg_J(y_1) = \deg_J(y_2) = 2$. In every proper 3-coloring $\chi$ of $J$, $\chi(a) \ne \chi(b)$, so all three vertices $x, y_1, y_2$ must receive the unique third color $\{1, 2, 3\} \setminus \{\chi(a), \chi(b)\}$; conversely, any single color assigned to $x, y_1, y_2$ extends to $2$ proper 3-colorings of $J$.

Given any simple graph $G_0$ (padding with isolated vertices if $|V(G_0)| < 3$), replace each vertex $v \in V(G_0)$ of degree $d \ge 5$ by a rooted binary tree of $d - 2$ copies of $J$: identify the $x$-vertex of each child copy with a distinct $y_i$-vertex of its parent copy, yielding $d - 1$ unused leaf-$y$ ports plus the root $x$-port (total $d$ ports, each of internal degree $2$, while every merged internal $y_i = x$ vertex has degree $2 + 2 = 4$ and every $a, b$ has degree $4$). Attach each of the $d$ incident edges of $v$ to a distinct port (or pair two edges per port so every port has total degree $\le 4$; assigning $1$ edge per port gives degree $2 + 1 = 3 \le 4$ at every port). The resulting simple graph $G$ has $\Delta(G) \le 4$, size $O(|V(G_0)| + |E(G_0)|)$, and is 3-colorable iff $G_0$ is 3-colorable. $\blacksquare$

### 3.2. Deterministic Low-Agreement Block Code via Method of Conditional Expectations

**Lemma 3 (Deterministic $(256, L, L/80)$ Low-Agreement Code).**
*There is a deterministic algorithm running in time $O(M^2 \log M)$ that, given any integer $M \ge 2$, outputs $L = 80 k$ with $k = 6 \lceil \log_2 M \rceil$ and $M$ codewords $\gamma^{(0)}, \dots, \gamma^{(M-1)} \in \{0, 1, \dots, 255\}^L$ such that every pair of distinct codewords agrees in strictly fewer than $k = L / 80$ coordinates:*
$$\forall\, 0 \le r < s < M,\qquad \mathrm{agree}\big(\gamma^{(r)}, \gamma^{(s)}\big) \triangleq \big|\big\{b \in \{0, \dots, L - 1\} : \gamma^{(r)}_b = \gamma^{(s)}_b\big\}\big| \le k - 1 < \frac{L}{80}.$$

*Proof.* Set $Q_0 = 256$, $\alpha = 4$, $k = 6 \lceil \log_2 M \rceil$, and $L = 80 k$. Consider the exact integer potential
$$\Phi(\gamma) \triangleq \sum_{0 \le r < s < M} \prod_{b=0}^{L-1} 4^{\mathbf{1}[\gamma^{(r)}_b = \gamma^{(s)}_b]} = \sum_{0 \le r < s < M} 4^{\mathrm{agree}(\gamma^{(r)}, \gamma^{(s)})}.$$
First, if all $M L$ entries $\gamma^{(r)}_b$ are drawn independently and uniformly from $\{0, \dots, 255\}$, then for each pair $r < s$ and block $b$, $\mathbb{E}[4^{\mathbf{1}[\gamma^{(r)}_b = \gamma^{(s)}_b]}] = \frac{4 + 255}{256} = \frac{259}{256}$, so
$$\mathbb{E}[\Phi(\gamma)] = \binom{M}{2} \left(\frac{259}{256}\right)^{80 k}.$$
We verify by exact integer arithmetic (verified in `verify.py`) that $259^{80} < 3 \cdot 256^{80}$ (indeed $(259/256)^{80} = (1 + 3/256)^{80} < e^{240/256} = e^{15/16} < 2.56 < 3$). Moreover, $(3/4)^3 = 27/64 < 32/64 = 1/2$, so for $k = 6 \lceil \log_2 M \rceil$,
$$\left(\frac{3}{4}\right)^k = \left(\frac{27}{64}\right)^{2 \lceil \log_2 M \rceil} < \left(\frac{1}{2}\right)^{2 \lceil \log_2 M \rceil} \le \frac{1}{M^2}.$$
Hence
$$\mathbb{E}[\Phi(\gamma)] < \frac{M^2}{2} \cdot 3^k = \frac{M^2}{2} \left(\frac{3}{4}\right)^k 4^k < \frac{1}{2} \cdot 4^k < 4^k.$$

Now derandomize block by block for $b = 0, 1, \dots, L - 1$, and within block $b$, assign $\gamma^{(0)}_b, \gamma^{(1)}_b, \dots, \gamma^{(M-1)}_b$ in order. Maintain exact integers $W_{r, s} \triangleq \prod_{t=0}^{b-1} 4^{\mathbf{1}[\gamma^{(r)}_t = \gamma^{(s)}_t]}$ for $0 \le r < s < M$. When choosing $\gamma^{(i)}_b = v \in \{0, \dots, 255\}$ with all later entries still i.i.d. uniform:
- pairs $(r, s)$ with $s < i$ are already fixed through block $b$ (independent of $v$);
- pairs $(r, s)$ with $s > i$ have $\gamma^{(s)}_b$ uniformly random and independent of $\gamma^{(r)}_b$, so their expected block-$b$ factor is $\frac{259}{256}$ regardless of $v$;
- pairs $(j, i)$ with $j < i$ contribute $W_{j, i} \cdot (1 + 3 \cdot \mathbf{1}[\gamma^{(j)}_b = v]) \cdot (\frac{259}{256})^{L - 1 - b}$.

Since $3 (\frac{259}{256})^{L - 1 - b} > 0$ is independent of $v$, choosing
$$\gamma^{(i)}_b \triangleq \arg\min_{v \in \{0, \dots, 255\}} \sum_{\substack{0 \le j < i \\ \gamma^{(j)}_b = v}} W_{j, i}$$
(breaking ties by smallest $v$) minimizes the exact conditional expectation of $\Phi$ and therefore never increases it. After block $b$, update $W_{j, i} \leftarrow 4 W_{j, i}$ whenever $\gamma^{(j)}_b = \gamma^{(i)}_b$. At termination, $\Phi(\gamma) \le \mathbb{E}[\Phi(\gamma)] < 4^k$. Every term of $\Phi(\gamma)$ is positive, so for all $0 \le r < s < M$,
$$4^{\mathrm{agree}(\gamma^{(r)}, \gamma^{(s)})} \le \Phi(\gamma) < 4^k \implies \mathrm{agree}\big(\gamma^{(r)}, \gamma^{(s)}\big) \le k - 1 < \frac{L}{80}.$$
Every intermediate weight $W_{j, i}$ is an integer bounded by $4^k = 2^{12 \lceil \log_2 M \rceil} = \mathrm{poly}(M)$ (at most $O(\log M)$ bits), and the algorithm performs $O(L \cdot M^2) = O(M^2 \log M)$ additions and comparisons. $\blacksquare$

---

## 4. Proof of Theorem 1: $\mathrm{Min}\Pi_3^A$ Is $\mathrm{NP}$-Complete

**Theorem 1.** *The truth-table minimization problem $\mathrm{Min}\Pi_3^A$ is $\mathrm{NP}$-complete under deterministic polynomial-time many-one reductions, simultaneously under variable-leaf size excluding constants ($L_{\mathrm{leaf}}$), monomial count ($L_{\mathrm{mon}}$), and total node/gate count ($L_{\mathrm{node}}$ and $L_{\mathrm{node}}^+$).*

### 4.1. The Reduction $G \mapsto (T_f, K)$

Let $G = (V, E)$ be a simple graph with $V = \{0, 1, \dots, N - 1\}$, $N \ge 3$, and maximum degree $\Delta(G) \le 4$ (Lemma 2). Let $T$ be the spanning path on $V$ with edges $\{(t, t + 1) : 0 \le t \le N - 2\}$ (independent of $E$).

**Step 1 (Codewords and Ambient Hypercube).**
Create a set $\Gamma$ of named codewords, each tagged with one of **three disjoint sub-alphabets** $s \in \{0, 1, 2\}$:
- **Sub-alphabet $A_0$:** for each $v \in V$, one switch-hole codeword $y_{h_v}$.
- **Sub-alphabet $A_1$ (palette constraints):**
  - for each $v \in V$, three local palette-distinctness codewords $y_{v, 12}, y_{v, 23}, y_{v, 31}$;
  - for each path edge $(t, t+1) \in T$ and each $c \in \{1, 2, 3\}$, one palette-equality codeword $y_{\mathrm{path}, t, c}$.
- **Sub-alphabet $A_2$ (vertex and graph-edge constraints):**
  - for each $v \in V$, three vertex-copy equality codewords $y_{\mathrm{eq}, v, 12}, y_{\mathrm{eq}, v, 23}, y_{\mathrm{eq}, v, 31}$;
  - for each $v \in V$, three auxiliary distinctness codewords $y_{v, 1'}, y_{v, '''}, y_{v, ''1}$;
  - for each graph edge $e = \{u, v\} \in E$, one edge codeword $y_e$.

The total number of codewords is $M \triangleq |\Gamma| = 10 N + 3(N - 1) + |E| \le 15 N - 3$ (since $|E| \le 2 N$ by $\Delta(G) \le 4$). Apply Lemma 3 to $M$ to obtain $k = 6 \lceil \log_2 M \rceil$, $L = 80 k$, and codewords $\gamma^{(0)}, \dots, \gamma^{(M-1)} \in \{0, \dots, 255\}^L$ with pairwise agreement $\le k - 1 < L / 80$.

Set $Q_0 = 256$, $Q = 3 Q_0 = 768$, and
$$n \triangleq Q \cdot L = 768 L = 368{,}640 \lceil \log_2 M \rceil = O(\log N).$$
Partition the $n$ coordinates into $L$ blocks $B_0, \dots, B_{L-1}$ of $Q = 768$ coordinates each, and partition each block $B_b$ into three disjoint sub-alphabets $B_{b, 0}, B_{b, 1}, B_{b, 2}$ of $Q_0 = 256$ coordinates each. Encode each named codeword $\gamma \in \Gamma$ with index $idx(\gamma) \in \{0, \dots, M - 1\}$ and sub-alphabet $s(\gamma) \in \{0, 1, 2\}$ as the weight-$L$ binary vector $\hat{\gamma} \in \{0, 1\}^n$ having, in every block $b \in \{0, \dots, L - 1\}$, a single $1$ at coordinate $\gamma^{(idx(\gamma))}_b \in B_{b, s(\gamma)}$ (and $0$ elsewhere). Notice that $\hat{\gamma}_1$ and $\hat{\gamma}_2$ are disjoint on every block if $s(\gamma_1) \ne s(\gamma_2)$, and overlap in at most $k - 1 < L / 80$ blocks if $\gamma_1 \ne \gamma_2$ and $s(\gamma_1) = s(\gamma_2)$.

**Step 2 (The Antichain $A = A_{\mathrm{graph}} \sqcup A_{\mathrm{dummy}}$).**
Define $A_{\mathrm{graph}}$ to consist of $8 N$ elements, $8$ per vertex $v \in V$:
$$R_{v, 1},\; R_{v, 2},\; R_{v, 3},\; v_1,\; v_2,\; v_3,\; v',\; v''.$$
Assign to each $u \in A_{\mathrm{graph}}$ its list of codewords $\mathcal{C}(u) \subseteq \Gamma$ as follows (for every $v \in V$):
- $\mathcal{C}(R_{v, 1}) = \{y_{h_v},\; y_{v, 12},\; y_{v, 31}\} \cup \{y_{\mathrm{path}, t, 1} : v \in \{t, t + 1\}\}$ (at most $1$ in $A_0$, at most $4$ in $A_1$, $0$ in $A_2$);
- $\mathcal{C}(R_{v, 2}) = \{y_{h_v},\; y_{v, 12},\; y_{v, 23}\} \cup \{y_{\mathrm{path}, t, 2} : v \in \{t, t + 1\}\}$ (at most $1$ in $A_0$, at most $4$ in $A_1$, $0$ in $A_2$);
- $\mathcal{C}(R_{v, 3}) = \{y_{h_v},\; y_{v, 23},\; y_{v, 31}\} \cup \{y_{\mathrm{path}, t, 3} : v \in \{t, t + 1\}\}$ (at most $1$ in $A_0$, at most $4$ in $A_1$, $0$ in $A_2$);
- $\mathcal{C}(v_1) = \{y_{h_v},\; y_{\mathrm{eq}, v, 12},\; y_{\mathrm{eq}, v, 31},\; y_{v, 1'},\; y_{v, ''1}\} \cup \{y_e : v \in e \in E\}$ ($1$ in $A_0$, $0$ in $A_1$, at most $8$ in $A_2$);
- $\mathcal{C}(v_2) = \{y_{\mathrm{eq}, v, 12},\; y_{\mathrm{eq}, v, 23}\} \cup \{y_e : v \in e \in E\}$ ($0$ in $A_0$, $0$ in $A_1$, at most $6$ in $A_2$);
- $\mathcal{C}(v_3) = \{y_{\mathrm{eq}, v, 23},\; y_{\mathrm{eq}, v, 31}\} \cup \{y_e : v \in e \in E\}$ ($0$ in $A_0$, $0$ in $A_1$, at most $6$ in $A_2$);
- $\mathcal{C}(v') = \{y_{h_v},\; y_{v, 1'},\; y_{v, '''}\}$ ($1$ in $A_0$, $0$ in $A_1$, $2$ in $A_2$);
- $\mathcal{C}(v'') = \{y_{h_v},\; y_{v, '''},\; y_{v, ''1}\}$ ($1$ in $A_0$, $0$ in $A_1$, $2$ in $A_2$).

Define each element $u \in A_{\mathrm{graph}}$ as a vector $u \in \{0, 1\}^n$ via its **complement** $\bar{u} \triangleq [n] \setminus u$:
$$\bar{u} \triangleq \bigcup_{\gamma \in \mathcal{C}(u)} \hat{\gamma} \qquad \text{(bitwise OR of the codewords in } \mathcal{C}(u)\text{)}.$$
Additionally, define $L$ **block-guard dummy elements** $A_{\mathrm{dummy}} \triangleq \{D_0, \dots, D_{L-1}\}$ via their complements:
$$\bar{D}_b \triangleq [n] \setminus B_b \qquad (\text{so } D_b = B_b \text{ has } 1\text{'s exactly on block } B_b, \text{ weight } |D_b| = Q = 768).$$
Set $A \triangleq A_{\mathrm{graph}} \sqcup A_{\mathrm{dummy}}$ (so $|A| = 8 N + L$). Notice that for any $x \in \{0,1\}^n$ and $y \triangleq \bar{x} = [n] \setminus x$:
$$u \subseteq x \iff y \subseteq \bar{u}, \qquad\text{so } S_A(x) = \widetilde{S}(y) \triangleq \{u \in A : y \subseteq \bar{u}\}.$$

**Step 3 (Explicit Hole Set $H$ and Truth Table $T_f$).**
For each $x \in \{0, 1\}^n$, let $y = \bar{x}$ and compute $\widetilde{S}(y) = \{u \in A : y \subseteq \bar{u}\}$. Define $x \in H$ (set $f(x) = 1$) if $\widetilde{S}(y)$ matches one of the following **four explicit hole patterns**:
- **(H1)** $\widetilde{S}(y) = \{R_{v, 1}, R_{v, 2}, R_{v, 3}, v_1, v', v''\}$ for some $v \in V$;
- **(H2)** $\widetilde{S}(y) = \{R_{t, c}, R_{t + 1, c}\}$ for some $0 \le t \le N - 2$ and $c \in \{1, 2, 3\}$;
- **(H3)** $\widetilde{S}(y) \subseteq \{v_1, v_2, v_3\}$ with $|\widetilde{S}(y)| = 2$ for some $v \in V$;
- **(H4)** $\widetilde{S}(y) \subseteq \{u_1, u_2, u_3, v_1, v_2, v_3\}$ for some edge $\{u, v\} \in E$ with $|\widetilde{S}(y) \cap \{u_1, u_2, u_3\}| \in \{0, 2\}$ and $|\widetilde{S}(y) \cap \{v_1, v_2, v_3\}| \in \{0, 2\}$ (and $\widetilde{S}(y) \ne \emptyset$).

Set $Z \triangleq U_A \setminus H$, and output the truth table $T_f$ of $f \triangleq 1 - \mathbf{1}_Z$ (i.e., $f(x) = 1$ if $\widetilde{S}(\bar{x}) = \emptyset$ or $\bar{x}$ satisfies one of (H1)–(H4); $f(x) = 0$ otherwise) together with the threshold:
- $K_{\mathrm{leaf}} \triangleq \sum_{a \in A} |a|$ for $L_{\mathrm{leaf}}$;
- $K_{\mathrm{mon}} \triangleq |A| = 8 N + L$ for $L_{\mathrm{mon}}$;
- $K_{\mathrm{node}} \triangleq K_{\mathrm{leaf}} + |A| + L + 4$ for $L_{\mathrm{node}}$ (and $K_{\mathrm{node}}^+ \triangleq K_{\mathrm{leaf}} + |A| + 2 L + 7$ for $L_{\mathrm{node}}^+$).

**Complexity of the reduction.** Since $n = O(\log N)$, the truth table has length $2^n = \mathrm{poly}(N)$. Lemma 3 runs in $O(M^2 \log M) = O(N^2 \log N)$ time, and evaluating $\widetilde{S}(\bar{x})$ plus checking (H1)–(H4) takes $O(|A| \cdot n)$ time per $x \in \{0, 1\}^n$. Hence the entire reduction runs in deterministic $\mathrm{poly}(N)$ time.

---

### 4.2. Structural Classification Lemmas (Lemmas 4–6)

**Lemma 4 (Antichain and Exact Intended Preimages).**
*The set $A = A_{\mathrm{graph}} \sqcup A_{\mathrm{dummy}}$ is an antichain in $\{0, 1\}^n \setminus \{\mathbf{0}\}$, with $H \subseteq U_A \setminus A$ (so $\mathrm{Min}(Z) = A$). Moreover, for every codeword $\gamma \in \Gamma$,*
$$\widetilde{S}(\hat{\gamma}) = \{u \in A_{\mathrm{graph}} : \gamma \in \mathcal{C}(u)\}.$$

*Proof.* First, for every $\gamma \in \Gamma$ and $b \in \{0, \dots, L - 1\}$, $\hat{\gamma}$ has a $1$ in block $B_b$ whereas $\bar{D}_b$ is $0$ on $B_b$, so $\hat{\gamma} \not\subseteq \bar{D}_b$. For any $u \in A_{\mathrm{graph}}$ with $\gamma \notin \mathcal{C}(u)$, $\mathcal{C}(u)$ contains at most $8$ codewords in sub-alphabet $s(\gamma)$, each agreeing with $\hat{\gamma}$ in $< L/80$ blocks; thus $|\hat{\gamma} \cap \bar{u}| < 8 \cdot (L/80) = L/10 < L = |\hat{\gamma}|$, so $\hat{\gamma} \not\subseteq \bar{u}$. Conversely, if $\gamma \in \mathcal{C}(u)$, then $\hat{\gamma} \subseteq \bar{u}$ by definition. This establishes $\widetilde{S}(\hat{\gamma}) = \{u \in A_{\mathrm{graph}} : \gamma \in \mathcal{C}(u)\}$.

Next, we verify that $A$ is an antichain (equivalently, no two distinct $u, w \in A$ satisfy $\bar{u} \subseteq \bar{w}$):
- Every $u \in A_{\mathrm{graph}}$ has $|\bar{u}| \le 9 L$ (as $|\mathcal{C}(u)| \le 9$) and contains at least one $\hat{\gamma}$ ($\gamma \in \mathcal{C}(u)$), so $\bar{u} \not\subseteq \bar{D}_b$ (since $\hat{\gamma} \not\subseteq \bar{D}_b$) and $\bar{D}_b \not\subseteq \bar{u}$ (since $|\bar{D}_b| = 768(L - 1) > 9 L$ for all $L \ge 2$). Clearly $\bar{D}_b \not\subseteq \bar{D}_{b'}$ for $b \ne b'$.
- For any distinct $u, w \in A_{\mathrm{graph}}$, inspect the definitions of $\mathcal{C}(u)$ and $\mathcal{C}(w)$:
  - Different vertices $v_a \ne v_b$: every element of vertex $v$ contains at least one codeword supported strictly inside vertex $v$ (`h`, `R12`/`R23`/`R31`, `eq12`/`eq23`/`eq31`, `vp1`/`vp2`/`vp3`), which does not appear in $\mathcal{C}(w)$ for any element $w$ of another vertex.
  - Same vertex $v$: among $\{R_{v, 1}, R_{v, 2}, R_{v, 3}\}$, each holds a distinct pair from $\{y_{v, 12}, y_{v, 23}, y_{v, 31}\}$; among $\{v_1, v_2, v_3\}$, each holds a distinct pair from $\{y_{\mathrm{eq}, v, 12}, y_{\mathrm{eq}, v, 23}, y_{\mathrm{eq}, v, 31}\}$; among $\{v_1, v', v''\}$, each holds a distinct pair from $\{y_{v, 1'}, y_{v, '''}, y_{v, ''1}\}$; and no $R_{v, c}$ holds any $A_2$-codeword while every $\{v_1, v_2, v_3, v', v''\}$ holds at least two $A_2$-codewords, and no $\{v_2, v_3\}$ holds any $A_0$-codeword while every $\{R_{v, c}, v', v''\}$ holds $y_{h_v}$.
  Thus $\mathcal{C}(u) \not\subseteq \mathcal{C}(w)$ for all distinct $u, w \in A_{\mathrm{graph}}$. Picking $\gamma \in \mathcal{C}(u) \setminus \mathcal{C}(w)$, the first paragraph gives $\hat{\gamma} \subseteq \bar{u}$ and $\hat{\gamma} \not\subseteq \bar{w}$, hence $\bar{u} \not\subseteq \bar{w}$.

Finally, every $a \in A$ has $|a| \ge 768 > 0$ (so $\mathbf{0} \notin A$), and since $A$ is an antichain, $\widetilde{S}(\bar{a}) = \{a\}$ has size $1$, which matches none of (H1)–(H4) (each of which has size $\in \{2, 4, 6\}$). Hence $H \subseteq U_A \setminus A$. $\blacksquare$

**Lemma 5 (Shared-Codeword Clique, Exact Switch Intersection, and Triple-Vertex Exclusion).**
*Let $y \in \{0, 1\}^n$ be any vector having **at least one $1$ in every block** $B_b$ ($b = 0, \dots, L - 1$). Then:*
1. *(No dummies)* $\widetilde{S}(y) \subseteq A_{\mathrm{graph}}$.
2. *(Shared-codeword clique)* For every two distinct elements $u, w \in \widetilde{S}(y)$, $\mathcal{C}(u) \cap \mathcal{C}(w) \ne \emptyset$.
3. *(Exact switch intersection)* If $R_{v, c} \in \widetilde{S}(y)$ and $z \in \widetilde{S}(y)$ for some $v \in V$, $c \in \{1, 2, 3\}$, and $z \in \{v_1, v', v''\}$, then $y = \hat{y}_{h_v}$ identically, and $\widetilde{S}(y) = \{R_{v, 1}, R_{v, 2}, R_{v, 3}, v_1, v', v''\}$.
4. *(Triple-vertex exclusion)* There do not exist three distinct vertices $u, v, w \in V$ and indices $a, b, c \in \{1, 2, 3\}$ such that $\{u_a, v_b, w_c\} \subseteq \widetilde{S}(y)$.

*Proof.*
(1) For every $b \in \{0, \dots, L - 1\}$, $y$ has a $1$ in $B_b$ where $\bar{D}_b$ is $0$, so $y \not\subseteq \bar{D}_b$, i.e., $D_b \notin \widetilde{S}(y)$.

(2) Let $\mathcal{C}_s(u) \triangleq \{\gamma \in \mathcal{C}(u) : s(\gamma) = s\}$ for $s \in \{0, 1, 2\}$. Suppose for contradiction that $u, w \in \widetilde{S}(y)$ satisfy $\mathcal{C}(u) \cap \mathcal{C}(w) = \emptyset$. Because $y \subseteq \bar{u} \cap \bar{w}$ and $y$ has a $1$ in every block $B_b$, the intersection $\bar{u} \cap \bar{w}$ must be non-empty in all $L$ blocks. However, a coordinate in $B_{b, s}$ lies in $\bar{u} \cap \bar{w}$ only if some $\gamma_1 \in \mathcal{C}_s(u)$ and $\gamma_2 \in \mathcal{C}_s(w)$ agree in block $b$. Since $\mathcal{C}(u) \cap \mathcal{C}(w) = \emptyset$, every such pair satisfies $\gamma_1 \ne \gamma_2$ and hence agrees in $< L/80$ blocks by Lemma 3. The number of pairs across $s \in \{0, 1, 2\}$ is bounded by
$$\sum_{s=0}^2 |\mathcal{C}_s(u)| \cdot |\mathcal{C}_s(w)| \le 1 \cdot 1 + \max(4 \cdot 4,\; 8 \cdot 8) = 65$$
(no element uses both $A_1$ and $A_2$). Hence $\bar{u} \cap \bar{w}$ is non-empty in strictly fewer than $65 \cdot (L/80) < L$ blocks, a contradiction.

(3) Suppose $R_{v, c}, z \in \widetilde{S}(y)$ with $z \in \{v_1, v', v''\}$. On sub-alphabet $A_1$, $\bar{z}$ is identically $0$; on sub-alphabet $A_2$, $\bar{R}_{v, c}$ is identically $0$; and on sub-alphabet $A_0$, both $\bar{R}_{v, c}$ and $\bar{z}$ contain only the single codeword $\hat{y}_{h_v}$. Therefore $\bar{R}_{v, c} \cap \bar{z} = \hat{y}_{h_v}$ bit for bit. Since $y \subseteq \bar{R}_{v, c} \cap \bar{z} = \hat{y}_{h_v}$, while $y$ has $\ge 1$ one per block and $\hat{y}_{h_v}$ has exactly $1$ one per block, we must have $y = \hat{y}_{h_v}$. By Lemma 4, $\widetilde{S}(\hat{y}_{h_v}) = \{R_{v, 1}, R_{v, 2}, R_{v, 3}, v_1, v', v''\}$.

(4) Suppose for contradiction that $u_a, v_b, w_c \in \widetilde{S}(y)$ for three distinct vertices $u, v, w \in V$. Then $y \subseteq \bar{u}_a \cap \bar{v}_b \cap \bar{w}_c$ must be non-empty in all $L$ blocks. By construction, $\mathcal{C}_0(u_a) \cap \mathcal{C}_0(v_b) = \emptyset$ (at most $1$ pair), $\mathcal{C}_1 = \emptyset$, and $\mathcal{C}_2(u_a) \cap \mathcal{C}_2(v_b)$ contains at most one codeword (namely $y_{\{u, v\}}$ if $\{u, v\} \in E$, and none otherwise), which is NOT in $\mathcal{C}_2(w_c)$ since $w \notin \{u, v\}$. Thus any block $B_d$ where $\bar{u}_a \cap \bar{v}_b \cap \bar{w}_c$ is non-empty must either contain a collision between distinct codewords $\gamma_1 \in \mathcal{C}(u_a)$ and $\gamma_2 \in \mathcal{C}(v_b)$ ($\le 1 + 8 \cdot 8 - 1 = 64$ pairs if $\{u, v\} \in E$, or $\le 65$ if not), or contain the unique bit of $\hat{y}_{\{u, v\}}$ colliding with some $\gamma_3 \in \mathcal{C}_2(w_c)$ ($\le 8$ pairs). In total, $\bar{u}_a \cap \bar{v}_b \cap \bar{w}_c$ is non-empty in strictly fewer than $(64 + 8) \cdot (L/80) = 72 L / 80 < L$ blocks, a contradiction. $\blacksquare$

**Lemma 6 (Exhaustive Classification of $\widetilde{S}(y)$ on $\{0, 1\}^n$).**
*For every $y \in \{0, 1\}^n$ with $\widetilde{S}(y) \ne \emptyset$, exactly one of the following holds:*
- **(Class 0)** $y$ is all-$0$ on some block $B_b$: then $D_b \in \widetilde{S}(y)$, and $\bar{y} \in Z$.
- **(Class 1)** $y$ has $\ge 1$ one in every block $B_b$, and $\widetilde{S}(y)$ is one of:
  1. *(Size 1)* $|\widetilde{S}(y)| = 1$ ($\bar{y} \in Z$);
  2. *(Switch hole)* $\widetilde{S}(y) = \{R_{v, 1}, R_{v, 2}, R_{v, 3}, v_1, v', v''\}$ for some $v \in V$ (matches (H1), $\bar{y} \in H$);
  3. *(Path palette pair)* $\widetilde{S}(y) = \{R_{t, c}, R_{t + 1, c}\}$ for some $0 \le t \le N - 2, c \in \{1, 2, 3\}$ (matches (H2), $\bar{y} \in H$);
  4. *(Local palette subset)* $\widetilde{S}(y) \subseteq \{R_{v, 1}, R_{v, 2}, R_{v, 3}\}$ of size $2$ or $3$ ($\bar{y} \in Z$);
  5. *(Local auxiliary subset)* $\widetilde{S}(y) \subseteq \{v_1, v', v''\}$ of size $2$ or $3$ ($\bar{y} \in Z$);
  6. *(Single-vertex copy subset)* $\widetilde{S}(y) \subseteq \{v_1, v_2, v_3\}$ of size $2$ (matches (H3), $\bar{y} \in H$) or size $3$ ($\bar{y} \in Z$);
  7. *(Graph-edge subset)* $\widetilde{S}(y) \subseteq \{u_1, u_2, u_3, v_1, v_2, v_3\}$ for a unique edge $\{u, v\} \in E$, intersecting both $\{u_1, u_2, u_3\}$ and $\{v_1, v_2, v_3\}$ non-trivially (matches (H4) iff both intersection sizes are $2$, in which case $\bar{y} \in H$; otherwise at least one intersection size is odd, and $\bar{y} \in Z$).

*Proof.* If $y$ is all-$0$ on some block $B_b$, then $y \subseteq \bar{D}_b$, so $D_b \in \widetilde{S}(y)$; none of (H1)–(H4) contain any $D_b$, so $\bar{y} \in Z$.

Now assume $y$ has $\ge 1$ one in every block $B_b$, and $|\widetilde{S}(y)| \ge 2$. By Lemma 5(1)–(2), $\widetilde{S}(y)$ is a clique in the codeword-sharing graph $H_{\mathrm{share}}$ on $A_{\mathrm{graph}}$ (where $(u, w) \in E(H_{\mathrm{share}}) \iff \mathcal{C}(u) \cap \mathcal{C}(w) \ne \emptyset$). Inspecting the lists $\mathcal{C}(\cdot)$, the exact edge set of $H_{\mathrm{share}}$ consists of:
- for each $v \in V$: a $K_6$ on $\{R_{v, 1}, R_{v, 2}, R_{v, 3}, v_1, v', v''\}$ and a $K_3$ on $\{v_1, v_2, v_3\}$ (with no edges between $\{v_2, v_3\}$ and $\{R_{v, 1}, R_{v, 2}, R_{v, 3}, v', v''\}$);
- for each path edge $(t, t+1) \in T$ and $c \in \{1, 2, 3\}$: the single edge $(R_{t, c}, R_{t + 1, c})$;
- for each graph edge $\{u, v\} \in E$: all $9$ edges between $\{u_1, u_2, u_3\}$ and $\{v_1, v_2, v_3\}$.

We classify every clique $K = \widetilde{S}(y)$ of size $\ge 2$ in $H_{\mathrm{share}}$:
- *Case A ($K$ contains some $R_{v, c}$):* The closed neighborhood of $R_{v, c}$ in $H_{\mathrm{share}}$ is $\{R_{v, 1}, R_{v, 2}, R_{v, 3}, v_1, v', v''\} \cup \{R_{u, c} : (u, v) \in T\}$. Because $T$ is a path (triangle-free) and no $R_{u, c}$ ($u \ne v$) is adjacent to any element of $\{R_{v, 1}, R_{v, 2}, R_{v, 3}, v_1, v', v''\} \setminus \{R_{v, c}\}$, either $K = \{R_{t, c}, R_{t+1, c}\}$ (Class 1.3), or $K \subseteq \{R_{v, 1}, R_{v, 2}, R_{v, 3}, v_1, v', v''\}$. In the latter case, if $K$ also contains some $z \in \{v_1, v', v''\}$, Lemma 5(3) forces $K = \{R_{v, 1}, R_{v, 2}, R_{v, 3}, v_1, v', v''\}$ (Class 1.2); otherwise $K \subseteq \{R_{v, 1}, R_{v, 2}, R_{v, 3}\}$ (Class 1.4).
- *Case B ($K$ contains no $R_{v, c}$, and contains $v'$ or $v''$ for some $v \in V$):* Outside $R$, the closed neighborhood of $v'$ (or $v''$) is $\{v_1, v', v''\}$, giving Class 1.5.
- *Case C ($K \subseteq \bigcup_{v \in V} \{v_1, v_2, v_3\}$):* By Lemma 5(4), $K$ touches at most two vertices of $G$. If it touches one vertex $v$, we obtain Class 1.6. If it touches two vertices $u \ne v$, since $K$ is a clique in $H_{\mathrm{share}}$, we must have $\{u, v\} \in E$, giving Class 1.7.

Checking each class against the explicit rules (H1)–(H4) confirms the $\bar{y} \in H$ vs. $\bar{y} \in Z$ classification in every case. $\blacksquare$

---

### 4.3. Completeness, Soundness, and Simultaneous Additive Gap

**Completeness ($G$ is 3-colorable $\implies$ YES instance under all four size measures).**
Suppose $\chi : V \to \{1, 2, 3\}$ is a proper 3-coloring of $G$. Partition $A = T_1 \sqcup T_2 \sqcup T_3 \sqcup \{D_0\} \sqcup \dots \sqcup \{D_{L-1}\}$ into $r = 3 + L$ parts by setting, for each $v \in V$:
- $R_{v, c} \in T_c$ for $c \in \{1, 2, 3\}$;
- $v_1, v_2, v_3 \in T_{\chi(v)}$;
- assign $v'$ and $v''$ to the two distinct parts in $\{T_1, T_2, T_3\} \setminus \{T_{\chi(v)}\}$;
- place each $D_b$ ($0 \le b \le L - 1$) in its own singleton part $T_{4 + b} \triangleq \{D_b\}$.

We verify conditions (C1) and (C2) of Lemma 1 on every $x = \bar{y} \in U_A$ using Lemma 6 (writing $\pi(S) \in \mathbb{F}_2^{3 + L}$ for the parity vector):
- **Class 0 ($D_b \in \widetilde{S}(y)$, $x \in Z$):** Coordinate $4 + b$ of $\pi(\widetilde{S}(y))$ is $|\{D_b\}| = 1$, so $\pi(\widetilde{S}(y)) \ne \mathbf{0}$ ((C2) holds).
- **Class 1.1 ($|\widetilde{S}(y)| = 1$, $x \in Z$):** $\pi(\widetilde{S}(y))$ has weight $1 \ne 0$ ((C2) holds).
- **Class 1.2 ($\{R_{v, 1}, R_{v, 2}, R_{v, 3}, v_1, v', v''\}$, $x \in H$):** Each of $T_1, T_2, T_3$ receives exactly $2$ elements (one from $R_v$, one from $\{v_1, v', v''\}$), and $T_{4+b}$ receives $0$, so $\pi = \mathbf{0}$ ((C1) holds).
- **Class 1.3 ($\{R_{t, c}, R_{t + 1, c}\}$, $x \in H$):** Both lie in $T_c$, so $\pi = e_c + e_c = \mathbf{0}$ ((C1) holds).
- **Class 1.4 (subset of $\{R_{v, 1}, R_{v, 2}, R_{v, 3}\}$ of size $2$ or $3$, $x \in Z$):** Elements lie in distinct parts among $T_1, T_2, T_3$, so $\pi \ne \mathbf{0}$ ((C2) holds).
- **Class 1.5 (subset of $\{v_1, v', v''\}$ of size $2$ or $3$, $x \in Z$):** Elements lie in distinct parts among $T_1, T_2, T_3$, so $\pi \ne \mathbf{0}$ ((C2) holds).
- **Class 1.6 (subset of $\{v_1, v_2, v_3\}$):** All three lie in $T_{\chi(v)}$, so $\pi = (|\widetilde{S}(y)| \bmod 2) e_{\chi(v)}$, which is $\mathbf{0}$ when $|\widetilde{S}(y)| = 2$ ($x \in H$, (C1) holds) and $\ne \mathbf{0}$ when $|\widetilde{S}(y)| = 3$ ($x \in Z$, (C2) holds).
- **Class 1.7 (subset of $\{u_1, u_2, u_3, v_1, v_2, v_3\}$ for $\{u, v\} \in E$):** Since $\chi(u) \ne \chi(v)$, the two basis vectors $e_{\chi(u)}$ and $e_{\chi(v)}$ are distinct, so
  $$\pi(\widetilde{S}(y)) = \big(|\widetilde{S}(y) \cap \{u_1, u_2, u_3\}| \bmod 2\big) e_{\chi(u)} + \big(|\widetilde{S}(y) \cap \{v_1, v_2, v_3\}| \bmod 2\big) e_{\chi(v)}.$$
  This equals $\mathbf{0}$ precisely when both intersection sizes are even (which is exactly when $x \in H$ by (H4), so (C1) holds) and is $\ne \mathbf{0}$ otherwise ($x \in Z$, so (C2) holds).

By Lemma 1(3), $F \triangleq \prod_{j=1}^{3 + L} (1 \oplus \bigoplus_{a \in T_j} M_a)$ computes $f$ with exact sizes:
- $L_{\mathrm{leaf}}(F) = \sum_{a \in A} |a| = K_{\mathrm{leaf}}$;
- $L_{\mathrm{mon}}(F) = |A| = K_{\mathrm{mon}}$;
- $L_{\mathrm{node}}(F) = 1 + (3 + L) + |A| + K_{\mathrm{leaf}} = K_{\mathrm{node}}$ (and $L_{\mathrm{node}}^+(F) = K_{\mathrm{node}} + (3 + L) = K_{\mathrm{node}}^+$).

**Soundness and Simultaneous Additive Gap ($G$ is not 3-colorable $\implies$ NO instance under all four size measures).**
Let $F = \prod_{j=1}^r (1 \oplus Q_j)$ be any canonical $\Pi_3^A$ formula computing $f$, where $Q_j = \bigoplus_{T \in \mathcal{T}_j} M_T$. By Lemma 1(2), every $a \in A$ belongs to $\mathcal{T}_j$ for at least one $j \in [r]$, and every $T \in \mathcal{T}_j$ lies in $U_A$.

**Claim (Mandatory Extra Graph Monomial).** *If $G$ is not 3-colorable, then the multiset $\mathcal{M} \triangleq \biguplus_{j=1}^r \mathcal{T}_j$ cannot contain every $a \in A_{\mathrm{graph}}$ with multiplicity $1$ while having zero other monomials from $U_{A_{\mathrm{graph}}}$. That is, at least one of the following holds: (a) some $a \in A_{\mathrm{graph}}$ appears in $\mathcal{T}_j$ for at least two indices $j$, or (b) some $T \in \mathcal{T}_j$ satisfies $T \in U_{A_{\mathrm{graph}}} \setminus A_{\mathrm{graph}}$.*

*Proof of Claim.* Suppose for contradiction that every $a \in A_{\mathrm{graph}}$ appears in $\mathcal{T}_j$ for a unique index $j = c(a) \in [r]$ (inducing a partition $A_{\mathrm{graph}} = T_1 \sqcup \dots \sqcup T_r$ with $T_j \triangleq \mathcal{T}_j \cap A_{\mathrm{graph}}$) and that every remaining $T \in \mathcal{T}_j \setminus T_j$ satisfies $T \notin U_{A_{\mathrm{graph}}}$. Since $\mathcal{T}_j \subseteq U_A = U_{A_{\mathrm{graph}}} \cup U_{A_{\mathrm{dummy}}}$ by Lemma 1(2), every $T \in \mathcal{T}_j \setminus T_j$ must belong to $U_{A_{\mathrm{dummy}}}$, i.e., $D_b \subseteq T$ for some $b \in \{0, \dots, L - 1\}$. Equivalently, $\bar{T} \subseteq \bar{D}_b$, so $\bar{T}$ is identically $0$ on block $B_b$.

Now let $y \in \{0, 1\}^n$ be **any** vector having at least one $1$ in every block $B_b$, and set $x = \bar{y}$. For every $T \in \mathcal{T}_j \setminus T_j$, since $\bar{T}$ is all-$0$ on some block $B_b$ while $y$ has a $1$ in $B_b$, we have $y \not\subseteq \bar{T}$, i.e., $T \not\subseteq x$, so $M_T(x) = 0$. Therefore, for every $j \in [r]$ and every $x = \bar{y}$ whose complement $y$ has a $1$ in every block,
$$Q_j(x) = \bigoplus_{a \in T_j} M_a(x) = |T_j \cap \widetilde{S}(y)| \bmod 2.$$
In particular, this holds at $x = \overline{\hat{\gamma}}$ for **every** codeword $\gamma \in \Gamma$ (since every $\hat{\gamma}$ has a $1$ in every block). By Lemma 4, $\widetilde{S}(\hat{\gamma}) = \{u \in A_{\mathrm{graph}} : \gamma \in \mathcal{C}(u)\}$, and by Lemma 1(1), $Q_j(x) = 0$ for all $j$ when $x \in H$ while $Q_j(x) = 1$ for some $j$ when $x \in Z$. Evaluating on each codeword in $\Gamma$:
1. For every $v \in V$: $\overline{\hat{y}_{v, 12}}, \overline{\hat{y}_{v, 23}}, \overline{\hat{y}_{v, 31}} \in Z$ have preimages $\{R_{v, 1}, R_{v, 2}\}, \{R_{v, 2}, R_{v, 3}\}, \{R_{v, 3}, R_{v, 1}\}$, forcing $c(R_{v, 1}), c(R_{v, 2}), c(R_{v, 3})$ to be pairwise distinct.
2. For every $0 \le t \le N - 2$ and $c' \in \{1, 2, 3\}$: $\overline{\hat{y}_{\mathrm{path}, t, c'}} \in H$ (by (H2)) has preimage $\{R_{t, c'}, R_{t + 1, c'}\}$, forcing $c(R_{t, c'}) = c(R_{t + 1, c'})$. By induction along the path $T$, there exist three distinct global colors $c_1, c_2, c_3 \in [r]$ such that $c(R_{v, 1}) = c_1$, $c(R_{v, 2}) = c_2$, $c(R_{v, 3}) = c_3$ for all $v \in V$.
3. For every $v \in V$: $\overline{\hat{y}_{v, 1'}}, \overline{\hat{y}_{v, '''}}, \overline{\hat{y}_{v, ''1}} \in Z$ force $c(v_1), c(v'), c(v'')$ to be pairwise distinct.
4. For every $v \in V$: $\overline{\hat{y}_{h_v}} \in H$ (by (H1)) has preimage $\{R_{v, 1}, R_{v, 2}, R_{v, 3}, v_1, v', v''\}$, so every color class intersects this $6$-set evenly. Because $c(R_{v, 1}), c(R_{v, 2}), c(R_{v, 3})$ are three distinct colors $\{c_1, c_2, c_3\}$ and $c(v_1), c(v'), c(v'')$ are three distinct colors, we must have $\{c(v_1), c(v'), c(v'')\} = \{c_1, c_2, c_3\}$, and hence $c(v_1) \in \{c_1, c_2, c_3\}$.
5. For every $v \in V$: $\overline{\hat{y}_{\mathrm{eq}, v, 12}}, \overline{\hat{y}_{\mathrm{eq}, v, 23}} \in H$ (by (H3)) have preimages $\{v_1, v_2\}$ and $\{v_2, v_3\}$, forcing $c(v_1) = c(v_2) = c(v_3) \in \{c_1, c_2, c_3\}$.
6. For every edge $e = \{u, v\} \in E$: $\overline{\hat{y}_e} \in Z$ (fails (H4) since both intersection sizes are $3$, odd) has preimage $\{u_1, u_2, u_3, v_1, v_2, v_3\}$. If $c(u_1) = c(v_1)$, then all $6$ elements lie in the same color class (intersection $6$, even) and every other color class has intersection $0$, contradicting $Q_j(\overline{\hat{y}_e}) = 1$ for some $j$. Hence $c(u_1) \ne c(v_1)$.

Defining $\chi(v) \in \{1, 2, 3\}$ by $c(v_1) = c_{\chi(v)}$ yields a proper 3-coloring of $G$, contradicting that $G$ is not 3-colorable. This proves the Claim. $\square$

Now deduce the simultaneous lower bounds when $G$ is not 3-colorable! Every $a \in A_{\mathrm{graph}}$ has $|\bar{a}| \le 9 L$, so $|a| = n - |\bar{a}| \ge 768 L - 9 L = 759 L$, and hence **every** $T \in U_{A_{\mathrm{graph}}}$ satisfies $|T| \ge 759 L$. Since every $a \in A$ already appears at least once in $\mathcal{M} = \biguplus_{j=1}^r \mathcal{T}_j$, the Claim yields at least one additional element $T^* \in \mathcal{M}$ with $T^* \in U_{A_{\mathrm{graph}}}$, so:
- $L_{\mathrm{mon}}(F) = |\mathcal{M}| \ge |A| + 1 > K_{\mathrm{mon}}$;
- $L_{\mathrm{leaf}}(F) = \sum_{T \in \mathcal{M}} |T| \ge \sum_{a \in A} |a| + |T^*| \ge K_{\mathrm{leaf}} + 759 L > K_{\mathrm{leaf}}$;
- Every $T \in \mathcal{M}$ lies in $U_A$, so $|T| \ge \min_{a \in A} |a| = 768 \ge 2$ (every monomial requires a bottom $\bigwedge$-gate of fan-in $\ge 2$), and $r \ge 1$. Therefore
  $$L_{\mathrm{node}}^+(F) \ge L_{\mathrm{node}}(F) \ge 1 + 1 + (|A| + 1) + (K_{\mathrm{leaf}} + 759 L) = K_{\mathrm{leaf}} + |A| + 759 L + 3 > K_{\mathrm{leaf}} + |A| + 2 L + 7 = K_{\mathrm{node}}^+ > K_{\mathrm{node}}$$
  (using $757 L > 4$, which holds for every $L \ge 1$).

Combining Completeness, Soundness, polynomial-time constructibility, and Observation 1.2 ($\mathrm{Min}\Pi_3^A \in \mathrm{NP}$) completes the proof of Theorem 1. $\blacksquare$

---

## 5. Exact Exponential Lower Bounds, Barrier Elimination, and Companion Structural Results

### 5.1. Exact Exponential Lower Bounds for $\Pi_3^A$ and Raviv's §3.3 Barrier Remark

In §3.3 (`PaperForArchive.tex`, ll. 1493–1497), Raviv remarked that proving $\mathrm{NP}$-completeness of one of the depth-3 unate or arithmetic minimization problems via a "natural" reduction might yield new $2^{\Omega(n)}$ monotone formula lower bounds via Valiant's depth-reduction / Kabanets–Cai framework. Lemma 1 immediately yields **exact** $2^{n - o(n)}$ lower bounds for explicit $\mathsf{P}$-computable functions against $\Pi_3^A$:

**Theorem 2 (Exact Exponential $\Pi_3^A$ Lower Bounds).**
1. *For every $n \ge 1$ and $1 \le k \le n$, the negated threshold function $T_k^n(x) \triangleq \mathbf{1}_{|x| < k}$ has **exact** $\Pi_3^A$ complexity*
   $$L_{\mathrm{mon}}\big(\Pi_3^A(T_k^n)\big) = \binom{n}{k}, \qquad L_{\mathrm{leaf}}\big(\Pi_3^A(T_k^n)\big) = k \binom{n}{k}.$$
   *In particular, for $k = \lfloor n / 2 \rfloor$, $L_{\mathrm{leaf}}(\Pi_3^A(T_{\lfloor n/2 \rfloor}^n)) = \lfloor n/2 \rfloor \binom{n}{\lfloor n/2 \rfloor} = \Theta(\sqrt{n} \cdot 2^n)$.*
2. *For every $n \ge 1$, the disjunction $\mathrm{OR}_n(x) = \mathbf{1}_{|x| \ge 1}$ has **exact** $\Pi_3^A$ complexity*
   $$L_{\mathrm{mon}}\big(\Pi_3^A(\mathrm{OR}_n)\big) = 2^n - 1, \qquad L_{\mathrm{leaf}}\big(\Pi_3^A(\mathrm{OR}_n)\big) = n \cdot 2^{n - 1}.$$

*Proof.*
(1) Apply Lemma 1 to the antichain $A = \binom{[n]}{k}$ with $H = \emptyset$: then $Z = U_A = \{x \in \{0,1\}^n : |x| \ge k\} = (T_k^n)^{-1}(0)$. By Lemma 1(2), every $\Pi_3^A$ formula $F$ for $T_k^n$ has $L_{\mathrm{mon}}(F) \ge |A| = \binom{n}{k}$ and $L_{\mathrm{leaf}}(F) \ge \sum_{a \in A} |a| = k \binom{n}{k}$. Conversely, the singleton partition of $A$ yields $F(x) = \prod_{a \in \binom{[n]}{k}} (1 \oplus M_a(x))$, which computes $T_k^n$ and achieves both bounds with equality.

(2) For $\mathrm{OR}_n$, $Z = \mathrm{OR}_n^{-1}(0) = \{\mathbf{0}\}$ has size $1$. In any canonical $\Pi_3^A$ formula $F = \prod_{j=1}^r P_j$ for $\mathrm{OR}_n$, each non-trivial factor $P_j$ must satisfy $\emptyset \ne P_j^{-1}(0) \subseteq \{\mathbf{0}\}$, hence $P_j^{-1}(0) = \{\mathbf{0}\}$ and $P_j \equiv \mathrm{OR}_n$. Since $\mathrm{OR}_n(x) = 1 \oplus \prod_{i=1}^n (1 \oplus x_i) = \bigoplus_{\emptyset \ne T \subseteq [n]} M_T(x)$ is the unique multilinear ANF of $\mathrm{OR}_n$, even a single factor requires $2^n - 1$ monomials and $\sum_{k=1}^n k \binom{n}{k} = n \cdot 2^{n - 1}$ variable leaves (achieved by $r = 1$). $\blacksquare$

**Barrier Status Across All Four §3.3 Models.** Strongly exponential $2^{\Omega(n)}$ explicit lower bounds are now unconditional for every one of the four classes in Raviv §3.3: Theorem 2 above gives $\Theta(n \cdot 2^n)$ for $\Pi_3^A$; Grigoriev–Razborov (2000) give $2^{\Omega(n)}$ for $\Sigma_3^A$ ($\bigoplus \bigwedge \bigoplus$ over $\mathbb{F}_2$); and Pitassi–Robere (2017) give $2^{\Omega(n)}$ for general monotone formulas (hence for $\mathrm{Mon}\Pi_3, \mathrm{Mon}\Sigma_3, \mathrm{Unate}\Pi_3, \mathrm{Unate}\Sigma_3$). Thus no Kabanets–Cai / Valiant circuit-lower-bound barrier obstructs deterministic $\mathrm{NP}$-completeness for any of the four problems.

---

### 5.2. Exact Structural Equivalences and Separations (Theorem 3)

**Theorem 3 (Companion Structural Results).**
1. *(Exact $O(n \cdot 2^n)$ Equivalence of Unate and Monotone Depth-3 Minimization)*
   Under every polarity-symmetric size measure (variable-leaf size, bottom-gate/term count, and total gate count),
   $$\mathrm{MinUnate}\Pi_3 \equiv_p \mathrm{MinMon}\Pi_3 \equiv_p \mathrm{MinMon}\Sigma_3 \equiv_p \mathrm{MinUnate}\Sigma_3$$
   via deterministic $O(n \cdot 2^n)$-time exact reductions.
2. *(Two-Way Exact Separation between $\mathrm{Min}\Pi_3^A$ and $\mathrm{Min}\Sigma_3^A$)*
   - For every $n \ge 1$, $\mathrm{OR}_n$ satisfies $L_{\mathrm{leaf}}(\Sigma_3^A(\mathrm{OR}_n)) = n$ vs. $L_{\mathrm{leaf}}(\Pi_3^A(\mathrm{OR}_n)) = n \cdot 2^{n-1}$.
   - For $g_2(x_1, x_2, x_3, x_4) \triangleq (1 \oplus x_1 x_2)(1 \oplus x_3 x_4)$, we have $L_{\mathrm{leaf}}(\Pi_3^A(g_2)) = 4 < 6 \le L_{\mathrm{leaf}}(\Sigma_3^A(g_2)) = 8$.
   - For $E_2^4(x) \triangleq \bigoplus_{1 \le i < j \le 4} x_i x_j = \mathbf{1}_{|x| \in \{2, 3\}}$, we have $L_{\mathrm{leaf}}(\Sigma_3^A(E_2^4)) = 7 < 12 = L_{\mathrm{leaf}}(\Pi_3^A(E_2^4))$, witnessed explicitly by
     $$E_2^4(x_0, x_1, x_2, x_3) = 1 \oplus (1 \oplus x_0)(1 \oplus x_2) \oplus (x_0 \oplus x_1 \oplus x_2)(1 \oplus x_1 \oplus x_3).$$
3. *(Resolution-Closed Dual-Rail Characterization of $\mathrm{MinMon}\Sigma_3$)*
   For any $S \subseteq \{0, 1\}^m$, define its dual-rail monotone function $F_S : \{0, 1\}^{2m} \to \{0, 1\}$ by
   $$F_S(x, y) \triangleq \bigvee_{z \in S} \left(\bigwedge_{i : z_i = 1} x_i \land \bigwedge_{i : z_i = 0} y_i\right).$$
   A monotone CNF $C(x, y)$ satisfies $C \le F_S$ if and only if: (i) for every $i \in [m]$, $C$ contains a clause $K_i \subseteq \{x_i, y_i\}$, and (ii) identifying each non-tautological clause of $C$ with a clause over $\{z_i, \neg z_i\}$ via $x_i \leftrightarrow z_i, y_i \leftrightarrow \neg z_i$, every subcube $\rho \in \{0, 1, *\}^m$ disjoint from $S$ completely falsifies at least one clause of $C$.

*Proof.*
(1) Given a truth table $T_f \in \{0, 1\}^{2^n}$, scan all $n \cdot 2^{n-1}$ hypercube edges $(x, x \oplus e_i)$ in $O(n \cdot 2^n)$ time: for each coordinate $i \in [n]$, compute $p_i^+ = \bigvee_{x_i = 0} [f(x) < f(x \oplus e_i)]$ and $p_i^- = \bigvee_{x_i = 0} [f(x) > f(x \oplus e_i)]$. A Boolean function $f$ is unate iff no coordinate has $p_i^+ = p_i^- = 1$ (if any does, reject immediately for $\mathrm{MinUnate}\Pi_3/\Sigma_3$). Otherwise, flipping input coordinate $i$ whenever $p_i^- = 1$ yields a monotone function $f_{\mathrm{mon}}(x) = f(x \oplus s)$ ($s_i \triangleq p_i^-$) whose optimal monotone $\Pi_3$ (resp. $\Sigma_3$) formulas are in exact size-preserving bijection with the optimal unate $\Pi_3$ (resp. $\Sigma_3$) formulas for $f$ (if a coordinate is dummy, $p_i^+ = p_i^- = 0$, it never appears in a minimal formula). Thus $\mathrm{MinUnate}\Pi_3 \equiv_p \mathrm{MinMon}\Pi_3$ and $\mathrm{MinUnate}\Sigma_3 \equiv_p \mathrm{MinMon}\Sigma_3$. Finally, De Morgan duality $f^*(x) \triangleq \neg f(\neg x)$ maps monotone $\Pi_3$ formulas bijectively and exact-size-preservingly onto monotone $\Sigma_3$ formulas in $O(2^n)$ time.

(2) First, $\mathrm{OR}_n(x) = 1 \oplus \prod_{i=1}^n (1 \oplus x_i)$ is a $1$-term $\Sigma_3^A$ formula of leaf-size $n$ (optimal since $\mathrm{OR}_n$ depends on all $n$ variables), whereas $L_{\mathrm{leaf}}(\Pi_3^A(\mathrm{OR}_n)) = n \cdot 2^{n-1}$ by Theorem 2(2).

Second, for $g_2(x_1, x_2, x_3, x_4) = (1 \oplus x_1 x_2)(1 \oplus x_3 x_4)$, the defining expression is a $\Pi_3^A$ formula of leaf-size $4$ (optimal since $g_2$ depends on all $4$ variables). For the analytical lower bound $L_{\mathrm{leaf}}(\Sigma_3^A(g_2)) \ge 6$: expand $g_2 = 1 \oplus x_1 x_2 \oplus x_3 x_4 \oplus x_1 x_2 x_3 x_4$, which has algebraic degree $4$ and $|g_2^{-1}(1)| = 9$. Any $\Sigma_3^A$ formula $c \oplus \bigoplus_{\ell=1}^k \mathbf{1}_{B_\ell}$ computing $g_2$ must contain at least one degree-$4$ term $\mathbf{1}_{B_1}$ ($\mathrm{codim}(B_1) = 4$, hence $|B_1| = 1$ and leaf-cost $\ge 4$). If $L_{\mathrm{leaf}} \le 5$, the remaining leaf budget is $\le 1$, so there is at most one other term $\mathbf{1}_{B_2}$ of leaf-cost $1$ (a hyperplane $H$, $|H| = 8$). If $c = 0$, then $|(H \triangle B_1)| = 9$ forces $H \subseteq g_2^{-1}(1)$; however, any $3$-dimensional affine subspace $H$ intersects $\{x_1 = x_2 = 1\}$ unless $H$ is one of $\{x_1 = 0\}, \{x_2 = 0\}, \{x_1 \oplus x_2 = 1\}$, and on each of those three hyperplanes $(x_3, x_4)$ still takes the value $(1, 1)$, so $H \not\subseteq g_2^{-1}(1)$. If $c = 1$, then $|g_2^{-1}(0)| = 7$ forces $g_2^{-1}(0) \subseteq H$, impossible because $g_2^{-1}(0)$ contains $1111$ together with its four Hamming-distance-$1$ neighbors $0111, 1011, 1101, 1110$, which span all of $\mathbb{F}_2^4$. Thus $L_{\mathrm{leaf}}(\Sigma_3^A(g_2)) \ge 6$ (and exact bucket-Dijkstra over all $2^{16}$ four-variable functions in `verify.py` certifies the exact value $L_{\mathrm{leaf}}(\Sigma_3^A(g_2)) = 8$, achieved by $1 \oplus x_1 x_2 \oplus x_3 x_4 \oplus x_1 x_2 x_3 x_4$).

Third, expanding $(1 \oplus x_0)(1 \oplus x_2) = 1 \oplus x_0 \oplus x_2 \oplus x_0 x_2$ and $(x_0 \oplus x_1 \oplus x_2)(1 \oplus x_1 \oplus x_3) = x_0 \oplus x_2 \oplus x_0 x_1 \oplus x_1 x_2 \oplus x_0 x_3 \oplus x_1 x_3 \oplus x_2 x_3$ over $\mathbb{F}_2$ (using $x_1^2 = x_1$) cancels $1 \oplus 1$ and $x_0 \oplus x_2$ identically, giving $E_2^4(x)$ in $2 + (3 + 2) = 7$ leaves; exact bucket-Dijkstra and exact branch-and-bound in `verify.py` verify $L_{\mathrm{leaf}}(\Sigma_3^A(E_2^4)) = 7$ and $L_{\mathrm{leaf}}(\Pi_3^A(E_2^4)) = 12$.

(3) Every $(x, y) \in \{0, 1\}^{2m}$ with $x_i = y_i = 0$ for some $i$ satisfies $F_S(x, y) = 0$; testing $(x, y)$ with $x_i = y_i = 0$ and all other $2m - 2$ bits equal to $1$ shows that $C(x, y) = 0$ requires a clause $K_i \subseteq \{x_i, y_i\}$. Conversely, once (i) holds, $C(x, y) = 0$ whenever $\exists i, x_i = y_i = 0$. The remaining inputs $(x, y)$ (having $x_i \lor y_i = 1$ for all $i$) biject with partial assignments $\rho \in \{0, 1, *\}^m$ via $(1, 0) \mapsto 1$, $(0, 1) \mapsto 0$, $(1, 1) \mapsto *$. Under this bijection, $F_S(x, y) = 1 \iff \rho \cap S \ne \emptyset$, while a monotone clause $K$ on $(x, y)$ evaluates to $0$ on $(x, y)$ iff every literal of $K$ is fixed to $0$ by $\rho$ (i.e., $\rho$ completely falsifies the corresponding clause over $\{z_i, \neg z_i\}$). Therefore $C(x, y) \le F_S(x, y)$ on all inputs iff every $\rho$ with $\rho \cap S = \emptyset$ falsifies at least one clause of $C$. $\blacksquare$

### 5.3. Technical Obstructions for the Remaining Open Models

Why does the Antichain–Hole Partition framework of Theorem 1 not directly extend to $\mathrm{Min}\Sigma_3^A$ or $\mathrm{MinMon}\Pi_3/\Sigma_3$?
- **For $\mathrm{Min}\Sigma_3^A$ ($\bigoplus \bigwedge \bigoplus$):** Unlike $\Pi_3^A$ (whose top $\bigwedge$-gate confines every factor $Q_j$ to $\mathrm{supp}(Q_j) \subseteq f^{-1}(0)$ with zero inter-factor cancellation) and unlike $\mathrm{DNF} \circ \mathrm{XOR}$ ($\bigvee \bigwedge \bigoplus$, proved $\mathrm{NP}$-complete by Hirahara–Oliveira–Santhanam 2018), the top $\bigoplus$-gate of $\Sigma_3^A$ permits arbitrary mod-$2$ cancellation of affine subspaces outside $f^{-1}(1)$. Proving sharp constant-factor lower bounds on $\Sigma_3^A$ against arbitrary cancellations across subspaces of all dimensions $0 \le d \le n$ remains open.
- **For $\mathrm{MinMon}\Pi_3 \equiv_p \mathrm{MinMon}\Sigma_3$:** In $\mathrm{Mon}\Sigma_3$, the middle gate is $\bigwedge$ (no cancellation) and the bottom gate is $\bigvee$. As Theorem 3(3) shows, even in the dual-rail embedding $F_S$, a single monotone CNF can merge a length-$k$ hypercube path at cost $m + k^2$ (average $2\sqrt{m}$ per point instead of $m/2$), defeating cycle-matching and Gimpel-checkerboard reductions; moreover, unlike general depth-3 formulas (where Ilango 2020 lifted $\mathrm{NP}$-hardness of $\mathrm{MinDNF}$ via randomized quasipolynomial direct sums), $\mathrm{MinMonDNF}$ is in $\mathsf{P}$, so depth-lifting from monotone depth-2 does not yield $\mathrm{NP}$-hardness.

---

## 6. Independent Computational Verification (`verify.py`)

The companion script `targets/raviv-1306.3766-min-depth3-unate-arith/verify.py` uses **100% pure Python standard library and exact integer arithmetic** (zero external dependencies, zero floating-point literals or calls, and zero `/` true division, enforced by its own AST self-audit), verifying:
- **Suite 0 (AST Self-Audit):** Verifies zero float literals, zero `float()` calls, and zero `/` (`ast.Div`) across the entire file.
- **Suite 1 (Lemma 1 — Antichain–Hole Partition Theorem):** Cross-checks Lemma 1 against an exact pure-integer branch-and-bound $\mathrm{Min}\Pi_3^A$ solver on $155$ random antichain+hole instances at $n = 4$ ($11$ YES), $73$ random + planted instances at $n = 5$ ($10$ YES), and an explicit $n = 6$ YES/NO switch gadget ($\mathrm{opt}_{\mathrm{YES}} = 16 = \sum |a|$ vs. $\mathrm{opt}_{\mathrm{NO}} = 21 > 16$), confirming $0$ mismatches and $L_{\mathrm{leaf}} \ge \sum_{a \in A} |a|$ in every case.
- **Suite 2 (Lemma 2 — Degree-4 3-Coloring Splitter):** Exhaustively checks all $3^5 = 243$ colorings of $K_2 + \overline{K_3}$ (max degree $4$, forcing $c(x) = c(y_1) = c(y_2)$ in all $6$ proper 3-colorings) and verifies the binary-tree degree-splitting transformation on $K_6$ (non-3-colorable, $\Delta = 4$) and $K_{3, 5}$ (3-colorable, $\Delta = 4$).
- **Suite 3 (Lemma 3 — Exact Integer Bounds & Deterministic Method of Conditional Expectations):** Verifies the exact integer inequalities $259^{80} < 3 \cdot 256^{80}$ and $\binom{M}{2} \cdot 259^{80 k} < 4^k \cdot 256^{80 k}$ for $M \in [2, 1000]$, and runs the deterministic derandomized code generator on a colliding regime $M = 270 > 256$ ($L = 1920$, $\max\mathrm{agree} = 8 < 24 = L/80$), certifying exact potential $\Phi(\gamma) < 4^k$.
- **Suite 4 (Lemmas 4–6 & Theorem 1 End-to-End):** Builds the full reduction on $K_3$ (3-col), $K_4$ (non-3-col), $C_5$ (3-col), $W_4$ (3-col), Petersen (3-col), and an $18$-vertex max-degree-$4$ graph $K_4 \sqcup \mathrm{Circ}_{14}(1, 3)$ with $|\Gamma| = 265 > 256$ (non-3-col, forcing genuine collisions $\max\mathrm{agree} = 8 < 24$), checking: (i) strict antichain property of $A$; (ii) Shared-Codeword Clique Lemma 5(2) across all non-sharing pairs; (iii) exact switch intersection Lemma 5(3); (iv) Triple-Vertex Exclusion Lemma 5(4) across all vertex triples; (v) exact intended preimages $\widetilde{S}(\hat{\gamma})$ for all $\gamma \in \Gamma$; (vi) explicit YES partition checking (C1)/(C2) on all codeword classes and all $63$ non-empty subsets of every graph-edge $6$-set for 3-colorable graphs; and (vii) exact additive gap $759 L > 2 L + 7$.
- **Suite 5 (Theorems 2 & 3):** Verifies exact $L_{\mathrm{leaf}}(\Pi_3^A(T_k^n)) = k \binom{n}{k}$ and $L_{\mathrm{leaf}}(\Pi_3^A(\mathrm{OR}_n)) = n \cdot 2^{n-1}$ for $n = 2, 3, 4$; runs exact pure-integer bucket-Dijkstra over all $2^{16} = 65{,}536$ four-variable functions to certify $\Pi_3^A(g_2) = 4 < \Sigma_3^A(g_2) = 8$, $\Sigma_3^A(E_2^4) = 7 < \Pi_3^A(E_2^4) = 12$, and $\Sigma_3^A(\mathrm{OR}_4) = 4 < \Pi_3^A(\mathrm{OR}_4) = 32$; verifies the $7$-leaf $\Sigma_3^A$ identity for $E_2^4$ on all $16$ inputs; verifies the $O(n \cdot 2^n)$ Unate $\leftrightarrow$ Monotone polarity collapse on all $256$ three-variable functions ($104$ unate); and verifies Theorem 3(3) on $m = 3$ dual-rail examples.

---

## References

- E. Allender, L. Hellerstein, P. McCabe, T. Pitassi, and M. Saks (2008), *Minimizing DNF formulas and $\mathrm{AC}^0$ circuits given a truth table*, SIAM J. Comput. 38(1), 63–84.
- M. R. Garey, D. S. Johnson, and L. Stockmeyer (1976), *Some simplified NP-complete graph problems*, Theor. Comput. Sci. 1(3), 237–267.
- D. Grigoriev and A. A. Razborov (2000), *Exponential lower bounds for depth 3 arithmetic circuits in algebras of functions over finite fields*, Appl. Algebra Eng. Commun. Comput. 10(6), 465–487.
- S. Hirahara, I. C. Oliveira, and R. Santhanam (2018), *NP-hardness of minimum circuit size problem for $\mathrm{OR}$-$\mathrm{AND}$-$\mathrm{MOD}$ circuits*, CCC 2018, LIPIcs 102, 5:1–5:31.
- R. Ilango (2020/2024), *Constant depth formula and partial function versions of MCSP are hard*, FOCS 2020 / SIAM J. Comput. 53(6).
- T. Pitassi and R. Robere (2017), *Strongly exponential lower bounds for monotone computation*, STOC 2017, 1246–1255.
- N. Raviv (2013), *Truth Table Minimization of Computational Models*, M.Sc. thesis, Technion, `arXiv:1306.3766v1`.
