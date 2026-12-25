# Decidability of Alternating Register Automata over Tree-Like Partial Orders

**Target:** Diego Figueira, *"Alternating register automata on finite data words and trees"*, *Logical Methods in Computer Science* (**LMCS**), Vol. **8**(1:22), pp. 1–43, 2012 (`doi:10.2168/lmcs-8(1:22)2012`; `arXiv:1202.3957v2`), **Open question 3.24** (§3.3, p. 19).

---

## 1. Definitions and Main Theorem

### 1.1. Tree-Like Partial Orders and $(b, c)$-Tree-Like Domains

A strict partial order $(D, <)$ is a **tree-like partial order** (or *lower semilinear meet-poset*) if:
1. For every $d \in D$, the strict down-set $\{x \in D : x < d\}$ is linearly ordered by $<$; and
2. Every pair $x, y \in D$ that has a common lower bound in $D$ possesses a greatest lower bound (meet) $x \wedge y \in D$.

We write $x \perp y$ when $x$ and $y$ are incomparable (i.e., $x \neq y$, $x \nless y$, and $y \nless x$). Note that in any poset, every pair $(x, y) \in D^2$ satisfies exactly one of $x < y$, $x > y$, $x = y$, or $x \perp y$.

We record one elementary fact used repeatedly below:

> **Lemma 1 (Meet Stabilization).** In any tree-like partial order $(D, <)$:
> 1. If $x \wedge y = z < y$ and $y \le u$, then $x \wedge u = z$.
> 2. If $x_0 < d$ and $u \perp x_0$, then $d \wedge u$ exists iff $x_0 \wedge u$ exists, and in that case $d \wedge u = x_0 \wedge u$.

*Proof.* (1) Since $z \le x$ and $z < y \le u$, $z$ is a common lower bound of $x$ and $u$, so $w := x \wedge u$ exists and satisfies $z \le w$. Both $w$ and $y$ lie in $\{t \in D : t \le u\}$, which is linearly ordered. If $y < w$, then $y < w \le x$, giving $x \wedge y = y \neq z$, a contradiction. Thus $w \le y$, so $w \le x \wedge y = z$, and hence $w = z$.

(2) If $w := x_0 \wedge u$ exists, then $w \le x_0 < d$ and $w \le u$, so $y := d \wedge u$ exists and $w \le y$. Both $y$ and $x_0$ lie in $\{t \in D : t \le d\}$ (linearly ordered). If $x_0 < y$, then $x_0 < y \le u$, contradicting $u \perp x_0$. Hence $y \le x_0$, so $y \le x_0 \wedge u = w$, giving $y = w$. Conversely, if $y := d \wedge u$ exists, both $y$ and $x_0$ lie in $\{t \in D : t \le d\}$; again $x_0 < y$ contradicts $u \perp x_0$, so $y \le x_0$, making $y$ a common lower bound of $x_0, u$ and hence $y = x_0 \wedge u$. $\square$

Let $b \in \{2, 3, \dots\} \cup \{\omega\}$ be a branching capacity and $c \in \{1, 2, \dots\} \cup \{\omega\}$ be a component count. Denote by $\mathcal{F}_{b,c}$ the class of finite rooted unordered forests in which there are at most $c$ connected components (roots) and every node has at most $b$ children (with no finite bound when $b = \omega$, resp. $c = \omega$). For two finite rooted forests $F_1, F_2$, an injection $f : V(F_1) \to V(F_2)$ is a **forest meet-embedding** (or *inf-preserving embedding*) if:
- for all $x, y \in V(F_1)$, $x$ and $y$ lie in the same component of $F_1$ iff $f(x)$ and $f(y)$ lie in the same component of $F_2$; and
- whenever $x, y$ lie in the same component, $f(x \wedge_{F_1} y) = f(x) \wedge_{F_2} f(y)$.

Note that a forest meet-embedding strictly preserves all four pairwise relations $<, >, =, \perp$ (since $x < y \iff x \neq y \text{ and } x \wedge y = x$). The exact same definition applies to embeddings $f : F \hookrightarrow (D, <)$ into a tree-like partial order $(D, <)$ ("same component" meaning "possess a common lower bound in $D$").

> **Definition 1 ($(b, c)$-Tree-Like Domain).** A tree-like partial order $(D, <)$ is a **$(b, c)$-tree-like domain** if:
> 1. *(Universality for $\mathcal{F}_{b,c}$)* Every finite forest $F \in \mathcal{F}_{b,c}$ admits a forest meet-embedding $F \hookrightarrow (D, <)$; and
> 2. *(Upper bound $(b, c)$)* No finite subset of $D$ contains a $(b + 1)$-star ($x < y_1, \dots, y_{b+1}$ with $y_i \wedge y_j = x$ for all $i \neq j$, when $b < \omega$) or $c + 1$ elements with pairwise no common lower bound (when $c < \omega$).

*Examples.*
- The infinite $b$-ary tree $(\{0, \dots, b-1\}^*, \prec)$ (strict prefix order) is a $(b, 1)$-tree-like domain for every $b \ge 2$.
- The infinite $\omega$-branching tree $(\mathbb{N}^*, \prec)$ is an $(\omega, 1)$-tree-like domain.
- The universal dense $\omega$-branching tree $\mathcal{T}_{\mathbb{Q}, \omega}$ (whether rooted or without minimal elements) is an $(\omega, 1)$-tree-like domain.
- The disjoint union of $c$ copies of any $(b, 1)$-tree-like domain (for $c \in \mathbb{N}_{\ge 1} \cup \{\omega\}$) is a $(b, c)$-tree-like domain.

### 1.2. $\mathrm{ARA}(\mathrm{guess}, \mathrm{spread}, <, \perp)$ over $(D, <)$

Following Figueira (2012, Definition 3.1 and §3.3, pp. 10–12, 17), an automaton $A = \langle A, Q, q_I, \delta \rangle$ has finite alphabet $A$, finite state set $Q$, initial state $q_I \in Q$, and transition function $\delta : Q \to \Phi$ where $\Phi$ includes $a$, $\bar{a}$, $\odot?$ ($\odot \in \{\triangleleft, \overline{\triangleleft}\}$), $\mathrm{store}(q)$, $\mathrm{test}(\mathrm{op})$ for $\mathrm{op} \in \{<, >, =, \neq, \perp\}$ (where $\mathrm{test}(=)$ and $\mathrm{test}(\neq)$ correspond to $\mathrm{eq}$ and $\overline{\mathrm{eq}}$), $q \wedge q'$, $q \vee q'$, $\triangleleft q$, $\mathrm{guess}(q)$, and $\mathrm{spread}(q, q')$.

Configurations are tuples $\rho = \langle i, \alpha, (a, d), \Delta \rangle \in \mathcal{C}_{\mathrm{ara}}$ with $i \in \mathbb{N}$, $\alpha \in \{\triangleleft, \overline{\triangleleft}\}$, $a \in A$, $d \in D$, and finite thread set $\Delta \subseteq Q \times D$. Set $\mathrm{data}(\rho) := \{d\} \cup \{d' : (q, d') \in \Delta\}$. The transition relation $\Rightarrow \;=\; \to_\varepsilon \cup \to_\triangleleft$ is identical to Figueira (2012, eqs. (3.1)–(3.16)), with:
- $\rho = \langle i, \alpha, (a, d), \{(q, d')\} \cup \Delta \rangle \to_\varepsilon \langle i, \alpha, (a, d), \Delta \rangle$ if $\delta(q) = \mathrm{test}(\mathrm{op})$ and $(d, d')$ satisfies $\mathrm{op}$ (for $\mathrm{op} \in \{<, >, =, \neq, \perp\}$);
- $\mathrm{spread}(q_2, q_1)$ enabled only when every active thread in the configuration has a $\mathrm{spread}$ or moving instruction (eq. (3.10)).

A run over a finite data word $w \in \mathrm{Words}(A \times D)$ starts at $C_1 = \langle 1, \alpha_0, w(1), \{(q_I, d(1))\} \rangle$ and accepts iff $C_n = \langle i, \alpha, \gamma, \emptyset \rangle$ has empty thread set $\Delta = \emptyset$.

### 1.3. Main Theorem

> **Theorem 1.** For every $b \in \{2, 3, \dots\} \cup \{\omega\}$, every $c \in \{1, 2, \dots\} \cup \{\omega\}$, and every $(b, c)$-tree-like domain $(D, <)$, the emptiness problem for $\mathrm{ARA}(\mathrm{guess}, \mathrm{spread}, <, \perp)$ over $\mathrm{Words}(A \times D)$ is **decidable**.

> **Corollary 1 (Domain Blindness).** For any $A \in \mathrm{ARA}(\mathrm{guess}, \mathrm{spread}, <, \perp)$ and any $(b, c)$-tree-like domain $(D, <)$, whether $L(A) \neq \emptyset$ over $(D, <)$ depends only on the pair $(b, c)$ (generalizing Remark 3.23, p. 19, from linear orders to tree-like partial orders).

*(Note: For $b = 1, c = 1$, $(D, <)$ is a linear order and emptiness is already decidable by Figueira 2012, Theorem 3.12.)*

---

## 2. Forest Abstraction and Kruskal Well-Quasi-Order

For any nonempty finite subset $S \subseteq D$, let $\mathrm{cl}(S) \subseteq D$ be the **meet-closure** of $S$ in $(D, <)$, i.e., $S$ together with all existing meets $x \wedge y$ for $x, y \in S$.

> **Lemma 2 (Meet-Closure is a Finite $(b, c)$-Forest).** For any nonempty finite $S \subseteq D$ in a $(b, c)$-tree-like domain $(D, <)$:
> 1. $\mathrm{cl}(S)$ is finite (in fact $|\mathrm{cl}(S)| \le 2|S| - 1$) and closed under all existing meets in $D$;
> 2. $(\mathrm{cl}(S), <)$ is a finite rooted forest in $\mathcal{F}_{b,c}$; and
> 3. If $S' \subseteq S$, then $\mathrm{cl}(S') \subseteq \mathrm{cl}(S)$ as an induced meet-closed subforest.

*Proof.* (1) For any $x, y, z \in S$ with a common lower bound, $x, y, z$ lie in a single rooted tree-poset component where $\wedge$ is associative and commutative; more simply, for each pair $(x, y)$ with a common lower bound, $x \wedge y$ is uniquely determined, and for any three elements $x, y, z$ with a common lower bound, $(x \wedge y) \wedge z$ equals one of $x \wedge y$, $x \wedge z$, or $y \wedge z$ (since $x \wedge y$, $x \wedge z$, and $y \wedge z$ lie in the linearly ordered down-sets of $x, y, z$: e.g., $x \wedge y$ and $x \wedge z$ are both $\le x$, so one is $\le$ the other; if $x \wedge y \le x \wedge z$, then $x \wedge y \le z$, so $(x \wedge y) \wedge z = x \wedge y$). Hence adding pairwise meets of $S$ already closes under all finite meets! Thus $\mathrm{cl}(S)$ is a finite rooted forest whose leaves are a subset of $S$ and every non-leaf outside $S$ (a *Steiner node*) has at least $2$ children (if it had only $1$ child $u$, any two elements of $S$ with meet $w$ would both lie in the subtree of $u$, giving meet $\ge u > w$, contradiction). A forest with at most $|S|$ leaves and all non-leaf non-$S$ nodes of degree $\ge 2$ has at most $|S| - 1$ Steiner nodes, so $|\mathrm{cl}(S)| \le 2|S| - 1$.

(2) Distinct roots of $\mathrm{cl}(S)$ have no common lower bound in $D$ (else their meet would belong to $\mathrm{cl}(S)$, contradicting minimality). Each node $x \in \mathrm{cl}(S)$ has distinct children $y_1, \dots, y_r$ whose pairwise meets equal $x$ (since $x \le y_i \wedge y_j \in \mathrm{cl}(S)$ and $y_i \wedge y_j < y_i$, forcing $y_i \wedge y_j = x$). By Definition 1(2), the number of roots is $\le c$ and $r \le b$. Thus $\mathrm{cl}(S) \in \mathcal{F}_{b,c}$.

(3) Every meet of elements in $S'$ is a meet of elements in $S$, so $\mathrm{cl}(S') \subseteq \mathrm{cl}(S)$, and since $\mathrm{cl}(S)$ is meet-closed, meets in $\mathrm{cl}(S')$ agree with meets in $\mathrm{cl}(S)$ and in $D$. $\square$

Let $\Sigma := \mathcal{P}(Q \cup \{\star\})$ where $\star \notin Q$ is a fresh marker for the current word position's data value. Since $Q$ is finite, $\Sigma$ is finite, so $(\Sigma, \subseteq)$ is a well-quasi-order. For a configuration $\rho = \langle i, \alpha, (a, d), \Delta \rangle \in \mathcal{C}_{\mathrm{ara}}$, define its **forest abstraction** $\mathrm{abs}(\rho)$ to be the $\Sigma$-labeled finite forest $(F_\rho, \ell_\rho)$ where:
- $F_\rho := (\mathrm{cl}(\mathrm{data}(\rho)), <) \in \mathcal{F}_{b,c}$; and
- $\ell_\rho(x) := \{q \in Q : (q, x) \in \Delta\} \cup \{\star \mid x = d\} \in \Sigma$ for every $x \in \mathrm{cl}(\mathrm{data}(\rho))$ (so Steiner nodes outside $\mathrm{data}(\rho)$ carry label $\emptyset$).

We write $\rho_1 \sim_{\mathrm{tree}} \rho_2$ iff $\alpha_1 = \alpha_2$, $a_1 = a_2$, and there is a label-preserving forest isomorphism $f : (F_{\rho_1}, \ell_{\rho_1}) \xrightarrow{\sim} (F_{\rho_2}, \ell_{\rho_2})$. We define the embedding quasi-order $\ll$ on $\mathcal{C}_{\mathrm{ara}}$ (and on $\mathcal{C}_{\mathrm{ara}} / {\sim_{\mathrm{tree}}}$) by:
$$\rho_1 \ll \rho_2 \iff \alpha_1 = \alpha_2,\; a_1 = a_2,\; \text{and there exists a forest meet-embedding } f : F_{\rho_1} \hookrightarrow F_{\rho_2} \text{ with } \ell_{\rho_1}(x) \subseteq \ell_{\rho_2}(f(x)) \ \forall x \in F_{\rho_1}.$$
Note that since $\star$ appears in exactly one node of $F_{\rho_1}$ and exactly one node of $F_{\rho_2}$, the condition $\ell_{\rho_1}(x) \subseteq \ell_{\rho_2}(f(x))$ forces $f$ to map the $\star$-node of $F_{\rho_1}$ to the $\star$-node of $F_{\rho_2}$.

> **Lemma 3 (WQO and Decidability of $\ll$).** $(\mathcal{C}_{\mathrm{ara}} / {\sim_{\mathrm{tree}}}, \ll)$ is a well-quasi-order, and $\ll$ is decidable.

*Proof.* Represent any $\Sigma$-labeled finite forest $(F, \ell)$ as a single rooted tree $\widehat{F}$ over the finite alphabet $\Sigma' := \Sigma \cup \{\mathrm{ROOT}\}$ (with $\mathrm{ROOT} \notin \Sigma$) by attaching all roots of $F$ as children of a fresh root labeled $\mathrm{ROOT}$, ordered on $\Sigma'$ by $\subseteq$ on $\Sigma$ and $\mathrm{ROOT} \le \mathrm{ROOT}$ (incomparable with $\Sigma$). Notice that a homeomorphic (inf-preserving) label-nondecreasing tree embedding $\hat{f} : \widehat{F}_1 \hookrightarrow \widehat{F}_2$ must map $\mathrm{ROOT}$ to $\mathrm{ROOT}$, and therefore restricts to a forest meet-embedding $f : F_1 \hookrightarrow F_2$ preserving distinct components and all pairwise meets with $\ell_1(x) \subseteq \ell_2(f(x))$ (and conversely every such forest meet-embedding extends by $\mathrm{ROOT} \mapsto \mathrm{ROOT}$).

By **Kruskal's Tree Theorem** (Kruskal 1960), finite rooted unordered trees labeled by the wqo $(\Sigma', \le)$ are well-quasi-ordered under homeomorphic label-nondecreasing embedding. Since $(\alpha, a) \in \{\triangleleft, \overline{\triangleleft}\} \times A$ ranges over a finite set, $(\mathcal{C}_{\mathrm{ara}} / {\sim_{\mathrm{tree}}}, \ll)$ is a well-quasi-order.

For decidability: given finite labeled forests $(F_1, \ell_1)$ and $(F_2, \ell_2)$, compute by bottom-up dynamic programming on $(u, v) \in V(F_1) \times V(F_2)$ whether the subtree rooted at $u$ admits a meet-embedding into the subtree rooted at $v$. This holds iff either (i) it embeds into some child subtree $v'$ of $v$, or (ii) $\ell_1(u) \subseteq \ell_2(v)$ and there exists an injective map matching each child $u_i$ of $u$ to a distinct child $v_j$ of $v$ such that the subtree of $u_i$ embeds into the subtree of $v_j$ (a finite bipartite matching problem). Finally, $F_1$ forest-embeds into $F_2$ iff the roots of $F_1$ match injectively to distinct roots of $F_2$ (equivalently, $\widehat{F}_1$ embeds into $\widehat{F}_2$ at the root). $\square$

---

## 3. Exact 4-Case Extension Lemma and Reflexive Downward Compatibility

Define the abstract transition system $(\mathcal{C}_{\mathrm{ara}} / {\sim_{\mathrm{tree}}}, \Rightarrow_{\mathrm{tree}})$ by setting $[\rho_1] \Rightarrow_{\mathrm{tree}} [\rho_2]$ iff there exist concrete representatives $\rho_1' \in [\rho_1]$ and $\rho_2' \in [\rho_2]$ over $(D, <)$ with $\rho_1' \Rightarrow \rho_2'$.

> **Lemma 4 (4-Case Extension Lemma).** Let $(D, <)$ be a $(b, c)$-tree-like domain, let $F_1, F_2 \in \mathcal{F}_{b,c}$ be nonempty finite meet-closed forests inside $(D, <)$ with a forest meet-embedding $f : F_1 \hookrightarrow F_2$, and let $d \in D$ be any element. Set $F_2^+ := \mathrm{cl}(F_2 \cup \{d\}) \in \mathcal{F}_{b,c}$. Then there exists an abstract forest $F_1^+ \in \mathcal{F}_{b,c}$ containing $F_1$ as a meet-closed subforest (adding a distinguished node $e' \in F_1^+$ and at most one Steiner node $w \in F_1^+$) together with a forest meet-embedding $h : F_1^+ \hookrightarrow F_2^+$ extending $f$ such that $h(e') = d$.

*Proof.* Set $S := f(F_1) \subseteq F_2$, which is meet-closed in $D$. Define the chain $A(d) := \{x \in S : x \le d\}$ (linearly ordered because $(D, <)$ is tree-like) and $B(d) := \{y \in S : d \le y\}$. Notice that if $B(d) \neq \emptyset$, then for any $y_1, y_2 \in B(d)$, $d$ is a common lower bound of $y_1, y_2$, so $y_1 \wedge y_2 \in S$ exists and satisfies $d \le y_1 \wedge y_2$; hence $B(d)$ has a unique minimum $y_0 = \bigwedge B(d) \in S$. We exhaust all four mutually exclusive cases:

- **Case 1 ($d \in S$).** Then $d = f(e)$ for a unique $e \in F_1$. Set $F_1^+ := F_1$, $e' := e$, and $h := f$. All conditions hold trivially.

- **Case 2 ($d \notin S$ and $B(d) \neq \emptyset$).** Let $y_0 = \min B(d) \in S$ and $r_0 := f^{-1}(y_0) \in F_1$. Since $d \notin S$, $d < y_0$.
  - **Subcase 2a ($A(d) = \emptyset$).** Then $r_0$ must be a root of $F_1$ (if some $r \in F_1$ had $r < r_0$, then $f(r)$ and $d$ would both lie in the linearly ordered set $\{t : t < y_0\}$, forcing either $f(r) \le d \in A(d)$ or $d < f(r) \in B(d)$, both contradictions). Form $F_1^+$ by placing a fresh node $e'$ immediately below $r_0$ (new root of $r_0$'s component; degree of $e'$ is $1 \le b$, root count unchanged). Extend $h := f \cup \{e' \mapsto d\}$. For any $u \in F_1$ in $r_0$'s component, $e' \wedge u = e'$ and $d \wedge f(u) = d$ (since $d < y_0 \le f(u)$); for any $u$ in another component, $d$ and $f(u)$ have no common lower bound (else it would bound $y_0$ and $f(u)$, contradicting that $f$ separates components).
  - **Subcase 2b ($A(d) \neq \emptyset$).** Let $x_0 = \max A(d) \in S$ and $e_0 := f^{-1}(x_0) \in F_1$. Then $x_0 < d < y_0$. Moreover, $r_0$ is an immediate child of $e_0$ in $F_1$ (any $z \in F_1$ with $e_0 < z < r_0$ yields $x_0 < f(z) < y_0$, comparable with $d$ inside $\{t : t < y_0\}$, contradicting either $x_0 = \max A(d)$ or $y_0 = \min B(d)$). Form $F_1^+$ by subdividing the edge $(e_0, r_0)$ with a fresh node $e'$ ($e_0 < e' < r_0$; degree of $e'$ is $1 \le b$, degree of $e_0$ unchanged, root count unchanged). Extend $h := f \cup \{e' \mapsto d\}$. For any $u \in F_1$: if $u \ge r_0$, $e' \wedge u = e'$ and $d \wedge f(u) = d$; if $u \le e_0$, $e' \wedge u = u$ and $d \wedge f(u) = f(u)$; if $u$ lies in another child subtree $c' \neq r_0$ of $e_0$, then $x_0 < d < y_0$ and $x_0 < f(u)$ with $y_0 \wedge f(u) = f(r_0 \wedge u) = x_0$, so $x_0 \le d \wedge f(u) \le y_0 \wedge f(u) = x_0$ and thus $d \wedge f(u) = x_0 = x_0 \wedge f(u)$; if $u \perp e_0$, Lemma 1(2) with $x_0 < d$ gives $d \wedge f(u) = x_0 \wedge f(u)$). Component separation is unchanged.

- **Case 3 ($d \notin S$, $B(d) = \emptyset$, and $A(d) = \emptyset$).**
  - **Subcase 3a ($d$ shares a common lower bound with some root $r$ of $F_1$, i.e., $z := d \wedge f(r)$ exists in $D$).** Since $A(d) = B(d) = \emptyset$, we have $z < f(r)$ and $z < d$, with $d \perp f(r)$. Also $z \in F_2^+$ (since $f(r) \in F_2$ and $d \in F_2^+$). Form $F_1^+$ by placing a fresh Steiner node $w$ immediately below $r$ and attaching a fresh leaf $e'$ as the second child of $w$ (degree of $w$ is $2 \le b$, root count unchanged). Set $h := f \cup \{w \mapsto z, e' \mapsto d\}$. Note $z \notin S$ (since $z \in S$ would give $z \in A(d) = \emptyset$). For every $u \in F_1$ in $r$'s component, $f(u) \ge f(r) > z = d \wedge f(r)$, so by Lemma 1(1), $d \wedge f(u) = z = h(e' \wedge u)$ and $z \wedge f(u) = z = h(w \wedge u)$. Component separation holds because $z$ shares a lower bound with $f(u)$ iff $f(r)$ does.
  - **Subcase 3b ($d$ has no common lower bound with any element of $S$).** Then the number of components of $F_1$ must be strictly less than $c$ (if $F_1$ already had $c$ roots, their images plus $d$ would yield $c + 1$ elements of $D$ with pairwise no common lower bound, contradicting Definition 1(2)). Form $F_1^+$ by adding $e'$ as a new isolated root, and set $h := f \cup \{e' \mapsto d\}$. Clearly $F_1^+ \in \mathcal{F}_{b,c}$ and $h$ is a forest meet-embedding.

- **Case 4 ($d \notin S$, $B(d) = \emptyset$, and $A(d) \neq \emptyset$).** Let $x_0 = \max A(d) \in S$ and $e_0 := f^{-1}(x_0) \in F_1$. For each child $c$ of $e_0$ in $F_1$, since $x_0 \le d$ and $x_0 < f(c)$, the meet $z_c := d \wedge f(c)$ exists in $F_2^+$ and satisfies $x_0 \le z_c < f(c)$ (cannot have $z_c = f(c)$ else $f(c) \le d \in A(d)$, contradicting maximality of $x_0$).
  - **Subcase 4a ($z_c = x_0$ for all children $c$ of $e_0$ in $F_1$).** Then the children of $e_0$ in $F_1$ together with $e'$ yield $\deg_{F_1}(e_0) + 1$ elements strictly above $x_0$ with pairwise meet $x_0$ in $D$. By Definition 1(2), $\deg_{F_1}(e_0) + 1 \le b$ (if $b < \omega$). Form $F_1^+$ by adding a fresh leaf $e'$ as a new child of $e_0$, and set $h := f \cup \{e' \mapsto d\}$. For any $u \in F_1$: if $u \le e_0$, $d \wedge f(u) = f(u) = h(e' \wedge u)$; if $u \ge c$ for a child $c$ of $e_0$, Lemma 1(1) with $d \wedge f(c) = x_0 < f(c)$ gives $d \wedge f(u) = x_0 = h(e' \wedge u)$; if $u \perp e_0$ (same component), Lemma 1(2) with $x_0 < d$ gives $d \wedge f(u) = x_0 \wedge f(u) = h(e' \wedge u)$.
  - **Subcase 4b ($z_c > x_0$ for some child $c$ of $e_0$ in $F_1$).** Such a child $c$ is unique: if $z_{c_1}, z_{c_2} > x_0$ for distinct children $c_1, c_2$, then both lie in $\{t : t \le d\}$ (linearly ordered), so $\min(z_{c_1}, z_{c_2}) > x_0$ is a common lower bound of $f(c_1)$ and $f(c_2)$, contradicting $f(c_1) \wedge f(c_2) = f(e_0) = x_0$. Also $z_c \in F_2^+ \setminus S$ (if $z_c \in S$, then $z_c \in A(d)$, contradicting $x_0 = \max A(d)$). Form $F_1^+$ by subdividing edge $(e_0, c)$ with a fresh Steiner node $w$ ($e_0 < w < c$) and attaching a fresh leaf $e'$ as the second child of $w$ (degree of $w$ is $2 \le b$, degree of $e_0$ unchanged, root count unchanged). Set $h := f \cup \{w \mapsto z_c, e' \mapsto d\}$. For any $u \in F_1$: if $u \ge c$, Lemma 1(1) gives $d \wedge f(u) = z_c = h(e' \wedge u)$; if $u \le e_0$, $d \wedge f(u) = f(u) = h(e' \wedge u)$; if $u \ge c'$ for any other child $c' \neq c$ of $e_0$, uniqueness gives $d \wedge f(c') = x_0$ and Lemma 1(1) gives $d \wedge f(u) = x_0 = h(e' \wedge u)$; if $u \perp e_0$ (same component), Lemma 1(2) with $x_0 < d$ gives $d \wedge f(u) = x_0 \wedge f(u) = h(e' \wedge u)$. All meets involving $w$ are verified similarly since $x_0 < z_c < f(c)$.

In every case, $F_1^+ \in \mathcal{F}_{b,c}$ and $h : F_1^+ \hookrightarrow F_2^+$ is a forest meet-embedding extending $f$ with $h(e') = d$. $\square$

*(Remark: In Case 3a and Case 4b, the new Steiner node $w$ is strictly needed in $F_1^+$ so that $F_1^+$ is meet-closed, and its label is $\emptyset \subseteq \ell_{F_2^+}(h(w))$.)*

> **Lemma 5 (Effectiveness & Colimit Realization).**
> 1. The transition system $(\mathcal{C}_{\mathrm{ara}} / {\sim_{\mathrm{tree}}}, \Rightarrow_{\mathrm{tree}})$ is **effective** (finitely branching and computable): its transitions are given exactly by the combinatorial rules of Figure 2 and eqs. (3.9)–(3.16) (plus $\mathrm{test}(\perp)$), where whenever a rule adds a datum $e \in D$ ($\mathrm{guess}$ or $\triangleleft$), one branches nondeterministically over all finitely many combinatorial slots of Cases 1–4 applied to the current meet-closed forest $F_0$ (respecting $\deg \le b$ in Case 4a and $\#\mathrm{roots} < c$ in Case 3b), or — in the degenerate moving step with $F_0 = \emptyset$ ($\Delta_1 = \emptyset$) — transitions to the single-node forest $\{e_1\}$ labeled $\{\star\}$ with any $(\alpha_1, a_1) \in \{\triangleleft, \overline{\triangleleft}\} \times A$.
> 2. Every finite abstract run $[\rho_1] \Rightarrow_{\mathrm{tree}} \cdots \Rightarrow_{\mathrm{tree}} [\rho_k]$ lifts to a genuine run $\rho_1' \Rightarrow \cdots \Rightarrow \rho_k'$ over $(D, <)$ with $\rho_j' \sim_{\mathrm{tree}} \rho_j$ for all $j = 1, \dots, k$, and whenever $[\rho_1] \in T$ and $[\rho_k] \in V$, this run is an accepting run over a finite data word $w \in \mathrm{Words}(A \times D)$ satisfying $\mathrm{type}_w(i) = \alpha_i$ at every step.

*Proof.* (1) Every non-data rule acts directly on labels $\ell(x)$ (and restricts to the meet-closure of remaining active nodes after deletion). For a data-adding rule ($\mathrm{guess}$ or $\triangleleft$), let $F_0$ be the meet-closed forest of the surviving active nodes (and $\star$, for $\mathrm{guess}$).
- If $F_0 = \emptyset$ (which occurs only in a moving step with $\Delta_1 = \emptyset$), the unique abstract successor forest is the single node $\{e_1\}$ labeled $\{\star\}$ (with any $(\alpha_1, a_1)$), which is realized over any concrete representative $\rho_1' \in [\rho_1]$ by picking any $d_1 \in D$ (e.g., $d_1 = d$).
- If $F_0 \neq \emptyset$, applying Lemma 4 with $F_1 = F_2 = F_0$ and $f = \mathrm{id}_{F_0}$ shows that every legal placement of a new datum $d \in D$ produces one of the finitely many Cases 1–4 forests $F_0^+ \in \mathcal{F}_{b,c}$. Conversely, given any such slot on $F_0 \subseteq F_1$ (where $F_1$ is the pre-step forest of $[\rho_1]$), apply the single-step colimit insertion construction of part (2) below to $G := F_1$ and live subforest $F_0$ to obtain a joint forest $G^+ \in \mathcal{F}_{b,c}$ containing both $F_1$ (as a meet-closed subforest) and a node $e'$ with $\mathrm{cl}_{G^+}(F_0 \cup \{e'\}) \cong F_0^+$. By Definition 1(1), embed $G^+ \hookrightarrow (D, <)$ meet-preservingly; the image of $F_1$ yields a concrete $\rho_1' \in [\rho_1]$ and the image of $e'$ yields a concrete step $\rho_1' \Rightarrow \rho_2'$ realizing the slot. Thus $\mathrm{Succ}([\rho])$ is finite and effectively computable.

(2) We construct inductively a nested sequence of finite forests $G_1 \subseteq G_2 \subseteq \cdots \subseteq G_k$ in $\mathcal{F}_{b,c}$ (each meet-closed inside $G_{j+1}$, with every $G_j$ containing the active forest $F_j$ of $[\rho_j]$ as a meet-closed subforest, while preserving all meets of earlier nodes). For $j = 1$, take $G_1 := F_1 \in \mathcal{F}_{b,c}$ (a single node). Given $G_j$ containing $F_j$ as a meet-closed subforest, consider step $[\rho_j] \Rightarrow_{\mathrm{tree}} [\rho_{j+1}]$:
- If no new node is added outside $F_j$ (all non-data rules, or Case 1), set $G_{j+1} := G_j$.
- If the step is a moving step with empty surviving forest $F_0 = \emptyset$ ($\Delta_1 = \emptyset$), reuse any existing root $r_G$ of $G_j$ as $e_1$ and set $G_{j+1} := G_j$ (keeping $\#\mathrm{roots}(G_{j+1}) \le c$ even when $c = 1$, and preserving all meets and relations in $G_j$).
- If a new datum $e'$ is inserted relative to a nonempty surviving live subforest $F_0 \subseteq F_j \subseteq G_j$ via Cases 2–4:
  - *Case 2a (below root $r$ of component $C$ of $F_0$):* Let $r_G$ be the root of $C$ in $G_j$ ($r_G \le r$). Insert $e'$ strictly below $r_G$ as the new root of $C$ in $G_{j+1}$.
  - *Case 2b (between $x_0$ and child $y_0$ of $x_0$ in $F_0$):* Let $z$ be the unique child of $x_0$ in $G_j$ with $x_0 < z \le y_0$. Subdivide $(x_0, z)$ with $e'$.
  - *Case 3a (new meet $w < r$ and leaf $e' > w$ below root $r$ of $C$ in $F_0$):* Insert $w$ strictly below $r_G$ and attach $e'$ as the second child of $w$ ($\deg(w) = 2 \le b$).
  - *Case 3b (new isolated component, $\#\mathrm{roots}(F_0) < c$):* If $G_j$ contains a component $C_{\mathrm{dead}}$ disjoint from $F_0$, reuse its root as $e'$; otherwise $\#\mathrm{roots}(G_j) = \#\mathrm{roots}(F_0) < c$, so add $e'$ as a new root.
  - *Case 4a (new leaf $e'$ as child of $e_0 \in F_0$, $\deg_{F_0}(e_0) < b$):* If $e_0$ has a child $c_{\mathrm{dead}}$ in $G_j$ whose subtree contains no node of $F_0$, subdivide $(e_0, c_{\mathrm{dead}})$ with a Steiner node $w$ and attach $e'$ as the second child of $w$ ($\deg(w) = 2 \le b$, $\deg(e_0)$ unchanged). Otherwise every child subtree of $e_0$ in $G_j$ contains a unique child of $e_0$ in $F_0$, so $\deg_{G_j}(e_0) = \deg_{F_0}(e_0) < b$; attach $e'$ directly as a new child of $e_0$.
  - *Case 4b (new meet $w$ and leaf $e' > w$ between $e_0$ and child $c$ of $e_0$ in $F_0$):* Let $z$ be the unique child of $e_0$ in $G_j$ with $e_0 < z \le c$. Subdivide $(e_0, z)$ with $w$ and attach $e'$ as the second child of $w$ ($\deg(w) = 2 \le b$, $\deg(e_0)$ unchanged).

In every subcase, $G_{j+1} \in \mathcal{F}_{b,c}$, every meet and component relation among existing nodes of $G_j$ is preserved identically in $G_{j+1}$, and the live forest $F_{j+1}$ sits as a meet-closed subforest of $G_{j+1}$ realizing the exact transition $[\rho_j] \Rightarrow_{\mathrm{tree}} [\rho_{j+1}]$. Finally, by Definition 1(1), choose a single forest meet-embedding $\Phi : G_k \hookrightarrow (D, <)$. Mapping every step $j = 1, \dots, k$ through $\Phi$ yields a genuine run $\rho_1' \Rightarrow \cdots \Rightarrow \rho_k'$ over $(D, <)$ with $\rho_j' \sim_{\mathrm{tree}} \rho_j$. Moreover, if $[\rho_1] \in T$ and $[\rho_k] \in V$, let $m$ be the final word position reached at $\rho_k'$ (with $\gamma_i = (a_i, d_i)$ and type $\alpha_i$ at each position $1 \le i \le m$). Since $\to_\triangleleft$ steps fire only from $\alpha_i = \triangleleft$ (incrementing $i$ by $1$) while $\to_\varepsilon$ preserves $(i, \alpha_i, \gamma_i)$, every position $1 \le i < m$ has $\alpha_i = \triangleleft$. Setting $|w| = m$ with $w(i) = \gamma_i$ if $\alpha_m = \overline{\triangleleft}$, or $|w| = m + 1$ by appending one dummy pair $(a_{\mathrm{pad}}, d_{\mathrm{pad}}) \in A \times D$ if $\alpha_m = \triangleleft$, yields a finite data word $w \in \mathrm{Words}(A \times D)$ satisfying $\mathrm{type}_w(i) = \alpha_i$ for all $1 \le i \le m$, on which $\rho_1' \Rightarrow \cdots \Rightarrow \rho_k'$ is an accepting run. $\square$

*(Remark — Explicit stretching map for discrete trees: On the infinite $b$-ary tree $\{0, \dots, b-1\}^*$ ($b \ge 2$) and on $\mathbb{N}^*$, the map $g'(b_1 \cdots b_k) := (0, 0, b_1, 0, b_2, 0, \dots, b_k, 0)$ is a concrete global meet-preserving embedding providing a discrete tree analogue of Figueira's Lemma 3.14: $(0)$ sits strictly below $g'(\varepsilon) = (0, 0)$ with free branch $(0, 1)$, and every edge $(u, v)$ where $v$ extends $u$ with first symbol $c$ contains the intermediate node $w = g'(u) c$ with free branch $w 1$, while any node with $< b$ used child directions retains an unused direction $c$.)*

> **Lemma 6 (Reflexive Downward Compatibility).** $(\mathcal{C}_{\mathrm{ara}} / {\sim_{\mathrm{tree}}}, \Rightarrow_{\mathrm{tree}})$ is reflexive downward compatible (rdc) with respect to $\ll$.

*Proof.* Let $\rho' \ll \rho$ via a forest meet-embedding $f : F_{\rho'} \hookrightarrow F_\rho$ with $\ell_{\rho'}(x) \subseteq \ell_\rho(f(x))$, and suppose $\rho \Rightarrow \tau$.

1. **Non-moving rules without data addition** ($\vee, \wedge, \mathrm{store}, \mathrm{test}(<, >, =, \neq, \perp), \odot?, a, \bar{a}$): Suppose the rule fires on a thread $(q, d')$ in $\rho$.
   - If $(q, e) \notin \Delta(\rho')$ for every $e$ with $f(e) = d'$, set $\tau' := \rho'$. Every thread and $\star$ in $\rho'$ remains in $\tau$, so letting $A' := \mathrm{data}(\rho') \subseteq \mathrm{data}(\tau')$ and $A := \mathrm{data}(\tau)$, we have $f(A') \subseteq A$, hence by meet-preservation $f(\mathrm{cl}(A')) \subseteq \mathrm{cl}(A) = F_\tau$, and $\ell_{\rho'}(x) \subseteq \ell_\tau(f(x))$, giving $\tau' \ll \tau$.
   - If $(q, e) \in \Delta(\rho')$ with $f(e) = d'$, then $\rho'$ fires the exact same rule on $(q, e)$:
     - For $\mathrm{test}(\mathrm{op})$ ($\mathrm{op} \in \{<, >, =, \neq, \perp\}$): since $f$ maps $e_\star$ to $d_\star$ and $e$ to $d'$, and is a forest meet-embedding, $(e_\star, e)$ satisfies $\mathrm{op}$ iff $(d_\star, d')$ satisfies $\mathrm{op}$.
     - For $\mathrm{store}(q')$: replaces $(q, e)$ with $(q', e_\star)$, matching $(q', d_\star)$ in $\tau$ since $f(e_\star) = d_\star$.
     - For $\vee, \wedge, \odot?, a, \bar{a}$: identical local label updates (with $\alpha' = \alpha, a' = a$).
     In every case, $f(\mathrm{data}(\tau')) \subseteq \mathrm{data}(\tau)$, so $f|_{F_{\tau'}} : F_{\tau'} \hookrightarrow F_\tau$ is a forest meet-embedding with $\ell_{\tau'}(x) \subseteq \ell_\tau(f(x))$, giving $\tau' \ll \tau$.

2. **$\mathrm{spread}(q_2, q_1)$** (eq. (3.10)): Since every thread $(q'', e'') \in \Delta(\rho')$ satisfies $(q'', f(e'')) \in \Delta(\rho)$, every thread in $\rho'$ is a $\mathrm{spread}$ or moving instruction, so the side condition of eq. (3.10) holds automatically in $\rho'$. If no $(q, e) \in \Delta(\rho')$ satisfies $f(e) = d'$, take $\tau' := \rho' \ll \tau$. Otherwise, $\rho'$ fires $\mathrm{spread}(q_2, q_1)$ on $(q, e)$ (removing $(q, e)$ and adding $(q_1, e'')$ for every $(q_2, e'') \in \Delta(\rho') \setminus \{(q, e)\}$). For every such $(q_2, e'') \in \Delta(\rho') \setminus \{(q, e)\}$, either $q_2 \neq q$ (giving $(q_2, f(e'')) \neq (q, d')$ immediately, including when $e'' = e$) or $e'' \neq e$ (giving $f(e'') \neq d'$ by injectivity of $f$); in both cases $(q_2, f(e'')) \in \Delta(\rho) \setminus \{(q, d')\}$, hence $(q_1, f(e'')) \in \Delta(\tau)$. Thus $f|_{F_{\tau'}}$ witnesses $\tau' \ll \tau$.

3. **$\mathrm{guess}(q')$** (eq. (3.9)): Suppose $\rho$ consumes $(q, d')$ and adds $(q', d_{\mathrm{new}})$. If no $(q, e) \in \Delta(\rho')$ has $f(e) = d'$, take $\tau' := \rho' \ll \tau$ (since $f(\mathrm{data}(\rho')) \subseteq \mathrm{data}(\tau)$). Otherwise, first remove $(q, e)$ from $\rho'$ and $(q, d')$ from $\rho$ (keeping $\star$), forming nonempty meet-closed forests $F_0' \subseteq F_{\rho'}$ and $F_0 \subseteq F_\rho$ with meet-embedding $f|_{F_0'} : F_0' \hookrightarrow F_0$. Apply Lemma 4 to $(F_0', F_0, f|_{F_0'}, d_{\mathrm{new}})$ to obtain $e' \in F_1^+ \in \mathcal{F}_{b,c}$ and meet-embedding $h : F_1^+ \hookrightarrow \mathrm{cl}(F_0 \cup \{d_{\mathrm{new}}\}) = F_\tau$ with $h(e') = d_{\mathrm{new}}$. Note $F_1^+ = \mathrm{cl}(\mathrm{data}(\tau'))$ has no spurious Steiner nodes: every node of $F_0'$ is already in $\mathrm{cl}(\mathrm{data}(\tau') \setminus \{e'\})$, $e'$ receives label $\{q'\}$ (so $e' \in \mathrm{data}(\tau')$), and the only possible new Steiner node $w$ (in Subcases 3a and 4b) is the meet of $e'$ with a node of $F_0'$ (hence with some node of $\mathrm{data}(\tau') \setminus \{e'\}$ in its subtree, as every leaf of $F_0'$ belongs to $\mathrm{data}(\tau') \setminus \{e'\}$). Firing $\mathrm{guess}(q')$ in slot $e'$ produces $[\tau'] \in \mathcal{C}_{\mathrm{ara}} / {\sim_{\mathrm{tree}}}$ (by Lemma 5(1)) with $h$ witnessing $\tau' \ll \tau$.

4. **Moving step $\to_\triangleleft$** (eq. (3.12)): Every thread in $\rho'$ maps into $\Delta(\rho)$ and is therefore moving, and $\alpha' = \alpha = \triangleleft$. Let $\tau = \langle i + 1, \alpha_1, (a_1, d_1), \Delta_1 \rangle$. First remove $\star$ from $\rho'$ and $\rho$ and apply $\delta(q) = \triangleleft q'$ to every thread, forming $F_0' := \mathrm{cl}(\mathrm{data}(\Delta_1'))$ and $F_0 := \mathrm{cl}(\mathrm{data}(\Delta_1))$. If $\Delta_1' = \emptyset$, then $\tau'$ simply transitions to the single-node forest $\{e_1\}$ labeled $\{\star\}$ with $(\alpha_1, a_1)$, which embeds into $F_\tau$ via $e_1 \mapsto d_1$. Otherwise $F_0'$ is nonempty, $f|_{F_0'} : F_0' \hookrightarrow F_0$ is a forest meet-embedding preserving thread labels, and applying Lemma 4 to $(F_0', F_0, f|_{F_0'}, d_1)$ yields a slot $e_1$ and $F_1^+ \in \mathcal{F}_{b,c}$ (with $F_1^+ = \mathrm{cl}(\mathrm{data}(\tau'))$ by the exact same no-spurious-Steiner argument as in Item 3, since $e_1$ carries $\star$) producing $[\tau']$ (with $(\alpha_1, a_1)$) and meet-embedding $h : F_{\tau'} \hookrightarrow F_\tau$ with $h(e_1) = d_1$, witnessing $\tau' \ll \tau$. $\square$

---

## 4. Proof of Theorem 1 and Corollary 1

*Proof of Theorem 1.* Let $T := \{[\langle 1, \alpha_0, (a_0, d_0), \{(q_I, d_0)\} \rangle] : \alpha_0 \in \{\triangleleft, \overline{\triangleleft}\}, a_0 \in A\}$, which is finite (size $2|A|$), and let $V := \{[\langle i, \alpha, \gamma, \emptyset \rangle] \in \mathcal{C}_{\mathrm{ara}} / {\sim_{\mathrm{tree}}}\}$ be the set of accepting abstract configurations.
1. $V$ is recursive (check $\Delta = \emptyset$) and $\ll$-downward closed: if $\rho' \ll \rho \in V$, then $F_\rho$ is a single node labeled $\{\star\}$, so any meet-embedding with $\ell_{\rho'}(x) \subseteq \ell_\rho(f(x))$ forces $F_{\rho'}$ to be a single node labeled $\{\star\}$ (i.e., $\Delta(\rho') = \emptyset$), hence $\rho' \in V$.
2. By Lemma 5(2), $A$ accepts some data word over $(D, <)$ iff there exist $t \in T$ and $v \in V$ such that $t \Rightarrow_{\mathrm{tree}}^* v$.
3. By Lemmas 3, 5(1), and 6, the triple $(\mathcal{C}_{\mathrm{ara}} / {\sim_{\mathrm{tree}}}, \ll, \Rightarrow_{\mathrm{tree}})$ satisfies all three hypotheses of Figueira (2012, Proposition 2.7, p. 8): $\ll$ is a decidable wqo, and $\Rightarrow_{\mathrm{tree}}$ is rdc and effective.

Therefore, by Figueira (2012, Lemma 2.8, p. 8), reachability from $T$ to $V$ is decidable, so emptiness of $A$ over $(D, <)$ is decidable. $\square$

*Proof of Corollary 1.* The initial set $T$, accepting set $V$, embedding order $\ll$, and transition relation $\Rightarrow_{\mathrm{tree}}$ (Lemma 5(1)) depend on $(D, <)$ solely through the class $\mathcal{F}_{b,c}$, i.e., solely through $(b, c)$. $\square$

---

## Scope and Non-Claims

- **Settled:** Open question 3.24 of Figueira (*LMCS* **8**(1:22), 2012, p. 19) is answered affirmatively for all $(b, c)$-tree-like domains ($b \in \{2, 3, \dots\} \cup \{\omega\}$, $c \in \{1, 2, \dots\} \cup \{\omega\}$), including $\{0, \dots, b-1\}^*$, $\mathbb{N}^*$, $\mathcal{T}_{\mathbb{Q}, \omega}$, and $c$-component or $\omega$-component forests thereof, even with explicit $\mathrm{test}(\perp)$ transitions.
- **Not claimed:** Non-meet lower-semilinear posets (where two elements with a common lower bound may lack a meet), arbitrary irregular or finite-height tree-like posets lacking uniformity or closure under our 4-case extension and colimit moves, fixed-domain constants (analogous to Remark 3.25), alternating *tree* automata ($\mathrm{ATRA}$) over tree-like data domains, or elementary/primitive-recursive complexity bounds.

---

## 5. Computational Verification

The pure-integer, AST-self-audited script [verify.py](verify.py) (imports only `ast`; zero `float`, `complex`, `Decimal`, `Fraction`, `Div`, `FloorDiv`, `Pow`, `eval`, `exec`, `compile`, or `__import__`) verifies:
1. Exact bottom-up DP + augmenting-path bipartite matching for Kruskal forest meet-embeddings, cross-checked against brute-force injection search across small labeled forests (including component separation and meet preservation).
2. Exhaustive verification of Lemma 4 (all 4 cases / 7 named subcases: `1`, `2a`, `2b`, `3a`, `3b`, `4a`, `4b`) and Lemma 5(2) (colimit forest $G_j \subseteq G_{j+1}$ with dead-child subdivision and dead-component reuse) on $(2, 1)$, $(3, 1)$, $(2, 2)$, and $(\omega, \omega)$ domains.
3. Exact meet-preservation and slot-availability of the explicit global stretching map $g'(b_1 \cdots b_k) = (0, 0, b_1, 0, \dots, b_k, 0)$ on $\{0, 1\}^*$, $\{0, 1, 2\}^*$, and $\mathbb{N}^*$.
4. Full WSTS forward-saturation reachability emptiness checking (Proposition 2.7 / Lemma 2.8) and empirical `rdc` verification (Lemma 6) for concrete $\mathrm{ARA}(\mathrm{guess}, \mathrm{spread}, <, \perp)$ automata over $(1, 1)$, $(2, 1)$, $(3, 1)$, and $(\omega, 1)$ domains (separating linear order $(1, 1)$ from branching trees $(2, 1), (3, 1), (\omega, 1)$, verifying a 3-element antichain above a common ancestor, and verifying `guess` + `spread` + `store` + `>` + `=` + `⊥` sat/unsat instances).
