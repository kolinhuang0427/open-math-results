# Proof: `#P`-Hardness of the Linear Extension Diameter of Distributive Lattices

**Target:** `arXiv:0907.1793v1` (Stefan Felsner, Mareike Massow, *Linear Extension Diameter of Downset Lattices of 2-Dimensional Posets*, *SIAM J. Discrete Math.* 2011, `doi:10.1137/09076653x`; *ENDM* 2009, `doi:10.1016/j.endm.2009.07.051`), `led_DP.tex` L780–782 (Open Problem 1):

> *"Is it possible to compute the linear extension diameter of an arbitrary distributive lattice in polynomial time, or even characterize its diametral pairs of linear extensions?"*

**Answer:** **NO** (assuming $\mathrm{FP} \ne \#\mathrm{P}$; in particular, assuming $\mathrm{P} \ne \mathrm{NP}$). Under the paper's representation model (`led_DP.tex` L75 & L571) — where a finite distributive lattice $\mathcal{D} \cong \mathcal{D}_{\mathbf{P}}$ is represented by its poset $\mathbf{P}$ of join-irreducible elements and running time is measured in $|\mathbf{P}|$ — computing $\mathrm{led}(\mathcal{D}_{\mathbf{P}})$ is **`#P`-hard** (under a single polynomial-time Turing oracle call), even when $\mathbf{P}$ is restricted to height $2$.

*(Explicit non-claims: This proof does **not** settle the complexity when $\mathcal{D}_{\mathbf{P}}$ is given explicitly as a poset of size $|\mathcal{D}_{\mathbf{P}}|$, nor does it give a structural characterization of diametral pairs of $\mathcal{D}_{\mathbf{P}}$ for arbitrary $\mathbf{P}$. Also note that we prove `#P`-hardness, not `#P`-completeness.)*

---

## Theorem

Let $\mathbf{G}$ be any finite poset on $n \ge 1$ elements, let $a(\mathbf{G}) := |\mathcal{D}_{\mathbf{G}}|$ denote the number of antichains (equivalently, downsets) of $\mathbf{G}$, and for any integer $k \ge 1$ let $\mathbf{P}_k(\mathbf{G}) := \mathbf{G} \sqcup A_k$ be the disjoint union of $\mathbf{G}$ with a $k$-element antichain $A_k$ (so $|\mathbf{P}_k(\mathbf{G})| = n + k$, and $\mathbf{P}_k(\mathbf{G})$ has height $2$ whenever $\mathbf{G}$ has height $2$). Then:
$$\frac{4^k a(\mathbf{G})^2 - 2^k a(\mathbf{G})^2 - k 2^k a(\mathbf{G})}{4} \;\le\; \mathrm{led}\bigl(\mathcal{D}_{\mathbf{P}_k(\mathbf{G})}\bigr) \;\le\; \frac{4^k a(\mathbf{G})^2 - 2^k a(\mathbf{G})}{4}.$$

In particular, setting $k := 2n + 3$ (so $|\mathbf{P}_k(\mathbf{G})| = 3n + 3$), we have
$$a(\mathbf{G})^2 - 1 \;<\; \frac{4\,\mathrm{led}\bigl(\mathcal{D}_{\mathbf{P}_{2n+3}(\mathbf{G})}\bigr)}{4^{2n+3}} \;<\; a(\mathbf{G})^2,$$
and therefore
$$a(\mathbf{G}) = \sqrt{\left\lceil \frac{4\,\mathrm{led}\bigl(\mathcal{D}_{\mathbf{P}_{2n+3}(\mathbf{G})}\bigr)}{4^{2n+3}} \right\rceil}.$$

**Corollary.** Computing $\mathrm{led}(\mathcal{D}_{\mathbf{P}})$ from a finite poset $\mathbf{P}$ is `#P`-hard, even for posets $\mathbf{P}$ of height $2$. In particular, no algorithm computes $\mathrm{led}(\mathcal{D}_{\mathbf{P}})$ in time polynomial in $|\mathbf{P}|$ unless $\mathrm{FP} = \#\mathrm{P}$ (which implies $\mathrm{P} = \mathrm{NP}$).

*Proof of Corollary.* Any finite bipartite graph $H = (U \sqcup V, E)$ defines in polynomial time a poset $\mathbf{G}(H)$ on $U \sqcup V$ of height at most $2$ by setting $u < v$ iff $(u, v) \in E$ ($u \in U, v \in V$). A subset $S \subseteq U \sqcup V$ is an antichain of $\mathbf{G}(H)$ iff $S$ contains no edge of $E$, i.e., iff $S$ is an independent set of $H$ (equivalently, $(U \sqcup V) \setminus S$ is a vertex cover of $H$). Counting independent sets (equivalently, vertex covers) in a bipartite graph — and hence counting antichains in a height-$2$ poset — is `#P`-complete (Provan and Ball, 1983, *SIAM J. Comput.* **12**(4):777–788, `doi:10.1137/0212053`). Given $H$ on $n = |U| + |V| \ge 1$ vertices, constructing $\mathbf{P} := \mathbf{P}_{2n+3}(\mathbf{G}(H))$ takes $O(n^2)$ time, produces a poset on $3n + 3$ elements of height at most $2$, and a single query returning the integer $\mathrm{led}(\mathcal{D}_{\mathbf{P}})$ (at most $2(3n+3)$ bits long) yields $a(\mathbf{G}(H)) = \sqrt{\lceil 4\,\mathrm{led}(\mathcal{D}_{\mathbf{P}}) / 4^{2n+3} \rceil}$ in polynomial time via exact integer arithmetic. $\square$

---

## 1. Self-Contained Proof of the Upper Bound

We prove that for **every** finite poset $\mathbf{P}$ (no dimension restriction),
$$\mathrm{led}(\mathcal{D}_{\mathbf{P}}) \le \frac{a(\mathbf{P})^2 - a(\mathbf{P})}{4}. \tag{1}$$
*(This follows from Theorem `\ref{thm_diam_downlat_upper}` of `arXiv:0907.1793v1`; we include a complete self-contained proof for full rigor.)*

**Lemma 1 (Harris / Kleitman inequality for two downsets in $2^K$).** Let $K$ be a finite set of size $d \ge 0$, and let $\mathcal{F}_1, \mathcal{F}_2 \subseteq 2^K$ be downward-closed families (i.e., $S \in \mathcal{F}_i$ and $S' \subseteq S$ imply $S' \in \mathcal{F}_i$). Then
$$2^d |\mathcal{F}_1 \cap \mathcal{F}_2| \ge |\mathcal{F}_1| \cdot |\mathcal{F}_2|.$$

*Proof.* By induction on $d$. For $d = 0$, $2^K = \{\emptyset\}$ and each $\mathcal{F}_i$ is either $\emptyset$ or $\{\emptyset\}$, so $1 \cdot |\mathcal{F}_1 \cap \mathcal{F}_2| = |\mathcal{F}_1| \cdot |\mathcal{F}_2|$.

For $d \ge 1$, fix $x \in K$ and let $K' := K \setminus \{x\}$. For $i \in \{1, 2\}$, define
$$\mathcal{A}_i := \{S \subseteq K' \mid S \in \mathcal{F}_i\}, \qquad \mathcal{B}_i := \{S \subseteq K' \mid S \cup \{x\} \in \mathcal{F}_i\}.$$
Because each $\mathcal{F}_i$ is downward-closed, $\mathcal{A}_i$ and $\mathcal{B}_i$ are downward-closed in $2^{K'}$ and satisfy $\mathcal{B}_i \subseteq \mathcal{A}_i$ (hence $|\mathcal{A}_i| \ge |\mathcal{B}_i|$). Moreover, $|\mathcal{F}_i| = |\mathcal{A}_i| + |\mathcal{B}_i|$ and $|\mathcal{F}_1 \cap \mathcal{F}_2| = |\mathcal{A}_1 \cap \mathcal{A}_2| + |\mathcal{B}_1 \cap \mathcal{B}_2|$. Applying the induction hypothesis to $(\mathcal{A}_1, \mathcal{A}_2)$ and $(\mathcal{B}_1, \mathcal{B}_2)$ yields
$$2^d |\mathcal{F}_1 \cap \mathcal{F}_2| \ge 2\bigl(|\mathcal{A}_1||\mathcal{A}_2| + |\mathcal{B}_1||\mathcal{B}_2|\bigr) = (|\mathcal{A}_1| + |\mathcal{B}_1|)(|\mathcal{A}_2| + |\mathcal{B}_2|) + (|\mathcal{A}_1| - |\mathcal{B}_1|)(|\mathcal{A}_2| - |\mathcal{B}_2|) \ge |\mathcal{F}_1| \cdot |\mathcal{F}_2|. \quad\square$$

*Proof of (1).* Recall that every downset $X \in \mathcal{D}_{\mathbf{P}}$ is uniquely determined by the antichain $A = \max(X)$ of its maximal elements, with inverse $A \mapsto A^\downarrow := \{p \in \mathbf{P} \mid \exists a \in A,\; p \le a\}$; hence $|\mathcal{D}_{\mathbf{P}}| = a(\mathbf{P})$.

Partition the set of ordered pairs $(A, B)$ of antichains of $\mathbf{P}$ into equivalence classes
$$\mathcal{C}_{D,I} := \{(A, B) \mid A \triangle B = D \;\text{ and }\; A \cap B = I\}.$$
Fix any class $\mathcal{C}_{D,I}$ and fix any two linear extensions $L_1, L_2$ of $\mathcal{D}_{\mathbf{P}}$.

- **Case $D = \emptyset$:** Then $A = B = I$, so $\mathcal{C}_{\emptyset, I} = \{(I, I)\}$ contributes $0$ reversals. (There are exactly $a(\mathbf{P})$ such pairs $(I, I)$.)
- **Case $D \ne \emptyset$:** Choose any $(A, B) \in \mathcal{C}_{D,I}$. Since $D = (A \setminus B) \sqcup (B \setminus A)$ is a union of two antichains, the induced subposet $\mathbf{P}[D]$ has height at most $2$, and every comparability $u < v$ in $\mathbf{P}[D]$ has one endpoint in $A \setminus B$ and the other in $B \setminus A$. Moreover, every element of $I$ is incomparable in $\mathbf{P}$ with every element of $D$ (since $I \cup (A \setminus B) = A$ and $I \cup (B \setminus A) = B$ are both antichains).

  Let $\mathcal{K}$ be the set of connected components of the comparability graph of $\mathbf{P}[D]$, and set $d := |\mathcal{K}| \ge 1$. For each $\kappa \in \mathcal{K}$, let $\mathrm{Max}(\kappa)$ be the set of maximal elements of $\kappa$, and set $\mathrm{Min}'(\kappa) := \emptyset$ if $|\kappa| = 1$ and $\mathrm{Min}'(\kappa) := \kappa \setminus \mathrm{Max}(\kappa)$ if $|\kappa| \ge 2$. Notice that $\mathrm{Max}(\kappa) \ne \emptyset$, $\mathrm{Max}(\kappa) \cap \mathrm{Min}'(\kappa) = \emptyset$, and every element of $\mathrm{Min}'(\kappa)$ is strictly below some element of $\mathrm{Max}(\kappa)$ (since $\mathbf{P}[D]$ has height at most $2$). Hence $\mathrm{Min}'(\kappa)^\downarrow \subsetneq \mathrm{Max}(\kappa)^\downarrow$.

  For each subset $S \subseteq \mathcal{K}$, define
  $$A_S := I \cup \bigcup_{\kappa \in S} \mathrm{Max}(\kappa) \cup \bigcup_{\kappa \in \mathcal{K} \setminus S} \mathrm{Min}'(\kappa), \qquad B_S := I \cup \bigcup_{\kappa \in S} \mathrm{Min}'(\kappa) \cup \bigcup_{\kappa \in \mathcal{K} \setminus S} \mathrm{Max}(\kappa).$$
  The map $S \mapsto (A_S, B_S)$ is a **bijection** between $2^{\mathcal{K}}$ and $\mathcal{C}_{D,I}$:
  - Each $A_S, B_S$ is an antichain (elements of different components are incomparable, $I$ is incomparable with $D$, and both $\mathrm{Max}(\kappa)$ and $\mathrm{Min}'(\kappa)$ are antichains) with $A_S \cap B_S = I$ and $A_S \triangle B_S = D$.
  - Distinct $S, S' \subseteq \mathcal{K}$ differ on some $\kappa$, and $\mathrm{Max}(\kappa) \subseteq A_S \iff \kappa \in S$, so the map is injective.
  - Conversely, for any $(A', B') \in \mathcal{C}_{D,I}$ and any $\kappa \in \mathcal{K}$: if $|\kappa| = 1$, its single element lies in exactly one of $A' \setminus B'$ or $B' \setminus A'$; if $|\kappa| \ge 2$, every edge $u < v$ of $\kappa$ separates $A' \setminus B'$ from $B' \setminus A'$, and since $\kappa$ is connected and bipartite with parts $\mathrm{Min}'(\kappa)$ and $\mathrm{Max}(\kappa)$, its 2-coloring is unique, so either $A' \cap \kappa = \mathrm{Max}(\kappa)$ and $B' \cap \kappa = \mathrm{Min}'(\kappa)$, or vice versa. Putting $\kappa \in S$ iff $\mathrm{Max}(\kappa) \subseteq A'$ gives $(A', B') = (A_S, B_S)$.

  Thus $|\mathcal{C}_{D,I}| = 2^d$, and note $A_{\mathcal{K} \setminus S} = B_S$ and $B_{\mathcal{K} \setminus S} = A_S$. Also, whenever $S' \subseteq S \subseteq \mathcal{K}$, the inclusion $\mathrm{Min}'(\kappa)^\downarrow \subseteq \mathrm{Max}(\kappa)^\downarrow$ gives $A_{S'}^\downarrow \subseteq A_S^\downarrow$ and $B_S^\downarrow \subseteq B_{S'}^\downarrow$.

  - If $d = 1$ ($\mathcal{K} = \{\kappa\}$), then $\emptyset \subset \mathcal{K}$ gives $A_\emptyset^\downarrow \subsetneq A_{\mathcal{K}}^\downarrow = B_\emptyset^\downarrow$, so the unique unordered pair $\{A_\emptyset^\downarrow, B_\emptyset^\downarrow\}$ is comparable in $\mathcal{D}_{\mathbf{P}}$ and contributes $0$ reversals.
  - If $d \ge 2$, define $\mathcal{F}_i := \{S \subseteq \mathcal{K} \mid A_S^\downarrow <_{L_i} B_S^\downarrow\}$ for $i \in \{1, 2\}$. Because $A_S \ne B_S$ (as $D \ne \emptyset$) and $L_i$ is a total order, we have $\mathcal{K} \setminus S \in \mathcal{F}_i \iff S \notin \mathcal{F}_i$, so $|\mathcal{F}_i| = 2^{d-1}$. Whenever $S \in \mathcal{F}_i$ and $S' \subseteq S$, we have $A_{S'}^\downarrow \subseteq A_S^\downarrow <_{L_i} B_S^\downarrow \subseteq B_{S'}^\downarrow$, so $S' \in \mathcal{F}_i$; hence $\mathcal{F}_1$ and $\mathcal{F}_2$ are downward-closed. By Lemma 1,
    $$|\mathcal{F}_1 \cap \mathcal{F}_2| \ge 2^{-d} \cdot 2^{d-1} \cdot 2^{d-1} = 2^{d-2}.$$
    Furthermore, $S \in (\mathcal{F}_1 \cup \mathcal{F}_2)^c \iff \mathcal{K} \setminus S \in \mathcal{F}_1 \cap \mathcal{F}_2$, so $|(\mathcal{F}_1 \cup \mathcal{F}_2)^c| = |\mathcal{F}_1 \cap \mathcal{F}_2| \ge 2^{d-2}$. Therefore,
    $$|\mathcal{F}_1 \triangle \mathcal{F}_2| = 2^d - |\mathcal{F}_1 \cap \mathcal{F}_2| - |(\mathcal{F}_1 \cup \mathcal{F}_2)^c| \le 2^{d-1}.$$
    An unordered pair $\{A_S^\downarrow, B_S^\downarrow\}$ is reversed between $L_1$ and $L_2$ iff both $S$ and $\mathcal{K} \setminus S$ belong to $\mathcal{F}_1 \triangle \mathcal{F}_2$. Thus $\mathcal{C}_{D,I}$ contributes $\frac{1}{2}|\mathcal{F}_1 \triangle \mathcal{F}_2| \le 2^{d-2} = \frac{1}{4}|\mathcal{C}_{D,I}|$ unordered reversals.

Every unordered pair of distinct downsets $\{X, Y\}$ belongs to a unique class $\mathcal{C}_{D,I}$ (with $D \ne \emptyset$), and summing the bound over all classes yields
$$\mathrm{dist}(L_1, L_2) \le \sum_{D \ne \emptyset,\, d \ge 2} \frac{1}{4}|\mathcal{C}_{D,I}| \le \frac{1}{4}\bigl(a(\mathbf{P})^2 - a(\mathbf{P})\bigr).$$

Applying (1) to $\mathbf{P}_k(\mathbf{G}) = \mathbf{G} \sqcup A_k$, where $a(\mathbf{P}_k(\mathbf{G})) = 2^k a(\mathbf{G})$ (since antichains of a disjoint union are independent choices of an antichain of $\mathbf{G}$ and a subset of $A_k$), gives the upper bound of the Theorem:
$$\mathrm{led}\bigl(\mathcal{D}_{\mathbf{P}_k(\mathbf{G})}\bigr) \le \frac{4^k a(\mathbf{G})^2 - 2^k a(\mathbf{G})}{4}. \quad\square$$

---

## 2. Proof of the Lower Bound

**Lemma 2 (Downset revlex orders).** Let $\mathbf{P}$ be any finite poset and let $\sigma$ be any linear extension of $\mathbf{P}$. For distinct downsets $X, Y \in \mathcal{D}_{\mathbf{P}}$, define
$$X <'_\sigma Y \iff \max_\sigma(X \triangle Y) \in Y.$$
Then $<'_\sigma$ is a linear extension of $\mathcal{D}_{\mathbf{P}}$.

*Proof.* Order the elements of $\mathbf{P}$ along $\sigma$ as $p_0 <_\sigma p_1 <_\sigma \cdots <_\sigma p_{N-1}$, and map each downset $X \in \mathcal{D}_{\mathbf{P}}$ to the nonnegative integer $\mathrm{key}_\sigma(X) := \sum_{p_j \in X} 2^j$. This map is injective, and for distinct $X, Y \in \mathcal{D}_{\mathbf{P}}$, the most significant bit position where $\mathrm{key}_\sigma(X)$ and $\mathrm{key}_\sigma(Y)$ differ is precisely the index of $\max_\sigma(X \triangle Y)$. Hence $X <'_\sigma Y \iff \mathrm{key}_\sigma(X) < \mathrm{key}_\sigma(Y)$, proving that $<'_\sigma$ is a strict total order on $\mathcal{D}_{\mathbf{P}}$. Moreover, if $X \subsetneq Y$, then $X \triangle Y = Y \setminus X \subseteq Y$, so $\max_\sigma(X \triangle Y) \in Y$, giving $X <'_\sigma Y$. $\square$

*Proof of the lower bound.* Write $a := a(\mathbf{G})$, list the elements of $A_k$ as $c_1, \dots, c_k$, and choose any linear extension $\sigma_{\mathbf{G}}$ of $\mathbf{G}$. Define two linear extensions of $\mathbf{P} := \mathbf{P}_k(\mathbf{G}) = \mathbf{G} \sqcup A_k$:
$$\sigma := (c_1, \dots, c_k, \sigma_{\mathbf{G}}), \qquad \tau := (\sigma_{\mathbf{G}}, c_k, \dots, c_1),$$
so every element of $\mathbf{G}$ is $\sigma$-above every element of $A_k$, every element of $A_k$ is $\tau$-above every element of $\mathbf{G}$, and $\tau$ reverses $\sigma$ on $A_k$. (Both $\sigma$ and $\tau$ are valid linear extensions of $\mathbf{G} \sqcup A_k$ because $\mathbf{G}$ and $A_k$ are incomparable and $A_k$ is an antichain.)

By Lemma 2, $L_1 := ({<'_\sigma})$ and $L_2 := ({<'_\tau})$ are linear extensions of $\mathcal{D}_{\mathbf{P}}$. Every downset of $\mathbf{P}$ decomposes uniquely as $X \sqcup S$ with $X \in \mathcal{D}_{\mathbf{G}}$ and $S \subseteq A_k$, and
$$(X \sqcup S) \triangle (Y \sqcup T) = (X \triangle Y) \sqcup (S \triangle T).$$
We count unordered pairs $\{X \sqcup S, Y \sqcup T\}$ reversed between $L_1$ and $L_2$ in two disjoint cases:

1. **Case $X \ne Y$ and $S \ne T$:**
   Then $X \triangle Y \ne \emptyset$ and $S \triangle T \ne \emptyset$, so $\max_\sigma\bigl((X \triangle Y) \sqcup (S \triangle T)\bigr) = \max_{\sigma_{\mathbf{G}}}(X \triangle Y) \in X \triangle Y$ and $\max_\tau\bigl((X \triangle Y) \sqcup (S \triangle T)\bigr) = \max_\tau(S \triangle T) \in S \triangle T$.

   Fix any unordered pair $\{X, Y\}$ of distinct downsets of $\mathbf{G}$ and any unordered pair $\{S, T\}$ of distinct subsets of $A_k$. Relabeling if necessary, assume $\max_{\sigma_{\mathbf{G}}}(X \triangle Y) \in Y$ and $\max_\tau(S \triangle T) \in T$. Among the two unordered pairs $\{X \sqcup S, Y \sqcup T\}$ and $\{X \sqcup T, Y \sqcup S\}$:
   - For $\{X \sqcup S, Y \sqcup T\}$: $Y \sqcup T$ contains both $\max_\sigma$ and $\max_\tau$, so $X \sqcup S <'_\sigma Y \sqcup T$ and $X \sqcup S <'_\tau Y \sqcup T$ (not reversed).
   - For $\{X \sqcup T, Y \sqcup S\}$: $Y \sqcup S$ contains $\max_\sigma$ while $X \sqcup T$ contains $\max_\tau$, so $X \sqcup T <'_\sigma Y \sqcup S$ and $Y \sqcup S <'_\tau X \sqcup T$ (**reversed**).

   Hence each pair $(\{X, Y\}, \{S, T\})$ yields exactly $1$ reversal, contributing
   $$\binom{a}{2}\binom{2^k}{2} = \frac{a(a-1)}{2} \cdot \frac{2^k(2^k-1)}{2} = \frac{(4^k - 2^k)(a^2 - a)}{4}.$$

2. **Case $X = Y$ and $S \ne T$:**
   Then $(X \sqcup S) \triangle (X \sqcup T) = S \triangle T \subseteq A_k$, so $\max_\sigma = \max_{c_1 < \cdots < c_k}(S \triangle T)$ and $\max_\tau = \min_{c_1 < \cdots < c_k}(S \triangle T)$. Thus $\{X \sqcup S, X \sqcup T\}$ is reversed iff $|S \triangle T| \ge 2$ and the minimum and maximum elements of $S \triangle T$ (in the order $c_1, \dots, c_k$) lie on opposite sides of $(S, T)$.

   For each fixed $D \subseteq A_k$ with $|D| \ge 2$, the ordered pairs $(S, T)$ with $S \triangle T = D$ correspond bijectively to subsets $S \cap D \subseteq D$ (for the elements of $D$) times subsets $S \setminus D \subseteq A_k \setminus D$ (for $S \cap T$), giving $2^{|D|} \cdot 2^{k - |D|} = 2^k$ ordered pairs. Exactly half of these ($2^{k-1}$) place $\min(D)$ and $\max(D)$ in different sets (since flipping membership of $\min(D)$ while keeping $\max(D)$ fixed is a fixed-point-free involution), yielding $2^{k-2}$ unordered pairs.

   Counting all subsets $D \subseteq A_k$ with $|D| \ge 2$, there are $2^k - 1 - k$ such subsets. Multiplying by $a$ choices of $X \in \mathcal{D}_{\mathbf{G}}$ contributes
   $$a \cdot (2^k - 1 - k) \cdot 2^{k-2} = \frac{\bigl(4^k - (k+1)2^k\bigr)a}{4}.$$

*(Note: Case $X \ne Y, S = T$ contributes $\ge 0$ reversals.)* Adding Cases 1 and 2 gives
$$\mathrm{led}(\mathcal{D}_{\mathbf{P}}) \ge \mathrm{dist}(L_1, L_2) \ge \frac{(4^k - 2^k)(a^2 - a) + (4^k - (k+1)2^k)a}{4} = \frac{4^k a^2 - 2^k a^2 - k 2^k a}{4}. \quad\square$$

---

## 3. Verification of the Exact Rounding Formula ($k = 2n + 3$)

For any $n$-element poset $\mathbf{G}$ ($n \ge 1$), every antichain is a subset of $\mathbf{G}$, so $2 \le a(\mathbf{G}) \le 2^n$. With $k := 2n + 3$, multiplying the Theorem's sandwich by $4 / 4^k$ yields
$$a(\mathbf{G})^2 - \frac{a(\mathbf{G})^2 + k\,a(\mathbf{G})}{2^k} \;\le\; \frac{4\,\mathrm{led}\bigl(\mathcal{D}_{\mathbf{P}_k(\mathbf{G})}\bigr)}{4^k} \;\le\; a(\mathbf{G})^2 - \frac{a(\mathbf{G})}{2^k} \;<\; a(\mathbf{G})^2.$$
Since $a(\mathbf{G}) \le 2^n$ and $2n + 3 \le 3 \cdot 2^n < 7 \cdot 2^n$ for all integers $n \ge 1$ (check: $n = 1 \Rightarrow 5 < 14$; step: adding $2$ vs adding $7 \cdot 2^n \ge 14$), we have
$$a(\mathbf{G})^2 + k\,a(\mathbf{G}) \le 4^n + (2n + 3)2^n < 8 \cdot 4^n = 2^{2n + 3} = 2^k.$$
Therefore $\frac{a(\mathbf{G})^2 + k\,a(\mathbf{G})}{2^k} < 1$, giving
$$a(\mathbf{G})^2 - 1 \;<\; \frac{4\,\mathrm{led}\bigl(\mathcal{D}_{\mathbf{P}_k(\mathbf{G})}\bigr)}{4^k} \;<\; a(\mathbf{G})^2.$$
Consequently, the unique integer in the half-open interval $\bigl[\frac{4\,\mathrm{led}(\mathcal{D}_{\mathbf{P}_k(\mathbf{G})})}{4^k},\, \frac{4\,\mathrm{led}(\mathcal{D}_{\mathbf{P}_k(\mathbf{G})})}{4^k} + 1\bigr)$ is $a(\mathbf{G})^2$, i.e.,
$$a(\mathbf{G})^2 = \left\lceil \frac{4\,\mathrm{led}\bigl(\mathcal{D}_{\mathbf{P}_{2n+3}(\mathbf{G})}\bigr)}{4^{2n+3}} \right\rceil = \left\lfloor \frac{4\,\mathrm{led}\bigl(\mathcal{D}_{\mathbf{P}_{2n+3}(\mathbf{G})}\bigr) + 4^{2n+3} - 1}{4^{2n+3}} \right\rfloor,$$
and taking the exact integer square root yields $a(\mathbf{G})$. $\blacksquare$

---

## References

- S. Felsner, M. Massow, *Linear Extension Diameter of Downset Lattices of 2-Dimensional Posets*, `arXiv:0907.1793v1` (2009); *SIAM J. Discrete Math.* **25**(1):112–129 (2011), `doi:10.1137/09076653x`; extended abstract in *Electron. Notes Discrete Math.* **34**:313–317 (2009), `doi:10.1016/j.endm.2009.07.051`.
- J. S. Provan, M. O. Ball, *The Complexity of Counting Cuts and of Computing the Probability that a Graph is Connected*, *SIAM J. Comput.* **12**(4):777–788 (1983), `doi:10.1137/0212053`.
