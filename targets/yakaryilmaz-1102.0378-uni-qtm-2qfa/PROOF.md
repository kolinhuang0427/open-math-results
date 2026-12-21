# Proof: Every `QTM` (resp., `2QFA`) Admits an Exact Unidirectional Equivalent `uni-QTM` (resp., `uni-2QFA`)

## Main Result

**Theorem 1 (answers `arXiv:1102.0378v1` Open Problem at lines 1874–1881: YES).**
*For every well-formed `QTM` $\mathcal{M} = (Q, \Sigma, \Gamma, \Omega, \delta, q_1, \Delta)$ (with $\Delta = \{n, a, r\}$, $\Omega = \Omega_n \sqcup \Omega_a \sqcup \Omega_r$, head directions $\{\leftarrow, \downarrow, \rightarrow\}$, and transition amplitudes in any field $\mathbb{Y} \in \{\mathbb{Q}, \mathbb{A}, \tilde{\mathbb{R}}, \tilde{\mathbb{C}}, \mathbb{R}, \mathbb{C}\}$), there exists a well-formed unidirectional `uni-QTM` $\mathcal{M}' = (Q', \Sigma, \Gamma, \Omega', \delta', q_1', \Delta)$ over the **exact same** amplitude field $\mathbb{Y}$ (with $\Omega' = \Omega \sqcup \{\omega_{\mathrm{dead}}\}$ if $\Omega_n \neq \emptyset$, or $\Omega' = \Omega \sqcup \{\omega_0, \omega_{\mathrm{dead}}\}$ if $\Omega_n = \emptyset$, placing the added symbol(s) in $\Omega'_n$) such that:*
1. *(Exact simulation)* *With $T_{\mathrm{macro}} = 73$, on every input $w \in \Sigma^*$ and every step $t \ge 0$, the nonhalting density matrix of $\mathcal{M}'$ after $73t$ steps coincides identically with that of $\mathcal{M}$ after $t$ steps (supported exclusively on canonical states `("in", 0, q, h_1 mod 3, h_2 mod 3, \square)`, with zero amplitude on all auxiliary, `out`, and sink states), and $\mathcal{M}'$ accepts and rejects exclusively at steps $73(t+1)$ with the exact same probabilities as $\mathcal{M}$ at step $t+1$. In particular, $f_{\mathcal{M}'}(w) = f_{\mathcal{M}}(w)$ for all $w \in \Sigma^*$.*
2. *(Constant-overhead space and time)* *Every computation path of $\mathcal{M}'$ with nonzero amplitude visits work-tape cells only within $[h_2 - 2, h_2 + 2]$ of the current work-head positions $h_2$ with nonzero amplitude in $\mathcal{M}$. Hence if $\mathcal{M}$ is strongly (resp., middle) $s(|w|)$-space-bounded (`1102.0378v1` L1445–1458), then $\mathcal{M}'$ is strongly (resp., middle) $(s(|w|) + 4)$-space-bounded, and runs in time $73 \cdot T$.*

**Corollary 2 (exact `2QFA` $\to$ `uni-2QFA`).**
*For every well-formed `2QFA` $\mathcal{M} = (Q, \Sigma, \Omega, \delta, q_1, \Delta)$ over any $\mathbb{Y} \in \{\mathbb{Q}, \mathbb{A}, \tilde{\mathbb{R}}, \tilde{\mathbb{C}}, \mathbb{R}, \mathbb{C}\}$, there exists a well-formed unidirectional `uni-2QFA` $\mathcal{M}'$ over $\mathbb{Y}$ (same $\Omega'$) satisfying the exact same step-by-step correspondence with $T_{\mathrm{macro}} = 13$ (and hence $f_{\mathcal{M}'}(w) = f_{\mathcal{M}}(w)$ for all $w \in \Sigma^*$).*

### Relation to Prior Art
- **Ozawa–Nishimura (2000, `quant-ph/9811069` L785 vs `quant-ph/9906095v3`):** noted the stationary-move conversion question (`d = 0`), but `9906095v3` cited only `[BV97]` ($d \in \{\pm 1\}$) and simulated via quantum circuits (`SNQTM`, $O(t^{k+1})$ space).
- **Schumacher–Werner (2004, `quant-ph/0405174`) & Gross–Nesme–Vogts–Werner (2012, `arXiv:0910.3675`, Thm `thmInd`(5)):** 2-layer nearest-neighbor block-unitary factorization works in **1D** for unitary quantum walks of index $0$ (not for 2D-coupled evolutions, intermediate measurements $\Omega$, or arbitrary number fields $\mathbb{Y}$).
- **Arrighi–Nesme–Werner (2008/2011, `arXiv:0711.3975`, Thm `th:locrep` / `th:multilayers`):** resolved the 2D Margolus obstruction via the commuting involutory localization operators $K_x = U\,\mathrm{Swap}_x\,U^\dagger$ in $2^d$ parallel layers (for unitary QCAs).
- **Molina–Watrous (2019, `arXiv:1808.01701`):** localized unitary QTMs (including stationary head moves) into 3-cell quantum circuit gates.
- **Our contribution:** adapts the ANW `K_x` commuting-involution trick directly to a **single-particle** `QTM` (resp. `2QFA`) with arbitrary measurement outcome sets $\Omega = \Omega_n \sqcup \Omega_a \sqcup \Omega_r$, endmarker boundaries $\cent, \dollar$, and exact preservation of **all six** amplitude fields $\mathbb{Y}$ (including $\mathbb{Q}$, with **zero** square roots and **zero** Gram–Schmidt/Witt extension needed — only $+, -, \times, \overline{\,\cdot\,}$ on $\delta$!), using $3^2 = 9$ parallel $3 \times 3$-block layers for `QTM` (and $3$ layers for `2QFA`), plus exact sink-outcome (`\omega_{\mathrm{dead}} \neq \omega_0`) completion achieving $\sum_{\omega \in \Omega'} E_{\sigma, \omega}^\dagger E_{\sigma, \omega} = I$ on the **entire** finite state space $Q' \times \Gamma$ (resp. $Q'$).

---

## Proof of Theorem 1 (`QTM` $\to$ `uni-QTM`)

Let $\mathcal{M} = (Q, \Sigma, \Gamma, \Omega, \delta, q_1, \Delta)$ be a well-formed `QTM` over $\mathbb{Y}$, with $\tilde{\Sigma} := \Sigma \cup \{\cent, \dollar\}$, blank symbol $\square \in \Gamma$, and $\Omega = \Omega_n \sqcup \Omega_a \sqcup \Omega_r$. Define $\Omega_{\mathrm{act}} := \Omega$ with any chosen $\omega_0 \in \Omega_n$ if $\Omega_n \neq \emptyset$, or $\Omega_{\mathrm{act}} := \Omega \sqcup \{\omega_0\}$ if $\Omega_n = \emptyset$; then pick a fresh symbol $\omega_{\mathrm{dead}} \notin \Omega_{\mathrm{act}}$ and set
$$\Omega' := \Omega_{\mathrm{act}} \sqcup \{\omega_{\mathrm{dead}}\}, \qquad \Omega'_n := (\Omega_{\mathrm{act}} \cap \Omega_n) \cup \{\omega_0, \omega_{\mathrm{dead}}\}, \qquad \Omega'_a := \Omega_a, \qquad \Omega'_r := \Omega_r.$$
*(In particular $\omega_0, \omega_{\mathrm{dead}} \in \Omega'_n$ and $\omega_{\mathrm{dead}} \neq \omega_0$.)*

For any input $w \in \Sigma^*$, write $\tilde{w} = \cent w \dollar$ on input cells $0, 1, \dots, N-1$ ($N = |w| + 2 \ge 2$). Let $\mathcal{H}_w$ be the configuration space spanned by $|q, h_1, h_2, \tau\rangle$ ($q \in Q$, $h_1 \in \{0, \dots, N-1\}$, $h_2 \in \mathbb{Z}$, $\tau : \mathbb{Z} \to \Gamma$ finitely supported), and let $\mathcal{H}'_w := \mathcal{H}_w \otimes \mathbb{Y}^{\Omega_{\mathrm{act}}}$. Identifying $\{\leftarrow, \downarrow, \rightarrow\}$ with $\{-1, 0, +1\}$, one step of $\mathcal{M}$ is the linear operator $V_w : \mathcal{H}_w \to \mathcal{H}'_w$ given by
$$V_w |q, h_1, h_2, \tau\rangle = \sum_{q', \gamma', d_1, d_2, \omega} \delta(q, \tilde{w}_{h_1}, \tau(h_2), q', d_1, \gamma', d_2, \omega)\, |q', \omega, h_1 + d_1, h_2 + d_2, \tau[h_2 \mapsto \gamma']\rangle.$$
Well-formedness of $\mathcal{M}$ (`1102.0378v1` L1704–1715, App. `well:QTMs` L7544–7803) gives $V_w^\dagger V_w = I_{\mathcal{H}_w}$ for every $w \in \Sigma^*$, and $\delta$ never moves the input head left from $\cent$ or right from $\dollar$.

### Step 1: Commuting 9-Layer Involutory Factorization (`ANW`-Style)

On the doubled space $\mathcal{E}_w := \mathcal{H}_w \oplus \mathcal{H}'_w$, for each lattice point $(j, k) \in \{0, \dots, N-1\} \times \mathbb{Z}$, let $\Pi_{j,k}$ be the orthogonal projector on $\mathcal{H}_w$ onto configurations with $(h_1, h_2) = (j, k)$. Define the block operator $K_{j,k} : \mathcal{E}_w \to \mathcal{E}_w$ by
$$K_{j,k} := \begin{pmatrix} I_{\mathcal{H}_w} - \Pi_{j,k} & \Pi_{j,k} V_w^\dagger \\ V_w \Pi_{j,k} & I_{\mathcal{H}'_w} - V_w \Pi_{j,k} V_w^\dagger \end{pmatrix}.$$

**Lemma 1 (Exact algebraic factorization over $\mathbb{Y}$).**
1. *(Self-adjoint unitary)* For every $(j, k)$, $K_{j,k}^\dagger = K_{j,k}$ and $K_{j,k}^2 = I_{\mathcal{E}_w}$.
2. *(Pairwise commutativity)* For all $(j_1, k_1) \neq (j_2, k_2)$, $K_{j_1, k_1} K_{j_2, k_2} = K_{j_2, k_2} K_{j_1, k_1}$.
3. *(Exact product)* For any subset $S \subseteq \{0, \dots, N-1\} \times \mathbb{Z}$, putting $\Pi_S := \sum_{(j,k) \in S} \Pi_{j,k}$,
   $$\prod_{(j,k) \in S} K_{j,k} = \begin{pmatrix} I_{\mathcal{H}_w} - \Pi_S & \Pi_S V_w^\dagger \\ V_w \Pi_S & I_{\mathcal{H}'_w} - V_w \Pi_S V_w^\dagger \end{pmatrix}.$$
   In particular, taking $S = \{0, \dots, N-1\} \times \mathbb{Z}$ (so $\Pi_S = I_{\mathcal{H}_w}$), for every $|\psi\rangle \in \mathcal{H}_w$,
   $$\left(\prod_{(j,k)} K_{j,k}\right) \begin{pmatrix} |\psi\rangle \\ 0 \end{pmatrix} = \begin{pmatrix} 0 \\ V_w |\psi\rangle \end{pmatrix}.$$
4. *(Strict locality and field preservation)* Every $K_{j,k}$ acts as the identity on all configurations with $(h_1, h_2) \notin N(j, k) := \{j-1, j, j+1\} \times \{k-1, k, k+1\}$, reads only input cell $j$, reads/modifies **only** work-tape cell $k$ (leaving all cells $y \neq k$ untouched), and acts on the finite-dimensional local space
   $$\mathcal{L} := \big(\mathbb{Y}^Q \otimes \mathbb{Y}^\Gamma\big) \oplus \big(\mathbb{Y}^Q \otimes \mathbb{Y}^{\Omega_{\mathrm{act}}} \otimes \mathbb{Y}^{\{-1,0,1\}^2} \otimes \mathbb{Y}^\Gamma\big)$$
   (basis $|\mathrm{in}, q, g\rangle$ and $|\mathrm{out}, q', \omega, \Delta_1, \Delta_2, g'\rangle$, representing head position $(j - \Delta_1, k - \Delta_2)$ and work-cell-$k$ symbol $g$ or $g'$) via the single $\sigma$-indexed matrix ($\sigma = \tilde{w}_j$)
   $$K(\sigma) := \begin{pmatrix} 0 & A_\sigma^\dagger \\ A_\sigma & I - A_\sigma A_\sigma^\dagger \end{pmatrix} \in \mathrm{U}(\mathcal{L}),$$
   where $A_\sigma |\mathrm{in}, q, g\rangle := \sum_{q', g', d_1, d_2, \omega} \delta(q, \sigma, g, q', d_1, g', d_2, \omega)\, |\mathrm{out}, q', \omega, -d_1, -d_2, g'\rangle$. All entries of $K(\sigma)$ lie in $\mathbb{Y}$ (no square roots or field extensions).

*Proof.* (1) Self-adjointness is immediate from $\Pi_{j,k}^\dagger = \Pi_{j,k}$. Since $\Pi_{j,k}^2 = \Pi_{j,k}$ and $V_w^\dagger V_w = I_{\mathcal{H}_w}$, the operator $Q_{j,k} := V_w \Pi_{j,k} V_w^\dagger$ is a projector ($Q_{j,k}^2 = V_w \Pi_{j,k} (V_w^\dagger V_w) \Pi_{j,k} V_w^\dagger = Q_{j,k}$). Computing $K_{j,k}^2$:
- $(1,1)$: $(I - \Pi_{j,k})^2 + \Pi_{j,k} V_w^\dagger V_w \Pi_{j,k} = (I - \Pi_{j,k}) + \Pi_{j,k} = I_{\mathcal{H}_w}$;
- $(1,2)$: $(I - \Pi_{j,k})\Pi_{j,k} V_w^\dagger + \Pi_{j,k} V_w^\dagger (I - Q_{j,k}) = 0 + \Pi_{j,k} V_w^\dagger - \Pi_{j,k} (V_w^\dagger V_w) \Pi_{j,k} V_w^\dagger = 0$;
- $(2,1)$: adjoint of $(1,2)$ equals $0$;
- $(2,2)$: $Q_{j,k} + (I - Q_{j,k})^2 = Q_{j,k} + (I - Q_{j,k}) = I_{\mathcal{H}'_w}$.

(2) & (3) For disjoint subsets $S_1, S_2$, we have $\Pi_{S_1} \Pi_{S_2} = 0$. Multiplying the two block matrices directly gives
- $(1,1)$: $(I - \Pi_{S_1})(I - \Pi_{S_2}) + \Pi_{S_1} V_w^\dagger V_w \Pi_{S_2} = I - \Pi_{S_1} - \Pi_{S_2} = I - \Pi_{S_1 \cup S_2}$;
- $(1,2)$: $(I - \Pi_{S_1})\Pi_{S_2} V_w^\dagger + \Pi_{S_1} V_w^\dagger (I - V_w \Pi_{S_2} V_w^\dagger) = (\Pi_{S_1} + \Pi_{S_2}) V_w^\dagger = \Pi_{S_1 \cup S_2} V_w^\dagger$;
- $(2,1)$: $V_w \Pi_{S_1} (I - \Pi_{S_2}) + (I - V_w \Pi_{S_1} V_w^\dagger) V_w \Pi_{S_2} = V_w \Pi_{S_1 \cup S_2}$;
- $(2,2)$: $V_w \Pi_{S_1} \Pi_{S_2} V_w^\dagger + (I - V_w \Pi_{S_1} V_w^\dagger)(I - V_w \Pi_{S_2} V_w^\dagger) = I - V_w \Pi_{S_1 \cup S_2} V_w^\dagger$.
This proves (2) (taking $S_1 = \{(j_1, k_1)\}, S_2 = \{(j_2, k_2)\}$) and (3) by induction on $S$ (the case of infinite $S$ is well-defined pointwise because every basis vector lies in $N(j, k)$ for at most $9$ points $(j, k)$).

(4) For any configuration $|q, j, k, \tau\rangle \in \operatorname{im}(\Pi_{j,k})$, $V_w$ depends only on $(\tilde{w}_j, \tau(k))$, modifies only cell $k$, and shifts the head to $(j + d_1, k + d_2) \in N(j, k)$. Writing $\tau = \bar{\tau}[k \mapsto g]$ (where $\bar{\tau} = \tau[k \mapsto \square]$ records all cells $y \neq k$), every term of $V_w \Pi_{j,k}$ leaves $\bar{\tau}$ unchanged and acts on $(\mathrm{in}, q, g) \mapsto (\mathrm{out}, q', \omega, -d_1, -d_2, g')$ by $A_{\tilde{w}_j}$ (where $A_\sigma^\dagger A_\sigma = I$ holds by Condition 1 of `well:QTMs`, L7544–7560, and $K(\sigma)$ is unitary by the same calculation as (1)). Taking adjoints, $\Pi_{j,k} V_w^\dagger$ vanishes outside $N(j, k)$ and acts on $N(j, k)$ (with fixed $\bar{\tau}$) by $A_{\tilde{w}_j}^\dagger$, and $V_w \Pi_{j,k} V_w^\dagger$ acts by $A_{\tilde{w}_j} A_{\tilde{w}_j}^\dagger$. (On basis vectors with $\Delta_1 = -1$ at $j = N-1$ or $\Delta_1 = +1$ at $j = 0$, $A_\sigma$ assigns amplitude $0$ because $\delta$ never steps left on $\cent$ or right on $\dollar$.) Note $K(\sigma)$ is built purely via $+, -, \times, \overline{\,\cdot\,}$ from $\delta$, hence lies in $\mathrm{U}(\mathcal{L})$ over $\mathbb{Y}$. $\square$

*(Remark: Notice that in contrast to 2D Margolus $2 \times 2$ block projections, where neighboring blocks share two output blocks and fail pairwise orthogonality for coupled QTMs, the 9 layers $L_\ell := \{(j, k) : (j \bmod 3, k \bmod 3) = (r_1, r_2)\}$ for $\ell = 3r_1 + r_2 \in \{0, \dots, 8\}$ partition $\{0, \dots, N-1\} \times \mathbb{Z}$ so that within each layer $L_\ell$ the $3 \times 3$ neighborhoods $N(j, k)$ are **strictly pairwise disjoint**, and the operators $K_{j,k}$ commute across all 9 layers!)*

---

### Step 2: Explicit 73-Sub-Step `uni-QTM` $\mathcal{M}'$ (With Exact Global Well-Formedness)

For any $p, r \in \{0, 1, 2\}$, define the unique displacement $\Delta(p, r) := ((r - p + 1) \bmod 3) - 1 \in \{-1, 0, +1\}$, so $(p + \Delta(p, r)) \bmod 3 = r$. Notice that for fixed $r$, the map $p \mapsto \Delta(p, r)$ is a **bijection** $\{0, 1, 2\} \to \{-1, 0, +1\}$ (so for fixed $r$, $\Delta$ uniquely determines $p = (r - \Delta) \bmod 3$).

The control state set $Q'$ is the disjoint union of:
- **Layered active states** across sub-steps $s \in \{0, 1, \dots, 72\}$, partitioned into $9$ layers $\ell = 3r_1 + r_2 \in \{0, \dots, 8\}$ of $8$ sub-steps each ($s = 8\ell + u$, $u \in \{0, \dots, 7\}$) plus the measurement sub-step $s = 72$; and
- **Dedicated sink states** $q_{\mathrm{sink}}(x)$ (one distinct sink state for each unreachable/guarded transition source state $x$ listed below), each having fixed directions $(D_i, D_w) = (\downarrow, \downarrow)$ and self-looping with amplitude $1$, leaving the work tape symbol $\gamma$ unchanged, and emitting **$\omega_0 \in \Omega'_n$**.

Every guarded unreachable transition sends source state $x$ to its dedicated $q_{\mathrm{sink}}(x)$ with amplitude $1$, directions $(\downarrow, \downarrow)$, leaving $\gamma$ unchanged, and emitting **$\omega_{\mathrm{dead}} \in \Omega'_n$** (with $\omega_{\mathrm{dead}} \neq \omega_0$). We write **`DEAD(x)`** for this transition.

Every layer $\ell = 3r_1 + r_2$ begins at sub-step $s = 8\ell$ with state space
$$P_{8\ell} = \big\{(\mathrm{in}, \ell, q, p_1, p_2, g)\big\} \sqcup \big\{(\mathrm{out}, \ell, q', \omega, p_1, p_2, g)\big\}$$
($q, q' \in Q$, $\omega \in \Omega_{\mathrm{act}}$, $p_1, p_2 \in \{0, 1, 2\}$, $g \in \Gamma$), and executes $8$ sub-steps to reach $P_{8(\ell+1)}$ (all active non-`DEAD` transitions emit $\omega_0$):
- **$u = 0$ ($s = 8\ell$, prepare $x$-walk to $j = 3a + r_1$):**
  - $(\mathrm{in}, \ell, q, p_1, p_2, g)$: if $(p_1, p_2) = (r_1, r_2)$, go to $(\mathrm{s1\_in}, \ell, q, g)$ with $(\downarrow, \downarrow)$; else go to $(\mathrm{s1\_skip}, \ell, q, p_1, p_2, g)$ with $(\downarrow, \downarrow)$.
  - $(\mathrm{out}, \ell, q', \omega, p_1, p_2, g)$: let $d_1 := \Delta(p_1, r_1)$. If $(d_1 = -1 \land \sigma = \cent)$ or $(d_1 = +1 \land \sigma = \dollar)$, go to $(\mathrm{s1\_oob}, \ell, q', \omega, p_1, p_2, g)$ with $(\downarrow, \downarrow)$; else go to $(\mathrm{s1\_go}, \ell, q', \omega, p_1, p_2, g, d_1)$ with $(d_1, \downarrow)$.
- **$u = 1$ ($s = 8\ell + 1$, perform $y$-walk to $k = 3b + r_2$):**
  - $\mathrm{s1\_in} \xrightarrow{(\downarrow,\downarrow)} \mathrm{s2\_in}$, $\mathrm{s1\_skip} \xrightarrow{(\downarrow,\downarrow)} \mathrm{s2\_skip}$, $\mathrm{s1\_oob} \xrightarrow{(\downarrow,\downarrow)} \mathrm{s2\_oob}$.
  - $(\mathrm{s1\_go}, \ell, q', \omega, p_1, p_2, g, d_1)$: let $d_2 := \Delta(p_2, r_2)$, go to $(\mathrm{s2\_go}, \ell, q', \omega, p_1, p_2, g, d_2)$ with $(\downarrow, d_2)$ (dropping $d_1$ is injective since $d_1 = \Delta(p_1, r_1)$).
- **$u = 2$ ($s = 8\ell + 2$, `SWAP(g, tape)` at $(j, k)$):**
  - On $\mathrm{s2\_in}$ (at $(j, k)$ with $p_1 = r_1, p_2 = r_2$): write $g$ onto work cell $k$, store $\gamma$ into $g_{\mathrm{new}}$, go to $(\mathrm{s3\_in}, \ell, q, g_{\mathrm{new}})$ with $(\downarrow, \downarrow)$.
  - On $\mathrm{s2\_go}$ (at $(j, k)$): write $g$ onto work cell $k$, store $\gamma$ into $g_{\mathrm{new}}$, go to $(\mathrm{s3\_go}, \ell, q', \omega, p_1, p_2, g_{\mathrm{new}})$ with $(\downarrow, \downarrow)$ (dropping $d_2$ is injective since $d_2 = \Delta(p_2, r_2)$).
  - $\mathrm{s2\_skip} \xrightarrow{(\downarrow,\downarrow)} \mathrm{s3\_skip}$, $\mathrm{s2\_oob} \xrightarrow{(\downarrow,\downarrow)} \mathrm{s3\_oob}$ (leaving $\gamma$ unchanged).
- **$u = 3$ ($s = 8\ell + 3$, apply exact local unitary $K(\sigma)$ at $(j, k)$):**
  - Apply $K(\sigma) \in \mathrm{U}(\mathcal{L})$ (Lemma 1(4), identifying $(\mathrm{s3\_in}, \ell, q, g)$ with $|\mathrm{in}, q, g\rangle$ and $(\mathrm{s3\_go}, \ell, q', \omega, p_1, p_2, g)$ with $|\mathrm{out}, q', \omega, \Delta(p_1, r_1), \Delta(p_2, r_2), g\rangle$ — a bijection by the remark above!) into $\mathrm{s4\_in} \sqcup \mathrm{s4\_go}$ with $(\downarrow, \downarrow)$, leaving $\gamma$ unchanged.
  - $\mathrm{s3\_skip} \xrightarrow{(\downarrow,\downarrow)} \mathrm{s4\_skip}$, $\mathrm{s3\_oob} \xrightarrow{(\downarrow,\downarrow)} \mathrm{s4\_oob}$ (leaving $\gamma$ unchanged).
- **$u = 4$ ($s = 8\ell + 4$, `SWAP(g, tape)` back at $(j, k)$):**
  - Exact same bijective swap $(g, \gamma) \mapsto (\gamma, g)$ mapping $\mathrm{s4\_in} \to \mathrm{s5\_in}$, $\mathrm{s4\_go} \to \mathrm{s5\_go}$; $\mathrm{s4\_skip} \to \mathrm{s5\_skip}$, $\mathrm{s4\_oob} \to \mathrm{s5\_oob}$ (leaving $\gamma$ unchanged), all $(\downarrow, \downarrow)$.
- **$u = 5$ ($s = 8\ell + 5$, walk back in $x$):**
  - $\mathrm{s5\_in} \xrightarrow{(\downarrow,\downarrow)} \mathrm{s6\_in}$, $\mathrm{s5\_skip} \xrightarrow{(\downarrow,\downarrow)} \mathrm{s6\_skip}$, $\mathrm{s5\_oob} \xrightarrow{(\downarrow,\downarrow)} \mathrm{s6\_oob}$.
  - $(\mathrm{s5\_go}, \ell, q', \omega, p_1, p_2, g)$: let $d_1^{\mathrm{back}} := -\Delta(p_1, r_1)$. If $(\sigma = \cent \land d_1^{\mathrm{back}} = -1)$ or $(\sigma = \dollar \land d_1^{\mathrm{back}} = +1)$, execute `DEAD(x)`; else go to $(\mathrm{s6\_go}, \ell, q', \omega, p_1, p_2, g, d_1^{\mathrm{back}})$ with $(d_1^{\mathrm{back}}, \downarrow)$.
- **$u = 6$ ($s = 8\ell + 6$, walk back in $y$):**
  - $\mathrm{s6\_in} \xrightarrow{(\downarrow,\downarrow)} \mathrm{s7\_in}$, $\mathrm{s6\_skip} \xrightarrow{(\downarrow,\downarrow)} \mathrm{s7\_skip}$, $\mathrm{s6\_oob} \xrightarrow{(\downarrow,\downarrow)} \mathrm{s7\_oob}$.
  - $(\mathrm{s6\_go}, \ell, q', \omega, p_1, p_2, g, d_1^{\mathrm{back}})$: let $d_2^{\mathrm{back}} := -\Delta(p_2, r_2)$, go to $(\mathrm{s7\_go}, \ell, q', \omega, p_1, p_2, g, d_2^{\mathrm{back}})$ with $(\downarrow, d_2^{\mathrm{back}})$ (injective since $d_1^{\mathrm{back}}$ is determined by $(p_1, r_1)$).
- **$u = 7$ ($s = 8\ell + 7$, merge into $P_{8(\ell+1)}$, all $(\downarrow, \downarrow)$):**
  - $(\mathrm{s7\_in}, \ell, q, g) \mapsto (\mathrm{in}, \ell+1, q, r_1, r_2, g)$.
  - $(\mathrm{s7\_skip}, \ell, q, p_1, p_2, g)$: if $(p_1, p_2) = (r_1, r_2)$, `DEAD(x)`; else $\mapsto (\mathrm{in}, \ell+1, q, p_1, p_2, g)$.
  - $(\mathrm{s7\_oob}, \ell, q', \omega, p_1, p_2, g)$: let $d_1 := \Delta(p_1, r_1)$. If $(d_1 = -1 \land \sigma = \cent)$ or $(d_1 = +1 \land \sigma = \dollar)$, $\mapsto (\mathrm{out}, \ell+1, q', \omega, p_1, p_2, g)$; else `DEAD(x)`.
  - $(\mathrm{s7\_go}, \ell, q', \omega, p_1, p_2, g, d_2^{\mathrm{back}})$: let $d_1 := \Delta(p_1, r_1)$. If $(d_1 = -1 \land \sigma = \cent)$ or $(d_1 = +1 \land \sigma = \dollar)$, `DEAD(x)`; else $\mapsto (\mathrm{out}, \ell+1, q', \omega, p_1, p_2, g)$ (injective since $d_2^{\mathrm{back}}$ is determined by $(p_2, r_2)$).

- **Measurement sub-step $s = 72$ ($P_{72} \to P_0$, all $(\downarrow, \downarrow)$, leaving $\gamma$ unchanged):**
  - $(\mathrm{out}, 9, q', \omega, p_1, p_2, g) \mapsto (\mathrm{in}, 0, q', p_1, p_2, g)$ emitting outcome $\omega \in \Omega_{\mathrm{act}}$.
  - $(\mathrm{in}, 9, q, p_1, p_2, g) \mapsto$ `DEAD(x)` (emitting $\omega_{\mathrm{dead}}$).

The initial state is $q_1' := (\mathrm{in}, 0, q_1, 0, 0, \square)$ at $(h_1, h_2) = (0, 0)$ with $\tau \equiv \square$.

### Step 3: Global `uni-QTM` Well-Formedness Proof (All $q_1, q_2 \in Q'$, All $\sigma \in \tilde{\Sigma}$, All $\gamma_1, \gamma_2 \in \Gamma$)

1. **Unidirectionality:** Every active state label explicitly encodes its fixed incoming direction pair $(D_i(q'), D_w(q')) \in \{\leftarrow, \downarrow, \rightarrow\}^2$ (independent of source state and scanned symbols), and every $q_{\mathrm{sink}}(x)$ has $(D_i, D_w) = (\downarrow, \downarrow)$. No active transition steps left on $\cent$ or right on $\dollar$ (explicitly guarded at $u = 0$ and $u = 5$).
2. **Exact column orthonormality (`Figure figure:uniQTM-wellformedness`, `1102.0378v1` L1805–1815):** Fix any $\sigma \in \tilde{\Sigma}$. We verify $\sum_{q', \gamma', \omega} \overline{\delta'(q_1, \sigma, \gamma_1, q', \gamma', \omega)}\,\delta'(q_2, \sigma, \gamma_2, q', \gamma', \omega) = \delta_{q_1, q_2}\,\delta_{\gamma_1, \gamma_2}$ for **every** $(q_1, \gamma_1), (q_2, \gamma_2) \in Q' \times \Gamma$:
   - **Unit norm ($(q_1, \gamma_1) = (q_2, \gamma_2)$):** Every state either transitions deterministically with amplitude $1$ (via a non-`DEAD` move or `DEAD(x)` or a sink self-loop), or undergoes $K(\sigma) \otimes I_\Gamma$ at $u = 3$ (whose columns have unit norm since $K(\sigma) \in \mathrm{U}(\mathcal{L})$).
   - **Distinct sink pairs / sink vs non-sink:** Every $q_{\mathrm{sink}}(x)$ emits $\omega_0$ into the singleton target $q_{\mathrm{sink}}(x)$ (disjoint from all active phases $P_s$ and from all other $q_{\mathrm{sink}}(y)$, $y \neq x$), while every non-sink state entering $q_{\mathrm{sink}}(x)$ via `DEAD(x)` emits $\omega_{\mathrm{dead}} \neq \omega_0$. Thus $\langle \text{sink}, \text{sink}' \rangle = 0$ and $\langle \text{non-sink}, \text{sink} \rangle = 0$ identically!
   - **Distinct non-sink pairs $(q_1, \gamma_1) \neq (q_2, \gamma_2)$:**
     - If $q_1, q_2$ belong to different sub-steps $s_1 \neq s_2 \in \{0, \dots, 72\}$, their non-`DEAD` targets lie in disjoint phases $P_{(s_1+1)\bmod 73}$ and $P_{(s_2+1)\bmod 73}$, and their `DEAD` targets are distinct sinks $q_{\mathrm{sink}}(q_1) \neq q_{\mathrm{sink}}(q_2)$; inner product $= 0$.
     - If $q_1, q_2$ belong to the same sub-step $s$:
       - `DEAD` vs non-`DEAD`: disjoint outcomes $\omega_{\mathrm{dead}} \notin \Omega_{\mathrm{act}}$; inner product $= 0$.
       - `DEAD` vs `DEAD`: distinct sinks $q_{\mathrm{sink}}(q_1) \neq q_{\mathrm{sink}}(q_2)$; inner product $= 0$.
       - Non-`DEAD` vs non-`DEAD`:
         - $u = 0, 1, 5, 6$: disjoint target tags, deterministic bijections on $(p_1, p_2)$ and $\gamma$ preserved;
         - $u = 2, 4$: $(g, \gamma) \mapsto (\gamma, g)$ is a bijection on $\Gamma \times \Gamma$ for every fixed $\sigma$;
         - $u = 3$: $K(\sigma) \otimes I_\Gamma$ is unitary on $(\mathrm{s3\_in} \sqcup \mathrm{s3\_go}) \times \Gamma$, and identity on $\mathrm{s3\_skip} \sqcup \mathrm{s3\_oob}$ (disjoint targets);
         - $u = 7$: for fixed $\sigma$, $(\mathrm{in}, \ell+1, q, p_1, p_2, g)$ receives $(p_1, p_2) = (r_1, r_2)$ uniquely from $\mathrm{s7\_in}$ and $(p_1, p_2) \neq (r_1, r_2)$ uniquely from $\mathrm{s7\_skip}$; $(\mathrm{out}, \ell+1, q', \omega, p_1, p_2, g)$ receives boundary pairs ($d_1 = -1, \sigma = \cent$ or $d_1 = +1, \sigma = \dollar$) uniquely from $\mathrm{s7\_oob}$ and all other pairs uniquely from $\mathrm{s7\_go}$ (with $d_2^{\mathrm{back}}$ uniquely determined by $(p_2, r_2)$);
         - $s = 72$: distinct $\omega \in \Omega_{\mathrm{act}}$ occupy disjoint outcome blocks, and for fixed $\omega$, $(\mathrm{out}, 9, q', \omega, p_1, p_2, g) \mapsto (\mathrm{in}, 0, q', p_1, p_2, g)$ is injective (leaving $\gamma$ unchanged).

Hence $\mathcal{M}'$ is a globally well-formed `uni-QTM` over $\mathbb{Y}$!

### Step 4: Exact Induction Proof and Space Bound

Assume at step $73t$ the nonhalting density matrix of $\mathcal{M}'$ is supported strictly on states $(\mathrm{in}, 0, q, h_1 \bmod 3, h_2 \bmod 3, \square)$ and equals the nonhalting density matrix $\rho(t)$ of $\mathcal{M}$ (true at $t = 0$). Fix any pure component $|\psi\rangle \in \mathcal{H}_w$ of $\rho(t)$. All sub-steps $s = 0, \dots, 71$ emit only $\omega_0 \in \Omega'_n$ on reachable states (zero amplitude on `DEAD` / $\omega_{\mathrm{dead}}$ / $q_{\mathrm{sink}}$), so evolution is linear.

We prove by induction on $\ell = 0, \dots, 8$ that after sub-step $8\ell - 1$ (entering $P_{8\ell}$), the state of $\mathcal{M}'$ encodes identically
$$|\psi_\ell\rangle := \left(\prod_{m=0}^{\ell-1} \prod_{(j,k) \in L_m} K_{j,k}\right) \begin{pmatrix} |\psi\rangle \\ 0 \end{pmatrix} \in \mathcal{E}_w,$$
with control register $g = \square$ and exact parities $p_1 = h_1 \bmod 3, p_2 = h_2 \bmod 3$ on every term (true at $\ell = 0$).
During layer $\ell = 3r_1 + r_2$:
- Every basis term $|q, h_1, h_2, \tau\rangle$ of the $\mathrm{in}$-component of $|\psi_\ell\rangle$ has $(h_1, h_2) \in L_\ell$ iff $(h_1 \bmod 3, h_2 \bmod 3) = (r_1, r_2)$ (in which case it stays at $(j, k) = (h_1, h_2)$ and enters $\mathrm{s3\_in}$ carrying $g = \tau(k)$ with $\tau[k \mapsto \square]$ on the tape); otherwise it sits in $\mathrm{s3\_skip}$ (where $K_{j,k}$ acts as $I$ for all $(j, k) \in L_\ell$).
- Every basis term $|q', \omega, h_1', h_2', \tau\rangle$ of the $\mathrm{out}$-component of $|\psi_\ell\rangle$ has a **unique** $(j, k) \in \mathbb{Z}^2$ with $(j \bmod 3, k \bmod 3) = (r_1, r_2)$ and $|j - h_1'| \le 1, |k - h_2'| \le 1$, namely $(j, k) = (h_1' + \Delta(p_1, r_1), h_2' + \Delta(p_2, r_2))$.
  - If $j < 0$ or $j \ge N$ (equivalently $d_1 = -1$ at $h_1' = 0, \sigma = \cent$ or $d_1 = +1$ at $h_1' = N-1, \sigma = \dollar$), then $(j, k) \notin L_\ell$, so the term stays at $(h_1', h_2')$ in $\mathrm{s1\_oob} \to \dots \to \mathrm{s7\_oob}$ and returns unchanged to $P_{8(\ell+1)}$.
  - Otherwise $0 \le j \le N-1$, so $(j, k) \in L_\ell$! The term walks to $(j, k)$, swaps cell $k$ into $g$ (leaving $\tau[k \mapsto \square]$ on the tape), and enters $\mathrm{s3\_go}$ with $\Delta_1 = \Delta(p_1, r_1) = j - h_1'$ and $\Delta_2 = \Delta(p_2, r_2) = k - h_2'$.
- At $u = 3$, all terms belonging to the same $(j, k) \in L_\ell$ and the same outside-cell-$k$ tape $\bar{\tau}$ coincide at $(j, k, \bar{\tau})$, so by Lemma 1(4), $K(\tilde{w}_j)$ applies the **exact** operator $K_{j,k}$! (And since the blocks $N(j, k)$ for $(j, k) \in L_\ell$ are pairwise disjoint, this applies $\prod_{(j,k) \in L_\ell} K_{j,k}$ in parallel!)
- At $u = 4, 5, 6, 7$, cell $k$ is restored (resetting $g = \square$), every term walks back to its exact target position $(j - \Delta_1', k - \Delta_2') \in \{0, \dots, N-1\} \times \mathbb{Z}$ (never hitting `DEAD`, because $V_w$ never moves left from $\cent$ or right from $\dollar$, and on reachable states $|\psi_{\ell+1}\rangle$ has $\mathrm{out}$-head positions strictly inside $\{0, \dots, N-1\}$), and enters $P_{8(\ell+1)}$ with exact parities $(h_1'' \bmod 3, h_2'' \bmod 3)$.

At $\ell = 9$, since $\bigsqcup_{m=0}^8 L_m = \{0, \dots, N-1\} \times \mathbb{Z}$, Lemma 1(3) yields $|\psi_9\rangle = (0, V_w |\psi\rangle)^T$, with zero amplitude in $\mathrm{in}$ and zero amplitude on `DEAD`/sinks! Finally, sub-step $s = 72$ applies the exact projective outcome partition $\Omega_{\mathrm{act}} = (\Omega_{\mathrm{act}} \cap \Omega_n) \sqcup \Omega_a \sqcup \Omega_r$ (with $\omega_0$ receiving zero amplitude if $\omega_0 \notin \Omega$, and $\omega_{\mathrm{dead}}$ receiving zero amplitude always), resetting $\mathrm{out} \to \mathrm{in}$ at $P_0$ with exact parities $(h_1' \bmod 3, h_2' \bmod 3)$ and $g = \square$. Thus $\mathcal{M}'$ yields the exact same accepting probability, rejecting probability, and post-measurement nonhalting density matrix $\rho(t+1)$ as $\mathcal{M}$!

**Space bound:** Let $[L, R]$ be the interval of work-tape cells visited with nonzero amplitude by $\mathcal{M}$ during steps $0..t+1$ (so every nonzero basis state of $|\psi\rangle$ has $h_2 \in [L, R]$, and every nonzero basis state of $V_w |x\rangle$ for any individual $|x\rangle$ in the support of $|\psi\rangle$ has $h_2' \in [L - 1, R + 1]$ — note that $h_2' = R + 1$ or $L - 1$ can occur transiently in $V_w(\Pi_S |\psi\rangle)$ even if distinct inputs cancel it to $0$ in $V_w |\psi\rangle$). By Lemma 1(3), after any layer $\ell \in \{0, \dots, 9\}$, every basis term of $|\psi_\ell\rangle$ with nonzero amplitude lies either in the $\mathrm{in}$-component of $|\psi\rangle$ (at $h_2 \in [L, R]$) or in $V_w(\Pi_S |\psi\rangle)$ (at $h_2' \in [L - 1, R + 1]$). During layer $\ell$, an $\mathrm{in}$-term stays at $h_2 \in [L, R]$, while an $\mathrm{out}$-term at $h_2'$ walks to $k = h_2' + \Delta_2 \in [h_2' - 1, h_2' + 1] \subseteq [L - 2, R + 2]$, swaps cell $k$, applies $K(\tilde{w}_j)$ synchronously across all terms at $(j, k)$ (so every nonzero output term of $K_{j,k}$ is an actual basis term of $|\psi_{\ell+1}\rangle$, hence lies in $[L - 1, R + 1]$), and walks back to $[L - 1, R + 1]$. Therefore, unconditionally, every work-tape cell visited with nonzero amplitude lies in $[L - 2, R + 2]$, increasing space by at most **$+4$**! $\square$

---

## Proof of Corollary 2 (`2QFA` $\to$ `uni-2QFA`)

Delete the work tape, the registers $(p_2, g, d_2, d_2^{\mathrm{back}})$, the `SWAP` steps ($u = 2, 4$), and the $y$-walk steps ($u = 1, 6$). There remain $3$ layers $\ell = r_1 \in \{0, 1, 2\}$ of $4$ sub-steps each ($u = 0$: prepare $x$-walk, $u = 1$: apply $K(\sigma)$, $u = 2$: walk back in $x$, $u = 3$: merge into $P_{4(\ell+1)}$) plus the measurement sub-step $s = 12$, for $T_{\mathrm{macro}} = 3 \times 4 + 1 = 13$ sub-steps per macro-step. Lemma 1, exact global `uni-2QFA` well-formedness (`Figure figure:uni2QFA-wellformedness`, L1833–1843) with `DEAD(x)` on $\omega_{\mathrm{dead}} \neq \omega_0$, and exact step-by-step induction hold verbatim over all six fields $\mathbb{Y}$. $\square$

---

## Independent Verification

Run:
```bash
.venv/bin/python -B -W error -u targets/yakaryilmaz-1102.0378-uni-qtm-2qfa/verify.py
```
This exact-arithmetic (zero-float, zero-`/`/`//`, AST-clean) script verifies:
1. **Exact `ANW` factorization on `@audit-2`'s 2D-coupled counterexample QTM $V = T_2 H_{345} T_1$** (`|Q|=2, |Γ|=1, |Ω|=2`): confirms all 13 local WF conditions, reproduces the exact 2D Margolus overlap $\langle P_{1,-1} V x_1, P_{1,-1} V x_2\rangle = 12/25$ on $w = aa$ at $t = 2 \to 3$, proves exact $K(\sigma)^T = K(\sigma)$ and $K(\sigma)^T K(\sigma) = I$, and executes the **full 73-sub-step `uni-QTM`** (using full explicit `K(σ)` matrices — zero hardcoded drops!) on $w \in \{\epsilon, a, aa, aaa\}$ ($t = 0..3$), plus **full matrix verification** of `uni-QTM` local WF $\sum_{q', \gamma', \omega} \delta'(q_1, \sigma, \gamma_1, q', \gamma', \omega)\delta'(q_2, \sigma, \gamma_2, q', \gamma', \omega) = \delta_{q_1,q_2}\delta_{\gamma_1,\gamma_2}$ over **100% of $Q' \times \Gamma$** (all active, unreachable, and `q_sink` states!) for every $\sigma \in \tilde{\Sigma}$.
2. **Full `uni-2QFA` end-to-end construction ($T_{\mathrm{macro}} = 13$)** on a genuinely non-unidirectional 4-outcome `2QFA` over $\mathbb{Q}$ (with nonzero $R_0^T S_0$ and cross-symbol interference) AND a `Ω_n = ∅` 1-outcome-style accepting `2QFA` (`|Ω|=1`, `|Ω'|=3`): verifies exact `K(σ)` orthogonality, unique $D_i(q')$, **full matrix equation $\sum_{\omega \in \Omega'} E_{\sigma, \omega}^T E_{\sigma, \omega} = I_{|Q'|}$ across 100% of $Q'$** (including every `q_sink`!), zero sink/$\omega_{\mathrm{dead}}$ amplitude, and exact $\rho'(13t) = \rho(t)$ on $w \in \{\epsilon, a, b, ab, ba, aba, abba\}$.
3. **Full `uni-QTM` end-to-end construction ($T_{\mathrm{macro}} = 73$)** on a **genuinely 2D-coupled** `|Q|=2, |Γ|=2, |Ω|=4` QTM with nontrivial work-tape writes (coupling $q$ and $\gamma$ via a `CNOT` twist before non-unidirectional 2D head moves): verifies all 13 local WF conditions, exact $K(\sigma)^T = K(\sigma)$ and $K(\sigma)^T K(\sigma) = I$ for every $\sigma \in \tilde{\Sigma}$, **full 100%-of-`Q' × Γ` `uni-QTM` local WF** via explicit enumeration of all states/sinks/symbols, zero sink/$\omega_{\mathrm{dead}}$ amplitude, and exact $\rho'(73t) = \rho(t)$ and accept/reject probabilities on $w \in \{\epsilon, a, ab, aba\}$.
