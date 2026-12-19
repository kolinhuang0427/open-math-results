# The Complement of $L_1$ Is Context-Free (Resolution of Say–Yakaryılmaz `1105.0165` Open Problem 1)

**Target:** `say-yakaryilmaz-1105.0165-l1-complement` (A. C. Cem Say and Abuzer Yakaryılmaz, *"Quantum counter automata"*, `arXiv:1105.0165v2`, 9 Sep 2011 / *Int. J. Found. Comput. Sci.* 23(5):1099–1114, 2012, `doi:10.1142/S012905411250013X`; Section 3, Open Problem 1: *"Is the complement of $L_1$ context-free?"*).
**Verifier:** `verify.py` (100% exact `int` + `fractions.Fraction`, zero floats).

---

## Definitions (verbatim from `arXiv:1105.0165v2`, Fig. 1)

Let $\Sigma := \{a, b, 0, 1, 2, 3, 4, 5\}$, $\Sigma_a := \{a, 0, 1, 2\}$, and $\Sigma_b := \{b, 3, 4, 5\}$. For any subalphabet $\Sigma' \subseteq \Sigma$, let $h_{\Sigma'} : \Sigma^* \to (\Sigma')^*$ be the erasing homomorphism preserving symbols of $\Sigma'$ and mapping symbols of $\Sigma \setminus \Sigma'$ to $\varepsilon$. For $w \in \Sigma^*$ and $\sigma \in \Sigma$, write $|w|_\sigma := |h_{\{\sigma\}}(w)|$.

Define:
$$\begin{aligned}
L_{a,1} &:= \bigl\{w \in \Sigma^* \mid h_{\Sigma_a}(w) = xay,\; x \in \{0,1\}^*,\; y \in \{2\}^*,\; |x|_0 = |x|_1\bigr\}, \\
L_{a,2} &:= \bigl\{w \in \Sigma^* \mid h_{\Sigma_a}(w) = xay,\; x \in \{0,1\}^*,\; y \in \{2\}^+,\; |x|_0 = |x|_1 + |y|\bigr\}, \\
L_{a,3} &:= \Sigma^* \setminus (L_{a,1} \cup L_{a,2}), \\
L_{b,1} &:= \bigl\{w \in \Sigma^* \mid h_{\Sigma_b}(w) = xby,\; x \in \{3,4\}^*,\; y \in \{5\}^*,\; |x|_3 = |x|_4\bigr\}, \\
L_{b,2} &:= \bigl\{w \in \Sigma^* \mid h_{\Sigma_b}(w) = xby,\; x \in \{3,4\}^*,\; y \in \{5\}^+,\; |x|_3 = |x|_4 + |y|\bigr\}, \\
L_{b,3} &:= \Sigma^* \setminus (L_{b,1} \cup L_{b,2}), \\
L_1 &:= (L_{a,1} \cap L_{b,2}) \cup (L_{a,2} \cap L_{b,1}).
\end{aligned}$$

Notice that $L_{a,1} \cap L_{a,2} = \emptyset$ (since $L_{a,2}$ requires $|y| \ge 1$, so $|x|_0 = |x|_1 + |y| > |x|_1$), so $\{L_{a,1}, L_{a,2}, L_{a,3}\}$ partitions $\Sigma^*$. Symmetrically, $\{L_{b,1}, L_{b,2}, L_{b,3}\}$ partitions $\Sigma^*$.

---

## Main Theorem

Define:
$$\begin{aligned}
C_1 &:= \bigl\{w \in \Sigma^* \mid (|w|_0 - |w|_1) + (|w|_3 - |w|_4) = 0\bigr\}, \\
C_2 &:= \bigl\{w \in \Sigma^* \mid (|w|_0 - |w|_1 - |w|_2) + (|w|_3 - |w|_4 - |w|_5) = 0 \;\land\; |w|_2 \ge 1 \;\land\; |w|_5 \ge 1\bigr\}.
\end{aligned}$$

**Theorem 1.**
1. *(Exact decomposition)* $\overline{L_1} := \Sigma^* \setminus L_1 = L_{a,3} \cup L_{b,3} \cup C_1 \cup C_2$.
2. *(Context-freeness)* Each of $L_{a,3}, L_{b,3}, C_1, C_2$ is recognized by an explicit **simple deterministic real-time one-counter automaton (`rtD1CA`)**, hence by a deterministic pushdown automaton (`DPDA`) with nonnegative stack height, hence is a deterministic context-free language. Consequently, **$\overline{L_1}$ is context-free** (answering Open Problem 1 in the affirmative).
3. *(Consequence for `rtP1CA` recognition of $L_1$)* There exists an explicit **18-state simple `rtP1CA`** that recognizes $\overline{L_1}$ with positive one-sided error bound $\frac{3}{4}$ — and, swapping accepting and rejecting states, recognizes $L_1$ with **negative one-sided error bound $\frac{3}{4}$** (accepting every $w \in L_1$ with probability $1$, and rejecting every $w \notin L_1$ with probability at least $\frac{1}{4}$).

---

## Proof

### Part 1: Exact Decomposition

Let $w \in \Sigma^*$ be arbitrary.

- **Case 1: $w \in L_{a,3} \cup L_{b,3}$.**
  Since $L_1 \subseteq (L_{a,1} \cup L_{a,2}) \cap (L_{b,1} \cup L_{b,2}) = \Sigma^* \setminus (L_{a,3} \cup L_{b,3})$, we have $w \notin L_1$, i.e., $w \in \overline{L_1}$. Simultaneously $w \in L_{a,3} \cup L_{b,3} \subseteq L_{a,3} \cup L_{b,3} \cup C_1 \cup C_2$.

- **Case 2: $w \notin L_{a,3} \cup L_{b,3}$.**
  Then $w \in (L_{a,1} \cup L_{a,2}) \cap (L_{b,1} \cup L_{b,2})$. Write $h_{\Sigma_a}(w) = xay$ ($x \in \{0,1\}^*$, $y \in \{2\}^*$) and $h_{\Sigma_b}(w) = x'by'$ ($x' \in \{3,4\}^*$, $y' \in \{5\}^*$). Set
  $$\Delta_a := |x|_0 - |x|_1 = |w|_0 - |w|_1, \quad p := |y| = |w|_2 \ge 0, \quad \Delta_b := |x'|_3 - |x'|_4 = |w|_3 - |w|_4, \quad q := |y'| = |w|_5 \ge 0.$$
  Note that $(\Delta_a + \Delta_b)$ is the defining quantity of $C_1$, and $(\Delta_a - p) + (\Delta_b - q)$ is the defining quantity of $C_2$.
  Since $\{L_{a,1}, L_{a,2}\}$ and $\{L_{b,1}, L_{b,2}\}$ are disjoint pairs, there are four mutually exclusive subcases:
  1. **$w \in L_{a,1} \cap L_{b,1}$** ($\Delta_a = 0$, $\Delta_b = 0$):
     Then $w \notin L_1$ (so $w \in \overline{L_1}$), and $\Delta_a + \Delta_b = 0$, so $w \in C_1$.
  2. **$w \in L_{a,2} \cap L_{b,2}$** ($p \ge 1$, $\Delta_a = p$, $q \ge 1$, $\Delta_b = q$):
     Then $w \notin L_1$ (so $w \in \overline{L_1}$), and $|w|_2 = p \ge 1$, $|w|_5 = q \ge 1$, and $(\Delta_a - p) + (\Delta_b - q) = 0 + 0 = 0$, so $w \in C_2$.
  3. **$w \in L_{a,1} \cap L_{b,2}$** ($\Delta_a = 0$, $q \ge 1$, $\Delta_b = q$):
     Then $w \in L_1$ (so $w \notin \overline{L_1}$). We have $\Delta_a + \Delta_b = q \ge 1 \ne 0$, so $w \notin C_1$. Moreover, if $p = 0$ then $|w|_2 = 0$ so $w \notin C_2$; if $p \ge 1$ then $(\Delta_a - p) + (\Delta_b - q) = -p \le -1 \ne 0$, so $w \notin C_2$. Hence $w \notin L_{a,3} \cup L_{b,3} \cup C_1 \cup C_2$.
  4. **$w \in L_{a,2} \cap L_{b,1}$** ($p \ge 1$, $\Delta_a = p$, $\Delta_b = 0$):
     Symmetrically, $w \in L_1$ (so $w \notin \overline{L_1}$), $\Delta_a + \Delta_b = p \ge 1 \ne 0$ (so $w \notin C_1$), and either $q = 0$ or $(\Delta_a - p) + (\Delta_b - q) = -q \le -1 \ne 0$ (so $w \notin C_2$).

In every case, $w \in \overline{L_1} \iff w \in L_{a,3} \cup L_{b,3} \cup C_1 \cup C_2$. $\square$

---

### Part 2: Explicit Simple `rtD1CA`s and Context-Freeness

Recall from `arXiv:1105.0165v2` §2 that a `rt1CA` maintains a finite state $q \in Q$ and an integer counter $k \in \mathbb{Z}$ (initialized to $0$), reads $\Cent w \dollar$ left-to-right one symbol per step, observes the counter status $\theta \in \Theta = \{0, \pm\}$ (zero vs. nonzero), transitions to $q' \in Q$, updates $k \leftarrow k + c$ ($c \in \{-1, 0, +1\}$), and accepts iff its final state after reading $\dollar$ is in $Q_a$. It is *simple* if the counter update $c = D_c(q', \sigma)$ depends only on the destination state $q'$ and the read symbol $\sigma$.

1. **Simple `rtD1CA` $\mathcal{M}_{a,3}$ for $L_{a,3}$:**
   Working states $\{\mathsf{B}_a, \mathsf{A}_0, \mathsf{A}_2, \mathsf{M}_a, \mathsf{F}_a\}$ initialized to $\mathsf{B}_a$, plus accepting/rejecting sink states $\mathsf{acc}_a, \mathsf{rej}_a$ entered on $\dollar$ ($7$ states total, since acceptance in `1105.0165` §2 is determined by whether the state *after reading $\dollar$* lies in $Q_a$, and from $\mathsf{A}_2$ this depends on $\theta$).
   Transitions on $\sigma \in \Sigma$ (with symbols of $\Sigma_b$ always self-looping with $c = 0$):
   - From $\mathsf{B}_a$: on $0 \to (\mathsf{B}_a, +1)$; on $1 \to (\mathsf{B}_a, -1)$; on $2 \to (\mathsf{F}_a, 0)$; on $a$ with $\theta = 0 \to (\mathsf{M}_a, 0)$; on $a$ with $\theta \in \{-, +\} \to (\mathsf{A}_0, 0)$.
   - From $\mathsf{A}_0$: on $2 \to (\mathsf{A}_2, -1)$; on $\{0, 1, a\} \to (\mathsf{F}_a, 0)$.
   - From $\mathsf{A}_2$: on $2 \to (\mathsf{A}_2, -1)$; on $\{0, 1, a\} \to (\mathsf{F}_a, 0)$.
   - From $\mathsf{M}_a$: on $2 \to (\mathsf{M}_a, 0)$; on $\{0, 1, a\} \to (\mathsf{F}_a, 0)$.
   - From $\mathsf{F}_a$: on all $\sigma \in \Sigma \to (\mathsf{F}_a, 0)$.
   - On $\Cent$: stay in $\mathsf{B}_a$ with $c = 0$.
   - On $\dollar$: $\mathsf{B}_a, \mathsf{F}_a, \mathsf{A}_0$ (all $\theta$) and $\mathsf{A}_2$ ($\theta \in \{-, +\}$) go to $(\mathsf{acc}_a, 0)$; $\mathsf{M}_a$ (all $\theta$) and $\mathsf{A}_2$ ($\theta = 0$) go to $(\mathsf{rej}_a, 0)$.

   *Simplicity:* $D_c(\mathsf{B}_a, 0) = +1$, $D_c(\mathsf{B}_a, 1) = -1$, $D_c(\mathsf{A}_2, 2) = -1$, and $D_c(q', \sigma) = 0$ for all other pairs $(q', \sigma)$.
   *Correctness:*
   - If $h_{\Sigma_a}(w) \notin \{0,1\}^* a 2^*$: either $a$ never occurs (ends in $\mathsf{B}_a \implies$ accept) or $2$ precedes $a$ or $\{0,1,a\}$ follows $a$ (reaches $\mathsf{F}_a \implies$ accept). Matches $w \in L_{a,3}$.
   - If $h_{\Sigma_a}(w) = xay$ with $x \in \{0,1\}^*$, $y \in \{2\}^*$: after reading $x$, the machine is in $\mathsf{B}_a$ with counter $k = |x|_0 - |x|_1$.
     - If $k = 0$ (i.e., $w \in L_{a,1}$), reading $a$ enters $\mathsf{M}_a$, which remains in $\mathsf{M}_a$ across $y \in \{2\}^*$ and rejects on $\dollar$.
     - If $k \ne 0$ and $y = \varepsilon$ (so $w \in L_{a,3}$), reading $a$ enters $\mathsf{A}_0$, which accepts on $\dollar$.
     - If $k \ne 0$ and $y \in \{2\}^+$ (so $w \notin L_{a,1}$, and $w \in L_{a,2} \iff k = |y|$), reading $a$ enters $\mathsf{A}_0$ and reading $y$ transitions to $\mathsf{A}_2$ with final counter $k - |y|$. On $\dollar$, the machine rejects iff $k - |y| = 0$ (i.e., $w \in L_{a,2}$) and accepts iff $k - |y| \ne 0$ (i.e., $w \in L_{a,3}$).

2. **Simple `rtD1CA` $\mathcal{M}_{b,3}$ for $L_{b,3}$:**
   Identical to $\mathcal{M}_{a,3}$ with $(0, 1, 2, a)$ and $(3, 4, 5, b)$ swapped (5 working states plus $\mathsf{acc}_b, \mathsf{rej}_b$).

3. **Simple `rtD1CA` $\mathcal{M}_{C_1}$ for $C_1$:**
   Working state $\{s_0\}$ (plus $\mathsf{acc}_1, \mathsf{rej}_1$). On $\Cent$: stay in $s_0$, $c = 0$. On $\sigma \in \Sigma$: stay in $s_0$ with $D_c(s_0, 0) = D_c(s_0, 3) = +1$, $D_c(s_0, 1) = D_c(s_0, 4) = -1$, and $D_c(s_0, \sigma) = 0$ for $\sigma \in \{2, 5, a, b\}$. On $\dollar$: accept ($\mathsf{acc}_1$) iff $\theta = 0$. Clearly final counter is $(|w|_0 - |w|_1) + (|w|_3 - |w|_4)$, so $\mathcal{M}_{C_1}$ accepts exactly $C_1$.

4. **Simple `rtD1CA` $\mathcal{M}_{C_2}$ for $C_2$:**
   Four working states $\{(u, v) : u, v \in \{0, 1\}\}$ initialized to $(0, 0)$ (plus $\mathsf{acc}_2, \mathsf{rej}_2$). On $\Cent$: stay in $(0, 0)$, $c = 0$. On $\sigma \in \Sigma$: update $(u, v) \mapsto (u \lor \mathbf{1}[\sigma = 2],\, v \lor \mathbf{1}[\sigma = 5])$, with $D_c(q', 0) = D_c(q', 3) = +1$, $D_c(q', 1) = D_c(q', 2) = D_c(q', 4) = D_c(q', 5) = -1$, and $D_c(q', a) = D_c(q', b) = 0$. On $\dollar$: accept ($\mathsf{acc}_2$) iff $(u, v) = (1, 1)$ and $\theta = 0$. Clearly final counter is $(|w|_0 - |w|_1 - |w|_2) + (|w|_3 - |w|_4 - |w|_5)$ and $(u, v) = (\mathbf{1}[|w|_2 \ge 1], \mathbf{1}[|w|_5 \ge 1])$, so $\mathcal{M}_{C_2}$ accepts exactly $C_2$.

**Context-freeness:** Every `rtD1CA` with integer counter $k \in \mathbb{Z}$ is simulated by a standard deterministic pushdown automaton (`DPDA`) with nonnegative stack height: record the counter sign $\mathrm{sgn}(k) \in \{-, 0, +\}$ in the finite control and store $|k|$ copies of a single stack symbol $X$ above the bottom marker $Z_0$ (updating the stack on $\pm 1$ in a single step: push $X$ when moving away from $0$, pop $X$ when moving toward $0$, and transition from sign $0$ to $\pm$ when pushing the first $X$, or from sign $\pm$ to $0$ when popping down to $Z_0$). Hence each of $L_{a,3}, L_{b,3}, C_1, C_2$ is deterministic context-free (in particular, context-free). Since context-free languages are closed under finite union, **$\overline{L_1} = L_{a,3} \cup L_{b,3} \cup C_1 \cup C_2$ is context-free**. $\square$

---

### Part 3: Simple `rtP1CA` Recognizing $L_1$ with Negative One-Sided Error $\frac{3}{4}$

Take the disjoint union of the four simple `rtD1CA`s $\mathcal{M}_{a,3}, \mathcal{M}_{b,3}, \mathcal{M}_{C_1}, \mathcal{M}_{C_2}$ together with a fresh initial state $q_0$ (and merging their accepting states into a single `acc` and rejecting states into a single `rej`; $1 + 5 + 5 + 1 + 4 + 2 = 18$ states, or keeping just the $15$ working states + $q_0$ = $16$ states if accepting states are flagged directly on $\dollar$ — note for $\mathsf{A}_2$ and $(1,1)$ we need the separate `acc`/`rej` destinations since acceptance on $\dollar$ depends on $\theta$, so total $18$ states with explicit `acc`/`rej`!). On $\Cent$ (for all $\theta$), transition from $q_0$ to each of the four initial states $\mathsf{B}_a, \mathsf{B}_b, s_0, (0, 0)$ with probability $\frac{1}{4}$ and counter update $c = 0$. All subsequent transitions are deterministic and inherit simplicity directly from the four disjoint state sets (setting $D_c(q_0, \cdot) = 0$ and $D_c(\mathsf{acc}, \cdot) = D_c(\mathsf{rej}, \cdot) = 0$).

- If $w \in L_1$: by Part 1, $w$ belongs to none of $L_{a,3}, L_{b,3}, C_1, C_2$, so all four branches reject and $\Pr[\text{accept}] = 0$.
- If $w \in \overline{L_1}$: by Part 1, $w$ belongs to at least one of $L_{a,3}, L_{b,3}, C_1, C_2$, so at least one branch accepts and $\Pr[\text{accept}] \ge \frac{1}{4}$.

Swapping the accepting and rejecting labels yields a simple `rtP1CA` $\mathcal{P}$ that accepts every $w \in L_1$ with probability $1$ and rejects every $w \notin L_1$ with probability at least $\frac{1}{4}$ (i.e., accepts every $w \notin L_1$ with probability at most $\frac{3}{4}$ — **negative one-sided error bound $\frac{3}{4}$**). $\square$

---

## Scope Notes

- Answers `arXiv:1105.0165v2` §3 Open Problem 1 (*"Is the complement of $L_1$ context-free?"*) **affirmatively** (`YES`).
- Because the answer is `YES` (not `NO`), it does **not** fix the gap in Bonner–Freivalds–Kravtsev (2001) for $L_2$; on the contrary, $\mathcal{P}$ explicitly realizes a `rtP1CA` recognizing $L_1$ with negative one-sided error bound $\frac{3}{4}$ (strictly $< 1$; the paper's illustrative example mentioned error $\frac{1}{4}$, which we do **not** claim — the four witnesses $0a34b$, $01a3b$, $01a34b$, $0a23b5$ show $\mathcal{P}$ achieves exact reject probability $\frac{1}{4}$ on each individual case).
- Does not determine whether $L_2$ itself is recognizable by a bounded-error `rtP1CA`, nor does it resolve the three Conclusion open problems (`@51722`) of `1105.0165v2`.
