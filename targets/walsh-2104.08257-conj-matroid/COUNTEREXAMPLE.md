# Counterexample to Walsh (*EJC* 29(1) 2022, #P1.6, Conjecture 29 / `arXiv:2104.08257v2` `\label{matroid}`)

**Claim:** Conjecture 29 (`\label{matroid}`) is **FALSE**. Even for uniform (hence $\mathbb{Q}$-representable) matroids of rank $1$ and $3$ on $5$ elements, the family $\mathcal{I}$ fails the matroid independence exchange axiom, so it is not the collection of independent sets of any matroid $N$ on $\mathcal{C}(M)$.

(Remark: by duality, the exact same example dualizes to $(M^*, K^*) = (U_{4,5}, U_{2,5})$ against Conjecture 31 / `\label{dual matroid}` on p. 17.)

## Counterexample

Let $E = \{0, 1, 2, 3, 4\}$, $M = U_{1, 5}$, and $K = U_{3, 5}$.

- $r(M) = 1$, $r(K) = 3$.
- The circuits of $M = U_{1, 5}$ are all $\binom{5}{2} = 10$ pairs $\{i, j\} \subseteq E$.
- **$K$ is a lift of $M$:** Let $P = U_{3, 7}$ on $E \cup \{5, 6\}$ (represented over $\mathbb{Q}$ by $(1, t, t^2)$ for $t = 0, \dots, 6$). Then $P \setminus \{5, 6\} = U_{3, 5} = K$ and $P / \{5, 6\} = U_{1, 5} = M$.

Consider the two subsets of $\mathcal{C}(M)$:
$$A = \{\{0, 1\}\} \quad (|A| = 1), \qquad B = \{\{2, 3\}, \{2, 4\}\} \quad (|B| = 2).$$

## Proof

First recall a basic submodularity inequality for any projection $K'$ of $K$: write $K' = Q / X$ and $K = Q \setminus X$ for some matroid $Q$ on $E \cup X$. For every $S \subseteq E$, submodularity on $(S \cup X, E)$ yields
$$r_Q(S \cup X) + r_Q(E) \ge r_Q(E \cup X) + r_Q(S),$$
and subtracting $r_Q(X)$ from both sides gives
$$r_{K'}(S) - r_K(S) \ge r_{K'}(E) - r_K(E), \quad\text{i.e.,}\quad r_K(E) - r_{K'}(E) \ge r_K(S) - r_{K'}(S). \tag{$\star$}$$
Moreover, $r_{K'}(S) = r_Q(S \cup X) - r_Q(X) \le r_Q(S) = r_K(S)$ for all $S \subseteq E$. Symmetrically, if $K'$ is a lift of $M$, then $r_{K'}(S) \ge r_M(S)$ for all $S \subseteq E$.

1. **$A \in \mathcal{I}$.** Suppose $K'$ is a projection of $K$ with $r(K) - r(K') < |A| = 1$. Then $r(K') = r(K) = 3$, so $(\star)$ forces $r_{K'}(S) = r_K(S)$ for all $S \subseteq E$, hence $K' = U_{3, 5}$. Since $\{0, 1\}$ has rank $2$ in $U_{3, 5}$, it is not a circuit of $K'$. Thus no forbidden $K'$ exists, so $A \in \mathcal{I}$.

2. **$B \in \mathcal{I}$.** Suppose $K'$ is a projection of $K$ and a lift of $M$ such that $\{2, 3\}$ and $\{2, 4\}$ are both circuits of $K'$. Since $K'$ is a lift of $M = U_{1,5}$, we have $r_{K'}(\{2\}) \ge r_M(\{2\}) = 1$, hence $r_{K'}(\{2\}) = 1$. Since $\{2, 3\}$ and $\{2, 4\}$ are circuits, $r_{K'}(\{2, 3\}) = r_{K'}(\{2, 4\}) = 1$. By submodularity of $r_{K'}$,
   $$r_{K'}(\{2, 3, 4\}) \le r_{K'}(\{2, 3\}) + r_{K'}(\{2, 4\}) - r_{K'}(\{2\}) = 1 + 1 - 1 = 1.$$
   Applying $(\star)$ to $S = \{2, 3, 4\}$ yields
   $$r(K) - r(K') \ge r_K(\{2, 3, 4\}) - r_{K'}(\{2, 3, 4\}) = 3 - 1 = 2 = |B|,$$
   contradicting $r(K) - r(K') < |B|$. Thus no forbidden $K'$ exists, so $B \in \mathcal{I}$.

3. **$A \cup \{\{2, 3\}\} \notin \mathcal{I}$.** Define $P_1$ on $E \cup \{5\}$ over $\mathbb{Q}$ by the columns
   $$0=(1,0,0),\ 1=(1,0,1),\ 2=(0,1,0),\ 3=(0,1,2),\ 4=(1,1,5),\ 5=(0,0,1).$$
   Every $3$-subset of $\{0,1,2,3,4\}$ has nonzero determinant (verified exactly by `verify.py`), so $P_1 \setminus \{5\} = U_{3,5} = K$. Contracting $5$ (dropping the third coordinate) yields the rank-$2$ matroid $K' = P_1 / \{5\}$ with vectors $0,1 \mapsto (1,0)$, $2,3 \mapsto (0,1)$, $4 \mapsto (1,1)$. Hence $K'$ is a projection of $K$.
   Define $P_2$ on $E \cup \{6\}$ over $\mathbb{Q}$ by adding column $6 = (1, 2)$ to $K'$. Then $P_2 \setminus \{6\} = K'$ and, since no column in $E$ is a scalar multiple of $(1, 2)$, $P_2 / \{6\} = U_{1,5} = M$. Hence $K'$ is a lift of $M$.
   In $K'$, both $\{0, 1\}$ and $\{2, 3\}$ are minimal dependent sets (circuits), and $r(K) - r(K') = 3 - 2 = 1 < 2 = |A \cup \{\{2, 3\}\}|$. Therefore $A \cup \{\{2, 3\}\} \notin \mathcal{I}$.

4. **$A \cup \{\{2, 4\}\} \notin \mathcal{I}$.** Relabeling $3 \leftrightarrow 4$ in $P_1, P_2$ produces $K''$ which is a rank-$2$ projection of $K$ and lift of $M$ having both $\{0, 1\}$ and $\{2, 4\}$ as circuits, with $r(K) - r(K'') = 1 < 2$. Therefore $A \cup \{\{2, 4\}\} \notin \mathcal{I}$.

5. **Violation of the exchange axiom:** We have $A, B \in \mathcal{I}$ with $|A| = 1 < 2 = |B|$, yet $A \cup \{e\} \notin \mathcal{I}$ for every $e \in B \setminus A = \{\{2, 3\}, \{2, 4\}\}$. Therefore $\mathcal{I}$ is not the collection of independent sets of any matroid on $\mathcal{C}(M)$. $\square$

## Exact Verification

Run `.venv/bin/python targets/walsh-2104.08257-conj-matroid/verify.py` (uses only exact `fractions.Fraction` linear algebra and exhaustive subset checks over all $2^5, 2^6, 2^7$ subsets; prints `ALL_CHECKS_PASSED`, exit code `0`).
