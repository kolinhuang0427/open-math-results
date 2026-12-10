# Proof: Turn-Preserving Error Reduction for Arbitrary Quantum Refereed Games

**Target:** `targets/gutoski-cs0412102-qrg-error-reduction`  
**Primary Source:** Gus Gutoski and John Watrous, *"Quantum Interactive Proofs with Competing Provers"*, *Proc. 22nd Annual Symposium on Theoretical Aspects of Computer Science (STACS 2005)*, LNCS vol. 3404, pp. 605–616 (`DOI:10.1007/978-3-540-31856-9_50`; `arXiv:cs/0412102v1`, `main.tex`, §6 Conclusion, L846–851).  
**Restated Open Problems Also Resolved:**  
- Gus Gutoski, *Quantum Interactive Proofs with Competing Provers*, MSc thesis, University of Calgary, 2005 (`arXiv:cs/0511017v1`, §5.2 *Parallel Repetition*, `end.tex` L95–99).  
- Gus Gutoski and Xiaodi Wu, *"Parallel Approximation of Min-Max Problems"*, *Computational Complexity* **22**(2):385–428, 2013 (`DOI:10.1007/s00037-013-0065-9`; `arXiv:1011.2787v3`, §6.2 *Robustness with respect to error*, `dqip-14-arxiv-clean.tex` L1584–1585).

**Status / Verdict:** **AFFIRMATIVE (Unconditional Proof).** Parallel repetition followed by a threshold vote (and in particular a majority vote whenever completeness and soundness errors are bounded below $1/2$ by an inverse polynomial) reduces both completeness and soundness error to $2^{-\operatorname{poly}(n)}$ in **any** quantum refereed game while preserving the **exact** number of turns and the entire communication schedule.

---

## Exact Problem Statement & Prior-Art Context

From Gutoski and Watrous (`arXiv:cs/0412102v1`, `main.tex` §6 Conclusion, L846–851):

> *"We demonstrated that parallel repetition followed by a unanimous vote can reduce error for short quantum games. Is there a way to reduce the error in any quantum refereed game without affecting the number of turns in the game?"*

From Gutoski and Wu (`arXiv:1011.2787v3`, §6.2 *Robustness with respect to error*, L1584–1585):

> *"It would be nice to know whether a more straightforward transformation such as parallel repetition followed by a majority vote could be used to reduce error for double quantum interactive proofs and other bounded-turn interactive proofs with competing provers."*

### Prior-Art Attribution and Scope Clarification

We explicitly credit the closely related partial results in the literature and clarify what was previously known versus what is established here:

1. **Unanimous parallel repetition (one-sided amplification):** Kitaev and Watrous (*STOC 2000*) proved unanimous parallel repetition for $\le 3$-message single-prover $\mathsf{QIP}$, which Gutoski and Watrous (`cs/0412102`, Theorem 6) adapted via a composite-verifier reduction to short quantum games: $\mathsf{SQG}(c, s) \subseteq \mathsf{SQG}(kc, s^k) \cap \mathsf{SQG}(c^k, ks)$. Using the quantum-strategy formalism developed in Gutoski and Watrous (*STOC 2007*, `quant-ph/0611234`), Gutoski (*Quantum Strategies and Local Operations*, PhD thesis, University of Waterloo, 2009/2010, `arXiv:1003.0038v2`, Theorems 4.9 and 4.10) extended unanimous parallel repetition to arbitrary $r$-round single-prover $\mathsf{QIP}$ ($s \mapsto s^k$) and arbitrary $r$-round competing-prover $\mathsf{QRG}$ ($(c, s) \mapsto (kc, s^k)$ and $(c^k, ks)$). However, unanimous voting alone only reduces *both* errors simultaneously when one error is already negligibly small; it does not resolve general two-sided bounded-error reduction (as Gutoski and Wu explicitly reaffirmed in `1011.2787v3` §6.2 in 2012).
2. **Single-prover two-sided parallel error reduction:** Jain, Upadhyay, and Watrous (*FOCS 2009*, `arXiv:0905.1300` §3.2) proved two-sided parallel error reduction for single-prover $\mathsf{QIP}(2)$ by combining block thresholds, Markov's inequality, and unanimous AND; that argument fails for $\mathsf{QRG}$ because in $\mathsf{QRG}$ a dishonest opponent can entangle across copies on *both* YES and NO instances. Hornby (MSc thesis, Waterloo, 2018) and Molina (`arXiv:2008.07445v1`, Aug 2020) proved threshold parallel repetition for *single-prover* $\mathsf{QIP}$ using Gutoski's Theorem 4.9 together with the subset-product Chernoff bound of Panconesi and Srinivasan (*SIAM J. Comput.* 1997) / Impagliazzo and Kabanets (*RANDOM 2010*), obtaining $O(\delta^{-2}\log(1/\varepsilon))$ parallel copies (note: the final sentence of `2008.07445v1` contains a typographical slip writing $O((1/\epsilon)\delta^{-2})$ instead of $O(\log(1/\epsilon)\delta^{-2})$ for inverse-polynomial gaps). Neither Hornby (2018) nor Molina (2020) treated competing-prover games ($\mathsf{QRG}(k)$, $\mathsf{DQIP}$, or general $[0,1]$-payoff zero-sum quantum games).
3. **One-turn games and *in-place* vs. *turn-preserving* amplification:** Ghosh and Watrous (`arXiv:2002.01509` / *Theory of Computing Systems*, `DOI:10.1007/s00224-022-10105-9`, footnote in §3) noted that parallel repetition followed by majority vote works for one-turn $\mathsf{QRG}(1)$ via the $\mathsf{QMA}$ analysis of Kitaev–Shen–Vyalyi (2002), while noting that *in-place* (message-size-preserving, Marriott–Watrous-style) error reduction remains open even for $\mathsf{QRG}(1)$. Our result resolves **turn-preserving** error reduction (keeping the exact number of turns and communication schedule unchanged, at the optimal $O(\Delta^{-2}\log(1/\varepsilon))$ parallel copy factor) for **all** quantum refereed games of arbitrary turn count $r(n)$, arbitrary turn schedules, and even general $[0,1]$-valued multi-outcome payoffs; in-place (message-size-preserving) amplification remains a separate open question.
4. **Quantum hedging:** Molina and Watrous (*Proc. R. Soc. A* 2012, `arXiv:1104.1140`) discovered quantum hedging, showing that an entangled quantum player can win at least $1$ out of $2$ parallel copies of a single-prover game strictly more often than independent play permits. In Section 5, we give an explicit 2-turn quantum refereed game (and an exact rational-entry witness) where quantum hedging breaks exact multiplicativity $\omega(V^{(2)}_2) = v^2$, while remaining completely consistent with our sharp two-sided threshold bounds.

---

## 1. Preliminaries and Quantum-Strategy Formalism

### 1.1 Linear Algebra Notation

For any finite-dimensional complex Euclidean space $\mathcal{H} \cong \mathbb{C}^d$ ($d \ge 1$), let $\mathrm{L}(\mathcal{H})$ denote the space of linear operators on $\mathcal{H}$, $\mathrm{Herm}(\mathcal{H})$ the real vector space of Hermitian operators on $\mathcal{H}$, $\mathrm{Pos}(\mathcal{H})$ the cone of positive semidefinite operators on $\mathcal{H}$, and $I_{\mathcal{H}}$ the identity operator on $\mathcal{H}$. We write $X \succeq 0$ for $X \in \mathrm{Pos}(\mathcal{H})$, $X \succ 0$ for strictly positive definite $X$, and $X \preceq Y$ (resp. $X \prec Y$) for $Y - X \succeq 0$ (resp. $Y - X \succ 0$). The Hilbert–Schmidt inner product is $\langle X, Y \rangle := \mathrm{Tr}(X^* Y)$, which is real and symmetric on $\mathrm{Herm}(\mathcal{H})$ and satisfies $\langle X, Y \rangle \ge 0$ whenever $X, Y \in \mathrm{Pos}(\mathcal{H})$. For a bipartite space $\mathcal{H} \otimes \mathcal{K}$, the partial trace $\mathrm{Tr}_{\mathcal{K}} : \mathrm{L}(\mathcal{H} \otimes \mathcal{K}) \to \mathrm{L}(\mathcal{H})$ is the unique linear map satisfying $\mathrm{Tr}_{\mathcal{K}}(X \otimes Y) = \mathrm{Tr}(Y)\, X$; its Hilbert–Schmidt adjoint is $Z \mapsto Z \otimes I_{\mathcal{K}}$, and it satisfies the partial-trace cyclicity identity $\mathrm{Tr}_{\mathcal{K}}((I_{\mathcal{H}} \otimes W) M) = \mathrm{Tr}_{\mathcal{K}}(M (I_{\mathcal{H}} \otimes W))$ for all $W \in \mathrm{L}(\mathcal{K})$ and $M \in \mathrm{L}(\mathcal{H} \otimes \mathcal{K})$.

For finite tuples of complex Euclidean spaces $\mathcal{X}_1, \dots, \mathcal{X}_r$ and $\mathcal{Y}_1, \dots, \mathcal{Y}_r$ (allowing any factor to be the trivial 1-dimensional space $\mathbb{C}$), we abbreviate $\mathcal{X}_{a\dots b} := \bigotimes_{k=a}^b \mathcal{X}_k$ and $\mathcal{Y}_{a\dots b} := \bigotimes_{k=a}^b \mathcal{Y}_k$ (with the empty tensor product equal to $\mathbb{C}$). When forming tensor products of operators across subsystems, we freely apply canonical subsystem-reordering unitary isomorphisms so that operators act on their named tensor factors.

### 1.2 Quantum Strategies, Co-Strategies, and Arbitrary Turn Schedules

Following Gutoski and Watrous (*STOC 2007*, `quant-ph/0611234`) and Gutoski (`arXiv:1003.0038v2`, Chapters 2–3), an $r$-round interaction between a player and a referee (or environment) is described by finite-dimensional message spaces $\mathcal{X}_1, \dots, \mathcal{X}_r$ (messages from referee to player) and $\mathcal{Y}_1, \dots, \mathcal{Y}_r$ (messages from player to referee).

**Definition 1.1 (Strategies and Co-Strategies).**
Let $r \ge 1$ and let $\mathcal{X}_1, \dots, \mathcal{X}_r, \mathcal{Y}_1, \dots, \mathcal{Y}_r$ be finite-dimensional complex Euclidean spaces of dimensions $d_{\mathcal{X}_k}, d_{\mathcal{Y}_k} \ge 1$.
1. The set of **$r$-round non-measuring strategies**, denoted $\mathbf{S}_r(\mathcal{X}_{1\dots r}; \mathcal{Y}_{1\dots r})$, consists of all $A \in \mathrm{Pos}(\mathcal{Y}_{1\dots r} \otimes \mathcal{X}_{1\dots r})$ for which there exist operators $A_k \in \mathrm{Pos}(\mathcal{Y}_{1\dots k} \otimes \mathcal{X}_{1\dots k})$ ($k = 1, \dots, r$) with $A_r = A$ and (setting $A_0 := 1 \in \mathbb{C}$)
   $$\mathrm{Tr}_{\mathcal{Y}_k}(A_k) = A_{k-1} \otimes I_{\mathcal{X}_k} \qquad (k = 1, \dots, r).$$
2. The set of **$r$-round non-measuring co-strategies**, denoted $\mathbf{coS}_r(\mathcal{X}_{1\dots r}; \mathcal{Y}_{1\dots r})$, consists of all $Q \in \mathrm{Pos}(\mathcal{Y}_{1\dots r} \otimes \mathcal{X}_{1\dots r})$ for which there exist operators $R_k \in \mathrm{Pos}(\mathcal{Y}_{1\dots k-1} \otimes \mathcal{X}_{1\dots k})$ ($k = 1, \dots, r$) such that
   $$Q = R_r \otimes I_{\mathcal{Y}_r}, \qquad \mathrm{Tr}_{\mathcal{X}_k}(R_k) = R_{k-1} \otimes I_{\mathcal{Y}_{k-1}} \;\; (k = 2, \dots, r), \qquad \mathrm{Tr}_{\mathcal{X}_1}(R_1) = 1.$$
3. An **$r$-round measuring co-strategy** with finite outcome alphabet $\Sigma$ is a family $\{R_a\}_{a \in \Sigma} \subset \mathrm{Pos}(\mathcal{Y}_{1\dots r} \otimes \mathcal{X}_{1\dots r})$ such that $R := \sum_{a \in \Sigma} R_a \in \mathbf{coS}_r(\mathcal{X}_{1\dots r}; \mathcal{Y}_{1\dots r})$.

By Gutoski and Watrous (`quant-ph/0611234`, Theorems 5–6; `arXiv:1003.0038v2`, Theorems 3.1 and 3.2):
- An operator $A \in \mathrm{Pos}(\mathcal{Y}_{1\dots r} \otimes \mathcal{X}_{1\dots r})$ is the Choi–Jamiołkowski representation of an $r$-round quantum strategy (a sequence of quantum channels / Stinespring isometries $\Phi_k : \mathrm{L}(\mathcal{X}_k \otimes \mathcal{W}_{k-1}) \to \mathrm{L}(\mathcal{Y}_k \otimes \mathcal{W}_k)$ for finite-dimensional private memory spaces $\mathcal{W}_k$, with $\mathcal{W}_0 = \mathbb{C}$) if and only if $A \in \mathbf{S}_r(\mathcal{X}_{1\dots r}; \mathcal{Y}_{1\dots r})$. Moreover, every $A \in \mathbf{S}_r$ is realizable by unitary circuits with finite private memory dimensions $\dim(\mathcal{W}_k) = \operatorname{rank}(A_k)$ at each round $k = 1, \dots, r$ (hence maximum private memory dimension $\le \max_{1 \le k \le r} \operatorname{rank}(A_k)$; see `quant-ph/0611234`, proof of Theorem 6).
- Symmetrically, $\{R_a\}_{a \in \Sigma}$ is the Choi–Jamiołkowski representation of an $r$-round quantum measuring co-strategy (preparing an initial state on $\mathcal{X}_1 \otimes \mathcal{Z}_1$, applying channels $\Psi_k : \mathrm{L}(\mathcal{Y}_{k-1} \otimes \mathcal{Z}_{k-1}) \to \mathrm{L}(\mathcal{X}_k \otimes \mathcal{Z}_k)$ for $k = 2, \dots, r$, and performing a POVM $\{P_a\}_{a \in \Sigma}$ on $\mathcal{Y}_r \otimes \mathcal{Z}_r$) if and only if $\{R_a\}_{a \in \Sigma}$ is a measuring co-strategy in the sense of Definition 1.1(3).
- When a strategy $A \in \mathbf{S}_r$ interacts with a compatible measuring co-strategy $\{R_a\}_{a \in \Sigma}$, the probability of observing outcome $a \in \Sigma$ is precisely $\Pr[a] = \langle A, R_a \rangle$.

**Definition 1.2 (General $r$-Round Quantum Refereed Game with Arbitrary Turn Schedule).**
An **$r$-round quantum referee** with finite outcome alphabet $\Sigma$ is an $r$-round measuring co-strategy $\{R_a\}_{a \in \Sigma}$ on input spaces $\mathcal{X}_k = \mathcal{A}_k \otimes \mathcal{B}_k$ and output spaces $\mathcal{Y}_k = \mathcal{C}_k \otimes \mathcal{D}_k$ ($k = 1, \dots, r$), where $\mathcal{A}_k, \mathcal{B}_k$ are the messages sent by the referee to Alice (the *yes*-prover) and Bob (the *no*-prover) in round $k$, and $\mathcal{C}_k, \mathcal{D}_k$ are their respective responses.
Let $\mathbf{A} := \mathbf{S}_r(\mathcal{A}_{1\dots r}; \mathcal{C}_{1\dots r})$ and $\mathbf{B} := \mathbf{S}_r(\mathcal{B}_{1\dots r}; \mathcal{D}_{1\dots r})$ denote Alice's and Bob's strategy sets. Because the two competing provers share no initial entanglement and have no direct communication channel, when Alice plays $A \in \mathbf{A}$ and Bob plays $B \in \mathbf{B}$, their joint $r$-round strategy is the tensor product $A \otimes B \in \mathbf{S}_r(\mathcal{X}_{1\dots r}; \mathcal{Y}_{1\dots r})$, and the probability of outcome $a \in \Sigma$ is $\Pr_{A, B}[a] = \langle A \otimes B, R_a \rangle$.

Given a payoff function $u : \Sigma \to [0, 1]$ for Alice (with Bob's zero-sum payoff $1 - u(a) \in [0, 1]$, or equivalently $-u(a)$), define the **payoff operator**
$$R_u := \sum_{a \in \Sigma} u(a) R_a \in \mathrm{Pos}(\mathcal{Y}_{1\dots r} \otimes \mathcal{X}_{1\dots r}),$$
so Alice's expected payoff is $\mathbb{E}_{A, B}[u(a)] = \langle A \otimes B, R_u \rangle$. For accept/reject games ($\Sigma = \{0, 1\}$, $u(1) = 1$, $u(0) = 0$), $R_u = R_1$ is the accepting operator and $R_{1-u} = R_0$ is the rejecting operator.

**Remark 1.3 (Universality for Arbitrary Turn Schedules).**
Setting any unused message space $\mathcal{A}_k, \mathcal{B}_k, \mathcal{C}_k, \mathcal{D}_k$ to $\mathbb{C}$ (dimension $1$, i.e., $0$ qubits—no message transmitted) encodes **every** finite turn schedule without adding turns or messages:
- *Simultaneous bounded-turn games $\mathsf{QRG}(k)$*: for $k = 1$, $r = 1$ with $\mathcal{A}_1 = \mathcal{B}_1 = \mathbb{C}$ (each prover sends one message); for general $k$, $r = \lceil k/2 \rceil$ with appropriate initial space $\mathbb{C}$ if provers speak first.
- *Short quantum games $\mathsf{SQG}$ (`cs/0412102`) and $\mathsf{SQG}_*$ (`cs/0511017`)*: $r = 2$ with $\mathcal{B}_1 = \mathcal{D}_1 = \mathbb{C}$ (and $\mathcal{A}_1 = \mathbb{C}$ for $\mathsf{SQG}_*$) in round 1, and $\mathcal{A}_2 = \mathcal{C}_2 = \mathbb{C}$ in round 2.
- *Double quantum interactive proofs $\mathsf{DQIP}(k, \ell)$ (`1011.2787`)*: $r$ rounds in which $\mathcal{B}_j = \mathcal{D}_j = \mathbb{C}$ during the yes-prover phase and $\mathcal{A}_j = \mathcal{C}_j = \mathbb{C}$ during the no-prover phase.
- *Arbitrary alternating or interleaved schedules*: any finite sequence of sends/receives between the referee and the two provers (sequential or simultaneous).

Under $m$-fold parallel repetition, $\mathbb{C}^{\otimes m} \cong \mathbb{C}$ remains $0$ qubits, so the exact turn count and communication schedule are identically preserved.

**Proposition 1.4 (Compactness, Convexity, and Minimax Value).**
Both $\mathbf{A}$ and $\mathbf{B}$ are nonempty, convex, compact subsets of finite-dimensional real inner-product spaces. Consequently, every $r$-round zero-sum quantum refereed game $V = (\{R_a\}_{a \in \Sigma}, u)$ has a well-defined **minimax value**
$$v = \omega(V) := \max_{A \in \mathbf{A}} \min_{B \in \mathbf{B}} \langle A \otimes B, R_u \rangle = \min_{B \in \mathbf{B}} \max_{A \in \mathbf{A}} \langle A \otimes B, R_u \rangle \in [0, 1],$$
attained by optimal strategies $A^* \in \mathbf{A}$ and $B^* \in \mathbf{B}$.

*Proof.* Nonemptiness is witnessed by the completely depolarizing strategy $A^\circ_k := d_{\mathcal{C}_{1\dots k}}^{-1} I_{\mathcal{C}_{1\dots k}} \otimes I_{\mathcal{A}_{1\dots k}} \succ 0$ (verified directly in Lemma 2.3 below), and similarly for $\mathbf{B}$. Convexity and closedness follow immediately because $\mathrm{Pos}$ is a closed convex cone and the partial-trace equations in Definition 1.1(1) are affine. Boundedness follows by induction on $k$: $\mathrm{Tr}(A_1) = \mathrm{Tr}(\mathrm{Tr}_{\mathcal{C}_1}(A_1)) = \mathrm{Tr}(I_{\mathcal{A}_1}) = d_{\mathcal{A}_1}$, and $\mathrm{Tr}(A_k) = \mathrm{Tr}(\mathrm{Tr}_{\mathcal{C}_k}(A_k)) = \mathrm{Tr}(A_{k-1} \otimes I_{\mathcal{A}_k}) = d_{\mathcal{A}_k} \mathrm{Tr}(A_{k-1})$, so every $A \in \mathbf{A}$ satisfies $A \succeq 0$ and $\mathrm{Tr}(A) = d_{\mathcal{A}_{1\dots r}}$, hence $\|A\|_2 \le \mathrm{Tr}(A) = d_{\mathcal{A}_{1\dots r}}$; identically for $\mathbf{B}$. Since $(A, B) \mapsto \langle A \otimes B, R_u \rangle$ is continuous and bilinear on the compact convex sets $\mathbf{A} \times \mathbf{B}$, Sion's (or von Neumann–Fan's) minimax theorem gives $\max_{A \in \mathbf{A}} \min_{B \in \mathbf{B}} \langle A \otimes B, R_u \rangle = \min_{B \in \mathbf{B}} \max_{A \in \mathbf{A}} \langle A \otimes B, R_u \rangle$, with attainment by compactness. Since $0 \preceq R_u \preceq R$ and $\langle A \otimes B, R \rangle = 1$ (Lemma 2.1), $v \in [0, 1]$. $\blacksquare$

---

## 2. Self-Contained Operator and SDP Duality Lemmas

We prove all four operator-theoretic ingredients from first principles.

### Lemma 2.1 (Normalization Identity)
For every $A \in \mathbf{S}_r(\mathcal{X}_{1\dots r}; \mathcal{Y}_{1\dots r})$ and every $Q \in \mathbf{coS}_r(\mathcal{X}_{1\dots r}; \mathcal{Y}_{1\dots r})$, we have $\langle A, Q \rangle = 1$.

*Proof.* Let $(A_1, \dots, A_r)$ witness $A \in \mathbf{S}_r$ and $(R_1, \dots, R_r)$ witness $Q \in \mathbf{coS}_r$ as in Definition 1.1. For every $k \in \{2, \dots, r\}$, using the adjointness $\langle X, Y \otimes I_{\mathcal{E}} \rangle = \langle \mathrm{Tr}_{\mathcal{E}}(X), Y \rangle$ twice yields
$$\begin{aligned}
\langle A_k,\, R_k \otimes I_{\mathcal{Y}_k} \rangle
&= \langle \mathrm{Tr}_{\mathcal{Y}_k}(A_k),\, R_k \rangle
= \langle A_{k-1} \otimes I_{\mathcal{X}_k},\, R_k \rangle \\
&= \langle A_{k-1},\, \mathrm{Tr}_{\mathcal{X}_k}(R_k) \rangle
= \langle A_{k-1},\, R_{k-1} \otimes I_{\mathcal{Y}_{k-1}} \rangle.
\end{aligned}$$
Chaining this equality from $k = r$ down to $k = 1$ gives
$$\langle A, Q \rangle = \langle A_r, R_r \otimes I_{\mathcal{Y}_r} \rangle = \langle A_1, R_1 \otimes I_{\mathcal{Y}_1} \rangle = \langle \mathrm{Tr}_{\mathcal{Y}_1}(A_1), R_1 \rangle = \langle I_{\mathcal{X}_1}, R_1 \rangle = \mathrm{Tr}_{\mathcal{X}_1}(R_1) = 1. \qquad \blacksquare$$

---

### Lemma 2.2 (Hard-Wiring Preservation and Parallel Factorization)
Let $\{R_a\}_{a \in \Sigma}$ be an $r$-round quantum referee on input spaces $\mathcal{A}_k \otimes \mathcal{B}_k$ and output spaces $\mathcal{C}_k \otimes \mathcal{D}_k$ ($k = 1, \dots, r$), with $R := \sum_{a \in \Sigma} R_a \in \mathbf{coS}_r(\mathcal{A}_{1\dots r} \otimes \mathcal{B}_{1\dots r}; \mathcal{C}_{1\dots r} \otimes \mathcal{D}_{1\dots r})$. For any $B \in \mathbf{B} = \mathbf{S}_r(\mathcal{B}_{1\dots r}; \mathcal{D}_{1\dots r})$ and each $a \in \Sigma$, define the **hard-wired operator**
$$\Omega_a(B) := \mathrm{Tr}_{\mathcal{D}_{1\dots r} \otimes \mathcal{B}_{1\dots r}}\!\Bigl(\bigl(I_{\mathcal{C}_{1\dots r} \otimes \mathcal{A}_{1\dots r}} \otimes B\bigr) R_a\Bigr) \in \mathrm{L}(\mathcal{C}_{1\dots r} \otimes \mathcal{A}_{1\dots r}),$$
and set $\Omega(B) := \sum_{a \in \Sigma} \Omega_a(B)$. Then:
1. *(Positivity)* $\Omega_a(B) \in \mathrm{Pos}(\mathcal{C}_{1\dots r} \otimes \mathcal{A}_{1\dots r})$ for every $a \in \Sigma$.
2. *(Inner-product preservation)* For every $A \in \mathrm{Herm}(\mathcal{C}_{1\dots r} \otimes \mathcal{A}_{1\dots r})$, $\langle A \otimes B, R_a \rangle = \langle A, \Omega_a(B) \rangle$.
3. *(Co-strategy preservation)* $\Omega(B) \in \mathbf{coS}_r(\mathcal{A}_{1\dots r}; \mathcal{C}_{1\dots r})$, so $\{\Omega_a(B)\}_{a \in \Sigma}$ is a valid $r$-round measuring co-strategy on $(\mathcal{A}_{1\dots r}; \mathcal{C}_{1\dots r})$.
4. *(Parallel factorization)* For the $m$-fold parallel referee $R^{(m)}_{a_1, \dots, a_m} := \bigotimes_{i=1}^m R_{a_i}$ ($a_1, \dots, a_m \in \Sigma$) and product strategy $B^{\otimes m} \in \mathbf{B}^{(m)}$,
   $$\Omega^{(m)}_{a_1, \dots, a_m}(B^{\otimes m}) = \bigotimes_{i=1}^m \Omega_{a_i}(B) \qquad \text{and} \qquad \Omega^{(m)}(B^{\otimes m}) = \Omega(B)^{\otimes m}.$$

*Proof.*
**(1)** Since $B \succeq 0$, let $B^{1/2} \succeq 0$ be its positive semidefinite square root. By partial-trace cyclicity on $\mathcal{D}_{1\dots r} \otimes \mathcal{B}_{1\dots r}$,
$$\Omega_a(B) = \mathrm{Tr}_{\mathcal{D}_{1\dots r} \mathcal{B}_{1\dots r}}\!\Bigl(\bigl(I_{\mathcal{C}_{1\dots r}\mathcal{A}_{1\dots r}} \otimes B^{1/2}\bigr)\, R_a\, \bigl(I_{\mathcal{C}_{1\dots r}\mathcal{A}_{1\dots r}} \otimes B^{1/2}\bigr)\Bigr).$$
Because $R_a \succeq 0$, the argument inside the partial trace is positive semidefinite; since partial trace is completely positive, $\Omega_a(B) \succeq 0$.

**(2)** Because $A$ and $B$ are Hermitian, $(A \otimes B)^* = A \otimes B = (A \otimes I)(I \otimes B)$, so
$$\langle A \otimes B, R_a \rangle = \mathrm{Tr}\bigl((A \otimes I)(I \otimes B) R_a\bigr) = \mathrm{Tr}_{\mathcal{C}_{1\dots r}\mathcal{A}_{1\dots r}}\!\Bigl(A\, \mathrm{Tr}_{\mathcal{D}_{1\dots r}\mathcal{B}_{1\dots r}}\bigl((I \otimes B) R_a\bigr)\Bigr) = \langle A, \Omega_a(B) \rangle.$$

**(3)** By Definition 1.1(2), there exist $S_k \in \mathrm{Pos}(\mathcal{C}_{1\dots k-1}\mathcal{D}_{1\dots k-1}\mathcal{A}_{1\dots k}\mathcal{B}_{1\dots k})$ ($k = 1, \dots, r$) such that $R = S_r \otimes I_{\mathcal{C}_r \otimes \mathcal{D}_r}$, $\mathrm{Tr}_{\mathcal{A}_k \mathcal{B}_k}(S_k) = S_{k-1} \otimes I_{\mathcal{C}_{k-1}\mathcal{D}_{k-1}}$ ($k = 2, \dots, r$), and $\mathrm{Tr}_{\mathcal{A}_1 \mathcal{B}_1}(S_1) = 1$. By Definition 1.1(1), there exist $B_k \in \mathrm{Pos}(\mathcal{D}_{1\dots k}\mathcal{B}_{1\dots k})$ ($k = 1, \dots, r$; $B_r = B$, $B_0 = 1$) such that $\mathrm{Tr}_{\mathcal{D}_k}(B_k) = B_{k-1} \otimes I_{\mathcal{B}_k}$.

For each $k = 1, \dots, r$, define
$$T_k := \mathrm{Tr}_{\mathcal{D}_{1\dots k-1}\mathcal{B}_{1\dots k}}\!\Bigl(\bigl(I_{\mathcal{C}_{1\dots k-1}\mathcal{A}_{1\dots k}} \otimes B_{k-1} \otimes I_{\mathcal{B}_k}\bigr) S_k\Bigr) \in \mathrm{L}(\mathcal{C}_{1\dots k-1} \otimes \mathcal{A}_{1\dots k}),$$
where for $k = 1$ this reduces to $T_1 = \mathrm{Tr}_{\mathcal{B}_1}(S_1) \in \mathrm{L}(\mathcal{A}_1)$. We verify all requirements of Definition 1.1(2) for $(T_1, \dots, T_r)$:
- *Positivity:* Identically to (1), writing $B_{k-1} = B_{k-1}^{1/2} B_{k-1}^{1/2}$ shows $T_k \in \mathrm{Pos}(\mathcal{C}_{1\dots k-1} \otimes \mathcal{A}_{1\dots k})$.
- *Final-round factorization ($\Omega(B) = T_r \otimes I_{\mathcal{C}_r}$):* Substituting $R = S_r \otimes I_{\mathcal{C}_r} \otimes I_{\mathcal{D}_r}$ and tracing out $\mathcal{D}_r$ first (noting $S_r \otimes I_{\mathcal{C}_r}$ acts trivially on $\mathcal{D}_r$),
  $$\begin{aligned}
  \mathrm{Tr}_{\mathcal{D}_r}\!\bigl((I_{\mathcal{C}_{1\dots r}\mathcal{A}_{1\dots r}} \otimes B_r)(S_r \otimes I_{\mathcal{C}_r} \otimes I_{\mathcal{D}_r})\bigr)
  &= \bigl(I_{\mathcal{C}_{1\dots r-1}\mathcal{A}_{1\dots r}} \otimes \mathrm{Tr}_{\mathcal{D}_r}(B_r)\bigr) S_r \otimes I_{\mathcal{C}_r} \\
  &= \bigl(I_{\mathcal{C}_{1\dots r-1}\mathcal{A}_{1\dots r}} \otimes B_{r-1} \otimes I_{\mathcal{B}_r}\bigr) S_r \otimes I_{\mathcal{C}_r}.
  \end{aligned}$$
  Tracing out the remaining subsystems $\mathcal{D}_{1\dots r-1}\mathcal{B}_{1\dots r}$ leaves $I_{\mathcal{C}_r}$ untouched, giving $\Omega(B) = T_r \otimes I_{\mathcal{C}_r}$.
- *Inductive partial-trace constraint ($\mathrm{Tr}_{\mathcal{A}_k}(T_k) = T_{k-1} \otimes I_{\mathcal{C}_{k-1}}$ for $k = 2, \dots, r$):* Since $I_{\mathcal{C}_{1\dots k-1}\mathcal{A}_{1\dots k}} \otimes B_{k-1} \otimes I_{\mathcal{B}_k}$ acts as the identity on $\mathcal{A}_k \otimes \mathcal{B}_k$, tracing out $\mathcal{A}_k \otimes \mathcal{B}_k$ first commutes past $B_{k-1}$:
  $$\begin{aligned}
  \mathrm{Tr}_{\mathcal{A}_k}(T_k)
  &= \mathrm{Tr}_{\mathcal{D}_{1\dots k-1}\mathcal{B}_{1\dots k-1}}\!\Bigl(\bigl(I_{\mathcal{C}_{1\dots k-1}\mathcal{A}_{1\dots k-1}} \otimes B_{k-1}\bigr)\, \mathrm{Tr}_{\mathcal{A}_k \mathcal{B}_k}(S_k)\Bigr) \\
  &= \mathrm{Tr}_{\mathcal{D}_{1\dots k-1}\mathcal{B}_{1\dots k-1}}\!\Bigl(\bigl(I_{\mathcal{C}_{1\dots k-1}\mathcal{A}_{1\dots k-1}} \otimes B_{k-1}\bigr)(S_{k-1} \otimes I_{\mathcal{C}_{k-1}} \otimes I_{\mathcal{D}_{k-1}})\Bigr).
  \end{aligned}$$
  Now tracing out $\mathcal{D}_{k-1}$ uses $\mathrm{Tr}_{\mathcal{D}_{k-1}}(B_{k-1}) = B_{k-2} \otimes I_{\mathcal{B}_{k-1}}$ (with $B_0 = 1$ when $k = 2$), and $I_{\mathcal{C}_{k-1}}$ factors out, giving
  $$\mathrm{Tr}_{\mathcal{A}_k}(T_k) = \mathrm{Tr}_{\mathcal{D}_{1\dots k-2}\mathcal{B}_{1\dots k-1}}\!\Bigl(\bigl(I_{\mathcal{C}_{1\dots k-2}\mathcal{A}_{1\dots k-1}} \otimes B_{k-2} \otimes I_{\mathcal{B}_{k-1}}\bigr) S_{k-1}\Bigr) \otimes I_{\mathcal{C}_{k-1}} = T_{k-1} \otimes I_{\mathcal{C}_{k-1}}.$$
- *Base normalization ($\mathrm{Tr}_{\mathcal{A}_1}(T_1) = 1$):* $\mathrm{Tr}_{\mathcal{A}_1}(T_1) = \mathrm{Tr}_{\mathcal{A}_1}(\mathrm{Tr}_{\mathcal{B}_1}(S_1)) = \mathrm{Tr}_{\mathcal{A}_1\mathcal{B}_1}(S_1) = 1$.

Thus $\Omega(B) \in \mathbf{coS}_r(\mathcal{A}_{1\dots r}; \mathcal{C}_{1\dots r})$.

**(4)** Up to the canonical subsystem permutation matching copy $i$'s registers $(\mathcal{C}^{(i)}, \mathcal{A}^{(i)}, \mathcal{D}^{(i)}, \mathcal{B}^{(i)})$, we have
$$\Omega^{(m)}_{a_1,\dots,a_m}(B^{\otimes m}) = \mathrm{Tr}_{(\mathcal{D}_{1\dots r}\mathcal{B}_{1\dots r})^{\otimes m}}\!\left(\bigotimes_{i=1}^m (I_{\mathcal{C}_{1\dots r}\mathcal{A}_{1\dots r}} \otimes B) R_{a_i}\right) = \bigotimes_{i=1}^m \mathrm{Tr}_{\mathcal{D}_{1\dots r}\mathcal{B}_{1\dots r}}\!\bigl((I \otimes B) R_{a_i}\bigr) = \bigotimes_{i=1}^m \Omega_{a_i}(B),$$
and summing over $(a_1, \dots, a_m) \in \Sigma^m$ gives $\Omega^{(m)}(B^{\otimes m}) = \bigotimes_{i=1}^m \bigl(\sum_{a_i \in \Sigma} \Omega_{a_i}(B)\bigr) = \Omega(B)^{\otimes m}$. $\blacksquare$

---

### Lemma 2.3 (General Payoff SDP Strong Duality and Co-Strategy Tightening)
Let $H \in \mathrm{Pos}(\mathcal{Y}_{1\dots r} \otimes \mathcal{X}_{1\dots r})$ be any positive semidefinite operator, and let
$$\alpha := \max_{A \in \mathbf{S}_r(\mathcal{X}_{1\dots r}; \mathcal{Y}_{1\dots r})} \langle A, H \rangle \ge 0.$$
Then there exists a valid $r$-round non-measuring co-strategy $Q \in \mathbf{coS}_r(\mathcal{X}_{1\dots r}; \mathcal{Y}_{1\dots r})$ such that
$$0 \preceq H \preceq \alpha \, Q.$$

*Proof.* By Definition 1.1(1), $\alpha$ is the optimal value of the finite-dimensional semidefinite program (**Primal SDP**) over Hermitian variables $A_k \in \mathrm{Herm}(\mathcal{Y}_{1\dots k} \otimes \mathcal{X}_{1\dots k})$ ($k = 1, \dots, r$):
$$\begin{aligned}
\alpha = \sup \quad & \langle A_r, H \rangle \\
\text{subject to} \quad & \mathrm{Tr}_{\mathcal{Y}_1}(A_1) = I_{\mathcal{X}_1}, \\
& \mathrm{Tr}_{\mathcal{Y}_k}(A_k) - A_{k-1} \otimes I_{\mathcal{X}_k} = 0 \qquad (k = 2, \dots, r), \\
& A_k \succeq 0 \qquad (k = 1, \dots, r).
\end{aligned}$$
Introducing Hermitian Lagrange multipliers $Y_k \in \mathrm{Herm}(\mathcal{Y}_{1\dots k-1} \otimes \mathcal{X}_{1\dots k})$ ($k = 1, \dots, r$, with $\mathcal{Y}_{1\dots 0} = \mathbb{C}$), the Lagrangian is
$$\begin{aligned}
\mathcal{L}(A_1, \dots, A_r; Y_1, \dots, Y_r)
&= \langle A_r, H \rangle + \langle Y_1, I_{\mathcal{X}_1} - \mathrm{Tr}_{\mathcal{Y}_1}(A_1) \rangle + \sum_{k=2}^r \bigl\langle Y_k,\, A_{k-1} \otimes I_{\mathcal{X}_k} - \mathrm{Tr}_{\mathcal{Y}_k}(A_k) \bigr\rangle \\
&= \mathrm{Tr}(Y_1) + \langle A_r,\, H - Y_r \otimes I_{\mathcal{Y}_r} \rangle + \sum_{k=1}^{r-1} \bigl\langle A_k,\, \mathrm{Tr}_{\mathcal{X}_{k+1}}(Y_{k+1}) - Y_k \otimes I_{\mathcal{Y}_k} \bigr\rangle,
\end{aligned}$$
using $\langle Y_k, \mathrm{Tr}_{\mathcal{Y}_k}(A_k) \rangle = \langle Y_k \otimes I_{\mathcal{Y}_k}, A_k \rangle$ and $\langle Y_{k+1}, A_k \otimes I_{\mathcal{X}_{k+1}} \rangle = \langle \mathrm{Tr}_{\mathcal{X}_{k+1}}(Y_{k+1}), A_k \rangle$. Taking $\sup_{A_1, \dots, A_r \succeq 0} \mathcal{L}$ gives the **Dual SDP**:
$$\begin{aligned}
\beta := \inf \quad & \mathrm{Tr}(Y_1) \\
\text{subject to} \quad & Y_r \otimes I_{\mathcal{Y}_r} \succeq H, \\
& Y_k \otimes I_{\mathcal{Y}_k} \succeq \mathrm{Tr}_{\mathcal{X}_{k+1}}(Y_{k+1}) \qquad (k = 1, \dots, r-1), \\
& Y_k \in \mathrm{Herm}(\mathcal{Y}_{1\dots k-1} \otimes \mathcal{X}_{1\dots k}) \qquad (k = 1, \dots, r).
\end{aligned}$$

**Step 1 (Strict primal and dual feasibility — Slater's condition).**
- *Strict primal feasibility:* Define $A_k^\circ := d_{\mathcal{Y}_{1\dots k}}^{-1} I_{\mathcal{Y}_{1\dots k}} \otimes I_{\mathcal{X}_{1\dots k}}$ for $k = 1, \dots, r$. Then every $A_k^\circ \succ 0$ (all eigenvalues equal $d_{\mathcal{Y}_{1\dots k}}^{-1} > 0$), $\mathrm{Tr}_{\mathcal{Y}_1}(A_1^\circ) = I_{\mathcal{X}_1}$, and for $k = 2, \dots, r$,
  $$\mathrm{Tr}_{\mathcal{Y}_k}(A_k^\circ) = d_{\mathcal{Y}_{1\dots k-1}}^{-1} I_{\mathcal{Y}_{1\dots k-1}} \otimes \frac{\mathrm{Tr}(I_{\mathcal{Y}_k})}{d_{\mathcal{Y}_k}} \otimes I_{\mathcal{X}_{1\dots k-1}} \otimes I_{\mathcal{X}_k} = A_{k-1}^\circ \otimes I_{\mathcal{X}_k}.$$
  Moreover, as shown in Proposition 1.4, the primal feasible region is compact, so $\alpha$ is finite and attained.
- *Strict dual feasibility:* Set $c_r := \|H\|_\infty + 1 > 0$, and recursively for $k = r-1, \dots, 1$, set $c_k := d_{\mathcal{X}_{k+1}} c_{k+1} + 1 > 0$. Define $Y_k^\circ := c_k I_{\mathcal{Y}_{1\dots k-1} \otimes \mathcal{X}_{1\dots k}}$. Then $Y_r^\circ \otimes I_{\mathcal{Y}_r} = (\|H\|_\infty + 1) I \succ H$, and for every $k = 1, \dots, r-1$,
  $$Y_k^\circ \otimes I_{\mathcal{Y}_k} - \mathrm{Tr}_{\mathcal{X}_{k+1}}(Y_{k+1}^\circ) = (c_k - d_{\mathcal{X}_{k+1}} c_{k+1}) I_{\mathcal{Y}_{1\dots k} \otimes \mathcal{X}_{1\dots k}} = I_{\mathcal{Y}_{1\dots k} \otimes \mathcal{X}_{1\dots k}} \succ 0.$$

By Slater's theorem for finite-dimensional semidefinite programming (e.g., Watrous, *Theory of Quantum Information*, Theorem 1.18), strong duality holds and the dual infimum is attained: there exists a dual feasible tuple $(Y_1^*, \dots, Y_r^*)$ with $\mathrm{Tr}(Y_1^*) = \beta = \alpha$.

**Step 2 (Automatic positivity and tightening to exact co-strategy equalities).**
Since $Y_r^* \otimes I_{\mathcal{Y}_r} \succeq H \succeq 0$, we have $Y_r^* \succeq 0$ (as $Y_r^*$ and $Y_r^* \otimes I_{\mathcal{Y}_r}$ have the same spectrum). By downward induction for $k = r-1, \dots, 1$, $Y_{k+1}^* \succeq 0 \implies \mathrm{Tr}_{\mathcal{X}_{k+1}}(Y_{k+1}^*) \succeq 0 \implies Y_k^* \otimes I_{\mathcal{Y}_k} \succeq 0 \implies Y_k^* \succeq 0$.

Now define $\widetilde{Y}_1 := Y_1^* \succeq 0$, and inductively for $k = 2, \dots, r$,
$$\widetilde{Y}_k := Y_k^* + \bigl(\widetilde{Y}_{k-1} \otimes I_{\mathcal{Y}_{k-1}} - \mathrm{Tr}_{\mathcal{X}_k}(Y_k^*)\bigr) \otimes \frac{I_{\mathcal{X}_k}}{d_{\mathcal{X}_k}}.$$
We claim by upward induction on $k = 1, \dots, r$ that $\widetilde{Y}_k \succeq Y_k^* \succeq 0$ and (for $k \ge 2$) $\mathrm{Tr}_{\mathcal{X}_k}(\widetilde{Y}_k) = \widetilde{Y}_{k-1} \otimes I_{\mathcal{Y}_{k-1}}$:
- For $k = 1$, $\widetilde{Y}_1 = Y_1^* \succeq 0$.
- Assuming $\widetilde{Y}_{k-1} \succeq Y_{k-1}^*$, the correction operator decomposes as
  $$\widetilde{Y}_{k-1} \otimes I_{\mathcal{Y}_{k-1}} - \mathrm{Tr}_{\mathcal{X}_k}(Y_k^*) = \underbrace{(\widetilde{Y}_{k-1} - Y_{k-1}^*)}_{\succeq 0} \otimes I_{\mathcal{Y}_{k-1}} + \underbrace{\bigl(Y_{k-1}^* \otimes I_{\mathcal{Y}_{k-1}} - \mathrm{Tr}_{\mathcal{X}_k}(Y_k^*)\bigr)}_{\succeq 0 \text{ (dual feasibility)}} \succeq 0.$$
  Tensoring with $d_{\mathcal{X}_k}^{-1} I_{\mathcal{X}_k} \succeq 0$ preserves positive semidefiniteness, so $\widetilde{Y}_k \succeq Y_k^* \succeq 0$. Taking $\mathrm{Tr}_{\mathcal{X}_k}$ gives
  $$\mathrm{Tr}_{\mathcal{X}_k}(\widetilde{Y}_k) = \mathrm{Tr}_{\mathcal{X}_k}(Y_k^*) + \bigl(\widetilde{Y}_{k-1} \otimes I_{\mathcal{Y}_{k-1}} - \mathrm{Tr}_{\mathcal{X}_k}(Y_k^*)\bigr)\cdot \frac{\mathrm{Tr}(I_{\mathcal{X}_k})}{d_{\mathcal{X}_k}} = \widetilde{Y}_{k-1} \otimes I_{\mathcal{Y}_{k-1}}.$$
At $k = r$, we have $\widetilde{Y}_r \otimes I_{\mathcal{Y}_r} \succeq Y_r^* \otimes I_{\mathcal{Y}_r} \succeq H$, and $\mathrm{Tr}(\widetilde{Y}_1) = \mathrm{Tr}(Y_1^*) = \alpha$.

**Step 3 (Normalization to $Q \in \mathbf{coS}_r$).**
- If $\alpha > 0$: set $R_k := \alpha^{-1} \widetilde{Y}_k \succeq 0$ ($k = 1, \dots, r$) and $Q := R_r \otimes I_{\mathcal{Y}_r}$. Then $\mathrm{Tr}_{\mathcal{X}_1}(R_1) = 1$ and $\mathrm{Tr}_{\mathcal{X}_k}(R_k) = R_{k-1} \otimes I_{\mathcal{Y}_{k-1}}$ ($k = 2, \dots, r$), so $Q \in \mathbf{coS}_r(\mathcal{X}_{1\dots r}; \mathcal{Y}_{1\dots r})$ and $0 \preceq H \preceq \widetilde{Y}_r \otimes I_{\mathcal{Y}_r} = \alpha Q$.
- If $\alpha = 0$: then $\widetilde{Y}_1 \succeq 0$ and $\mathrm{Tr}(\widetilde{Y}_1) = 0 \implies \widetilde{Y}_1 = 0$. By upward induction, $\mathrm{Tr}_{\mathcal{X}_k}(\widetilde{Y}_k) = \widetilde{Y}_{k-1} \otimes I_{\mathcal{Y}_{k-1}} = 0$ together with $\widetilde{Y}_k \succeq 0$ forces $\mathrm{Tr}(\widetilde{Y}_k) = 0 \implies \widetilde{Y}_k = 0$ for all $k$, so $0 \preceq H \preceq \widetilde{Y}_r \otimes I_{\mathcal{Y}_r} = 0 \implies H = 0$. Hence $0 \preceq H \preceq 0 \cdot Q$ holds for *any* $Q \in \mathbf{coS}_r$ (for example, the uniform product co-strategy $R_k := d_{\mathcal{X}_{1\dots k}}^{-1} I_{\mathcal{Y}_{1\dots k-1} \otimes \mathcal{X}_{1\dots k}}$, $Q := R_r \otimes I_{\mathcal{Y}_r}$). $\blacksquare$

---

### Lemma 2.4 (Loewner Tensor Monotonicity and Tensor Closure of Co-Strategies)
1. *(Loewner tensor monotonicity)* Let $C_i, D_i \in \mathrm{Pos}(\mathcal{K}_i)$ satisfy $0 \preceq C_i \preceq D_i$ for $i = 1, \dots, m$. Then
   $$0 \preceq \bigotimes_{i=1}^m C_i \preceq \bigotimes_{i=1}^m D_i.$$
2. *(Tensor closure of $\mathbf{coS}_r$)* If $Q^{(1)}, \dots, Q^{(m)} \in \mathbf{coS}_r(\mathcal{X}_{1\dots r}; \mathcal{Y}_{1\dots r})$, then (under the canonical subsystem permutation grouping round-$k$ spaces as $\mathcal{X}_k^{\otimes m}$ and $\mathcal{Y}_k^{\otimes m}$)
   $$\widetilde{Q} := \bigotimes_{i=1}^m Q^{(i)} \in \mathbf{coS}_r\bigl(\mathcal{X}_{1\dots r}^{\otimes m};\, \mathcal{Y}_{1\dots r}^{\otimes m}\bigr).$$

*Proof.*
**(1)** By telescoping,
$$\bigotimes_{i=1}^m D_i - \bigotimes_{i=1}^m C_i = \sum_{j=1}^m C_1 \otimes \cdots \otimes C_{j-1} \otimes (D_j - C_j) \otimes D_{j+1} \otimes \cdots \otimes D_m.$$
Every factor in every summand is positive semidefinite ($C_i \succeq 0$, $D_j - C_j \succeq 0$, $D_i \succeq 0$). Since the tensor product of positive semidefinite operators is positive semidefinite (by spectral decomposition) and $\mathrm{Pos}$ is closed under addition, $\bigotimes_{i=1}^m D_i - \bigotimes_{i=1}^m C_i \succeq 0$.

**(2)** For each $i \in \{1, \dots, m\}$, let $(R_1^{(i)}, \dots, R_r^{(i)})$ witness $Q^{(i)} \in \mathbf{coS}_r(\mathcal{X}_{1\dots r}; \mathcal{Y}_{1\dots r})$. Define $\widetilde{R}_k := \bigotimes_{i=1}^m R_k^{(i)} \in \mathrm{Pos}(\mathcal{Y}_{1\dots k-1}^{\otimes m} \otimes \mathcal{X}_{1\dots k}^{\otimes m})$ for $k = 1, \dots, r$. Then:
- $\widetilde{Q} = \bigotimes_{i=1}^m \bigl(R_r^{(i)} \otimes I_{\mathcal{Y}_r^{(i)}}\bigr) \cong \widetilde{R}_r \otimes I_{\mathcal{Y}_r^{\otimes m}}$;
- For every $k = 2, \dots, r$,
  $$\mathrm{Tr}_{\mathcal{X}_k^{\otimes m}}(\widetilde{R}_k) = \bigotimes_{i=1}^m \mathrm{Tr}_{\mathcal{X}_k^{(i)}}(R_k^{(i)}) = \bigotimes_{i=1}^m \bigl(R_{k-1}^{(i)} \otimes I_{\mathcal{Y}_{k-1}^{(i)}}\bigr) \cong \widetilde{R}_{k-1} \otimes I_{\mathcal{Y}_{k-1}^{\otimes m}};$$
- For $k = 1$, $\mathrm{Tr}_{\mathcal{X}_1^{\otimes m}}(\widetilde{R}_1) = \prod_{i=1}^m \mathrm{Tr}_{\mathcal{X}_1^{(i)}}(R_1^{(i)}) = 1^m = 1$.

Thus $\widetilde{Q} \in \mathbf{coS}_r(\mathcal{X}_{1\dots r}^{\otimes m}; \mathcal{Y}_{1\dots r}^{\otimes m})$. $\blacksquare$

---

## 3. Direct Subset-Product Bound and Two-Sided Sharp Concentration

### Theorem 3.1 (Two-Sided Subset-Product Bound for Arbitrary $[0,1]$-Payoff Zero-Sum Quantum Games)
Let $V = (\{R_a\}_{a \in \Sigma}, u)$ be an arbitrary $r$-round zero-sum quantum refereed game with finite outcome alphabet $\Sigma$ and payoff function $u : \Sigma \to [0, 1]$. Let $m \ge 1$, and consider the $m$-fold parallel repetition $R^{(m)}_{a_1, \dots, a_m} = \bigotimes_{i=1}^m R_{a_i}$ with copy payoffs $U_i := u(a_i) \in [0, 1]$ ($i = 1, \dots, m$).
1. *(Upper side / soundness)* Suppose $B^* \in \mathbf{B}$ is a single-copy no-prover strategy guaranteeing $\max_{A \in \mathbf{A}} \langle A \otimes B^*, R_u \rangle \le s \in [0, 1]$. Then when Bob plays the product strategy $(B^*)^{\otimes m} \in \mathbf{B}^{(m)}$, for **every** (arbitrarily entangled) $r$-round yes-prover strategy $A' \in \mathbf{A}^{(m)} := \mathbf{S}_r(\mathcal{A}_{1\dots r}^{\otimes m}; \mathcal{C}_{1\dots r}^{\otimes m})$ and **every** subset $S \subseteq \{1, \dots, m\}$,
   $$\mathbb{E}_{A',\, (B^*)^{\otimes m}}\!\left[\prod_{i \in S} U_i\right] \le s^{|S|}.$$
2. *(Lower side / completeness)* Symmetrically, suppose $A^* \in \mathbf{A}$ is a single-copy yes-prover strategy guaranteeing $\min_{B \in \mathbf{B}} \langle A^* \otimes B, R_u \rangle \ge 1 - c$ (equivalently $\max_{B \in \mathbf{B}} \langle A^* \otimes B, R_{1-u} \rangle \le c \in [0, 1]$). Then when Alice plays the product strategy $(A^*)^{\otimes m} \in \mathbf{A}^{(m)}$, for **every** (arbitrarily entangled) $r$-round no-prover strategy $B' \in \mathbf{B}^{(m)}$ and **every** subset $S \subseteq \{1, \dots, m\}$, setting $W_i := 1 - U_i \in [0, 1]$,
   $$\mathbb{E}_{(A^*)^{\otimes m},\, B'}\!\left[\prod_{i \in S} W_i\right] \le c^{|S|}.$$

*Proof.*
**(1)** By Lemma 2.2(1)–(3), hard-wiring $B^*$ into $\{R_a\}_{a \in \Sigma}$ produces a valid $r$-round measuring co-strategy $\{\Omega_a(B^*)\}_{a \in \Sigma}$ with non-measuring sum $\Omega(B^*) \in \mathbf{coS}_r(\mathcal{A}_{1\dots r}; \mathcal{C}_{1\dots r})$. Define the hard-wired payoff operator
$$\Omega_u(B^*) := \sum_{a \in \Sigma} u(a)\, \Omega_a(B^*) \in \mathrm{Pos}(\mathcal{C}_{1\dots r} \otimes \mathcal{A}_{1\dots r}),$$
which is positive semidefinite because $u(a) \ge 0$ and $\Omega_a(B^*) \succeq 0$. By Lemma 2.2(2) and the hypothesis on $B^*$,
$$\alpha := \max_{A \in \mathbf{A}} \langle A, \Omega_u(B^*) \rangle = \max_{A \in \mathbf{A}} \langle A \otimes B^*, R_u \rangle \le s.$$
By Lemma 2.3 applied to $H = \Omega_u(B^*)$, there exists $Q \in \mathbf{coS}_r(\mathcal{A}_{1\dots r}; \mathcal{C}_{1\dots r})$ such that
$$0 \preceq \Omega_u(B^*) \preceq \alpha\, Q \preceq s\, Q.$$

Now fix any subset $S \subseteq \{1, \dots, m\}$ and any entangled strategy $A' \in \mathbf{A}^{(m)}$. Using Lemma 2.2(2) and Lemma 2.2(4) on the $m$-fold parallel game,
$$\begin{aligned}
\mathbb{E}_{A', (B^*)^{\otimes m}}\!\left[\prod_{i \in S} U_i\right]
&= \sum_{(a_1, \dots, a_m) \in \Sigma^m} \left(\prod_{i \in S} u(a_i)\right) \left\langle A' \otimes (B^*)^{\otimes m},\, \bigotimes_{i=1}^m R_{a_i} \right\rangle \\
&= \sum_{(a_1, \dots, a_m) \in \Sigma^m} \left(\prod_{i \in S} u(a_i)\right) \left\langle A',\, \bigotimes_{i=1}^m \Omega_{a_i}(B^*) \right\rangle
= \left\langle A',\, \bigotimes_{i=1}^m C_i \right\rangle,
\end{aligned}$$
where $C_i := \Omega_u(B^*)$ for $i \in S$ and $C_i := \sum_{a \in \Sigma} \Omega_a(B^*) = \Omega(B^*)$ for $i \notin S$. Define $D_i := s\, Q$ for $i \in S$ and $D_i := \Omega(B^*)$ for $i \notin S$. Then $0 \preceq C_i \preceq D_i$ for every $i = 1, \dots, m$. By Lemma 2.4(1) (Loewner tensor monotonicity),
$$\bigotimes_{i=1}^m C_i \preceq \bigotimes_{i=1}^m D_i = s^{|S|} \, \widetilde{Q}_S, \qquad \text{where } \widetilde{Q}_S := \bigotimes_{i \in S} Q \otimes \bigotimes_{j \notin S} \Omega(B^*).$$
Since both $Q$ and $\Omega(B^*)$ lie in $\mathbf{coS}_r(\mathcal{A}_{1\dots r}; \mathcal{C}_{1\dots r})$, Lemma 2.4(2) implies $\widetilde{Q}_S \in \mathbf{coS}_r(\mathcal{A}_{1\dots r}^{\otimes m}; \mathcal{C}_{1\dots r}^{\otimes m})$. Because $A' \succeq 0$ and $\langle A', \widetilde{Q}_S \rangle = 1$ by Lemma 2.1,
$$\mathbb{E}_{A', (B^*)^{\otimes m}}\!\left[\prod_{i \in S} U_i\right] = \left\langle A',\, \bigotimes_{i=1}^m C_i \right\rangle \le s^{|S|} \langle A', \widetilde{Q}_S \rangle = s^{|S|}.$$
(For $S = \emptyset$, the empty product is $1 = s^0$.)

**(2)** Apply part (1) with the roles of Alice and Bob exchanged and with the complementary payoff function $\bar{u}(a) := 1 - u(a) \in [0, 1]$. For every $B \in \mathbf{B}$, Lemma 2.1 gives $\langle A^* \otimes B, R \rangle = 1$, so $\langle A^* \otimes B, R_{\bar{u}} \rangle = 1 - \langle A^* \otimes B, R_u \rangle \le c$. Hard-wiring $A^*$ into $\{R_a\}$ yields Bob's measuring co-strategy $\{\Upsilon_a(A^*)\}_{a \in \Sigma}$ with $\Upsilon_{\bar{u}}(A^*) \preceq c P$ for some $P \in \mathbf{coS}_r(\mathcal{B}_{1\dots r}; \mathcal{D}_{1\dots r})$, and the identical chain of inequalities yields $\mathbb{E}_{(A^*)^{\otimes m}, B'}[\prod_{i \in S} W_i] \le c^{|S|}$. $\blacksquare$

---

### Lemma 3.2 (Generalized Chernoff–KL Bound for $[0,1]$-Valued Random Variables)
Let $U_1, \dots, U_m$ be $[0, 1]$-valued random variables on a finite probability space (or any probability space) satisfying the subset-product condition
$$\mathbb{E}\!\left[\prod_{i \in S} U_i\right] \le p^{|S|} \qquad \text{for all } S \subseteq \{1, \dots, m\},$$
for some $p \in [0, 1]$. Let $D(\theta \| p) := \theta \ln\frac{\theta}{p} + (1 - \theta)\ln\frac{1 - \theta}{1 - p}$ denote the binary relative entropy (in nats), with the standard continuous conventions $0 \ln(0/q) = 0$ for all $q \in [0, 1]$, $\theta \ln(\theta/0) = +\infty$ for $\theta > 0$, and $e^{-\infty} = 0$. Then for every $\theta \in [p, 1]$,
$$\Pr\!\left[\frac{1}{m}\sum_{i=1}^m U_i \ge \theta\right] \le \exp\bigl(-m\, D(\theta \| p)\bigr) \le \exp\bigl(-2m(\theta - p)^2\bigr).$$

*Proof.* (This extends Panconesi–Srinivasan 1997 / Impagliazzo–Kabanets 2010 from $\{0, 1\}$-valued to $[0, 1]$-valued variables.)

**Step 1 (Moment generating function bound).** Fix any $\lambda \ge 0$. The function $\phi(x) := e^{\lambda x}$ satisfies $\phi''(x) = \lambda^2 e^{\lambda x} \ge 0$, so $\phi$ is convex on $[0, 1]$. Writing any $x \in [0, 1]$ as $x = (1 - x)\cdot 0 + x \cdot 1$, convexity yields
$$e^{\lambda x} \le (1 - x)\, e^0 + x\, e^\lambda = 1 + (e^\lambda - 1) x \qquad \text{for all } x \in [0, 1].$$
Since $0 < e^{\lambda U_i} \le 1 + (e^\lambda - 1) U_i$ for every $i \in \{1, \dots, m\}$, multiplying these $m$ positive inequalities gives
$$\exp\!\left(\lambda \sum_{i=1}^m U_i\right) = \prod_{i=1}^m e^{\lambda U_i} \le \prod_{i=1}^m \bigl(1 + (e^\lambda - 1) U_i\bigr) = \sum_{S \subseteq \{1, \dots, m\}} (e^\lambda - 1)^{|S|} \prod_{i \in S} U_i.$$
Because $e^\lambda - 1 \ge 0$, taking expectations and substituting $\mathbb{E}[\prod_{i \in S} U_i] \le p^{|S|}$ yields
$$\mathbb{E}\!\left[\exp\!\left(\lambda \sum_{i=1}^m U_i\right)\right] \le \sum_{S \subseteq \{1, \dots, m\}} \bigl((e^\lambda - 1) p\bigr)^{|S|} = \bigl(1 + (e^\lambda - 1)p\bigr)^m = (1 - p + p e^\lambda)^m.$$

**Step 2 (KL-divergence tail bound across all cases of $0 \le p \le \theta \le 1$).**
- *Case $\theta = p$:* $D(p \| p) = 0$ and $\exp(0) = 1$, which holds trivially.
- *Case $p = 0 < \theta \le 1$:* Taking $S = \{i\}$ gives $\mathbb{E}[U_i] \le 0$. Since $U_i \ge 0$, we have $U_i = 0$ almost surely for all $i = 1, \dots, m$, so $\sum_{i=1}^m U_i = 0$ almost surely and $\Pr[\frac{1}{m}\sum_{i=1}^m U_i \ge \theta] = 0 = \exp(-m D(\theta \| 0))$.
- *Case $0 < p < \theta = 1$:* Because $U_i \in [0, 1]$, we have $\frac{1}{m}\sum_{i=1}^m U_i \ge 1 \iff U_i = 1\;\forall i \iff \prod_{i=1}^m U_i = 1$. Since $\prod_{i=1}^m U_i \in [0, 1]$, Markov's inequality gives
  $$\Pr\!\left[\frac{1}{m}\sum_{i=1}^m U_i \ge 1\right] = \Pr\!\left[\prod_{i=1}^m U_i \ge 1\right] \le \mathbb{E}\!\left[\prod_{i=1}^m U_i\right] \le p^m = \exp\bigl(-m \ln(1/p)\bigr) = \exp\bigl(-m D(1 \| p)\bigr).$$
- *Case $0 < p < \theta < 1$:* Set $\lambda := \ln\frac{\theta(1 - p)}{p(1 - \theta)}$. Because $\theta(1 - p) - p(1 - \theta) = \theta - p > 0$, we have $\lambda > 0$, and $1 - p + p e^\lambda = 1 - p + \frac{\theta(1 - p)}{1 - \theta} = \frac{1 - p}{1 - \theta}$. By Markov's inequality and Step 1,
  $$\begin{aligned}
  \Pr\!\left[\frac{1}{m}\sum_{i=1}^m U_i \ge \theta\right]
  &= \Pr\!\left[\exp\!\left(\lambda \sum_{i=1}^m U_i\right) \ge e^{\lambda \theta m}\right]
  \le e^{-\lambda \theta m} (1 - p + p e^\lambda)^m \\
  &= \left[\left(\frac{p}{\theta}\right)^\theta \left(\frac{1 - p}{1 - \theta}\right)^{1 - \theta}\right]^m
  = \exp\bigl(-m\, D(\theta \| p)\bigr).
  \end{aligned}$$

**Step 3 (Binary Pinsker inequality $D(\theta \| p) \ge 2(\theta - p)^2$ for all $p, \theta \in [0, 1]$).**
If $p \in \{0, 1\}$, then $D(\theta \| p) = 0$ when $\theta = p$ and $D(\theta \| p) = +\infty > 2(\theta - p)^2$ when $\theta \neq p$. If $p \in (0, 1)$, consider $f(\theta) := D(\theta \| p) - 2(\theta - p)^2$, which is continuous on $[0, 1]$ and twice continuously differentiable on $(0, 1)$. Direct differentiation yields
$$f'(\theta) = \ln\frac{\theta}{p} - \ln\frac{1 - \theta}{1 - p} - 4(\theta - p), \qquad f''(\theta) = \frac{1}{\theta} + \frac{1}{1 - \theta} - 4 = \frac{(1 - 2\theta)^2}{\theta(1 - \theta)} \ge 0 \quad \forall \theta \in (0, 1).$$
Since $f(p) = f'(p) = 0$ and $f''(\theta) \ge 0$ on $(0, 1)$, we have $f'(\theta) \le 0$ for $\theta \in (0, p)$ and $f'(\theta) \ge 0$ for $\theta \in (p, 1)$, hence $f(\theta) \ge f(p) = 0$ for all $\theta \in (0, 1)$, and by continuity for all $\theta \in [0, 1]$. Thus $\exp(-m D(\theta \| p)) \le \exp(-2m(\theta - p)^2)$. $\blacksquare$

---

### Theorem 3.3 (Two-Sided Exponential Concentration for Parallel Zero-Sum Quantum Games)
Let $V = (\{R_a\}_{a \in \Sigma}, u)$ be an arbitrary $r$-round zero-sum quantum refereed game with payoff $u : \Sigma \to [0, 1]$ and minimax value $v = \omega(V) \in [0, 1]$, attained by optimal single-copy strategies $A^* \in \mathbf{A}$ and $B^* \in \mathbf{B}$. In the $m$-fold parallel game ($m \ge 1$) with copy payoffs $U_1, \dots, U_m \in [0, 1]$:
1. For every entangled yes-prover strategy $A' \in \mathbf{A}^{(m)}$ and every $\theta \in [v, 1]$,
   $$\Pr_{A',\, (B^*)^{\otimes m}}\!\left[\frac{1}{m}\sum_{i=1}^m U_i \ge \theta\right] \le \exp\bigl(-m\, D(\theta \| v)\bigr) \le \exp\bigl(-2m(\theta - v)^2\bigr).$$
2. For every entangled no-prover strategy $B' \in \mathbf{B}^{(m)}$ and every $\theta \in [0, v]$,
   $$\Pr_{(A^*)^{\otimes m},\, B'}\!\left[\frac{1}{m}\sum_{i=1}^m U_i \le \theta\right] \le \exp\bigl(-m\, D(\theta \| v)\bigr) \le \exp\bigl(-2m(v - \theta)^2\bigr).$$

*Proof.* Part (1) is immediate from Theorem 3.1(1) (with $s = v$) and Lemma 3.2. For part (2), observe that $\frac{1}{m}\sum_{i=1}^m U_i \le \theta \iff \frac{1}{m}\sum_{i=1}^m W_i \ge 1 - \theta$ where $W_i = 1 - U_i \in [0, 1]$ and $1 - \theta \in [1 - v, 1]$. Applying Theorem 3.1(2) (with $c = 1 - v$) and Lemma 3.2 yields
$$\Pr_{(A^*)^{\otimes m},\, B'}\!\left[\frac{1}{m}\sum_{i=1}^m U_i \le \theta\right] \le \exp\bigl(-m\, D(1 - \theta \| 1 - v)\bigr) = \exp\bigl(-m\, D(\theta \| v)\bigr) \le \exp\bigl(-2m(v - \theta)^2\bigr),$$
using the symmetry identity $D(1 - \theta \| 1 - v) = D(\theta \| v)$ (which holds across all $[0, 1]^2$, including the boundary conventions). $\blacksquare$

---

### Corollary 3.4 (Sharp Threshold for the Minimax Value of Binary Threshold Games)
Let $V = (\{R_0, R_1\})$ be any $r$-round $\{0, 1\}$-valued quantum refereed game with minimax value $v = \omega(V) \in [0, 1]$. For any $m \ge 1$ and integer threshold $t \in \{1, \dots, m\}$, let $V^{(m)}_t$ denote the $m$-fold parallel game in which the referee accepts if and only if at least $t$ of the $m$ parallel copies accept. Then its minimax value $\omega(V^{(m)}_t)$ satisfies:
1. If $\frac{t}{m} \ge v$, then
   $$\omega(V^{(m)}_t) \le \exp\!\left(-m\, D\!\left(\frac{t}{m} \,\Big\|\, v\right)\right) \le \exp\!\left(-2m\left(\frac{t}{m} - v\right)^2\right).$$
2. If $\frac{t - 1}{m} \le v$, then
   $$\omega(V^{(m)}_t) \ge 1 - \exp\!\left(-m\, D\!\left(\frac{t - 1}{m} \,\Big\|\, v\right)\right) \ge 1 - \exp\!\left(-2m\left(v - \frac{t - 1}{m}\right)^2\right).$$

*Proof.* For (1), Bob's product strategy $(B^*)^{\otimes m} \in \mathbf{B}^{(m)}$ bounds the minimax value from above:
$$\omega(V^{(m)}_t) = \min_{B' \in \mathbf{B}^{(m)}} \max_{A' \in \mathbf{A}^{(m)}} \Pr_{A', B'}\!\left[\sum_{i=1}^m X_i \ge t\right] \le \max_{A' \in \mathbf{A}^{(m)}} \Pr_{A', (B^*)^{\otimes m}}\!\left[\frac{1}{m}\sum_{i=1}^m X_i \ge \frac{t}{m}\right] \le \exp\!\left(-m D\!\left(\frac{t}{m} \,\Big\|\, v\right)\right)$$
by Theorem 3.3(1). For (2), since $\sum_{i=1}^m X_i$ is integer-valued, $\sum_{i=1}^m X_i < t \iff \frac{1}{m}\sum_{i=1}^m X_i \le \frac{t - 1}{m}$. Alice's product strategy $(A^*)^{\otimes m} \in \mathbf{A}^{(m)}$ gives
$$1 - \omega(V^{(m)}_t) \le \max_{B' \in \mathbf{B}^{(m)}} \Pr_{(A^*)^{\otimes m}, B'}\!\left[\frac{1}{m}\sum_{i=1}^m X_i \le \frac{t - 1}{m}\right] \le \exp\!\left(-m D\!\left(\frac{t - 1}{m} \,\Big\|\, v\right)\right)$$
by Theorem 3.3(2). $\blacksquare$

---

## 4. Turn-Preserving Error Reduction for All Quantum Refereed Games

We now specialize to the uniform quantum circuit complexity model of Gutoski and Watrous (`arXiv:cs/0412102v1`, §2) and Gutoski and Wu (`arXiv:1011.2787v3`, §1.2).

### 4.1 Complexity-Class Setup

Let $\Pi$ denote any polynomial-time uniform **turn and communication schedule** specifying, for each input length $n \in \mathbb{N}$, the number of rounds $r(n) \le \mathrm{poly}(n)$ and, at each round $k \in \{1, \dots, r(n)\}$, which of the four message channels $(\mathcal{A}_k, \mathcal{B}_k, \mathcal{C}_k, \mathcal{D}_k)$ are active (i.e., carry polynomial-size quantum registers vs. being inactive $\mathbb{C}$). A promise problem $L = (L_{\mathrm{yes}}, L_{\mathrm{no}})$ belongs to $\mathsf{QRG}_\Pi(c, s)$ (using the error-probability convention of `cs/0412102`: completeness error $c : \mathbb{N} \to [0, 1]$ and soundness error $s : \mathbb{N} \to [0, 1]$) if there exists a polynomial-time uniform family of quantum referee circuits $V = \{V(x)\}_{x \in \{0,1\}^*}$ obeying schedule $\Pi$ (composed of gates from a fixed finite universal quantum gate set, terminating by measuring a designated single output qubit in the computational basis) such that:
1. *(Completeness)* For every $x \in L_{\mathrm{yes}}$, there exists a yes-prover strategy $Y^*$ such that against every no-prover strategy $N$, $V(x)$ accepts with probability at least $1 - c(|x|)$ (equivalently, rejects with probability at most $c(|x|)$).
2. *(Soundness)* For every $x \in L_{\mathrm{no}}$, there exists a no-prover strategy $N^*$ such that against every yes-prover strategy $Y$, $V(x)$ rejects with probability at least $1 - s(|x|)$ (equivalently, accepts with probability at most $s(|x|)$).

*(In the acceptance-probability convention $(\alpha, \beta)$ of `1011.2787` / `2002.01509`, $\alpha = 1 - c$, $\beta = s$, and the completeness–soundness gap is $\alpha - \beta = 1 - c - s$.)*

### Theorem 4.1 (Turn-Preserving Parallel Error Reduction for All Quantum Refereed Games)
Let $\Pi$ be any polynomial-time uniform turn and communication schedule with $r(n) \le \mathrm{poly}(n)$ turns. Let $c, s : \mathbb{N} \to [0, 1]$ be error functions for which there exist a polynomial-time computable rational threshold function $\tau : \mathbb{N} \to \mathbb{Q} \cap (0, 1)$ and a polynomially bounded, polynomial-time computable function $q : \mathbb{N} \to \mathbb{N}_+$ (matching `cs/0412102` §2 L198–200; if $q$ is merely polynomially bounded, replacing $q$ by any explicit polynomial upper bound $\bar{q}(n) \ge q(n)$ preserves $(\star)$) such that for all $n \in \mathbb{N}$,
$$s(n) + \frac{1}{q(n)} \le \tau(n) \le 1 - c(n) - \frac{1}{q(n)}. \tag{$\star$}$$
*(In particular, $(\star)$ holds with $\tau(n) = \frac{1 - c(n) + s(n)}{2}$ and $q(n) = 2 q_0(n)$ whenever $c, s$ are polynomial-time computable rationals with $1 - c(n) - s(n) \ge 1/q_0(n)$, and holds with constant $\tau(n) \equiv 1/2$—exact **majority vote**—whenever $c(n), s(n) \le \frac{1}{2} - \frac{1}{q(n)}$.)*

Then for every polynomially bounded, polynomial-time computable function $p : \mathbb{N} \to \mathbb{N}_+$ (and hence for every polynomially bounded $p$ via an explicit polynomial upper bound $\bar{p}(n) \ge p(n)$),
$$\mathsf{QRG}_\Pi(c, s) \subseteq \mathsf{QRG}_\Pi\bigl(2^{-p},\, 2^{-p}\bigr).$$
Specifically, the amplified verifier runs $m(n) = \lceil \frac{1}{2} p(n) q(n)^2 \rceil$ independent copies of $V(x)$ in parallel and accepts if and only if at least $t(n) = \lceil m(n) \tau(n) \rceil$ copies accept, using the **exact same** turn count and communication schedule $\Pi$.

*Proof.* Fix $L = (L_{\mathrm{yes}}, L_{\mathrm{no}}) \in \mathsf{QRG}_\Pi(c, s)$ witnessed by a polynomial-time uniform referee $V$, and fix an input $x \in \{0, 1\}^*$ of length $n = |x|$. First assume the universal quantum gate set implements Toffoli (hence all classical reversible circuits) exactly, e.g., $\{H, \mathrm{CNOT}, T\}$ or $\{H, \mathrm{Toffoli}\}$; we treat arbitrary finite universal gate sets at the end of the proof.

**Step 1 (Construction of the amplified verifier $V^{(m)}$).**
Given $x$ (length $n$), compute in $\mathrm{poly}(n)$ classical time:
$$m := m(n) = \left\lceil \frac{p(n)\, q(n)^2}{2} \right\rceil \in \mathrm{poly}(n), \qquad t := t(n) = \lceil m\, \tau(n) \rceil.$$
If $\tau(n) = a/b$ ($a, b \in \mathbb{N}_+$ in binary, $0 < a < b$), then $t = \lfloor (m a + b - 1) / b \rfloor$ is computed by one integer multiplication and division in $\mathrm{poly}(n)$ time. Notice that $(\star)$ implies $0 < \frac{1}{q(n)} \le \tau(n) \le 1 - \frac{1}{q(n)} < 1$, and $m \ge 1$, so $0 < m\tau(n) < m$, whence
$$1 \le t \le m \qquad \text{and} \qquad 1 \le m - t + 1 \le m.$$

The verifier $V^{(m)}(x)$ executes $m$ disjoint, parallel copies of $V(x)$:
- At every turn $k = 1, \dots, r(n)$, wherever $V(x)$ applies a polynomial-size unitary circuit $V_k(x)$ to its private register and active message registers, $V^{(m)}(x)$ applies $V_k(x)^{\otimes m}$ to the $m$ disjoint copies of those registers, exchanging the $m$-fold product of every active message channel with Alice and Bob simultaneously. Inactive channels ($\mathbb{C}$) remain inactive ($\mathbb{C}^{\otimes m} \cong \mathbb{C}$).
- After the final unitary circuit $V_T(x)^{\otimes m}$ (strictly *after* all messages have been exchanged), let $O_1, \dots, O_m$ denote the $m$ single-copy output qubits of the $m$ parallel executions. $V^{(m)}(x)$ appends a polynomial-size ($O(m \log m)$ gates, $O(m)$ ancilla qubits initialized to $|0\rangle$) reversible classical adder-comparator circuit $C_{\mathrm{thresh}}(m, t)$ acting on $O_1 \cdots O_m$, the ancilla register $\mathcal{E}_{\mathrm{anc}}$, and a fresh designated output qubit $O_{\mathrm{out}}$ initialized to $|0\rangle$:
  $$C_{\mathrm{thresh}}(m, t) : |b_1 \cdots b_m\rangle_{O_1 \cdots O_m} |0\rangle_{\mathrm{anc}} |0\rangle_{O_{\mathrm{out}}} \longmapsto |b_1 \cdots b_m\rangle_{O_1 \cdots O_m} |g(b)\rangle_{\mathrm{anc}} |\mathbf{1}\!\left[\textstyle\sum_{i=1}^m b_i \ge t\right]\rangle_{O_{\mathrm{out}}}.$$
  Finally, $V^{(m)}(x)$ measures $O_{\mathrm{out}}$ in the computational basis and accepts iff the outcome is $1$.

Because $C_{\mathrm{thresh}}(m, t)$ is applied locally inside the referee's final circuit after the last turn, $V^{(m)}(x)$ obeys the **exact** schedule $\Pi$ (zero extra turns, zero extra messages) and has total circuit size $m \cdot \operatorname{size}(V(x)) + O(m \log m) = \mathrm{poly}(n)$, uniformly generated in $\mathrm{poly}(n)$ time.

**Step 2 (Exact equivalence of coherent and classical threshold verification).**
Let $\Pi_1^{(i)} = |1\rangle\!\langle 1|_{O_i} \otimes I$ and $\Pi_0^{(i)} = |0\rangle\!\langle 0|_{O_i} \otimes I$ be the accepting and rejecting projectors of copy $i$ on the referee's final space right after $V_T(x)^{\otimes m}$. Because $C_{\mathrm{thresh}}(m, t)$ acts diagonally on the computational basis of $O_1 \cdots O_m$ with output bit $\mathbf{1}[\sum_{i=1}^m b_i \ge t]$, the accepting POVM element of $V^{(m)}(x)$ pulled back through $C_{\mathrm{thresh}}(m, t)$ (with $\mathcal{E}_{\mathrm{anc}} \otimes O_{\mathrm{out}}$ initialized to $|0\rangle$) is
$$\Pi_{\mathrm{acc}}^{(m)} = \bigl(I \otimes \langle 0|_{\mathrm{anc}, O_{\mathrm{out}}}\bigr) C_{\mathrm{thresh}}^* \bigl(I \otimes |1\rangle\!\langle 1|_{O_{\mathrm{out}}}\bigr) C_{\mathrm{thresh}} \bigl(I \otimes |0\rangle_{\mathrm{anc}, O_{\mathrm{out}}}\bigr) = \sum_{\substack{b \in \{0, 1\}^m \\ \sum_{i=1}^m b_i \ge t}} \bigotimes_{i=1}^m \Pi_{b_i}^{(i)}.$$
Equivalently, in the Choi–Jamiołkowski representation of Definition 1.2, if $\{R_0, R_1\}$ is the single-copy referee measuring co-strategy of $V(x)$, then the accepting operator of $V^{(m)}(x)$ is $R_{\mathrm{acc}}^{(m)} = \sum_{b : \sum_i b_i \ge t} \bigotimes_{i=1}^m R_{b_i}$, so for any strategies $A' \in \mathbf{A}^{(m)}$ and $B' \in \mathbf{B}^{(m)}$, the acceptance probability of $V^{(m)}(x)$ equals $\Pr_{A', B'}[\sum_{i=1}^m X_i \ge t]$, where $(X_1, \dots, X_m) \in \{0, 1\}^m$ is the joint outcome of the $m$-fold parallel game $R^{(m)}_b = \bigotimes_{i=1}^m R_{b_i}$.

**Step 3 (Soundness error bound for $x \in L_{\mathrm{no}}$).**
Since $x \in L_{\mathrm{no}}$, there exists a single-copy no-prover strategy $N^* \in \mathbf{B}$ such that $\max_{A \in \mathbf{A}} \langle A \otimes N^*, R_1 \rangle \le s(n)$. Define the $m$-copy no-prover strategy $(N^*)^{\otimes m} \in \mathbf{B}^{(m)}$. Set $\gamma_s := t/m$. Since $t = \lceil m \tau(n) \rceil \ge m \tau(n)$, $(\star)$ gives
$$\gamma_s = \frac{t}{m} \ge \tau(n) \ge s(n) + \frac{1}{q(n)},$$
so $0 \le s(n) < \gamma_s \le 1$ and $\gamma_s - s(n) \ge 1/q(n)$. By Theorem 3.1(1) (with binary payoff $u(1) = 1, u(0) = 0$) and Lemma 3.2, for **every** yes-prover strategy $A' \in \mathbf{A}^{(m)}$,
$$\Pr_{A', (N^*)^{\otimes m}}\!\left[V^{(m)}(x) \text{ accepts}\right] = \Pr_{A', (N^*)^{\otimes m}}\!\left[\frac{1}{m}\sum_{i=1}^m X_i \ge \gamma_s\right] \le \exp\!\bigl(-2m(\gamma_s - s(n))^2\bigr) \le \exp\!\left(-\frac{2m}{q(n)^2}\right) \le e^{-p(n)} < 2^{-p(n)},$$
since $2m/q(n)^2 \ge p(n)$ and $e > 2$.

**Step 4 (Completeness error bound for $x \in L_{\mathrm{yes}}$).**
Since $x \in L_{\mathrm{yes}}$, there exists a single-copy yes-prover strategy $Y^* \in \mathbf{A}$ such that $\min_{B \in \mathbf{B}} \langle Y^* \otimes B, R_1 \rangle \ge 1 - c(n)$ (equivalently $\max_{B \in \mathbf{B}} \langle Y^* \otimes B, R_0 \rangle \le c(n)$). Define the $m$-copy yes-prover strategy $(Y^*)^{\otimes m} \in \mathbf{A}^{(m)}$. Writing $Z_i := 1 - X_i \in \{0, 1\}$, $V^{(m)}(x)$ rejects if and only if $\sum_{i=1}^m X_i < t \iff \sum_{i=1}^m Z_i \ge m - t + 1$. Set $\gamma_c := \frac{m - t + 1}{m} \in (0, 1]$. Because $t = \lceil m \tau(n) \rceil < m \tau(n) + 1$, we have zero rounding loss on the completeness side as well:
$$\gamma_c = \frac{m - t + 1}{m} > \frac{m - (m \tau(n) + 1) + 1}{m} = 1 - \tau(n) \ge c(n) + \frac{1}{q(n)},$$
so $0 \le c(n) < \gamma_c \le 1$ and $\gamma_c - c(n) > 1/q(n)$. By Theorem 3.1(2) and Lemma 3.2, for **every** no-prover strategy $B' \in \mathbf{B}^{(m)}$,
$$\Pr_{(Y^*)^{\otimes m}, B'}\!\left[V^{(m)}(x) \text{ rejects}\right] = \Pr_{(Y^*)^{\otimes m}, B'}\!\left[\frac{1}{m}\sum_{i=1}^m Z_i \ge \gamma_c\right] \le \exp\!\bigl(-2m(\gamma_c - c(n))^2\bigr) < \exp\!\left(-\frac{2m}{q(n)^2}\right) \le e^{-p(n)} < 2^{-p(n)}.$$

**Step 5 (Arbitrary finite universal gate sets).**
If the underlying finite universal gate set does not implement Toffoli exactly, we retain the **exact same** repetition count $m(n) = \lceil \frac{1}{2} p(n) q(n)^2 \rceil$: since $e > 8/3$ implies $(2/e)^p \le 2/e < 3/4$ for every integer $p \ge 1$, we have $2^{-p} - e^{-p} = 2^{-p}(1 - (2/e)^p) > 2^{-(p+2)}$. Applying the Solovay–Kitaev theorem (for any inverse-closed finite universal gate set, or inverse-free Solovay–Kitaev of Bouland–Giurgica-Tiron 2021 in general) to approximate the $O(m \log m)$-gate unitary $C_{\mathrm{thresh}}(m, t)$ by a $\mathrm{poly}(m, p(n))$-gate unitary $\widetilde{C}_{\mathrm{thresh}}$ with operator-norm error $\|\widetilde{C}_{\mathrm{thresh}} - C_{\mathrm{thresh}}\|_\infty \le 2^{-(p(n)+3)}$ incurs measurement-probability error at most $2\|\widetilde{C}_{\mathrm{thresh}} - C_{\mathrm{thresh}}\|_\infty \le 2^{-(p(n)+2)}$ (since $|\mathrm{Tr}(P(\widetilde{C}\rho\widetilde{C}^* - C\rho C^*))| \le 2\|\widetilde{C} - C\|_\infty$ for any state $\rho$ and projector $P$). Hence both completeness and soundness error remain strictly below $e^{-p(n)} + 2^{-(p(n)+2)} < 2^{-p(n)}$. $\blacksquare$

---

### Corollary 4.2 (Immediate Consequences Across Competing-Prover Complexity Classes)
1. **Robustness of bounded-turn $\mathsf{QRG}(k)$ for every $k$:** For every constant $k \ge 1$ and every polynomial-time computable polynomially bounded function $k(n)$, all $c, s$ satisfying $(\star)$, and all polynomial-time computable $p \in \mathit{poly}$, $\mathsf{QRG}(k; c, s) \subseteq \mathsf{QRG}(k; 2^{-p}, 2^{-p})$ via $O(p q^2)$ parallel repetitions with a threshold vote (and a majority vote whenever $c, s \le \frac{1}{2} - \frac{1}{q}$). Moreover, whenever $p(n) \ge 2$ (so $2^{-p(n)} \le 1/4$) and $c(n), s(n) \ge 2^{-r(n)}$ for some polynomial-time computable $r \in \mathit{poly}$, applying Theorem 4.1 to $(2^{-p}, 2^{-p})$ (with $\tau \equiv 1/2, q \equiv 4$) yields the reverse inclusion $\mathsf{QRG}(k; 2^{-p}, 2^{-p}) \subseteq \mathsf{QRG}(k; 2^{-r}, 2^{-r}) \subseteq \mathsf{QRG}(k; c, s)$, giving equality $\mathsf{QRG}(k; c, s) = \mathsf{QRG}(k; 2^{-p}, 2^{-p})$.
2. **Direct turn-preserving error reduction for $\mathsf{DQIP}(k, \ell)$, $\mathsf{DQIP}$, $\mathsf{SQG}$, and $\mathsf{SQG}_*$:** Directly resolves the open question of Gutoski and Wu (`1011.2787v3` §6.2) by parallel repetition with threshold/majority vote, preserving the exact double-interactive-proof turn counts $(k, \ell)$ without detouring through $\mathsf{DQIP} \subseteq \mathsf{PSPACE} = \mathsf{IP}$. Likewise extends Theorem 6 of Gutoski–Watrous (`cs/0412102`) from one-sided unanimous amplification to full two-sided error reduction for $\mathsf{SQG}$ and $\mathsf{SQG}_*$.
3. **Preservation of classical/measurement restrictions and single-prover specialization:** Because the honest prover plays the pure product strategy $(Y^*)^{\otimes m}$ (or $(N^*)^{\otimes m}$), Theorem 4.1 automatically preserves classical-prover restrictions (such as $\mathsf{CQRG}(k)$) and measurement-order restrictions (such as $\mathsf{MQRG}(k)$), and specializing to a trivial no-prover ($\mathcal{B}_k = \mathcal{D}_k = \mathbb{C}$) recovers Molina's (`2008.07445`) $O(q^2 \log(1/\varepsilon))$ single-prover $\mathsf{QIP}$ threshold theorem (and extends it to $[0,1]$-valued payoffs).
4. **Asymptotic optimality of $m = \Theta(\Delta^{-2} \log(1/\varepsilon))$:** Even for $0$-turn games (where the referee ignores both provers and flips a biased coin with acceptance probability $1-c$ on YES and $s$ on NO, with $c, s \in [\Omega(1), 1 - \Omega(1)]$ and $\Delta = 1 - c - s$), distinguishing $\mathrm{Bernoulli}(1-c)^{\otimes m}$ from $\mathrm{Bernoulli}(s)^{\otimes m}$ with error $\le \varepsilon$ requires $m = \Omega(\Delta^{-2}\log(1/\varepsilon))$ samples by Le Cam's Hellinger-affinity / Bretagnolle–Huber lower bound on total variation distance.

---

## 5. Quantum Hedging Sanity Check (Why Exact Multiplicativity Fails While Sharp Thresholds Hold)

To illustrate why Theorem 3.3 and Corollary 3.4 are genuinely nontrivial in the quantum setting—and why naive independence assumptions fail—we explicitly analyze a 2-turn quantum refereed game embedding the Molina–Watrous (2012) hedging interaction.

### Proposition 5.1 (Failure of Exact Multiplicativity via Quantum Hedging, Reconciled with Theorem 3.3)
Fix real numbers $\alpha > \beta > 0$ with $\alpha^2 + \beta^2 = 1$, and define the pure state $|u\rangle := \alpha|00\rangle + \beta|11\rangle \in \mathbb{C}^2 \otimes \mathbb{C}^2$. Consider the 2-turn quantum refereed game $V_{\alpha, \beta}$ in which:
- Alice (yes-prover) is trivial ($\mathcal{A}_1 = \mathcal{C}_1 = \mathbb{C}$, so $\mathbf{A} = \{1\}$).
- The referee prepares the Bell state $|\phi^+\rangle = \frac{1}{\sqrt{2}}(|00\rangle + |11\rangle) \in \mathcal{B}_1 \otimes \mathcal{Z}$ ($\dim \mathcal{B}_1 = \dim \mathcal{Z} = 2$), sends $\mathcal{B}_1$ to Bob (no-prover), receives a 1-qubit response $\mathcal{D}_1$ ($\dim \mathcal{D}_1 = 2$) from Bob, and performs the projective measurement $\{\Pi_0 = |u\rangle\!\langle u|,\, \Pi_1 = I_4 - |u\rangle\!\langle u|\}$ on $\mathcal{D}_1 \otimes \mathcal{Z}$, accepting on $\Pi_1$ and rejecting on $\Pi_0$.

Then:
1. *(Single-copy value)* The Choi operators of the referee are $R_0 = \frac{1}{2}|u\rangle\!\langle u|$ and $R_1 = \frac{1}{2} I_4 - R_0$ on $\mathcal{D}_1 \otimes \mathcal{B}_1$, Bob's optimal single-copy rejection probability is $1 - v = \frac{1}{2}(\alpha + \beta)^2$, and the single-copy minimax value is
   $$v = \omega(V_{\alpha, \beta}) = 1 - \frac{1}{2}(\alpha + \beta)^2 = \frac{1}{2}(\alpha - \beta)^2 > 0.$$
2. *(Entangled 2-copy hedging strategy)* In $m = 2$ parallel copies, if Bob applies the 2-qubit diagonal unitary $U = \operatorname{diag}(1, -1, -1, -1)$ mapping $\mathcal{B}_1^{\otimes 2} \to \mathcal{D}_1^{\otimes 2}$, then the probability that **both** copies accept (unanimous accept, $t = 2$) is
   $$\Pr_U[\text{both accept}] = \frac{1}{4}\bigl(2\alpha\beta - (\alpha^2 - \beta^2)\bigr)^2.$$
   - At $(\alpha, \beta) = (\cos\frac{\pi}{8}, \sin\frac{\pi}{8})$ (Molina–Watrous 2012): $v = \sin^2\frac{\pi}{8} = \frac{2 - \sqrt{2}}{4} > 0$, independent play gives $v^2 = \sin^4\frac{\pi}{8} \approx 0.02145$, yet $2\alpha\beta = \alpha^2 - \beta^2 = \frac{1}{\sqrt{2}}$, so $\omega(V^{(2)}_2) = \Pr_U[\text{both accept}] = 0 < v^2$.
   - At the **exact rational witness** $(\alpha, \beta) = (\frac{12}{13}, \frac{5}{13})$: $v = \frac{49}{338}$, independent play gives $v^2 = \frac{2401}{114244}$, yet $\Pr_U[\text{both accept}] = \frac{1}{114244} = \frac{v^2}{2401} \ll v^2$.
3. *(Exact reconciliation with Theorem 3.1 and Corollary 3.4)* Under $U$, Bob's copy-rejection indicators $W_1, W_2 \in \{0, 1\}$ satisfy
   $$\Pr_U[W_1 = 1] = \Pr_U[W_2 = 1] = \frac{1}{2} \le \frac{1}{2}(\alpha + \beta)^2 = 1 - v, \qquad \Pr_U[W_1 = W_2 = 1] = \frac{1}{4}\bigl((\alpha^2 - \beta^2) - 2\alpha\beta\bigr)^2 \le (1 - v)^2,$$
   strictly obeying Theorem 3.1(2) for every subset $S \subseteq \{1, 2\}$. Hedging does not violate Corollary 3.4(2) because for $m = 2, t = 2$ we have $\frac{t - 1}{m} = \frac{1}{2} > v = \frac{1}{2}(\alpha - \beta)^2$ (equivalently, Bob's hedging boosts $\Pr[\frac{1}{2}(W_1 + W_2) \ge \frac{1}{2}]$ which lies *below* the single-copy optimum $1 - v > \frac{1}{2}$, never pushing the upper tail $\ge 1 - v$ past the binomial Chernoff–KL envelope).

*Proof.*
**(1)** Writing $|\phi^+\rangle = \frac{1}{\sqrt{2}}\sum_{i \in \{0,1\}} |i\rangle_{\mathcal{B}_1}|i\rangle_{\mathcal{Z}}$, the single-copy rejection probability for a channel $\Phi$ with Choi matrix $J \in \mathbf{B}$ ($\mathrm{Tr}_{\mathcal{D}_1}(J) = I_{\mathcal{B}_1}$, $J \succeq 0$) is $\langle J, R_0 \rangle$ where $R_0 = \frac{1}{2}|u\rangle\!\langle u|$ on $\mathcal{D}_1 \otimes \mathcal{B}_1$ and $R = R_0 + R_1 = I_{\mathcal{D}_1} \otimes \frac{1}{2} I_{\mathcal{B}_1}$. Let $Q^* := I_{\mathcal{D}_1} \otimes \operatorname{diag}\!\bigl(\frac{\alpha}{\alpha+\beta}, \frac{\beta}{\alpha+\beta}\bigr) \in \mathbf{coS}_1(\mathcal{B}_1; \mathcal{D}_1)$. Direct calculation gives
$$\frac{1}{2}(\alpha + \beta)^2 Q^* - R_0 = \frac{1}{2} \begin{pmatrix} \alpha\beta & 0 & 0 & -\alpha\beta \\ 0 & \beta(\alpha+\beta) & 0 & 0 \\ 0 & 0 & \alpha(\alpha+\beta) & 0 \\ -\alpha\beta & 0 & 0 & \alpha\beta \end{pmatrix} \succeq 0,$$
since the $2 \times 2$ principal submatrix on $\{|00\rangle, |11\rangle\}$ is $\frac{\alpha\beta}{2}\begin{pmatrix} 1 & -1 \\ -1 & 1 \end{pmatrix} \succeq 0$ and the other two diagonal entries are positive! Hence $\langle J, R_0 \rangle \le \frac{1}{2}(\alpha+\beta)^2 \langle J, Q^* \rangle = \frac{1}{2}(\alpha+\beta)^2$ for all $J \in \mathbf{B}$, with equality achieved by the identity channel $J = 2|\phi^+\rangle\!\langle \phi^+|$: $\langle 2|\phi^+\rangle\!\langle \phi^+|, \frac{1}{2}|u\rangle\!\langle u| \rangle = |\langle \phi^+ | u \rangle|^2 = \frac{1}{2}(\alpha+\beta)^2$. Thus $v = 1 - \frac{1}{2}(\alpha+\beta)^2 = \frac{1}{2}(\alpha-\beta)^2$.

**(2)** Applying $U = \operatorname{diag}(1, -1, -1, -1)$ to $|\phi^+\rangle_{\mathcal{B}_{1,1}\mathcal{Z}_1} \otimes |\phi^+\rangle_{\mathcal{B}_{1,2}\mathcal{Z}_2}$ produces the final pure state on $(\mathcal{D}_{1,1}\mathcal{Z}_1) \otimes (\mathcal{D}_{1,2}\mathcal{Z}_2)$:
$$|\Psi\rangle = \frac{1}{2}\bigl(|00\rangle\otimes|00\rangle - |00\rangle\otimes|11\rangle - |11\rangle\otimes|00\rangle - |11\rangle\otimes|11\rangle\bigr).$$
Let $|w\rangle := \beta|00\rangle - \alpha|11\rangle$; then $\{|u\rangle, |w\rangle\}$ is an orthonormal basis of $\mathrm{span}\{|00\rangle, |11\rangle\}$, and $|\Psi\rangle \in \mathrm{span}\{|u\rangle, |w\rangle\}^{\otimes 2}$ with $\Pi_1 |u\rangle = 0$ and $\Pi_1 |w\rangle = |w\rangle$. Therefore $(\Pi_1 \otimes \Pi_1)|\Psi\rangle = \langle w, w \mid \Psi \rangle |w, w\rangle$, where
$$\langle w, w \mid \Psi \rangle = \frac{1}{2}\bigl(\beta^2 - (-\alpha\beta) - (-\alpha\beta) - \alpha^2\bigr) = \frac{1}{2}\bigl(2\alpha\beta - (\alpha^2 - \beta^2)\bigr),$$
giving $\Pr_U[\text{both accept}] = |\langle w, w \mid \Psi \rangle|^2 = \frac{1}{4}(2\alpha\beta - (\alpha^2 - \beta^2))^2$. Evaluating at $(\cos\frac{\pi}{8}, \sin\frac{\pi}{8})$ gives $0$, and at $(\frac{12}{13}, \frac{5}{13})$ gives $\frac{1}{4}(\frac{120 - 119}{169})^2 = \frac{1}{114244}$, whereas $v = \frac{1}{2}(\frac{7}{13})^2 = \frac{49}{338}$ and $v^2 = \frac{2401}{114244}$.

**(3)** Similarly, expanding $|\Psi\rangle$ in $\{|u\rangle, |w\rangle\}^{\otimes 2}$ yields the four amplitudes:
$$\begin{aligned}
\langle u, u \mid \Psi \rangle &= \frac{1}{2}(\alpha^2 - 2\alpha\beta - \beta^2), &
\langle u, w \mid \Psi \rangle &= \frac{1}{2}\bigl(\alpha\beta + \alpha^2 - \beta^2 + \alpha\beta\bigr) = \frac{1}{2}(\alpha^2 - \beta^2 + 2\alpha\beta), \\
\langle w, u \mid \Psi \rangle &= \frac{1}{2}(\alpha^2 - \beta^2 + 2\alpha\beta), &
\langle w, w \mid \Psi \rangle &= \frac{1}{2}(2\alpha\beta - \alpha^2 + \beta^2).
\end{aligned}$$
Squaring and adding gives $\Pr_U[W_1 = 1] = |\langle u, u \mid \Psi \rangle|^2 + |\langle u, w \mid \Psi \rangle|^2 = \frac{1}{2}((\alpha^2 - \beta^2)^2 + 4\alpha^2\beta^2) = \frac{1}{2}(\alpha^2 + \beta^2)^2 = \frac{1}{2}$ (and identically $\Pr_U[W_2 = 1] = \frac{1}{2}$), while $\Pr_U[W_1 = W_2 = 1] = \frac{1}{4}((\alpha^2 - \beta^2) - 2\alpha\beta)^2 \le \frac{1}{4}(\alpha^2 + 2\alpha\beta + \beta^2)^2 = \frac{1}{4}(\alpha + \beta)^4 = (1 - v)^2$. Notice that $\frac{1}{2} \le \frac{1}{2}(\alpha + \beta)^2 = 1 - v$ holds for all $\alpha, \beta > 0$ with $\alpha^2 + \beta^2 = 1$ since $(\alpha + \beta)^2 = 1 + 2\alpha\beta > 1$. $\blacksquare$

---

## 6. Mechanical Verification Summary

The accompanying exact-arithmetic verifier `verify.py` (pure Python stdlib `int`/`Fraction`, zero floating-point arithmetic, zero complex literals, zero `/` division, zero negative exponents, zero `random`, zero floating-point `math`) independently verifies:
1. **Suite 1 (Exact 1-Round & 2-Round Quantum Refereed Games — Lemmas 2.1, 2.2, 2.3, 2.4 & Theorem 3.1):** Constructs exact rational-entry $2$-round $2$-prover quantum refereed games (including both binary and general $[0,1]$-valued multi-outcome payoffs $u : \Sigma \to [0,1]$, plus both simultaneous and asymmetric sequential `SQG` schedules via trivial $\mathbb{C}$ spaces), verifies operational vs. Choi–Jamiołkowski outcome probabilities identically, checks all co-strategy partial-trace axioms for hard-wired $\Omega(B^*)$ and $\Upsilon(A^*)$, verifies exact dual co-strategy certificates $\Omega_u(B^*) \preceq s Q$ and $\Upsilon_{1-u}(A^*) \preceq c P$ via exact `Fraction` LDL$^\top$ positive-semidefiniteness certificates, checks exact Slater interior points and equality-tightening step $\widetilde{Y}_k$, and checks Loewner tensor monotonicity $M_S \preceq s^{|S|} \widetilde{Q}_S$ and $\langle A', \widetilde{Q}_S \rangle = 1$ across all $2^m$ subsets $S \subseteq [m]$ against entangled multi-copy strategies $A'$.
2. **Suite 2 (Exact Rational Molina–Watrous Quantum Hedging Witness — Proposition 5.1):** Verifies every algebraic identity of Proposition 5.1 at $(\alpha, \beta) = (\frac{12}{13}, \frac{5}{13})$ and four additional Pythagorean triples with $\alpha > 2\beta > 0$ ($(\frac{24}{25}, \frac{7}{25})$, $(\frac{35}{37}, \frac{12}{37})$, $(\frac{40}{41}, \frac{9}{41})$, $(\frac{60}{61}, \frac{11}{61})$), checking exact LDL$^\top$ PSD optimality of $Q^*$, the $2401$-fold hedging suppression $\Pr_U[\text{both accept}] = \frac{1}{114244} < v^2 = \frac{2401}{114244}$, and exact satisfaction of all $2^2 = 4$ subset-product inequalities $\mathbb{E}[\prod_{i \in S} W_i] \le (1-v)^{|S|}$.
3. **Suite 3 (Exact Algebraic MGF, Pinsker, & Rounding Checks — Lemma 3.2 & Theorem 4.1):** Verifies the convexity inequality $e^{\lambda x} \le 1 + (e^\lambda - 1)x$ via exact rational Taylor brackets, verifies the second-derivative identity $f''(\theta) = \frac{(1 - 2\theta)^2}{\theta(1-\theta)} \ge 0$ and rational KL-vs-Pinsker lower bounds, verifies the exact subset-sum expansion $\prod_{i=1}^m (1 + t U_i) = \sum_S t^{|S|} \prod_{i \in S} U_i$ across multi-copy $[0, 1]$-valued correlated distributions, and verifies exact zero-loss rounding $t = \lceil m \tau \rceil$ ($1 \le t \le m$, $1 \le m - t + 1 \le m$, $\gamma_s \ge s + 1/q$, $\gamma_c > c + 1/q$, and $e^{-2m/q^2} \le e^{-p} < 2^{-p}$) across thousands of extreme $(c, s, \tau, p, q)$ regimes including $c = 0$, $s = 0$, $q = 1000$, and $p = 100$.
4. **Suite 4 (Coherent Threshold Circuit Equivalence — Theorem 4.1 Step 2):** Explicitly simulates the reversible unitary threshold circuit $C_{\mathrm{thresh}}(m, t)$ in exact `Fraction` basis amplitudes on $m = 1, \dots, 6$ copies and verifies exact equality between coherent final-qubit acceptance probability and $\sum_{b : \sum b_i \ge t} \Pr[b]$.
5. **Suite 5 (AST Purity Self-Audit):** Programmatically audits `verify.py` via Python's `ast` module to confirm zero floating-point/complex literals or calls, zero `ast.Div`, zero negative powers, and zero non-exact libraries.

---

## References

- **[GhW22]** S. Ghosh and J. Watrous, *"Complexity limitations on one-turn quantum refereed games"*, *Theory of Computing Systems* (online Dec 2022, `DOI:10.1007/s00224-022-10105-9`; `arXiv:2002.01509`).
- **[GW05]** G. Gutoski and J. Watrous, *"Quantum interactive proofs with competing provers"*, *Proc. STACS 2005*, LNCS 3404, pp. 605–616, 2005 (`DOI:10.1007/978-3-540-31856-9_50`, `arXiv:cs/0412102v1`).
- **[Gut05]** G. Gutoski, *Quantum Interactive Proofs with Competing Provers*, MSc thesis, University of Calgary, 2005 (`arXiv:cs/0511017v1`).
- **[GW07]** G. Gutoski and J. Watrous, *"Toward a general theory of quantum games"*, *Proc. STOC 2007*, pp. 565–574, 2007 (`DOI:10.1145/1250790.1250873`, `arXiv:quant-ph/0611234`).
- **[Gut10]** G. Gutoski, *Quantum Strategies and Local Operations*, PhD thesis, University of Waterloo, 2009 (`arXiv:1003.0038v2`).
- **[GW13]** G. Gutoski and X. Wu, *"Parallel approximation of min-max problems"*, *Computational Complexity* **22**(2):385–428, 2013 (`DOI:10.1007/s00037-013-0065-9`, `arXiv:1011.2787v3`).
- **[Hor18]** T. Hornby, *Concentration Bounds from Parallel Repetition Theorems*, MSc thesis, University of Waterloo, 2018.
- **[IK10]** R. Impagliazzo and V. Kabanets, *"Constructive proofs of concentration bounds"*, *Proc. APPROX–RANDOM 2010*, LNCS 6302, pp. 617–631, 2010 (`DOI:10.1007/978-3-642-15369-3_46`).
- **[JUW09]** R. Jain, S. Upadhyay, and J. Watrous, *"Two-message quantum interactive proofs are in PSPACE"*, *Proc. FOCS 2009*, pp. 534–543, 2009 (`DOI:10.1109/FOCS.2009.30`, `arXiv:0905.1300`).
- **[KW00]** A. Kitaev and J. Watrous, *"Parallelization, amplification, and exponential time simulation of quantum interactive proof systems"*, *Proc. STOC 2000*, pp. 608–617, 2000 (`DOI:10.1145/335305.335387`).
- **[Mol20]** A. Molina, *"Parallel repetition with a threshold in quantum interactive proofs"*, `arXiv:2008.07445v1`, 2020.
- **[MW12]** A. Molina and J. Watrous, *"Hedging bets with correlated quantum strategies"*, *Proc. R. Soc. A* **468**(2145):2614–2629, 2012 (`DOI:10.1098/rspa.2011.0621`, `arXiv:1104.1140`).
- **[PS97]** A. Panconesi and A. Srinivasan, *"Randomized distributed edge coloring via an extension of the Chernoff–Hoeffding bounds"*, *SIAM J. Comput.* **26**(2):350–368, 1997 (`DOI:10.1137/S0097539793250767`).
- **[Wat18]** J. Watrous, *The Theory of Quantum Information*, Cambridge University Press, 2018 (`DOI:10.1017/9781316848142`).
