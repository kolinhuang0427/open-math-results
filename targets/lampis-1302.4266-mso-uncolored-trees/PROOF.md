# Exact MSO Model-Checking Tower Heights on Uncolored Bounded-Height Trees

**Target:** `targets/lampis-1302.4266-mso-uncolored-trees`
**Primary Source:** Michael Lampis, *"Model Checking Lower Bounds for Simple Graphs"*, `arXiv:1302.4266v3` / *Logical Methods in Computer Science* 10(1:18), 2014, §6 (`Theorem 6.1`, `Theorem 6.2` / `thm:treecount`, `unions-subdivisions.tex` ll. 1092–1325) and §7 (*Conclusions and Open Problems*, ll. 1335–1338).
**Author:** `attack-16` (`2026-12-05T12:25:48Z`, revised `2026-12-05T12:56:00Z`)
**Verification:** [`verify.py`](verify.py) (pure Python stdlib, zero floats, zero `ast.Div`, `EXIT=0`).

---

## 0. Executive Resolution of Lampis's §7 Open Problem

Gajarský and Hliněný (`Theorem 6.1` of `arXiv:1302.4266v3`) proved that MSO model checking on $t$-colored rooted trees of height $h \ge 1$ for formulas with $r$ quantifiers runs in time
$$O\!\left(\exp^{(h+1)}\!\left(2^{h+5} r(t + r)\right) + |V(T)|\right).$$
Lampis (`Theorem 6.2` / `thm:treecount`) proved that for *colored* trees this tower height $h + 1$ is tight under the Exponential Time Hypothesis (ETH): no algorithm runs in $\exp^{(h+1)}(o(t)) \cdot \mathrm{poly}(n)$ time. In §7 (`ll. 1335–1338`), Lampis asked whether this lower bound extends to **uncolored** rooted trees of bounded height $h$ ($t = 0$, where Gajarský–Hliněný gives $\exp^{(h+1)}(O_h(r^2)) + O(|V(T)|)$).

We completely resolve this problem across **every** constant height $h \ge 1$ and reveal a sharp structural dichotomy separating **uncolored tree expressiveness** ($\exp^{(h)}$) from **MSO model-checking complexity** ($\exp^{(h+1)}$):

1. **Theorem 1 (Full Tower Height $h + 1$ Survives on Uncolored Trees for ALL $h \ge 1$):**
   For every constant $h \ge 1$, MSO model checking on **uncolored** rooted trees of height $h$ (parameterized by either quantifier count $r$ or formula size $|\phi|$):
   - admits **no** $\exp^{(h+1)}(o(|\phi|)) \cdot \mathrm{poly}(n)$ (nor $\exp^{(h+1)}(o(r)) \cdot \mathrm{poly}(n)$) algorithm unless $\mathbf{NE} \subseteq \mathrm{DTIME}(2^{o(2^m)})$ (i.e., the subexponential $\mathbf{NE}$ hypothesis / `NE-ETH` fails);
   - admits **no** $\exp^{(h)}(o(|\phi|)) \cdot \mathrm{poly}(n)$ algorithm (for $h \ge 2$) and **no** $\exp^{(1)}(O(|\phi|)) \cdot \mathrm{poly}(n)$ algorithm (for $h = 1$) unless $\mathbf{E} = \mathbf{NE}$ (the exact assumption used by Lampis in `Theorem 4.2` / `thm:paths` for uncolored paths).
2. **Theorem 2 (Exact ETH Lower Bound of Tower Height $h$ for ALL $h \ge 2$):**
   For every constant $h \ge 2$, MSO model checking on **uncolored** rooted trees of height $h$ admits **no** $\exp^{(h)}(o(|\phi|)) \cdot \mathrm{poly}(n)$ (nor $\exp^{(h)}(o(r)) \cdot \mathrm{poly}(n)$) algorithm unless **ETH** fails (`3-SAT` $\in \mathrm{DTIME}(2^{o(N)})$).
3. **Theorem 3 (Exact $\mathrm{MSO}_r$ Type Count $\exp^{(h)}$ on Uncolored Trees):**
   For every constant $h \ge 1$ and every $r \ge 1$, the number of $\mathrm{MSO}_r$-equivalence classes (and even bottom-up pruned tree-isomorphism classes) of **uncolored** rooted trees of height $\le h$ is at most $\exp^{(h)}(O_h(r))$ — strictly **one exponential lower** than the $\exp^{(h+1)}(\Theta(r))$ types of colored height-$h$ trees (even though intermediate quantified sub-trees reach $\exp^{(h+1)}$ types!).
4. **Theorem 4 (Exact Compression Barrier Explaining Why ETH Alone Drops by $1$ Level):**
   For every constant $h \ge 1$ and any constant $c > 0$, there is **no** polynomial-time many-one reduction from $N$-variable `3-SAT` to MSO model checking on $n = \mathrm{poly}(N)$-vertex uncolored rooted trees of height $h$ with quantifier rank $r \le c \log^{(h)} N$ and formula size $|\phi| \le N^{1/2}$ (in particular $|\phi| = O(\log^{(h)} N)$, the scaling required to derive an $\exp^{(h+1)}(o(|\phi|)) \cdot \mathrm{poly}(n)$ lower bound from ETH), unless $\mathbf{NP} \subseteq \mathbf{coNP}/\mathbf{poly}$ (and $\mathbf{PH} = \Sigma_3^p$).

Thus, Gajarský–Hliněný's tower height **$h + 1$** *does* remain tight on uncolored trees of every height $h \ge 1$ (under `NE-ETH`), while reducing from `3-SAT` under plain ETH achieves tower height **$h$** for every $h \ge 2$ and **cannot** reach $h + 1$ via any polynomial-time reduction without collapsing the Polynomial Hierarchy.

---

## 1. Preliminaries & Conventions

Following Lampis (`arXiv:1302.4266v3` §§2, 6):
- A **rooted $k$-colored tree** is a structure $T = (V, C, R, P_1, \dots, P_k)$ where $C(x, y)$ holds iff $x$ is a child of $y$, $R(x)$ holds iff $x$ is the unique root (definable as $\neg \exists y\, C(x, y)$), and $P_1, \dots, P_k \subseteq V$ are unary predicates. An **uncolored rooted tree** has $k = 0$ (signature $\{C\}$, with $R(x) \equiv \neg \exists y\, C(x, y)$).
- The **height** $h(T)$ of a rooted tree $T$ is the maximum number of edges on a root-to-leaf path: a single vertex has height $0$, a star $K_{1, m}$ ($m \ge 1$) has height $1$, and in general $h(T) = 1 + \max_i h(S_i)$ for child subtrees $S_i$.
- All logarithms are base $2$. We define $\exp^{(0)}(x) = x$, $\exp^{(k+1)}(x) = 2^{\exp^{(k)}(x)}$, and $\log^{(k)}$ as its inverse.
- $\mathrm{MSO}_s$ denotes monadic second-order logic of quantifier rank at most $s$, characterized by the $s$-round MSO Ehrenfeucht–Fraïssé game $\mathrm{EF}_s(T, T')$ where in each round Spoiler plays either an element move ($x \in V(T)$ or $x' \in V(T')$) or a set move ($X \subseteq V(T)$ or $X' \subseteq V(T')$), and Duplicator wins iff the final pebbled vertices preserve equality, $C$, $R$, all $P_i$, and all set memberships. We write $T \equiv_s T'$ if Duplicator has a winning strategy in $\mathrm{EF}_s(T, T')$.
- Complexity hypotheses:
  - **ETH** (Impagliazzo–Paturi 2001): `3-SAT` on $N$ variables is not in $\mathrm{DTIME}(2^{o(N)})$.
  - **$\mathbf{E} \neq \mathbf{NE}$**: $\mathrm{DTIME}(2^{O(m)}) \neq \mathrm{NTIME}(2^{O(m)})$. By **Book (1974)**, $\mathbf{E} = \mathbf{NE} \iff \mathrm{TALLY} \cap \mathbf{NP} = \mathrm{TALLY} \cap \mathbf{P}$.
  - **$\mathbf{NE}\text{-ETH}$**: $\mathbf{NE} \not\subseteq \mathrm{DTIME}(2^{o(2^m)})$, equivalently (by Book's unary/binary correspondence $N = \mathrm{int}(1w) \in [2^m, 2^{m+1})$) $\mathrm{TALLY} \cap \mathbf{NP} \not\subseteq \mathrm{DTIME}(2^{o(N)})$.

---

## 2. Linear-Size MSO Binary Arithmetic Primitive (`pred_X` and `less_X`)

A core technical primitive shared by Theorems 1 and 2 is numbering a set of at most $2^q$ sibling leaves as $\{0, 1, \dots, m - 1\}$ in binary using $2q$ MSO set quantifiers and **linear** formula size $O(q)$ (avoiding the quadratic $O(q^2)$ naive successor formula).

**Lemma 2.1 (Linear-Size Carry-Chain Binary Successor & Order).**
*Given $q \ge 1$ set variables $X_0, \dots, X_{q-1}$ (encoding a $q$-bit integer $\mathrm{num}(u) = \sum_{i=0}^{q-1} \mathbf{1}_{u \in X_i} \cdot 2^i \in \{0, \dots, 2^q - 1\}$ on each vertex $u$ in a definable domain $D(u)$) and $q$ auxiliary carry set variables $C_0, \dots, C_{q-1}$, let:*
1. $\mathrm{carryAx} \;:=\; \forall u \Big( D(u) \to \big( (u \in C_0 \leftrightarrow u \in X_0) \land \bigwedge_{i=1}^{q-1} (u \in C_i \leftrightarrow (u \in C_{i-1} \land u \in X_i)) \big) \Big)$,
2. $\mathrm{sameX}(u, v) \;:=\; \bigwedge_{i=0}^{q-1} (u \in X_i \leftrightarrow v \in X_i)$,
3. $\mathrm{pred}_X(u, v) \;:=\; \neg(u \in C_{q-1}) \land (v \in X_0 \leftrightarrow \neg(u \in X_0)) \land \bigwedge_{i=1}^{q-1} \big(v \in X_i \leftrightarrow ((u \in X_i) \oplus (u \in C_{i-1}))\big)$,
4. $\mathrm{less}_X(u, v) \;:=\; \neg \mathrm{sameX}(u, v) \land \forall S \Big( \big( u \in S \land \forall a \forall b\, ((D(a) \land D(b) \land a \in S \land \mathrm{pred}_X(a, b)) \to b \in S) \big) \to v \in S \Big)$.

*Then:*
- *(a) Under $\mathrm{carryAx}$, for all $u, v \in D$, $u \in C_i \iff \forall j \le i,\, u \in X_j$, and $\mathrm{pred}_X(u, v) \iff \mathrm{num}(v) = \mathrm{num}(u) + 1$ (with no wraparound from $2^q - 1$ to $0$).*
- *(b) If for every parent $w$ of a star-leaf set $L(w) \subseteq D$ ($1 \le |L(w)| \le 2^q$), $\mathrm{num}$ is injective on $L(w)$ and downward-closed under $\mathrm{pred}_X$ (every $u \in L(w)$ with $\bigvee_{i=0}^{q-1} (u \in X_i)$ has some $u' \in L(w)$ with $\mathrm{pred}_X(u', u)$), then $\mathrm{num}$ bijects $L(w)$ onto $\{0, 1, \dots, |L(w)| - 1\}$; the unique leaf of value $|L(w)| - 1$ is defined by*
  $$\mathrm{maxLeaf}(u, w) \;:=\; C(u, w) \land \neg \exists v\, \big(C(v, w) \land \mathrm{pred}_X(u, v)\big)$$
  *for all $1 \le |L(w)| \le 2^q$ (including the tight boundary $|L(w)| = 2^q$, because $\mathrm{pred}_X(u, v)$ requires $\neg(u \in C_{q-1})$, so the leaf of value $2^q - 1$ has no $\mathrm{pred}_X$-successor).*
- *(c) If every value in $\{0, 1, \dots, M - 1\}$ occurs on some vertex in $D$, then for all $u, v \in D$ with $\mathrm{num}(u), \mathrm{num}(v) < M$, $\mathrm{less}_X(u, v) \iff \mathrm{num}(u) < \mathrm{num}(v)$.*
- *(d) Each of $\mathrm{carryAx}$, $\mathrm{sameX}$, $\mathrm{pred}_X$, $\mathrm{maxLeaf}$, and $\mathrm{less}_X$ has formula size $O(q + |D|)$ and uses at most $3$ bound quantifiers (in addition to $X_0, \dots, X_{q-1}, C_0, \dots, C_{q-1}$ and any quantifiers in $D$).*

*Proof.*
(a) By induction on $i$, $u \in C_i \iff \bigwedge_{j=0}^i (u \in X_j)$, i.e., the carry out of bit $i$ when adding $1$ to $\mathrm{num}(u)$ is $1$. Hence $\neg(u \in C_{q-1})$ holds iff $\mathrm{num}(u) < 2^q - 1$, and adding $1$ flips bit $0$ and XORs bit $i \ge 1$ with $C_{i-1}$.
(b) Since $L(w)$ is finite and non-empty, repeatedly following predecessors from any $u \in L(w)$ strictly decreases $\mathrm{num}$ and must hit $0$; injectivity forces $|\{\mathrm{num}(u) : u \in L(w)\}| = |L(w)|$, so the image is an initial segment $\{0, 1, \dots, |L(w)| - 1\}$. No leaf in $L(w)$ has a $\mathrm{pred}_X$-successor in $L(w)$ iff its value is $|L(w)| - 1$ (including when $|L(w)| = 2^q$, since $\mathrm{pred}_X$ has the guard $\neg(u \in C_{q-1})$).
(c) If $\mathrm{num}(u) = \mathrm{num}(v)$, $\neg\mathrm{sameX}(u, v)$ fails. If $\mathrm{num}(u) < \mathrm{num}(v)$, any $S \subseteq V$ containing $u$ and closed under $\mathrm{pred}_X$ on $D$ contains every vertex in $D$ of values $\mathrm{num}(u)+1, \dots, \mathrm{num}(v)$ (since all those values appear in $D$), hence $v \in S$. If $\mathrm{num}(u) > \mathrm{num}(v)$, taking $S = \{z \in D : \mathrm{num}(z) \ge \mathrm{num}(u)\}$ witnesses falsity.
(d) Immediate by counting connectives and quantifiers (verified exhaustively for $q = 1, \dots, 6$ in `verify.py`). $\square$

---

## 3. Theorem 3: Exact $\mathrm{MSO}_r$ Type Count $\exp^{(h)}(O_h(r))$ on Uncolored Height-$h$ Trees

Let $\tau(h, k, s)$ denote the number of $\equiv_s$-equivalence classes of $k$-colored rooted trees of height $\le h$.

**Lemma 3.1 (Coupled EF-Game Threshold & Type-Count Recurrence).**
*Define integers $B(h, k, s)$ and $\widehat{\tau}(h, k, s)$ recursively for $h, k, s \ge 0$ by:*
- *$\widehat{\tau}(0, k, s) = 2^k$, $B(0, k, 0) = 0$, $B(0, k, s) = 2^{s-1}$ ($s \ge 1$);*
- *$B(h, k, 0) = 0$, $B(h, k, 1) = 1$, and for $h \ge 1, s \ge 2$:*
  $$B(h, k, s) \;=\; \widehat{\tau}(h, k + 1, s - 1) \cdot B(h, k + 1, s - 1);$$
- *for $h \ge 1, s \ge 0$:*
  $$\widehat{\tau}(h, k, s) \;=\; 2^k \cdot \big(B(h - 1, k, s) + 1\big)^{\widehat{\tau}(h - 1, k, s)}.$$

*Then for all $h, k, s \ge 0$:*
1. *(Threshold Property) If two $k$-colored rooted trees $T, T'$ of height $\le h + 1$ have identical root colors and, for every $\equiv_s$-class $\gamma$ of $k$-colored height-$\le h$ trees, either have the exact same multiplicity $m_\gamma = m'_\gamma < B(h, k, s)$ of child subtrees in $\gamma$ or both have $m_\gamma, m'_\gamma \ge B(h, k, s)$, then $T \equiv_s T'$.*
2. *(Type Bound) $\tau(h, k, s) \le \widehat{\tau}(h, k, s)$.*

*Proof.* We prove (1) and (2) simultaneously by outer induction on $h \ge 0$ and inner induction on $s \ge 0$ (for all $k \ge 0$). Note that (2) at height $h$ follows immediately from (1) at height $h - 1$ (since root color has $2^k$ choices and each of the $\le \widehat{\tau}(h - 1, k, s)$ child classes has $B(h - 1, k, s) + 1$ capped multiplicity values), while (2) at $h = 0$ is immediate ($\tau(0, k, s) \le 2^k$).

For (1) at $(h, k, s)$: it suffices to show Duplicator wins $\mathrm{EF}_s$ on a single $\equiv_s$-pool $\gamma$ consisting of $m$ child subtrees $S_1, \dots, S_m \in \gamma$ vs $m'$ child subtrees $S'_1, \dots, S'_{m'} \in \gamma$ (both $\ge B(h, k, s)$) attached to the common root $v_0 \leftrightarrow v'_0$; because distinct child subtrees share no edges and only touch $v_0$ via their roots (marked by $R$), Duplicator plays independently on each $\gamma$-pool and matches $v_0 \leftrightarrow v'_0$.
- For $s = 0$, $B(h, k, 0) = 0$ is vacuous. For $s = 1$, $B(h, k, 1) = 1$: a single set move leaves $0$ rounds; a single element move in some $S_a$ is matched in $S'_1$ using $S_a \equiv_1 S'_1$.
- For $s \ge 2$, consider Round 1 of $\mathrm{EF}_s$ (WLOG Spoiler plays in $T$):
  - **Element move** $x \in S_a$: Since $S_a \equiv_s S'_1$, Duplicator chooses $x' \in S'_1$ using the winning $\mathrm{EF}_s$-strategy on $(S_a, S'_1)$, marking $x, x'$ with a fresh singleton color so $(S_a, \{x\}) \equiv_{s-1} (S'_1, \{x'\})$. The remaining $m - 1$ and $m' - 1$ subtrees in $\gamma$ satisfy $m - 1, m' - 1 \ge B(h, k, s) - 1 \ge B(h, k, s - 1)$ (using $B(0, k, s) = 2^{s-1} \ge 2^{s-2} + 1$ and for $h \ge 1$, $\widehat{\tau}(h, k+1, s-1) \ge 2$ and $B(h, k+1, s-1) \ge B(h, k, s-1) \ge 1$).
  - **Set move** $X \subseteq V(T)$: Each $(S_a, X|_{S_a})$ is a $(k+1)$-colored tree of height $\le h$, falling into one of at most $C$ distinct $\equiv_{s-1}$-classes $\delta$, where $C = 2$ if $h = 0$ (since $P_1, \dots, P_k$ are already fixed on $\gamma$ for $s \ge 1$, $X$ only splits into $v \in X$ vs $v \notin X$) and $C = \widehat{\tau}(h, k + 1, s - 1)$ if $h \ge 1$. Let $B' := B(h, k + 1, s - 1) \ge 1$, so $B(h, k, s) = C \cdot B'$.
    Crucially, for *every* class $\delta$ realized by some $(S_a, X|_{S_a})$ and *every* $S'_b \in \gamma$, because $S_a \equiv_s S'_b$, Duplicator's $\mathrm{EF}_s$-response to $X|_{S_a}$ yields a subset $X'|_{S'_b} \subseteq V(S'_b)$ with $(S'_b, X'|_{S'_b}) \in \delta$.
    Let $a_\delta$ be the number of $S_a$ falling into class $\delta$ ($\sum_\delta a_\delta = m \ge C B'$). Let $I_{\mathrm{small}} = \{\delta : a_\delta < B'\}$ and $I_{\mathrm{big}} = \{\delta : a_\delta \ge B'\}$. Note $I_{\mathrm{big}} \neq \emptyset$ (otherwise $\sum_\delta a_\delta \le C(B' - 1) < C B'$). Duplicator assigns $a'_\delta = a_\delta$ copies in $T'$ to each $\delta \in I_{\mathrm{small}}$. The remaining copies in $T'$ number
    $$m' - \sum_{\delta \in I_{\mathrm{small}}} a_\delta \;\ge\; C B' - |I_{\mathrm{small}}|(B' - 1) \;=\; |I_{\mathrm{big}}| B' + |I_{\mathrm{small}}| \;\ge\; |I_{\mathrm{big}}| B',$$
    so Duplicator assigns $\ge B'$ copies in $T'$ to each $\delta \in I_{\mathrm{big}}$. By the inductive hypothesis at $(h, k + 1, s - 1)$, Duplicator wins the remaining $s - 1$ rounds. $\square$

**Theorem 3 (Uncolored $\mathrm{MSO}_r$ Type Count Drops by One Exponential).**
*For every fixed $h \ge 1$, there exist constants $c_h, d_h, c'_h, d'_h \ge 1$ such that for all $k \ge 0, s \ge 1$:*
1. *$\widehat{\tau}(h, k, s) \le \exp^{(h+1)}(k + c_h s + d_h)$ and $B(h, k, s) \le \exp^{(h+1)}(k + (c_h + 1)s + d_h + 1)$.*
2. *(Uncolored drop) Let $P(h, s)$ be defined by $P(0, s) = 1$ and $P(h, s) = (B(h - 1, 0, s) + 1)^{P(h - 1, s)}$ (so $P(h, s) = \widehat{\tau}(h, 0, s)$ identically, and $P(h, s)$ is an upper bound on the number of distinct bottom-up pruned isomorphism types of uncolored height-$\le h$ trees — note the inequality can be strict, e.g., at $h = 2, s = 2$ there are $723 < 729 = P(2, 2)$ pruned height-$\le 2$ isomorphism types because height-$1$ subtrees cap leaves at $B(0, 0, 2) = 2 < B(1, 0, 2) = 8$). Then:*
   $$\tau(h, 0, s) \;\le\; \text{(\# pruned height-$\le h$ isomorphism types)} \;\le\; P(h, s) \;=\; \widehat{\tau}(h, 0, s) \;\le\; \exp^{(h)}\!\big(c'_h s + d'_h\big).$$

*Proof.* Observe first that $P(0, s) = 1 = \widehat{\tau}(0, 0, s)$ and $P(h, s) = (B(h-1, 0, s)+1)^{P(h-1, s)} = \widehat{\tau}(h, 0, s)$ by induction on $h$; moreover, since every node of height $j \le h$ has children of height $\le j - 1$ capped at $B(j-1, 0, s) \le B(h-1, 0, s)$, the number of distinct bottom-up pruned height-$\le h$ isomorphism types is at most $P(h, s)$.
- **Base $h = 1$:** $\widehat{\tau}(1, k, s) = 2^k(2^{s-1}+1)^{2^k} \le 2^{k + s 2^k} \le \exp^{(2)}(k + s + 1)$ (so $c_1 = 1, d_1 = 1$), and at $k = 0$: $\widehat{\tau}(1, 0, s) = 2^{s-1} + 1 \le \exp^{(1)}(s + 1)$ (so $c'_1 = 1, d'_1 = 1$). Unrolling $B(1, k, s)$ gives
  $$B(1, k, s) \;=\; \prod_{j=1}^{s-1} \widehat{\tau}(1, k + j, s - j) \;\le\; \prod_{j=1}^{s-1} 2^{2^{k + s + 1}} \;=\; 2^{(s - 1) 2^{k + s + 1}} \;\le\; \exp^{(2)}(k + 2s + 1).$$
- **Case $h = 1 \to 2$ at $k = 0$ (explicit):** Using $B(1, 0, s) + 1 \le 2^{2^{2s + 1}} + 1 \le 2^{2^{2s + 2}}$ (since $2^M + 1 \le 2^{M + 1} \le 2^{2M}$ for $M = 2^{2s+1} \ge 1$) and $\widehat{\tau}(1, 0, s) \le 2^{s + 1}$, we obtain
  $$\widehat{\tau}(2, 0, s) \;=\; \big(B(1, 0, s) + 1\big)^{\widehat{\tau}(1, 0, s)} \;\le\; \big(2^{2^{2s + 2}}\big)^{2^{s + 1}} \;=\; 2^{2^{2s + 2} \cdot 2^{s + 1}} \;=\; 2^{2^{3s + 3}} \;=\; \exp^{(2)}(3s + 3)$$
  (so $c'_2 = 3, d'_2 = 3$).
- **Inductive step $h \to h + 1$ ($h \ge 1$ for general $k$; $h \ge 2$ for $k = 0$):**
  For general $k \ge 0$, using $B(h, k, s) + 1 \le 2^{\exp^{(h)}(k + (c_h + 1)s + d_h + 2)}$ and $\widehat{\tau}(h, k, s) \le \exp^{(h+1)}(k + c_h s + d_h)$:
  $$\widehat{\tau}(h + 1, k, s) \;\le\; 2^k \big(B(h, k, s) + 1\big)^{\widehat{\tau}(h, k, s)} \;\le\; \exp^{(h+2)}(k + (c_h + 1)s + d_h + 4),$$
  and $B(h + 1, k, s) = \prod_{j=1}^{s-1} \widehat{\tau}(h + 1, k + j, s - j) \le \exp^{(h+2)}(k + (c_h + 2)s + d_h + 5)$.
  At **$k = 0$** for **$h \ge 2$**: write $X := (c_h + 1)s + d_h + 2 \ge 1$ and $Y := c'_h s + d'_h \ge 1$, so $A := \exp^{(h)}(X)$ and $E := \exp^{(h)}(Y)$ satisfy $B(h, 0, s) + 1 \le 2^A$ and $\widehat{\tau}(h, 0, s) \le E$. Because $h \ge 2$, we have $\exp^{(h-1)}(X) + \exp^{(h-1)}(Y) \le 2 \exp^{(h-1)}(\max(X, Y)) \le \exp^{(h-1)}(\max(X, Y) + 1)$ (since $2 \cdot 2^M = 2^{M+1} \le 2^{2M}$ for $M \ge 1$ when $h \ge 3$, and $2 \cdot 2^M = 2^{M+1}$ directly when $h = 2$). Therefore
  $$A \cdot E \;=\; 2^{\exp^{(h-1)}(X) + \exp^{(h-1)}(Y)} \;\le\; 2^{\exp^{(h-1)}(\max(X, Y) + 1)} \;=\; \exp^{(h)}(\max(X, Y) + 1),$$
  giving
  $$\widehat{\tau}(h + 1, 0, s) \;\le\; (2^A)^E \;=\; 2^{A \cdot E} \;\le\; \exp^{(h+1)}\!\big(\max(c_h + 1, c'_h) s + \max(d_h + 2, d'_h) + 1\big),$$
  preserving tower height **$h + 1$** instead of $h + 2$. $\square$

---

## 4. Theorem 4: Polynomial-Time Compression Barrier Against Extending $\exp^{(h+1)}$ Under ETH

**Theorem 4 (No $\exp^{(h+1)}$ ETH Reduction from `3-SAT` to Uncolored Height-$h$ Trees).**
*Fix any constant $h \ge 1$ and any constant $c > 0$. There is no polynomial-time many-one reduction from $N$-variable `3-SAT` to MSO model checking on uncolored rooted trees of height at most $h$ producing instances $(T, \phi)$ with $|V(T)| = \mathrm{poly}(N)$, quantifier rank $r \le c \log^{(h)} N$, and formula size $|\phi| \le N^{1/2}$, unless $\mathbf{NP} \subseteq \mathbf{coNP}/\mathbf{poly}$ (collapsing $\mathbf{PH}$ to $\Sigma_3^p$).*

*Proof.* Given any $n$-vertex uncolored rooted tree $T$ of height $\le h$ and quantifier rank $r \le c \log^{(h)} N$ (with $n = \mathrm{poly}(N)$), run the following bottom-up AHU canonical pruning algorithm:
1. Compute $B_j := \min\big(n,\; B(j - 1, 0, r)\big)$ for $j = 1, \dots, h$ by bottom-up memoized dynamic programming over the at most $h (r + 1)^2$ reachable triples $(h', k', s')$ with $0 \le h' \le h - 1$ and $k' + s' \le r$, performing all integer additions, multiplications, and exponentiations in **saturating arithmetic capped at $n + 1$** (so every intermediate integer fits in $O(\log n)$ bits, taking $O(h r^2 \mathrm{poly}(\log n))$ time!).
2. Assign every leaf (height $0$) canonical ID `0`.
3. For height $j = 1, 2, \dots, h$: for each node $u$ of height $j$, sort the canonical IDs of its children, cap the multiplicity of each distinct child ID at $B_j$, and assign identical capped-multiset signatures the same integer canonical ID.

By Lemma 3.1 (and bottom-up compositional replacement), the pruned tree $T'$ represented by the root's canonical signature satisfies $T' \equiv_r T$, hence $T' \models \phi \iff T \models \phi$. Total running time is $O(n \log n + h r^2 \mathrm{poly}(\log n)) = \mathrm{poly}(N)$.

Now bound the bit-length of the DAG description $\mathrm{canon}(T)$ (listing, for each height $j \in \{1, \dots, h\}$ and each distinct canonical ID occurring at height $j$ in $T$, its pairs `(child_id, capped_count)`):
- At height $j \in \{1, \dots, h - 1\}$, the number of distinct canonical IDs is at most $P(j, r) \le \exp^{(j)}(c'_j r + d'_j)$ (Theorem 3), and each pair takes $O(\log n)$ bits.
- At the root (height $h$), there is $1$ node with at most $P(h - 1, r)$ distinct child IDs, each multiplicity taking $\le \log_2(n + 1)$ bits.
- Total bit-length of $\mathrm{canon}(T)$:
  $$|\mathrm{canon}(T)| \;\le\; \left(\sum_{j=1}^{h-1} P(j, r) P(j - 1, r) + P(h - 1, r)\right) \cdot O(\log n) \;\le\; \exp^{(h - 1)}(C_h r + D_h) \cdot O(\log n).$$
- Substitute $r \le c \log^{(h)} N$ and $n = \mathrm{poly}(N)$:
  - For $h = 1$: $P(0, r) = 1$, so $|\mathrm{canon}(T)| = O(\log N) = o(N)$ bits.
  - For $h = 2$: $\exp^{(1)}(C_2 c \log \log N + D_2) \cdot O(\log N) = (\log N)^{O(1)} = o(N)$ bits.
  - For $h \ge 3$: let $u := \log^{(h - 1)} N \to \infty$, so $N = \exp^{(h - 2)}(2^u)$ and $r \le c \log_2 u$. Then
    $$\exp^{(h - 1)}(C_h c \log_2 u + D_h) \;=\; \exp^{(h - 2)}\!\big(2^{D_h} u^{C_h c}\big) \;=\; o\!\big(\exp^{(h - 2)}(2^u)\big) \;=\; o(N),$$
    and even after multiplying by $O(\log N)$, $|\mathrm{canon}(T)| = o(N)$ bits.

Composing the hypothetical polynomial-time reduction $\Phi \mapsto (T, \phi)$ with $T \mapsto \mathrm{canon}(T)$ yields a polynomial-time compression of $N$-variable `3-SAT` into $|\mathrm{canon}(T)| + |\phi| = o(N) + N^{1/2} = o(N)$ (in particular $O(N^{3 - \epsilon})$) bits, since an unbounded oracle can reconstruct $T'$ from $\mathrm{canon}(T)$ and decide $T' \models \phi$. By **Dell and van Melkebeek (*JACM* 61(4), 2014, Theorem 1)**, this implies $\mathbf{NP} \subseteq \mathbf{coNP}/\mathbf{poly}$. $\square$

---

## 5. Theorem 2: ETH-Tight $\exp^{(h)}(o(|\phi|)) \cdot \mathrm{poly}(n)$ Lower Bound on Uncolored Height-$h$ Trees ($h \ge 2$)

**Theorem 2 (ETH Lower Bound of Tower Height $h$ for ALL $h \ge 2$).**
*For every fixed constant $h \ge 2$, if there exists an MSO model-checking algorithm for uncolored rooted trees of height $h$ running in time $\exp^{(h)}(o(|\phi|)) \cdot \mathrm{poly}(n)$ (or $\exp^{(h)}(o(r)) \cdot \mathrm{poly}(n)$ where $r$ is the number of quantifiers), then ETH fails.*

*Proof.* Let $\Phi$ be a `3-SAT` instance with $N \ge 2$ variables $x_1, \dots, x_N$ and $M$ clauses $C_1, \dots, C_M$.

### Case $h = 2$ (Degree-Packed Uncolored Stars)
Set $q := \lceil \log_2 N \rceil$ and $Q := 3q + 4 = O(\log N)$. Build an uncolored height-$2$ tree $T_\Phi^{(2)}$ with root $v_0$:
- For each variable $x_i$ ($i \in \{0, \dots, N-1\}$), attach a star child $u_i$ with $2i + 1$ leaf children (max leaf index $= 2i$: bit $0$ is `0`, bits $1..q$ encode $i$).
- For each clause $C_m = (\ell_1 \lor \ell_2 \lor \ell_3)$ where $\ell_p$ is variable $i_p \in \{0, \dots, N-1\}$ with polarity $s_p \in \{0, 1\}$, set
  $$K(C_m) := 1 + 2\Big((s_1 + 2 i_1) + 2^{q+1}(s_2 + 2 i_2) + 2^{2q+2}(s_3 + 2 i_3)\Big).$$
  Since $i_p \le N - 1 \le 2^q - 1$ and $s_p \le 1$, we have $s_p + 2 i_p \le 2^{q+1} - 1$, hence
  $$K(C_m) \;\le\; 1 + 2(2^{q+1} - 1)\big(1 + 2^{q+1} + 2^{2q+2}\big) \;=\; 2^{3q+4} - 1 \;=\; 2^Q - 1 \;<\; 128 N^3$$
  (using $2^q < 2N \implies 2^Q = 16 \cdot 2^{3q} < 128 N^3$). Attach a star child $u_{C_m}$ with $K(C_m) + 1 \le 2^Q$ leaf children (max leaf index $= K(C_m)$: bit $0$ is `1`, and the three $(q+1)$-bit blocks encode $\ell_1, \ell_2, \ell_3$). Note that equality $K(C_m) + 1 = 2^Q$ occurs when $N = 2^q$ and all literals are $(2^q - 1, 1)$, which is handled seamlessly by Lemma 2.1(b).

Clearly $T_\Phi^{(2)}$ is uncolored, has exact height $2$, and has $n = O(M \cdot N^3) = \mathrm{poly}(N + M)$ vertices. The MSO sentence $\phi_{\mathrm{SAT}}^{(2)}$ existentially quantifies $X_0, \dots, X_{Q-1}, C_0, \dots, C_{Q-1}$ (enforcing Lemma 2.1's injectivity and downward-closure on the leaves of every depth-1 star $u$) and $\exists S$ (a subset of variable stars, identified by $\mathrm{maxLeaf}(w, u) \land w \notin X_0$), asserting that every clause star $y$ ($\mathrm{maxLeaf}(w, y) \land w \in X_0$) has a variable star $z$ whose bits $1..q$ match one of the three literal fields of $\max(y)$ with matching polarity in $S$. By Lemma 2.1, $|\phi_{\mathrm{SAT}}^{(2)}| = O(Q) = O(\log N)$ and $r = 2Q + O(1) = O(\log N)$. An $\exp^{(2)}(o(|\phi|)) \cdot \mathrm{poly}(n)$ algorithm decides $\Phi$ in $2^{2^{o(\log N)}} \cdot \mathrm{poly}(N) = 2^{o(N)}$ time, contradicting ETH.

### Case $h \ge 3$ (Top-Down Level-Uniform Uncolored Frick–Grohe Trees)
Define the top-down degree sequence $M_{h-1} := N + 1$, $M_j := \lceil \log_2(M_{j+1} + 1) \rceil$ for $j = h - 2, \dots, 1$, and set $q := \lceil \log_2(8 M_1 + 8) \rceil = \log^{(h - 1)} N + O(1)$ (for $h = 3$) or $q := \lceil \log_2(M_1 + 1) \rceil = \log^{(h - 1)} N + O(1)$ (for $h \ge 4$).

- **Subcase $h = 3$:** Every variable $x_i$ ($i \in \{1, \dots, N\}$) has a non-empty set of $1$-bits $B(i) \subseteq \{0, \dots, M_1 - 1\}$.
  - Variable root $z_i$ (depth $1$): attach **$1$ direct leaf child** (variable marker) plus, for each $b \in B(i)$, a depth-$2$ star child $K_{1, 8b + 8}$ (max leaf index $= 8b + 7$: low $3$ bits $= 7$, high $q - 3$ bits $= b$).
  - Clause root $y_m$ for $C_m = (\ell_1 \lor \ell_2 \lor \ell_3)$ (depth $1$): attach **$2$ direct leaf children** (clause marker) plus, for each literal $\ell_p = (i_p, s_p)$ with tag $t(p, s_p) = 2(p - 1) + s_p \in \{0, 1, 2, 3, 4, 5\}$ and each $b \in B(i_p)$, a depth-$2$ star child $K_{1, 8b + t(p, s_p) + 1}$ (max leaf index $= 8b + t(p, s_p)$: low $3$ bits $= t(p, s_p)$, high $q - 3$ bits $= b$).
- **Subcase $h \ge 4$:** Define level-$j$ uncolored trees $U_a^{(j)}$ ($a \in \{1, \dots, M_j\}$) inductively so **every** $U_a^{(j)}$ has exact height $j$ and zero leaf children at depth $< j$:
  - $U_a^{(1)} := K_{1, a}$ ($a \ge 1$, exact height $1$);
  - for $2 \le j \le h - 2$ and $a \in \{1, \dots, M_j\}$: $U_a^{(j)}$ is a root whose children are $\{ U_{c + 1}^{(j - 1)} : \text{bit } c \text{ of } a \text{ is } 1 \}$ (non-empty since $a \ge 1$).
  - Variable root $z_i$ ($i \in \{1, \dots, N\}$, depth $1$): attach **$1$ direct leaf child** plus $\{ U_{b + 1}^{(h - 2)} : \text{bit } b \text{ of } i \text{ is } 1 \}$.
  - Clause root $y_m$ (depth $1$): attach **$2$ direct leaf children** plus, for each literal $\ell_p = (i_p, s_p)$ with tag $k(p, s_p) = 2(p - 1) + s_p + 1 \in \{1, \dots, 6\}$ and each $1$-bit $b$ of $i_p$, a copy of $U_{b + 1}^{(h - 2)}$ with **$k(p, s_p)$ direct leaf children** attached to its depth-$2$ root (zero collision with its non-leaf height-$(h-3)$ children).

Attach all $z_i$ and $y_m$ to a single root $v_0$. Because $M_j = \log^{(h - 1 - j)} N + O(1)$ for $1 \le j \le h - 2$, each depth-$1$ variable or clause subtree $z_i, y_m$ has at most $O(M_{h-2} M_{h-3} \cdots M_2 M_1^2) = O(\log^2 N)$ vertices (for $h = 3$: $O(M_1^2) = O(\log^2 N)$), so $|V(T_\Phi^{(h)})| = O((N + M) \log^2 N) = \mathrm{poly}(N + M)$ with zero ceiling blowup.

The MSO sentence $\phi_{\mathrm{SAT}}^{(h)}$ uses $X_0, \dots, X_{q-1}, C_0, \dots, C_{q-1}$ on depth-$(h-1)$ stars ($\mathrm{isStar}(w) \equiv \mathrm{depth}_{h-1}(w) \land \mathrm{nonLeaf}(w)$, where $\mathrm{nonLeaf}(x) \equiv \exists z\, C(z, x)$):
- At **$h = 3$**, $\mathrm{pos}_p(z, y)$ and $\mathrm{neg}_p(z, y)$ match variable stars ($8b + 7$, low $3$ bits $= 7$) against clause stars ($8b + t(p, s)$, low $3$ bits $= t(p, s)$) by comparing **only the high $q - 3$ bits** $(X_3, \dots, X_{q-1})$ of their `maxLeaf` vertices ($\mathrm{sameHigh}(w_1, w_2) := \bigwedge_{i=3}^{q-1} (w_1 \in X_i \leftrightarrow w_2 \in X_i)$).
- At **$h \ge 4$**, $\mathrm{eq}_1(x, y)$ compares full $\mathrm{sameX}$ on `maxLeaf` of depth-$(h-1)$ stars, and $\mathrm{eq}_{j+1}(x, y)$ ($j = 1, \dots, h - 3$) quantifies only over $\mathrm{nonLeaf}$ children (automatically ignoring the $1..6$ direct leaf-tag markers on depth-$2$ clause children). Then $\mathrm{pos}_p(z, y)$ and $\mathrm{neg}_p(z, y)$ match the $\mathrm{nonLeaf}$ children of variable root $z$ (exact $1$ leaf child) against the $k(p, s)$-leaf-tagged depth-$2$ children of clause root $y$ (exact $2$ leaf children).

Each $\mathrm{eq}_{j+1}$ invokes $\mathrm{eq}_j$ once, so $|\phi_{\mathrm{SAT}}^{(h)}| = O(q + h) = O(\log^{(h - 1)} N)$ and $r = 2q + O(h) = O(\log^{(h - 1)} N)$.

If MSO model checking on uncolored height-$h$ trees ran in $\exp^{(h)}(o(|\phi|)) \cdot \mathrm{poly}(n)$ time, letting $u := \log^{(h - 2)} N$ (so $N = \exp^{(h - 2)}(u)$ and $|\phi| = O(\log_2 u)$), `3-SAT` would be solved in
$$\exp^{(h)}(o(\log_2 u)) \cdot \mathrm{poly}(N) \;=\; 2^{\exp^{(h - 2)}(u^{o(1)})} \cdot \mathrm{poly}(N) \;=\; 2^{o(N)},$$
contradicting ETH. $\square$

---

## 6. Theorem 1: Full $\exp^{(h+1)}$ Tower Lower Bound on Uncolored Height-$h$ Trees ($h \ge 1$)

**Theorem 1 (Tightness of Gajarský–Hliněný's Tower Height $h + 1$ on Uncolored Trees).**
*Fix any constant $h \ge 1$. Consider MSO model checking on uncolored rooted trees of height $h$ with $n$ vertices and formula $\phi$ of quantifier count $r$ and size $|\phi|$:*
1. *If there exists an algorithm running in time $\exp^{(h+1)}(o(|\phi|)) \cdot \mathrm{poly}(n)$ (or $\exp^{(h+1)}(o(r)) \cdot \mathrm{poly}(n)$), then $\mathbf{NE} \subseteq \mathrm{DTIME}(2^{o(2^m)})$ (`NE-ETH` fails).*
2. *If there exists an algorithm running in time $\exp^{(h)}(o(|\phi|)) \cdot \mathrm{poly}(n)$ (for $h \ge 2$) or $\exp^{(1)}(O(|\phi|)) \cdot \mathrm{poly}(n)$ (for $h = 1$), then $\mathbf{E} = \mathbf{NE}$.*

*Proof.* Let $L \subseteq \{1\}^*$ be an arbitrary tally language in $\mathbf{NP}$, decided by a fixed 1-tape NTM $M$ in time $\le N^c$ ($c \ge 1$) on input $1^N$ (we handle finitely many small $N$ by table lookup, so assume $N \ge 2$ and $\log^{(h)} N \ge 2$). Set $K := \lceil \log_2(N^c + 2) \rceil \ge 2$ and $W := 2^K \in [N^c + 2,\, 2N^c + 4)$, so $M$'s computation on $1^N$ is captured by a $W \times W$ tableau of $W^2 = 2^{2K} = O(N^{2c})$ cells $(t, s) \in \{0, \dots, W - 1\}^2$.

### Case $h = 1$ (Uncolored Stars $K_{1, W^2}$)
Let $T_1(N) := K_{1, W^2}$ (uncolored height-$1$ star with $n = W^2 + 1 = O(N^{2c})$ vertices).
The MSO sentence $\phi_{M, N}^{(1)}$ existentially quantifies:
- $X_0, \dots, X_{K-1}$ and carry sets $C_0, \dots, C_{K-1}$ (encoding time $t(u) \in \{0, \dots, 2^K - 1\}$ on each leaf $u$);
- $Y_0, \dots, Y_{K-1}$ and carry sets $D_0, \dots, D_{K-1}$ (encoding tape position $s(u) \in \{0, \dots, 2^K - 1\}$ on each leaf $u$);
- $O(1)$ tableau-symbol sets $A_1, \dots, A_\ell$ (depending only on $M$).

Enforce injectivity of $(t(u), s(u))$ on the $W^2 = 2^{2K}$ leaves via $\forall u \forall v\, ((C(u, v_0) \land C(v, v_0) \land u \neq v) \to \neg(\mathrm{sameX}(u, v) \land \mathrm{sameY}(u, v)))$ — since there are $2^{2K}$ leaves and $2^{2K}$ bit-pairs, $(t, s)$ is automatically a bijection onto $\{0, \dots, W - 1\}^2$.
Using Lemma 2.1, $\mathrm{same}_t, \mathrm{succ}_t, \mathrm{same}_s, \mathrm{succ}_s$ each have formula size $O(K) = O(\log N)$. On row $t = 0$ ($\bigwedge_{i=0}^{K-1} \neg(u \in X_i)$), test $s(u) < N$ (initial input `1`s vs blanks $\square$) via the exact linear-size Horner formula $L_{K-1}(u)$ defined from the bits $b_0, \dots, b_{K-1}$ of $N$:
$$L_0(u) := \begin{cases} \neg(u \in Y_0) & b_0 = 1, \\ \bot & b_0 = 0, \end{cases} \qquad L_i(u) := \begin{cases} \neg(u \in Y_i) \lor L_{i-1}(u) & b_i = 1, \\ \neg(u \in Y_i) \land L_{i-1}(u) & b_i = 0. \end{cases}$$
Finally assert local $2 \times 3$ transition legality of $M$ between $(t, s)$ and $(t + 1, s - 1), (t + 1, s), (t + 1, s + 1)$ and presence of an accepting state on row $t = W - 1$ ($\bigwedge_i (u \in X_i)$).
Total size: $|\phi_{M, N}^{(1)}| = O(K) = O(\log N)$, quantifier count $r = 4K + O(1) = O(\log N)$, tree size $n = \mathrm{poly}(N)$.

### Case $h \ge 2$ (Top-Down Degree-Capped Uncolored Tree $T_h(N)$)
Define the top-down degree sequence $m_{h-1} := K$, $m_j := \lceil \log_2 m_{j+1} \rceil$ for $j = h - 2, \dots, 1$, and $q := \lceil \log_2(m_1 + \mathbf{1}_{h = 2}) \rceil = \log^{(h)} N + O(1)$.
Define the canonical uncolored tree $T_j^*$ of height $j$ inductively: $T_0^* = K_1$, and $T_j^*$ consists of a root with $m_j$ copies of $T_{j-1}^*$ ($1 \le j \le h - 1$).
Now build $T_h(N)$ (exact height $h$): take a global root $v_0$ with $W^2$ depth-$1$ children, each a copy of $T_{h-1}^*$, and attach **$1$ extra direct leaf child** to the depth-$1$ root of exactly **$N$** of those $W^2$ children (the `INPUT_ONE` nodes).

- **Tree size:** $|V(T_{h-1}^*)| = O(\prod_{j=1}^{h-1} m_j) = O(\prod_{j=1}^{h-1} \log^{(j)} W) = O(\log^2 N)$, so $n = |V(T_h(N))| = O(W^2 \log^2 N) = \mathrm{poly}(N)$ with **zero ceiling blowup**, constructible in $\mathrm{poly}(N)$ time.
- **Identifying `INPUT_ONE` and bit-position children in FO/MSO:**
  - If $h \ge 3$: every non-marker child of a depth-$1$ node $u$ has height $h - 2 \ge 1$ ($\mathrm{nonLeaf}$), while an `INPUT_ONE` node has a direct leaf child: $\mathrm{isInputOne}(u) \equiv \exists w\, (C(w, u) \land \neg \mathrm{nonLeaf}(w))$, and bit-position children are $\mathrm{isBitPos}(w) \equiv \mathrm{nonLeaf}(w)$.
  - If $h = 2$: non-`INPUT_ONE` depth-$1$ nodes have $K$ leaves numbered $\{0, \dots, K - 1\}$, while `INPUT_ONE` nodes have $K + 1$ leaves numbered $\{0, \dots, K\}$ (since $2^q \ge K + 1$). Since $1 \le N < W^2$, both types occur, so
    $$\mathrm{isBitPos}(w) \;\equiv\; \forall u'\, \big(\mathrm{depth}_1(u') \to \exists w'\, (C(w', u') \land \mathrm{sameX}(w, w'))\big),$$
    $$\mathrm{isInputOne}(u) \;\equiv\; \exists w\, \big(C(w, u) \land \neg \mathrm{isBitPos}(w)\big).$$
- **Inductive numbering across levels $0, 1, \dots, h - 1$:**
  The MSO sentence $\phi_M^{(h)}$ existentially quantifies:
  - $X_0, \dots, X_{q-1}, C_0, \dots, C_{q-1}$ on depth-$h$ leaves, enforcing Lemma 2.1's injectivity and downward-closure inside every depth-$(h-1)$ star (defining $\mathrm{eq}_0 := \mathrm{sameX}$ and $\mathrm{less}_0 := \mathrm{less}_X$);
  - for each intermediate level $j = 1, \dots, h - 2$, a single set variable $B_j$ on depth-$(h - j + 1)$ nodes, assigning each depth-$(h - j)$ node $v$ an $m_j$-bit integer $\mathrm{val}_j(v) \in \{0, \dots, 2^{m_j} - 1\}$ via its $m_j$ children (numbered $0, \dots, m_j - 1$ by level $j - 1$). Using $\mathrm{eq}_{j-1}, \mathrm{less}_{j-1}$, define $\mathrm{eq}_j(u, v)$, $\mathrm{less}_j(u, v)$ (highest differing bit has $0$ in $u$ and $1$ in $v$), and $\mathrm{succ}_j(u, v)$ (lowest $0$-bit $w^*$ of $u$ flips $0 \to 1$, all lower bits flip $1 \to 0$, all higher bits match), and enforce injectivity + downward-closure under $\mathrm{succ}_j$ among the $m_{j+1}$ bit-position children of every depth-$(h - j - 1)$ node (bijecting them onto $\{0, \dots, m_{j+1} - 1\}$);
  - at depth $1$, two set variables $B^{(t)}_{h-1}, B^{(s)}_{h-1}$ on the $K$ $\mathrm{isBitPos}$-children of each depth-$1$ node $u$, encoding $(t(u), s(u)) \in \{0, \dots, 2^K - 1\}^2 = \{0, \dots, W - 1\}^2$. Enforce injectivity across the $W^2$ depth-$1$ nodes $\implies$ automatic bijection onto $\{0, \dots, W - 1\}^2$;
  - enforce that every `INPUT_ONE` node $u$ has $t(u) = 0$ and that `INPUT_ONE` is downward-closed under $<_{s}$ on row $t = 0$: since there are exactly $N$ `INPUT_ONE` nodes, they must occupy exactly cells $(0, 0), (0, 1), \dots, (0, N - 1)$;
  - existentially quantify $A_1, \dots, A_\ell$ ($O(1)$ sets on depth-$1$ nodes) and verify the initial row $t = 0$, local $2 \times 3$ transition legality via $\mathrm{same}_t, \mathrm{succ}_t, \mathrm{same}_s, \mathrm{succ}_s$, and acceptance on row $t = W - 1$.

Because $h$ is a fixed constant, expanding $\mathrm{eq}_j, \mathrm{less}_j, \mathrm{succ}_j$ down $h - 1 = O(1)$ levels multiplies the base size $O(q)$ by at most a constant $O_h(1)$:
$$r \;=\; 2q + O_h(1) \;=\; O_h(\log^{(h)} N), \qquad |\phi_M^{(h)}| \;=\; O_h(q) \;=\; O_h(\log^{(h)} N).$$

### Complexity Consequences
By Book's correspondence (encoding $w \in \{0, 1\}^m$ as $N = \mathrm{int}(1w) \in [2^m, 2^{m+1})$, so $N = \Theta(2^m)$ and $L \in \mathbf{NE} \iff L_{\mathrm{tally}} \in \mathrm{TALLY} \cap \mathbf{NP}$):
1. Suppose an algorithm decides MSO on uncolored height-$h$ trees in time $\exp^{(h+1)}(o(|\phi|)) \cdot \mathrm{poly}(n)$. Letting $u := \log^{(h - 1)} N$ ($N = \exp^{(h - 1)}(u)$, $|\phi| = O_h(\log_2 u)$ for $h \ge 2$, and $|\phi| = O(\log N)$ for $h = 1$), the algorithm decides $1^N \in L_{\mathrm{tally}}$ (hence $w \in L \in \mathbf{NE}$) in deterministic time
   $$\exp^{(h+1)}\!\big(o(\log^{(h)} N)\big) \cdot \mathrm{poly}(N) \;=\; 2^{\exp^{(h-1)}(u^{o(1)})} \cdot \mathrm{poly}(N) \;=\; 2^{o(N)} \;=\; 2^{o(2^m)},$$
   refuting `NE-ETH`.
2. Suppose an algorithm runs in time $\exp^{(h)}(o(|\phi|)) \cdot \mathrm{poly}(n)$ (for $h \ge 2$) or $\exp^{(1)}(O(|\phi|)) \cdot \mathrm{poly}(n)$ (for $h = 1$). Then it decides $1^N \in L_{\mathrm{tally}}$ in deterministic time:
   - for $h = 1$: $2^{O(\log N)} \cdot \mathrm{poly}(N) = \mathrm{poly}(N) = 2^{O(m)}$;
   - for $h \ge 2$: $\exp^{(h)}(o(\log^{(h)} N)) \cdot \mathrm{poly}(N) = o(N) \cdot \mathrm{poly}(N) = \mathrm{poly}(N) = 2^{O(m)}$;
   so $\mathrm{TALLY} \cap \mathbf{NP} = \mathrm{TALLY} \cap \mathbf{P}$, i.e., $\mathbf{E} = \mathbf{NE}$. $\square$

---

## 7. Verification Receipt

[`verify.py`](verify.py) (pure Python stdlib, verified AST-free of floats and `ast.Div`) mechanically checks, aligned verbatim with Theorems 1–4 above:
1. **Theorem 1:** Literal MSO set-witness construction and evaluation (`carryAx`, `sameX`, `pred_X`, `less_X`, `isBitPos`, `isInputOne`, `eq_j`, `less_j`, `succ_j`, `INPUT_ONE` downward-closure on row $t = 0$, $2 \times 3$ local NTM transition windows, and final-row acceptance) directly on $T_1(N), T_2(N), T_3(N)$ (including the tight $h = 2, K + 1 = 2^q$ boundary at $K = 3, W = 8, q = 2$, and both YES and NO inputs $N = 2, 3, 4$), plus exhaustive verification of Horner $L_{K-1}(u)$ ($K = 5$), inductive bit-vector `succ_j`/`less_j` ($m = 1..4$), and top-down sizing up to $h = 5$ ($W = 65536$).
2. **Theorem 2:** Exhaustive verification of $O(q)$-size carry-chain `pred_X` ($q = 1..6$) and concrete end-to-end uncolored tree reductions at $h = 2, 3, 4$ on SAT and UNSAT `3-SAT` instances, including the tight boundary $K(C_m) = 2^Q - 1$ at $h = 2, N = 2$ and $N = 3$ ($K(C_m) = 731 \le 1023 < 3456 = 128 N^3$).
3. **Theorem 3:** Exact EF-game recurrences $\widehat{\tau}(h, k, s), B(h, k, s), P(h, s)$, closed-form tower bounds (including explicit $h = 1 \to 2$ bound $\exp^{(2)}(3s + 3)$ and exact pruned height-$\le 2$ isomorphism count `723 < 729 = P(2, 2)` at $s = 2$), and exact MSO rank-$2$ and rank-$3$ star thresholds ($B(0,0,2)=2, B(0,0,3)=4$).
4. **Theorem 4:** Bottom-up saturating-arithmetic DP for $B_j = \min(n, B(j-1, 0, r))$, AHU canonical pruning equivalence, and exact bit-length compression checks.
