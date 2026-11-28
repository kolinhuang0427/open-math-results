# Non-Closure of the Extended Low Hierarchy Level $\mathrm{EL}_2$ Under Join

## Main Theorem

**Theorem.** There exist recursive languages $A, B \subseteq \{0,1\}^*$ such that:
1. $A \in \mathrm{EL}_k$ and $B \in \mathrm{EL}_k$ for every $k \ge 2$ (in fact, $\mathrm{PH}^A \subseteq \mathrm{P}^A$ and $\mathrm{PH}^B \subseteq \mathrm{P}^B$); in particular $A \in \mathrm{EL}_2$ and $B \in \mathrm{EL}_2$.
2. $A \oplus B \notin \mathrm{EL}_2$, where $A \oplus B = \{0x \mid x \in A\} \cup \{1x \mid x \in B\}$.

This resolves the open question posed by Hemaspaandra, Jiang, Rothe, and Watanabe (1998; `arXiv:cs/9907037v1`, Section 2, ll. 825–833) negatively at $k = 2$: the join operator can **raise** difficulty as measured by extended lowness, and $\mathrm{EL}_2$ is **not** closed under join.

---

## 1. Preliminaries and Definitions

Fix $\Sigma = \{0,1\}$. Following Balcázar–Book–Schöning (1986) and Hemaspaandra–Jiang–Rothe–Watanabe (1998, Definition 1), for each $k \ge 2$,
$$\mathrm{EL}_k := \bigl\{ L \subseteq \Sigma^* \;\big|\; \Sigma_k^{p, L} = \Sigma_{k-1}^{p, L \oplus \mathrm{SAT}} \bigr\},$$
where $\mathrm{SAT}$ is the set of satisfiable Boolean formulas.

For any set $C \subseteq \Sigma^*$, $\Sigma_1^{p, C} = \mathrm{NP}^C$, $\Pi_1^{p, C} = \mathrm{coNP}^C$, and $\Sigma_2^{p, C} = \mathrm{NP}^{\mathrm{NP}^C}$. As noted in `arXiv:cs/9907037v1` (ll. 717–722):

**Fact 1.** If $\mathrm{NP}^C \not\subseteq \mathrm{coNP}^{C \oplus \mathrm{SAT}}$, then $C \notin \mathrm{EL}_2$.

*Proof.* Suppose $C \in \mathrm{EL}_2$, so $\mathrm{NP}^{\mathrm{NP}^C} = \mathrm{NP}^{C \oplus \mathrm{SAT}}$. Take any $L \in \mathrm{NP}^C$. Then $\overline{L} \in \mathrm{coNP}^C \subseteq \mathrm{NP}^{\mathrm{NP}^C} = \mathrm{NP}^{C \oplus \mathrm{SAT}}$, whence $L \in \mathrm{coNP}^{C \oplus \mathrm{SAT}}$. Contraposing yields $\mathrm{NP}^C \not\subseteq \mathrm{coNP}^{C \oplus \mathrm{SAT}} \implies C \notin \mathrm{EL}_2$. $\square$

---

## 2. Self-Encoding Operator $\mathcal{E}(\cdot)$

For any base set $D \subseteq \Sigma^*$, we define an oracle $\mathcal{E}(D) \subseteq \Sigma^*$ inductively by string length, starting with $\varepsilon \notin \mathcal{E}(D)$ and splitting nonempty strings on the leading bit:
- **Base part (leading bit $0$):** For all $v \in \Sigma^*$, $0v \in \mathcal{E}(D) \iff v \in D$.
- **Alternating self-encoding part (leading bit $1$):** Fix a standard binary encoding $\mathrm{bin}(M) \in \{0,1\}^+$ of clocked alternating oracle Turing machines (ATMs) $M$, under the standard clocked semantics that any computation branch failing to halt within the step budget rejects. Define the homomorphism $\mathrm{doub}(b_1 \cdots b_r) := b_1 b_1 \cdots b_r b_r$, and for every triple $(M, x, s) \in \mathrm{ATM} \times \Sigma^* \times \mathbb{N}$ define the query code
  $$\mathrm{code}(M, x, s) := 1 \,\|\, \mathrm{doub}(\mathrm{bin}(M)) \,\|\, 01 \,\|\, \mathrm{doub}(x) \,\|\, 01 \,\|\, 1^{s+1}.$$
  A string $u \in 1\Sigma^*$ belongs to $\mathcal{E}(D)$ if and only if $u = \mathrm{code}(M, x, s)$ for some $(M, x, s)$ (uniquely determined, since `01` never occurs as an aligned 2-bit block inside $\mathrm{doub}(\cdot)$ — all aligned 2-bit blocks of $\mathrm{doub}(\cdot)$ are `00` or `11` — so scanning $1^{-1}u$ in consecutive 2-bit blocks uniquely recovers $\mathrm{bin}(M)$, $x$, and $s$) and the alternating oracle Turing machine $M^{\mathcal{E}(D)}(x)$ accepts within $s$ steps.

**Lemma 1 (Well-definedness and local dependence).**
1. For every $(M, x, s)$, $|\mathrm{code}(M, x, s)| = 2|\mathrm{bin}(M)| + 2|x| + s + 6 > s$.
2. Consequently, every oracle query $w$ made by $M^{\mathcal{E}(D)}(x)$ during an execution of at most $s$ steps has length $|w| \le s < |\mathrm{code}(M, x, s)|$. Thus $\mathcal{E}(D)^{=0} = \emptyset$, and for every $m \ge 1$ membership of any length-$m$ string in $\mathcal{E}(D)$ depends only on $D^{=m-1}$ and $\mathcal{E}(D)^{< m}$. In particular, for any length bound $L \ge 1$, the prefix $\mathcal{E}(D)^{\le L}$ depends **only** on $D^{\le L-1}$.

*Proof.* We have $\varepsilon \notin \mathcal{E}(D)$ by definition ($m = 0$). For $m \ge 1$, the strict inequality $|\mathrm{code}(M, x, s)| \ge s + 6 > s$ and clocked finite-horizon ($s$-step) ATM semantics ensure that $M^{\mathcal{E}(D)}(x)$ only queries strings of length $\le s < m$, so $\mathcal{E}(D)^{=m}$ is uniquely determined by $D^{\le m-1}$ by induction on $m = 0, 1, 2, \dots$. $\square$

**Lemma 2 (Universal extended lowness of $\mathcal{E}(D)$).** For *every* $D \subseteq \Sigma^*$ and every $k \ge 2$, $\mathcal{E}(D) \in \mathrm{EL}_k$.

*Proof.* Let $C := \mathcal{E}(D)$. We show $\Sigma_k^{p, C} \subseteq \mathrm{P}^C$ for all $k \ge 1$, and $\mathrm{SAT} \in \mathrm{P}^C$:
1. By induction on $k \ge 1$, every language $L \in \Sigma_k^{p, C}$ is decided by a clocked ATM $M^C$ running in polynomial time $p(|x|)$: for $k = 1$ this is immediate; for $k \ge 2$, writing $L = L(N_1^{L_2})$ with $N_1$ running in time $p_1(|x|)$ and $L_2 \in \Sigma_{k-1}^{p, C}$ decided by a clocked ATM $M_2^C$ in time $p_2(|q|)$ (by the inductive hypothesis), $M^C(x)$ existentially guesses $N_1$'s path and query answers $(q_j, a_j)$, verifies that $N_1$ accepts on that path, branches universally over $j$, and simulates $M_2^C(q_j)$ if $a_j = 1$ or the dual clocked ATM $\overline{M}_2^C(q_j)$ (swapping $\exists \leftrightarrow \forall$ and accept $\leftrightarrow$ reject) if $a_j = 0$, taking $O(p_1(|x|)^2 + p_2(p_1(|x|)))$ alternating steps. A deterministic polynomial-time oracle machine with oracle $C$ computes $u := \mathrm{code}(M, x, p(|x|))$ (of length $O(p(|x|) + |x|)$) and queries $u \in C$. Thus $\Sigma_k^{p, C} \subseteq \mathrm{P}^C$ for all $k \ge 1$.
2. Taking $L = \mathrm{SAT} \in \Sigma_1^p \subseteq \mathrm{P}^C$, we obtain $C \oplus \mathrm{SAT} \le_T^p C$.
3. Combining (1) and (2), for every $k \ge 2$:
   $$\Sigma_k^{p, C} \subseteq \mathrm{P}^C \subseteq \Sigma_{k-1}^{p, C \oplus \mathrm{SAT}} = \Sigma_{k-1}^{p, C} \subseteq \Sigma_k^{p, C}.$$
   Hence $\Sigma_k^{p, C} = \Sigma_{k-1}^{p, C \oplus \mathrm{SAT}}$, so $C = \mathcal{E}(D) \in \mathrm{EL}_k$. $\square$

---

## 3. Stage Construction and Disjointness Communication Lower Bound

We will construct base sets $A_0, B_0 \subseteq \Sigma^*$ in stages and set $A := \mathcal{E}(A_0)$ and $B := \mathcal{E}(B_0)$. By Lemma 2, $A, B \in \mathrm{EL}_k$ for every $k \ge 2$, regardless of $A_0$ and $B_0$.

Define the witness language:
$$L_{A, B} := \bigl\{ 0^n \;\big|\; (\exists x \in \Sigma^n)\bigl[ 00x \in A \oplus B \;\land\; 10x \in A \oplus B \bigr] \bigr\}.$$
By definition of $A \oplus B$ and $\mathcal{E}(\cdot)$, for all $x \in \Sigma^n$, $00x \in A \oplus B \iff 0x \in A \iff x \in A_0$, and $10x \in A \oplus B \iff 0x \in B \iff x \in B_0$. Hence $L_{A, B} \in \mathrm{NP}^{A \oplus B}$, and $0^n \in L_{A, B} \iff A_0^{=n} \cap B_0^{=n} \neq \emptyset$.

Fix an effective enumeration $\{N_i\}_{i \ge 1}$ of all clocked polynomial-time nondeterministic oracle Turing machines viewed as $\mathrm{coNP}$ machines (a string $z$ is accepted by $N_i^O$ iff every computation path of $N_i^O(z)$ accepts), where each machine $N_i$ has explicit polynomial time bound $p_i(n) = n^{c_i} + c_i$ with integer $c_i \ge 1$ independent of the oracle, and every clocked $\mathrm{coNP}$ OTM appears in $\{N_i\}_{i \ge 1}$. Without loss of generality, each step of $N_i$ reads at most one nondeterministic bit and makes at most one oracle query.

Choose a strictly increasing computable sequence of lengths $n_1 < n_2 < n_3 < \cdots$ as follows:
- Start with $n_0 := 1$ and $p_0(1) := 1$.
- For each $i \ge 1$, let $n_i$ be the least integer such that:
  1. $n_i > \max\bigl(n_{i-1}, p_{i-1}(n_{i-1})\bigr)$, and
  2. $2^{n_i} \ge 4 p_i(n_i)$.

Since $c_i \ge 1$, we have $p_i(n_i) = n_i^{c_i} + c_i \ge n_i + 1 \ge 3$ and $p_i(n_i) - 1 \ge 2$ for every $i \ge 1$, and strict monotonicity $n_1 < n_2 < \cdots$ holds unconditionally. We build $A_0 = \bigcup_{i \ge 1} X_i$ and $B_0 = \bigcup_{i \ge 1} Y_i$ inductively, where $X_i, Y_i \subseteq \Sigma^{n_i}$ are chosen at stage $i$ and $A_0, B_0$ contain no strings of lengths outside $\{n_1, n_2, \dots\}$.

### Stage $i$ ($i \ge 1$)

Assume $X_1, \dots, X_{i-1}$ and $Y_1, \dots, Y_{i-1}$ are already fixed. For any candidate pair $(X, Y) \in \mathcal{P}(\Sigma^{n_i}) \times \mathcal{P}(\Sigma^{n_i})$, write $A_0^{(< i)}(X) := (\bigcup_{j < i} X_j) \cup X$ and $B_0^{(< i)}(Y) := (\bigcup_{j < i} Y_j) \cup Y$, and set
$$A^{(i)}(X) := \mathcal{E}\bigl(A_0^{(< i)}(X)\bigr), \qquad B^{(i)}(Y) := \mathcal{E}\bigl(B_0^{(< i)}(Y)\bigr).$$
Note that applying the join definition to $(A \oplus B) \oplus \mathrm{SAT}$ yields
$$(A \oplus B) \oplus \mathrm{SAT} = \{00u \mid u \in A\} \cup \{01u \mid u \in B\} \cup \{1u \mid u \in \mathrm{SAT}\}.$$

**Invariance Claim.** Because $n_{i+1} > p_i(n_i)$ and stages $> i$ only place strings into $A_0, B_0$ of lengths $\ge n_{i+1}$, Lemma 1 (with $L = p_i(n_i) - 1 \ge 2$) implies that for the final oracles $A = \mathcal{E}(A_0)$ and $B = \mathcal{E}(B_0)$,
$$A^{\le p_i(n_i) - 1} = \bigl(A^{(i)}(X_i)\bigr)^{\le p_i(n_i) - 1}, \qquad B^{\le p_i(n_i) - 1} = \bigl(B^{(i)}(Y_i)\bigr)^{\le p_i(n_i) - 1}.$$
Since $N_i^{(A \oplus B) \oplus \mathrm{SAT}}(0^{n_i})$ runs in at most $p_i(n_i)$ steps, every query it makes to $(A \oplus B) \oplus \mathrm{SAT}$ has length at most $p_i(n_i)$, hence queries $A$ or $B$ at length at most $p_i(n_i) - 2 \le p_i(n_i) - 1$. Thus the output of $N_i^{(A \oplus B) \oplus \mathrm{SAT}}(0^{n_i})$ coincides identically with that of $N_i^{(A^{(i)}(X_i) \oplus B^{(i)}(Y_i)) \oplus \mathrm{SAT}}(0^{n_i})$.

**Diagonalization Claim.** There exists a pair $(X_i, Y_i) \in \mathcal{P}(\Sigma^{n_i}) \times \mathcal{P}(\Sigma^{n_i})$ such that
$$[X_i \cap Y_i \neq \emptyset] \;\Longleftrightarrow\; 0^{n_i} \notin L\bigl(N_i^{(A^{(i)}(X_i) \oplus B^{(i)}(Y_i)) \oplus \mathrm{SAT}}\bigr).$$

*Proof of Diagonalization Claim.* Let $n := n_i$, $N := 2^n$, and $p := p_i(n)$ (note $p \ge 3$). Order $\mathcal{P}(\Sigma^n) \times \mathcal{P}(\Sigma^n)$ lexicographically via the canonical $2N$-bit characteristic string of $(X, Y)$.
- **Case 1:** There exists $(X, Y)$ with $X \cap Y \neq \emptyset$ such that $N_i^{(A^{(i)}(X) \oplus B^{(i)}(Y)) \oplus \mathrm{SAT}}(0^n)$ has at least one rejecting path (i.e., $0^n \notin L(N_i^{\dots})$). Choose $(X_i, Y_i)$ to be the lexicographically first such pair $(X, Y)$; done.
- **Case 2:** For every $(X, Y)$ with $X \cap Y \neq \emptyset$, every computation path of $N_i^{(A^{(i)}(X) \oplus B^{(i)}(Y)) \oplus \mathrm{SAT}}(0^n)$ accepts.

  Suppose toward a contradiction that for every disjoint pair $(X, Y)$ ($X \cap Y = \emptyset$), $N_i^{(A^{(i)}(X) \oplus B^{(i)}(Y)) \oplus \mathrm{SAT}}(0^n)$ rejects, i.e., admits at least one rejecting computation path.

  Fix a length-$p$ transcript specification $(w, a) \in \{0,1\}^p \times \{0,1\}^p$, where $w_t$ specifies the nondeterministic transition bit at step $t$ and $a_t$ specifies the oracle answer at step $t$ (required to be $0$ if step $t$ performs no oracle query). Note that $(w, a)$ uniquely determines the entire sequence of configurations, whether step $t$ makes an oracle query $q_t$ to $(A \oplus B) \oplus \mathrm{SAT}$, and whether the computation path accepts or rejects. Partition all query strings $q_t \in \Sigma^*$ into four exhaustive types $(s_t, u_t)$:
  - $q_t = 00u_t$: type $s_t = \text{``A''}$, sub-query $u_t \in \Sigma^*$;
  - $q_t = 01u_t$: type $s_t = \text{``B''}$, sub-query $u_t \in \Sigma^*$;
  - $q_t = 1u_t$: type $s_t = \text{``SAT''}$, sub-query $u_t \in \Sigma^*$;
  - $q_t \in \{\varepsilon, 0\}$: type $s_t = \text{``CONST0''}$ (always answered $0$, since $\varepsilon, 0 \notin (A \oplus B) \oplus \mathrm{SAT}$ for all $X, Y$).

  Call $(w, a)$ a *rejecting transcript* if its final state is rejecting, $a_t = 0$ on every non-query step and every $\text{``CONST0''}$ query, and $a_t = \mathbf{1}[u_t \in \mathrm{SAT}]$ on every $\text{``SAT''}$ query $(s_t = \text{``SAT''}, u_t)$. For each rejecting transcript $(w, a)$, define:
  $$\mathcal{X}_{w,a} := \bigl\{ X \subseteq \Sigma^n \;\big|\; \forall t \text{ with } s_t = \text{``A''},\; \mathbf{1}[u_t \in A^{(i)}(X)] = a_t \bigr\},$$
  $$\mathcal{Y}_{w,a} := \bigl\{ Y \subseteq \Sigma^n \;\big|\; \forall t \text{ with } s_t = \text{``B''},\; \mathbf{1}[u_t \in B^{(i)}(Y)] = a_t \bigr\}.$$
  Because $A^{(i)}(X)$ depends *only* on $X$ (not $Y$) and $B^{(i)}(Y)$ depends *only* on $Y$ (not $X$), and all non-query, $\text{``CONST0''}$, and $\text{``SAT''}$ conditions are already enforced by $(w, a)$ independently of $(X, Y)$, the set of pairs $(X, Y)$ realizing the rejecting transcript $(w, a)$ is precisely the combinatorial rectangle $\mathcal{X}_{w,a} \times \mathcal{Y}_{w,a}$.

  By the Case 2 assumption, no pair $(X, Y) \in \mathcal{X}_{w,a} \times \mathcal{Y}_{w,a}$ can have $X \cap Y \neq \emptyset$. Let
  $$U_{w,a} := \bigcup_{X \in \mathcal{X}_{w,a}} X \subseteq \Sigma^n, \qquad V_{w,a} := \bigcup_{Y \in \mathcal{Y}_{w,a}} Y \subseteq \Sigma^n.$$
  If $z \in U_{w,a} \cap V_{w,a}$, there exist $X \in \mathcal{X}_{w,a}$ with $z \in X$ and $Y \in \mathcal{Y}_{w,a}$ with $z \in Y$, giving $(X, Y) \in \mathcal{X}_{w,a} \times \mathcal{Y}_{w,a}$ with $z \in X \cap Y \neq \emptyset$, a contradiction. Thus $U_{w,a} \cap V_{w,a} = \emptyset$, so every $X \in \mathcal{X}_{w,a}$ is a subset of $U_{w,a}$ and every $Y \in \mathcal{Y}_{w,a}$ is a subset of $\Sigma^n \setminus U_{w,a}$. Hence
  $$|\mathcal{X}_{w,a} \times \mathcal{Y}_{w,a}| \le 2^{|U_{w,a}|} \cdot 2^{N - |U_{w,a}|} = 2^N.$$
  Since there are at most $2^{2p}$ pairs $(w, a) \in \{0,1\}^p \times \{0,1\}^p$, the union of all rejecting rectangles covers at most $2^{2p} \cdot 2^N = 2^{N + 2p}$ disjoint pairs.

  On the other hand, the total number of disjoint pairs $(X, Y) \in \mathcal{P}(\Sigma^n)^2$ with $X \cap Y = \emptyset$ is $3^N$ (each $z \in \Sigma^n$ independently satisfies $(z \in X, z \in Y) \in \{(0,0), (1,0), (0,1)\}$). Because $N = 2^n \ge 4p$ and $p \ge 1$ (so $(3/2)^4 = 81/16 > 4 = 2^2$),
  $$3^N = 2^N \left(\frac{3}{2}\right)^N \ge 2^N \left(\frac{3}{2}\right)^{4p} > 2^N \cdot 4^p = 2^{N + 2p}.$$
  Contradiction! Thus there exists at least one disjoint pair $(X, Y)$ ($X \cap Y = \emptyset$) on which $N_i^{(A^{(i)}(X) \oplus B^{(i)}(Y)) \oplus \mathrm{SAT}}(0^n)$ accepts on all paths. Choose $(X_i, Y_i)$ to be the lexicographically first such pair $(X, Y)$; this completes Stage $i$. $\square$

Finally, each stage $i$ deterministically selects the lexicographically first qualifying pair $(X_i, Y_i)$ from the finite domain $\mathcal{P}(\Sigma^{n_i})^2$ by evaluating bounded-length prefixes of $\mathcal{E}(A_0^{(< i)}(X))$, $\mathcal{E}(B_0^{(< i)}(Y))$, and $\mathrm{SAT}$, so $A_0, B_0$ (and hence $A, B$) are uniquely defined and recursive. By the Invariance and Diagonalization Claims, for every $i \ge 1$,
$$0^{n_i} \in L_{A, B} \iff X_i \cap Y_i \neq \emptyset \iff 0^{n_i} \notin L\bigl(N_i^{(A \oplus B) \oplus \mathrm{SAT}}\bigr).$$
Hence $L_{A, B} \in \mathrm{NP}^{A \oplus B} \setminus \mathrm{coNP}^{(A \oplus B) \oplus \mathrm{SAT}}$. By Fact 1, $A \oplus B \notin \mathrm{EL}_2$. Together with Lemma 2 ($A, B \in \bigcap_{k \ge 2} \mathrm{EL}_k$), this proves the Theorem. $\blacksquare$
