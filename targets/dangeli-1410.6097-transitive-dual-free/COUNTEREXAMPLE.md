# Counterexample: A 2-State, 2-Letter Transitive Automaton Semigroup Whose Dual Semigroup Is Not Free

## Answer

**No.** The answer to Open Problem 6 of D'Angeli and Rodaro (`arXiv:1410.6097v2`, Section 5, `L1041–1043`; *Journal of Algebra* **462**:115–136, 2016, `doi:10.1016/j.jalgebra.2016.05.015`) is **NO**.

## Explicit 2-State, 2-Letter Transducer $\mathcal{A}$

Let $Q = \{q_0, q_1\}$ and $A = \{0, 1\}$, and define the complete deterministic Mealy transducer $\mathcal{A} = (Q, A, \cdot, \circ)$ by the four transitions:
$$
q_0 \xrightarrow{0 \mid 1} q_0, \qquad
q_0 \xrightarrow{1 \mid 0} q_0, \qquad
q_1 \xrightarrow{0 \mid 0} q_0, \qquad
q_1 \xrightarrow{1 \mid 0} q_1.
$$
Note that $\mathcal{A}$ is **minimal** (since $q_0 \circ 0 = 1 \ne 0 = q_1 \circ 0$).

In terms of the action on $A^*$, for every $v \in A^*$:
- $q_0(0v) = 1\,q_0(v)$ and $q_0(1v) = 0\,q_0(v)$ (so $q_0$ is bitwise complementation $\overline{\,\cdot\,}$, hence $q_0^2 = \mathrm{id}_{A^*}$).
- $q_1(0v) = 0\,q_0(v)$ and $q_1(1v) = 0\,q_1(v)$.

## Proof 1: $\mathcal{S}(\mathcal{A})$ Is Spherically Transitive on $A^*$ (Hence Infinite and Topologically Transitive on $A^\omega$)

We prove that for every $n \ge 1$ and every pair $x, y \in A^n$, there exists a nonempty word $w \in Q^+$ such that $w(x) = y$ (under either left-to-right or right-to-left composition; below we write left-action composition $(uv)(x) = u(v(x))$ matching `L143`, and note that the proof uses only the palindromic word $q_1 q_0 q_1$).

Define the semigroup homomorphism $\varphi : Q^+ \to Q^+$ by
$$
\varphi(q_0) = q_1, \qquad \varphi(q_1) = q_1 q_0 q_1.
$$
**Claim:** For every $w \in Q^+$ and every $v \in A^*$, $\varphi(w)(0v) = 0\,w(v)$.

*Proof of Claim:* It suffices to check the generators $q_0, q_1$:
- $\varphi(q_0)(0v) = q_1(0v) = 0\,q_0(v)$.
- $\varphi(q_1)(0v) = q_1(q_0(q_1(0v))) = q_1(q_0(0\,q_0(v))) = q_1(1\,q_0^2(v)) = q_1(1v) = 0\,q_1(v)$.

By induction on $|w|$, for any $w = g w'$ with $g \in Q$ and $w' \in Q^*$, $\varphi(w)(0v) = \varphi(g)(\varphi(w')(0v)) = \varphi(g)(0\,w'(v)) = 0\,g(w'(v)) = 0\,w(v)$. $\square$

*(Remark: Under the reversed right-action convention $(u \cdot_R v)(x) = v(u(x))$, the same proof holds with the reversed word $w^R$, since $\varphi(q_1)$ is a palindrome and $\varphi(w^R)$ applies the exact same sequence of maps.)*

**Transitivity by induction on $n \ge 1$:**
- *Base case ($n = 1$):* For any $x, y \in \{0, 1\}$, if $x \ne y$ then $q_0(x) = y$; if $x = y$ then $q_0^2(x) = x$.
- *Inductive step ($n - 1 \to n$, $n \ge 2$):* Let $x, y \in A^n$. Since $q_1$ outputs $0$ on every first letter, we may write $q_1(x) = 0x'$ with $x' \in A^{n-1}$. Write $y = c y'$ with $c \in \{0, 1\}$ and $y' \in A^{n-1}$. Define $z' = y'$ if $c = 0$, and $z' = q_0(y')$ if $c = 1$. By the induction hypothesis on $A^{n-1}$, there exists $w \in Q^+$ such that $w(x') = z'$. By the Claim,
  $$(\varphi(w) q_1)(x) = \varphi(w)(0x') = 0\,w(x') = 0z'.$$
  - If $c = 0$, then $(\varphi(w) q_1)(x) = 0y' = y$.
  - If $c = 1$, then $(q_0 \varphi(w) q_1)(x) = q_0(0\,q_0(y')) = 1\,q_0^2(y') = 1y' = y$.

Thus $\mathcal{S}(\mathcal{A})$ acts transitively on $A^n$ for every $n \ge 1$ (every $x$ reaches every $y$), and in particular is infinite ($|\mathcal{S}(\mathcal{A})| \ge 2^n$ for all $n$) and topologically transitive on $A^\omega$ (for any two nonempty basic open cylinders $u A^\omega, v A^\omega$ with $|u|=|v|=n$, pick $s \in \mathcal{S}(\mathcal{A})$ with $s(u)=v$; then $s(uA^\omega) \subseteq vA^\omega$).

## Proof 2: The Dual Automaton Semigroup $\mathcal{S}(\partial\mathcal{A})$ Is Not Free

By definition (`L167`), the dual transducer $\partial\mathcal{A} = (A, Q, \circ, \cdot)$ has states $A = \{a_0, a_1\}$ (writing $a_0, a_1$ for $0, 1 \in A$ to avoid confusion with $Q$) and alphabet $Q = \{q_0, q_1\}$, with transitions $a \xrightarrow{p|q} b$ iff $p \xrightarrow{a|b} q$ in $\mathcal{A}$:
$$
a_0 \xrightarrow{q_0 \mid q_0} a_1, \qquad
a_1 \xrightarrow{q_0 \mid q_0} a_0, \qquad
a_0 \xrightarrow{q_1 \mid q_0} a_0, \qquad
a_1 \xrightarrow{q_1 \mid q_1} a_0.
$$

1. **The generators $a_0, a_1$ are distinct:** $a_0(q_1) = q_0 \ne q_1 = a_1(q_1)$.
2. **Commuting relation $a_0 a_1 = a_1 a_0$:** Under the product rule (`L142`: $(x, y) \xrightarrow{p|r} (x', y')$ iff $x \xrightarrow{p|s} x'$ and $y \xrightarrow{s|r} y'$), the transitions from $(a_0, a_1)$ and $(a_1, a_0)$ are:
   $$
   (a_0, a_1) \xrightarrow{q_0 \mid q_0} (a_1, a_0), \qquad
   (a_1, a_0) \xrightarrow{q_0 \mid q_0} (a_0, a_1),
   $$
   $$
   (a_0, a_1) \xrightarrow{q_1 \mid q_0} (a_0, a_0), \qquad
   (a_1, a_0) \xrightarrow{q_1 \mid q_0} (a_0, a_0).
   $$
   Hence the symmetric relation $R = \{((a_0, a_1), (a_1, a_0)),\, ((a_1, a_0), (a_0, a_1))\} \cup \Delta_{A^2}$ is a deterministic transducer bisimulation (identical output on every input letter $q_0, q_1$, and transitions map $R$ into $R$). Therefore, by induction on $|u|$, $(a_0 a_1)(u) = (a_1 a_0)(u)$ for every $u \in Q^*$. (Because the relation $a_0 a_1 = a_1 a_0$ is symmetric under word reversal, it holds identically under both left-to-right and right-to-left composition conventions.)
3. **$\mathcal{S}(\partial\mathcal{A})$ is not isomorphic to a free semigroup of any rank:**
   - Not rank $0$: $\mathcal{S}(\partial\mathcal{A})$ is nonempty.
   - Not rank $\ge 1$: In any free semigroup $X^+$ (whether $|X|=1$ or $|X|\ge 2$), two elements $u, v \in X^+$ commute ($uv = vu$) if and only if they are both positive powers of a common word $c \in X^+$ (by Levi's lemma / Lyndon–Schützenberger: $u = c^i, v = c^j$ with $i, j \ge 1$). Hence $a_0 a_1 = a_1 a_0$ implies there exist integers $i, j \ge 1$ such that $a_0^j = c^{ij} = a_1^i$.
   - **Check $a_0^j(q_1)$ vs $a_1^i(q_1)$ for all $i, j \ge 1$:**
     - From $a_0 \xrightarrow{q_1|q_0} a_0$ and $a_1 \xrightarrow{q_0|q_0} a_0$ and $a_0 \xrightarrow{q_0|q_0} a_1$, we have $a_0(q_1) = q_0$ and $a_0(q_0) = q_0$, so by induction $a_0^k(q_1) = q_0$ for **all** $k \ge 1$.
     - From $a_1 \xrightarrow{q_1|q_1} a_0$, we have $a_1(q_1) = q_1$, so by induction $a_1^k(q_1) = q_1$ for **all** $k \ge 1$.
     - Thus $a_0^j(q_1) = q_0 \ne q_1 = a_1^i(q_1)$ for **all** $i, j \ge 1$, contradicting $a_0^j = a_1^i$!

Therefore $\mathcal{S}(\partial\mathcal{A})$ is **not** isomorphic to any free semigroup (of any rank, and not free on its generating set $\{a_0, a_1\}$ either). $\blacksquare$

## Scope Note

Notice that $\mathcal{A}$ is a minimal complete deterministic Mealy transducer, with no reversibility, invertibility, or strong-connectedness restriction — matching Problem 6's exact statement (*"if an automaton semigroup is transitive is it always true that the semigroup defined by its dual is free?"*). If a reader additionally imposes reversibility (so $\partial\mathcal{A}$ is invertible, as in Corollary `\ref{cor: trans implies positive free}`) or strong connectedness of $\mathcal{A}_{\mathcal{I}}$, that restricted question remains open and is not claimed to be resolved here.
