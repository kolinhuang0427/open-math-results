# Impossibility of a 1-Way DPDT-Encoded Universal Pushdown Automaton

## Main Theorem

**Theorem 1 (Resolution of Kudlek's Conjecture).**
*There does not exist a universal pushdown automaton whose encoding is performed by a 1-way deterministic pushdown transducer (`1-DPDT`). Specifically, for any finite alphabets $\Gamma, \Sigma_U$, any representation function $R$ mapping each deterministic finite automaton $M$ over $\{0, 1\}$ to a string $R(M) \in \Gamma^*$, any `1-DPDT` $T$ (with or without an explicit input endmarker) computing a partial function $\tau : \Gamma^* \# \{0, 1\}^* \rightharpoonup \Sigma_U^*$, and any 1-way nondeterministic pushdown automaton (`1-NPDA`) $U$ over $\Sigma_U$, there exist a unary cyclic DFA $M_N$ recognizing $\{0^N\}^* \subseteq \{0, 1\}^*$ ($N \ge 1$) and an integer $m \ge 0$ such that either $\tau(R(M_N) \# 0^m)$ is undefined or*
$$\tau(R(M_N) \# 0^m) \in L(U) \;\not\!\!\iff\; N \mid m.$$

This settles in the affirmative the conjecture of Manfred Kudlek (*On the Existence of Universal Finite or Pushdown Automata*, Electronic Proceedings in Theoretical Computer Science **88**, 2012, pp. 79–86, `doi:10.4204/EPTCS.88.7`, Section 6, p. 85): *"Our conjecture is that 1-way deterministic [pushdown transducers] are not sufficient for the existence of a universal pushdown automaton."*

Moreover, Theorem 1 holds unconditionally: it requires **neither** an inverse `1-DPDT` decoder $\tau'$, **nor** Kudlek's suggested restriction $\tau(\mathbf{CF}) \subseteq \mathbf{CF}$, **nor** any regularity or length bound on the representation $R(M)$, and it rules out simulating even the unary regular family $\{0^N\}^*$ ($N \ge 1$). Corollary 2 extends the same impossibility to reversed representations $w \# R(M)$.

---

## 1. Formal Definitions

Following Kudlek (EPTCS 88, 2012, Section 2, pp. 79–80):

- A **1-way deterministic pushdown transducer (`1-DPDT`)** is a tuple $T = (Q_T, \Sigma_i, \Sigma_o, \Delta_T, \bot, q_0, Q_f, \rho_T)$, where $Q_T$ is a finite set of states, $\Sigma_i$ and $\Sigma_o$ are finite input and output alphabets, $\Delta_T$ is a finite pushdown alphabet with stack-bottom marker $\bot \in \Delta_T$ (denoted by the dollar symbol in Kudlek 2012), $q_0 \in Q_T$ is the initial state, $Q_f \subseteq Q_T$ is the set of accepting states, and $\rho_T$ is a deterministic transition function. To make our impossibility result as general as possible, we allow:
  - arbitrary bounded-length pushes and outputs per transition: $\rho_T : Q_T \times (\Sigma_i \cup \{\lambda, \dashv\}) \times \Delta_T \rightharpoonup \Sigma_o^* \times \Delta_T^* \times Q_T$, where determinism means that for every $(q, X) \in Q_T \times \Delta_T$, if $\rho_T(q, \lambda, X)$ is defined then $\rho_T(q, a, X)$ is undefined for all $a \in \Sigma_i \cup \{\dashv\}$;
  - an optional explicit end-of-input marker $\dashv \notin \Sigma_i$ (the markerless model is the special case where on $\dashv$, $T$ immediately halts emitting $\lambda$);
  - acceptance by final state or empty stack.
  Starting from $(q_0, \bot)$ on input $z \dashv$, if $T$ halts in an accepting configuration after emitting $y \in \Sigma_o^*$, we write $\tau(z) = y$. The bottom symbol $\bot$ is never popped while reading $z$ (or if empty-stack acceptance is used, popping $\bot$ immediately halts).
- A **1-way nondeterministic pushdown automaton (`1-NPDA`)** $U$ over $\Sigma_U$ accepts a context-free language $L(U) \subseteq \Sigma_U^*$.
- For each integer $N \ge 1$, let $M_N$ be the $N$-state DFA over $\{0, 1\}$ recognizing $L_N := \{0^N\}^* = \{0^m : N \mid m\}$.

---

## 2. Ultimate Periodicity of a `1-DPDT` on Unary Suffixes

**Lemma 1 (Uniform Periodic Structure of $\tau(z 0^m)$).**
*Let $T = (Q_T, \Sigma_i, \Sigma_o, \Delta_T, \bot, q_0, Q_f, \rho_T)$ be a `1-DPDT` (with or without endmarker $\dashv$). There exists a finite set $\mathcal{F}_T$ of triples $(P', V, W) \in \mathbb{Z}_{\ge 1} \times \Sigma_o^* \times \Sigma_o^*$ (with $|\mathcal{F}_T| \le |Q_T| \cdot |\Delta_T|$), depending **only** on $T$, with the following property: for every prefix $z \in \Sigma_i^*$ such that $\tau(z 0^m)$ is defined for all $m \ge 0$, there exist $(P', V, W) \in \mathcal{F}_T$, an integer $m_1 \ge 0$, and strings $A, B, C \in \Sigma_o^*$ such that for all $r \in \mathbb{N}$,*
$$\tau\big(z \, 0^{m_1 + r P'}\big) \;=\; A \, V^r \, B \, W^r \, C.$$

*Proof.* Fix $z \in \Sigma_i^*$ such that $\tau(z 0^m)$ is defined for all $m \ge 0$. Consider the unique infinite deterministic run $\mathcal{R}$ of $T$ fed $z$ followed by $0^\omega$ (with no endmarker $\dashv$). Because $\tau(z 0^m)$ is defined for arbitrarily large $m$, $\mathcal{R}$ cannot enter a $\lambda$-loop or dead state and must read infinitely many `0`s.

Let $t_{\mathrm{start}}$ be the step index right after $T$ consumes the last symbol of $z$, and write $(q(t), \gamma(t))$ for the state and stack (top symbol on the right, $|\gamma(t)| \ge 1$) at step $t \ge t_{\mathrm{start}}$. Define the infinite sequence of **valley times** $t_{\mathrm{start}} \le t_1 < t_2 < t_3 < \cdots$ inductively:
- $t_1$ is the smallest $t \ge t_{\mathrm{start}}$ minimizing $|\gamma(t)|$ over all $t \ge t_{\mathrm{start}}$;
- for each $k \ge 1$, $t_{k+1}$ is the smallest $t > t_k$ minimizing $|\gamma(t)|$ over all $t > t_k$.

By construction, $|\gamma(t_1)| \le |\gamma(t_2)| \le \cdots$, and for every $k \ge 1$ and every $t \ge t_k$, $|\gamma(t)| \ge |\gamma(t_k)|$. Consequently, from step $t_k$ onward, $T$ never inspects any stack cell strictly below height $|\gamma(t_k)|$, so the infinite suffix of $\mathcal{R}$ starting at $t_k$ is uniquely determined by the pair $(q(t_k), X(t_k)) \in Q_T \times \Delta_T$, where $X(t_k)$ is the top symbol of $\gamma(t_k)$.

By the pigeonhole principle, there exist $1 \le k_1 < k_2 \le |Q_T||\Delta_T| + 1$ such that
$$(q(t_{k_1}), X(t_{k_1})) \;=\; (q(t_{k_2}), X(t_{k_2})) \;=:\; (q^*, X^*);$$
choose $k_2 > k_1$ minimal with this property. Let $\gamma(t_{k_1}) = \gamma_{\mathrm{bot}} X^*$ (with $|\gamma_{\mathrm{bot}}| = |\gamma(t_{k_1})| - 1$). Between $t_{k_1}$ and $t_{k_2}$, the stack height never drops below $|\gamma(t_{k_1})|$, so $\gamma(t_{k_2}) = \gamma_{\mathrm{bot}} \alpha X^*$ for some $\alpha \in \Delta_T^*$, while $T$ emits some $v \in \Sigma_o^*$ and consumes some $P \ge 0$ copies of `0`. We must have $P \ge 1$; otherwise $T$ would repeat $(q^*, X^*)$ using only $\lambda$-transitions without dropping below $|\gamma(t_{k_1})|$, looping forever without reading input. Crucially, because the suffix of $\mathcal{R}$ from $t_{k_1}$ onward depends only on $(q^*, X^*)$, the tuple $(P, v, \alpha)$ and the exact sequence of transitions between $t_{k_1}$ and $t_{k_2}$ are uniquely determined by the single pair $(q^*, X^*) \in Q_T \times \Delta_T$.

Since $P \ge 1$, there is a step $t_{\mathrm{read}} \in [t_{k_1}, t_{k_2})$ at which $T$ has no applicable $\lambda$-transition and is about to read the next input symbol (`0` or $\dashv$). Let $m_0 \ge 0$ be the number of `0`s read before $t_{\mathrm{read}}$. By induction on $j \ge 0$, immediately before reading the $(m_0 + j P + 1)$-st symbol after $z$, $T$ stands in configuration
$$\big(q_{\mathrm{read}},\; \gamma_{\mathrm{bot}} \, \alpha^j \, \beta_{\mathrm{read}}\big)$$
and has emitted $u_{\mathrm{pre}} \cdot v_{\mathrm{cyc}}^j$, where $q_{\mathrm{read}} \in Q_T$, $\beta_{\mathrm{read}} \in \Delta_T^+$, and $v_{\mathrm{cyc}} \in \Sigma_o^*$ (a cyclic rotation of $v$) depend only on $(q^*, X^*)$, while $u_{\mathrm{pre}} \in \Sigma_o^*$ depends on $z$.

Now consider feeding the endmarker $\dashv$ at $m = m_0 + j P$. From $(q_{\mathrm{read}}, \beta_{\mathrm{read}})$, $T$ consumes $\dashv$ and executes deterministic $\lambda$-transitions:
- **Case 1:** Starting from $(q_{\mathrm{read}}, \beta_{\mathrm{read}})$ on $\dashv$, $T$ halts without ever popping all of $\beta_{\mathrm{read}}$ (or $\alpha = \lambda$). Then for all $j \ge 0$, the post-$\dashv$ output is a fixed string $w_{\mathrm{end}}$ (independent of $j$; if $\alpha = \lambda$, it depends on $\gamma_{\mathrm{bot}}$ but not on $j$), yielding $\tau(z 0^{m_0 + j P}) = u_{\mathrm{pre}} \cdot v_{\mathrm{cyc}}^j \cdot w_{\mathrm{end}}$, i.e., $(P', V, W) = (P, v_{\mathrm{cyc}}, \lambda)$.
- **Case 2:** Starting from $(q_{\mathrm{read}}, \beta_{\mathrm{read}})$ on $\dashv$, $T$ pops all of $\beta_{\mathrm{read}}$, emitting a fixed $w_{\mathrm{mid}}$ and landing in state $q_1 \in Q_T$ atop $\gamma_{\mathrm{bot}} \alpha^j$ (with $\alpha \neq \lambda$). Define the deterministic partial transition map on a single copy of $\alpha$: for each $q \in Q_T$, starting in $(q, \alpha)$ on $\lambda$-moves (post-$\dashv$), either $T$ halts without popping all of $\alpha$ (emitting some $e(q) \in \Sigma_o^*$), or $T$ pops all of $\alpha$, emitting $f(q) \in \Sigma_o^*$ and entering $\pi_\alpha(q) \in Q_T$. Trace $q_1, q_2 = \pi_\alpha(q_1), \dots$ in $Q_T$:
  - **Subcase 2a:** Some $q_{s_0 + 1}$ ($0 \le s_0 < |Q_T|$) halts inside $\alpha$. Then for all $r \ge 0$ with $j = s_0 + 1 + r$, $T$ pops $s_0$ copies of $\alpha$ and halts inside the $(s_0 + 1)$-st copy without touching $\gamma_{\mathrm{bot}}$, emitting a constant suffix $w_{\mathrm{end}} = w_{\mathrm{mid}} f(q_1) \cdots f(q_{s_0}) e(q_{s_0+1})$. Thus $\tau(z 0^{m_0 + (s_0 + 1 + r) P}) = (u_{\mathrm{pre}} v_{\mathrm{cyc}}^{s_0 + 1}) \cdot v_{\mathrm{cyc}}^r \cdot w_{\mathrm{end}}$, giving $(P', V, W) = (P, v_{\mathrm{cyc}}, \lambda)$.
  - **Subcase 2b:** The orbit never halts inside $\alpha$. By the pigeonhole principle on $Q_T$, there exist $0 \le s_0 < |Q_T|$ and $1 \le D \le |Q_T|$ such that $\pi_\alpha^D(q_{s_0 + 1}) = q_{s_0 + 1}$. Set $w_{\mathrm{cyc}} := f(q_{s_0 + 1}) f(q_{s_0 + 2}) \cdots f(q_{s_0 + D})$. For every $r \ge 0$, setting $j := s_0 + r D$ and $m_1 := m_0 + s_0 P$: after popping $s_0$ copies of $\alpha$, $T$ has emitted $w_0 := w_{\mathrm{mid}} f(q_1) \cdots f(q_{s_0})$ and enters $q_{s_0 + 1}$; popping the remaining $r D$ copies of $\alpha$ emits $w_{\mathrm{cyc}}^r$ and returns to $q_{s_0 + 1}$ atop $\gamma_{\mathrm{bot}}$; finally, processing $\gamma_{\mathrm{bot}}$ from $q_{s_0 + 1}$ emits a fixed string $w_{\mathrm{bot}}$ independent of $r$. Thus
    $$\tau\big(z \, 0^{m_1 + r (D P)}\big) \;=\; (u_{\mathrm{pre}} v_{\mathrm{cyc}}^{s_0}) \cdot (v_{\mathrm{cyc}}^D)^r \cdot w_0 \cdot w_{\mathrm{cyc}}^r \cdot w_{\mathrm{bot}},$$
    giving $(P', V, W) = (D P,\ v_{\mathrm{cyc}}^D,\ w_{\mathrm{cyc}})$.

In all cases, $(P', V, W)$ depends solely on $(q^*, X^*) \in Q_T \times \Delta_T$, so $|\mathcal{F}_T| \le |Q_T| \cdot |\Delta_T|$. $\square$

---

## 3. Uniform Step-Size Lemma for Fixed Context-Free Languages

**Lemma 2 (Uniform Step-Size Lemma for $A V^r B W^r C \in L$).**
*Let $L \subseteq \Sigma^*$ be a fixed context-free language and let $V, W \in \Sigma^*$ be fixed strings, not both empty. There exists a positive integer constant $M = M(L, V, W)$, depending **only** on $L, V, W$ (and independent of $A, B, C \in \Sigma^*$), such that for all $A, B, C \in \Sigma^*$:*
*if $S := \{r \in \mathbb{N} : A V^r B W^r C \in L\}$ is infinite, then there exist $r \in S$ and $d \in \{1, 2, \dots, M\}$ such that $r + d \in S$.*

*Proof.* First assume both $V \neq \lambda$ and $W \neq \lambda$. Introduce two fresh symbols $\alpha, \beta \notin \Sigma$, set $\Sigma_1 := \Sigma \cup \{\alpha, \beta\}$, and define the homomorphism $h : \Sigma_1^* \to \Sigma^*$ by $h(\alpha) = V$, $h(\beta) = W$, and $h(c) = c$ for all $c \in \Sigma$. Because $\mathbf{CF}$ is closed under inverse homomorphism, $L' := h^{-1}(L) \subseteq \Sigma_1^*$ is a fixed context-free language depending only on $(L, V, W)$. Fix a Chomsky Normal Form grammar $G = (V_G, \Sigma_1, R_G, S_{\mathrm{init}})$ generating $L' \setminus \{\lambda\}$, with $g := |V_G| \ge 1$ nonterminals (rules have the form $X \to YZ$ or $X \to c$). For all $A, B, C \in \Sigma^*$ and $r \ge 1$, we have $A \alpha^r B \beta^r C \in L(G) \iff A V^r B W^r C \in L$.

Set $M_1 := g \cdot 2^g$ and $M := M_1^2 = g^2 \cdot 4^g$, depending solely on $G$ (hence solely on $(L, V, W)$).

Now fix arbitrary $A, B, C \in \Sigma^*$ such that $S$ is infinite, let $L_0 := |A| + |B| + |C|$, and set
$$R_{\mathrm{core}} \;:=\; 2 + (2 L_0 + 3) \cdot g \cdot 2^g.$$
Because $S$ is infinite, choose $r \in S$ with
$$r \;>\; (M_1 + 1) \cdot R_{\mathrm{core}},$$
and let $\mathcal{T}$ be a derivation tree of $w_r := A \alpha^r B \beta^r C$ in $G$. (We treat pre-terminal nodes $X \to c$ as the leaves of the nonterminal tree $\mathcal{T}$, so every internal node has two children in $\mathcal{T}$.)

Mark the following set of **special leaves** of $\mathcal{T}$: all $L_0$ leaves belonging to $A$, $B$, and $C$, together with the **last** leaf of $\alpha^r$ and the **first** leaf of $\beta^r$ (at most $K_{\mathrm{mark}} := L_0 + 2$ marked leaves in total). Let $\mathcal{M}$ be the set of all nodes in $\mathcal{T}$ that are ancestors of at least one marked leaf (including the marked leaves themselves). Call a node of $\mathcal{M}$ a **branching node** if both of its children lie in $\mathcal{M}$. Because $\mathcal{M}$ is a rooted binary tree with at most $L_0 + 2$ leaves, $\mathcal{M}$ has at most $L_0 + 1$ branching nodes; removing all marked leaves and branching nodes decomposes the remaining nodes of $\mathcal{M}$ into at most $2 K_{\mathrm{mark}} - 1 = 2 L_0 + 3$ maximal **unbranching chains** (directed paths in $\mathcal{M}$ where every node has one child in $\mathcal{M}$ and one **off-chain child** outside $\mathcal{M}$).

Observe two critical structural properties of any off-chain subtree $v \notin \mathcal{M}$:
1. Since $v$ contains no marked leaf, $\mathrm{yield}(v)$ contains no letter of $A, B, C$, nor the last $\alpha$, nor the first $\beta$; hence $v$ is either **pure-$\alpha$** ($\mathrm{yield}(v) \in \alpha^+$) or **pure-$\beta$** ($\mathrm{yield}(v) \in \beta^+$).
2. Along any single unbranching chain $C_i$, all **left** off-chain children have the same type (all pure-$\alpha$, or all pure-$\beta$), and all **right** off-chain children have the same type (all pure-$\alpha$, or all pure-$\beta$). Indeed, if $C_i$ had both a pure-$\alpha$ left off-chain child and a pure-$\beta$ left off-chain child, the marked last leaf of $\alpha^r$ would lie between them, forcing a branching node of $\mathcal{M}$ strictly inside $C_i$—contradicting that $C_i$ is unbranching (and symmetrically for right off-chain children using the marked first leaf of $\beta^r$). Moreover, since $\alpha^r$ precedes $\beta^r$, any context $\Delta$ excised from a pure subtree or from an unbranching chain $C_i$ has left yield in $\alpha^*$ or $\beta^*$ (immediately adjacent to the same region) and right yield in $\alpha^*$ or $\beta^*$ (immediately adjacent to the same region).

We now iteratively shrink $\mathcal{T} = \mathcal{T}_t \to \mathcal{T}_{t-1} \to \cdots \to \mathcal{T}_0 = \mathcal{T}_{\mathrm{core}}$ while preserving all $L_0 + 2$ marked leaves (hence preserving the exact branching/chain skeleton of $\mathcal{M}$) and recording for each step $j$ the excised context $\Delta_j$ and its yield counts $(a_j, b_j) \in \mathbb{N}^2$ (number of $\alpha$'s and $\beta$'s removed):
- **Step 1 (Shrink deep pure subtrees):** While there exists an off-chain subtree $v \notin \mathcal{M}$ containing a root-to-leaf path of at least $g + 1$ nonterminal nodes, choose a lowest node $u$ in $v$ having a root-to-leaf path of $g + 1$ nonterminals. Both children of $u$ have maximum path length $\le g$ (hence yield $\le 2^{g-1}$), so $|\mathrm{yield}(u)| \le 2^g$. By the pigeonhole principle on $V_G$, two nodes $u_1 \succ u_2$ on that path share a nonterminal $X \in V_G$. Replace $u_1$ by $u_2$: this removes a pure pump $(a, 0)$ or $(0, b)$ with $1 \le a + b \le 2^g - 1 < M_1$.
- **Step 2 (Shrink long unbranching chains):** Once Step 1 no longer applies, every off-chain subtree has yield at most $2^{g-1} < 2^g$. While any unbranching chain $C_i$ has at least $g + 1$ nodes, pick two nodes $u_1 \succ u_2$ among its top $g + 1$ nodes sharing a nonterminal $X \in V_G$. At most $g$ off-chain subtrees hang between $u_1$ and $u_2$, each of yield $\le 2^g$. Replace $u_1$ by $u_2$: this removes a context $\Delta$ with yield counts $(a, b)$ satisfying $1 \le a + b \le g \cdot 2^g = M_1$.

When neither step applies, let $\mathcal{T}_{\mathrm{core}} = \mathcal{T}_0$ have yield $A \alpha^{r_1} B \beta^{r_2} C$. Every leaf of $\alpha^{r_1}$ and $\beta^{r_2}$ is either one of the $2$ marked leaves (last $\alpha$, first $\beta$) or lies in one of the off-chain subtrees hanging off the $\le 2 L_0 + 3$ unbranching chains (each of length $\le g$ and off-chain yield $\le 2^g$; branching nodes have both children in $\mathcal{M}$ and marked leaves have no children). Hence
$$r_1 + r_2 \;\le\; 2 + (2 L_0 + 3) \cdot g \cdot 2^g \;=\; R_{\mathrm{core}}.$$

**Re-insertion with arbitrary multiplicities.** Reversing the excision sequence $\mathcal{T}_0 \to \mathcal{T}_1 \to \cdots \to \mathcal{T}_t = \mathcal{T}$, at step $j$ a context $\Delta_j$ (with hole label $X_j$ and counts $(a_j, b_j)$) is inserted at a node $w_j$ (label $X_j$) of $\mathcal{T}_{j-1}$. For **any** choice of integers $k_1, \dots, k_t \in \mathbb{N}$, define trees $\mathcal{T}'_0, \dots, \mathcal{T}'_t$ starting from $\mathcal{T}'_0 = \mathcal{T}_0$: at step $j$, replace the canonical copy of $w_j$ in $\mathcal{T}'_{j-1}$ by $\Delta_j^{1 + k_j}(w_j)$ (nesting $\Delta_j$ exactly $1 + k_j$ times around $w_j$, and taking the innermost copy of $\Delta_j$ as the canonical image of $\Delta_j$'s nodes for subsequent steps). By induction on $j$ and the boundary-compatibility property (2) above, each $\mathcal{T}'_j$ is a valid derivation tree in $G$ whose yield preserves $A, B, C$ and adds $\sum_{i=1}^j k_i a_i$ copies of $\alpha$ inside $\alpha^*$ and $\sum_{i=1}^j k_i b_i$ copies of $\beta$ inside $\beta^*$. At $j = t$, we conclude:
$$\forall k_1, \dots, k_t \in \mathbb{N}, \qquad A \; \alpha^{\,r + \sum_{j=1}^t k_j a_j} \; B \; \beta^{\,r + \sum_{j=1}^t k_j b_j} \; C \;\in\; L(G). \tag{$\dagger$}$$

**Balancing the $\alpha$ and $\beta$ increments.** By construction, $\sum_{j=1}^t a_j = r - r_1$ and $\sum_{j=1}^t b_j = r - r_2$, so
$$\left|\sum_{j=1}^t (a_j - b_j)\right| \;=\; |r_2 - r_1| \;\le\; R_{\mathrm{core}},$$
while $\sum_{j=1}^t (a_j + b_j) = 2r - (r_1 + r_2) \ge 2r - R_{\mathrm{core}} > M_1 R_{\mathrm{core}}$. Because every pump satisfies $a_j + b_j \le M_1$, we obtain $t > R_{\mathrm{core}}$. Consequently:
- It is impossible that $a_j > b_j$ for all $j \in \{1, \dots, t\}$ (that would give $\sum (a_j - b_j) \ge t > R_{\mathrm{core}}$).
- It is impossible that $a_j < b_j$ for all $j \in \{1, \dots, t\}$ (that would give $\sum (b_j - a_j) \ge t > R_{\mathrm{core}}$).

Therefore, one of two cases holds:
1. There exists $j$ with $a_j = b_j \ge 1$. Setting $k_j = 1$ and all other $k_i = 0$ in $(\dagger)$ gives $r + d \in S$ with $1 \le d := a_j \le M_1 \le M$.
2. There exist $j_1, j_2$ with $a_{j_1} > b_{j_1}$ and $a_{j_2} < b_{j_2}$. Setting $k_{j_1} := b_{j_2} - a_{j_2} \ge 1$, $k_{j_2} := a_{j_1} - b_{j_1} \ge 1$, and all other $k_i = 0$ in $(\dagger)$ adds
   $$d \;:=\; a_{j_1}(b_{j_2} - a_{j_2}) + a_{j_2}(a_{j_1} - b_{j_1}) \;=\; b_{j_1}(b_{j_2} - a_{j_2}) + b_{j_2}(a_{j_1} - b_{j_1}) \;=\; a_{j_1} b_{j_2} - a_{j_2} b_{j_1}$$
   to **both** exponents! Since $a_{j_1} > b_{j_1} \ge 0$ and $b_{j_2} > a_{j_2} \ge 0$, we have $1 \le d \le M_1^2 = M$, yielding $r + d \in S$.

**Single-variable case ($W = \lambda$ or $V = \lambda$).** If $W = \lambda$ and $V \neq \lambda$, write $A V^r B W^r C = A V^r (B C)$, apply the identical homomorphism $h(\alpha) = V$ and CNF tree-shrinking with $L_0 + 1$ marked leaves (all leaves of $A$ and $B C$, plus the last $\alpha$). Choosing $r > 1 + (2 L_0 + 1) g 2^g$ forces $t \ge 1$, and picking any excised pump $a_1 \in \{1, \dots, M_1\}$ with $k_1 = 1$ yields $r + a_1 \in S$ with $1 \le a_1 \le M_1 \le M$. The case $V = \lambda, W \neq \lambda$ is symmetric. $\square$

---

## 4. Proof of Theorem 1 and Corollary 2

*Proof of Theorem 1.* Suppose for contradiction that $(R, T, U)$ simulates every unary cyclic DFA $M_N$ ($N \ge 1$), so that for every $N \ge 1$ and every $m \ge 0$, $\tau(R(M_N) \# 0^m)$ is defined and
$$\tau\big(R(M_N) \# 0^m\big) \in L(U) \;\iff\; N \mid m.$$

Let $\mathcal{F}_T$ be the finite set of triples $(P', V, W)$ guaranteed by Lemma 1 for $T$. Define the finite constant
$$M^* \;:=\; \max\Big(\{P' : (P', V, W) \in \mathcal{F}_T\} \;\cup\; \big\{M(L(U), V, W) : (P', V, W) \in \mathcal{F}_T,\ (V, W) \neq (\lambda, \lambda)\big\}\Big),$$
where $M(L(U), V, W)$ is the constant from Lemma 2.

Choose any prime number $N > M^*$ (so $N \ge 2$). Applying Lemma 1 to the prefix $z_N := R(M_N) \#$ yields a triple $(P', V, W) \in \mathcal{F}_T$, an integer $m_1 \ge 0$, and strings $A_N, B_N, C_N \in \Sigma_U^*$ such that for all $r \in \mathbb{N}$,
$$\tau\big(R(M_N) \# 0^{m_1 + r P'}\big) \;=\; A_N \, V^r \, B_N \, W^r \, C_N.$$
Consider $S_N := \{r \in \mathbb{N} : A_N V^r B_N W^r C_N \in L(U)\} = \{r \in \mathbb{N} : N \mid (m_1 + r P')\}$.

Because $N$ is prime and $1 \le P' \le M^* < N$, we have $\gcd(P', N) = 1$. Hence the congruence $m_1 + r P' \equiv 0 \pmod N$ has a unique solution $r^* \in \{0, \dots, N - 1\}$, so
$$S_N \;=\; \{r^* + k N : k \in \mathbb{N}\}.$$
In particular, $S_N$ is infinite, and any two distinct elements of $S_N$ differ by at least $N$.
- If $V = W = \lambda$, then $A_N V^r B_N W^r C_N = A_N B_N C_N$ is independent of $r$, so $S_N \in \{\emptyset, \mathbb{N}\}$, contradicting $S_N = r^* + N \mathbb{N}$ (as $N \ge 2$).
- Otherwise $(V, W) \neq (\lambda, \lambda)$. By Lemma 2 applied to $(L(U), V, W)$ and $(A_N, B_N, C_N)$, since $S_N$ is infinite, there exist $r \in S_N$ and $d \in \{1, \dots, M(L(U), V, W)\}$ with $r + d \in S_N$. Thus $N \mid d$, forcing $N \le d \le M(L(U), V, W) \le M^* < N$, a contradiction. $\square$

---

**Corollary 2 (Reversed Representation $w \# R(M)$).**
*Theorem 1 continues to hold if the input order is reversed to $w \# R(M)$ (mentioned in Kudlek, Section 3, p. 81).*

*Proof.* Run $T$ on $0^\omega$ starting from its fixed initial configuration $(q_0, \bot)$. By the valley-periodicity argument of Lemma 1, there is a single fixed tuple $(m_0, P, v_{\mathrm{cyc}}, \alpha, \gamma_{\mathrm{bot}}, q_{\mathrm{read}}, \beta_{\mathrm{read}})$ (independent of $N$!) such that after reading $0^{m_0 + j P}$, $T$ has emitted $u_{\mathrm{pre}} v_{\mathrm{cyc}}^j$ and stands in $(q_{\mathrm{read}}, \gamma_{\mathrm{bot}} \alpha^j \beta_{\mathrm{read}})$. Now feed the fixed suffix $s_N := \# R(M_N) \dashv$ of length $L_N := |s_N|$. If $\alpha = \lambda$, the suffix output is independent of $j$, giving $(P, v_{\mathrm{cyc}}, \lambda)$. Otherwise ($\alpha \neq \lambda$), trace how deeply $T$ pops $\alpha^j$ as $j \to \infty$ while processing $s_N$:
- If for every prefix of $s_N$ the stack depth popped into $\alpha^j$ stays bounded by some constant $c_0(N)$ as $j \to \infty$, then for all $j > c_0(N)$ the output emitted during $s_N$ is a fixed string $w_{\mathrm{end}}(N)$, giving $(P', V, W) = (P, v_{\mathrm{cyc}}, \lambda)$.
- Otherwise, let $i^* \in \{0, \dots, L_N\}$ be the first position in $s_N$ where the depth popped into $\alpha^j$ is unbounded as $j \to \infty$. Up to position $i^*$, for all sufficiently large $j$, $T$ pops a fixed bounded number $c_1(N)$ of copies of $\alpha$, emitting a fixed string $B_N$ and entering a fixed state $q_1 \in Q_T$ on $\lambda$-moves atop $\gamma_{\mathrm{bot}} \alpha^{j - c_1(N)}$. Because the popping depth at $i^*$ is unbounded in $j$, the deterministic $\alpha$-popping orbit $\pi_\alpha$ from $q_1$ cannot halt inside $\alpha$; hence it enters a cycle of pre-period $s_0 < |Q_T|$, period $D \in \{1, \dots, |Q_T|\}$, and cycle output $w_{\mathrm{cyc}}$ (depending only on $T$!), popping all remaining copies of $\alpha$ down to $\gamma_{\mathrm{bot}}$ and then finishing the remainder of $s_N$ with a fixed string $C_N$ for all $j = c_1(N) + s_0 + r D$.

Thus $\tau(0^{m_1 + r P'} \# R(M_N)) = A_N V^r B_N W^r C_N$ with $(P', V, W)$ drawn from a finite set depending only on $T$. Choosing a prime $N > M^*$ yields the exact same contradiction via Lemma 2. $\square$

---

## Scope and Non-Claims

- **Scope:** This proof settles Kudlek's conjecture (EPTCS 88, 2012, Section 6, p. 85) in full generality for 1-way deterministic pushdown transducers (`1-DPDT`s, general or quasi-lettering, with or without an explicit input endmarker, accepting by final state or empty stack) paired with any 1-way nondeterministic pushdown automaton (`1-NPDA`) $U$, covering both standard encodings $R(M)\#w$ (Theorem 1) and reversed encodings $w\#R(M)$ (Corollary 2), with no invertibility, $\tau(\mathbf{CF}) \subseteq \mathbf{CF}$, or representation-length assumptions.
- **Non-Claims:**
  - We do **not** rule out **2-way** deterministic pushdown transducers (Kudlek, Section 4, pp. 83–84, already constructed a universal PDA using a 2-way PDT emitting $x_1 \sigma(R(M)) \cdots x_n \% \sigma(R(M))$).
  - We do **not** address arbitrary shuffle representations $R(M) \shuffle \# \shuffle w$ in which the input itself repeats or interleaves $R(M)$ depending on $|w|$ (as opposed to a fixed prefix $R(M)\#w$ or suffix $w\#R(M)$).
  - This manuscript is accompanied by a pure-exact-integer verification script (`verify.py`); it has **not** undergone external peer review and has **not** been formalized in a proof assistant such as Lean 4.
