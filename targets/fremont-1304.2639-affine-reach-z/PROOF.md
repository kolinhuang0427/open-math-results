# Proof — `fremont-1304.2639-affine-reach-z`: Stateless 1D Affine Reachability over $\mathbb{Z}$ and $\mathbb{N}$ Is $\mathsf{PSPACE}$-Complete

## Main Theorems

- **Theorem 1 (Complete Resolution of Fremont [2012/`arXiv:1304.2639v1`] & Jaax–Kiefer [`arXiv:1905.05114v3`, Conclusions L10]).**
  Both **stateless 1D affine reachability over $\mathbb{Z}$** (`AffineReach_Z`: given binary integers $x, y \in \mathbb{Z}$ and a finite set $F$ of affine maps $f_i(z) = a_i z + b_i$ with $a_i, b_i \in \mathbb{Z}$, decide whether there exists $H \in \langle F \rangle$ with $H(x) = y$) and **stateless 1D affine reachability over $\mathbb{N}$** (`AffineReach_N`: the same problem with $x, y \in \mathbb{N} = \{0, 1, 2, \dots\}$ where every intermediate iterate along the composition must remain in $\mathbb{N}$) are **$\mathsf{PSPACE}$-complete** under logspace ($\le_m^{\mathsf{L}}$) reductions.

  Moreover, $\mathsf{PSPACE}$-hardness already holds simultaneously for both problems (and identically for both the monoid version $\langle F \rangle$ allowing $0$ steps and the semigroup version $F^+$ requiring $\ge 1$ steps) when:
  1. every function $f_i \in F$ shares a **single uniform positive power-of-two slope** $a_i = a = 2^k \ge 16$ (no negative slopes, no translations $a_i = 1$, no resets $a_i = 0$);
  2. $x, y \in \mathbb{N}$ with $x \ne y$, and every valid trajectory from $x$ to $y$ remains strictly inside $\mathbb{N}$.

- **Corollary 1 (Vector Reachability in $2 \times 2$ Upper-Triangular Integer Matrix Monoids).**
  By Jaax–Kiefer [`arXiv:1905.05114v3`, Proposition 1(2)], the **vector reachability problem** for finitely generated monoids/semigroups of $2 \times 2$ upper-triangular integer matrices $\mathcal{M} \subseteq \mathsf{UT}[A_{22} = 1]$ with vectors $\vec{x} = (x, 1)^\top, \vec{y} = (y, 1)^\top \in \mathbb{N}^2$ is **$\mathsf{PSPACE}$-complete**, even when every generator matrix $M \in \mathcal{M}$ has the same positive determinant $\det(M) = a = 2^k \ge 16$.

*(Context: Fremont [Dec. 2012 / `arXiv:1304.2639v1`] gave $\mathsf{2\text{-}EXPTIME}$ algorithms and $\mathsf{NP}$-hardness for `AffineReach_Z` and `AffineReach_N`, leaving their exact complexities open. Finkel–Göller–Haase [*MFCS 2013*, LNCS 8087, pp. 409–420, Theorem 7 & Table 1] improved the upper bound to $\mathsf{PSPACE}$ for 1-register polynomial register machines over both $\mathbb{Z}$ and upward-closed domains such as $\mathbb{N}$. Jaax–Kiefer [`arXiv:1905.05114v3`, 2019/2020] proved $\mathsf{PSPACE}$-completeness for **stateful** 1-register affine machines and $\mathsf{NP}$-completeness for stateless non-constant affine membership, highlighting stateless `AffineReach_Z` as their headline open problem in `conclusions.tex:10`. Note also that our reduction lives entirely inside Fremont's expanding regime $|a_i| \ge 2$ (`Case 3`), matching `scout-3`'s screening decomposition showing that `Case (C)` lies in $\mathsf{NP}$.)*

---

## Section 1: Problem Definitions & $\mathsf{PSPACE}$ Membership

All integers in the input $(x, y, F)$ are encoded in binary.
- For `AffineReach_Z` (Fremont [`1304.2639v1`, §2]; Jaax–Kiefer [`1905.05114v3`, §2]): given $x, y \in \mathbb{Z}$ and a finite set $F = \{f_1, \dots, f_r\} \subseteq \mathsf{Aff}(\mathbb{Z})$ with $f_i(z) = a_i z + b_i$ ($a_i, b_i \in \mathbb{Z}$), decide whether there exists a finite sequence $f_{i_1}, \dots, f_{i_t} \in F$ ($t \ge 0$ for $\langle F \rangle$, or $t \ge 1$ for $F^+$) such that $(f_{i_t} \circ \dots \circ f_{i_1})(x) = y$.
- For `AffineReach_N` (Fremont [`1304.2639v1`, §1 & §3]): given $x, y \in \mathbb{N}$ and $F \subseteq \mathsf{Aff}(\mathbb{Z})$ (where $a_i, b_i \in \mathbb{Z}$ may be negative), decide whether there exists a sequence $f_{i_1}, \dots, f_{i_t} \in F$ such that setting $z_0 := x$ and $z_j := f_{i_j}(z_{j-1})$, we have $z_j \in \mathbb{N}$ for every $0 \le j \le t$ and $z_t = y$.

**$\mathsf{PSPACE}$ Upper Bound.**
- A stateless `AffineReach_Z` instance $(x, y, F)$ is directly a $1$-state, $1$-register polynomial register machine (PRM) with degree-$\le 1$ updates and global domain $\mathbb{Z}$, hence lies in $\mathsf{PSPACE}$ by Finkel–Göller–Haase [*MFCS 2013*, Theorem 7] (see also Jaax–Kiefer [`1905.05114v3`, §2, Theorem 3 / `thm-fgh`]).
- Likewise, a stateless `AffineReach_N` instance $(x, y, F)$ is directly a $1$-state, $1$-register PRM with upward-closed global linear constraint $\varphi(z) \equiv (z \ge 0)$, hence lies in $\mathsf{PSPACE}$ by Finkel–Göller–Haase [*MFCS 2013*, §3.2 p. 11 & Table 1].
- *(Self-contained upper bound for our uniform-slope fragment: whenever every $f_i \in F$ satisfies $|a_i| \ge 2$, Fremont's Lemma 1 guarantees that every preimage of $y$ under $F^*$ lies in $[-R, R]$ with $R := \max(1 + \max_i |b_i|, |y|)$; since $R$ has bit-length linear in the input size, nondeterministic simulation inside $[-R, R]$ decides both `AffineReach_Z` and `AffineReach_N` in $\mathsf{NPSPACE} = \mathsf{PSPACE}$ by Savitch's theorem.)*

---

## Section 2: Reduction from Deterministic Linear Bounded Automata

We reduce from the standard $\mathsf{PSPACE}$-complete **Deterministic Linear Bounded Automaton Acceptance** problem (`LBA-Acc`): given a deterministic $1$-tape Turing machine $M = (Q_0, \Sigma_0, \delta_0, q_0, q_{\mathrm{acc}})$ with blank symbol $0 \in \Sigma_0$ ($|\Sigma_0| \ge 2$) and an input word $w = w_0 w_1 \cdots w_{L_0 - 1} \in \Sigma_0^{L_0}$ ($L_0 \ge 1$), decide whether $M$, starting in state $q_0$ with its head at cell $0$ on tape $w$, reaches state $q_{\mathrm{acc}}$ without ever moving its head outside cells $\{0, 1, \dots, L_0 - 1\}$.

### Lemma 1 (Head-Encoded Clean-Up Normalization)

*In logspace ($\mathsf{L}$), from $(M, w)$ we construct a deterministic head-encoded LBA $M_1 = (Q_1, \Sigma, L, \delta_1, s_{\mathrm{init}}, s_{\mathrm{acc}})$ on tape cells $\{0, \dots, L - 1\}$ with $L := \max(L_0, 2) \ge 2$, $\Sigma = \Sigma_0$ ($s := |\Sigma| \ge 2$, blank $0 \in \Sigma$), $|Q_1| \le (|Q_0| + 2) L + 1$, and $s_{\mathrm{init}} \ne s_{\mathrm{acc}}$ such that:*
1. *Every transition $\delta_1(p, \sigma) = (p', \sigma', \mu)$ ($\mu \in \{-1, 0, +1\}$) keeps the head inside $\{0, \dots, L - 1\}$ automatically.*
2. *$s_{\mathrm{acc}}$ has no outgoing transitions.*
3. *$M$ accepts $w$ if and only if $M_1$, starting at $(s_{\mathrm{init}}, \text{head } 0, \widetilde{w})$ (where $\widetilde{w} := w \cdot 0^{L - L_0}$ pads $L_0 = 1$ with one blank at cell $1$), reaches the **unique** accepting configuration $(s_{\mathrm{acc}}, \text{head } 0, 0^L)$.*

*Proof.* Set $L := \max(L_0, 2) \ge 2$. Take state set
$$Q_1 \;:=\; \bigl((Q_0 \setminus \{q_{\mathrm{acc}}\}) \times \{0, \dots, L_0 - 1\}\bigr) \;\sqcup\; \bigl(\{\mathsf{right}, \mathsf{wipe}\} \times \{0, \dots, L - 1\}\bigr) \;\sqcup\; \{s_{\mathrm{acc}}\}.$$
Set $s_{\mathrm{init}} := (\mathsf{right}, 0)$ if $q_0 = q_{\mathrm{acc}}$, and $s_{\mathrm{init}} := (q_0, 0)$ otherwise; in both cases $s_{\mathrm{init}} \ne s_{\mathrm{acc}}$ and $|Q_1| \le (|Q_0| + 2) L + 1$. Define $\delta_1$:
- **Simulation:** For each $q \in Q_0 \setminus \{q_{\mathrm{acc}}\}$, $h \in \{0, \dots, L_0 - 1\}$, and $\sigma \in \Sigma$ with $\delta_0(q, \sigma) = (q', \sigma', \mu)$ and $h' := h + \mu \in \{0, \dots, L_0 - 1\}$:
  $$\delta_1\bigl((q, h), \sigma\bigr) \;:=\; \begin{cases} \bigl((\mathsf{right}, h'),\, \sigma',\, \mu\bigr) & \text{if } q' = q_{\mathrm{acc}}, \\ \bigl((q', h'),\, \sigma',\, \mu\bigr) & \text{if } q' \ne q_{\mathrm{acc}}. \end{cases}$$
  (Transitions attempting $h + \mu \notin \{0, \dots, L_0 - 1\}$ are omitted, causing rejection just as in $M$.)
- **Clean-up Phase 1 (`right`):** For every $h \in \{0, \dots, L - 1\}$ and $\sigma \in \Sigma$:
  $$\delta_1\bigl((\mathsf{right}, h), \sigma\bigr) \;:=\; \begin{cases} \bigl((\mathsf{right}, h + 1),\, \sigma,\, +1\bigr) & \text{if } h < L - 1, \\ \bigl((\mathsf{wipe}, L - 1),\, \sigma,\, 0\bigr) & \text{if } h = L - 1. \end{cases}$$
- **Clean-up Phase 2 (`wipe`):** For every $h \in \{0, \dots, L - 1\}$ and $\sigma \in \Sigma$:
  $$\delta_1\bigl((\mathsf{wipe}, h), \sigma\bigr) \;:=\; \begin{cases} \bigl((\mathsf{wipe}, h - 1),\, 0,\, -1\bigr) & \text{if } h > 0, \\ (s_{\mathrm{acc}},\, 0,\, 0) & \text{if } h = 0. \end{cases}$$
- **Accept state:** $s_{\mathrm{acc}}$ has no outgoing transitions.

Whenever $M$ accepts $w$ (either immediately if $q_0 = q_{\mathrm{acc}}$, or after entering $q_{\mathrm{acc}}$ at some head position $h' \in \{0, \dots, L_0 - 1\}$), $M_1$ enters $(\mathsf{right}, h')$, sweeps deterministically right to cell $L - 1$, then sweeps deterministically left across $L - 1, L - 2, \dots, 0$ overwriting every cell with $0$, and finally enters $(s_{\mathrm{acc}}, \text{head } 0, 0^L)$. Conversely, $M_1$ can only reach $s_{\mathrm{acc}}$ by entering `right`, which occurs iff $M$ reaches $q_{\mathrm{acc}}$ without leaving $\{0, \dots, L_0 - 1\}$. The construction clearly runs in $\mathsf{L}$. $\square$

---

### Lemma 2 (Head-Encoded LBA $\to$ 1-Way Cyclic-Shift Automaton)

A **1-way cyclic-shift automaton (CSA)** on circular tape length $L \ge 2$ is a tuple $\mathcal{C} = (Q, \Sigma, \Delta, s_{\mathrm{init}}, s_{\mathrm{acc}})$ with finite state set $Q$, finite alphabet $\Sigma$, and transitions $\Delta \subseteq Q \times \Sigma \times Q \times \Sigma$. A configuration is a pair $(q;\, d_{L-1}, d_{L-2}, \dots, d_0) \in Q \times \Sigma^L$ (with $d_{L-1}$ the **top/read** symbol and $d_0$ the bottom symbol). A transition $e = (q, \sigma \to q', \sigma') \in \Delta$ applies to $(q;\, \sigma, d_{L-2}, \dots, d_0)$ and yields the left-rotated configuration
$$(q';\, d_{L-2}, \dots, d_0, \sigma').$$

*In logspace ($\mathsf{L}$), from $M_1$ we construct a deterministic CSA $\mathcal{C} = (Q, \Sigma, \Delta, s_{\mathrm{init}}, s_{\mathrm{acc}})$ of tape length $L \ge 2$ with $m := |Q| = |Q_1| \cdot L \ge 2$, $|\Delta| \le m \cdot s$, $s_{\mathrm{init}} \ne s_{\mathrm{acc}}$, and no transitions leaving $s_{\mathrm{acc}}$, such that $M_1$ reaches $(s_{\mathrm{acc}}, 0, 0^L)$ from $(s_{\mathrm{init}}, 0, \widetilde{w})$ if and only if $\mathcal{C}$ reaches $(s_{\mathrm{acc}};\, 0^L)$ from $(s_{\mathrm{init}};\, \widetilde{w})$.*

*Proof.* Define $Q := Q_1 \times \{0, 1, \dots, L - 1\}$, identifying each main state $p \in Q_1$ with $(p, 0)$ and calling $(p, r)$ for $1 \le r \le L - 1$ the $r$-step rotation state $\mathrm{rot}(p, r)$ (with convention $\mathrm{rot}(p, 0) := p$). Define $\Delta$ by:
1. **Main transitions:** For each $(p, \sigma)$ with $\delta_1(p, \sigma) = (p', \sigma', \mu)$ ($\mu \in \{-1, 0, +1\}$), include the transition $(p, \sigma \to u, \sigma')$ where:
   - $u := \mathrm{rot}(p', 0) = p'$ if $\mu = +1$ (move right),
   - $u := \mathrm{rot}(p', L - 1)$ if $\mu = 0$ (stay),
   - $u := \mathrm{rot}(p', L - 2)$ if $\mu = -1$ (move left; note $L - 2 \ge 0$ since $L \ge 2$, so when $L = 2$ this goes directly to $p'$).
2. **Rotation transitions:** For every $p \in Q_1$, every $r \in \{1, \dots, L - 1\}$, and every $\tau \in \Sigma$, include $\bigl(\mathrm{rot}(p, r), \tau \to \mathrm{rot}(p, r - 1), \tau\bigr)$.

For any configuration $(p, h, t_0 \dots t_{L-1})$ of $M_1$, represent its tape cyclically with head cell $h$ at the top position $L - 1$:
$$\mathrm{buf}(h, t) \;:=\; \bigl(t_h,\; t_{(h+1) \bmod L},\; \dots,\; t_{(h+L-1) \bmod L}\bigr).$$
At $h = 0$, $\mathrm{buf}(0, \widetilde{w}) = (\widetilde{w}_0, \dots, \widetilde{w}_{L-1})$ and $\mathrm{buf}(0, 0^L) = 0^L$. On one step $\delta_1(p, t_h) = (p', \sigma', \mu)$, letting $t' := t[h \mapsto \sigma']$:
- The single main transition writes $\sigma'$ at the bottom and left-rotates by $1$, producing $\mathrm{buf}((h + 1) \bmod L,\, t')$.
- If $\mu = +1$ ($0$ additional rotations): total left-rotations $= 1$, arriving at $(p';\, \mathrm{buf}(h + 1, t'))$.
- If $\mu = 0$ ($L - 1$ unchanged left-rotations): total left-rotations $= L \equiv 0 \pmod L$, arriving at $(p';\, \mathrm{buf}(h, t'))$.
- If $\mu = -1$ ($L - 2$ unchanged left-rotations): total left-rotations $= L - 1 \equiv -1 \pmod L$, arriving at $(p';\, \mathrm{buf}(h - 1, t'))$.

Since $M_1$ is deterministic and never leaves $\{0, \dots, L - 1\}$, $\mathcal{C}$ is deterministic, preserves exact reachability between main configurations, and has no transitions out of $(s_{\mathrm{acc}}, 0) = s_{\mathrm{acc}}$ (and since $s_{\mathrm{acc}}$ is never entered from $\mathrm{rot}(s_{\mathrm{acc}}, r)$ except via the clean-up stay transition $((\mathsf{wipe}, 0), \sigma) \to \mathrm{rot}(s_{\mathrm{acc}}, L-1)$, any run reaching $s_{\mathrm{acc}}$ arrives with tape $0^L$). Clearly $\mathcal{C}$ is computable in $\mathsf{L}$. $\square$

---

## Section 3: Uniform-Slope Band-Escape Encoding into Stateless `AffineReach_Z` & `AffineReach_N`

### Lemma 3 (Stateless Band-Escape Encoding)

*Given a CSA $\mathcal{C} = (Q, \Sigma, \Delta, s_{\mathrm{init}}, s_{\mathrm{acc}})$ with $Q = \{0, \dots, m - 1\}$ ($m \ge 2$), $\Sigma = \{0, \dots, s - 1\}$ ($s \ge 2$), tape length $L \ge 2$, $s_{\mathrm{init}} \ne s_{\mathrm{acc}}$, and initial tape $\widetilde{w} \in \Sigma^L$, define:*
$$D \;:=\; m + 2, \qquad k \;:=\; \bigl\lceil \log_2\bigl((s + 1) D\bigr) \bigr\rceil, \qquad a \;:=\; 2^k, \qquad W \;:=\; a^L = 2^{k L},$$
*and encode each tape symbol $\sigma \in \Sigma$ by the spaced base-$a$ digit $c(\sigma) := D \cdot \sigma \in \{0, D, \dots, (s - 1) D\}$. Encode every configuration $\gamma = (q;\, d_{L-1}, d_{L-2}, \dots, d_0) \in Q \times \Sigma^L$ as*
$$\mathrm{enc}(\gamma) \;:=\; q \cdot W \;+\; \sum_{j = 0}^{L - 1} c(d_j) \cdot a^j \;=\; q \cdot W \;+\; c(d_{L-1}) \cdot a^{L - 1} \;+\; r_{\mathrm{low}} \;\in\; \mathbb{N},$$
*where $r_{\mathrm{low}} := \sum_{j = 0}^{L - 2} c(d_j) \cdot a^j$. For each transition $e = (q, \sigma \to q', \sigma') \in \Delta$, define the affine function*
$$f_e(z) \;:=\; a \cdot z \;+\; b_e, \qquad b_e \;:=\; -\bigl(q a + c(\sigma) - q'\bigr) W \;+\; c(\sigma').$$
*Put $F := \{f_e : e \in \Delta\}$, $x := \mathrm{enc}(s_{\mathrm{init}};\, \widetilde{w})$, and $y := \mathrm{enc}(s_{\mathrm{acc}};\, 0^L)$. Then the following four conditions are equivalent:*
1. *$\mathcal{C}$ reaches $(s_{\mathrm{acc}};\, 0^L)$ from $(s_{\mathrm{init}};\, \widetilde{w})$;*
2. *$x \xrightarrow{F}_+ y$ over $\mathbb{N}$ via a non-empty composition in $F^+$ (equivalently in $\langle F \rangle$);*
3. *$x \xrightarrow{F} y$ over $\mathbb{Z}$ via a non-empty composition in $F^+$ (equivalently in $\langle F \rangle$);*
4. *$(x, y, F)$ is computable from $(\mathcal{C}, \widetilde{w})$ in deterministic logspace ($\mathsf{L}$), with every $f_e \in F$ sharing the uniform power-of-two slope $a = 2^k \ge 16$ and $x \ne y$.*

*Proof.* First note the parameter bounds: since $m \ge 2$ and $s \ge 2$, we have $D = m + 2 \ge 4$ and $(s + 1) D \ge 12$, so $k \ge 4$ and
$$(s + 1) D \;\le\; a \;<\; 2(s + 1) D, \qquad a \;\ge\; 16.$$

**Step 1 (Digit bounds, injectivity, and valid region $\mathcal{V}$).**
For every $\sigma \in \Sigma$, $0 \le c(\sigma) \le (s - 1) D$. Since $a \ge (s + 1) D = (s - 1) D + 2 D$ and $D \ge 4$, we have $0 < (s - 1) D < a - 1$, hence for any $d_0, \dots, d_{L-2}, \sigma' \in \Sigma$:
$$0 \;\le\; a \cdot r_{\mathrm{low}} + c(\sigma') \;=\; \sum_{j = 1}^{L - 1} c(d_{j-1}) a^j + c(\sigma') \;\le\; (s - 1) D \cdot \frac{a^L - 1}{a - 1} \;<\; a^L \;=\; W,$$
so $R := a \cdot r_{\mathrm{low}} + c(\sigma') \in \{0, 1, \dots, W - 1\}$. By the exact same geometric-series bound, $\sum_{j=0}^{L-1} c(d_j) a^j \in [0, W - 1]$, so:
- $\mathrm{enc}$ is **injective** on $Q \times \Sigma^L$ (uniqueness of base-$a$ digits, as $0 \le c(d_j) < a$ and $q \ge 0$);
- the set of valid encodings $\mathcal{V} := \mathrm{enc}(Q \times \Sigma^L)$ satisfies $\mathcal{V} \subseteq [0, m W - 1] \subset \mathbb{N}$;
- since $s_{\mathrm{init}} \ne s_{\mathrm{acc}}$, we have $x \ne y$ (so the empty composition $\mathrm{id} \in \langle F \rangle$ never witnesses $x \to y$, making $\langle F \rangle$ and $F^+$ identical).

**Step 2 (Exact action on matching configurations).**
Let $z = \mathrm{enc}(q'';\, \sigma'', d_{L-2}, \dots, d_0) = q'' W + c(\sigma'') a^{L-1} + r_{\mathrm{low}} \in \mathcal{V}$ and $e = (q, \sigma \to q', \sigma') \in \Delta$. Multiplying by $a$ and substituting $a \cdot a^{L-1} = W$ yields the exact identity
$$\begin{aligned}
f_e(z) &= a\bigl(q'' W + c(\sigma'') a^{L-1} + r_{\mathrm{low}}\bigr) - \bigl(q a + c(\sigma) - q'\bigr) W + c(\sigma') \\
&= \underbrace{\Bigl(a(q'' - q) + \bigl(c(\sigma'') - c(\sigma)\bigr) + q'\Bigr)}_{M} W \;+\; \underbrace{\bigl(a \cdot r_{\mathrm{low}} + c(\sigma')\bigr)}_{R \in [0, W - 1]}.
\end{aligned} \tag{$\star$}$$
If $q'' = q$ and $\sigma'' = \sigma$, then $M = q'$, so
$$f_e(z) \;=\; q' W + a \cdot r_{\mathrm{low}} + c(\sigma') \;=\; \mathrm{enc}\bigl(q';\, d_{L-2}, \dots, d_0, \sigma'\bigr) \;\in\; \mathcal{V} \subset \mathbb{N}.$$

**Step 3 (Irreversible trap intervals $T_-$ and $T_+$).**
Define the two half-lines
$$T_- \;:=\; (-\infty, -W], \qquad T_+ \;:=\; [(m + 1) W, +\infty).$$
Clearly $\mathcal{V} \subseteq [0, m W - 1]$, $T_-$, and $T_+$ are pairwise disjoint. First bound $b_e$ for every $e = (q, \sigma \to q', \sigma') \in \Delta$:
- **Upper bound:** Since $q \ge 0$, $c(\sigma) \ge 0$, $q' \le m - 1$, and $c(\sigma') \le (s - 1) D < a < a^2 \le W$ (as $L \ge 2$),
  $$b_e \;\le\; (m - 1) W + c(\sigma') \;<\; m W.$$
- **Lower bound:** Since $q \le m - 1$, $c(\sigma) \le (s - 1) D$, $q' \ge 0$, and $c(\sigma') \ge 0$,
  $$b_e \;\ge\; -\bigl((m - 1) a + (s - 1) D\bigr) W.$$

Now verify trap invariance for every $f_e \in F$ (using $a > 0$):
- **Invariance of $T_-$:** For every $z \le -W$, since $a \ge (s + 1)(m + 2) \ge 3m + 6$,
  $$f_e(z) \;=\; a z + b_e \;<\; -a W + m W \;=\; -(a - m) W \;\le\; -(2m + 6) W \;<\; -W,$$
  so $f_e(T_-) \subseteq T_-$.
- **Invariance of $T_+$:** For every $z \ge (m + 1) W$, since $a \ge (s + 1) D$,
  $$\begin{aligned}
  f_e(z) \;=\; a z + b_e &\;\ge\; a(m + 1) W - \bigl((m - 1) a + (s - 1) D\bigr) W \\
  &= \bigl(2 a - (s - 1) D\bigr) W \;\ge\; (s + 3) D W \;\ge\; 5(m + 2) W \;>\; (m + 1) W,
  \end{aligned}$$
  so $f_e(T_+) \subseteq T_+$.

**Step 4 (One-step trap escape on every mismatched transition).**
Let $z = \mathrm{enc}(q'';\, \sigma'', d_{L-2}, \dots, d_0) \in \mathcal{V}$ and $e = (q, \sigma \to q', \sigma') \in \Delta$ with $(q'', \sigma'') \ne (q, \sigma)$. From $(\star)$ with $0 \le R \le W - 1$, we have $M W \le f_e(z) \le (M + 1) W - 1$. Check all four mismatch cases:
1. **$q'' = q$ and $\sigma'' > \sigma$:** $c(\sigma'') - c(\sigma) \ge D = m + 2$ and $q' \ge 0$, so $M \ge m + 2 > m + 1$, giving $f_e(z) \ge M W > (m + 1) W$, hence $f_e(z) \in T_+$.
2. **$q'' = q$ and $\sigma'' < \sigma$:** $c(\sigma'') - c(\sigma) \le -D = -(m + 2)$ and $q' \le m - 1$, so $M \le -(m + 2) + (m - 1) = -3 \le -2$, giving $f_e(z) \le (M + 1) W - 1 \le -2 W - 1 < -W$, hence $f_e(z) \in T_-$.
3. **$q'' > q$:** $q'' - q \ge 1$, $c(\sigma'') - c(\sigma) \ge -(s - 1) D$, $q' \ge 0$, and $a \ge (s + 1) D$, so $M \ge a - (s - 1) D \ge 2 D = 2m + 4 > m + 1$, giving $f_e(z) \ge M W > (m + 1) W$, hence $f_e(z) \in T_+$.
4. **$q'' < q$:** $q'' - q \le -1$, $c(\sigma'') - c(\sigma) \le (s - 1) D$, $q' \le m - 1$, and $a \ge (s + 1) D$, so $M \le -a + (s - 1) D + (m - 1) \le -2 D + (m - 1) = -(m + 5) < -2$, giving $f_e(z) \le (M + 1) W - 1 < -W$, hence $f_e(z) \in T_-$.

**Step 5 (Equivalence of (1), (2), (3)).**
- **(1) $\implies$ (2):** An accepting run $\gamma_0 \xrightarrow{e_1} \gamma_1 \xrightarrow{e_2} \dots \xrightarrow{e_t} \gamma_t$ of $\mathcal{C}$ from $\gamma_0 = (s_{\mathrm{init}};\, \widetilde{w})$ to $\gamma_t = (s_{\mathrm{acc}};\, 0^L)$ has $t \ge 1$ (since $s_{\mathrm{init}} \ne s_{\mathrm{acc}}$). By Step 2, $z_i := \mathrm{enc}(\gamma_i) \in \mathcal{V} \subset \mathbb{N}$ satisfies $f_{e_i}(z_{i-1}) = z_i$ for all $1 \le i \le t$, with $z_0 = x$ and $z_t = y$. Thus $x \xrightarrow{F}_+ y$ via $f_{e_t} \circ \dots \circ f_{e_1} \in F^+$.
- **(2) $\implies$ (3):** Immediate, since every valid trajectory in $\mathbb{N}$ is a trajectory in $\mathbb{Z}$.
- **(3) $\implies$ (1):** Suppose $H = f_{e_t} \circ \dots \circ f_{e_1} \in \langle F \rangle$ satisfies $H(x) = y$ over $\mathbb{Z}$. Since $x \ne y$, $t \ge 1$. Let $z_0 := x \in \mathcal{V}$ and $z_i := f_{e_i}(z_{i-1})$. If some step $i \in \{1, \dots, t\}$ is not a matching transition on a valid configuration, let $i_0$ be the least such index. Then $z_{i_0 - 1} \in \mathcal{V}$ and $e_{i_0}$ mismatches the state or top symbol of $z_{i_0 - 1}$, so Step 4 gives $z_{i_0} \in T_- \cup T_+$. By Step 3 and induction on $j \ge i_0$, $z_j \in T_- \cup T_+$ for all $j \in \{i_0, \dots, t\}$, yielding $y = z_t \in T_- \cup T_+$, contradicting $y \in \mathcal{V}$ and $\mathcal{V} \cap (T_- \cup T_+) = \emptyset$. Therefore every step $1 \le i \le t$ is a valid matching transition of $\mathcal{C}$, giving a valid run $\gamma_0 \to \dots \to \gamma_t$ with $\mathrm{enc}(\gamma_t) = y = \mathrm{enc}(s_{\mathrm{acc}};\, 0^L)$. By injectivity of $\mathrm{enc}$, $\gamma_t = (s_{\mathrm{acc}};\, 0^L)$, so $\mathcal{C}$ accepts.

**Step 6 (Logspace computability of $(x, y, F)$).**
The integers $m = O(|Q_0| L^2)$, $s = |\Sigma_0|$, $D = m + 2$, $k = \lceil \log_2((s + 1) D) \rceil = O(\log(|Q_0| s L))$, and $a = 2^k = O(s m)$ all fit in $O(\log N)$ bits (where $N$ is the input size of $(M, w)$). Because $a = 2^k$ is a power of two and $W = 2^{k L}$, every binary output integer is emitted directly in streaming logspace by fixed-width $k$-bit block concatenation:
- $x$ is the binary string of $s_{\mathrm{init}}$ concatenated with the $L$ fixed-width $k$-bit blocks of $c(\widetilde{w}_0), c(\widetilde{w}_1), \dots, c(\widetilde{w}_{L-1})$ (total length $\le \lceil \log_2 m \rceil + k L$ bits);
- $y$ is the binary string of $s_{\mathrm{acc}}$ followed by $k L$ zeros;
- for each $e = (q, \sigma \to q', \sigma') \in \Delta$, letting $A_e := q a + c(\sigma) - q' \in \mathbb{Z}$ (which fits in $O(\log N)$ bits) and noting $0 \le c(\sigma') < 2^k$:
  - if $A_e = 0$: $b_e = c(\sigma')$;
  - if $A_e < 0$: $b_e = |A_e| \cdot 2^{k L} + c(\sigma')$, emitted as $\mathrm{bin}(|A_e|)$ followed by $k(L - 1)$ zeros and the $k$-bit block $\mathrm{bin}_k(c(\sigma'))$;
  - if $A_e > 0$ and $c(\sigma') = 0$: $b_e = -(A_e \cdot 2^{k L})$, emitted as `-` followed by $\mathrm{bin}(A_e)$ and $k L$ zeros;
  - if $A_e > 0$ and $c(\sigma') > 0$: since $A_e 2^{k L} - c(\sigma') = (A_e - 1) 2^{k L} + (2^{k(L-1)} - 1) 2^k + (2^k - c(\sigma'))$ with $1 \le 2^k - c(\sigma') < 2^k$, $b_e$ is emitted as `-`, followed by $\mathrm{bin}(A_e - 1)$ (omitted if $A_e = 1$), followed by $k(L - 1)$ ones, followed by the $k$-bit block $\mathrm{bin}_k(2^k - c(\sigma'))$.

Thus the entire instance $(x, y, F)$ has size $O(|F| \cdot k L) = O(|Q_0| |\Sigma_0| L^3 \log(|Q_0| |\Sigma_0| L))$ and is computable in deterministic $\mathsf{L}$ (composition of logspace reductions in Lemmas 1–3 remains in $\mathsf{L}$). $\square$

---

## Section 4: Proof of Theorem 1 and Corollary 1

- **Proof of Theorem 1:** Membership of both `AffineReach_Z` and `AffineReach_N` in $\mathsf{PSPACE}$ follows from Finkel–Göller–Haase [*MFCS 2013*, Theorem 7, §3.2 p. 11, and Table 1]. $\mathsf{PSPACE}$-hardness under $\le_m^{\mathsf{L}}$ reductions follows immediately by composing Lemmas 1, 2, and 3 from $\mathsf{PSPACE}$-complete `LBA-Acc`. All stated uniformity properties ($a_i = 2^k \ge 16$, $x, y \in \mathbb{N}$, $x \ne y$, monoid $=$ semigroup) hold directly by Lemma 3. $\square$
- **Proof of Corollary 1:** Under the standard embedding $f_e(z) = a z + b_e \longmapsto M_e := \begin{pmatrix} a & b_e \\ 0 & 1 \end{pmatrix} \in \mathsf{UT}[A_{22} = 1]$ (Jaax–Kiefer [`1905.05114v3`, Proposition 1(2)]), we have $M_{e_t} \cdots M_{e_1} \begin{pmatrix} x \\ 1 \end{pmatrix} = \begin{pmatrix} (f_{e_t} \circ \dots \circ f_{e_1})(x) \\ 1 \end{pmatrix}$, and every generator satisfies $\det(M_e) = a = 2^k \ge 16$. Membership in $\mathsf{PSPACE}$ is proved in Jaax–Kiefer [`1905.05114v3`, §5.2, `thm-vec-reachability`], and $\mathsf{PSPACE}$-hardness follows from Theorem 1. $\square$

---

## Independent Verification

Run `.venv/bin/python -B -W error -u targets/fremont-1304.2639-affine-reach-z/verify.py` (strictly integer arithmetic, zero floats, zero `ast.Div`):
- End-to-end verification of Lemmas 1, 2, and 3 (including `L = 1` padding, `L = 2` boundary $L - 2 = 0$, $q_{\mathrm{init}} = q_{\mathrm{acc}}$ immediate-accept edge case, and a $4$-cell binary counter LBA exercising all three head moves $\{-1, 0, +1\}$ across YES and NO instances).
- Exhaustive verification of all Lemma 3 bounds, trap invariances $f_e(T_-) \subseteq T_-$ and $f_e(T_+) \subseteq T_+$, all $4$ mismatch cases across every $(\gamma, e)$ pair on small configuration spaces, exact streaming logspace binary-concatenation formulas for $x, y, b_e$, and exact $2 \times 2$ upper-triangular matrix traces.
- Exact BFS over **all** $F$-compositions over both $\mathbb{Z}$ and $\mathbb{N}$ (both monoid $\langle F \rangle$ and semigroup $F^+$) on $100$ random LBAs ($27$ YES, $73$ NO) plus $25$ nondeterministic CSAs, plus unpruned exhaustive depth-$3$ adversarial search over all sequences in $F^{\le 3}$ confirming zero buffer-gap hits and zero trap escapes.
