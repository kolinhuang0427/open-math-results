# Proof: Theorem 7 (`theorem:pumping_refined`) Holds for All $i \ge 0$

## Theorem

Let $f : \Sigma^* \to \mathbb{N} \cup \{\infty\}$ be a recognisable function over $\mathbb{N}_{+,\times} = (\mathbb{N} \cup \{\infty\}, +, \cdot, 0, 1)$, where $\infty + n = \infty$ for all $n \in \mathbb{N} \cup \{\infty\}$, $\infty \cdot 0 = 0$, and $\infty \cdot n = \infty$ for all $n \neq 0$. (The proof works simultaneously for both orderings $\infty = +\infty$ and $\infty = -\infty$.)

Then there exists an integer $N \ge 1$ such that for all words $u, v, w \in \Sigma^*$ with $|v| \ge N$ (in particular $v \neq \epsilon$), there exists a refinement $\hat{u} \cdot \underline{\hat{v}} \cdot \hat{w}$ of $u \cdot \underline{v} \cdot w$ (i.e., $u' \hat{v} w' = v$ with $\hat{v} \neq \epsilon$, $\hat{u} = u u'$, $\hat{w} = w' w$) such that one of the following holds:
1. $f(\hat{u} \cdot \hat{v}^i \cdot \hat{w}) = f(\hat{u} \cdot \hat{v}^{i+1} \cdot \hat{w})$ for every $i \ge 0$; or
2. $f(\hat{u} \cdot \hat{v}^i \cdot \hat{w}) < f(\hat{u} \cdot \hat{v}^{i+1} \cdot \hat{w})$ for every $i \ge 0$.

This answers affirmatively the open question in Mazowiecki & Riveros (*STACS 2018*, *LIPIcs* **96**:50:7) and Chattopadhyay, Mazowiecki, Muscholl & Riveros (*LMCS* **17**(3:7), 2021, §3, `arXiv:2001.06272`).

---

## Step 1: Degenerate Cases and Isolating $\infty$ in the Final Vector

Let $\mathcal{A} = (Q, \Sigma, \{M_a\}_{a \in \Sigma}, I, F)$ be a WA over $\mathbb{N}_{+,\times}$ recognizing $f$, with finite state set $Q$ and finite alphabet $\Sigma$.

- If $Q = \emptyset$, then $f \equiv 0$, so $N = 1$ works with $\hat{u} = u, \hat{v} = v, \hat{w} = w$ (Case 1).
- If $\Sigma = \emptyset$, then no word satisfies $|v| \ge 1$, so $N = 1$ holds vacuously.

Assume henceforth that $Q \neq \emptyset$ and $\Sigma \neq \emptyset$.

**Lemma 1 ($\infty$-isolation).** There exists a WA $\mathcal{B} = (Q', \Sigma, \{M'_a\}_{a \in \Sigma}, I', F')$ recognizing $f$ such that $Q'$ is finite and nonempty, $I' \in \mathbb{N}^{Q'}$, $M'_a \in \mathbb{N}^{Q' \times Q'}$ for every $a \in \Sigma$ (zero $\infty$-entries), and $F' \in (\mathbb{N} \cup \{\infty\})^{Q'}$.

*Proof.* Define two automata on state sets $Q$ and $Q_0 \sqcup Q_1$ (disjoint copies of $Q$, with $|Q'| = 3|Q|$):
- $\mathcal{A}'$ has state set $Q$ and is obtained from $\mathcal{A}$ by replacing every $\infty$-entry in $I$, $M_a$, and $F$ by $0$.
- $\mathcal{A}^\infty$ has state set $Q_0 \sqcup Q_1$ (writing $q_0 \in Q_0$, $q_1 \in Q_1$ for the copies of $q \in Q$), with:
  - $I^\infty(q_0) = 1$ if $I(q) \in \mathbb{N}_{>0}$, $I^\infty(q_1) = 1$ if $I(q) = \infty$, and $0$ otherwise;
  - for each $a \in \Sigma$ and $p, q \in Q$: $M_a^\infty(p_0, q_0) = 1$ if $M_a(p, q) \in \mathbb{N}_{>0}$; $M_a^\infty(p_0, q_1) = 1$ if $M_a(p, q) = \infty$; $M_a^\infty(p_1, q_1) = 1$ if $M_a(p, q) \neq 0$; and all other entries $0$;
  - $F^\infty(q_0) = \infty$ if $F(q) = \infty$ (else $0$), and $F^\infty(q_1) = \infty$ if $F(q) \neq 0$ (else $0$).

For every word $w = a_1 \cdots a_k \in \Sigma^*$:
- Every accepting run $\rho$ of $\mathcal{A}$ on $w$ either uses no $\infty$-weight (in which case it is an accepting run of $\mathcal{A}'$ with the exact same finite weight $|\rho| \in \mathbb{N}$, and conversely every accepting run of $\mathcal{A}'$ is an $\infty$-free accepting run of $\mathcal{A}$), or uses at least one $\infty$-weight in $I$, some $M_{a_j}$, or $F$.
- By induction on $k$, $\mathcal{A}^\infty$ has a run from an initial state to $q_0$ on $w$ iff $\mathcal{A}$ has an $\infty$-free run from an initial state to $q$ on $w$, and has a run from an initial state to $q_1$ on $w$ iff $\mathcal{A}$ has a run from an initial state to $q$ on $w$ whose initial weight or at least one transition weight is $\infty$.
  - Base $k = 0$: immediate from $I^\infty$.
  - Step $k \to k+1$: a run reaching $q_0$ must come from some $p_0$ via $M_{a_{k+1}}(p, q) \in \mathbb{N}_{>0}$; a run reaching $q_1$ comes either from some $p_0$ via $M_{a_{k+1}}(p, q) = \infty$ or from some $p_1$ via $M_{a_{k+1}}(p, q) \neq 0$.
- Consequently, $\mathcal{A}^\infty$ has an accepting run on $w$ iff $\mathcal{A}$ has an accepting run on $w$ containing an $\infty$-weight. Since every nonzero value of $F^\infty$ is $\infty$ and $\infty + \infty = \infty$, we have $\llbracket \mathcal{A}^\infty \rrbracket(w) = \infty$ if $\mathcal{A}$ has an $\infty$-weighted accepting run on $w$, and $0$ otherwise.
- Taking $\mathcal{B} = \mathcal{A}' \sqcup \mathcal{A}^\infty$ (block-diagonal transition matrices, concatenated initial and final vectors), we obtain $\llbracket \mathcal{B} \rrbracket(w) = \llbracket \mathcal{A}' \rrbracket(w) + \llbracket \mathcal{A}^\infty \rrbracket(w)$. If $\mathcal{A}$ has an $\infty$-weighted accepting run on $w$, then $\llbracket \mathcal{A} \rrbracket(w) = \infty$ and $\llbracket \mathcal{B} \rrbracket(w) = \llbracket \mathcal{A}' \rrbracket(w) + \infty = \infty$ (for both $\infty = +\infty$ and $\infty = -\infty$). Otherwise, $\llbracket \mathcal{A}^\infty \rrbracket(w) = 0$ and $\llbracket \mathcal{B} \rrbracket(w) = \llbracket \mathcal{A}' \rrbracket(w) = \llbracket \mathcal{A} \rrbracket(w)$. $\square$

Rename $\mathcal{B}$ back to $(Q, \Sigma, \{M_a\}_{a \in \Sigma}, I, F)$, so $I \in \mathbb{N}^Q$, $M_a \in \mathbb{N}^{Q \times Q}$, and $F \in (\mathbb{N} \cup \{\infty\})^Q$.

---

## Step 2: A Finite Prefix-Closed Tree of Non-Good Words

Let $\mathbb{B} = (\{0,1\}, \vee, \wedge, 0, 1)$ be the Boolean semiring, and let $\pi : \mathbb{N}^{Q \times Q} \to \mathbb{B}^{Q \times Q}$ be the entrywise projection given by $\pi(M)(p, q) = 0$ if $M(p, q) = 0$ and $1$ if $M(p, q) \ge 1$. Since all entries are nonnegative integers, $\pi$ is a monoid homomorphism: $\pi(I_Q) = I_Q$ and $\pi(AB) = \pi(A)\pi(B)$ for all $A, B \in \mathbb{N}^{Q \times Q}$.

Write $A \le B$ for the entrywise partial order on $\mathbb{N}^{Q \times Q}$ (i.e., $A(p, q) \le B(p, q)$ for all $p, q \in Q$).

**Definition (good word).** A word $v = a_1 \cdots a_n \in \Sigma^*$ is *good* if there exist indices $1 \le l < r \le n - 1$ such that, letting
$$P = M_{a_1 \cdots a_l}, \qquad D = M_{a_{l+1} \cdots a_r}, \qquad R = M_{a_{r+1} \cdots a_n},$$
the following three conditions hold:
1. $P \le P D$ (entrywise in $\mathbb{N}^{Q \times Q}$),
2. $\pi(P) = \pi(P D)$ (in $\mathbb{B}^{Q \times Q}$),
3. $\pi(D) \cdot \pi(R) = \pi(R)$ (in $\mathbb{B}^{Q \times Q}$).

Let $T = \{v \in \Sigma^* : v \text{ is not good}\}$.

*(Remark: Adding a fourth condition $\pi(D)^2 = \pi(D)$ — forcing $\hat{v}$ to be Boolean-idempotent — leaves Lemma 2 and its proof completely unchanged, since $E^2 = E$ already holds in the proof below.)*

**Lemma 2 (finiteness of $T$).** The set $T$ is nonempty, prefix-closed, and finite.

*Proof.*
- **Nonempty:** Every word of length $\le 2$ (in particular $\epsilon$) has no indices $1 \le l < r \le n - 1$, so it belongs to $T$.
- **Prefix-closed:** Suppose $v' = a_1 \cdots a_m$ is a prefix of $v = a_1 \cdots a_n$ ($m \le n$) and $v'$ is good, witnessed by $1 \le l < r \le m - 1$ with $P = M_{a_1 \cdots a_l}$, $D = M_{a_{l+1} \cdots a_r}$, and $R' = M_{a_{r+1} \cdots a_m}$. Setting $s = a_{m+1} \cdots a_n$ and $R = M_{a_{r+1} \cdots a_n} = R' M_s$, we still have $1 \le l < r \le n - 1$, conditions (1) and (2) depend only on $P$ and $D$, and condition (3) holds because $\pi(D)\pi(R) = \pi(D)\pi(R')\pi(M_s) = \pi(R')\pi(M_s) = \pi(R)$. Thus $v$ is good. By contraposition, $v \in T \implies v' \in T$.
- **No infinite path:** Suppose for contradiction that there exists an infinite word $a_1 a_2 a_3 \cdots \in \Sigma^\omega$ such that every finite prefix $a_1 \cdots a_n$ belongs to $T$.
  1. Color every 2-element subset $\{i, j\} \subseteq \mathbb{N}_{\ge 1}$ ($i < j$) by $c(i, j) = \pi(M_{a_{i+1} \cdots a_j}) \in \mathbb{B}^{Q \times Q}$. Because $Q$ is finite, $\mathbb{B}^{Q \times Q}$ is finite (size $2^{|Q|^2}$). By the infinite Ramsey theorem, there exist an infinite strictly increasing sequence $1 \le i_1 < i_2 < i_3 < \cdots$ and a matrix $E \in \mathbb{B}^{Q \times Q}$ such that $c(i_s, i_t) = E$ for all $1 \le s < t$. In particular,
     $$E^2 = c(i_1, i_2) \cdot c(i_2, i_3) = \pi(M_{a_{i_1+1}\cdots a_{i_2}} M_{a_{i_2+1}\cdots a_{i_3}}) = \pi(M_{a_{i_1+1}\cdots a_{i_3}}) = c(i_1, i_3) = E.$$
  2. By the pigeonhole principle applied to the map $s \mapsto \pi(M_{a_1 \cdots a_{i_s}}) \in \mathbb{B}^{Q \times Q}$ (finite codomain), there exist an infinite subsequence $j_1 < j_2 < j_3 < \cdots$ of $(i_s)_{s \ge 1}$ and a matrix $F_0 \in \mathbb{B}^{Q \times Q}$ such that $\pi(M_{a_1 \cdots a_{j_k}}) = F_0$ for all $k \ge 1$.
  3. Apply Dickson's lemma to the infinite sequence $(M_{a_1 \cdots a_{j_k}})_{k \ge 1}$ in $\mathbb{N}^{Q \times Q}$ (ordered entrywise): every infinite sequence $(u_t)_{t \ge 1}$ in $\mathbb{N}$ contains an infinite non-decreasing subsequence (define a *tail minimum* to be an index $t$ with $u_t \le u_{t'}$ for all $t' \ge t$; given any $t_0$, the well-ordering of $\mathbb{N}$ yields an index $t \ge t_0$ minimizing $u_t$ over $\{u_{t'} : t' \ge t_0\}$, which is a tail minimum; repeating from $t + 1$ produces infinitely many tail minima $t_1 < t_2 < \cdots$, satisfying $u_{t_1} \le u_{t_2} \le \cdots$). Applying this refinement once for each of the $|Q|^2$ matrix entries yields an infinite subsequence $(M_{a_1 \cdots a_{j_{k_t}}})_{t \ge 1}$ on which every entry is non-decreasing; picking $1 \le k_1 < k_2$ from this final subsequence gives $M_{a_1 \cdots a_{j_{k_1}}} \le M_{a_1 \cdots a_{j_{k_2}}}$ entrywise.
  4. Set $l = j_{k_1}$, $r = j_{k_2}$, and $n = j_{k_2+1}$. Then $1 \le j_1 \le l < r < n$, so $1 \le l < r \le n - 1$. Letting $P = M_{a_1 \cdots a_l}$, $D = M_{a_{l+1} \cdots a_r}$, and $R = M_{a_{r+1} \cdots a_n}$, we have $PD = M_{a_1 \cdots a_r}$ and:
     - (1) $P \le PD$ entrywise (by step 3);
     - (2) $\pi(P) = F_0 = \pi(PD)$ (by step 2);
     - (3) $\pi(D) = c(j_{k_1}, j_{k_2}) = E$ and $\pi(R) = c(j_{k_2}, j_{k_2+1}) = E$ (since $(j_k)$ is a subsequence of $(i_s)$), so $\pi(D)\pi(R) = E^2 = E = \pi(R)$ (by step 1).
     Thus $a_1 \cdots a_n$ is good, contradicting $a_1 \cdots a_n \in T$.
- **Finite:** $T$ is a prefix-closed tree over the finite alphabet $\Sigma$ (each node has at most $|\Sigma|$ children) with no infinite path. By Kőnig's lemma, $T$ is finite. $\square$

Define $N = 1 + \max\{|v| : v \in T\}$. Then $N \ge 3$ and $N$ depends only on $\{M_a\}_{a \in \Sigma}$ (independent of $I$, $F$, $u$, and $w$). *(Note: $N$ is even computable by breadth-first search over $T$, which is guaranteed to terminate by Lemma 2.)*

---

## Step 3: Proving the Pumping Dichotomy for All $i \ge 0$

Let $u, v, w \in \Sigma^*$ with $|v| \ge N$. Write $v = a_1 \cdots a_n$ ($n \ge N$). Since $n > \max_{t \in T} |t|$, we have $v \notin T$, so $v$ is good. Fix indices $1 \le l < r \le n - 1$ witnessing that $v$ is good, and define:
$$\hat{u} = u \cdot (a_1 \cdots a_l), \qquad \hat{v} = a_{l+1} \cdots a_r, \qquad \hat{w} = (a_{r+1} \cdots a_n) \cdot w.$$
Since $l < r$, we have $\hat{v} \neq \epsilon$, and $\hat{u} \cdot \underline{\hat{v}} \cdot \hat{w}$ is a valid refinement of $u \cdot \underline{v} \cdot w$ (with $u' = a_1 \cdots a_l$ and $w' = a_{r+1} \cdots a_n$).

Set $P = M_{a_1 \cdots a_l} \in \mathbb{N}^{Q \times Q}$, $D = M_{\hat{v}} \in \mathbb{N}^{Q \times Q}$, $R = M_{a_{r+1} \cdots a_n} \in \mathbb{N}^{Q \times Q}$, $x_0^T = I^T M_u \in \mathbb{N}^Q$, $x^T = x_0^T P \in \mathbb{N}^Q$, and $z = M_w F \in (\mathbb{N} \cup \{\infty\})^Q$, $y = R z \in (\mathbb{N} \cup \{\infty\})^Q$. By associativity of matrix multiplication over the semiring $\mathbb{N}_{+,\times}$, for **every** integer $i \ge 0$ (with $D^0 = I_Q$):
$$f(\hat{u} \cdot \hat{v}^i \cdot \hat{w}) = I^T M_u P D^i R M_w F = x^T D^i y.$$

First observe two support-invariance facts valid for **every** $i \ge 0$:
- **(S1) $\pi(P D^i) = \pi(P)$ for all $i \ge 0$.** By induction on $i$: for $i = 0$, $\pi(P I_Q) = \pi(P)$; for $i \to i+1$, $\pi(P D^{i+1}) = \pi(P D^i)\pi(D) = \pi(P)\pi(D) = \pi(PD) = \pi(P)$ by condition (2). Consequently, since $x_0 \in \mathbb{N}^Q$, for every $q \in Q$ and every $i \ge 0$:
  $$(x^T D^i)(q) = 0 \iff \forall p \in Q,\; x_0(p) = 0 \lor (PD^i)(p, q) = 0 \iff \forall p \in Q,\; x_0(p) = 0 \lor P(p, q) = 0 \iff x(q) = 0.$$
- **(S2) $\pi(D^i R) = \pi(R)$ for all $i \ge 0$.** By induction on $i$: for $i = 0$, $\pi(I_Q R) = \pi(R)$; for $i \to i+1$, $\pi(D^{i+1} R) = \pi(D)\pi(D^i R) = \pi(D)\pi(R) = \pi(R)$ by condition (3). Consequently, since $0 \cdot \infty = 0$ and all terms lie in $\mathbb{N} \cup \{\infty\}$ with no cancellation, for every $q \in Q$ and every $i \ge 0$:
  $$(D^i y)(q) = ((D^i R) z)(q) = 0 \iff \forall t \in Q,\; (D^i R)(q, t) = 0 \lor z(t) = 0 \iff \forall t \in Q,\; R(q, t) = 0 \lor z(t) = 0 \iff y(q) = 0.$$

Next, by condition (1), $P \le PD$ entrywise. Since $x_0 \in \mathbb{N}^Q$ is nonnegative and finite, for every $q \in Q$:
$$(x^T D)(q) = \sum_{p \in Q} x_0(p)(PD)(p, q) \ge \sum_{p \in Q} x_0(p) P(p, q) = x(q).$$
Define $\Delta \in \mathbb{N}^Q$ by $\Delta(q) = (x^T D)(q) - x(q) \ge 0$, so $x^T D = x^T + \Delta$ in $\mathbb{N}^Q$. By distributivity over $\mathbb{N}_{+,\times}$ (using $0 \cdot \infty = 0$ and finiteness of $x, \Delta, D^i$), for **every** $i \ge 0$:
$$f(\hat{u} \cdot \hat{v}^{i+1} \cdot \hat{w}) = x^T D^{i+1} y = (x^T D) D^i y = (x^T + \Delta) D^i y = x^T D^i y + \Delta D^i y = f(\hat{u} \cdot \hat{v}^i \cdot \hat{w}) + \Delta D^i y. \tag{$\ast$}$$

Note also that $x^T D^i \ge x^T$ componentwise for every $i \ge 0$: $x^T D^0 = x^T$, and if $x^T D^i \ge x^T$, then multiplying $x^T D = x^T + \Delta \ge x^T$ on the right by $D^i \in \mathbb{N}^{Q \times Q}$ gives $x^T D^{i+1} = (x^T D) D^i \ge x^T D^i \ge x^T$.

We now split into three exhaustive cases on $x^T y$ and $\Delta y$ (both evaluated in $\mathbb{N}_{+,\times}$):

- **Case 1: $x^T y = \infty$.**
  Then there exists $s \in Q$ with $x(s) > 0$ and $y(s) = \infty$. For every $i \ge 0$, $(x^T D^i)(s) \ge x(s) > 0$, so the summand $(x^T D^i)(s) \cdot y(s)$ equals $\infty$, whence $x^T D^i y = \infty$ (since $\infty + n = \infty$ for all $n \in \mathbb{N} \cup \{\infty\}$). Thus $f(\hat{u}\hat{v}^i\hat{w}) = \infty = f(\hat{u}\hat{v}^{i+1}\hat{w})$ for every $i \ge 0$ (both for $\infty = +\infty$ and for $\infty = -\infty$).

- **Case 2: $x^T y \in \mathbb{N}$ (finite) and $\Delta y = 0$.**
  Since $\Delta y = \sum_{q \in Q} \Delta(q) y(q) = 0$ with all terms in $\mathbb{N} \cup \{\infty\}$, for every $q \in Q$ either $\Delta(q) = 0$ or $y(q) = 0$. By **(S2)**, whenever $y(q) = 0$ we have $(D^i y)(q) = 0$ for every $i \ge 0$. Hence $\Delta D^i y = \sum_{q \in Q} \Delta(q)(D^i y)(q) = 0$ for every $i \ge 0$. By $(\ast)$, $f(\hat{u}\hat{v}^{i+1}\hat{w}) = f(\hat{u}\hat{v}^i\hat{w})$ for every $i \ge 0$.

- **Case 3: $x^T y \in \mathbb{N}$ (finite) and $\Delta y \neq 0$.**
  Since $x^T y \in \mathbb{N}$, for every $q \in Q$ with $y(q) = \infty$ we must have $x(q) = 0$. By **(S1)**, this implies $(x^T D^i)(q) = 0$ for every $i \ge 0$ and every $q \in Q$ with $y(q) = \infty$. Therefore, for every $i \ge 0$, every term $(x^T D^i)(q) \cdot y(q)$ is in $\mathbb{N}$ (finite), so
  $$f(\hat{u} \cdot \hat{v}^i \cdot \hat{w}) = x^T D^i y \in \mathbb{N} \qquad \text{for every } i \ge 0.$$
  In particular, by $(\ast)$ applied to $i$ and $i+1$, $x^T D^{i+1} y = x^T D^i y + \Delta D^i y \in \mathbb{N}$, so $\Delta D^i y \in \mathbb{N}$ (finite!) for every $i \ge 0$. (Equivalently, $\Delta(q) = 0$ for all $q$ with $y(q) = \infty$.)
  Moreover, since $\Delta y \neq 0$, there exists $q_0 \in Q$ with $\Delta(q_0) \ge 1$ and $y(q_0) \neq 0$. By **(S2)**, $(D^i y)(q_0) \neq 0$ for every $i \ge 0$. Since $\Delta(q_0) (D^i y)(q_0)$ is a summand of the finite integer $\Delta D^i y \in \mathbb{N}$, it is a finite positive integer $\ge 1$, so $\Delta D^i y \ge 1$ for every $i \ge 0$. Therefore, by $(\ast)$,
  $$f(\hat{u} \cdot \hat{v}^i \cdot \hat{w}) < f(\hat{u} \cdot \hat{v}^i \cdot \hat{w}) + \Delta D^i y = f(\hat{u} \cdot \hat{v}^{i+1} \cdot \hat{w}) \qquad \text{for every } i \ge 0.$$

In all three cases, either condition (1) or condition (2) holds for every $i \ge 0$. $\blacksquare$

---

## Remarks

1. **Independence from $I$, $F$, $u$, $w$:** Like Remark 13 of *STACS 2018* (`Remark~\ref{remark:pluslemma}` in *LMCS 2021*), the constant $N$ and the refinement $\hat{u} \cdot \underline{\hat{v}} \cdot \hat{w}$ depend only on the transition matrices $\{M_a\}_{a \in \Sigma}$ of $\mathcal{B}$ (not on $I$, $F$, $u$, or $w$). Note that unlike the original $N = \max\{|Q|, K\}$, our $N$ depends on the integer weights in $\{M_a\}_{a \in \Sigma}$ rather than solely on the finite monoid $\mathbb{B}_\infty^{Q \times Q}$.
2. **Why `lemma:nat-idempotent` alone failed at $i = 0$:** The paper's proof fixes an idempotent factor $D = M_{\hat{v}}$ via `lemma:ramsey` and bounds $i \ge |Q|$ inside `lemma:nat-idempotent`, which genuinely fails at $i = 1$ and $i = 2$ (e.g., $D_1 = \begin{pmatrix}2&1&0\\0&0&0\\1&2&0\end{pmatrix}$ is Boolean-idempotent yet $D_1^k(2,1) = 2, 1, 2, 4, 8$ for $k = 1, \dots, 5$, and the $5 \times 5$ Boolean-idempotent matrix $D_2$ in `verify.py` has $D_2^2(0,4) > D_2^3(0,4) < D_2^4(0,4) < D_2^5(0,4)$). Enforcing entrywise prefix monotonicity $P \le PD$ together with support stability $\pi(P) = \pi(PD)$ and $\pi(D)\pi(R) = \pi(R)$ bypasses the non-stable transient completely.
3. **Compatibility with Example 1 ($f_2(w) = \min(|w|_a, |w|_b)$):** The proof does not contradict Example 1 (`ex:unambiguous`), which shows $f_2$ fails Theorem 7 for $i \ge N$ (and hence also for $i \ge 0$).
4. **Computability:** Since $T$ is finite and prefix-closed, BFS over $\Sigma^*$ terminates and outputs the exact minimal threshold $N = 1 + \max_{v \in T} |v|$ for any given $\{M_a\}_{a \in \Sigma}$.
