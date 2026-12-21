# `EF` Model Checking on Gap-Order Constraint Systems is `EXPSPACE`-Complete

**Target settled:** Richard Mayr and Patrick Totzke, *"Branching-Time Model Checking Gap-Order Constraint Systems"*, `arXiv:1307.4207v2` (2015-02-25; v1 2013-07-16; *RP 2013*, LNCS **8169**, pp. 171–182, `doi:10.1007/978-3-642-41036-9_16`; *Fundamenta Informaticae* **143**(3–4):339–353, 2016, `doi:10.3233/FI-2016-1317`), Section 4 (`m.tex` L883–889) and Section 6 (`m.tex` L1254–1261):
> *"The exact complexity of the EF model checking problem for GCS is still open. However, a `PSPACE` lower bound already holds for reachability of the simpler model of boolean programs. Moreover, a rather crude Ackermannian upper complexity bound on EF model checking for GCS can be obtained by bounding 'bad sequences' in our use of Dickson's Lemma."*
>
> *"Interesting open questions include determining the exact complexity of model checking GCS with respect to `EF`."*

---

## Main Theorem

**Theorem 1.** *The `EF` model checking problem for Gap-Order Constraint Systems (GCS) is **`EXPSPACE`-complete**.*

More precisely:
1. **Upper bound (`EXPSPACE`):** Given a GCS $\mathcal{G} = (\mathrm{Var}, \mathrm{Const}, \mathrm{Act}, \Delta, \lambda)$, an initial valuation $\nu_0 : \mathrm{Var} \to \mathbb{Z}$, and an `EF`-formula $\psi$, deciding $\nu_0 \models \psi$ is in $\mathrm{EXPSPACE}$ — even when all integers in $\mathcal{G}$, $\nu_0$, and $\psi$ are encoded in **binary**. Specifically, our deterministic decision procedure runs in space
   $$2^{O((m + r)^2 \log(m + r))} \cdot \mathrm{poly}\!\big(|\psi|,\, \log(g + c_{\max} + A_\psi + K_0 + |\Delta| + 2)\big),$$
   where $m = |\mathrm{Var}|$, $r = |\mathrm{Const}|$, $g$ is the maximum transition gap, $c_{\max} = \max(\{0\} \cup \{|c| : c \in \mathrm{Const}\})$, $A_\psi$ is the maximum absolute gap in $\psi$, and $K_0 = \max(\|\nu_0\|_\infty, c_{\max})$.
2. **Lower bound (`EXPSPACE`-hard):** Deciding $\nu_0 \models \psi$ is $\mathrm{EXPSPACE}$-hard under deterministic polynomial-time many-one reductions — already when all integers are encoded in **unary**, $\nu_0 \equiv 0$, all transition gap weights lie in $\{0, 1, 2\}$ (in fact $\{0, 1\}$ with constants in $\mathrm{Const}$), all atomic formula clauses have gap weight $0$, and $\psi$ has **flat `EF`-nesting depth $1$** (a single top-level $\langle \mathrm{init} \rangle$ over a Boolean combination of unnested $\mathrm{EF}$ and $\neg\mathrm{EF}$ subformulas; replacing $\langle \mathrm{init} \rangle$ by $\mathrm{EF}$ yields the same hardness for the next-free fragment of `EF`-nesting depth $2$ over a unary action alphabet).

**Remark (Non-claims & Corollaries).**
- For a fixed GCS $\mathcal{G}$ (expression complexity), the upper bound collapses directly to $\mathrm{PSPACE}$ (since the summary norm $H(\mathcal{G})$ is constant).
- As a structural by-product of the lower bound, the maximum entry of a $\le$-minimal satisfiable run summary satisfies $H(\mathcal{G}) \ge 2^{2^{\Omega(m)}}$ (even without negation; constants can also be eliminated by shifting against a fresh zero-reference variable), matching our $2^{2^{O((m+r)^2 \log(m+r))}}$ upper bound up to the polynomial in the second exponent.
- We make no claims about `EG` (undecidable by [MT16]), next-free `CTL` (undecidable by [Cer94]), `EGCCTL*`/`AGCCTL*` (classified by [BP14]), or behavioral equivalence checking between two GCS processes (`m.tex` L1262–1264).

---

## 1. Preliminaries & Exact Semantics

We follow the definitions of [MT16] (`m.tex` L300–453, L573–868) verbatim.

- Fix finite sets $\mathrm{Var}$ ($m = |\mathrm{Var}|$) of integer variables and $\mathrm{Const} \subseteq \mathbb{Z}$ ($r = |\mathrm{Const}|$) of integer constants. Every valuation $\nu : \mathrm{Var} \to \mathbb{Z}$ extends to $\mathrm{Var} \cup \mathrm{Const}$ via $\nu(c) = c$ for $c \in \mathrm{Const}$.
- A **gap clause** is $(x - y \ge k)$ with $x, y \in \mathrm{Var} \cup \mathrm{Const}$ and $k \in \mathbb{Z}$; it is **positive** if $k \in \mathbb{N} = \{0, 1, 2, \dots\}$.
- A **Gap-Order Constraint System (GCS)** is a tuple $\mathcal{G} = (\mathrm{Var}, \mathrm{Const}, \mathrm{Act}, \Delta, \lambda)$ where $\Delta$ is a finite set of **positive** transitional gap constraints (finite conjunctions of positive gap clauses over $\mathrm{Var} \cup \mathrm{Var}' \cup \mathrm{Const}$) and $\lambda : \Delta \to \mathrm{Act}$. Its semantics is the LTS on $\mathrm{Val} = \mathbb{Z}^{\mathrm{Var}}$ with $\nu \xrightarrow{a} \nu'$ iff $\nu \oplus \nu' \models C$ for some $C \in \Delta$ with $\lambda(C) = a$, where $(\nu \oplus \nu')(x) = \nu(x)$ and $(\nu \oplus \nu')(x') = \nu'(x)$.
- The logic **`EF`** (`m.tex` L413–444) has syntax
  $$\psi ::= (x - y \ge k) \mid \mathrm{true} \mid \neg \psi \mid \psi \land \psi \mid \langle a \rangle \psi \mid \mathrm{EF}\,\psi$$
  (disallowing `EU` and `EG`), where $\llbracket \langle a \rangle \psi \rrbracket = \{\nu \mid \exists \nu'.\, \nu \xrightarrow{a} \nu' \land \nu' \in \llbracket \psi \rrbracket\}$ and $\llbracket \mathrm{EF}\,\psi \rrbracket = \{\nu \mid \exists \pi \in \mathrm{Paths}^*(\nu)\, \exists i \in \mathbb{N}.\, \pi(i) \in \llbracket \psi \rrbracket\}$ (reflexive-transitive reachability). Note that $[a]\psi = \neg\langle a\rangle\neg\psi$ and $\mathrm{AG}\,\psi = \neg\mathrm{EF}\,\neg\psi$ are abbreviations in `EF`.
- A **monotonicity graph (MG)** $M$ on a finite vertex set $V$ is a weighted directed graph with edge weights in $\mathbb{Z} \cup \{-\infty, \infty\}$; $M(u, v)$ denotes the supremum weight of all directed paths from $u$ to $v$ in $M$ (with $M(u, u) \ge 0$ via the empty path and $-\infty$ if no path exists). Its closure $|M|$ is the complete graph with edge weights $M(u, v)$. By [Cer94, MT16] (Lemma 1 in `m.tex` L608–622), $M$ is satisfiable iff $|M|$ has no positive cycle (equivalently, no diagonal entry $> 0$). For MGs $M, N$ on $V$, $M \otimes N$ takes entrywise $\max$; $N \sqsubseteq M$ iff $N(u, v) \le M(u, v)$ for all $u, v \in V$ (with $-\infty < z$ for all $z \in \mathbb{Z}$), in which case $\mathrm{Sat}(N) \supseteq \mathrm{Sat}(M)$.
- Write $\Delta_{\mathrm{Const}}$ for the constant-difference graph on $\mathrm{Const}$ with edges $c_1 \xrightarrow{c_1 - c_2} c_2$ for all $c_1, c_2 \in \mathrm{Const}$. Every transition $G \in \Delta$ is identified with its **positive** transitional MG on $\mathrm{Var} \cup \mathrm{Var}' \cup \mathrm{Const}$ (omitting $\Delta_{\mathrm{Const}}$ edges).

If $m = 0$, every atomic clause is a ground Boolean truth value and the model checking problem is trivially in $\mathrm{P} \subseteq \mathrm{EXPSPACE}$. Assume henceforth $m \ge 1$.

---

## 2. Upper Bound: `EF` Model Checking on GCS is in `EXPSPACE`

We establish the $\mathrm{EXPSPACE}$ upper bound in four self-contained lemmas, completely avoiding Dickson's Lemma and fast-growing hierarchies [FFSS11]:
1. **Lemma U1 (Summary-Domination Decomposition):** Decouples $\Delta_{\mathrm{Const}}$ from positive transition composition, reducing all $\sqsubseteq$-minimal MGs in $\mathrm{Pre}^*(M_0)$ to a formula-independent finite set $\min_\le(\mathcal{P})$ of non-negative summary matrices.
2. **Lemma U2 (Sorted-Entry Gap-Jump Bound):** Bounds $H(\mathcal{G}) := \max_{P \in \min_\le(\mathcal{P})} \|P\|_\infty \le C^{(2N)^N}$ in seven lines via pigeonhole over $\mathrm{cap}_{B'}$ semiring homomorphisms.
3. **Lemma U3 (Subformula MG Norm & Degree Bound):** Bounds both positive weights and negative degrees of every subformula's MG representation by $R^* = (2(2m+r+1))^{|\psi|+1} \cdot \max(H(\mathcal{G}), g, 2c_{\max}, A_\psi, 1)$.
4. **Lemma U4 (`cap_B` Top-Down Evaluation in Deterministic `EXPSPACE`):** Evaluates $\nu_0 \models \psi$ recursively using $\mathrm{cap}_B$ summaries and Savitch's Theorem [Sav70] only on the leaf reachability query.

### 2.1. Bellman–Ford Bounded Integer Potential Lemma

**Lemma U0 (Bounded Integer Witness).** *Let $M$ be a satisfiable MG on a finite vertex set $V = U \cup \mathrm{Const}$ ($|V| = s$) containing $\Delta_{\mathrm{Const}}$, with all finite edge weights satisfying $|w| \le W$. Suppose additionally that a subset $U_0 \subseteq U$ is pinned to prescribed integers $\nu_0(x)$ ($|\nu_0(x)| \le K$, with $K \ge c_{\max}$) via a fresh root $z_0$ having edges $x \xrightarrow{\nu_0(x)} z_0$, $z_0 \xrightarrow{-\nu_0(x)} x$ for $x \in U_0$ and $c \xrightarrow{c} z_0$, $z_0 \xrightarrow{-c} c$ for $c \in \mathrm{Const}$. If the resulting graph $M^+$ on $s + 1$ vertices has no positive cycle, then there exists an integer valuation $\nu : U \to \mathbb{Z}$ satisfying $M$ with $\nu|_{U_0} = \nu_0$, $\nu(c) = c$ for all $c \in \mathrm{Const}$, and*
$$\|\nu\|_\infty \;\le\; 2(s + 1)\cdot \max(W, K).$$

*Proof.* Negate every finite edge weight $w(u, v)$ in $M^+$ to $\ell(u, v) := -w(u, v)$ (so $M^+$ has no negative-length cycle). Introduce a virtual source $s_0$ with length-$0$ edges to every vertex of $V \cup \{z_0\}$, and let $d(v)$ be the shortest path length from $s_0$ to $v$. Every simple path from $s_0$ has at most $s + 1$ edges of length in $[-\max(W, K), \max(W, K)]$, so $|d(v)| \le (s + 1)\max(W, K)$ and $d(v) \in \mathbb{Z}$. For every edge $u \xrightarrow{w} v$ of $M^+$, triangle inequality gives $d(v) \le d(u) - w$, i.e., $d(u) - d(v) \ge w$. Setting $\nu(v) := d(v) - d(z_0)$ preserves all differences, enforces $\nu(z_0) = 0$, $\nu(c) = c$ for $c \in \mathrm{Const}$, $\nu(x) = \nu_0(x)$ for $x \in U_0$, and $|\nu(v)| \le |d(v)| + |d(z_0)| \le 2(s + 1)\max(W, K)$. $\square$

### 2.2. Summary-Domination Decomposition

For any sequence $w = G_1 G_2 \cdots G_L \in \Delta^*$ ($L \ge 0$), define its **unrolled graph** $H(w)$ on $\mathrm{Const} \cup \mathrm{Var}_0 \cup \mathrm{Var}_1 \cup \cdots \cup \mathrm{Var}_L$ by placing each positive transitional MG $G_i$ on $\mathrm{Var}_{i-1} \cup \mathrm{Var}_i \cup \mathrm{Const}$ (without $\Delta_{\mathrm{Const}}$; for $L = 0$, $\mathrm{Var}_0$ and $\mathrm{Var}_L$ are linked by $0$-weight bidirectional edges $x_0 \leftrightarrow x_L$). Every finite edge weight in $H(w)$ lies in $\{0, 1, \dots, g\} \subseteq \mathbb{N}$.

Call $w$ **satisfiable** if there exists a concrete run $\nu_0 \xrightarrow{G_1} \nu_1 \cdots \xrightarrow{G_L} \nu_L$ in $\mathcal{G}$, i.e., iff $H(w) \otimes \Delta_{\mathrm{Const}}$ has no positive cycle. For every satisfiable $w \in \Delta^*$, $H(w)$ itself has no positive cycle, so its projection
$$P(w) \;:=\; \mathrm{Proj}\!\big(H(w),\, \mathrm{Var}_0 \cup \mathrm{Var}_L \cup \mathrm{Const}\big)$$
is an exact $(2m + r) \times (2m + r)$ matrix with entries in $\mathbb{N} \cup \{-\infty\}$. Define
$$\mathcal{P} \;:=\; \{P(w) : w \in \Delta^*,\ w \text{ is satisfiable}\}.$$
Equip $(\mathbb{N} \cup \{-\infty\})^{(2m+r)\times(2m+r)}$ with the entrywise partial order $\le$ (with $-\infty < 0 < 1 < \cdots$). By Dickson's Lemma (or directly by Lemma U2 below, which bounds the norm of every minimal element independently of Dickson's Lemma), the set $\min_\le(\mathcal{P})$ of $\le$-minimal elements of $\mathcal{P}$ is finite. Let
$$H(\mathcal{G}) \;:=\; \max_{P \in \min_\le(\mathcal{P})} \|P\|_\infty,$$
where $\|P\|_\infty := \max(\{0\} \cup \{P(u, v) : P(u, v) \in \mathbb{N}\})$.

**Lemma U1 (Summary-Domination Decomposition).** *Let $w \in \Delta^*$ be satisfiable and let $M_0$ be any satisfiable closed MG on $\mathrm{Var} \cup \mathrm{Const}$ (with $M_{0, L}$ its copy on $\mathrm{Var}_L \cup \mathrm{Const}$). Then:*
1. *$H(w) \otimes \Delta_{\mathrm{Const}}$ has no positive cycle iff $H(w)$ has no positive cycle and $P(w) \otimes \Delta_{\mathrm{Const}}$ has no positive cycle.*
2. *$\mathrm{Pre}_w(\mathrm{Sat}(M_0)) = \mathrm{Sat}(M(P(w), M_0))$, where $M(P, M_0) := \mathrm{Proj}(P \otimes M_{0, L} \otimes \Delta_{\mathrm{Const}},\, \mathrm{Var}_0 \cup \mathrm{Const})$ (empty iff $P \otimes M_{0, L} \otimes \Delta_{\mathrm{Const}}$ has a positive cycle).*
3. *If $P_1, P_2 \in \mathcal{P}$ satisfy $P_1 \le P_2$, then whenever $P_2 \otimes M_{0, L} \otimes \Delta_{\mathrm{Const}}$ has no positive cycle, neither does $P_1 \otimes M_{0, L} \otimes \Delta_{\mathrm{Const}}$, and $M(P_1, M_0) \sqsubseteq M(P_2, M_0)$ (so $\mathrm{Sat}(M(P_1, M_0)) \supseteq \mathrm{Sat}(M(P_2, M_0))$).*
4. *Consequently, $\mathrm{Pre}^*(\mathrm{Sat}(M_0)) = \bigcup_{P \in \min_\le(\mathcal{P})} \mathrm{Sat}(M(P, M_0))$.*

*Proof.* (1)–(2): Because no vertex of $\mathrm{Const} \cup \mathrm{Var}_0 \cup \mathrm{Var}_L$ is projected out when forming $P(w)$, any directed path or cycle in $H(w) \otimes M_{0, L} \otimes \Delta_{\mathrm{Const}}$ decomposes into maximal segments inside $H(w)$ whose endpoints lie in $\mathrm{Var}_0 \cup \mathrm{Var}_L \cup \mathrm{Const}$ (plus purely internal cycles of $H(w)$, which have weight $\le 0$ since $w$ is satisfiable). Replacing each maximal $H(w)$-segment between $u, v \in \mathrm{Var}_0 \cup \mathrm{Var}_L \cup \mathrm{Const}$ by the edge $P(w)(u, v)$ preserves maximum path weights and positive-cycle existence identically.
(3): Entrywise $P_1 \le P_2$ implies entrywise $P_1 \otimes M_{0, L} \otimes \Delta_{\mathrm{Const}} \le P_2 \otimes M_{0, L} \otimes \Delta_{\mathrm{Const}}$, so every cycle and every path weight in the former is $\le$ its weight in the latter.
(4): Every $P \in \mathcal{P}$ satisfies $P' \le P$ for some $P' \in \min_\le(\mathcal{P})$ (since every descending chain in $(\mathbb{N} \cup \{-\infty\})^N$ terminates), so (3) yields $\mathrm{Sat}(M(P, M_0)) \subseteq \mathrm{Sat}(M(P', M_0))$. $\square$

### 2.3. Sorted-Entry Gap-Jump Bound on $H(\mathcal{G})$

For any integer $B \ge 1$, the **capped tropical semiring** is $\mathcal{T}_B := (\{0, 1, \dots, B\} \cup \{-\infty\},\, \max,\, \oplus_B)$ with $a \oplus_B b := \min(a + b, B)$ (and $-\infty \oplus_B x = x \oplus_B -\infty = -\infty$). The truncation map $\mathrm{cap}_B : \mathbb{N} \cup \{-\infty\} \to \mathcal{T}_B$, $\mathrm{cap}_B(x) = \min(x, B)$ (with $\mathrm{cap}_B(-\infty) = -\infty$), is a semiring homomorphism. Apply $\mathrm{cap}_B$ entrywise to matrices. *(Finite-horizon truncation of positive gap constraints up to a threshold was previously used in [BP14, Props. 6–7] for fixed-constant positive reachability/`EGCCTL*`, which is not closed under negation and does not bound $H(\mathcal{G})$ or handle `¬EF`.)*

**Lemma U2 (Sorted-Entry Gap-Jump Bound).** *Set $N := (2m + r)^2$, $B_0 := 2 r c_{\max}$, and $C := \max(g, 1) \cdot (m + r + 1) + B_0 + 3$. Then every $P \in \min_\le(\mathcal{P})$ satisfies*
$$\|P\|_\infty \;\le\; C^{(2N)^N}.$$
*Hence $H(\mathcal{G}) \le C^{(2N)^N}$, and $\log_2 H(\mathcal{G}) \le (2N)^N \log_2 C = 2^{O((m+r)^2 \log(m+r))} \cdot \log_2(g + c_{\max} + m + r + 4)$.*

*Proof.* First observe a general compression property of $\mathrm{cap}_{B'}$ for any integer $B' \ge B_0 + 1$ and any satisfiable word $w = G_1 \cdots G_L \in \Delta^*$. For each prefix $w_t = G_1 \cdots G_t$ ($0 \le t \le L$), let $Q_t := \mathrm{cap}_{B'}(P(w_t)) \in \mathcal{T}_{B'}^{(2m+r)\times(2m+r)}$. Because $H(w_{t+1})$ has no positive cycle and all its edge weights are in $\mathbb{N}$, each entry of $P(w_{t+1})$ is a finite maximum over walks of length $\le 3m + r$ in $P(w_t) \otimes G_{t+1}$; since $\mathrm{cap}_{B'}$ is a semiring homomorphism, $Q_{t+1} = \mathrm{Proj}_{\oplus_{B'}}(Q_t \otimes \mathrm{cap}_{B'}(G_{t+1}),\, \mathrm{Var}_0 \cup \mathrm{Var}_{t+1} \cup \mathrm{Const})$. Moreover, because every edge in $P(w_t) \otimes G_{t+1}$ is non-negative and $B' \ge 1$, a cycle in $P(w_t) \otimes G_{t+1}$ has positive weight ($\ge 1$) iff its $\oplus_{B'}$-weight in $Q_t \otimes \mathrm{cap}_{B'}(G_{t+1})$ is $\ge 1$.

Now suppose $Q_i = Q_j$ for some $0 \le i < j \le L$, and delete the middle factor to obtain $w' := G_1 \cdots G_i G_{j+1} \cdots G_L$. By induction on $t = j + 1, \dots, L$, $P(w'[1..i+(t-j)-1]) \otimes G_t$ has the exact same $\mathrm{cap}_{B'}$-image as $P(w_{t-1}) \otimes G_t$, hence has no positive cycle and produces the exact same capped summary $Q_t$. Thus $H(w')$ has no positive cycle and $\mathrm{cap}_{B'}(P(w')) = Q_L = \mathrm{cap}_{B'}(P(w))$. Could $P(w') \otimes \Delta_{\mathrm{Const}}$ contain a positive cycle? Take any simple cycle $\gamma$ in $P(w') \otimes \Delta_{\mathrm{Const}}$. Since $\Delta_{\mathrm{Const}}$ is supported on the $r$ vertices of $\mathrm{Const}$ with weights $\ge -2c_{\max}$, $\gamma$ uses at most $r$ edges of $\Delta_{\mathrm{Const}}$ (total negative weight $\ge -2r c_{\max} = -B_0$) and all edges from $P(w')$ are $\ge 0$. If $\gamma$ uses an edge of $P(w')$ of weight $\ge B'$, replacing its weight by $B'$ yields cycle weight $\ge B' - B_0 \ge 1 > 0$ in $Q_L \otimes \Delta_{\mathrm{Const}}$, contradicting $Q_L \le P(w)$ and satisfiability of $w$. If $\gamma$ uses no edge of weight $\ge B'$, its weight equals its weight in $Q_L \otimes \Delta_{\mathrm{Const}} \le 0$. Thus $w'$ is **satisfiable** and satisfies $\mathrm{cap}_{B'}(P(w')) = \mathrm{cap}_{B'}(P(w))$.

Repeating cycle deletion until $Q_0, \dots, Q_{|w'|}$ are pairwise distinct in $\mathcal{T}_{B'}^{(2m+r)\times(2m+r)}$ (which has size $(B' + 2)^N$) produces a satisfiable word $w' \in \Delta^*$ with $\mathrm{cap}_{B'}(P(w')) = \mathrm{cap}_{B'}(P(w))$ and length $|w'| \le (B' + 2)^N - 1$. Since $H(w')$ has $m(|w'| + 1) + r$ vertices and all edge weights are $\le g$, every simple path in $H(w')$ has weight at most
$$g \cdot \big(m(|w'| + 1) + r\big) \;\le\; g \cdot \big(m(B' + 2)^N + r\big).$$

Now define the threshold sequence $M_0 := B_0$ and, for $k = 0, 1, \dots, N - 1$,
$$M_{k+1} \;:=\; \max\!\Big(M_k,\; g \cdot \big(m(M_k + 3)^N + r\big)\Big).$$
Take any $P = P(w) \in \min_\le(\mathcal{P})$ and suppose for contradiction that $\|P\|_\infty > M_N$. Let $e_{\max} = \|P\|_\infty > M_N$ be a maximum entry of $P$. The remaining $N - 1$ entries of $P$ can occupy at most $N - 1$ of the $N$ pairwise disjoint intervals $(M_0, M_1], (M_1, M_2], \dots, (M_{N-1}, M_N]$. By the Pigeonhole Principle, there exists $k \in \{0, \dots, N - 1\}$ such that **no** entry of $P$ lies in $(M_k, M_{k+1}]$. Set $B' := M_k + 1 \ge B_0 + 1$, and let $w'$ be the compressed satisfiable word above with $\mathrm{cap}_{B'}(P(w')) = \mathrm{cap}_{B'}(P)$ and $|w'| \le (B' + 2)^N - 1 = (M_k + 3)^N - 1$. Compare $P(w')$ and $P$ entrywise:
- If $P(u, v) \le M_k$ (including $P(u, v) = -\infty$), then $P(u, v) < B'$, so $\mathrm{cap}_{B'}(P(w'))(u, v) = P(u, v) < B'$ forces $P(w')(u, v) = P(u, v)$.
- If $P(u, v) > M_k$, then by the empty interval $(M_k, M_{k+1}]$ we have $P(u, v) > M_{k+1}$, whereas $P(w')(u, v) \le g(m(M_k + 3)^N + r) \le M_{k+1} < P(u, v)$.

Since at least one entry satisfies $e_{\max} > M_N \ge M_{k+1}$, we obtain $P(w') \le P$ and $P(w') \ne P$, contradicting $P \in \min_\le(\mathcal{P})$. Thus $\|P\|_\infty \le M_N$.

Finally, we verify $M_k + 3 \le C^{(2N)^k}$ by induction on $k \ge 0$ (using $N \ge 1$ and $C \ge 4$): for $k = 0$, $M_0 + 3 = B_0 + 3 \le C = C^{(2N)^0}$; for $k \to k + 1$,
$$M_{k+1} + 3 \;\le\; \max(g, 1) m (M_k + 3)^N + \max(g, 1) r + B_0 + 3 \;\le\; C (M_k + 3)^N \;\le\; C \cdot C^{N(2N)^k} \;=\; C^{N(2N)^k + 1} \;\le\; C^{(2N)^{k+1}},$$
since $N(2N)^k + 1 \le 2N(2N)^k = (2N)^{k+1}$. Hence $H(\mathcal{G}) \le M_N \le C^{(2N)^N}$. $\square$

### 2.4. Subformula MG Norm & Degree Bound

For any `EF`-formula $\varphi$, let $h(\varphi)$ denote its syntax-tree height ($0$ for atoms and $\mathrm{true}$, $\max(h(\alpha), h(\beta)) + 1$ for binary, $h(\alpha) + 1$ for unary). Let $L_0 := \max(H(\mathcal{G}), g, 2c_{\max}, A_\psi, 1)$ and $v := m + r$.

**Lemma U3 (Uniform Norm & Degree Bound).** *Every subformula $\varphi$ of $\psi$ admits a finite representation $\llbracket \varphi \rrbracket = \bigcup_{M \in \mathcal{M}(\varphi)} \mathrm{Sat}(M)$ by satisfiable closed MGs $M$ on $\mathrm{Var} \cup \mathrm{Const}$ (containing $\Delta_{\mathrm{Const}}$) such that every finite edge weight $M(x, y)$ of every $M \in \mathcal{M}(\varphi)$ satisfies*
$$|M(x, y)| \;\le\; R(\varphi) \;:=\; \big(2(2m + r + 1)\big)^{h(\varphi) + 1} \cdot L_0.$$
*In particular, setting $R^* := \big(2(2m + r + 1)\big)^{|\psi| + 1} \cdot L_0$, every MG in $\mathcal{M}(\varphi)$ for every subformula $\varphi$ of $\psi$ has both positive weights and negative degree bounded by $R^*$.*

*Proof.* By induction on $h(\varphi)$ (note $2(2m+r+1) \ge 6$ since $m \ge 1$):
- **$\mathrm{true}$:** Single MG $|\Delta_{\mathrm{Const}}|$, weights $\le 2c_{\max} \le L_0 \le R(\mathrm{true})$.
- **Atom $(x - y \ge a)$:** Single closed MG $|\{(x \xrightarrow{a} y)\} \otimes \Delta_{\mathrm{Const}}|$ (or $\emptyset$ if unsatisfiable). Because $\Delta_{\mathrm{Const}}$ is already transitive, every simple path uses at most one edge $(x \xrightarrow{a} y)$ and at most two edges of $\Delta_{\mathrm{Const}}$, giving $|M(u, w)| \le |a| + 4c_{\max} \le 3 L_0 \le 6 L_0 \le R(\varphi)$.
- **$\alpha \land \beta$:** Take $\mathcal{M}(\alpha \land \beta) = \{ |M_1 \otimes M_2| : M_1 \in \mathcal{M}(\alpha),\, M_2 \in \mathcal{M}(\beta),\, M_1 \otimes M_2 \text{ sat}\}$. Every simple path in $M_1 \otimes M_2$ ($v$ vertices) has at most $v - 1$ edges of weight magnitude $\le \max(R(\alpha), R(\beta))$, so $|M(u, w)| \le v \cdot \max(R(\alpha), R(\beta)) \le R(\alpha \land \beta)$.
- **$\neg \alpha$:** If $\mathcal{M}(\alpha) = \emptyset$, then $\mathcal{M}(\neg\alpha) = \{|\Delta_{\mathrm{Const}}|\}$ (weights $\le 2c_{\max} \le L_0 \le R(\neg\alpha)$). Otherwise, distributing $\neg \bigvee_{M \in \mathcal{M}(\alpha)} \bigwedge_{e} (x_e - y_e \ge w_e)$ via De Morgan's laws yields a finite DNF of conjunctions of negated clauses $(y_e - x_e \ge -w_e + 1)$ (each with $|-w_e + 1| \le R(\alpha) + 1$) intersected with $\Delta_{\mathrm{Const}}$ (weights $\le 2c_{\max} \le L_0$). Closing each satisfiable disjunct on $v$ vertices multiplies edge magnitudes by at most $v - 1$, giving $|M(u, w)| \le v \cdot (R(\alpha) + 1 + 2c_{\max}) \le v \cdot (R(\alpha) + 2 L_0) \le 2v \cdot R(\alpha) \le R(\neg\alpha)$ (using $1 + 2c_{\max} \le 2 L_0$ and $R(\alpha) \ge 6 L_0 \ge 2 L_0$).
- **$\langle a \rangle \alpha$:** For each $G \in \Delta$ with $\lambda(G) = a$ and $M \in \mathcal{M}(\alpha)$, $G \circ M = \mathrm{Proj}(G \otimes M' \otimes \Delta_{\mathrm{Const}},\, \mathrm{Var} \cup \mathrm{Const})$ is closed on $2m + r$ vertices whose edge magnitudes are $\le \max(R(\alpha), g, 2c_{\max}) = R(\alpha)$, yielding $|(G \circ M)(u, w)| \le (2m + r) R(\alpha) \le R(\langle a \rangle \alpha)$.
- **$\mathrm{EF}\,\alpha$:** By Lemma U1(4), $\llbracket \mathrm{EF}\,\alpha \rrbracket = \bigcup_{M \in \mathcal{M}(\alpha)} \bigcup_{P \in \min_\le(\mathcal{P})} \mathrm{Sat}(M(P, M))$. Each $P \otimes M_L \otimes \Delta_{\mathrm{Const}}$ has $2m + r$ vertices and finite edge magnitudes $\le \max(H(\mathcal{G}), R(\alpha), 2c_{\max}) = R(\alpha)$, so every simple path has weight magnitude $\le (2m + r) R(\alpha) \le R(\mathrm{EF}\,\alpha)$. $\square$

### 2.5. `cap_B` Top-Down Evaluation in Deterministic `EXPSPACE`

**Lemma U4 (Top-Down `cap_B` Evaluation & Deterministic Space Bound).** *For any subformula $\varphi$ of $\psi$ and any integer valuation $\nu : \mathrm{Var} \to \mathbb{Z}$ with $K := \max(\|\nu\|_\infty, c_{\max})$:*
1. *(Next-state witness)* $\nu \models \langle a \rangle \alpha$ *iff there exist $G \in \Delta$ with $\lambda(G) = a$ and $\tilde{\nu}' \in \mathbb{Z}^{\mathrm{Var}}$ with $\|\tilde{\nu}'\|_\infty \le 2(2m + r + 1)\max(g, R^*, K)$ such that $\nu \oplus \tilde{\nu}' \models G$ and $\tilde{\nu}' \models \alpha$.*
2. *(Reachability witness)* *Set $B := (m + r)(R^* + 2K) + 2r c_{\max} + 1$. Then $\nu \models \mathrm{EF}\,\alpha$ iff there exist a matrix $Q_L \in \mathcal{T}_B^{(2m+r)\times(2m+r)}$ reachable from $Q_0 := \mathrm{cap}_B(P(\varepsilon))$ in the finite transition graph of $\mathrm{cap}_B$ compositions (rejecting any step whose $\oplus_B$-closure has a positive cycle, and requiring $Q_L \otimes \Delta_{\mathrm{Const}}$ to have no positive cycle) AND a valuation $\tilde{\nu}_L \in \mathbb{Z}^{\mathrm{Var}}$ with*
   $$\|\tilde{\nu}_L\|_\infty \;\le\; 2(2m + r + 1)\cdot \max(B, R^*, K)$$
   *such that $\nu \oplus \tilde{\nu}_L \models Q_L$ and $\tilde{\nu}_L \models \alpha$.*

*Proof.*
(1) ($\Leftarrow$) is immediate. For ($\Rightarrow$), if $\nu \xrightarrow{G} \nu' \in \mathrm{Sat}(M) \subseteq \llbracket \alpha \rrbracket$ for $M \in \mathcal{M}(\alpha)$, then $G \otimes M' \otimes \Delta_{\mathrm{Const}}$ pinned at $\mathrm{Var}_0 = \nu$ via $z_0$ has $2m + r + 1$ vertices, no positive cycle, and edge magnitudes $\le \max(g, R^*, K)$; Lemma U0 produces $\tilde{\nu}' \in \mathrm{Sat}(M) \subseteq \llbracket \alpha \rrbracket$ with $\nu \oplus \tilde{\nu}' \models G$ and $\|\tilde{\nu}'\|_\infty \le 2(2m + r + 1)\max(g, R^*, K)$.

(2) ($\Rightarrow$): Suppose $\nu \xrightarrow{w} \nu_L \in \mathrm{Sat}(M)$ for a satisfiable run $w = G_1 \cdots G_L \in \Delta^*$ and $M \in \mathcal{M}(\alpha)$. By Lemma U2's homomorphism property, $Q_L := \mathrm{cap}_B(P(w))$ is reached from $Q_0$ along $w$ with zero positive cycles, and since $Q_L \le P(w)$, both $Q_L \otimes \Delta_{\mathrm{Const}}$ and $Q_L \otimes M_L \otimes \Delta_{\mathrm{Const}}$ pinned at $\mathrm{Var}_0 = \nu$ via $z_0$ have no positive cycle (witnessed by $\nu \oplus \nu_L$). Applying Lemma U0 to $Q_L \otimes M_L \otimes \Delta_{\mathrm{Const}}$ pinned at $\mathrm{Var}_0 = \nu$ ($2m + r + 1$ vertices, edge magnitudes $\le \max(B, R^*, K)$) yields $\tilde{\nu}_L \in \mathrm{Sat}(M) \subseteq \llbracket \alpha \rrbracket$ satisfying $\nu \oplus \tilde{\nu}_L \models Q_L$ and $\|\tilde{\nu}_L\|_\infty \le 2(2m + r + 1)\max(B, R^*, K)$.

($\Leftarrow$): Let $w = G_1 \cdots G_L \in \Delta^*$ be a path reaching $Q_L$ from $Q_0$ in the $\mathrm{cap}_B$ graph, and let $\tilde{\nu}_L$ satisfy $\nu \oplus \tilde{\nu}_L \models Q_L$ and $\tilde{\nu}_L \models \alpha$. Because every step had no positive cycle in $\oplus_B$-closure and $B > 2 r c_{\max} = B_0$, the exact induction of Lemma U2 proves that $w$ is satisfiable and $Q_L = \mathrm{cap}_B(P(w))$. Pick $M \in \mathcal{M}(\alpha)$ with $\tilde{\nu}_L \in \mathrm{Sat}(M)$ (every edge weight of $M$ lies in $[-R^*, R^*]$). Then $\nu \oplus \tilde{\nu}_L$ witnesses that $Q_L \otimes M_L \otimes \Delta_{\mathrm{Const}}$ pinned at $\mathrm{Var}_0 = \nu$ via $z_0$ has no positive cycle. We claim $P(w) \otimes M_L \otimes \Delta_{\mathrm{Const}}$ pinned at $\mathrm{Var}_0 = \nu$ via $z_0$ also has no positive cycle. Let $\gamma$ be any simple cycle on $\mathrm{Var}_0 \cup \mathrm{Var}_L \cup \mathrm{Const} \cup \{z_0\}$:
- Every edge from $P(w)$ has weight $\ge 0$.
- Every edge from $M_L$ lies on $\mathrm{Var}_L \cup \mathrm{Const}$ ($m + r$ vertices) and has weight $\ge -R^*$; since $\gamma$ is simple, $\gamma$ uses at most $m + r$ edges from $M_L$ (total weight $\ge -(m + r)R^*$).
- Every edge from $\Delta_{\mathrm{Const}}$ uses at most $r$ edges of weight $\ge -2c_{\max}$ (total weight $\ge -2r c_{\max}$).
- Every pinning edge between $z_0$ and $\mathrm{Var}_0 \cup \mathrm{Const}$ is incident to the single vertex $z_0$; since $\gamma$ is simple, $\gamma$ visits $z_0$ at most once, using at most $2$ pinning edges (total weight $\ge -2K \ge -2(m + r)K$).

Thus the sum of all negative edge weights on $\gamma$ is at least $-(m + r)(R^* + 2K) - 2r c_{\max} = -(B - 1)$. If $\gamma$ uses any edge of $P(w)$ with weight $\ge B$, replacing its weight by $B$ yields weight $\ge B - (B - 1) = 1 > 0$ in $Q_L \otimes M_L \otimes \Delta_{\mathrm{Const}}$ pinned at $\nu$, a contradiction. Otherwise $\gamma$ uses no edge of weight $\ge B$, so its weight equals its weight in $Q_L \otimes M_L \otimes \Delta_{\mathrm{Const}}$ pinned at $\nu$, which is $\le 0$. Hence $P(w) \otimes M_L \otimes \Delta_{\mathrm{Const}}$ pinned at $\nu$ has no positive cycle, giving a concrete valuation $\nu_L^* \in \mathrm{Sat}(M) \subseteq \llbracket \alpha \rrbracket$ with $\nu \xrightarrow{w} \nu_L^*$, so $\nu \models \mathrm{EF}\,\alpha$. $\square$

**Proof of `EXPSPACE` Upper Bound.** Note that Lemma U4 remains valid verbatim whenever the exact norm $R^*$ and cap $B$ are replaced by any upper bounds $\widehat{R}^* \ge R^*$ and $\widehat{B} \ge B$. Rather than computing the exact summary norm $H(\mathcal{G})$, our algorithm uses the explicitly computable upper bound $\widehat{H} := C^{(2N)^N} \ge H(\mathcal{G})$ from Lemma U2 (with $N = (2m + r)^2$ and $C = \max(g, 1)(m + r + 1) + 2rc_{\max} + 3$), setting
$$\widehat{L}_0 \;:=\; \max(\widehat{H}, g, 2c_{\max}, A_\psi, 1), \qquad \widehat{R}^* \;:=\; \big(2(2m + r + 1)\big)^{|\psi| + 1} \cdot \widehat{L}_0 \;\ge\; R^*,$$
and at any valuation $\nu$ with $K = \max(\|\nu\|_\infty, c_{\max})$, $\widehat{B} := (m + r)(\widehat{R}^* + 2K) + 2rc_{\max} + 1 \ge B$. Note that $\widehat{H}$, $\widehat{R}^*$, and $\widehat{B}$ are computed directly from the input parameters in binary in space $O(\log_2(\widehat{B} + 2))$.

We evaluate `DetEval(φ, ν)` recursively using Lemma U4 with $\widehat{R}^*$ and $\widehat{B}$:
- Base cases (`true`, `x - y >= a`) are checked directly; `α ∧ β` and `¬α` make deterministic recursive calls (reusing space sequentially).
- For `⟨a⟩ α`, deterministically loop over all $G \in \Delta$ with $\lambda(G) = a$ (index space $O(\log(|\Delta| + 2))$) and all $\tilde{\nu}' \in \mathbb{Z}^{\mathrm{Var}}$ within the Lemma U4(1) bound $2(2m + r + 1)\max(g, \widehat{R}^*, K)$, testing $\nu \oplus \tilde{\nu}' \models G$ and calling `DetEval(α, \tilde{\nu}')`.
- For `EF α`, deterministically loop over all $Q_L \in \mathcal{T}_{\widehat{B}}^{(2m+r)\times(2m+r)}$ (with $Q_L \otimes \Delta_{\mathrm{Const}}$ acyclic) and all $\tilde{\nu}_L$ within the Lemma U4(2) bound $2(2m + r + 1)\max(\widehat{B}, \widehat{R}^*, K)$; test $\nu \oplus \tilde{\nu}_L \models Q_L$, test reachability $Q_0 \to^* Q_L$ in the finite $\mathrm{cap}_{\widehat{B}}$-graph of size $(\widehat{B} + 2)^N$ via Savitch's deterministic reachability algorithm [Sav70] in space $O((N \log_2(\widehat{B} + 2))^2 + \log(|\Delta| + 2))$, and call `DetEval(α, \tilde{\nu}_L)`.

Along recursion depth $j \in \{0, 1, \dots, |\psi|\}$, let $K_j$ bound $\max(\|\nu\|_\infty, c_{\max})$. By Lemma U4,
$$\widehat{B}_j \;\le\; 4(m + r + 1)(\widehat{R}^* + K_j), \qquad K_{j+1} \;\le\; 8(2m + r + 1)^2 (\widehat{R}^* + K_j),$$
so $K_j \le (16(2m + r + 1)^2)^{|\psi|} \cdot (\widehat{R}^* + K_0)$ for all $j \le |\psi|$. Taking logarithms and substituting $\widehat{H} = C^{(2N)^N}$ and Lemma U3:
$$\log_2(\widehat{B}_j + 2),\; \log_2(K_j + 2) \;=\; O\!\Big(|\psi|\log(m + r + 2) + (2N)^N \log_2(g + c_{\max} + m + r + 4) + \log_2(A_\psi + K_0 + 2)\Big).$$
Because Savitch's reachability test is invoked only on the leaf query $Q_0 \to^* Q_L$ (never wrapping recursive `DetEval` calls!), the total deterministic space across all $|\psi|$ stack frames plus one Savitch invocation is
$$O\!\big(|\psi| \cdot (N \log_2(\widehat{B}_{|\psi|} + 2) + \log(|\Delta| + 2)) + N^2 (\log_2(\widehat{B}_{|\psi|} + 2))^2\big) \;=\; 2^{O((m + r)^2 \log(m + r))} \cdot \mathrm{poly}\!\big(|\psi|,\, \log(g + c_{\max} + A_\psi + K_0 + |\Delta| + 2)\big).$$
Since $m + r \le |\mathcal{I}|$, $|\Delta| \le |\mathcal{I}|$, and $(m + r)^2 \log(m + r) = O(|\mathcal{I}|^3)$, this is $\mathrm{DSPACE}(2^{\mathrm{poly}(|\mathcal{I}|)}) = \mathrm{EXPSPACE}$ (even in binary encoding). $\square$

---

## 3. Lower Bound: `EXPSPACE`-Hardness via Double-Exponential Counters & 3-Counter Minsky Machines

We reduce from the halting problem for deterministic $\mathrm{EXPSPACE}$ Turing machines in two completely explicit polynomial-time stages:
1. Standard deterministic $2^{p(n)}$-space TM $\longrightarrow$ $K_d$-bounded deterministic 3-counter Minsky Machine $\mathcal{M}$ ($d = p(n) + 2$, $K_d \ge 2^{2^d} > 4 \cdot 2^{2^{p(n)}}$).
2. $K_d$-bounded 3-counter Minsky Machine $\mathcal{M}$ $\longrightarrow$ positive GCS $\mathcal{G}_{d, \mathcal{M}}$ of size $O(d + |\mathcal{M}|)$ with $\nu_0 \equiv 0$ and a flat depth-1 `EF`-formula $\psi_{d, \mathcal{M}}$ of size $O(d)$.

### 3.1. The Double-Exponential Hierarchy Sequence

Define the integer sequence $(K_j)_{j \ge 0}$ by
$$K_0 := 2, \qquad K_{j+1} := K_j(K_j + 1) \quad (j \ge 0).$$
*(The first terms are $K_0 = 2, K_1 = 6, K_2 = 42, K_3 = 1806, K_4 = 3{,}263{,}442$.)*

**Fact L0.** *$K_j \ge 2^{2^j}$ for every $j \ge 0$.*
*Proof.* $K_0 = 2 = 2^{2^0}$; inductively $K_{j+1} = K_j^2 + K_j > K_j^2 \ge (2^{2^j})^2 = 2^{2^{j+1}}$. $\square$

### 3.2. Stage 1: Deterministic $2^{p(n)}$-Space TM to $K_d$-Bounded 3-Counter Minsky Machine

Let $L \in \mathrm{EXPSPACE}$ be decided by a single-tape deterministic Turing Machine $M$ on binary alphabet $\{0, 1\}$ (blank $0$) that on any input $w = w_0 \cdots w_{n-1} \in \{0, 1\}^n$ keeps its head strictly within cells $\{0, 1, \dots, 2^{p(n)} - 1\}$ (for a fixed polynomial $p(n) \ge n$) and enters a unique halting accepting state $q_{\mathrm{acc}}$ iff $w \in L$. Set $d := p(n) + 2$; by Fact L0, $K_d \ge 2^{2^{p(n) + 2}} = (2^{2^{p(n)}})^4 > 4 \cdot 2^{2^{p(n)}}$.

A **$K_d$-bounded deterministic 3-counter Minsky Machine** $\mathcal{M} = (Q, q_{\mathrm{init}}, q_{\mathrm{acc}}, \delta_{\mathrm{MM}})$ maintains three counters $(c_0, c_1, c_2) \in \{0, \dots, K_d\}^3$ with instructions of types `INC(q, α, q')` (requires $c_\alpha < K_d$, sets $c_\alpha \leftarrow c_\alpha + 1$), `DEC(q, α, q')` (requires $c_\alpha > 0$, sets $c_\alpha \leftarrow c_\alpha - 1$), and `JZ(q, α, q_zero, q_pos)` (branches on $c_\alpha = 0$ vs $c_\alpha \ge 1$). Following [Min61], encode any tape configuration $(t_0 \cdots t_{2^{p(n)}-1}, h)$ by
$$c_0 = \sum_{i=0}^{h-1} t_{h-1-i} 2^i < 2^{2^{p(n)}}, \qquad c_1 = \sum_{i=0}^{2^{p(n)}-1-h} t_{h+i} 2^i < 2^{2^{p(n)}}, \qquad c_2 = 0.$$
- **Subroutine `DoubleAdd(α, b)`** ($c_\alpha \leftarrow 2c_\alpha + b$ using $c_2 = 0$): loop decrementing $c_\alpha$ by $1$ and incrementing $c_2$ twice until $c_\alpha = 0$; add $b$ to $c_2$; copy $c_2$ back to $c_\alpha$ ($1$-for-$1$). Peak value of $c_2$ is $2c_\alpha + 1$.
- **Subroutine `PopLSB(α)`** (branches on $c_\alpha \bmod 2$ and sets $c_\alpha \leftarrow \lfloor c_\alpha / 2 \rfloor$ using $c_2 = 0$): loop decrementing $c_\alpha$ by $2$ and incrementing $c_2$ by $1$ (if $c_\alpha = 0$ after the first decrement, remainder is $1$; if $c_\alpha = 0$ at loop entry, remainder is $0$); copy $c_2$ back to $c_\alpha$. Peak value is $\le c_\alpha$.
- **Input loader ($O(n)$ states):** Starting from $(0, 0, 0)$, execute `DoubleAdd(1, w_i)` for $i = n - 1$ down to $0$, loading $c_1 = \sum_{i=0}^{n-1} w_i 2^i$ and $c_0 = c_2 = 0$, then enter $q_{\mathrm{start}}$.
- **TM transition step:** Execute `PopLSB(1)` to read $t_h$. If moving right writing $b$, execute `DoubleAdd(0, b)`. If moving left writing $b$, execute `PopLSB(0)` to extract $t_{h-1}$, then `DoubleAdd(1, b)` and `DoubleAdd(1, t_{h-1})`.

Every intermediate counter value stays $< 4 \cdot 2^{2^{p(n)}} < K_d$. Thus $\mathcal{M}$ has $O(n + |Q_M|)$ states and instructions, is constructible in polynomial time, and reaches $q_{\mathrm{acc}}$ from $(q_{\mathrm{init}}, 0, 0, 0)$ without overflow iff $M$ accepts $w$.

### 3.3. Stage 2: Construction of Positive GCS $\mathcal{G}_{d, \mathcal{M}}$ and Flat `EF` Formula $\psi_{d, \mathcal{M}}$

Given $d \ge 1$ and $\mathcal{M} = (Q, q_{\mathrm{init}}, q_{\mathrm{acc}}, \delta_{\mathrm{MM}})$ (assume WLOG $q_{\mathrm{init}} \ne q_{\mathrm{acc}}$ and number the instructions $\delta_{\mathrm{MM}}$ by $1, \dots, |\delta_{\mathrm{MM}}|$), build the positive GCS $\mathcal{G}_{d, \mathcal{M}} = (\mathrm{Var}, \mathrm{Const}, \mathrm{Act}, \Delta, \lambda)$ as follows.

- **Variables ($\mathrm{Var}$, total $m = 4d + 10$):**
  - Reference bounds: $\bar{a}_0, \bar{a}_1, \dots, \bar{a}_d$ ($d + 1$ variables).
  - Hierarchy accumulators & loop counters: $x_0, \dots, x_d$, $y_0, \dots, y_d$, and $b_0, \dots, b_{d-1}$ ($3d + 2$ variables).
  - Minsky Machine registers: $c_0, c_1, c_2, c_{\mathrm{tmp}}$ ($4$ variables).
  - Control registers: $\mathrm{st}$ (finite control state), $\mathrm{mode} \in \{0, 1, \dots, d + 1\}$, $\mathrm{ret} \in \{0, 1, \dots, |\delta_{\mathrm{MM}}|\}$ ($3$ variables).
- **Control state IDs:** Assign distinct consecutive non-negative integers starting from $0$ (`s_0 = 0`) to the control states:
  `s_0`, `hub`, `enter_k` and `exit_k` ($0 \le k \le d$), `loop_k`, `ok_ge_k`, `ok_gt_k` ($1 \le k \le d$), `atom_{r, s}` ($r \in \{0, 1\},\ 0 \le s \le d$), and `mm_q` ($q \in Q$).
  Total control states: $S = O(d + |Q|)$.
- **Constants ($\mathrm{Const}$):** $\{0, 1, \dots, \max(3, d + 1, S - 1, |\delta_{\mathrm{MM}}|)\}$ (polynomial size, unary!).
- **Action alphabet ($\mathrm{Act}$):** $\{\mathrm{init}, \mathrm{step}\}$.
- **Initial valuation ($\nu_0$):** $\nu_0(v) = 0$ for all $v \in \mathrm{Var}$ (so $\nu_0(\mathrm{st}) = \mathrm{s\_0}$, $\nu_0(\mathrm{mode}) = 0$).

We abbreviate positive equality $(u - v \ge 0) \land (v - u \ge 0)$ as $u = v$, $(u - v \ge 0)$ as $u \ge v$ (or $v \le u$), and preserving a set $U \subseteq \mathrm{Var}$ ($\bigwedge_{u \in U} (u' = u)$) as $\mathrm{Pres}(U)$. Let $G_{\mathrm{glob}} := \{\bar{a}_0, \dots, \bar{a}_d, \mathrm{mode}, \mathrm{ret}, c_0, c_1, c_2, c_{\mathrm{tmp}}\}$. Every clause below is a **positive** gap clause with $k \in \{0, 1, 2\}$!

1. **Initialization (`init`, $1$ transition):**
   - `s_0 -> hub`: $\mathrm{mode} = 0 \land \mathrm{mode}' = 0 \land \mathrm{ret}' = 0 \land \bigwedge_{j=0}^d (\bar{a}_j' \ge 0)$. *(Existentially guesses arbitrary $\bar{a}_0', \dots, \bar{a}_d' \in \mathbb{N}$.)*
2. **Enter Test $j$ (`step`, for each $j \in \{1, \dots, d\}$):**
   - `hub -> enter_j`: $\mathrm{mode} = 0 \land \mathrm{mode}' = j \land \mathrm{ret}' = 0 \land \mathrm{Pres}(\{\bar{a}_0, \dots, \bar{a}_d\}) \land (x_j' = \bar{a}_j) \land (y_j' = 0)$.
3. **Shared Level-$0$ Subroutine (`step`):** Let $U_{\mathrm{all}} := \{x_0, \dots, x_d, y_0, \dots, y_d, b_0, \dots, b_{d-1}\}$.
   - `enter_0 -> atom_{0,0}`: $\mathrm{Pres}(G_{\mathrm{glob}} \cup U_{\mathrm{all}})$.
   - For each round $r \in \{0, 1\}$ and $s \in \{0, \dots, d\}$ (letting `nxt` be `atom_{r, s+1}` if $s < d$, `atom_{1, 0}` if $(r, s) = (0, d)$, and `exit_0` if $(r, s) = (1, d)$):
     - *Drop $x_s$:* `atom_{r,s} -> nxt`: $(x_s - x_s' \ge 1) \land \mathrm{Pres}(G_{\mathrm{glob}} \cup (U_{\mathrm{all}} \setminus \{x_s\}))$.
     - *Drop $y_s$:* `atom_{r,s} -> nxt`: $(y_s - y_s' \ge 1) \land \mathrm{Pres}(G_{\mathrm{glob}} \cup (U_{\mathrm{all}} \setminus \{y_s\}))$.
4. **Shared Level-$k$ Subroutines (`step`, for each $k \in \{1, \dots, d\}$, setting $i := k - 1$):** Let $U_{\ge k} := \{x_t, y_t : k \le t \le d\} \cup \{b_t : k \le t \le d - 1\}$.
   - *Start:* `enter_k -> loop_k`: $(b_i' = 0) \land \mathrm{Pres}(G_{\mathrm{glob}} \cup U_{\ge k})$.
   - *Spawn:* `loop_k -> enter_i`: $(x_i' \le \bar{a}_i) \land (y_i' \le b_i) \land \mathrm{Pres}(G_{\mathrm{glob}} \cup U_{\ge k})$.
   - *Deposit:* `exit_i -> loop_k`: $(\mathrm{mode} \ge k) \land (y_i \ge 0) \land (b_i' \le x_i) \land \mathrm{Pres}(G_{\mathrm{glob}} \cup U_{\ge k})$.
   - *Finish:* `loop_k -> exit_k`: $(b_i \ge \bar{a}_i) \land \mathrm{Pres}(G_{\mathrm{glob}} \cup U_{\ge k})$.
   - *Test exits (sink states):*
     - `exit_k -> ok_ge_k`: $(\mathrm{mode} = k) \land (\mathrm{mode}' = k) \land (x_k - 0 \ge 1) \land (y_k \ge 0)$.
     - `exit_k -> ok_gt_k`: $(\mathrm{mode} = k) \land (\mathrm{mode}' = k) \land (x_k - 0 \ge 2) \land (y_k \ge 0)$.
5. **Minsky Machine Simulation (`step`, $\mathrm{mode} = d + 1$):**
   - *Enter simulation:* `hub -> mm_{q_init}`: $\mathrm{mode} = 0 \land \mathrm{mode}' = d + 1 \land \mathrm{ret}' = 0 \land (c_0' = c_1' = c_2' = c_{\mathrm{tmp}}' = 0) \land \mathrm{Pres}(\{\bar{a}_0, \dots, \bar{a}_d\})$.
   - For each instruction $e \in \delta_{\mathrm{MM}}$ with index $\mathrm{id}(e) \in \{1, \dots, |\delta_{\mathrm{MM}}|\}$ (preserving $\bar{a}_0, \dots, \bar{a}_d$ and $\mathrm{mode} = \mathrm{mode}' = d + 1$ on every transition below):
     - **`JZ(q, α, q_zero, q_pos)`:**
       - `mm_q -> mm_{q_zero}`: $(c_\alpha = 0) \land \mathrm{Pres}(\{c_0, c_1, c_2, c_{\mathrm{tmp}}, \mathrm{ret}\})$.
       - `mm_q -> mm_{q_pos}`: $(c_\alpha - 0 \ge 1) \land \mathrm{Pres}(\{c_0, c_1, c_2, c_{\mathrm{tmp}}, \mathrm{ret}\})$.
     - **`INC(q, α, q')`:**
       - *Call:* `mm_q -> enter_d`: $(\mathrm{ret}' = \mathrm{id}(e)) \land (c_{\mathrm{tmp}}' - c_\alpha \ge 1) \land (\bar{a}_d - c_{\mathrm{tmp}}' \ge 1) \land (x_d' \le \bar{a}_d) \land (y_d' \le c_\alpha) \land \mathrm{Pres}(\{c_0, c_1, c_2\})$.
       - *Return:* `exit_d -> mm_{q'}`: $(\mathrm{ret} = \mathrm{id}(e)) \land (\mathrm{ret}' = 0) \land (y_d \ge 0) \land (x_d \ge c_{\mathrm{tmp}}) \land (c_\alpha' = c_{\mathrm{tmp}}) \land \mathrm{Pres}(\{c_\beta : \beta \ne \alpha\})$.
     - **`DEC(q, α, q')`:**
       - *Call:* `mm_q -> enter_d`: $(\mathrm{ret}' = \mathrm{id}(e)) \land (c_\alpha - c_{\mathrm{tmp}}' \ge 1) \land (c_{\mathrm{tmp}}' \ge 0) \land (x_d' \le \bar{a}_d) \land (y_d' \le c_{\mathrm{tmp}}') \land \mathrm{Pres}(\{c_0, c_1, c_2\})$.
       - *Return:* `exit_d -> mm_{q'}`: $(\mathrm{ret} = \mathrm{id}(e)) \land (\mathrm{ret}' = 0) \land (y_d \ge 0) \land (x_d \ge c_\alpha) \land (c_\alpha' = c_{\mathrm{tmp}}) \land \mathrm{Pres}(\{c_\beta : \beta \ne \alpha\})$.

Finally, define the **flat depth-1 `EF`-formula** of size $O(d)$:
$$\psi_{d, \mathcal{M}} \;:=\; \langle \mathrm{init} \rangle \!\left( (\bar{a}_0 = 3) \;\land\; \bigwedge_{j=1}^{d} \Big( \mathrm{EF}(\mathrm{st} = \mathrm{ok\_ge\_}j) \;\land\; \neg \mathrm{EF}(\mathrm{st} = \mathrm{ok\_gt\_}j) \Big) \;\land\; \mathrm{EF}(\mathrm{st} = \mathrm{mm\_}q_{\mathrm{acc}}) \right).$$
*(Here $(\bar{a}_0 = 3)$ is $(\bar{a}_0 - 3 \ge 0) \land (3 - \bar{a}_0 \ge 0)$, and $(\mathrm{st} = c)$ is $(\mathrm{st} - c \ge 0) \land (c - \mathrm{st} \ge 0)$.)*

### 3.4. Correctness Proofs

Observe first that after leaving `hub`, the register $\mathrm{mode} \in \{1, \dots, d + 1\}$ is **invariant** on every transition. Moreover, for any $k \in \{0, \dots, d\}$ and any state inside the Level-$k$ subgraph (reachable from `enter_k` without passing through `exit_k`), every `exit_i -> loop_{i+1}` transition requires $\mathrm{mode} \ge i + 1$, whereas `exit_i -> ok_ge_i / ok_gt_i` requires $\mathrm{mode} = i$ and `exit_d -> mm_{q'}` requires $\mathrm{mode} = d + 1$. Therefore, when $\mathrm{mode} \ge k$, any run starting at `enter_k` can only exit the Level-$k$ subgraph via `exit_k`, and every invocation of Level $i$ ($i < k$) inside it must return to `loop_{i+1}` via `exit_i -> loop_{i+1}` (never escaping to `ok_ge_i`, `ok_gt_i`, or `mm_*`).

**Lemma L1 (Faithfulness of Level-$k$ Subroutines).** *Fix $k \in \{0, \dots, d\}$ and a valuation $\nu_{\mathrm{in}}$ with $\nu_{\mathrm{in}}(\mathrm{st}) = \mathrm{enter\_}k$, $\nu_{\mathrm{in}}(\mathrm{mode}) \ge k$, and $\nu_{\mathrm{in}}(\bar{a}_j) = K_j + 1$ for all $0 \le j < k$.*
1. *(Soundness)* *Every finite run from $\nu_{\mathrm{in}}$ to a valuation $\nu_{\mathrm{out}}$ with $\nu_{\mathrm{out}}(\mathrm{st}) = \mathrm{exit\_}k$ (visiting `exit_k` for the first time) preserves all variables in $G_{\mathrm{glob}} \cup \{b_t : t \ge k\}$ and satisfies, for every $j \in \{k, \dots, d\}$,*
   $$\nu_{\mathrm{out}}(x_j) \le \nu_{\mathrm{in}}(x_j), \qquad \nu_{\mathrm{out}}(y_j) \le \nu_{\mathrm{in}}(y_j), \qquad \big(\nu_{\mathrm{in}}(x_j) - \nu_{\mathrm{out}}(x_j)\big) + \big(\nu_{\mathrm{in}}(y_j) - \nu_{\mathrm{out}}(y_j)\big) \;\ge\; K_k.$$
2. *(Completeness)* *Conversely, for any tuple of integers $(d_k, \dots, d_d)$ with $0 \le d_j \le K_k$ ($k \le j \le d$), there exists a concrete run from $\nu_{\mathrm{in}}$ to $\nu_{\mathrm{out}}$ with $\nu_{\mathrm{out}}(\mathrm{st}) = \mathrm{exit\_}k$, preserving $G_{\mathrm{glob}} \cup \{b_t : t \ge k\}$, such that for every $j \in \{k, \dots, d\}$,*
   $$\nu_{\mathrm{out}}(y_j) = \nu_{\mathrm{in}}(y_j) - d_j \qquad \text{and} \qquad \nu_{\mathrm{out}}(x_j) = \nu_{\mathrm{in}}(x_j) - (K_k - d_j).$$

*Proof.* By induction on $k \in \{0, \dots, d\}$, tracking the number $T$ of complete Level-$0$ atomic rounds (`atom_{r, 0} -> ... -> atom_{r, d}`) executed during the run.
- **Base case ($k = 0$):** Every run from `enter_0` to `exit_0` executes exactly $2 = K_0$ atomic rounds. In each atomic round, for every $j \in \{0, \dots, d\}$, either $x_j$ drops by $\ge 1$ (with $y_j$ preserved) or $y_j$ drops by $\ge 1$ (with $x_j$ preserved); all variables in $G_{\mathrm{glob}} \cup \{b_0, \dots, b_{d-1}\}$ are preserved. Hence $(x_j^{\mathrm{in}} - x_j^{\mathrm{out}}) + (y_j^{\mathrm{in}} - y_j^{\mathrm{out}}) \ge 2 = K_0$. Conversely, for any $d_j \in \{0, 1, 2\}$, choosing "drop $y_j$ by $1$" in round $0$ iff $d_j \ge 1$ and in round $1$ iff $d_j = 2$ (and "drop $x_j$ by $1$" otherwise) achieves exact drops $(K_0 - d_j, d_j)$.
- **Inductive step ($k - 1 \to k$, setting $i := k - 1$):**
  1. *Soundness:* A run from `enter_k` to first visit of `exit_k` first executes `start_k` (setting $b_i^{(0)} = 0$), then executes $r \ge 0$ iterations of `spawn_k` $\to$ Level-$i$ call $\to$ `deposit_k` (with successive loop values $b_i^{(0)}, b_i^{(1)}, \dots, b_i^{(r)}$), and finally executes `finish_k` (requiring $b_i^{(r)} \ge \bar{a}_i = K_i + 1$). Note $r = 0$ is impossible since $b_i^{(0)} = 0 < K_i + 1$. In each iteration $s \in \{1, \dots, r\}$:
     - `spawn_k` enforces $x_i^{\mathrm{start}} \le \bar{a}_i = K_i + 1$ and $y_i^{\mathrm{start}} \le b_i^{(s-1)}$;
     - by the induction hypothesis on Level $i$ (since $\mathrm{mode} \ge k > i$ and $\bar{a}_0, \dots, \bar{a}_{i-1}$ equal $K_0+1, \dots, K_{i-1}+1$), the Level-$i$ call satisfies $(x_i^{\mathrm{start}} - x_i^{\mathrm{end}}) + (y_i^{\mathrm{start}} - y_i^{\mathrm{end}}) \ge K_i$;
     - `deposit_k` enforces $y_i^{\mathrm{end}} \ge 0$ and $b_i^{(s)} \le x_i^{\mathrm{end}}$.

     Combining these inequalities gives, unconditionally (for any integer $b_i^{(s-1)} \in \mathbb{Z}$),
     $$b_i^{(s)} \;\le\; x_i^{\mathrm{end}} \;\le\; x_i^{\mathrm{start}} + y_i^{\mathrm{start}} - y_i^{\mathrm{end}} - K_i \;\le\; (K_i + 1) + b_i^{(s-1)} - 0 - K_i \;=\; b_i^{(s-1)} + 1.$$
     Therefore $K_i + 1 \le b_i^{(r)} \le b_i^{(0)} + r = r$, forcing $r \ge K_i + 1$. Moreover, for every $j \in \{k, \dots, d\}$, $x_j$ and $y_j$ are preserved by `start_k, spawn_k, deposit_k, finish_k` and drop by $\ge K_i$ in total $(x_j + y_j)$ during each of the $r$ Level-$i$ calls (by the induction hypothesis on $j \ge k > i$). Thus
     $$\big(\nu_{\mathrm{in}}(x_j) - \nu_{\mathrm{out}}(x_j)\big) + \big(\nu_{\mathrm{in}}(y_j) - \nu_{\mathrm{out}}(y_j)\big) \;\ge\; r \cdot K_i \;\ge\; (K_i + 1) K_i \;=\; K_k.$$
  2. *Completeness:* Given $0 \le d_j \le K_k = (K_i + 1) K_i$ for each $j \in \{k, \dots, d\}$, partition each $d_j$ into $K_i + 1$ integers $d_{j, 0}, \dots, d_{j, K_i} \in \{0, \dots, K_i\}$ summing to $d_j$. Execute `start_k` ($b_i^{(0)} = 0$), then $K_i + 1$ iterations indexed by $t = 0, 1, \dots, K_i$: on iteration $t$ (with $b_i^{(t)} = t$), `spawn_k` sets $x_i^{\mathrm{start}} = \bar{a}_i = K_i + 1$ and $y_i^{\mathrm{start}} = b_i^{(t)} = t$; invoke the induction hypothesis on Level $i$ with target $y$-drops $d_{i, t} := t \in \{0, \dots, K_i\}$ and $d_{j, t} \in \{0, \dots, K_i\}$ ($j \ge k$). At `exit_i`, $y_i^{\mathrm{end}} = t - t = 0 \ge 0$ and $x_i^{\mathrm{end}} = (K_i + 1) - (K_i - t) = t + 1$, so `deposit_k` sets $b_i^{(t+1)} = t + 1$. After iteration $t = K_i$, $b_i^{(K_i + 1)} = K_i + 1 = \bar{a}_i$, enabling `finish_k`. For every $j \ge k$, total $y_j$-drop is $\sum_{t=0}^{K_i} d_{j, t} = d_j$ and total $x_j$-drop is $\sum_{t=0}^{K_i} (K_i - d_{j, t}) = K_k - d_j$. $\square$

**Lemma L2 (Exact Pinning of $\bar{a}_0, \dots, \bar{a}_d$).** *For any valuation $\nu_1$ reachable from $\nu_0$ via the `init` transition (so $\nu_1(\mathrm{st}) = \mathrm{hub}$, $\nu_1(\mathrm{mode}) = 0$, and $\nu_1(\bar{a}_j) \ge 0$),*
$$\nu_1 \models (\bar{a}_0 = 3) \;\land\; \bigwedge_{j=1}^{d} \Big( \mathrm{EF}(\mathrm{st} = \mathrm{ok\_ge\_}j) \;\land\; \neg \mathrm{EF}(\mathrm{st} = \mathrm{ok\_gt\_}j) \Big) \quad \Longleftrightarrow \quad \forall j \in \{0, \dots, d\},\; \nu_1(\bar{a}_j) = K_j + 1.$$

*Proof.* By induction on $j = 0, 1, \dots, d$. Base case $j = 0$: $(\bar{a}_0 = 3)$ holds iff $\nu_1(\bar{a}_0) = 3 = K_0 + 1$. For $j \ge 1$, assume $\nu_1(\bar{a}_\ell) = K_\ell + 1$ for all $0 \le \ell < j$. Since `ok_ge_j` and `ok_gt_j` are reachable from `hub` only via `hub -> enter_j` (setting $\mathrm{mode} = j$, $x_j = \bar{a}_j$, $y_j = 0$), followed by a Level-$j$ run to `exit_j`, followed by `exit_j -> ok_ge_j` (requiring $x_j \ge 1, y_j \ge 0$) or `exit_j -> ok_gt_j` (requiring $x_j \ge 2, y_j \ge 0$):
- By Lemma L1(1), any run reaching `exit_j` satisfies $y_j^{\mathrm{end}} \le 0$ and $(\nu_1(\bar{a}_j) - x_j^{\mathrm{end}}) + (0 - y_j^{\mathrm{end}}) \ge K_j$; together with $y_j^{\mathrm{end}} \ge 0$ this forces $y_j^{\mathrm{end}} = 0$ and $x_j^{\mathrm{end}} \le \nu_1(\bar{a}_j) - K_j$. Hence reaching `ok_ge_j` implies $\nu_1(\bar{a}_j) \ge K_j + 1$, and reaching `ok_gt_j` implies $\nu_1(\bar{a}_j) \ge K_j + 2$.
- Conversely, by Lemma L1(2) with $d_j = 0$, if $\nu_1(\bar{a}_j) \ge K_j + 1$ (resp. $\ge K_j + 2$), there exists a concrete run reaching `exit_j` with $y_j^{\mathrm{end}} = 0$ and $x_j^{\mathrm{end}} = \nu_1(\bar{a}_j) - K_j \ge 1$ (resp. $\ge 2$), reaching `ok_ge_j` (resp. `ok_gt_j`).

Thus $\nu_1 \models \mathrm{EF}(\mathrm{st} = \mathrm{ok\_ge\_}j) \land \neg \mathrm{EF}(\mathrm{st} = \mathrm{ok\_gt\_}j)$ iff $\nu_1(\bar{a}_j) \ge K_j + 1$ and $\nu_1(\bar{a}_j) < K_j + 2$, i.e., $\nu_1(\bar{a}_j) = K_j + 1$. $\square$

**Lemma L3 (Faithful Simulation of $K_d$-Bounded 3CM $\mathcal{M}$).** *Let $\nu_1$ be any valuation at `hub` with $\nu_1(\mathrm{mode}) = 0$ and $\nu_1(\bar{a}_j) = K_j + 1$ for all $j \in \{0, \dots, d\}$. Then $\nu_1 \models \mathrm{EF}(\mathrm{st} = \mathrm{mm\_}q_{\mathrm{acc}})$ iff the $K_d$-bounded 3-counter Minsky Machine $\mathcal{M}$ reaches $q_{\mathrm{acc}}$ from $(q_{\mathrm{init}}, 0, 0, 0)$ without counter overflow.*

*Proof.* From `hub`, `mm_*` states are entered only via `hub -> mm_{q_init}` setting $\mathrm{mode} = d + 1$ and $(c_0, c_1, c_2) = (0, 0, 0)$. Since $\mathrm{mode} = d + 1$ is preserved and $\mathrm{ret}$ identifies the active instruction across any Level-$d$ call, it suffices to verify exact step correspondence for each instruction type from any configuration $(q, c_0, c_1, c_2) \in Q \times \{0, \dots, K_d\}^3$:
- **`JZ(q, α, q_zero, q_pos)`:** Exact by $(c_\alpha = 0)$ vs $(c_\alpha \ge 1)$.
- **`INC(q, α, q')`:** The call transition requires $c_\alpha + 1 \le c_{\mathrm{tmp}} \le \bar{a}_d - 1 = K_d$ (blocking overflow when $c_\alpha = K_d$!) and sets $x_d^{\mathrm{start}} \le K_d + 1$, $y_d^{\mathrm{start}} \le c_\alpha$. By Lemma L1(1), at `exit_d` any run with $y_d^{\mathrm{end}} \ge 0$ and $x_d^{\mathrm{end}} \ge c_{\mathrm{tmp}}$ satisfies
  $$c_{\mathrm{tmp}} \;\le\; x_d^{\mathrm{end}} \;\le\; x_d^{\mathrm{start}} + y_d^{\mathrm{start}} - y_d^{\mathrm{end}} - K_d \;\le\; (K_d + 1) + c_\alpha - 0 - K_d \;=\; c_\alpha + 1.$$
  Combined with $c_{\mathrm{tmp}} \ge c_\alpha + 1$, this forces $c_\alpha' = c_{\mathrm{tmp}} = c_\alpha + 1$ (soundness). Conversely, whenever $0 \le c_\alpha < K_d$, setting $c_{\mathrm{tmp}} = c_\alpha + 1 \le K_d$, $x_d^{\mathrm{start}} = K_d + 1$, $y_d^{\mathrm{start}} = c_\alpha$, and invoking Lemma L1(2) with $d_d = c_\alpha \in \{0, \dots, K_d - 1\}$ yields $y_d^{\mathrm{end}} = 0$ and $x_d^{\mathrm{end}} = (K_d + 1) - (K_d - c_\alpha) = c_\alpha + 1 = c_{\mathrm{tmp}}$ (completeness).
- **`DEC(q, α, q')`:** The call transition requires $0 \le c_{\mathrm{tmp}} \le c_\alpha - 1$ (blocking underflow when $c_\alpha = 0$!) and sets $x_d^{\mathrm{start}} \le K_d + 1$, $y_d^{\mathrm{start}} \le c_{\mathrm{tmp}}$. By Lemma L1(1), at `exit_d` any run with $y_d^{\mathrm{end}} \ge 0$ and $x_d^{\mathrm{end}} \ge c_\alpha$ satisfies
  $$c_\alpha \;\le\; x_d^{\mathrm{end}} \;\le\; x_d^{\mathrm{start}} + y_d^{\mathrm{start}} - y_d^{\mathrm{end}} - K_d \;\le\; (K_d + 1) + c_{\mathrm{tmp}} - 0 - K_d \;=\; c_{\mathrm{tmp}} + 1,$$
  forcing $c_{\mathrm{tmp}} \ge c_\alpha - 1$, hence $c_\alpha' = c_{\mathrm{tmp}} = c_\alpha - 1$ (soundness). Conversely, whenever $1 \le c_\alpha \le K_d$, setting $c_{\mathrm{tmp}} = c_\alpha - 1 \in \{0, \dots, K_d - 1\}$, $x_d^{\mathrm{start}} = K_d + 1$, $y_d^{\mathrm{start}} = c_{\mathrm{tmp}}$, and invoking Lemma L1(2) with $d_d = c_{\mathrm{tmp}}$ yields $y_d^{\mathrm{end}} = 0$ and $x_d^{\mathrm{end}} = c_{\mathrm{tmp}} + 1 = c_\alpha$ (completeness). $\square$

**Proof of `EXPSPACE`-Hardness.** Given an $\mathrm{EXPSPACE}$ TM $M$ running in space $2^{p(n)}$ and input $w \in \{0, 1\}^n$, set $d = p(n) + 2$, compile $(M, w)$ into the $K_d$-bounded 3CM $\mathcal{M}$ (Stage 1), and output $(\mathcal{G}_{d, \mathcal{M}}, \nu_0 \equiv 0, \psi_{d, \mathcal{M}})$ in polynomial time (Stage 2). By Lemmas L2 and L3, $\nu_0 \models \psi_{d, \mathcal{M}}$ iff there exists an `init`-successor $\nu_1$ at `hub` with $\nu_1(\bar{a}_j) = K_j + 1$ for all $j \in \{0, \dots, d\}$ from which `mm_{q_acc}` is reachable iff $\mathcal{M}$ reaches $q_{\mathrm{acc}}$ without overflow iff $M$ accepts $w$. Together with Section 2, this completes the proof of Theorem 1. $\square$

---

## 4. Computational Verification (`verify.py`)

The accompanying pure-Python exact-arithmetic script `verify.py` (stdlib only, self-audited `AST_BAD: []` with zero `float`, `complex`, `/`, `//`, `**`, or `%`) independently verifies:
- **Suite 1 (Upper Bound, Lemmas U1–U4):** Exact bottom-up MG fixpoint (`Pre*` + MG complementation) vs an independent **pure top-down `cap_B` evaluator** (zero calls to `eval_bottom_up`, exhaustive Lemma U4 bounded-box search across 100 valuation/formula instances on Mayr–Totzke's Example 1) plus 180 checks on a non-zero-constant GCS ($\mathrm{Const} = \{-2, 0, 3\}$, negative atomic clauses, nested `EF`/`AG`/`⟨a⟩` formulas) with true all-subformula $R^*$ and Lemma U1/U2/U3 norm bounds verified.
- **Suite 2 (Lower Bound, Lemmas L1–L3 & Mutations):** Exact values of $K_0..K_4 = 2, 6, 42, 1806, 3{,}263{,}442$, uniqueness of $\bar{a}_j = K_j + 1$ across $d \in \{1, 2, 3\}$, unrestricted symbolic MG `Pre*` directly on the **literal transitions of `build_gcs_from_3cm(d=1, mm)`** (verifying `Exact_1` unique `ba_1 = 7` across $[-2, 10]$ and `EF(mm_q_acc)` on both YES and NO 3CMs) as well as all $56$ `INC` + $56$ `DEC` $(c_{\mathrm{in}}, c_{\mathrm{out}})$ pairs, plus 4 negative mutations (`drop_y_nonneg`, `drop_finish_guard`, `drop_neg_ef`, and literal transition-firing `allow_overflow` at $c_0 = 6, \bar{a}_1 = 7, c_{\mathrm{tmp}}' = 7$).
- **Suite 3 (End-to-End TM $\to$ 3CM $\to$ Positive GCS Witness):** Compiles 2-bit XOR (4 inputs) and 3-bit parity (8 inputs) TMs with both `L` and `R` moves into 3CMs and literal positive GCSs $\mathcal{G}_{d, \mathcal{M}}$, and executes a literal step-by-step concrete GCS witness for `XOR([0, 1])` ($67$ 3CM steps, $7{,}141$ literal positive GCS transitions checked!).

---

## References

- **[BP14]** Laura Bozzelli and Sophie Pinchinat, *"Verification of gap-order constraint abstractions of counter systems"*, *Theoretical Computer Science* **523**:1–36 (2014), `doi:10.1016/j.tcs.2013.12.002`.
- **[Cer94]** Kārlis Čerāns, *"Deciding properties of integral relational automata"*, in *ICALP 1994*, LNCS **820**, pp. 35–46 (1994), `doi:10.1007/3-540-58201-0_56`.
- **[FFSS11]** Diego Figueira, Santiago Figueira, Sylvain Schmitz, and Philippe Schnoebelen, *"Ackermannian and Primitive-Recursive Bounds with Dickson's Lemma"*, in *2011 IEEE 26th Annual Symposium on Logic in Computer Science (LICS)*, pp. 269–278 (2011), `doi:10.1109/LICS.2011.39`.
- **[Min61]** Marvin L. Minsky, *"Recursive Unsolvability of Post's Problem of 'Tag' and other Topics in Theory of Turing Machines"*, *Annals of Mathematics* **74**(3):437–455 (1961), `doi:10.2307/1970290`.
- **[MT13]** Richard Mayr and Patrick Totzke, *"Branching-Time Model Checking Gap-Order Constraint Systems"*, in *RP 2013*, LNCS **8169**, pp. 171–182 (2013), `doi:10.1007/978-3-642-41036-9_16`.
- **[MT16]** Richard Mayr and Patrick Totzke, *"Branching-Time Model Checking Gap-Order Constraint Systems"*, *Fundamenta Informaticae* **143**(3–4):339–353 (2016), `doi:10.3233/FI-2016-1317`; extended version `arXiv:1307.4207v2` (2015-02-25; v1 2013-07-16).
- **[Sav70]** Walter J. Savitch, *"Relationships between nondeterministic and deterministic tape complexities"*, *Journal of Computer and System Sciences* **4**(2):177–192 (1970), `doi:10.1016/S0022-0000(70)80006-X`.
