# Solution to `finkel-1712.07945-1blind-borel-gt3`

**Verdict:** **YES** — there exists an $\omega$-language $L_\oplus$ accepted by a (nondeterministic) real-time $1$-blind-counter Büchi automaton (in fact, a $13$-state $1$-counter Büchi VASS without $\lambda$-transitions or positive-test transitions) that is Borel of rank exactly $4 > 3$.

This answers the primary open question of Olivier Finkel, *"Wadge Degrees of $\omega$-Languages of Petri Nets"*, `arXiv:1712.07945v2` (Concluding remarks, `L1232–L1233`), repeated verbatim in Finkel & Skrzypczak, *"On the expressive power of non-deterministic and unambiguous Petri nets over infinite words"*, `arXiv:2107.04025v2` (*Fundamenta Informaticae*, 2021, `L2136`):
> *"In particular, it then remains open to determine whether there exist some $\omega$-languages accepted by 1-blind-counter automata which are Borel of rank greater than $3$, or which could be neither Borel nor ${\bf \Sigma}_1^1$-complete."*

---

## 1. Key Insight & Scope

1. **New $\mathbf{\Pi}^0_3$-complete real-time $1$-BCA $\omega$-language (Theorem 1):** We exhibit an explicit $4$-state real-time $1$-blind-counter Büchi automaton $\mathcal{A}_\Pi$ over $\Gamma = \{\#, d, i, r\}$ whose accepted language $L_\Pi = L(\mathcal{A}_\Pi)$ is $\mathbf{\Pi}^0_3$-complete (and in lightface $\Pi^0_3$). The automaton reads blocks $\# d^{n_k} i^{m_k} r$ deterministically (decrementing on $d$, incrementing on $i$) except on $r$, where it chooses either $+1$ (non-accepting) or $0$ (accepting). If $M_k$ denotes the number of accepting transitions chosen before block $k$, the counter entering block $k$ is $s_k(y) - M_k$ where $s_k(y) = \sum_{j=1}^{k-1}(m_j - n_j + 1)$ depends only on $y$. Consequently, for *every* $y \in (\# d^* i^* r)^\omega$ (including malformed words with $m_k \neq n_k$), $y \in L_\Pi$ if and only if $b_k(y) := s_k(y) - n_k \ge 0$ for all $k \ge 1$ and $\lim_{k \to \infty} b_k(y) = +\infty$.
2. **Real-time $\mathbf{\Sigma}^0_3$-complete $1$-BCA $\omega$-language (Theorem 2):** Following Finkel & Skrzypczak (*Inf. Process. Lett.* 114(5):229–233, 2014, `arXiv:1401.6835`), we record the explicit $\varepsilon$-free ($8$-state real-time) $1$-blind-counter Büchi automaton $\mathcal{A}_\Sigma$ over $\{a, b\}$ accepting a $\mathbf{\Sigma}^0_3$-complete $\omega$-language $L_\Sigma$, with a self-contained proof.
3. **Borel rank $4$ (Corollary 3):** Forming the marked disjoint union $L_\oplus := 0 \cdot L_\Sigma \cup 1 \cdot L_\Pi$ over $\Sigma = \{0, 1, a, b, \#, d, i, r\}$ yields a $13$-state real-time $1$-blind-counter Büchi automaton $\mathcal{A}_\oplus$ with
   $$L_\oplus \in \mathbf{\Delta}^0_4(\Sigma^\omega) \setminus \big(\mathbf{\Sigma}^0_3(\Sigma^\omega) \cup \mathbf{\Pi}^0_3(\Sigma^\omega)\big).$$
   Under the standard definition of Borel rank used throughout descriptive set theory and stated verbatim by Finkel (`arXiv:0806.1413`, `Survey-revised.tex:474–476`: *"a subset of $X^\omega$ is a Borel set of rank $\alpha$ iff it is in ${\bf \Sigma}^0_\alpha \cup {\bf \Pi}^0_\alpha$ but not in $\bigcup_{\gamma < \alpha}({\bf \Sigma}^0_\gamma \cup {\bf \Pi}^0_\gamma)$"*), $L_\oplus$ is a Borel set of rank exactly $4 > 3$. (It is also in $\mathbf{D}_2(\mathbf{\Sigma}^0_3)$ and in the self-dual Wadge degree $\mathbf{\Sigma}^0_3 \oplus \mathbf{\Pi}^0_3$ immediately above $\mathbf{\Sigma}^0_3$ and $\mathbf{\Pi}^0_3$.)

**Remark on scope and remaining questions:**
- The proof establishes the first disjunct of `1712.07945v2` `L1233` (which is the sole remaining question in `2107.04025v2` `L2136`) in $\mathrm{ZFC}$, with no $\lambda$-transitions (hence covering both real-time and general $1$-blind-counter Büchi automata, and both Büchi and Muller acceptance since every Büchi condition is a Muller condition).
- The existence of a $1$-BCA $\omega$-language that is $\mathbf{\Sigma}^0_4$-complete, $\mathbf{\Pi}^0_4$-complete, outside $\mathbf{\Delta}^0_4$ (note: under the minority convention defining rank as $\min\{\alpha : L \in \mathbf{\Delta}^0_{\alpha+1}\}$, sets in $\mathbf{\Delta}^0_4$ would have rank $3$, which is *not* Finkel's definition cited above), or Borel of rank $\ge 5$ remains open.
- The second disjunct of `1712.07945v2` `L1233` (*"or which could be neither Borel nor $\mathbf{\Sigma}^1_1$-complete"*) is not addressed here (note that it is false for all $\mathbf{\Sigma}^1_1$ sets under boldface analytic determinacy, and independent/open for $1$-BCA in $\mathrm{ZFC}$).

---

## 2. Preliminaries

We follow `arXiv:1712.07945v2` (`L395–L468`) verbatim for $k = 1$. Let $\mathbb{N} = \{0, 1, 2, \dots\}$ and $\mathbb{N}_{\ge 1} = \{1, 2, \dots\}$.

A **real-time $1$-blind-counter Büchi automaton** is a $5$-tuple $\mathcal{M} = (K, A, \Delta, q_{\mathrm{in}}, F)$ where $K$ is a finite set of states, $A$ is a finite alphabet, $q_{\mathrm{in}} \in K$ is the initial state, $F \subseteq K$ is the set of accepting states, and
$$\Delta \subseteq K \times A \times \{0, 1\} \times K \times \{-1, 0, +1\}$$
satisfies, for all $q, q' \in K$, $\ell \in A$, and $j \in \{-1, 0, +1\}$:
1. *(Non-negativity)* $(q, \ell, 0, q', j) \in \Delta \implies j \in \{0, +1\}$.
2. *(Blindness / no zero-test)* $(q, \ell, 0, q', j) \in \Delta \implies (q, \ell, 1, q', j) \in \Delta$.

A configuration is $(q, c) \in K \times \mathbb{N}$. For $\ell \in A$, write $\ell : (q, c) \mapsto_{\mathcal{M}} (q', c + j)$ iff $(q, \ell, \operatorname{sgn}(c), q', j) \in \Delta$, where $\operatorname{sgn}(0) = 0$ and $\operatorname{sgn}(c) = 1$ for $c \ge 1$. A **run** of $\mathcal{M}$ on $\sigma = \sigma_1 \sigma_2 \cdots \in A^\omega$ is an infinite sequence $(q_t, c_t)_{t \ge 1}$ of configurations with $(q_1, c_1) = (q_{\mathrm{in}}, 0)$ and $\sigma_t : (q_t, c_t) \mapsto_{\mathcal{M}} (q_{t+1}, c_{t+1})$ for all $t \ge 1$. The run is **accepting** iff $\{q \in K : q_t = q \text{ for infinitely many } t\} \cap F \neq \emptyset$, and $L(\mathcal{M}) \subseteq A^\omega$ is the set of $\omega$-words admitting an accepting run.

**Shorthand:** Write $q \xrightarrow{\ell, j} q'$ to abbreviate:
- the pair $(q, \ell, 0, q', j)$ and $(q, \ell, 1, q', j)$ when $j \in \{0, +1\}$;
- the single tuple $(q, \ell, 1, q', -1)$ when $j = -1$.

Every transition relation defined purely via this shorthand automatically satisfies conditions (1) and (2) above (and in fact contains no positive-test-only transitions with $j \ge 0$, so the machine is a pure $1$-counter Büchi VASS / $1$-place labeled Petri net).

We equip $A^\omega$ with the standard Cantor product topology; open sets have the form $W \cdot A^\omega$ ($W \subseteq A^*$), $\mathbf{\Sigma}^0_1$ is open, $\mathbf{\Pi}^0_1$ is closed, $\mathbf{\Sigma}^0_{n+1}$ is countable unions of $\mathbf{\Pi}^0_n$ sets, $\mathbf{\Pi}^0_{n+1}$ is countable intersections of $\mathbf{\Sigma}^0_n$ sets, and $\mathbf{\Delta}^0_n = \mathbf{\Sigma}^0_n \cap \mathbf{\Pi}^0_n$.

---

## 3. A $\mathbf{\Pi}^0_3$-Complete Real-Time $1$-BCA Language

**Theorem 1.** *Let $\Gamma = \{\#, d, i, r\}$. Define the $4$-state real-time $1$-blind-counter Büchi automaton $\mathcal{A}_\Pi = (K_\Pi, \Gamma, \Delta_\Pi, q_0, F_\Pi)$ by $K_\Pi = \{q_0, q_d, q_i, q_{\mathrm{acc}}\}$, initial state $q_0$, $F_\Pi = \{q_{\mathrm{acc}}\}$, and transition relation $\Delta_\Pi$ consisting of the following transitions:*
- $q_0 \xrightarrow{\#,\, 0} q_d$, $\quad q_{\mathrm{acc}} \xrightarrow{\#,\, 0} q_d$;
- $q_d \xrightarrow{d,\, -1} q_d$;
- $q_d \xrightarrow{i,\, +1} q_i$, $\quad q_i \xrightarrow{i,\, +1} q_i$;
- $q_d \xrightarrow{r,\, +1} q_0$, $\quad q_d \xrightarrow{r,\, 0} q_{\mathrm{acc}}$;
- $q_i \xrightarrow{r,\, +1} q_0$, $\quad q_i \xrightarrow{r,\, 0} q_{\mathrm{acc}}$.

*(Explicitly, $17$ tuples in $\Delta_\Pi$: two for each of the $8$ edges with $j \in \{0, +1\}$, plus $(q_d, d, 1, q_d, -1)$.)*
*Then $L_\Pi := L(\mathcal{A}_\Pi)$ is $\mathbf{\Pi}^0_3$-complete in $\Gamma^\omega$ (and belongs to lightface $\Pi^0_3$).*

### Proof

#### Step 1: Exact combinatorial characterization of $L_\Pi$

Let $\mathcal{R} := (\#\, d^* i^* r)^\omega \subseteq \Gamma^\omega$. Every word $y \in \mathcal{R}$ decomposes uniquely as
$$y = \#\, d^{n_1} i^{m_1} r \cdot \#\, d^{n_2} i^{m_2} r \cdot \#\, d^{n_3} i^{m_3} r \cdots$$
with $n_k, m_k \in \mathbb{N}$ for all $k \ge 1$ (since $\#$ and $r$ strictly delimit each block $\# d^{n_k} i^{m_k} r$, and all $d$'s precede all $i$'s within a block). For $y \in \mathcal{R}$ and each $k \ge 1$, define the integers
$$s_k(y) := \sum_{j=1}^{k-1} (m_j - n_j + 1) \qquad (\text{with } s_1(y) = 0), \qquad b_k(y) := s_k(y) - n_k.$$

**Claim 1.1.** *$L_\Pi \subseteq \mathcal{R}$, and for every $y \in \mathcal{R}$,*
$$y \in L_\Pi \iff \big(\forall k \ge 1,\; b_k(y) \ge 0\big) \;\wedge\; \big(\forall B \in \mathbb{N},\; \exists K \ge 1,\; \forall k \ge K,\; b_k(y) \ge B\big). \tag{1}$$

*Proof of Claim 1.1.* First suppose $\rho$ is an accepting run of $\mathcal{A}_\Pi$ on $y \in \Gamma^\omega$. The run begins in $q_0 \in \{q_0, q_{\mathrm{acc}}\}$. From any state in $\{q_0, q_{\mathrm{acc}}\}$, the only outgoing transition reads $\#$ and moves to $q_d$. From $q_d$, $\mathcal{A}_\Pi$ may stay in $q_d$ on $d$, move to $q_i$ on $i$, or move to $\{q_0, q_{\mathrm{acc}}\}$ on $r$. From $q_i$, $\mathcal{A}_\Pi$ may stay in $q_i$ on $i$, or move to $\{q_0, q_{\mathrm{acc}}\}$ on $r$. All other state-letter pairs have no outgoing transitions. Because $\rho$ is accepting, it visits $q_{\mathrm{acc}}$ infinitely often, so it enters $\{q_0, q_{\mathrm{acc}}\}$ infinitely often (reading $r$ each time, and never remaining in $q_d$ or $q_i$ forever). Hence $y \in (\#\, d^* i^* r)^\omega = \mathcal{R}$.

Now fix $y = \prod_{k=1}^\infty (\#\, d^{n_k} i^{m_k} r) \in \mathcal{R}$. On every letter of $y$ except the $k$-th occurrence of $r$ ($k \ge 1$), $\mathcal{A}_\Pi$ has a unique outgoing transition matching the current state and input letter. On the $k$-th occurrence of $r$ (read from $q_d$ if $m_k = 0$ and from $q_i$ if $m_k \ge 1$), $\mathcal{A}_\Pi$ has a unique binary choice $\delta_k \in \{0, 1\}$:
- $\delta_k = 0$: update counter by $+1 = 1 - \delta_k$ and move to $q_0 \notin F_\Pi$;
- $\delta_k = 1$: update counter by $0 = 1 - \delta_k$ and move to $q_{\mathrm{acc}} \in F_\Pi$.

Given any sequence $(\delta_k)_{k \ge 1} \in \{0, 1\}^{\mathbb{N}_{\ge 1}}$, set $M_k := \sum_{j=1}^{k-1} \delta_j$ for $k \ge 1$ (so $M_1 = 0$ and $M_{k+1} = M_k + \delta_k$). By induction on $k \ge 1$, the deterministic transition sequence determined by $(\delta_1, \dots, \delta_{k-1})$ is a valid (non-blocking) run prefix up to the start of block $k$ iff $M_j \le b_j(y)$ for all $1 \le j \le k - 1$, in which case it reaches a configuration $(p_k, c_k)$ with $p_k \in \{q_0, q_{\mathrm{acc}}\}$ and
$$c_k = s_k(y) - M_k.$$
Indeed, the base case $k = 1$ gives $(q_0, 0) = (q_0, s_1(y) - M_1)$. For the inductive step across block $k$:
- Reading $\#$ from $(p_k, c_k)$ always yields $(q_d, c_k)$.
- Reading $d^{n_k}$ from $(q_d, c_k)$ decrements the counter $n_k$ times (taking $(q_d, d, 1, q_d, -1)$), which avoids blocking iff $c_k \ge n_k$, i.e., iff $s_k(y) - M_k \ge n_k$, i.e., iff $M_k \le b_k(y)$, yielding $(q_d, c_k - n_k)$ with $c_k - n_k \ge 0$.
- Reading $i^{m_k}$ increments the counter $m_k$ times (never blocking), yielding $c_k - n_k + m_k \ge 0$ in state $q_d$ (if $m_k = 0$) or $q_i$ (if $m_k \ge 1$).
- Reading $r$ with choice $\delta_k \in \{0, 1\}$ adds $1 - \delta_k \in \{0, 1\}$ (never blocking), yielding state $p_{k+1} \in \{q_0, q_{\mathrm{acc}}\}$ ($p_{k+1} = q_{\mathrm{acc}} \iff \delta_k = 1$) and counter
  $$c_{k+1} = c_k - n_k + m_k + (1 - \delta_k) = s_k(y) + (m_k - n_k + 1) - (M_k + \delta_k) = s_{k+1}(y) - M_{k+1} \ge 0.$$

Since $q_0, q_d, q_i \notin F_\Pi$ and $p_{k+1} = q_{\mathrm{acc}} \iff \delta_k = 1$, a sequence $(\delta_k)_{k \ge 1}$ yields an accepting run on $y$ iff $M_k \le b_k(y)$ for all $k \ge 1$ and $\delta_k = 1$ for infinitely many $k$, i.e., $\lim_{k \to \infty} M_k = +\infty$.

- **($\Rightarrow$)** If $(\delta_k)_{k \ge 1}$ yields an accepting run on $y$, then for every $k \ge 1$, $b_k(y) \ge M_k \ge M_1 = 0$. Given $B \in \mathbb{N}$, since $\lim_{k \to \infty} M_k = +\infty$, choose $K \ge 1$ with $M_K \ge B$; because $(M_k)$ is nondecreasing, $b_k(y) \ge M_k \ge M_K \ge B$ for all $k \ge K$.
- **($\Leftarrow$)** Suppose the right-hand side of (1) holds. Define $M_1 := 0$ and recursively, for $k \ge 1$,
  $$\delta_k := \begin{cases} 1 & \text{if } \forall j \ge k + 1,\; b_j(y) \ge M_k + 1, \\ 0 & \text{otherwise,} \end{cases} \qquad M_{k+1} := M_k + \delta_k.$$
  We verify by induction on $k \ge 1$ that $M_k \le b_j(y)$ for all $j \ge k$. For $k = 1$, $M_1 = 0 \le b_j(y)$ for all $j \ge 1$. Assuming the claim for $k$, if $\delta_k = 1$ then $M_{k+1} = M_k + 1 \le b_j(y)$ for all $j \ge k + 1$ by definition of $\delta_k$; if $\delta_k = 0$ then $M_{k+1} = M_k \le b_j(y)$ for all $j \ge k + 1$ by the induction hypothesis. In particular, $M_k \le b_k(y)$ for all $k \ge 1$.

  Finally, we verify by induction on $B \in \mathbb{N}$ that there exists $k \ge 1$ with $M_k \ge B$. For $B = 0$, $M_1 = 0$. Given $k_0 \ge 1$ with $M_{k_0} \ge B$, if $M_{k_0} \ge B + 1$ we are done; otherwise $M_{k_0} = B$. By (1), pick $K > k_0$ such that $b_j(y) \ge B + 1$ for all $j \ge K$, and set $k := K - 1 \ge k_0$. If $M_k \ge B + 1$ we are done; otherwise (since $(M_t)$ is nondecreasing) $M_k = B$, so $b_j(y) \ge B + 1 = M_k + 1$ for all $j \ge k + 1 = K$, giving $\delta_k = 1$ and $M_{k+1} = B + 1$. Thus $\lim_{k \to \infty} M_k = +\infty$, so $(\delta_k)_{k \ge 1}$ yields an accepting run on $y$. $\square$

#### Step 2: Upper bound $L_\Pi \in \mathbf{\Pi}^0_3(\Gamma^\omega)$

First, $\mathcal{R} = \bigcap_{t \ge 1} (\#\, d^* i^* r)^t \cdot \Gamma^\omega$ is a countable intersection of open sets, hence $\mathcal{R} \in \mathbf{\Pi}^0_2(\Gamma^\omega)$ (the unique prefix in $(\# d^* i^* r)^t$ ends at the $t$-th occurrence of $r$, so consecutive prefixes strictly extend one another).

For each $k \ge 1$ and $B \in \mathbb{N}$, define the open set
$$F_{k, B} := \bigcup_{\substack{n_1, m_1, \dots, n_k, m_k \in \mathbb{N} \\ \sum_{j=1}^{k-1}(m_j - n_j + 1) - n_k < B}} \big(\#\, d^{n_1} i^{m_1} r \cdots \#\, d^{n_k} i^{m_k} r\big) \cdot \Gamma^\omega \;\in\; \mathbf{\Sigma}^0_1(\Gamma^\omega).$$
For every $y \in \mathcal{R}$, by uniqueness of the block decomposition, $y \in F_{k, B} \iff b_k(y) < B$, so $b_k(y) \ge B \iff y \in \Gamma^\omega \setminus F_{k, B}$. By Claim 1.1,
$$L_\Pi = \mathcal{R} \;\cap\; \Big(\bigcap_{k \ge 1} (\Gamma^\omega \setminus F_{k, 0})\Big) \;\cap\; \Big(\bigcap_{B \in \mathbb{N}} \bigcup_{K \ge 1} \bigcap_{k \ge K} (\Gamma^\omega \setminus F_{k, B})\Big).$$
Each $\Gamma^\omega \setminus F_{k, B}$ is closed ($\mathbf{\Pi}^0_1$), hence $\bigcap_{k \ge K} (\Gamma^\omega \setminus F_{k, B}) \in \mathbf{\Pi}^0_1$, $\bigcup_{K \ge 1} \bigcap_{k \ge K} (\Gamma^\omega \setminus F_{k, B}) \in \mathbf{\Sigma}^0_2$, and $\bigcap_{B \in \mathbb{N}} \bigcup_{K \ge 1} \bigcap_{k \ge K} (\Gamma^\omega \setminus F_{k, B}) \in \mathbf{\Pi}^0_3$. Since $\mathcal{R} \in \mathbf{\Pi}^0_2 \subseteq \mathbf{\Pi}^0_3$, $\bigcap_{k \ge 1}(\Gamma^\omega \setminus F_{k, 0}) \in \mathbf{\Pi}^0_1 \subseteq \mathbf{\Pi}^0_3$, and $\mathbf{\Pi}^0_3$ is closed under finite intersections, $L_\Pi \in \mathbf{\Pi}^0_3(\Gamma^\omega)$. (Moreover, membership of a prefix in $F_{k, B}$ is recursive, so $L_\Pi$ is lightface $\Pi^0_3$.)

#### Step 3: $\mathbf{\Pi}^0_3$-hardness of $L_\Pi$

Consider the canonical $\mathbf{\Pi}^0_3$-complete subset of the Cantor space $\{0, 1\}^{\mathbb{N} \times \mathbb{N}}$ (Kechris, *Classical Descriptive Set Theory*, 1995, §23.A, Theorem 23.1):
$$P_3 := \big\{ x \in \{0, 1\}^{\mathbb{N} \times \mathbb{N}} : \forall p \in \mathbb{N},\; \exists Q \in \mathbb{N},\; \forall q \ge Q,\; x(p, q) = 0 \big\}.$$
*(Self-contained reminder of completeness: for any nonempty countable alphabet $Y$ and $E = \bigcap_{p \in \mathbb{N}} \bigcup_{n \in \mathbb{N}} C_{p, n} \in \mathbf{\Pi}^0_3(Y^\omega)$ with closed sets $C_{p, n}$, replacing $C_{p, n}$ by $\bigcup_{r \le n} C_{p, r}$ gives $C_{p, 0} \subseteq C_{p, 1} \subseteq \cdots$. Write each open complement $Y^\omega \setminus C_{p, n} = \bigcup_{m \in \mathbb{N}} U_{p, n, m}$ as a countable union of clopen sets. For $z \in Y^\omega$ and $p, q \in \mathbb{N}$, set $Q_{p, q}(z) := \min(\{n \le q : \forall m \le q,\; z \notin U_{p, n, m}\} \cup \{q + 1\})$, and define $g(z)(p, q) := 1$ if $q = 0$ or $Q_{p, q}(z) \neq Q_{p, q-1}(z)$, and $0$ otherwise. Each coordinate $g(z)(p, q)$ depends only on membership of $z$ in finitely many clopen sets, so $g : Y^\omega \to \{0, 1\}^{\mathbb{N} \times \mathbb{N}}$ is continuous. If $z \in \bigcup_n C_{p, n}$ with $n_0$ minimal, pick $m_n$ with $z \in U_{p, n, m_n}$ for each $n < n_0$; then $Q_{p, q}(z) = n_0$ for all $q \ge \max(\{n_0\} \cup \{m_n : n < n_0\})$, so $g(z)(p, q) = 0$ for all sufficiently large $q$. If $z \notin \bigcup_n C_{p, n}$, then for every $N \in \mathbb{N}$ we have $Q_{p, q}(z) > N$ for all sufficiently large $q$, so $Q_{p, q}(z) \to \infty$ and $g(z)(p, q) = 1$ for infinitely many $q$. Thus $E = g^{-1}(P_3)$.)*

Let $\pi : \mathbb{N}_{\ge 1} \to \mathbb{N} \times \mathbb{N}$ be the inverse of the shifted Cantor pairing bijection $(p, q) \mapsto \frac{(p+q)(p+q+1)}{2} + p + 1$, and write $\pi(k) = (p_k, q_k)$. Identifying $\{0, 1\}^{\mathbb{N} \times \mathbb{N}}$ homeomorphically with $\{0, 1\}^\omega$ via $\pi$, note that for every $k \ge 1$:
$$k - 1 = \frac{(p_k + q_k)(p_k + q_k + 1)}{2} + p_k \ge p_k \ge 0.$$
Given $x \in \{0, 1\}^{\mathbb{N} \times \mathbb{N}}$, define for each $k \ge 1$:
$$a_k(x) := \begin{cases} p_k & \text{if } x(p_k, q_k) = 1, \\ k - 1 & \text{if } x(p_k, q_k) = 0, \end{cases} \qquad n_k(x) := (k - 1) - a_k(x) \in \{0, 1, \dots, k - 1\},$$
and define $f : \{0, 1\}^{\mathbb{N} \times \mathbb{N}} \to \Gamma^\omega$ by
$$f(x) := \prod_{k=1}^\infty \big(\#\, d^{n_k(x)} i^{n_k(x)} r\big) \in \mathcal{R}.$$
Each block $\# d^{n_k(x)} i^{n_k(x)} r$ has length $2 n_k(x) + 2 \ge 2$ and depends only on the single bit $x(p_k, q_k)$, so the first $k$ letters of $f(x)$ depend only on $(x(\pi(1)), \dots, x(\pi(k)))$; hence $f$ is continuous.

For every $k \ge 1$, since $m_j = n_j = n_j(x)$ for all $j$, we have $s_k(f(x)) = \sum_{j=1}^{k-1} 1 = k - 1$, and therefore
$$b_k(f(x)) = (k - 1) - n_k(x) = a_k(x) \ge 0.$$
By Claim 1.1, $f(x) \in L_\Pi \iff \lim_{k \to \infty} a_k(x) = +\infty$.
- If $x \in P_3$, fix any $B \in \mathbb{N}$. For each $p \in \{0, \dots, B - 1\}$, there are only finitely many $q \in \mathbb{N}$ with $x(p, q) = 1$. Since $\pi$ is a bijection, $S_B := \{k \ge 1 : p_k < B \text{ and } x(p_k, q_k) = 1\}$ is finite. Put $K := \max(\{B + 1\} \cup \{k + 1 : k \in S_B\})$. For all $k \ge K$, either $x(p_k, q_k) = 0$ (so $a_k(x) = k - 1 \ge B$) or $x(p_k, q_k) = 1$ (and $k \notin S_B$ gives $a_k(x) = p_k \ge B$). Hence $\lim_{k \to \infty} a_k(x) = +\infty$, so $f(x) \in L_\Pi$.
- If $x \notin P_3$, pick $p \in \mathbb{N}$ such that $x(p, q) = 1$ for infinitely many $q \in \mathbb{N}$. Because $\pi$ is a bijection, there are infinitely many $k \ge 1$ with $\pi(k) = (p, q)$ and $x(p, q) = 1$, for all of which $a_k(x) = p$. Hence $\lim_{k \to \infty} a_k(x) \neq +\infty$, so $f(x) \notin L_\Pi$.

Thus $P_3 = f^{-1}(L_\Pi)$, so $L_\Pi$ is $\mathbf{\Pi}^0_3$-hard, and by Step 2 it is $\mathbf{\Pi}^0_3$-complete. $\square$

---

## 4. A $\mathbf{\Sigma}^0_3$-Complete Real-Time $1$-BCA Language

For completeness and to make the real-time constraint completely explicit, we give the $\varepsilon$-free realization of Finkel & Skrzypczak (`arXiv:1401.6835`, *IPL* 2014, Theorem 1).

**Theorem 2 (Finkel–Skrzypczak 2014).** *Let $\mathcal{A}_\Sigma = (K_\Sigma, \{a, b\}, \Delta_\Sigma, I, \{F_\Sigma\})$ be the $8$-state real-time $1$-blind-counter Büchi automaton with $K_\Sigma = \{I, I_a, I_b, W_a, W_b, M_a, F_\Sigma, M_b\}$ and transitions:*
- *From $I$:* $I \xrightarrow{a,\, +1} I_a$;
- *From $I_a$:* $I_a \xrightarrow{a,\, +1} I_a$, $\; I_a \xrightarrow{b,\, +1} I_b$, $\; I_a \xrightarrow{a,\, 0} W_a$, $\; I_a \xrightarrow{b,\, 0} W_b$;
- *From $I_b$:* $I_b \xrightarrow{a,\, +1} I_a$, $\; I_b \xrightarrow{b,\, +1} I_b$, $\; I_b \xrightarrow{b,\, 0} W_b$, $\; I_b \xrightarrow{a,\, 0} W_a$, $\; I_b \xrightarrow{a,\, -1} M_a$;
- *From $W_a$:* $W_a \xrightarrow{a,\, 0} W_a$, $\; W_a \xrightarrow{b,\, 0} W_b$;
- *From $W_b$:* $W_b \xrightarrow{b,\, 0} W_b$, $\; W_b \xrightarrow{a,\, 0} W_a$, $\; W_b \xrightarrow{a,\, -1} M_a$;
- *From $M_a$:* $M_a \xrightarrow{a,\, -1} M_a$, $\; M_a \xrightarrow{b,\, +1} F_\Sigma$;
- *From $F_\Sigma$:* $F_\Sigma \xrightarrow{b,\, +1} M_b$, $\; F_\Sigma \xrightarrow{a,\, 0} W_a$, $\; F_\Sigma \xrightarrow{a,\, -1} M_a$;
- *From $M_b$:* $M_b \xrightarrow{b,\, +1} M_b$, $\; M_b \xrightarrow{a,\, 0} W_a$, $\; M_b \xrightarrow{a,\, -1} M_a$.

*Then $L_\Sigma := L(\mathcal{A}_\Sigma)$ is $\mathbf{\Sigma}^0_3$-complete in $\{a, b\}^\omega$ (and belongs to lightface $\Sigma^0_3$).*

### Proof (following `arXiv:1401.6835`)

Note the invariant that every state remembers the last letter read: $\{I_a, W_a, M_a\}$ are entered only on $a$, and $\{I_b, W_b, F_\Sigma, M_b\}$ are entered only on $b$. Let $Z := a^+ b^+ (a^+ b^+)^\omega = (a^+ b^+)^\omega \subseteq \{a, b\}^\omega$ be the $\mathbf{\Pi}^0_2$ set of words starting with $a$ and containing infinitely many $a$'s and $b$'s. Any accepting run starts on $a$ and visits $F_\Sigma$ infinitely often; leaving $F_\Sigma$ to reach $F_\Sigma$ again requires passing through $M_a$ (reading $a$) and then reading $b$, so $L_\Sigma \subseteq Z$.

Write each $w \in Z$ uniquely as $w = a^{n_0} b^{k_0} a^{n_1} b^{k_1} \cdots$ with $n_j, k_j \ge 1$. A run on $w$ first stays in $\{I, I_a, I_b\}$ for some $N \ge 1$ letters (loading counter $N$), finishes the current block $a^{n_r} b^{k_r}$ containing the $N$-th letter without modifying the counter (via $W_a, W_b$, ending in $W_b$, or directly in $I_b$ if the $N$-th letter is the last $b$ of that block), and then at the start of every block $a^{n_j} b^{k_j}$ starting strictly after position $N$ (i.e., $j > r$, equivalently $\sum_{t < j}(n_t + k_t) \ge N$) chooses either to *skip* it (via $a, 0$ into $W_a$, then $W_b$, net counter change $0$, no visit to $F_\Sigma$) or to *use* it (via $a, -1$ into $M_a$ for all $n_j$ letters $a$, then $b, +1$ to $F_\Sigma$ once and $M_b$ for the remaining $k_j - 1$ letters $b$; non-blocking iff current counter $c \ge n_j$, net counter change $k_j - n_j$, visiting $F_\Sigma$ exactly once). Thus $w \in L_\Sigma$ iff there exist $N \ge 1$ and an infinite set $J \subseteq \mathbb{N}$ such that $\sum_{t < j}(n_t + k_t) \ge N$ and $n_j \le N + \sum_{t \in J,\, t < j}(k_t - n_t)$ for all $j \in J$.

- **$\mathbf{\Sigma}^0_3$-hardness:** Take $S_3 := \{0, 1\}^{\mathbb{N} \times \mathbb{N}} \setminus P_3 = \{x : \exists p \in \mathbb{N},\; \exists^\infty q \in \mathbb{N},\; x(p, q) = 1\}$ (or directly $D_3 = \{z \in \mathbb{N}^\omega : \liminf_j z_j < \infty\}$ as in `1401.6835`). Using the shifted Cantor pairing $\pi : \mathbb{N}_{\ge 1} \to \mathbb{N} \times \mathbb{N}$ with $\pi(j + 1) = (p_j, q_j)$ and $x \in \{0, 1\}^{\mathbb{N} \times \mathbb{N}}$, define the continuous map $\Phi(x) := \prod_{j=0}^\infty a^{n_j} b^{n_j}$ where $n_j := p_j + 1$ if $x(p_j, q_j) = 1$ and $n_j := j + 1$ if $x(p_j, q_j) = 0$. Since $k_j = n_j$ for all $j$, the condition for $\Phi(x) \in L_\Sigma$ is $\exists N \ge 1,\; \exists^\infty j,\; n_j \le N$, which holds iff $\exists p,\; \exists^\infty q,\; x(p, q) = 1$, i.e., iff $x \in S_3$. (Equivalently, $\Phi_0(z) = \prod_{j=0}^\infty a^{z_j + 1} b^{z_j + 1}$ reduces $D_3 \subseteq \mathbb{N}^\omega$.)
- **Upper bound $L_\Sigma \in \mathbf{\Sigma}^0_3(\{a, b\}^\omega)$:** Fix $w \in Z$ and $N \ge 1$. Call block $j$ *positive* if $k_j \ge n_j$. Define the deterministic greedy strategy $\rho(N)$: increment on the first $N$ letters, wait until the end of the current block, and then for each subsequent block $j$, use block $j$ iff it is positive and $n_j \le c$ (where $c$ is the counter of $\rho(N)$ entering block $j$). For any accepting run $\rho$ on $w$ with $N$ initial increments: (i) $\rho$ must use infinitely many positive blocks (otherwise after finitely many steps it only uses blocks with $k_j - n_j \le -1$, forcing its counter negative); (ii) by induction on $j$, the counter of $\rho(N)$ entering block $j$ is always $\ge$ the counter of $\rho$ entering block $j$ (skipping non-positive blocks avoids losing tokens; using an affordable positive block gains $k_j - n_j \ge 0$, which is at least what $\rho$ gains whether $\rho$ uses or skips it; if $\rho(N)$ cannot afford a positive block, neither can $\rho$). Hence $\rho(N)$ uses every positive block used by $\rho$, so $\rho(N)$ is accepting. Conversely, if $\rho(N)$ uses infinitely many blocks, it is a valid accepting run of $\mathcal{A}_\Sigma$ on $w$. For fixed $N \ge 1$ and $j \in \mathbb{N}$, whether $\rho(N)$ uses block $j$ depends only on $(n_0, k_0, \dots, n_j, k_j)$, so the set
  $$O_{N, j} := \bigcup \big\{ a^{n_0} b^{k_0} \cdots a^{n_j} b^{k_j} a \cdot \{a, b\}^\omega : n_t, k_t \ge 1,\; \rho(N) \text{ uses block } j \big\}$$
  is open in $\{a, b\}^\omega$ (the trailing $a$ fixes $k_j$ uniquely), and $L_\Sigma = Z \cap \bigcup_{N \ge 1} \bigcap_{i \ge 0} \bigcup_{j \ge i} O_{N, j} \in \mathbf{\Sigma}^0_3(\{a, b\}^\omega)$. $\square$

---

## 5. Proof of Main Result (Borel Rank $4$)

**Corollary 3.** *Let $\Sigma := \{0, 1, a, b, \#, d, i, r\}$ (of size $8$), and let*
$$L_\oplus := 0 \cdot L_\Sigma \;\cup\; 1 \cdot L_\Pi \;\subseteq\; \Sigma^\omega.$$
*Then:*
1. *$L_\oplus$ is accepted by a $13$-state real-time $1$-blind-counter Büchi automaton $\mathcal{A}_\oplus$ over $\Sigma$.*
2. *$L_\oplus \in \mathbf{\Delta}^0_4(\Sigma^\omega) = \mathbf{\Sigma}^0_4(\Sigma^\omega) \cap \mathbf{\Pi}^0_4(\Sigma^\omega)$ (and in fact $L_\oplus \in \mathbf{D}_2(\mathbf{\Sigma}^0_3(\Sigma^\omega))$ and lightface $\Delta^0_4$).*
3. *$L_\oplus \notin \mathbf{\Sigma}^0_3(\Sigma^\omega)$ and $L_\oplus \notin \mathbf{\Pi}^0_3(\Sigma^\omega)$.*

*Consequently, $L_\oplus$ is a Borel $\omega$-language of rank exactly $4 > 3$.*

### Proof

1. Take disjoint state sets $\{q_{\mathrm{init}}\}$, $K_\Sigma$, $K_\Pi$, set $K_\oplus := \{q_{\mathrm{init}}\} \sqcup K_\Sigma \sqcup K_\Pi$ ($1 + 8 + 4 = 13$ states), initial state $q_{\mathrm{init}}$, accepting set $F_\oplus := \{F_\Sigma, q_{\mathrm{acc}}\}$, and transition relation
   $$\Delta_\oplus := \Delta_\Sigma \cup \Delta_\Pi \cup \big\{ q_{\mathrm{init}} \xrightarrow{0,\, 0} I,\;\; q_{\mathrm{init}} \xrightarrow{1,\, 0} q_0 \big\}.$$
   (Explicitly, four new tuples $(q_{\mathrm{init}}, 0, s, I, 0)$ and $(q_{\mathrm{init}}, 1, s, q_0, 0)$ for $s \in \{0, 1\}$.)
   Since $\Delta_\Sigma$, $\Delta_\Pi$, and the two new edges all satisfy non-negativity and blindness, $\mathcal{A}_\oplus$ is a real-time $1$-blind-counter Büchi automaton. Starting from $(q_{\mathrm{init}}, 0)$: on first letter $0$ the unique transition leads to $(I, 0)$, from which only states in $K_\Sigma$ and letters in $\{a, b\}$ are reachable, so the tail $w$ is accepted iff $w \in L_\Sigma$; on first letter $1$ the unique transition leads to $(q_0, 0)$, from which only states in $K_\Pi$ and letters in $\Gamma$ are reachable, so the tail $y$ is accepted iff $y \in L_\Pi$; on any other first letter $\mathcal{A}_\oplus$ blocks immediately. Hence $L(\mathcal{A}_\oplus) = 0 \cdot L_\Sigma \cup 1 \cdot L_\Pi = L_\oplus$.

2. Let $\tau : \Sigma^\omega \to \Sigma^\omega$ be the continuous left-shift $\tau(\sigma_1 \sigma_2 \sigma_3 \cdots) = \sigma_2 \sigma_3 \cdots$. Since $\{a, b\}^\omega$ is closed in $\Sigma^\omega$ and $L_\Sigma \in \mathbf{\Sigma}^0_3(\{a, b\}^\omega)$ by Theorem 2, writing $L_\Sigma = \tilde{L}_\Sigma \cap \{a, b\}^\omega$ for some $\tilde{L}_\Sigma \in \mathbf{\Sigma}^0_3(\Sigma^\omega)$ shows $L_\Sigma \in \mathbf{\Sigma}^0_3(\Sigma^\omega)$. Because $0 \cdot \Sigma^\omega$ is clopen in $\Sigma^\omega$ and $\mathbf{\Sigma}^0_3$ is closed under continuous preimages and finite intersections,
   $$0 \cdot L_\Sigma = \tau^{-1}(L_\Sigma) \cap (0 \cdot \Sigma^\omega) \in \mathbf{\Sigma}^0_3(\Sigma^\omega) \subseteq \mathbf{\Delta}^0_4(\Sigma^\omega).$$
   Symmetrically, since $\Gamma^\omega$ is closed in $\Sigma^\omega$ and $L_\Pi \in \mathbf{\Pi}^0_3(\Gamma^\omega)$ by Theorem 1, $L_\Pi \in \mathbf{\Pi}^0_3(\Sigma^\omega)$ and
   $$1 \cdot L_\Pi = \tau^{-1}(L_\Pi) \cap (1 \cdot \Sigma^\omega) \in \mathbf{\Pi}^0_3(\Sigma^\omega) \subseteq \mathbf{\Delta}^0_4(\Sigma^\omega).$$
   Since $\mathbf{\Delta}^0_4(\Sigma^\omega)$ is closed under finite unions, $L_\oplus = 0 \cdot L_\Sigma \cup 1 \cdot L_\Pi \in \mathbf{\Delta}^0_4(\Sigma^\omega)$. (Explicitly, $L_\oplus = (0 \cdot L_\Sigma \cup 1 \cdot \Sigma^\omega) \setminus (1 \cdot (\Sigma^\omega \setminus L_\Pi)) \in \mathbf{D}_2(\mathbf{\Sigma}^0_3(\Sigma^\omega))$, and the same expression works at lightface $\Delta^0_4$.)

3. Consider the continuous maps $h_0 : \{a, b\}^\omega \to \Sigma^\omega$, $h_0(w) = 0 w$, and $h_1 : \Gamma^\omega \to \Sigma^\omega$, $h_1(y) = 1 y$. Clearly $h_0^{-1}(L_\oplus) = L_\Sigma$ and $h_1^{-1}(L_\oplus) = L_\Pi$.
   - If $L_\oplus \in \mathbf{\Sigma}^0_3(\Sigma^\omega)$, then $L_\Pi = h_1^{-1}(L_\oplus) \in \mathbf{\Sigma}^0_3(\Gamma^\omega)$ by continuity of $h_1$. Since $L_\Pi$ is $\mathbf{\Pi}^0_3$-complete (Theorem 1), this would imply $\mathbf{\Pi}^0_3(\Gamma^\omega) \subseteq \mathbf{\Sigma}^0_3(\Gamma^\omega)$, contradicting the strictness of the Borel hierarchy on the Cantor space $\Gamma^\omega$.
   - If $L_\oplus \in \mathbf{\Pi}^0_3(\Sigma^\omega)$, then $L_\Sigma = h_0^{-1}(L_\oplus) \in \mathbf{\Pi}^0_3(\{a, b\}^\omega)$ by continuity of $h_0$. Since $L_\Sigma$ is $\mathbf{\Sigma}^0_3$-complete (Theorem 2), this would imply $\mathbf{\Sigma}^0_3(\{a, b\}^\omega) \subseteq \mathbf{\Pi}^0_3(\{a, b\}^\omega)$, again a contradiction.

Thus $L_\oplus \in \mathbf{\Sigma}^0_4(\Sigma^\omega) \cup \mathbf{\Pi}^0_4(\Sigma^\omega)$ (indeed $\mathbf{\Delta}^0_4(\Sigma^\omega)$) and $L_\oplus \notin \bigcup_{\gamma < 4} (\mathbf{\Sigma}^0_\gamma(\Sigma^\omega) \cup \mathbf{\Pi}^0_\gamma(\Sigma^\omega)) = \mathbf{\Sigma}^0_3(\Sigma^\omega) \cup \mathbf{\Pi}^0_3(\Sigma^\omega)$. Therefore $L_\oplus$ is a Borel $\omega$-language of rank $4 > 3$. $\square$

*(Remark: Even the Wadge complexity can be pushed to a binary alphabet $\{0, 1\}^\omega$ by replacing the $8$ symbols of $\Sigma$ with the $8$ fixed-length codewords $\{0, 1\}^3$ and expanding each transition into a depth-$3$ decoding tree performing the counter update on the third bit; the resulting language is a homeomorphic copy of $L_\oplus$ inside a closed subspace of $\{0, 1\}^\omega$, still in $\mathbf{\Delta}^0_4 \setminus (\mathbf{\Sigma}^0_3 \cup \mathbf{\Pi}^0_3)$.)*

---

## 6. Verification & Prior-Art Check

- **Computational verification:** `targets/finkel-1712.07945-1blind-borel-gt3/verify.py` (exact integer arithmetic, zero floats, run with `.venv/bin/python -B -W error -u`) independently checks:
  1. The formal $5$-tuple real-time, non-negativity, blindness, and pure-VASS invariants for $\mathcal{A}_\Pi$ ($4$ states, $17$ tuples), $\mathcal{A}_\Sigma$ ($8$ states, $41$ tuples), and $\mathcal{A}_\oplus$ ($13$ states, $62$ tuples).
  2. Exact equivalence between BFS over actual $1$-BCA configurations of $\mathcal{A}_\Pi$ and Claim 1.1's closed-form characterization across thousands of block sequences (including empty $d^0$/$i^0$, $m_k \neq n_k$, negative $b_k$, oscillating $b_k$) plus exhaustive check of all words in $\Gamma^{\le 6}$ (confirming only prefixes of $\mathcal{R}$ stay alive and reach $q_{\mathrm{acc}}$).
  3. The shifted Cantor pairing bijection $\pi$ (on $\mathbb{N}_{\ge 1}$ up to $5000$), the bound $p_k \le k - 1$, the identity $b_k(f(x)) = a_k(x) \in \{0, \dots, k-1\}$, and the greedy witness run $(\delta_k)$ on concrete and random $P_3$ and $\neg P_3$ matrices.
  4. The exact correspondence between $\mathcal{A}_\Sigma$'s real-time runs and `1401.6835`'s 3-stage condition (including greedy dominance of $\rho(N)$ and absence of accepting runs on malformed prefixes).
  5. Disjoint-union routing of $\mathcal{A}_\oplus$.
- **Prior-art check (`2026-12-30`):**
  - `arXiv:1712.07945v2` (`L1232–L1233`) and the journal follow-up `arXiv:2107.04025v2` (`L2136`, Finkel & Skrzypczak, Dec 2021) both leave the existence of a Borel $1$-BCA $\omega$-language of rank $> 3$ explicitly open (and mention only the $\mathbf{\Sigma}^0_3$-complete example of `[FS14]`, `arXiv:1401.6835`, and Skrzypczak's $\mathbf{\Sigma}^1_1$-complete example `[S17]`, `arXiv:1708.09658v2`).
  - `gh search code` on `lefttosolve2/open-math-agents` and `suii00/2026-zushi-math-workshop-public` for `1712.07945`: `0` hits.
  - `arxiv_fetch.py` queries for Finkel and Skrzypczak (2018–2026) and web searches for 1-blind-counter Borel rank / $\mathbf{\Pi}^0_3$-completeness surfaced no prior resolution.
