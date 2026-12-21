# Complexity of Solution-Graph Connectivity in Bounded Bandwidth and Treedepth

## 1. Main Results and Problem Statement

In *"Reconfiguration in bounded bandwidth and treedepth"* (`arXiv:1405.0847v1` [cs.CC], May 2014; *J. Comput. Syst. Sci.* **93**:1–10, 2018, `doi:10.1016/j.jcss.2017.11.003`), Marcin Wrochna proved that pairwise reachability is $\mathrm{PSPACE}$-complete even on graphs of constant bandwidth for `Shortest Path`, `Maximum Independent Set` (TJ/TS/TAR), `$k$-List-Coloring`, `$k$-Coloring`, and `$H$-Coloring` (on directed paths for a fixed digraph $H$, and on cycles for a fixed undirected graph $H$), while `$H$-Coloring Reachability` is in $\mathrm{P}$ (in fact $\mathrm{FPT}$ in $|H|+t$) on loopless digraphs of bounded treedepth $t$, yielding a complete dichotomy on subgraph-closed graph classes (`pathwidth.tex`, §6, L311–318). In §7 (*Final remarks*, `pathwidth.tex` L332), Wrochna posed the following open problem:

> *"This article only analyzed the complexity of the reachability problem between two solutions. While the techniques can be easily adapted to answer some related questions (like the complexity of reaching any solution containing a given element or the diameter of solution graphs) others (like the complexity of deciding the connectivity of the solution graph) seem for now elusive."*

Given an instance of a reconfiguration problem, its **solution graph** (or reconfiguration graph) $\mathcal{R}(I)$ has as vertices all feasible solutions of $I$, with an undirected edge between two solutions iff they differ by a single reconfiguration step. The **Solution-Graph Connectivity** (equivalently *mixing* / *connectedness*) problem asks whether $\mathcal{R}(I)$ is connected (for every pair of feasible solutions $s, t$, there is a path between $s$ and $t$ in $\mathcal{R}(I)$; by standard convention, graphs with at most one vertex are connected, and all our hardness constructions always have a non-empty solution space).

We settle Wrochna's open problem across the bounded-bandwidth and bounded-treedepth landscape of `1405.0847v1`:

- **Theorem 1 (Master Engine — Reversible Clocked 1-Change SRS with Universal Trash).** *There exists a fixed finite alphabet $\Gamma' = \Gamma'_0 \cup \Gamma'_1 \cup \Gamma'_{\mathsf{L}} \cup \Gamma'_{\mathsf{R}} \cup \{\mathsf{T}\}$ and a fixed 2-balanced symmetric string rewriting system $(\Gamma', S)$ in which every rule $\{a_1 a_2, b_1 b_2\} \in S$ modifies at most one symbol ($a_1 = b_1$ or $a_2 = b_2$), together with a logspace reduction mapping every instance $x \in \{0, 1\}^n$ of a $\mathrm{PSPACE}$-complete language $L$ to a binary type vector $\tau(x) = (\mathsf{L}, \tau_1, \dots, \tau_m, \mathsf{R})$ of polynomial length $m + 2$, such that the rewriting graph $\mathcal{G}_S(x)$ on the full product word space $\prod_{i=0}^{m+1} (\Gamma'_{\tau_i} \cup \{\mathsf{T}\})$ has:*
  - *exactly **1 connected component** if $x \in L$,*
  - *exactly **2 connected components** if $x \notin L$.*

- **Theorem 2 ($\mathrm{PSPACE}$-Completeness in Bounded Bandwidth).** *There exist universal constants $b, k \in \mathbb{N}$ such that Solution-Graph Connectivity is $\mathrm{PSPACE}$-complete for:*
  1. **`Shortest Path Connectivity`** *on graphs of bandwidth at most $b$;*
  2. **`Maximum Independent Set Connectivity`** *on graphs of bandwidth at most $b$, under all three standard models:* **Token Jumping (TJ)**, **Token Sliding (TS)**, *and* **Token Addition and Removal ($\mathrm{TAR}(\alpha(G)-1)$)**;
  3. **`$k$-List-Coloring Connectivity`** *on chains of onions of width at most $b$ (hence bandwidth at most $b$ and pathwidth $2$).*

- **Theorem 3 (Fixed Loopless Digraph `$H^*$-Coloring Connectivity` on Oriented Paths).** *There exists a single fixed loopless acyclic digraph $H^*$ such that `$H^*$-Coloring Connectivity` is $\mathrm{PSPACE}$-complete even when restricted to orientations of paths (bandwidth $1$, pathwidth $1$).*

- **Theorem 4 (Bounded-Treedepth Linear-Time `FPT` Algorithm & Exact Dichotomy).**
  1. *For every digraph $H$ (possibly with loops) and every integer $t \ge 1$, `$H$-Coloring Connectivity` on loopless digraphs $G$ of treedepth at most $t$ can be decided in time $O_{H,t}(|V(G)|)$ (in particular, in polynomial time for fixed $H$ and $t$).*
  2. *(Exact Dichotomy, assuming $\mathrm{P} \neq \mathrm{PSPACE}$): Let $H^*$ be the fixed loopless digraph of Theorem 3. For any class $\mathcal{C}$ of loopless graphs closed under taking subgraphs, the following are equivalent:*
     - *(i) $\mathcal{C}$ has bounded treedepth;*
     - *(ii) `$H$-Coloring Connectivity` on orientations of $\mathcal{C}$ is in $\mathrm{P}$ for every digraph $H$;*
     - *(iii) `$H^*$-Coloring Connectivity` on orientations of $\mathcal{C}$ is in $\mathrm{P}$.*

*(Note on `PSPACE`-membership: For all problems in Theorems 2 and 3, a solution fits in polynomial space and validity/adjacency are polynomial-time checkable. Non-connectivity is decided in $\mathrm{NPSPACE}$ by guessing two valid solutions $s, t$ and running Savitch's deterministic $\mathrm{PSPACE}$ reachability check to verify $s \not\leftrightarrow^* t$; by Savitch's Theorem and Immerman–Szelepcsényi / $\mathrm{PSPACE} = \mathrm{coPSPACE} = \mathrm{NPSPACE}$, Solution-Graph Connectivity belongs to $\mathrm{PSPACE}$.)*

*(Remark on unrestricted `$k$-Coloring Connectivity` [$k$-mixing] and bare undirected cycles: see §7 for why Wrochna's frozen $k$-clique gadget in Proposition `propo:kcoloring` always yields $\ge k!$ components and why unrestricted $k$-mixing without lists is a distinct symmetry-breaking problem.)*

---

## 2. Proof of Theorem 1: Reversible Clocked SRS with `pz`, `sh`, and Universal Trash

### 2.1. Quadruple-Normal-Form Reversible Polynomial-Space TM $M_0$

Fix a $\mathrm{PSPACE}$-complete language $L \subseteq \{0, 1\}^*$. By **Lange, McKenzie, and Tapp (2000)** (*J. Comput. Syst. Sci.* 60(2):354–367; equivalently **Bennett 1989**, *SIAM J. Comput.* 18(4):766–776, $\mathrm{RSPACE}(S) \supseteq \mathrm{DSPACE}(\sqrt{S})$), there exists a deterministic **reversible** single-tape Turing machine $M'_0$ deciding $L$ in polynomial space $s(n) \ge n$ and halting on every input $x \in \{0, 1\}^n$ in strictly fewer than $2^{c_0 s(n)}$ steps (for a constant integer $c_0 \ge 1$).

To encode $x \in \{0, 1\}^n$ using only a **binary** static track $\tau_i \in \{0, 1\}$ (needed uniformly for Theorems 1–3), encode each symbol of the padded input $x_1 \dots x_n \mathsf{B}^{s(n)-n}$ into two binary cells:
$$0 \mapsto \mathtt{01}, \qquad 1 \mapsto \mathtt{10}, \qquad \mathsf{B} \mapsto \mathtt{00},$$
padded with further $\mathtt{00}$ pairs to total interior length $m := 2 \cdot \max(s(n), c_0 s(n)) + 2 = \Theta(s(n))$ so that $M'_0$ halts in strictly fewer than $2^m - 2$ steps and never leaves the interior tape cells $\{1, \dots, m\}$. Modifying $M'_0$ reversibly at startup to read the 2-bit encoded input directly on cells $1, \dots, m$ yields a reversible single-tape TM $M_0 = (Q_0, \Sigma_0, q_{\mathrm{init}}, q_{\mathrm{acc}}, q_{\mathrm{rej}}, \delta_0)$ with $\{0, 1\} \subseteq \Sigma_0$ that:
1. starts with head at cell $1$ in state $q_{\mathrm{init}}$ on tape $\tau_1 \dots \tau_m \in \{0, 1\}^m$ (and never moves onto end-markers $\mathsf{L}$ at cell $0$ or $\mathsf{R}$ at cell $m+1$);
2. halts in at most $2^m - 3$ steps in unique halting state $q_{\mathrm{acc}}$ (if $x \in L$) or $q_{\mathrm{rej}}$ (if $x \notin L$), neither having any outgoing transition;
3. has **quadruple normal form**: starting from Lange–McKenzie–Tapp's globally reversible quadruple form (where every state $q' \in Q'_0 \setminus \{q_{\mathrm{init}}\}$ already has a unique incoming head-movement direction $d(q') \in \{\cdot, L, R\}$ and $(q, a) \mapsto (q', b)$ is injective on all 1-head configurations), split each reversible transition $(q, a) \to (q', b, d)$ into an in-place read/write step $(q, a) \to (\tilde{q}'_d, b, \cdot)$ followed (when $d \neq \cdot$) by a symbol-preserving shift $(\tilde{q}'_d, b) \xrightarrow{d} q'$ (restricted to $b \in \mathrm{Img}(\tilde{q}'_d)$), and give $q_{\mathrm{init}}$ zero incoming transitions in $M_0$ (prepending a fresh $q_{\mathrm{init}}$ if needed). This yields a disjoint partition
   $$Q_0 = \{q_{\mathrm{init}}\} \sqcup Q_{\mathrm{stay}} \sqcup Q_{\mathrm{fromR}} \sqcup Q_{\mathrm{fromL}}$$
   such that every transition of $M_0$ is a 2-cell local rule, the global transition digraph on **all** 1-head configurations of $M_0$ (including unreachable ones) has in-degree $\le 1$ and out-degree $\le 1$, and for every $q \in Q_0 \setminus \{q_{\mathrm{init}}\}$ whether a configuration with head in state $q$ has a valid $M_0$-predecessor is determined purely by a 1-cell check (if $q \in Q_{\mathrm{stay}}$), the pair `(head cell, right cell)` (if $q \in Q_{\mathrm{fromR}}$, i.e., shifted left from the right neighbor), or the pair `(left cell, head cell)` (if $q \in Q_{\mathrm{fromL}}$, i.e., shifted right from the left neighbor).

### 2.2. Full 2-Balanced Symmetric SRS $(\Gamma, R)$

Fix tape positions $0, 1, \dots, m, m+1$ with static type $\tau_0 = \mathsf{L}$, $\tau_i \in \{0, 1\}$ for $1 \le i \le m$, and $\tau_{m+1} = \mathsf{R}$. Let $\mathsf{T}$ be a fresh **trash symbol**.

**Non-trash cell symbols.**
- **Interior cell** ($\tau \in \{0, 1\}$): a tuple $(\tau,\; w,\; b,\; pz,\; sh,\; h)$ where:
  - $w \in \Sigma_0$ is the work-tape symbol of $M_0$;
  - $(b, pz) \in \{(0, 1),\; (0, 0),\; (1, 0),\; (0, 2)\}$ is the big-endian clock bit $b$ (cell $1$ = MSB, cell $m$ = LSB) together with a **3-valued prefix-zero flag** $pz \in \{0, 1, 2\}$ (`1` = all bits $b_1 \dots b_i$ are $0$; `0` = some bit $b_r = 1$ with $r \le i$; `2` = bit $b_i$ was just cleared $1 \to 0$ during carry-left `INC` and awaits `RET_R`);
  - $sh \in \{0, 1_M, 1_H, 2\}$ is the **stage flag** immediately to the right of cell $i$;
  - $h \in \{\bot\} \cup \{\mathsf{M}_{q'} : q' \in Q_0 \setminus \{q_{\mathrm{init}}\}\} \cup Q_{\mathrm{all}} \cup (Q_{\mathrm{clock}} \times \{\mathsf{M}_{q'} : q' \in Q_0 \setminus \{q_{\mathrm{init}}\}\})$ records whether the cell holds neither head nor marker ($\bot$), a marker $\mathsf{M}_{q'}$ storing the next $M_0$-state $q'$, a head alone, or both a clock head and a marker.
  Here $Q_{\mathrm{all}} := Q_0 \sqcup \widehat{Q}_0 \sqcup \{\mathsf{INIT\_L}\} \sqcup Q_{\mathrm{clock}}$, where $\widehat{Q}_0 := \{\widehat{q} : q \in Q_0 \setminus \{q_{\mathrm{init}}\}\}$ are post-$M_0$-step states and $Q_{\mathrm{clock}} := \{\mathsf{GO\_R}, \mathsf{INC}, \mathsf{TURN}, \mathsf{RET\_R}, \mathsf{GO\_L}\}$.
- **Left end-marker** ($\tau_0 = \mathsf{L}$): $(\mathsf{L},\; pz_0 = 1,\; sh_0,\; h_0)$ with $sh_0 \in \{0, 1_H, 2\}$ and $h_0 \in \{\bot,\; \mathsf{INIT\_DONE},\; \mathsf{OVERFLOW}\}$.
- **Right end-marker** ($\tau_{m+1} = \mathsf{R}$): $(\mathsf{R},\; sh_{m+1} = 2,\; h_{m+1})$ with $h_{m+1} \in \{\bot,\; \mathsf{INIT\_L},\; \mathsf{INC\_START},\; \mathsf{GO\_L\_START}\}$.

Let $\Gamma_\tau$ denote the set of non-trash symbols of static type $\tau \in \{\mathsf{L}, 0, 1, \mathsf{R}\}$, and $\Gamma := \Gamma_{\mathsf{L}} \sqcup \Gamma_0 \sqcup \Gamma_1 \sqcup \Gamma_{\mathsf{R}} \sqcup \{\mathsf{T}\}$.

**Local 2-cell invariants.** A word $W = a_0 a_1 \dots a_{m+1} \in \prod_{i=0}^{m+1} \Gamma_{\tau_i}$ (containing no $\mathsf{T}$) is called **locally well-formed** if every adjacent pair $(a_{i-1}, a_i)$ ($1 \le i \le m+1$) satisfies BOTH of the following 2-cell invariants (and boundary conditions $h_0 = \bot \implies sh_0 = 0$; $h_0 = \mathsf{INIT\_DONE} \implies sh_0 = 2$; $h_0 = \mathsf{OVERFLOW} \implies sh_0 = 1_H$; $sh_{m+1} = 2$):

1. **Stage invariant (`sh`, enforces exact 1-head + exact marker parity):**
   Let $sh_{\mathrm{in}}(a_i) := sh(a_{i-1})$ (with $sh_{\mathrm{in}}(a_0) := 0$) and $sh_{\mathrm{out}}(a_i) := sh(a_i)$. The transition $sh_{\mathrm{in}}(a_i) \to sh_{\mathrm{out}}(a_i)$ must obey:
   - If $h(a_i) = \bot$: $sh_{\mathrm{out}} = sh_{\mathrm{in}}$.
   - If $h(a_i) \in Q_0 \cup \widehat{Q}_0 \cup \{\mathsf{INIT\_L}, \mathsf{INIT\_DONE}\}$ or $h(a_i) \in Q_{\mathrm{clock}} \times \{\mathsf{M}_{q'}\}$: $(sh_{\mathrm{in}}, sh_{\mathrm{out}}) = (0, 2)$.
   - If $h(a_i) = \mathsf{M}_{q'}$ (marker only): $(sh_{\mathrm{in}}, sh_{\mathrm{out}}) \in \{(0, 1_M),\; (1_H, 2)\}$.
   - If $h(a_i) \in Q_{\mathrm{clock}} \cup \{\mathsf{INC\_START}, \mathsf{GO\_L\_START}, \mathsf{OVERFLOW}\}$ (clock head only): $(sh_{\mathrm{in}}, sh_{\mathrm{out}}) \in \{(0, 1_H),\; (1_M, 2)\}$.
   - In particular, at cell $0$ (`sh_in = 0`), `OVERFLOW` gives $0 \to 1_H$ (since marker $\mathsf{M}_{q'}$ sits strictly to its right in $\{1, \dots, m\}$, switching $1_H \to 2$), while `INIT_DONE` gives $0 \to 2$; at cell $m+1$ (`sh_out = 2`), `(INIT_L, R)` has $(0, 2)$, and `(INC_START, R)` / `(GO_L_START, R)` have $(1_M, 2)$.

   *Check (1-head / marker characterization):* Starting at $0$ before cell $0$ and ending at $sh_{m+1} = 2$, the directed graph on $\{0, 1_M, 1_H, 2\}$ with arcs $0 \to 2$, $0 \to 1_M \to 2$, $0 \to 1_H \to 2$ is strictly acyclic; hence every locally well-formed word contains **exact one head**, together with **zero markers** iff the head is in $Q_0 \cup \widehat{Q}_0 \cup \{\mathsf{INIT\_L}, \mathsf{INIT\_DONE}\}$, and **exact one marker** $\mathsf{M}_{q'}$ (on the side indicated by $1_M$ or $1_H$, or co-located with the head on $0 \to 2$) iff the head is in $Q_{\mathrm{clock}} \cup \{\mathsf{INC\_START}, \mathsf{GO\_L\_START}, \mathsf{OVERFLOW}\}$.

2. **3-valued Prefix-Zero invariant (`pz`):**
   For every interior cell $i \in \{1, \dots, m\}$:
   - If $pz_i \in \{0, 1\}$: $pz_i = 1 \iff (pz_{i-1} = 1 \text{ and } b_i = 0)$ (recall $pz_0 = 1$ at $\mathsf{L}$), AND $pz_{i-1} \neq 2$ (once `pz = 2` starts, it continues unbroken to cell $m$!).
   - If $pz_i = 2$: $b_i = 0$, AND either $pz_{i-1} = 2$ or cell $i-1$ holds the head in $\{\mathsf{INC}, \mathsf{TURN}, \mathsf{RET\_R}, \mathsf{OVERFLOW}\}$ (possibly co-located with a marker).
   - Conversely, if cell $i-1$ ($1 \le i \le m$, or $i-1 = 0$ with `OVERFLOW`) holds the head in $\{\mathsf{INC}, \mathsf{TURN}, \mathsf{RET\_R}, \mathsf{OVERFLOW}\}$, then $a_i$ MUST satisfy $pz_i = 2$ (when $i \le m$; automatically vacuous when $i = m+1$ since $a_{m+1}$ is $\mathsf{R}$).

   *Check (`pz` characterization):* In every locally well-formed word:
   - If the head is NOT in $\{\mathsf{INC}, \mathsf{TURN}, \mathsf{RET\_R}, \mathsf{OVERFLOW}\}$: NO cell has $pz_i = 2$, and $pz_i = 1 \iff b_1 = \dots = b_i = 0$ for all $1 \le i \le m$. In particular, $pz_m = 1 \iff b_1 = \dots = b_m = 0$.
   - If the head IS in $\{\mathsf{INC}, \mathsf{TURN}, \mathsf{RET\_R}, \mathsf{OVERFLOW}\}$ at cell $r \in \{0, \dots, m\}$: every cell $i \le r$ has $pz_i \in \{0, 1\}$ obeying $pz_i = 1 \iff b_1 = \dots = b_i = 0$, and every cell $i > r$ ($r < i \le m$) has $(b_i, pz_i) = (0, 2)$.

**Active Forward Transition Rules $R_{\mathrm{act}}$ (all 2-cell rules, symmetric closure taken in $R$).**
Every active rule preserves static types $\tau$, preserves local well-formedness (`sh` and `pz`), and is 1-to-1 (every locally well-formed word has forward out-degree $\le 1$ and backward in-degree $\le 1$):

1. **Initialization sweep (`INIT_L` $\to$ `INIT_DONE` $\to$ `q_init`):**
   - `INIT_L` starts at cell $m+1$ ($\mathsf{R}$) with $pz_m = 1$: no backward rule enters `(pz_m = 1)(INIT_L, R)`.
   - Walking left across cells $m+1 \to m \to \dots \to 1$: whenever the left cell $i$ has $pz_i = 1$ AND $w_i = \tau_i$, `INIT_L` steps left from $i+1$ to $i$ (updating $sh$ from $(0, 2)$ to $(2, 2)$).
   - Stepping onto $\mathsf{L}$ (cell $0$): when cell $1$ has `INIT_L` with $pz_1 = 1, w_1 = \tau_1$, `(L, sh=0, bot)(cell 1, INIT_L) -> (L, sh=2, INIT_DONE)(cell 1, bot)`.
   - Entering $M_0$: `(L, sh=2, INIT_DONE)(cell 1, w_1=\tau_1, pz_1=1, bot) -> (L, sh=0, bot)(cell 1, w_1=\tau_1, pz_1=1, q_init)`.
2. **One quadruple step of $M_0$:**
   - For every non-halting $q \in Q_0 \setminus \{q_{\mathrm{acc}}, q_{\mathrm{rej}}\}$ and every transition of $M_0$ from $q$ to $q' \in Q_0$, execute the corresponding 2-cell rule (stay rules operate on the head cell paired with its right neighbor, leaving the right neighbor unchanged; left/right shifts move the head 1 cell while updating $sh$) and land in the **post-step state** $\widehat{q}' \in \widehat{Q}_0$.
3. **Deposit marker & walk right (`GO_R`):**
   - In-place (paired with right neighbor): $\widehat{q}' \to (\mathsf{GO\_R}, \mathsf{M}_{q'})$ (keeping $sh = 2$).
   - `GO_R` walks right cell by cell to $\mathsf{R}$, leaving $\mathsf{M}_{q'}$ behind on its first step (updating $sh$: $0 \to 1_M$ at $\mathsf{M}_{q'}$, $1_M \to 1_M$ in between, $1_M \to 2$ at `GO_R`). Upon reaching $\mathsf{R}$, enters `INC_START` at cell $m+1$.
4. **Carry-left binary clock increment (`INC_START` $\to$ `INC` $\to$ `TURN` $\to$ `RET_R`):**
   - `INC_START` at $\mathsf{R}$ steps left onto cell $m$ as `INC` (co-locating with $\mathsf{M}_{q'}$ if $\mathsf{M}_{q'}$ is at cell $m$).
   - `INC` at cell $r \in \{1, \dots, m\}$:
     - If $(b_r, pz_r) = (1, 0)$: flips cell $r$ to $(b_r, pz_r) = (0, 2)$ and moves head left to cell $r - 1$ as `INC` (or onto $\mathsf{L}$ as `OVERFLOW` if $r = 1$), updating $sh$ cleanly when crossing $\mathsf{M}_{q'}$ (`(1_M, 2) -> (2, 2)` on `(r-1, r)` when stepping onto $\mathsf{M}_{q'}$ at $r - 1$, and `(0, 2) -> (1_H, 2)` on `(r-1, r)` when stepping off $\mathsf{M}_{q'}$ at $r$ to $r - 1$).
     - If $(b_r, pz_r) = (0, pz_{r-1})$ (checked in the 2-cell pair `(cell r-1, cell r)`!): flips cell $r$ **in place** to `(TURN, b_r = 1, pz_r = 0)`. (Reversibility: `pz_{r-1}` sits untouched in cell $r-1$, restoring the old `pz_r = pz_{r-1}` uniquely!)
   - `TURN` at cell $j \in \{1, \dots, m\}$ (with $b_j = 1, pz_j = 0$):
     - If $j < m$: steps right onto cell $j + 1$ (which has $(b_{j+1}, pz_{j+1}) = (0, 2)$) as `RET_R`, changing cell $j+1$ to $(b_{j+1}, pz_{j+1}) = (0, 0)$ (and updating $sh$ if crossing $\mathsf{M}_{q'}$).
     - If $j = m$: steps right onto $\mathsf{R}$ as `GO_L_START`.
   - `RET_R` at cell $r \in \{j+1, \dots, m\}$ (with $b_r = 0, pz_r = 0$):
     - If $r < m$: steps right onto cell $r + 1$ (which has $(b_{r+1}, pz_{r+1}) = (0, 2)$), changing cell $r+1$ to $(b_{r+1}, pz_{r+1}) = (0, 0)$ (updating $sh$ if crossing $\mathsf{M}_{q'}$).
     - If $r = m$: steps right onto $\mathsf{R}$ as `GO_L_START`.
     *(Reversibility at `RET_R` / `GO_L_START`: looking at the left cell $r-1$, $b_{r-1} = 1$ uniquely came from `TURN` at $r-1$, whereas $(b_{r-1}, pz_{r-1}) = (0, 0)$ uniquely came from `RET_R` at $r-1$, while $(b_m, pz_m) = (0, 1)$ at `(GO_L_START, R)` has **NO** predecessor!)*
5. **Return to marker & resume $M_0$ (`GO_L_START` $\to$ `GO_L` $\to$ $q'$):**
   - `GO_L_START` at $\mathsf{R}$ steps left onto cell $m$ as `GO_L` (only when $pz_m = 0$!).
   - `GO_L` walks left across `sh = 1_M` non-marker cells until stepping onto $\mathsf{M}_{q'}$ as `(GO_L, M_{q'})`.
   - In-place (paired with right neighbor): `(GO_L, M_{q'}) -> q'` (picking up $\mathsf{M}_{q'}$, leaving `sh = 2` and resuming $M_0$ in state $q'$!).

**Escape pairs $E_{\mathrm{esc}} \subseteq (\Gamma \setminus (\Gamma_{\mathsf{R}} \cup \{\mathsf{T}\})) \times (\Gamma \setminus (\Gamma_{\mathsf{L}} \cup \{\mathsf{T}\}))$ and Trash Propagation.**
Add the symmetric 2-cell rules $\{ab, \mathsf{T}b\}$ (and $\{\mathsf{T}b, \mathsf{T}\mathsf{T}\}$) for every pair $ab \in E_{\mathrm{esc}}$ (restricted to valid adjacent static types $(\tau, \tau') \in \{\mathsf{L}, 0, 1\} \times \{0, 1, \mathsf{R}\}$, so no rule ever places a $\Gamma_{\mathsf{R}}$-symbol on the left or a $\Gamma_{\mathsf{L}}$-symbol on the right) where $ab$ is:
- **(E1) Local invariant violation:** any adjacent pair $ab$ violating the `sh` invariant or the 3-valued `pz` invariant (or boundary rules at $\mathsf{L}, \mathsf{R}$);
- **(E2) Input-tape mismatch during `INIT_L`:** any pair $(a, b)$ where $b$ carries `INIT_L` (at cell $i+1$) and $a$ (at interior cell $i$) has $w(a) \neq \tau(a)$ (or $pz(a) \neq 1$);
- **(E3) Accepting state:** any pair $(a, b)$ where $a$ or $b$ carries head state $q_{\mathrm{acc}}$;
- **(E4) Local no-predecessor escape:** every head state $q$ (at its cell; co-located clock+marker states `(q_clk, M_{q'})` with $q_{\mathrm{clk}} \in \{\mathsf{INC}, \mathsf{TURN}, \mathsf{RET\_R}, \mathsf{GO\_L}\}$ inherit $d_{\mathrm{pred}}(q_{\mathrm{clk}})$) has a unique **predecessor-check side** $d_{\mathrm{pred}}(q) \in \{\text{left}, \text{right}\}$:
  - `right`: `INIT_L` (at interior cells), `INIT_DONE` (at cell $0$), `OVERFLOW` (at cell $0$), `INC` / `(INC, M_{q'})`, `GO_L` / `(GO_L, M_{q'})`, `(GO_R, M_{q'})` (stay target from $\widehat{q}'$), $q' \in Q_0 \setminus \{q_{\mathrm{init}}\}$ (stay target from `(GO_L, M_{q'})`), and $\widehat{q}' \in \widehat{Q}_0$ where $q' \in Q_{\mathrm{stay}} \cup Q_{\mathrm{fromR}}$;
  - `left`: `INIT_L` (at cell $m+1$, $\mathsf{R}$), `q_init` (only entered from `(L, INIT_DONE)` at cell $0$), `GO_R` (head alone), `INC_START` (at $\mathsf{R}$), `TURN` / `(TURN, M_{q'})`, `RET_R` / `(RET_R, M_{q'})`, `GO_L_START` (at $\mathsf{R}$), and $\widehat{q}' \in \widehat{Q}_0$ where $q' \in Q_{\mathrm{fromL}}$.
  For every locally well-formed pair $ab$ containing head $q$ on the opposite side of $d_{\mathrm{pred}}(q)$ such that:
  - $ab$ is **NOT** the output of any active forward rule in $R_{\mathrm{act}}$, AND
  - $ab$ is **NOT** a valid initial pair $(a_m, (\mathsf{R}, sh=2, \mathsf{INIT\_L}))$ with $pz(a_m) = 1$,
  place $ab \in E_{\mathrm{esc}}$.
- **(E5) Trash propagation:** add $\{a\mathsf{T}, \mathsf{T}\mathsf{T}\}$ for all $a \in \Gamma \setminus (\Gamma_{\mathsf{R}} \cup \{\mathsf{T}\})$ and $\{\mathsf{T}a, \mathsf{T}\mathsf{T}\}$ for all $a \in \Gamma \setminus (\Gamma_{\mathsf{L}} \cup \{\mathsf{T}\})$ (so no rule ever places a $\Gamma_{\mathsf{L}}$-symbol on the right or a $\Gamma_{\mathsf{R}}$-symbol on the left).

Let $R$ be the symmetric closure of $R_{\mathrm{act}}$, (E1)–(E4), and (E5).

### 2.3. Proof of Exact `1` vs `2` Component Dichotomy for $(\Gamma, R)$

Let $\mathcal{W}(x) := \prod_{i=0}^{m+1} (\Gamma_{\tau_i} \cup \{\mathsf{T}\})$. Let $\mathcal{T} \subseteq \mathcal{W}(x)$ be the connected component of $\mathsf{T}^{m+2}$ in $\mathcal{G}_R(x)$.

1. **All trash-containing and malformed words lie in $\mathcal{T}$.** By (E5), any word containing $\mathsf{T}$ reaches $\mathsf{T}^{m+2}$ in at most $m+1$ steps (note $\mathsf{T}$ is permitted at every position $i$). By (E1), every word violating `sh` or `pz` has an adjacent pair in $E_{\mathrm{esc}}$, hence reaches $\mathcal{T}$ in 1 step.
2. **Acyclicity of $R_{\mathrm{act}}$ on all locally well-formed words.** Define on every locally well-formed word $W$ the lexicographic potential $(\mathrm{clk}(W), \mathrm{sub}(W)) \in \mathbb{N}^2$, where
   $$\mathrm{clk}(W) := \begin{cases} \sum_{i=1}^m \mathbf{1}[b_i = 1 \text{ or } pz_i = 2] \cdot 2^{m-i} & \text{if head } \in \{\mathsf{INC}, \mathsf{OVERFLOW}\}, \\ \sum_{i=1}^m b_i \cdot 2^{m-i} & \text{otherwise,} \end{cases}$$
   and $\mathrm{sub}(W) \in \{0, \dots, 4m + 7\}$ is the single global micro-phase rank:
   - `INIT_L` at cell $i \in \{1, \dots, m+1\}$: $m + 1 - i$; `INIT_DONE` at cell $0$: $m + 1$;
   - `TURN` (with or without $\mathsf{M}_{q'}$) at cell $j \in \{1, \dots, m\}$: $0$;
   - `RET_R` (with or without $\mathsf{M}_{q'}$) at cell $i \in \{1, \dots, m\}$: $i$;
   - `GO_L_START` at cell $m+1$: $m + 1$;
   - `GO_L` (alone) at cell $i \in \{1, \dots, m\}$: $2m + 2 - i$; `(GO_L, M_{q'})` at cell $i$: $2m + 2$;
   - $q \in Q_0$ at cell $i$: $2m + 3$; $\widehat{q}' \in \widehat{Q}_0$ at cell $i$: $2m + 4$;
   - `(GO_R, M_{q'})` at cell $i$: $2m + 5$; `GO_R` (alone) at cell $i \in \{1, \dots, m\}$: $2m + 5 + i$;
   - `INC_START` at cell $m+1$: $3m + 6$; `INC` (with or without $\mathsf{M}_{q'}$) at cell $i \in \{1, \dots, m\}$: $4m + 7 - i$; `OVERFLOW` at cell $0$: $4m + 7$.

   On every forward rule of $R_{\mathrm{act}}$:
   - `INC_START` $\to$ `INC` at cell $m$: before the step no cell has $pz_i = 2$, so both clock formulas agree ($\mathrm{clk}$ is unchanged) while $\mathrm{sub}$ increases from $3m + 6$ to $3m + 7$;
   - `INC` flipping $(b_r, pz_r): (1, 0) \to (0, 2)$ leaves $\mathbf{1}[b_r = 1 \vee pz_r = 2] = 1$ unchanged, so $\mathrm{clk}(W)$ is constant while $\mathrm{sub}(W)$ increases by $+1$;
   - `INC` $\to$ `TURN` at cell $j$: by the 3-valued `pz` invariant on locally well-formed words, every cell $i > j$ has $(b_i, pz_i) = (0, 2)$ and every cell $i \le j$ has $pz_i \in \{0, 1\}$, with $b_j = 0$ before and $b_j = 1$ after; hence $\mathrm{clk}$ increases from $\sum_{i < j} b_i 2^{m-i} + (2^{m-j} - 1)$ to $\sum_{i < j} b_i 2^{m-i} + 2^{m-j} = \mathrm{clk} + 1$;
   - every other forward rule leaves $\mathrm{clk}(W)$ constant and strictly increases $\mathrm{sub}(W)$ (note $m \ge 1$, so `INIT_DONE` $\to q_{\mathrm{init}}$ increases $m + 1 < 2m + 3$, and `GO_L` at $i + 1 \to (\mathsf{GO\_L}, \mathsf{M}_{q'})$ at $i \ge 1$ increases $2m + 1 - i \le 2m < 2m + 2$).

   Therefore the active transition graph on all locally well-formed words has in-degree $\le 1$, out-degree $\le 1$, and **no cycles**: it is a disjoint union of finite directed paths.
3. **Every path not starting at $c_0(x)$ merges into $\mathcal{T}$.** Let $P$ be any maximal directed path of locally well-formed words, with start vertex $W_{\mathrm{start}}$ (active in-degree $0$). Notice that every forward rule $(a', b') \to (c, d)$ of $R_{\mathrm{act}}$ preserves the external boundary values of both `sh` ($sh_{\mathrm{in}}(a') = sh_{\mathrm{in}}(c)$, $sh_{\mathrm{out}}(b') = sh_{\mathrm{out}}(d)$) and `pz` (left `pz` compatibility and right `pz = 2` requirement), so whenever a locally well-formed word's 2-cell pair on side $d_{\mathrm{pred}}(q)$ matches the output $(c, d)$ of a forward rule, applying that rule backwards yields a locally well-formed active predecessor. Contrapositively:
   - If $W_{\mathrm{start}}$ does NOT have head `INIT_L` at cell $m+1$ ($\mathsf{R}$) with $pz_m = 1$: since $W_{\mathrm{start}}$ has active in-degree $0$, its 2-cell pair on side $d_{\mathrm{pred}}(q)$ matches no forward rule output in $R_{\mathrm{act}}$, so by (E4) $W_{\mathrm{start}}$ escapes to $\mathcal{T}$ in 1 step.
   - If $W_{\mathrm{start}}$ DOES have head `INIT_L` at $\mathsf{R}$ with $pz_m = 1$: by the `pz` invariant, $b_1 = \dots = b_m = 0$ and $pz_1 = \dots = pz_m = 1$. If $w_i \neq \tau_i$ for any $i \in \{1, \dots, m\}$, let $i^*$ be the largest such index; following $P$ forward walks `INIT_L` leftwards from $m+1$ to $i^*+1$, where `(cell i*, cell i*+1)` triggers (E2) and escapes to $\mathcal{T}$. Otherwise $w_i = \tau_i$ for all $i$, so $W_{\mathrm{start}} = c_0(x)$ is the **unique** initial configuration!
4. **Fate of $c_0(x)$'s path $P_0$.** Starting from $c_0(x)$, $P_0$ executes `INIT_L`, enters $q_{\mathrm{init}}$ at cell $1$ with clock $0$, and faithfully simulates $M_0(x)$ step-by-step while incrementing the clock $0 \to 1 \to \dots \to T(x) < 2^m - 2$ (never hitting `OVERFLOW`). Every non-initial vertex of $P_0$ is locally well-formed, matches `w = tau` during `INIT_L`, and is produced by a forward rule of $R_{\mathrm{act}}$, so none of (E1), (E2), (E4), (E5) ever fires on $P_0$.
   - If $x \in L$: $P_0$ reaches $q_{\mathrm{acc}}$, triggering (E3) into $\mathcal{T}$. Hence $\mathcal{G}_R(x)$ has **1 connected component**.
   - If $x \notin L$: $P_0$ halts at $q_{\mathrm{rej}}$ (no outgoing rule, no escape). Hence $P_0$ is a completely isolated component disjoint from $\mathcal{T}$, so $\mathcal{G}_R(x)$ has **2 connected components** ($P_0$ and $\mathcal{T}$).

### 2.4. Lemma 1: $\phi$-Preserving Reduction to a 1-Change 2-Balanced SRS $(\Gamma', S)$

Let $R = R_1 \sqcup R_2$ where $R_1$ consists of rules $\{a_1 a_2, b_1 b_2\}$ with $a_1 = b_1$ or $a_2 = b_2$ (note all escapes $\{ab, \mathsf{T}b\}$ and all trash propagations $\{\mathsf{T}a, \mathsf{T}\mathsf{T}\}, \{a\mathsf{T}, \mathsf{T}\mathsf{T}\}$ are already in $R_1$!) and $R_2$ consists of active rules where both symbols change ($a_1 \neq b_1$ and $a_2 \neq b_2$, preserving the static types $\tau(a_1) = \tau(b_1)$ and $\tau(a_2) = \tau(b_2)$).

*Why naive stray-$X_r/Y_r$ escapes fail:* Adding naive escape rules $\{d Y_r, d \mathsf{T}\}$ for $d \notin \{X_r, b_1\}$ breaks rejecting instances: after a head moves left via $a_1 a_2 \to X_r a_2 \to X_r Y_r \to b_1 Y_r$, the head sits at $b_1$ while $Y_r$ sits untouched on its right; the next TM rule on `(pos i-1, pos i)` changes $b_1$ to a non-head symbol $d$, whereupon a naive stray-$Y_r$ escape leaks $c_0(x)$ directly into $\mathcal{T}$!

**Exact $\phi$-Preserving Construction.** For each $r = \{a_1 a_2, b_1 b_2\} \in R_2$, introduce two fresh symbols $X_r$ (assigned static type $\tau(a_1)$, allowed at positions $0 \le i \le m$, never at $m+1$) and $Y_r$ (assigned static type $\tau(a_2)$, allowed at positions $1 \le i \le m+1$, never at $0$). Set $\Gamma' := \Gamma \cup \{X_r, Y_r : r \in R_2\}$. Define the word decoding $\phi : (\Gamma')^{m+2} \to \Gamma^{m+2}$ by replacing every adjacent pair $X_r Y_r$ by $a_1 a_2$ (non-overlapping since $\{X_r\} \cap \{Y_{r'}\} = \emptyset$), then replacing every remaining $X_r$ by $a_1$ and every remaining $Y_r$ by $b_2$. Define the symmetric 1-change rule set $S$ on $\Gamma'$ by:
1. All rules of $R_1$, plus boundary-respecting trash propagation $\{a\mathsf{T}, \mathsf{T}\mathsf{T}\}$ for all $a \in \Gamma' \setminus (\Gamma'_{\mathsf{R}} \cup \{\mathsf{T}\})$ and $\{\mathsf{T}a, \mathsf{T}\mathsf{T}\}$ for all $a \in \Gamma' \setminus (\Gamma'_{\mathsf{L}} \cup \{\mathsf{T}\})$;
2. For each $r = \{a_1 a_2, b_1 b_2\} \in R_2$, the four core 1-change rules:
   $$\{a_1 a_2, X_r a_2\}, \qquad \{X_r a_2, X_r Y_r\}, \qquad \{X_r Y_r, b_1 Y_r\}, \qquad \{b_1 Y_r, b_1 b_2\};$$
3. **Unconditional $\phi$-preserving elimination rules for unpaired $X_r, Y_r$:**
   - $\{X_r c,\; a_1 c\}$ for every $c \in \Gamma' \setminus (\Gamma'_{\mathsf{L}} \cup \{a_2, Y_r, \mathsf{T}\})$;
   - $\{d Y_r,\; d b_2\}$ for every $d \in \Gamma' \setminus (\Gamma'_{\mathsf{R}} \cup \{X_r, b_1, \mathsf{T}\})$.

*(By construction, no rule $\{u_1 u_2, v_1 v_2\} \in S$ ever has $u_1$ or $v_1$ in $\Gamma'_{\mathsf{R}}$, nor $u_2$ or $v_2$ in $\Gamma'_{\mathsf{L}}$.)*

**Proof of exact component bijection $\mathcal{G}_S(x) \leftrightarrow \mathcal{G}_R(x)$:**
- *Every rule of $S$ is 1-change and preserves $\phi$-reachability:* For every rule $\{u, v\} \in S$ applied to $W = \alpha u \beta \to W' = \alpha v \beta$:
  - Core rules: $a_1 a_2 \leftrightarrow X_r a_2$, $X_r a_2 \leftrightarrow X_r Y_r$, and $b_1 Y_r \leftrightarrow b_1 b_2$ all satisfy $\phi(W) = \phi(W')$; and $X_r Y_r \leftrightarrow b_1 Y_r$ gives $\phi(W) = \phi(\alpha) a_1 a_2 \phi(\beta) \leftrightarrow_R \phi(\alpha) b_1 b_2 \phi(\beta) = \phi(W')$.
  - Unconditional rules: in $X_r c \leftrightarrow a_1 c$ ($c \neq Y_r$), $X_r$ is not paired with $Y_r$, so $\phi(W) = \phi(W')$; in $d Y_r \leftrightarrow d b_2$ ($d \neq X_r$), $Y_r$ is not paired with $X_r$, so $\phi(W) = \phi(W')$.
  - Rules of $R_1$ and trash propagation map to $\phi(W) \leftrightarrow_R \phi(W')$ (or $\phi(W), \phi(W') \in \mathcal{T}$).
  Hence $W \leftrightarrow_S^* W' \implies \phi(W) \leftrightarrow_R^* \phi(W')$.
- *Conversely, every $W \in \mathcal{W}'(x)$ reaches $\phi(W)$ in $S$, and $R$-reachability lifts to $S$:*
  Clearly $u \leftrightarrow_R v \implies u \leftrightarrow_S^* v$ (4 steps for $R_2$, 1 step for $R_1$). For any $W \in \mathcal{W}'(x)$: if $W$ contains $\mathsf{T}$, both $W$ and $\phi(W)$ reach $\mathsf{T}^{m+2}$ in $S$. Otherwise, eliminate all $X_r, Y_r$ from $W$ in three passes: (i) replace every adjacent pair $X_r Y_r \to X_r a_2 \to a_1 a_2$; (ii) every remaining $X_r$ lies at a position $i \le m$, so it has a right neighbor $c \neq Y_r, \mathsf{T}$, and $\{X_r a_2, a_1 a_2\}$ or $\{X_r c, a_1 c\}$ replaces $X_r \to a_1$; (iii) every remaining $Y_r$ lies at a position $i \ge 1$, so it has a left neighbor $d \neq X_r, \mathsf{T}$, and $\{b_1 Y_r, b_1 b_2\}$ or $\{d Y_r, d b_2\}$ replaces $Y_r \to b_2$. The resulting word is precisely $\phi(W)$.

Therefore $\mathcal{G}_S(x)$ and $\mathcal{G}_R(x)$ have the **exact same number of connected components** (`1` iff $x \in L$, `2` iff $x \notin L$), proving Theorem 1. $\square$

---

## 3. Proof of Theorem 2: `H-Word`, `Shortest Path`, `MIS` (TJ/TS/TAR), and `$k$-List-Coloring`

### 3.1. Position-Constrained `H-Word` Connectivity

Let $(\Gamma', S)$ be the fixed 1-change 2-balanced symmetric SRS of Theorem 1, with $S = \{S_1, \dots, S_q\}$. Following Wrochna (`pathwidth.tex`, Theorem 3.1, L150–166), let $\tapeE, \tapeL, \tapeR, x_1, \dots, x_q$ be fresh symbols, $\Delta_1 := \{\tapeL, \tapeR, x_1, \dots, x_q\}$, and let $\Delta_2$ be the set of **boundary-typed pairs**:
$$\Delta_2 \;:=\; \big\{(\tapeE, a) : a \in \Gamma'_{\mathsf{L}} \cup \{\mathsf{T}\}\big\} \;\cup\; \big\{(a, b) : a \in \Gamma'_{\mathsf{L}} \cup \Gamma'_0 \cup \Gamma'_1 \cup \{\mathsf{T}\},\; b \in \Gamma'_0 \cup \Gamma'_1 \cup \Gamma'_{\mathsf{R}} \cup \{\mathsf{T}\}\big\} \;\cup\; \big\{(a, \tapeE) : a \in \Gamma'_{\mathsf{R}} \cup \{\mathsf{T}\}\big\},$$
so no symbol of $\Gamma'_{\mathsf{L}}$ ever occurs as the second coordinate of a pair $(a, b)$ with $a \neq \tapeE$, and no symbol of $\Gamma'_{\mathsf{R}}$ ever occurs as the first coordinate of a pair $(a, b)$ with $b \neq \tapeE$. Set $\Delta := \Delta_1 \cup \Delta_2$, and define the digraph $H = (\Delta, E)$ with arcs:
- $((a, b), (b, c))$ for all $(a, b), (b, c) \in \Delta_2$ with $b \in \Gamma'$;
- $(\tapeL, (\tapeE, a))$ for all $(\tapeE, a) \in \Delta_2$, and $((a, \tapeE), \tapeR)$ for all $(a, \tapeE) \in \Delta_2$;
- $((\cdot, a_1), x_r),\; ((\cdot, b_1), x_r),\; (x_r, (a_2, \cdot)),\; (x_r, (b_2, \cdot))$ for every $r \in \{1, \dots, q\}$ with $S_r = \{a_1 a_2, b_1 b_2\}$ and every pair $(\cdot, a_1), (\cdot, b_1), (a_2, \cdot), (b_2, \cdot) \in \Delta_2$ (including $\cdot = \tapeE$ at the boundaries, correcting the minor omission $\cdot \in \Gamma$ at `pathwidth.tex` L160).

For input $x \in \{0, 1\}^n$ with type vector $(\tau_0, \tau_1, \dots, \tau_{m+1})$ (length $L := m + 2$), set $M := L + 3$ and define the position-specific allowed symbol sets $\Delta^{(1)}, \dots, \Delta^{(M)} \subseteq \Delta$ by:
- $\Delta^{(1)} := \{\tapeL\}$, $\Delta^{(2)} := \{(\tapeE, a) : a \in \Gamma'_{\tau_0} \cup \{\mathsf{T}\}\}$, $\Delta^{(M-1)} := \{(a, \tapeE) : a \in \Gamma'_{\tau_{L-1}} \cup \{\mathsf{T}\}\}$, $\Delta^{(M)} := \{\tapeR\}$;
- for $j = 3, \dots, M - 2$ (corresponding to cell pair $(i, i+1)$ with $i = j - 3 \in \{0, \dots, L-2\}$):
  $$\Delta^{(j)} := \big((\Gamma'_{\tau_i} \cup \{\mathsf{T}\}) \times (\Gamma'_{\tau_{i+1}} \cup \{\mathsf{T}\})\big) \;\cup\; \big\{x_r : S_r = \{a_1 a_2, b_1 b_2\},\; a_1, b_1 \in \Gamma'_{\tau_i} \cup \{\mathsf{T}\},\; a_2, b_2 \in \Gamma'_{\tau_{i+1}} \cup \{\mathsf{T}\}\big\}.$$
*(Note that at $i = 0$, $Y_r \notin \Gamma'_{\tau_0}$, and at $i+1 = L-1$, $X_r \notin \Gamma'_{\tau_{L-1}}$, enforcing the boundary rule of Lemma 1 automatically!)*

Let $\mathcal{H}(x)$ be the graph of all valid position-constrained $H$-words $u = u_1 \dots u_M \in \prod_{j=1}^M \Delta^{(j)}$ with $(u_j, u_{j+1}) \in E$ for all $1 \le j < M$, adjacent when differing at one position.

**Lemma 2 (Exact Component Bijection $\mathcal{H}(x) \leftrightarrow \mathcal{G}_S(x)$).** *$\mathcal{H}(x)$ has exactly $1$ connected component if $x \in L$, and $2$ connected components if $x \notin L$.*

*Proof.* By construction of $E$, no two symbols of $\Delta_1$ are adjacent in any $H$-word $u \in \mathcal{H}(x)$, and $u_1 = \tapeL$, $u_2 = (\tapeE, \cdot)$, $u_{M-1} = (\cdot, \tapeE)$, $u_M = \tapeR$. Thus Wrochna's decoding $\phi_H(u) \in \mathcal{W}'(x)$ (reading cell $i$ from the second coordinate of $u_{i+2}$ if it is a pair, else the first coordinate of $u_{i+3}$) is well-defined on **every** $u \in \mathcal{H}(x)$, and $\phi_H(\psi(w)) = w$ for $\psi(a_0 \dots a_{L-1}) = \tapeL (\tapeE, a_0) (a_0, a_1) \dots (a_{L-1}, \tapeE) \tapeR$. By `pathwidth.tex` Theorem 3.1 (L165–175), $u \leftrightarrow_{\mathcal{H}(x)}^* u' \implies \phi_H(u) \leftrightarrow_S^* \phi_H(u')$, and $w \leftrightarrow_S^* w' \implies \psi(w) \leftrightarrow_{\mathcal{H}(x)}^* \psi(w')$.

It remains to verify that **every** $u \in \mathcal{H}(x)$ reaches $\psi(\phi_H(u))$ in $\mathcal{H}(x)$ (so no word containing intermediate symbols $x_r$ is trapped). For each position $j \in \{3, \dots, M-2\}$ with $u_j = x_r$ (where $S_r = \{a_1 a_2, b_1 b_2\}$ satisfies $a_1 = b_1$ or $a_2 = b_2$): both neighbors $u_{j-1} = (\cdot, c)$ and $u_{j+1} = (d, \cdot)$ are pair symbols with $c \in \{a_1, b_1\}$ and $d \in \{a_2, b_2\}$. Because $a_1 = b_1$ or $a_2 = b_2$, we have $\{a_1, b_1\} \times \{a_2, b_2\} = \{(a_1, a_2), (b_1, b_2)\}$, so $(c, d) \in \Delta^{(j)}$ has edges from $u_{j-1}$ and to $u_{j+1}$ in $E$. Replacing every $x_r$ by $(c, d)$ one by one stays inside $\mathcal{H}(x)$ and yields $\psi(\phi_H(u))$. Thus $\mathcal{H}(x)$ has the exact same component count as $\mathcal{G}_S(x)$. $\square$

### 3.2. `Shortest Path Connectivity` (Bounded Bandwidth)

Following `pathwidth.tex` Proposition 4.1 (L189–199), construct $G_x^{\mathrm{SP}}$ with buckets $V_0 = \{v_0\}$, $V_j = \{v_j^a : a \in \Delta^{(j)}\}$ ($1 \le j \le M$), $V_{M+1} = \{v_{M+1}\}$, edges $v_0 v_1^{\tapeL}$ and $v_M^{\tapeR} v_{M+1}$, and $v_j^a v_{j+1}^b$ for all $(a, b) \in E$ ($a \in \Delta^{(j)}, b \in \Delta^{(j+1)}$). Since $|V_j| \le |\Delta|$, the bucket arrangement gives bandwidth $\le 2|\Delta|$. Because $\psi(\mathsf{T}^L) \in \mathcal{H}(x)$, the shortest $v_0$–$v_{M+1}$ distance is exactly $M + 1$, and shortest $v_0$–$v_{M+1}$ paths are in 1-step-preserving bijection with $\mathcal{H}(x)$. Hence `Shortest Path Connectivity` is $\mathrm{PSPACE}$-complete for bandwidth $\le 2|\Delta|$. $\square$

### 3.3. `Maximum Independent Set Connectivity` — TJ, TS, and $\mathrm{TAR}(\alpha-1)$ (Bounded Bandwidth)

Following `pathwidth.tex` Proposition 4.2 (L203–211), construct $G_x^{\mathrm{MIS}}$ on buckets $V_1, \dots, V_M$ ($V_j = \{v_j^a : a \in \Delta^{(j)}\}$), making each $V_j$ a clique and adding edge $v_j^a v_{j+1}^b$ iff $(a, b) \notin E$. Again, bandwidth is at most $2|\Delta|$. Since $\psi(\mathsf{T}^L) \in \mathcal{H}(x)$ gives an independent set of size $M$ and $V_1, \dots, V_M$ partition $V(G_x^{\mathrm{MIS}})$ into $M$ cliques, $\alpha(G_x^{\mathrm{MIS}}) = M$ and maximum independent sets are in exact bijection with $\mathcal{H}(x)$. Every TJ move removes one vertex from some clique $V_j$ and adds another vertex in the **same** clique $V_j$ (which is adjacent to the removed vertex!), so **TJ and TS are identical** and both reconfiguration graphs are isomorphic to $\mathcal{H}(x)$.

**Verification of $\mathrm{TAR}(M-1)$ Connectivity (no stuck $(M-1)$-independent sets!):**
In $\mathrm{TAR}(M-1)$, vertices of the solution graph are all independent sets of size $M$ or $M-1$, adjacent by single-vertex addition/removal. Clearly two size-$M$ sets are connected in $\mathrm{TAR}(M-1)$ iff they are connected in TJ (dropping a vertex from $V_j$ leaves $V_j$ as the unique empty clique, so the next addition must place a vertex back in $V_j$, i.e., one TJ step). It remains to verify that **every** independent set $I$ of size $M-1$ is adjacent in $\mathrm{TAR}(M-1)$ to at least one independent set of size $M$:
- Let $V_j$ ($1 \le j \le M$) be the unique clique with $I \cap V_j = \emptyset$.
- If $j = 1$: $I \cap V_2 = \{(\tapeE, a)\}$ for some $a$, and $(\tapeL, (\tapeE, a)) \in E$, so $I \cup \{v_1^{\tapeL}\}$ is an independent set of size $M$. Symmetrically for $j = M$.
- If $j = 2$: $I \cap V_1 = \{\tapeL\}$ and $I \cap V_3 = \{b\}$ where either $b = (c, d)$ (set $c' := c$) or $b = x_r$ with $S_r = \{a_1 a_2, b_1 b_2\}$ (set $c' := a_1$). Then $(\tapeE, c') \in \Delta^{(2)}$ satisfies $(\tapeL, (\tapeE, c')) \in E$ and $((\tapeE, c'), b) \in E$, so $I \cup \{v_2^{(\tapeE, c')}\}$ has size $M$. Symmetrically for $j = M - 1$.
- If $3 \le j \le M - 2$: let $I \cap V_{j-1} = \{a\}$ and $I \cap V_{j+1} = \{b\}$. Pick $c_1 \in \Gamma'_{\tau_{j-3}} \cup \{\mathsf{T}\}$ as the second coordinate of $a$ (if $a \in \Delta_2$) or $a_2$ (if $a = x_r$ with $S_r = \{a_1 a_2, b_1 b_2\}$), and pick $c_2 \in \Gamma'_{\tau_{j-2}} \cup \{\mathsf{T}\}$ as the first coordinate of $b$ (if $b \in \Delta_2$) or $a'_1$ (if $b = x_{r'}$ with $S_{r'} = \{a'_1 a'_2, b'_1 b'_2\}$). Then the pair symbol $c := (c_1, c_2)$ belongs to $\Delta^{(j)}$ and satisfies BOTH $(a, c) \in E$ and $(c, b) \in E$! Thus $I \cup \{v_j^c\}$ is an independent set of size $M$.

Hence $\mathrm{TAR}(M-1)$ has zero stuck size-$(M-1)$ vertices and the **exact same connected components** as $\mathcal{H}(x)$ (`1` iff $x \in L$, `2` iff $x \notin L$). $\square$

### 3.4. `$k$-List-Coloring Connectivity` on Chains of Onions (Pathwidth 2)

Following `pathwidth.tex` Proposition `lem:listColoring` (L214–221), set $b := |\Delta|^2$ and $k := 2|\Delta| + 1$ with color palette $\Delta \sqcup \Delta' \sqcup \{c_{\mathrm{dum}}\}$ (disjoint copy $a' \leftrightarrow a$, plus one fresh dummy color $c_{\mathrm{dum}}$), and form the chain of onions $G_x^{\mathrm{LC}}$ of length $M$ and uniform width $b$: main spine vertices $u_1, \dots, u_M$ with lists $l(u_j) := \Delta^{(j)}$ ($j$ even) and $l(u_j) := (\Delta^{(j)})'$ ($j$ odd); between $u_j$ and $u_{j+1}$, for every forbidden pair $(a, c) \in (\Delta^{(j)} \times \Delta^{(j+1)}) \setminus E$, include a degree-2 belly vertex $v_j^{(a, c)}$ adjacent to $u_j$ and $u_{j+1}$ with list $\{a, c'\}$ ($j$ even) or $\{a', c\}$ ($j$ odd), and pad each segment to exact uniform width $b$ using dummy degree-2 belly vertices with singleton list $\{c_{\mathrm{dum}}\}$ (frozen to $c_{\mathrm{dum}}$ and adjacent to no $c_{\mathrm{dum}}$-colored spine vertex, leaving every fiber a connected hypercube). Clearly $G_x^{\mathrm{LC}}$ is a chain of onions of constant uniform width $b = |\Delta|^2$ (hence bandwidth $\le b$ and pathwidth $2$).

**Component bijection:** Strip primes on $(u_1, \dots, u_M)$ to define $\pi(\gamma) \in \mathcal{H}(x)$ for every proper list-coloring $\gamma$ of $G_x^{\mathrm{LC}}$.
- Every proper list-coloring $\gamma$ has $\pi(\gamma) \in \mathcal{H}(x)$ (every forbidden pair $(a, c) \notin E$ leaves its belly vertex $v_j^{(a, c)}$ with zero available colors), and every single-vertex recoloring step changes $\pi(\gamma)$ in at most one coordinate.
- For any fixed $u \in \mathcal{H}(x)$, the fiber $\pi^{-1}(u)$ is a **Cartesian product of $K_1$'s and $K_2$'s** (each belly vertex $v_j^{(a, c)}$ has 1 valid color if $u_j = a$ or $u_{j+1} = c$, and 2 valid colors $\{a, c'\}$ flipping independently otherwise), hence **connected** and non-empty!
- For any single-symbol edge $u \to u'$ in $\mathcal{H}(x)$ (changing $u_j$ from $p$ to $q$), starting from any $\gamma \in \pi^{-1}(u)$, first recolor each belly vertex $v_{j-1}^{(a, q)}$ (with $a \neq u_{j-1}$, since $(u_{j-1}, q) \in E$!) to $a'$ (if $j$ is even, or $a$ if $j$ is odd) and each belly vertex $v_j^{(q, c)}$ (with $c \neq u_{j+1}$, since $(q, u_{j+1}) \in E$!) to $c'$ (if $j$ is even, or $c$ if $j$ is odd), then recolor $u_j$ from $p$ to $q$ (or $p'$ to $q'$ for odd $j$).

Hence $\mathcal{R}_{\mathrm{LC}}(G_x^{\mathrm{LC}})$ has the exact same component count as $\mathcal{H}(x)$ (`1` iff $x \in L$, `2` iff $x \notin L$), completing the proof of Theorem 2. $\square$

---

## 4. Proof of Theorem 3: Fixed Loopless Digraph $H^*$ on Oriented Paths

We construct a **single fixed loopless acyclic digraph $H^*$** (independent of $x$) and a logspace mapping $x \mapsto P_x$ to an oriented path $P_x$ whose $H^*$-coloring reconfiguration graph $\mathcal{R}_{H^*}(P_x)$ has the exact same component count as $\mathcal{H}(x)$.

### 4.1. Construction of $P_x$ and $H^*$

Recall that in §3.1, an $H$-word $u = u_1 u_2 \dots u_M$ has $M = m + 5$, where:
- $u_1 = \tapeL$, $u_2 = (\tapeE, a_0)$, $u_3$ has left cell $0 = \mathsf{L}$, $u_{M-1} = (a_{m+1}, \tapeE)$ has left cell $m+1 = \mathsf{R}$, and $u_M = \tapeR$;
- for $j = 4, \dots, M - 2$ (corresponding to interior cell $i = j - 3 \in \{1, \dots, m\}$), the static type of cell $i$ is binary: $\tau_i \in \{0, 1\}$.

Define the **four oriented path building blocks** (written left-to-right using `>` for forward arcs $v \to v'$ and `<` for backward arcs $v \leftarrow v'$):
- Left anchor: $\mathsf{L}_{\mathrm{anc}} := \texttt{>}^{12}$ (12 forward arcs);
- Bit-$0$ block: $\mathsf{Bit}_0 := \texttt{>>>>><>}$ (7 arcs, net algebraic height $+5$);
- Bit-$1$ block: $\mathsf{Bit}_1 := \texttt{><>>>>>}$ (7 arcs, net algebraic height $+5$);
- Right anchor: $\mathsf{R}_{\mathrm{anc}} := \texttt{>}^{11}$ (11 forward arcs).

Given $x \in \{0, 1\}^n$ with binary interior type sequence $\tau_1, \dots, \tau_m \in \{0, 1\}$, define the oriented path $P_x$ of length $12 + 7(M - 1) + 11 = 7M + 16$ by concatenating:
$$P_x \;:=\; \mathsf{L}_{\mathrm{anc}} \;+\; \underbrace{\mathsf{Bit}_0}_{u_1 \to u_2} \;+\; \underbrace{\mathsf{Bit}_0}_{u_2 \to u_3} \;+\; \underbrace{\mathsf{Bit}_0}_{u_3 \to u_4} \;+\; \sum_{i=1}^{m} \underbrace{\mathsf{Bit}_{\tau_i}}_{u_{i+3} \to u_{i+4}} \;+\; \underbrace{\mathsf{Bit}_0}_{u_{M-1} \to u_M} \;+\; \mathsf{R}_{\mathrm{anc}}.$$
Notice that $P_x$ is an orientation of a simple path (bandwidth $1$, pathwidth $1$), starts with $\mathsf{L}_{\mathrm{anc}} + \mathsf{Bit}_0$ (17 consecutive `>`), ends with $\mathsf{Bit}_0 + \mathsf{R}_{\mathrm{anc}}$ (always a $\mathsf{Bit}_0$ immediately before $\mathsf{R}_{\mathrm{anc}}$!), and has $M$ distinguished **word positions** $t_j := 12 + 7(j - 1)$ for $j = 1, \dots, M$ (with $t_M = |E(P_x)| - 11$).

**Allowance sets in $H = (\Delta, E)$:** Classify symbols of $\Delta \setminus \{\tapeR\}$ into $\mathrm{enter}_0, \mathrm{enter}_1 \subseteq \Delta \setminus \{\tapeR\}$:
- $\mathrm{enter}_0$ contains: $\tapeL$, all $(\tapeE, a)$ with $a \in \Gamma'_{\mathsf{L}} \cup \{\mathsf{T}\}$, all $(a, b) \in \Delta_2$ with $a \in \Gamma'_{\mathsf{L}} \cup \Gamma'_0 \cup \{\mathsf{T}\}$ ($b \neq \tapeE$), all $x_r$ (for $S_r = \{a_1 a_2, b_1 b_2\}$) with $a_1, b_1 \in \Gamma'_{\mathsf{L}} \cup \Gamma'_0 \cup \{\mathsf{T}\}$, and all $(a, \tapeE)$ with $a \in \Gamma'_{\mathsf{R}} \cup \{\mathsf{T}\}$.
- $\mathrm{enter}_1$ contains: all $(a, b) \in \Delta_2$ with $a \in \Gamma'_1 \cup \{\mathsf{T}\}$ ($b \neq \tapeE$), and all $x_r$ with $a_1, b_1 \in \Gamma'_1 \cup \{\mathsf{T}\}$.
- Crucially, $\tapeR \notin \mathrm{enter}_0 \cup \mathrm{enter}_1$.

For $b \in \{0, 1\}$, let $\mathcal{S}_b := \{S \subseteq \mathrm{enter}_b : |S| \in \{1, 2\}\}$.

**Definition of the fixed loopless digraph $H^* = (V^*, E^*)$:**
- **Vertices $V^*$:** disjoint union of:
  - Main word vertices $W := \Delta$ (with $W_{\mathsf{L}} := \tapeL \in W$, $W_{\mathsf{R}} := \tapeR \in W$);
  - Left anchor vertices $L_{12}, L_{11}, \dots, L_1$;
  - Right anchor vertices $R_1, R_2, \dots, R_{11}$;
  - Bit-$0$ monotone-bridge layers $A_p(S)$ for $p \in \{1, 2, 3, 4, 5, 6\}$ and $S \in \mathcal{S}_0$;
  - Bit-$1$ monotone-bridge layers $B_p(S)$ for $p \in \{1, 2, 3, 4, 5, 6\}$ and $S \in \mathcal{S}_1$.
- **Arcs $E^*$:**
  1. Left anchor: $L_{12} \to L_{11} \to \dots \to L_1 \to W_{\mathsf{L}}$ (and NO other arcs incident to $L_{12}, \dots, L_1$).
  2. Right anchor: $W_{\mathsf{R}} \to R_1 \to R_2 \to \dots \to R_{11}$ (and NO other arcs incident to $R_1, \dots, R_{11}$ or outgoing from $W_{\mathsf{R}}$).
  3. Bit-$0$ monotone-inclusion bridge (`>>>>><>`):
     - $u \to A_1(S_1)$ iff $u \in S_1$ ($u \in \mathrm{enter}_0, S_1 \in \mathcal{S}_0$);
     - $A_p(S_p) \to A_{p+1}(S_{p+1})$ iff $S_p \subseteq S_{p+1}$ ($p \in \{1, 2, 3, 4\}$);
     - $A_6(S_6) \to A_5(S_5)$ iff $S_5 \subseteq S_6$ *(matches the `<` at step 6 of `>>>>><>`!)*;
     - $A_6(S_6) \to v$ iff $\forall u \in S_6,\; (u, v) \in E(H)$ ($v \in W$).
  4. Bit-$1$ monotone-inclusion bridge (`><>>>>>`):
     - $u \to B_1(S_1)$ iff $u \in S_1$ ($u \in \mathrm{enter}_1, S_1 \in \mathcal{S}_1$);
     - $B_2(S_2) \to B_1(S_1)$ iff $S_1 \subseteq S_2$ *(matches the `<` at step 2 of `><>>>>>`!)*;
     - $B_p(S_p) \to B_{p+1}(S_{p+1})$ iff $S_p \subseteq S_{p+1}$ ($p \in \{2, 3, 4, 5\}$);
     - $B_6(S_6) \to v$ iff $\forall u \in S_6,\; (u, v) \in E(H)$ ($v \in W$).

Clearly $H^*$ is finite, fixed (independent of $x$), and **strictly loopless**. Moreover, every vertex in $\{L_{12}, A_6(\cdot), B_2(\cdot)\}$ has in-degree $0$ and every vertex in $\{A_5(\cdot), B_1(\cdot), R_{11}\}$ has out-degree $0$; inspecting all arcs shows $H^*$ is a **DAG** (no directed cycle), and every maximal directed path in $H^*$ belongs to the following exhaustive list:
- $L_{12} \to \dots \to L_1 \to W_{\mathsf{L}} \to A_1 \to \dots \to A_5$: length **$17$**;
- $B_2 \to \dots \to B_6 \to W_{\mathsf{R}} \to R_1 \to \dots \to R_{11}$: length $5 + 11 = \mathbf{16}$;
- $A_6 \to W_{\mathsf{R}} \to R_1 \to \dots \to R_{11}$: length $1 + 11 = \mathbf{12}$;
- $B_2 \to \dots \to B_6 \to W \to A_1 \to \dots \to A_5$: length $5 + 5 = \mathbf{10}$;
- $A_6 \to W \to A_1 \to \dots \to A_5$ or $B_2 \to \dots \to B_6 \to W \to B_1$: length $\mathbf{6}$;
- $A_6 \to W \to B_1$: length $\mathbf{2}$; $A_6 \to A_5$ or $B_2 \to B_1$: length $\mathbf{1}$.

### 4.2. Rigid Phase-Locking Lemma and Exact Component Bijection

**Lemma 3 (Complete Phase Locking).** *Every $H^*$-coloring $\gamma$ of $P_x$ satisfies:*
1. $\gamma(0 \dots 11) = (L_{12}, \dots, L_1)$ *and* $\gamma(t_1) = W_{\mathsf{L}}$;
2. *for every $j = 1, \dots, M - 1$: $\gamma(t_j) \in \mathrm{enter}_{b_j}$ (where $b_j \in \{0, 1\}$ is the bit of block $j$), $\gamma(t_j + p) \in A_p$ (if $b_j = 0$) or $B_p$ (if $b_j = 1$) for $p = 1, \dots, 6$, and $\gamma(t_{j+1}) \in W$;*
3. $\gamma(t_M) = W_{\mathsf{R}}$ *and* $\gamma(t_M + 1 \dots t_M + 11) = (R_1, \dots, R_{11})$.

*Proof.*
- **Base (prefix $0 \dots 19$):** Positions $0 \dots 17$ form a directed path of length $17$ (`>`$^{17}$). By the exhaustive maximal-path table above, the **unique** length-$17$ directed path in $H^*$ is $L_{12} \to \dots \to L_1 \to W_{\mathsf{L}} \to A_1 \to \dots \to A_5$. Hence $\gamma(0 \dots 11) = (L_{12}, \dots, L_1)$, $\gamma(t_1) = W_{\mathsf{L}}$, and $\gamma(12 + p) \in A_p$ for $p = 1, \dots, 5$. At position $17$, $\gamma(17) \in A_5$, so arc $17 \leftarrow 18$ forces $\gamma(18) \in A_4 \cup A_6$. If $\gamma(18) \in A_4$, then arc $18 \to 19$ forces $\gamma(19) \in A_5$, which has out-degree $0$ and cannot match arc $19 \to 20$ (`>`, the first arc of block $2$). Thus $\gamma(18) \in A_6$; similarly $\gamma(19) \notin A_5$, forcing $\gamma(19) = \gamma(t_2) \in W$.
- **No early entry into $W_{\mathsf{R}}$:** Since the only arcs out of $W_{\mathsf{R}}$ go to $R_1$, and $R_1 \to R_2 \to \dots \to R_{11}$ has no edges to $V^* \setminus \{W_{\mathsf{R}}, R_1, \dots, R_{11}\}$ (only $W_{\mathsf{R}} \to R_1$ touches $W_{\mathsf{R}}$), any walk starting at $W_{\mathsf{R}}$ (height $0$) along a suffix whose prefix heights stay strictly positive after the first step (or only touch $0$ when the next arc is `>`, forcing $W_{\mathsf{R}} \to R_1$ again) remains trapped inside $\{W_{\mathsf{R}}, R_1, \dots, R_{11}\}$ at height equal to the prefix net algebraic height $h(s)$! Now check every block's prefix heights:
  - `Bit0` (`>>>>><>`): prefix heights $0, 1, 2, 3, 4, 5, 4, 5$ (always $\ge 1$ after step $0$, net $+5$);
  - `Bit1` (`><>>>>>`): prefix heights $0, 1, 0, 1, 2, 3, 4, 5$ (touches $0$ at step $2$ followed immediately by `>`, net $+5$);
  - $\mathsf{R}_{\mathrm{anc}}$ (`>`$^{11}$): prefix heights $0, 1, \dots, 11$ (net $+11$).
  Consequently:
  - Starting at $t_j$ ($j \le M - 1$) with $\gamma(t_j) = W_{\mathsf{R}}$: after block $j$ (whether `Bit0` or `Bit1`), the walk is at height $+5$ ($R_5$), and in every subsequent block the minimum drop is $-1$ so height stays $\ge 4$ forever and reaches $\ge 5 + 11 = 16 > 11$ at the right end of $P_x$ — impossible!
  - Starting at $t_j + 2$ inside a `Bit1` block ($j \le M - 2$, since block $M - 1$ is always `Bit0`) with $\gamma(t_j + 2) = W_{\mathsf{R}}$: steps $3 \dots 7$ are `>`$^5$ (taking $W_{\mathsf{R}} \to R_5$, height $+5$), followed by at least one `Bit0` block (net $+5$) and $\mathsf{R}_{\mathrm{anc}}$ (net $+11$), keeping height $\ge 4$ and ending at $\ge 5 + 5 + 11 = 21 > 11$ — impossible!
  Therefore $\gamma$ can NEVER visit $W_{\mathsf{R}}$ at any $t_j$ ($j \le M - 1$) or at $t_j + 2$ of any `Bit1` block.
- **Inductive step (block $j \in \{2, \dots, M - 1\}$, assuming $\gamma(t_j) \in W$):**
  By the above, $\gamma(t_j) \in W \setminus \{W_{\mathsf{R}}\}$, so every out-arc from $\gamma(t_j)$ goes to $A_1$ or $B_1$.
  - *If block $j$ is `Bit0` (`>>>>><>`):* Arc $1$ (`>`) cannot enter $B_1$ (out-degree $0$, while Arc $2$ is `>`), so $\gamma(t_j + 1) \in A_1$. Arcs $2 \dots 5$ (`>>>>`) uniquely force $\gamma(t_j + p) \in A_p$ ($p = 2, 3, 4, 5$). As in the base case, Arcs $6, 7$ (`<>`) followed by the next arc `>` (either the next block's first arc or the first arc of $\mathsf{R}_{\mathrm{anc}}$) force $\gamma(t_j + 6) \in A_6$ and $\gamma(t_{j+1}) \in W$.
  - *If block $j$ is `Bit1` (`><>>>>>`):* Note $j \le M - 2$ (block $M-1$ is always `Bit0`). If $\gamma(t_j + 1) \in A_1$, then Arc $2$ (`<`) forces $\gamma(t_j + 2) \in W$, and Arcs $3 \dots 7$ (`>>>>>`) form a length-$5$ directed path starting in $W$: into $A_1 \dots A_5$ ends at out-degree-$0$ $A_5$ (killed by the next arc `>`); into $B_1$ dies at length $1$; into $W_{\mathsf{R}} \to R_1 \dots R_5$ is killed by net height $\ge 21 > 11$ above! Thus $\gamma(t_j + 1) \in B_1$. Then Arc $2$ (`<`) forces $\gamma(t_j + 2) \in W \cup B_2$; the exact same length-$5$ argument kills $\gamma(t_j + 2) \in W$, forcing $\gamma(t_j + 2) \in B_2$, and Arcs $3 \dots 7$ (`>>>>>`) uniquely force $\gamma(t_j + p) \in B_p$ ($p = 3, 4, 5, 6$) and $\gamma(t_{j+1}) \in W$.
- **Right end (positions $t_M \dots t_M + 11$):** $\gamma(t_M) \in W$ is followed by `>`$^{11}$. From $W$, the only directed path of length $11$ in $H^*$ is $W_{\mathsf{R}} \to R_1 \to \dots \to R_{11}$ (max length into $A_1 \dots A_5$ is $5$; into $B_1$ is $1$). Hence $\gamma(t_M) = W_{\mathsf{R}}$ and $\gamma(t_M + 1 \dots t_M + 11) = (R_1, \dots, R_{11})$. $\square$

**Exact Component Bijection $\mathcal{R}_{H^*}(P_x) \leftrightarrow \mathcal{G}_S(x)$:**
By Lemma 3, every $\gamma \in \mathcal{R}_{H^*}(P_x)$ projects to an $H$-word $\pi^*(\gamma) := (\gamma(t_1), \dots, \gamma(t_M)) \in \Delta^M$ lying in the space $\mathcal{H}^+(x) \supseteq \mathcal{H}(x)$ of all $H$-words $u = u_1 \dots u_M$ satisfying $u_1 = \tapeL$, $u_M = \tapeR$, $(u_j, u_{j+1}) \in E(H)$, and $u_j \in \mathrm{enter}_{b_j}$ for all $1 \le j \le M - 1$.
1. **$\pi^*(\gamma) \in \mathcal{H}^+(x)$, and $\mathcal{H}^+(x)$ has the exact same component count as $\mathcal{G}_S(x)$:** In each block $j$ with bit $b_j$, the monotone-inclusion arcs enforce $\gamma(t_j) \in S_1 \subseteq \dots \subseteq S_6 \subseteq \mathrm{enter}_{b_j}$ and $\forall u \in S_6,\; (u, \gamma(t_{j+1})) \in E(H)$, so $\pi^*(\gamma) \in \mathcal{H}^+(x)$. Now consider any $u = u_1 \dots u_M \in \mathcal{H}^+(x)$:
   - In $H$, $\tapeL$ has in-degree $0$ (hence occurs only at $u_1$), $(\tapeE, a)$ has unique in-neighbor $\tapeL$ (hence occurs only at $u_2$, with $a \in \Gamma'_{\mathsf{L}} \cup \{\mathsf{T}\}$), $\tapeR$ has out-degree $0$ (hence occurs only at $u_M$), and $(a, \tapeE)$ has unique out-neighbor $\tapeR$ (hence occurs only at $u_{M-1}$, with $a \in \Gamma'_{\mathsf{R}} \cup \{\mathsf{T}\}$).
   - Because $\Delta_2$ is boundary-typed and no rule in $S$ has a $\Gamma'_{\mathsf{L}}$-symbol on the right or a $\Gamma'_{\mathsf{R}}$-symbol on the left, for every pair symbol $u_k = (c, d) \in \Delta_2$ at $3 \le k \le M - 2$: its left coordinate satisfies $c \in \Gamma'_{\tau_{k-3}} \cup \{\mathsf{T}\}$ (at $k = 3$ via $u_2 = (\tapeE, c)$; at $k \ge 4$ since $u_k \in \mathrm{enter}_{\tau_{k-3}}$ and $u_{k-1} \to u_k$ excludes $c \in \Gamma'_{\mathsf{L}}$), and its right coordinate satisfies $d \in \Gamma'_{\tau_{k-2}} \cup \{\mathsf{T}\}$ (if $u_{k+1} = (d, \cdot) \in \Delta_2$, by the left-coordinate property at $k + 1$; if $u_{k+1} = x_r$, since $x_r \in \mathrm{enter}_{\tau_{k-2}}$ and boundary-typed $\Delta_2$ excludes $d \in \Gamma'_{\mathsf{L}}$).
   - Hence Wrochna's decoding $\phi_H(u)$ belongs to $\mathcal{W}'(x)$ for **every** $u \in \mathcal{H}^+(x)$, every 1-symbol edge $u \leftrightarrow u'$ in $\mathcal{H}^+(x)$ projects to $\phi_H(u) \leftrightarrow_S^{\le 2} \phi_H(u')$ in $\mathcal{G}_S(x)$ (at most 1 step unless $u_{k-1} = x_r$, $u_{k+1} = x_{r'}$, and $u_k$ changes in both coordinates from $(a_1, a_2)$ to $(b_1, b_2)$, which decomposes into 2 valid $S$-steps via intermediate $(b_1, a_2) \in \Delta^{(k)} \cap \mathrm{enter}_{b_k}$, cf. `pathwidth.tex` L172), every $w \in \mathcal{W}'(x)$ lifts via $\psi(w) \in \mathcal{H}(x) \subseteq \mathcal{H}^+(x)$, and every $u \in \mathcal{H}^+(x)$ contracts to $\psi(\phi_H(u))$ by replacing each $u_j = x_r$ (between pair neighbors $u_{j-1} = (\cdot, c)$ and $u_{j+1} = (d, \cdot)$) by $(c, d) \in \Delta^{(j)} \cap \mathrm{enter}_{b_j}$ (note $(c, d) \in \{(a_1, a_2), (b_1, b_2)\}$ because $S_r$ is 1-change!). Thus $\mathcal{H}^+(x)$ has the exact same connected components as $\mathcal{G}_S(x)$.
2. **Every step projects:** Changing a single vertex of $P_x$ changes $\pi^*(\gamma)$ in at most one coordinate, hence $\gamma \leftrightarrow^* \gamma' \implies \pi^*(\gamma) \leftrightarrow^*_{\mathcal{H}^+(x)} \pi^*(\gamma')$.
3. **Connected fibers:** Every $\gamma \in (\pi^*)^{-1}(u)$ contracts to the canonical singleton coloring $\gamma_{\mathrm{can}}(u)$ (where every bridge vertex in block $j$ holds $\{u_j\}$) by shrinking left-to-right in each block $j$: $S_1 \to \{u_j\}$, $S_2 \to \{u_j\}$, ..., $S_6 \to \{u_j\}$ (preserving $u_j \in S'_1 \subseteq \dots \subseteq S'_6 \subseteq S_6$ at every step).
4. **Lifting 1-symbol moves:** Any edge $u \to u'$ in $\mathcal{H}^+(x)$ changing $u_j$ from $a$ to $a'$ ($2 \le j \le M - 1$, where $a, a' \in \mathrm{enter}_{b_j}$, $(u_{j-1}, a), (u_{j-1}, a') \in E(H)$, and $(a, u_{j+1}), (a', u_{j+1}) \in E(H)$) lifts from $\gamma_{\mathrm{can}}(u)$ to $\gamma_{\mathrm{can}}(u')$ in $13$ valid single-vertex steps:
   - expand right-to-left in block $j$: $S_6: \{a\} \to \{a, a'\}$, $S_5: \{a\} \to \{a, a'\}$, ..., $S_1: \{a\} \to \{a, a'\}$;
   - recolor $t_j$: $a \to a'$ (valid since block $j-1$'s $S_6 = \{u_{j-1}\}$ already has arcs to both $a$ and $a'$, and $a' \in \{a, a'\} = S_1$ in block $j$);
   - shrink left-to-right in block $j$: $S_1: \{a, a'\} \to \{a'\}$, ..., $S_6: \{a, a'\} \to \{a'\}$.

Hence $\mathcal{R}_{H^*}(P_x)$ has exactly `1` connected component if $x \in L$, and `2` connected components if $x \notin L$. This proves Theorem 3. $\square$

---

## 5. Proof of Theorem 4: Bounded-Treedepth Linear-Time `FPT` Algorithm & Exact Dichotomy

### 5.1. Bottom-Up $R^2$-Twin-Subtree Kernelization for `$H$-Coloring Connectivity`

Let $H$ be any finite digraph (possibly with loops) with $|V(H)| = c \ge 1$, and let $G$ be a loopless digraph of treedepth at most $t \ge 1$. (Recall that the treedepth of a digraph is the treedepth of its underlying undirected graph, and an elimination forest $F$ of $G$ of height $\le t$ can be computed in linear `FPT(t)` time, e.g., Reidl–Rossmanith–Sánchez Villaamil–Sikdar, *ICALP 2014*.)

A **$b$-boundaried loopless digraph** is a pair $(D, A)$ where $D$ is a loopless digraph, $A$ is an ordered tuple of $b$ external boundary vertices disjoint from $V(D)$, and we specify the directed arcs between $V(D)$ and $A$ (ignoring arcs inside $A$). Two $b$-boundaried digraphs $(D_1, A)$ and $(D_2, A)$ are **isomorphic** if there is a digraph isomorphism $\iota : D_1 \to D_2$ preserving all arcs to and from every boundary vertex in $A$.

**Key Lemma (Bounded-Size Dual-Retraction Kernel).** *For every $c = |V(H)|$, $t \ge 1$, and height $1 \le h \le t$, there is a computable bound $K(c, t, h)$ such that for every $(t-h)$-boundaried loopless digraph $(D, A)$ of treedepth $\le h$ (with an elimination tree $T$ of height $\le h$ whose vertices have arcs only to ancestors in $T$ and to $A$), one can compute in time $O_{c, t}(|V(D)|)$ an induced subdigraph $D^* \subseteq D$ of size $|V(D^*)| \le K(c, t, h)$ satisfying BOTH:*
1. *(Fixed boundary-preserving retraction):* there is a digraph homomorphism $r : D \cup A \to D^* \cup A$ with $r(v) = v$ for all $v \in V(D^*) \cup A$;
2. *(Pair-preserving homomorphism into an isomorphic copy of $D^*$):* for **every** pair of $H$-colorings $(\alpha, \beta)$ of $D \cup A$, there exist an induced subdigraph $D_{\alpha, \beta} \subseteq D$ with $(D_{\alpha, \beta}, A) \cong (D^*, A)$ (via an isomorphism fixing $A$) and a digraph homomorphism $\mu_{\alpha, \beta} : D \cup A \to D_{\alpha, \beta} \cup A$ fixing $A$ such that $\alpha(\mu_{\alpha, \beta}(v)) = \alpha(v)$ and $\beta(\mu_{\alpha, \beta}(v)) = \beta(v)$ for all $v \in V(D)$.

*Proof by induction on $h = 1, \dots, t$.*
- **Base case $h = 1$:** The elimination tree $T$ has height $1$, so $|V(D)| = 1 \le K(c, t, 1) := 1$; set $D^* = D_{\alpha, \beta} = D$ and $r = \mu_{\alpha, \beta} = \mathrm{id}$.
- **Inductive step ($h \ge 2$):** Let $u$ be the root of the elimination tree $T$ of height $h$, and let $T_1, \dots, T_d$ be the rooted subtrees of the children of $u$ in $T$. Each $(T_j, A \cup \{u\})$ is a $(b+1)$-boundaried loopless digraph of treedepth $\le h - 1$ (where $b = |A| \le t - h$), and there are **no** arcs in $D$ between $T_j$ and $T_{j'}$ for $j \neq j'$.
  1. Recursively reduce each $(T_j, A \cup \{u\})$ to $(T_j^*, A \cup \{u\})$ of size $|V(T_j^*)| \le K(c, t, h - 1)$ with fixed retraction $r_j : T_j \cup A \cup \{u\} \to T_j^* \cup A \cup \{u\}$ fixing $A \cup \{u\}$, and pair-preserving homomorphisms $\mu_{1, j} : T_j \cup A \cup \{u\} \to T_{j, (\alpha, \beta)} \cup A \cup \{u\}$ fixing $A \cup \{u\}$.
  2. Group the reduced child subtrees $(T_1^*, A \cup \{u\}), \dots, (T_d^*, A \cup \{u\})$ into isomorphism classes of $(b+1)$-boundaried digraphs. Since $|V(T_j^*)| \le K_1 := K(c, t, h - 1)$ and $b + 1 \le t$, there are at most $N_{\mathrm{iso}}(c, t, h) \le K_1 \cdot 2^{(K_1 + t)^2}$ distinct isomorphism classes, and each class is recognized in $O_{c, t}(1)$ time per child.
  3. Within each isomorphism class $\mathcal{I}$ whose members have $s \le K_1$ vertices, each member has at most $R := c^s \le c^{K_1}$ distinct $H$-colorings, hence at most $R^2 = c^{2s} \le c^{2 K_1}$ distinct pairs of $H$-colorings $(\alpha|_{T_j^*}, \beta|_{T_j^*})$. If $|\mathcal{I}| > R^2$, **keep exactly $R^2$ copies** in $\mathcal{I}$ and delete the remaining copies! Let $D^*$ be $\{u\}$ together with all kept child subtrees $T_j^*$. Then
     $$|V(D^*)| \;\le\; 1 + N_{\mathrm{iso}}(c, t, h) \cdot c^{2 K_1} \cdot K_1 \;=:\; K(c, t, h).$$
  4. **Verify (1):** Define $r : D \cup A \to D^* \cup A$ to fix $A \cup \{u\}$, apply $r_j$ on every $T_j$, and then map every deleted copy $T_j^*$ isomorphically onto the first kept copy in its isomorphism class $\mathcal{I}$. Since there are no arcs between distinct $T_j$'s and all boundary arcs to $A \cup \{u\}$ are preserved, $r$ is a digraph homomorphism fixing $V(D^*) \cup A$.
  5. **Verify (2):** Given any pair of $H$-colorings $(\alpha, \beta)$ of $D \cup A$, apply the inductive hypothesis on each $(T_j, A \cup \{u\})$ to obtain an induced subdigraph $T_{j, (\alpha, \beta)} \subseteq T_j$ with $(T_{j, (\alpha, \beta)}, A \cup \{u\}) \cong (T_j^*, A \cup \{u\})$ (fixing $A \cup \{u\}$) and an $(\alpha, \beta)$-preserving homomorphism $\mu_{1, j} : T_j \cup A \cup \{u\} \to T_{j, (\alpha, \beta)} \cup A \cup \{u\}$ fixing $A \cup \{u\}$. Combine them (fixing $A \cup \{u\}$) into an $(\alpha, \beta)$-preserving homomorphism $\mu_1 : D \cup A \to G_{\mathrm{red}} \cup A$, where $G_{\mathrm{red}} := \{u\} \cup \bigcup_{j=1}^d T_{j, (\alpha, \beta)}$. For each isomorphism class $\mathcal{I}$, fix a canonical representative $(T_{\mathcal{I}}, A \cup \{u\})$ and an isomorphism $\iota_j : T_{j, (\alpha, \beta)} \xrightarrow{\sim} T_{\mathcal{I}}$ fixing $A \cup \{u\}$ for every $j \in \mathcal{I}$. Pushing $(\alpha|_{T_{j, (\alpha, \beta)}}, \beta|_{T_{j, (\alpha, \beta)}})$ along $\iota_j$ yields at most $R^2$ distinct coloring pairs on $T_{\mathcal{I}}$. If $|\mathcal{I}| > R^2$, pick a subset $J_{\mathcal{I}} \subseteq \mathcal{I}$ of size exactly $R^2$ containing at least one witness $j'$ for each realized coloring pair (otherwise set $J_{\mathcal{I}} := \mathcal{I}$), and define $\mu_2$ on $G_{\mathrm{red}} \cup A$ by fixing $A \cup \{u\}$ and every $T_{j, (\alpha, \beta)}$ ($j \in J_{\mathcal{I}}$), while mapping each $T_{j, (\alpha, \beta)}$ ($j \in \mathcal{I} \setminus J_{\mathcal{I}}$) via $\iota_{j'}^{-1} \circ \iota_j$ onto a witness $T_{j', (\alpha, \beta)}$ ($j' \in J_{\mathcal{I}}$) with the exact same $(\alpha, \beta)$-coloring on $T_{\mathcal{I}}$. Set $D_{\alpha, \beta} := \{u\} \cup \bigcup_{\mathcal{I}} \bigcup_{j \in J_{\mathcal{I}}} T_{j, (\alpha, \beta)} \subseteq D$. Then $(D_{\alpha, \beta}, A) \cong (D^*, A)$ (fixing $A$, as both retain $\min(|\mathcal{I}|, R^2)$ copies of each class $\mathcal{I}$), and $\mu_{\alpha, \beta} := \mu_2 \circ \mu_1 : D \cup A \to D_{\alpha, \beta} \cup A$ is an $(\alpha, \beta)$-preserving digraph homomorphism fixing $A$.

**Proposition (Kernel Equivalence & Linear-Time Algorithm).** *Let $C_1, \dots, C_q$ be the connected components of a loopless digraph $G$ of treedepth $\le t$ (since all arcs lie between ancestors and descendants in an elimination forest $F$ of height $\le t$, each $C_i$ lies inside a single tree of $F$, giving an elimination tree of height $\le t$ with empty boundary $A = \emptyset$), and let $C_i^* \subseteq C_i$ be the kernel of size $\le K(|V(H)|, t, t)$ produced above.*
1. *For each component $C_i$, $\mathcal{R}_H(C_i)$ is non-empty iff $\mathcal{R}_H(C_i^*)$ is non-empty, and $\mathcal{R}_H(C_i)$ is connected iff $\mathcal{R}_H(C_i^*)$ is connected.*
2. *$\mathcal{R}_H(G)$ is connected iff either some $\mathcal{R}_H(C_i^*)$ is empty, or every $\mathcal{R}_H(C_i^*)$ is connected.*

*Proof.*
- **(Non-emptiness):** Every $H$-coloring of $C_i$ restricts to $C_i^*$; conversely, every $H$-coloring $\gamma^*$ of $C_i^*$ pulls back via the fixed retraction $r : C_i \to C_i^*$ to $\gamma^* \circ r$, a valid $H$-coloring of $C_i$.
- **($\mathcal{R}_H(C_i)$ connected $\implies$ $\mathcal{R}_H(C_i^*)$ connected):** Given any two $H$-colorings $\alpha^*, \beta^*$ of $C_i^*$, lift them via the fixed retraction $r$ to $\alpha := \alpha^* \circ r$ and $\beta := \beta^* \circ r$ on $C_i$ (note $\alpha|_{C_i^*} = \alpha^*$, $\beta|_{C_i^*} = \beta^*$). Since $\mathcal{R}_H(C_i)$ is connected, there is a reconfiguration sequence $\alpha = \gamma_0, \gamma_1, \dots, \gamma_\ell = \beta$ in $C_i$; restricting each $\gamma_s$ to $C_i^*$ gives a valid reconfiguration sequence from $\alpha^*$ to $\beta^*$ in $C_i^*$ (skipping duplicate steps).
- **($\mathcal{R}_H(C_i^*)$ connected $\implies$ $\mathcal{R}_H(C_i)$ connected):** Given any two $H$-colorings $\alpha, \beta$ of $C_i$, apply the Key Lemma (with $A = \emptyset$) to obtain an induced subdigraph $D_{\alpha, \beta} \cong C_i^*$ and an $(\alpha, \beta)$-preserving homomorphism $\mu : C_i \to D_{\alpha, \beta}$. Because $D_{\alpha, \beta} \cong C_i^*$ and $\mathcal{R}_H(C_i^*)$ is connected, $\alpha|_{D_{\alpha, \beta}}$ can be reconfigured to $\beta|_{D_{\alpha, \beta}}$ by a sequence $\gamma_0, \dots, \gamma_\ell$ in $D_{\alpha, \beta}$. Define $\gamma'_s(v) := \gamma_s(\mu(v))$ for all $v \in V(C_i)$. Then $\gamma'_0 = \alpha$, $\gamma'_\ell = \beta$, and each $\gamma'_s$ is a valid $H$-coloring of $C_i$ (as $\mu$ is a homomorphism). When $\gamma_s$ and $\gamma_{s+1}$ differ at a single vertex $w \in V(D_{\alpha, \beta})$, $\gamma'_s$ and $\gamma'_{s+1}$ differ only on the fiber $\mu^{-1}(w)$; because $C_i$ is **loopless** and $\mu$ is a homomorphism, $\mu^{-1}(w)$ is an **independent set** of $C_i$, so its vertices can be recolored from $\gamma_s(w)$ to $\gamma_{s+1}(w)$ one by one in arbitrary order while remaining proper $H$-colorings! Hence $\alpha$ reaches $\beta$ in $\mathcal{R}_H(C_i)$.
- **(Disjoint components):** $\mathcal{R}_H(G) \cong \mathcal{R}_H(C_1) \square \dots \square \mathcal{R}_H(C_q)$ (Cartesian product), which is empty if any factor is empty, and otherwise connected iff every factor is connected.

Computing $C_i^*$ takes $O_{H, t}(|V(C_i)|)$ time, and checking non-emptiness and connectivity of $\mathcal{R}_H(C_i^*)$ by BFS takes $O_{H, t}(1)$ time (since $|V(C_i^*)| \le K(|V(H)|, t, t)$). Summing over all components gives total time $O_{H, t}(|V(G)|)$. $\square$

*(Remark on necessity of $> 2$ copies: Unlike pairwise reachability where a single retraction depends on fixed $(\alpha, \beta)$, naive $1$-copy or $2$-copy twin-subtree reduction fails for global connectivity! As verified in `verify.py`, for $m$-triangles sharing a root $u$ [treedepth $3$], there exists a $12$-vertex $H$ where $m=1$ is connected [`1` comp, `192` colorings] while $m=2$ is disconnected [`9` comps, `3,536` colorings], and a $17$-vertex $H$ where BOTH $m=1$ and $m=2$ are connected [`1` comp] while $m=3$ is disconnected [`9` multiset-quotient comps via 8 isolated orientations of the deadlocked triple]; our $R^2$ bound provably captures all multi-copy deadlocks.)*

### 5.2. Proof of the Complete Bounded-Treedepth Dichotomy (Theorem 4(2))

Let $\mathcal{C}$ be any class of loopless graphs closed under taking subgraphs, and assume $\mathrm{P} \neq \mathrm{PSPACE}$.
- **(i) $\implies$ (ii):** Immediate from Theorem 4(1).
- **(ii) $\implies$ (iii):** Trivial (take $H = H^*$).
- **(iii) $\implies$ (i):** By Nešetřil and Ossona de Mendez (2008) (cited in `pathwidth.tex` L307), a graph class $\mathcal{C}$ has unbounded treedepth iff $\mathcal{C}$ contains arbitrarily long paths as subgraphs. Since $\mathcal{C}$ is closed under taking subgraphs, if $\mathcal{C}$ has unbounded treedepth then $\mathcal{C}$ contains **every** finite path $P_N$ ($N \ge 1$). Therefore the class of orientations of $\mathcal{C}$ contains **every** oriented path $P_x$ constructed in Theorem 3! By Theorem 3, `$H^*$-Coloring Connectivity` on orientations of $\mathcal{C}$ is $\mathrm{PSPACE}$-complete, contradicting (iii) under $\mathrm{P} \neq \mathrm{PSPACE}$. $\square$

---

## 6. Exact Computational Verification (`verify.py`)

The companion script [verify.py](file:///Users/kolin/Documents/open-math/targets/wrochna-1405.0847-solgraph-connectivity/verify.py) (pure exact integer arithmetic, zero floats, zero `/`) exhaustively verifies every layer of the proof over complete state spaces:
1. **Layer 1 (Theorem 1 — full 2-balanced SRS + $\phi$-preserving 1-change SRS):** Constructs an explicit reversible big-endian clocked parity TM with `pz` $\in \{0, 1, 2\}$, `sh` $\in \{0, 2\}$ (head implicit), `INIT_L`, `T`, and all escape rules on $m=2$ ($L=4$ cells): verifies exact `max_out <= 1`, `max_in <= 1`, forward/backward local well-formedness preservation, and strict lexicographic potential increase `(clk, sub)` on every active transition across all `82` locally well-formed words (`44` active edges), and runs 100% exhaustive BFS over the entire 2-balanced product space (`82,369` words) AND the full simultaneous 1-change $\phi$-preserving SRS space using §2.4's exact unconditional `X_r/Y_r` elimination rules (`571` strictly 1-change rules, `30,780` words, asserting boundary discipline), confirming exact `comps = 2` on rejecting inputs `(0,0),(1,1)` (`[82348, 21]` / `[30522, 258]`) and `comps = 1` on accepting inputs `(0,1),(1,0)`.
2. **Layer 2 (Theorem 2 — `H-Word`, `Shortest Path`, `MIS` [TJ, TS, $\mathrm{TAR}(\alpha-1)$], and `$k$-List-Coloring`):** Builds the full boundary-typed Wrochna pair-digraph $H = (\Delta, E)$ for §2.4's unconditional 1-change SRS ($L=3$: `1,550` $H$-words, `7,500` size-$(M-1)$ IS; and $L=4$: `289,080` $H$-words, `1,489,278` size-$(M-1)$ IS), verifying exact `comps = 1` (accept) vs `2` (reject) across `H-Word`, `Shortest Path`, `MIS-TJ`, `MIS-TS`, and `MIS-TAR(M-1)` (with **0 stuck** $(M-1)$-IS!), plus onion bridge verification (`11,924` forbidden pairs at $L=3$) and literal full `(u, v)` onion `$k$-List-Coloring` BFS (`4 [4]` vs `2 [1, 1]`).
3. **Layer 3 (Theorem 3 — Fixed Loopless Digraph $H^*$ on Oriented Paths):** Builds the exact strictly loopless DAG $H^*$ (`L=12>`, `Bit0=>>>>><>`, `Bit1=><>>>>>`, `R=11>`, monotone-inclusion bridges $S_1 \subseteq \dots \subseteq S_6$), verifies acyclicity and the unique length-`17` directed path starting at `L12` (`<= 16` from every other vertex), verifies `31/31` perfect phase-locking for $k = 0 \dots 4$ on both `H_2bit` and adversarial `E_full`, and runs 100% unconstrained exhaustive BFS over ALL $H^*$-colorings of $P_x$ for 1-bit (`len=45`, `|V*|=194`, `910 [728, 182]` vs `1,612 [1612]`) and 2-bit parity (`len=52`, `|V*|=342`, `9,737 [9555, 182]` & `1,547 [1365, 182]` vs `15,743` & `11,921`).
4. **Layer 4 (Theorem 4 — Bounded-Treedepth Deadlocks & $R^2$-Capping):** Exhaustively verifies the `12`-vertex 1-vs-2 (`1` vs `9` comps) and `17`-vertex 2-vs-3 (`1, 1` vs `9` multiset-quotient comps) undirected $m$-triangle deadlocks, the `4`-vertex directed `0 -> u -> v` 1-vs-2 deadlock (`17 [17]` vs `75 [69, 3, 3]`), and exact `R^2` vs `R^2 + 1` capping equivalence (`0/297` directed and `0/187` undirected discrepancies).

---

## 7. Remarks on Unrestricted `$k$-Coloring Connectivity` ($k$-Mixing) and Undirected Cycles

1. **Unrestricted `$k$-Coloring Connectivity` ($k$-mixing without lists):** In `pathwidth.tex` Proposition `propo:kcoloring` (L223–228), Wrochna reduces `$k$-List-Coloring Reachability` to `$k$-Coloring Reachability` by attaching frozen $k$-cliques to enforce lists. For global connectivity, any graph containing a $k$-clique automatically has at least $k!$ connected components in $\mathcal{R}_k(G)$ (frozen color permutations of $K_k$) regardless of the instance. Thus deciding $k$-mixing (connectivity of $\mathcal{R}_k(G)$ without lists) requires $K_k$-free graphs with full $S_k$ symmetry; even on general graphs, $3$-mixing is $\mathrm{coNP}$-complete (Cereceda–van den Heuvel–Johnson 2009) and the exact complexity of unrestricted $k$-mixing for fixed $k \ge 4$ (beyond $\mathrm{coNP}$-hardness) remains a distinct symmetry-breaking problem outside list/homomorphism encodings.
2. **Bare Undirected Cycles $C_{3n}$:** For a fixed graph $H$ on bare undirected cycles $C_{3n}$ (`pathwidth.tex` Proposition `propo:Hrecoloring_on_cycles`), the input consists solely of the unary cycle length $3n$ (no bitstring $x$ can be encoded in the cycle), and Wrochna's $H \times C_3$ construction likewise carries $6$ frozen $C_3$-colorings; encoding $x$ requires non-uniform input graphs (such as oriented paths in Theorem 3, or bounded-bandwidth graphs).
