# Exact Complexity of `CFG ⊆ UFA` and `CFG ⊆ k-AFA`: $\mathbf{PTIME}$-Completeness via Tensor-Span Saturation

## 1. Problem Statement and Main Results

Let $\Sigma$ be a finite alphabet. A **context-free grammar** (CFG) is a tuple $G = (\Sigma, N, S, R)$ where $N$ is a finite set of nonterminals, $S \in N$ is the start symbol, and $R \subseteq N \times (N \cup \Sigma)^*$ is a finite set of production rules, with encoding size $|G| := |N| + |\Sigma| + \sum_{(X \to \alpha) \in R} (1 + |\alpha|)$. For each $X \in N$, $L_G(X) \subseteq \Sigma^*$ denotes the set of terminal words derivable from $X$, and $L(G) := L_G(S)$. We write `DCFG` and `UCFG` for the subclasses of deterministic and unambiguous context-free grammars, respectively.

A **nondeterministic finite automaton** (NFA) with optional $\varepsilon$-transitions is a tuple $A = (Q, \Sigma, \Delta, I, F)$ with finite state set $Q$ ($q := |Q|$), transition relation $\Delta \subseteq Q \times (\Sigma \cup \{\varepsilon\}) \times Q$, initial states $I \subseteq Q$, and final states $F \subseteq Q$, with size $|A| := q + |\Sigma| + |\Delta|$. A **run** of $A$ on a word $w = a_1 \cdots a_m \in \Sigma^*$ ($m \ge 0$) is a finite sequence of transitions
$$\pi \;=\; (p_0, \tau_1, p_1)(p_1, \tau_2, p_2) \cdots (p_{L-1}, \tau_L, p_L) \in \Delta^L \qquad (L \ge 0)$$
such that the concatenation $\tau_1 \tau_2 \cdots \tau_L$ (dropping $\varepsilon$) equals $w$; the run $\pi$ is **accepting** if $p_0 \in I$ and $p_L \in F$ (for $L = 0$, a length-$0$ accepting run on $w = \varepsilon$ is a single state $p_0 \in I \cap F$). Let $\#_A(w) \in \mathbb{N} \cup \{\infty\}$ denote the number of distinct accepting runs of $A$ on $w$, so $L(A) = \{w \in \Sigma^* : \#_A(w) \ge 1\}$.

For a fixed integer $k \ge 1$, $A$ is **$k$-ambiguous** (a **$k$-AFA**) if $\#_A(w) \le k$ for every word $w \in \Sigma^*$. For $k = 1$, a $1$-AFA is an **unambiguous finite automaton** (**UFA**).

**Inclusion Problems (`CFG ⊆ k-AFA` and `CFG ⊆ UFA`):** Given a CFG $G$ and a $k$-AFA $A$ over $\Sigma$, decide whether $L(G) \subseteq L(A)$.

In Clemente (*VPT 2020* / *EPTCS 320*, `arXiv:2006.05275v2`, Figure 1, Theorem 9, and Section 5 lines 1692–1707), the inclusion problems `DCFG ⊆ UFA`, `UCFG ⊆ UFA`, and `CFG ⊆ UFA` were shown to reduce in polynomial time to `UUCFG` (yielding `PSPACE`), and Clemente posed as an open problem whether `DCFG ⊆ UFA` / `CFG ⊆ UFA` lies in $\mathbf{PTIME}$. Balaji, Clemente, Nosan, Shirmohammadi, and Worrell (*LICS 2023*, `arXiv:2304.14145`, Abstract and Introduction lines 127–133) improved the upper bound on `UUCFG` and hence `CFG ⊆ UFA` from `PSPACE` to $\mathbf{coRP}^{\mathbf{PP}}$ (via reduction to `DegSLP`).

We completely settle the exact complexity of `CFG ⊆ UFA` and its fixed-$k$ generalization `CFG ⊆ k-AFA`:

> **Theorem 1 ($\mathbf{PTIME}$-Completeness of `CFG ⊆ k-AFA` and `CFG ⊆ UFA`).**
> For every fixed integer $k \ge 1$, the problems `DCFG ⊆ k-AFA`, `UCFG ⊆ k-AFA`, and `CFG ⊆ k-AFA` (with or without $\varepsilon$-transitions in $A$) are all **$\mathbf{PTIME}$-complete** under deterministic logspace reductions. Specifically, given an arbitrary CFG $G$ and a $k$-AFA $A$ with $q$ states, $L(G) \subseteq L(A)$ can be decided in deterministic time $\mathrm{poly}(|G|, q^{O(k)})$ on a standard Turing machine.
>
> In particular ($k = 1$), **`DCFG ⊆ UFA`**, **`UCFG ⊆ UFA`**, and **`CFG ⊆ UFA`** are all **$\mathbf{PTIME}$-complete**, lowering the context-free rows of the `UFA` column of Clemente's Figure 1 from $\mathbf{PSPACE}$ (2020) and $\mathbf{coRP}^{\mathbf{PP}}$ (2023) to deterministic $\mathbf{PTIME}$ (completing the entire `UFA` column in $\mathbf{PTIME}$).

> **Theorem 2 (Constructive Polynomial-Size SLP Counterexample Witness).**
> Let $N_k(q) := \sum_{d=0}^k q^{2d} \le (k+1)\max(1, q)^{2k}$ (with $0^0 = 1$), and let $|N'| = O(|G|)$ be the number of nonterminals in the binarization of $G$ (Lemma 1). Whenever $L(G) \not\subseteq L(A)$, the deterministic $\mathbf{PTIME}$ algorithm of Theorem 1 outputs an explicit acyclic straight-line program (SLP) of at most $|N'| N_k(q)$ productions generating a concrete rejecting word $w \in L(G) \setminus L(A)$ whose derivation tree in $G'$ has height at most $|N'| N_k(q)$ (hence $|w| \le 2^{|N'| N_k(q)}$).

> **Proposition 3 (Insufficiency of Additive Measure Approximation for `DCFG ⊆ UFA`).**
> Clemente (`arXiv:2006.05275v2`, §5 lines 1701–1706) suggested deciding `DCFG ⊆ UFA` in $\mathbf{PTIME}$ by generalizing Etessami–Stewart–Yannakakis (ICALP 2013) to approximate the stochastic CFG measure $\mu_G(L(A))$ to additive error $\varepsilon$ in time $\mathrm{poly}(|G|, |A|, \log(1/\varepsilon))$. We show that even for an acyclic $O(m)$-size DCFG $G_m$ and a $2$-state DFA $A$ (hence UFA), $L(G_m) \not\subseteq L(A)$ can satisfy $1 - \mu_{G_m}(L(A)) = 2^{-2^m}$ (doubly exponentially small in $m$), so additive approximation in $\mathrm{poly}(\log(1/\varepsilon))$ time does not by itself yield a $\mathbf{PTIME}$ decision procedure. Our tensor-span saturation algorithm bypasses numerical approximation completely.

*Remark (Verifying $k$-ambiguity).* For any fixed $k \ge 1$, testing whether an arbitrary input NFA $A$ is $k$-ambiguous is itself decidable in deterministic polynomial time via product-automaton reachability after trimming and $\varepsilon$-DAG checking (in $O(q^3 |\Sigma|)$ time for $k = 1$ by stepping one coordinate at a time, and $O(q^{O(k)} |\Sigma|)$ for general fixed $k$, cf. Weber–Seidl 1991).

---

## 2. Preprocessing: Grammar Binarization and Bounded-Entry Automaton Reduction

### Lemma 1 (Linear-Time Binarization of Arbitrary CFGs)
Given an arbitrary CFG $G = (\Sigma, N, S, R)$, one can construct in linear time $O(|G|)$ an equivalent CFG $G' = (\Sigma, N', S, R')$ with $N \subseteq N'$, $|N'| = O(|G|)$, $|R'| = O(|G|)$, such that:
1. Every rule in $R'$ has one of the four forms: $X \to \varepsilon$, $X \to a$ ($a \in \Sigma$), $X \to Y$ ($Y \in N'$), or $X \to Y Z$ ($Y, Z \in N'$).
2. For every original nonterminal $X \in N$, $L_{G'}(X) = L_G(X)$; in particular $L(G') = L(G)$.

*Proof.* For each terminal $a \in \Sigma$ occurring in any rule whose right-hand side has length at least $2$, introduce a fresh nonterminal $T_a$ with the sole production $T_a \to a$, and replace every occurrence of $a$ in right-hand sides of length $\ge 2$ by $T_a$. Every rule of length $\ge 2$ now has the form $X \to Y_1 Y_2 \cdots Y_r$ with $Y_i \in N'$. If $r \ge 3$, introduce $r - 2$ fresh nonterminals $Z_1, \dots, Z_{r-2}$ and replace the rule by
$$X \to Y_1 Z_1, \quad Z_1 \to Y_2 Z_2, \quad \dots, \quad Z_{r-2} \to Y_{r-1} Y_r.$$
Every new nonterminal has a unique derivation of the corresponding suffix, so $L_{G'}(X) = L_G(X)$ for all $X \in N$. Each symbol of $G$ generates at most $O(1)$ new nonterminals and rules, so $|N'|, |R'| = O(|G|)$. $\blacksquare$

### Lemma 2 (Trimming, $\varepsilon$-Elimination, and Uniform Entry Bound $\le k$)
Let $A = (Q, \Sigma, \Delta, I, F)$ be a $k$-AFA with $q = |Q|$. Let $Q_{\mathrm{trim}} \subseteq Q$ be the set of states reachable from $I$ (using transitions in $\Delta$) and co-reachable from $F$, and set $q_t := |Q_{\mathrm{trim}}|$. Restrict $A$ to $A_{\mathrm{trim}} = (Q_{\mathrm{trim}}, \Sigma, \Delta_{\mathrm{trim}}, I_{\mathrm{trim}}, F_{\mathrm{trim}})$, with indicator vectors $u, v \in \{0, 1\}^{q_t}$ for $I_{\mathrm{trim}}, F_{\mathrm{trim}}$ and transition matrices $M_a, M_\varepsilon \in \{0, 1\}^{q_t \times q_t}$ ($a \in \Sigma$) where $(M_\tau)_{p, r} = 1$ iff $(p, \tau, r) \in \Delta_{\mathrm{trim}}$. Then:
1. $Q_{\mathrm{trim}}$ is computable in $O(q + |\Delta|)$ time, and for every $w \in \Sigma^*$, $\#_{A_{\mathrm{trim}}}(w) = \#_A(w)$ (hence $L(A_{\mathrm{trim}}) = L(A)$ and $A_{\mathrm{trim}}$ is a $k$-AFA).
2. If $q_t \ge 1$, then $M_\varepsilon$ is strictly nilpotent ($M_\varepsilon^{q_t} = 0$), and the integer matrix
   $$E_\varepsilon \;:=\; \sum_{j=0}^{q_t - 1} M_\varepsilon^j \;=\; (I_{q_t} - M_\varepsilon)^{-1} \in \mathbb{Z}_{\ge 0}^{q_t \times q_t}$$
   counts exact $\varepsilon$-paths between pairs of states in $Q_{\mathrm{trim}}$, with every entry in $\{0, 1, \dots, k\}$.
3. Define $M'_a := E_\varepsilon M_a$ ($a \in \Sigma$), $v' := E_\varepsilon v \in \mathbb{Z}_{\ge 0}^{q_t}$, and the monoid homomorphism $M'_A : \Sigma^* \to \mathbb{Z}_{\ge 0}^{q_t \times q_t}$ by $M'_A(\varepsilon) := I_{q_t}$ and $M'_A(a_1 \cdots a_m) := M'_{a_1} \cdots M'_{a_m}$ ($m \ge 1$). Then for every word $w \in \Sigma^*$:
   - $\#_A(w) = u^\top M'_A(w) v' \in \{0, 1, \dots, k\}$, so $w \in L(A) \iff u^\top M'_A(w) v' \in \{1, \dots, k\}$;
   - every matrix entry satisfies $0 \le (M'_A(w))_{p, r} \le k$ for all $p, r \in Q_{\mathrm{trim}}$;
   - every coordinate of $v'$ satisfies $0 \le (v')_p \le k$ for all $p \in Q_{\mathrm{trim}}$.

*Proof.*
**(1)** Every accepting run of $A$ visits only states reachable from $I$ and co-reachable from $F$, so restricting to $Q_{\mathrm{trim}}$ leaves the set of accepting runs on every word unchanged. Forward BFS from $I$ and backward BFS from $F$ compute $Q_{\mathrm{trim}}$ in $O(q + |\Delta|)$ time.

**(2)** Suppose for contradiction that the directed graph of $\varepsilon$-transitions on $Q_{\mathrm{trim}}$ contains a directed cycle $p \xrightarrow{\varepsilon^+} p$ (including a self-loop $p \xrightarrow{\varepsilon} p$). Since $p \in Q_{\mathrm{trim}}$, there exist a run $\rho_{\mathrm{pre}}$ from some $q_0 \in I_{\mathrm{trim}}$ to $p$ reading some word $x \in \Sigma^*$ and a run $\rho_{\mathrm{suf}}$ from $p$ to some $q_f \in F_{\mathrm{trim}}$ reading some word $y \in \Sigma^*$. Looping around the $\varepsilon$-cycle $0, 1, 2, \dots, k$ times yields at least $k + 1$ distinct accepting runs of $A$ on the single word $xy$, contradicting $k$-ambiguity. Thus the $\varepsilon$-graph on $Q_{\mathrm{trim}}$ is a DAG, so no $\varepsilon$-path has length $\ge q_t$, meaning $M_\varepsilon^{q_t} = 0$ and $(E_\varepsilon)_{p, r} = \sum_{j=0}^{q_t - 1} (M_\varepsilon^j)_{p, r}$ is the exact number of $\varepsilon$-paths from $p$ to $r$. Fixing $\rho_{\mathrm{pre}}$ ($q_0 \xrightarrow{x} p$) and $\rho_{\mathrm{suf}}$ ($r \xrightarrow{y} q_f$), distinct $\varepsilon$-paths from $p$ to $r$ yield distinct accepting runs on $xy$, so $(E_\varepsilon)_{p, r} \le k$.

**(3)** Every accepting run of $A_{\mathrm{trim}}$ on $w = a_1 \cdots a_m$ ($m \ge 1$) decomposes uniquely at the $m$ letter transitions into
$$p_0 \xrightarrow{\varepsilon^*} p'_0 \xrightarrow{a_1} p_1 \xrightarrow{\varepsilon^*} p'_1 \xrightarrow{a_2} \cdots \xrightarrow{a_m} p_m \xrightarrow{\varepsilon^*} p'_m \qquad (p_0 \in I_{\mathrm{trim}},\ p'_m \in F_{\mathrm{trim}}).$$
By induction on $m \ge 1$, the $(p, r)$ entry of $M'_A(a_1 \cdots a_m) = (E_\varepsilon M_{a_1}) \cdots (E_\varepsilon M_{a_m})$ equals the exact number of transition sequences from $p$ to $r$ of the form $\varepsilon^* a_1 \varepsilon^* a_2 \cdots \varepsilon^* a_m$. Multiplying on the right by $v' = E_\varepsilon v$ appends all final $\varepsilon^*$-paths to $F_{\mathrm{trim}}$, and multiplying on the left by $u^\top$ sums over $p_0 \in I_{\mathrm{trim}}$, giving $u^\top M'_A(w) v' = \#_A(w)$. For $w = \varepsilon$, accepting runs are precisely $\varepsilon^*$-paths from $I_{\mathrm{trim}}$ to $F_{\mathrm{trim}}$ (including length-$0$ paths in $I_{\mathrm{trim}} \cap F_{\mathrm{trim}}$ via $M_\varepsilon^0 = I_{q_t}$), whose exact count is $u^\top E_\varepsilon v = u^\top I_{q_t} v' = u^\top M'_A(\varepsilon) v'$.

Finally, for any $p, r \in Q_{\mathrm{trim}}$ and $w \in \Sigma^+$, fix any run $\rho_{\mathrm{pre}}$ from $I_{\mathrm{trim}}$ to $p$ (reading $x$, length $L_1$ transitions) and any run $\rho_{\mathrm{suf}}$ from $r$ to $F_{\mathrm{trim}}$ (reading $y$, length $L_2$ transitions). For every transition sequence $\tau$ from $p$ to $r$ matching $\varepsilon^* a_1 \cdots \varepsilon^* a_m$, the concatenation $\rho_{\mathrm{pre}} \cdot \tau \cdot \rho_{\mathrm{suf}}$ is an accepting run on $xwy$. Since $L_1$ and $L_2$ are fixed, $\tau \mapsto \rho_{\mathrm{pre}} \cdot \tau \cdot \rho_{\mathrm{suf}}$ is injective, so $(M'_A(w))_{p, r} \le \#_A(xwy) \le k$. For $w = \varepsilon$, $(M'_A(\varepsilon))_{p, r} = (I_{q_t})_{p, r} \in \{0, 1\} \subseteq \{0, \dots, k\}$. Likewise, for any $p \in Q_{\mathrm{trim}}$, fixing $\rho_{\mathrm{pre}}$ from $I_{\mathrm{trim}}$ to $p$ (reading $x$), distinct $\varepsilon^*$-paths from $p$ to $F_{\mathrm{trim}}$ extend injectively to distinct accepting runs on $x$, giving $(v')_p = (E_\varepsilon v)_p \le \#_A(x) \le k$. $\blacksquare$

---

## 3. Block-Diagonal Tensor Lift and Saturation Algorithm (Proof of Theorems 1 and 2)

### 3.1 Tensor-Lift Homomorphism and Linearized Acceptance Functional

Assume $q_t \ge 1$ after applying Lemma 2 to $A$. (If $q_t = 0$, then $L(A) = \emptyset$, so $L(G) \subseteq L(A) \iff L(G) = \emptyset$, which is decided in linear time $O(|G'|)$ by bottom-up generating-nonterminal propagation; if $S$ is generating, the propagation pointers immediately yield an acyclic SLP of size $\le |N'|$ generating a word $w \in L(G) = L(G) \setminus L(A)$.)

Define the finite-dimensional $\mathbb{Q}$-algebra
$$\mathcal{V}_k \;:=\; \bigoplus_{d=0}^k \mathbb{Q}^{q_t^d \times q_t^d}, \qquad \dim_{\mathbb{Q}}(\mathcal{V}_k) \;=\; N_k \;:=\; \sum_{d=0}^k q_t^{2d} \;\le\; (k + 1) q_t^{2k},$$
with componentwise matrix multiplication $(B_0, \dots, B_k) \cdot (C_0, \dots, C_k) := (B_0 C_0, \dots, B_k C_k)$ and identity $\mathbf{1}_{\mathcal{V}_k} := ([1], I_{q_t}, \dots, I_{q_t^k})$. Here $q_t^0 = 1$, $M^{\otimes 0} := [1] \in \mathbb{Q}^{1 \times 1}$, and $M^{\otimes d} := M^{\otimes (d-1)} \otimes M \in \mathbb{Q}^{q_t^d \times q_t^d}$ denotes the $d$-fold Kronecker power. Define the **block-diagonal tensor lift** $\Psi_k : \Sigma^* \to \mathcal{V}_k$ by
$$\Psi_k(w) \;:=\; \big(\, [1],\ M'_A(w),\ M'_A(w)^{\otimes 2},\ \dots,\ M'_A(w)^{\otimes k} \,\big).$$

*(Note: For $k = 1$, $\Psi_1(w) = ([1], M'_A(w))$ has dimension $N_1 = 1 + q_t^2$, and linear combinations of $\Psi_1(w)$ with zero-th coordinate $1$ coincide with the affine hull of $\{M'_A(w)\}$ in $\mathbb{Q}^{q_t \times q_t}$.)*

**Properties of $\Psi_k$:**
1. **Multiplicativity:** By the Kronecker mixed-product identity $(M N)^{\otimes d} = M^{\otimes d} N^{\otimes d}$,
   $$\Psi_k(w_1 w_2) = \Psi_k(w_1) \cdot \Psi_k(w_2) \quad \forall w_1, w_2 \in \Sigma^*, \qquad \Psi_k(\varepsilon) = \mathbf{1}_{\mathcal{V}_k}.$$
2. **Uniform Entry Bound (Zero Coefficient Growth):** By Lemma 2(3), every entry of $M'_A(w)$ lies in $\{0, 1, \dots, k\}$. Since every entry of $M'_A(w)^{\otimes d}$ is a product of $d$ entries of $M'_A(w)$, every entry of every block of $\Psi_k(w)$ is an integer in $\{0, 1, \dots, k^k\}$, **completely independent of $|w|$**.

Now let
$$P_k(t) \;:=\; \prod_{r=1}^k (t - r) \;=\; \sum_{d=0}^k c_d t^d \in \mathbb{Z}[t] \qquad (c_0 = (-1)^k k! \neq 0),$$
and define $u^{\otimes 0} := [1]$, $(v')^{\otimes 0} := [1]$, and inductively $u^{\otimes d} := u^{\otimes (d-1)} \otimes u \in \{0, 1\}^{q_t^d}$ and $(v')^{\otimes d} := (v')^{\otimes (d-1)} \otimes v' \in \{0, \dots, k^d\}^{q_t^d}$. Define the **linear functional** $\ell_k : \mathcal{V}_k \to \mathbb{Q}$ by
$$\ell_k(B_0, B_1, \dots, B_k) \;:=\; \sum_{d=0}^k c_d \, (u^{\otimes d})^\top B_d \, (v')^{\otimes d}.$$

### Lemma 3 (Linearized Acceptance Criterion)
For every word $w \in \Sigma^*$, $\ell_k(\Psi_k(w)) = P_k(\#_A(w))$, and therefore
$$w \in L(A) \;\iff\; \ell_k(\Psi_k(w)) = 0.$$

*Proof.* By the mixed-product property for vectors, $(u^{\otimes d})^\top M'_A(w)^{\otimes d} (v')^{\otimes d} = (u^\top M'_A(w) v')^d = (\#_A(w))^d$ for every $d \ge 0$ (including $d = 0$, where both sides equal $1$). Summing with weights $c_d$ yields $\ell_k(\Psi_k(w)) = P_k(\#_A(w))$. By Lemma 2(3), $\#_A(w) \in \{0, 1, \dots, k\}$. If $w \in L(A)$, then $\#_A(w) \in \{1, \dots, k\}$, which are precisely the roots of $P_k$, so $\ell_k(\Psi_k(w)) = 0$. If $w \notin L(A)$, then $\#_A(w) = 0$, so $\ell_k(\Psi_k(w)) = P_k(0) = (-1)^k k! \neq 0$. $\blacksquare$

### 3.2 Deterministic Worklist Saturation Algorithm (with SLP Witness Tracking)

Given binarized $G' = (\Sigma, N', S, R')$ (Lemma 1) and trimmed $\varepsilon$-eliminated $A_{\mathrm{trim}}$ (Lemma 2, $q_t \ge 1$):

1. For each $X \in N'$, maintain an ordered list $\mathcal{B}_X$ of pairs $(B, \mathrm{id})$ where $B \in \mathcal{V}_k$ is a concrete integer block-tuple and $\mathrm{id}$ indexes an acyclic SLP production node stored in a global list $\mathcal{W}$. Maintain a FIFO worklist $Q_{\mathrm{work}}$ of newly inserted triples $(X, B, \mathrm{id})$.
2. Define helper `TryInsert(X, B, slp_rule)`:
   - Let $H \in \{0, \dots, k^k\}^{(m+1) \times N_k}$ ($m := |\mathcal{B}_X|$) be the integer matrix whose first $m$ rows are the flattened vectors of the elements currently in $\mathcal{B}_X$ and whose last row is the flattened vector of $B$.
   - Test whether $\operatorname{rank}_{\mathbb{Q}}(H) = m + 1$ (equivalently, $B \notin \operatorname{span}_{\mathbb{Q}}(\mathcal{B}_X)$) using exact Bareiss fraction-free Gaussian elimination directly on $H$.
   - If $\operatorname{rank}_{\mathbb{Q}}(H) = m + 1$: append `slp_rule` to $\mathcal{W}$ at fresh index $\mathrm{id}$, append $(B, \mathrm{id})$ to $\mathcal{B}_X$, and push $(X, B, \mathrm{id})$ onto $Q_{\mathrm{work}}$.
3. **Initialization:**
   - For each rule $X \to \varepsilon$ in $R'$: call `TryInsert(X, Psi_k(eps), ("eps",))`.
   - For each rule $X \to a$ in $R'$: call `TryInsert(X, Psi_k(a), ("term", a))`.
4. **Worklist Saturation Loop:** While $Q_{\mathrm{work}}$ is nonempty, pop $(Y, B, \mathrm{id}_B)$:
   - For every unit rule $X \to Y$ in $R'$: call `TryInsert(X, B, ("copy", id_B))`.
   - For every binary rule $X \to Y Z$ in $R'$ and every $(C, \mathrm{id}_C)$ currently in $\mathcal{B}_Z$: call `TryInsert(X, B * C, ("concat", id_B, id_C))`.
   - For every binary rule $X \to Z Y$ in $R'$ and every $(C, \mathrm{id}_C)$ currently in $\mathcal{B}_Z$: call `TryInsert(X, C * B, ("concat", id_C, id_B))`.
5. **Decision and Witness Output:**
   - Scan all $(B, \mathrm{id}) \in \mathcal{B}_S$ and compute the integer $\ell_k(B)$.
   - If there exists $(B, \mathrm{id}) \in \mathcal{B}_S$ with $\ell_k(B) \neq 0$: **REJECT** ($L(G) \not\subseteq L(A)$) and output the SLP $(\mathcal{W}, \mathrm{id})$.
   - Otherwise (including when $\mathcal{B}_S = \emptyset$): **ACCEPT** ($L(G) \subseteq L(A)$).

### 3.3 Proof of Correctness (Theorems 1 & 2)

For each $X \in N'$, let $\mathcal{M}_k(X) := \{\Psi_k(w) : w \in L_{G'}(X)\} \subseteq \mathcal{V}_k$, and let $\mathcal{B}_X^{\mathrm{fin}}$ denote the set of matrices $B$ in $\mathcal{B}_X$ upon termination.

**Claim 1 (Soundness and SLP Representation).** Every pair $(B, \mathrm{id})$ ever inserted into $\mathcal{B}_X$ satisfies that the SLP node $\mathrm{id}$ in $\mathcal{W}$ references only strictly earlier nodes (hence is acyclic), generates a concrete word $w_{\mathrm{id}} \in L_{G'}(X)$, and satisfies $B = \Psi_k(w_{\mathrm{id}}) \in \mathcal{M}_k(X)$. In particular, every entry of every stored or multiplied block-tuple lies in $\{0, 1, \dots, k^k\}$.

*Proof.* By immediate induction on the order of insertions into $\mathcal{W}$:
- `("eps",)` generates $\varepsilon \in L_{G'}(X)$ with $B = \Psi_k(\varepsilon)$.
- `("term", a)` generates $a \in L_{G'}(X)$ with $B = \Psi_k(a)$.
- `("copy", id_B)` for $X \to Y$ uses an earlier node $\mathrm{id}_B$ with $w_{\mathrm{id}_B} \in L_{G'}(Y) \subseteq L_{G'}(X)$ and $B = \Psi_k(w_{\mathrm{id}_B})$.
- `("concat", id_1, id_2)` for $X \to Y Z$ uses earlier nodes $\mathrm{id}_1, \mathrm{id}_2$ generating $w_1 \in L_{G'}(Y)$ and $w_2 \in L_{G'}(Z)$, so $w_1 w_2 \in L_{G'}(X)$ and $B_1 \cdot B_2 = \Psi_k(w_1) \cdot \Psi_k(w_2) = \Psi_k(w_1 w_2)$.
The entry bound $\le k^k$ follows from Lemma 2(3). $\blacksquare$

**Claim 2 (Exact Span Completeness at Termination).** Upon termination of the worklist loop,
$$\operatorname{span}_{\mathbb{Q}}\big(\mathcal{B}_X^{\mathrm{fin}}\big) \;=\; \operatorname{span}_{\mathbb{Q}}\big(\mathcal{M}_k(X)\big) \qquad \forall X \in N'.$$

*Proof.* The inclusion $\subseteq$ follows immediately from Claim 1. Conversely, observe first the **worklist invariant**: upon termination (when $Q_{\mathrm{work}} = \emptyset$), every inserted element $(Y, B, \mathrm{id}_B)$ has been popped and processed; therefore:
- For every unit rule $X \to Y$ and every $B \in \mathcal{B}_Y^{\mathrm{fin}}$, $B \in \operatorname{span}_{\mathbb{Q}}(\mathcal{B}_X^{\mathrm{fin}})$.
- For every binary rule $X \to Y Z$ and every $B \in \mathcal{B}_Y^{\mathrm{fin}}$ and $C \in \mathcal{B}_Z^{\mathrm{fin}}$, whichever of $(Y, B)$ or $(Z, C)$ was popped *later* encountered the other already present in $\mathcal{B}_Z$ or $\mathcal{B}_Y$ (and if $Y = Z$ and $B = C$, the loop pairs $B$ with itself since $(B, \mathrm{id}_B)$ is appended to $\mathcal{B}_Y$ before being pushed to $Q_{\mathrm{work}}$!), so `TryInsert(X, B * C, ...)` was called and hence $B \cdot C \in \operatorname{span}_{\mathbb{Q}}(\mathcal{B}_X^{\mathrm{fin}})$.

We now prove by induction on the height $h \ge 1$ of a derivation tree $T$ in $G'$ rooted at $X$ yielding $w \in L_{G'}(X)$ that $\Psi_k(w) \in \operatorname{span}_{\mathbb{Q}}(\mathcal{B}_X^{\mathrm{fin}})$:
- **Base case ($h = 1$):** The root rule is $X \to \varepsilon$ or $X \to a$, both processed in Step 3, so $\Psi_k(w) \in \operatorname{span}_{\mathbb{Q}}(\mathcal{B}_X^{\mathrm{fin}})$.
- **Inductive step ($h \ge 2$):**
  - If the root rule is a unit rule $X \to Y$, then $w \in L_{G'}(Y)$ has a derivation tree of height $h - 1$. By IH, $\Psi_k(w) = \sum_{B \in \mathcal{B}_Y^{\mathrm{fin}}} \alpha_B B$. By the worklist invariant, each $B \in \mathcal{B}_Y^{\mathrm{fin}}$ lies in $\operatorname{span}_{\mathbb{Q}}(\mathcal{B}_X^{\mathrm{fin}})$, hence so does $\Psi_k(w)$.
  - If the root rule is a binary rule $X \to Y Z$, then $w = w_1 w_2$ with $w_1 \in L_{G'}(Y)$ and $w_2 \in L_{G'}(Z)$ having derivation trees of heights $\le h - 1$. By IH, $\Psi_k(w_1) = \sum_{B \in \mathcal{B}_Y^{\mathrm{fin}}} \alpha_B B$ and $\Psi_k(w_2) = \sum_{C \in \mathcal{B}_Z^{\mathrm{fin}}} \beta_C C$. By multiplicativity of $\Psi_k$ and bilinearity of matrix multiplication in $\mathcal{V}_k$,
    $$\Psi_k(w) \;=\; \Psi_k(w_1) \cdot \Psi_k(w_2) \;=\; \sum_{B \in \mathcal{B}_Y^{\mathrm{fin}}} \sum_{C \in \mathcal{B}_Z^{\mathrm{fin}}} (\alpha_B \beta_C)\,(B \cdot C).$$
    By the worklist invariant, every $B \cdot C$ lies in $\operatorname{span}_{\mathbb{Q}}(\mathcal{B}_X^{\mathrm{fin}})$, hence so does $\Psi_k(w)$.

Thus $\mathcal{M}_k(X) \subseteq \operatorname{span}_{\mathbb{Q}}(\mathcal{B}_X^{\mathrm{fin}})$ for all $X \in N'$, completing Claim 2. $\blacksquare$

**Decision Equivalence and SLP Witness Bound:**
By Lemma 1, Lemma 3, Claim 2, and linearity of $\ell_k$:
$$L(G) \subseteq L(A) \;\iff\; \forall w \in L_{G'}(S),\ \ell_k(\Psi_k(w)) = 0 \;\iff\; \ell_k \equiv 0 \text{ on } \operatorname{span}_{\mathbb{Q}}(\mathcal{M}_k(S)) = \operatorname{span}_{\mathbb{Q}}(\mathcal{B}_S^{\mathrm{fin}}) \;\iff\; \forall B \in \mathcal{B}_S^{\mathrm{fin}},\ \ell_k(B) = 0.$$
(Notice this holds equally when $L(G) = \emptyset$, in which case $\mathcal{B}_S^{\mathrm{fin}} = \emptyset$ and both sides are true.)
If Step 5 finds $(B, \mathrm{id}) \in \mathcal{B}_S^{\mathrm{fin}}$ with $\ell_k(B) \neq 0$, then by Claim 1 and Lemma 3 the word $w_{\mathrm{id}} \in L_{G'}(S) = L(G)$ satisfies $\ell_k(\Psi_k(w_{\mathrm{id}})) = \ell_k(B) \neq 0$, hence $w_{\mathrm{id}} \in L(G) \setminus L(A)$. Since every insertion strictly increases $\dim \operatorname{span}_{\mathbb{Q}}(\mathcal{B}_X) \le N_k$, the total number of insertions across all $X \in N'$ is $|\mathcal{W}| \le |N'| N_k$, so the SLP $(\mathcal{W}, \mathrm{id})$ has size and height at most $|N'| N_k$ (hence $|w_{\mathrm{id}}| \le 2^{|N'| N_k}$), establishing Theorem 2.

### 3.4 Exact Turing-Machine Bit-Complexity Analysis

1. **Number of Insertions and Candidate Tests:**
   - Each $\mathcal{B}_X$ is linearly independent in $\mathcal{V}_k$, so $|\mathcal{B}_X^{\mathrm{fin}}| \le N_k \le (k+1) q_t^{2k}$ for every $X \in N'$.
   - Total insertions across all $X \in N'$: at most $|N'| N_k = O(|G| q^{2k})$.
   - Each unit rule $X \to Y$ triggers at most $|\mathcal{B}_Y^{\mathrm{fin}}| \le N_k$ calls to `TryInsert`; each binary rule $X \to Y Z$ triggers at most $2 |\mathcal{B}_Y^{\mathrm{fin}}| \cdot |\mathcal{B}_Z^{\mathrm{fin}}| \le 2 N_k^2$ calls (at most twice per pair if both are processed).
   - Total calls to `TryInsert` across the entire algorithm: $O(|R'| N_k^2) = O(|G| q^{4k})$.

2. **Exact Bit-Length Bounds (Zero Coefficient Blowup):**
   - By Claim 1, every matrix $B$ stored in $\mathcal{B}_X$ and every product $B \cdot C$ computed in Step 4 has integer entries in $\{0, 1, \dots, k^k\}$. Computing $B \cdot C$ multiplies $k+1$ pairs of square matrices of sizes $q_t^d \times q_t^d$ ($0 \le d \le k$), taking $O(\sum_{d=0}^k q_t^{3d}) = O((k+1) q_t^{3k})$ arithmetic operations on integers bounded by $q_t^k k^{2k}$ (bit-length $O(k \log(q_t k + 1))$).
   - Each `TryInsert` call tests whether an $(m+1) \times N_k$ integer matrix $H$ ($m \le N_k$, immediately rejecting if $m = N_k$, so Bareiss only runs when $m + 1 \le N_k$) with entries in $\{0, \dots, k^k\}$ has full row rank $m + 1$. By **Bareiss's (1968) exact fraction-free Gaussian elimination** (with row/column pivoting, cf. Edmonds 1967), every intermediate integer $h^{(r)}_{ij}$ produced after eliminating the first $r$ pivots ($1 \le r \le m$) equals an exact $(r+1) \times (r+1)$ minor of the raw matrix $H$. By Hadamard's inequality, every $s \times s$ minor of $H$ ($1 \le s \le m + 1 \le N_k$) has absolute value at most
     $$\big(\sqrt{s} \cdot k^k\big)^{s} \;\le\; \big(\sqrt{N_k} \cdot k^k\big)^{s} \;\le\; \big(N_k \cdot k^{2k}\big)^{N_k / 2},$$
     whose bit-length is at most
     $$B_k \;:=\; O\!\big(N_k (\log(N_k + 1) + k \log(k + 1))\big) \;=\; O\!\big(k^2 q_t^{2k} \log(q_t k + 1)\big).$$
   - Thus each Bareiss rank test performs $O(N_k^3)$ exact integer operations on $O(B_k)$-bit integers, taking time $O(N_k^3 B_k^2) = \tilde{O}(N_k^5) = \mathrm{poly}(q^k)$ for fixed $k$.
   - Step 5 evaluates $\ell_k(B)$ for at most $N_k$ matrices $B \in \mathcal{B}_S^{\mathrm{fin}}$, with $|c_d| \le k! \cdot 2^k$ and coordinates of $u^{\otimes d}, B_d, (v')^{\otimes d}$ bounded by $k^k$, taking time $O(N_k^2 \cdot (k \log(q_t k + 1))^2)$.
   - Total deterministic running time: $O(|G| \cdot N_k^2 \cdot N_k^3 B_k^2) = \mathrm{poly}(|G|, q^{O(k)})$ for every fixed $k \ge 1$.

### 3.5 $\mathbf{PTIME}$-Hardness of `DCFG ⊆ UFA` (Over Fixed Binary Alphabet $\{0, 1\}$)

We give a self-contained deterministic logspace reduction from the $\mathbf{PTIME}$-complete **Monotone Circuit Value Problem** (`MCVP`) to `DCFG ⊆ UFA` over the fixed binary alphabet $\Sigma = \{0, 1\}$ with a fixed $2$-state trim UFA (indeed DFA) $A_1$ accepting $\{1\}$.

Let $C$ be a monotone Boolean circuit with gates $g_1, \dots, g_m$ (each an input constant `TRUE`/`FALSE`, an `AND` gate $g_i = g_j \land g_\ell$, or an `OR` gate $g_i = g_j \lor g_\ell$, with $j, \ell < i$) and output gate $g_m$. Define the context-free grammar $G_C$ over $\Sigma = \{0, 1\}$ with nonterminals $\{S, X_1, \dots, X_m\}$ and productions:
- $S \to 0 X_m$;
- if $g_i$ is constant `TRUE`: $X_i \to 0$;
- if $g_i$ is constant `FALSE`: no productions for $X_i$;
- if $g_i = g_j \land g_\ell$: $X_i \to X_j X_\ell$;
- if $g_i = g_j \lor g_\ell$: $X_i \to 0 X_j \mid 1 X_\ell$.

**Claim 3:** $G_C$ is a `DCFG` (and hence a `UCFG` and `CFG`), constructible in deterministic logspace, and $L(G_C) \subseteq \{1\} \iff \operatorname{val}(g_m) = 0$.

*Proof.* A top-down predictive DPDA accepting by empty stack starts with stack `[S]` and executes deterministically on the top stack symbol:
- `S`: read `0`, replace `S` with `X_m`;
- `X_i` (`TRUE`): read `0`, pop `X_i`;
- `X_i` (`FALSE`): reject (no transition);
- `X_i` (`AND` $g_j \land g_\ell$): $\varepsilon$-transition popping `X_i` and pushing `X_\ell` then `X_j` (no input-reading transition exists for `X_i`, preserving DPDA determinism);
- `X_i` (`OR` $g_j \lor g_\ell$): read `0` and replace `X_i` with `X_j`, or read `1` and replace `X_i` with `X_\ell`.

Every stack symbol has either a single $\varepsilon$-move (and no input-reading move) or at most one move per input symbol in $\{0, 1\}$ (and no $\varepsilon$-move), so $G_C$ is a `DCFG` (in fact an LL(1) grammar). By structural induction on $i = 1, \dots, m$, $L_{G_C}(X_i) \neq \emptyset \iff \operatorname{val}(g_i) = 1$. Since every word in $L(G_C) = 0 \cdot L_{G_C}(X_m)$ starts with `0`, $L(G_C) \cap \{1\} = \emptyset$. Letting $A_1$ be the $2$-state trim UFA recognizing $\{1\}$ ($Q = \{0, 1\}$, $I = \{0\}$, $F = \{1\}$, $\Delta = \{(0, 1, 1)\}$), we obtain:
$$L(G_C) \subseteq L(A_1) \;\iff\; L(G_C) = \emptyset \;\iff\; \operatorname{val}(g_m) = 0.$$
Since `MCVP` is $\mathbf{PTIME}$-complete under logspace reductions and $\mathbf{PTIME}$ is closed under complement, `DCFG ⊆ UFA`, `UCFG ⊆ UFA`, and `CFG ⊆ UFA` (and `DCFG ⊆ k-AFA`, `UCFG ⊆ k-AFA`, `CFG ⊆ k-AFA` for every fixed $k \ge 1$) are all $\mathbf{PTIME}$-hard. Together with Sections 3.1–3.4, this completes the proof of Theorem 1. $\blacksquare$

---

## 4. Proof of Proposition 3 (Why Additive Measure Approximation Fails to Decide `DCFG ⊆ UFA` in `PTIME`)

For any $m \ge 1$, consider the acyclic DCFG $G_m$ over $\Sigma = \{a, c\}$ with $m + 1$ nonterminals $X_0, \dots, X_m$ (start symbol $X_m$) and rules:
$$X_0 \to a \mid c, \qquad X_{i+1} \to X_i X_i \quad (0 \le i \le m - 1).$$
Clearly $G_m$ is an acyclic LL(1) DCFG of size $O(m)$ recognizing $L(G_m) = \{a, c\}^{2^m}$ (every word has length $2^m$ and a unique balanced binary parse tree). Let $A$ be the $2$-state trim DFA (hence UFA) over $\{a, c\}$ recognizing $\{a, c\}^* a \{a, c\}^*$ (all words containing at least one `$a$`). Then $L(G_m) \setminus L(A) = \{c^{2^m}\}$ is nonempty, so $L(G_m) \not\subseteq L(A)$.

Under any probabilistic assignment of positive rule probabilities to $G_m$ — in particular assigning probability $p \in (0, 1)$ to $X_0 \to a$ and $1 - p$ to $X_0 \to c$, and probability $1$ to each unique rule $X_{i+1} \to X_i X_i$ — the induced distribution $\mu_{G_m}$ over $L(G_m)$ is the $2^m$-fold i.i.d. Bernoulli product, so
$$1 - \mu_{G_m}(L(A)) \;=\; \mu_{G_m}\big(\{c^{2^m}\}\big) \;=\; (1 - p)^{2^m}.$$
For the natural uniform choice $p = 1/2$, $1 - \mu_{G_m}(L(A)) = 2^{-2^m}$ (more generally, for any constant $p \in (0, 1)$ bounded away from $0$, $\log_2(1 / (1 - \mu_{G_m}(L(A)))) = 2^m \log_2(1/(1-p)) = \Omega(2^m)$, and for any $p \in (0, 1)$ fixed from $G_m$ alone independently of $A$, at least one of the two $2$-state DFAs $\{a,c\}^* a \{a,c\}^*$ or $\{a,c\}^* c \{a,c\}^*$ has gap $\min(p, 1-p)^{2^m} \le 2^{-2^m}$). Hence distinguishing $\mu_{G_m}(L(A)) = 1$ from $\mu_{G_m}(L(A)) < 1$ via additive approximation requires $\varepsilon < 2^{-2^m}$ (for $p = 1/2$, or on at least one of those two DFAs for any $A$-independent rule probabilities), i.e., $\log(1/\varepsilon) = \Omega(2^m)$, taking exponential time even if $\mu_G(L(A))$ can be approximated to error $\varepsilon$ in time $\mathrm{poly}(|G|, |A|, \log(1/\varepsilon))$. $\blacksquare$
