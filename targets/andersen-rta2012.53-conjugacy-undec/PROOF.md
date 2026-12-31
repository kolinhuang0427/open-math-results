# Proof: Conjugacy over Full Term Spaces Is Undecidable (Andersen & Simonsen, RTA 2012, §7)

## Theorem

Fix the 9-symbol signature
$$
\Sigma = \{ F/4,\; B/4,\; F'/4,\; B'/4,\; g/1,\; s/1,\; z/0,\; e/0,\; i/3 \}.
$$
Let $S$ denote the leftmost-outermost rewrite strategy (Andersen & Simonsen, RTA 2012, Footnote 1, p. 58: minimal position length, breaking ties lexicographically). There is a computable reduction mapping each deterministic 2-counter Minsky machine $M$ to a pair of finite, left-linear, non-overlapping (orthogonal), non-collapsing TRSs $(R_M, R'_M)$ over $\Sigma$ such that the induced topological dynamical systems $(T^\infty(\Sigma, \emptyset), F_{S, R_M})$ and $(T^\infty(\Sigma, \emptyset), F_{S, R'_M})$ are topologically conjugate if and only if $M$ does **not** halt on initial configuration $(q_0, 0, 0)$.

Consequently, topological conjugacy of Take-A systems $(T^\infty(\Sigma, \emptyset), F_S)$ over the full space of finite and infinite ground terms is undecidable (whether $\Sigma$ and $S$ are fixed or part of the input).

*(This resolves the Take-A question stated in §7, printed p. 66 / PDF p. 14. It does not address Take B on $(H(T^\infty(\Sigma, \emptyset)), F_R)$.)*

---

## 1. Preliminaries

- For $j \in \mathbb{N}$, define the ground unary numeral $\bar{j} = s^j(z) \in T(\Sigma, \emptyset)$.
- The standard metric $d$ on $T^\infty(\Sigma, \emptyset)$ (p. 55) is $d(t, t) = 0$ and $d(t, t') = 2^{-|p|}$ for a position $p$ of minimal length with $\mathrm{root}(t|p) \neq \mathrm{root}(t'|p)$. Thus $d(t, t') < 2^{-D}$ iff $\mathrm{root}(t|p) = \mathrm{root}(t'|p)$ for all positions $p$ of length $\le D$ (where $p \in \mathrm{Pos}(t) \iff p \in \mathrm{Pos}(t')$).
- For any finite TRS $R$ over $\Sigma$, Corollary 4.4 (p. 58) guarantees that $(T^\infty(\Sigma, \emptyset), F_{S, R})$ is a topological dynamical system.
- Two dynamical systems $(X, f)$ and $(Y, g)$ are topologically conjugate (Def. 6.1, p. 62) if there exists a homeomorphism $h : X \to Y$ with $h \circ f = g \circ h$.

Let $M$ be a deterministic 2-counter Minsky machine with finite state set $Q = \{0, 1, \dots, m-1\}$, start state $q_0 = 0$, and unique halt state $q_H \in Q \setminus \{q_0\}$ having no outgoing transition. (Any machine with $q_H = q_0$ is trivial, or equivalently pad with a fresh start state $q_0$ executing a dummy transition; note in fact the proof below works verbatim even for $T = 0$.) Every $j \in Q \setminus \{q_H\}$ has exactly one instruction among:
- $\mathrm{inc}_1(j \to j')$: increment counter 1 and jump to $j'$,
- $\mathrm{inc}_2(j \to j')$: increment counter 2 and jump to $j'$,
- $\mathrm{jzdec}_1(j \to j_0, j_1)$: if counter 1 is $0$, jump to $j_0$; else decrement counter 1 and jump to $j_1$,
- $\mathrm{jzdec}_2(j \to j_0, j_1)$: if counter 2 is $0$, jump to $j_0$; else decrement counter 2 and jump to $j_1$.

*(Here $j_0 = j_1$ is permitted.)*

Configurations with computation history are encoded as 4-tuples $(\bar{j}, \bar{x}, \bar{y}, h)$ where $h$ is built from $e$ (empty history) and $i(\bar{j}, \bar{b}, h)$ with $b \in \{0, 1, 2\}$ ($0$ for $\mathrm{inc}_1/\mathrm{inc}_2$, $1$ for the zero branch of $\mathrm{jzdec}_1/\mathrm{jzdec}_2$, $2$ for the nonzero branch of $\mathrm{jzdec}_1/\mathrm{jzdec}_2$). Write $c_0 = (\bar{q_0}, z, z, e)$, and for $c = (\bar{j}, \bar{x}, \bar{y}, h)$ write $F(c), B(c), F'(c), B'(c)$ for $F(\bar{j}, \bar{x}, \bar{y}, h)$, etc.

---

## 2. Construction of $R_M$ and $R'_M$

Let $x, y, h$ be distinct variables. Both $R_M$ and $R'_M$ contain the following rule groups, each replicated for both the unprimed pair $(F, B)$ and the primed pair $(F', B')$:

1. **Forward rules (Group 1)**, for each $j \in Q \setminus \{q_H\}$:
   - $\mathrm{inc}_1(j \to j')$:
     $$F(\bar{j}, x, y, h) \to g(F(\bar{j'}, s(x), y, i(\bar{j}, \bar{0}, h)))$$
   - $\mathrm{inc}_2(j \to j')$:
     $$F(\bar{j}, x, y, h) \to g(F(\bar{j'}, x, s(y), i(\bar{j}, \bar{0}, h)))$$
   - $\mathrm{jzdec}_1(j \to j_0, j_1)$:
     $$F(\bar{j}, z, y, h) \to g(F(\bar{j_0}, z, y, i(\bar{j}, \bar{1}, h)))$$
     $$F(\bar{j}, s(x), y, h) \to g(F(\bar{j_1}, x, y, i(\bar{j}, \bar{2}, h)))$$
   - $\mathrm{jzdec}_2(j \to j_0, j_1)$:
     $$F(\bar{j}, x, z, h) \to g(F(\bar{j_0}, x, z, i(\bar{j}, \bar{1}, h)))$$
     $$F(\bar{j}, x, s(y), h) \to g(F(\bar{j_1}, x, y, i(\bar{j}, \bar{2}, h)))$$

2. **Halt-switch rule (Group 2)**:
   $$F(\bar{q_H}, x, y, h) \to B(\bar{q_H}, x, y, h)$$

3. **Backward rules (Group 3)**, inverting Group 1:
   - $\mathrm{inc}_1(j \to j')$:
     $$g(B(\bar{j'}, s(x), y, i(\bar{j}, \bar{0}, h))) \to B(\bar{j}, x, y, h)$$
   - $\mathrm{inc}_2(j \to j')$:
     $$g(B(\bar{j'}, x, s(y), i(\bar{j}, \bar{0}, h))) \to B(\bar{j}, x, y, h)$$
   - $\mathrm{jzdec}_1(j \to j_0, j_1)$:
     $$g(B(\bar{j_0}, z, y, i(\bar{j}, \bar{1}, h))) \to B(\bar{j}, z, y, h)$$
     $$g(B(\bar{j_1}, x, y, i(\bar{j}, \bar{2}, h))) \to B(\bar{j}, s(x), y, h)$$
   - $\mathrm{jzdec}_2(j \to j_0, j_1)$:
     $$g(B(\bar{j_0}, x, z, i(\bar{j}, \bar{1}, h))) \to B(\bar{j}, x, z, h)$$
     $$g(B(\bar{j_1}, x, y, i(\bar{j}, \bar{2}, h))) \to B(\bar{j}, x, s(y), h)$$

*(And exact primed copies of Groups 1–3 with $F', B'$ replacing $F, B$.)*

4. **Start-reset rules (Group 4)** — the **only** difference between $R_M$ and $R'_M$:
   - In $R_M$:
     $$B(\bar{q_0}, z, z, e) \to F(\bar{q_0}, z, z, e), \qquad B'(\bar{q_0}, z, z, e) \to F'(\bar{q_0}, z, z, e).$$
   - In $R'_M$:
     $$B(\bar{q_0}, z, z, e) \to F'(\bar{q_0}, z, z, e), \qquad B'(\bar{q_0}, z, z, e) \to F(\bar{q_0}, z, z, e).$$

### Lemma 1 (Syntactic properties & orthogonality)

Both $R_M$ and $R'_M$ are finite, valid, left-linear, non-collapsing, and non-overlapping (orthogonal) TRSs over $\Sigma$.

*Proof.* Finiteness, validity ($\ell \notin V$, $\mathrm{Var}(r) \subseteq \mathrm{Var}(\ell)$), left-linearity (each variable in $\{x, y, h\}$ occurs at most once on every LHS), and non-collapsingness (every RHS has root in $\{F, B, F', B', g\}$) are immediate by inspection.

For non-overlappingness, consider any two distinct rule occurrences:
- **Root overlaps:** Rules in Groups 1 and 2 have root $F$ (or $F'$), indexed by distinct unary numerals $\bar{j} = s^j(z)$ (which are pairwise non-unifiable because $s$ and $z$ clash); within a single `jzdec1` (resp. `jzdec2`) state, the two rules clash on $z$ vs $s(x)$ at argument 2 (resp. $z$ vs $s(y)$ at argument 3); $q_H$ has no Group 1 rule. Rules in Group 4 have root $B$ (or $B'$) and are unique for each root. Rules in Group 3 have root $g$ and match $B$ (or $B'$) at position $1$ with 4th argument $i(\bar{j}, \bar{b}, h)$; distinct pairs $(j, b)$ are non-unifiable because $\bar{j}$ and $\bar{b}$ are distinct ground unary numerals (even if $j_0 = j_1$ in a `jzdec` instruction, $\bar{1}$ and $\bar{2}$ clash), and the copy $B$ vs $B'$ clashes at position $1$.
- **Strict-subposition overlaps:** The only non-variable symbols occurring at non-root positions of any LHS are $s, z, e, i$ (which never root any rule), together with $B$ (or $B'$) at position $1$ of a Group 3 LHS. That subterm has 4th argument rooted at $i$, whereas the sole $B$- (resp. $B'$-) rooted rule (Group 4) requires 4th argument $e$; $i$ and $e$ clash.

Thus there are no critical pairs and every term has at most one redex at any position, so the leftmost-outermost strategy $S$ is completely unique for both $R_M$ and $R'_M$. $\square$

---

## 3. Halting Case: Non-Conjugacy via Minimum Primitive Period

For any dynamical system $(X, f)$, define its minimum primitive period (of length $\ge 2$) by
$$
p_{\min}(X, f) = \min\bigl\{p \ge 2 : \exists t \in X,\; f^p(t) = t \land \forall 1 \le k < p,\; f^k(t) \neq t\bigr\}
$$
(with $\min \emptyset = \infty$). Since any conjugacy $h : (X, f) \to (Y, g)$ is a bijection satisfying $h \circ f^k = g^k \circ h$ for all $k \ge 1$, it preserves primitive periods exactly, so $p_{\min}(X, f) = p_{\min}(Y, g)$.

### Lemma 2 (Halting implies non-conjugacy)

Suppose $M$ halts on $(q_0, 0, 0)$ in $T \ge 0$ steps: let $c_0, c_1, \dots, c_T$ be the resulting history-augmented configurations (with state of $c_T$ equal to $q_H$, and states of $c_0, \dots, c_{T-1}$ all in $Q \setminus \{q_H\}$). Then
$$
p_{\min}\bigl(T^\infty(\Sigma, \emptyset), F_{S, R_M}\bigr) = 2T + 2 \qquad\text{and}\qquad p_{\min}\bigl(T^\infty(\Sigma, \emptyset), F_{S, R'_M}\bigr) = 4T + 4.
$$
In particular, since $2T + 2 \neq 4T + 4$, the two systems are not conjugate.

*Proof.* Define the finite sequences of ground terms
$$
O = \bigl(F(c_0),\; g(F(c_1)),\; \dots,\; g^T(F(c_T)),\; g^T(B(c_T)),\; \dots,\; g(B(c_1)),\; B(c_0)\bigr)
$$
(length $2T + 2$) and its primed copy $O'$ (replacing $F, B$ with $F', B'$). All $4T + 4$ terms in $O \cup O'$ are pairwise distinct: each term contains a unique symbol in $\{F, B, F', B'\}$, preceded by $a \in \{0, \dots, T\}$ copies of $g$, uniquely identifying the copy, the phase ($F$ vs $B$), and the index $a$.

Observe that **every term in $O \cup O'$ is finite and contains exactly one redex** in the entire term:
- $g^a(F(c_a))$ ($0 \le a < T$): arguments of $c_a$ contain only $s, z, e, i$; $g$ sits above $F$ (not $B$); state $j_a \neq q_H$. Hence the unique redex is Group 1 at position $1^a$, rewriting to $g^{a+1}(F(c_{a+1}))$.
- $g^T(F(c_T))$: state is $q_H$, so the unique redex is Group 2 at position $1^T$, rewriting to $g^T(B(c_T))$.
- $g^a(B(c_a))$ ($1 \le a \le T$): the 4th argument of $c_a$ is $i(\bar{j_{a-1}}, \bar{b_{a-1}}, h_{a-1})$, which excludes Group 4 and matches the unique Group 3 rule inverting step $a-1$ (since $(j_{a-1}, b_{a-1})$ uniquely determines the instruction and branch applied from $c_{a-1}$ to $c_a$). Hence the unique redex is Group 3 at position $1^{a-1}$, rewriting to $g^{a-1}(B(c_{a-1}))$.
- $B(c_0)$: the 4th argument is $e$, excluding Group 3, so the unique redex is Group 4 at position $\varepsilon$, rewriting to $F(c_0)$ in $R_M$ and to $F'(c_0)$ in $R'_M$.
- Symmetrically for $O'$.

*Upper bound.* Starting from $t_0 = F(c_0)$, iteration of $F_{S, R_M}$ cycles through $O$ with primitive period $2T + 2$, while iteration of $F_{S, R'_M}$ cycles through the concatenation $O \cdot O'$ with primitive period $4T + 4$. Thus $p_{\min}(R_M) \le 2T + 2$ and $p_{\min}(R'_M) \le 4T + 4$.

*Lower bound.* Let $R \in \{R_M, R'_M\}$ and let $t_0, t_1, \dots, t_{p-1} \in T^\infty(\Sigma, \emptyset)$ be any primitive periodic orbit of $F_{S, R}$ with $p \ge 2$ (indices taken modulo $p$, so $t_{k+p} = t_k$). Since $t_k \neq t_{k+1}$, each $t_k$ is non-normal, and $S$ contracts a unique redex at some position $\pi_k \in \mathrm{Pos}(t_k)$. Let $d = \min_{0 \le k < p} |\pi_k|$. By cyclic re-indexing, assume $|\pi_0| = d$ and write $\pi^* = \pi_0$.

Because every step contracts at depth $\ge d = |\pi^*|$, no step ever contracts at a strict prefix of $\pi^*$. Moreover, every rule is non-collapsing with RHS root in $\{F, B, F', B', g\}$, so $\pi^* \in \mathrm{Pos}(t_k)$ for all $k$. Write $u_k = t_k|\pi^*$. For each $k$, step $t_k \to t_{k+1}$ either:
- does not touch $\pi^*$ (acts at a position parallel to $\pi^*$), leaving $u_{k+1} = u_k$, or
- contracts a redex at or strictly below $\pi^*$, rewriting $u_k \to_R u_{k+1}$.

Define a rank on symbols: $\mathrm{rank}(F) = \mathrm{rank}(F') = 2$, $\mathrm{rank}(g) = 1$, $\mathrm{rank}(B) = \mathrm{rank}(B') = 0$. Checking root symbols of every rule:
- Group 1: $F \to g$ ($2 \to 1$) and $F' \to g$ ($2 \to 1$).
- Group 2: $F \to B$ ($2 \to 0$) and $F' \to B'$ ($2 \to 0$).
- Group 3: $g \to B$ ($1 \to 0$) and $g \to B'$ ($1 \to 0$).
- Group 4: $B, B' \to F, F'$ ($0 \to 2$).
- Steps strictly below $\pi^*$ leave $\mathrm{root}(u_k)$ (and its rank) unchanged.

At step $k = 0$, a redex is contracted at $\pi^*$, so $\mathrm{rank}(\mathrm{root}(u_k))$ changes at $k = 0$. Since $\mathrm{rank}(\mathrm{root}(u_p)) = \mathrm{rank}(\mathrm{root}(u_0))$, the rank must strictly increase at least once along the cycle. The only rules that increase rank are Group 4 rules. Hence there is some $k^* \in \{0, \dots, p-1\}$ such that step $t_{k^*} \to t_{k^*+1}$ applies Group 4 at $\pi^*$.

Without loss of generality (otherwise exchange primed and unprimed symbols), $u_{k^*} = B(c_0)$ and $u_{k^*+1} = F(c_0)$ (in $R_M$) or $u_{k^*+1} = F'(c_0)$ (in $R'_M$). Consider the cyclic sequence of $p$ steps starting at $t_{k^*+1}$ and ending at $t_{k^*+1+p} = t_{k^*+1}$, whose penultimate term is $t_{k^*+p} = t_{k^*}$ with $u_{k^*} = B(c_0)$. By induction along these steps, each $u_k$ stays in the deterministic cycle $C$ — namely $O$ (size $2T+2$) for $R_M$, or $O \cdot O'$ (size $4T+4$) for $R'_M$ — because every term in $C$ has a **unique** redex, so each step touching $\pi^*$ advances $u_k$ by exactly $+1$ along $C$, while steps parallel to $\pi^*$ leave $u_k$ unchanged. Since $u_{k^*+1}$ must advance along $C$ to reach its predecessor $u_{k^*} = B(c_0)$ and then take the final Group 4 step back to $u_{k^*+1}$, at least $|C|$ steps occur in the cycle. Hence $p \ge 2T + 2$ for $R_M$ and $p \ge 4T + 4$ for $R'_M$. $\square$

---

## 4. Non-Halting Case: Conjugacy via an Explicit Homeomorphism

Now suppose $M$ does **not** halt on $(q_0, 0, 0)$. Let $c_0, c_1, c_2, \dots$ be the infinite sequence of history-augmented configurations starting at $c_0 = (\bar{q_0}, z, z, e)$. Because $M$ never halts, the state $j_k$ of $c_k$ satisfies $j_k \neq q_H$ for all $k \ge 0$. Moreover, the history stack $h_k$ has exactly $k$ nested occurrences of $i$, so the configurations $c_k$ ($k \ge 0$) are pairwise distinct (even if $M$ revisits the same `(state, x, y)` triple).

### Definition of $h : T^\infty(\Sigma, \emptyset) \to T^\infty(\Sigma, \emptyset)$

Every term $t \in T^\infty(\Sigma, \emptyset)$ decomposes uniquely either as $t = g^\omega$ or as $t = g^r(u)$ where $r \in \mathbb{N}$ is the length of its **maximal** leading $g$-run and $\mathrm{root}(u) \neq g$. Define $h$ coinductively by:
$$
h(g^\omega) = g^\omega,
$$
and for $t = g^r(u)$ with $r \in \mathbb{N}$ and $\mathrm{root}(u) = f \neq g$:
- if $u = F(c_k)$ for some $k$ with $0 \le k \le r$, then $h(t) = g^r(F'(c_k))$;
- if $u = F'(c_k)$ for some $k$ with $0 \le k \le r$, then $h(t) = g^r(F(c_k))$;
- otherwise, if $u = f(u_1, \dots, u_a)$, then $h(t) = g^r\bigl(f(h(u_1), \dots, h(u_a))\bigr)$.

*(Notice that the condition $0 \le k \le r$ makes the swap test depend only on finitely many finite terms $c_0, \dots, c_r$!)*

### Lemma 3 (Well-definedness, uniform continuity, and homeomorphism)

For every integer $D \ge 0$, define
$$
H_D = \max_{0 \le k \le D} \mathrm{height}(F(c_k)), \qquad M_D = D + H_D.
$$
*(Here $\mathrm{height}(a) = 0$ for nullary $a$, and $\mathrm{height}(f(u_1,\dots,u_a)) = 1 + \max_i \mathrm{height}(u_i)$; so $H_0 = 1$ and $H_D$ is non-decreasing in $D$.)*

Then $h$ is well-defined on $T^\infty(\Sigma, \emptyset)$, satisfies $d(t, t') < 2^{-M_D} \implies d(h(t), h(t')) < 2^{-D}$ for all $D \ge 0$ and $t, t' \in T^\infty(\Sigma, \emptyset)$ (hence is uniformly continuous), and satisfies $h \circ h = \mathrm{id}$ (hence is a homeomorphism).

*Proof.* We show by strong induction on $D \ge 0$ that the truncation of $h(t)$ at all positions of length $\le D$ is uniquely determined by the root symbols of $t$ at all positions of length $\le M_D$:
- **Case 1:** $t$ begins with at least $D + 1$ copies of $g$ (i.e., $\mathrm{root}(t|1^q) = g$ for all $0 \le q \le D$; this needs depth $D \le M_D$). By definition, $h(t)$ also begins with at least $D + 1$ copies of $g$ (whether $t = g^\omega$ or $t = g^r(u)$ with $r > D$), so every position of $h(t)$ of length $\le D$ is $1^q$ ($0 \le q \le D$) labeled $g$.
- **Case 2:** $t = g^r(u)$ with $0 \le r \le D$ and $\mathrm{root}(u) = f \neq g$. To test whether $u \in \{F(c_k), F'(c_k) : 0 \le k \le r\}$, since every $F(c_k)$ and $F'(c_k)$ is a finite ground term of height $\le H_r \le H_D$ whose leaves are nullary symbols $z, e$, the root symbols of $u$ at depths $\le H_D$ completely decide equality (no extra subterms can occur below a nullary leaf). Thus the root symbols of $t$ at depths $\le r + H_D \le D + H_D = M_D$ uniquely determine which branch applies.
  - If $u = F(c_k)$ or $F'(c_k)$ with $k \le r$, then $h(t) = g^r(F'(c_k))$ or $g^r(F(c_k))$ is completely determined at all depths.
  - Otherwise, $h(t) = g^r(f(h(u_1), \dots, h(u_a)))$. All positions of length $\le r$ are fixed to $g$ (for $1^q$, $q < r$) and $f$ (for $1^r$). If $r = D$, no deeper position is needed. If $r < D$, set $D' = D - r - 1 \in \{0, \dots, D-1\}$; positions of length $\le D$ in $h(t)$ below $1^r i$ correspond to positions of length $\le D'$ in $h(u_i)$. By the induction hypothesis, these are determined by root symbols of $u_i$ at depth $\le M_{D'}$, which lie at depth at most
    $$
    r + 1 + M_{D'} = r + 1 + (D - r - 1) + H_{D - r - 1} = D + H_{D - r - 1} \le D + H_D = M_D
    $$
    in $t$, because $H$ is non-decreasing.

This simultaneously establishes coinductive well-definedness (productivity: the depth-$D$ prefix stabilizes for all $D$) and uniform continuity with modulus $M_D$.

Finally, $h(h(t)) = t$ holds coinductively (i.e., at every depth $D$ by the same induction on $D$): $h(h(g^\omega)) = g^\omega$; for $t = g^r(F(c_k))$ with $k \le r$, $h(h(t)) = h(g^r(F'(c_k))) = g^r(F(c_k)) = t$ (and symmetrically for $F'$); and in the residual case, $h(t) = g^r(f(h(u_1),\dots,h(u_a)))$ preserves the maximal $g$-run length $r$ (since $f \neq g$) and cannot enter the swap case (if $f \in \{F, F'\}$ and $h(u_i)$ matched the $i$-th argument of $c_k$, since $c_k$'s arguments contain only $s, z, e, i$ and $h$ fixes every term built solely from $s, z, e, i$ and changes no root symbol of non-$\{F, F'\}$ terms, we would already have had $u = F(c_k)$ or $F'(c_k)$). Thus $h$ is a continuous involution, hence a homeomorphism $T^\infty(\Sigma, \emptyset) \to T^\infty(\Sigma, \emptyset)$. $\square$

### Lemma 4 (Equivariance: $h \circ F_{S, R_M} = F_{S, R'_M} \circ h$)

For every $t \in T^\infty(\Sigma, \emptyset)$, $h(F_{S, R_M}(t)) = F_{S, R'_M}(h(t))$.

*Proof.* First, observe how $h$ alters node labels: at every position $p \in \mathrm{Pos}(t)$, $h(t)|p$ has the exact same root symbol as $t|p$, **except** at positions $p$ where $t|p$ is $F(c_k)$ or $F'(c_k)$ sitting at the bottom of a maximal $g$-run of length $r \ge k$ (either $p = 1^r$ or $p = q \cdot i \cdot 1^r$ with $\mathrm{root}(t|q) \neq g$), in which case $F$ and $F'$ are swapped while all four arguments (built solely from $s, z, e, i$) remain identical.

We check that **$t$ has a redex at position $p$ (in $R_M$) iff $h(t)$ has a redex at position $p$ (in $R'_M$)**:
- Both $R_M$ and $R'_M$ have identical rule LHSs (only the RHS of Group 4 differs).
- Swapping $F(c_k) \leftrightarrow F'(c_k)$ at $p$ preserves redexness at $p$: since $M$ does not halt, $j_k \neq q_H$, so both $F(c_k)$ and $F'(c_k)$ match the exact same Group 1 instruction (on opposite copies).
- Swapping $F(c_k) \leftrightarrow F'(c_k)$ at $p$ cannot affect redexness at any strict ancestor $q \prec p$: Group 3 rules rooted at $g$ check only for child root $B$ or $B'$ (never $F, F'$); rules rooted at $F, F', B, B'$ pattern-match only on $s, z, e, i$ (never $F, F', g$); and $s, i$ root no rules.
- No other root symbol changes anywhere in $t$.

Consequently, $t \in \mathrm{NF}(R_M) \iff h(t) \in \mathrm{NF}(R'_M)$, and when $t$ is non-normal, the leftmost-outermost strategy $S$ selects the **exact same position $p$** in both $t$ (under $R_M$) and $h(t)$ (under $R'_M$).

If $t$ is a normal form, both sides equal $h(t)$. Otherwise, let $p$ be the unique position selected by $S$ in both $t$ and $h(t)$, and consider the maximal $g$-run immediately above $p$ (so $p = p_0 \cdot 1^r$, where either $p_0 = \varepsilon$ or the last symbol of $p_0$ leads from a parent symbol $\neq g$, and $r \ge 0$). Note that no rewrite rule creates a `g` above its own RHS root except Group 1 (which outputs `g(F(...))` or `g(F'(...))`), and no rule changes any non-`g` symbol above $p$ (if $p_0 \neq \varepsilon$, the parent of $p_0$ is untouched).

Check all four rule groups at $p$:

1. **Group 1 at $p$** (root $F$ or $F'$; wlog $F$):
   Let $t|p_0 = g^r(F(\bar{j}, u_x, u_y, u_h))$ and $t'|p_0 = g^{r+1}(F(\bar{j'}, u'_x, u'_y, i(\bar{j}, \bar{b}, u_h)))$ where $t' = F_{S, R_M}(t)$.
   - *Subcase 1a:* $F(\bar{j}, u_x, u_y, u_h) = F(c_k)$ for some $k \ge 0$. Then $F(\bar{j'}, u'_x, u'_y, i(\bar{j}, \bar{b}, u_h)) = F(c_{k+1})$. Since $r \ge k \iff r + 1 \ge k + 1$:
     - If $r \ge k$: $h(t|p_0) = g^r(F'(c_k))$, stepping under $R'_M$ to $g^{r+1}(F'(c_{k+1})) = h(g^{r+1}(F(c_{k+1}))) = h(t'|p_0)$.
     - If $r < k$: $h(t|p_0) = g^r(F(c_k))$, stepping under $R'_M$ to $g^{r+1}(F(c_{k+1})) = h(g^{r+1}(F(c_{k+1}))) = h(t'|p_0)$.
     Note that $p_0$ is the root of a maximal $g$-run in both $t$ and $t'$, and every position strictly outside $p_0$ evolves identically under $h$ (since $t'|p_0$ preserves the root symbol `g` if $r \ge 1$ and changes `F` to `g` if $r = 0$, which cannot turn any ancestor into a swap-case $F(c_\ell)$ because $c_\ell$ contains no `g`, `F`, or `F'`).
   - *Subcase 1b:* $F(\bar{j}, u_x, u_y, u_h) \neq F(c_k)$ for all $k \ge 0$. Claim: $F(\bar{j'}, u'_x, u'_y, i(\bar{j}, \bar{b}, u_h)) \neq F(c_\ell)$ for all $\ell \ge 0$ as well! Indeed, $\ell = 0$ is impossible because the 4th argument of $c_0$ is $e \neq i(\dots)$. If $\ell = k + 1 \ge 1$, then $i(\bar{j}, \bar{b}, u_h) = h_{k+1} = i(\bar{j_k}, \bar{b_k}, h_k)$ forces $j = j_k$, $b = b_k$, and $u_h = h_k$; since $(j_k, b_k)$ uniquely determines the Group 1 rule applied, comparing the remaining arguments gives $u_x = \bar{x_k}$ and $u_y = \bar{y_k}$ (for `inc1`: $s(u_x) = \bar{x_{k+1}} = s(\bar{x_k})$ implies $u_x = \bar{x_k}$; for `jzdec1` with $b_k = 1$: $u_x = z = \bar{x_k}$; for `jzdec1` with $b_k = 2$: $u_x = s(v)$ with $v = \bar{x_{k+1}}$ implies $u_x = s(\bar{x_{k+1}}) = \bar{x_k}$; symmetrically for `inc2`, `jzdec2`). Thus $F(\bar{j}, u_x, u_y, u_h) = F(c_k)$, contradiction!
     Hence neither $t|p_0$ nor $t'|p_0$ triggers a top-level swap under $h$. Both $h(t)$ and $h(t')$ simply map the arguments $u_x, u_y, u_h$ pointwise by $h$ (note: any subterm of $u_x, u_y, u_h$ is separated from $p_0$ by at least one non-`g` symbol — $F$, $s$, or $i$ — so its maximal leading $g$-run length is completely unchanged when copied from $u_x$ to $s(u_x)$ or $u_x$, from $s(v)$ to $v$, or from $u_h$ to $i(\bar{j}, \bar{b}, u_h)$!). Thus $h(t') = F_{S, R'_M}(h(t))$.

2. **Group 2 at $p$** (root $F$ or $F'$ with state $q_H$; wlog $F$):
   Since $M$ never halts, $j_k \neq q_H$ for all $k$, so $F(\bar{q_H}, u_x, u_y, u_h)$ is never $F(c_k)$. The RHS has root $B$, which also never triggers a swap. All arguments $u_x, u_y, u_h$ stay directly under non-`g` symbols ($F$ vs $B$), preserving all inner maximal $g$-run lengths. Thus $h(t') = F_{S, R'_M}(h(t))$.

3. **Group 3 at $p$** (root `g`, child `B` or `B'` with 4th argument `i(...)`; wlog `B`):
   Neither `g(B(...))` nor `B(...)` triggers a swap (their non-`g` root is $B$, not $F/F'$). Moreover, in every Group 3 rule, any variable $v \in \{x, y, h\}$ moves from directly below a non-`g` symbol ($B$, $s$, or $i$) to directly below a non-`g` symbol ($B$ or $s$), preserving the exact maximal leading $g$-run length of every subterm inside $u_x, u_y, u_h$. No ancestor becomes a swap-case $F(c_\ell)$ because $B$ is not built from $s, z, e, i$. Thus $h(t') = F_{S, R'_M}(h(t))$.

4. **Group 4 at $p$** (root `B` or `B'` on $c_0$; wlog `B`):
   Let $t|p_0 = g^r(B(c_0))$ with $r \ge 0$ (where $p_0$ starts a maximal $g$-run). Since $B(c_0)$ has root $B$, $h(t|p_0) = g^r(B(c_0))$.
   - Under $R_M$: $t'|p_0 = g^r(F(c_0))$. Because $r \ge 0 = k$ for $k = 0$, $h(t'|p_0) = g^r(F'(c_0))$.
   - Under $R'_M$: $F_{S, R'_M}(h(t))$ rewrites $g^r(B(c_0))$ to $g^r(F'(c_0))$.
   All positions strictly outside $p_0$ are unaffected (no ancestor can match $F(c_\ell)$ since $t|p_0$ contains $B/F$, not $s, z, e, i$). Symmetrically for $B'(c_0)$: $h(g^r(F'(c_0))) = g^r(F(c_0)) = F_{S, R'_M}(g^r(B'(c_0)))$.

In every case, $h(F_{S, R_M}(t)) = F_{S, R'_M}(h(t))$. $\square$

---

## 5. Conclusion

By Lemmas 1–4, $(T^\infty(\Sigma, \emptyset), F_{S, R_M})$ is conjugate to $(T^\infty(\Sigma, \emptyset), F_{S, R'_M})$ if and only if $M$ does not halt on $(q_0, 0, 0)$. Since the halting problem for deterministic 2-counter Minsky machines on $(q_0, 0, 0)$ is undecidable, topological conjugacy of Take-A rewriting dynamical systems over the full space $T^\infty(\Sigma, \emptyset)$ is undecidable — even over a fixed 9-symbol signature, restricted to finite orthogonal non-collapsing TRSs, and under the canonical leftmost-outermost strategy. $\blacksquare$
