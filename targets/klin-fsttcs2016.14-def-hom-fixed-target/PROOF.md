# Proof: Definable Homomorphism Is Undecidable for a Fixed Target Structure over a Finite Signature

## Theorem 1
Let $\mathbb{A}$ be the pure set (a countably infinite set of atoms equipped with equality only). There exists a fixed finite relational signature $\Sigma$ (18 relation symbols, maximum arity $6$) and a fixed $\emptyset$-definable $\Sigma$-structure $\mathcal{B}$ over $\mathbb{A}$ such that the problem:

> **Input:** a $\emptyset$-definable $\Sigma$-structure $\mathcal{A}$ over $\mathbb{A}$ (or, more generally, any definable $\Sigma$-structure $\mathcal{A}$ over $\mathbb{A}$),  
> **Decide:** does there exist a definable homomorphism $h : \mathcal{A} \to \mathcal{B}$?

is **undecidable** (in fact, **$\Sigma^0_1$-complete**).

This settles the open problem stated in Klin, Lasota, Ochremiak, and Toruńczyk (*FSTTCS 2016*, *LIPIcs* **65**, §3.2, p. 14:9) in the negative.

---

## 1. Preliminaries

We follow §2 of Klin–Lasota–Ochremiak–Toruńczyk verbatim:
- Ordered pairs are encoded as Kuratowski pairs $(x, y) := \{\{x, y\}, \{x\}\}$, and $r$-tuples ($r \ge 3$) are right-associated as $(x_1, x_2, \dots, x_r) := (x_1, (x_2, \dots, x_r))$.
- Finite natural numbers $0, 1, 2, \dots$ are encoded as von Neumann ordinals $0 := \emptyset$, $n+1 := n \cup \{n\}$. These are hereditarily finite sets, hence $\emptyset$-definable, and disjoint from the set of atoms $\mathbb{A}$ (urelements).
- Every bijection (permutation) $\pi : \mathbb{A} \to \mathbb{A}$ extends canonically to sets with atoms via $\pi(X) := \{\pi(y) : y \in X\}$. In particular, $\pi$ fixes every hereditarily finite set pointwise and preserves pairing: $\pi((x_1, \dots, x_r)) = (\pi(x_1), \dots, \pi(x_r))$.
- **Invariance lemma.** If a set $X$ is $S$-definable for a finite set $S \subseteq \mathbb{A}$, then $\pi(X) = X$ for every bijection $\pi : \mathbb{A} \to \mathbb{A}$ that fixes $S$ pointwise. Consequently, if $h : X \to Y$ is an $S$-definable function (so its graph $\Gamma(h) \subseteq X \times Y$ is $S$-definable), then for every $u \in X$ and every bijection $\pi : \mathbb{A} \to \mathbb{A}$ fixing $S$ pointwise, we have $\pi(u) \in X$ and
  $$h(\pi(u)) = \pi(h(u)).$$

### 2-Counter Machines
A *(nondeterministic) 2-counter machine* is a tuple $M = (Q, q_0, q_h, \delta)$ where:
- $Q = \{0, 1, \dots, k-1\}$ is a finite set of states ($k \ge 1$), with initial state $q_0 \in Q$ and halting state $q_h \in Q$;
- $\delta$ is a finite set of transitions of the form $(q, \mathrm{op}, q')$ with $q \in Q \setminus \{q_h\}$, $q' \in Q$, and
  $$\mathrm{op} \in \{\mathrm{INC}_1, \mathrm{DEC}_1, \mathrm{ZERO}_1, \mathrm{INC}_2, \mathrm{DEC}_2, \mathrm{ZERO}_2\}.$$

A *configuration* is a triple $(q, c_1, c_2) \in Q \times \mathbb{N} \times \mathbb{N}$. A transition $t = (q, \mathrm{op}, q') \in \delta$ licenses the step $(q, c_1, c_2) \xrightarrow{t} (q', c_1', c_2')$ iff:
- for $\mathrm{op} = \mathrm{INC}_1$: $c_1' = c_1 + 1$ and $c_2' = c_2$;
- for $\mathrm{op} = \mathrm{DEC}_1$: $c_1 \ge 1$, $c_1' = c_1 - 1$, and $c_2' = c_2$;
- for $\mathrm{op} = \mathrm{ZERO}_1$: $c_1 = 0$, $c_1' = 0$, and $c_2' = c_2$;
- for $\mathrm{op} \in \{\mathrm{INC}_2, \mathrm{DEC}_2, \mathrm{ZERO}_2\}$: symmetrically on counter $2$ while leaving $c_1' = c_1$.

We say $M$ *halts* iff there exist $T \ge 0$, configurations $(q(0), c_1(0), c_2(0)), \dots, (q(T), c_1(T), c_2(T))$, and transitions $t_0, \dots, t_{T-1} \in \delta$ such that $(q(0), c_1(0), c_2(0)) = (q_0, 0, 0)$, $q(T) = q_h$, and $(q(s), c_1(s), c_2(s)) \xrightarrow{t_s} (q(s+1), c_1(s+1), c_2(s+1))$ for all $0 \le s < T$. (If $T = 0$, this simply requires $q_0 = q_h$.)

Halting from $(q_0, 0, 0)$ for deterministic 2-counter machines (a special case of the above) is $\Sigma^0_1$-complete (Minsky 1961). For each $q \in Q \setminus \{q_h\}$, fix an enumeration $\delta_q = (t_{q,0}, \dots, t_{q, d_q - 1})$ of the transitions in $\delta$ with source state $q$, where $d_q \ge 0$.

---

## 2. The Fixed Finite Signature $\Sigma$ and Target Structure $\mathcal{B}$

Let $\Sigma = \Sigma_1 \uplus \Sigma_2 \uplus \Sigma_3 \uplus \Sigma_4 \uplus \Sigma_5 \uplus \Sigma_6$ be the fixed 18-symbol finite signature:
- $\Sigma_1 = \{P_0, P_1, P_2, P_3, Z\}$ (arity $1$),
- $\Sigma_2 = \{D_1, D_2, E_2, E_3, I_2, I_3, M_2\}$ (arity $2$),
- $\Sigma_3 = \{M_3\}$ (arity $3$),
- $\Sigma_4 = \{S_3, C_{\mathrm{copy}}\}$ (arity $4$),
- $\Sigma_5 = \{C_{\mathrm{zero}}\}$ (arity $5$),
- $\Sigma_6 = \{C_{\mathrm{inc}}, C_{\mathrm{dec}}\}$ (arity $6$).

Define the four pairwise disjoint $\emptyset$-definable sets
$$\begin{aligned}
B_0 &= \{(0, a) : a \in \mathbb{A}\}, \\
B_1 &= \{(1, a, b) : a, b \in \mathbb{A}\}, \\
B_2 &= \{(2, a, c) : a, c \in \mathbb{A}\}, \\
B_3 &= \{(3, a, v) : a \in \mathbb{A},\; v \in \{0, 1\}\},
\end{aligned}$$
and set the universe of $\mathcal{B}$ to $B := B_0 \cup B_1 \cup B_2 \cup B_3$. (Pairwise disjointness holds because the tags $0, 1, 2, 3$ are distinct von Neumann ordinals.)

Define the interpretations of all 18 symbols in $\mathcal{B}$ as follows:
1. $P_i^{\mathcal{B}} := B_i$ for $i \in \{0, 1, 2, 3\}$.
2. $D_1^{\mathcal{B}} := \{((1, a, b), (1, a', b')) \in B_1^2 : a \neq a'\}$.
3. $D_2^{\mathcal{B}} := \{((1, a, b), (1, a', b')) \in B_1^2 : b \neq b'\}$.
4. $E_2^{\mathcal{B}} := \{((1, a, b), (2, a', c)) \in B_1 \times B_2 : a = a'\}$.
5. $E_3^{\mathcal{B}} := \{((1, a, b), (3, a', v)) \in B_1 \times B_3 : a = a'\}$.
6. $I_2^{\mathcal{B}} := \{((0, a_0), (2, a, c)) \in B_0 \times B_2 : a = a_0 \implies c = a_0\}$.
7. $I_3^{\mathcal{B}} := \{((0, a_0), (3, a, v)) \in B_0 \times B_3 : a = a_0 \implies v = 1\}$.
8. $Z^{\mathcal{B}} := \{(3, a, 0) : a \in \mathbb{A}\}$.
9. $M_2^{\mathcal{B}} := \{((3, a, v_1), (3, a', v_2)) \in B_3^2 : v_1 = 1 \implies v_2 = 1\}$.
10. $M_3^{\mathcal{B}} := \{((3, a, v_1), (3, a', v_2), (3, a'', v_3)) \in B_3^3 : v_1 = 1 \implies (v_2 = 1 \lor v_3 = 1)\}$.
11. $S_3^{\mathcal{B}} := \{((0, a_0), (1, a, b), (3, a', v_1), (3, b', v_2)) \in B_0 \times B_1 \times B_3^2 : (v_1 = 1 \land b = b') \implies (b \neq a_0 \land v_2 = 1)\}$.
12. $C_{\mathrm{inc}}^{\mathcal{B}} := \{((0, a_0), (1, a, b), (1, z_1, z_2), (2, a', c), (2, b', c'), (3, a'', v)) \in B_0 \times B_1^2 \times B_2^2 \times B_3 : (v = 1 \land c = z_1 \land b = b') \implies (z_2 \neq a_0 \land c' = z_2)\}$.
13. $C_{\mathrm{dec}}^{\mathcal{B}} := \{((0, a_0), (1, a, b), (1, z_1, z_2), (2, a', c), (2, b', c'), (3, a'', v)) \in B_0 \times B_1^2 \times B_2^2 \times B_3 : (v = 1 \land c = z_2 \land b = b') \implies (c \neq a_0 \land c' = z_1)\}$.
14. $C_{\mathrm{zero}}^{\mathcal{B}} := \{((0, a_0), (1, a, b), (2, a', c), (2, b', c'), (3, a'', v)) \in B_0 \times B_1 \times B_2^2 \times B_3 : (v = 1 \land b = b') \implies (c = a_0 \land c' = a_0)\}$.
15. $C_{\mathrm{copy}}^{\mathcal{B}} := \{((1, a, b), (2, a', c), (2, b', c'), (3, a'', v)) \in B_1 \times B_2^2 \times B_3 : (v = 1 \land b = b') \implies c' = c\}$.

Every set $B_i$ and every relation $R^{\mathcal{B}}$ is defined by finite unions of set-builder expressions over $\mathbb{A}$ using only equality and the hereditarily finite constants $0, 1, 2, 3$ (writing $p \implies q$ as $\neg p \lor q$). Thus $\mathcal{B}$ is a fixed $\emptyset$-definable $\Sigma$-structure, completely independent of $M$.

---

## 3. The Source Structure $\mathcal{A}_M$

Given a 2-counter machine $M = (Q, q_0, q_h, \delta)$, let the finite set of Boolean flag tags be
$$F_M := \{\mathrm{st}_q : q \in Q\} \;\uplus\; \{\mathrm{tr}_t : t \in \delta\} \;\uplus\; \{\mathrm{anyT}_{q, j} : q \in Q \setminus \{q_h\},\; 0 \le j \le d_q\}.$$
Fix an injective assignment $\mathrm{id} : F_M \to \mathbb{N}$ mapping each tag to a distinct von Neumann ordinal. Write
$$\star := (0, 0), \qquad \mathrm{clk}(x) := (1, x), \qquad \mathrm{cnt}_i(x) := (2, i, x), \qquad \mathrm{fl}_\tau(x) := (3, \mathrm{id}(\tau), x)$$
for $x \in \mathbb{A}$, $i \in \{1, 2\}$, and $\tau \in F_M$. Define the four pairwise disjoint $\emptyset$-definable sets
$$\begin{aligned}
A_0 &:= \{\star\}, \\
A_1 &:= \{\mathrm{clk}(x) : x \in \mathbb{A}\}, \\
A_2 &:= \{\mathrm{cnt}_i(x) : i \in \{1, 2\},\; x \in \mathbb{A}\}, \\
A_3 &:= \{\mathrm{fl}_\tau(x) : \tau \in F_M,\; x \in \mathbb{A}\},
\end{aligned}$$
and set $A_M := A_0 \cup A_1 \cup A_2 \cup A_3$. (Note that $A_0, A_1, A_2, A_3$ are pairwise disjoint via tags $0, 1, 2, 3$; within $A_2$ the index $i \in \{1, 2\}$ separates the two counters; within $A_3$ the ordinal $\mathrm{id}(\tau)$ separates all tags in $F_M$.)

Define the interpretations of all 18 symbols in $\mathcal{A}_M$:
1. $P_i^{\mathcal{A}_M} := A_i$ for $i \in \{0, 1, 2, 3\}$.
2. $D_1^{\mathcal{A}_M} = D_2^{\mathcal{A}_M} := \{(\mathrm{clk}(x), \mathrm{clk}(y)) : x, y \in \mathbb{A},\; x \neq y\}$.
3. $E_2^{\mathcal{A}_M} := \{(\mathrm{clk}(x), \mathrm{cnt}_i(x)) : i \in \{1, 2\},\; x \in \mathbb{A}\}$.
4. $E_3^{\mathcal{A}_M} := \{(\mathrm{clk}(x), \mathrm{fl}_\tau(x)) : \tau \in F_M,\; x \in \mathbb{A}\}$.
5. $I_2^{\mathcal{A}_M} := \{(\star, \mathrm{cnt}_i(x)) : i \in \{1, 2\},\; x \in \mathbb{A}\}$.
6. $I_3^{\mathcal{A}_M} := \{(\star, \mathrm{fl}_{\mathrm{st}_{q_0}}(x)) : x \in \mathbb{A}\}$.
7. $Z^{\mathcal{A}_M} := \bigcup_{q \in Q \setminus \{q_h\}} \{\mathrm{fl}_{\mathrm{anyT}_{q, 0}}(x) : x \in \mathbb{A}\}$.
8. $M_2^{\mathcal{A}_M} := \bigcup_{q \in Q \setminus \{q_h\}} \{(\mathrm{fl}_{\mathrm{st}_q}(x), \mathrm{fl}_{\mathrm{anyT}_{q, d_q}}(x)) : x \in \mathbb{A}\}$.
9. $M_3^{\mathcal{A}_M} := \bigcup_{q \in Q \setminus \{q_h\}} \bigcup_{j=0}^{d_q - 1} \{(\mathrm{fl}_{\mathrm{anyT}_{q, j+1}}(x), \mathrm{fl}_{\mathrm{anyT}_{q, j}}(x), \mathrm{fl}_{\mathrm{tr}_{t_{q, j}}}(x)) : x \in \mathbb{A}\}$.
10. $S_3^{\mathcal{A}_M} := \bigcup_{t = (q, \mathrm{op}, q') \in \delta} \{(\star, \mathrm{clk}(x), \mathrm{fl}_{\mathrm{tr}_t}(x), \mathrm{fl}_{\mathrm{st}_{q'}}(y)) : x, y \in \mathbb{A}\}$.
11. For $C_{\mathrm{inc}}, C_{\mathrm{dec}}, C_{\mathrm{zero}}, C_{\mathrm{copy}}$: for each transition $t = (q, \mathrm{op}, q') \in \delta$, let $i \in \{1, 2\}$ be the counter acted on by $\mathrm{op}$ and let $\bar{i} := 3 - i$ be the other counter:
    - If $\mathrm{op} = \mathrm{INC}_i$: include $\{(\star, \mathrm{clk}(x), \mathrm{clk}(u), \mathrm{cnt}_i(x), \mathrm{cnt}_i(y), \mathrm{fl}_{\mathrm{tr}_t}(x)) : x, y, u \in \mathbb{A}\}$ in $C_{\mathrm{inc}}^{\mathcal{A}_M}$.
    - If $\mathrm{op} = \mathrm{DEC}_i$: include $\{(\star, \mathrm{clk}(x), \mathrm{clk}(u), \mathrm{cnt}_i(x), \mathrm{cnt}_i(y), \mathrm{fl}_{\mathrm{tr}_t}(x)) : x, y, u \in \mathbb{A}\}$ in $C_{\mathrm{dec}}^{\mathcal{A}_M}$.
    - If $\mathrm{op} = \mathrm{ZERO}_i$: include $\{(\star, \mathrm{clk}(x), \mathrm{cnt}_i(x), \mathrm{cnt}_i(y), \mathrm{fl}_{\mathrm{tr}_t}(x)) : x, y \in \mathbb{A}\}$ in $C_{\mathrm{zero}}^{\mathcal{A}_M}$.
    - In all three cases, include $\{(\mathrm{clk}(x), \mathrm{cnt}_{\bar{i}}(x), \mathrm{cnt}_{\bar{i}}(y), \mathrm{fl}_{\mathrm{tr}_t}(x)) : x, y \in \mathbb{A}\}$ in $C_{\mathrm{copy}}^{\mathcal{A}_M}$.

Since $Q$, $\delta$, and $F_M$ are finite sets of hereditarily finite tags, every $A_i$ and every relation of $\mathcal{A}_M$ is a finite union of $\emptyset$-definable set-builder expressions (an empty union denotes $\emptyset$). Thus the map $M \mapsto \mathcal{A}_M$ is computable and outputs a $\emptyset$-definable $\Sigma$-structure over $\mathbb{A}$.

---

## 4. Correctness of the Reduction

**Claim.** *There exists a definable homomorphism $h : \mathcal{A}_M \to \mathcal{B}$ if and only if $M$ halts.*

### 4.1. Soundness ($\Rightarrow$)
Suppose $h : \mathcal{A}_M \to \mathcal{B}$ is an $S$-definable homomorphism for some finite set $S \subseteq \mathbb{A}$.

**Step 1 (Sort decomposition and atom binding).** Because $h$ preserves $P_0, P_1, P_2, P_3$, we have $h(A_i) \subseteq B_i$ for each $i \in \{0, 1, 2, 3\}$. Thus there exist an atom $a_0 \in \mathbb{A}$ and functions $f, g : \mathbb{A} \to \mathbb{A}$, $\gamma_1, \gamma_2 : \mathbb{A} \to \mathbb{A}$, and $\beta_\tau : \mathbb{A} \to \{0, 1\}$ (for $\tau \in F_M$) such that for all $x \in \mathbb{A}$, $i \in \{1, 2\}$, and $\tau \in F_M$:
- $h(\star) = (0, a_0)$,
- $h(\mathrm{clk}(x)) = (1, f(x), g(x))$,
- $h(\mathrm{cnt}_i(x)) = (2, f(x), \gamma_i(x))$ (first atom coordinate equals $f(x)$ because $h$ preserves $E_2$),
- $h(\mathrm{fl}_\tau(x)) = (3, f(x), \beta_\tau(x))$ (first atom coordinate equals $f(x)$ because $h$ preserves $E_3$).

By the invariance lemma, for every bijection $\pi : \mathbb{A} \to \mathbb{A}$ fixing $S$ pointwise and every $x \in \mathbb{A}$ (noting that $\pi$ fixes all hereditarily finite tags $0, 1, 2, 3, i, \mathrm{id}(\tau)$):
$$\pi(a_0) = a_0, \qquad f(\pi(x)) = \pi(f(x)), \qquad g(\pi(x)) = \pi(g(x)), \qquad \gamma_i(\pi(x)) = \pi(\gamma_i(x)).$$

**Step 2 ($a_0 \in S$, and $f, g, \sigma$ permute $S$ and fix $\mathbb{A} \setminus S$).**
- First, $a_0 \in S$: if $a_0 \notin S$, choose $w \in \mathbb{A} \setminus (S \cup \{a_0\})$ (possible since $\mathbb{A}$ is infinite and $S$ is finite) and let $\pi$ be the transposition swapping $a_0$ and $w$. Then $\pi$ fixes $S$ pointwise, so $a_0 = \pi(a_0) = w$, contradiction.
- Second, both $f : \mathbb{A} \to \mathbb{A}$ and $g : \mathbb{A} \to \mathbb{A}$ are injective, because $h$ preserves $D_1$ and $D_2$. Let $\phi \in \{f, g\}$. We show $\phi(x) = x$ for every $x \in \mathbb{A} \setminus S$:
  - If $\phi(x) \notin S \cup \{x\}$, pick $w \in \mathbb{A} \setminus (S \cup \{x, \phi(x)\})$ and let $\pi$ be the transposition $(\phi(x)\;w)$. Then $\pi$ fixes $S$ pointwise and fixes $x$, so $\phi(x) = \phi(\pi(x)) = \pi(\phi(x)) = w$, contradiction.
  - If $\phi(x) = s \in S$, pick $x' \in \mathbb{A} \setminus (S \cup \{x\})$ and let $\pi$ be the transposition $(x\;x')$. Then $\pi$ fixes $S$ pointwise and fixes $s$, so $\phi(x') = \phi(\pi(x)) = \pi(\phi(x)) = \pi(s) = s = \phi(x)$, contradicting injectivity of $\phi$.
  Hence $\phi(x) = x$ for all $x \in \mathbb{A} \setminus S$.
  Moreover, for every $s \in S$, we must have $\phi(s) \in S$: otherwise $y := \phi(s) \notin S$ satisfies $\phi(y) = y = \phi(s)$ with $y \neq s$, contradicting injectivity. Since $S$ is finite and $\phi|_S : S \to S$ is injective, $\phi|_S$ is a bijection on $S$. Therefore both $f$ and $g$ are bijections on $\mathbb{A}$ restricting to bijections on $S$ and fixing $\mathbb{A} \setminus S$ pointwise.
- Define $\sigma := g \circ f^{-1} : \mathbb{A} \to \mathbb{A}$. Then $\sigma$ is a bijection on $\mathbb{A}$ restricting to a bijection on $S$ and fixing $\mathbb{A} \setminus S$ pointwise. Since $S$ is finite and $a_0 \in S$, the $\sigma$-orbit of $a_0$ is a finite pure cycle: there is a unique integer $L \ge 1$ such that the atoms
  $$a_r := \sigma^r(a_0) \qquad (0 \le r < L)$$
  are pairwise distinct elements of $S$ and $\sigma(a_{L-1}) = a_0$ (i.e., $\sigma(a_r) = a_{(r+1)\bmod L}$ for all $0 \le r < L$).
- For each $0 \le r < L$, set $x_r := f^{-1}(a_r)$. Since $f|_S$ is a bijection on $S$ and $a_r \in S$, we have $x_r \in S$, $f(x_r) = a_r$, $g(x_r) = \sigma(f(x_r)) = a_{(r+1)\bmod L}$, and hence
  $$h(\mathrm{clk}(x_r)) = (1, a_r, a_{(r+1)\bmod L}).$$

**Step 3 (Extracting a halting run).** We prove by induction on $t \ge 0$ that $t < L$ and there exists a valid computation
$$(q(0), c_1(0), c_2(0)) \xrightarrow{t_0} (q(1), c_1(1), c_2(1)) \xrightarrow{t_1} \cdots \xrightarrow{t_{t-1}} (q(t), c_1(t), c_2(t))$$
of $M$ starting from $(q_0, 0, 0)$ such that:
1. $0 \le c_1(t), c_2(t) < L$,
2. $\beta_{\mathrm{st}_{q(t)}}(x_t) = 1$,
3. $\gamma_1(x_t) = a_{c_1(t)}$ and $\gamma_2(x_t) = a_{c_2(t)}$.

*Note:* If the inductive step produces a halting state $q(t) = q_h$, we terminate the induction and conclude that $M$ halts. Otherwise $q(t) \neq q_h$ and we prove the statement holds for $t + 1$ (including $t + 1 < L$). Because $L$ is finite, the induction cannot advance indefinitely and must reach some $T \in \{0, \dots, L-1\}$ with $q(T) = q_h$.

- **Base case ($t = 0$).** We have $0 < L$ since $L \ge 1$. Because $f(x_0) = a_0$:
  - $(\star, \mathrm{fl}_{\mathrm{st}_{q_0}}(x_0)) \in I_3^{\mathcal{A}_M}$ implies $((0, a_0), (3, a_0, \beta_{\mathrm{st}_{q_0}}(x_0))) \in I_3^{\mathcal{B}}$, so $\beta_{\mathrm{st}_{q_0}}(x_0) = 1$.
  - $(\star, \mathrm{cnt}_i(x_0)) \in I_2^{\mathcal{A}_M}$ implies $((0, a_0), (2, a_0, \gamma_i(x_0))) \in I_2^{\mathcal{B}}$, so $\gamma_i(x_0) = a_0$ for $i \in \{1, 2\}$.
  Setting $(q(0), c_1(0), c_2(0)) := (q_0, 0, 0)$ establishes all conditions.

- **Inductive step ($t \to t + 1$ when $q := q(t) \neq q_h$).**
  Since $q \in Q \setminus \{q_h\}$ and $\beta_{\mathrm{st}_q}(x_t) = 1$:
  - Preservation of $M_2$ on $(\mathrm{fl}_{\mathrm{st}_q}(x_t), \mathrm{fl}_{\mathrm{anyT}_{q, d_q}}(x_t))$ gives $\beta_{\mathrm{anyT}_{q, d_q}}(x_t) = 1$.
  - Preservation of $Z$ on $\mathrm{fl}_{\mathrm{anyT}_{q, 0}}(x_t)$ gives $\beta_{\mathrm{anyT}_{q, 0}}(x_t) = 0$.
  (In particular, $d_q \ge 1$, since $d_q = 0$ yields the contradiction $1 = 0$.) Let $j \in \{0, \dots, d_q - 1\}$ be the least index such that $\beta_{\mathrm{anyT}_{q, j+1}}(x_t) = 1$; then $\beta_{\mathrm{anyT}_{q, j}}(x_t) = 0$.
  - Preservation of $M_3$ on $(\mathrm{fl}_{\mathrm{anyT}_{q, j+1}}(x_t), \mathrm{fl}_{\mathrm{anyT}_{q, j}}(x_t), \mathrm{fl}_{\mathrm{tr}_{t^*}}(x_t))$, where $t^* := t_{q, j} = (q, \mathrm{op}, q') \in \delta_q$, forces $\beta_{\mathrm{tr}_{t^*}}(x_t) = 1$.

  Put $r := (t + 1) \bmod L \in \{0, \dots, L-1\}$, so $h(\mathrm{clk}(x_t)) = (1, a_t, a_r)$ and $f(x_r) = a_r$.
  - Preservation of $S_3$ on $(\star, \mathrm{clk}(x_t), \mathrm{fl}_{\mathrm{tr}_{t^*}}(x_t), \mathrm{fl}_{\mathrm{st}_{q'}}(x_r))$ gives
    $$((0, a_0), (1, a_t, a_r), (3, a_t, 1), (3, a_r, \beta_{\mathrm{st}_{q'}}(x_r))) \in S_3^{\mathcal{B}}.$$
    Since $v_1 = 1$ and $b = b' = a_r$, this forces $a_r \neq a_0$ and $\beta_{\mathrm{st}_{q'}}(x_r) = 1$.
    Since $a_0, \dots, a_{L-1}$ are pairwise distinct and $0 \le t < L$, $a_{(t+1)\bmod L} \neq a_0$ implies $t + 1 < L$ and $r = t + 1$. Set $q(t+1) := q'$ and $t_t := t^*$.

  Now let $i \in \{1, 2\}$ be the counter acted on by $\mathrm{op}$ and $\bar{i} := 3 - i$ the other counter.
  - For counter $\bar{i}$: preservation of $C_{\mathrm{copy}}$ on $(\mathrm{clk}(x_t), \mathrm{cnt}_{\bar{i}}(x_t), \mathrm{cnt}_{\bar{i}}(x_{t+1}), \mathrm{fl}_{\mathrm{tr}_{t^*}}(x_t))$ has $v = 1$ and $b = b' = a_{t+1}$, so $\gamma_{\bar{i}}(x_{t+1}) = \gamma_{\bar{i}}(x_t) = a_{c_{\bar{i}}(t)}$. Set $c_{\bar{i}}(t+1) := c_{\bar{i}}(t) \in \{0, \dots, L-1\}$.
  - For counter $i$: write $m := c_i(t) \in \{0, \dots, L-1\}$, so $\gamma_i(x_t) = a_m$.
    - **Case $\mathrm{op} = \mathrm{INC}_i$:** Let $m^+ := (m + 1) \bmod L$, so $h(\mathrm{clk}(x_m)) = (1, a_m, a_{m^+})$. Preservation of $C_{\mathrm{inc}}$ on $(\star, \mathrm{clk}(x_t), \mathrm{clk}(x_m), \mathrm{cnt}_i(x_t), \mathrm{cnt}_i(x_{t+1}), \mathrm{fl}_{\mathrm{tr}_{t^*}}(x_t))$ has $v = 1$, $c = z_1 = a_m$, and $b = b' = a_{t+1}$, so it forces $a_{m^+} \neq a_0$ and $\gamma_i(x_{t+1}) = a_{m^+}$. Since $0 \le m < L$ and $a_0, \dots, a_{L-1}$ are distinct, $a_{(m+1)\bmod L} \neq a_0$ implies $m + 1 < L$ and $m^+ = m + 1$. Set $c_i(t+1) := m + 1$.
    - **Case $\mathrm{op} = \mathrm{DEC}_i$:** Let $m^- := (m - 1) \bmod L \in \{0, \dots, L-1\}$, so $\sigma(a_{m^-}) = a_m$ and $h(\mathrm{clk}(x_{m^-})) = (1, a_{m^-}, a_m)$. Preservation of $C_{\mathrm{dec}}$ on $(\star, \mathrm{clk}(x_t), \mathrm{clk}(x_{m^-}), \mathrm{cnt}_i(x_t), \mathrm{cnt}_i(x_{t+1}), \mathrm{fl}_{\mathrm{tr}_{t^*}}(x_t))$ has $v = 1$, $c = z_2 = a_m$, and $b = b' = a_{t+1}$, so it forces $a_m \neq a_0$ and $\gamma_i(x_{t+1}) = a_{m^-}$. Since $a_0, \dots, a_{L-1}$ are distinct, $a_m \neq a_0$ implies $m \ge 1$, so $m^- = m - 1 \in \{0, \dots, L-1\}$. Set $c_i(t+1) := m - 1$.
    - **Case $\mathrm{op} = \mathrm{ZERO}_i$:** Preservation of $C_{\mathrm{zero}}$ on $(\star, \mathrm{clk}(x_t), \mathrm{cnt}_i(x_t), \mathrm{cnt}_i(x_{t+1}), \mathrm{fl}_{\mathrm{tr}_{t^*}}(x_t))$ has $v = 1$ and $b = b' = a_{t+1}$, so it forces $a_m = a_0$ and $\gamma_i(x_{t+1}) = a_0$. Since $a_0, \dots, a_{L-1}$ are distinct, $m = 0$. Set $c_i(t+1) := 0$.

  In all three cases, $(q(t), c_1(t), c_2(t)) \xrightarrow{t^*} (q(t+1), c_1(t+1), c_2(t+1))$ is a valid step of $M$, $0 \le c_1(t+1), c_2(t+1) < L$, and all inductive conditions hold at $t + 1 < L$.

This completes the induction, so $M$ halts.

---

### 4.2. Completeness ($\Leftarrow$)
Conversely, suppose $M$ halts via a valid run
$$(q(0), c_1(0), c_2(0)) \xrightarrow{t_0} (q(1), c_1(1), c_2(1)) \xrightarrow{t_1} \cdots \xrightarrow{t_{T-1}} (q(T), c_1(T), c_2(T))$$
with $T \ge 0$, $(q(0), c_1(0), c_2(0)) = (q_0, 0, 0)$, and $q(T) = q_h$. By induction on $s \in \{0, \dots, T\}$, since each step increases a counter by at most $1$ and $c_1(0) = c_2(0) = 0$, we have
$$0 \le c_1(s), c_2(s) \le s \le T \qquad \text{for all } 0 \le s \le T.$$
(If $T = 0$, then $q_0 = q_h$ and $c_1(0) = c_2(0) = 0$.) Also, for each $0 \le s < T$, since $t_s \in \delta$, its source state $q(s)$ lies in $Q \setminus \{q_h\}$, so $t_s = t_{q(s), j_s}$ for a unique index $j_s \in \{0, \dots, d_{q(s)} - 1\}$.

Set $L := T + 1 \ge 1$, and pick $L$ pairwise distinct atoms $S := \{a_0, a_1, \dots, a_T\} \subseteq \mathbb{A}$. Define:
- $\sigma : \mathbb{A} \to \mathbb{A}$ by $\sigma(a_s) := a_{(s+1)\bmod L}$ for $0 \le s \le T$, and $\sigma(x) := x$ for $x \in \mathbb{A} \setminus S$;
- $\gamma_i : \mathbb{A} \to \mathbb{A}$ ($i \in \{1, 2\}$) by $\gamma_i(a_s) := a_{c_i(s)}$ for $0 \le s \le T$, and $\gamma_i(x) := x$ for $x \in \mathbb{A} \setminus S$;
- $\beta_\tau : \mathbb{A} \to \{0, 1\}$ ($\tau \in F_M$) as follows:
  - for $x \in \mathbb{A} \setminus S$: $\beta_\tau(x) := 0$ for all $\tau \in F_M$;
  - for $x = a_s$ with $0 \le s < T$:
    - $\beta_{\mathrm{st}_{q(s)}}(a_s) := 1$,
    - $\beta_{\mathrm{tr}_{t_s}}(a_s) := 1$,
    - $\beta_{\mathrm{anyT}_{q(s), j}}(a_s) := 1$ for all $j_s < j \le d_{q(s)}$,
    - $\beta_\tau(a_s) := 0$ for all other $\tau \in F_M$;
  - for $x = a_T$: $\beta_{\mathrm{st}_{q_h}}(a_T) := 1$, and $\beta_\tau(a_T) := 0$ for all other $\tau \in F_M$.

Define $h : A_M \to B$ by:
$$h(\star) := (0, a_0), \qquad h(\mathrm{clk}(x)) := (1, x, \sigma(x)), \qquad h(\mathrm{cnt}_i(x)) := (2, x, \gamma_i(x)), \qquad h(\mathrm{fl}_\tau(x)) := (3, x, \beta_\tau(x)).$$

**$S$-definability.** Each of $\sigma, \gamma_1, \gamma_2, \beta_\tau$ differs from the identity (or the constant $0$) on at most the finite set $S = \{a_0, \dots, a_T\}$, where its value belongs to $S$ (or $\{0, 1\}$). Hence $\Gamma(h)$ is a finite union of $S$-definable set-builder expressions (one case per $a_s \in S$, plus one case with guard $\bigwedge_{s=0}^{T} x \neq a_s$). Thus $h$ is an $S$-definable function.

**Preservation of all 18 relations.**
1. $P_0, P_1, P_2, P_3$: immediate from the definition of $h$.
2. $D_1, D_2$: $\mathrm{id}_{\mathbb{A}}$ and $\sigma$ are both bijections on $\mathbb{A}$ ($\sigma$ cycles $a_0 \to a_1 \to \dots \to a_T \to a_0$ and fixes $\mathbb{A} \setminus S$), so $x \neq y$ implies $x \neq y$ and $\sigma(x) \neq \sigma(y)$.
3. $E_2, E_3$: the first atom coordinate of $h(\mathrm{clk}(x))$, $h(\mathrm{cnt}_i(x))$, and $h(\mathrm{fl}_\tau(x))$ is $x$ in all three cases.
4. $I_2$: if $x = a_0$, then $\gamma_i(a_0) = a_{c_i(0)} = a_0$ for $i \in \{1, 2\}$.
5. $I_3$: if $x = a_0$, then $\beta_{\mathrm{st}_{q_0}}(a_0) = \beta_{\mathrm{st}_{q(0)}}(a_0) = 1$ (both when $T > 0$ and when $T = 0$, since $q(0) = q_0 = q_h$ when $T = 0$).
6. $Z$: take any $q \in Q \setminus \{q_h\}$ and $x \in \mathbb{A}$. If $x \notin S$ or $x = a_T$ or $q \neq q(s)$, then $\beta_{\mathrm{anyT}_{q, 0}}(x) = 0$. If $x = a_s$ ($0 \le s < T$) and $q = q(s)$, since $j_s \ge 0$, the condition $j_s < 0$ is false, so $\beta_{\mathrm{anyT}_{q, 0}}(a_s) = 0$.
7. $M_2$: take any $q \in Q \setminus \{q_h\}$ and $x \in \mathbb{A}$ with $\beta_{\mathrm{st}_q}(x) = 1$. Since $q \neq q_h$, we cannot have $x \notin S$ or $x = a_T$; thus $x = a_s$ for some $0 \le s < T$ and $q = q(s)$. Since $j_s \le d_{q(s)} - 1 < d_{q(s)}$, we have $\beta_{\mathrm{anyT}_{q, d_q}}(a_s) = 1$.
8. $M_3$: take any $q \in Q \setminus \{q_h\}$, $0 \le j < d_q$, and $x \in \mathbb{A}$ with $\beta_{\mathrm{anyT}_{q, j+1}}(x) = 1$. Then $x = a_s$ for some $0 \le s < T$, $q = q(s)$, and $j_s < j + 1$. If $j_s < j$, then $\beta_{\mathrm{anyT}_{q, j}}(a_s) = 1$. If $j = j_s$, then $t_{q, j} = t_s$, so $\beta_{\mathrm{tr}_{t_{q, j}}}(a_s) = 1$.
9. $S_3$: take any $t = (q, \mathrm{op}, q') \in \delta$ and $x, y \in \mathbb{A}$ such that $\beta_{\mathrm{tr}_t}(x) = 1$ and $\sigma(x) = y$. Then $x = a_s$ for some $0 \le s < T$ and $t = t_s$ (so $q' = q(s+1)$), and $y = \sigma(a_s) = a_{s+1}$ (since $s + 1 \le T < L$). Because $1 \le s + 1 \le T$ and $a_0, \dots, a_T$ are pairwise distinct, $y = a_{s+1} \neq a_0$. Also $\beta_{\mathrm{st}_{q'}}(a_{s+1}) = \beta_{\mathrm{st}_{q(s+1)}}(a_{s+1}) = 1$ (holding both when $s + 1 < T$ and when $s + 1 = T$, since $q(T) = q_h$).
10. $C_{\mathrm{inc}}$: take any $t = (q, \mathrm{INC}_i, q') \in \delta$ and $x, y, u \in \mathbb{A}$ such that $\beta_{\mathrm{tr}_t}(x) = 1$, $\gamma_i(x) = u$, and $\sigma(x) = y$. Then $x = a_s$ ($0 \le s < T$), $t = t_s$, $y = a_{s+1}$, $u = \gamma_i(a_s) = a_{c_i(s)}$, and $c_i(s+1) = c_i(s) + 1$. Since $1 \le c_i(s+1) \le T < L$, we have $\sigma(u) = a_{c_i(s)+1} = a_{c_i(s+1)} \neq a_0$ and $\gamma_i(y) = \gamma_i(a_{s+1}) = a_{c_i(s+1)} = \sigma(u)$.
11. $C_{\mathrm{dec}}$: take any $t = (q, \mathrm{DEC}_i, q') \in \delta$ and $x, y, u \in \mathbb{A}$ such that $\beta_{\mathrm{tr}_t}(x) = 1$, $\gamma_i(x) = \sigma(u)$, and $\sigma(x) = y$. Then $x = a_s$ ($0 \le s < T$), $t = t_s$, $y = a_{s+1}$, $c_i(s) \ge 1$, and $c_i(s+1) = c_i(s) - 1$. Since $1 \le c_i(s) \le T < L$, we have $\gamma_i(x) = a_{c_i(s)} \neq a_0$ and $\sigma(a_{c_i(s)-1}) = a_{c_i(s)} = \gamma_i(x) = \sigma(u)$. Because $\sigma$ is a bijection on $\mathbb{A}$, $u = a_{c_i(s)-1} = a_{c_i(s+1)} = \gamma_i(a_{s+1}) = \gamma_i(y)$.
12. $C_{\mathrm{zero}}$: take any $t = (q, \mathrm{ZERO}_i, q') \in \delta$ and $x, y \in \mathbb{A}$ such that $\beta_{\mathrm{tr}_t}(x) = 1$ and $\sigma(x) = y$. Then $x = a_s$ ($0 \le s < T$), $t = t_s$, $y = a_{s+1}$, and $c_i(s) = c_i(s+1) = 0$. Hence $\gamma_i(x) = a_0$ and $\gamma_i(y) = a_0$.
13. $C_{\mathrm{copy}}$: take any $t = (q, \mathrm{op}, q') \in \delta$ (acting on $i$, leaving $\bar{i} = 3 - i$ unchanged) and $x, y \in \mathbb{A}$ such that $\beta_{\mathrm{tr}_t}(x) = 1$ and $\sigma(x) = y$. Then $x = a_s$ ($0 \le s < T$), $t = t_s$, $y = a_{s+1}$, and $c_{\bar{i}}(s+1) = c_{\bar{i}}(s)$. Hence $\gamma_{\bar{i}}(y) = a_{c_{\bar{i}}(s+1)} = a_{c_{\bar{i}}(s)} = \gamma_{\bar{i}}(x)$.

Therefore $h : \mathcal{A}_M \to \mathcal{B}$ is a definable homomorphism.

---

## 5. $\Sigma^0_1$-Completeness

- **$\Sigma^0_1$-hardness:** Immediate from the computable many-one reduction $M \mapsto \mathcal{A}_M$ and the Claim above, since halting of 2-counter machines from $(q_0, 0, 0)$ is $\Sigma^0_1$-hard (and $\mathcal{A}_M, \mathcal{B}$ are both $\emptyset$-definable, so hardness holds both for $\emptyset$-definable inputs and for general definable inputs).
- **$\Sigma^0_1$-membership:** Given any $S_A$-definable $\Sigma$-structure $\mathcal{A}$ over $\mathbb{A}$ (with $\mathcal{B}$ fixed and $\emptyset$-definable), if there exists an $S$-definable homomorphism $h : \mathcal{A} \to \mathcal{B}$ with $|S \setminus S_A| = n$, let $c_1, \dots, c_n$ be the first $n$ atoms in $\mathbb{A} \setminus S_A$ and choose a bijection $\pi : \mathbb{A} \to \mathbb{A}$ fixing $S_A$ pointwise and mapping $S \setminus S_A$ onto $\{c_1, \dots, c_n\}$. By invariance of $\mathcal{A}$ and $\mathcal{B}$, $\pi(\Gamma(h))$ is the graph of an $(S_A \cup \{c_1, \dots, c_n\})$-definable homomorphism $\mathcal{A} \to \mathcal{B}$. Hence one semi-decides existence by looping over $n = 0, 1, 2, \dots$ and running the decision procedure of Lemma 10 / Theorem 8 (Klin–Lasota–Ochremiak–Toruńczyk, §3.1, p. 14:7) for homomorphisms definable with parameters in $S_A \cup \{c_1, \dots, c_n\}$. $\blacksquare$
