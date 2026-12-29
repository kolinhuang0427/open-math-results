# Effective Construction of the Backward Reachability Set for Strongly Normed MPDAs

We settle **Bullet 5** of §9 Conclusions (VoR p. 28, `main.tex:2104–2105`) of W. Czerwiński, P. Hofman, and S. Lasota, *Reachability Problem for Weak Multi-Pushdown Automata*, *Logical Methods in Computer Science* **9**(3:13):1–29, 2013 (`arXiv:1308.3996`, `doi:10.2168/LMCS-9(3:13)2013`):

> "Finally, we do not know whether the construction of backward reachability set of a regular set for strongly normed MPDAs, even in the weak case, could be performed effectively."

We prove that the backward reachability set $\mathrm{Pre}^*_{\mathcal{A}}(L)$ of any regular set of configurations $L$ is **effectively computable** as a regular set (explicit finite union of products of regular word languages, equivalently tuples of NFAs with accepting tuple sets per state) for **all** strongly normed multi-pushdown automata $\mathcal{A}$ — both **weak** and **unrestricted**.

*(Scope note: Strong normedness is assumed as a promise on the input MPDA, matching the statement of the open problem and Theorem `thm:decid_mpda` of Czerwiński–Hofman–Lasota 2013 [CHL13]. No elementary complexity bound is claimed. Non-strongly-normed MPDAs and relaxed regular sets are not covered.)*

---

## 1. Preliminaries & Definitions (Matching CHL13 §2–§3)

A $k$-stack **multi-pushdown automaton (MPDA)** is $\mathcal{A} = (Q, k, (\Sigma_j)_{j=1}^k, \delta)$ where $Q$ is a finite set of control states, $\Sigma_1, \dots, \Sigma_k$ are pairwise-disjoint finite stack alphabets (assumed w.l.o.g. disjoint by tagging symbols with their stack index), and $\delta$ is a finite set of transition rules of the form
$$(r, X) \longrightarrow (r', \alpha_1, \dots, \alpha_k)$$
with $r, r' \in Q$, $X \in \Sigma_i$ for some $i \in \{1, \dots, k\}$, and $\alpha_j \in \Sigma_j^*$ for all $j \in \{1, \dots, k\}$. (Input labels are omitted as they are irrelevant to reachability.) A rule applies to $(r, \beta_1, \dots, \beta_k)$ iff $\beta_i = X \gamma$ (words are written **top-to-bottom**, left = top, right = bottom), yielding $(r', \alpha_1 \beta_1, \dots, \alpha_i \gamma, \dots, \alpha_k \beta_k)$. Let $\leadsto_{\mathcal{A}}$ denote the reflexive-transitive closure of $\to_{\mathcal{A}}$.

- $\mathcal{A}$ is **strongly normed** if for every state $r \in Q$ and every configuration $(r, \beta_1, \dots, \beta_k)$, there is a path $(r, \beta_1, \dots, \beta_k) \leadsto_{\mathcal{A}} (r, \varepsilon, \dots, \varepsilon)$ using **only state-preserving** transitions (transitions whose source and target state are both $r$).
- A **regular set** of configurations $L \subseteq Q \times \Sigma_1^* \times \dots \times \Sigma_k^*$ is given, for each $q \in Q$, by a tuple of finite automata $(\mathcal{B}_{q,1}, \dots, \mathcal{B}_{q,k})$ over $(\Sigma_1, \dots, \Sigma_k)$ (with state sets $S_{q,j}$ and initial state sets $I_{q,j} \subseteq S_{q,j}$) together with an accepting tuple set $F_q \subseteq S_{q,1} \times \dots \times S_{q,k}$: $(q, u_1, \dots, u_k) \in L$ iff there exist $(s_j) \in \prod_j I_{q,j}$ and $(t_j) \in F_q$ such that each $\mathcal{B}_{q,j}$ has a run from $s_j$ to $t_j$ on $u_j$. (We assume $\varepsilon$-transitions in each $\mathcal{B}_{q,j}$ are eliminated beforehand by standard $\varepsilon$-closure.) We write $L_q := \{u \in \prod_j \Sigma_j^* \mid (q, u) \in L\}$.
- For any finite alphabet $\Sigma$, $\sqsubseteq_H$ denotes the **Higman subword order** on $\Sigma^*$ ($u \sqsubseteq_H v$ iff $u$ is obtained from $v$ by deleting zero or more letters). For $I \subseteq \{1, \dots, k\}$, let $\mathbf{W}_I := \prod_{i \in I} \Sigma_i^*$ with componentwise order $w' \sqsubseteq_H w \iff \forall i \in I,\, w'_i \sqsubseteq_H w_i$ (for $I = \emptyset$, $\mathbf{W}_\emptyset = \{()\}$ is the trivial $1$-element poset). For $M \subseteq \mathbf{W}_I$, write $\uparrow M := \{w \in \mathbf{W}_I \mid \exists v \in M,\, v \sqsubseteq_H w\}$.
- A path $\pi : (p, x) \leadsto_{\mathcal{A}} (q, y)$ is **fully active** if every symbol occurrence in the initial stack tuple $x = (x_1, \dots, x_k)$ is popped by some transition along $\pi$ (equivalently, some descendant of every symbol occurrence in $x$ participates in a transition; the $0$-step path $(p, \varepsilon, \dots, \varepsilon) \leadsto_{\mathcal{A}} (p, \varepsilon, \dots, \varepsilon)$ is vacuously fully active).

*(Note on product monoid representation: For each $q \in Q$ and $j \in \{1, \dots, k\}$, let $M_{q,j}$ be the finite transition monoid of $\mathcal{B}_{q,j}$, consisting of all Boolean relations $R \subseteq S_{q,j} \times S_{q,j}$ reachable by words in $\Sigma_j^*$ under relation composition, with identity $I_{S_{q,j}} = \{(s, s) \mid s \in S_{q,j}\}$, and let $h_{q,j} : \Sigma_j^* \to M_{q,j}$ map each word $u$ to $\{(s, t) \mid s \xrightarrow{u}_{\mathcal{B}_{q,j}} t\}$. Set $M_q := \prod_{j=1}^k M_{q,j}$, $h_q(u_1, \dots, u_k) := (h_{q,1}(u_1), \dots, h_{q,k}(u_k))$, and
$$N_q := \Bigl\{(R_1, \dots, R_k) \in M_q \;\Big|\; \exists (s_j) \in \prod_{j=1}^k I_{q,j},\; \exists (t_j) \in F_q :\; \forall j,\, (s_j, t_j) \in R_j\Bigr\}.$$
Then $M_q, N_q$ are effectively computable, $L_q = h_q^{-1}(N_q)$, and for every $n = (n_1, \dots, n_k) \in M_q$, each coordinate fiber $h_{q,j}^{-1}(n_j)$ is effectively regular — recognized by the complete DFA with state set $M_{q,j}$, start state $I_{S_{q,j}}$, transitions $\delta(R, a) = R \circ h_{q,j}(a)$, and single accepting state $n_j$.)*

---

## 2. Main Theorem & Proof

**Theorem 1.** There is an algorithm that, given a strongly normed MPDA $\mathcal{A} = (Q, k, (\Sigma_j)_{j=1}^k, \delta)$ and a regular set of configurations $L$, effectively computes a regular representation of
$$B := \mathrm{Pre}^*_{\mathcal{A}}(L) = \bigl\{c \in Q \times \Sigma_1^* \times \dots \times \Sigma_k^* \;\big|\; c \leadsto_{\mathcal{A}} L\bigr\}.$$

### Step 1: Decomposition into Fully Active Preimages

For each $p, q \in Q$ and $m \in M_q$, define
$$F_{p,q,m} := \bigl\{x \in \Sigma_1^* \times \dots \times \Sigma_k^* \;\big|\; \exists y \in h_q^{-1}(m) \text{ and a fully active path } (p, x) \leadsto_{\mathcal{A}} (q, y)\bigr\}.$$
Following CHL13 Theorem `thm:reach-set` (made explicit for empty stacks as well):
$$B = \bigcup_{p, q \in Q} \{p\} \times \bigcup_{\substack{m, n \in M_q \\ m \cdot n \in N_q}} F_{p,q,m} \cdot h_q^{-1}(n), \tag{1}$$
where concatenation on tuples is componentwise: $(x_1, \dots, x_k) \cdot (u_1, \dots, u_k) = (x_1 u_1, \dots, x_k u_k)$.

*Verification of (1):*
- $(\supseteq)$: If $x \in F_{p,q,m}$ via a path $(p, x) \leadsto_{\mathcal{A}} (q, y)$ with $h_q(y) = m$, and $u \in h_q^{-1}(n)$ with $m \cdot n \in N_q$, then because pushdown transitions inspect only the top of each stack (never past the bottom of $x_j$), appending $u_j$ to the bottom of stack $j$ at every step yields a valid path $(p, x \cdot u) \leadsto_{\mathcal{A}} (q, y \cdot u)$. Since $h_q(y \cdot u) = h_q(y) \cdot h_q(u) = m \cdot n \in N_q$, we have $(q, y \cdot u) \in L$.
- $(\subseteq)$: Suppose $\pi : (p, s) \leadsto_{\mathcal{A}} (q, t)$ with $t \in L_q$. For each $j \in \{1, \dots, k\}$, let $u_j$ be the longest suffix of $s_j$ containing no symbol occurrence popped during $\pi$, and write $s_j = x_j u_j$. If $x_j \neq \varepsilon$, its bottommost occurrence is popped during $\pi$, so by LIFO order every occurrence in $x_j$ is popped during $\pi$. Because no occurrence in $u_j$ is ever popped, $t_j = y_j u_j$ for some $y_j \in \Sigma_j^*$, and deleting the untouched suffix $u_j$ from stack $j$ throughout $\pi$ yields a valid fully active path $(p, x) \leadsto_{\mathcal{A}} (q, y)$. Setting $m := h_q(y)$ and $n := h_q(u)$, we have $x \in F_{p,q,m}$, $u \in h_q^{-1}(n)$, and $m \cdot n = h_q(y \cdot u) = h_q(t) \in N_q$. $\square$

### Step 2: Partition by Empty Stacks and Bottom Letters (Upward Closure)

For each subset $I \subseteq \{1, \dots, k\}$ and each bottom-letter tuple $b = (b_i)_{i \in I} \in \prod_{i \in I} \Sigma_i$, define the injective embedding $\iota_{I,b} : \mathbf{W}_I \to \Sigma_1^* \times \dots \times \Sigma_k^*$ by
$$\bigl(\iota_{I,b}(w)\bigr)_j := \begin{cases} w_j b_j & \text{if } j \in I, \\ \varepsilon & \text{if } j \notin I. \end{cases}$$
Set $U_{p,q,m,I,b} := \{w \in \mathbf{W}_I \mid \iota_{I,b}(w) \in F_{p,q,m}\}$. Clearly
$$F_{p,q,m} = \bigcup_{I \subseteq \{1, \dots, k\}} \;\bigcup_{b \in \prod_{i \in I} \Sigma_i} \iota_{I,b}\bigl(U_{p,q,m,I,b}\bigr). \tag{2}$$
*(Partitioning by $(I, b)$ handles empty stacks explicitly, avoiding any unstated nonemptiness assumption.)*

**Lemma 1 (Upward Closure).** Every $U := U_{p,q,m,I,b}$ is upward-closed in $(\mathbf{W}_I, \sqsubseteq_H)$.

*Proof.* Let $w' \in U$ and $w \in \mathbf{W}_I$ with $w' \sqsubseteq_H w$. (If $I = \emptyset$, then $w = w' = ()$ trivially.) Fix a fully active path $\pi$ of $\mathcal{A}$ from $(p, \iota_{I,b}(w'))$ to $(q, y)$ with $y \in h_q^{-1}(m)$. For each $i \in I$, fix an embedding of $w'_i$ as a subsequence of $w_i$; call the matched occurrences in $w_i$ (together with the bottom occurrence $b_i$) *skeleton* occurrences, and all remaining occurrences in $w_i$ *extra* occurrences. Every extra occurrence sits strictly above at least one skeleton occurrence (in particular, above $b_i$).

We simulate $\pi$ step by step starting from $(p, \iota_{I,b}(w))$, maintaining the invariant that whenever $\pi$ is at $(r, \gamma'_1, \dots, \gamma'_k)$, the simulator is in the same control state $r$, each stack $\gamma_j$ is obtained from $\gamma'_j$ by inserting some subset of still-unpopped extra occurrences (the *non-extra* occurrences on $\gamma_j$ match $\gamma'_j$ verbatim, with remaining skeleton occurrences identified one-to-one), and every remaining extra occurrence has at least one remaining skeleton occurrence strictly below it on the same stack. (Initially this holds.)

Consider the next transition $\tau : (r, X) \to (r', \alpha_1, \dots, \alpha_k)$ of $\pi$, with $X \in \Sigma_i$ the top symbol of $\gamma'_i = X \tilde{\gamma}'_i$. On stack $i$ of the simulator, the matching occurrence of $X$ is covered by zero or more extra occurrences $e_1, \dots, e_s$ (top-to-bottom). For each $e_\ell$ in turn ($\ell = 1, \dots, s$), since $\mathcal{A}$ is strongly normed, there is a finite path $\rho_\ell$ of state-preserving transitions from $(r, \varepsilon, \dots, e_\ell, \dots, \varepsilon)$ to $(r, \varepsilon, \dots, \varepsilon, \dots, \varepsilon)$. Because $\rho_\ell$ starts with only $e_\ell$ on stack $i$ and empty stacks elsewhere, executing $\rho_\ell$ from the current simulator configuration never pops below $e_\ell$ on stack $i$ and never pops any pre-existing symbol on any stack $j \neq i$; it ends in state $r$ with $e_\ell$ removed and all other pre-existing stack contents unchanged. Once $e_1, \dots, e_s$ are erased, $X$ is at the top of stack $i$ in state $r$. We fire $\tau$, popping $X$, pushing $\alpha_j$ on each stack $j$, and entering state $r'$. Any extra occurrence still present lies strictly below $X$ (if on stack $i$) or on another stack $j \neq i$, so it was not relying on $X$ as its lower skeleton occurrence; thus the invariant is preserved.

At the end of $\pi$, the simulator is in state $q$ with non-extra projection $y$. Because $\pi$ is fully active, every initial skeleton occurrence is popped by some step of $\pi$; hence every extra occurrence (having a skeleton occurrence strictly below it) must have been erased before that skeleton occurrence was popped. Thus no extra occurrences remain, the final configuration is $(q, y)$ with $y \in h_q^{-1}(m)$, and the simulated path is fully active (every skeleton and extra occurrence is popped). Therefore $w \in U$. $\square$

### Step 3: Hatted MPDA Encoding Fully Active Paths

Construct a $k$-stack MPDA $\mathcal{A}' = (Q, k, (\Sigma'_j)_{j=1}^k, \delta')$ by setting $\Sigma'_j := \Sigma_j \cup \widehat{\Sigma}_j$, where $\widehat{\Sigma}_j := \{\hat{a} \mid a \in \Sigma_j\}$ is a fresh disjoint copy of $\Sigma_j$. For every letter $a \in \Sigma_j$, write $\hat{a} \in \widehat{\Sigma}_j$ for its hatted copy, and extend $u \mapsto \hat{u}$ homomorphically to $\Sigma_j^* \to \widehat{\Sigma}_j^*$ (and componentwise to tuples). For every rule $(r, X) \to (r', \alpha_1, \dots, \alpha_k)$ in $\delta$ (with $X \in \Sigma_i$), put two rules in $\delta'$:
$$(r, X) \longrightarrow (r', \hat{\alpha}_1, \dots, \hat{\alpha}_k) \qquad\text{and}\qquad (r, \hat{X}) \longrightarrow (r', \hat{\alpha}_1, \dots, \hat{\alpha}_k).$$

**Lemma 2 (Properties of $\mathcal{A}'$).**
1. $\mathcal{A}'$ is strongly normed (and is weak whenever $\mathcal{A}$ is weak).
2. For all $p, q \in Q$ and $x, y \in \Sigma_1^* \times \dots \times \Sigma_k^*$:
   $$(p, x) \leadsto_{\mathcal{A}'} (q, \hat{y}) \iff \text{there is a fully active path } (p, x) \leadsto_{\mathcal{A}} (q, y).$$

*Proof.*
1. Every rule of $\mathcal{A}'$ uses the same source and target state pair $(r, r')$ as a rule of $\mathcal{A}$, so weakness is preserved. Given any configuration $(r, \beta_1, \dots, \beta_k)$ of $\mathcal{A}'$, let $\bar{\beta}_j \in \Sigma_j^*$ be obtained by erasing hats. Since $\mathcal{A}$ is strongly normed, there is a state-preserving path $\rho$ from $(r, \bar{\beta}_1, \dots, \bar{\beta}_k)$ to $(r, \varepsilon, \dots, \varepsilon)$ in $\mathcal{A}$. Lifting each step of $\rho$ to the unique rule of $\mathcal{A}'$ matching the hat/unhat tag of the popped top symbol gives a state-preserving path from $(r, \beta_1, \dots, \beta_k)$ to $(r, \varepsilon, \dots, \varepsilon)$ in $\mathcal{A}'$.
2. $(\Rightarrow)$: Erasing hats along a path $\pi' : (p, x) \leadsto_{\mathcal{A}'} (q, \hat{y})$ yields a path $\pi : (p, x) \leadsto_{\mathcal{A}} (q, y)$. Because no rule in $\delta'$ ever pushes an unhatted symbol, any initial symbol occurrence in $x$ that is never popped remains unhatted at the end; since $\hat{y} \in \prod_{j=1}^k \widehat{\Sigma}_j^*$ contains no unhatted symbols, every occurrence in $x$ is popped during $\pi'$, so $\pi$ is fully active. (Note that for a $0$-step path, $x = \hat{y}$ implies $x = y = (\varepsilon, \dots, \varepsilon)$ by disjointness of $\Sigma_j$ and $\widehat{\Sigma}_j$, which is vacuously fully active.)
   $(\Leftarrow)$: Lifting each transition of a fully active path $\pi : (p, x) \leadsto_{\mathcal{A}} (q, y)$ to the unique rule of $\mathcal{A}'$ matching the tag of the popped top symbol produces a valid path from $(p, x)$ to state $q$ whose unhatted projection is $y$. Every initial occurrence in $x$ is popped during $\pi$, and every symbol pushed by any rule in $\delta'$ is hatted, so the final tuple is $\hat{y}$. $\square$

### Step 4: Self-Contained Decidability Oracle & Effective Basis Computation

For completeness, we recall (and verify) CHL13 Theorem `thm:decid_mpda`:

**Lemma 3 (Decidable `reg ❀ reg` Reachability).** Given any strongly normed MPDA $\mathcal{M} = (Q, k, (\Gamma_j)_{j=1}^k, \delta_{\mathcal{M}})$ and any two regular sets of configurations $S, T$, it is decidable whether $S \leadsto_{\mathcal{M}} T$.

*Proof.* Run two semi-procedures in parallel:
- **Positive semi-procedure:** Enumerate all finite paths in $\mathcal{M}$ starting in $S$ and ending in $T$; accept if one is found.
- **Negative semi-procedure:** Enumerate all regular sets $K$ of configurations represented, for each $r \in Q$, by complete DFAs $\mathcal{D}_{r,1}, \dots, \mathcal{D}_{r,k}$ over $\Gamma_1, \dots, \Gamma_k$ (start states $q_{0,r,j}$, transitions $\delta_{r,j}$) and accepting tuple sets $F^K_r \subseteq \prod_{j=1}^k Q_{r,j}$. Reject if all three conditions hold: (i) $T \subseteq K$, (ii) $S \cap K = \emptyset$, and (iii) $\mathrm{Pre}_{\mathcal{M}}(K) \subseteq K$ (for every rule $\tau : (r, X) \to (r', \alpha_1, \dots, \alpha_k)$ with $X \in \Gamma_i$, every $(c_1, \dots, c_k)$ transitioning via $\tau$ into $K_{r'}$ belongs to $K_r$).

Each of (i)–(iii) is decidable by coordinate-wise reachable-pair BFS:
- For (i) ($T_r \subseteq K_r$): for each $j$, compute $R_j \subseteq S^T_{r,j} \times Q_{r,j}$ reachable from $I^T_{r,j} \times \{q_{0,r,j}\}$ on common letters $a \in \Gamma_j$; check that no tuple $((s_j, t_j))_{j=1}^k \in \prod_j R_j$ has $(s_j) \in F^T_r$ and $(t_j) \notin F^K_r$.
- For (ii) ($S_r \cap K_r = \emptyset$): identically, check that no tuple in $\prod_j R_j$ has $(s_j) \in F^S_r$ and $(t_j) \in F^K_r$.
- For (iii) ($\mathrm{Pre}_\tau(K)_r \subseteq K_r$): for each $j \neq i$, compute $R_j \subseteq Q_{r',j} \times Q_{r,j}$ reachable from $(\delta_{r',j}(q_{0,r',j}, \alpha_j), q_{0,r,j})$ on common letters $a \in \Gamma_j$; for $j = i$, compute $R_i$ reachable from $(\delta_{r',i}(q_{0,r',i}, \alpha_i), \delta_{r,i}(q_{0,r,i}, X))$ on common letters $a \in \Gamma_i$ (representing $\beta_i = X \gamma_i$ yielding $\alpha_i \gamma_i$ after firing $\tau$); check that no tuple $((t_j, s_j))_{j=1}^k \in \prod_j R_j$ has $(t_j) \in F^K_{r'}$ and $(s_j) \notin F^K_r$.

Soundness is immediate (any such $K$ is backward-closed and contains $T$, so it contains $\mathrm{Pre}^*_{\mathcal{M}}(T)$, which is disjoint from $S$). For completeness when $S \not\leadsto_{\mathcal{M}} T$, CHL13 Theorem `thm:reach-set` (equivalently, Steps 1–2 above together with Higman's and Dickson's Lemmas, which imply every upward-closed subset $U_{p,q,m,I,b}$ has a finite basis) guarantees that $\mathrm{Pre}^*_{\mathcal{M}}(T)$ itself is regular, so it eventually appears in the enumeration (determinizing each coordinate NFA yields complete DFAs $\mathcal{D}_{r,j}$ with accepting tuple set lifted via subset membership). $\square$

*(Non-circularity check: Lemma 3 relies only on the **existence** of a finite basis of each $U_{p,q,m,I,b}$ — guaranteed non-constructively by Higman's and Dickson's Lemmas — and does not assume effectivity.)*

Now fix $p, q \in Q$, $m \in M_q$, $I \subseteq \{1, \dots, k\}$, and $b \in \prod_{i \in I} \Sigma_i$, and write $U := U_{p,q,m,I,b}$.
Define the regular target set in $\mathcal{A}'$:
$$T'_{q,m} := \{q\} \times \bigl\{\hat{y} \;\big|\; y \in h_q^{-1}(m)\bigr\},$$
represented by relabeling each coordinate DFA for $h_{q,j}^{-1}(m_j)$ via $a \mapsto \hat{a}$ (with dead state on unhatted letters).

For any finite set $M = \{w^{(1)}, \dots, w^{(r)}\} \subseteq \mathbf{W}_I$, define the complement $C_I(M) := \mathbf{W}_I \setminus \uparrow M$ and the embedded source set
$$S'_{p,I,b}(M) := \{p\} \times \iota_{I,b}\bigl(C_I(M)\bigr) \subseteq \{p\} \times \Sigma_1^* \times \dots \times \Sigma_k^*.$$
**Claim (Effective Regularity of $S'_{p,I,b}(M)$).** $S'_{p,I,b}(M)$ is effectively regular over $(\Sigma'_1, \dots, \Sigma'_k)$:
- If $r = 0$, then $C_I(\emptyset) = \mathbf{W}_I$, so $S'_{p,I,b}(\emptyset) = \{p\} \times \prod_{i \in I} (\Sigma_i^* b_i) \times \prod_{i \notin I} \{\varepsilon\}$.
- If $r \ge 1$ and $I = \emptyset$, then $M = \{()\}$ and $C_\emptyset(M) = \emptyset$, so $S'_{p,\emptyset,()}(M) = \emptyset$.
- If $r \ge 1$ and $I \neq \emptyset$: for each word $v = a_1 \cdots a_\ell \in \Sigma_i^*$, let $\mathcal{D}_v$ be the complete $(\ell + 1)$-state DFA over $\Sigma_i$ with states $\{0, \dots, \ell\}$, start state $0$, accepting set $\{0, \dots, \ell - 1\}$, transitions $\delta(t, a_{t+1}) = t + 1$ and $\delta(t, c) = t$ ($c \neq a_{t+1}$) for $t < \ell$, and $\delta(\ell, c) = \ell$ for all $c$. Then $L(\mathcal{D}_v) = \{u \in \Sigma_i^* \mid v \not\sqsubseteq_H u\}$ (for $\ell = 0$, the accepting set is $\emptyset$, so $L(\mathcal{D}_\varepsilon) = \emptyset$). For each $i \in I$, take the product DFA $\mathcal{P}_i := \prod_{s=1}^r \mathcal{D}_{w^{(s)}_i}$ over $\Sigma_i$, and set
  $$F_C := \Bigl\{(q_i)_{i \in I} \in \prod_{i \in I} Q(\mathcal{P}_i) \;\Big|\; \forall s \in \{1, \dots, r\},\; \exists i \in I : (q_i)_s < |w^{(s)}_i|\Bigr\}.$$
  Then $u \in \mathbf{W}_I$ reaches a tuple in $F_C$ iff for every $w^{(s)} \in M$ there exists $i \in I$ with $w^{(s)}_i \not\sqsubseteq_H u_i$, iff $u \notin \uparrow M$, iff $u \in C_I(M)$. To append the fixed bottom letter $b_i$ on stack $i \in I$, define the NFA $\mathcal{Q}_i$ over $\Sigma'_i$ with states $Q(\mathcal{P}_i) \times \{0, 1\}$, start state $(q_{0,i}, 0)$, transitions $(q, 0) \xrightarrow{a} (\delta_{\mathcal{P}_i}(q, a), 0)$ for $a \in \Sigma_i$ and $(q, 0) \xrightarrow{b_i} (q, 1)$ (no transitions on $\widehat{\Sigma}_i$ or from state $(q, 1)$). For $i \notin I$, take a $1$-state NFA accepting $\{\varepsilon\}$. Setting the accepting tuple set to $\{((q_i, 1)_{i \in I}, (\text{acc})_{i \notin I}) \mid (q_i)_{i \in I} \in F_C\}$ yields an exact regular representation of $S'_{p,I,b}(M)$. $\square$

**Algorithm `ComputeBasis(A, p, q, m, I, b)`:**
1. Initialize $M := \emptyset$.
2. Construct $S'_{p,I,b}(M)$ and call Lemma 3 on $(\mathcal{A}', S'_{p,I,b}(M), T'_{q,m})$.
3. If Lemma 3 returns **NO**, terminate and output $M$.
4. If Lemma 3 returns **YES**, dovetail over all pairs $(w, \pi)$ (ordered by $\sum_{i \in I} |w_i| + |\pi|$) where $w \in \mathbf{W}_I$ satisfies $w \notin \uparrow M$ and $\pi$ is a finite path in $\mathcal{A}'$ starting at $(p, \iota_{I,b}(w))$ and ending in $T'_{q,m}$. On the first valid pair $(w, \pi)$, set $M := M \cup \{w\}$ and go to Step 2.

*(Correctness and Termination of `ComputeBasis`):*
- By Lemma 2(2), for any $w \in \mathbf{W}_I$, $(p, \iota_{I,b}(w)) \leadsto_{\mathcal{A}'} T'_{q,m}$ holds iff $\iota_{I,b}(w) \in F_{p,q,m}$, i.e., iff $w \in U$.
- Hence Step 2 returns **YES** iff $U \cap C_I(M) \neq \emptyset$. Whenever this holds, there exists $w^* \in U \setminus \uparrow M$ and a finite witness path $\pi^* : (p, \iota_{I,b}(w^*)) \leadsto_{\mathcal{A}'} T'_{q,m}$, so Step 4 is guaranteed to terminate and add an element $w \in U \setminus \uparrow M$ to $M$.
- Every element added to $M$ belongs to $U$, and each addition produces a strictly larger upward-closed set $\uparrow M$. Suppose for contradiction that the loop never terminated; it would generate an infinite sequence $w^{(1)}, w^{(2)}, \dots \in \mathbf{W}_I$ with $w^{(s)} \not\sqsubseteq_H w^{(t)}$ for all $s < t$. However, by **Higman's Lemma**, each $(\Sigma_i^*, \sqsubseteq_H)$ is a well-quasi-order (WQO), and by **Dickson's Lemma**, the finite Cartesian product $(\mathbf{W}_I, \sqsubseteq_H)$ is a WQO — contradiction.
- Therefore Step 2 eventually returns **NO**, meaning $U \cap (\mathbf{W}_I \setminus \uparrow M) = \emptyset$, i.e., $U \subseteq \uparrow M$. Since $M \subseteq U$ and $U$ is upward-closed by Lemma 1, $\uparrow M \subseteq U$, so **$U = \uparrow M$**. (Filtering out non-minimal elements of $M$ yields the unique finite antichain of minimal elements $\min_{\sqsubseteq_H}(U)$.) $\square$

### Step 5: Reconstructing the Regular Representation of $B$

Running `ComputeBasis` for all finitely many tuples $(p, q, m, I, b)$ yields finite bases $M_{p,q,m,I,b}$ with $U_{p,q,m,I,b} = \uparrow M_{p,q,m,I,b}$. Substituting into (1) and (2):
$$B_p = \bigcup_{q \in Q} \;\bigcup_{\substack{m, n \in M_q \\ m \cdot n \in N_q}} \;\bigcup_{I \subseteq \{1, \dots, k\}} \;\bigcup_{b \in \prod_{i \in I} \Sigma_i} \;\bigcup_{w \in M_{p,q,m,I,b}} \prod_{j=1}^k L^{(q,n,I,b,w)}_j,$$
where
$$L^{(q,n,I,b,w)}_j := \begin{cases} \uparrow_H \{w_j\} \cdot b_j \cdot h_{q,j}^{-1}(n_j) & \text{if } j \in I, \\ h_{q,j}^{-1}(n_j) & \text{if } j \notin I. \end{cases}$$
For any word $v = a_1 \cdots a_\ell \in \Sigma_j^*$, $\uparrow_H \{v\} = \Sigma_j^* a_1 \Sigma_j^* a_2 \cdots a_\ell \Sigma_j^*$ is recognized by an explicit $(\ell + 1)$-state NFA. Hence each $L^{(q,n,I,b,w)}_j$ is effectively regular (by standard NFA concatenation), and $B_p$ is an explicit finite union of products of regular word languages (equivalently, taking the disjoint union of the per-term NFAs on each stack $j$ and letting $F_p$ be the union of the per-term accepting-state products yields an NFA-tuple representation of $B_p$ matching CHL13 §3). This completes the proof of Theorem 1. $\square$

---

## 3. Corollary for Weak Strongly Normed MPDAs

**Corollary 1.** For **weak** strongly normed MPDAs, Step 2 of `ComputeBasis` can be decided in `NP` (using CHL13 Theorem `thm:np1`, since Lemma 2(1) ensures $\mathcal{A}'$ remains weak and strongly normed), eliminating separator enumeration entirely.

---

## 4. Verification Summary

The pure-stdlib, zero-float, zero-division, AST-audited script [`verify.py`](verify.py) implements the construction end-to-end (transition-monoid decomposition $M_q, N_q$, hatted MPDA $\mathcal{A}'$, strong-normedness preservation check, complement DFAs $\mathcal{D}_v$ / $\mathcal{P}_i$ / $F_C$ / $\mathcal{Q}_i$, coordinate-wise reachable-pair checker for $T \subseteq K$, $S \cap K = \emptyset$, and $\mathrm{Pre}_{\mathcal{M}}(K) \subseteq K$, exact `ComputeBasis` loop, and reconstruction of $B_p$), and verifies:
1. Exact equality of $L(\mathcal{P}, F_C)$ with $\mathbf{W}_I \setminus \uparrow M$ on multi-stack alphabets across all tuples up to total length `3`.
2. **Example 1 (CHL13 Example 3.1, non-regular forward set):** stateless $2$-stack strongly normed MPDA with target $L = \{(A^i, B^j) : i \text{ even},\, j \text{ odd}\}$ — reconstructed $B$ matches exact bounded backward-BFS ground truth on all configurations up to total stack length `3`!
3. **Example 2 (cyclic unrestricted $2$-state strongly normed MPDA — not weak):** $p, X \to q, XA, B$; $q, A \to p, \varepsilon, B$; $q, X \to q, \varepsilon, \varepsilon$ (+ strong-normed erase rules in both $p, q$) with target $L = \{(q, A^+, B^+)\}$ — reconstructed $B$ matches exact ground truth across all configurations up to total length `3`!
4. **Example 3 (weak $2$-state strongly normed MPDA with empty-stack $I = \emptyset$, bottom-fixed suffix, and `B A` vs `A` separation):** $p, B \to q, \varepsilon, \varepsilon$ (+ erase rules) with target $L = \{(q, A, \varepsilon)\}$ — reconstructed $B$ matches exact ground truth across all configurations up to total length `3`, and Lemma 3's coordinate-wise reachable-pair separator checker is explicitly tested on both valid separators (incl. $S'_{p,\{0\},(A)}(\{(B,)\})$) and invalid candidates (violating disjointness or $\mathrm{Pre}(K) \subseteq K$)!

*(Finite checks corroborate the implementation of the construction and do not substitute for the general proof.)*
