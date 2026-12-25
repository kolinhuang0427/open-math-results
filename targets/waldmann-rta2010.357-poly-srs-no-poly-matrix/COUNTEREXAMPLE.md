# Counterexample: A String Rewriting System with Cubic Derivational Complexity and No Polynomially Bounded Matrix Interpretation

## 1. Question and Scope

In *Polynomially Bounded Matrix Interpretations* (*RTA 2010*, *LIPIcs* **6**:357–372, `doi:10.4230/LIPIcs.RTA.2010.357`), Section 10 (*Discussion*, p. 370 / PDF p. 14), Johannes Waldmann asks:

> "Does there exist a rewriting system with polynomially bounded complexity that does not admit a polynomially bounded matrix interpretation? It is easy to answer “yes” for term rewriting: it was already noted in [End08] that the ground rewriting system `{f(a, b) → f(b, b), f(b, a) → f(a, a)}` does not admit a matrix interpretation. Its derivational complexity obviously is linear. The question seems much harder for string rewriting, even in the following restricted setting: Do all match-bounded string rewriting systems have a polynomially (even linearly) bounded matrix interpretation?"

We answer the **general string rewriting question in the affirmative** (**YES**): we construct an explicit 15-rule string rewriting system $S^*$ over a 10-letter alphabet $\Sigma$ such that:

1. $S^*$ is terminating with cubic derivational complexity $\mathrm{dc}_{S^*}(N) \le 95 N^3$ for all $N \ge 1$ (and $\mathrm{dc}_{S^*}(N) = \Theta(N^3)$).
2. $S^*$ admits **no** strictly compatible, monotone, polynomially bounded matrix interpretation over $\mathbb{N}$ of any dimension $d \ge 1$.

**Explicit non-claims.** Because $\mathrm{dc}_{S^*}(N) = \Theta(N^3)$ is not linear, $S^*$ is **not** match-bounded. This construction does **not** settle Waldmann's restricted question for match-bounded string rewriting systems, nor the concrete challenges `z001` / `z086`, nor the $\mathbb{Q}$-weighted automaton decidability question on p. 371.

---

## 2. Construction of the SRS $S^*$

Let $\Sigma := \{X, Y, R, f, L, M, a, A, b, B\}$ (10 symbols), partitioned into:
- delimiters $\mathcal{D} := \{X, Y\}$,
- markers $\mathcal{K} := \{R, f, L, M\}$,
- $a$-symbols $\mathcal{A} := \{a, A\}$,
- $b$-symbols $\mathcal{B} := \{b, B\}$.

Define the 15-rule string rewriting system $S^*$ over $\Sigma$ by:

1. **$R$-rules (2):** `RA -> AR`, `Ra -> Af`
2. **$f$-rules (4):** `fa -> af`, `fB -> Bf`, `fb -> BL`, `fY -> BMY`
3. **$L$-rules (4):** `aL -> La`, `BL -> LB`, `AL -> LA`, `XL -> XR`
4. **$M$-rules (5):** `AM -> Ma`, `aM -> Ma`, `BM -> Mb`, `bM -> Mb`, `XM -> XR`

Note that the left-hand sides are pairwise distinct and have no overlaps involving the same single marker (each rule contains exactly one marker in $\mathcal{K}$, so two markers never interact directly).

*(Intuition.)* Inside $X R a^n b^m Y$ with $0 \le m < n$, the marker bounces back and forth in $m$ rounds, pairing one leading $a$ (marked $A$) with one $b$ (marked $B$) per round. When all $m$ copies of $b$ are marked $B$, at least one $a$ remains, so $f$ reaches $Y$, appends one new $B$, and spawns $M$, which resets all symbols to lowercase and restarts at $X R a^n b^{m+1} Y$. Once $m = n$, all $n$ copies of $a$ become $A$ while all $n$ copies of $b$ become $B$, so $R$ halts at $B$. Thus $X R a^n b^m Y$ increments the $b$-count up to $n$ and stops — a strictly monotone ordering $a^n b^0 \succ a^n b^1 \succ \dots \succ a^n b^n$ that is incompatible with the eventual weak periodicity $(B_{\mathrm{trim}}^m)_{i,j} \le (B_{\mathrm{trim}}^{m+p})_{i,j}$ of any polynomially growing nonnegative matrix $B_{\mathrm{trim}}$.

---

## 3. Lemma 1: Exact Key Derivation and Cubic Lower Bound

**Lemma 1.** *For all integers $n \ge 1$ and $0 \le m < n$,*
$$X R a^n b^m Y \;\longrightarrow_{S^*}^+\; X R a^n b^{m+1} Y$$
*in exactly $(m + 1)(2n + m + 3)$ steps (and this derivation is unique, as at every intermediate step exactly one rule applies). Consequently, for all integers $n \ge 1$ and $0 \le m < k \le n$, we have $X R a^n b^m Y \to_{S^*}^+ X R a^n b^k Y$, and*
$$\mathrm{dc}_{S^*}(n + 3) \;\ge\; \sum_{m=0}^{n-1} (m + 1)(2n + m + 3) \;=\; \frac{n(n+1)(8n+7)}{6} \;=\; \Omega(n^3).$$

*Proof.* Fix $n \ge 1$ and $0 \le m < n$. Every intermediate word contains a single marker in $\mathcal{K}$ and is therefore rewritten deterministically.

- **Round $k$ (for $k = 0, 1, \dots, m - 1$).** Starting from $X R A^k a^{n-k} B^k b^{m-k} Y$:
  1. `RA -> AR` applies $k$ times, yielding $X A^k R a^{n-k} B^k b^{m-k} Y$.
  2. `Ra -> Af` applies once (since $n - k \ge n - m + 1 \ge 2$), yielding $X A^{k+1} f a^{n-k-1} B^k b^{m-k} Y$.
  3. `fa -> af` applies $n - k - 1$ times and `fB -> Bf` applies $k$ times, yielding $X A^{k+1} a^{n-k-1} B^k f b^{m-k} Y$.
  4. `fb -> BL` applies once (since $m - k \ge 1$), yielding $X A^{k+1} a^{n-k-1} B^{k+1} L b^{m-k-1} Y$.
  5. Rules `BL -> LB` ($k+1$ times), `aL -> La` ($n-k-1$ times), and `AL -> LA` ($k+1$ times) move `L` across all $n + k + 1$ symbols to its left, yielding $X L A^{k+1} a^{n-k-1} B^{k+1} b^{m-k-1} Y$.
  6. `XL -> XR` applies once, yielding $X R A^{k+1} a^{n-k-1} B^{k+1} b^{m-k-1} Y$.

  Round $k$ uses $k + 1 + (n - k - 1) + k + 1 + (n + k + 1) + 1 = 2(n + k) + 3$ steps.

- **Final round ($k = m$).** Starting from $X R A^m a^{n-m} B^m Y$:
  1. `RA -> AR` applies $m$ times, `Ra -> Af` once (since $n - m \ge 1$), `fa -> af` $n - m - 1$ times, and `fB -> Bf` $m$ times, yielding $X A^{m+1} a^{n-m-1} B^m f Y$ (in $n + m$ steps).
  2. `fY -> BMY` applies once, yielding $X A^{m+1} a^{n-m-1} B^{m+1} M Y$.
  3. Rules `BM -> Mb` ($m+1$ times), `aM -> Ma` ($n-m-1$ times), and `AM -> Ma` ($m+1$ times) reset all $n + m + 1$ symbols to the left of $M$, yielding $X M a^n b^{m+1} Y$.
  4. `XM -> XR` applies once, yielding $X R a^n b^{m+1} Y$.

  The final round uses $(n + m) + 1 + (n + m + 1) + 1 = 2(n + m) + 3$ steps.

Summing over $k = 0, \dots, m$ yields
$$\sum_{k=0}^{m} (2n + 2k + 3) \;=\; (m + 1)(2n + 3) + m(m + 1) \;=\; (m + 1)(2n + m + 3).$$
Chaining for $m = 0, 1, \dots, n - 1$ starts at $X R a^n Y$ (length $n + 3$) and reaches $X R a^n b^n Y$ in $\sum_{m=0}^{n-1} (m+1)(2n+m+3) = \frac{n(n+1)(2n+3)}{2} + \frac{(n-1)n(n+1)}{3} = \frac{n(n+1)(8n+7)}{6}$ steps (note that from $X R a^n b^n Y$ the system runs $n$ more rounds and skips $A^n$, reaching normal form $X A^n R B^n Y$, so this is a valid lower bound on $\mathrm{dc}_{S^*}(n + 3)$). $\square$

---

## 4. Theorem 2: Cubic Upper Bound on Derivational Complexity

**Theorem 2.** *The SRS $S^*$ is terminating and satisfies $\mathrm{dc}_{S^*}(N) \le 95 N^3$ for all $N \ge 1$ (and $\mathrm{dc}_{S^*}(0) = 0$). Combined with Lemma 1, $\mathrm{dc}_{S^*}(N) = \Theta(N^3)$.*

*Proof.* Every rule of $S^*$ preserves the number of occurrences of $X$ and $Y$, and no symbol ever crosses $X$ or $Y$. Thus any derivation starting from a word $w \in \Sigma^*$ of length $N$ decomposes independently across the maximal factors of $w$ between delimiters. Each such chunk has one of the four boundary forms
$$d_L \, u_0 \, d_R, \qquad d_L \in \{\varepsilon, X\},\quad d_R \in \{\varepsilon, Y\},\quad u_0 \in (\Sigma \setminus \{X, Y\})^*.$$
If the chunks have interior lengths $L_1, \dots, L_r$, then $\sum_{i=1}^r L_i \le N$, and chunks with $L_i = 0$ admit no rewrite steps. Since $\sum_{i=1}^r 95 L_i^3 \le 95 \bigl(\sum_{i=1}^r L_i\bigr)^3 \le 95 N^3$, it suffices to prove that every single chunk $d_L u_0 d_R$ with $L := |u_0| \ge 1$ has maximum derivation length at most $95 L^3$.

Fix such a chunk and consider any derivation $d_L u_0 d_R \to d_L u_1 d_R \to \cdots \to d_L u_T d_R$, with $u_t \in (\Sigma \setminus \{X, Y\})^*$ for all $t$. We record four structural invariants:

1. **Invariance of markers and their order.** Every rule replaces a single symbol in $\mathcal{K} = \{R, f, L, M\}$ by a single symbol in $\mathcal{K}$ and never swaps two symbols of $\mathcal{K}$. Thus $K := |u_t|_{\mathcal{K}} = |u_0|_{\mathcal{K}} \le L$ is constant, and we may track the $K$ marker occurrences individually as $m_1, m_2, \dots, m_K$ from left to right throughout the derivation.

2. **Invariance of $a$-count.** Inspection of all 15 rules shows every rule preserves the number of symbols in $\mathcal{A} = \{a, A\}$. Thus $A_0 := |u_t|_{\mathcal{A}} = |u_0|_{\mathcal{A}} \le L$ is constant.

3. **Chunk length.** Rule 6 (`fY -> BMY`) increases $|u_t|$ by $1$; all other 14 rules preserve $|u_t|$. Let $S$ denote the total number of times rule 6 fires in the derivation. Then $|u_t| \le L + S$ for all $t$.

4. **Bound on $S$ (firings of `fY -> BMY`).** We claim $S \le A_0 + 1 \le L + 1$:
   - If $K = 0$ or $d_R = \varepsilon$, then `fY -> BMY` cannot fire, so $S = 0$.
   - If $K \ge 2$ and $d_R = Y$, only the rightmost marker $m_K$ can fire `fY -> BMY`, turning $m_K$ into $M$. The only rule leaving state $M$ is `XM -> XR` (rule 15). Because $m_1, \dots, m_{K-1}$ remain strictly to the left of $m_K$ throughout, $m_K$ can never be adjacent to $X$, so it remains $M$ forever after its first firing of rule 6. Hence $S \le 1 \le A_0 + 1$.
   - If $K = 1$, $d_R = Y$, and $d_L = \varepsilon$, rule 15 (`XM -> XR`) can never fire, so again $S \le 1 \le A_0 + 1$.
   - If $K = 1$, $d_L = X$, and $d_R = Y$, suppose $S \ge 2$, and let $t_1 < t_2 < \dots < t_S$ be the steps where `fY -> BMY` fires. Define $\mathrm{lower} : \{a, A, b, B\}^* \to \{a, b\}^*$ by $a, A \mapsto a$ and $b, B \mapsto b$. For any $z \in \{a, b\}^*$, let $p(z)$ be the length of the maximal leading prefix of $a$'s in $z$, and let $q(z) := |z|_b$ be the total number of $b$'s in $z$.
     - Immediately after step $t_j$ ($1 \le j \le S$), the chunk has the form $X w_j B M Y$ with $w_j \in \{a, A, b, B\}^*$. Since $K = 1$, rules 11–14 deterministically carry $M$ left across $w_j B$ and rule 15 turns `XM -> XR`, yielding $X R z_j Y$ where $z_j := \mathrm{lower}(w_j)\,b \in \{a, b\}^*$. In particular, $p(z_j) \le |z_j|_a = A_0$ and $q(z_j) \ge 1$.
     - Now trace the unique derivation starting from $X R z Y$ for any $z \in \{a, b\}^*$. Rules 1–5 and 7–10 never change $\mathrm{lower}(z)$. In each pass starting from $X R \tilde{z} Y$ (with $\mathrm{lower}(\tilde{z}) = z$): `R` skips leading $A$'s (rule 1); if the next symbol is $b$, $B$, or $Y$, the derivation halts (no rule applies). Otherwise the next symbol is an $a$ in the leading $a$-run of $z$; rule 2 turns it into $A$ and spawns $f$. Marker $f$ skips remaining $a$'s and $B$'s (rules 3–4). If any $b$ remains in $\tilde{z}$, rule 5 turns the leftmost remaining $b$ into $B$ and bounces $L$ back to `XL -> XR` (rules 7–10), completing one round in which the number of $A$'s in the leading $a$-run increases by $1$ and the number of remaining $b$'s decreases by $1$. If no $b$ remains in $\tilde{z}$, $f$ reaches $Y$ and fires rule 6 (`fY -> BMY`), producing $w' B M Y$ with $\mathrm{lower}(w') = z$ and thus resetting to $X R (z b) Y$.
     - Consequently, starting from $X R z_j Y$, rule 6 fires again if and only if $q(z_j) < p(z_j)$ (so all $q(z_j)$ copies of $b$ are consumed while at least one $a$ of the leading $a$-run remains), and when it does fire, the next reset word is $z_{j+1} = z_j b$. Since $p(z_j) \ge 1$, appending $b$ preserves the leading $a$-run: $p(z_{j+1}) = p(z_j) = p(z_1) \le A_0$, while $q(z_{j+1}) = q(z_j) + 1$.
     - By induction, $q(z_{S-1}) = q(z_1) + (S - 2) \ge S - 1$. Since step $t_S$ fires rule 6 from $X R z_{S-1} Y$, we have $S - 1 \le q(z_{S-1}) < p(z_{S-1}) \le A_0$, so $S \le A_0 < A_0 + 1$.

   In all cases, $S \le L + 1$, and therefore the maximum interior length satisfies
   $$\ell_{\max} := L + S \;\le\; 2L + 1 \;\le\; 3L \qquad (\text{since } L \ge 1).$$

We now bound the total number of steps $T$ by partitioning all 15 rules into five disjoint groups:

- **Group (a): Rule 6 (`fY -> BMY`).** Fires $S \le L + 1$ times.
- **Group (b): Rule 15 (`XM -> XR`).** Only $m_1$ can be adjacent to $X$. A marker can enter state $M$ only initially (at $t = 0$) or via rule 6 (at most $S$ times, and only on $m_1$ when $K = 1$). Thus $m_1$ enters state $M$ at most $S + 1$ times, so rule 15 fires at most $S + 1 \le L + 2$ times.
- **Group (c): Rules 11–14 (`M`-moves).** Each time any marker $m_j$ is in state $M$, rules 11–14 strictly decrease its index within $u_t$ (which lies in $\{0, \dots, \ell_{\max} - 1\}$). Across all $K$ markers, there are at most $K + S$ entries into state $M$ (at most $K$ at $t = 0$, plus $S$ from rule 6), and each $M$-phase takes at most $\ell_{\max} - 1$ moves. Total: $\le (K + S)(\ell_{\max} - 1) \le (2L + 1)\ell_{\max}$.
- **Group (d): Rules 1–5, 7–9 on markers $m_2, \dots, m_K$.** For each $j \ge 2$, marker $m_j$ is never adjacent to $X$ and so never fires rules 10 or 15. Thus $m_j$ never leaves state $M$ once it enters $M$, and its transitions among $\{R, f, L\}$ follow the acyclic order $R \to f \to L$: rules 1–5 strictly increase the index of $m_j$ within $u_t$ (at most $\ell_{\max} - 1$ times), and rules 7–9 strictly decrease it (at most $\ell_{\max} - 1$ times). Over all $K - 1 \le L - 1$ markers (or $0$ if $K \le 1$): $\le 2(L - 1)\ell_{\max}$.
- **Group (e): Rules 1–5, 7–10 on marker $m_1$.** Partition the steps where $m_1 \in \{R, f, L\}$ into maximal *epochs* separated by firings of rule 6 on $m_1$. Since rule 6 fires at most $S$ times, there are at most $S + 1 \le L + 2$ epochs.

  *Key monotonicity inside an epoch:* We claim that during any single epoch of $m_1$, the number of occurrences of $b$ strictly between $m_1$ and $m_2$ (or strictly to the right of $m_1$, if $K = 1$) never increases. Indeed:
  - Rules 1–5 and 7–10 applied by $m_1$ never create $b$ (and rule 5 destroys one $b$ in that region).
  - If $K \ge 2$, the only rules that create a $b$ are rules 13–14 (`BM -> Mb`, `bM -> Mb`), which place the $b$ strictly to the **right** of the marker $M$; thus $m_2$ never creates a $b$ to its left (nor does it move any $b$ from its right to its left).
  - Markers $m_3, \dots, m_K$ stay strictly to the right of $m_2$ and never modify the region between $m_1$ and $m_2$.

  At the start of an epoch, the region holds fewer than $\ell_{\max}$ symbols $b$. Therefore, within one epoch:
  - rule 5 (`fb -> BL`) fires at most $\ell_{\max}$ times;
  - rule 10 (`XL -> XR`) fires at most $\ell_{\max} + 1$ times (at most once before the first rule 5, if $m_1$ begins the epoch in state $L$, plus at most once after each rule 5);
  - splitting the epoch at each firing of rule 10 yields at most $\ell_{\max} + 2$ *rounds*, each consisting of zero or more steps of rules 1–5 (strictly increasing $m_1$'s index, hence $\le \ell_{\max} - 1$ steps) followed by zero or more steps of rules 7–9 (strictly decreasing $m_1$'s index, hence $\le \ell_{\max} - 1$ steps).

  Hence each epoch performs at most $(\ell_{\max} + 2)\cdot 2(\ell_{\max} - 1) + (\ell_{\max} + 1) = 2\ell_{\max}^2 + 3\ell_{\max} - 3 \le 2\ell_{\max}^2 + 3\ell_{\max}$ steps. Over at most $L + 2$ epochs, group (e) performs at most $(L + 2)(2\ell_{\max}^2 + 3\ell_{\max})$ steps.

Summing groups (a)–(e) and substituting $\ell_{\max} \le 3L$ (with $L \ge 1$) yields:
$$\begin{aligned} T &\;\le\; (L + 1) + (L + 2) + (2L + 1)\ell_{\max} + 2(L - 1)\ell_{\max} + (L + 2)(2\ell_{\max}^2 + 3\ell_{\max}) \\ &\;=\; (2L + 3) + (4L - 1)\ell_{\max} + (L + 2)(2\ell_{\max}^2 + 3\ell_{\max}) \\ &\;\le\; (2L + 3) + (4L - 1)(3L) + (L + 2)(18L^2 + 9L) \\ &\;=\; 18L^3 + 57L^2 + 17L + 3 \\ &\;\le\; (18 + 57 + 17 + 3)L^3 \;=\; 95 L^3. \end{aligned}$$
This proves $\mathrm{dc}_{S^*}(N) \le 95 N^3$ for all $N \ge 1$ (and hence termination of $S^*$). $\square$

---

## 5. No Polynomially Bounded Matrix Interpretation

We follow Waldmann's exact definition (*RTA 2010*, §2, pp. 358–360): a $d$-dimensional monotone matrix interpretation over $\mathbb{N}$ assigns to each symbol $c \in \Sigma$ an affine function $[c] : \mathbb{N}^d \to \mathbb{N}^d$, $x \mapsto M_c x + v_c$, with $M_c \in \mathbb{N}^{d\times d}$, $v_c \in \mathbb{N}^d$, and $(M_c)_{1,1} \ge 1$, extended homomorphically by $[cw](x) = [c]([w](x))$. It is represented as a semigroup homomorphism $\mu : \Sigma^* \to \mathbb{N}^{(d+1)\times(d+1)}$ by setting
$$\mu(c) := \begin{pmatrix} M_c & v_c \\ 0 & 1 \end{pmatrix},$$
so that $\mu(uv) = \mu(u)\mu(v)$ and the top component of $[w](\vec{0})$ equals $\mu(w)_{1,d+1}$. Compatibility with $S^*$ requires that for every rule $l \to r$ of $S^*$, we have $M_l \ge M_r$ entrywise, $v_l \ge v_r$ entrywise, and $(v_l)_1 > (v_r)_1$ (equivalently $\mu(l) \ge \mu(r)$ and $\mu(l)_{1,d+1} > \mu(r)_{1,d+1}$). Since $(M_c)_{1,1} \ge 1$ for all $c \in \Sigma$, compatibility and monotonicity imply that whenever $u \to_{S^*}^+ v$, we have $\mu(u)_{1,d+1} > \mu(v)_{1,d+1}$. The interpretation is *polynomially bounded* if there exist constants $C, g \in \mathbb{N}$ such that $\mu(w)_{1,d+1} \le C(|w| + 1)^g$ for all $w \in \Sigma^*$.

*(Remark on variants.)* If words are instead evaluated on a fixed nullary constant $[\bot] = v_\bot \in \mathbb{N}^d$, setting $\tilde{v} := (v_\bot, 1)^\top \in \mathbb{N}^{d+1}$ gives $[w(\bot)]_1 = (\mu(w)\tilde{v})_1$, and the exact same proof goes through verbatim with $Q_{\mathrm{trim}}(\tilde{v}) := \{q : \exists w_1, w_2 \in \Sigma^*,\; \mu(w_1)_{1,q} > 0 \land (\mu(w_2)\tilde{v})_q > 0\}$ (noting $1$ has self-loop weight $1$, so the set of nontrivial SCCs is still nonempty). Under the reversed composition convention $[cw](x) = [w]([c](x))$, apply the same proof to the transposed matrices $\mu(c)^\top$ with initial state $d+1$ and final state $1$.

### Lemma 3 (Generalized Waldmann Prop. 6.2 — Walk Pumping)

**Lemma 3.** *Let $\mu : \Sigma^* \to \mathbb{N}^{(d+1)\times(d+1)}$ be a polynomially bounded matrix interpretation of the form above for a nonempty SRS $S^*$. Define the trim state set*
$$Q_{\mathrm{trim}} := \bigl\{ q \in \{1, \dots, d+1\} : \exists w_1, w_2 \in \Sigma^*,\; \mu(w_1)_{1,q} > 0 \text{ and } \mu(w_2)_{q,d+1} > 0 \bigr\},$$
*and let $B_{\mathrm{trim}}$ be the principal submatrix of $\mu(b)$ indexed by $Q_{\mathrm{trim}} \times Q_{\mathrm{trim}}$. Set $m := |Q_{\mathrm{trim}}|$. Then there exists an integer $p \ge 1$ such that*
$$(B_{\mathrm{trim}}^m)_{i,j} \;\le\; (B_{\mathrm{trim}}^{m+p})_{i,j} \qquad \text{for all } i, j \in Q_{\mathrm{trim}}.$$

*Proof.* First observe that because $S^*$ is nonempty (pick any rule $l \to r$), $\mu(l)_{1,d+1} > \mu(r)_{1,d+1} \ge 0$, so $\mu(l)_{1,d+1} \ge 1$. Thus $1, d+1 \in Q_{\mathrm{trim}}$ (witnessed by $(\varepsilon, l)$ and $(l, \varepsilon)$), so $m \ge 2$. Also, for any $w_1, w_2 \in \Sigma^*$ and $k \ge 0$, every nonzero summand in
$$\mu(w_1 b^k w_2)_{1,d+1} = \sum_{q_0, \dots, q_k \in \{1,\dots,d+1\}} \mu(w_1)_{1,q_0} \left(\prod_{t=1}^k \mu(b)_{q_{t-1}, q_t}\right) \mu(w_2)_{q_k, d+1}$$
has $\mu(w_1 b^t)_{1,q_t} > 0$ and $\mu(b^{k-t} w_2)_{q_t, d+1} > 0$, hence $q_t \in Q_{\mathrm{trim}}$ for all $0 \le t \le k$. Therefore
$$\mu(w_1 b^k w_2)_{1,d+1} = \sum_{i, j \in Q_{\mathrm{trim}}} \mu(w_1)_{1,i} \, (B_{\mathrm{trim}}^k)_{i,j} \, \mu(w_2)_{j,d+1}. \tag{$\star$}$$

View $B_{\mathrm{trim}}$ as a weighted directed graph $G = (Q_{\mathrm{trim}}, E)$ with edge set $E := \{(u, v) \in Q_{\mathrm{trim}}^2 : \mu(b)_{u,v} > 0\}$ and positive integer edge weights $\mathrm{wt}(u, v) := \mu(b)_{u,v} \ge 1$. Call a strongly connected component (SCC) $C$ of $G$ *nontrivial* if $G[C]$ contains at least one edge (i.e., $|C| \ge 2$ or $C = \{v\}$ has a self-loop $(v, v) \in E$). Note that state $1$ has a self-loop (since $(M_b)_{1,1} \ge 1$), so $G$ has at least one nontrivial SCC.

**Claim.** *Every nontrivial SCC $C$ of $G$ is a simple directed cycle, and every edge in $G[C]$ has weight $1$.*

*Proof of Claim.* First suppose some edge $(u, v)$ in $G[C]$ has weight $\ge 2$. By strong connectivity there is a walk in $G[C]$ from $v$ to $u$ (length $0$ if $u = v$), yielding a closed walk from $u$ to $u$ of length $t \ge 1$ and weight $\ge 2$; hence $(B_{\mathrm{trim}}^t)_{u,u} \ge 2$.

Next suppose some vertex $u \in C$ has two distinct outgoing edges $(u, v_1), (u, v_2)$ in $G[C]$ with $v_1 \neq v_2$. By strong connectivity there are walks in $G[C]$ from $v_1$ to $u$ (length $r_1 \ge 0$) and from $v_2$ to $u$ (length $r_2 \ge 0$), giving two closed walks $\gamma_1, \gamma_2$ at $u$ of lengths $t_1 := 1 + r_1 \ge 1$ and $t_2 := 1 + r_2 \ge 1$ with distinct first edges. Setting $t := t_1 t_2 \ge 1$, the concatenated closed walks $\gamma_1^{t_2}$ and $\gamma_2^{t_1}$ both have length $t$, still have distinct first edges (hence are distinct), and each has weight $\ge 1$; hence $(B_{\mathrm{trim}}^t)_{u,u} \ge 2$.

In either case, since $u \in Q_{\mathrm{trim}}$, pick $w_1, w_2 \in \Sigma^*$ with $\mu(w_1)_{1,u} \ge 1$ and $\mu(w_2)_{u,d+1} \ge 1$. For every integer $k \ge 1$, equation ($\star$) gives
$$\mu(w_1 b^{kt} w_2)_{1,d+1} \;\ge\; \mu(w_1)_{1,u} \, (B_{\mathrm{trim}}^{kt})_{u,u} \, \mu(w_2)_{u,d+1} \;\ge\; \bigl((B_{\mathrm{trim}}^t)_{u,u}\bigr)^k \;\ge\; 2^k,$$
contradicting the polynomial bound $\mu(w_1 b^{kt} w_2)_{1,d+1} \le C(|w_1| + |w_2| + kt + 1)^g$ as $k \to \infty$.

Therefore every edge of $G[C]$ has weight $1$ and every vertex of $C$ has outdegree at most $1$ in $G[C]$. Since $C$ is nontrivial and strongly connected, every vertex has outdegree exactly $1$ in $G[C]$. Following the unique outgoing edge from any $u_0 \in C$ produces a sequence $u_0, u_1, \dots$; the first repeat $u_j = u_i$ ($i < j$) must have $i = 0$ (otherwise $\{u_i, \dots, u_{j-1}\}$ would have no edge leaving it to reach $u_0$, contradicting strong connectivity), and by strong connectivity this cycle contains every vertex of $C$. Thus $G[C]$ is a simple directed cycle of edge weight $1$. $\blacksquare$

Now set $p := \operatorname{lcm}\{|C| : C \text{ is a nontrivial SCC of } G\} \ge 1$. Fix any $i, j \in Q_{\mathrm{trim}}$. The entry $(B_{\mathrm{trim}}^k)_{i,j}$ equals the sum of weights of all directed walks of length $k$ in $G$ from $i$ to $j$. We define a weight-preserving injection $\varphi$ from walks of length $m$ from $i$ to $j$ to walks of length $m + p$ from $i$ to $j$:

- Let $P = (v_0, v_1, \dots, v_m)$ be any walk of length $m$ in $G$ with $v_0 = i$ and $v_m = j$. Since $P$ visits $m + 1$ vertices in $Q_{\mathrm{trim}}$ and $|Q_{\mathrm{trim}}| = m$, by the pigeonhole principle there exist $0 \le r < s \le m$ with $v_r = v_s$. The closed subwalk $(v_r, \dots, v_s)$ has length $\ge 1$, so the SCC containing $v_r$ is nontrivial.
- Let $t^* \in \{0, \dots, m\}$ be the **minimum** index such that $v_{t^*}$ lies in some nontrivial SCC, and let $C$ be the unique SCC containing $v_{t^*}$.
- By the Claim, $G[C]$ is a simple cycle of length $|C|$ dividing $p$ with all edge weights equal to $1$. Let $(v_{t^*} = s_0, s_1, \dots, s_p = v_{t^*})$ be the unique closed walk of length $p$ traversing $C$ exactly $p / |C| \ge 1$ times starting at $v_{t^*}$.
- Define
  $$\varphi(P) := (v_0, \dots, v_{t^*}, s_1, \dots, s_p, v_{t^*+1}, \dots, v_m).$$

This is a valid walk in $G$ of length $m + p$ from $i$ to $j$ (if $t^* = m$, the suffix after $s_p = v_m = j$ is empty), and since every edge $(s_{r-1}, s_r)$ lies in $G[C]$ and has weight $1$, we have $\mathrm{wt}(\varphi(P)) = \mathrm{wt}(P)$. To see that $\varphi$ is injective, write $\varphi(P) = (u_0, \dots, u_{m+p})$. For every $t < t^*$, $u_t = v_t$ lies in no nontrivial SCC (by minimality of $t^*$), whereas $u_{t^*} = v_{t^*}$ does lie in a nontrivial SCC. Thus $t^*$ is uniquely determined from $\varphi(P)$ as the smallest index whose vertex lies in a nontrivial SCC, and deleting $(u_{t^*+1}, \dots, u_{t^*+p})$ uniquely recovers $P$. Hence $(B_{\mathrm{trim}}^m)_{i,j} \le (B_{\mathrm{trim}}^{m+p})_{i,j}$. $\square$

### Theorem 4 (No Polynomially Bounded Matrix Interpretation)

**Theorem 4.** *The SRS $S^*$ admits no strictly compatible, monotone, polynomially bounded matrix interpretation over $\mathbb{N}$ of any dimension $d \ge 1$.*

*Proof.* Suppose for contradiction that such an interpretation $\mu : \Sigma^* \to \mathbb{N}^{(d+1)\times(d+1)}$ exists. Let $Q_{\mathrm{trim}}$, $B_{\mathrm{trim}}$, $m := |Q_{\mathrm{trim}}|$, and $p \ge 1$ be as in Lemma 3. Set $n := m + p + 1$, so that $0 \le m < m + p < n$.

By Lemma 1, $X R a^n b^m Y \to_{S^*}^+ X R a^n b^{m+p} Y$. By strict compatibility and monotonicity of $\mu$,
$$\mu(X R a^n b^m Y)_{1,d+1} \;>\; \mu(X R a^n b^{m+p} Y)_{1,d+1}.$$
On the other hand, applying identity ($\star$) and Lemma 3 (with nonnegativity of $\mu(X R a^n)_{1,i}$ and $\mu(Y)_{j,d+1}$),
$$\begin{aligned} \mu(X R a^n b^m Y)_{1,d+1} &\;=\; \sum_{i, j \in Q_{\mathrm{trim}}} \mu(X R a^n)_{1,i} \, (B_{\mathrm{trim}}^m)_{i,j} \, \mu(Y)_{j,d+1} \\ &\;\le\; \sum_{i, j \in Q_{\mathrm{trim}}} \mu(X R a^n)_{1,i} \, (B_{\mathrm{trim}}^{m+p})_{i,j} \, \mu(Y)_{j,d+1} \;=\; \mu(X R a^n b^{m+p} Y)_{1,d+1}, \end{aligned}$$
a contradiction. $\square$
