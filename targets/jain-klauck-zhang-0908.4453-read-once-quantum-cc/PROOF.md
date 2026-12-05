# Depth-Independent $\Omega(\sqrt{n})$ Quantum Communication Lower Bound for All Read-Once Boolean Formulas

- **Target:** [`TARGET.md`](./TARGET.md) — Rahul Jain, Hartmut Klauck, and Shengyu Zhang, *"Depth-Independent Lower bounds on the Communication Complexity of Read-Once Boolean Formulas"*, `arXiv:0908.4453v1` / *COCOON 2010*, LNCS 6196, pp. 54–59, Theorem 2 & Section 3 Concluding Remarks item 2 (17 years open; Gate 2 PASS in [`notes/novelty-gate2.md`](./notes/novelty-gate2.md)).
- **Status:** **PROVED** (completely settles the depth-independent quantum communication complexity conjecture, improving Jain–Klauck–Zhang's $\Omega(n^{1/4})$ bound to the optimal $\Omega(\sqrt{n})$ — even against unlimited prior entanglement $Q^*_{1/3}$ and approximate factorization norm $\log_2 \gamma_2^3$, and extending to all read-once formulas over $\{\mathrm{AND}, \mathrm{OR}, \mathrm{NOT}\}$ regardless of depth).
- **Constructive Verification:** [`verify.py`](./verify.py) (pure Python stdlib, zero floats, zero `ast.Div`, `AST_ZERO_FLOAT_AND_TRUEDIV_OK`, `EXIT=0`, zero warnings).

---

## 1. Main Theorem

For a Boolean function $f : \{0, 1\}^n \to \{0, 1\}$, let $f^\wedge, f^\vee : \{0, 1\}^n \times \{0, 1\}^n \to \{0, 1\}$ denote the two-party bitwise-$\mathrm{AND}$ and bitwise-$\mathrm{OR}$ communication problems
$$f^\wedge(x, y) := f(x_1 \wedge y_1, \dots, x_n \wedge y_n), \qquad f^\vee(x, y) := f(x_1 \vee y_1, \dots, x_n \vee y_n).$$
Let $Q^*_\delta(F)$ denote the two-party bounded-error quantum communication complexity of $F$ with error at most $\delta$ and **unlimited prior shared entanglement** (so $Q_\delta(F) \ge Q^*_\delta(F)$), and let $\gamma_2^\alpha(F) := \min \{ \gamma_2(B) : 1 \le F[x, y]\, B[x, y] \le \alpha \;\forall x, y \}$ denote the $\alpha$-approximate factorization norm of the $\pm 1$ communication matrix of $F$.

### Theorem 1 (Depth-Independent Optimal Quantum Lower Bound for All Read-Once Formulas)
For **every** $n$-variable read-once Boolean formula $f : \{0, 1\}^n \to \{0, 1\}$ over $\{\mathrm{AND}, \mathrm{OR}, \mathrm{NOT}\}$ depending on all $n \ge 1$ variables,
$$\max\bigl\{ Q^*_{1/3}(f^\wedge),\; Q^*_{1/3}(f^\vee) \bigr\} \;=\; \Omega(\sqrt{n}), \qquad \max\bigl\{ \log_2 \gamma_2^{3}(f^\wedge),\; \log_2 \gamma_2^{3}(f^\vee) \bigr\} \;=\; \Omega(\sqrt{n}).$$
Explicitly:
1. If $f$ is a **monotone** read-once formula ($n \ge 7$), setting $m := \lceil n / 104 \rceil$:
   $$\max\bigl\{ Q^*_{1/3}(f^\wedge),\; Q^*_{1/3}(f^\vee) \bigr\} \;>\; \frac{\sqrt{m}}{28} - 3, \qquad \max\bigl\{ \log_2 \gamma_2^{3}(f^\wedge),\; \log_2 \gamma_2^{3}(f^\vee) \bigr\} \;>\; \frac{\sqrt{m}}{14} - 1.$$
2. For **any** (possibly non-monotone) read-once formula over $\{\mathrm{AND}, \mathrm{OR}, \mathrm{NOT}\}$ ($n \ge 13$), the exact same bounds hold with $m := \lceil n / 208 \rceil$.
3. For small $n \ge 1$ ($n < 7$ monotone or $n < 13$ general), $\max\{Q^*_{1/3}(f^\wedge), Q^*_{1/3}(f^\vee)\} \ge 1$ by no-signaling.

### Corollary 1 (Tightness up to a Logarithmic Factor)
Combining Theorem 1 with Reichardt's $O(\sqrt{n})$ quantum query algorithm for arbitrary read-once formulas (*SODA 2011*) and the Buhrman–Cleve–Wigderson simulation (*STOC 1998*), every $n$-variable read-once Boolean formula $f$ satisfies
$$\Omega(\sqrt{n}) \;\le\; \max\bigl\{ Q^*_{1/3}(f^\wedge),\; Q^*_{1/3}(f^\vee) \bigr\} \;\le\; \max\bigl\{ Q_{1/3}(f^\wedge),\; Q_{1/3}(f^\vee) \bigr\} \;\le\; O(\sqrt{n}\log n),$$
confirming the $\widetilde{\Theta}(\sqrt{n})$ conjecture of Jain, Klauck, and Zhang (`arXiv:0908.4453v1` §3 item 2) with a sharp, depth-independent, log-free $\Omega(\sqrt{n})$ lower bound.

---

## 2. Proof Overview

Prior to this work, Jain–Klauck–Zhang (2009/2010) could only embed a single $\mathrm{DISJ}_{\sqrt{n}}$ or $\mathrm{NDISJ}_{\sqrt{n}}$ instance (yielding $\Omega(n^{1/4})$), while modern approximate-degree lifting theorems (Sherstov *STOC 2008* / *SICOMP 2011*, Lee–Zhang *STOC 2010*) failed to apply directly to $f^\wedge = f \circ \mathrm{AND}_2$ because the 2-bit gadget $\mathrm{AND}_2$ is unbalanced (and indeed $\mathrm{AND}_n^\wedge$ has $O(1)$ communication).

We resolve this obstruction in four steps:
1. **Explicit $4 \times 4$ Strongly Balanced Rank-2 Pattern-Matrix Gadget $G_0$ (Lemma 1):** We exhibit a single $4 \times 4$ strongly balanced rank-2 sign matrix $G_0$ (literally Sherstov's 1-index, 1-mask pattern-matrix gadget $G_0((a, s), (b_0, b_1)) = (-1)^{b_a \oplus s}$ with $\|G_0\|_{\mathrm{op}} = 2\sqrt{2}$ and $G_0 J_4 = J_4 G_0 = 0$) that embeds identically inside **both** $\mathrm{OR}_4^\wedge$ and $\mathrm{TRIBES}_{2,2}^\wedge = \mathrm{AND}_2(\mathrm{OR}_2, \mathrm{OR}_2)^\wedge$.
2. **Polarity & Uniform Leaf-Parent Pruning (Lemmas 2–3):** By De Morgan symmetries and a bottom-up partner-preserving restriction, every $n$-variable read-once formula restricts (for either $f^\wedge$ or $f^\vee$) to a monotone alternating $\mathrm{AND}$-$\mathrm{OR}$ tree $T'$ on $N \ge \lceil n / 4 \rceil$ leaves ($N \ge \lceil n / 2 \rceil$ if monotone) whose **every** leaf has an $\mathrm{OR}$ parent and whose every internal gate has fan-in $\ge 2$.
3. **Universal Tree-to-$G_0$ Packing Lemma (Lemma 4):** Using a sharp tree-counting inequality $|M| \le |\mathcal{A}| \le |B|$ on $T'$ and a two-strategy packing (`OR_4` leaf packing vs. `OR_2`-block pairing via a second uniform-parent pruning into `OR_4` or `TRIBES_{2,2}`), we prove constructively that $f_{T'}^\wedge$ always embeds $f_{\mathrm{top}} \circ G_0$, where $f_{\mathrm{top}}$ is a monotone read-once Boolean formula on $m \ge \lceil N / 52 \rceil$ variables.
4. **Exact Spectral Lift via Huang (2019) + `ABKRT21` + Self-Contained Entanglement-Assisted Lower Bound (Lemma 5):** Since $\deg_{\mathbb{R}}(f_{\mathrm{top}}) = m$, Huang's sensitivity theorem (*Annals of Math.* 2019) and Aaronson–Ben-David–Kothari–Rao–Tal (`ABKRT21`, *STOC 2021*, Theorem 18 / `thm:tightadeg`) yield an $\ell_\infty$-error-$3/4$ approximate degree lower bound $d = \lceil \sqrt{m}/7 \rceil$. By LP duality, pairwise block-orthogonality of $G_0^{\otimes S} \otimes J_4^{\otimes \bar{S}}$, and a self-contained Schmidt-basis $\gamma_2$ proof for entanglement-assisted protocols, we deduce $Q^*_{1/3}(f_{\mathrm{top}} \circ G_0) > \sqrt{m}/28 - 3$ and $\log_2 \gamma_2^3(f_{\mathrm{top}} \circ G_0) > \sqrt{m}/14 - 1$.

---

## 3. Complete Proof

### Lemma 1 (The Universal $4 \times 4$ Gadget $G_0$ Inside Both $\mathrm{OR}_4^\wedge$ and $\mathrm{TRIBES}_{2,2}^\wedge$)
Define the $4 \times 4$ Boolean matrix $G_0^{\mathrm{bool}} \in \{0, 1\}^{4 \times 4}$ and its sign matrix $G_0 \in \{-1, +1\}^{4 \times 4}$ (mapping $1 \mapsto +1$, $0 \mapsto -1$):
$$G_0 \;=\; \begin{pmatrix}
+1 & -1 & +1 & -1 \\
-1 & +1 & -1 & +1 \\
+1 & +1 & -1 & -1 \\
-1 & -1 & +1 & +1
\end{pmatrix}.$$
Then:
1. **(Strong balance & exact operator norm):** $G_0 J_4 = J_4 G_0 = 0$ (where $J_4$ is the $4 \times 4$ all-ones matrix), and $G_0 G_0^T = \mathrm{diag}\!\left(\begin{smallmatrix}4 & -4 \\ -4 & 4\end{smallmatrix},\;\begin{smallmatrix}4 & -4 \\ -4 & 4\end{smallmatrix}\right)$ satisfies $(G_0 G_0^T)^2 = 8\, G_0 G_0^T$ with $\mathrm{Tr}(G_0 G_0^T) = 16$. Hence $G_0 G_0^T$ has eigenvalues $\{8, 8, 0, 0\}$, giving **$\|G_0\|_{\mathrm{op}} = 2\sqrt{2}$** (while $\|J_4\|_{\mathrm{op}} = 4$).
2. **(Exact embedding in $\mathrm{OR}_4^\wedge$):** Indexing coordinates by $i \in \{0, 1, 2, 3\}$, let $\mathrm{OR}_4^\wedge(x, y) = \bigvee_{i=0}^3 (x_i \wedge y_i)$. Restrict Alice to the four rows
   $$x^{(0)}=(1,0,0,0),\quad x^{(1)}=(0,1,0,0),\quad x^{(2)}=(0,0,1,0),\quad x^{(3)}=(0,0,0,1)$$
   and Bob to the four columns
   $$y^{(0)}=(1,0,1,0),\quad y^{(1)}=(0,1,1,0),\quad y^{(2)}=(1,0,0,1),\quad y^{(3)}=(0,1,0,1).$$
   Then $\mathrm{OR}_4^\wedge(x^{(r)}, y^{(c)}) = y^{(c)}_r = G_0^{\mathrm{bool}}[r, c]$ for all $r, c \in \{0, 1, 2, 3\}$.
3. **(Exact embedding in $\mathrm{TRIBES}_{2,2}^\wedge$):** Let $\mathrm{TRIBES}_{2,2}^\wedge(x, y) = \bigl((x_0 \wedge y_0) \vee (x_1 \wedge y_1)\bigr) \wedge \bigl((x_2 \wedge y_2) \vee (x_3 \wedge y_3)\bigr)$. Restrict Alice to
   $$x^{(0)}=(1,1,1,0),\quad x^{(1)}=(1,1,0,1),\quad x^{(2)}=(1,0,1,1),\quad x^{(3)}=(0,1,1,1)$$
   and Bob to
   $$y^{(0)}=(1,0,1,0),\quad y^{(1)}=(1,0,0,1),\quad y^{(2)}=(0,1,1,0),\quad y^{(3)}=(0,1,0,1).$$
   For every $c \in \{0, 1, 2, 3\}$, both $(y^{(c)}_0, y^{(c)}_1)$ and $(y^{(c)}_2, y^{(c)}_3)$ have Hamming weight $1$, so:
   - $r=0$: $(y_0 \vee y_1) \wedge y_2 = 1 \wedge y_2 = y_2 \in (1, 0, 1, 0)$;
   - $r=1$: $(y_0 \vee y_1) \wedge y_3 = 1 \wedge y_3 = y_3 \in (0, 1, 0, 1)$;
   - $r=2$: $y_0 \wedge (y_2 \vee y_3) = y_0 \wedge 1 = y_0 \in (1, 1, 0, 0)$;
   - $r=3$: $y_1 \wedge (y_2 \vee y_3) = y_1 \wedge 1 = y_1 \in (0, 0, 1, 1)$.
   Hence $\mathrm{TRIBES}_{2,2}^\wedge(x^{(r)}, y^{(c)}) = G_0^{\mathrm{bool}}[r, c]$ identically for all $r, c \in \{0, 1, 2, 3\}$.

*Proof.* Immediate by direct arithmetic verification (also checked exhaustively in `verify.py` [1]). $\square$

---

### Lemma 2 (Polarity Reduction to Monotone Read-Once Formulas)
Let $f : \{0, 1\}^n \to \{0, 1\}$ be any read-once Boolean formula over $\{\mathrm{AND}, \mathrm{OR}, \mathrm{NOT}\}$ depending on all $n \ge 1$ variables. Then there exists a monotone read-once Boolean formula $f_0$ on $n_0 \ge \lceil n / 2 \rceil$ variables (with $n_0 = n$ if $f$ is already monotone) such that
$$\max\bigl\{ Q^*_\delta(f^\wedge),\; Q^*_\delta(f^\vee) \bigr\} \;\ge\; \max\bigl\{ Q^*_\delta(f_0^\wedge),\; Q^*_\delta(f_0^\vee) \bigr\}$$
and identically for $\gamma_2^\alpha$.

*Proof.* Push all $\mathrm{NOT}$ gates to the leaves via De Morgan's laws and merge adjacent gates of identical type to obtain the canonical alternating $\mathrm{AND}$-$\mathrm{OR}$ tree $T$ whose $n$ leaves are labeled by literals $z_i$ (set $L^+$) or $\neg z_i$ (set $L^-$), with every internal gate having fan-in $\ge 2$. Define $\widetilde{f}(z) := f(\neg z)$, whose tree $\widetilde{T}$ flips every leaf's polarity and swaps $L^+ \leftrightarrow L^-$. By De Morgan's laws,
$$\widetilde{f}^\wedge(x, y) = f(\neg(x \wedge y)) = f(\neg x \vee \neg y) = f^\vee(\neg x, \neg y), \qquad \widetilde{f}^\vee(x, y) = f^\wedge(\neg x, \neg y).$$
Since complementing Alice's and Bob's inputs merely permutes rows and columns of the communication matrix, $\max\{Q^*_\delta(f^\wedge), Q^*_\delta(f^\vee)\} = \max\{Q^*_\delta(\widetilde{f}^\wedge), Q^*_\delta(\widetilde{f}^\vee)\}$ (and similarly for $\gamma_2^\alpha$). Replacing $f$ by $\widetilde{f}$ if necessary, assume $|L^+| \ge \lceil n / 2 \rceil$.

Mark each node $v$ of $T$ by `has_pos(v) = True` iff the subtree $T_v$ contains at least one leaf of $L^+$. Because every non-empty read-once subformula is non-constant, every subtree $T_c$ with `has_pos(c) = False` can be forced to evaluate to any constant $b \in \{0, 1\}$ by fixing all its leaves to constants. Walk bottom-up: at every internal node $v$ with `has_pos(v) = True`, fix every child $c$ with `has_pos(c) = False` to the neutral element of $v$ ($0$ if $v$ is $\mathrm{OR}$, $1$ if $v$ is $\mathrm{AND}$) and delete $c$. Contracting fan-in-1 internal nodes and merging adjacent same-type gates yields a monotone read-once formula $f_0$ on $n_0 = |L^+| \ge \lceil n / 2 \rceil$ variables obtained purely by constant restriction of $f$ (or $\widetilde{f}$). Since constant restrictions embed both $f_0^\wedge$ into $f^\wedge$ (setting $x_i = y_i = b$ fixes $x_i \wedge y_i = b$) and $f_0^\vee$ into $f^\vee$ (setting $x_i = y_i = b$ fixes $x_i \vee y_i = b$), the lemma follows. $\square$

---

### Lemma 3 (Uniform Leaf-Parent Pruning)
Let $f_0 : \{0, 1\}^{n_0} \to \{0, 1\}$ be a monotone read-once Boolean formula on $n_0 \ge 2$ variables with canonical alternating $\mathrm{AND}$-$\mathrm{OR}$ tree $T_0$. Then there exists a monotone alternating $\mathrm{AND}$-$\mathrm{OR}$ tree $T'$ with $N \ge \lceil n_0 / 2 \rceil$ leaves such that:
1. Every internal gate of $T'$ has fan-in at least $2$;
2. **Every leaf of $T'$ has an $\mathrm{OR}$ gate as its parent**; and
3. $f_{T'}^\wedge$ embeds into either $f_0^\wedge$ or $\neg f_0^\vee$ (hence $\max\{Q^*_\delta(f_0^\wedge), Q^*_\delta(f_0^\vee)\} \ge Q^*_\delta(f_{T'}^\wedge)$, and identically for $\gamma_2^\alpha$).

*Proof.* Partition the $n_0$ leaves of $T_0$ into $L_{\mathrm{OR}}$ (leaves whose parent is an $\mathrm{OR}$ gate) and $L_{\mathrm{AND}}$ (leaves whose parent is an $\mathrm{AND}$ gate). Notice that for the De Morgan dual $\overline{f_0}(z) := \neg f_0(\neg z)$ (obtained by swapping every $\mathrm{AND} \leftrightarrow \mathrm{OR}$ gate in $T_0$), we have $\overline{f_0}^\wedge(x, y) = \neg f_0(\neg x \vee \neg y) = \neg f_0^\vee(\neg x, \neg y)$, which preserves $Q^*_\delta$ and $\gamma_2^\alpha$ identically while swapping $L_{\mathrm{OR}} \leftrightarrow L_{\mathrm{AND}}$. Replacing $f_0$ by $\overline{f_0}$ if necessary, assume $|L_{\mathrm{OR}}| \ge \lceil n_0 / 2 \rceil$.

Mark each node $v$ of $T_0$ by `has_OR(v) = True` iff $T_v$ contains at least one leaf of $L_{\mathrm{OR}}$. Construct a constant restriction bottom-up on nodes with `has_OR(v) = True`:
- **If $v$ is an $\mathrm{AND}$ gate:** Fix every child $c$ with `has_OR(c) = False` to evaluate to $1$ (neutral for $\mathrm{AND}$) and delete $c$. At least one child survives; if exactly one child $c^*$ survives, $v$ contracts to $c^*$ (when all constant restrictions are applied before global contraction, $c^*$ is an $\mathrm{OR}$ gate that merges into $v$'s parent $\mathrm{OR}$ gate if any; equivalently, if contracted recursively bottom-up, the contracted subtree $R(c^*)$ either has an $\mathrm{OR}$ root merging into $v$'s parent or an $\mathrm{AND}$ root if $c^*$ contracted in Subcase (a) below—and in both cases every surviving leaf under $c^*$ retains an $\mathrm{OR}$ parent).
- **If $v$ is an $\mathrm{OR}$ gate:** Let $K_+(v)$ and $K_0(v)$ be the children of $v$ with `has_OR == True` and `False`, respectively.
  - *Subcase (a):* $|K_+(v)| \ge 2$, or $K_+(v) = \{c^*\}$ where $c^*$ is an internal $\mathrm{AND}$ node. Fix every $c \in K_0(v)$ to evaluate to $0$ (neutral for $\mathrm{OR}$) and delete $c$. Note that if $v$ contracts to an internal $\mathrm{AND}$ child $c^*$, $v$ had no surviving leaf child, so no leaf changes its parent type.
  - *Subcase (b):* $K_+(v) = \{\ell\}$ consists of a single leaf $\ell \in L_{\mathrm{OR}}$. Because $v$ originally had fan-in $\ge 2$, $K_0(v)$ is nonempty. Pick one child $c_0 \in K_0(v)$. Since $T_{c_0}$ is a monotone alternating tree, we can pick a single leaf $a \in T_{c_0}$ and fix every sibling subtree along the path from $a$ to $c_0$ to its parent's neutral element, reducing $T_{c_0}$ identically to the single leaf $a$; fix all remaining $c \in K_0(v) \setminus \{c_0\}$ to $0$. Now $v = \mathrm{OR}(\ell, a)$ has fan-in $2$ with both leaves directly under $v$, so $v$ does **not** contract.

After contracting fan-in-1 internal nodes and merging adjacent same-type gates, we obtain a monotone alternating $\mathrm{AND}$-$\mathrm{OR}$ tree $T'$ embedded as a constant restriction of $f_0$ (or $\overline{f_0}$). Every leaf of $L_{\mathrm{OR}}$ survives (plus any partner leaves $a$ introduced directly under $\mathrm{OR}$ gates in Subcase (b)), so $N \ge |L_{\mathrm{OR}}| \ge \lceil n_0 / 2 \rceil$, every internal gate has fan-in $\ge 2$, and every leaf has an $\mathrm{OR}$ parent. $\square$

---

### Lemma 4 (Universal Tree-to-$G_0$ Packing Lemma)
Let $T'$ be any monotone alternating $\mathrm{AND}$-$\mathrm{OR}$ tree on $N \ge 4$ leaves in which every internal gate has fan-in $\ge 2$ and every leaf has an $\mathrm{OR}$ parent. Then there exists a monotone read-once Boolean formula $f_{\mathrm{top}} : \{0, 1\}^m \to \{0, 1\}$ on
$$m \;\ge\; \left\lceil \frac{N}{52} \right\rceil \;\ge\; 1$$
variables such that $f_{\mathrm{top}} \circ G_0^{\mathrm{bool}}$ embeds into $f_{T'}^\wedge$.

*Proof.* Let $\mathcal{O}$ and $\mathcal{A}$ denote the sets of $\mathrm{OR}$ gates and $\mathrm{AND}$ gates in $T'$. Partition $\mathcal{O} = B \sqcup M$, where $B$ is the set of **pure leaf-only** $\mathrm{OR}$ gates (all children are leaves, hence leaf fan-in $L(v) \ge 2$) and $M = \mathcal{O} \setminus B$ is the set of $\mathrm{OR}$ gates with at least one internal $\mathrm{AND}$-gate child ($C(v) \ge 1$).

**Claim 4.1 (Tree-Count Inequality).** $|M| \le |\mathcal{A}| \le |B|$, and consequently $|\mathcal{O}| = |B| + |M| \le 2|B|$. Moreover, if $|B| = 1$ then $|\mathcal{A}| = 0$ and $T' = \mathrm{OR}_N$.

*Proof of Claim 4.1.* Since every leaf of $T'$ has an $\mathrm{OR}$ parent, every $u \in \mathcal{A}$ has fan-in $\ge 2$ consisting solely of children in $\mathcal{O}$. Because distinct nodes in $\mathcal{A}$ have disjoint child sets in the tree $T'$,
$$2|\mathcal{A}| \;\le\; \sum_{u \in \mathcal{A}} \deg^+(u) \;\le\; |\mathcal{O}| \;=\; |B| + |M|.$$
Likewise, every $v \in M$ has $C(v) \ge 1$ children in $\mathcal{A}$ with pairwise disjoint child sets, so
$$|M| \;\le\; \sum_{v \in M} C(v) \;\le\; |\mathcal{A}|.$$
Combining yields $2|M| \le 2|\mathcal{A}| \le |B| + |M|$, so $|M| \le |B|$ and $|\mathcal{O}| = |B| + |M| \le 2|B|$. Finally, if $|\mathcal{A}| \ge 1$, then any $u \in \mathcal{A}$ has at least two disjoint subtrees, each of which must contain at least one deepest $\mathrm{OR}$ node (belonging to $B$), forcing $|B| \ge 2$. Thus $|B| = 1 \implies |\mathcal{A}| = 0 \implies |M| = 0 \implies T' = \mathrm{OR}_N$. $\square_{\text{Claim 4.1}}$

We construct two competing embeddings of $f_{\mathrm{top}} \circ G_0^{\mathrm{bool}}$ into $f_{T'}^\wedge$ and choose the larger.

**Packing 1 (Direct $\mathrm{OR}_4$ leaf packing inside $\mathcal{O}$).**
At every $v \in \mathcal{O}$ with $L(v)$ leaf children, partition its leaf children into $\lfloor L(v) / 4 \rfloor$ disjoint groups of $4$ leaves (each forming an $\mathrm{OR}_4$ subformula, which embeds $G_0^{\mathrm{bool}}$ under $\wedge$ by Lemma 1(2)) and fix the $L(v) \bmod 4 \le 3$ leftover leaf children of $v$ to $0$. Let
$$m_1 \;:=\; \sum_{v \in \mathcal{O}} \left\lfloor \frac{L(v)}{4} \right\rfloor.$$
If $m_1 \ge 1$, prune every maximal subtree containing zero packed $\mathrm{OR}_4$ groups by fixing its leaves so it evaluates to its parent's neutral element ($0$ for $\mathrm{OR}$, $1$ for $\mathrm{AND}$), and delete it. Because each packed $\mathrm{OR}_4$ group consists of $4$ leaf children feeding directly into an $\mathrm{OR}$ gate, contracting fan-in-1 gates never merges or alters any packed $\mathrm{OR}_4$ group, yielding a valid monotone read-once formula $f_{\mathrm{top}, 1}(z_1, \dots, z_{m_1})$ with $f_{\mathrm{top}, 1} \circ G_0^{\mathrm{bool}}$ embedded into $f_{T'}^\wedge$. Using $\lfloor L(v)/4 \rfloor \ge (L(v) - 3)/4$ and Claim 4.1 ($|\mathcal{O}| \le 2|B|$),
$$4 m_1 \;\ge\; \sum_{v \in \mathcal{O}} (L(v) - 3) \;=\; N - 3|\mathcal{O}| \;\ge\; N - 6|B|.$$

If $|B| = 1$, then $T' = \mathrm{OR}_N$ with $N \ge 4$ by Claim 4.1, so $m_1 = \lfloor N/4 \rfloor \ge 1$ already satisfies $52 m_1 \ge 7 \lfloor N/4 \rfloor \ge N$ (check $4 \le N \le 7 \Rightarrow 7 \ge N$; $N \ge 8 \Rightarrow 7(N-3)/4 \ge N \Leftrightarrow 3N \ge 21$), giving $m_1 \ge \lceil N / 52 \rceil$ immediately.

**Packing 2 (Block pairing of pure leaf-only $\mathrm{OR}$ gates when $|B| \ge 2$).**
Assume $|B| \ge 2$. Fix every side leaf attached to $M$ to $0$ (neutral for $\mathrm{OR}$), and for every $v \in B$ (which has $L(v) \ge 2$ leaf children), fix all but two of its leaves to $0$, reducing $v$ to an $\mathrm{OR}_2$ block. Since every gate in $M$ has at least one $\mathrm{AND}$-gate child, setting all side leaves of $M$ to $0$ never fixes any gate to a constant. Contracting fan-in-1 gates and merging adjacent same-type gates yields a monotone alternating $\mathrm{AND}$-$\mathrm{OR}$ tree $T_2^*$ whose $|B| \ge 2$ leaves are precisely the $|B|$ disjoint $\mathrm{OR}_2$ blocks.

Partition the $|B|$ block-leaves of $T_2^*$ by their parent gate type in $T_2^*$ into $B_{\mathrm{OR}}$ and $B_{\mathrm{AND}}$, and choose $P \in \{\mathrm{OR}, \mathrm{AND}\}$ maximizing $|B_P|$, so $|B_P| \ge \lceil |B|/2 \rceil$ and $|B_P| \ge 2$ (for $|B| = 2$, both block-leaves share the root gate so $|B_P| = 2$; for $|B| \ge 3$, $|B_P| \ge \lceil |B|/2 \rceil \ge 2$). Applying Lemma 3's constant-restriction pruning algorithm (or its dual with $\mathrm{AND} \leftrightarrow \mathrm{OR}$ and $0 \leftrightarrow 1$ swapped when $P = \mathrm{AND}$, which is purely a constant restriction of $T_2^*$ and does not switch $f_{T'}^\wedge$ to $f_{T'}^\vee$) to $T_2^*$ — treating each $\mathrm{OR}_2$ block as an atomic variable, which can be fixed to $0$ or $1$ by setting both of its leaves to $0$ or $1$ — produces a monotone alternating tree $T_2^{**}$ on $K \ge |B_P| \ge \lceil |B|/2 \rceil$ $\mathrm{OR}_2$-block leaves in which every internal gate has fan-in $\ge 2$ and every block-leaf has a $P$-type parent.

Let $\mathcal{P}$ be the set of $P$-type gates in $T_2^{**}$, and $B_P' \subseteq \mathcal{P}$ be the pure block-leaf $P$-gates (each having $L_2(w) \ge 2$ block-leaf children). By Claim 4.1 applied to $T_2^{**}$ (or its De Morgan dual if $P = \mathrm{AND}$), we have $|\mathcal{P}| \le 2|B_P'|$. At each $w \in \mathcal{P}$, pair its $L_2(w)$ block-leaf children into $\lfloor L_2(w)/2 \rfloor$ disjoint pairs:
- If $P = \mathrm{OR}$, each pair evaluates $\mathrm{OR}_2 \vee \mathrm{OR}_2 = \mathrm{OR}_4$, which embeds $G_0^{\mathrm{bool}}$ under $\wedge$ by Lemma 1(2).
- If $P = \mathrm{AND}$, each pair evaluates $\mathrm{OR}_2 \wedge \mathrm{OR}_2 = \mathrm{TRIBES}_{2,2}$, which embeds $G_0^{\mathrm{bool}}$ under $\wedge$ by Lemma 1(3).

Setting any single unpaired block-leaf at $w \in \mathcal{P}$ to $P$'s neutral element and neutral-pruning empty subtrees produces a valid monotone read-once formula $f_{\mathrm{top}, 2}(z_1, \dots, z_{m_2})$ embedding $f_{\mathrm{top}, 2} \circ G_0^{\mathrm{bool}}$ into $f_{T'}^\wedge$, where
$$m_2 \;=\; \sum_{w \in \mathcal{P}} \left\lfloor \frac{L_2(w)}{2} \right\rfloor.$$
Since every $w \in B_P'$ has $L_2(w) \ge 2$ (hence $\lfloor L_2(w)/2 \rfloor \ge 1$), we have $m_2 \ge |B_P'|$. On the other hand, since $\lfloor L_2(w)/2 \rfloor \ge (L_2(w) - 1)/2$ and $|\mathcal{P}| \le 2|B_P'|$,
$$m_2 \;\ge\; \frac{K - |\mathcal{P}|}{2} \;\ge\; \frac{K}{2} - |B_P'|.$$
Adding $m_2 \ge |B_P'|$ and $m_2 \ge K/2 - |B_P'|$ cancels $|B_P'|$ identically:
$$2 m_2 \;\ge\; \frac{K}{2} \quad \Longrightarrow \quad 8 m_2 \;\ge\; 2K \;\ge\; |B|.$$

**Combining Packings 1 and 2 ($|B| \ge 2$).** Multiplying $8 m_2 \ge |B|$ by $6$ and adding to $4 m_1 \ge N - 6|B|$ yields
$$52 \cdot \max(m_1, m_2) \;\ge\; 4 m_1 + 48 m_2 \;\ge\; (N - 6|B|) + 6|B| \;=\; N.$$
Hence $m := \max(m_1, m_2) \ge \lceil N / 52 \rceil \ge 1$. $\square$

---

### Lemma 5 (Pattern-Matrix Spectral Lift & Self-Contained Entanglement-Assisted Lower Bound)
Let $f_{\mathrm{top}} : \{-1, +1\}^m \to \{-1, +1\}$ be any monotone read-once Boolean formula on $m \ge 1$ variables, and let $F \in \{-1, +1\}^{4^m \times 4^m}$ be the communication sign matrix of $f_{\mathrm{top}} \circ G_0$, i.e., $F[x, y] := f_{\mathrm{top}}\bigl(G_0[x_1, y_1], \dots, G_0[x_m, y_m]\bigr)$ for $x, y \in \{0, 1, 2, 3\}^m$. Then:
$$Q^*_{1/3}(F) \;>\; \frac{\sqrt{m}}{28} - 3 \qquad \text{and} \qquad \log_2 \gamma_2^{3}(F) \;>\; \frac{\sqrt{m}}{14} - 1.$$

*Proof.* We establish the bound in four completely explicit steps.

**Step 1 (Exact real degree $\deg_{\mathbb{R}}(f_{\mathrm{top}}) = m$).**
Write $f_{\mathrm{top}}$ in $\{0, 1\}$-valued multilinear form $P_f : \{0, 1\}^m \to \{0, 1\}$ (having identical degree to its $\{-1, +1\}$ representation $2P_f - 1$). By induction on $m$: for $m = 1$, $P(z_1) = z_1$ has degree $1$; for $f = g(z_A) \wedge h(z_B)$ on disjoint $A \sqcup B$, $P_f = P_g P_h$ has unique highest-degree monomial equal to the product of the top monomials of $P_g$ and $P_h$, giving $\deg(P_f) = |A| + |B| = m$; for $f = g \vee h$, $P_f = 1 - (1 - P_g)(1 - P_h) = P_g + P_h - P_g P_h$ has top-degree term $-P_g P_h$, again giving $\deg(P_f) = m$.

**Step 2 (Approximate degree at $\ell_\infty$ error $\eta = 3/4$ and LP dual polynomial $\psi$).**
By Huang's sensitivity theorem (*Annals of Math.* 190(3):949–955, 2019; restated in Aaronson–Ben-David–Kothari–Rao–Tal [`ABKRT21`, *STOC 2021*, `arXiv:2010.12629`], Theorem 1), the spectral sensitivity $\lambda(f_{\mathrm{top}})$ satisfies $\lambda(f_{\mathrm{top}}) \ge \sqrt{\deg_{\mathbb{R}}(f_{\mathrm{top}})} = \sqrt{m}$. By `ABKRT21` Theorem 18 (`thm:tightadeg`), for every $\varepsilon \in [0, 1/2)$ and every polynomial $q : \{-1, +1\}^m \to [-1, 1]$ satisfying $q(z) \cdot f_{\mathrm{top}}(z) \in [1 - 2\varepsilon, 1]$ for all $z \in \{-1, +1\}^m$, one has $\deg(q) \ge (1 - 2\varepsilon)\,\lambda(f_{\mathrm{top}})$.

Now suppose $p : \{-1, +1\}^m \to \mathbb{R}$ satisfies $\|p - f_{\mathrm{top}}\|_\infty \le \eta := 3/4$. Then $|p(z)| \le 1 + \eta = 7/4$ everywhere, so the rescaled polynomial $q(z) := p(z) / (1 + \eta)$ has $\deg(q) = \deg(p)$, takes values in $[-1, 1]$, and satisfies
$$q(z)\cdot f_{\mathrm{top}}(z) \;\ge\; \frac{1 - \eta}{1 + \eta} \;=\; \frac{1/4}{7/4} \;=\; \frac{1}{7} \qquad \forall z \in \{-1, +1\}^m.$$
Applying `ABKRT21` Theorem 18 (`thm:tightadeg`) with $1 - 2\varepsilon = 1/7$ yields $\deg(p) = \deg(q) \ge \frac{1}{7}\lambda(f_{\mathrm{top}}) \ge \frac{1}{7}\sqrt{m}$. Setting $d := \lceil \sqrt{m}/7 \rceil$, it follows that every real polynomial $p$ of degree strictly less than $d$ satisfies $\|p - f_{\mathrm{top}}\|_\infty > 3/4$.

By finite-dimensional linear programming duality (Hahn–Banach separation on $\mathbb{R}^{2^m}$), the $\ell_\infty$-distance from $f_{\mathrm{top}}$ to the subspace $V_{< d}$ of polynomials of degree $< d$ equals $\max\{\langle \psi, f_{\mathrm{top}} \rangle : \|\psi\|_1 = 1,\; \psi \perp V_{< d}\}$. Hence there exists a real function $\psi : \{-1, +1\}^m \to \mathbb{R}$ such that:
$$\|\psi\|_1 = \sum_{z \in \{-1, +1\}^m} |\psi(z)| = 1, \qquad \langle \psi, f_{\mathrm{top}} \rangle = \sum_{z \in \{-1, +1\}^m} \psi(z) f_{\mathrm{top}}(z) > \frac{3}{4}, \qquad \widehat{\psi}(S) = 0 \;\;\forall |S| < d,$$
where $\widehat{\psi}(S) := 2^{-m} \sum_{z \in \{-1, +1\}^m} \psi(z) \prod_{i \in S} z_i$ satisfies $|\widehat{\psi}(S)| \le 2^{-m}\|\psi\|_1 = 2^{-m}$.

**Step 3 (Exact spectral norm of the lifted dual matrix $\Psi$).**
Define the $4^m \times 4^m$ real matrix $\Psi$ by
$$\Psi[x, y] \;:=\; 8^{-m}\, \psi\bigl(G_0[x_1, y_1], \dots, G_0[x_m, y_m]\bigr).$$
Because $G_0$ has exactly $8$ entries equal to $+1$ and $8$ entries equal to $-1$, every $z \in \{-1, +1\}^m$ has exactly $8^m$ preimages $(x, y) \in \{0, 1, 2, 3\}^m \times \{0, 1, 2, 3\}^m$ under $G_0^{\otimes m}$. Therefore:
$$\|\Psi\|_1 = \sum_{x, y} |\Psi[x, y]| = \sum_z |\psi(z)| = 1, \qquad \langle \Psi, F \rangle = \sum_{x, y} \Psi[x, y] F[x, y] = \sum_z \psi(z) f_{\mathrm{top}}(z) > \frac{3}{4}.$$
Expanding $\psi(z) = \sum_{|S| \ge d} \widehat{\psi}(S) \prod_{i \in S} z_i$ gives the exact tensor decomposition
$$\Psi \;=\; 8^{-m} \sum_{|S| \ge d} \widehat{\psi}(S)\, M^{(S)}, \qquad M^{(S)} := \bigotimes_{i=1}^m M_i^{(S)}, \qquad M_i^{(S)} := \begin{cases} G_0 & i \in S, \\ J_4 & i \notin S. \end{cases}$$
By Lemma 1(1), $G_0 J_4 = J_4 G_0 = G_0^T J_4 = J_4 G_0^T = 0$. Consequently, for any two distinct subsets $S \neq S' \subseteq [m]$ (differing on at least one coordinate $i_0$),
$$M^{(S)} (M^{(S')})^T \;=\; \bigotimes_{i=1}^m \bigl(M_i^{(S)} (M_i^{(S')})^T\bigr) \;=\; 0, \qquad (M^{(S)})^T M^{(S')} \;=\; \bigotimes_{i=1}^m \bigl((M_i^{(S)})^T M_i^{(S')}\bigr) \;=\; 0.$$
Thus the summands $\{M^{(S)}\}_{S \subseteq [m]}$ have pairwise orthogonal column spaces and pairwise orthogonal row spaces! Therefore the operator norm of their sum is the maximum of the operator norms of the individual terms:
$$\|\Psi\|_{\mathrm{op}} \;=\; 8^{-m} \max_{|S| \ge d} \Bigl( |\widehat{\psi}(S)| \cdot \|M^{(S)}\|_{\mathrm{op}} \Bigr) \;\le\; 8^{-m} \cdot 2^{-m} \cdot \max_{|S| \ge d} \bigl((2\sqrt{2})^{|S|} \cdot 4^{m - |S|}\bigr).$$
Since $8^{-m} \cdot 2^{-m} = 16^{-m} = 4^{-2m}$ and $(2\sqrt{2})/4 = 2^{-1/2}$, every $|S| \ge d$ gives
$$4^{-2m} \cdot 4^m \cdot 2^{-|S|/2} \;=\; 4^{-m} \cdot 2^{-|S|/2} \;\le\; 4^{-m} \cdot 2^{-d/2}.$$
Hence **$\|\Psi\|_{\mathrm{op}} \le 4^{-m} \cdot 2^{-d/2}$**.

**Step 4 (Self-contained $\gamma_2$ and entanglement-assisted quantum lower bound).**
First, for any $N \times N$ complex matrix $P = U^\dagger V$ whose columns satisfy $\|u(x)\|_2 \le \sqrt{\gamma}$ and $\|v(y)\|_2 \le \sqrt{\gamma}$ for all $x, y \in [N]$ (so $\gamma \ge \gamma_2(P)$), denoting the $k$-th rows of $U$ and $V$ by $u^{(k)}, v^{(k)} \in \mathbb{C}^N$, Cauchy–Schwarz gives:
$$\begin{aligned}
|\langle \Psi, P \rangle| &= \left|\sum_{x, y} \Psi[x, y]\, \langle u(x), v(y) \rangle\right| \;=\; \left|\sum_k (u^{(k)})^\dagger \Psi v^{(k)}\right| \\
&\le \|\Psi\|_{\mathrm{op}} \sum_k \|u^{(k)}\|_2 \|v^{(k)}\|_2 \;\le\; \|\Psi\|_{\mathrm{op}} \|U\|_F \|V\|_F \;\le\; N \cdot \gamma \cdot \|\Psi\|_{\mathrm{op}}.
\end{aligned}$$
Thus $|\langle \Psi, P \rangle| \le 4^m \cdot \gamma_2(P) \cdot 4^{-m} \cdot 2^{-d/2} = \gamma_2(P) \cdot 2^{-d/2}$ for every $4^m \times 4^m$ matrix $P$.

- **Bound on $\gamma_2^3(F)$:** If $B$ satisfies $1 \le F[x, y] B[x, y] \le 3$ for all $x, y$, then $P := \frac{1}{2} B$ satisfies $\|P - F\|_\infty \le 1/2$, whence
  $$\langle \Psi, P \rangle \;=\; \langle \Psi, F \rangle + \langle \Psi, P - F \rangle \;>\; \frac{3}{4} - \|\Psi\|_1 \cdot \frac{1}{2} \;=\; \frac{1}{4}.$$
  Hence $\gamma_2(B) = 2 \gamma_2(P) > 2 \cdot \frac{1}{4} \cdot 2^{d/2} = 2^{d/2 - 1}$, proving $\log_2 \gamma_2^3(F) > \frac{d}{2} - 1 \ge \frac{\sqrt{m}}{14} - 1$.

- **Bound on $Q^*_{1/3}(F)$ (Kremer–Yao–Linial–Shraibman Schmidt-basis bound):** Let $\Pi$ be any $q$-qubit quantum communication protocol with arbitrary finite-dimensional prior shared entanglement computing $F$ with error $\le 1/3$. By Stinespring dilation and deferred measurement, any intermediate measurements, local CPTP channels, and mixed prior entanglement purify without changing the output distribution into local unitaries acting on a pure finite-dimensional shared state $|\psi_0\rangle_{AB} = \sum_{r=1}^R \sqrt{p_r}\, |e_r\rangle_A \otimes |f_r\rangle_B$ ($\sum_r p_r = 1$, $p_r > 0$). Decomposing any multi-qubit message into single-qubit transfers (sending one channel qubit $C_t$ per step via a receiver isometry $|b_t\rangle_{C_t}$ and sender co-isometry $\langle b_t|_{C_t}$, absorbing local unitaries between messages) writes the final joint state across the $2^q$ channel-qubit histories $h = (b_1, \dots, b_q) \in \{0, 1\}^q$ as $|\Phi_q(x, y)\rangle = \sum_{h \in \{0, 1\}^q} (A_h(x) \otimes B_h(y))|\psi_0\rangle_{AB} \otimes |b_q\rangle_C$, where each $A_h(x)$ and $B_h(y)$ is a product of compressions of local unitaries and therefore satisfies $\|A_h(x)\|_{\mathrm{op}} \le 1$ and $\|B_h(y)\|_{\mathrm{op}} \le 1$. Absorbing the final acceptance projection $\Pi_{\mathrm{acc}}$ (WLOG on Bob's side) into $\widetilde{B}_h(y) := \Pi_{\mathrm{acc}}(B_h(y) \otimes |b_q\rangle_C)$ (so $\|\widetilde{B}_h(y)\|_{\mathrm{op}} \le 1$), the acceptance probability matrix $A[x, y] := \Pr[\Pi(x, y) = +1]$ expands in the Schmidt basis as
  $$A[x, y] \;=\; \sum_{h, h' \in \{0, 1\}^q} \sum_{r, s = 1}^R \sqrt{p_r p_s}\, \langle e_r | A_h(x)^\dagger A_{h'}(x) | e_s \rangle \, \langle f_r | \widetilde{B}_h(y)^\dagger \widetilde{B}_{h'}(y) | f_s \rangle \;=\; \langle u(x), v(y) \rangle,$$
  where $u(x)_{h, h', r, s} := (p_r p_s)^{1/4}\overline{\langle e_r | A_h(x)^\dagger A_{h'}(x) | e_s \rangle}$ and $v(y)_{h, h', r, s} := (p_r p_s)^{1/4}\langle f_r | \widetilde{B}_h(y)^\dagger \widetilde{B}_{h'}(y) | f_s \rangle$. For each fixed $(h, h')$, setting $M := A_h(x)^\dagger A_{h'}(x)$ ($\|M\|_{\mathrm{op}} \le 1$), Cauchy–Schwarz gives
  $$\sum_{r, s = 1}^R \sqrt{p_r p_s}\, |M_{rs}|^2 \;\le\; \sqrt{\sum_r p_r \sum_s |M_{rs}|^2}\,\sqrt{\sum_s p_s \sum_r |M_{rs}|^2} \;\le\; \sqrt{\sum_r p_r \|M^\dagger\|_{\mathrm{op}}^2}\,\sqrt{\sum_s p_s \|M\|_{\mathrm{op}}^2} \;\le\; 1,$$
  and identically for $\widetilde{B}_h(y)^\dagger \widetilde{B}_{h'}(y)$. Summing over all $2^{2q}$ pairs $(h, h')$ yields $\|u(x)\|_2^2 \le 2^{2q}$ and $\|v(y)\|_2^2 \le 2^{2q}$ for all $x, y$, so $\gamma_2(A) \le 2^{2q}$.

  The acceptance-bias matrix $P := 2A - J$ therefore satisfies $\|P - F\|_\infty \le 2/3$ and (by the triangle inequality for $\gamma_2$ and $\gamma_2(J) = 1$)
  $$\gamma_2(P) \;\le\; 2\gamma_2(A) + 1 \;\le\; 2^{2q + 1} + 1 \;\le\; 2^{2q + 2}.$$
  Since $\langle \Psi, P \rangle = \langle \Psi, F \rangle + \langle \Psi, P - F \rangle > \frac{3}{4} - \|\Psi\|_1 \cdot \frac{2}{3} = \frac{1}{12}$, we obtain
  $$\frac{1}{12} \;<\; |\langle \Psi, P \rangle| \;\le\; \gamma_2(P) \cdot 2^{-d/2} \;\le\; 2^{2q + 2 - d/2}.$$
  Taking $\log_2$ gives $2q + 2 - d/2 > -\log_2 12$, so
  $$q \;>\; \frac{d}{4} - 1 - \frac{\log_2 12}{2} \;\ge\; \frac{\sqrt{m}}{28} - 3$$
  (using $\log_2 12 < 4$, hence $1 + (\log_2 12)/2 < 3$). $\square$

---

### Proof of Theorem 1
Let $f : \{0, 1\}^n \to \{0, 1\}$ be any read-once Boolean formula over $\{\mathrm{AND}, \mathrm{OR}, \mathrm{NOT}\}$ depending on all $n \ge 1$ variables.
- If $f$ is monotone and $n \ge 7$, apply Lemma 3 (getting $N \ge \lceil n/2 \rceil \ge 4$), Lemma 4 (getting $f_{\mathrm{top}} \circ G_0^{\mathrm{bool}}$ on $m \ge \lceil N/52 \rceil \ge \lceil n/104 \rceil$ variables embedded in either $f^\wedge$ or $\neg f^\vee$), and Lemma 5 to conclude
  $$\max\bigl\{ Q^*_{1/3}(f^\wedge),\; Q^*_{1/3}(f^\vee) \bigr\} \;>\; \frac{\sqrt{\lceil n/104 \rceil}}{28} - 3, \qquad \max\bigl\{ \log_2 \gamma_2^{3}(f^\wedge),\; \log_2 \gamma_2^{3}(f^\vee) \bigr\} \;>\; \frac{\sqrt{\lceil n/104 \rceil}}{14} - 1.$$
- If $f$ is an arbitrary (possibly non-monotone) read-once formula and $n \ge 13$, Lemma 2 first yields a monotone read-once formula $f_0$ on $n_0 \ge \lceil n/2 \rceil \ge 7$ variables, and applying the monotone bound yields the exact same inequalities with $m = \lceil n / 208 \rceil$.
- Finally, for small $n \ge 1$ ($n < 7$ monotone or $n < 13$ general), since $f$ depends on at least one variable $z_i$, fixing the remaining $n - 1$ variables reduces $f$ to $z_i$ or $\neg z_i$, so $f^\wedge$ embeds $x_i \wedge y_i$ (or $\neg(x_i \wedge y_i)$). By no-signaling, no $0$-qubit entanglement-assisted protocol can make Bob's output distribution depend on Alice's bit $x_i$ when $y_i = 1$, forcing $Q^*_{1/3}(f^\wedge) \ge 1$. Thus $\max\{Q^*_{1/3}(f^\wedge), Q^*_{1/3}(f^\vee)\} = \Omega(\sqrt{n})$ holds for all $n \ge 1$. $\blacksquare$

---

## 4. Machine Verification Summary

Executed `.venv/bin/python -W error -u targets/jain-klauck-zhang-0908.4453-read-once-quantum-cc/verify.py`:
- **AST Audit:** `AST_ZERO_FLOAT_AND_TRUEDIV_OK` (pure Python standard library; zero float literals, zero `float()`, zero `/`).
- **Lemma 1:** Exact integer verification of $G_0 J_4 = J_4 G_0 = 0$, $(G_0 G_0^T)^2 = 8 (G_0 G_0^T)$, and all $4 \times 4$ truth-table entries of $G_0$ inside $\mathrm{OR}_4^\wedge$, $\mathrm{TRIBES}_{2,2}^\wedge$, and their De Morgan duals.
- **Lemmas 2–4 (Constructive End-to-End):** Verified exhaustively on **all `2,234` unlabeled canonical monotone alternating $\mathrm{AND}$-$\mathrm{OR}$ trees** (OEIS A000669, covering **both** $\mathrm{AND}$-rooted and $\mathrm{OR}$-rooted trees: $n = 7$: `90 + 90 = 180`; $n = 8$: `261 + 261 = 522`; $n = 9$: `766 + 766 = 1,532`), asserting canonical monotone read-once structure of `f_top` on `0..m-1`, pairwise gadget disjointness and exact variable partition with `assign_final`, and 100% truth-table identity over all $4^m \times 4^m$ input pairs, plus **`300` non-monotone read-once formulas** ($n = 13..300$, including alternating combs, balanced binary trees, skewed spiders, and `T_nm = AND(OR(+a_i, ~b_i))`) with `m >= ceil(n/208)` and `60,000/60,000` exact evaluations.
- **Lemma 5 Algebra:** Verified $\deg_{\mathbb{R}}(f_{\mathrm{top}}) = m$ across all canonical monotone alternating trees (both $\mathrm{AND}$- and $\mathrm{OR}$-rooted) for $m = 1..5$, exact pairwise block-orthogonality $M^{(S)} (M^{(S')})^T = 0$ and $(M^{(S)})^T M^{(S')} = 0$ and exact squared operator norm $8^{|S|} 16^{m - |S|}$ across all tensor terms at $m = 2$ ($16 \times 16$) and $m = 3$ ($64 \times 64$), and exact rational dual polynomial lifts for **both** $\mathrm{OR}_2 \circ G_0$ ($16 \times 16$: $\|\Psi\|_1 = 1$, $\langle\Psi, F\rangle = 1/2$, $\|\Psi\|_{\mathrm{op}}^2 = 1/1024 = 4^{-4}\cdot 2^{-2}$) and $\mathrm{OR}_3 \circ G_0$ ($64 \times 64$: $\|\Psi\|_1 = 1$, $\langle\Psi, F\rangle = 2/3$, $\|\Psi\|_{\mathrm{op}}^2 = 1/36864 \le 4^{-6}\cdot 2^{-2} = 1/16384$).
