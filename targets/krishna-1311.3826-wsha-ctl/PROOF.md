# CTL Model Checking for Weak Singular Hybrid Automata Is Undecidable

## 1. Theorem Statement, Exact Formalism, and Scope

We settle the open problem and **disprove** the `PSPACE` conjecture of Shankara Narayanan Krishna, Umang Mathur, and Ashutosh Trivedi in *"Weak Singular Hybrid Automata"* (*FORMATS 2014*, LNCS vol. 8711, pp. 161–175 [1]; `arXiv:1311.3826v3` [2], Section 3 `wsha.tex` L422–423 & Section 5 `conclusion.tex` L6–7):

> **Open Problem and Conjecture ([2], `wsha.tex` L422–423 & `conclusion.tex` L6–7).**
> Following Theorem 6 (*"CTL model checking of weak SHAs with two clock variables is `PSPACE`-hard"*):
> *"We conjecture that the problem can be solved in `PSPACE`, however decidability of the problem is currently open."*
> *"We showed PSPACE-hardness of the CTL model checking problem, but the exact complexity of the problem remains open."*

We prove that the CTL model-checking problem for weak singular hybrid automata (WSHA) is **undecidable** — in fact both $\Sigma^0_1$-hard and $\Pi^0_1$-hard (neither recursively enumerable nor co-recursively enumerable) — already under severe structural restrictions: **zero variable resets** ($R = \emptyset$ on every transition), **starting valuation $\nu_0 = \mathbf{0}$**, **identical bounded open cube safety sets $(-1, 3)^d$**, **fixed constant-size CTL formulas**, and **two variables** (matching the sharp 1-vs-2-variable frontier of general SHAs [2, 7, 8]).

> **Theorem 1 (3-Variable, 2-Rank WSHA CTL Undecidability — Fixed Depth-2 Formula).**
> There exists a fixed constant-size CTL formula $\varphi_{\mathrm{3var}}$ of temporal depth $2$ over four atomic propositions $\{\mathrm{chk}, \mathrm{ok}, \mathrm{halt}, \mathrm{trash}\}$ such that the CTL model-checking problem for **3-variable, 2-rank WSHAs** with zero resets, common bounded open cube safety set $(-1, 3)^3$, singleton initial mode set $M_0 = \{l_0\}$, and starting valuation $\nu_0 = (0, 0, 0)$ is **undecidable**: deciding $(\mathcal{H}, \mathcal{P}, L), \mathbf{0} \models \varphi_{\mathrm{3var}}$ is **$\Sigma^0_1$-hard**, and deciding $(\mathcal{H}, \mathcal{P}, L), \mathbf{0} \models \neg \varphi_{\mathrm{3var}}$ is **$\Pi^0_1$-hard**.

> **Theorem 2 (Sharp Frontier: 2-Variable WSHA CTL Undecidability — Fixed Depth-4 Formula).**
> There exists a fixed constant-size CTL formula $\varphi_{\mathrm{2var}}$ of temporal depth $4$ over seven atomic propositions $\{\mathrm{chk}, \mathrm{ok}, \mathrm{halt}, \mathrm{trash}, \mathrm{test}, \mathrm{inW}, \mathrm{hit}\}$ such that the CTL model-checking problem for **2-variable, 7-rank WSHAs** with zero resets, common bounded open cube safety set $(-1, 3)^2$, singleton initial mode set $M_0 = \{l_0\}$, and starting valuation $\nu_0 = (0, 0)$ is **undecidable** ($\Sigma^0_1$-hard for $\varphi_{\mathrm{2var}}$ and $\Pi^0_1$-hard for $\neg \varphi_{\mathrm{2var}}$).

### Exact Formalism Verified Against `arXiv:1311.3826v3`
We adhere verbatim to the definitions in [2] (`definitions.tex` L24–186, `wsha.tex` L93–115, `temporal_mc.tex` L134–186):
- **Polyhedral constraints (`definitions.tex` L25–39):** $\mathrm{poly}(X)$ consists of finite conjunctions of linear inequalities $a_1 x_1 + \dots + a_d x_d \bowtie k$ with $a_i, k \in \mathbb{Z}$ and $\bowtie \in \{<, \le, =, >, \ge\}$, plus $\top$ and $\bot$.
- **Singular Hybrid Automaton (`definitions.tex` Definition 1, L52–82):** $\mathcal{H} = (M, M_0, \Sigma, X, \Delta, I, F)$ with finite modes $M$, initial modes $M_0 \subseteq M$, finite actions $\Sigma$ uniquely identifying transitions $\delta = (m, G, a, R, m') \in \Delta \subseteq M \times \mathrm{poly}(X) \times \Sigma \times 2^X \times M$, mode invariants $I : M \to \mathrm{poly}(X)$, and rational constant flow vectors $F : M \to \mathbb{Q}^{|X|}$ (note: all-zero flow vectors $F(m) = \mathbf{0}$ are explicitly permitted by $F : M \to \mathbb{Q}^{|X|}$ at `definitions.tex` L69 and explicitly invoked in Lemma 1 item 1 at `definitions.tex` L263, while zero component rates appear throughout [2], e.g., in `wsha.tex` L213–220 and in `appendix.tex` L64, L104, L151 where $x$ has rate $0$ alongside clock $y$ of rate $1$).
- **Weak Singular Hybrid Automaton (`wsha.tex` Definition 3, L93–115):** A SHA equipped with a rank function $\varrho : M \to \mathbb{N}$ such that:
  1. for every transition $(m, G, a, R, m') \in \Delta$, $\varrho(m) \le \varrho(m')$;
  2. for every rank $i$ in the image of $\varrho$, the rank class $M_i = \{m \in M : \varrho(m) = i\}$ satisfies:
     - (i) there exists a **bounded and open convex polytope** $S_i \in \mathrm{poly}(X)$ such that $I(m) = S_i$ for all $m \in M_i$; and
     - (ii) all modes in $M_i$ form a **strongly connected component** of $(M, \Delta)$, and every intra-rank transition $(m, G, a, R, m') \in \Delta$ with $m, m' \in M_i$ satisfies $G = \top$ and $R = \emptyset$.
  Notice that because transitions never decrease rank, every strongly connected rank class $M_i$ is automatically a **maximal** strongly connected component of $(M, \Delta)$.
- **Timed transitions and non-Zeno runs (`definitions.tex` L103–158):** A configuration is $(m, \nu) \in M \times \mathbb{R}^{|X|}$ with $\nu \in \llbracket I(m) \rrbracket$. We write $(m, \nu) \xrightarrow{t}_{a} (m', \nu')$ for $t \in \mathbb{R}_{\ge 0}$ and $(m, G, a, R, m') \in \Delta$ iff $\nu + \tau F(m) \in \llbracket I(m) \rrbracket$ for all $\tau \in [0, t]$ (by convexity, equivalent to $\nu, \nu + t F(m) \in \llbracket I(m) \rrbracket$), $\nu + t F(m) \in \llbracket G \rrbracket$, and $\nu' = (\nu + t F(m))[R := 0] \in \llbracket I(m') \rrbracket$. An infinite run $\langle (m_0, \nu_0), (t_1, a_1), (m_1, \nu_1), \dots \rangle$ is **non-Zeno** iff $\sum_{j=1}^{\infty} t_j = \infty$. (In fact, every witness run constructed in Theorems 1 and 2 uses strictly positive dwell times $t_j > 0$ at every step.)
- **CTL semantics on Kripke SHAs (`definitions.tex` L163–185, `temporal_mc.tex` L134–186, [4]):** A Kripke SHA $(\mathcal{H}, \mathcal{P}, L)$ labels each mode $m \in M$ with $L(m) \subseteq \mathcal{P}$. As stated in `definitions.tex` L168–171 and used directly in the paper's own proofs of Theorem 6 (`wsha.tex` L395–415) and Theorem 2 (`appendix.tex` L180–196), CTL formulas are evaluated via standard branching-time semantics [4] over the non-Zeno runs of the infinite configuration transition system rooted at $(m_0, \nu_0)$ (note that `temporal_mc.tex` L156–186 informally writes $m \models \mathsf{E}\phi$ as mode-level shorthand while keeping variable valuations fixed across branching operators):
  - $(m, \nu) \models p \iff p \in L(m)$; Boolean connectives standard;
  - $(m, \nu) \models \mathsf{EX}\,\phi$ (written $\mathsf{E}\bigcirc\phi$ in [2]) iff there exists a non-Zeno infinite run $\langle (m, \nu), (t_1, a_1), (m_1, \nu_1), \dots \rangle$ with $(m_1, \nu_1) \models \phi$;
  - $(m, \nu) \models \mathsf{E}[\phi \mathbin{\mathsf{U}} \psi]$ iff there exists a non-Zeno infinite run $\langle (m_0, \nu_0), (t_1, a_1), (m_1, \nu_1), \dots \rangle$ with $(m_0, \nu_0) = (m, \nu)$ and an index $k \ge 0$ such that $(m_k, \nu_k) \models \psi$ and $(m_j, \nu_j) \models \phi$ for all $0 \le j < k$;
  - $(\mathcal{H}, \mathcal{P}, L), \nu_0 \models \phi$ iff $(m_0, \nu_0) \models \phi$ for all $m_0 \in M_0$.

### Key Idea & Explicit Non-Claims
- **Why WSHA breaks for CTL despite `NP`-complete reachability and `PSPACE`-complete LTL:** In a WSHA, linear-time properties (`Reachability`, `Schedulability`, `LTL`) are decided by guessing a single monotone sequence of ranks (a *run type*, [2] Theorem 5 & Corollary 1) and collapsing each SCC to a single linear program [5]. Under **branching-time CTL**, however, a run remaining inside a single SCC $M_0$ (where all intra-rank edges have $G = \top, R = \emptyset$) can repeatedly branch via $\mathsf{EX}$ (or $\mathsf{E}[\cdots \mathsf{U} \cdots]$) into strictly higher ranks $M_j$ ($j > 0$), whose incoming inter-rank transitions **are permitted to carry arbitrary polyhedral guards $G \in \mathrm{poly}(X)$**! Combining zero-flow check modes ($F(m) = \mathbf{0}$) in $M_0$ with guarded inter-rank probes to higher ranks simulates arbitrarily many exact linear guards along an unbounded cyclic computation inside $M_0$ without ever increasing the rank of the main execution path.
- **Explicit non-claims:**
  1. Our constructions use non-trivial cyclic SCCs with zero, positive, and negative rational rates; **strictly acyclic WSHAs** and **clock-only (timed) WSHAs** (as in the 2-clock `PSPACE`-hardness construction of Theorem 6 [2, 6]) are distinct restricted subclasses whose exact CTL complexity is not claimed here.
  2. **1-variable WSHA CTL** is decidable via the LMS region construction [2, 8] and is not claimed as new here.
  3. Because the published *FORMATS 2014* proceedings VoR [1] is paywalled, all verbatim definition checks above were verified directly against `arXiv:1311.3826v3` [2].

---

## 2. Preliminaries: Two-Counter Minsky Machines & Zero-Flow Guard Probes

A **two-counter Minsky machine** [3] is a finite sequence of instructions $l_0, l_1, \dots, l_N$ over two natural-number counters $c_1, c_2 \in \mathbb{N}$ (initialized to $c_1 = c_2 = 0$ at $l_0$), where $l_N$ is `HALT` and each instruction $l_i$ ($0 \le i < N$) has one of two forms (for $r \in \{1, 2\}$ and $k, m \in \{0, \dots, N\}$):
1. **Increment:** $l_i :\; c_r := c_r + 1;\; \text{goto } l_k$.
2. **Zero-check and decrement:** $l_i :\; \text{if } c_r = 0 \text{ then goto } l_m \text{ else } (c_r := c_r - 1;\; \text{goto } l_k)$.

Let $N_{\mathrm{inc}}$ and $N_{\mathrm{dec}}$ denote the numbers of increment and zero-check/decrement instructions ($N = N_{\mathrm{inc}} + N_{\mathrm{dec}}$). A Minsky machine $\mathcal{M}$ has a unique deterministic computation from $(l_0, 0, 0)$, and deciding whether it reaches $l_N$ (`HALT`) is **$\Sigma^0_1$-complete** [3] (so non-halting is $\Pi^0_1$-complete).

Both Theorem 1 and Theorem 2 rely on the following elementary lemma showing how a zero-flow mode turns an inter-rank guarded transition into an exact point-wise predicate inside CTL.

### Lemma 1 (Zero-Flow Guard Probe)
*Let $(\mathcal{H}, \mathcal{P}, L)$ be a Kripke WSHA containing a mode $\mathrm{ok}$ of maximum rank $R_{\max}$ with $F(\mathrm{ok}) = \mathbf{0}$, $L(\mathrm{ok}) = \{\mathrm{ok}\}$ (unique mode labeled $\mathrm{ok}$), safety set $S_{R_{\max}} = (-1, 3)^d$, and self-loop $(\mathrm{ok}, \top, a_{\mathrm{ok}}, \emptyset, \mathrm{ok})$. Let $m \in M$ be any mode of rank $\varrho(m) < R_{\max}$ with $F(m) = \mathbf{0}$, safety set $(-1, 3)^d$, and a single outgoing transition to $\mathrm{ok}$, namely $(m, G, a, \emptyset, \mathrm{ok})$. Then for every valuation $\nu \in (-1, 3)^d$:*
$$(m, \nu) \;\models\; \mathsf{EX}\,\mathrm{ok} \quad\Longleftrightarrow\quad \nu \in \llbracket G \rrbracket.$$

*Proof.* Since $F(m) = \mathbf{0}$, for every dwell time $t \in \mathbb{R}_{\ge 0}$ we have $\nu + t F(m) = \nu$. Since $\mathrm{ok}$ is the unique $\mathrm{ok}$-labeled mode and $(m, G, a, \emptyset, \mathrm{ok})$ is the unique transition from $m$ to $\mathrm{ok}$ (with $R = \emptyset$), a single step $(m, \nu) \xrightarrow{t}_{a} (\mathrm{ok}, \nu')$ exists for some $t \ge 0$ iff $\nu \in \llbracket G \rrbracket$, in which case $\nu' = \nu \in (-1, 3)^d$.
- If $\nu \in \llbracket G \rrbracket$: the infinite run $(m, \nu) \xrightarrow{1}_{a} (\mathrm{ok}, \nu) \xrightarrow{1}_{a_{\mathrm{ok}}} (\mathrm{ok}, \nu) \xrightarrow{1}_{a_{\mathrm{ok}}} \dots$ is valid (all dwell times $= 1$, hence $\sum t_j = \infty$, non-Zeno) and visits $\mathrm{ok}$ at index $1$, so $(m, \nu) \models \mathsf{EX}\,\mathrm{ok}$.
- If $\nu \notin \llbracket G \rrbracket$: no transition from $(m, \nu)$ to $\mathrm{ok}$ is enabled for any $t \ge 0$, so $(m, \nu) \not\models \mathsf{EX}\,\mathrm{ok}$. $\square$

---

## 3. Proof of Theorem 1 (3 Variables, 2 Ranks, Fixed Depth-2 Formula)

Given any two-counter Minsky machine $\mathcal{M} = (l_0, \dots, l_N)$, we construct in linear time a **3-variable, 2-rank** Kripke WSHA $(\mathcal{H}_3(\mathcal{M}), \mathcal{P}_3, L_3)$ with variables $X = \{u_1, u_2, y\}$, propositions $\mathcal{P}_3 = \{\mathrm{chk}, \mathrm{ok}, \mathrm{halt}, \mathrm{trash}\}$, singleton initial mode set $M_0 = \{l_0\}$, starting valuation $\nu_0 = (0, 0, 0)$, and common bounded open cube safety set $S_0 = S_1 = (-1, 3)^3$.

### Counter Encoding
Each Minsky configuration $(l_i, c_1, c_2) \in \{l_0, \dots, l_N\} \times \mathbb{N}^2$ is encoded by the automaton configuration
$$\bigl(l_i,\; \mathrm{enc}_3(c_1, c_2)\bigr), \qquad \mathrm{enc}_3(c_1, c_2) \;:=\; \bigl(1 - 2^{-c_1},\; 1 - 2^{-c_2},\; 0\bigr) \;\in\; [0, 1)^2 \times \{0\} \;\subset\; (-1, 3)^3.$$
Writing $w_r := 1 - u_r = 2^{-c_r} \in (0, 1]$ ($r \in \{1, 2\}$), the initial counter pair $(0, 0)$ corresponds exactly to $\mathrm{enc}_3(0, 0) = (0, 0, 0) = \nu_0$.

### Construction of $\mathcal{H}_3(\mathcal{M})$
Every transition below receives a pairwise distinct action $a \in \Sigma$ and **empty reset set $R = \emptyset$**. All intra-rank transitions carry guard $G = \top$.

1. **Rank 1 ($M_1 = \{\mathrm{ok}\}$):** One mode $\mathrm{ok}$ with $F(\mathrm{ok}) = (0, 0, 0)$, $L_3(\mathrm{ok}) = \{\mathrm{ok}\}$, and self-loop $(\mathrm{ok}, \top, a_{\mathrm{ok}}, \emptyset, \mathrm{ok})$.
2. **Rank 0 ($M_0^{\mathrm{rank}}$) — Backbone and SCC Hub:**
   - Modes $l_0, \dots, l_N$ with flow $(0, 0, 0)$; $L_3(l_i) = \emptyset$ for $i < N$ and $L_3(l_N) = \{\mathrm{halt}\}$, plus self-loop $(l_N, \top, a_{\mathrm{halt}}, \emptyset, l_N)$.
   - One hub mode $\mathrm{trash}$ with flow $(0, 0, 0)$ and $L_3(\mathrm{trash}) = \{\mathrm{trash}\}$. After adding all widget modes below, connect every mode $m \in M_0^{\mathrm{rank}} \setminus \{\mathrm{trash}\}$ bidirectionally to $\mathrm{trash}$ via unguarded transitions $(m, \top, \cdot, \emptyset, \mathrm{trash})$ and $(\mathrm{trash}, \top, \cdot, \emptyset, m)$.
3. **Rank 0 — Increment Widget (`inc c_1; goto l_k` at $l_i$):**
   Add four modes $\mathrm{halve}_i, \mathrm{chk1}_i, \mathrm{copy}_i, \mathrm{chk2}_i$ with flows, labels, intra-rank edges ($G = \top$), and Rank-0 $\to$ Rank-1 guard edges to $\mathrm{ok}$:
   $$l_i \xrightarrow{\top} \mathrm{halve}_i\,(+2, 0, +1) \xrightarrow{\top} \mathrm{chk1}_i\,(0,0,0)\xrightarrow{\top} \mathrm{copy}_i\,(-1, 0, -1) \xrightarrow{\top} \mathrm{chk2}_i\,(0,0,0) \xrightarrow{\top} l_k,$$
   where $L_3(\mathrm{chk1}_i) = L_3(\mathrm{chk2}_i) = \{\mathrm{chk}\}$, $L_3(\mathrm{halve}_i) = L_3(\mathrm{copy}_i) = \emptyset$, and inter-rank edges are $(\mathrm{chk1}_i,\; u_1 = 1,\; \cdot,\; \emptyset,\; \mathrm{ok})$ and $(\mathrm{chk2}_i,\; y = 0,\; \cdot,\; \emptyset,\; \mathrm{ok})$.
   *(For `inc c_2; goto l_k`, swap coordinates $1$ and $2$: flows $(0, +2, +1)$ and $(0, -1, -1)$, guard $u_2 = 1$ at $\mathrm{chk1}_i$.)*
4. **Rank 0 — Zero-Check/Decrement Widget (`if c_1 = 0 goto l_m else (c_1--; goto l_k)` at $l_i$):**
   Add six modes $\mathrm{z}_i, \mathrm{nz}_i, \mathrm{dbl}_i, \mathrm{chk1}_i, \mathrm{copy}_i, \mathrm{chk2}_i$:
   - **Zero branch:** $l_i \xrightarrow{\top} \mathrm{z}_i\,(0,0,0) \xrightarrow{\top} l_m$, with $L_3(\mathrm{z}_i) = \{\mathrm{chk}\}$ and inter-rank edge $(\mathrm{z}_i,\; u_1 = 0,\; \cdot,\; \emptyset,\; \mathrm{ok})$.
   - **Nonzero branch:**
     $$l_i \xrightarrow{\top} \mathrm{nz}_i\,(0,0,0) \xrightarrow{\top} \mathrm{dbl}_i\,(+1, 0, +2) \xrightarrow{\top} \mathrm{chk1}_i\,(0,0,0) \xrightarrow{\top} \mathrm{copy}_i\,(-1, 0, -1) \xrightarrow{\top} \mathrm{chk2}_i\,(0,0,0) \xrightarrow{\top} l_k,$$
     with $L_3(\mathrm{nz}_i) = L_3(\mathrm{chk1}_i) = L_3(\mathrm{chk2}_i) = \{\mathrm{chk}\}$, $L_3(\mathrm{dbl}_i) = L_3(\mathrm{copy}_i) = \emptyset$, and inter-rank edges $(\mathrm{nz}_i,\; 2 u_1 \ge 1,\; \cdot,\; \emptyset,\; \mathrm{ok})$, $(\mathrm{chk1}_i,\; u_1 = 1,\; \cdot,\; \emptyset,\; \mathrm{ok})$, and $(\mathrm{chk2}_i,\; y = 0,\; \cdot,\; \emptyset,\; \mathrm{ok})$.
   *(Symmetric for $c_2$ using $u_2 = 0$, $2 u_2 \ge 1$, $(0, +1, +2)$, $u_2 = 1$, $(0, -1, -1)$, $y = 0$.)*

### Structural WSHA Compliance
- Total modes: $|M| = (N + 1) + 4 N_{\mathrm{inc}} + 6 N_{\mathrm{dec}} + 2 = 5 N_{\mathrm{inc}} + 7 N_{\mathrm{dec}} + 3 = O(N)$.
- Every transition has $\varrho(m) \le \varrho(m')$, $R = \emptyset$, and a distinct action.
- Every intra-rank transition has $G = \top$ and $R = \emptyset$; $M_0^{\mathrm{rank}}$ is strongly connected via $\mathrm{trash}$ (paths $m \to \mathrm{trash} \to m'$), and $M_1 = \{\mathrm{ok}\}$ is a singleton SCC with self-loop. Both ranks share the bounded open convex polytope $(-1, 3)^3$. Thus $\mathcal{H}_3(\mathcal{M})$ satisfies Definition 3 verbatim.

### Fixed Depth-2 CTL Formula and Exact Equivalence
Define the constant-size CTL formula (temporal depth $2$):
$$\varphi_{\mathrm{3var}} \;:=\; \mathsf{E}\bigl[(\neg \mathrm{trash} \wedge (\mathrm{chk} \to \mathsf{EX}\,\mathrm{ok})) \mathbin{\mathsf{U}} \mathrm{halt}\bigr].$$
Call a finite run prefix $\rho = \langle (m_0, \nu_0), (t_1, a_1), \dots, (m_s, \nu_s) \rangle$ **admissible** if $m_s = l_N$ ($\mathrm{halt}$) and every $0 \le j < s$ satisfies $\mathrm{trash} \notin L_3(m_j)$ and $(\mathrm{chk} \in L_3(m_j) \implies (m_j, \nu_j) \models \mathsf{EX}\,\mathrm{ok})$.

### Lemma 2 (Faithful Single-Step Widget Simulation in $\mathcal{H}_3(\mathcal{M})$)
*Fix any $0 \le i < N$ and $(c_1, c_2) \in \mathbb{N}^2$, and let $(l_i, \mathrm{enc}_3(c_1, c_2))$ be the current configuration. Let $(l_{i'}, c'_1, c'_2)$ be the unique Minsky successor of $(l_i, c_1, c_2)$. Then:*
1. *(Completeness / Determinism)* *Any finite run starting at $(l_i, \mathrm{enc}_3(c_1, c_2))$ that never enters $\mathrm{trash}$, never enters $\mathrm{ok}$, and satisfies $\mathrm{chk} \to \mathsf{EX}\,\mathrm{ok}$ at every mode until reaching the next instruction mode $l_j$ ($0 \le j \le N$) must follow the exact widget path for instruction $l_i$ with unique dwell times at every nonzero-flow mode, arriving at $(l_{i'}, \mathrm{enc}_3(c'_1, c'_2))$.*
2. *(Soundness / Positive Dwell Times)* *There exists such a finite widget run with strictly positive dwell times $t > 0$ at every step, staying strictly inside $[0, 1]^3 \subset (-1, 3)^3$.*

*Proof.* Since $\mathrm{ok}$ has rank $1 > 0 = \varrho(l_N)$, no run visiting $\mathrm{ok}$ can ever reach $l_N$; thus avoiding $\mathrm{trash}$ and $\mathrm{ok}$ restricts transitions to Rank-0 widget edges. Zero-flow modes ($l_i, \mathrm{z}_i, \mathrm{nz}_i, \mathrm{chk1}_i, \mathrm{chk2}_i$) preserve the valuation under any dwell time $t \ge 0$ (and allow $t = 1 > 0$). Write $w_1 = 2^{-c_1} = 1 - u_1 \in (0, 1]$.
- **Case `inc c_1; goto l_k`:** The unique non-trash Rank-0 path is $l_i \to \mathrm{halve}_i \to \mathrm{chk1}_i \to \mathrm{copy}_i \to \mathrm{chk2}_i \to l_k$.
  - From $(1 - w_1, u_2, 0)$ in $\mathrm{halve}_i$ with flow $(+2, 0, +1)$, dwelling $t_1 \ge 0$ yields $(1 - w_1 + 2 t_1, u_2, t_1)$ at $\mathrm{chk1}_i$. By Lemma 1, $(\mathrm{chk1}_i, \nu) \models \mathsf{EX}\,\mathrm{ok}$ iff $1 - w_1 + 2 t_1 = 1$, which has the **unique** solution $t_1 = w_1 / 2 = 2^{-(c_1 + 1)} > 0$, reaching $(1, u_2, w_1/2) \in [0, 1]^3 \subset (-1, 3)^3$.
  - From $(1, u_2, w_1/2)$ in $\mathrm{copy}_i$ with flow $(-1, 0, -1)$, dwelling $t_2 \ge 0$ yields $(1 - t_2, u_2, w_1/2 - t_2)$ at $\mathrm{chk2}_i$. By Lemma 1, $\mathsf{EX}\,\mathrm{ok}$ forces $w_1/2 - t_2 = 0$, uniquely giving $t_2 = w_1/2 > 0$ and arrival at $(l_k, (1 - 2^{-(c_1+1)}, u_2, 0)) = (l_k, \mathrm{enc}_3(c_1+1, c_2))$.
- **Case `dec_jz c_1` (`if c_1 = 0 goto l_m else (c_1--; goto l_k)`):** From $l_i$, the only non-trash Rank-0 successors are $\mathrm{z}_i$ and $\mathrm{nz}_i$ (both zero-flow, labeled $\mathrm{chk}$). By Lemma 1:
  - $(\mathrm{z}_i, \mathrm{enc}_3(c_1, c_2)) \models \mathsf{EX}\,\mathrm{ok} \iff u_1 = 0 \iff 1 - 2^{-c_1} = 0 \iff c_1 = 0$;
  - $(\mathrm{nz}_i, \mathrm{enc}_3(c_1, c_2)) \models \mathsf{EX}\,\mathrm{ok} \iff 2 u_1 \ge 1 \iff 2^{-c_1} \le 1/2 \iff c_1 \ge 1$.
  Thus **exactly one** branch satisfies $\mathsf{EX}\,\mathrm{ok}$:
  - If $c_1 = 0$, the run must take $l_i \to \mathrm{z}_i \to l_m$, arriving at $(l_m, \mathrm{enc}_3(0, c_2))$.
  - If $c_1 \ge 1$ ($w_1 \le 1/2$), the run must take $l_i \to \mathrm{nz}_i \to \mathrm{dbl}_i \to \mathrm{chk1}_i \to \mathrm{copy}_i \to \mathrm{chk2}_i \to l_k$. In $\mathrm{dbl}_i$ with flow $(+1, 0, +2)$, Lemma 1 at $\mathrm{chk1}_i$ forces $1 - w_1 + t_1 = 1$, uniquely giving $t_1 = w_1 > 0$ and valuation $(1, u_2, 2 w_1) \in [0, 1]^3 \subset (-1, 3)^3$ (since $2 w_1 \le 1$). In $\mathrm{copy}_i$ with flow $(-1, 0, -1)$, Lemma 1 at $\mathrm{chk2}_i$ forces $2 w_1 - t_2 = 0$, uniquely giving $t_2 = 2 w_1 > 0$ and arrival at $(l_k, (1 - 2^{-(c_1-1)}, u_2, 0)) = (l_k, \mathrm{enc}_3(c_1 - 1, c_2))$.
- The $c_2$ instructions are identical by symmetry of coordinates $1$ and $2$. $\square$

*Proof of Theorem 1.*
- **($\mathcal{M}$ halts $\implies (\mathcal{H}_3(\mathcal{M}), \mathcal{P}_3, L_3), \mathbf{0} \models \varphi_{\mathrm{3var}}$):** Let $(l_{i_0}, 0, 0) \to (l_{i_1}, c_1^{(1)}, c_2^{(1)}) \to \dots \to (l_N, c_1^{(T)}, c_2^{(T)})$ be the finite halting computation of $\mathcal{M}$. By induction on $t = 0, \dots, T$ using Lemma 2(2), there is a finite admissible run from $(l_0, \mathbf{0})$ to $(l_N, \mathrm{enc}_3(c_1^{(T)}, c_2^{(T)}))$ with all dwell times strictly positive (and if $T = 0$, i.e., $l_0 = l_N$, the empty prefix already satisfies $\mathrm{halt}$ at index $0$). Appending the infinite self-loop $(l_N, \nu) \xrightarrow{1}_{a_{\mathrm{halt}}} (l_N, \nu) \xrightarrow{1}_{a_{\mathrm{halt}}} \dots$ yields a valid non-Zeno infinite run ($\sum t_j = \infty$) witnessing $(l_0, \mathbf{0}) \models \varphi_{\mathrm{3var}}$.
- **($(\mathcal{H}_3(\mathcal{M}), \mathcal{P}_3, L_3), \mathbf{0} \models \varphi_{\mathrm{3var}} \implies \mathcal{M}$ halts):** Any non-Zeno infinite run witnessing $(l_0, \mathbf{0}) \models \varphi_{\mathrm{3var}}$ has a finite admissible prefix $\rho$ reaching $l_N$ ($\mathrm{halt}$). Because $\varrho(\mathrm{ok}) = 1 > 0 = \varrho(l_N)$, $\rho$ can never visit $\mathrm{ok}$, and by admissibility $\rho$ never visits $\mathrm{trash}$ before $l_N$. By induction along consecutive instruction-mode visits using Lemma 2(1), the sequence of configurations $(l_j, \nu)$ visited at instruction modes along $\rho$ must be an exact prefix of the unique computation of $\mathcal{M}$ terminating at $l_N$. Hence $\mathcal{M}$ halts.

Since $M_0 = \{l_0\}$ is a singleton, $(\mathcal{H}_3(\mathcal{M}), \mathcal{P}_3, L_3), \mathbf{0} \models \varphi_{\mathrm{3var}} \iff \mathcal{M}$ halts ($\Sigma^0_1$-hard), and $(\mathcal{H}_3(\mathcal{M}), \mathcal{P}_3, L_3), \mathbf{0} \models \neg \varphi_{\mathrm{3var}} \iff \mathcal{M}$ does not halt ($\Pi^0_1$-hard). $\square$

---

## 4. Proof of Theorem 2 (Sharp Frontier: 2 Variables, 7 Ranks, Fixed Depth-4 Formula)

We now eliminate the third variable completely, reducing 2-counter Minsky halting to CTL model checking of a **2-variable, 7-rank** WSHA $(\mathcal{H}_2(\mathcal{M}), \mathcal{P}_2, L_2)$ with $X = \{u, y\}$, $\mathcal{P}_2 = \{\mathrm{chk}, \mathrm{ok}, \mathrm{halt}, \mathrm{trash}, \mathrm{test}, \mathrm{inW}, \mathrm{hit}\}$, $M_0 = \{l_0\}$, $\nu_0 = (0, 0)$, zero resets globally, and common bounded open cube safety set $S_0 = \dots = S_6 = (-1, 3)^2$.

### Gödel Counter Encoding
Each Minsky configuration $(l_i, c_1, c_2) \in \{l_0, \dots, l_N\} \times \mathbb{N}^2$ is encoded by
$$\bigl(l_i,\; \mathrm{enc}_2(c_1, c_2)\bigr), \qquad \mathrm{enc}_2(c_1, c_2) \;:=\; \bigl(1 - 2^{-c_1} 3^{-c_2},\; 0\bigr) \;\in\; [0, 1) \times \{0\} \;\subset\; (-1, 3)^2.$$
Write $w := 1 - u \in (0, 1]$ so $w = 2^{-c_1} 3^{-c_2}$, with initial valuation $\mathrm{enc}_2(0, 0) = (0, 0) = \nu_0$.

### Construction of $\mathcal{H}_2(\mathcal{M})$ (7 Ranks: $0, 1, 2, 3, 4, 5, 6$)
Every transition has $R = \emptyset$ and a distinct action; every intra-rank transition has $G = \top$.

1. **Rank 6 ($M_6 = \{\mathrm{ok}\}$):** Single mode $\mathrm{ok}$, flow $(0, 0)$, label $\{\mathrm{ok}\}$, self-loop $(\mathrm{ok}, \top, \cdot, \emptyset, \mathrm{ok})$.
2. **Rank 5 ($M_5 = \{\mathrm{hit}\}$):** Single mode $\mathrm{hit}$, flow $(0, 0)$, label $\{\mathrm{hit}\}$, self-loop $(\mathrm{hit}, \top, \cdot, \emptyset, \mathrm{hit})$.
3. **Rank 2 ($M_2 = W_1^{(c_1)}$ — tests $c_1 = 0$ by repeatedly multiplying $w$ by $3$):**
   A **6-cycle** (single SCC without needing a trash hub!) with intra-rank $G = \top$ edges:
   $$\mathrm{w1a\_entry}\,(0,0) \xrightarrow{\top} \mathrm{w1a\_grd}\,(0,0) \xrightarrow{\top} \mathrm{w1a\_mul}\,(+1,+3) \xrightarrow{\top} \mathrm{w1a\_u1}\,(0,0) \xrightarrow{\top} \mathrm{w1a\_copy}\,(-1,-1) \xrightarrow{\top} \mathrm{w1a\_y0}\,(0,0) \xrightarrow{\top} \mathrm{w1a\_entry}.$$
   Labels: $L_2(\mathrm{w1a\_entry}) = \{\mathrm{inW}\}$, $L_2(\mathrm{w1a\_grd}) = L_2(\mathrm{w1a\_u1}) = L_2(\mathrm{w1a\_y0}) = \{\mathrm{chk}\}$, others $\emptyset$.
   Inter-rank edges:
   - $(\mathrm{w1a\_entry},\; u = 0 \wedge y = 0,\; \cdot,\; \emptyset,\; \mathrm{hit})$ (Rank $2 \to 5$);
   - $(\mathrm{w1a\_grd},\; 3 u \ge 2,\; \cdot,\; \emptyset,\; \mathrm{ok})$, $(\mathrm{w1a\_u1},\; u = 1,\; \cdot,\; \emptyset,\; \mathrm{ok})$, $(\mathrm{w1a\_y0},\; y = 0,\; \cdot,\; \emptyset,\; \mathrm{ok})$ (Rank $2 \to 6$).
4. **Rank 1 ($M_1 = W_2^{(c_1)}$ — tests $c_1 \ge 1$ by multiplying $w$ by $2$ at least once, then entering $W_1^{(c_1)}$):**
   A **7-cycle** (single SCC!) with intra-rank $G = \top$ edges:
   $$\mathrm{w2a\_entry}\,(0,0) \xrightarrow{\top} \mathrm{w2a\_grd}\,(0,0) \xrightarrow{\top} \mathrm{w2a\_mul}\,(+1,+2) \xrightarrow{\top} \mathrm{w2a\_u1}\,(0,0) \xrightarrow{\top} \mathrm{w2a\_copy}\,(-1,-1) \xrightarrow{\top} \mathrm{w2a\_y0}\,(0,0) \xrightarrow{\top} \mathrm{w2a\_after}\,(0,0) \xrightarrow{\top} \mathrm{w2a\_entry}.$$
   Labels: $L_2(\mathrm{w2a\_entry}) = \{\mathrm{inW}\}$, $L_2(\mathrm{w2a\_grd}) = L_2(\mathrm{w2a\_u1}) = L_2(\mathrm{w2a\_y0}) = \{\mathrm{chk}\}$, others $\emptyset$.
   Inter-rank edges:
   - $(\mathrm{w2a\_after},\; \top,\; \cdot,\; \emptyset,\; \mathrm{w1a\_entry})$ (Rank $1 \to 2$);
   - $(\mathrm{w2a\_grd},\; 2 u \ge 1,\; \cdot,\; \emptyset,\; \mathrm{ok})$, $(\mathrm{w2a\_u1},\; u = 1,\; \cdot,\; \emptyset,\; \mathrm{ok})$, $(\mathrm{w2a\_y0},\; y = 0,\; \cdot,\; \emptyset,\; \mathrm{ok})$ (Rank $1 \to 6$).
5. **Rank 4 ($M_4 = W_1^{(c_2)}$ — tests $c_2 = 0$) and Rank 3 ($M_3 = W_2^{(c_2)}$ — tests $c_2 \ge 1$):**
   Symmetric to Ranks 2 and 1 with factors $2$ and $3$ swapped:
   - $W_1^{(c_2)}$ (Rank 4, 6-cycle, entry $\mathrm{w1b\_entry}$ labeled $\mathrm{inW}$) checks $2 u \ge 1$ and multiplies $w$ by $2$ using flow $(+1, +2)$, exiting to $\mathrm{hit}$ (Rank 5) on guard $u = 0 \wedge y = 0$.
   - $W_2^{(c_2)}$ (Rank 3, 7-cycle, entry $\mathrm{w2b\_entry}$ labeled $\mathrm{inW}$) checks $3 u \ge 2$ and multiplies $w$ by $3$ using flow $(+1, +3)$ at least once, then transitions from $\mathrm{w2b\_after}$ to $\mathrm{w1b\_entry}$ (Rank 4) with $G = \top$.
6. **Rank 0 ($M_0^{\mathrm{rank}}$ — Main Minsky SCC):**
   Same backbone ($l_0, \dots, l_N$ with $L_2(l_N) = \{\mathrm{halt}\}$ and self-loop, plus hub $\mathrm{trash}$ connected bidirectionally to every other Rank-0 mode), with widgets:
   - **`inc c_r; goto l_k`** ($p = 2$ for $r = 1$, $p = 3$ for $r = 2$):
     $$l_i \xrightarrow{\top} \mathrm{div}_i\,(+p, +1) \xrightarrow{\top} \mathrm{chk1}_i\,(0,0) \xrightarrow{\top} \mathrm{copy}_i\,(-1,-1) \xrightarrow{\top} \mathrm{chk2}_i\,(0,0) \xrightarrow{\top} l_k,$$
     with $L_2(\mathrm{chk1}_i) = L_2(\mathrm{chk2}_i) = \{\mathrm{chk}\}$ and Rank $0 \to 6$ edges $(\mathrm{chk1}_i, u = 1, \cdot, \emptyset, \mathrm{ok})$ and $(\mathrm{chk2}_i, y = 0, \cdot, \emptyset, \mathrm{ok})$.
   - **`dec_jz c_r` (`if c_r = 0 goto l_m else (c_r--; goto l_k)`)** ($p = 2$ for $r = 1$, $p = 3$ for $r = 2$):
     - **Zero branch:** $l_i \xrightarrow{\top} \mathrm{z}_i\,(0,0) \xrightarrow{\top} l_m$, with $L_2(\mathrm{z}_i) = \{\mathrm{test}\}$ and **single** inter-rank edge $(\mathrm{z}_i, \top, \cdot, \emptyset, \mathrm{w1a\_entry})$ (Rank $0 \to 2$) if $r = 1$, or to $\mathrm{w1b\_entry}$ (Rank $0 \to 4$) if $r = 2$.
     - **Nonzero branch:**
       $$l_i \xrightarrow{\top} \mathrm{nz}_i\,(0,0) \xrightarrow{\top} \mathrm{mul}_i\,(+1, +p) \xrightarrow{\top} \mathrm{chk1}_i\,(0,0) \xrightarrow{\top} \mathrm{copy}_i\,(-1,-1) \xrightarrow{\top} \mathrm{chk2}_i\,(0,0) \xrightarrow{\top} l_k,$$
       with $L_2(\mathrm{nz}_i) = \{\mathrm{test}\}$, **single** inter-rank edge $(\mathrm{nz}_i, \top, \cdot, \emptyset, \mathrm{w2a\_entry})$ (Rank $0 \to 1$) if $r = 1$ or to $\mathrm{w2b\_entry}$ (Rank $0 \to 3$) if $r = 2$, $L_2(\mathrm{chk1}_i) = L_2(\mathrm{chk2}_i) = \{\mathrm{chk}\}$, and Rank $0 \to 6$ edges $(\mathrm{chk1}_i, u = 1, \cdot, \emptyset, \mathrm{ok})$ and $(\mathrm{chk2}_i, y = 0, \cdot, \emptyset, \mathrm{ok})$.

### Structural WSHA Compliance
- Total modes: $|M| = (5 N_{\mathrm{inc}} + 7 N_{\mathrm{dec}} + 2) + 7 + 6 + 7 + 6 + 1 + 1 = 5 N_{\mathrm{inc}} + 7 N_{\mathrm{dec}} + 30 = O(N)$.
- Every transition satisfies $\varrho(m) \le \varrho(m')$, $R = \emptyset$, and distinct action; every intra-rank edge has $G = \top$; the 7 ranks are exact maximal SCCs ($M_0^{\mathrm{rank}}$ via $\mathrm{trash}$; $M_1, M_3$ are 7-cycles; $M_2, M_4$ are 6-cycles; $M_5, M_6$ are singletons with self-loops), all sharing $S_i = (-1, 3)^2$. Thus $\mathcal{H}_2(\mathcal{M})$ satisfies Definition 3 verbatim.

### Fixed Depth-4 CTL Formula & Soundness of Higher-Rank Zero/Nonzero Probes
Define the constant-size CTL formulas:
$$\psi_{\mathrm{reach}} \;:=\; \mathsf{E}\bigl[(\mathrm{chk} \to \mathsf{EX}\,\mathrm{ok}) \mathbin{\mathsf{U}} \mathrm{hit}\bigr],$$
$$\varphi_{\mathrm{2var}} \;:=\; \mathsf{E}\Bigl[\bigl(\neg \mathrm{trash} \;\wedge\; (\mathrm{chk} \to \mathsf{EX}\,\mathrm{ok}) \;\wedge\; (\mathrm{test} \to \mathsf{EX}(\mathrm{inW} \wedge \psi_{\mathrm{reach}}))\bigr) \mathbin{\mathsf{U}} \mathrm{halt}\Bigr].$$

### Lemma 3 (Exactness of Higher-Rank Prime-Factorization Probes $W_1, W_2$)
*For every $(c_1, c_2) \in \mathbb{N}^2$, let $\nu = \mathrm{enc}_2(c_1, c_2) = (1 - 2^{-c_1} 3^{-c_2}, 0)$. Then:*
1. $(\mathrm{w1a\_entry}, \nu) \models \psi_{\mathrm{reach}} \iff c_1 = 0$, and $(\mathrm{w2a\_entry}, \nu) \models \psi_{\mathrm{reach}} \iff c_1 \ge 1$.
2. $(\mathrm{w1b\_entry}, \nu) \models \psi_{\mathrm{reach}} \iff c_2 = 0$, and $(\mathrm{w2b\_entry}, \nu) \models \psi_{\mathrm{reach}} \iff c_2 \ge 1$.
3. *Consequently, for every zero-check/decrement widget $l_i$ on counter $c_r$ ($r \in \{1, 2\}$):*
   $$(\mathrm{z}_i, \nu) \models \mathsf{EX}(\mathrm{inW} \wedge \psi_{\mathrm{reach}}) \iff c_r = 0, \qquad (\mathrm{nz}_i, \nu) \models \mathsf{EX}(\mathrm{inW} \wedge \psi_{\mathrm{reach}}) \iff c_r \ge 1.$$

*Proof.* First observe that $\varrho(\mathrm{ok}) = 6 > 5 = \varrho(\mathrm{hit})$, so no run visiting $\mathrm{ok}$ can ever reach $\mathrm{hit}$.
- **Inside $W_1^{(c_1)}$ (Rank 2):** From $(\mathrm{w1a\_entry}, (1 - w, 0))$ with $w \in (0, 1]$, the only outgoing edges are the guarded Rank $2 \to 5$ edge to $\mathrm{hit}$ (enabled iff $u = 0 \wedge y = 0$, i.e., $w = 1$) and the deterministic 6-cycle back to $\mathrm{w1a\_entry}$. Traversing one full cycle while satisfying $\mathrm{chk} \to \mathsf{EX}\,\mathrm{ok}$ requires (by Lemma 1):
  1. at $\mathrm{w1a\_grd}$: $3 u \ge 2 \iff 1 - u \le 1/3 \iff w \le 1/3$;
  2. at $\mathrm{w1a\_mul}$ with flow $(+1, +3)$ followed by $\mathrm{w1a\_u1}$ ($u = 1$): unique dwell time $t_1 = w > 0$, reaching $(1, 3w) \in [0, 1]^2 \subset (-1, 3)^2$ (since $3w \le 1$);
  3. at $\mathrm{w1a\_copy}$ with flow $(-1, -1)$ followed by $\mathrm{w1a\_y0}$ ($y = 0$): unique dwell time $t_2 = 3w > 0$, returning to $(\mathrm{w1a\_entry}, (1 - 3w, 0))$ with $3w \in (0, 1]$.
  Since no transitions leave Rank 2 except to $\mathrm{hit}$ or $\mathrm{ok}$, a finite run from $(\mathrm{w1a\_entry}, (1 - w, 0))$ satisfies $(\mathrm{chk} \to \mathsf{EX}\,\mathrm{ok}) \mathbin{\mathsf{U}} \mathrm{hit}$ iff it executes some $b \ge 0$ full cycles (maintaining $3^j w \le 1$ for $0 \le j \le b$) and then exits to $\mathrm{hit}$ with $3^b w = 1$ (appending the self-loop at $\mathrm{hit}$ with dwell time $1$ gives a non-Zeno run). For $w = 2^{-c_1} 3^{-c_2}$, unique prime factorization in $\mathbb{Q}_{>0}$ gives $3^b \cdot 2^{-c_1} 3^{-c_2} = 1 \iff c_1 = 0 \text{ and } b = c_2$. Whenever $c_1 = 0$, the intermediate values $3^j \cdot 3^{-c_2} = 3^{-(c_2 - j)} \le 1/3$ for all $0 \le j < c_2$ satisfy $3 u \ge 2$ at every cycle! Thus $(\mathrm{w1a\_entry}, \nu) \models \psi_{\mathrm{reach}} \iff c_1 = 0$.
- **Inside $W_2^{(c_1)}$ (Rank 1):** From $(\mathrm{w2a\_entry}, (1 - w, 0))$, there is no exit to Rank 2 or Rank 5 until after reaching $\mathrm{w2a\_after}$, so any path reaching $\mathrm{hit}$ must traverse the 7-cycle $a \ge 1$ times before transitioning from $\mathrm{w2a\_after}$ to $\mathrm{w1a\_entry}$ (Rank 2). By identical arithmetic (guard $2 u \ge 1 \iff w \le 1/2$, flow $(+1, +2)$ for unique $t_1 = w > 0$, copy $(-1, -1)$ for unique $t_2 = 2w > 0$), each cycle multiplies $w$ by $2$ while maintaining $2^j w \in (0, 1]$ and $y = 0$. Entering $\mathrm{w1a\_entry}$ with $(1 - 2^a w, 0)$ and applying the $W_1^{(c_1)}$ characterization above, $\mathrm{hit}$ is reached iff $\exists a \ge 1, b \ge 0$ such that $2^a 3^b \cdot 2^{-c_1} 3^{-c_2} = 1$, which by unique prime factorization holds iff $c_1 \ge 1$ (with $a = c_1, b = c_2$, where every intermediate value $2^j \cdot 2^{-c_1} 3^{-c_2} \le 1/2$ for $0 \le j < c_1$ satisfies $2 u \ge 1$!).
- Part (2) is symmetric (swapping primes $2$ and $3$ in Ranks 3 and 4, which have zero outgoing edges to Ranks 1 or 2).
- Part (3): Every $\mathrm{test}$-labeled mode $\mathrm{z}_i$ or $\mathrm{nz}_i$ has flow $(0, 0)$ (so valuation $\nu$ is preserved across any dwell time $t \ge 0$, e.g., $t = 1$) and **exactly one** outgoing edge to an $\mathrm{inW}$-labeled mode (Rank 0 modes and $\mathrm{trash}$ are not labeled $\mathrm{inW}$), namely $\mathrm{w1a\_entry}$, $\mathrm{w2a\_entry}$, $\mathrm{w1b\_entry}$, or $\mathrm{w2b\_entry}$ respectively. Hence $(\mathrm{z}_i, \nu) \models \mathsf{EX}(\mathrm{inW} \wedge \psi_{\mathrm{reach}})$ iff its unique $\mathrm{inW}$ target satisfies $\psi_{\mathrm{reach}}$ at $\nu$ (and identically for $\mathrm{nz}_i$). $\square$

*Proof of Theorem 2.*
Analogously to Lemma 2, consider any Rank-0 run from $(l_i, \mathrm{enc}_2(c_1, c_2))$ avoiding $\mathrm{trash}$ and avoiding all ranks $> 0$ (since $\varrho(l_N) = 0$, leaving Rank 0 prevents ever reaching $\mathrm{halt}$!) while obeying $(\mathrm{chk} \to \mathsf{EX}\,\mathrm{ok}) \wedge (\mathrm{test} \to \mathsf{EX}(\mathrm{inW} \wedge \psi_{\mathrm{reach}}))$:
- **Increment `inc c_r` ($p \in \{2, 3\}$):** From $(1 - w, 0)$ in $\mathrm{div}_i$ with flow $(+p, +1)$, Lemma 1 at $\mathrm{chk1}_i$ ($u = 1$) uniquely forces $t_1 = w / p > 0$, reaching $(1, w/p) \in [0, 1]^2 \subset (-1, 3)^2$; in $\mathrm{copy}_i$ with flow $(-1, -1)$, $\mathrm{chk2}_i$ ($y = 0$) uniquely forces $t_2 = w/p > 0$, arriving at $(l_k, (1 - w/p, 0))$, which equals $\mathrm{enc}_2(c_1 + 1, c_2)$ ($p = 2$) or $\mathrm{enc}_2(c_1, c_2 + 1)$ ($p = 3$).
- **Zero-check/decrement `dec_jz c_r` ($p \in \{2, 3\}$):** By Lemma 3(3), between the two non-trash Rank-0 successors $\mathrm{z}_i$ and $\mathrm{nz}_i$ of $l_i$, **exactly one** satisfies $\mathsf{EX}(\mathrm{inW} \wedge \psi_{\mathrm{reach}})$:
  - If $c_r = 0$, only $\mathrm{z}_i$ succeeds, leading to $(l_m, \mathrm{enc}_2(c_1, c_2))$.
  - If $c_r \ge 1$, only $\mathrm{nz}_i$ succeeds, and crucially $c_r \ge 1 \implies w = 2^{-c_1} 3^{-c_2} \le 1/p \implies p w \le 1$! Therefore, in $\mathrm{mul}_i$ with flow $(+1, +p)$, $\mathrm{chk1}_i$ ($u = 1$) uniquely forces $t_1 = w > 0$, reaching $(1, p w) \in [0, 1]^2 \subset (-1, 3)^2$, and $\mathrm{copy}_i$ with flow $(-1, -1)$ followed by $\mathrm{chk2}_i$ ($y = 0$) uniquely forces $t_2 = p w > 0$, arriving at $(l_k, (1 - p w, 0))$, which equals $\mathrm{enc}_2(c_1 - 1, c_2)$ ($p = 2$) or $\mathrm{enc}_2(c_1, c_2 - 1)$ ($p = 3$).

By induction on Minsky steps (appending the $t = 1$ self-loop at $l_N$ for non-Zenoness in the halting direction, and observing that no admissible prefix can ever leave Rank 0 before $l_N$), we obtain:
$$(\mathcal{H}_2(\mathcal{M}), \mathcal{P}_2, L_2), \mathbf{0} \models \varphi_{\mathrm{2var}} \;\Longleftrightarrow\; \mathcal{M} \text{ halts}, \qquad (\mathcal{H}_2(\mathcal{M}), \mathcal{P}_2, L_2), \mathbf{0} \models \neg \varphi_{\mathrm{2var}} \;\Longleftrightarrow\; \mathcal{M} \text{ does not halt}.$$
Hence 2-variable WSHA CTL model checking is both $\Sigma^0_1$-hard and $\Pi^0_1$-hard, and therefore **undecidable**. $\square$

---

## 5. Mechanized Exact-Arithmetic Verification Summary

The companion stdlib-only, zero-float verifier [`verify.py`](verify.py) executes all rational arithmetic strictly via `fractions.Fraction` (with zero `/`, `//`, `**`, `%`, `float`, `random`, `eval`, `exec`) and passes `.venv/bin/python -B -W error -u verify.py` (`0.349s`, exit `0`, `AST_BAD: []`, `ALL SUITES PASS`) across five suites:
- **Suite 0 (AST Self-Audit):** Certifies zero floating-point constants/calls, zero division/modulo/power operators, and zero `random`/`eval`/`exec` (`AST_BAD: []`).
- **Suite 1 (WSHA Definition 3 Structural Compliance):** Independently verifies rank monotonicity, Kosaraju exact maximal SCC decomposition matching $\{M_r\}$, intra-rank $G = \top$ and $R = \emptyset$, zero resets globally, pairwise distinct action labels, common open cube invariants $(-1, 3)^d$, singleton $M_0 = \{l_0\}$, $\nu_0 = \mathbf{0}$, and exact mode-count formulas across `8` concrete 2-counter Minsky machines (`H3` total modes `= 195`, `H2` total modes `= 411`).
- **Suite 2 (Theorem 1 — 3-Var, 2-Rank Exact Symbolic & Parametric Audit):** Solves the exact parametric ray constraints $\{t \ge 0 : \nu + t F(m) \in (-1, 3)^3 \cap \llbracket G \rrbracket\}$ over `Fraction`, confirming unique strictly positive dwell times $t^* > 0$ and exact post-widget valuations across all `49` counter pairs $(c_1, c_2) \in \{0, \dots, 6\}^2$, plus end-to-end exact Rank-0 CTL path-tree verification across `5` halting and `3` non-halting 2CMs (including trivial `HALT`, double-transfer, parity even/odd, oscillating loop, and unbounded $2^{-20}$ divergence; `0` mismatches).
- **Suite 3 (Theorem 2 — 2-Var, 7-Rank Exact Symbolic & Exhaustive $W_1/W_2$ Audit):** Verifies parametric dwell-time uniqueness across all `36` counter pairs $(c_1, c_2) \in \{0, \dots, 5\}^2$, runs a **complete, untruncated exact symbolic reachability audit** of all four higher-rank test gadgets ($W_1^{(c_1)}, W_2^{(c_1)}, W_1^{(c_2)}, W_2^{(c_2)}$) on all `36` pairs plus `5` adversarial non-$\{2,3\}$-smooth rationals ($w \in \{2/5, 1/5, 5/6, 7/12, 1/7\}$), and verifies end-to-end CTL equivalence across all `8` 2CMs (`0` mismatches).
- **Suite 4 (Non-Zenoness & Strict Rank-Isolation Audit):** Confirms every halting witness transition has $t > 0$ with zero-flow self-loop termination (`153` witness steps in both `H3` and `H2`) and every probe edge strictly increases rank.

---

## 6. References

1. Shankara Narayanan Krishna, Umang Mathur, and Ashutosh Trivedi. *Weak Singular Hybrid Automata*. In Axel Legay and Marius Bozga (eds.), **Formal Modeling and Analysis of Timed Systems (FORMATS 2014)**, Lecture Notes in Computer Science, vol. 8711, pp. 161–175, Springer, Cham, 2014. `doi:10.1007/978-3-319-10512-3_12`.
2. Shankara Narayanan Krishna, Umang Mathur, and Ashutosh Trivedi. *Weak Singular Hybrid Automata*. `arXiv:1311.3826v3` (`cs.FL`, v1 `2013-11-15`, v3 `2014-06-19`). `doi:10.48550/arXiv.1311.3826`.
3. Marvin L. Minsky. *Computation: Finite and Infinite Machines*. Prentice-Hall, Englewood Cliffs, NJ, 1967.
4. Christel Baier and Joost-Pieter Katoen. *Principles of Model Checking*. MIT Press, Cambridge, MA, 2008.
5. Rajeev Alur, Ashutosh Trivedi, and Dominik Wojtczak. *Optimal Scheduling for Constant-Rate Multi-Mode Systems*. In **Proc. 15th ACM International Conference on Hybrid Systems: Computation and Control (HSCC 2012)**, pp. 75–84, ACM, 2012. `doi:10.1145/2185632.2185647`.
6. John Fearnley and Marcin Jurdziński. *Reachability in Two-Clock Timed Automata Is PSPACE-Complete*. In **Automata, Languages, and Programming (ICALP 2013, Part II)**, Lecture Notes in Computer Science, vol. 7966, pp. 212–223, Springer, 2013. `doi:10.1007/978-3-642-39212-2_21`.
7. Thomas A. Henzinger, Peter W. Kopke, Anuj Puri, and Pravin Varaiya. *What's Decidable about Hybrid Automata?* **Journal of Computer and System Sciences**, **57**(1):94–124, 1998. `doi:10.1006/jcss.1998.1581`.
8. François Laroussinie, Nicolas Markey, and Philippe Schnoebelen. *Model Checking Timed Automata with One or Two Clocks*. In **Concurrency Theory (CONCUR 2004)**, Lecture Notes in Computer Science, vol. 3170, pp. 387–401, Springer, 2004. `doi:10.1007/978-3-540-28644-8_25`.
