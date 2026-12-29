# Closure of Exhaustible Partial Sets Under Countably Infinite Products (and Resolution of the Spliced Question)

## Target Statement & Source Correction

Source: Martín Escardó, *Exhaustible sets in higher-type computation*, *Logical Methods in Computer Science* **4**(3:3), 2008, pp. 1–37 (`doi:10.2168/LMCS-4(3:3)2008`, `arXiv:0808.0441v2`, `lmcs:693`; submitted 2008-01-27, published 2008-08-27).

As documented in [notes/misquote-and-open-q-scout-1.md](notes/misquote-and-open-q-scout-1.md), the earlier `TARGET.md` spliced two distinct passages of §1 (p. 2; `exhaustive-journal.tex`, L301–316):

- **L301–308 (searchability vs. exhaustibility):** *"We say that $K$ is searchable if there is an algorithm that, given any continuous predicate $p$, either selects some $x \in K$ such that $p(x)$ holds, or else reports that there isn't any. It is easy to see that searchable sets are exhaustible. We show that, for sets of total elements, the converse also holds and hence the two notions coincide. Moreover, a selection functional can be constructed uniformly from a quantification functional (Section 6)."*
- **L310–316 (actual open question — countable products of exhaustible partial sets):** *"We develop tools for systematically building exhaustible and searchable sets, and some characterizations, including the following: they are closed under intersections with decidable sets, under the formation of computable images and of finite and countably infinite products (Section 4). In the case of exhaustibility, the last claim is restricted to sets of total elements, and is open beyond this case."*

We resolve **both**:

1. **Main Theorem (Theorem 1 — `outcome: proved`):** Escardó's **actual** open question (L313–316) is answered **YES** in the category of computable maps of effectively given Ershov–Scott domains (the framework of §2.1, L410–416, citing Egli–Constable 1976 and Smyth 1977; corresponding on the simple-type hierarchy $D_\sigma$ to Plotkin's `PCF + por + parallel-exists`, Plotkin 1977, *TCS* 5:223–255, cf. Escardó 2008 §2.2, p. 5). For any sequence $(K_i)_{i \in \mathbb{N}}$ of non-empty subsets of an effectively given Ershov–Scott domain $D$ admitting a uniformly computable sequence $(\forall_i)_{i \in \mathbb{N}}$ of universal quantification functionals, the countable product $\prod_{i=0}^\infty K_i \subseteq D^\omega$ is exhaustible, with a quantification functional constructed **uniformly** from $(\forall_i)_{i \in \mathbb{N}}$ via the least fixed point $f^*_n(p) = p(\bot^\omega) \sqcup \forall_n(\lambda x.\, f^*_{n+1}(p_x))$ (explicitly realized by a c.e., consistent compact-graph union $W(n) = \bigcup_{k=0}^\infty W_k(n)$). Non-uniformly (allowing empty factors), if some $K_j = \emptyset$ then $\prod_{i=0}^\infty K_i = \emptyset$ is trivially exhaustible via $\forall_\emptyset(p) = \mathrm{T}$.
2. **Scope Note (Sequential `PCF` vs. Effective Domain Computability):** Our construction uses effective compact-graph dovetailing (strictly valid in the effectively given Ershov–Scott domain categories of §2.1, Egli–Constable 1976 and Smyth 1977; corresponding on simple types $D_\sigma$ to Plotkin's `PCF + por + parallel-exists`, Plotkin 1977, cf. Escardó 2008 §2.2, p. 5; note that `parallel-exists` is not definable in `PCF + por` alone, and we do not assert realizability by `por_S` or `PCF + por` alone). Whether a purely **sequential** `PCF` algorithm (avoiding parallel primitives, as Escardó prefers in §2.1, L422–429, for his total-set algorithms) suffices uniformly for arbitrary sequences of partial exhaustible sets is **not** claimed here and remains a refined sub-question.
3. **Proposition 2 (Complete Disproof of the Earlier Spliced Question & Positive Boundary):** For completeness, the spliced statement ("every non-empty exhaustible subset of an Ershov–Scott domain is searchable") is **FALSE**, even for finite 2-element sets containing a computable element (`scout-1`'s $K_1 = \{y_A, \mathbf{1}\}$), and even for **Scott-compact, Lawson-closed, computable-element** subsets $K_{\mathrm{L}} \subseteq \mathbb{B}_\bot^\omega$ (and $D_{\iota \to o}$), with a purely `PCF`-definable quantification functional; by contrast, every non-empty Scott-closed subset $K$ of an effectively given Ershov–Scott domain $D$ **is** uniformly searchable via $\varepsilon_K(p) = \bot_D$ (whereas searchability of arbitrary non-empty upward-closed exhaustible subsets is **not** claimed; see Scope and Non-Claims).

---

## Definitions and Domain Setup

Let $D$ be an effectively given Ershov–Scott domain (bounded-complete $\omega$-algebraic dcpo with least element $\bot_D$ and an effective numbering of its countable basis $K(D)$ of compact elements, with decidable order $\sqsubseteq$, decidable consistency $d_1 \uparrow d_2$, and computable binary join $d_1 \sqcup d_2$ when consistent; cf. §2.1, citing Egli–Constable and Smyth). Let $\mathbb{B}_\bot = \{\bot, \mathrm{F}, \mathrm{T}\}$ be the flat Boolean domain with $\bot \sqsubseteq \mathrm{F}$ and $\bot \sqsubseteq \mathrm{T}$, and $\mathrm{F}, \mathrm{T}$ incomparable maximal elements.

- The countable power $D^\omega$ (with coordinatewise order and least element $\bot^\omega = \lambda i.\,\bot_D$) is an effectively given Ershov–Scott domain whose compact elements $K(D^\omega)$ are precisely the sequences $u = (u_0, u_1, \dots)$ with $u_i \in K(D)$ for all $i$ and $u_i = \bot_D$ for all but finitely many $i$ (effectively coded as finite partial maps from $\mathbb{N}$ to $K(D) \setminus \{\bot_D\}$).
- For $x \in D$ and $\alpha \in D^\omega$, write $x * \alpha \in D^\omega$ for concatenation: $(x * \alpha)_0 = x$ and $(x * \alpha)_{i+1} = \alpha_i$. For $u \in K(D^\omega)$, write $u(0) = u_0 \in K(D)$ and $u' = (u_1, u_2, \dots) \in K(D^\omega)$, so $u \sqsubseteq x * \alpha \iff u(0) \sqsubseteq x \land u' \sqsubseteq \alpha$.
- The function space $E := [D^\omega \to \mathbb{B}_\bot]$ of Scott-continuous maps is an effectively given Ershov–Scott domain whose compact elements $K(E)$ are precisely the finite consistent joins of single-step functions $c = \bigsqcup_{j=1}^r (u_j \Rightarrow b_j)$, where $u_j \in K(D^\omega)$ and $b_j \in \{\mathrm{F}, \mathrm{T}\}$ (with the empty join $r = 0$ giving $\bot_E = \lambda \alpha.\,\bot$), and consistency means that for every subset $J \subseteq \{1, \dots, r\}$, if $\{u_j : j \in J\}$ is bounded above in $D^\omega$ then all $b_j$ ($j \in J$) are equal.
- Similarly, $[D \to \mathbb{B}_\bot]$ and $[E \to \mathbb{B}_\bot]$ are effectively given Ershov–Scott domains. An element $f \in [A \to \mathbb{B}_\bot]$ (for an effectively given Ershov–Scott domain $A$) is **computable** iff its compact graph
  $$G(f) := \{(a, b) \in K(A) \times \{\mathrm{F}, \mathrm{T}\} : f(a) = b\}$$
  is computably enumerable (c.e.); conversely, any c.e. subset $W \subseteq K(A) \times \{\mathrm{F}, \mathrm{T}\}$ that is **upward-closed** ($(a, b) \in W \land a \sqsubseteq a' \implies (a', b) \in W$) and **consistent** (if $(a_1, b_1), (a_2, b_2) \in W$ and $a_1 \uparrow a_2$, then $b_1 = b_2$) uniquely determines the computable Scott-continuous map
  $$f_W(x) := \bigsqcup \{ b : \exists a \in K(A).\, a \sqsubseteq x \land (a, b) \in W \},$$
  with $G(f_W) = W$.
- For $p \in E$ and $x \in D$, define $p_x \in E$ by $p_x(\alpha) := p(x * \alpha)$. For a compact element $c = \bigsqcup_{j=1}^r (u_j \Rightarrow b_j) \in K(E)$ and $d \in K(D)$, define the syntactic slice
  $$c_d := \bigsqcup \{ (u_j' \Rightarrow b_j) : 1 \le j \le r,\; u_j(0) \sqsubseteq d \} \in K(E).$$
- Per Escardó's Definitions 3.1 (`definedon`) and 3.2 (`exhaustible:def`): $p \in [A \to \mathbb{B}_\bot]$ is **defined on $K \subseteq A$** if $p(x) \in \{\mathrm{F}, \mathrm{T}\}$ for all $x \in K$; a functional $\forall_K \in [[A \to \mathbb{B}_\bot] \to \mathbb{B}_\bot]$ is a **universal quantification functional for $K$** if it is computable and, for every $p \in [A \to \mathbb{B}_\bot]$ defined on $K$, $\forall_K(p) = \mathrm{T}$ when $p(x) = \mathrm{T}$ for all $x \in K$, and $\forall_K(p) = \mathrm{F}$ when $p(x) = \mathrm{F}$ for some $x \in K$.

*(Note: By De Morgan duality $\exists_K(p) = \neg \forall_K(\lambda x.\,\neg p(x))$, universal and existential quantification functionals are uniformly inter-definable.)*

---

## Theorem 1 (Countable Products of Exhaustible Partial Sets)

Let $D$ be an effectively given Ershov–Scott domain, and let $(K_i)_{i \in \mathbb{N}}$ be a sequence of subsets of $D$ admitting a uniformly computable sequence $(\forall_i)_{i \in \mathbb{N}}$ in $[[D \to \mathbb{B}_\bot] \to \mathbb{B}_\bot]$ such that each $\forall_i$ is a universal quantification functional for $K_i$.

1. **(Uniform theorem for non-empty factors.)** If $K_i \ne \emptyset$ for all $i \in \mathbb{N}$, then there is a computable functional $f^*_0 \in [E \to \mathbb{B}_\bot]$, constructed **uniformly** from an index for $(\forall_i)_{i \in \mathbb{N}}$, which is a universal quantification functional for $\prod_{i=0}^\infty K_i \subseteq D^\omega$.
2. **(General closure, allowing empty factors.)** Consequently, for **any** sequence $(K_i)_{i \in \mathbb{N}}$ of subsets of $D$ admitting a uniformly computable sequence $(\forall_i)_{i \in \mathbb{N}}$ of quantification functionals, the product $\prod_{i=0}^\infty K_i \subseteq D^\omega$ is exhaustible.

### Proof

Part (2) follows immediately from Part (1): if $K_j = \emptyset$ for some $j \in \mathbb{N}$, then $\prod_{i=0}^\infty K_i = \emptyset$, which is trivially exhaustible via the computable constant functional $\forall_\emptyset(p) = \mathrm{T}$; otherwise $K_i \ne \emptyset$ for all $i \in \mathbb{N}$, and Part (1) applies.

*(Why non-emptiness is required for the uniform construction: if $K_0 = \emptyset$ and $p = \lambda \alpha.\,\mathrm{F}$, then $p(\bot^\omega) = \mathrm{F}$ conflicts with $\forall_\emptyset(p) = \mathrm{T}$. This mirrors Theorem 4.6 (`searchable:tychonoff`), where searchable sets are automatically non-empty.)*

We now prove Part (1). Assume $K_i \ne \emptyset$ for all $i \in \mathbb{N}$.

#### Lemma 1.1 (Syntactic slicing of compact elements)

For every $c = \bigsqcup_{j=1}^r (u_j \Rightarrow b_j) \in K(E)$ and $x \in D$:
1. For every $d \in K(D)$, $c_d \in K(E)$ is consistent, and $c_d(\alpha) = c(d * \alpha)$ for all $\alpha \in D^\omega$.
2. For every $d, d' \in K(D)$, $d \sqsubseteq d' \implies c_d \sqsubseteq c_{d'}$, and for $c, c' \in K(E)$, $c \sqsubseteq c' \implies c_d \sqsubseteq c'_d$.
3. There exists $d_0 \in K(D)$ with $d_0 \sqsubseteq x$ such that $c_{d_0} = c_x$ (in particular, $c_x = \bigsqcup \{ c_d : d \in K(D),\, d \sqsubseteq x \}$).
4. $c(\bot^\omega) = \bigsqcup \{ b_j : 1 \le j \le r,\, u_j = \bot^\omega \}$ is decidable from $c$.

*Proof of Lemma 1.1.*
(1) If a subset $J \subseteq \{j : u_j(0) \sqsubseteq d\}$ has $\{u_j' : j \in J\}$ bounded above by $\alpha \in D^\omega$, then $\{u_j : j \in J\}$ is bounded above by $d * \alpha$, so consistency of $c$ implies all $b_j$ ($j \in J$) coincide. Thus $c_d$ is a well-defined compact element of $E$. For any $\alpha \in D^\omega$,
$$c(d * \alpha) = \bigsqcup \{b_j : u_j \sqsubseteq d * \alpha\} = \bigsqcup \{b_j : u_j(0) \sqsubseteq d \land u_j' \sqsubseteq \alpha\} = c_d(\alpha).$$
(2) Immediate from (1): if $d \sqsubseteq d'$ then $d * \alpha \sqsubseteq d' * \alpha$, so $c_d(\alpha) = c(d * \alpha) \sqsubseteq c(d' * \alpha) = c_{d'}(\alpha)$ by monotonicity of $c$; if $c \sqsubseteq c'$ then $c_d(\alpha) = c(d * \alpha) \sqsubseteq c'(d * \alpha) = c'_d(\alpha)$.
(3) Let $J_x := \{j \in \{1, \dots, r\} : u_j(0) \sqsubseteq x\}$. Since $\{u_j(0) : j \in J_x\}$ is a finite subset of $K(D)$ bounded above by $x$ and $D$ is bounded-complete, the join $d_0 := \bigsqcup_{j \in J_x} u_j(0)$ (taking $d_0 := \bot_D$ if $J_x = \emptyset$) exists, belongs to $K(D)$, and satisfies $d_0 \sqsubseteq x$. Then $J_{d_0} = J_x$ (as $u_j(0) \sqsubseteq d_0$ for all $j \in J_x$, and $d_0 \sqsubseteq x$ gives the reverse inclusion), so for all $\alpha \in D^\omega$, $c_{d_0}(\alpha) = \bigsqcup \{b_j : j \in J_{d_0},\, u_j' \sqsubseteq \alpha\} = \bigsqcup \{b_j : j \in J_x,\, u_j' \sqsubseteq \alpha\} = c(x * \alpha) = c_x(\alpha)$. Monotonicity in $d$ yields $c_x = \bigsqcup_{d \in K(D),\, d \sqsubseteq x} c_d$.
(4) Since $u_j \sqsubseteq \bot^\omega \iff u_j = \bot^\omega$, the formula holds and is decidable from the finite representation of $c$. $\square$

#### Lemma 1.2 (Uniform Kleene chain $f^{(k)}_n$ and compact-graph realization $W_k(n)$)

Define recursively on $k \ge 0$, simultaneously for all $n \ge 0$, subsets $W_k(n) \subseteq K(E) \times \{\mathrm{F}, \mathrm{T}\}$ and functions $f^{(k)}_n : E \to \mathbb{B}_\bot$:

- **Base ($k = 0$):** $W_0(n) := \emptyset$ and $f^{(0)}_n := \lambda p.\,\bot$.
- **Step ($k \to k+1$):** Assuming by induction that for every $m \ge 0$:
  - **(I1) Well-definedness & computability:** $W_k(m)$ is upward-closed, consistent, and c.e. uniformly in $(k, m)$ (and the index for $(\forall_i)$), and $f^{(k)}_m = f_{W_k(m)} \in [E \to \mathbb{B}_\bot]$ (hence Scott-continuous, with $G(f^{(k)}_m) = W_k(m)$);
  - **(I2) Constant-root consistency:** for every $p \in E$ and $b \in \{\mathrm{F}, \mathrm{T}\}$, if $p(\bot^\omega) = b$ then $f^{(k)}_m(p) \in \{\bot, b\}$;
  - **(I3) Chain monotonicity:** if $k \ge 1$, then $W_{k-1}(m) \subseteq W_k(m)$ (equivalently $f^{(k-1)}_m \sqsubseteq f^{(k)}_m$).

  For each $n \ge 0$ and $c \in K(E)$, define the subset of $K(D) \times \{\mathrm{F}, \mathrm{T}\}$:
  $$U_{k, n, c} := \{(d, b') \in K(D) \times \{\mathrm{F}, \mathrm{T}\} : (c_d, b') \in W_k(n+1)\}.$$
  By (I1) and Lemma 1.1(1)–(2), $U_{k, n, c}$ is c.e. uniformly in $(k, n, c)$, upward-closed in $d$ (if $d \sqsubseteq d'$ then $c_d \sqsubseteq c_{d'}$), and consistent (if $d_1, d_2 \sqsubseteq d \in K(D)$ then $c_{d_1}, c_{d_2} \sqsubseteq c_d \in K(E)$, so consistency of $W_k(n+1)$ forces $b_1' = b_2'$). Therefore $U_{k, n, c}$ defines a computable Scott-continuous predicate $g_{k, n, c} := f_{U_{k, n, c}} \in [D \to \mathbb{B}_\bot]$, uniformly in $(k, n, c)$. By Lemma 1.1(3) and Scott continuity of $f^{(k)}_{n+1}$, for every $x \in D$:
  $$g_{k, n, c}(x) = \bigsqcup \{b' : \exists d \in K(D).\, d \sqsubseteq x \land f^{(k)}_{n+1}(c_d) = b'\} = \bigsqcup_{d \in K(D),\, d \sqsubseteq x} f^{(k)}_{n+1}(c_d) = f^{(k)}_{n+1}(c_x). \tag{$\star$}$$
  Now define:
  $$W_{k+1}(n) := \bigl\{(c, b) \in K(E) \times \{\mathrm{F}, \mathrm{T}\} : c(\bot^\omega) = b \;\lor\; \forall_n(g_{k, n, c}) = b\bigr\}.$$

We verify (I1), (I2), and (I3) for $k + 1$:

- **C.e. (uniform):** By Lemma 1.1(4), $c(\bot^\omega) = b$ is decidable. Given a c.e. index for $W_k(n+1)$ and $c \in K(E)$, a c.e. index for $U_{k, n, c}$ is computed uniformly (since $d \mapsto c_d$ is computable). By Scott continuity of $\forall_n$ and $G(g_{k, n, c}) = U_{k, n, c}$, we have $\forall_n(g_{k, n, c}) = b \iff \exists h = \bigsqcup_{t=1}^s (d_t \Rightarrow b_t) \in K([D \to \mathbb{B}_\bot])$ with $(h, b) \in G(\forall_n)$ and $(d_t, b_t) \in U_{k, n, c}$ for all $t \in \{1, \dots, s\}$ (including the empty join $s = 0$, $h = \bot_{[D \to \mathbb{B}_\bot]}$). Since $G(\forall_n)$ is c.e. uniformly in $n$ and $U_{k, n, c}$ is c.e. uniformly in $c$ and the c.e. index for $W_k(n+1)$, there is a total computable step function $\Phi$ (uniform in the index for $(\forall_i)$) such that whenever $e$ indexes $W_k(n+1)$, $\Phi(k, n, e)$ indexes $W_{k+1}(n)$. Setting $e(0, m) := e_\emptyset$ and $e(k+1, n) := \Phi(k, n, e(k, n+1))$ yields a total computable index function by primitive recursion on $k$ (with parameter $n$), so $W_{k+1}(n)$ is c.e. uniformly in $(k+1, n)$.
- **Upward closure:** If $c \sqsubseteq c'$, then $c(\bot^\omega) \sqsubseteq c'(\bot^\omega)$, and by Lemma 1.1(2), $c_d \sqsubseteq c'_d$ for all $d \in K(D)$, hence $U_{k, n, c} \subseteq U_{k, n, c'}$, hence $g_{k, n, c} \sqsubseteq g_{k, n, c'}$, hence $\forall_n(g_{k, n, c}) \sqsubseteq \forall_n(g_{k, n, c'})$ by monotonicity of $\forall_n$. Since $b \in \{\mathrm{F}, \mathrm{T}\}$ is maximal in $\mathbb{B}_\bot$, $(c, b) \in W_{k+1}(n) \implies (c', b) \in W_{k+1}(n)$.
- **Constant-root consistency on $K(E)$ and consistency of $W_{k+1}(n)$:** First let $c \in K(E)$ satisfy $c(\bot^\omega) = b \in \{\mathrm{F}, \mathrm{T}\}$. Then for every $x \in D$, $c_x(\bot^\omega) = c(x * \bot^\omega) \sqsupseteq c(\bot^\omega) = b$, so $c_x(\bot^\omega) = b$ (maximality of $b$). By ($\star$) and (I2) at level $k$, $g_{k, n, c}(x) = f^{(k)}_{n+1}(c_x) \in \{\bot, b\}$ for every $x \in D$, i.e., $g_{k, n, c} \sqsubseteq (\lambda x.\,b)$ in $[D \to \mathbb{B}_\bot]$. Since $\lambda x.\,b$ is defined on $K_n$ and $K_n \ne \emptyset$, $\forall_n(\lambda x.\,b) = b$. By monotonicity of $\forall_n$, $\forall_n(g_{k, n, c}) \sqsubseteq b$, so $\forall_n(g_{k, n, c}) \in \{\bot, b\}$. Hence $(c, \neg b) \notin W_{k+1}(n)$.
  Now suppose $(c_1, \mathrm{T}), (c_2, \mathrm{F}) \in W_{k+1}(n)$ with $c_1, c_2$ bounded above by some $c \in K(E)$. By upward closure, both $(c, \mathrm{T})$ and $(c, \mathrm{F})$ belong to $W_{k+1}(n)$. If $c(\bot^\omega) = b \in \{\mathrm{F}, \mathrm{T}\}$, we just showed $(c, \neg b) \notin W_{k+1}(n)$, contradiction. If $c(\bot^\omega) = \bot$, then both $\forall_n(g_{k, n, c}) = \mathrm{T}$ and $\forall_n(g_{k, n, c}) = \mathrm{F}$ must hold, impossible since $\forall_n$ is single-valued. Thus $W_{k+1}(n)$ is consistent!
- **Define $f^{(k+1)}_n := f_{W_{k+1}(n)} \in [E \to \mathbb{B}_\bot]$:** Clearly (I1) holds (with $G(f^{(k+1)}_n) = W_{k+1}(n)$). For (I2) on an arbitrary $p \in E$: suppose $p(\bot^\omega) = b \in \{\mathrm{F}, \mathrm{T}\}$. If $f^{(k+1)}_n(p) = b' \in \{\mathrm{F}, \mathrm{T}\}$, then by definition of $f_{W_{k+1}(n)}$ there exists $c \in K(E)$ with $c \sqsubseteq p$ and $(c, b') \in W_{k+1}(n)$. Also, the single-step function $c_0 := (\bot^\omega \Rightarrow b) \in K(E)$ satisfies $c_0 \sqsubseteq p$ and $c_0(\bot^\omega) = b$, hence $(c_0, b) \in W_{k+1}(n)$. Since $c, c_0 \sqsubseteq p$, bounded completeness of $E$ gives $c \uparrow c_0$, so consistency of $W_{k+1}(n)$ forces $b' = b$. Thus $f^{(k+1)}_n(p) \in \{\bot, b\}$, proving (I2)!
- **Monotonicity (I3):** For $k = 0$, $W_0(n) = \emptyset \subseteq W_1(n)$ trivially. For $k \ge 1$, assuming $W_{k-1}(n+1) \subseteq W_k(n+1)$, we get $U_{k-1, n, c} \subseteq U_{k, n, c}$, so $g_{k-1, n, c} \sqsubseteq g_{k, n, c}$, so $\forall_n(g_{k-1, n, c}) \sqsubseteq \forall_n(g_{k, n, c})$, hence $W_k(n) \subseteq W_{k+1}(n)$ and $f^{(k)}_n \sqsubseteq f^{(k+1)}_n$.

This completes the induction. $\square$

#### Lemma 1.3 (Limit functional $f^*_n$ and exact fixed-point equation)

For each $n \ge 0$, set $W(n) := \bigcup_{k=0}^\infty W_k(n)$ and $f^*_n := \bigsqcup_{k=0}^\infty f^{(k)}_n \in [E \to \mathbb{B}_\bot]$. Then:
1. $f^*_n = f_{W(n)}$ is Scott-continuous and computable uniformly in $n$ (and the index for $(\forall_i)$).
2. For every $p \in E$ and every $n \ge 0$, the values $p(\bot^\omega)$ and $\forall_n(\lambda x.\, f^*_{n+1}(p_x))$ are consistent in $\mathbb{B}_\bot$, and
   $$f^*_n(p) = p(\bot^\omega) \sqcup \forall_n(\lambda x.\, f^*_{n+1}(p_x)). \tag{$\dagger$}$$

*Proof of Lemma 1.3.*
(1) Because $W_0(n) \subseteq W_1(n) \subseteq \cdots$ is an increasing chain of uniformly c.e., upward-closed, consistent sets, their union $W(n)$ is c.e. (uniformly in $n$), upward-closed, and consistent. For every $p \in E$ and $b \in \{\mathrm{F}, \mathrm{T}\}$ (compact in $\mathbb{B}_\bot$),
$$f^*_n(p) = b \iff \exists k \ge 0.\, f^{(k)}_n(p) = b \iff \exists k \ge 0\, \exists c \in K(E).\, c \sqsubseteq p \land (c, b) \in W_k(n) \iff f_{W(n)}(p) = b.$$
Hence $f^*_n = f_{W(n)}$ is Scott-continuous and uniformly computable.

(2) First observe that for every $k \ge 0$ and every $p \in E$, since $p = \bigsqcup \{c \in K(E) : c \sqsubseteq p\}$ is a directed supremum and $(c, b) \in W_{k+1}(n) \iff b \sqsubseteq c(\bot^\omega) \sqcup \forall_n(g_{k, n, c})$ (for $b \in \{\mathrm{F}, \mathrm{T}\}$):
$$f^{(k+1)}_n(p) = \bigsqcup_{c \in K(E),\, c \sqsubseteq p} \bigl(c(\bot^\omega) \sqcup \forall_n(g_{k, n, c})\bigr) = \Bigl(\bigsqcup_{c \sqsubseteq p} c(\bot^\omega)\Bigr) \sqcup \forall_n\Bigl(\bigsqcup_{c \sqsubseteq p} g_{k, n, c}\Bigr),$$
using Scott continuity of $\forall_n$ and the fact that $\bigsqcup_{c \sqsubseteq p} c(\bot^\omega) = p(\bot^\omega)$ and $\forall_n(\bigsqcup_{c \sqsubseteq p} g_{k, n, c}) = \bigsqcup_{c \sqsubseteq p} \forall_n(g_{k, n, c})$ exist and are consistent (as $f^{(k+1)}_n(p)$ is their supremum in $\mathbb{B}_\bot$). By ($\star$) and Scott continuity of $f^{(k)}_{n+1}$, for every $x \in D$:
$$\Bigl(\bigsqcup_{c \in K(E),\, c \sqsubseteq p} g_{k, n, c}\Bigr)(x) = \bigsqcup_{c \sqsubseteq p} f^{(k)}_{n+1}(c_x) = f^{(k)}_{n+1}\Bigl(\bigsqcup_{c \sqsubseteq p} c_x\Bigr) = f^{(k)}_{n+1}(p_x).$$
(Note that $c \mapsto c_x$ preserves directed suprema since $(\bigsqcup_c c_x)(\alpha) = \bigsqcup_c c(x * \alpha) = p(x * \alpha) = p_x(\alpha)$.) Thus for every $k \ge 0$:
$$f^{(k+1)}_n(p) = p(\bot^\omega) \sqcup \forall_n(\lambda x.\, f^{(k)}_{n+1}(p_x)).$$
Taking the directed supremum over $k \ge 0$, using Scott continuity of $\forall_n$ and of $(q, x) \mapsto q(p_x)$ (so $\bigsqcup_k (\lambda x.\, f^{(k)}_{n+1}(p_x)) = \lambda x.\, f^*_{n+1}(p_x)$), we obtain:
- if $p(\bot^\omega) = b \in \{\mathrm{F}, \mathrm{T}\}$, then $\forall_n(\lambda x.\, f^{(k)}_{n+1}(p_x)) \in \{\bot, b\}$ for all $k$, so $\forall_n(\lambda x.\, f^*_{n+1}(p_x)) \in \{\bot, b\}$ is consistent with $p(\bot^\omega) = b$;
- if $p(\bot^\omega) = \bot$, consistency is trivial;
- and in both cases $f^*_n(p) = \bigsqcup_k f^{(k+1)}_n(p) = p(\bot^\omega) \sqcup \forall_n(\lambda x.\, f^*_{n+1}(p_x))$. $\square$

#### Completion of the proof (Bar Induction on $\prod_{i=0}^\infty K_i$)

For each $n \ge 0$ and $p \in E$, define the predicate $S(n, p)$ to mean:
> If $p$ is defined on $\prod_{i \ge n} K_i$ (meaning $p(\alpha) \in \{\mathrm{F}, \mathrm{T}\}$ for every $\alpha \in \prod_{j=0}^\infty K_{n+j}$), then
> $$f^*_n(p) = \begin{cases} \mathrm{T} & \text{if } \forall \alpha \in \prod_{j=0}^\infty K_{n+j}.\, p(\alpha) = \mathrm{T}, \\ \mathrm{F} & \text{if } \exists \alpha \in \prod_{j=0}^\infty K_{n+j}.\, p(\alpha) = \mathrm{F}. \end{cases}$$

We verify the two bar-induction clauses:

- **(i) Base clause:** Suppose $p(\bot^\omega) = b \in \{\mathrm{F}, \mathrm{T}\}$. By monotonicity of $p$ and maximality of $b$, $p(\alpha) = b$ for all $\alpha \in D^\omega$. By ($\dagger$), $f^*_n(p) = b \sqcup \forall_n(\lambda x.\, f^*_{n+1}(p_x)) = b$ (since $b$ is maximal). Since every $K_i$ is non-empty, $\prod_{j=0}^\infty K_{n+j} \ne \emptyset$ (by countable choice, which follows from the dependent choice used below), so $b = \mathrm{T}$ iff $p(\alpha) = \mathrm{T}$ for all $\alpha \in \prod_{j=0}^\infty K_{n+j}$, and $b = \mathrm{F}$ iff $p(\alpha) = \mathrm{F}$ for some $\alpha \in \prod_{j=0}^\infty K_{n+j}$. Thus $S(n, p)$ holds.
- **(ii) Inductive clause:** Suppose $p$ is defined on $\prod_{j=0}^\infty K_{n+j}$ and $S(n+1, p_x)$ holds for every $x \in K_n$. For each $x \in K_n$, $p_x$ is defined on $\prod_{j=0}^\infty K_{n+1+j}$, so by $S(n+1, p_x)$ the value $q(x) := f^*_{n+1}(p_x)$ lies in $\{\mathrm{F}, \mathrm{T}\}$, with $q(x) = \mathrm{T}$ iff $\forall \beta \in \prod_{j=0}^\infty K_{n+1+j}.\, p(x * \beta) = \mathrm{T}$ and $q(x) = \mathrm{F}$ iff $\exists \beta \in \prod_{j=0}^\infty K_{n+1+j}.\, p(x * \beta) = \mathrm{F}$. Moreover, $q = \lambda x.\, f^*_{n+1}(p_x)$ is Scott-continuous (composition of the Scott-continuous map $x \mapsto p_x$ with $f^*_{n+1} \in [E \to \mathbb{B}_\bot]$) and defined on all of $K_n$. Because $\forall_n$ is a valid universal quantification functional for $K_n$, $\forall_n(q) \in \{\mathrm{F}, \mathrm{T}\}$ equals $\mathrm{T}$ iff $\forall x \in K_n.\, q(x) = \mathrm{T}$ (iff $\forall \alpha \in \prod_{j=0}^\infty K_{n+j}.\, p(\alpha) = \mathrm{T}$), and equals $\mathrm{F}$ iff $\exists x \in K_n.\, q(x) = \mathrm{F}$ (iff $\exists \alpha \in \prod_{j=0}^\infty K_{n+j}.\, p(\alpha) = \mathrm{F}$). By ($\dagger$) and maximality of $\forall_n(q) \in \{\mathrm{F}, \mathrm{T}\}$, $f^*_n(p) = p(\bot^\omega) \sqcup \forall_n(q) = \forall_n(q)$. Thus $S(n, p)$ holds.

**Closure (no counterexample):** Suppose for contradiction that there exists $p \in E$ defined on $\prod_{i=0}^\infty K_i$ for which $S(0, p)$ fails. By (i), $p(\bot^\omega) = \bot$. By (ii), there exists $x_0 \in K_0$ such that $p_{x_0}$ is defined on $\prod_{j=0}^\infty K_{1+j}$ and $S(1, p_{x_0})$ fails. Iterating by dependent choice produces an infinite sequence $\vec{x} = (x_0, x_1, x_2, \dots) \in \prod_{i=0}^\infty K_i$ such that for every $n \ge 0$, setting $u_n := (x_0, \dots, x_{n-1}, \bot_D, \bot_D, \dots) \in D^\omega$, we have
$$p(u_n) = p_{x_0 \cdots x_{n-1}}(\bot^\omega) = \bot.$$
(Here $p_{x_0 \cdots x_{n-1}}(\alpha) := p(x_0 * \cdots * x_{n-1} * \alpha)$.) Since $(u_n)_{n \ge 0}$ is an increasing $\omega$-chain in $D^\omega$ whose coordinatewise supremum is $\bigsqcup_{n=0}^\infty u_n = \vec{x}$, Scott continuity of $p$ yields
$$p(\vec{x}) = \bigsqcup_{n=0}^\infty p(u_n) = \bigsqcup_{n=0}^\infty \bot = \bot,$$
contradicting that $p$ is defined on $\prod_{i=0}^\infty K_i$!

Therefore $S(0, p)$ holds for every $p \in E$ defined on $\prod_{i=0}^\infty K_i$, so $f^*_0$ is a computable universal quantification functional for $\prod_{i=0}^\infty K_i$. $\blacksquare$

*(Note: Just as in Escardó's Theorem 4.6 (`searchable:tychonoff`), this argument directly matches Berger's bar-induction principle for continuous predicates defined on $\prod_i K_i$, with the classical dependent-choice + Scott-continuity justification given explicitly above.)*

---

## Proposition 2 (Resolution of the Earlier Spliced Statement & Positive Boundary)

For completeness (and to document the misquote recorded in [notes/misquote-and-open-q-scout-1.md](notes/misquote-and-open-q-scout-1.md)), the spliced statement *"every non-empty exhaustible subset $K \subseteq D$ of an Ershov–Scott domain is searchable"* is **FALSE**, even under strong additional regularity assumptions:

1. **Finite 2-element counterexample (`scout-1`):** Let $D = \mathbb{B}_\bot^\omega$, let $K_0 = \{e \in \mathbb{N} : \varphi_e(e)\downarrow\}$ be the halting set, let $y_A(n) = \mathrm{F}$ if $n \notin K_0$ and $\bot$ if $n \in K_0$, and let $K_1 := \{y_A, \mathrm{T}^\omega\}$. Then $K_1$ is non-empty, finite, contains the computable element $\mathrm{T}^\omega$, and is exhaustible via $\forall_{K_1}(p) = p(\mathrm{F}^\omega) \land p(\mathrm{T}^\omega)$ (since $y_A \sqsubseteq \mathrm{F}^\omega$ and monotonicity forces $p(y_A) = p(\mathrm{F}^\omega)$ for all $p$ defined on $K_1$). Yet $K_1$ is not searchable: picking any $n_0 \notin K_0$, the computable predicate $p(\alpha) = \neg \alpha(n_0)$ is defined on $K_1$ with unique witness $y_A$, so any computable selector $\varepsilon_{K_1}$ would produce $y_A$, making $\overline{K_0} = \{n : y_A(n) = \mathrm{F}\}$ c.e., a contradiction.
2. **Scott-compact, Lawson-closed, computable-element counterexample ($K_{\mathrm{L}}$):** In $D = \mathbb{B}_\bot^\omega$ (and identically in $D_{\iota \to o} = (\mathbb{N}_\bot \to \mathbb{B}_\bot)$ via strict embedding $\iota(\alpha)(\bot) = \bot, \iota(\alpha)(n) = \alpha(n)$), let $\sigma_e = \mathrm{F}^e \mathrm{T}^\omega$ and $\sigma_\infty = \mathrm{F}^\omega$ ($\mathbb{N}_\infty$ from §3). Define $x_e(0) = \bot$ if $e \in K_0$ and $\mathrm{T}$ if $e \notin K_0$, with $x_e(i+1) = \sigma_e(i)$; define $x_\infty = (\bot, \mathrm{F}^\omega)$ and $y_\infty = (\mathrm{T}, \mathrm{F}^\omega)$; and set $K_{\mathrm{L}} := \{x_e : e \in \mathbb{N}\} \cup \{x_\infty, y_\infty\}$.
   - *Every element is computable* (each $x_e$ is either $(\bot, \sigma_e)$ or $(\mathrm{T}, \sigma_e)$).
   - *Scott-compact* (hence topologically Sierpiński-exhaustible by Lemma 2.2 (`crucial:generalized`)): any basic Scott-open neighborhood of $x_\infty$ constrains only finitely many coordinates $1, \dots, N$ to $\mathrm{F}$ (leaving coordinate $0$ unconstrained), so it automatically contains $y_\infty$ and all $x_e$ with $e \ge N$.
   - *Lawson-closed* (in the product-discrete topology on $\{\bot, \mathrm{F}, \mathrm{T}\}^\omega$, which is Hausdorff): any **convergent** net in $K_{\mathrm{L}}$ visiting infinitely many distinct $x_e$ has coordinate $i+1$ eventually equal to $\mathrm{F}$ for every $i \ge 0$ and coordinate $0$ eventually constant in $\{\bot, \mathrm{T}\}$, so it converges pointwise to $(\bot, \mathrm{F}^\omega) = x_\infty$ or $(\mathrm{T}, \mathrm{F}^\omega) = y_\infty$, both in $K_{\mathrm{L}}$; any convergent net visiting a single point of $K_{\mathrm{L}}$ cofinally converges to that point since the Lawson topology is Hausdorff. In $D_{\iota \to o} = [\mathbb{N}_\bot \to \mathbb{B}_\bot]$, $\iota(K_{\mathrm{L}})$ is likewise Scott-compact (since $\iota$ is Scott-continuous) and Lawson-closed (since $\iota$ is a Lawson-homeomorphism onto $\{f \in [\mathbb{N}_\bot \to \mathbb{B}_\bot] : f(\bot) = \bot\}$, whose complement ${\uparrow}(\bot \Rightarrow \mathrm{F}) \cup {\uparrow}(\bot \Rightarrow \mathrm{T})$ is Scott-open, hence Lawson-open).
   - *Exhaustible (purely `PCF`-definable):* since $x_e \sqsubseteq (\mathrm{T}, \sigma_e)$ and $x_\infty \sqsubseteq y_\infty = (\mathrm{T}, \sigma_\infty)$, $\forall_{K_{\mathrm{L}}}(p) := \forall_{\mathbb{N}_\infty}(\lambda \alpha.\, p(\mathrm{cons}(\mathrm{T}, \alpha)))$ (using Escardó's Example 3.7 selector $\varepsilon_{\mathbb{N}_\infty}(q)(i) = \exists n \le i.\, q(\sigma_n)$) agrees identically with universal quantification over $K_{\mathrm{L}}$.
   - *Not searchable (even non-uniformly, even in `PCF + por + parallel-exists`, and even under the §1 / Remark 3.5 (`searchable:equivalent`) selector $\varepsilon'$ and restricted to total predicates):* define $p_0(\alpha) = \alpha(1)$ and $p_e(\alpha) = \mathbf{if}\; \alpha(e) = \mathrm{F}\; \mathbf{then}\; \alpha(e+1)\; \mathbf{else}\; \mathrm{F}$ (strict in $\alpha(e)$) for $e \ge 1$. Each $p_e$ is total on $\{\mathrm{F}, \mathrm{T}\}^\omega$, defined on all of $K_{\mathrm{L}}$, and uniquely satisfied by $x_e$. Any computable selector $\varepsilon_{K_{\mathrm{L}}}$ yields a semi-decision procedure $e \mapsto (\varepsilon_{K_{\mathrm{L}}}(p_e))(0)$ for $\overline{K_0}$ (returning $\mathrm{T}$ iff $e \notin K_0$), contradicting undecidability of $K_0$. *(Remark: $K_{\mathrm{L}}$ also fails computable Sierpiński-exhaustibility via $q_e(\alpha) := \mathbf{if}\; p_e(\alpha)\; \mathbf{then}\; (\mathbf{if}\; \alpha(0)\; \mathbf{then}\; \top\; \mathbf{else}\; \bot)\; \mathbf{else}\; \top$, which equals $\top$ on $K_{\mathrm{L}} \setminus \{x_e\}$ and takes value $\top$ at $x_e$ iff $e \notin K_0$.)*
3. **Positive boundary (Scott-closed sets):** Every non-empty Scott-closed subset $K \subseteq D$ contains $\bot_D$; any $p \in [D \to \mathbb{B}_\bot]$ defined on $K$ satisfies $p(\bot_D) \in \{\mathrm{F}, \mathrm{T}\}$, hence is constant on $K$ by monotonicity, so $K$ is uniformly searchable via $\varepsilon_K(p) = \bot_D$.

---

## Verification

Command:
```sh
.venv/bin/python -B -W error -u targets/escardo-lmcs2008-exhaustible-partial/verify.py
```

[verify.py](verify.py) imports only `ast` and `sys` and uses only exact integer `+`, `-`, `*` arithmetic (zero floats, complex numbers, division, modulo, exponentiation, bitwise, or shift operations). Verbatim output:
```text
AST_SELF_AUDIT=PASS nodes=4879
THEOREM1_M2_OK mono_preds=197 pairs_x2=98 consistency=19306 monotone=57918 defined_exact=4088
THEOREM1_M3_OK cases=4 early_term_ok=True naive_const_delayed=True
THEOREM1_NONFLAT_W_OK step_slice_checks=567 valid_preds=16 defined_exact=15
PROP2_SPLICED_OK k1_checks=74 pe_checks=34 compact_checks=84 scott_closed=47
ALL_CHECKS_PASSED
```

This checks:
1. All $197$ monotone predicates on $\mathbb{B}_\bot^2$ across all $7^2 = 49$ pairs $(K_0, K_1)$ of non-empty subsets of $\mathbb{B}_\bot$ and both strict and non-strict valid quantifiers ($98$ configurations): Lemma 1.2's consistency (`19,306` checks), chain monotonicity (`57,918` checks), fixed-point equation, and exact agreement $f^*_0(p) = \forall_{K_0 \times K_1}(p)$ whenever $p$ is defined on $K_0 \times K_1$ (`4,088` checks); plus the $K_0 = \emptyset$ edge case.
2. Depth-$3$ triples on $\mathbb{B}_\bot^3$: constant-$\mathrm{T}$ terminating at $k = 1$ (vs. naive recursion delayed to $k = 4$), early-termination asymmetric predicate (`scout-1`'s branch-precondition case), and mixed partial triples.
3. Lemma 1.1's syntactic step-function slicing (`567` checks) and Lemma 1.2's compact-graph update $W_k(n)$ on the **non-flat** domain $D = \mathbb{B}_\bot^2$ (`16` monotone predicates, both purely partial pairs and a dominating-element-outside-$K$ pair mimicking $K_{\mathrm{L}}$; `15` exact defined-on-product checks).
4. Proposition 2: `K_1 = {y_A, 1}` (`74` checks), `K_L` unique-witness predicates `p_e` for $m \in \{1, 2, 3\}$ and all $2^m$ halting masks (`34` checks), Scott-compactness basis (`84` checks), and exhaustive Scott-closed checks (`47` non-empty Scott-closed subsets) across all $512$ subsets of $\mathbb{B}_\bot^2$.

## Scope and Non-Claims

- Theorem 1 establishes closure under countably infinite products for uniformly exhaustible sequences of subsets of any effectively given Ershov–Scott domain (Egli–Constable 1976 / Smyth 1977; corresponding on simple types $D_\sigma$ to Plotkin's `PCF + por + parallel-exists`, Plotkin 1977, cf. Escardó 2008 §2.2, p. 5). It does **not** assert realizability by `por_S` or `PCF + por` alone (without `parallel-exists`), nor that a purely sequential `PCF` term (without parallel primitives/dovetailing) realizes Theorem 1's index-uniform countable-product operator on sequences of non-empty exhaustible partial sets (Part (1)'s uniformity is restricted to sequences of non-empty factors; Part (2) handles sequences containing an empty factor non-uniformly).
- Searchability of arbitrary non-empty upward-closed (Scott-saturated) exhaustible subsets is **not** claimed. Unlike the total-set case of Escardó's Theorem 6.3(1) (`ex:main`), for an upward-closed exhaustible subset $K$, its total part $K \cap T$ need not share $\forall_K$ (e.g., $K = \mathbb{B}_\bot^\omega$ with $p(\alpha) = \alpha(0)$) and need not be exhaustible at all (e.g., $K = {\uparrow} K_{\mathrm{L}} \subseteq \mathbb{B}_\bot^\omega$ is exhaustible via $\forall_{K_{\mathrm{L}}}$, yet a computable quantifier for $K \cap 2^\omega$ applied to $r_e(\alpha) := \mathbf{if}\; p_e(\alpha)\; \mathbf{then}\; \alpha(0)\; \mathbf{else}\; \mathrm{T}$ would decide $K_0$).
- [verify.py](verify.py) verifies finite truncations and compact-graph identities only; the general infinite-product theorem and computability arguments are proved mathematically above.
- This proof and [verify.py](verify.py) are not externally peer-reviewed and not formalized in Lean 4.
