# Counterexample to Question on Toms-Decomposition Frobenius Variety (`arXiv:1304.6552v1`, line 264)

**Verdict:** **NO (DISPROVED)** — the variety $\mathcal{T}$ of numerical semigroups admitting a Toms decomposition is **strictly larger** than the least Frobenius variety $\mathcal{V}_2$ containing all numerical semigroups of embedding dimension two.

## Question refuted

From M. Delgado, P. A. García-Sánchez, and J. C. Rosales, *Numerical semigroups problem list* (`arXiv:1304.6552v1`, `main.tex:264`, *CIM Bulletin* **33**, 2013):

> *"As a consequence of \cite{spm} and \cite{ns-toms}, it can be deduced that the set of numerical semigroups that admit a Toms decomposition is a Frobenius variety. Every semigroup with embedding dimension two admits a Toms decomposition. Is the variety of numerical semigroups admitting a Toms decomposition the least Frobenius variety containing all semigroups with embedding dimension two?"*

Recall (`main.tex:248–253`) that a **Frobenius variety** is a nonempty family $\mathcal{V}$ of numerical semigroups satisfying:
1. If $S, T \in \mathcal{V}$, then $S \cap T \in \mathcal{V}$.
2. If $S \in \mathcal{V}$ and $S \neq \mathbb{N}$, then $S \cup \{F(S)\} \in \mathcal{V}$ (where $F(S) := \max(\mathbb{Z} \setminus S)$ is the Frobenius number of $S$).

And (`main.tex:206–207`) a numerical semigroup $S$ **admits a Toms decomposition** if there exist positive integers $q_1, \dots, q_n, m_1, \dots, m_n, L$ with $\gcd(q_i, m_i) = \gcd(L, q_i) = \gcd(L, m_i) = 1$ for all $i$ such that $S = \frac{1}{L}\bigcap_{i=1}^n \langle q_i, m_i \rangle := \{x \in \mathbb{N} : Lx \in \bigcap_{i=1}^n \langle q_i, m_i \rangle\}$.

## Counterexample: $S^* := \langle 5, 6, 7, 8 \rangle$

Let $S^* := \langle 5, 6, 7, 8 \rangle = \{0, 5, 6, 7, 8, 10, 11, 12, \dots\}$.

1. **Exact description and embedding dimension.**
   Clearly $S^* \cap [0, 9] = \{0, 5, 6, 7, 8\}$ (since every sum of two or more elements of $\{5, 6, 7, 8\}$ is $\ge 10$). Moreover, every integer $m \ge 10$ lies in $S^*$:
   - Base cases: $10 = 5+5$, $11 = 5+6$, $12 = 5+7$, $13 = 5+8$, $14 = 6+8$.
   - Induction step: for $m \ge 15$, $m - 5 \ge 10$ lies in $S^*$, so $m = (m - 5) + 5 \in S^*$.
   Hence the gap set is $\mathbb{N} \setminus S^* = \{1, 2, 3, 4, 9\}$, the Frobenius number is $F(S^*) = 9$, and the minimal generating set is $\{5, 6, 7, 8\}$ (no element of $\{5,6,7,8\}$ is a sum of smaller positive elements of $S^*$), so the embedding dimension is $e(S^*) = 4$.

2. **$S^*$ admits a Toms decomposition ($S^* \in \mathcal{T}$).**
   Take $n = 1$, $L = 3$, $q_1 = 5$, $m_1 = 8$. These are positive integers satisfying $\gcd(5, 8) = \gcd(3, 5) = \gcd(3, 8) = 1$. Recall $\langle 5, 8 \rangle$ has Frobenius number $5 \cdot 8 - 5 - 8 = 27$. Checking $3x \in \langle 5, 8 \rangle$ for all $x \in \mathbb{N}$:
   - $x = 0$: $0 \in \langle 5, 8 \rangle$.
   - $x = 1, 2, 3, 4$: $3x \in \{3, 6, 9, 12\}$, none of which belongs to $\langle 5, 8 \rangle = \{0, 5, 8, 10, 13, \dots\}$.
   - $x = 5$: $15 = 3 \cdot 5 \in \langle 5, 8 \rangle$.
   - $x = 6$: $18 = 2 \cdot 5 + 8 \in \langle 5, 8 \rangle$.
   - $x = 7$: $21 = 5 + 2 \cdot 8 \in \langle 5, 8 \rangle$.
   - $x = 8$: $24 = 3 \cdot 8 \in \langle 5, 8 \rangle$.
   - $x = 9$: $27 \notin \langle 5, 8 \rangle$ (since $27$ is the Frobenius number of $\langle 5, 8 \rangle$; directly, $5a + 8b = 27$ has no $a, b \in \mathbb{Z}_{\ge 0}$, as $b \in \{0,1,2,3\}$ gives $27 - 8b \in \{27, 19, 11, 3\}$, none divisible by $5$).
   - $x \ge 10$: $3x \ge 30 > 27 = F(\langle 5, 8 \rangle)$, so $3x \in \langle 5, 8 \rangle$.
   Therefore $S^* = \frac{1}{3}\langle 5, 8 \rangle$, so $S^* \in \mathcal{T}$.

   *(Remark: `main.tex:206` permits $n = 1$ since $\frac{1}{1}\langle q, m \rangle$ is a Toms decomposition of every embedding-dimension-$2$ semigroup; even if a convention requires $n \ge 2$, taking $\langle q_2, m_2 \rangle = \langle 1, 2 \rangle = \mathbb{N}$ gives $S^* = \frac{1}{3}(\langle 5, 8 \rangle \cap \langle 1, 2 \rangle)$ with $\gcd(1,2)=\gcd(3,1)=\gcd(3,2)=1$.)*

3. **$\mathcal{F} := \mathcal{S} \setminus \{S^*\}$ is a Frobenius variety containing all embedding-dimension-$2$ numerical semigroups.**
   Let $\mathcal{S}$ be the set of all numerical semigroups, and put $\mathcal{F} := \mathcal{S} \setminus \{S^*\}$.
   - *Nonempty and contains all embedding-dimension-$2$ semigroups:* $\mathbb{N} \in \mathcal{F}$ (since $S^* \ne \mathbb{N}$), and every numerical semigroup of embedding dimension $2$ belongs to $\mathcal{F}$ because $e(S^*) = 4 \ne 2$.
   - *Closed under finite intersections (Axiom 1):* Suppose $T_1, T_2 \in \mathcal{F}$ satisfy $T_1 \cap T_2 = S^*$. Since $S^* \notin \mathcal{F}$, we have $T_1 \supsetneq S^*$ and $T_2 \supsetneq S^*$. For each $i \in \{1, 2\}$, pick $x_i \in T_i \setminus S^* \subseteq \{1, 2, 3, 4, 9\}$. In every case $9 \in T_i$:
     - $x_i = 1 \implies 9 = 9 \cdot 1 \in T_i$;
     - $x_i = 2 \implies 9 = 2 + 7 \in T_i$ (as $7 \in S^* \subset T_i$);
     - $x_i = 3 \implies 9 = 3 + 6 \in T_i$ (as $6 \in S^* \subset T_i$);
     - $x_i = 4 \implies 9 = 4 + 5 \in T_i$ (as $5 \in S^* \subset T_i$);
     - $x_i = 9 \implies 9 \in T_i$.
     Thus $9 \in T_1 \cap T_2 = S^*$, contradicting $9 \notin S^*$. (Equivalently, $S^*$ is symmetric with $F(S^*) = 9$, hence irreducible.)
   - *Closed under adjoining the Frobenius number (Axiom 2):* Suppose $T \in \mathcal{F}$ ($T \ne \mathbb{N}$) satisfies $T \cup \{F(T)\} = S^*$. Since $T \subsetneq S^*$, we have $9 \notin T$, so $F(T) \ge 9$. Since $F(T) \in S^*$, we must have $F(T) \ge 10$. Hence $T = S^* \setminus \{F(T)\}$ contains $\{5, 6, 7, 8\}$. By Step 1, every integer $\ge 10$ lies in $\langle 5, 6, 7, 8 \rangle$, so $F(T) \in \langle 5, 6, 7, 8 \rangle \subseteq T$, contradicting $F(T) \notin T$. (Equivalently, $S^*$ is a leaf of $\operatorname{Gr}(\mathcal{S})$.)

4. **Conclusion.**
   Both $\mathcal{T}$ and $\mathcal{F}$ are Frobenius varieties containing all numerical semigroups of embedding dimension $2$, so their intersection $\mathcal{T} \cap \mathcal{F} = \mathcal{T} \setminus \{S^*\}$ is also a Frobenius variety containing all numerical semigroups of embedding dimension $2$ and is strictly contained in $\mathcal{T}$. Therefore $\mathcal{V}_2 \subseteq \mathcal{T} \setminus \{S^*\} \subsetneq \mathcal{T}$. $\square$

*(Side remark: notice that the exact same argument holds for any proper irreducible leaf of $\operatorname{Gr}(\mathcal{S})$ in $\mathcal{T}$ — i.e., any symmetric or pseudo-symmetric semigroup in $\mathcal{T}$ whose minimal generators are all $< F(S)$! Even simpler, $S^*$ is also strictly proportionally modular: $S^* = S([5, 8]) = S(8, 40, 3)$.)*

## Verification

```bash
.venv/bin/python -B -W error -u targets/dgsr-1304.6552-toms-frob-variety/verify.py
```

Pure Python stdlib, zero floating point. Exits `0` and prints `ALL_CHECKS_PASSED`.
