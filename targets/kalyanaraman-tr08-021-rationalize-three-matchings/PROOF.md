# Proof: Rationalizing Three One-One Matchings Is $\mathbf{NP}$-Complete

**Theorem.** *Given equal-cardinality finite sets $M, W$ ($|M| = |W| = N$) and three one-one matchings $\mathcal{H} = \{\mu_1, \mu_2, \mu_3\}$ between $M$ and $W$, deciding whether there exists a strict preference profile $\mathcal{P}$ under which all three matchings in $\mathcal{H}$ are simultaneously stable (`3-MATCHING-RATIONALIZATION`) is $\mathbf{NP}$-complete.*

This resolves the open question in Shankar Kalyanaraman and Christopher Umans, *"The Complexity of Rationalizing Matchings"*, `ECCC TR08-021` (2008), Section 6 (p. 16): *"It would be interesting to tighten the constant factor in Lemma 4.1: is it hard even to rationalize three matchings?"*

---

## 1. Membership in $\mathbf{NP}$

Given $(M, W, \mu_1, \mu_2, \mu_3)$ with $|M| = |W| = N$, a witness is a preference profile $\mathcal{P} = (\{>_m\}_{m \in M}, \{>_w\}_{w \in W})$, represented by $2N$ permutations of $[N]$ of total bit-length $O(N^2 \log N)$. A deterministic verifier checks in $O(N^2)$ time that every ordering is a strict total order on $[N]$ and that for each $i \in \{1, 2, 3\}$ and each $(m, w) \in M \times W$ with $\mu_i(m) \neq w$, either $\mu_i(m) >_m w$ or $\mu_i^{-1}(w) >_w m$. Thus `3-MATCHING-RATIONALIZATION` $\in \mathbf{NP}$.

---

## 2. Self-Contained Cycle-Orientation Characterization for 3 Matchings

For completeness we prove the exact characterization (a specialization of Echenique 2006 / `TR08-021` Lemma 2.3) directly for $\mathcal{H} = \{\mu_1, \mu_2, \mu_3\}$. Without loss of generality (relabelling $W$ by $\mu_1^{-1}$), identify $M = W = \{0, 1, \dots, N-1\}$ and fix $\mu_1 = \mathrm{id}$.

For each ordered pair $(i, j) \in \{(1, 2), (2, 3), (3, 1)\}$, let $G_{ij}$ be the bipartite multigraph on $M \sqcup W$ whose edges are $\{(m, \mu_i(m)), (m, \mu_j(m)) : m \in M\}$ (equivalently, edges $(m, m')$ on $M$ whenever $\mu_i(m) = \mu_j(m')$). Each connected component $C$ of $G_{ij}$ is either:
- a **trivial fixed point** $|C \cap M| = 1$ with $\mu_i(m) = \mu_j(m)$, or
- a **non-trivial alternating cycle** of length $2\ell \ge 4$ ($\ell = |C \cap M| \ge 2$).

Let $\mathcal{V}_{ij}$ denote the set of non-trivial components of $G_{ij}$, and let $\mathcal{V} = \mathcal{V}_{12} \sqcup \mathcal{V}_{23} \sqcup \mathcal{V}_{31}$. Assign each component $C \in \mathcal{V}_{ij}$ a Boolean spin variable $x_C \in \{+1, -1\}$, with $x_C = +1$ representing:
$$\forall m \in C \cap M,\quad \mu_i(m) >_m \mu_j(m) \qquad \text{and} \qquad \forall w \in C \cap W,\quad \mu_j^{-1}(w) >_w \mu_i^{-1}(w),$$
and $x_C = -1$ representing the simultaneous reversal of all these comparisons.

For each person $p \in M \cup W$, let $\pi_i(p) := \mu_i(p)$ if $p \in M$ and $\pi_i(p) := \mu_i^{-1}(p)$ if $p \in W$, and let $c_{ij}(p)$ denote the component of $G_{ij}$ containing $p$. Note that whenever $\pi_i(p) \neq \pi_j(p)$, we have $c_{ij}(p) \in \mathcal{V}_{ij}$. Define the constraint system $\Phi(\mu_1, \mu_2, \mu_3)$ over $\{x_C\}_{C \in \mathcal{V}}$ with one constraint per $p \in M \cup W$:
1. **Three distinct partners** ($\pi_1(p), \pi_2(p), \pi_3(p)$ pairwise distinct):
   $$\mathrm{NAE}\big(x_{c_{12}(p)},\; x_{c_{23}(p)},\; x_{c_{31}(p)}\big)$$
   (meaning the three variables are not all equal, i.e., not $(+1, +1, +1)$ and not $(-1, -1, -1)$).
2. **Two equal, one distinct** ($\pi_i(p) = \pi_j(p) \neq \pi_k(p)$ for $\{i, j, k\} = \{1, 2, 3\}$):
   $$x_{c_{ik}(p)} \neq x_{c_{jk}(p)}, \qquad \text{i.e.,} \quad x_{c_{ik}(p)} = -x_{c_{jk}(p)}$$
   (using $x_{c_{ba}(p)} := x_{c_{ab}(p)}$ when $(a, b) \in \{(1,2), (2,3), (3,1)\}$).
3. **All three equal** ($\pi_1(p) = \pi_2(p) = \pi_3(p)$): no constraint.

**Lemma 1 (Exact Equivalence).** *$\mathcal{H} = \{\mu_1, \mu_2, \mu_3\}$ is rationalizable if and only if $\Phi(\mu_1, \mu_2, \mu_3)$ is satisfiable in $\{\pm 1\}^{\mathcal{V}}$.*

*Proof.*
$(\Rightarrow)$ Suppose $\mathcal{P}$ rationalizes $\mathcal{H}$. Fix $(i, j) \in \{(1, 2), (2, 3), (3, 1)\}$ and any non-trivial component $C \in \mathcal{V}_{ij}$. Let $m \in C \cap M$, $w = \mu_i(m)$, and $m' = \mu_j^{-1}(w) \neq m$ (so $\mu_j(m') = w$). Because $(m, w)$ cannot block $\mu_j$ (`m` has partner $\mu_j(m)$ and `w` has partner $m'$), we cannot have both $w >_m \mu_j(m)$ and $m >_w m'$. Likewise, because $(m', w)$ cannot block $\mu_i$ (`m'` has partner $\mu_i(m')$ and `w` has partner $m$), we cannot have both $w >_{m'} \mu_i(m')$ and $m' >_w m$. Since $\mathcal{P}$ is strict, exactly one of $m >_w m'$ or $m' >_w m$ holds:
- If $m' >_w m$ (i.e., $\mu_j^{-1}(w) >_w \mu_i^{-1}(w)$), then non-blocking of $(m', w)$ in $\mu_i$ forces $\mu_i(m') >_{m'} w = \mu_j(m')$.
- Symmetrically, if $m >_w m'$ (i.e., $\mu_i^{-1}(w) >_w \mu_j^{-1}(w)$), then non-blocking of $(m, w)$ in $\mu_j$ forces $\mu_j(m) >_m w = \mu_i(m)$.
Walking around the alternating cycle $C$ therefore forces either $x_C = +1$ ($\mu_i >_m \mu_j$ and $\mu_j^{-1} >_w \mu_i^{-1}$ for every $m \in C \cap M, w \in C \cap W$) or $x_C = -1$ ($\mu_j >_m \mu_i$ and $\mu_i^{-1} >_w \mu_j^{-1}$ for every $m \in C \cap M, w \in C \cap W$).

Now fix any person $p \in M \cup W$. Since $>_p$ is acyclic:
- If $\pi_1(p), \pi_2(p), \pi_3(p)$ are distinct, then for $p \in M$ the assignment $(+1, +1, +1)$ yields $\mu_1(p) >_p \mu_2(p) >_p \mu_3(p) >_p \mu_1(p)$ (a $3$-cycle) and $(-1, -1, -1)$ yields the reversed $3$-cycle; for $p \in W$, $(+1, +1, +1)$ yields $\mu_2^{-1}(p) >_p \mu_1^{-1}(p) >_p \mu_3^{-1}(p) >_p \mu_2^{-1}(p)$ (a $3$-cycle) and $(-1, -1, -1)$ yields the reversed $3$-cycle. Thus $\mathrm{NAE}(x_{c_{12}(p)}, x_{c_{23}(p)}, x_{c_{31}(p)})$ must hold.
- If $\pi_i(p) = \pi_j(p) \neq \pi_k(p)$, say $(i, j, k) = (2, 3, 1)$, then $x_{c_{12}(p)} = x_{c_{31}(p)}$ would yield both $\pi_1(p) >_p \pi_2(p)$ and $\pi_2(p) = \pi_3(p) >_p \pi_1(p)$ (or the reverse), a $2$-cycle in $>_p$. The other two cases $(1, 2, 3)$ and $(1, 3, 2)$ are identical. Thus $x_{c_{ik}(p)} \neq x_{c_{jk}(p)}$.

$(\Leftarrow)$ Conversely, suppose $x \in \{\pm 1\}^{\mathcal{V}}$ satisfies $\Phi(\mu_1, \mu_2, \mu_3)$. For each $p \in M \cup W$, orient pairs among the active set $A_p = \{\pi_1(p), \pi_2(p), \pi_3(p)\}$ according to $x$:
- If $|A_p| = 1$, there are no comparisons.
- If $|A_p| = 2$ (say $\pi_i(p) = \pi_j(p) \neq \pi_k(p)$), the constraint $x_{c_{ik}(p)} \neq x_{c_{jk}(p)}$ guarantees both pairs give the same orientation between $\pi_i(p)$ and $\pi_k(p)$, hence a strict order on $A_p$.
- If $|A_p| = 3$, the $\mathrm{NAE}$ constraint guarantees not all three directed edges on $A_p$ form a cyclic triangle, so the tournament on $A_p$ is acyclic.

Extend the resulting strict order on $A_p$ arbitrarily to a strict linear order $>_p$ on all $N$ opposite-side elements by placing every element of $A_p$ strictly above every element outside $A_p$. To check stability of $\mu_i$ ($i \in \{1, 2, 3\}$), consider any $(m, w)$ with $\mu_i(m) \neq w$:
- If $w \notin A_m$, then $\mu_i(m) >_m w$ (valid profile), so $(m, w)$ does not block $\mu_i$.
- If $w \in A_m$, then $w = \mu_j(m)$ for some $j \neq i$, so $m$ and $w$ lie in the same non-trivial component $C = c_{ij}(m) \in \mathcal{V}_{ij}$. By construction of $>_m$ and $>_w$, either $\mu_i(m) >_m \mu_j(m) = w$ (when $x_C$ orients $i$ over $j$) or $\mu_i^{-1}(w) >_w \mu_j^{-1}(w) = m$ (when $x_C$ orients $j$ over $i$). In either case $(m, w)$ is not a blocking pair for $\mu_i$. $\square$

---

## 3. Modular Port-Splicing Lemma

We keep $\mu_1 = \mathrm{id}$ on every gadget and composite instance.

**Definition (Valid Gadget and Ports).** A *valid $k$-port gadget* $G = (N_G, \mu_2, \mu_3; p_0, \dots, p_{k-1})$ consists of permutations $\mu_2, \mu_3 \in S_{N_G}$ (with $\mu_1 = \mathrm{id}$) and $k$ distinct men $p_0, \dots, p_{k-1} \in \{0, \dots, N_G-1\}$ (called *ports*) such that:
1. For every port $r \in \{0, \dots, k-1\}$, $\mu_2(p_r) = \mu_3(p_r) \neq p_r$;
2. The $(1,2)$-components $c_{12}(p_0), \dots, c_{12}(p_{k-1})$ are pairwise distinct, and the $(3,1)$-components $c_{31}(p_0), \dots, c_{31}(p_{k-1})$ are pairwise distinct.

The *port variable* of port $p_r$ is $x_{c_{12}(p_r)}$. Note that condition (1) automatically enforces $x_{c_{31}(p_r)} = -x_{c_{12}(p_r)}$ in $\Phi(G)$.

**Definition (Port Splicing).** Let $I = (N, \mathrm{id}, \mu_2, \mu_3)$ be any 3-matching instance with two *distinct* ports $p, q \in \{0, \dots, N-1\}$ satisfying:
- $\mu_2(p) = \mu_3(p) = w_p \neq p$ and $\mu_2(q) = \mu_3(q) = w_q \neq q$,
- $c_{12}(p) \neq c_{12}(q)$ and $c_{31}(p) \neq c_{31}(q)$ in $I$, and
- $w_q \neq p$ and $w_p \neq q$ (always automatic when $p, q$ originate from disjoint gadgets, since $\mu_1(p) = p$ lies in gadget 1 while $w_q$ lies in gadget 2).

The *splice* $I' = I / (p \leftrightarrow q)$ modifies $\mu_2$ and $\mu_3$ solely at $p$ and $q$ by setting:
$$\mu'_2(p) = \mu'_3(p) := w_q, \qquad \mu'_2(q) = \mu'_3(q) := w_p,$$
and $\mu'_2(m) = \mu_2(m)$, $\mu'_3(m) = \mu_3(m)$ for all $m \notin \{p, q\}$.

**Lemma 2 (Port-Splicing Lemma).** *Under the hypotheses above:*
1. *$\mu'_2, \mu'_3 \in S_N$ are bijections.*
2. *Every $(2,3)$-component $G_{23}$ is completely unchanged ($\mu'_2(m) = \mu'_3(m)$ still holds at $p$ and $q$, and $\mu'_2 = \mu_2, \mu'_3 = \mu_3$ elsewhere).*
3. *In $G'_{12}$ (resp. $G'_{31}$), the disjoint cycles $c_{12}(p)$ and $c_{12}(q)$ merge into a single cycle $c'_{12} = c_{12}(p) \cup c_{12}(q)$ (resp. $c_{31}(p)$ and $c_{31}(q)$ merge into a single cycle $c'_{31} = c_{31}(p) \cup c_{31}(q)$), and all other cycles in $G_{12}$ and $G_{31}$ are unchanged.*
4. *An assignment satisfies $\Phi(I')$ if and only if, after identifying $x_{c_{12}(p)} = x_{c_{12}(q)} = x_{c'_{12}}$ and $x_{c_{31}(p)} = x_{c_{31}(q)} = x_{c'_{31}}$, it satisfies $\Phi(I)$ together with $x_{c_{12}(p)} = x_{c_{12}(q)}$.*

*Proof.*
(1) $\mu'_2$ and $\mu'_3$ swap two distinct output values ($w_p \neq w_q$ since $\mu_2$ is a bijection and $p \neq q$).
(2) Immediate because $\mu'_2(p) = \mu'_3(p)$ and $\mu'_2(q) = \mu'_3(q)$, so $p$ and $q$ remain fixed points of $\mu_3'^{-1} \circ \mu'_2 = \mu_3^{-1} \circ \mu_2$.
(3) In the cycle decomposition of a permutation $\sigma \in S_N$ (here $\sigma = \mu_2$ for $G_{12}$ and $\sigma = \mu_3$ for $G_{31}$), swapping the images of two elements $p, q$ in distinct cycles $A = (p \to \sigma(p) \to \dots \to p)$ and $B = (q \to \sigma(q) \to \dots \to q)$ produces the single merged cycle $(p \to \sigma(q) \to \dots \to q \to \sigma(p) \to \dots \to p) = A \cup B$ while leaving all other cycles invariant.
(4) Check every constraint of $\Phi(I')$:
- For every $m \notin \{p, q\}$ and every $w \notin \{w_p, w_q\}$, the partners $(\pi_1, \pi_2, \pi_3)$ are identical in $I$ and $I'$, and their component indices change only by the identifications $c_{12}(p), c_{12}(q) \mapsto c'_{12}$ and $c_{31}(p), c_{31}(q) \mapsto c'_{31}$.
- At $p$, $\mu'_1(p) = p \neq w_q = \mu'_2(p) = \mu'_3(p)$ gives $x_{c'_{12}} \neq x_{c'_{31}}$; at $q$, $\mu'_1(q) = q \neq w_p = \mu'_2(q) = \mu'_3(q)$ gives the same constraint $x_{c'_{12}} \neq x_{c'_{31}}$.
- At $w_p$, $\pi'_1(w_p) = w_p$, while $\pi'_2(w_p) = \pi'_3(w_p) = q$. Since $w_p \neq q$ (by hypothesis), $w_p$ belongs to $c_{12}(p) \subseteq c'_{12}$ and $c_{31}(p) \subseteq c'_{31}$, giving $x_{c'_{12}} \neq x_{c'_{31}}$. Symmetrically, $w_q$ gives $x_{c'_{12}} \neq x_{c'_{31}}$.

Since $I$ already contained the constraints $x_{c_{12}(p)} \neq x_{c_{31}(p)}$ (at $p$ and $w_p$) and $x_{c_{12}(q)} \neq x_{c_{31}(q)}$ (at $q$ and $w_q$), the constraint $x_{c_{31}(p)} = x_{c_{31}(q)}$ is equivalent to $-x_{c_{12}(p)} = -x_{c_{12}(q)}$, hence redundant given $x_{c_{12}(p)} = x_{c_{12}(q)}$. Thus $\Phi(I')$ is satisfied iff $\Phi(I) \land (x_{c_{12}(p)} = x_{c_{12}(q)})$ is satisfied. $\square$

**Corollary (Safe Iterative Splicing).** *Start from any disjoint union of valid gadgets. Maintain the invariant that every currently unused port $r$ lies in a $(1,2)$-component $c_{12}(r)$ and a $(3,1)$-component $c_{31}(r)$ containing no other unused port (and $\mu_1(r) = r$ is disjoint from the $\mu_2$-images of all other gadgets). Splicing any two unused ports $p, q$ uses up both $p$ and $q$, leaves all remaining unused ports in their untouched private components, and enforces the exact equality $x_{\mathrm{port}(p)} = x_{\mathrm{port}(q)}$ with no side effects.*

---

## 4. Explicit Verification of the Three Constant-Size Gadgets

We specify three concrete gadgets (with $\mu_1 = \mathrm{id}$). For each gadget we list all cycles of $G_{12}, G_{23}, G_{31}$, derive every constraint of $\Phi(G)$, and prove its exact port relation.

### Gadget 1: Clause Gadget $G_{\mathrm{NAE}}$ ($N = 8$, ports $(0, 1, 2)$)

Define on $\{0, 1, \dots, 7\}$:
$$\mu_2 = [5, 3, 7, 4, 1, 6, 0, 2], \qquad \mu_3 = [5, 3, 7, 1, 0, 4, 2, 6].$$

- **Cycle decomposition:**
  - $G_{12}$: $a_0 = (0, 5, 6)$, $a_1 = (1, 3, 4)$, $a_2 = (2, 7)$. (Ports: $c_{12}(0)=a_0$, $c_{12}(1)=a_1$, $c_{12}(2)=a_2$, all distinct!)
  - $G_{23}$: fixed points $\{0\}, \{1\}, \{2\}$; single $5$-cycle $b_3 = (3, 5, 7, 6, 4)$ (since $\mu_2(3)=4=\mu_3(5)$, $\mu_2(5)=6=\mu_3(7)$, $\mu_2(7)=2=\mu_3(6)$, $\mu_2(6)=0=\mu_3(4)$, $\mu_2(4)=1=\mu_3(3)$).
  - $G_{31}$: $c_0 = (0, 5, 4)$, $c_1 = (1, 3)$, $c_2 = (2, 7, 6)$. (Ports: $c_{31}(0)=c_0$, $c_{31}(1)=c_1$, $c_{31}(2)=c_2$, all distinct!)
- **Ports:** $\mu_2(0)=\mu_3(0)=5 \neq 0$, $\mu_2(1)=\mu_3(1)=3 \neq 1$, $\mu_2(2)=\mu_3(2)=7 \neq 2$. So $G_{\mathrm{NAE}}$ is a valid $3$-port gadget.
- **Constraints of $\Phi(G_{\mathrm{NAE}})$:**
  - Men $0, 1, 2$ and Women $5, 3, 7$: $c_0 = -a_0$, $c_1 = -a_1$, $c_2 = -a_2$.
  - Substituting $c_i = -a_i$ into the remaining constraints:
    - Man $3$ $[3, 4, 1]$ and Woman $1$ $[1, 4, 3]$: $\mathrm{NAE}(a_1, b_3, -a_1)$ (tautology).
    - Man $5$ $[5, 6, 4]$ and Woman $0$ $[0, 6, 4]$: $\mathrm{NAE}(a_0, b_3, -a_0)$ (tautology).
    - Man $7$ $[7, 2, 6]$ and Woman $2$ $[2, 7, 6]$: $\mathrm{NAE}(a_2, b_3, -a_2)$ (tautology).
    - Man $4$ $[4, 1, 0]$ and Woman $4$ $[4, 3, 5]$: $\mathrm{NAE}(a_1, b_3, -a_0)$.
    - Man $6$ $[6, 0, 2]$ and Woman $6$ $[6, 5, 7]$: $\mathrm{NAE}(a_0, b_3, -a_2)$.
- **Exact relation on $(a_0, a_1, a_2)$:**
  - If $(-a_0, a_1, a_2) = (+1, +1, +1)$, i.e., $(a_0, a_1, a_2) = (-1, +1, +1)$, then $\mathrm{NAE}(+1, b_3, +1)$ forces $b_3 = -1$, while $\mathrm{NAE}(-1, b_3, -1)$ forces $b_3 = +1$: contradiction. Symmetrically, $(-a_0, a_1, a_2) = (-1, -1, -1)$ is impossible.
  - Conversely, whenever $\mathrm{NAE}(-a_0, a_1, a_2)$ holds, the pairs $(a_1, -a_0)$ and $(a_0, -a_2)$ cannot force opposite values on $b_3$ (for $(a_1, -a_0)$ and $(a_0, -a_2)$ to force $b_3 = -a_1$ and $b_3 = -a_0$ with $-a_1 \neq -a_0$, we would need $a_1 = -a_0$ and $a_0 = -a_2$, i.e., $-a_0 = a_1 = a_2$), so at least one choice $b_3 \in \{+1, -1\}$ satisfies both remaining clauses.
  Thus $\Phi(G_{\mathrm{NAE}})$ projects onto $(a_0, a_1, a_2)$ as **exact $\mathrm{NAE}(-a_0, a_1, a_2)$**.

### Gadget 2: Three-Port Equality Splitter $G_{\mathrm{SPLIT}}$ ($N = 9$, ports $(2, 5, 7)$)

Define on $\{0, 1, \dots, 8\}$:
$$\mu_2 = [1, 5, 8, 7, 3, 0, 6, 4, 2], \qquad \mu_3 = [3, 2, 8, 5, 6, 0, 7, 4, 1].$$

- **Cycle decomposition:**
  - $G_{12}$: $a_0 = (0, 1, 5)$, $a_1 = (2, 8)$, $a_2 = (3, 7, 4)$, fixed point $\{6\}$. (Ports $5, 2, 7$ lie in $a_0, a_1, a_2$, all distinct!)
  - $G_{23}$: fixed points $\{2\}, \{5\}, \{7\}$; single $6$-cycle $b_0 = (0, 8, 1, 3, 6, 4)$ (since $\mu_2(0)=1=\mu_3(8)$, $\mu_2(8)=2=\mu_3(1)$, $\mu_2(1)=5=\mu_3(3)$, $\mu_2(3)=7=\mu_3(6)$, $\mu_2(6)=6=\mu_3(4)$, $\mu_2(4)=3=\mu_3(0)$).
  - $G_{31}$: $c_0 = (0, 3, 5)$, $c_1 = (1, 2, 8)$, $c_2 = (4, 6, 7)$. (Ports $5, 2, 7$ lie in $c_0, c_1, c_2$, all distinct!)
- **Ports:** $\mu_2(2)=\mu_3(2)=8 \neq 2$, $\mu_2(5)=\mu_3(5)=0 \neq 5$, $\mu_2(7)=\mu_3(7)=4 \neq 7$. Valid $3$-port gadget.
- **Constraints of $\Phi(G_{\mathrm{SPLIT}})$:**
  - Ports $5, 2, 7$ (and women $0, 8, 4$): $c_0 = -a_0$, $c_1 = -a_1$, $c_2 = -a_2$.
  - Man $6$ $[6, 6, 7]$ and Woman $6$ $[6, 6, 4]$: $b_0 \neq c_2 \implies b_0 = -c_2 = a_2$.
  - Substituting $b_0 = a_2$ and $c_i = -a_i$:
    - Man $0$ $[0, 1, 3]$ and Woman $5$ $[5, 1, 3]$: $\mathrm{NAE}(a_0, a_2, -a_0)$ (tautology).
    - Man $8$ $[8, 2, 1]$ and Woman $2$ $[2, 8, 1]$: $\mathrm{NAE}(a_1, a_2, -a_1)$ (tautology).
    - Man $4$ $[4, 3, 6]$ and Woman $7$ $[7, 3, 6]$: $\mathrm{NAE}(a_2, a_2, -a_2)$ (tautology).
    - Man $3$ $[3, 7, 5]$ and Woman $3$ $[3, 4, 0]$: $\mathrm{NAE}(a_2, a_2, -a_0) \iff a_0 = a_2$.
    - Man $1$ $[1, 5, 2]$ and Woman $1$ $[1, 0, 8]$: $\mathrm{NAE}(a_0, a_2, -a_1)$, which with $a_0 = a_2$ becomes $\mathrm{NAE}(a_2, a_2, -a_1) \iff a_1 = a_2$.
- **Exact relation on $(a_0, a_1, a_2)$:** $a_0 = a_1 = a_2$ (satisfied iff $(a_0, a_1, a_2) \in \{(+1,+1,+1), (-1,-1,-1)\}$).

### Gadget 3: Two-Port Inverter $G_{\mathrm{INV}}$ ($N = 7$, ports $(4, 5)$)

Define on $\{0, 1, \dots, 6\}$:
$$\mu_2 = [0, 5, 4, 6, 2, 3, 1], \qquad \mu_3 = [4, 0, 1, 5, 2, 3, 6].$$

- **Cycle decomposition:**
  - $G_{12}$: fixed point $\{0\}$, $a_1 = (1, 5, 3, 6)$, $a_2 = (2, 4)$. (Ports $4, 5$ lie in $a_2, a_1$, distinct!)
  - $G_{23}$: fixed points $\{4\}, \{5\}$, single $5$-cycle $b_0 = (0, 1, 3, 6, 2)$ (check: $\mu_2(0)=0=\mu_3(1)$, $\mu_2(1)=5=\mu_3(3)$, $\mu_2(3)=6=\mu_3(6)$, $\mu_2(6)=1=\mu_3(2)$, $\mu_2(2)=4=\mu_3(0)$!).
  - $G_{31}$: $c_0 = (0, 4, 2, 1)$, $c_1 = (3, 5)$, fixed point $\{6\}$. (Ports $4, 5$ lie in $c_0, c_1$, distinct!)
- **Ports:** $\mu_2(4)=\mu_3(4)=2 \neq 4$, $\mu_2(5)=\mu_3(5)=3 \neq 5$. Valid $2$-port gadget.
- **Constraints of $\Phi(G_{\mathrm{INV}})$:**
  - Ports $4, 5$ (and women $2, 3$): $c_0 = -a_2$, $c_1 = -a_1$.
  - Man $0$ $[0, 0, 4]$ and Woman $0$ $[0, 0, 1]$: $b_0 \neq c_0 \implies b_0 = -c_0 = a_2$.
  - Man $6$ $[6, 1, 6]$ and Woman $6$ $[6, 3, 6]$: $a_1 \neq b_0 \implies a_1 = -b_0 = -a_2$.
  - Substituting $b_0 = a_2$, $c_0 = -a_2$, $a_1 = -a_2$, $c_1 = a_2$ into the remaining $\mathrm{NAE}$ constraints:
    - Man $1$ $[1, 5, 0]$ and Woman $1$ $[1, 6, 2]$: $\mathrm{NAE}(-a_2, a_2, -a_2)$ (tautology).
    - Man $2$ $[2, 4, 1]$ and Woman $4$ $[4, 2, 0]$: $\mathrm{NAE}(a_2, a_2, -a_2)$ (tautology).
    - Man $3$ $[3, 6, 5]$ and Woman $5$ $[5, 1, 3]$: $\mathrm{NAE}(-a_2, a_2, a_2)$ (tautology).
- **Exact relation on $(a_2, a_1)$:** $a_1 = -a_2$ (satisfied iff $(a_2, a_1) \in \{(+1,-1), (-1,+1)\}$).

---

## 5. Polynomial-Time Reduction from `NAE-3SAT`

`NAE-3SAT` (given $n$ Boolean variables $v_1, \dots, v_n$ and $m$ clauses $C_1, \dots, C_m$ where each $C_j = (\ell_{j,0}, \ell_{j,1}, \ell_{j,2})$ has $3$ literals over $\{v_1, \dots, v_n\}$, decide whether there exists an assignment $v \in \{\pm 1\}^n$ such that $\mathrm{NAE}(\ell_{j,0}, \ell_{j,1}, \ell_{j,2})$ holds for every $j \in \{1, \dots, m\}$) is $\mathbf{NP}$-complete (Schaefer 1978).

Given a `NAE-3SAT` instance $\Psi = (n, m, \{C_j\}_{j=1}^m)$:
1. Let $d_i$ be the total number of literal occurrences of variable $v_i$ across all clauses (ignoring unused variables with $d_i = 0$).
2. **Variable hubs:** For each $i$ with $d_i \ge 1$:
   - If $d_i \le 3$, instantiate $1$ copy of $G_{\mathrm{SPLIT}}$ (`3` ports; designate $d_i$ ports for occurrences and leave $3 - d_i$ unused, which impose no extra constraint since all $3$ ports of $G_{\mathrm{SPLIT}}$ share a single Boolean value).
   - If $d_i \ge 4$, chain $d_i - 2$ copies of $G_{\mathrm{SPLIT}}$ by $d_i - 3$ splices (joining the first port of each new copy to the last port of the previous copy). By Lemma 2 and Section 4, this yields $3(d_i - 2) - 2(d_i - 3) = d_i$ unused ports constrained to a common Boolean value $x_i \in \{\pm 1\}$.
3. **Clause gadgets:** For each clause $C_j = (\ell_{j,0}, \ell_{j,1}, \ell_{j,2})$ where $\ell_{j,r} = s_{j,r} v_{i(j,r)}$ ($s_{j,r} \in \{+1, -1\}$):
   - Instantiate one copy of $G_{\mathrm{NAE}}$ with native ports $(p_0, p_1, p_2)$ encoding $\mathrm{NAE}(-y_0, y_1, y_2)$.
   - For $r = 0$, attach one copy of $G_{\mathrm{INV}}$ to $p_0$ iff $s_{j,0} = +1$; for $r \in \{1, 2\}$, attach one copy of $G_{\mathrm{INV}}$ to $p_r$ iff $s_{j,r} = -1$. Let the resulting three free ports be $(q_{j,0}, q_{j,1}, q_{j,2})$. By Lemma 2 and Section 4, $\Phi$ on this clause sub-assembly holds iff $\mathrm{NAE}(s_{j,0} x'_{j,0},\; s_{j,1} x'_{j,1},\; s_{j,2} x'_{j,2})$ where $x'_{j,r}$ is the port spin of $q_{j,r}$.
4. **Wiring:** For each $(j, r) \in \{1, \dots, m\} \times \{0, 1, 2\}$, splice $q_{j,r}$ to the next unused port of variable hub $v_{i(j,r)}$.

### Size, Polynomial Time, and Correctness

- **Complexity:** Total cardinality is
  $$N \le 9 \sum_{i=1}^n \max(1, d_i - 2) + (8 + 3 \cdot 7)\,m \le 9n + 56m = O(n + m),$$
  and the three bijections $(\mu_1, \mu_2, \mu_3)$ are constructed deterministically in $O(n + m)$ time.
- **Equivalence:** By the Corollary to Lemma 2, every splice connects two unused ports in disjoint private $(1,2)$- and $(3,1)$-components, enforcing exact equality of their port spins. Together with Lemma 1 and the exact port relations in Section 4, the resulting 3-matching instance $(\mu_1, \mu_2, \mu_3)$ is rationalizable if and only if there exists $v \in \{\pm 1\}^n$ satisfying $\mathrm{NAE}(s_{j,0} v_{i(j,0)}, s_{j,1} v_{i(j,1)}, s_{j,2} v_{i(j,2)})$ for all $j = 1, \dots, m$.

Together with Section 1 (`3-MATCHING-RATIONALIZATION` $\in \mathbf{NP}$), this proves that rationalizing three one-one matchings is $\mathbf{NP}$-complete. $\blacksquare$
