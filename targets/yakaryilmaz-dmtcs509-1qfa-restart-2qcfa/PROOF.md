# Resolution of Q2 ($\mathrm{1PFA}^{\circlearrowleft} = \mathrm{2PFA}$), Partial Resolution of Q1, and Status of Q3 in Yakaryılmaz & Say (*DMTCS* 12:4, 2010, §7)

- **Primary source:** Abuzer Yakaryılmaz and A. C. Cem Say, *"Succinctness of two-way probabilistic and quantum finite automata"*, *Discrete Mathematics and Theoretical Computer Science (DMTCS)* Vol. **12:4** (2010), pp. 19–40 (received 31st October 2009, accepted 1st June 2010; 0 errata), Section 7 (*Concluding remarks*), p. 37 (PDF p. 19).
- **Identifiers:** `doi:10.46298/dmtcs.509`, `hal:hal-00990436` (`version_i=1`), `dmtcs:509`.
- **VoR & License:** `https://dmtcs.episciences.org/509` (`https://dmtcs.episciences.org/509/pdf`, `413,462` bytes, `22` pages matching pp. 19–40, SHA-256 `fe03b2838d24848e48d5112a284520989ed4f697ad7a8deb1b029d41602bd95a`, license `https://about.hal.science/hal-authorisation-v1`).
- **Verification companion:** `verify.py` (same directory; exact pure-integer `+`, `-`, `*` arithmetic, zero floats/`/`/`//`/`%`/`**`/shifts/bitwise ops, strict-whitelist AST self-audited, exit `0`).
- **Disclaimer:** Written proof and exact finite pure-integer verification only; **not externally peer reviewed and not formalized in Lean 4**.

---

## Executive Verdict

Section 7 (p. 37) of *DMTCS* **12:4** (2010) poses three open questions (where $\mathrm{1QFA}^{\circlearrowleft}$ and $\mathrm{1PFA}^{\circlearrowleft}$ denote one-way quantum/probabilistic finite automata augmented with a single-step *restart* move back to the left end-marker), preceded by a conjecture that `2QCFA`s cannot recognize any nonstochastic language:

| Question (verbatim, *DMTCS* 12:4, §7, p. 37) | Verdict | Summary |
| :--- | :--- | :--- |
| **Q2:** *"Are $\mathrm{1PFA}^{\circlearrowleft}$'s (with just 'restart' and 'right' moves) equivalent in power to 2PFAs in the bounded-error setting, as hinted by Section 6?"* | **Proved (`YES`)** | **Complete, unconditional, constructive proof** via Tutte's Weighted Directed Matrix-Tree Theorem + Closed Trap-Set Summation + Bounded-Pathwidth One-Way DP. Preserves exact halting ratio $P_{\mathrm{acc}}/(P_{\mathrm{acc}}+P_{\mathrm{rej}})$, all error regimes (bounded, one-sided, exact), and all number domains ($\mathbb{Q}, \tilde{\mathbb{R}}, \mathbb{R}$). Also settles $\mathrm{PostBS} = \mathrm{BPSPACE}_{\mathbb{R}}(1)$ and $\mathrm{PostrtBPSPACE}(1) = \mathrm{BPSPACE}(1)$ (closing the dotted arrow in Yakaryılmaz & Say, *Fund. Inform.* 2013, Fig. 1). |
| **Q1:** *"Can $\mathrm{1QFA}^{\circlearrowleft}$'s simulate 2QCFAs?"* *(+ p. 37 stochasticity conjecture)* | **Partial** | **Complete constructive proof (`Theorem 2`) for all `2QCFA`s without proper quantum dark subspaces** (including all universally-halting `2QCFA`s, all `2QCFA`s with arbitrary classical traps, and all concrete `2QCFA` algorithms in the literature) via exterior-algebra bordered-determinant `1GFA` + block-lower-triangular coherent trap summation + zero-square-root rational orthogonal dilation $U_\sigma \in O(2D+m+2, \mathbb{Q})$. Proves the p. 37 stochasticity conjecture for all such `2QCFA`s. **Exact residual obstruction isolated:** word-dependent rotating proper quantum dark subspaces with unbounded $\nu(w) = \dim\ker(I - T_w) = \Theta(|w|)$, illustrated by explicit $2$-state halting witness $M_{\mathrm{sweep}}$. |
| **Q3:** *"Does there exist an analogue of the Dwork-Stockmeyer theorem mentioned above for two-way quantum finite automata?"* | **Prior work / Open** | **Negative** for quantum-head `2KWQFA`/`2QFA↻` (already shown in [KW97] / `dmtcs.509` Thm. 6). For `2QCFA`, the tight analogue of Dwork–Stockmeyer Lemma 4.3 ($T(n) = \Omega(D_L(n)^{1/(k^4 d^2)})$) was **proved by Remscrim (*ITCS 2021*, `arXiv:2003.09877`, Thm. 16, directly citing `dmtcs.509`)**. Whether every $O(n)$-time bounded-error `2QCFA` recognizes a regular language with $O(1)$ DFA size remains open; Section III records a non-truncated transfer-channel bounded-distinguishing-suffix observation. |

**Overall Target Classification:** **Proved (Q2)** — completely settling Q2 (`1PFA↻ = 2PFA` in the bounded-error setting, 16.6 years after publication), together with Theorem 2 on Q1 (partial) and the verified literature resolution map on Q3.

---

## Part I. Complete Proof of Q2: $\mathrm{1PFA}^{\circlearrowleft} = \mathrm{2PFA}$

### 1.1 Exact Models and Statement

Following Yakaryılmaz & Say (*DMTCS* **12:4**, §2.1–2.2, pp. 21–24; and *Fund. Inform.* 2013, `arXiv:1111.3125`, Appendix B):

- Let $\Sigma$ be a finite input alphabet not containing the end-markers $\not\text{c}, \$$, and let $\Gamma = \Sigma \cup \{\not\text{c}, \$\}$. For $w \in \Sigma^*$, the input tape contains $\tilde{w} = \not\text{c} w \$$ of length $L = |w| + 2$, indexed by $i \in \{0, 1, \dots, L-1\}$ with $\tilde{w}_0 = \not\text{c}$ and $\tilde{w}_{L-1} = \$$.
- A **two-way probabilistic finite automaton (`2PFA`)** is a tuple $M = (Q, \Sigma, \delta, q_0, Q_{\mathrm{acc}}, Q_{\mathrm{rej}})$ where $Q = Q_{\mathrm{non}} \sqcup Q_{\mathrm{acc}} \sqcup Q_{\mathrm{rej}}$ is finite, $s' = |Q_{\mathrm{non}}|$, and for each $q \in Q_{\mathrm{non}}$ and $\sigma \in \Gamma$, $\delta(q, \sigma, q', d) \ge 0$ for $(q', d) \in Q \times \{-1, 0, +1\}$ satisfies $\sum_{q', d} \delta(q, \sigma, q', d) = 1$, with $\delta(q, \not\text{c}, q', -1) = 0$ and $\delta(q, \$, q', +1) = 0$. Computation starts at $(q_0, 0)$ and halts immediately upon entering $Q_{\mathrm{acc}}$ (accept) or $Q_{\mathrm{rej}}$ (reject). Denote the overall acceptance, rejection, and non-halting probabilities on $w$ by $P_{\mathrm{acc}}(M, w)$, $P_{\mathrm{rej}}(M, w)$, and $\alpha(w) = 1 - P_{\mathrm{acc}}(M, w) - P_{\mathrm{rej}}(M, w) \in [0, 1]$.
- A **one-way probabilistic finite automaton with restart ($\mathrm{1PFA}^{\circlearrowleft}$)** (`dmtcs.509`, pp. 22–23) is a `1PFA` (strictly right-moving head on $\not\text{c}$ and $w$, no left or stationary moves) augmented with restarting states $Q_{\mathrm{restart}}$ that reset the head to position $0$ ($\not\text{c}$) in initial state $q_{\mathrm{init}}$. A **strict real-time postselecting PFA (`PostPFA` / `PFAP`)** (`1111.3125`, Appendix B; `1807.05169`, §2) is the special case of $\mathrm{1PFA}^{\circlearrowleft}$ whose rounds last strictly $L = |w|+2$ steps, halting or restarting only upon scanning $\$$. By Lemma 1 of `dmtcs.509` (p. 24), if a single round accepts with probability $p_{\mathrm{acc}}(R, w)$ and rejects with probability $p_{\mathrm{rej}}(R, w)$ with $p_{\mathrm{acc}}(R, w) + p_{\mathrm{rej}}(R, w) > 0$, then overall:
  $$P_{\mathrm{acc}}(R, w) = \frac{p_{\mathrm{acc}}(R, w)}{p_{\mathrm{acc}}(R, w) + p_{\mathrm{rej}}(R, w)}, \qquad P_{\mathrm{rej}}(R, w) = \frac{p_{\mathrm{rej}}(R, w)}{p_{\mathrm{acc}}(R, w) + p_{\mathrm{rej}}(R, w)}.$$

> **Theorem 1 (Exact Equivalence $\mathrm{1PFA}^{\circlearrowleft} = \mathrm{2PFA}$).**
> Let $M = (Q, \Sigma, \delta, q_0, Q_{\mathrm{acc}}, Q_{\mathrm{rej}})$ be any `2PFA` with $s' = |Q_{\mathrm{non}}|$ non-halting states (allowing arbitrary left, stationary, and right moves, self-loops, unreachable/reachable traps, and arbitrary real, computable, or rational transition probabilities). Then there exists a strict real-time $\mathrm{1PFA}^{\circlearrowleft}$ (equivalently, `PostPFA`) $R$ with at most $2^{s'}(s'+2)(s'+4)^{s'} + 5$ states such that:
> 1. Every transition probability of $R$ is a **finite sum** of terms of the form $2^{-s'} \prod_{j=1}^m p_j$ (or $1$ on `DEAD` $\to$ `DEAD`), where $m \le s'$ and each $p_j$ is a finite sum of entries of $\delta$ (hence $R$ preserves rationality $\mathbb{Q}$, polynomial-time computability $\tilde{\mathbb{R}}$, and arbitrary real probabilities $\mathbb{R}$).
> 2. Every round of $R$ on $w \in \Sigma^*$ executes strictly $L = |w|+2$ steps (moving strictly right on $\not\text{c}$ and every symbol of $w$, and entering $Q_{\mathrm{acc}} \cup Q_{\mathrm{rej}} \cup Q_{\mathrm{restart}}$ on $\$$).
> 3. For every $w \in \Sigma^*$ satisfying $P_{\mathrm{acc}}(M, w) + P_{\mathrm{rej}}(M, w) > 0$, we have $p_{\mathrm{acc}}(R, w) + p_{\mathrm{rej}}(R, w) > 0$ and **exact identities**:
>    $$P_{\mathrm{acc}}(R, w) \;=\; \frac{P_{\mathrm{acc}}(M, w)}{P_{\mathrm{acc}}(M, w) + P_{\mathrm{rej}}(M, w)}, \qquad P_{\mathrm{rej}}(R, w) \;=\; \frac{P_{\mathrm{rej}}(M, w)}{P_{\mathrm{acc}}(M, w) + P_{\mathrm{rej}}(M, w)}.$$

**Immediate Corollaries of Theorem 1:**

1. **Affirmative Answer to Q2:** Together with Lemma 4 of `dmtcs.509` (p. 25, showing any $\mathrm{1PFA}^{\circlearrowleft}$ is simulated by a `2PFA`), bounded-error $\mathrm{1PFA}^{\circlearrowleft}$s (and strict real-time `PostPFA`s) recognize **precisely the same class of languages** as bounded-error `2PFA`s. Indeed, if $M$ recognizes $L$ with error bound $\epsilon < 1/2$, then for $w \in L$, $P_{\mathrm{acc}}(M, w) \ge 1 - \epsilon > 1/2$ and $P_{\mathrm{acc}}(M, w) + P_{\mathrm{rej}}(M, w) \le 1$, so $P_{\mathrm{acc}}(R, w) \ge P_{\mathrm{acc}}(M, w) \ge 1 - \epsilon$ (and symmetrically $P_{\mathrm{rej}}(R, w) \ge 1 - \epsilon$ for $w \notin L$), preserving (or strictly improving whenever $\alpha(w) > 0$) the error bound $\epsilon$.
2. **Exact Probability Preservation & Other Error Regimes:** Whenever $M$ halts with probability $1$ on $w$, $P_{\mathrm{acc}}(R, w) = P_{\mathrm{acc}}(M, w)$ identically. One-sided bounded-error and zero-error recognition are likewise preserved identically.
3. **Closure of Open Complexity Class Equalities:** Over arbitrary reals, polynomial-time computable reals, and rationals respectively:
   $$\mathrm{PostBS} = \mathrm{BPSPACE}_{\mathbb{R}}(1), \qquad \mathrm{PostrtBPSPACE}(1) = \mathrm{BPSPACE}(1), \qquad \mathrm{RPostBS} = \mathrm{BPSPACE}_{\mathbb{Q}}(1),$$
   resolving the open dotted inclusion in Yakaryılmaz & Say (*Fund. Inform.* **123** (2013), `arXiv:1111.3125`, Fig. 1, p. 16) and confirming the conjecture highlighted in Dimitrijevs & Yakaryılmaz (2018, `arXiv:1807.05169`, p. 1).
4. **Elementary Re-proof of Kaņeps (1991):** For any `2PFA` $M$ halting with probability $1$ on every $w$, converting the strict real-time `PostPFA` $R$ into a `1PFA` with cutpoint $\lambda \in (0, 1)$ (by sending `RESTART` to accept with probability $\lambda$ and reject with probability $1 - \lambda$) yields $P_{\mathrm{acc}}^{\mathrm{1PFA}}(w) > \lambda \iff P_{\mathrm{acc}}(M, w) > \lambda$, giving a completely elementary combinatorial proof of Kaņeps's stochasticity theorem (*Discrete Math. Appl.* **1** (1991), 405–421).

---

### 1.2 Proof of Theorem 1

If $q_0 \in Q_{\mathrm{acc}}$ (resp. $Q_{\mathrm{rej}}$), then $M$ accepts (resp. rejects) every $w \in \Sigma^*$ with probability $1$, trivially matched by a 2-state deterministic $\mathrm{1PFA}^{\circlearrowleft}$. Assume henceforth $q_0 \in Q_{\mathrm{non}}$.

Fix an input $w \in \Sigma^*$ with tape $\tilde{w} = \not\text{c} w \$$ of length $L = |w| + 2$. Form the layered configuration graph $G_w$ with vertex set
$$V(G_w) = \bigsqcup_{i=0}^{L-1} V_i, \qquad V_i = Q_{\mathrm{non}} \times \{i\},$$
and absorbing sinks $\{\mathsf{ACC}, \mathsf{REJ}\}$. For each $u = (q, i) \in V_i$ scanning $\sigma = \tilde{w}_i$, lump all halting transitions into
$$a_u := \sum_{q' \in Q_{\mathrm{acc}},\, d} \delta(q, \sigma, q', d), \qquad r_u := \sum_{q' \in Q_{\mathrm{rej}},\, d} \delta(q, \sigma, q', d),$$
and for each $v = (q', i + d) \in V_{i+d}$ ($d \in \{-1, 0, +1\}$ with $0 \le i + d < L$) set $p(u, v) := \delta(q, \sigma, q', d)$ (and $p(u, v) = 0$ for all other $v \in V(G_w)$). Then for every $u \in V(G_w)$, $\sum_{v \in V(G_w)} p(u, v) + a_u + r_u = 1$.

#### Step 1: Weighted Directed Matrix-Tree and Cramer Numerator Identities

Let $U \subseteq V(G_w)$ be any nonempty subset ($|U| = m$). For each $u \in U$, define its exit-to-complement ("loop") probability $\ell_u := \sum_{v \in V(G_w) \setminus U} p(u, v)$, so that
$$\sum_{v \in U} p(u, v) + a_u + r_u + \ell_u = 1 \qquad (\forall u \in U).$$
Let $P_U$ be the $m \times m$ matrix $(p(u, v))_{u, v \in U}$, and set $M_U := I_m - P_U$. For any functional map $f : U \to U \cup \{\mathsf{ACC}, \mathsf{REJ}, \mathsf{LOOP}\}$, define its weight $\mathrm{wt}(f) := \prod_{u \in U} w(u, f(u))$ where $w(u, v) = p(u, v)$ ($v \in U$), $w(u, \mathsf{ACC}) = a_u$, $w(u, \mathsf{REJ}) = r_u$, and $w(u, \mathsf{LOOP}) = \ell_u$. Call $f$ **acyclic** (a *spanning in-forest rooted at $\{\mathsf{ACC}, \mathsf{REJ}, \mathsf{LOOP}\}$*) if its directed functional graph $(U \cup \{\mathsf{ACC}, \mathsf{REJ}, \mathsf{LOOP}\}, \{(u, f(u)) : u \in U\})$ contains no directed cycle (including no self-loop $f(u) = u$). For any acyclic $f$ and any $u \in U$, repeatedly applying $f$ terminates at a unique root $\mathrm{root}_f(u) \in \{\mathsf{ACC}, \mathsf{REJ}, \mathsf{LOOP}\}$.

> **Lemma 1 (Weighted Directed Matrix-Tree Identity, allowing arbitrary self-loops $p(u, u) \ge 0$).**
> $$\det(I_m - P_U) \;=\; \sum_{\substack{f : U \to U \cup \{\mathsf{ACC}, \mathsf{REJ}, \mathsf{LOOP}\} \\ f \text{ acyclic}}} \mathrm{wt}(f) \;\ge\; 0.$$

*Proof.* Observe that for every $u \in U$, the diagonal entry is
$$(M_U)_{uu} = 1 - p(u, u) = \sum_{y \in (U \cup \{\mathsf{ACC}, \mathsf{REJ}, \mathsf{LOOP}\}) \setminus \{u\}} w(u, y),$$
while every off-diagonal entry is $(M_U)_{uv} = -w(u, v)$ ($u \neq v$). Expanding $\det(M_U) = \sum_{\pi \in S_U} \mathrm{sgn}(\pi) \prod_{u \in U} (M_U)_{u, \pi(u)}$ and expanding each diagonal sum $(M_U)_{uu}$ (for fixed points $\pi(u) = u$) yields pairs $(\pi, f)$ where:

1. $f : U \to U \cup \{\mathsf{ACC}, \mathsf{REJ}, \mathsf{LOOP}\}$ has no $1$-cycles ($f(u) \neq u$ for all $u \in U$), and
2. for every moved element $\pi(u) \neq u$, we have $f(u) = \pi(u) \in U \setminus \{u\}$; hence every non-trivial cycle of $\pi$ (length $\ge 2$) is a directed cycle of $f$.

If $\pi$ moves $k(\pi)$ vertices partitioned into $c(\pi)$ disjoint cycles of length $\ge 2$, then $\mathrm{sgn}(\pi) = (-1)^{k(\pi) - c(\pi)}$, while the $k(\pi)$ off-diagonal minus signs contribute $(-1)^{k(\pi)}$, giving combined sign $(-1)^{c(\pi)}$. Because every vertex in $U$ has out-degree $1$ under $f$, the set $\mathcal{C}(f)$ of directed cycles of $f$ (all of length $\ge 2$) is pairwise vertex-disjoint. Thus, for a fixed $f$ with no $1$-cycles, the permutations $\pi$ compatible with $f$ correspond bijectively to subsets $\mathcal{S} \subseteq \mathcal{C}(f)$ (taking $\pi$ to act as $f$ on cycles in $\mathcal{S}$ and as the identity outside $\mathcal{S}$, so $c(\pi) = |\mathcal{S}|$). Grouping by $f$:
$$\det(M_U) = \sum_{\substack{f \\ \forall u,\, f(u) \neq u}} \mathrm{wt}(f) \sum_{\mathcal{S} \subseteq \mathcal{C}(f)} (-1)^{|\mathcal{S}|} = \sum_{\substack{f \\ \mathcal{C}(f) = \emptyset,\, \forall u\, f(u) \neq u}} \mathrm{wt}(f) = \sum_{f \text{ acyclic}} \mathrm{wt}(f) \ge 0. \qquad \square$$

> **Lemma 2 (Cramer Numerator Identity).**
> Fix $u_0 \in U$, and let $M_U^{(u_0 \leftarrow a_U)}$ (resp. $M_U^{(u_0 \leftarrow r_U)}$) be obtained from $M_U = I_m - P_U$ by replacing column $u_0$ with the vector $a_U = (a_u)_{u \in U}$ (resp. $r_U = (r_u)_{u \in U}$). Then:
> $$\det\!\left(M_U^{(u_0 \leftarrow a_U)}\right) = \sum_{\substack{f \text{ acyclic} \\ \mathrm{root}_f(u_0) = \mathsf{ACC}}} \mathrm{wt}(f), \qquad \det\!\left(M_U^{(u_0 \leftarrow r_U)}\right) = \sum_{\substack{f \text{ acyclic} \\ \mathrm{root}_f(u_0) = \mathsf{REJ}}} \mathrm{wt}(f).$$

*Proof.* Expand $\det(M_U^{(u_0 \leftarrow a_U)}) = \sum_{\pi \in S_U} \mathrm{sgn}(\pi) \prod_{u \in U} (M_U^{(u_0 \leftarrow a_U)})_{u, \pi(u)}$. For any $\pi \in S_U$, let $(u_0, u_1, \dots, u_{t-1})$ ($t \ge 1$, distinct vertices in $U$) be the cycle of $\pi$ containing $u_0$, so $\pi(u_j) = u_{j+1}$ for $0 \le j \le t-2$ and $\pi(u_{t-1}) = u_0$.

- For $0 \le j \le t-2$: $(M_U^{(u_0 \leftarrow a_U)})_{u_j, u_{j+1}} = -w(u_j, u_{j+1})$ (sign $-1$, sets $f(u_j) = u_{j+1}$).
- For $j = t-1$: $(M_U^{(u_0 \leftarrow a_U)})_{u_{t-1}, u_0} = +a_{u_{t-1}} = +w(u_{t-1}, \mathsf{ACC})$ (sign $+1$, sets $f(u_{t-1}) = \mathsf{ACC}$).
- The cycle $(u_0, \dots, u_{t-1})$ contributes permutation sign $(-1)^{t-1}$ and $(t-1)$ off-diagonal minus signs, for a net sign of $(-1)^{t-1} (-1)^{t-1} (+1) = +1$.
- On $U \setminus \{u_0, \dots, u_{t-1}\}$, every entry of $M_U^{(u_0 \leftarrow a_U)}$ agrees with $M_U$, so expanding fixed-point diagonals and grouping by $f$ as in Lemma 1 yields:
  - $f$ has no $1$-cycles and follows the simple path $u_0 \to u_1 \to \dots \to u_{t-1} \to \mathsf{ACC}$ (uniquely determining the cycle of $\pi$ containing $u_0$, and holding iff $\mathrm{root}_f(u_0) = \mathsf{ACC}$ when $f$ is acyclic),
  - the remaining non-trivial cycles of $\pi$ form an arbitrary subset $\mathcal{S} \subseteq \mathcal{C}(f)$ (necessarily disjoint from $\{u_0, \dots, u_{t-1}\}$) with sign $(-1)^{|\mathcal{S}|}$.

Summing $\sum_{\mathcal{S} \subseteq \mathcal{C}(f)} (-1)^{|\mathcal{S}|} = \mathbf{1}[\mathcal{C}(f) = \emptyset]$ leaves exactly the acyclic $f$ with $\mathrm{root}_f(u_0) = \mathsf{ACC}$, each with sign $+1$. The $\mathsf{REJ}$ identity is identical. $\square$

---

#### Step 2: Block-Triangular Closed Trap-Set Factorization

Call a subset $T \subseteq V(G_w)$ **closed** if no positive-probability transition leaves $T$, i.e., for every $u \in T$:
$$a_u = 0, \qquad r_u = 0, \qquad \text{and} \qquad \forall v \in V(G_w) \setminus T,\; p(u, v) = 0.$$
Define the **maximal trap set** $T(w) \subseteq V(G_w)$ to be the set of all vertices from which $\{\mathsf{ACC}, \mathsf{REJ}\}$ is unreachable via positive-probability edges, and set $U_{\mathrm{halt}}(w) := V(G_w) \setminus T(w)$.

> **Lemma 3 (Trap-Set Factorization).**
> Assume $P_{\mathrm{acc}}(M, w) + P_{\mathrm{rej}}(M, w) > 0$, so $u_0 := (q_0, 0) \in U_{\mathrm{halt}}(w)$. Then:
> 1. $T(w)$ is closed with $u_0 \notin T(w)$, and **every** closed subset $T \subseteq V(G_w)$ satisfies $T \subseteq T(w)$.
> 2. $I - P_{U_{\mathrm{halt}}(w)}$ is invertible with $\det(I - P_{U_{\mathrm{halt}}(w)}) > 0$, and the exact halting probabilities satisfy
>    $$\det\!\left(M_{U_{\mathrm{halt}}(w)}^{(u_0 \leftarrow a)}\right) = \det(I - P_{U_{\mathrm{halt}}(w)}) \cdot P_{\mathrm{acc}}(M, w), \qquad \det\!\left(M_{U_{\mathrm{halt}}(w)}^{(u_0 \leftarrow r)}\right) = \det(I - P_{U_{\mathrm{halt}}(w)}) \cdot P_{\mathrm{rej}}(M, w).$$
> 3. For **every** closed subset $T \subseteq V(G_w)$ (writing $U = V(G_w) \setminus T$ and $R = T(w) \setminus T$):
>    $$\det\!\left(M_U^{(u_0 \leftarrow a_U)}\right) = \det\!\left(M_{U_{\mathrm{halt}}(w)}^{(u_0 \leftarrow a)}\right) \cdot \det(I - P_R), \qquad \det\!\left(M_U^{(u_0 \leftarrow r_U)}\right) = \det\!\left(M_{U_{\mathrm{halt}}(w)}^{(u_0 \leftarrow r)}\right) \cdot \det(I - P_R),$$
>    where $\det(I - P_R) \ge 0$ for all closed $T$, and $\det(I - P_\emptyset) = 1 > 0$ at $T = T(w)$.

*Proof.*

1. Any positive-probability edge from $T(w)$ into $U_{\mathrm{halt}}(w) \cup \{\mathsf{ACC}, \mathsf{REJ}\}$ would yield a positive-probability path from $T(w)$ to $\{\mathsf{ACC}, \mathsf{REJ}\}$, contradiction; hence $T(w)$ is closed. Conversely, from any vertex in a closed set $T$, no walk of positive probability can ever leave $T$ or reach $\{\mathsf{ACC}, \mathsf{REJ}\}$, so $T \subseteq T(w)$.
2. Every $u \in U_{\mathrm{halt}}(w)$ reaches $\{\mathsf{ACC}, \mathsf{REJ}\}$ in at most $m_0 = |U_{\mathrm{halt}}(w)|$ steps with probability $\ge \gamma > 0$; thus every row sum of $P_{U_{\mathrm{halt}}(w)}^{m_0}$ is at most $1 - \gamma < 1$, whence $\rho(P_{U_{\mathrm{halt}}(w)}) < 1$ and $I - P_{U_{\mathrm{halt}}(w)}$ is invertible. Since $\det(I - P_{U_{\mathrm{halt}}(w)}) \ge 0$ by Lemma 1 and is nonzero, $\det(I - P_{U_{\mathrm{halt}}(w)}) > 0$. By first-step Markov analysis (and $h_a(u) = h_r(u) = 0$ on $T(w)$), the exact acceptance and rejection probability vectors on $U_{\mathrm{halt}}(w)$ are the unique solutions of $(I - P_{U_{\mathrm{halt}}(w)}) h_a = a_{U_{\mathrm{halt}}(w)}$ and $(I - P_{U_{\mathrm{halt}}(w)}) h_r = r_{U_{\mathrm{halt}}(w)}$; Cramer's rule gives (2).
3. Partition $U = U_{\mathrm{halt}}(w) \sqcup R$ where $R = T(w) \setminus T$. Since $R \subseteq T(w)$, no positive-probability edge goes from $R$ to $U_{\mathrm{halt}}(w) \cup \{\mathsf{ACC}, \mathsf{REJ}\}$. Thus in the block ordering $(U_{\mathrm{halt}}(w), R)$:
   $$M_U = \begin{pmatrix} M_{U_{\mathrm{halt}}(w)} & -P_{U_{\mathrm{halt}}(w), R} \\ 0 & I - P_R \end{pmatrix}, \qquad a_U = \begin{pmatrix} a_{U_{\mathrm{halt}}(w)} \\ 0 \end{pmatrix}, \qquad r_U = \begin{pmatrix} r_{U_{\mathrm{halt}}(w)} \\ 0 \end{pmatrix}.$$
   Replacing column $u_0 \in U_{\mathrm{halt}}(w)$ by $a_U$ (or $r_U$) preserves the bottom-left zero block, so the determinant factors as $\det(M_{U_{\mathrm{halt}}(w)}^{(u_0 \leftarrow a)}) \cdot \det(I - P_R)$ (and identically for $r$). By Lemma 1 applied to $R$, $\det(I - P_R) \ge 0$ (with $\det(I - P_\emptyset) = 1$ when $T = T(w)$). $\square$

---

#### Step 3: Bounded-Pathwidth One-Way DP Realization as a Strict Real-Time $\mathrm{1PFA}^{\circlearrowleft}$

We construct the strict real-time $\mathrm{1PFA}^{\circlearrowleft}$ $R$ that reads $\tilde{w} = \not\text{c} w \$$ from left to right ($i = 0, 1, \dots, L-1$), sampling a random pair $(T, f)$ layer by layer and surviving to accept/reject at $\$$ **if and only if** $T$ is closed with $u_0 \notin T$, $f$ is acyclic on $U = V(G_w) \setminus T$, and $\mathrm{root}_f(u_0) \in \{\mathsf{ACC}, \mathsf{REJ}\}$.

**State space of $R$:**

- Initial state `INIT`, absorbing dead state `DEAD`, halting/restarting states $\{q_{\mathrm{acc}}, q_{\mathrm{rej}}, q_{\mathrm{restart}}\}$ (5 special states).
- Active boundary states $\mathrm{st} = (T_{\mathrm{prev}}, \mathrm{req}, \pi, \tau)$, where:
  - $T_{\mathrm{prev}} \subseteq Q_{\mathrm{non}}$ ($2^{s'}$ choices): the guessed trap vertices in the previous layer $V_{i-1}$;
  - $\mathrm{req} \subseteq Q_{\mathrm{non}}$ ($2^{s'}$ choices): the vertices in $V_i$ that have an incoming positive-probability right-edge from $T_{\mathrm{prev}}$ (and therefore **must** lie in $T_i$);
  - $\pi : Q_{\mathrm{non}} \setminus T_{\mathrm{prev}} \to Q_{\mathrm{non}} \cup \{\mathsf{ACC}, \mathsf{REJ}, \mathsf{LOOP}\}$ ($(s'+3)^{s' - |T_{\mathrm{prev}}|}$ choices): the exit-target map of prefix $U_{\le i-1}$;
  - $\tau \in Q_{\mathrm{non}} \cup \{\mathsf{ACC}, \mathsf{REJ}\}$ ($s'+2$ choices): the current exit target of $u_0 = (q_0, 0)$ out of prefix $U_{\le i-1}$.

Total state count:
$$|Q_R| = 5 + 2^{s'}(s'+2) \sum_{k=0}^{s'} \binom{s'}{k} (s'+3)^{s' - k} = 5 + 2^{s'}(s'+2)(s'+4)^{s'}.$$

**Transitions of $R$ on scanning $\sigma = \tilde{w}_i$ at position $i \in \{0, \dots, L-1\}$:**

- From `DEAD`: on $\sigma \neq \$$, move right (`+1`) staying in `DEAD` w.p. $1$; on $\sigma = \$$, enter $q_{\mathrm{restart}}$ w.p. $1$.
- From `INIT` (treated as $(T_{\mathrm{prev}} = \emptyset, \mathrm{req} = \emptyset, \pi = \emptyset, \tau = q_0)$ on $\sigma = \not\text{c}$) or from any active state $\mathrm{st} = (T_{\mathrm{prev}}, \mathrm{req}, \pi, \tau)$:
  1. **Guess $T_i \subseteq Q_{\mathrm{non}}$ uniformly at random** (each subset with probability $2^{-s'}$).
  2. **Check local closedness of $T_i$:**
     - If $\sigma = \not\text{c}$ and $q_0 \in T_0$: discard.
     - If $\mathrm{req} \not\subseteq T_i$: discard.
     - If any $q \in T_i$ has $a_{(q, i)} > 0$, or $r_{(q, i)} > 0$, or a positive-probability stay-edge to $Q_{\mathrm{non}} \setminus T_i$, or a positive-probability left-edge to $Q_{\mathrm{non}} \setminus T_{\mathrm{prev}}$: discard.
     - Whenever discarded, route the entire probability mass $2^{-s'}$ of that $T_i$ to `DEAD` (moving `+1`) if $\sigma \neq \$$, or to $q_{\mathrm{restart}}$ if $\sigma = \$$.
  3. **If $T_i$ passes closedness:** set $U_i := Q_{\mathrm{non}} \setminus T_i$, and let $\mathrm{req}_{\mathrm{next}} \subseteq Q_{\mathrm{non}}$ be the set of all $q' \in Q_{\mathrm{non}}$ reachable by a positive-probability right-edge from some $q \in T_i$. (Note: on $\sigma = \$$, no right-edges exist, so $\mathrm{req}_{\mathrm{next}} = \emptyset$ automatically.)
  4. **Independently for each $q \in U_i$, sample one outgoing target $e_q$** from the exact distribution of $M$ at $(q, \sigma)$:
     $$\Pr[e_q = \mathsf{ACC}] = a_{(q, i)}, \quad \Pr[e_q = \mathsf{REJ}] = r_{(q, i)}, \quad \Pr[e_q = (q', d)] = \delta(q, \sigma, q', d).$$
     Since each distribution sums to $1$, the joint product probability $\prod_{q \in U_i} \Pr[e_q]$ sums to $1$ over all tuples $(e_q)_{q \in U_i}$ (empty product $= 1$ when $U_i = \emptyset$). Thus the total outgoing probability from $\mathrm{st}$ on $\sigma$ is **identically $\sum_{T_i} 2^{-s'} \cdot 1 = 1$** (stochastic).
  5. **Contract left-exits via $\pi$ and test acyclicity on $U_i$:** define the deterministic contracted map $\phi : U_i \to U_i \cup (\text{NEXT} \times Q_{\mathrm{non}}) \cup \{\mathsf{ACC}, \mathsf{REJ}, \mathsf{LOOP}\}$ by:
     - if $e_q \in \{\mathsf{ACC}, \mathsf{REJ}\}$, $\phi(q) = e_q$;
     - if $e_q = (q', +1)$, $\phi(q) = (\text{NEXT}, q')$;
     - if $e_q = (q', 0)$, $\phi(q) = \mathsf{LOOP}$ if $q' \in T_i$ else $q' \in U_i$;
     - if $e_q = (q', -1)$, then if $q' \in T_{\mathrm{prev}}$ set $\phi(q) = \mathsf{LOOP}$; otherwise follow $y = \pi(q')$: if $y \in \{\mathsf{ACC}, \mathsf{REJ}, \mathsf{LOOP}\}$ set $\phi(q) = y$, if $y \in T_i$ set $\phi(q) = \mathsf{LOOP}$, and if $y \in U_i$ set $\phi(q) = y$.
     Check deterministically whether $\phi$ has a directed cycle inside $U_i$ (including $1$-cycles $\phi(q) = q$).
     - If $\phi$ has a cycle: route this tuple's mass $2^{-s'} \prod_{q \in U_i} \Pr[e_q]$ to `DEAD` (`+1`) if $\sigma \neq \$$, or to $q_{\mathrm{restart}}$ if $\sigma = \$$.
     - Otherwise, for each $q \in U_i$ let $\pi_{\mathrm{next}}(q) \in Q_{\mathrm{non}} \cup \{\mathsf{ACC}, \mathsf{REJ}, \mathsf{LOOP}\}$ be the unique exit target reached by iterating $\phi$ from $q$ (stripping the `NEXT` tag). Update $\tau_{\mathrm{next}}$: if $\tau \in \{\mathsf{ACC}, \mathsf{REJ}\}$ then $\tau_{\mathrm{next}} = \tau$; if $\tau \in T_i$ then $\tau_{\mathrm{next}} = \mathsf{LOOP}$; if $\tau \in U_i$ then $\tau_{\mathrm{next}} = \pi_{\mathrm{next}}(\tau)$.
  6. **Route probability mass:**
     - If $\sigma \neq \$$: if $\tau_{\mathrm{next}} = \mathsf{LOOP}$, send to `DEAD` (`+1`); otherwise send to active state $(T_i, \mathrm{req}_{\mathrm{next}}, \pi_{\mathrm{next}}, \tau_{\mathrm{next}})$ moving right (`+1`).
     - If $\sigma = \$$: since no right-moves occur at $\$$, $\tau_{\mathrm{next}} \in \{\mathsf{ACC}, \mathsf{REJ}, \mathsf{LOOP}\}$; send to $q_{\mathrm{acc}}$ if $\tau_{\mathrm{next}} = \mathsf{ACC}$, to $q_{\mathrm{rej}}$ if $\tau_{\mathrm{next}} = \mathsf{REJ}$, and to $q_{\mathrm{restart}}$ if $\tau_{\mathrm{next}} = \mathsf{LOOP}$.

#### Step 4: Exact Inductive Bijection and Completion of Proof

For any sequence of choices $(T_0, f_0), \dots, (T_i, f_i)$ on layers $0 \dots i$, let $T_{\le i} = \bigcup_{j=0}^i (T_j \times \{j\})$, $U_{\le i} = \bigcup_{j=0}^i (U_j \times \{j\})$, and let $H_{\le i}$ be the functional graph on $U_{\le i} \cup (Q_{\mathrm{non}} \times \{i+1\}) \cup \{\mathsf{ACC}, \mathsf{REJ}, \mathsf{LOOP}\}$ induced by $f_{\le i}$ (redirecting edges landing in $T_{\le i}$ to $\mathsf{LOOP}$ and treating $Q_{\mathrm{non}} \times \{i+1\}$ as sinks).

**Inductive Invariant (at $i = 0, \dots, L-1$):** A choice sequence survives into active state $(T_i, \mathrm{req}_{i+1}, \pi_i, \tau_i)$ (or at $i = L-1$, into $q_{\mathrm{acc}} / q_{\mathrm{rej}}$) if and only if:

1. $u_0 \notin T_{\le i}$, no positive-probability edge leaves $T_{\le i}$ to $U_{\le i} \cup \{\mathsf{ACC}, \mathsf{REJ}\}$, and $\mathrm{req}_{i+1}$ is the set of right-neighbors of $T_i$;
2. $H_{\le i}$ is acyclic;
3. $\pi_i(q)$ is the unique sink of $H_{\le i}$ reached from $(q, i)$ for every $q \in U_i$;
4. $\tau_i \neq \mathsf{LOOP}$ is the unique sink of $H_{\le i}$ reached from $u_0 = (q_0, 0)$.

*Inductive verification:*

- **Closedness:** Because edges of $G_w$ only step by $d \in \{-1, 0, +1\}$, no edge leaves $T_{\le i}$ to $U_{\le i} \cup \{\mathsf{ACC}, \mathsf{REJ}\}$ iff no edge left $T_{\le i-1}$ to $U_{\le i-1} \cup \{\mathsf{ACC}, \mathsf{REJ}\}$, $\mathrm{req}_i \subseteq T_i$ (blocking right-edges from $T_{i-1}$ to $U_i$), and $T_i$ has no halting edges, no stay-edges to $U_i$, and no left-edges to $U_{i-1}$.
- **Acyclicity & exits:** Assuming $H_{\le i-1}$ is acyclic with exit map $\pi_{i-1}$, any directed cycle in $H_{\le i}$ must visit $U_i$. Every maximal segment of a walk between consecutive visits to $U_i$ either takes a stay-edge inside $U_i$ or steps left to $(q', i-1) \in U_{i-1}$ and follows $H_{\le i-1}$ to its unique exit $\pi_{i-1}(q')$. Thus $H_{\le i}$ is acyclic **iff** the contracted functional map $\phi$ on $U_i$ is acyclic, and when acyclic, iterating $\phi$ produces the exact sinks $\pi_i$ and $\tau_i$ of $H_{\le i}$.

At $i = L-1$ ($\sigma = \$$), since no right-edges exist at $\$$, $T = T_{\le L-1}$ satisfies the invariant iff $T$ is a closed subset of $V(G_w)$ with $u_0 \notin T$, $H_{\le L-1}$ is acyclic iff $f$ is an acyclic spanning in-forest on $U = V(G_w) \setminus T$, and $\tau_{L-1} = \mathrm{root}_f(u_0) \in \{\mathsf{ACC}, \mathsf{REJ}\}$. Crucially, because $R$ waits until $\$$ before accepting or rejecting (even if $\tau_i \in \{\mathsf{ACC}, \mathsf{REJ}\}$ early), **every** surviving run encodes a complete valid pair $(T, f)$ across all $L$ layers with exact probability $2^{-s' L} \mathrm{wt}(f)$.

Combining Lemmas 2 and 3, the single-round acceptance and rejection probabilities of $R$ on $w$ are:
$$p_{\mathrm{acc}}(R, w) = \sum_{\substack{T \text{ closed} \\ u_0 \notin T}} 2^{-s' L} \sum_{\substack{f \text{ acyclic on } V \setminus T \\ \mathrm{root}_f(u_0) = \mathsf{ACC}}} \mathrm{wt}(f) = \sum_{\substack{T \text{ closed} \\ u_0 \notin T}} 2^{-s' L} \det\!\left(M_{V \setminus T}^{(u_0 \leftarrow a)}\right) = C(w) \cdot P_{\mathrm{acc}}(M, w),$$
$$p_{\mathrm{rej}}(R, w) = \sum_{\substack{T \text{ closed} \\ u_0 \notin T}} 2^{-s' L} \det\!\left(M_{V \setminus T}^{(u_0 \leftarrow r)}\right) = C(w) \cdot P_{\mathrm{rej}}(M, w),$$
where the common normalization factor is
$$C(w) := 2^{-s' L} \det\!\left(I - P_{U_{\mathrm{halt}}(w)}\right) \sum_{\substack{T \text{ closed} \\ u_0 \notin T}} \det\!\left(I - P_{T(w) \setminus T}\right) \;\ge\; 2^{-s' L} \det\!\left(I - P_{U_{\mathrm{halt}}(w)}\right) \cdot 1 \;>\; 0$$
(strictly positive because every summand $\det(I - P_{T(w) \setminus T}) \ge 0$ by Lemma 1, and the term $T = T(w)$ equals $\det(I_\emptyset) = 1$). Since $P_{\mathrm{acc}}(M, w) + P_{\mathrm{rej}}(M, w) > 0$, we obtain $p_{\mathrm{acc}}(R, w) + p_{\mathrm{rej}}(R, w) = C(w)(P_{\mathrm{acc}}(M, w) + P_{\mathrm{rej}}(M, w)) > 0$, and $C(w)$ cancels identically in Lemma 1 of `dmtcs.509`:
$$P_{\mathrm{acc}}(R, w) = \frac{p_{\mathrm{acc}}(R, w)}{p_{\mathrm{acc}}(R, w) + p_{\mathrm{rej}}(R, w)} = \frac{P_{\mathrm{acc}}(M, w)}{P_{\mathrm{acc}}(M, w) + P_{\mathrm{rej}}(M, w)}. \qquad \blacksquare$$

---

## Part II. Partial Resolution of Q1: Exterior-Algebra `1GFA` & Rational Unitary Dilation for `2QCFA` $\to$ `1QFA↻`

### 2.1 Superoperator Encoding and Nonnegativity of $\det(I - \Pi_S T_w \Pi_S)$

Let $M = (Q, S, \Sigma, \Theta, \delta, q_0, s_0, S_{\mathrm{acc}}, S_{\mathrm{rej}})$ be any `2QCFA` (`dmtcs.509`, §2.1, p. 23; more generally allowing arbitrary Kraus superoperators as in `arXiv:2508.21020`, §2) with $k = |Q|$ quantum basis states and $d = |S_{\mathrm{non}}|$ non-halting classical states ($S_{\mathrm{non}} = S \setminus (S_{\mathrm{acc}} \cup S_{\mathrm{rej}})$, $s_0 \in S_{\mathrm{non}}$).

Represent the real vector space $\mathrm{Herm}(\mathbb{C}^k) \cong \mathbb{R}^{k^2}$ in the explicit unnormalized Hermitian basis:
$$|a\rangle\langle a| \;(1 \le a \le k), \qquad |a\rangle\langle b| + |b\rangle\langle a|, \qquad i(|a\rangle\langle b| - |b\rangle\langle a|) \;(1 \le a < b \le k).$$
**Rationality property:** Whenever every Kraus/unitary/measurement matrix $E$ of $M$ has entries in $\mathbb{Q}[i]$ (in particular, $\mathbb{Q}$), the conjugation map $X \mapsto E X E^\dagger$ has **exact rational entries in $M_{k^2}(\mathbb{Q})$** (no $\sqrt{2}$ factors), and $\mathrm{tr}(X)$ is the sum of the first $k$ coordinates.

On input tape $\tilde{w} = \not\text{c} w \$$ of length $L = |w| + 2$, the unnormalized state of $M$ before halting lives in
$$\mathcal{V}_w := \bigoplus_{i=0}^{L-1} \bigoplus_{s \in S_{\mathrm{non}}} \mathrm{Herm}(\mathbb{C}^k) \;\cong\; \mathbb{R}^{r L}, \qquad r := d k^2.$$
The one-step evolution superoperator $T_w : \mathbb{R}^{rL} \to \mathbb{R}^{rL}$ is **block-tridiagonal** with $r \times r$ blocks $(C_i, B_i, A_i)$ (left, stay, right maps out of column-block $i$, with $C_0 = 0, A_{L-1} = 0$) and halting trace functionals $a_i^T, r_i^T \in \mathbb{R}^{1 \times r}$ depending **only** on the single tape symbol $\sigma = \tilde{w}_i$. The initial state $z_0 \in \mathbb{R}^{rL}$ is supported solely in layer $0$, encoding $|q_0\rangle\langle q_0|$ at classical state $s_0$.

> **Lemma 4 (Trace-Norm Contractivity & Determinant Nonnegativity).**
> For any subset of classical configurations $W \subseteq S_{\mathrm{non}} \times \{0, \dots, L-1\}$, let $\Pi_W$ be the coordinate projection onto $\mathcal{V}_W = \bigoplus_{(s, i) \in W} \mathrm{Herm}(\mathbb{C}^k)$ and $\mathcal{E}_W := \Pi_W T_w \Pi_W$. Then:
> 1. The $\mathbb{C}$-linear extension of $\mathcal{E}_W$ to $\bigoplus_{(s,i) \in W} M_k(\mathbb{C})$ satisfies $\|\mathcal{E}_W(Z)\|_1 \le \|Z\|_1$ for all $Z$, hence every eigenvalue $\lambda \in \mathbb{C}$ of $\mathcal{E}_W$ satisfies $|\lambda| \le 1$.
> 2. $\det(I - \mathcal{E}_W) \ge 0$, with $\det(I - \mathcal{E}_W) > 0 \iff 1 \notin \mathrm{spec}(\mathcal{E}_W)$.
> 3. Every eigenvalue $\lambda = 1$ of $\mathcal{E}_W$ is semisimple ($\operatorname{index}_0(I - \mathcal{E}_W) \le 1$).

*Proof.*

1. $\mathcal{E}_W$ is a trace-non-increasing CP map $\mathcal{E}_W(Z) = \sum_\alpha K_\alpha Z K_\alpha^\dagger$ with $\sum_\alpha K_\alpha^\dagger K_\alpha \le I$. Writing polar decomposition $Z = U|Z| = A B$ ($A = U|Z|^{1/2}$, $B = |Z|^{1/2}$, $\|A\|_2 = \|B\|_2 = \sqrt{\|Z\|_1}$), for any unitary $V$, Cauchy–Schwarz gives
   $$|\mathrm{tr}(V \mathcal{E}_W(Z))| = \left|\sum_\alpha \mathrm{tr}\bigl((V K_\alpha A)(B K_\alpha^\dagger)\bigr)\right| \le \sqrt{\mathrm{tr}\!\left(A^\dagger \Bigl(\sum_\alpha K_\alpha^\dagger K_\alpha\Bigr) A\right)} \sqrt{\mathrm{tr}\!\left(B \Bigl(\sum_\alpha K_\alpha^\dagger K_\alpha\Bigr) B^\dagger\right)} \le \|Z\|_1.$$
   Taking $\sup_V$ yields $\|\mathcal{E}_W(Z)\|_1 \le \|Z\|_1$, so $\rho(\mathcal{E}_W) \le 1$.
2. Because $\mathcal{E}_W$ is a real operator on $\mathcal{V}_W$, its non-real eigenvalues occur in conjugate pairs $\{\lambda, \bar{\lambda}\}$ with $(1-\lambda)(1-\bar{\lambda}) = |1-\lambda|^2 > 0$, while real eigenvalues lie in $[-1, 1]$ with $1 - \lambda \ge 0$. Hence $\det(I - \mathcal{E}_W) \ge 0$.
3. Because $\|\mathcal{E}_W^t\|_{1 \to 1} \le 1$ uniformly for all $t \ge 0$, $\mathcal{E}_W$ cannot have a Jordan block of size $\ge 2$ for any $|\lambda| = 1$. $\square$

### 2.2 Structure of the Quantum Dark Subspace and Exterior-Algebra `1GFA`

Let $H_w := I - \sum_\alpha K_\alpha^\dagger K_\alpha \ge 0$ be the one-step halting POVM element on $\mathcal{H}_{\mathrm{tot}} = \bigoplus_{i=0}^{L-1} \bigoplus_{s \in S_{\mathrm{non}}} \mathbb{C}^k$. A pure state $|\psi\rangle \in \mathcal{H}_{\mathrm{tot}}$ has zero probability of ever halting iff $H_w^{1/2} K_{\alpha_t} \cdots K_{\alpha_1} |\psi\rangle = 0$ for all $t \ge 0$ and all Kraus sequences. Because each Kraus operator of a `2QCFA` maps a single classical configuration $(s, i)$ to a single $(s', i')$, the **quantum dark (non-halting) subspace** decomposes as a classical direct sum:
$$\mathcal{D}(w) \;=\; \bigoplus_{i=0}^{L-1} \bigoplus_{s \in S_{\mathrm{non}}} \mathcal{D}_{s, i}(w), \qquad \mathcal{D}_{s, i}(w) \subseteq \mathbb{C}^k.$$
Call a classical configuration $(s, i)$ **classically trapped** if $\mathcal{D}_{s, i}(w) = \mathbb{C}^k$ (zero halting probability from every quantum state $\rho$ at $(s, i)$), and let $T_{\mathrm{cl}}(w) := \{(s, i) : \mathcal{D}_{s, i}(w) = \mathbb{C}^k\}$ and $U_{\mathrm{cl}}(w) := (S_{\mathrm{non}} \times \{0, \dots, L-1\}) \setminus T_{\mathrm{cl}}(w)$. We say $M$ has **no proper quantum dark subspace** on $w$ if $\mathcal{D}_{s, i}(w) \in \{\{0\}, \mathbb{C}^k\}$ for every $(s, i) \in S_{\mathrm{non}} \times \{0, \dots, L-1\}$. This strict condition implies two one-way consequences:
1. **$T_{\mathrm{cl}}(w)$ is classically closed:** no halting operator is nonzero on $T_{\mathrm{cl}}(w)$, and if a nonzero Kraus operator $K_\alpha$ mapped $(s, i) \in T_{\mathrm{cl}}(w)$ to $(s', i') \in U_{\mathrm{cl}}(w)$, then picking $|\psi\rangle \in \mathbb{C}^k = \mathcal{D}_{s, i}(w)$ with $K_\alpha |\psi\rangle \neq 0$ would yield a nonzero vector in $\mathcal{D}_{s', i'}(w)$, contradicting $\mathcal{D}_{s', i'}(w) = \{0\}$.
2. **$\rho(T_{w, U_{\mathrm{cl}}(w)}) < 1$, hence $\det(I - T_{w, U_{\mathrm{cl}}(w)}) > 0$:** if $\rho(T_{w, U_{\mathrm{cl}}(w)}) = 1$, then by Krein–Rutman (Perron–Frobenius for the proper cone $\bigoplus_{(s, i) \in U_{\mathrm{cl}}(w)} \mathrm{Pos}(\mathbb{C}^k)$) there exists a nonzero positive semidefinite $Z$ supported on $U_{\mathrm{cl}}(w)$ with $T_{w, U_{\mathrm{cl}}(w)}(Z) = Z$. Trace non-increase of $T_w$ yields
   $$0 \le \mathrm{tr}\!\left(T_{w, T_{\mathrm{cl}}(w) \leftarrow U_{\mathrm{cl}}(w)}(Z)\right) + \mathrm{tr}(H_w Z) \le \mathrm{tr}(Z) - \mathrm{tr}(T_{w, U_{\mathrm{cl}}(w)}(Z)) = 0,$$
   so both PSD operators vanish, whence $T_w^t(Z) = Z$ and $\mathrm{tr}(H_w T_w^t(Z)) = 0$ for all $t \ge 0$. Thus every nonzero $|\psi\rangle \in \mathrm{range}(Z_{s, i})$ lies in $\mathcal{D}_{s, i}(w)$, contradicting $\mathcal{D}_{s, i}(w) = \{0\}$. Hence $1 \notin \mathrm{spec}(T_{w, U_{\mathrm{cl}}(w)})$, and Lemma 4(2) gives $\det(I - T_{w, U_{\mathrm{cl}}(w)}) > 0$.

*(Remark: the converse fails — $\det(I - T_{w, U_{\mathrm{cl}}(w)}) > 0$ alone does not force $T_{\mathrm{cl}}(w)$ to be classically closed when some $(s, i) \in U_{\mathrm{cl}}(w)$ has a proper dark subspace. For example, with $k = 2$, stationary states $s_0$ measuring $\{|0\rangle \to \mathsf{ACC}, |1\rangle \to s_1\}$, $s_1$ measuring $\{|0\rangle \to s_2, |1\rangle \to s_0\}$, and $s_2$ applying $X \to s_0$, one has $\mathcal{D}_{s_0, i} = \mathrm{span}(|1\rangle)$, $\mathcal{D}_{s_1, i} = \mathbb{C}^2$, $\mathcal{D}_{s_2, i} = \mathrm{span}(|0\rangle)$, so $T_{w, U_{\mathrm{cl}}(w)}^2 = 0$ and $\det(I - T_{w, U_{\mathrm{cl}}(w)}) = 1 > 0$, yet $s_1 \in T_{\mathrm{cl}}(w)$ transitions into $s_0, s_2 \in U_{\mathrm{cl}}(w)$.)*

Notice this strict condition subsumes:

- every universally-halting `2QCFA` ($\mathcal{D}(w) = \{0\}$, $\det(I - T_w) > 0$),
- every `2QCFA` with arbitrary reachable or unreachable classical traps, and
- every `2QCFA` whose continuing loop measurements are rank-$1$ (including Ambainis–Watrous's `2QCFA`s for $L_{eq}, L_{\mathrm{pal}}$ and Remscrim's word-problem `2QCFA`s).

> **Lemma 5 (Exterior-Algebra Transfer Matrix & Lookahead-Free Coherent Trap Summation).**
> For any `2QCFA` $M$ ($r = d k^2$), there exists a finite-dimensional real weighted automaton (`1GFA`) (with exact rational matrices whenever $M$ has $\mathbb{Q}[i]$ amplitudes) computing three sign-normalized real series $\tilde{N}_a(w), \tilde{N}_r(w)$ (joint dimension $D \le 2^{2d+1} \binom{2r+1}{r+1}$; $2^{2d}\binom{2r+1}{r+1}$ each) and $\tilde{D}(w)$ (dimension $\le 2^{2d} \binom{2r}{r}$) such that:
> $$\tilde{N}_a(w) = \sum_{\substack{T \text{ classically closed} \\ (s_0, 0) \notin T}} N_a(T; w), \qquad \tilde{N}_r(w) = \sum_{\substack{T \text{ classically closed} \\ (s_0, 0) \notin T}} N_r(T; w), \qquad \tilde{D}(w) = \sum_{\substack{T \text{ classically closed} \\ (\text{all } T)}} \det(I - T_{w, V \setminus T}),$$
> where $N_a(T; w) := \det\begin{pmatrix} I - T_{w, V \setminus T} & -z_0 \\ a_{V \setminus T}^T & 0 \end{pmatrix}$ and $N_r(T; w) := \det\begin{pmatrix} I - T_{w, V \setminus T} & -z_0 \\ r_{V \setminus T}^T & 0 \end{pmatrix}$.

*Proof.*

1. **Block-lower-triangular column replacement (zero lookahead):** For any fixed classically closed subset $T = \bigcup_{i=0}^{L-1} (T_i \times \{i\})$ with $(s_0, 0) \notin T$, define the $rL \times rL$ matrix $\widetilde{M}(T)$ by taking $I - T_w$ and replacing **only the columns** belonging to $(s, i) \in T$ by the standard identity basis vectors $e^{(i)}_{s, \alpha}$ (and setting $\tilde{a}(T)^T, \tilde{r}(T)^T$ to $0$ on those columns), while leaving all columns in $U = V \setminus T$ **completely unmodified** (including their off-diagonal entries landing in rows of $T$). Ordering rows and columns as $(U, T)$ gives the block-lower-triangular matrix
   $$\widetilde{M}(T) = \begin{pmatrix} I - T_{w, U} & 0 \\ -T_{w, T \leftarrow U} & I_{|T| k^2} \end{pmatrix},$$
   whose Laplace expansion along every column in $T$ deletes both the column and row of $T$ with sign $+1$, giving identically
   $$\det\begin{pmatrix} \widetilde{M}(T) & -z_0 \\ \tilde{a}(T)^T & 0 \end{pmatrix} = N_a(T; w)$$
   (and symmetrically for $r$). Crucially, column-block $i$ of $\widetilde{M}(T)$ depends **strictly only on $T_i$** (no lookahead to $T_{i+1}$ or memory of $T_{i-1}$ for column entries).
2. **Exterior-algebra sweeping of bordered determinants:** Moving the extra column $-z_0$ to the front multiplies the bordered determinant by $(-1)^{rL}$. Order the rows as $(\text{block } 0, \dots, \text{block } L-1, e_*)$. Before processing column-block $i$, columns $-z_0$ and blocks $0 \dots i-1$ ($ri + 1$ columns) can never again touch row-blocks $0 \dots i-2$; hence those $r(i-1)$ rows must be saturated by the top form $\omega_{0..i-2}$, leaving an $(r+1)$-form in
   $$W := \bigwedge^{r+1}\!\left(\mathbb{R}^r_{\mathrm{prev}} \oplus \mathbb{R}^r_{\mathrm{cur}} \oplus \mathbb{R} e_*\right), \qquad \dim W = \binom{2r+1}{r+1}.$$
   Initializing at $\omega_{-1} \wedge (-z_0) \in W$, processing column-block $i$ wedges on the right with the $r$ columns of block $i$ in $\mathbb{R}^r_{i-1} \oplus \mathbb{R}^r_i \oplus \mathbb{R}^r_{i+1} \oplus \mathbb{R} e_*$, projects onto terms saturating $\omega_{i-1}$ at the front, and shifts indices by $-r$ back into $W$ — a purely linear map $\Phi(\sigma, T_i) : W \to W$.
3. **Sign normalization & coherent summation over classically closed $T$:** Scaling each step map $\Phi(\sigma, T_i)$ by $(-1)^r \in \{\pm 1\}$ multiplies the $L$-step product by $(-1)^{rL}$, canceling the column-reordering sign identically for **all** $r$ (both even and odd) and all $L = |w| + 2$. Tensor $W$ with the $2^{2d}$ classical-closedness tracking states $(T_{\mathrm{prev}}, \mathrm{req})$ (identical to Part I, using classical nonzero-Kraus adjacency: a classical edge $(s, i) \to (s', i+d)$ exists iff its $k^2 \times k^2$ block is nonzero). At symbol $\sigma = \tilde{w}_i$, sum the linear transitions over all $T_i \subseteq S_{\mathrm{non}}$ passing local closedness ($\mathrm{req} \subseteq T_i$, no halting/escaping edges from $T_i$, and $s_0 \notin T_0$ at $\not\text{c}$). After processing $\$$, reading the coefficient of $\omega_{L-1} \wedge e_*$ summed over $(T_{L-1}, \mathrm{req} = \emptyset)$ outputs $\tilde{N}_a(w)$ (and in a parallel copy, $\tilde{N}_r(w)$, doubling the dimension to $\le 2^{2d+1}\binom{2r+1}{r+1}$).
4. **Unbordered denominator series $\tilde{D}(w)$:** Omitting the extra column $-z_0$, the halting row $e_*$, and the restriction $s_0 \notin T_0$ at $\not\text{c}$, the exact same exterior-algebra sweep in $\bigwedge^r(\mathbb{R}^r_{\mathrm{prev}} \oplus \mathbb{R}^r_{\mathrm{cur}})$ (initialized at $\omega_{-1}$, reading $\omega_{L-1}$ at $\$$, no $(-1)^{rL}$ factor) computes $\det(\widetilde{M}_{\mathrm{unb}}(T)) = +\det(I - T_{w, V \setminus T})$ summed over *all* classically closed $T \subseteq V$, with dimension $\le 2^{2d}\binom{2r}{r}$ and exact $\mathbb{Q}$ entries whenever $M$ uses $\mathbb{Q}[i]$ amplitudes. $\square$

### 2.3 Zero-Square-Root Rational Unitary Dilation into $\mathrm{1QFA}^{\circlearrowleft}$

> **Lemma 6 (Purely Rational Orthogonal Unitary Dilation into $\mathrm{1QFA}^{\circlearrowleft}$).**
> Let $(e_0, \{M_\sigma\}_{\sigma \in \Sigma \cup \{\not\text{c}\}}, F_{\$})$ be any $D$-dimensional real `1GFA` (taking $e_0$ to be the first standard basis vector, without loss of generality by a basis change absorbed into $M_{\not\text{c}}$) computing $f_a(w), f_r(w)$ via $\binom{f_a(w)}{f_r(w)} = F_{\$} M_{w_n} \cdots M_{w_1} M_{\not\text{c}} e_0$. Then there exists a constant $\Lambda > 0$ and a pure-state unitary $\mathrm{1QFA}^{\circlearrowleft}$ $R$ (strictly obeying `dmtcs.509` pp. 21–22: one unitary $U_\sigma$ per $\sigma \in \Gamma$, right moves only, halting/restarting with zero residual amplitude in $E_{\mathrm{non}}$ on $\$$) such that for all $w \in \Sigma^*$:
> $$p_{\mathrm{acc}}(R, w) = \Lambda^{-2(|w|+2)} f_a(w)^2, \qquad p_{\mathrm{rej}}(R, w) = \Lambda^{-2(|w|+2)} f_r(w)^2.$$
> Moreover:
> - Over $\mathbb{R}$, $|Q_R| = 2D + 2$ (via Halmos dilation).
> - Over $\mathbb{Q}$, $|Q_R| = 2D + \binom{D}{2} + 4D + 2$, and **every $U_\sigma$ is a purely rational orthogonal matrix $U_\sigma \in O(|Q_R|, \mathbb{Q})$** (zero square roots).

*Proof.*

- **Real case ($2D+2$ states):** Partition $Q_R = Q_{\mathrm{non}} \sqcup Q_{\mathrm{restart}} \sqcup \{q_{\mathrm{acc}}, q_{\mathrm{rej}}\}$ with $|Q_{\mathrm{non}}| = |Q_{\mathrm{restart}}| = D$. Choose $\Lambda = \max(1, \|F_{\$}\|_2, \max_{\sigma \neq \$} \|M_\sigma\|_2)$ and set $B_\sigma = M_\sigma / \Lambda$, $B_{\$} = F_{\$} / \Lambda$. For $\sigma \neq \$$, set the Halmos unitary
  $$U_\sigma = \begin{pmatrix} B_\sigma & \sqrt{I - B_\sigma B_\sigma^T} & 0 \\ \sqrt{I - B_\sigma^T B_\sigma} & -B_\sigma^T & 0 \\ 0 & 0 & I_2 \end{pmatrix}.$$
  For $\sigma = \$$, set $K_{\$} = \binom{\sqrt{I_D - B_{\$}^T B_{\$}}}{B_{\$}} \in \mathbb{R}^{(D+2) \times D}$ (which satisfies $K_{\$}^T K_{\$} = I_D$, mapping $Q_{\mathrm{non}}$ into $Q_{\mathrm{restart}} \oplus \{q_{\mathrm{acc}}, q_{\mathrm{rej}}\}$) and $P_\perp = I_{D+2} - K_{\$} K_{\$}^T$; then the explicit symmetric involution
  $$U_{\$} = \begin{pmatrix} 0_{D \times D} & K_{\$}^T \\ K_{\$} & P_\perp \end{pmatrix}$$
  satisfies $U_{\$}^T U_{\$} = I_{2D+2}$ and maps $E_{\mathrm{non}}$ with zero amplitude into $E_{\mathrm{non}}$, putting $\Lambda^{-(|w|+2)} f_a(w)$ on $|q_{\mathrm{acc}}\rangle$ and $\Lambda^{-(|w|+2)} f_r(w)$ on $|q_{\mathrm{rej}}\rangle$.
- **Purely rational case (zero square roots):** Clear a common denominator $q \in \mathbb{Z}_{>0}$ so $\tilde{M}_\sigma = q M_\sigma \in \mathbb{Z}^{D \times D}$ and $\tilde{F}_{\$} = q F_{\$} \in \mathbb{Z}^{2 \times D}$. For each matrix $A \in \{\tilde{M}_\sigma, \tilde{F}_{\$}\}$, let $G = A^T A \in \mathbb{Z}^{D \times D}$. For each off-diagonal pair $i < j$ with $G_{ij} \neq 0$, append one integer row with $1$ in column $i$ and $-G_{ij}$ in column $j$ (cancelling $G_{ij}$ exactly and leaving a diagonal matrix $\mathrm{diag}(d_1, \dots, d_D)$). Choose a single integer $\tilde{\Lambda}$ across all $\sigma \in \Gamma$ with $\tilde{\Lambda}^2 \ge \max_{\sigma, i} d_i$. By Lagrange's Four-Square Theorem, write $\tilde{\Lambda}^2 - d_i = x_{i,1}^2 + x_{i,2}^2 + x_{i,3}^2 + x_{i,4}^2$ ($x_{i,t} \in \mathbb{Z}$) and append four rows with $x_{i,t}$ in column $i$, obtaining $\tilde{C}_\sigma \in \mathbb{Z}^{m \times D}$ ($m = \binom{D}{2} + 4D$) with $\tilde{M}_\sigma^T \tilde{M}_\sigma + \tilde{C}_\sigma^T \tilde{C}_\sigma = \tilde{\Lambda}^2 I_D$. Setting $\Lambda = \tilde{\Lambda}/q$, $K_\sigma = \binom{M_\sigma/\Lambda}{\tilde{C}_\sigma/\tilde{\Lambda}} \in \mathbb{Q}^{(D+m) \times D}$ ($K_\sigma^T K_\sigma = I_D$) and $P_\sigma = I_{D+m} - K_\sigma K_\sigma^T$, the explicit rational matrix
  $$U_\sigma = \begin{pmatrix} K_\sigma & P_\sigma & 0 \\ 0_{D \times D} & K_\sigma^T & 0 \\ 0 & 0 & I_2 \end{pmatrix} \in O(2D + m + 2, \mathbb{Q})$$
  (with $Q_{\mathrm{non}}$ = first $D$ basis states, $Q_{\mathrm{restart}}$ = next $D+m$ states, and $U_{\$} = \begin{pmatrix} 0_{D \times D} & K_{\$}^T \\ K_{\$} & I_{D+m+2} - K_{\$} K_{\$}^T \end{pmatrix}$ built from $K_{\$} = \begin{pmatrix} \tilde{C}_{\$}/\tilde{\Lambda} \\ 0_{D \times D} \\ F_{\$}/\Lambda \end{pmatrix} \in \mathbb{Q}^{(D+m+2) \times D}$) satisfies $U_\sigma^T U_\sigma = I$ identically over $\mathbb{Q}$ and projects $Q_{\mathrm{non}} \to Q_{\mathrm{non}}$ via $M_\sigma / \Lambda$ on $\sigma \neq \$$. $\square$

### 2.4 Main Q1 Theorem (Partial) and Exact Residual Obstruction

> **Theorem 2 (Q1 for `2QCFA`s without Proper Quantum Dark Subspaces).**
> Let $M$ be any bounded-error `2QCFA` (error bound $\epsilon < 1/2$, over $\mathbb{C}$, $\mathbb{R}$, or $\mathbb{Q}[i]$) having no proper quantum dark subspace on any $w \in \Sigma^*$ (i.e., $\mathcal{D}_{s, i}(w) \in \{\{0\}, \mathbb{C}^k\}$ for all $(s, i)$ and all $w \in \Sigma^*$; as proved in §2.2, this implies $T_{\mathrm{cl}}(w)$ is classically closed and $\det(I - T_{w, U_{\mathrm{cl}}(w)}) > 0$). Then there exists a pure-state unitary $\mathrm{1QFA}^{\circlearrowleft}$ $R$ (with purely rational orthogonal matrices in $O(|Q_R|, \mathbb{Q})$ whenever $M$ uses $\mathbb{Q}[i]$ amplitudes) such that for every $w \in \Sigma^*$:
> $$P_{\mathrm{acc}}(R, w) = \frac{P_{\mathrm{acc}}(M, w)^2}{P_{\mathrm{acc}}(M, w)^2 + P_{\mathrm{rej}}(M, w)^2}, \qquad P_{\mathrm{rej}}(R, w) = \frac{P_{\mathrm{rej}}(M, w)^2}{P_{\mathrm{acc}}(M, w)^2 + P_{\mathrm{rej}}(M, w)^2}.$$
> Consequently, $R$ recognizes $L(M)$ with **strictly improved** error bound $\epsilon' = \frac{\epsilon^2}{\epsilon^2 + (1-\epsilon)^2} < \epsilon$.
>
> **Corollary (Partial Proof of the p. 37 Stochasticity Conjecture):** Every language recognized by a `2QCFA` without proper quantum dark subspaces lies in $\mathrm{PostBQAL} \subsetneq \mathcal{S}$ (bounded-error) and in $\mathrm{u}\mathcal{S} = \mathcal{S} \cup \mathrm{co}\mathcal{S}$ (unbounded-error: using the sign-normalized $\tilde{N}_a(w)$ and unbordered $\tilde{D}(w) > 0$ from Lemma 5, $\tilde{N}_a(w) = \tilde{D}(w) P_{\mathrm{acc}}(M, w)$ identically for all $w \in \Sigma^*$ — including when $(s_0, 0) \in T_{\mathrm{cl}}(w)$ — so Turakainen's theorem on $\tilde{N}_a(w) - \lambda \tilde{D}(w)$ places strict-cutpoint languages $P_{\mathrm{acc}}(M, w) > \lambda$ in $\mathcal{S}$, and on $\lambda \tilde{D}(w) - \tilde{N}_a(w)$ places non-strict-cutpoint languages $P_{\mathrm{acc}}(M, w) \ge \lambda$ in $\mathrm{co}\mathcal{S}$, for every $\lambda \in [0, 1)$).

*Proof of Theorem 2.* By §2.2, $T_{\mathrm{cl}}(w)$ is classically closed and $\det(I - T_{w, U_{\mathrm{cl}}(w)}) > 0$. For every classically closed $T \subseteq V$, necessarily $T \subseteq T_{\mathrm{cl}}(w)$ (any vertex in $T$ has zero halting probability along all Kraus walks, so $\mathcal{D}_{s, i}(w) = \mathbb{C}^k$). Partitioning $V \setminus T = U_{\mathrm{cl}}(w) \sqcup (T_{\mathrm{cl}}(w) \setminus T)$, no Kraus operator maps $T_{\mathrm{cl}}(w) \setminus T$ into $U_{\mathrm{cl}}(w)$ or into halting, so in the ordering $(U_{\mathrm{cl}}(w), T_{\mathrm{cl}}(w) \setminus T)$ the matrix $I - T_{w, V \setminus T}$ is **block-lower-triangular** and $a, r$ vanish on $T_{\mathrm{cl}}(w) \setminus T$. Hence for every classically closed $T$ with $(s_0, 0) \notin T$:
$$N_a(T; w) = \det\!\left(I - T_{w, T_{\mathrm{cl}}(w) \setminus T}\right) \cdot \det\!\left(I - T_{w, U_{\mathrm{cl}}(w)}\right) \cdot P_{\mathrm{acc}}(M, w),$$
and identically for $N_r(T; w)$, while $\det(I - T_{w, V \setminus T}) = \det(I - T_{w, T_{\mathrm{cl}}(w) \setminus T}) \cdot \det(I - T_{w, U_{\mathrm{cl}}(w)})$ for *all* classically closed $T$. By Lemma 4(2), every factor $\det(I - T_{w, T_{\mathrm{cl}}(w) \setminus T}) \ge 0$, and at $T = T_{\mathrm{cl}}(w)$ it equals $1$. Therefore $\tilde{D}(w) \ge \det(I - T_{w, U_{\mathrm{cl}}(w)}) > 0$ for every $w \in \Sigma^*$. When $(s_0, 0) \notin T_{\mathrm{cl}}(w)$, no classically closed $T$ contains $(s_0, 0)$, so the sign-normalized series of Lemma 5 satisfy $\tilde{N}_a(w) = \tilde{D}(w) P_{\mathrm{acc}}(M, w)$ and $\tilde{N}_r(w) = \tilde{D}(w) P_{\mathrm{rej}}(M, w)$; when $(s_0, 0) \in T_{\mathrm{cl}}(w)$, every classically closed $T \not\ni (s_0, 0)$ has $-z_0$ supported in $T_{\mathrm{cl}}(w) \setminus T$ (where $a, r$ vanish), making $N_a(T; w) = N_r(T; w) = 0$ and hence $\tilde{N}_a(w) = \tilde{N}_r(w) = 0 = \tilde{D}(w) P_{\mathrm{acc}}(M, w) = \tilde{D}(w) P_{\mathrm{rej}}(M, w)$ as well. Applying Lemma 6 squares both $\tilde{N}_a(w)$ and $\tilde{N}_r(w)$, canceling $\Lambda^{-2L} \tilde{D}(w)^2 > 0$ identically (whenever $P_{\mathrm{acc}}(M, w) + P_{\mathrm{rej}}(M, w) > 0$, as holds for every bounded-error `2QCFA`). For $w \in L(M)$, $P_{\mathrm{rej}}/P_{\mathrm{acc}} \le \epsilon/(1-\epsilon)$, so $P_{\mathrm{rej}}(R, w)/P_{\mathrm{acc}}(R, w) = (P_{\mathrm{rej}}/P_{\mathrm{acc}})^2 \le \epsilon^2/(1-\epsilon)^2 < \epsilon/(1-\epsilon)$ (and symmetrically for $w \notin L(M)$). $\square$

> **Proposition 3 (Exact Residual Obstruction to Full Q1 & Explicit Halting Witness $M_{\mathrm{sweep}}$).**
> 1. Even for a `2QCFA` that halts deterministically in $2|w|+3$ steps with probability $1$ from $(s_0, 0, |q_0\rangle)$ and has $T_{\mathrm{cl}}(w) = \emptyset$ (every classical configuration has positive halting probability, and all except $(s_1, L-1)$ are visited from $(s_0, 0)$), a **proper word-dependent rotating quantum dark subspace** $\mathcal{D}_{s, i}(w) \subsetneq \mathbb{C}^k$ can force $\det(I - T_{w, U_{\mathrm{cl}}(w)}) = 0$ for all $w \in \{a, b\}^*$.
>    *Explicit witness $M_{\mathrm{sweep}}$* (verified in pure-integer arithmetic in `verify.py`): $k = 2$ ($\mathbb{R}^2$), $S_{\mathrm{non}} = \{s_0, s_1\}$, start $(s_0, 0, |0\rangle)$. Sweep right in $s_0$ applying $O_a = \frac{1}{5}\begin{pmatrix} 3 & -4 \\ 4 & 3 \end{pmatrix}$ on `a` and $O_b = \frac{1}{5}\begin{pmatrix} 4 & -3 \\ 3 & 4 \end{pmatrix}$ on `b`; at $\$$ turn left to $s_1$; sweep left applying $O_a^T, O_b^T$; at $\not\text{c}$ in $s_1$ measure $\{|0\rangle\langle 0|, |1\rangle\langle 1|\}$ accepting on $|0\rangle$ and moving right to $s_0$ on $|1\rangle$. Then starting from $(s_0, 0, |0\rangle)$, $M_{\mathrm{sweep}}$ accepts w.p. $1$ in $2|w|+3$ steps, yet at every position $i \in \{1, \dots, |w|\}$ (before applying $O_{w_i}$), $\mathcal{D}_{s_0, i}(w) = \operatorname{span}(O_{w_{i-1}} \cdots O_{w_1} |1\rangle)$ (with $\mathcal{D}_{s_0, 1}(w) = \operatorname{span}(|1\rangle)$ and $\mathcal{D}_{s_0, L-1}(w) = \operatorname{span}(O_{w_{|w|}} \cdots O_{w_1} |1\rangle)$ at $\$$) loops forever, giving $\det(I - T_w) \equiv 0$ with $T_{\mathrm{cl}}(w) = \emptyset$.
> 2. **Exact algebraic reduction:** By Lemma 4(3), $1$ is always semisimple ($\operatorname{index}_0(I - T_w) \le 1$) and $a_w^T, r_w^T$ vanish on $\ker(I - T_w) \subseteq \mathcal{B}(\mathcal{D}(w))$. Hence with $\nu(w) := \dim\ker(I - T_w)$, expanding $D(\eta; w) = \det(I - (1-\eta) T_w) = \sum_j d_j(w)\eta^j$ and $N_a(\eta; w) = \sum_j \alpha_j(w)\eta^j$, $N_r(\eta; w) = \sum_j \beta_j(w)\eta^j$, we always have $P_{\mathrm{acc}}(M, w) = \alpha_{\nu(w)}(w) / d_{\nu(w)}(w)$ and $P_{\mathrm{rej}}(M, w) = \beta_{\nu(w)}(w) / d_{\nu(w)}(w)$.
>    - Whenever $\nu(w) = \nu$ is a fixed constant (as in $M_{\mathrm{sweep}}$, where $\nu(w) \equiv 1$), running the exterior-algebra `1GFA` over the truncated polynomial ring $\mathbb{R}[\eta]/(\eta^{\nu+1})$ (dimension multiplied by $\nu + 1$) extracts $\alpha_\nu(w), \beta_\nu(w)$ and still yields a complete $\mathrm{1QFA}^{\circlearrowleft}$ simulation.
>    - The **sole** remaining obstruction to full Q1 (and full stochasticity of `2QCFA`) is the case where proper rotating quantum dark subspaces produce an **unbounded, word-dependent** multiplicity $\nu(w) \in [0, \Theta(|w|)]$: because the PSD cone $\mathrm{Pos}(\mathbb{C}^k)$ has a continuous Grassmannian of faces rather than the $2^d$ discrete faces of $\mathbb{R}_{\ge 0}^d$, a finite-state automaton cannot enumerate all candidate dark subspaces locally, and substituting any fixed scalar $\eta > 0$ fails on exponential-time `2QCFA`s.

---

## Part III. Status of Q3 (Quantum Dwork–Stockmeyer Analogue)

Verbatim statement in `dmtcs.509` (§7, p. 37):

> *"By a theorem of Dwork and Stockmeyer [DS90], for every $\epsilon < \frac{1}{2}$, if $L$ is recognized by a $O(n)$-time 2PFA with $c$ states within error probability $\epsilon$, then $L$ is also recognized by a DFA with $c^{bc^2}$ states, where the number $b$ depends on $\epsilon$ and the constant hidden in the big-O. ... 3. Does there exist an analogue of the Dwork-Stockmeyer theorem mentioned above for two-way quantum finite automata?"*

1. **Quantum-head `2QFA` (`2KWQFA` / `2QFA↻`) — Negative (prior work):**
   By Kondacs–Watrous [KW97] and `dmtcs.509` Thm. 6, the nonregular language $L_{eq} = \{a^n b^n\}$ is recognized in $O(\frac{1}{\epsilon} n)$ expected time by a constant-state `2KWQFA` / `1.5KWQFA`. Thus no DFA-size upper bound holds for linear-time quantum-head `2QFA`s.
2. **Classical-head `2QCFA`, general running-time lower bound in terms of $D_L(n)$ — Prior work:**
   **Z. Remscrim**, *Lower Bounds on the Running Time of Two-Way Quantum Finite Automata and Sublogarithmic-Space Quantum Turing Machines*, *ITCS 2021*, LIPIcs **185**, 39:1–39:20 (`arXiv:2003.09877`, directly citing `dmtcs.509` as `[45]`), proved in **Theorem 16** the exact `2QCFA` analogue of Dwork–Stockmeyer Lemma 4.3: if a `2QCFA` with $k$ quantum states and $d$ classical states recognizes $L$ with bounded error $\epsilon < 1/2$ in expected time $T(n)$, then
   $$T(n) \;\ge\; \frac{(1 - 2\epsilon)^2}{16\sqrt{2}\, k^4 d^2}\, D_L(n)^{1/(k^4 d^2)},$$
   where $D_L(n)$ is the non-uniform $n$-state Myhill–Nerode complexity of $L$. Remscrim also noted this polynomial tradeoff (unlike Dwork–Stockmeyer's exponential tradeoff for `2PFA`s) is tight in form because Ambainis–Watrous recognize $L_{eq}$ ($D_{L_{eq}}(n) = \Theta(n)$) in $T(n) = O(n^4)$ expected time.
3. **Literal $O(n)$-time regularity / $O(1)$ DFA-size bound on `2QCFA` — Still Open (Partial Structural Observation):**
   Remscrim's Theorem 16 implies only $D_L(n) = O(n^{k^4 d^2})$ for $O(n)$-time `2QCFA`s, which does not rule out nonregular languages with polynomial $D_L(n)$. Using non-truncated left-prefix/right-suffix absorption channels $(\sigma_x, \mathcal{N}_x^{\supset\leftarrow})$ (where $\sigma_x$ is the first-exit-right state on $\not\text{c}x$ and $\mathcal{N}_x^{\supset\leftarrow}$ is the right-to-right return superoperator on $\not\text{c}x$, living in a compact finite-dimensional space of real dimension $r^2 + r$ with $r = d k^2$), cut-crossing averaging on an $O(n)$-time `2QCFA` (expected runtime $\le K n$) yields:
   - For any two inequivalent prefixes $x \not\sim_L x'$ of length $\le n$, the trace-norm separation between their prefix transfer tuples $(\sigma_x, \mathcal{N}_x^{\supset\leftarrow})$ is bounded below by $\Omega((1-2\epsilon)/(K \cdot c_{\mathrm{cross}}(x, x')))$, where $c_{\mathrm{cross}}$ is the expected number of crossings of the boundary between $x$ and a distinguishing suffix $y$.
   - In particular, **bounded distinguishing suffix / linear-fraction pumping:** if $L$ has an infinite family of pairs $(x_i, x'_i)$ whose shortest distinguishing suffixes $y_i$ can be padded or have uniformly $O(1)$ expected crossings at the cut (as occurs by Markov averaging at a constant fraction of cuts on any $K n$-time `2QCFA`), then $L$ cannot be recognized in $O(n)$ expected time by a `2QCFA` (ruling out $L_{eq}$, $L_{\mathrm{pal}}$, and linear-fraction threshold languages in $O(n)$ time). Proving full regularity ($D_L(n) = O(1)$) for every $O(n)$-time bounded-error `2QCFA` remains open because a hypothetical $O(n)$-time `2QCFA` could cross a *sparse* subset of $o(n)$ cuts $\omega(1)$ times (e.g., $\Theta(\sqrt{n})$ crossings at a single designated boundary symbol `#`, while crossing all other cuts $O(1)$ times).

---

## Part IV. Prior-Art Context (`2010–2026`) & Verification

### 4.1 Related Literature (`2010–2026`)

- Yakaryılmaz & Say (`arXiv:1102.0666`, 2011; `arXiv:1111.3125` / *Fund. Inform.* **123**, 2013): proved $\mathcal{L}(\mathrm{1PFA}^{\circlearrowleft}) = \mathrm{PostBS}$, $\mathcal{L}(\mathrm{1QFA}^{\circlearrowleft}) = \mathrm{PostBQAL}$, and left `PostBS` vs. `BPSPACE_R(1)` explicitly open (dotted arrow in Fig. 1, p. 16).
- Rao & Vinay (`arXiv:quant-ph/0701144`, 2007): simulates only restricted one-sided-error deterministic-head `2QCFA`s by 2-way weighted automata with $0$-cutpoint (not `1QFA↻`, not general two-way `2QCFA`).
- Zheng, Qiu, Gruska, Li, Mateus (`arXiv:1202.2651` / *TCS* 2013); Say & Yakaryılmaz (`arXiv:1411.7647` / *QIC* 2017); Ambainis & Yakaryılmaz (`arXiv:1507.01988` / *Handbook of Automata Theory* 2021, §5.1.3 p. 20).
- Dimitrijevs & Yakaryılmaz (`arXiv:1807.05169`, July 2018, p. 1): explicitly notes *"Even though PostPFA is a restricted variant of 2PFA, our results may be seen as new evidences that PostPFAs can be as powerful as 2PFAs."*
- Remscrim (`arXiv:2003.09877` / *ITCS 2021*; `arXiv:2003.09879` / *ICALP 2020*): resolves the $D_L(n)$ running-time lower bound for `2QCFA` (Q3).
- Le Gall, Nishimura, Yakaryılmaz (`arXiv:2105.02681` / *TQC 2021*, p. 14): proved $\mathrm{PostBQL} = \mathrm{PL}$ and left open the log-space classical analogue $\mathrm{BPL}(\exp) \subseteq \mathrm{PostBPL}$.
- Zheng, Li, Pan, Gruska, Li (`arXiv:2311.18220` / *JCSS* 2024); Yakaryılmaz (`arXiv:2212.13801` v2, July 2024, p. 5); Say (`arXiv:2503.21582`, May 2025); Yakaryılmaz (`arXiv:2508.21020`, Aug 2025).

### 4.2 Exact Pure-Integer Verification

Command:

```bash
.venv/bin/python -B -W error -u targets/yakaryilmaz-dmtcs509-1qfa-restart-2qcfa/verify.py
```

Exact verbatim stdout (exit code `0`, imports `['ast', 'itertools', 'pathlib', 'random']`, pure integer `Add`/`Sub`/`Mult` only with `Not`/`USub` unary ops, zero floats/divisions/mods/powers/shifts/bitwise ops, `float`/`complex` names solely at line 64 inside `ast_self_audit()`):

```text
CLEAN_YAKARYILMAZ_DMTCS509_OK nodes=13186 q2_leq=9 q2_rand=144 q2_loop=42 q1_complex=40 q1_traps=4 q1_oddr=4 rat_unitary_dim=23 lam=4
```

What `verify.py` finitely checks:

1. **Berkowitz division-free determinant:** matches direct Leibniz expansion on random integer matrices of sizes $n = 1 \dots 5$.
2. **Q2 explicit Freivalds-style 4-state `2PFA` for $L_{eq} = \{w : |w|_a = |w|_b\}$ (`q2_leq=9`):** verifies $P_{\mathrm{acc}} = 3/5$ on $L_{eq}$, $P_{\mathrm{rej}} \ge 10/19$ off $L_{eq}$, exact cross-multiplied integer match with the constructed strict real-time `1PFA↻` $R$, and exact row-sum stochasticity + total probability conservation at every step.
3. **Q2 random stress test & exhaustive $2^N$-subset trap factorization (`q2_rand=144`, `q2_loop=42`):** 25 diverse 2- and 3-state `2PFA`s with left/stay/right moves, self-loops, unreachable trap BSCCs, and 42 positive-looping cases ($\alpha(w) > 0$), plus exhaustive verification of $\det(M_{V \setminus T}^{(u_0 \leftarrow a)}) = \det(M_{U_{\mathrm{halt}}}^{(u_0 \leftarrow a)}) \cdot \det(I - P_{T(w) \setminus T})$ and $\det(I - P_R) \ge 0$ over all $2^N$ subsets.
4. **Q1-CT complex $\mathbb{Q}[i]$ `2QCFA`s (`q1_complex=40`):** 10 random complex $k=2, d=1$ ($r=4$) `2QCFA`s across 4 words, exact integer equality between Berkowitz bordered determinant and strictly one-way exterior-algebra `1GFA`.
5. **Q1-CT singular classical-trap `2QCFA`s with cross-layer trap dynamics (`q1_traps=4`):** full matrix verified singular ($\det = 0$, $N_a = N_r = 0$), while single-pass lookahead-free linear `1GFA` summing coherently over all classically closed $T$ matches exact $U_{\mathrm{cl}}(w)$ ratios identically.
6. **Odd-$r$ sign normalization & unbordered $\tilde{D}(w)$ (`q1_oddr=4`):** for $r = d k^2 = 1$ ($P_{\mathrm{acc}} = 2/3, P_{\mathrm{rej}} = 1/3$ across `|w| in {0, 1, 2, 3}`), verifies per-step $(-1)^r$ scaling eliminates the $(-1)^{rL}$ sign flip on odd-length words, matches the unbordered `1GFA` $\tilde{D}(w) = +\det(Q I - T_w) > 0$, and preserves the exact cutpoint sign $2\tilde{N}_a(w) - \tilde{D}(w) > 0$ on every tested word.
7. **Zero-square-root rational orthogonal unitary dilation (`rat_unitary_dim=23`, `lam=4`):** exact integer orthogonality $U_\sigma^T U_\sigma = \Lambda^4 I_{23}$ for all $\sigma \in \Gamma$ (including end-marker $U_{\$}$ with zero residual amplitude in $E_{\mathrm{non}}$) and exact squared acceptance ratio $p_{\mathrm{acc}}(R, w) N_r(w)^2 = p_{\mathrm{rej}}(R, w) N_a(w)^2$.
8. **Q1 dark-subspace obstruction witness $M_{\mathrm{sweep}}$:** deterministic probability-$1$ halting in $2|w|+3$ steps from $(s_0, 0, |0\rangle)$, exact integer $\det(25 I - T_w) = 0$, explicit nonzero dark eigenvector $T_w v_{\mathrm{dark}} = 25 v_{\mathrm{dark}}$, and non-parallel rotating dark pure states after `a` vs `b`.

---

## Scope and Non-Claims

- **Claimed complete result (Q2):** **Proved `YES`** — $\mathrm{1PFA}^{\circlearrowleft} = \mathrm{2PFA}$ (in fact strict real-time `PostPFA = 2PFA`, preserving exact halting ratios, error regimes, and number domains $\mathbb{Q}, \tilde{\mathbb{R}}, \mathbb{R}$, and closing $\mathrm{PostBS} = \mathrm{BPSPACE}_{\mathbb{R}}(1)$ and $\mathrm{PostrtBPSPACE}(1) = \mathrm{BPSPACE}(1)$).
- **Partial result only (Q1):** Theorem 2 simulates all `2QCFA`s **without proper quantum dark subspaces** (and constant-multiplicity $\nu(w) = \nu$) by unitary $\mathrm{1QFA}^{\circlearrowleft}$; **full Q1** (arbitrary word-dependent rotating proper quantum dark subspaces with unbounded $\nu(w) = \Theta(|w|)$) and the full p. 37 stochasticity conjecture remain **open**.
- **Prior work / open (Q3):** Quantum-head `2QFA` failure is prior work ([KW97] / `dmtcs.509` Thm. 6); the tight `2QCFA` $D_L(n)$ running-time lower bound is prior work by Remscrim (*ITCS 2021*, `arXiv:2003.09877`, Thm. 16); literal $O(n)$-time $O(1)$-DFA regularity on `2QCFA` remains **open**.
- **Finite verification scope:** `verify.py` performs finite exact pure-integer checks listed in §4.2; general results follow from the analytic proofs in Parts I–II.
- **Review status:** Written proof and exact finite pure-integer verification only; **not externally peer reviewed and not formalized in Lean 4**.
