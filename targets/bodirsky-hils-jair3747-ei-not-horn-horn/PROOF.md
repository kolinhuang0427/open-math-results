# Proof: Example 13 Is Preserved by $e$ and $i$ Yet Not Equivalent to Any Horn-Horn Formula

We follow the exact definitions and notation of Bodirsky and Hils (*JAIR* **45**, 2012, pp. 736–742).

## 1. Definitions (pp. 736–739)

Let $\mathfrak{S} = (\mathcal{P}(\mathbb{N}); c, \sqcap, \sqcup, \mathbf{0}, \mathbf{1})$ be the Boolean algebra of all subsets of $\mathbb{N}$ (with $\bar{x} = c(x) = \mathbb{N} \setminus x$, $\sqcap = \cap$, $\sqcup = \cup$, $\mathbf{0} = \emptyset$, $\mathbf{1} = \mathbb{N}$).

- Every term $t$ over $\{\sqcap, \sqcup, c, \mathbf{0}, \mathbf{1}\}$ is written in *inner CNF*, $t = \prod_{j=1}^n \bigsqcup_{l=1}^{n_j} l_{jl}$, where each inner literal $l_{jl}$ is a variable $w$ (positive) or a complemented variable $\bar{w}$ (negative) (with empty conjunction $= \mathbf{1}$ and empty disjunction $= \mathbf{0}$; we also allow constants $\mathbf{0}, \mathbf{1}$ explicitly below).
- Every quantifier-free formula $\psi$ over $\{\sqcap, \sqcup, c, \mathbf{0}, \mathbf{1}\}$ is written in *outer CNF*, $\psi = \bigwedge_{j=1}^m \bigvee_{l=1}^{m_j} L_{jl}$, where each outer literal $L_{jl}$ is either $t = \mathbf{1}$ (positive) or $t \neq \mathbf{1}$ (negative). (Note that any equality $t_1 = t_2$ is equivalent to $(t_1 \sqcup \overline{t_2} = \mathbf{1}) \land (\overline{t_1} \sqcup t_2 = \mathbf{1})$, and any disequality $t_1 \neq t_2$ to $(t_1 \sqcup \overline{t_2}) \sqcap (\overline{t_1} \sqcup t_2) \neq \mathbf{1}$, so this form loses no generality.)
- **Definition 3 (p. 737).** A quantifier-free formula is *Horn-Horn* if:
  1. every outer clause is *outer Horn* (contains at most one positive outer literal), and
  2. every inner clause of every positive outer literal is *inner Horn* (contains at most one positive inner literal).
- **Definition 5 (p. 738).**
  - $i : \mathcal{P}(\mathbb{N})^2 \to \mathcal{P}(\mathbb{N})$ is given by $i(S_1, S_2) = \{2a \mid a \in S_1\} \cup \{2a + 1 \mid a \in S_2\}$.
  - $\mathrm{Fin}^*$ is the set of finite non-empty subsets of $\mathbb{N}$, $F(S) = \{S_0 \subseteq S \mid S_0 \in \mathrm{Fin}^*\}$, $G : \mathbb{N} \to \mathrm{Fin}^*$ is a bijection, and $e(S) = \{G^{-1}(T) \mid T \in F(S)\}$.

Consider the formula of Example 13 (p. 742):
$$\phi(x, y, u, v) \equiv \bigl((x \sqcup y \neq \mathbf{1}) \lor (u \sqcup v = \mathbf{1})\bigr) \land (\bar{x} \sqcup y \neq \mathbf{1}) \land (x \sqcup \bar{y} \neq \mathbf{1}).$$
Let $R \subseteq \mathcal{P}(\mathbb{N})^4$ be the relation defined by $\phi$ over $\mathfrak{S}$.

---

## 2. Theorem

**Theorem.** *The relation $R$ defined by $\phi(x, y, u, v)$ over $\mathfrak{S}$ is preserved by both $e$ and $i$, and there is no Horn-Horn formula equivalent to $\phi$ over $\mathfrak{S}$. In particular, there exist quantifier-free definable relations over $\mathfrak{S}$ preserved by $e$ and $i$ that are not Horn-Horn.*

### Proof

#### Part A: $R$ is preserved by $i$ and by $e$

1. *Preservation by $i$:* Every outer clause of $\phi$ contains at most one positive outer literal (only $u \sqcup v = \mathbf{1}$ in the first clause; none in the second and third). Hence $\phi$ is outer Horn, so $R$ is preserved by $i$ by Proposition 9 (p. 740). *(Directly: if $s_1, s_2 \in R$, then since $i$ is an isomorphism $\mathfrak{S}^2 \to \mathfrak{S}$, the tuple $w = i(s_1, s_2)$ satisfies $\bar{x} \sqcup y \neq \mathbf{1}$ and $x \sqcup \bar{y} \neq \mathbf{1}$ because $s_1$ does, and satisfies $x \sqcup y \neq \mathbf{1}$ if either $s_1$ or $s_2$ does, or $u \sqcup v = \mathbf{1}$ if both $s_1$ and $s_2$ do.)*

2. *Preservation by $e$:* Let $(S_x, S_y, S_u, S_v) \in R$.
   - Since $\overline{S_x} \sqcup S_y \neq \mathbf{1}$, there exists $a \in \mathbb{N}$ with $a \notin \overline{S_x} \cup S_y$, i.e., $a \in S_x \setminus S_y$. In particular $S_x \sqcap S_y \neq S_x$.
   - Since $S_x \sqcup \overline{S_y} \neq \mathbf{1}$, there exists $b \in \mathbb{N}$ with $b \in S_y \setminus S_x$. In particular $S_x \sqcap S_y \neq S_y$.
   - By Proposition 8 (p. 739), $e$ is injective and strongly preserves $\sqcap$. Hence $e(S_x) \sqcap e(S_y) = e(S_x \sqcap S_y) \neq e(S_x)$ and $e(S_x) \sqcap e(S_y) \neq e(S_y)$, so $e(S_x) \not\subseteq e(S_y)$ and $e(S_y) \not\subseteq e(S_x)$. Equivalently, $\overline{e(S_x)} \sqcup e(S_y) \neq \mathbf{1}$ and $e(S_x) \sqcup \overline{e(S_y)} \neq \mathbf{1}$, so the second and third outer clauses of $\phi$ hold on $(e(S_x), e(S_y), e(S_u), e(S_v))$.
   - Finally, the finite non-empty set $\{a, b\} \in \mathrm{Fin}^*$ satisfies $\{a, b\} \notin F(S_x)$ (as $b \notin S_x$) and $\{a, b\} \notin F(S_y)$ (as $a \notin S_y$). Thus $G^{-1}(\{a, b\}) \notin e(S_x) \cup e(S_y)$, so $e(S_x) \sqcup e(S_y) \neq \mathbf{1}$, satisfying the first outer clause of $\phi$.
   Hence $(e(S_x), e(S_y), e(S_u), e(S_v)) \in R$.

#### Part B: No Horn-Horn formula is equivalent to $\phi$ over $\mathfrak{S}$

Partition $\mathbb{N}$ into four infinite (in particular, non-empty) pairwise disjoint sets:
$$P_r = \{4m + (r - 1) \mid m \in \mathbb{N}\} \qquad (r \in \{1, 2, 3, 4\}),$$
and define a second partition of $\mathbb{N}$ into three infinite pairwise disjoint sets:
$$Q_r = \{3m + (r - 2) \mid m \in \mathbb{N}\} \qquad (r \in \{2, 3, 4\}).$$
*(Here $\mathbb{N} = \{0, 1, 2, \dots\}$; if $\mathbb{N} = \{1, 2, \dots\}$, shift every element by $+1$.)*

Define two assignments $s^*, s' : \{x, y, u, v\} \to \mathcal{P}(\mathbb{N})$ by:
$$\begin{aligned}
s^*(x) &= P_4, & s^*(y) &= P_1 \cup P_2 \cup P_3, & s^*(u) &= P_3, & s^*(v) &= P_2 \cup P_4, \\
s'(x) &= Q_4, & s'(y) &= Q_2 \cup Q_3, & s'(u) &= Q_3, & s'(v) &= Q_2 \cup Q_4.
\end{aligned}$$

**Step 1: $s^* \notin R$ and $s' \in R$.**
- For $s^*$: we have $s^*(x) \sqcup s^*(y) = P_1 \cup P_2 \cup P_3 \cup P_4 = \mathbb{N} = \mathbf{1}$, while $s^*(u) \sqcup s^*(v) = P_2 \cup P_3 \cup P_4 = \mathbb{N} \setminus P_1 \neq \mathbf{1}$ (as $0 \in P_1$). Thus the first outer clause $(x \sqcup y \neq \mathbf{1}) \lor (u \sqcup v = \mathbf{1})$ fails on $s^*$, so $s^* \notin R$.
- For $s'$: we have
  - $s'(u) \sqcup s'(v) = Q_2 \cup Q_3 \cup Q_4 = \mathbb{N} = \mathbf{1}$ (first outer clause holds);
  - $\overline{s'(x)} \sqcup s'(y) = (Q_2 \cup Q_3) \cup (Q_2 \cup Q_3) = \mathbb{N} \setminus Q_4 \neq \mathbf{1}$ as $2 \in Q_4$ (second outer clause holds);
  - $s'(x) \sqcup \overline{s'(y)} = Q_4 \cup Q_4 = Q_4 \neq \mathbf{1}$ as $0 \in Q_2$ (third outer clause holds).
  Thus $s' \in R$.

**Step 2: Homomorphism property.**
Define $f : \mathbb{N} \to \mathbb{N} \setminus P_1$ by $f(3m + r - 2) = 4m + r - 1$ for every $m \in \mathbb{N}$ and $r \in \{2, 3, 4\}$. Then $f$ is a bijection with $f(Q_r) = P_r$ (so $f^{-1}(P_r) = Q_r$) for $r \in \{2, 3, 4\}$, and $f^{-1}(P_1) = \emptyset$.

The inverse-image map $\rho : \mathcal{P}(\mathbb{N}) \to \mathcal{P}(\mathbb{N})$, $\rho(S) = f^{-1}(S)$, is a Boolean-algebra homomorphism from $\mathfrak{S}$ to $\mathfrak{S}$ (it preserves $\mathbf{0}, \mathbf{1}, c, \sqcap, \sqcup$) and satisfies
$$\rho(s^*(w)) = s'(w) \qquad \text{for every } w \in \{x, y, u, v\}.$$
Consequently, by structural induction, for every term $t(x, y, u, v)$ over $\{\sqcap, \sqcup, c, \mathbf{0}, \mathbf{1}\}$,
$$t(s') = \rho(t(s^*)).$$
In particular, whenever $t(s^*) = \mathbf{1}$, we have $t(s') = \rho(\mathbf{1}) = \mathbf{1}$.

**Step 3: Contradiction for any Horn-Horn formula.**
Suppose for contradiction that $\psi(x, y, u, v)$ is a Horn-Horn formula (in outer CNF and inner CNF) defining $R$ over $\mathfrak{S}$.

Since $s^* \notin R$, there exists an outer clause $C$ of $\psi$ that is false on $s^*$. Since $s' \in R$, $C$ must be true on $s'$, so some outer literal $L$ of $C$ is false on $s^*$ and true on $s'$.

- $L$ cannot be a negative outer literal $t \neq \mathbf{1}$: if $L$ were false on $s^*$, then $t(s^*) = \mathbf{1}$, which by Step 2 implies $t(s') = \mathbf{1}$, contradicting that $L$ is true on $s'$.
- Therefore, $L$ must be a positive outer literal $t = \mathbf{1}$. Write $t = \prod_{j=1}^n c_j$ in inner CNF. Since $t(s^*) \neq \mathbf{1}$, some inner clause $c = c_j$ satisfies $c(s^*) \neq \mathbf{1}$. Since $t(s') = \mathbf{1}$, we must have $c(s') = \mathbf{1}$, i.e., $\rho(c(s^*)) = f^{-1}(c(s^*)) = \mathbb{N}$.

Hence $c(s^*)$ contains all of $\mathrm{im}(f) = \mathbb{N} \setminus P_1$, so since $c(s^*) \neq \mathbb{N}$, there exists some element $a_1 \in P_1$ with $a_1 \notin c(s^*)$. (Note that $c$ cannot contain the constant $\mathbf{1}$, and cannot be empty or equal to $\mathbf{0}$ because $c(s') = \mathbf{1}$; removing any occurrence of $\mathbf{0}$ leaves $c$ unchanged.)

On $a_1 \in P_1$, we have:
$$a_1 \notin s^*(x),\qquad a_1 \in s^*(y),\qquad a_1 \notin s^*(u),\qquad a_1 \notin s^*(v).$$
Therefore, $a_1 \in \overline{s^*(x)}$, $a_1 \in s^*(y)$, $a_1 \in \overline{s^*(u)}$, and $a_1 \in \overline{s^*(v)}$. Since $a_1 \notin c(s^*)$, none of the literals $\bar{x}, y, \bar{u}, \bar{v}$ can appear in $c$. Thus every variable literal of $c$ lies in
$$\{x, \bar{y}, u, v\}.$$

Now evaluate the literals in $\{x, \bar{y}, u, v\}$ under $s'$ at $0 \in Q_2$ and $1 \in Q_3$:
- At $0 \in Q_2$: $0 \notin s'(x) = Q_4$, $0 \in s'(y) = Q_2 \cup Q_3$ (so $0 \notin \overline{s'(y)}$), $0 \notin s'(u) = Q_3$, and $0 \in s'(v) = Q_2 \cup Q_4$. Since $0 \in \mathbb{N} = c(s')$, the clause $c$ **must contain $v$**.
- At $1 \in Q_3$: $1 \notin s'(x) = Q_4$, $1 \in s'(y) = Q_2 \cup Q_3$ (so $1 \notin \overline{s'(y)}$), $1 \in s'(u) = Q_3$, and $1 \notin s'(v) = Q_2 \cup Q_4$. Since $1 \in \mathbb{N} = c(s')$, the clause $c$ **must contain $u$**.

Therefore, the inner clause $c$ of the positive outer literal $t = \mathbf{1}$ contains **two** distinct positive inner literals, $u$ and $v$, contradicting Definition 3(2) that $\psi$ is Horn-Horn. $\square$

*(Remark: In fact, the argument did not even use Definition 3(1) — Example 13 is not equivalent over $\mathfrak{S}$ to any quantifier-free formula in outer/inner CNF whose positive outer literals are inner Horn, even if outer clauses are allowed arbitrarily many positive literals.)*
