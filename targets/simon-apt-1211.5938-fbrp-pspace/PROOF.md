# Complete $\mathsf{PSPACE}$-Completeness Proof of $\mathsf{FBRP}$ for Simon–Apt Social Network Games

- **Target:** `simon-apt-1211.5938-fbrp-pspace` — Sunil Simon and Krzysztof R. Apt, *"Social Network Games"*, `arXiv:1211.5938v3` (`main130329.tex` L1585–1587; *J. Logic Comput.* 25(1), 2015, pp. 207–242): *"It would be interesting to find out precisely the complexity of determining whether a social network game has the FBRP. We conjecture that it is not co-NP."*
- **Date:** `2026-12-30`
- **Status:** **`PROVED`** (candidate; blind audit `PASS`, see [AUDIT.md](AUDIT.md)) — v4 construction completely superseding the earlier v3 draft.
- **Exact verifier:** [verify.py](verify.py) — zero floats, zero `/`, zero `//`, zero `assert`, zero `rng.random()` (AST self-audited), runs under `.venv/bin/python -B -W error -u` in ~21 s, exit `0`.

---

## 0. Main Theorem & How v4 Eliminates All v3 Defects

**Theorem.** Deciding whether the strategic game $\mathcal{G}(\mathcal{N})$ of a finite Simon–Apt social network $\mathcal{N}$ (as defined in `arXiv:1211.5938v3`, §2, L280–460) has the Finite Best Response Property ($\mathsf{FBRP}$) is **$\mathsf{PSPACE}$-complete**. Hardness holds even when restricted to:
- **$|\mathcal{P}| = 4$** products $\mathcal{P} = \{p_0, p_1, p_2, p_3\}$ (with $4$ singleton-product source nodes, valid for *every* positive source utility constant $c > 0$);
- simple directed graphs with no self-loops and no parallel edges, $|V| = 31 + 26m + 5r = O(m + r)$ and $|E| = 79 + 81m + 16r - 2r_{\mathrm{dup}} = O(m + r)$;
- rational weights $w_{ji} \in (0, 1]$ with $\sum_{j \in N(i)} w_{ji} \le 1$ and rational thresholds $\theta(i, t) \in (0, 1]$ (for all $i \in V$, including sources, and all $t \in \mathcal{P}(i)$) of exact maximum denominator $\max(56m + 12,\, 28m + 20r + 12) = O(m + r)$ ($O(\log(m + r))$ bit-length).

**Corollary.** Assuming $\mathsf{coNP} \neq \mathsf{PSPACE}$, $\mathsf{FBRP} \notin \mathsf{coNP}$, answering Simon and Apt's conjecture affirmatively.

### Elimination of Every Defect in v3 (`AUDIT.md` + `Dual-Ack` 3-Wave)

1. **v3 Bug 1 (split `nack_stg` direct $p_0 \leftrightarrow p_1$ register flip):** Eliminated completely. v4 drops 3-state $\{t_0, p_0, p_1\}$ Muller registers and split `nack_1`/`nack_0` rails entirely. Every register bit in stages $A, B, D$ is a pair of independent 1-product ($p_2$) Muller `C2` latches $(S_i^1, S_i^0)$ gated by a **single** `nack` wire (`p_2` = `ON`, `p_3` = `OFF`). To destroy illegal dual-rail `BOTH` $= (p_2, p_2)$ tokens injected by an arbitrary starting profile, stage $A$ passes each bit through a **1-hot arbiter** $M_i$ on $\{p_1, p_0\}$ (which locks on whichever rail arrives first by strict-improvement tie refusal) whose output rails are gated on `nack_B` (`a{i}_1_g`, `a{i}_0_g`).
2. **v3 Bug 2 (lagging detector bypass `a0_0`/`A0_is0`):** Eliminated completely. Every stage $S \in \{A, B, D\}$ has a single flat **atomic `NULL`-snapshot** player $Z_S$ directly reading every single data/rail/arbiter/circuit/valid node of stage $S$ (plus `nack_S`, `nack_{nxt(S)}`, and $S_{p_3}$). $Z_S$ can enter $p_3$ *if and only if* **all** monitored nodes are simultaneously in their exact `NULL` state at that single step. Moreover, $(nZ_S, nZ_{S,\mathrm{cp}})$ is a 2-node Muller C-element implementing `C2([Z_S ≠ p_3], [nack_S = p_2])` with **both** $nZ_S$ and $nZ_{S,\mathrm{cp}}$ feeding $u_S$, forcing an atomic snapshot strictly inside Phase 3 (for $A$), Phase 7 (for $B + C(A)$), and Phase 11 (for $D$) of every lap (also closing the stale `B_null_all` skip).
3. **v3 Bug 3 (unmonitored `nack_A`/`nack_D`) & v3 `Dual-Ack` 3-wave defect:** Eliminated completely. *(Note: v3's `Dual-Ack` also suffered from a 3rd-harmonic 3-wave mode in its 3-`NOT_TO` inverter plus length-$\ge 2$ observer chains.)* v4 replaces all three `ack`/`nack` chains and all `Dual-Ack` gadgets with a completely symmetric 6-node **self-synchronizing `ACK_PAIR`** $(u_S, \mathrm{ack}_S, a_S, \mathrm{ac}_S, b_S, \mathrm{nack}_S)$ on every stage $S \in \{A, B, D\}$, using a single flat $k$-input Muller C-element $u_S$ (zero `C2` trees) plus the single cross-edge $u_{\mathrm{prev}(S)} \to u_S$. By an exact elementary Lyapunov invariant (Lemma 1) and trap-set argument (Lemma 2), every toggling cycle collapses to a **unique** deterministic 12-phase cycle.

Every single step of the proof below is **completely self-contained and human-verifiable** (requiring no computer assistance), and every finite-state lemma is **additionally verified exhaustively** by Tarjan SCC / BFS in exact `fractions.Fraction` arithmetic in [verify.py](verify.py).

---

## 1. Preliminaries: `FBRP ∈ PSPACE` and `CIRCUIT-CYCLE`

**Membership ($\mathsf{FBRP} \in \mathsf{PSPACE}$).** Since the strategy-profile space $\Sigma = \prod_{i \in V} (\mathcal{P}(i) \cup \{t_0\})$ is finite ($|\Sigma| \le (|\mathcal{P}| + 1)^{|V|}$), $\mathcal{G}(\mathcal{N})$ fails $\mathsf{FBRP}$ iff it admits an infinite best-response improvement path iff the directed graph of strict best-response moves contains a directed cycle. A nondeterministic polynomial-space machine guesses an anchor profile $s^* \in \Sigma$, stores $s^*$ and a current profile $s \leftarrow s^*$ in $O(|V| \log(|\mathcal{P}| + 1))$ bits, and repeatedly guesses a player $i$ and a strict best response $s'_i$ to $s_{-i}$ (checked in polynomial time via exact rational arithmetic), accepting if $s = s^*$ after $\ge 1$ step and rejecting if a counter reaches $|\Sigma| + 1$. Thus $\overline{\mathsf{FBRP}} \in \mathsf{NPSPACE} = \mathsf{PSPACE}$ (Savitch) and $\mathsf{FBRP} \in \mathsf{coPSPACE} = \mathsf{PSPACE}$.

**Intermediate $\mathsf{PSPACE}$-complete problem (`CIRCUIT-CYCLE`).** An instance is a DAG $C$ of $r \ge 0$ 2-input `NAND` gates over $m \ge 1$ Boolean inputs $a_0, \dots, a_{m-1}$, together with $m$ designated next-state output wires $o_0, \dots, o_{m-1}$ (defining $C : \{0, 1\}^m \to \{0, 1\}^m$) and one designated halt wire $\mathrm{stop} : \{0, 1\}^m \to \{0, 1\}$. (Repeated gate inputs `NAND(x, x)` and output/stop aliases to inputs $a_i$ or repeated outputs are permitted.) Decide whether there exists $z \in \{0, 1\}^m$ whose iterated trajectory $z^{(0)} = z$, $z^{(t+1)} = C(z^{(t)})$ satisfies $\mathrm{stop}(z^{(t)}) = 0$ for all $t \ge 0$ (equivalently, whether $C$ has a periodic cycle $z^{(0)} \to z^{(1)} \to \dots \to z^{(L-1)} \to z^{(0)}$ with $L \ge 1$ and $\mathrm{stop}(z^{(j)}) = 0$ for all $j$).

*Proof of $\mathsf{PSPACE}$-hardness of `CIRCUIT-CYCLE`.* Let $M$ be any deterministic single-tape Turing machine running in space $s(n) \ge n + 1$ with distinct halting states $q_{\mathrm{acc}}, q_{\mathrm{rej}}$. On input $x \in \{0,1\}^n$, encode a configuration $\mathrm{conf} = (q, h, w)$ in $c_0 = O(s(n))$ bits, append a $c_1$-bit binary counter $\mathrm{cnt} \in \{0, \dots, 2^{c_1} - 1\}$ with $c_1 = c_0 + 1$ ($m = c_0 + c_1 = O(s(n))$), and set $z_{\mathrm{init}}(x) = (\mathrm{conf}_0(x), 0)$. Build a polynomial-size `NAND` circuit $(C, \mathrm{stop})$:
- if $\mathrm{conf}$ is syntactically valid with $q = q_{\mathrm{acc}}$: $\mathrm{stop}(z) = 0$ and $C(z) = z_{\mathrm{init}}(x)$;
- else if $\mathrm{conf}$ is syntactically valid, $q \notin \{q_{\mathrm{acc}}, q_{\mathrm{rej}}\}$, $\mathrm{cnt} < 2^{c_1} - 1$, and $M$'s transition keeps the head inside $\{0, \dots, s(n)-1\}$: $\mathrm{stop}(z) = 0$ and $C(z) = (\mathrm{next}_M(\mathrm{conf}), \mathrm{cnt} + 1)$;
- otherwise (malformed encoding, $q = q_{\mathrm{rej}}$, $\mathrm{cnt} = 2^{c_1} - 1$, or out-of-bounds head): $\mathrm{stop}(z) = 1$ and $C(z) = z$.

If $M$ accepts $x$, it reaches $q_{\mathrm{acc}}$ in $t < 2^{c_0} < 2^{c_1} - 1$ steps without repeating a configuration, giving a $\mathrm{stop} = 0$ cycle $z_{\mathrm{init}}(x) \to \dots \to (\mathrm{conf}_t, t) \to z_{\mathrm{init}}(x)$. If $M$ does not accept $x$, then from *any* $z \in \{0, 1\}^m$, $\mathrm{cnt}$ strictly increases until either $\mathrm{stop} = 1$ or a valid $q = q_{\mathrm{acc}}$ state maps to $z_{\mathrm{init}}(x)$; from $z_{\mathrm{init}}(x)$, $M$ never enters $q_{\mathrm{acc}}$, so $\mathrm{cnt}$ strictly increases until $\mathrm{stop} = 1$. Since $\mathsf{PSPACE} = \mathsf{coPSPACE}$, proving $\mathcal{G}(\mathcal{M}_C^{\mathrm{v4}}) \notin \mathsf{FBRP} \iff C \in \text{\texttt{CIRCUIT-CYCLE}}$ in polynomial time proves $\mathsf{FBRP}$ is $\mathsf{PSPACE}$-complete. $\square$

---

## 2. The v4 4-Product Social Network $\mathcal{M}_C^{\mathrm{v4}}$

Fix a `CIRCUIT-CYCLE` instance $(m, r, C, \mathrm{stop})$ with $m \ge 1$. Let $\mathcal{P} = \{p_0, p_1, p_2, p_3\}$ and create four source nodes $S_{p}$ ($p \in \mathcal{P}$) with $N(S_p) = \emptyset$, $\mathcal{P}(S_p) = \{p\}$, and $\theta(S_p, p) = 1$. Under any positive source utility $c > 0$, each $S_p$'s unique best response is $p$.

For any player $v$ and product $q$, we write $[v = q] \in \{0, 1\}$ for its indicator. All directed edges listed below have distinct endpoints and distinct sources into each target.

### 2.1 Primitives

1. **Flat `AND` / `OR` on $p_2$:** Given inputs (deduplicated to $k \ge 1$ distinct nodes $u_1, \dots, u_k$), set $\mathcal{P}(v) = \{p_2\}$, $w_{u_j v} = 1/k$ (sum $1$), and $\theta(v, p_2) = (2k-1)/(2k)$ for `AND`, or $\theta(v, p_2) = 1/(2k)$ for `OR`. Thus `AND`'s unique BR is $p_2$ iff all $u_j = p_2$ (else $t_0$), and `OR`'s unique BR is $p_2$ iff at least one $u_j = p_2$ (else $t_0$).
2. **`NOT_TO(u, x, y)` ($x \neq y \in \mathcal{P}$, requiring $y \notin \mathcal{P}(u)$ and $u \notin \{v, S_y\}$):** $\mathcal{P}(v) = \{x, y\}$, $w_{uv} = 1/2$, $w_{S_y v} = 1/4$ (sum $3/4$), $\theta(v, x) = \theta(v, y) = 1/8$. When $S_y = y$: if $u = x$, payoff is $3/8 > 1/8 > 0$ (unique BR $x$); if $u \neq x$, payoff is $-1/8 < 0 < 1/8$ (unique BR $y$). When $S_y = t_0$: unique BR is $x$ if $u = x$, else $t_0$.
3. **Flat $k$-input Muller C-element `C_k(u_1, ..., u_k)` on $p_2$ ($k \ge 2$):** Pair $(c, c_p)$ with $\mathcal{P}(c) = \mathcal{P}(c_p) = \{p_2\}$, $\theta(c, p_2) = \theta(c_p, p_2) = 1/2$; $w_{u_j c} = 1/(2k-1)$ for $j = 1, \dots, k$, $w_{c_p c} = (k-1)/(2k-1)$ (sum $1$); $w_{c c_p} = 1$. Let $s = \sum_{j=1}^k [u_j = p_2]$ and $h = [c_p = p_2]$. Then
   $$\mathrm{payoff}_c(p_2) = \frac{2s + 2(k-1)h - (2k - 1)}{2(2k - 1)} \neq 0.$$
   For $h = 0$, this is $> 0$ iff $s = k$ (all $u_j = p_2$); for $h = 1$, this is $< 0$ iff $s = 0$ (no $u_j = p_2$). In particular, `C2` ($k = 2$) has weights $1/3, 1/3, 1/3$ and threshold $1/2$.
4. **Self-synchronizing `ACK_PAIR` for stage $S \in \{A, B, D\}$:** Six nodes $(u_S, \mathrm{ack}_S, a_S, \mathrm{ac}_S, b_S, \mathrm{nack}_S)$:
   - $(u_S, \mathrm{ack}_S)$ is a flat `C_{k_S}` on $p_2$ whose $k_S$ inputs include $\mathrm{nack}_S$ plus $k_S - 1$ external inputs specified in §2.2.
   - $a_S$: $\mathcal{P}(a_S) = \{p_2, p_1\}$, edges from $u_S, \mathrm{ack}_S, \mathrm{nack}_S, \mathrm{ac}_S$ of weight $2/11$ each and from $S_{p_1}$ of weight $3/11$ (sum $1$), $\theta(a_S, p_2) = \theta(a_S, p_1) = 1/22$.
   - $\mathrm{ac}_S$: copy of $a_S$ — $\mathcal{P}(\mathrm{ac}_S) = \{p_2, p_1\}$, $w_{a_S, \mathrm{ac}_S} = 1$, $\theta(\mathrm{ac}_S, p_2) = \theta(\mathrm{ac}_S, p_1) = 1/2$.
   - $b_S = \mathrm{NOT\_TO}(\mathrm{ac}_S, p_1, p_3)$; $\mathrm{nack}_S = \mathrm{NOT\_TO}(b_S, p_3, p_2)$.
   *(Note: $a_S, \mathrm{ac}_S, b_S$ have no outgoing edges to any node outside `ACK_PAIR`$_S$. Signal convention: $\mathrm{ack}_S = p_2$ means `1` and $t_0$ means `0`; $\mathrm{nack}_S = p_2$ means `1` (`ON`) and $p_3$ means `0` (`OFF`).)*
5. **Atomic `NULL`-snapshot $Z_S$ and phase-locked C-element $(nZ_S, nZ_{S,\mathrm{cp}})$:** Given disjoint node sets $K_{0,S}, K_{3,S}$ ($|K_{3,S}| \ge 1$) with $p_3 \notin \mathcal{P}(v)$ for all $v \in K_{0,S}$, set $N_S = |K_{0,S}| + |K_{3,S}|$:
   - $Z_S$: $\mathcal{P}(Z_S) = \mathcal{P}$, $w_{v, Z_S} = 1/N_S$ for each $v \in K_{0,S} \cup K_{3,S}$ (sum $1$), $\theta(Z_S, p_0) = \theta(Z_S, p_1) = \theta(Z_S, p_2) = 1/(4N_S)$, $\theta(Z_S, p_3) = (4|K_{3,S}| - 1)/(4N_S) \in (0, 1)$.
   - $nZ_S$: $\mathcal{P}(nZ_S) = \{p_2, p_3\}$, edges from $Z_S$ ($4/13$), $\mathrm{nack}_S$ ($4/13$), $nZ_{S,\mathrm{cp}}$ ($3/13$), $S_{p_2}$ ($2/13$) (sum $1$), $\theta(nZ_S, p_2) = \theta(nZ_S, p_3) = 1/26$.
   - $nZ_{S,\mathrm{cp}}$: copy of $nZ_S$ on $\{p_2, p_3\}$ ($w = 1$, $\theta = 1/2$).

### 2.2 Wiring of the 3-Stage Ring $A \to B \to D \to A$

Write $\mathrm{prev}(A, B, D) = (D, A, B)$ and $\mathrm{nxt}(A, B, D) = (B, D, A)$.

- **Stage $A$ ($14m$ nodes):** For each $i \in \{0, \dots, m-1\}$:
  - Dual-rail `C2` register bits $(A_{i,1,c}, A_{i,1,\mathrm{cp}}) = \mathrm{C2}(D_{i,1,\mathrm{cp}}, \mathrm{nack}_B)$ and $(A_{i,0,c}, A_{i,0,\mathrm{cp}}) = \mathrm{C2}(D_{i,0,\mathrm{cp}}, \mathrm{nack}_B)$.
  - Input color casts: $A_{i,k1,1} = \mathrm{NOT\_TO}(A_{i,1,\mathrm{cp}}, p_2, p_3)$, $A_{i,k2,1} = \mathrm{NOT\_TO}(A_{i,k1,1}, p_3, p_1)$; $A_{i,k1,0} = \mathrm{NOT\_TO}(A_{i,0,\mathrm{cp}}, p_2, p_3)$, $A_{i,k2,0} = \mathrm{NOT\_TO}(A_{i,k1,0}, p_3, p_0)$.
  - **1-hot arbiter $M_i$:** $\mathcal{P}(M_i) = \{p_1, p_0\}$, $w_{A_{i,k2,1}, M_i} = w_{A_{i,k2,0}, M_i} = 1/2$ (sum $1$), $\theta(M_i, p_1) = \theta(M_i, p_0) = 1/4$.
  - Output color casts: $A_{i,mk1,1} = \mathrm{NOT\_TO}(M_i, p_1, p_3)$, $A_{i,mk2,1} = \mathrm{NOT\_TO}(A_{i,mk1,1}, p_3, p_2)$; $A_{i,mk1,0} = \mathrm{NOT\_TO}(M_i, p_0, p_3)$, $A_{i,mk2,0} = \mathrm{NOT\_TO}(A_{i,mk1,0}, p_3, p_2)$.
  - Valid indicator: $a_{i,\mathrm{val}} = \mathrm{OR}(A_{i,mk2,1}, A_{i,mk2,0})$.
  - Snapshot sets: $K_{0,A}$ collects $A_{i,1,c}, A_{i,1,\mathrm{cp}}, A_{i,0,c}, A_{i,0,\mathrm{cp}}, M_i, a_{i,\mathrm{val}}$ for all $i$ ($6m$ nodes); $K_{3,A}$ collects $A_{i,k1,1}, A_{i,k2,1}, A_{i,k1,0}, A_{i,k2,0}, A_{i,mk1,1}, A_{i,mk2,1}, A_{i,mk1,0}, A_{i,mk2,0}$ for all $i$, plus $\mathrm{nack}_A, \mathrm{nack}_B, S_{p_3}$ ($8m + 3$ nodes). Thus $N_A = 14m + 3$.

- **Stage $B$ and dual-rail circuit $C(A)$ ($7m + 5r$ nodes):**
  - Gated inputs ($i = 0, \dots, m-1$): $a_{i,1,g} = \mathrm{AND}(A_{i,mk2,1}, \mathrm{nack}_B)$, $a_{i,0,g} = \mathrm{AND}(A_{i,mk2,0}, \mathrm{nack}_B)$; wire rails $(w_{a_i}^1, w_{a_i}^0) = (a_{i,1,g}, a_{i,0,g})$.
  - Each gate $g = \mathrm{NAND}(x, y)$ in topological order: $g_{m00} = \mathrm{AND}(w_x^0, w_y^0)$, $g_{m01} = \mathrm{AND}(w_x^0, w_y^1)$, $g_{m10} = \mathrm{AND}(w_x^1, w_y^0)$, $g_{m11} = \mathrm{AND}(w_x^1, w_y^1)$ (inputs deduplicated when $x = y$), $g_1 = \mathrm{OR}(g_{m00}, g_{m01}, g_{m10})$; wire rails $(w_g^1, w_g^0) = (g_1, g_{m11})$ (5 new nodes per gate).
  - Denote $\mathrm{stop}^0 := w_{\mathrm{stop}}^0$.
  - Output registers ($i = 0, \dots, m-1$): $(B_{i,1,c}, B_{i,1,\mathrm{cp}}) = \mathrm{C2}(w_{o_i}^1, \mathrm{nack}_D)$, $(B_{i,0,c}, B_{i,0,\mathrm{cp}}) = \mathrm{C2}(w_{o_i}^0, \mathrm{nack}_D)$, and $b_{i,\mathrm{val}} = \mathrm{OR}(B_{i,1,\mathrm{cp}}, B_{i,0,\mathrm{cp}})$.
  - Snapshot sets: $K_{0,B}$ collects all $a_{i,1,g}, a_{i,0,g}$, all $g_{m00}, g_{m01}, g_{m10}, g_{m11}, g_1$, and all $B_{i,1,c}, B_{i,1,\mathrm{cp}}, B_{i,0,c}, B_{i,0,\mathrm{cp}}, b_{i,\mathrm{val}}$ ($7m + 5r$ nodes); $K_{3,B} = \{\mathrm{nack}_B, \mathrm{nack}_D, S_{p_3}\}$ ($3$ nodes). Thus $N_B = 7m + 5r + 3$.

- **Stage $D$ ($5m$ nodes):** For each $i \in \{0, \dots, m-1\}$: $(D_{i,1,c}, D_{i,1,\mathrm{cp}}) = \mathrm{C2}(B_{i,1,\mathrm{cp}}, \mathrm{nack}_A)$, $(D_{i,0,c}, D_{i,0,\mathrm{cp}}) = \mathrm{C2}(B_{i,0,\mathrm{cp}}, \mathrm{nack}_A)$, $d_{i,\mathrm{val}} = \mathrm{OR}(D_{i,1,\mathrm{cp}}, D_{i,0,\mathrm{cp}})$. $K_{0,D}$ collects these $5m$ nodes; $K_{3,D} = \{\mathrm{nack}_D, \mathrm{nack}_A, S_{p_3}\}$ ($N_D = 5m + 3$).

- **Control wiring ($3 \times 6 + 3 \times 3 + 4 = 31$ nodes):** For each $S \in \{A, B, D\}$, $u_S$ takes the pairwise-distinct inputs
  $$\mathrm{nack}_S,\; \mathrm{ack}_{\mathrm{prev}(S)},\; u_{\mathrm{prev}(S)},\; \mathrm{nack}_{\mathrm{nxt}(S)},\; nZ_S,\; nZ_{S,\mathrm{cp}}$$
  together with $\{a_{i,\mathrm{val}}\}_{i<m}$ (for $S = A$, $k_A = m + 6$), $\{\mathrm{stop}^0\} \cup \{b_{i,\mathrm{val}}\}_{i<m}$ (for $S = B$, $k_B = m + 7$), or $\{d_{i,\mathrm{val}}\}_{i<m}$ (for $S = D$, $k_D = m + 6$).

**Size and denominator check.** $|V| = 31 + 26m + 5r$. Letting $r_{\mathrm{dup}}$ be the number of `NAND` gates with $x = y$, $|E| = 33 + (3m+22) + 15 + (26m+5r+9) + 52m + (11r - 2r_{\mathrm{dup}}) = 79 + 81m + 16r - 2r_{\mathrm{dup}}$. No node has a self-loop or parallel incoming edge, every weight sum is $\le 1$, every threshold lies in $(0, 1]$, and the exact maximum denominator (attained at $\theta(Z_A, p_0)$ or $\theta(Z_B, p_0)$ since $4N_A = 56m+12 \ge 68 > \max(26, 2m+13, 4N_D)$) is $\max(56m + 12,\, 28m + 20r + 12)$. Moreover, every non-source node's threshold can be written as $\theta = q/(2^a d)$ with $q$ odd, $a \ge 1$, and $d$ the common denominator of its weights (i.e., strictly larger $2$-adic valuation $v_2$; e.g., $1/2 = (2k-1)/(2(2k-1))$ for `C_k`), so **no non-source player can ever achieve payoff $0$ on any product $p \in \mathcal{P}$** (zero ties with $t_0$).

---

## 3. Proof of Correctness

### 3.1 ($\Rightarrow$) Accepting Cycle of $C$ Gives a Strict Best-Response Cycle

Suppose $C$ has a periodic cycle $z^{(0)} \to z^{(1)} \to \dots \to z^{(L-1)} \to z^{(0)}$ ($L \ge 1$) with $\mathrm{stop}(z^{(j)}) = 0$ for all $j$. For any $z \in \{0, 1\}^m$, define the **Phase-1 anchor profile** $\sigma(z)$ by:
- $S_p = p$ for all $p \in \mathcal{P}$;
- Stage $A$ holding clean `DATA`$(z)$: for each $i$ and $b = z_i$, $A_{i,b,c} = A_{i,b,\mathrm{cp}} = p_2$, $A_{i,k1,b} = p_2$, $A_{i,k2,b} = p_b$, $M_i = p_b$, $A_{i,mk1,b} = p_b$, $A_{i,mk2,b} = p_2$, $a_{i,\mathrm{val}} = p_2$, while the opposite rail $\bar b = 1 - z_i$ has $A_{i,\bar b,c} = A_{i,\bar b,\mathrm{cp}} = t_0$ and all four `NOT_TO` nodes at $p_3$; $Z_A = nZ_A = nZ_{A,\mathrm{cp}} = p_2$; $(u_A, \mathrm{ack}_A, a_A, \mathrm{ac}_A, b_A, \mathrm{nack}_A) = (p_2, p_2, p_2, p_2, p_3, p_3)$;
- Stage $B$ and $D$ holding clean `NULL`: all nodes in $K_{0,B} \cup K_{0,D}$ at $t_0$; $Z_S = nZ_S = nZ_{S,\mathrm{cp}} = p_3$; $(u_S, \mathrm{ack}_S, a_S, \mathrm{ac}_S, b_S, \mathrm{nack}_S) = (t_0, t_0, p_1, p_1, p_1, p_2)$ for $S \in \{B, D\}$.

Starting from $\sigma(z)$, update one phase at a time to stability via strict best responses (while keeping `C(A)` paused in Phase 9 until Phase 1 of the next lap):
1. **Phase 1 ($B$ loads $C(z)$):** Since $\mathrm{nack}_B = \mathrm{nack}_D = p_2$ and $A_{i,mk2,z_i} = p_2, A_{i,mk2,\bar z_i} = p_3$, $a_{i,z_i,g} \to p_2$ (and $a_{i,\bar z_i,g}$ stays $t_0$). By induction over the DAG $C$, each wire $w$ gets $w^{w(z)} \to p_2$ while $w^{1-w(z)}$ stays $t_0$; since $\mathrm{stop}(z) = 0$, $\mathrm{stop}^0 \to p_2$. Then $B_{i,C(z)_i,c} \to p_2$, $B_{i,C(z)_i,\mathrm{cp}} \to p_2$, $b_{i,\mathrm{val}} \to p_2$; $Z_B \to p_2$ (uniquely, since $\ge 4m + 2$ neighbors play $p_2$, $0$ play $p_0, p_1$, and only $S_{p_3}$ plays $p_3$ below $|K_{3,B}| = 3$); $nZ_B \to p_2$, $nZ_{B,\mathrm{cp}} \to p_2$. Now all $k_B$ inputs of $u_B$ equal $p_2$, so $u_B \to p_2$, $\mathrm{ack}_B \to p_2$.
2. **Phase 2 ($\mathrm{nack}_B$ drops):** $a_B \to p_2$, $\mathrm{ac}_B \to p_2$, $b_B \to p_3$, $\mathrm{nack}_B \to p_3$.
3. **Phase 3 ($A$ resets to `NULL`):** With $\mathrm{nack}_B = p_3$ and $D_{i,b,\mathrm{cp}} = t_0$, every $A_{i,z_i}$ pair, cast chain, $M_i$, and $a_{i,\mathrm{val}}$ resets to `NULL` ($K_{0,A}$ all $t_0$, $K_{3,A}$ all $p_3$ since $\mathrm{nack}_A = \mathrm{nack}_B = p_3$). Thus $Z_A \to p_3$ (payoff $+1/(4N_A) > 0$), $nZ_A \to p_3$, $nZ_{A,\mathrm{cp}} \to p_3$. All $k_A$ inputs of $u_A$ are $\neq p_2$, so $u_A \to t_0$, $\mathrm{ack}_A \to t_0$.
4. **Phase 4 ($\mathrm{nack}_A$ rises):** $a_A \to p_1$, $\mathrm{ac}_A \to p_1$, $b_A \to p_1$, $\mathrm{nack}_A \to p_2$.
5. **Phase 5 ($D$ loads $C(z)$ from $B$):** With $\mathrm{nack}_A = \mathrm{nack}_D = p_2$, $D$ loads clean `DATA`$(C(z))$, $Z_D \to p_2$ ($3m+2$ votes on $p_2$), $nZ_D, nZ_{D,\mathrm{cp}} \to p_2$, $u_D, \mathrm{ack}_D \to p_2$.
6. **Phase 6 ($\mathrm{nack}_D$ drops):** $a_D, \mathrm{ac}_D \to p_2$, $b_D, \mathrm{nack}_D \to p_3$.
7. **Phase 7 ($C(A)$ and $B$ reset to `NULL`):** With $\mathrm{nack}_B = \mathrm{nack}_D = p_3$, all of $K_{0,B}$ resets to $t_0$, $K_{3,B}$ is all $p_3$, $Z_B \to p_3$, $nZ_B, nZ_{B,\mathrm{cp}} \to p_3$, $u_B, \mathrm{ack}_B \to t_0$.
8. **Phase 8 ($\mathrm{nack}_B$ rises):** $a_B, \mathrm{ac}_B, b_B \to p_1$, $\mathrm{nack}_B \to p_2$.
9. **Phase 9 ($A$ loads $C(z)$ from $D$):** With $\mathrm{nack}_B = \mathrm{nack}_A = p_2$, $A$ loads clean `DATA`$(C(z))$ (only $A_{i,C(z)_i}$ rises, so $M_i \to p_{C(z)_i}$ uniquely), $Z_A \to p_2$ (uniquely, since $5m + 2$ neighbors play $p_2$ vs.\ $\le 3m$ on each of $p_0, p_1$), $nZ_A, nZ_{A,\mathrm{cp}} \to p_2$, $u_A, \mathrm{ack}_A \to p_2$.
10. **Phase 10 ($\mathrm{nack}_A$ drops):** $a_A, \mathrm{ac}_A \to p_2$, $b_A, \mathrm{nack}_A \to p_3$. *(Note $Z_A = p_2$ remains the unique BR with $5m + 1 > 3m$ votes.)*
11. **Phase 11 ($D$ resets to `NULL`):** With $\mathrm{nack}_A = \mathrm{nack}_D = p_3$, $K_{0,D}$ resets to $t_0$, $Z_D, nZ_D, nZ_{D,\mathrm{cp}} \to p_3$, $u_D, \mathrm{ack}_D \to t_0$.
12. **Phase 12 ($\mathrm{nack}_D$ rises):** $a_D, \mathrm{ac}_D, b_D \to p_1$, $\mathrm{nack}_D \to p_2$.

The resulting profile is literally $\sigma(C(z))$. Repeating for $z = z^{(0)}, \dots, z^{(L-1)}$ returns identically to $\sigma(z^{(0)})$ in $\ge 1$ strict best-response steps, refuting $\mathsf{FBRP}$.

---

### 3.2 ($\Leftarrow$) Every Strict Best-Response Cycle Yields an Accepting Cycle of $C$

Suppose $\mathcal{G}(\mathcal{M}_C^{\mathrm{v4}})$ fails $\mathsf{FBRP}$, and fix a finite directed cycle $\xi = (s(0), s(1), \dots, s(T))$ ($T \ge 1$, $s(T) = s(0)$, extended periodically to all $t \in \mathbb{Z}$) of strict best-response moves (at each step $t \to t+1$, a single player moves to a strict best response). Because each source $S_p$ can only move $t_0 \to p$ and never $p \to t_0$, every $S_p$ is constant along $\xi$.

**Elementary hysteresis remark (copy-coupled pairs).** Let $(x, x_p)$ be a pair with $\mathcal{P}(x) = \mathcal{P}(x_p) = \{q_1, q_2\}$ (or $\{q_1\}$), $w_{x x_p} = 1$, $\theta(x_p, \cdot) = 1/2$, and suppose all inputs to $x$ other than $x_p$ are constant along $\xi$, so $\mathrm{payoff}_x(q_j) = c_j + w_h [x_p = q_j]$ with $w_h > 0$ and $c_j \neq 0$ constant (set $c_{t_0} := 0$). Suppose for contradiction that $x_p$ is non-constant on $\xi$; pick two consecutive moves of $x_p$ on $\xi$, entering $v_1$ at step $t_1$ and then entering $v_2 \neq v_1$ at step $t_2 > t_1$. At $t_1$, $x = x_p = v_1$; since $x_p$ stays $v_1$ on $[t_1, t_2 - 1]$ while $x(t_2 - 1) = v_2 \neq v_1$, $x$ must execute a strict best-response move into $v_2$ at some step in $(t_1, t_2)$ while $x_p = v_1$, which gives $c_{v_2} \ge c_{v_1} + w_h [v_1 \neq t_0]$ and $c_{v_2} \ge c_v$ for every other strategy $v$ of $x$. Immediately after $t_2$, $x = x_p = v_2$: if $v_2 \neq t_0$, then $\mathrm{payoff}_x(v_2) = c_{v_2} + w_h > c_v$ for all $v \neq v_2$, while if $v_2 = t_0$, then $c_{q_j} < 0$ for all $q_j$ (since $c_{q_j} \le 0$ and $c_{q_j} \neq 0$). In either case $v_2$ becomes the unique best response of $x$ forever, locking $x = x_p = v_2$ and contradicting periodicity of $\xi$. Hence $x_p$ (and therefore $x$) is constant along $\xi$.

#### Lemma 1 (`ACK_PAIR` strict 4-phase alternation)
Fix $S \in \{A, B, D\}$, and drop subscripts. Define $\mathrm{DOM} := \{(0,1,0), (0,1,1), (1,1,1), (1,0,1), (1,0,0), (0,0,0)\}$ and $(A, N, U) := ([\mathrm{ack} = p_2], [\mathrm{nack} = p_2], [u = p_2])$.
- **(a)** If $u, \mathrm{ack}, \mathrm{nack}$ are constant on $\xi$, then $a, \mathrm{ac}, b$ are constant on $\xi$.
- **(b)** If $\mathrm{ack}$ or $\mathrm{nack}$ is non-constant on $\xi$, then throughout $\xi$:
  1. $S_{p_1} = p_1$, $S_{p_2} = p_2$, $S_{p_3} = p_3$, and $\mathrm{nack} \in \{p_3, p_2\}$ (never $t_0$);
  2. $(A, N, U) \in \mathrm{DOM}$ at every step, and $(A, N)$ visits all four states strictly in cyclic order $(0,1) \to (1,1) \to (1,0) \to (0,0) \to (0,1)$;
  3. every transition $(0,1,0) \to (0,1,1)$ forces all $k_S - 1$ external inputs of $u$ to equal $p_2$ simultaneously, and every transition $(1,0,1) \to (1,0,0)$ forces all $k_S - 1$ external inputs of $u$ to be $\neq p_2$ simultaneously.

*Proof.*
Part (a) follows immediately from the hysteresis remark applied to $(a, \mathrm{ac})$, after which $b$'s inputs are constant.

For (b), note first by `C_k` arithmetic (§2.1.3) that $u$'s target is always in $\{\mathrm{ack}, \mathrm{nack}'\}$ where $\mathrm{nack}' = p_2$ if $\mathrm{nack} = p_2$ and $t_0$ otherwise, and $u$ moves $t_0 \to p_2$ with $\mathrm{ack} = t_0$ iff $\mathrm{nack} = p_2$ and all $k_S - 1$ external inputs equal $p_2$ (and $p_2 \to t_0$ with $\mathrm{ack} = p_2$ iff $\mathrm{nack} \neq p_2$ and all external inputs are $\neq p_2$). This establishes (3) and implies that if $\mathrm{nack}'$ is constant on $\xi$, then $\mathrm{ack}$ is constant on $\xi$ (once $\mathrm{ack}$ enters $\mathrm{nack}'$ with $u = \mathrm{nack}'$, both lock there forever). Hence $\mathrm{nack}$ is non-constant on $\xi$.

*Claim 1: $S_{p_1} = p_1$, $S_{p_2} = p_2$, $S_{p_3} = p_3$, and $a, \mathrm{ac} \in \{p_1, p_2\}$, $b \in \{p_1, p_3\}$, $\mathrm{nack} \in \{p_2, p_3\}$ along $\xi$.*
First note that if $S_{p_1} = t_0$, then $\mathrm{ac}$ cannot toggle between $p_1$ and $\neq p_1$: whenever $\mathrm{ac} = p_2$, $\mathrm{payoff}_a(p_2) \ge 3/22 > 0 > -1/22 = \mathrm{payoff}_a(p_1)$ locks $a = \mathrm{ac} = p_2$ forever; whenever $\mathrm{ac} = p_1$, $\mathrm{payoff}_a(p_1) = 3/22 > 0$ prevents $a$ from entering $t_0$, so once $\mathrm{ac}$ enters $p_1$ (with $a = p_1$) it can only stay at $p_1$ or move to $p_2$ (with $a = p_2$), where it locks forever — contradicting periodicity of $\xi$. Now suppose for contradiction that $S_{p_2} = t_0$. Then $\mathrm{nack}$ never enters $p_2$, so being non-constant on $\xi$ it stays in $\{t_0, p_3\}$ and toggles between them. Thus $\mathrm{nack}' = t_0$ is constant, so $\mathrm{ack}$ is constant; moreover $b$ must toggle between $p_3$ and $\neq p_3$, forcing $S_{p_3} = p_3$ and $b \in \{p_1, p_3\}$, forcing $\mathrm{ac}$ to toggle between $p_1$ and $\neq p_1$, hence $S_{p_1} = p_1$ by the remark above. With $\mathrm{nack} \neq p_2$ and $S_{p_1} = p_1$:
- if $\mathrm{ack} = t_0$ constantly, then $u = t_0$ constantly on $\xi$, so $\mathrm{payoff}_a(p_1) \ge 5/22 > 3/22 \ge \mathrm{payoff}_a(p_2)$, contradicting that $a$ toggles;
- if $\mathrm{ack} = p_2$ constantly, then whenever $\mathrm{ac}$ enters $p_2$ (with $a = p_2$), $\mathrm{payoff}_a(p_2) \ge 7/22 > 5/22 = \mathrm{payoff}_a(p_1)$ locks $a = \mathrm{ac} = p_2$, and whenever $\mathrm{ac}$ enters $p_1$ (with $a = p_1$), $\mathrm{payoff}_a(p_1) = 9/22 > 7/22 \ge \mathrm{payoff}_a(p_2)$ locks $a = \mathrm{ac} = p_1$, while $\mathrm{payoff}_a(p_1) \ge 5/22 > 0$ keeps $a$ out of $t_0$ — again contradicting that $\mathrm{ac}$ toggles.

Hence $S_{p_2} = p_2$. Then $\mathrm{payoff}_{\mathrm{nack}}(p_2) = 1/8 > 0$, so $\mathrm{nack}$ never moves to $t_0$; being non-constant, $\mathrm{nack} \in \{p_2, p_3\}$ takes both values on $\xi$. Thus $b$ hits $p_3$ (forcing $S_{p_3} = p_3$, so $b$ never chooses $t_0$) and $\neq p_3$ (hence $p_1$), so $b \in \{p_1, p_3\}$ takes both values. Thus $\mathrm{ac}$ hits both $p_1$ and $\neq p_1$, forcing $S_{p_1} = p_1$, so $\mathrm{payoff}_a(p_1) \ge 5/22 > 0$, preventing $a$ and $\mathrm{ac}$ from choosing $t_0$; hence $a, \mathrm{ac} \in \{p_1, p_2\}$ take both values.

*Claim 2: Lyapunov reduction on $\{0, 1\}^6$.* Encode the 6-tuple by bits $\sigma = (U, A, X, Y, W, N) := ([u=p_2], [\mathrm{ack}=p_2], [a=p_1], [\mathrm{ac}=p_1], [b=p_1], [\mathrm{nack}=p_2])$. By Claim 1, $\frac{11}{2}(\mathrm{payoff}_a(p_2) - \mathrm{payoff}_a(p_1)) = U + A + N - 2Y - \frac{1}{2}$, so the allowed transitions on $\sigma$ are: $U \to v \in \{A, N\}$; $A \to U$; $X \to 0$ if $U = A = N = 1$, $X \to 1$ if $U = A = N = 0$, else $X \to Y$; $Y \to X$; $W \to Y$; $N \to W$ (each only when changing the bit). Define
$$M(\sigma) := [A \neq 1 - X] + [X \neq Y] + [Y \neq W] + [W \neq N] + [N \neq A] \in \{1, 3, 5\}, \qquad \Phi(\sigma) := M(\sigma) + 2[A = N \neq U].$$
We check $\Delta \Phi \le 0$ on every transition:
- $Y \to X$, $W \to Y$: $Y$ (resp.\ $W$) copies its neighbor in $M$, so $\Delta M \in \{0, -2\}$ and $\Delta\Phi = \Delta M \le 0$.
- $X$ flips: copies $1 - A$ (if $U = A = N$) or $Y$ (otherwise), so $\Delta\Phi = \Delta M \in \{0, -2\}$.
- $U$ flips: if $A \neq N$ then $\Delta\Phi = 0$; if $A = N \neq U$ then $U$ becomes $A = N$, so $\Delta\Phi = -2$.
- $N \to W$: $N$ copies $W$, so $\Delta M \in \{0, -2\}$. If $A = N$ before the flip, then $A \neq N$ after, so $\Delta(2[A=N\neq U]) \le 0$ and $\Delta\Phi \le 0$. If $A \neq N$ before the flip, then $N$ flips from $1 - A$ to $A = W$, so $[W \neq N] + [N \neq A]$ drops from $2$ to $0$ ($\Delta M = -2$), while $\Delta(2[A=N\neq U]) \in \{0, +2\}$; thus $\Delta\Phi = -2$ if $U = A$ and $\Delta\Phi = 0$ if $U = 1 - A$.
- $A \to U$: so $U = 1 - A$. If $A \neq N$ before the flip, then $U = N$, so $A$ flips to $N$ ($\Delta M \in \{0, -2\}$) and $A = N = U$ after ($\Delta\Phi \le 0$). If $A = N$ before the flip, then $[A = N \neq U]$ drops $1 \to 0$ ($-2$) while flipping $A$ changes $M$ by at most $+2$, so $\Delta\Phi \le 0$.

By periodicity of $\xi$, $\Phi$ is constant along $\xi$. Since $N$ toggles, $Y$ toggles, so $X$ must transition $1 \to 0$ at some step with $Y = 1$, forcing $U = A = N = 1$ (so $(A, N, U) = (1, 1, 1) \in \mathrm{DOM}$). Immediately after that step, $A = N = U = 1$, $X = 0$, and $Y = 1$, giving $\Phi = 1 + 2(1 - W) \in \{1, 3\}$; hence $\Phi \equiv 1$ or $\Phi \equiv 3$ along $\xi$.

Now suppose $\xi$ ever takes a "reverse" $N$-flip with $A \neq N$ before the flip; by $0 \leftrightarrow 1$ complement symmetry, say $(A, N): (1, 0) \to (1, 1)$. To keep $\Delta\Phi = 0$, we must have $U = 0$ and $W = 1$, landing at $\tau = (0, 1, X, Y, 1, 1)$ with $\Phi(\tau) = 3$, hence $M(\tau) = 1$. Since $[1 \neq 1-X] + [X \neq Y] + [Y \neq 1] = 1$, we have $(X, Y) \in \{(1, 1), (0, 1), (0, 0)\}$. From $(0, 1, 1, 1, 1, 1)$, the only moves are $U \to 1$ and $A \to 0$, both yielding $\Phi = 1$. The other two lie in the 10-state set
$$R_0 := \{(U, 0, 0, Y, W, 1) : U \in \{0,1\},\, 0 \le Y \le W \le 1\} \cup \{(0,1,0,1,1,1),\, (0,1,0,0,1,1),\, (0,1,0,0,0,1),\, (1,0,0,0,0,0)\}.$$
Direct inspection of each move out of $R_0$ shows that every $\Phi$-preserving ($\Phi = 3$) move either hits $(0,1,1,1,1,1)$, flips only $U$ (leaving $A, X, Y, W, N$ fixed), or stays in $R_0$ while strictly decreasing $A + Y + W + N$:
- $(0,1,0,1,1,1)$: $U \to 1$ drops $\Phi$ to $1$; $X \to 1$ hits $(0,1,1,1,1,1)$; $A \to 0$ and $Y \to 0$ drop $A+Y+W+N$.
- $(0,1,0,0,1,1)$: $U \to 1$ drops $\Phi$ to $1$; $A \to 0$ and $W \to 0$ drop $A+Y+W+N$.
- $(0,1,0,0,0,1)$: $U \to 1$ and $N \to 0$ drop $\Phi$ to $1$; $A \to 0$ drops $A+Y+W+N$.
- $(1,0,0,0,0,0)$: $U \to 0$ and $A \to 1$ both drop $\Phi$ to $1$; no other move exists.
- $(U, 0, 0, Y, W, 1)$ ($Y \le W$): $A \to 1$ (if $U=1$) and $X \to 1$ (if $Y=W=1$) both drop $\Phi$ to $1$; $Y \to 0$ and $W \to 0$ stay in $R_0$ and drop $A+Y+W+N$; $N \to 0$ (if $Y=W=0$) drops $\Phi$ to $1$ if $U=0$ or enters $(1,0,0,0,0,0) \in R_0$ (dropping $A+Y+W+N$) if $U=1$.

Thus no cycle at constant $\Phi = 3$ passing through $\tau$ can toggle $N$, contradiction. Therefore $\xi$ never flips $N$ when $A \neq N$. Since $\xi$ visits $(A, N, U) = (1, 1, 1) \in \mathrm{DOM}$, and the only transitions from $\mathrm{DOM}$ to $\{0,1\}^3 \setminus \mathrm{DOM}$ are $(1,0,0) \xrightarrow{N} (1,1,0)$ and $(0,1,1) \xrightarrow{N} (0,0,1)$ (both forbidden), $(A, N, U) \in \mathrm{DOM}$ everywhere on $\xi$. Inside $\mathrm{DOM}$ with reverse $N$-flips forbidden, $(A, N)$ transitions exclusively along $(0,1) \to (1,1) \to (1,0) \to (0,0) \to (0,1)$, visiting all four states since $N$ toggles. $\square$

*(Remark: $\mathrm{ACK\_PAIR}$ has two toggling SCCs, of sizes 12 ($\Phi \equiv 1$, normal 1-wave) and 20 ($\Phi \equiv 3$, 3-wave); Lemma 1 holds on both, verified exhaustively across all $8 \times 324 = 2592$ states in `verify.py` A5.)*

#### Lemma 2 (Unique 12-phase global clock)
On $\xi$, all three pairs $(\mathrm{ack}_S, \mathrm{nack}_S)$ ($S \in \{A, B, D\}$) are non-constant, and $((A_A, N_A), (A_B, N_B), (A_D, N_D))$ cycles strictly through the 12 phases (indices mod 12):

| Ph | $(A_A, N_A)$ | $(A_B, N_B)$ | $(A_D, N_D)$ | Active stage | Ph | $(A_A, N_A)$ | $(A_B, N_B)$ | $(A_D, N_D)$ | Active stage |
|---:|:---:|:---:|:---:|:---|---:|:---:|:---:|:---:|:---|
| **1** | $(1,0)$ | $(0,1)$ | $(0,1)$ | $B$ loads | **7** | $(0,1)$ | $(1,0)$ | $(1,0)$ | $B$ resets |
| **2** | $(1,0)$ | $(1,1)$ | $(0,1)$ | $\mathrm{nack}_B \downarrow$ | **8** | $(0,1)$ | $(0,0)$ | $(1,0)$ | $\mathrm{nack}_B \uparrow$ |
| **3** | $(1,0)$ | $(1,0)$ | $(0,1)$ | $A$ resets | **9** | $(0,1)$ | $(0,1)$ | $(1,0)$ | $A$ loads |
| **4** | $(0,0)$ | $(1,0)$ | $(0,1)$ | $\mathrm{nack}_A \uparrow$ | **10** | $(1,1)$ | $(0,1)$ | $(1,0)$ | $\mathrm{nack}_A \downarrow$ |
| **5** | $(0,1)$ | $(1,0)$ | $(0,1)$ | $D$ loads | **11** | $(1,0)$ | $(0,1)$ | $(1,0)$ | $D$ resets |
| **6** | $(0,1)$ | $(1,0)$ | $(1,1)$ | $\mathrm{nack}_D \downarrow$ | **12** | $(1,0)$ | $(0,1)$ | $(0,0)$ | $\mathrm{nack}_D \uparrow$ |

Moreover, in each odd phase, the active stage $S$ enters with $U_S = A_S$, performs at least one transition $U_S: 0 \to 1$ (Phases 1, 5, 9) or $1 \to 0$ (Phases 3, 7, 11) before leaving to the next phase, while the two inactive stages keep their $(A, N, U)$ triples completely unchanged.

*Proof.*
*Case 1: All three $(\mathrm{ack}_S, \mathrm{nack}_S)$ are constant on $\xi$.* For every register bit $(S_{i,b,c}, S_{i,b,\mathrm{cp}})$, since $\mathrm{nack}_{\mathrm{nxt}(S)}$ is constant, $S_{i,b,\mathrm{cp}}$ is constant on $\xi$ (if $\mathrm{nack} = p_2$, once $S_{i,b,\mathrm{cp}}$ enters $p_2$ with $S_{i,b,c} = p_2$, both lock at $p_2$ since $2/3 - 1/2 = 1/6 > 0$; if $\mathrm{nack} \neq p_2$, once $S_{i,b,\mathrm{cp}}$ enters $t_0$ with $S_{i,b,c} = t_0$, both lock at $t_0$ since $1/3 - 1/2 = -1/6 < 0$). Removing all edges leaving these constant copy nodes leaves the entire set of $S_{i,b,c}$ nodes, stage-$A$ casts/$M_i$/$a_{i,\mathrm{val}}$, stage-$B$ $C(A)$/$b_{i,\mathrm{val}}$, stage-$D$ $d_{i,\mathrm{val}}$, and $Z_A, Z_B, Z_D$ as a DAG fed solely by constant inputs; hence all of these nodes are constant on $\xi$. By the hysteresis remark, $(nZ_S, nZ_{S,\mathrm{cp}})$ is constant for every $S$. Now every input of $u_S$ except $u_{\mathrm{prev}(S)}$ is constant. By `C_k` arithmetic, $u_S$ is either constant or equals a monotone copy of $u_{\mathrm{prev}(S)}$, the latter occurring only if $A_{\mathrm{prev}(S)} = 1 - A_S$. Since $3$ is odd, $A_D \neq A_A \neq A_B \neq A_D$ is impossible; hence at least one $u_S$ is constant, forcing all three $u_A, u_B, u_D$ to be constant. By Lemma 1(a), all $a_S, \mathrm{ac}_S, b_S$ are also constant, contradicting $T \ge 1$ (no player ever moves on $\xi$).

*Case 2: At least one $(\mathrm{ack}_S, \mathrm{nack}_S)$ is non-constant on $\xi$.* By Lemma 1(b), $u_S$ executes both $(0,1,0) \to (0,1,1)$ (requiring $\mathrm{ack}_{\mathrm{prev}(S)} = p_2$ and $\mathrm{nack}_{\mathrm{nxt}(S)} = p_2$) and $(1,0,1) \to (1,0,0)$ (requiring $\mathrm{ack}_{\mathrm{prev}(S)} = t_0$ and $\mathrm{nack}_{\mathrm{nxt}(S)} \neq p_2$). Applying Lemma 1(b) to all three stages, every stage's $(A_S, N_S, U_S)$ lies in $\mathrm{DOM}$ and executes all four $(A_S, N_S)$ phases. Relabel $\mathrm{DOM}$ as $\{0, 1, 2, 3, 4, 5\}$ via
$$0=(0,1,0),\quad 1=(0,1,1),\quad 2=(1,1,1),\quad 3=(1,0,1),\quad 4=(1,0,0),\quad 5=(0,0,0).$$
By Lemma 1(b)(2–3) and the inputs $\mathrm{ack}_{\mathrm{prev}(S)}, u_{\mathrm{prev}(S)}, \mathrm{nack}_{\mathrm{nxt}(S)}$ of $u_S$, the triple $(x_0, x_1, x_2) \in \{0,\dots,5\}^3$ (indexing $A, B, D$ mod 3) can only perform single-coordinate moves:
- $x_i: 0 \to 1$ only if $x_{i-1} \in \{2, 3\}$ (i.e.\ $A_{i-1} = U_{i-1} = 1$) and $x_{i+1} \in \{0, 1, 2\}$ (i.e.\ $N_{i+1} = 1$);
- $x_i: 1 \to 0$, $1 \to 2$, $2 \to 3$;
- $x_i: 3 \to 4$ only if $x_{i-1} \in \{5, 0\}$ (i.e.\ $A_{i-1} = U_{i-1} = 0$) and $x_{i+1} \in \{3, 4, 5\}$ (i.e.\ $N_{i+1} = 0$);
- $x_i: 4 \to 3$, $4 \to 5$, $5 \to 0$.

Notice the 6-fold symmetry $\rho(x_0, x_1, x_2) := (x_2 + 3,\, x_0 + 3,\, x_1 + 3) \bmod 6$ preserves all transition rules. Let $\mathcal{K}_{18}$ be the 18-state orbit of $\{(0, 0, 3), (1, 0, 3), (2, 0, 3)\}$ under $\rho$, i.e., the cycle of 12 phases with each odd phase split into two $U_S$-states (e.g.\ $(3,0,0) \leftrightarrow (3,1,0) \to (3,2,0) \to (3,3,0) \leftrightarrow (4,3,0) \to \cdots$). Checking the three base states verifies $\mathcal{K}_{18}$ is **forward-closed**:
- $(0, 0, 3)$: $x_0: 0 \to 1$ gives $(1, 0, 3) \in \mathcal{K}_{18}$; $x_1: 0 \to 1$ blocked ($x_0 = 0 \notin \{2,3\}$); $x_2: 3 \to 4$ blocked ($x_0 = 0 \notin \{3,4,5\}$).
- $(1, 0, 3)$: $x_0 \in \{0, 2\}$ stays in $\mathcal{K}_{18}$; $x_1$ blocked ($x_0 = 1$); $x_2$ blocked ($x_0 = 1$).
- $(2, 0, 3)$: $x_0: 2 \to 3$ gives $(3, 0, 3) = \rho^{-1}(0, 0, 3) \in \mathcal{K}_{18}$; $x_1$ blocked ($x_2 = 3 \notin \{0,1,2\}$); $x_2$ blocked ($x_0 = 2 \notin \{3,4,5\}$).

Finally, along $\xi$, stage $A$ must execute $x_0: 0 \to 1$, landing in $\{1\} \times \{0, 1, 2\} \times \{2, 3\} \subseteq \{0, 1, 2, 3\}^3$. No move other than $3 \to 4$ can exit $\{0, 1, 2, 3\}^3$, and a state $x \in \{0, 1, 2, 3\}^3$ admits $x_i: 3 \to 4$ only if $x_{i-1} = 0$ and $x_{i+1} = 3$, i.e.\ $x \in \{(0, 3, 3), (3, 0, 3), (3, 3, 0)\} \subset \mathcal{K}_{18}$. Because stage $A$ must subsequently visit $4$, $\xi$ must exit $\{0, 1, 2, 3\}^3$, hence enters $\mathcal{K}_{18}$. By forward-closedness of $\mathcal{K}_{18}$ and periodicity of $\xi$, $\xi$ stays inside $\mathcal{K}_{18}$ at every step. $\square$

#### Lemma 3 (Atomic full-stage `NULL` snapshot on every lap)
For every $S \in \{A, B, D\}$, whenever $Z_S$ moves into $p_3$ at step $t \to t+1$, every $v \in K_{0,S}$ has $v(t) = t_0$ and every $v \in K_{3,S}$ has $v(t) = p_3$ (and likewise at $t+1$). Consequently, on every lap of the 12-phase cycle $\xi$, $Z_A$ moves into $p_3$ during **Phase 3** (before $U_A: 1 \to 0$), $Z_B$ moves into $p_3$ during **Phase 7** (before $U_B: 1 \to 0$), and $Z_D$ moves into $p_3$ during **Phase 11** (before $U_D: 1 \to 0$).

*Proof.*
If $Z_S$ moves into $p_3$ at $t \to t+1$, then $\mathrm{payoff}_{Z_S}(p_3) > 0$ (strictly beating $t_0$). Since $p_3 \notin \mathcal{P}(v)$ for all $v \in K_{0,S}$, $\sum_{v \in K_{3,S}} [v(t) = p_3] > |K_{3,S}| - 1/4$, so every $v \in K_{3,S}$ has $v(t) = p_3$ and $\mathrm{payoff}_{Z_S}(p_3) = 1/(4N_S)$. If any $v \in K_{0,S}$ played $p \in \{p_0, p_1, p_2\}$ at $t$, then $\mathrm{payoff}_{Z_S}(p) \ge 1/N_S - 1/(4N_S) = 3/(4N_S) > 1/(4N_S)$, contradicting that $p_3$ is a best response. Hence every $v \in K_{0,S}$ has $v(t) = t_0$.

Next, check the transition rule of $(nZ_S, nZ_{S,\mathrm{cp}})$ when $S_{p_2} = p_2$ and $\mathrm{nack}_S \in \{p_2, p_3\}$ (guaranteed by Lemma 1(b)). For any $Z_S \in \{t_0, p_0, p_1, p_2, p_3\}$, $nZ_S$ always has at least one product of payoff $\ge 2/13 - 1/26 = 3/26 > 0$ (namely $p_2$), so $nZ_S$ never moves to $t_0$. Since $nZ_{S,\mathrm{cp}}$ toggles along $\xi$ (required for $u_S$ to transition both $0 \to 1$ and $1 \to 0$), $nZ_S$ also toggles, so $nZ_S, nZ_{S,\mathrm{cp}} \in \{p_2, p_3\}$ everywhere on $\xi$. Writing $z := [Z_S \neq p_3]$, $n := [\mathrm{nack}_S = p_2]$, $h := [nZ_{S,\mathrm{cp}} = p_2]$, and $\delta := [Z_S = p_2] \in \{0, z\}$, we have
$$13\bigl(\mathrm{payoff}_{nZ_S}(p_2) - \mathrm{payoff}_{nZ_S}(p_3)\bigr) = (4\delta + 4n + 3h + 2) - (4(1-z) + 4(1-n) + 3(1-h)) = 4\delta + 4z + 8n + 6h - 9.$$
- If $z = n = 1$ (so $\delta \ge 0$): $\ge 3 + 6h > 0 \implies$ unique BR $p_2$.
- If $z = n = 0$ (so $\delta = 0$): $6h - 9 < 0 \implies$ unique BR $p_3$.
- If $z = 0, n = 1$ ($\delta = 0$): $6h - 1$ ($> 0$ iff $h = 1$) $\implies$ unique BR equals $nZ_{S,\mathrm{cp}}$.
- If $z = 1, n = 0$ ($\delta \in \{0, 1\}$): $4\delta + 6h - 5$ ($> 0$ iff $h = 1$, since $4 \cdot 1 - 5 = -1 < 0$ and $0 + 6 - 5 = +1 > 0$) $\implies$ unique BR equals $nZ_{S,\mathrm{cp}}$.

Thus $(nZ_S, nZ_{S,\mathrm{cp}})$ is the exact Muller C-element $\mathrm{C2}([Z_S \neq p_3], [\mathrm{nack}_S = p_2])$ on $\{p_2, p_3\}$.

By cyclic symmetry, consider $S = A$ on any lap, and let $d_{\mathrm{prev}}$ be a $U_A: 1 \to 0$ transition in the preceding Phase 3 (which exists by Lemma 2), $r$ a $U_A: 0 \to 1$ transition in Phase 9, and $d$ the first $U_A: 1 \to 0$ transition in Phase 3 of the following lap.
1. At $d_{\mathrm{prev}}$ (in Phase $3_{\mathrm{prev}}$), since both $nZ_A$ and $nZ_{A,\mathrm{cp}}$ feed $u_A$, we have $nZ_A = nZ_{A,\mathrm{cp}} = p_3$. Throughout Phases $3_{\mathrm{prev}}$ and $4_{\mathrm{prev}}$, $\mathrm{nack}_A = p_3$ ($n = 0$), so $nZ_A$ cannot switch $p_3 \to p_2$; hence $nZ_A = nZ_{A,\mathrm{cp}} = p_3$ holds upon entering Phase $5_{\mathrm{prev}}$.
2. At $r$ (in Phase $9$), $nZ_A = nZ_{A,\mathrm{cp}} = p_2$. Thus $nZ_A$ must first transition $p_3 \to p_2$ (while $nZ_{A,\mathrm{cp}} = p_3$) at some step $t_0 \to t_0 + 1$ in Phases $5_{\mathrm{prev}}, \dots, 9$ before $r$, forcing $Z_A(t_0) \neq p_3$ and hence $Z_A(t_0 + 1) \neq p_3$. Moreover, throughout Phases $9$ and $10$, $\mathrm{nack}_A = p_2$ ($n = 1$), so $nZ_A = nZ_{A,\mathrm{cp}} = p_2$ holds upon entering Phase $11$.
3. At $d$ (in Phase $3'$), $nZ_A = nZ_{A,\mathrm{cp}} = p_3$. Thus $nZ_A$ must first transition $p_2 \to p_3$ (while $nZ_{A,\mathrm{cp}} = p_2$) at some step $t_1 \to t_1 + 1$ with $t_1 < d$ in Phases $11, 12, 1', 2', 3'$, forcing $Z_A(t_1) = p_3$.
4. Hence $Z_A$ must transition from $\neq p_3$ into $p_3$ at some step $t_s \to t_s + 1$ with $t_0 + 1 \le t_s < t_1 < d$. Because $\mathrm{nack}_A, \mathrm{nack}_B \in K_{3,A}$, at $t_s$ we must have $\mathrm{nack}_A = \mathrm{nack}_B = p_3$, i.e.\ $N_A = N_B = 0$. Checking the 12-phase table across Phases $5_{\mathrm{prev}}, \dots, 12, 1', 2', 3'$, the **only** phase with $N_A = N_B = 0$ is **Phase $3'$**. Thus $t_s$ lies strictly inside Phase $3'$, before $d$. $\square$

#### Lemma 4 (Faithful simulation of $C$)
For every lap $\ell \in \mathbb{Z}$ of $\xi$, Phase 9 of lap $\ell$ uniquely determines a state $z^{(\ell)} \in \{0, 1\}^m$ such that $\mathrm{stop}(z^{(\ell)}) = 0$ and $z^{(\ell + 1)} = C(z^{(\ell)})$.

*Proof.*
By Lemma 1(b), $S_{p_1} = p_1, S_{p_2} = p_2, S_{p_3} = p_3$ throughout $\xi$ (note $S_{p_0} \in \{t_0, p_0\}$ may be either on or off; both cases work seamlessly below). Fix any lap $\ell$, and denote its phases by $1, \dots, 12$ and lap $\ell + 1$'s phases by $1', \dots, 12'$.

1. **Stage `NULL` locks:**
   - By Lemma 3, $Z_A$ enters $p_3$ at some $t_A$ in Phase 3, so every node of $K_{0,A}$ is $t_0$ and every node of $K_{3,A}$ is $p_3$ at $t_A$. Throughout $[t_A, \text{end of Phase 8}]$, $\mathrm{nack}_B = p_3$, so no `C2` latch $A_{i,b,c}$ can rise (payoff $\le 1/3 - 1/2 = -1/6 < 0$), and inductively along the acyclic chain $A_{i,b,\mathrm{cp}} \to A_{i,k1,b} \to A_{i,k2,b} \to M_i \to A_{i,mk1,b} \to A_{i,mk2,b} \to a_{i,\mathrm{val}}$ (note $A_{i,k2,0}$ gets $3/8$ on $p_3$, strictly beating both $1/8$ and $-1/8$ on $p_0$ regardless of $S_{p_0}$), **all of $K_{0,A}$ stays $t_0$ and all $8m$ `NOT_TO` nodes of stage $A$ stay $p_3$ through the end of Phase 8**.
   - Similarly, $Z_B$ enters $p_3$ at $t_B$ in Phase 7, so all of $K_{0,B}$ is $t_0$ at $t_B$. On $[t_B, \text{end of Phase 8}]$, $\mathrm{nack}_B = p_3$ keeps all $a_{i,b,g} = t_0$, so by DAG induction **all of $C(A)$ stays $t_0$ through the end of Phase 8**. On $[t_B, \text{end of Phase 12}]$, $\mathrm{nack}_D = p_3$ keeps **all $B_{i,b,c}, B_{i,b,\mathrm{cp}}, b_{i,\mathrm{val}} = t_0$ through the end of Phase 12**.
   - Similarly, $Z_D$ enters $p_3$ at $t_D$ in Phase 11, and $\mathrm{nack}_A = p_3$ on $[t_D, \text{end of Phase } 4']$ keeps **all $D_{i,b,c}, D_{i,b,\mathrm{cp}}, d_{i,\mathrm{val}} = t_0$ through the end of Phase $4'$**.

2. **1-hot locking of $A$ in Phase 9 (defining $z^{(\ell)}$):** At the start of Phase 9, stage $A$ is completely `NULL`. By Lemma 2, $u_A$ executes $0 \to 1$ at some step $r_A$ in Phase 9, forcing $a_{i,\mathrm{val}}(r_A) = p_2$ for every $i$. Tracing backwards from $a_{i,\mathrm{val}}(r_A) = p_2$ through $A_{i,mk2,b}$ and $A_{i,mk1,b}$, $M_i$ must leave $t_0$ before $r_A$. Let $\tau_i$ be the **first** step in Phase 9 at which $M_i$ leaves $t_0$, say $M_i(\tau_i) = p_b$ with $b \in \{0, 1\}$, and set $z_i^{(\ell)} := b$.
   - At $\tau_i - 1$, $A_{i,k2,b} = p_b$ (which also forces $S_{p_b} = p_b$, valid throughout $\xi$).
   - Since $A_{i,k2,b} = A_{i,k1,b} = p_3$ and $A_{i,b,\mathrm{cp}} = A_{i,b,c} = t_0$ at the start of Phase 9, tracing backwards inside Phase 9 gives steps $s_2 < s_3 < s_4 < \tau_i$ (all in Phase 9) at which $A_{i,b,\mathrm{cp}}$ moves $t_0 \to p_2$ (with $A_{i,b,c} = p_2$), then $A_{i,k1,b}$ moves $p_3 \to p_2$, then $A_{i,k2,b}$ moves $p_3 \to p_b$.
   - Throughout $[s_2, \text{end of Phase } 2']$, $\mathrm{nack}_B = p_2$ holds continuously (Lemma 2). Hence $A_{i,b,c}$ and $A_{i,b,\mathrm{cp}}$ receive payoff $\ge 2/3 - 1/2 = +1/6 > 0$ and remain $p_2$; hence $A_{i,k1,b}$ stays $p_2$ on $[s_3, \text{end of Phase } 2']$; hence $A_{i,k2,b}$ stays $p_b$ on $[s_4, \text{end of Phase } 2']$ (since $S_{p_b} = p_b$).
   - Consequently, on all of $[\tau_i, \text{end of Phase } 2']$, $M_i$ gets payoff $1/2 - 1/4 = +1/4$ from $p_b$, while $p_{1-b}$ yields at most $+1/4$ (even if $A_{i,k2,1-b}$ also reaches $p_{1-b}$) and $t_0$ yields $0$. Because strict improvement is required, **$M_i$ stays identically $p_b$ throughout $[\tau_i, \text{end of Phase } 2']$**.
   - Thus $M_i$ never plays $p_{1-b}$ on $[\text{start of Phase 9}, \text{end of Phase } 2']$, so $A_{i,mk1,1-b} = A_{i,mk2,1-b} = p_3$ throughout $[\text{start of Phase 9}, \text{end of Phase } 2']$.

3. **Circuit evaluation of $C(z^{(\ell)})$ and $\mathrm{stop}(z^{(\ell)}) = 0$:** Write $z := z^{(\ell)}$ and $\bar b_i := 1 - z_i$. The gated input $a_{i,\bar b_i,g} = \mathrm{AND}(A_{i,mk2,\bar b_i}, \mathrm{nack}_B)$ starts at $t_0$ at the start of Phase 9, sees $A_{i,mk2,\bar b_i} = p_3$ throughout Phases $9, \dots, 2'$, and sees $\mathrm{nack}_B = p_3$ throughout Phases $3', \dots, 8'$. Therefore $a_{i,\bar b_i,g} = t_0$ continuously on $[\text{start of Phase 9}, \text{end of Phase } 8']$. Since every node of $C(A)$ starts at $t_0$ at the start of Phase 9 and each `NAND` gate uses monotone `AND`/`OR` minterms on $p_2$, structural induction shows that for every wire $w$ of $C$, the off-rail $w^{1 - w(z)}$ remains $t_0$ continuously on $[\text{start of Phase 9}, \text{end of Phase } 8']$.
   - In Phase $1'$, $u_B$ executes $0 \to 1$ at some $r_B$, forcing $\mathrm{stop}^0(r_B) = p_2$. Since $\mathrm{stop}^{1 - \mathrm{stop}(z)}(r_B) = t_0$, we must have **$\mathrm{stop}(z) = 0$**.

4. **Off-rail propagation $B \to D \to A$ (giving $z^{(\ell + 1)} = C(z)$):** Fix any $i$ and set $\bar y_i := 1 - C(z)_i$.
   - $B_{i,\bar y_i,c}, B_{i,\bar y_i,\mathrm{cp}}$ start at $t_0$ at the start of Phase $1'$, see $w_{o_i}^{\bar y_i} = t_0$ throughout Phases $1', \dots, 8'$, and see $\mathrm{nack}_D = p_3$ throughout Phases $7', \dots, 12'$; hence $B_{i,\bar y_i,\mathrm{cp}} = t_0$ continuously throughout Phases $1', \dots, 12'$.
   - $D_{i,\bar y_i,c}, D_{i,\bar y_i,\mathrm{cp}}$ start at $t_0$ at the start of Phase $5'$, and see $B_{i,\bar y_i,\mathrm{cp}} = t_0$ throughout Phases $5', \dots, 12'$; hence $D_{i,\bar y_i,\mathrm{cp}} = t_0$ continuously throughout Phases $5', \dots, 12'$ (in particular, throughout all of Phase $9'$).
   - Applying Step 2 to lap $\ell + 1$ (note $t_{A'}$ in Phase $3'$ locked stage $A$ at `NULL` through the end of Phase $8'$) yields $z^{(\ell + 1)} \in \{0, 1\}^m$. For each $i$, the backward step $s'_2$ in Phase $9'$ where $A_{i,b',\mathrm{cp}}$ ($b' := z_i^{(\ell+1)}$) moved $t_0 \to p_2$ gives $A_{i,b',c}(s'_2 - 1) = p_2$, and the first step $s'_1 < s'_2$ in Phase $9'$ where $A_{i,b',c}$ moved $t_0 \to p_2$ (with $A_{i,b',\mathrm{cp}} = t_0$) requires $D_{i,b',\mathrm{cp}}(s'_1 - 1) = p_2$ with $s'_1 - 1$ inside Phase $9'$. Since $D_{i,\bar y_i,\mathrm{cp}} = t_0$ throughout Phase $9'$, we must have $z_i^{(\ell + 1)} = C(z)_i$.

Therefore $z^{(0)}, z^{(1)}, z^{(2)}, \dots$ is an infinite trajectory of $C$ with $\mathrm{stop}(z^{(\ell)}) = 0$ for all $\ell \ge 0$, proving $C \in \text{\texttt{CIRCUIT-CYCLE}}$. $\blacksquare$

---

## 4. Exact Verification & Adversarial Test Log

Command: `.venv/bin/python -B -W error -u targets/simon-apt-1211.5938-fbrp-pspace/verify.py` (exit `0`, `21s`).

### What `verify.py` checks
- **AST audit:** rejects any `float` literal, `/`, `//`, `assert`, or `rng.random()`.
- **Exact exhaustive finite-state checks (A1–A12, pure `fractions.Fraction`):**
  - `A1`: flat `C_k` algebra for $k = 2, \dots, 15$ (zero ties, exact rise/drop).
  - `A2–A4`: `C2` register bit, 1-hot arbiter $M_i$ (all 27/45 triples), atomic snapshot $Z_S$ for $(|K_0|, |K_3|) \in \{(1,1),(2,1),(1,2),(2,2),(3,2),(2,3)\}$.
  - `A5`: `ACK_PAIR` Tarjan SCC over all $8 \times 324 = 2592$ states (fixed-$E$ DAG, frozen-$(u, \mathrm{ack}, \mathrm{nack})$ DAG, zero toggling SCCs when any source in $\{S_{p_1}, S_{p_2}, S_{p_3}\}$ is $t_0$, toggling SCCs of sizes `[12, 20]` when all three are on, `DOM` invariant, $\mathrm{nack} \in \{p_2, p_3\}$, strict 4-cycle $(0,1) \to (1,1) \to (1,0) \to (0,0) \to (0,1)$, $u = t_0$ on $(0,0)\to(0,1)$, $u = p_2$ on $(1,1)\to(1,0)$).
  - `A6`: $(nZ_S, nZ_{S,\mathrm{cp}})$ DAG over all 45 fixed-input triples $\times$ 9 states, plus exact `C2` truth table on all 40 states.
  - `A7`: constant $(\mathrm{ack}, \mathrm{nack}, \mathrm{extra}) \implies (u_A, u_B, u_D)$ DAG across all $1728$ configs.
  - `A8`: 3-`ACK_PAIR` skeleton over all $6^3 = 216$ states: unique toggling SCC $\mathcal{K}_{18}$ (size `18`, forward-closed, exact 12-phase cycle).
  - `A9`: joint $(\mathcal{K}_{18}, nZ_S, nZ_{S,\mathrm{cp}}, Z_S, \mathrm{flushed})$ over all $18 \times 9 \times 2 \times 2 = 648$ states for all 3 stages $S \in \{A, B, D\}$: unique toggling SCC of size `47`, `0` violations of strict in-phase `NULL` flush before $u_S: 1 \to 0$ (Phases 3, 7, 11).
  - `A10`: exhaustive BFS of the **real** 15-node $A_0 + a_{0,1,g} + a_{0,0,g}$ subsystem on `g5_halt` under arbitrarily oscillating $(D_{0,1,\mathrm{cp}}, D_{0,0,\mathrm{cp}})$ and one-way $\mathrm{nack}_B: p_2 \to p_3$: `1249` states ($S_{p_0} = p_0$) and `540` states ($S_{p_0} = t_0$) with `EVER_BOTH = 0`; faithful 1-hot $D \in \{0,1\}$ BFS (`46, 16, 46, 46` states) with `WRONG_RAIL = 0`.
  - `A11–A12`: `ACK_PAIR` encapsulation (no external reader of $a_S, \mathrm{ac}_S, b_S$; $Z_S$ avoids internal nodes), real-`SNG` edge/threshold match against A5/A6 tables, no zero-payoff product across 200 random full states, and $\Delta\Phi \le 0$ verified across all 64 Boolean `ACK_PAIR` states.
- **Exact `Fraction` ($\Rightarrow$) cycle replays** (bit-for-bit anchor closure + strict payoff inequality + exact 12-phase ordering on every single step): `g0_id` ($r=0$), `g0_const1_s0off` (with $S_{p_0} = t_0$), `g1_toggle`, `g2_accept` (2-bit 3-cycle), `g6_disconn` (disconnected bit), `g3_3bit` (3-bit 4-cycle).
- **Adversarial halting-circuit battery** (exact integer-scaled fast path cross-checked against `Fraction` on 40 random states per circuit; clean random, 1–6 frozen-node random with 50% `BOTH` injection, all single-node freeze sweeps under both 1-wave and twisted 3-wave `ACK_PAIR` initializations with `BOTH` in $D$, exhaustive `2004`-case pairwise critical-node freeze sweep on `g5_halt`, and 300 biased slow-$Z$/$nZ$/$M$ runs per circuit): `0` cycles and `0` timeouts across all 7 halting circuits (`g5_halt`, `g_hd`, `g0_simple_halt`, `g4_id_halt`, `g7_disconn_halt`, `g8_2bit_delay`, `g9_3bit_halt`), plus `280/280` Nash terminations on frozen `g1_toggle` and `const_util` invariance checks.

### Verbatim stdout
```text
LEMMAS=ALL_PASS | A0_BFS=(1249, 540, 46, 16, 46, 46)
CYCLES: g0=(57, 160, 68, 84, [(0,), (0,)]) g0_1=(72, 204, 100, 92, [(1,), (1,)]) g1=(72, 204, 100, 186, [(0,), (1,), (0,)]) g2=(123, 359, 228, 416, [(0, 0), (1, 0), (0, 1), (0, 0)]) g6=(103, 299, 148, 254, [(0, 0), (0, 1), (0, 0)]) g3=(134, 398, 196, 640, [(0, 0, 0), (1, 0, 0), (0, 1, 0), (1, 1, 0), (0, 0, 0)])
G5_HALT=(67, 80, {'nash': 1000, 'cycle': 0, 'timeout': 0}, {'nash': 1500, 'cycle': 0, 'timeout': 0}, 340, 2004, {'nash': 300, 'cycle': 0, 'timeout': 0})
G_HD=(93, 124, {'nash': 500, 'cycle': 0, 'timeout': 0}, {'nash': 800, 'cycle': 0, 'timeout': 0}, 462, 0, {'nash': 300, 'cycle': 0, 'timeout': 0})
G0_SIMPLE_HALT=(62, 68, {'nash': 400, 'cycle': 0, 'timeout': 0}, {'nash': 600, 'cycle': 0, 'timeout': 0}, 320, 0, {'nash': 300, 'cycle': 0, 'timeout': 0})
G4_ID_HALT=(67, 80, {'nash': 400, 'cycle': 0, 'timeout': 0}, {'nash': 600, 'cycle': 0, 'timeout': 0}, 340, 0, {'nash': 300, 'cycle': 0, 'timeout': 0})
G7_DISCONN_HALT=(88, 124, {'nash': 300, 'cycle': 0, 'timeout': 0}, {'nash': 500, 'cycle': 0, 'timeout': 0}, 442, 0, {'nash': 300, 'cycle': 0, 'timeout': 0})
G8_2BIT_DELAY=(118, 208, {'nash': 300, 'cycle': 0, 'timeout': 0}, {'nash': 500, 'cycle': 0, 'timeout': 0}, 562, 0, {'nash': 300, 'cycle': 0, 'timeout': 0})
G9_3BIT_HALT=(179, 376, {'nash': 200, 'cycle': 0, 'timeout': 0}, {'nash': 300, 'cycle': 0, 'timeout': 0}, 824, 0, {'nash': 300, 'cycle': 0, 'timeout': 0})
G1_FREEZES=280/280
ALL_V4_CHECKS_PASSED
```
