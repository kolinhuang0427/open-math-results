# Exact Characterization, `P`-Completeness, and `2QCFA` Comparison for Two-Way Optical Interference Automata

**Target:** M. V. Panduranga Rao, *Interference Automata*, `arXiv:cs/0701128v1` (22 Jan 2007; *AWOCA 2005*, pp. 249–261), §5 (`L1095–1118`) and §6 Open Problems 1–4 (`L1119–1140`).

---

## 1. Model Definition (from `inter.tex` §2–§3)

Fix an input word $w = w_1 \cdots w_n \in \Sigma^*$ placed between end-markers $\text{\textcent}$ (cell $0$) and $\$$ (cell $n+1$). A Two-Way Optical Interference Automaton (2OIA) $M = (Q, \Sigma, Q_{\mathrm{acc}}, Q_{\mathrm{rej}}, q_0, \Sigma_I, \delta)$ with non-transient toggle bound $k_0 \in \mathbb{N}$ ($k_0 = 2$ in all machines of Rao [2007]), source spacing $d > 0$, wavelength $\lambda > 0$, and finite phase set $\Phi \subseteq [0, 2\pi)$ (Rao uses $\Phi = \{0, \pi\}$ and $\Sigma_I = \{\underline{0}, \underline{1}\}$) has instantaneous description $(q, i, (j, k), S)$ where:
- $q \in Q$ (finite control),
- $i \in \{0, 1, \dots, n+1\}$ (tape head position),
- $(j, k) \in \{0, \frac{1}{2}, 1, \frac{3}{2}, \dots, n+1\}^2$ (detector position on the 2D grid above the source array at $(m, 0)$, $m = 0, \dots, n+1$),
- $S \in (\Phi \cup \{\times\})^{n+2}$ (source state vector; initially all $\times$, i.e. off).

With field-of-vision half-angle $\theta = \pi/4$, the set of **visible active sources** at $(j, k)$ is
$$A(S, j, k) := \big\{\, m \in \{0, \dots, n+1\} : |m - j| \le k \text{ and } S[m] \ne \times \,\big\}.$$
(For $k = 0$, $A(S, j, 0)$ is $\{j\}$ if $j \in \mathbb{Z}$ and $S[j] \ne \times$, else $\emptyset$.) The resultant complex wave amplitude at $(j, k)$ (for $k > 0$) is
$$\psi(S, j, k) = \sum_{m \in A(S, j, k)} \frac{A_0}{r_m} \exp\!\left(i\left(S[m] + \frac{2\pi}{\lambda} r_m\right)\right), \qquad r_m := d\sqrt{(m - j)^2 + k^2},$$
with $A_0 > 0$, and the detector outputs $\underline{0}$ iff $\psi(S, j, k) = 0$ (and $\underline{1}$ otherwise). *(Note: the convention for $k = 0$ is $\underline{0}$ iff $A(S, j, 0) = \emptyset$; all machines constructed below maintain $k \ge 1/2$.)*

Each step applies $\delta(q, \Gamma[i], \sigma_I) = (q', d_h, (d_l, d_u), p)$ with $d_h \in \{-1, 0, +1\}$, $(d_l, d_u) \in \{(-1/2,0),(+1/2,0),(0,-1/2),(0,+1/2),(0,0)\}$ (grid lines spaced by $1/2$; note scaling by $2$ does not affect any result below — we track step sizes explicitly as $1/2$ per grid move, matching `inter.tex` L156/L270), and $p \in \Phi \cup \{-\}$. If $p = \phi \in \Phi$, source $i$ is toggled: $\times \mapsto \phi$, or any $\phi' \in \Phi \mapsto \times$. A maximal contiguous run of steps toggling source $m$ is *transient* if its length is even (restoring $S[m]$ to its value before the run) and *non-transient* if its length is odd. Each source $m$ may undergo at most $k_0$ non-transient toggle sequences; attempting a $(k_0 + 1)$-th crashes (rejects). A 2OIA accepts $w$ iff it reaches $q_{\mathrm{acc}} \in Q_{\mathrm{acc}}$ with detector output $\underline{0}$ (and rejects on $Q_{\mathrm{rej}}$, crash, or non-termination).

*(Remark on grid-step convention: `inter.tex` L156 defines grid lines at half-integers $0, 1/2, 1, \dots, n+1$, while L270 remarks that one unit move equals one grid line and two units can be done in finite control. In Theorem 3 below, every move is an explicit integer multiple of $1/2$ grid units, so it works verbatim under both conventions.)*

---

## 2. Theorem 1 — Exact Combinatorial Characterization (OP 1 & OP 2)

> **Theorem 1.** Suppose $\lambda = r\pi$ with $r \in \overline{\mathbb{Q}}_{>0}$, $d \in \overline{\mathbb{Q}}_{>0}$, and $\Phi \subseteq [0, 2\pi)$ is a finite phase set such that $e^{i\phi} \in \overline{\mathbb{Q}}$ for every $\phi \in \Phi$ (in particular, any finite set of rational multiples of $\pi$, including Rao's $\Phi = \{0, \pi\}$). Then for every source vector $S \in (\Phi \cup \{\times\})^{n+2}$ and every detector position $(j, k) \in \{0, \frac12, 1, \dots, n+1\}^2$, we have $\psi(S, j, k) = 0$ **if and only if** the visible active set $A = A(S, j, k)$ satisfies the **mirror-antipodal condition**:
> $$\forall m \in A:\quad 2j - m \in A \quad\text{and}\quad S[2j - m] \equiv S[m] + \pi \pmod{2\pi}. \tag{$\star$}$$
> (In particular, if $j \in \mathbb{Z}$, then $j \notin A$, i.e., $S[j] = \times$.)

**Proof.**
($\Leftarrow$) If $(\star)$ holds, partition $A$ into disjoint pairs $\{m, 2j - m\}$ (note $m \ne 2j - m$ since $S[2j-m] \equiv S[m] + \pi \not\equiv S[m] \pmod{2\pi}$). Each pair has equal distance $r_m = r_{2j-m}$ and opposite phases $e^{i S[m]} + e^{i S[2j-m]} = 0$, so their terms sum to $0$. Hence $\psi(S, j, k) = 0$.

($\Rightarrow$) For $k = 0$, $A$ has size $\le 1$, so no source cancels another and $\underline{0}$ occurs iff $A = \emptyset$, matching $(\star)$. Assume $k \ge 1/2$, and suppose $\psi(S, j, k) = 0$. For each $m \in A$, put
$$N_m := (2m - 2j)^2 + (2k)^2 \in \mathbb{Z}_{>0}.$$
Then $r_m = \frac{d}{2}\sqrt{N_m}$ and $\frac{2\pi}{\lambda} r_m = \frac{2\pi}{r\pi} \cdot \frac{d}{2}\sqrt{N_m} = \frac{d}{r}\sqrt{N_m}$. Dividing $\psi(S, j, k) = 0$ by $\frac{2 A_0}{d} > 0$ gives
$$\sum_{N \in \mathcal{N}} \left(\frac{1}{\sqrt{N}} \sum_{\substack{m \in A \\ N_m = N}} e^{i S[m]}\right) e^{\beta_N} \;=\; 0,$$
where $\mathcal{N} := \{N_m : m \in A\}$ and $\beta_N := i \frac{d}{r}\sqrt{N}$. Because $i, d, r, \sqrt{N} \in \overline{\mathbb{Q}}$ and $d/r > 0$, the numbers $\beta_N$ ($N \in \mathcal{N}$) are **pairwise distinct algebraic numbers**, and each coefficient $c_N := \frac{1}{\sqrt{N}} \sum_{m \in A,\, N_m = N} e^{i S[m]}$ is an **algebraic number** (since $e^{i\phi} \in \overline{\mathbb{Q}}$ for all $\phi \in \Phi$).

By the **Lindemann–Weierstrass theorem** (used by Rao himself in `inter.tex` §4.2), $\{e^{\beta_N} : N \in \mathcal{N}\}$ is linearly independent over $\overline{\mathbb{Q}}$. Therefore $c_N = 0$, and hence $\sum_{m \in A,\, N_m = N} e^{i S[m]} = 0$, for every $N \in \mathcal{N}$.

For any fixed $N \in \mathcal{N}$, an integer $m$ satisfies $(2m - 2j)^2 + (2k)^2 = N$ iff $(m - j)^2 = \frac{N - 4k^2}{4}$, which has at most two solutions: $m$ and $2j - m$.
- If $m = j$ (a single solution), $e^{i S[j]} = 0$ is impossible, so $j \notin A$.
- Otherwise, the set $\{m' \in A : N_{m'} = N\}$ has size $1$ or $2$. Size $1$ gives $e^{i S[m]} = 0$, impossible. Thus it has size $2$, equal to $\{m, 2j - m\}$, so $2j - m \in A$ and $e^{i S[m]} + e^{i S[2j-m]} = 0$, i.e., $e^{i(S[2j-m] - S[m])} = -1$, which means $S[2j - m] \equiv S[m] + \pi \pmod{2\pi}$.

Thus $(\star)$ holds. $\square$

### Corollary 1.1 (Effect of Additional Initial Phases — OP 2)
Under the hypotheses of Theorem 1:
1. Any phase $\phi \in \Phi$ whose antipode $\phi + \pi \pmod{2\pi}$ does **not** lie in $\Phi$ can **never** cancel with any other source. In particular, for any odd cyclic phase set $\Phi_p = \{2\pi\ell/p : 0 \le \ell < p\}$ ($p$ odd, e.g., $p = 3$), $\psi(S, j, k) = 0 \iff A(S, j, k) = \emptyset$: all phases behave identically as a single "on" state, and the detector degenerates into a binary window-emptiness oracle on $[j-k, j+k]$.
2. For any even cyclic phase set $\Phi_{2q} = \{2\pi\ell/(2q) : 0 \le \ell < 2q\}$ ($q \ge 1$), $\Phi_{2q}$ decomposes into $q$ **non-interacting** antipodal pairs $\{\frac{\ell\pi}{q}, \frac{\ell\pi}{q} + \pi\}$ ($\ell = 0, \dots, q-1$). The detector outputs $\underline{0}$ iff for each channel $\ell$ independently, the $\ell$-channel active visible sources form exact mirror-symmetric opposite-phase pairs. Thus a 2OIA with $\Phi_{2q}$ is **exactly** a combinatorial 2DFA equipped with a $k_0$-write-bounded array over $q$ independent $\{0_\ell, \pi_\ell\}$ mirror channels (plus $\times$ and any unpaired phases) and a single movable mirror-symmetry detector $(j, k)$.

*(Remark: Thus adding phases to $\{0, \pi\}$ never escapes $\mathrm{P} \cap \mathrm{DSPACE}(O(n))$, and by Theorem 3 below, $\Phi = \{0, \pi\}$ is already $\mathrm{P}$-complete.)*

---

## 3. Theorem 2 — Sharp Time & Space Upper Bounds (§5 & OP 4)

> **Theorem 2.** Let $M$ be any 2OIA (with finite state set $Q$, finite phase set $\Phi$, constant non-transient toggle bound $k_0$, and **any** deterministic detector output function $\sigma_I = D(S, j, k)$ computable in time $T_D(n)$ and space $S_D(n)$ on inputs of length $n$). Then:
> 1. Every halting computation of $M$ on an input of length $n$ executes **at most**
>    $$T(n) \le \big(k_0 (n + 2) + 1\big) \cdot \Big(|Q| (n + 2) (2n + 3)^2 \big(1 + 6(|\Phi| + 1)\big) + 1\Big) = O(n^4)$$
>    steps (counting every step, including transient toggles).
> 2. $L(M) \in \mathrm{DTIME}\big(O(n^4 \cdot T_D(n))\big) \cap \mathrm{DSPACE}\big(O(n + S_D(n))\big)$.
>
> In particular, under the algebraic hypotheses of Theorem 1 (where $T_D(n) = O(n)$ and $S_D(n) = O(\log n)$ by checking $(\star)$), we have
> $$\mathrm{2OIA}_\Phi \;\subseteq\; \mathrm{DTIME}(O(n^5)) \cap \mathrm{DSPACE}(O(n)) \;\subseteq\; \mathrm{P}.$$
> Consequently, no 2OIA recognizes any language outside $\mathrm{DTIME}(O(n^5))$ or outside $\mathrm{DSPACE}(O(n))$, including $\{x \# f(x)\}$ for any $\Omega(n)$-space-hard (or $\Omega(n^5)$-time-hard) function $f$ — sharpening Rao's §5 bound from $\Omega(n^3)$ space to $\Omega(n)$ space and $\Omega(n^5)$ time!

**Proof.**
Under Rao's transient-toggle restoration semantics (`inter.tex` §3 L228–247: any maximal contiguous run of toggles on a source $m$ of even length restores $S[m]$ to its pre-run value, and each source admits at most $k_0$ odd-length, non-transient toggle runs), track at step $t$:
- $p_t \in \{0, \dots, n+1, \bot\}$: the source toggled at step $t - 1$ ($\bot$ if none, or $t = 0$),
- $\pi_t \in \{0, 1\}$: the parity of the currently open toggle run on $p_t$ ($1$ if odd length so far, $0$ if even length so far),
- $c_t[m] \in \{0, \dots, k_0\}$: the number of completed non-transient (odd-length) toggle runs on source $m$,
- $S_{\mathrm{base}, t} \in (\Phi \cup \{\times\})^{n+2}$: the source vector with any currently open run on $p_t$ rolled back to its pre-run value.

At step $t$ (with head at $i_t$):
1. If $p_t \ne \bot$ and (either $i_t \ne p_t$ or step $t$ does not toggle $i_t$), the run on $p_t$ closes: if $\pi_t = 1$, increment $c[p_t]$ (crashing if $c[p_t] > k_0$) and commit $S_{\mathrm{base}}[p_t] := S[p_t]$; if $\pi_t = 0$, $S[p_t] = S_{\mathrm{base}}[p_t]$ already. Set $(p', \pi') := (\bot, 0)$.
2. If step $t$ toggles source $i_t$: if $p_t = i_t$, set $(p', \pi') := (i_t, 1 - \pi_t)$; otherwise set $(p', \pi') := (i_t, 1)$.

Let $C_t := \sum_{m=0}^{n+1} c_t[m] \in \{0, \dots, k_0(n+2)\}$. Between any two increments of $C_t$, both $c_t$ and $S_{\mathrm{base}, t}$ are strictly constant! Furthermore, because the tape head moves by at most $1$ cell per step ($|i_t - i_{t-1}| \le 1$), whenever $p_t \ne \bot$ we have $p_t = i_{t-1} \in \{i_t - 1, i_t, i_t + 1\}$, so the offset $\Delta_t := p_t - i_t$ takes at most $4$ values ($\{-1, 0, +1, \bot\}$). Thus the full instantaneous state $(q_t, i_t, (j_t, k_t), S_t, c_t, p_t, \pi_t)$ is uniquely determined by $(S_{\mathrm{base}, t}, c_t)$ together with the local tuple
$$\big(q_t,\, i_t,\, (j_t, k_t),\, \Delta_t,\, \pi_t,\, S_t[p_t]\big)$$
(omitting $S_t[p_t]$ when $\Delta_t = \bot$), which takes at most
$$R(n) := |Q| \cdot (n + 2) \cdot (2n + 3)^2 \cdot \big(1 + 6(|\Phi| + 1)\big) = O(n^3)$$
distinct values. Since $M$ is deterministic, if $M$ takes more than $R(n)$ steps without incrementing $C_t$, then some full state repeats and $M$ loops forever without accepting. Because $C_t$ can increment at most $k_0(n+2)$ times, every halting computation executes at most
$$B(n) := \big(k_0(n + 2) + 1\big) \cdot \big(R(n) + 1\big) = O(n^4)$$
steps.

A deterministic Turing machine simulates $M$ by maintaining $(q_t, i_t, (j_t, k_t), S_t, c_t, \Delta_t, \pi_t, S_{\mathrm{base}, t}[p_t])$ (plus a binary step counter up to $B(n) + 1$), rejecting if the counter exceeds $B(n)$ or any $c_t[m]$ exceeds $k_0$, and accepting iff $M$ reaches $Q_{\mathrm{acc}}$ with $D(S_t, j_t, k_t) = \underline{0}$. This uses $O(n + S_D(n))$ space (since $S_t$ and $c_t$ take $O(n)$ bits and the remaining fields and step counter take $O(\log n)$ bits) and $O(n^4 \cdot T_D(n))$ time. Under the algebraic hypotheses of Theorem 1, $D(S, j, k)$ tests condition $(\star)$ in $T_D(n) = O(n)$ time and $S_D(n) = O(\log n)$ space, yielding $\mathrm{2OIA}_\Phi \subseteq \mathrm{DTIME}(O(n^5)) \cap \mathrm{DSPACE}(O(n)) \subseteq \mathrm{P}$. (Notice the same $T_D(n) = O(n)$, $S_D(n) = O(\log n)$ bounds hold for a detector reporting the exact or capped count of visible active sources, addressing OP 4 for count-based detectors.) $\square$

*(Remark on Rao's formal wording at `inter.tex` L195 vs L235: if one instead read L195 literally without the L235 restoration rule — allowing an even-length run `0 → × → π` to alter a source's phase at zero non-transient cost — then any source initially toggled ON once could be flipped between `0` and `π` arbitrarily often, turning $S$ into a full $n$-bit read/write LBA tape. Theorem 2 holds under the intended L235 restoration semantics; Theorem 3 below uses **zero** transient toggles, so it holds under **both** readings.)*

---

## 4. Theorem 3 — `P`-Completeness of `2OIA` (Valid for ALL $\lambda > 0$!)

> **Theorem 3.** For **every** wavelength $\lambda > 0$, **every** source spacing $d > 0$, phase set $\Phi = \{0, \pi\}$, binary detector $\Sigma_I = \{\underline{0}, \underline{1}\}$, and non-transient toggle bound $k_0 = 2$ (with **zero** transient toggles used!), there exists a 2OIA $M_{\mathrm{CVP}}$ that decides a `P`-complete language $L_{\mathrm{CVP}}$ (under deterministic logspace reductions $\le_L$) in $O(N^2)$ steps on inputs of length $N$.
>
> Consequently, for any algebraic $\lambda = r\pi$ ($r \in \overline{\mathbb{Q}}_{>0}$), $d \in \overline{\mathbb{Q}}_{>0}$, and any finite algebraic phase set $\Phi$ containing at least one antipodal pair $\{\phi, \phi + \pi\}$, the class of languages recognized by $\mathrm{2OIA}_\Phi$ is **`P`-complete** under $\le_L$ reductions.

**Proof.**
**1. Logspace encoding of `NAND-CVP`.** Let $C$ be a Boolean circuit with $m \ge 1$ gates $g_1, \dots, g_m$ in topological order, where $g_1$ is a constant gate in $\{0, 1\}$, each $g_i$ ($2 \le i \le m$) is either a constant gate in $\{0, 1\}$ or a fan-in-2 gate $g_i = \mathrm{NAND}(g_{j_1(i)}, g_{j_2(i)})$ with $1 \le j_1(i), j_2(i) < i$, and the output is $\mathrm{val}(g_m)$. (Evaluating such circuits is standardly `P`-complete under $\le_L$.)

Define the fixed alphabet $\Sigma := \{\mathtt{v}, \mathtt{0}, \mathtt{1}, \mathtt{2}, \mathtt{3}, \mathtt{s}, \mathtt{s_0}, \mathtt{s_1}, \mathtt{|}, \mathtt{\#}\}$. For each $i \in \{1, \dots, m\}$ and $r \in \{1, \dots, m\}$, set the gate-descriptor symbol $b_{i, r}$ to:
- $\mathtt{s_0}$ or $\mathtt{s_1}$ if $r = i$ and $g_i$ is constant $0$ or $1$;
- $\mathtt{s}$ if $r = i$ and $g_i$ is a `NAND` gate;
- $\mathtt{3}$ if $r < i$ and $g_i = \mathrm{NAND}(g_r, g_r)$;
- $\mathtt{1}$ if $r < i$ and $r = j_1(i) \ne j_2(i)$;
- $\mathtt{2}$ if $r < i$ and $r = j_2(i) \ne j_1(i)$;
- $\mathtt{0}$ otherwise.

Define the block $W_i$ of length $2m$ by:
- For **odd** $i$: $W_i := \mathtt{v}\, b_{i, m}\, \mathtt{v}\, b_{i, m-1}\, \cdots\, \mathtt{v}\, b_{i, 1}$ (pairs $(\mathtt{v}, b)$ in descending order $r = m, \dots, 1$).
- For **even** $i$: $W_i := b_{i, 1}\, \mathtt{v}\, b_{i, 2}\, \mathtt{v}\, \cdots\, b_{i, m}\, \mathtt{v}$ (pairs $(b, \mathtt{v})$ in ascending order $r = 1, \dots, m$).

Let $v_{i, r}$ denote the cell holding the $\mathtt{v}$-symbol paired with $b_{i, r}$. The encoding of $C$ is
$$e(C) := W_1 \mathtt{|} W_2 \mathtt{|} \cdots \mathtt{|} W_m \mathtt{\#},$$
placed between $\text{\textcent}$ (cell $0$) and $\$$ (cell $N + 1$), where $N = m(2m + 1)$, and the target `P`-complete language (under $\le_L$ reductions) is
$$L_{\mathrm{CVP}} := \{e(C) : C \text{ is a valid circuit with } \mathrm{val}(g_m) = 1\}.$$
Notice that $W_i$ and $W_{i+1}$ are exact mirror images across every divider $\mathtt{|}_i$:
- For odd $i$, $b_{i, r}$ and $b_{i+1, r}$ both lie at distance $2r - 1$ from $\mathtt{|}_i$, and $v_{i, r}$ and $v_{i+1, r}$ both lie at distance $2r$ from $\mathtt{|}_i$.
- For even $i$, $v_{i, r}$ and $v_{i+1, r}$ both lie at distance $2(m + 1 - r) - 1$ from $\mathtt{|}_i$, and $b_{i, r}$ and $b_{i+1, r}$ both lie at distance $2(m + 1 - r)$ from $\mathtt{|}_i$.

Clearly $C \mapsto e(C)$ is computable in deterministic logspace, and $L_{\mathrm{CVP}} \in \mathrm{P}$ (in fact, Theorem 2 already places $L(M_{\mathrm{CVP}}) \in \mathrm{P}$).

**2. Operation of $M_{\mathrm{CVP}}$ (exact invariant & zero leaks).**
Let $d_i$ denote the tape position of $\mathtt{|}_i$ (with $d_0 = 0$ for $\text{\textcent}$ and $d_m = N + 1$ for $\mathtt{\#}$).

- **Pass 0 (Regular Format & Exact Block-Length Check):**
  1. Scan left-to-right from $\text{\textcent}$ to $\mathtt{\#}$ (toggling nothing, detector at $(0, 1/2)$) checking that:
     - $w = W_1 \mathtt{|} W_2 \mathtt{|} \cdots \mathtt{|} W_m \mathtt{\#}$ with $m \ge 1$;
     - odd blocks $W_i$ lie in $(\mathtt{v}\{\mathtt{0},\mathtt{1},\mathtt{2},\mathtt{3},\mathtt{s},\mathtt{s_0},\mathtt{s_1}\})^+$ and even blocks $W_i$ lie in $(\{\mathtt{0},\mathtt{1},\mathtt{2},\mathtt{3},\mathtt{s},\mathtt{s_0},\mathtt{s_1}\}\mathtt{v})^+$;
     - $W_1$ ends with $(\mathtt{v}, \mathtt{s_0})$ or $(\mathtt{v}, \mathtt{s_1})$ and all other $b$-cells in $W_1$ are $\mathtt{0}$;
     - each block $W_i$ ($i \ge 2$) contains either (a) exactly one symbol in $\{\mathtt{s_0}, \mathtt{s_1}\}$ and no $\mathtt{s}, \mathtt{1}, \mathtt{2}, \mathtt{3}$, or (b) exactly one $\mathtt{s}$ together with either one $\mathtt{3}$ (no $\mathtt{1}, \mathtt{2}$) or one $\mathtt{1}$ and one $\mathtt{2}$ (no $\mathtt{3}$), with all $\mathtt{1}, \mathtt{2}, \mathtt{3}$ lying strictly on the $r < i$ side of the self-symbol (i.e., to the **right** of the self-symbol in odd blocks, and to the **left** in even blocks).
     If $m = 1$, reject unless $W_1$ has length $2$ (i.e., exactly one pair, $w \in \{\mathtt{v}\,\mathtt{s_0}\,\mathtt{\#},\, \mathtt{v}\,\mathtt{s_1}\,\mathtt{\#}\}$); then move detector to $(d_1, 1/2)$ (reading $\underline{0}$, since all sources are $\times$) and accept iff $w = \mathtt{v}\,\mathtt{s_1}\,\mathtt{\#}$ (else reject).
  2. Otherwise ($m \ge 2$), return head to $d_0 = \text{\textcent}$ with detector at $(0, 1/2)$. For $i = 1, 2, \dots, m - 1$:
     - Toggle $S[d_{i-1}] := 0$ (1st non-transient toggle on $d_{i-1}$).
     - Walk head and detector right in tandem to $d_i$ and $(d_i, 1/2)$.
     - Step head right across $W_{i+1}$ ($h = d_i + t$ for $t = 1, 2, \dots$) while moving detector straight up to $(d_i, t)$ (visible interval $[d_i - t, d_i + t]$). Since $d_{i-1}$ is the **only** active source on the entire tape, the detector reads $\underline{0}$ iff $t < d_i - d_{i-1} = |W_i| + 1$ and $\underline{1}$ iff $t \ge |W_i| + 1$ (valid for **every** $\lambda > 0$!). Reject if detector reads $\underline{1}$ on any cell of $W_{i+1}$ (meaning $|W_{i+1}| > |W_i|$) or reads $\underline{0}$ on $d_{i+1} \in \{\mathtt{|}, \mathtt{\#}\}$ (meaning $|W_{i+1}| < |W_i|$).
     - Walk head left from $d_{i+1}$ back to $d_i$ (moving detector down $1/2$ unit on the first step and $1$ unit on each subsequent step, landing directly at $(d_i, 1/2)$ since $t - \frac{1}{2} - (t - 1) = \frac{1}{2}$), then walk head and detector left in tandem to $d_{i-1}$ and toggle $S[d_{i-1}] := \times$ (2nd and final non-transient toggle on $d_{i-1}$).
     - Walk head and detector right in tandem to $d_i$ and $(d_i, 1/2)$ for the next $i$ (after $i = m - 1$, return head to $d_0 = \text{\textcent}$ and detector to $(0, 1/2)$).
  After Pass 0, **every source on the tape is $\times$**, every $d_i$ has been toggled at most $2$ times (and will **never** be toggled again!), and all blocks have exact common even length $|W_1| = \cdots = |W_m| = 2m'$ for some $m' \ge 1$ (we verify $m' = m$ in the main loop by checking the self-marker reaches the far end of $W_m$!).

**Invariant at the start of iteration $i$ ($1 \le i \le m - 1$):**
- Head is at $d_i$ (reading $\mathtt{|}_i$); detector is at $(d_i, 1/2)$.
- Finite control holds the parity of $i$ ($\phi_i = 0$ if $i$ odd, $\phi_i = \pi$ if $i$ even).
- Every source outside the open interval $(d_{i-1}, d_i)$ is $\times$ (off).
- Inside $W_i$:
  - For every $r \in \{1, \dots, i\}$, $S[v_{i, r}] = \phi_i$ if $\mathrm{val}(g_r) = 1$, and $\times$ if $\mathrm{val}(g_r) = 0$.
  - For every $r \in \{i+1, \dots, m'\}$, $S[v_{i, r}] = \times$.
  - $S[b_{i, i}] = \phi_i$ (the `prev_s` marker), and $S[b_{i, r}] = \times$ for all $r \ne i$.
  - Every source in $W_1, \dots, W_{i-1}$ has completed at most $2$ non-transient toggles (all $\times$ now); every source in $W_i$ has completed at most $1$ non-transient toggle; every source in $W_{i+1}, \dots, W_m$ has completed $0$ toggles.
- All active sources in $W_i$ have phase $\phi_i$ (never $\bar{\phi}_i := \pi - \phi_i$).

**Initialization ($i = 1$):**
Walk head and detector right in tandem from $(d_0, 1/2)$ to $b_{1, 1}$ (just left of $\mathtt{|}_1$). Turn $S[b_{1, 1}] := 0$; if $b_{1, 1} = \mathtt{s_1}$, step left to $v_{1, 1}$, turn $S[v_{1, 1}] := 0$, and step back right to $b_{1, 1}$. Step right to $d_1$ with detector at $(d_1, 1/2)$. The invariant holds for $i = 1$!

**Iteration $i \to i + 1$ ($1 \le i \le m - 1$):**
Finite control resets `v1 := None`, `v2 := None`, `saw_prev_s := False`, `need_new_s := False`, `just_saw_s := False`, `want_v1 := False`, `want_v2 := False`, `new_val := None`. Set $\phi_{i+1} := \bar{\phi}_i = \pi - \phi_i$.

- **Phase A (Mirror Copy & Gate Read, moving right across $W_{i+1}$):**
  Step head right by $1$ cell ($h = d_i + t$ for $t = 1, 2, \dots, 2m'$) and detector **up** to $(d_i, t)$ (from $y = 1/2$ to $1$ on $t = 1$, then $+1$ per step).
  At each $t \in \{1, \dots, 2m'\}$:
  - Visible interval is $[d_i - t, d_i + t]$. By induction on $t$, every cell strictly closer than $t$ to $d_i$ in $(d_i - t, d_i + t)$ is already paired with its mirror image at opposite phase $\phi_i$ vs $\bar{\phi}_i$ (or both $\times$), so all contributions at distance $< t$ cancel **identically** to $0$ (for **every** $\lambda > 0$!).
  - Hence $\psi(S, d_i, t)$ contains **at most one** uncanceled term — namely $S[d_i - t]$ in $W_i$! Thus detector outputs $\underline{1}$ iff $S[d_i - t] = \phi_i$ (and $\underline{0}$ iff $S[d_i - t] = \times$).
  - **If $h$ is a $\mathtt{v}$-cell ($v_{i+1, r}$):**
    - If detector reads $\underline{1}$: toggle $S[h] := \phi_{i+1}$ and set `last_v := 1`.
    - If detector reads $\underline{0}$: leave $S[h] = \times$ and set `last_v := 0`.
    - For **even** $i + 1$ (where $b_{i+1, r}$ precedes $v_{i+1, r}$), if `want_v1` then set `v1 := last_v`, `want_v1 := False`; if `want_v2` then set `v2 := last_v`, `want_v2 := False`.
  - **If $h$ is a $b$-cell ($b_{i+1, r}$):**
    - First, for **even** $i + 1$: if `need_new_s`, reject unless tape symbol $\sigma \in \{\mathtt{s}, \mathtt{s_0}, \mathtt{s_1}\}$, and set `need_new_s := False`.
    - Because $W_i$'s `prev_s` marker sits at $b_{i, i}$, detector reads $\underline{1}$ **iff** $d_i - t = b_{i, i}$ (i.e., $r = i$). If detector reads $\underline{1}$:
      - If `saw_prev_s` was already true, reject. Set `saw_prev_s := True`.
      - Toggle $S[h] := \phi_{i+1}$ (cancelling $(b_{i, i}, b_{i+1, i})$ for subsequent $t$).
      - For **even** $i + 1$: set `need_new_s := True`.
      - For **odd** $i + 1$: reject unless `just_saw_s` is true; set `just_saw_s := False`.
    - Else (detector reads $\underline{0}$): if **odd** $i + 1$ and `just_saw_s` is true, reject (self-marker was not adjacent to `prev_s`!).
    - Handle symbol $\sigma = b_{i+1, r}$:
      - If $\sigma \in \{\mathtt{s}, \mathtt{s_0}, \mathtt{s_1}\}$: if **odd** $i + 1$, set `just_saw_s := True`. If $\sigma = \mathtt{s_0}$, set `new_val := 0`; if $\sigma = \mathtt{s_1}$, set `new_val := 1`; if $\sigma = \mathtt{s}$ and **even** $i + 1$, set `new_val := 1 - v1 * v2` (both $j_1, j_2 < i + 1$ were already read!).
      - If $\sigma \in \{\mathtt{1}, \mathtt{3}\}$: for **odd** $i + 1$ (where $v_{i+1, r}$ precedes $b_{i+1, r}$), set `v1 := last_v`; for **even** $i + 1$, set `want_v1 := True`.
      - If $\sigma \in \{\mathtt{2}, \mathtt{3}\}$: for **odd** $i + 1$, set `v2 := last_v`; for **even** $i + 1$, set `want_v2 := True`.
  When head reaches $d_{i+1} \in \{\mathtt{|}, \mathtt{\#}\}$ (at $t = 2m' + 1$): reject unless `saw_prev_s` is true, `need_new_s` is false, and `just_saw_s` is false. If `new_val is None` (i.e. odd $i + 1$ with $\sigma = \mathtt{s}$), set `new_val := 1 - v1 * v2`. Moreover, if $d_{i+1} = \mathtt{\#}$ (so $i + 1 = m$), reject unless the self-symbol was at $r = m'$ (i.e., the last $b$-cell of $W_m$ for even $m$, or the first $b$-cell of $W_m$ for odd $m$ — ensuring $m = m'$!).

- **Phase B (Erase $W_i$):**
  1. Walk head **left** from $d_{i+1}$ to $d_i$ while moving detector **down** $1/2$ unit on the first step and $1$ unit on each subsequent step, landing directly at $(d_i, 1/2)$.
  2. Walk head and detector **left in tandem** across $W_i$ (at $y = 1/2$, visible interval $[h - 1/2, h + 1/2]$ contains **only** cell $h$), toggling $S[h]$ OFF ($\phi_i \mapsto \times$) whenever detector reads $\underline{1}$, stopping at $d_{i-1}$ (reading $\mathtt{|}$ or $\text{\textcent}$). *(Every cell of $W_i$ now has $\le 2$ non-transient toggles and is $\times$!)*

- **Phase C (Finalize $W_{i+1}$, Sweep right to $d_{i+1}$):**
  Walk head and detector **right in tandem** from $d_{i-1}$ across $W_i$, across $d_i$, and across $W_{i+1}$ to $d_{i+1}$ (at $y = 1/2$):
  - Inside $W_{i+1}$:
    - If $h$ is a $b$-cell where detector reads $\underline{1}$ (uniquely $b_{i+1, i}$!): toggle $S[h] := \times$ (erasing the mirror copy of `prev_s` — its 2nd and final non-transient toggle!).
    - If $h$ is a self-marker $b_{i+1, i+1} \in \{\mathtt{s}, \mathtt{s_0}, \mathtt{s_1}\}$: toggle $S[h] := \phi_{i+1}$ (setting the new `prev_s` marker — its 1st non-transient toggle!). If `new_val == 1`:
      - for **even** $i + 1$ (where $b_{i+1, i+1}$ precedes $v_{i+1, i+1}$): set `write_next_v := True` and toggle $v_{i+1, i+1} := \phi_{i+1}$ on the immediately following cell!
      - for **odd** $i + 1$ (where $v_{i+1, i+1}$ precedes $b_{i+1, i+1}$): step left $1$ cell (with detector) to $v_{i+1, i+1}$, toggle $S[v_{i+1, i+1}] := \phi_{i+1}$, and step right $1$ cell back to $b_{i+1, i+1}$ (with detector)!
  - Stop at $d_{i+1}$ with detector at $(d_{i+1}, 1/2)$! Every invariant holds for $i + 1$.
  - If $d_{i+1} = \mathtt{\#}$ ($i + 1 = m$): since $S[\mathtt{\#}] = \times$ and the visible interval $[d_m - 1/2, d_m + 1/2]$ contains **only** $\mathtt{\#}$, detector reads $\underline{0}$. Transition to $q_{\mathrm{acc}}$ if `new_val == 1`, else $q_{\mathrm{rej}}$.

**3. Non-transient toggle count audit (every cell $\le 2$, zero transient toggles!):**
- Every divider $d_0, \dots, d_{m-1}$: toggled ON once and OFF once in Pass 0 ($= 2$), never touched in the main loop.
- $d_m = \mathtt{\#}$ and $\$$: toggled $0$ times.
- Every $v_{i, r}$: toggled ON at most once (Phase A for $r \le i$, or Init/Phase C for $r = i$), toggled OFF at most once (Phase B of next iteration). Total $\le 2$.
- Every $b_{i, r}$ ($r \notin \{i-1, i\}$): toggled $0$ times.
- Every $b_{i, i-1}$ ($i \ge 2$): toggled ON once (Phase A), toggled OFF once (Phase C). Total $= 2$.
- Every $b_{i, i}$ ($i \ge 1$): toggled ON once (Init or Phase C), toggled OFF once (Phase B of next iteration). Total $= 2$.
- **Zero** transient toggles occur anywhere (every toggle step is followed either by a head move or by a non-toggle read!).
- Total steps: Pass 0 takes $O(m^2) = O(N)$ steps; each of the $m - 1$ iterations takes $O(m)$ steps, so total time is $O(m^2) = O(N)$ (and clearly $O(N^2)$ even without block optimization!).

**4. Generalization to $\Phi$ containing any antipodal pair $\{\phi, \phi + \pi\}$.**
Simply use $\phi$ and $\phi + \pi$ in place of $0$ and $\pi$. By Theorem 1, Theorem 2, and `P`-hardness of $L_{\mathrm{CVP}}$, $\mathrm{2OIA}_\Phi$ is `P`-complete under $\le_L$ reductions! $\square$

---

## 5. Theorem 4 — Comparison with `2QCFA` (OP 3)

> **Theorem 4.** Compare `2OIA` with two-way finite automata with quantum and classical states (`2QCFA`, Ambainis–Watrous 2002):
> 1. **Unconditional separation for real-amplitude `2QCFA`:** $\mathrm{2QCFA}_{\mathbb{R}} \not\subseteq \mathrm{2OIA}_\Phi$ for every finite phase set $\Phi$ (and every constant $k_0$, even with an arbitrary deterministic detector $D(S, j, k)$).
> 2. **Complexity separation for algebraic-amplitude `2QCFA`:** Every language recognized (with two-sided bounded error, one-sided error, or even unbounded error, and **arbitrary** expected running time) by a `2QCFA` whose transition amplitudes lie in $\overline{\mathbb{Q}}$ lies in $\mathrm{NC}^2 \subseteq \mathrm{DSPACE}(O(\log^2 n))$. Hence by Theorem 3, $\mathrm{2OIA}_{\{0,\pi\}} \not\subseteq \mathrm{2QCFA}_{\mathrm{alg}}$ unless $\mathrm{P} = \mathrm{NC}^2$!

**Proof.**
**Part 1 ($\mathrm{2QCFA}_{\mathbb{R}} \not\subseteq \mathrm{2OIA}_\Phi$).** Since $Q, \Sigma, \Phi, k_0$ are finite, there are only countably many (`\aleph_0`) 2OIAs (for any fixed $\lambda, d, \Phi$, and detector rule). We exhibit $2^{\aleph_0}$ distinct languages each recognized with bounded error ($\le 1/4$) by a 1-qubit `2QCFA_{\mathbb{R}}`!

For each subset $S \subseteq \mathbb{N}_{>0}$, define
$$L_S := \big\{\, 0^{16^1} 1\, 0^{16^2} 1\, \cdots\, 1\, 0^{16^k} : k \in S \,\big\} \subseteq \{0, 1\}^*.$$
Clearly $S \ne S' \implies L_S \ne L_{S'}$, giving $2^{\aleph_0}$ distinct languages. Define the angle
$$\theta(S) := 2\pi \sum_{j=1}^\infty \frac{x_j}{4 \cdot 16^j}, \qquad x_j := \mathbf{1}_{j \in S} \in \{0, 1\},$$
and let $R(\theta) = \begin{pmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{pmatrix}$. A `2QCFA_{\mathbb{R}}` $M_S$ recognizes $L_S$ as follows:
1. **Deterministic format check:** Verify $w \in (0^+ 1)^* 0^+$ and the first block $u_1$ has length $|u_1| = 16$ (if not, reject). Write $w = u_1 1 u_2 1 \cdots 1 u_k$ with $k \ge 1$ and $|u_1| = 16$. (If $k = 1$, skip step 2.)
2. **Exact geometric-progression check ($|u_j| = 16 |u_{j-1}|$ for all $j = 2, \dots, k$):** Repeat independent rounds until halting:
   - Initialize the single qubit to $|0\rangle$.
   - For each $j = 2, \dots, k$ sequentially (maintaining the qubit in $|0\rangle$ before each pair): rewind deterministically to the start of $u_{j-1}$, apply $R(-16\sqrt{2}\pi)$ on each $\mathtt{0}$ of $u_{j-1}$, step across the separating $\mathtt{1}$, apply $R(+\sqrt{2}\pi)$ on each $\mathtt{0}$ of $u_j$, and measure in $\{|0\rangle, |1\rangle\}$. If the outcome is $|1\rangle$, **reject immediately**; otherwise the post-measurement state is $|0\rangle$ and we proceed to $j + 1$.
   - After passing all pairs $j = 2, \dots, k$ (at $\$$), perform a fixed-rate acceptance coin loop using the same single qubit (Hadamard + measure per symbol of $w$, $12$ flips per symbol across the $n + 2$ cells, probability $p_{\mathrm{pass}} = 2^{-12(n+2)} = 4096^{-(n+2)}$): if all $12(n+2)$ flips yield $|0\rangle$, **exit step 2 and proceed to step 3**; otherwise restart step 2 from $j = 2$ (resetting the qubit to $|0\rangle$ via measuring in $\{|0\rangle, |1\rangle\}$ and flipping with $X$ if $|1\rangle$).
   - *Analysis of step 2:* On pair $j$, the net rotation angle is $\Delta_j = D_j \sqrt{2}\pi$, where $D_j := |u_j| - 16 |u_{j-1}| \in \mathbb{Z}$ satisfies $|D_j| \le 16 n$.
     - If $|u_j| = 16|u_{j-1}|$ for all $j$, then every $D_j = 0$, so the rejection probability per round is $0$, and step 2 exits to step 3 with probability $1$ (in finite expected time).
     - If some $|u_j| \ne 16|u_{j-1}|$, let $j^*$ be the smallest such index. On pair $j^*$, let $m \in \mathbb{Z}$ minimize $|D_{j^*}\sqrt{2} - m|$, so $|D_{j^*}\sqrt{2} - m| \le 1/2$. Then $|D_{j^*}\sqrt{2} + m| \le 2|D_{j^*}|\sqrt{2} + 1/2 \le 4|D_{j^*}|$ (since $2\sqrt{2} + 1/2 < 3.33 < 4$ and $|D_{j^*}| \ge 1$). Because $|2 D_{j^*}^2 - m^2| \ge 1$, we obtain
       $$|D_{j^*}\sqrt{2} - m| = \frac{|2 D_{j^*}^2 - m^2|}{|D_{j^*}\sqrt{2} + m|} \ge \frac{1}{4|D_{j^*}|} \ge \frac{1}{64 n}.$$
       Since $\sin(\pi t) \ge 2t$ for $t \in [0, 1/2]$, the rejection probability on pair $j^*$ is $\sin^2(\pi |D_{j^*}\sqrt{2} - m|) \ge \frac{4}{(64 n)^2} = \frac{1}{1024 n^2}$. Thus per round, $p_{\mathrm{rej}} \ge \frac{1}{1024 n^2}$ while $p_{\mathrm{pass}} \le 4096^{-(n+2)}$. Since $\frac{1024 n^2}{4096^{n+2}} < 10^{-3}$ for all $n \ge 1$ (at $n = 1$, $1024 / 4096^3 = 2^{-26} < 10^{-7}$; for $n \ge 1$, the ratio strictly decreases because $\frac{(n+1)^2}{n^2} \le 4 < 4096$), every malformed word passes step 2 with probability at most $\frac{p_{\mathrm{pass}}}{p_{\mathrm{pass}} + p_{\mathrm{rej}}} < \frac{p_{\mathrm{pass}}}{p_{\mathrm{rej}}} < 10^{-3}$!
3. **Membership test ($k \in S$):** Initialize the qubit to $|0\rangle$, scan to the final block $u_k$, apply $R(\theta(S))$ on each $\mathtt{0}$ of $u_k$, and measure in $\{|0\rangle, |1\rangle\}$: accept on $|1\rangle$, reject on $|0\rangle$.
   - If $w$ passed step 2 honestly ($|u_k| = 16^k$), the net angle is
     $$16^k \theta(S) = \underbrace{2\pi \sum_{j=1}^{k-1} 4 x_j 16^{k-1-j}}_{\in 2\pi\mathbb{Z}} + \frac{\pi}{2} x_k + \underbrace{2\pi \sum_{j=k+1}^\infty \frac{x_j}{4 \cdot 16^{j-k}}}_{=: \epsilon_k \in [0,\, \pi/30]},$$
     since $\sum_{t=1}^\infty 16^{-t} = \frac{1}{15}$ and $\frac{2\pi}{4 \cdot 15} = \frac{\pi}{30}$.
   - If $k \in S$ ($x_k = 1$): $\sin^2(\frac{\pi}{2} + \epsilon_k) = \cos^2(\epsilon_k) \ge \cos^2(\pi/30) > 0.98$, so $M_S$ accepts with probability $> 0.98 > 3/4$.
   - If $k \notin S$ ($x_k = 0$): $\sin^2(\epsilon_k) \le \sin^2(\pi/30) < 0.02$, so $M_S$ accepts with probability $< 0.02 < 1/4$.
   - If $w$ was malformed and leaked past step 2 (prob $< 10^{-3}$), $M_S$ accepts with probability $< 10^{-3} < 1/4$.

Hence every $M_S$ recognizes $L_S$ with bounded error $< 1/4$, proving $\mathrm{2QCFA}_{\mathbb{R}} \not\subseteq \mathrm{2OIA}_\Phi$ unconditionally!

**Part 2 ($\mathrm{2QCFA}_{\mathrm{alg}} \subseteq \mathrm{NC}^2 \subseteq \mathrm{DSPACE}(O(\log^2 n))$).**
Let $M$ be any `2QCFA` with finite classical state set $Q$, constant quantum dimension $d$, and all unitary/measurement matrix entries lying in a fixed number field $\mathbb{K} \subset \mathbb{C}$ (closed under complex conjugation; replace $\mathbb{K}$ by the Galois closure of $\mathbb{K}(i)$ over $\mathbb{Q}$, of finite degree $d_0 := [\mathbb{K} : \mathbb{Q}] = O(1)$ independent of $n$).

On input $w$ of length $n$, the state of $M$ at step $t$ is a block-diagonal density operator $\rho^{(t)} = \bigoplus_{(q, i) \in Q \times \{0, \dots, n+1\}} \rho^{(t)}_{q, i}$ with $\rho^{(t)}_{q, i} \in \mathbb{C}^{d \times d}$ PSD and $\sum_{q, i} \mathrm{tr}(\rho^{(t)}_{q, i}) = 1$. Each step acts linearly on the non-halting blocks $Q_{\mathrm{non}} = Q \setminus (Q_{\mathrm{acc}} \cup Q_{\mathrm{rej}})$:
- A unitary transition $U$ maps $\rho_{q, i} \mapsto U \rho_{q, i} U^\dagger$ into the target block $(q', i + \Delta)$.
- A projective measurement $\{P_m\}$ maps $\rho_{q, i} \mapsto P_m \rho_{q, i} P_m$ into the outcome-dependent target block $(q'_m, i + \Delta_m)$.

Thus there is a linear operator $E \in \mathbb{K}^{D \times D}$ of dimension $D := |Q_{\mathrm{non}}|(n + 2) d^2 = O(n)$, an initial vector $\rho_0 \in \mathbb{K}^D$ (encoding $|0\rangle\langle 0|$ in $(q_0, 0)$), and a linear functional $a^T \in \mathbb{K}^{1 \times D}$ (summing the traces of all single-step transitions into $Q_{\mathrm{acc}}$) such that the exact probability of entering $Q_{\mathrm{acc}}$ at step $t + 1$ ($t \ge 0$) is $a^T E^t \rho_0 \in [0, 1]$, and the total acceptance probability is
$$p_{\mathrm{acc}}(w) = p_0 + \sum_{t=0}^\infty a^T E^t \rho_0 \in [0, 1]$$
(where $p_0 = 1$ if $q_0 \in Q_{\mathrm{acc}}$, else $0$). Note that $E, \rho_0, a^T$ are constructible in deterministic logspace (each entry depends only on $w_i$ and constant tables from $M$), and the entries of $E$ come from a **finite** set of elements of $\mathbb{K}$ independent of $n$.

Choose a $\mathbb{Q}$-basis $\{e_1, \dots, e_{d_0}\}$ of $\mathbb{K}$ with $e_1 = 1$, such that $\{e_1, \dots, e_q\}$ is a $\mathbb{Q}$-basis of $\mathbb{K} \cap \mathbb{R}$ and $e_{q+1}, \dots, e_{d_0}$ are purely imaginary (possible since $\mathbb{K}$ is closed under complex conjugation: write any $x = \frac{x+\bar{x}}{2} + \frac{x-\bar{x}}{2}$). Via the left-regular representation $\mathbb{K} \hookrightarrow M_{d_0}(\mathbb{Q})$ with respect to $\{e_1, \dots, e_{d_0}\}$, replace $E$ by $\tilde{E} \in \mathbb{Q}^{D' \times D'}$ ($D' := d_0 D = O(n)$), $\rho_0$ by $\tilde{\rho}_0 \in \mathbb{Q}^{D'}$, and for each $s \in \{1, \dots, q\}$ let $\tilde{a}_s^T \in \mathbb{Q}^{1 \times D'}$ extract the $e_s$-coordinate of $a^T v \in \mathbb{K}$.

For every real $\mu \in (0, 1]$, since the superoperator $E$ is trace non-increasing, the spectral radius of $(1 - \mu) E$ is $\le 1 - \mu < 1$, so $I - (1 - \mu) E$ is invertible over $\mathbb{K}$ and
$$f(1 - \mu) := a^T \big(I - (1 - \mu) E\big)^{-1} \rho_0 = \sum_{t=0}^\infty (a^T E^t \rho_0)(1 - \mu)^t \in \mathbb{K} \cap \mathbb{R}$$
equals $\sum_{s=1}^q f_s(1 - \mu) e_s$, where $f_s(1 - \mu) := \tilde{a}_s^T (I - (1 - \mu)\tilde{E})^{-1} \tilde{\rho}_0 \in \mathbb{Q}(\mu)$.

Because $a^T E^t \rho_0 \ge 0$ for all $t \ge 0$ and $\sum_{t=0}^\infty a^T E^t \rho_0 = p_{\mathrm{acc}}(w) - p_0 \le 1$, **Abel's theorem** gives $\lim_{\mu \to 0^+} f(1 - \mu) = p_{\mathrm{acc}}(w) - p_0$. Writing $f(1 - \mu) = N_{\mathbb{K}}(\mu) / P_{\mathbb{K}}(\mu)$ with $P_{\mathbb{K}}(\mu) := \det_{\mathbb{K}}(I - (1 - \mu)E) \in \mathbb{K}[\mu]$ and $N_{\mathbb{K}}(\mu) := a^T \mathrm{adj}_{\mathbb{K}}(I - (1 - \mu)E) \rho_0 \in \mathbb{K}[\mu]$, factoring out the exact power $\mu^{r_0}$ dividing $P_{\mathbb{K}}(\mu)$ yields $P_{\mathbb{K}}(\mu) = \mu^{r_0} \tilde{P}_{\mathbb{K}}(\mu)$ with $\tilde{P}_{\mathbb{K}}(0) \ne 0$. Since $f(1 - \mu)$ remains bounded as $\mu \to 0^+$, $\mu^{r_0}$ must also divide $N_{\mathbb{K}}(\mu)$ in $\mathbb{K}[\mu]$: $N_{\mathbb{K}}(\mu) = \mu^{r_0} \tilde{N}_{\mathbb{K}}(\mu)$. Thus
$$p_{\mathrm{acc}}(w) - p_0 = \lim_{\mu \to 0^+} \frac{\tilde{N}_{\mathbb{K}}(\mu)}{\tilde{P}_{\mathbb{K}}(\mu)} = \frac{\tilde{N}_{\mathbb{K}}(0)}{\tilde{P}_{\mathbb{K}}(0)} \in \mathbb{K} \cap \mathbb{R}.$$
In the Laurent series field $\mathbb{K}((\mu))$, the identity $\sum_{s=1}^q f_s(1 - \mu) e_s = \tilde{N}_{\mathbb{K}}(\mu) / \tilde{P}_{\mathbb{K}}(\mu) \in \mathbb{K}[[\mu]]$ holds formally; since $\{e_1, \dots, e_q\}$ is linearly independent over $\mathbb{Q}$ (hence over $\mathbb{Q}((\mu))$ inside $\mathbb{K}((\mu))$), no $f_s(1 - \mu) \in \mathbb{Q}(\mu)$ can have any negative power of $\mu$ in its Laurent expansion at $\mu = 0$! Hence every $f_s(1 - \mu)$ is regular at $\mu = 0$, and $f_s(1)$ equals the exact $e_s$-coordinate of $\tilde{N}_{\mathbb{K}}(0)/\tilde{P}_{\mathbb{K}}(0) = p_{\mathrm{acc}}(w) - p_0$.

By Cramer's rule and the matrix determinant lemma over $\mathbb{Q}$, $f_s(1 - \mu) = N_s(\mu) / P(\mu)$, where
$$P(\mu) := \det\big(I - (1 - \mu)\tilde{E}\big) \in \mathbb{Q}[\mu], \qquad N_s(\mu) := \tilde{a}_s^T \mathrm{adj}\big(I - (1 - \mu)\tilde{E}\big) \tilde{\rho}_0 = \det\big(I - (1 - \mu)\tilde{E} + \tilde{\rho}_0 \tilde{a}_s^T\big) - P(\mu) \in \mathbb{Q}[\mu].$$
Let $M_0 \in \mathbb{Z}_{>0}$ be a constant common denominator of all entries of $\tilde{E}, \tilde{\rho}_0, \tilde{a}_s$ (independent of $n$). Because $\mathrm{adj}(I - (1 - \mu)\tilde{E})$ has entries with denominators dividing $M_0^{D'-1}$ and $\tilde{a}_s^T, \tilde{\rho}_0$ each have denominators dividing $M_0$, multiplying **both** polynomials by $M_0^{D' + 1}$ clears all denominators: $M_0^{D' + 1} P(\mu) = \sum_{j=0}^{D'} p_j \mu^j \in \mathbb{Z}[\mu]$ and $M_0^{D' + 1} N_s(\mu) = \sum_{j=0}^{D'} n_{s, j} \mu^j \in \mathbb{Z}[\mu]$, both of degree $\le D' = O(n)$ with coefficients bounded in magnitude by $(D' \cdot O(1))^{D' + 1} = 2^{O(n \log n)}$. Using Berkowitz's algorithm modulo the first $O(n \log n)$ primes of size $O(n \log n)$ and CRT reconstruction (in $\mathrm{NC}^2$; Borodin 1977, Berkowitz 1984, Chiu–Davida–Litow 2001), we compute all $p_j$ and $n_{s, j}$ in $\mathrm{NC}^2$. Taking the least index $r$ with $p_r \ne 0$, regularity of $f_s(1 - \mu)$ at $\mu = 0$ implies $n_{s, j} = 0$ for all $j < r$, and the exact acceptance probability is
$$p_{\mathrm{acc}}(w) = p_0 + \sum_{s=1}^q \frac{n_{s, r}}{p_r} e_s \in \mathbb{K} \cap \mathbb{R}.$$
Set $\Delta := p_{\mathrm{acc}}(w) - \frac{1}{2} = \frac{1}{2 p_r} \sum_{s=1}^q c_s e_s \in \mathbb{K} \cap \mathbb{R}$, where $c_1 := 2 n_{1, r} + (2p_0 - 1) p_r$ and $c_s := 2 n_{s, r}$ for $s \ge 2$. First check whether $c_1 = c_2 = \cdots = c_q = 0$ (in $\mathrm{AC}^0 \subseteq \mathrm{NC}^2$): if so, $\Delta = 0$, so reject (for strict cutpoint $p_{\mathrm{acc}}(w) > 1/2$). Otherwise $\Delta \ne 0$ lies in the fixed degree-$d_0$ number field $\mathbb{K}$ with integer-denominator height $2^{O(n \log n)}$, so the Liouville/field-norm bound gives $|\Delta| \ge 2^{-C_M n \log n}$ for a constant $C_M$ depending only on $M$ (and for bounded-error `2QCFA`, $|\Delta| \ge 1/6$ directly). Approximating each fixed constant $e_s$ and the exact rational coefficients $c_s / (2 p_r)$ to $C_M n \log n + 10$ bits (in $\mathrm{NC}^2$) therefore decides $p_{\mathrm{acc}}(w) > 1/2$ in $\mathrm{NC}^2 \subseteq \mathrm{DSPACE}(O(\log^2 n))$. (The exact same argument works for any rational cutpoint $\lambda_0 \in \mathbb{Q}$.)

By Theorem 3, $\mathrm{2OIA}_{\{0, \pi\}}$ recognizes the $\mathrm{P}$-complete language $L_{\mathrm{CVP}}$. Therefore, if $\mathrm{2OIA}_{\{0, \pi\}} \subseteq \mathrm{2QCFA}_{\mathrm{alg}}$, then $\mathrm{P} \subseteq \mathrm{NC}^2$ (hence $\mathrm{P} = \mathrm{NC}^2$). $\square$

---

## 6. Verification Receipt

Ran `.venv/bin/python -B -W error -u targets/rao-cs0701128-2oia/verify.py` (exit code `0`, ~3s, zero `float`):
- `Theorem 1 & Cor 1.1: 120 random wave-vs-mirror checks PASS (lambda=pi, sqrt(2)pi, 3pi/5)` (60-digit `Decimal` wave sums matching exact `Fraction` mirror-antipodal predicate $(\star)$).
- `Theorem 3 (M_CVP full 2OIA simulator): 68 valid + 6 malformed PASS (k0<=2, 0 transient toggles)` (all $m=1,2$ circuits + 60 random `NAND` circuits $m=3..10$, wave cross-checked at $m\le 2$, exact step bound $\le 60 m^2$, malformed length/self-marker/$m' \ne m$ tapes incl. `v 0 v s1 #` rejected).
- `Theorem 4 (2QCFA_R bounds): cos^2(pi/30)=0.989073 > 0.98, sin^2(pi/30)=0.010926 < 0.02, n=1..500 bound PASS`.
- `PASS`.
