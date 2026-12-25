# Counterexample: The Ramsey Quantifier Does Not Preserve $\omega$-Regularity

## 1. Setup and Main Theorem (`STACS.2010.2483`, §1.2–1.3 & p. 548)

Recall from `STACS.2010.2483` (§1.2–1.3, pp. 539–540) that an (injective) **$\omega$-automatic graph** is an undirected, loop-free graph $G = (D, E)$ where $D \subseteq \Sigma^\omega$ is an $\omega$-regular language over a finite alphabet $\Sigma$, and the edge relation $E \subseteq D \times D$ is symmetric, irreflexive, and $\omega$-automatic—i.e., its convolution language
$$E^\otimes := \bigl\{(x, y)^\otimes = (x_0, y_0)(x_1, y_1)(x_2, y_2)\cdots \in (\Sigma^2)^\omega : (x, y) \in E\bigr\}$$
is accepted by a synchronous $2$-tape Büchi automaton (and the equality relation $R_\approx$ is the identity $\{(x, x) : x \in D\}$, trivially $\omega$-automatic). For $x \in D$, write $N(x) := \{y \in D : (x, y) \in E\}$ for the neighborhood of $x$. An **anticlique** (independent set) of size $\kappa$ in $N(x)$ is a subset $A \subseteq N(x)$ with $|A| = \kappa$ such that $(y, y') \notin E$ for all distinct $y, y' \in A$; a **clique** of size $\kappa$ is defined analogously with $(y, y') \in E$.

For each cardinal $\kappa \in \{\aleph_0, \aleph_1, 2^{\aleph_0}\}$, define
$$X_G^{(\kappa)} := \{x \in D : N(x) \text{ contains an anticlique of size } \kappa\}.$$

**Theorem 1 (Negative answer to the second open question of `STACS.2010.2483`, p. 548).** There exists an explicit, injective, undirected, loop-free $\omega$-automatic graph $G = (D, E)$ over a $5$-letter alphabet $\Sigma = \{\alpha, \beta, 0, 1, \#\}$ (in fact, both $D$ and $E^\otimes$ are recognized by **deterministic** Büchi automata) such that for **every** $\kappa \in \{\aleph_0, \aleph_1, 2^{\aleph_0}\}$, the set $X_G^{(\kappa)}$ is **neither $\omega$-regular nor co-$\omega$-regular**.

**Corollary 2 (Cliques).** Replacing the $V \times V$ edges of $G$ by their complement in $\{(v, v') \in V^2 : v \neq v'\}$ yields an injective, undirected, loop-free $\omega$-automatic graph $G_{\mathrm{clq}} = (D, E_{\mathrm{clq}})$ (recognized by a nondeterministic Büchi automaton) such that for every $\kappa \in \{\aleph_0, \aleph_1, 2^{\aleph_0}\}$, the set $\{x \in D : N_{G_{\mathrm{clq}}}(x) \text{ contains a clique of size } \kappa\}$ is **neither $\omega$-regular nor co-$\omega$-regular**.

*(Note: Theorem 1 also refutes the $\omega$-automatic analogue of Rubin's general Ramsey quantifier $R_{y, z}\,\varphi(x, y, z)$ applied to the first-order formula $\varphi(x, y, z) \equiv E(x, y) \wedge E(x, z) \wedge y \neq z \wedge \neg E(y, z)$.)*

## 2. Explicit Construction of $G = (D, E)$

Let $\Sigma := \{\alpha, \beta, 0, 1, \#\}$ (five distinct symbols). Define two disjoint $\omega$-languages:
$$U := \alpha\,(1^+ \#)^\omega, \qquad V := \beta\,(0^* 1 0^* \#)^\omega, \qquad D := U \cup V.$$
Every $u \in U$ has the unique block decomposition
$$u = \alpha\, 1^{b_0} \#\, 1^{b_1} \#\, 1^{b_2} \# \cdots \qquad (b_n \in \mathbb{N}_{\ge 1} \text{ for all } n \in \mathbb{N}),$$
where throughout $\mathbb{N} := \{0, 1, 2, \ldots\}$. Every $v \in V$ has the unique block decomposition
$$v = \beta\, w_0 \#\, w_1 \#\, w_2 \# \cdots \qquad (w_n \in 0^* 1 0^* \text{ for all } n \in \mathbb{N}).$$
For each $v \in V$ and $n \in \mathbb{N}$, let $p_n(v) \in \{0, \ldots, |w_n| - 1\}$ denote the unique position of the symbol $1$ within the $n$-th block $w_n$ (so $w_n = 0^{p_n(v)} 1 0^{|w_n| - 1 - p_n(v)}$). Note $U \cap V = \emptyset$ because words in $U$ begin with $\alpha$ while words in $V$ begin with $\beta$.

Define the undirected, loop-free edge relation $E := E_{UV} \cup E_{VU} \cup E_{VV} \subseteq D \times D$ by:
- $E_{UV} := \bigl\{(u, v) \in U \times V : \forall t \ge 1,\; (u_t = \# \iff v_t = \#)\bigr\}$,
- $E_{VU} := \bigl\{(v, u) \in V \times U : (u, v) \in E_{UV}\bigr\}$,
- $E_{VV} := \bigl\{(v, v') \in V \times V : v \neq v' \text{ and } \{t \in \mathbb{N} : v_t = v'_t = 1\} \text{ is infinite}\bigr\}$.

There are no edges between elements of $U$.

### Verification that $G = (D, E)$ is an injective $\omega$-automatic graph

1. **Symmetry and irreflexivity:** By definition $E_{VU} = E_{UV}^{-1}$, $E_{VV}$ is symmetric, and no pair $(x, x)$ lies in $E_{UV}$ ($U \cap V = \emptyset$), $E_{VU}$, or $E_{VV}$ ($v \neq v'$).
2. **$\omega$-regularity of $D$:** $U = \alpha(1^+\#)^\omega$ is accepted by a $4$-state deterministic Büchi automaton (`M_U`: `init` $\xrightarrow{\alpha}$ `acc`, `acc` $\xrightarrow{1}$ `in1`, `in1` $\xrightarrow{1}$ `in1`, `in1` $\xrightarrow{\#}$ `acc`, accepting set `{acc}`; all other transitions to a non-accepting sink). $V = \beta(0^*10^*\#)^\omega$ is accepted by a $4$-state deterministic Büchi automaton (`M_V`: `init` $\xrightarrow{\beta}$ `acc`, `acc` $\xrightarrow{0}$ `b0`, `acc` $\xrightarrow{1}$ `b1`, `b0` $\xrightarrow{0}$ `b0`, `b0` $\xrightarrow{1}$ `b1`, `b1` $\xrightarrow{0}$ `b1`, `b1` $\xrightarrow{\#}$ `acc`, accepting set `{acc}`; all other transitions to a non-accepting sink). Their union $D = U \cup V$ is accepted by a deterministic Büchi automaton branching on $\alpha$ vs. $\beta$ at step $0$.
3. **$\omega$-regularity of $E^\otimes$:** The three sets $E_{UV}^\otimes$, $E_{VU}^\otimes$, and $E_{VV}^\otimes$ are pairwise disjoint and distinguished by the very first letter pair $(x_0, y_0) \in \{(\alpha, \beta), (\beta, \alpha), (\beta, \beta)\}$. Each is accepted by a deterministic Büchi automaton (`DBA`):
   - **$M_{UV}$ for $E_{UV}^\otimes$:** states `init`, `acc`, `b0`, `b1`, `dead`; accepting set `{acc}`. Transitions: `init` $\xrightarrow{(\alpha, \beta)}$ `acc`; `acc` $\xrightarrow{(1, 0)}$ `b0`, `acc` $\xrightarrow{(1, 1)}$ `b1`; `b0` $\xrightarrow{(1, 0)}$ `b0`, `b0` $\xrightarrow{(1, 1)}$ `b1`; `b1` $\xrightarrow{(1, 0)}$ `b1`, `b1` $\xrightarrow{(\#, \#)}$ `acc`; all other transitions to `dead` (non-accepting self-loop). A run accepts iff $x_0 = \alpha$, $y_0 = \beta$, between every two consecutive `acc` visits track 1 reads $1^+\#$ and track 2 reads $0^*10^*\#$ of the same length (so $x_t = \# \iff y_t = \#$ for all $t \ge 1$), and `acc` occurs infinitely often (so $x \in U$ and $y \in V$).
   - **$M_{VU}$ for $E_{VU}^\otimes$:** obtained from $M_{UV}$ by swapping the two coordinates of every input letter pair.
   - **$M_{VV}$ for $E_{VV}^\otimes$:** run `M_V` on track 1 (state $s_1$), `M_V` on track 2 (state $s_2$), a $1$-bit flag $d \in \{0, 1\}$ initialized to $0$ and updated by $d' := 1$ iff $(d = 1 \text{ or } a \neq b)$ on input pair $(a, b)$, and a $3$-phase cyclic Büchi-combiner $r \in \{0, 1, 2\}$ initialized to $0$ (with a $1$-bit output `emit` $\in \{0, 1\}$):
     - when $r = 0$ and the new $s_1 = \mathrm{acc}_V$, set $r' := 1$ (else $0$);
     - when $r = 1$ and the new $s_2 = \mathrm{acc}_V$, set $r' := 2$ (else $1$);
     - when $r = 2$ and $d' = 1$ and $(a, b) = (1, 1)$, set $r' := 0$ and $\mathrm{emit}' := 1$ (else $r' := 2$ and $\mathrm{emit}' := 0$).
     The accepting states are those with $\mathrm{emit} = 1$. Since `M_V` visits $\mathrm{acc}_V$ infinitely often iff a word lies in $V$, and $d$ stays $0$ forever when $x = y$ while staying $1$ from strictly after the first mismatch index $t_0$ onward when $x \neq y$, a run visits $\mathrm{emit} = 1$ infinitely often if and only if $x \in V$, $y \in V$, $x \neq y$, and $\{t > t_0 : x_t = y_t = 1\}$ (equivalently, $\{t \in \mathbb{N} : x_t = y_t = 1\}$) is infinite.
   - Branching on $(x_0, y_0)$ into $M_{UV}$, $M_{VU}$, or $M_{VV}$ (and to `dead` otherwise) yields a **deterministic** Büchi automaton for $E^\otimes$.
4. **Injectivity:** $h = \mathrm{id}_D$, so $R_\approx = \{(x, x) : x \in D\}$ is accepted by a $1$-state DBA reading only diagonal pairs (plus `M_D` on track 1).

## 3. Exact Characterization of $X_G^{(\kappa)} \cap U$

Fix any $u = \alpha\, 1^{b_0} \#\, 1^{b_1} \# \cdots \in U$. Since there are no edges inside $U$, we have $N(u) \subseteq V$, and $v = \beta\, w_0 \#\, w_1 \# \cdots \in V$ belongs to $N(u)$ if and only if $|w_n| = b_n$ for all $n \in \mathbb{N}$. Hence the map $v \mapsto (p_n(v))_{n \in \mathbb{N}}$ is a bijection between $N(u)$ and $\prod_{n=0}^\infty \{0, \ldots, b_n - 1\}$.

Moreover, for any $v, v' \in N(u)$, since the $n$-th block occupies the exact same positions in $v$ and $v'$ and each block contains a unique $1$, we have:
$$\{t \in \mathbb{N} : v_t = v'_t = 1\} \text{ is infinite} \;\iff\; \{n \in \mathbb{N} : p_n(v) = p_n(v')\} \text{ is infinite}.$$
Therefore, two distinct vertices $v, v' \in N(u)$ are **non-adjacent** in $G$ if and only if the collision set $C(v, v') := \{n \in \mathbb{N} : p_n(v) = p_n(v')\}$ is **finite**.

**Lemma 3.** Define
$$X := \Bigl\{u = \alpha\, 1^{b_0} \#\, 1^{b_1} \# \cdots \in U : \lim_{n \to \infty} b_n = \infty\Bigr\}.$$
Then for every $u \in U$:
1. If $u \notin X$, then $N(u)$ contains **no** infinite anticlique (in fact, no anticlique of size $M$ for some finite $M \ge 1$).
2. If $u \in X$, then $N(u)$ contains an anticlique of size **$2^{\aleph_0}$** (and hence also of sizes $\aleph_1$ and $\aleph_0$).

Consequently, $X_G^{(\kappa)} \cap U = X$ for every $\kappa \in \{\aleph_0, \aleph_1, 2^{\aleph_0}\}$.

*Proof.*
**(1)** Suppose $u \in U \setminus X$. Then $\lim_{n \to \infty} b_n \neq \infty$, so there exists an integer $M \ge 1$ such that the set $I := \{n \in \mathbb{N} : b_n < M\}$ is infinite. Suppose for contradiction that $N(u)$ contains $M$ distinct pairwise non-adjacent vertices $v^{(0)}, \ldots, v^{(M-1)}$. For each pair $0 \le j < k < M$, since $(v^{(j)}, v^{(k)}) \notin E$, the collision set $C(v^{(j)}, v^{(k)}) = \{n \in \mathbb{N} : p_n(v^{(j)}) = p_n(v^{(k)})\}$ is finite. Hence the finite union
$$C := \bigcup_{0 \le j < k < M} C(v^{(j)}, v^{(k)})$$
is finite. Because $I$ is infinite, there exists $n \in I \setminus C$. For this $n$, the $M$ numbers $p_n(v^{(0)}), \ldots, p_n(v^{(M-1)})$ are pairwise distinct elements of $\{0, \ldots, b_n - 1\}$, contradicting $b_n \le M - 1$ by the pigeonhole principle. Thus $N(u)$ has no anticlique of size $M$, hence no anticlique of size $\kappa$ for any $\kappa \in \{\aleph_0, \aleph_1, 2^{\aleph_0}\}$.

**(2)** Suppose $u \in X$, so $\lim_{n \to \infty} b_n = \infty$. For each $n \in \mathbb{N}$, let $r_n \in \mathbb{N}$ be the unique largest integer such that $2^{r_n} \le b_n$ (well-defined since $b_n \ge 1 = 2^0$). Because $\lim_{n \to \infty} b_n = \infty$, for every integer $m \ge 1$ there exists $N_m \in \mathbb{N}$ such that $b_n \ge 2^m$ (and hence $r_n \ge m$) for all $n \ge N_m$.

For each infinite binary sequence $\xi = \xi_0 \xi_1 \xi_2 \cdots \in \{0, 1\}^\omega$ and each $n \in \mathbb{N}$, define
$$p_n(\xi) := \sum_{j=0}^{r_n - 1} \xi_j 2^j \in \{0, \ldots, 2^{r_n} - 1\} \subseteq \{0, \ldots, b_n - 1\}$$
(with empty sum $0$ when $r_n = 0$), and let $v^{(\xi)} \in N(u)$ be the unique vertex with
$$v^{(\xi)} := \beta\, 0^{p_0(\xi)} 1 0^{b_0 - 1 - p_0(\xi)} \#\, 0^{p_1(\xi)} 1 0^{b_1 - 1 - p_1(\xi)} \# \cdots.$$
Now take any two distinct sequences $\xi, \eta \in \{0, 1\}^\omega$, and let $m \in \mathbb{N}$ be an index with $\xi_m \neq \eta_m$. For every $n \ge N_{m+1}$, we have $r_n \ge m + 1$, so the binary representations of $p_n(\xi)$ and $p_n(\eta)$ differ at bit $2^m$; by uniqueness of binary representation, $p_n(\xi) \neq p_n(\eta)$ for all $n \ge N_{m+1}$. In particular:
- $v^{(\xi)} \neq v^{(\eta)}$ (they differ in every block $n \ge N_{m+1}$), so $\xi \mapsto v^{(\xi)}$ is **injective** and $A := \{v^{(\xi)} : \xi \in \{0, 1\}^\omega\} \subseteq N(u)$ has cardinality $|\{0, 1\}^\omega| = 2^{\aleph_0}$;
- $C(v^{(\xi)}, v^{(\eta)}) \subseteq \{0, \ldots, N_{m+1} - 1\}$ is **finite**, so $(v^{(\xi)}, v^{(\eta)}) \notin E$.

Hence $A$ is an anticlique in $N(u)$ of size $2^{\aleph_0}$ (and any countably infinite subset, resp. subset of size $\aleph_1$, is an anticlique of size $\aleph_0$, resp. $\aleph_1$). $\square$

## 4. Non-$\omega$-Regularity of $X$ and $X_G^{(\kappa)}$ (Proof of Theorem 1)

**Lemma 4.** $X$ is **not** $\omega$-regular.

*Proof.* Every nonempty $\omega$-regular language contains an ultimately periodic word: if a Büchi automaton accepts some $w \in \Sigma^\omega$ via an accepting run $q_0 q_1 q_2 \cdots$, some accepting state $q_f \in F$ occurs at two indices $i < j$, and then the ultimately periodic word $w[0, i)\,(w[i, j))^\omega$ is also accepted (repeating the loop $q_i \to \cdots \to q_j = q_i$ infinitely often).

However:
1. **$X$ is nonempty:** the word $u^* := \alpha\, 1^1 \#\, 1^2 \#\, 1^3 \# \cdots$ lies in $U$ and has $b_n = n + 1 \to \infty$, so $u^* \in X$.
2. **$X$ contains no ultimately periodic word:** suppose $u = x y^\omega \in U$ with $x \in \Sigma^*$ and $y \in \Sigma^+$. Since $u \in \alpha(1^+\#)^\omega$ contains infinitely many occurrences of $\#$, the period $y$ must contain at least one occurrence of $\#$. For every index $t \ge |x|$, the length-$|y|$ factor $u[t, t + |y|)$ is a cyclic shift of $y$ and therefore contains at least one $\#$. Consequently, every block $1^{b_n}$ beginning at an index $\ge |x|$ has length $b_n \le |y| - 1 < |y|$. Because only finitely many blocks begin before index $|x|$, we have $b_n \le |y| - 1$ for all sufficiently large $n$, so $\lim_{n \to \infty} b_n \neq \infty$ and thus $u \notin X$.

Therefore $X$ is not $\omega$-regular. $\square$

*Proof of Theorem 1.* Fix any $\kappa \in \{\aleph_0, \aleph_1, 2^{\aleph_0}\}$. By Lemma 3, $X_G^{(\kappa)} \cap U = X$. Since $U$ is $\omega$-regular and the class of $\omega$-regular languages is closed under intersection, $\omega$-regularity of $X_G^{(\kappa)}$ would imply $\omega$-regularity of $X$, contradicting Lemma 4. Since $\omega$-regular languages are also closed under complement, $X_G^{(\kappa)}$ is not co-$\omega$-regular either. $\square$

## 5. Proof of Corollary 2 (Cliques)

Define $E_{\mathrm{clq}} := E_{UV} \cup E_{VU} \cup \overline{E_{VV}}$ on the same domain $D = U \sqcup V$, where
$$\overline{E_{VV}} := \bigl\{(v, v') \in V \times V : v \neq v' \text{ and } \{t \in \mathbb{N} : v_t = v'_t = 1\} \text{ is finite}\bigr\}.$$
The relation $\overline{E_{VV}}^\otimes$ is $\omega$-automatic: a nondeterministic Büchi automaton simulates `M_V` on both tracks, tracks the mismatch bit $d \in \{0, 1\}$ (turning to $1$ on the first $(a, b)$ with $a \neq b$), nondeterministically switches once from phase `PRE` to phase `POST`, forbids $(1, 1)$ throughout `POST` (sending $(1, 1)$ to `dead`), and requires both `M_V` copies to visit $\mathrm{acc}_V$ infinitely often while in `POST` with $d = 1$ (combined into a single Büchi acceptance condition via a $1$-bit phase alternator). Hence $G_{\mathrm{clq}} = (D, E_{\mathrm{clq}})$ is an injective, undirected, loop-free $\omega$-automatic graph.

For every $u \in U$, $N_{G_{\mathrm{clq}}}(u) = N_G(u) \subseteq V$, and two distinct vertices $v, v' \in N_G(u)$ are adjacent in $G_{\mathrm{clq}}$ iff they are non-adjacent in $G$ (i.e., $C(v, v')$ is finite). Thus a subset $A \subseteq N_G(u)$ is a clique in $G_{\mathrm{clq}}$ iff it is an anticlique in $G$. By Lemma 3 and Lemma 4, $\{x \in D : N_{G_{\mathrm{clq}}}(x) \text{ contains a clique of size } \kappa\} \cap U = X$ is neither $\omega$-regular nor co-$\omega$-regular for every $\kappa \in \{\aleph_0, \aleph_1, 2^{\aleph_0}\}$. $\square$
