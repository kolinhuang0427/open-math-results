# Weak $\mathsf{NP}$-Completeness of `Channel Assignment` on Series-Parallel Graphs (Treewidth `2`)

**Target:** `targets/fiala-1507.00640-ca-tw2/`
**Primary Sources:**
- Colin McDiarmid and Bruce Reed, *"Channel assignment on graphs of bounded treewidth"*, *Discrete Mathematics* **273**(1–3):183–192 (2003) (proved $\mathsf{NP}$-completeness for treewidth `3`).
- Jiří Fiala, Tomáš Gavenčiak, Dušan Knop, Martin Koutecký, and Jan Kratochvíl, *"Fixed-Parameter Complexity of Distance Constrained Labeling and Uniform Channel Assignment Problems"*, `arXiv:1507.00640v2` (Dec 3, 2015) / *Discrete Applied Mathematics* (2016), §1.2 Problem 2 (`Channel Assignment`):
  > *"McDiarmid and Reed [18] showed that it is NP-complete to decide whether a graph of tree width 3 allows a channel assignment of given span $\lambda$... **It is worth to note that for graphs of tree width 2, i.e. for subgraphs of series-parallel graphs, the complexity characterization of the Channel Assignment is still open.**"*

---

## 1. Main Theorem & Scope

**Problem (`Channel Assignment`).** Given an undirected simple graph $G = (V, E)$, positive integer edge weights $w : E \to \mathbb{Z}_{\ge 1}$ (encoded in binary), and a positive integer span $\lambda \in \mathbb{Z}_{\ge 1}$ (encoded in binary), decide whether there exists an integer labeling $\ell : V \to \{0, 1, \dots, \lambda\}$ such that $|\ell(u) - \ell(v)| \ge w(u, v)$ for every $uv \in E$.

> **Theorem 1 (Main Result).**
> `Channel Assignment` with binary edge weights and binary span $\lambda$ is **$\mathsf{NP}$-complete** even when restricted to **simple, connected, $K_4$-minor-free (series-parallel) graphs** (every biconnected component is a 2-terminal series-parallel graph; exact treewidth `2`).
>
> **Corollary 2 (Exact Complexity Dichotomy on Treewidth `2`).**
> Together with the standard $O(|V| \cdot \lambda^3)$ dynamic programming algorithm on a width-`2` nice tree decomposition (which runs in polynomial time when $\lambda$ is bounded polynomially in $|V|$, i.e., unary encoding), `Channel Assignment` on graphs of treewidth at most `2` is **weakly $\mathsf{NP}$-complete** (and admits no polynomial-time algorithm in $|V|$ and $\log \lambda$ unless $\mathsf{P} = \mathsf{NP}$).

**Honest scope notes:**
- The hardness reduction uses edge weights and span $\lambda = O(S \cdot 3^n)$ of binary bit-length $O(n + \log S)$ (from `PARTITION`), so the $\mathsf{NP}$-completeness is specifically **weak** (binary encoding); unary encoding on treewidth `2` is already in $\mathsf{P}$ via $O(|V|\lambda^3)$ DP.
- The constructed graph $G$ is simple, connected, and $K_4$-minor-free (series-parallel, i.e., every biconnected block is 2-terminal series-parallel, $\mathrm{tw}(G) = 2$; the 1-cut Interval Pin triangles are attached at articulation vertices), though not outerplanar (it contains $K_{2, 3}$ minors from parallel paths). Complexity on outerplanar graphs with binary weights is not claimed here.

---

## 2. Structural Gadgets on Series-Parallel Graphs

Throughout, let $\lambda = L = 2M$ be an even positive integer ($M = L / 2 \ge 2$). Note that Channel Assignment is invariant under global reflection $\ell \mapsto L - \ell$: $\ell$ is valid if and only if $L - \ell$ is valid.

### Lemma 1 (Interval Pin Gadget)
Let $v \in V$ and let $1 \le \mathrm{lo} \le \mathrm{hi} \le M - 1$. Attaching two new vertices $a, b$ with edges $w(a, b) = L$, $w(v, a) = \mathrm{lo}$, and $w(v, b) = L - \mathrm{hi}$ (a 1-cut triangle at $v$, preserving treewidth $\le 2$) enforces:
$$\ell(v) \in [\mathrm{lo}, \mathrm{hi}] \;\cup\; [L - \mathrm{hi}, L - \mathrm{lo}].$$
Conversely, for every $\ell(v) \in [\mathrm{lo}, \mathrm{hi}]$, setting $\ell(a) = 0$ and $\ell(b) = L$ satisfies all three edges; symmetrically for $\ell(v) \in [L - \mathrm{hi}, L - \mathrm{lo}]$, setting $\ell(a) = L, \ell(b) = 0$ satisfies all three edges.

*Proof.* Since $w(a, b) = L$ and $\ell(a), \ell(b) \in [0, L]$, we must have $\{\ell(a), \ell(b)\} = \{0, L\}$. If $\ell(a) = 0, \ell(b) = L$, then $\ell(v) \ge \mathrm{lo}$ and $L - \ell(v) \ge L - \mathrm{hi}$, i.e., $\ell(v) \in [\mathrm{lo}, \mathrm{hi}]$. If $\ell(a) = L, \ell(b) = 0$, then $L - \ell(v) \ge \mathrm{lo}$ and $\ell(v) \ge L - \mathrm{hi}$, i.e., $\ell(v) \in [L - \mathrm{hi}, L - \mathrm{lo}]$. $\square$

### Lemma 2 (Same-Half 2-Path Gadget)
Let $u, v \in V$. Connecting $u$ and $v$ by a new degree-`2` vertex $w_{\mathrm{sh}}$ with edge weights $w(u, w_{\mathrm{sh}}) = w(w_{\mathrm{sh}}, v) = M + 1$ enforces:
$$\bigl(\ell(u) \le M - 1 \;\land\; \ell(v) \le M - 1\bigr) \quad \lor \quad \bigl(\ell(u) \ge M + 1 \;\land\; \ell(v) \ge M + 1\bigr).$$
Conversely, whenever both $\ell(u), \ell(v) \le M - 1$ (resp. both $\ge M + 1$), setting $\ell(w_{\mathrm{sh}}) = L$ (resp. $\ell(w_{\mathrm{sh}}) = 0$) satisfies both edges.

*Proof.* Since $(M + 1) + (M + 1) = L + 2 > L$, $\ell(w_{\mathrm{sh}})$ cannot lie between $\ell(u)$ and $\ell(v)$. Thus either $\ell(w_{\mathrm{sh}}) \ge \max(\ell(u), \ell(v)) + M + 1$, forcing $\ell(u), \ell(v) \le L - (M + 1) = M - 1$, or $\ell(w_{\mathrm{sh}}) \le \min(\ell(u), \ell(v)) - (M + 1)$, forcing $\ell(u), \ell(v) \ge M + 1$. $\square$

### Lemma 3 (Left and Right Branching Gadgets)
Fix integers $1 \le X_{\min} \le X_{\max} \le M - 1$ with width $W := X_{\max} - X_{\min}$, and integers $B, q, p \ge 1$ satisfying:
$$B > W, \qquad q > W, \qquad p > W, \qquad B + p \ge q, \qquad X_{\min} - B - p \ge 1, \qquad X_{\min} + q - 1 \le M - 1.$$
Define the **Left Branching Gadget** $\mathrm{G}_{\mathrm{left}}(x_{\mathrm{new}}, x_{\mathrm{old}})$ between terminals $x_{\mathrm{new}}, x_{\mathrm{old}}$ as:
- direct edge $(x_{\mathrm{new}}, x_{\mathrm{old}})$ of weight $B$;
- 2-path $x_{\mathrm{new}} \text{---} z \text{---} x_{\mathrm{old}}$ with weights $w(x_{\mathrm{new}}, z) = p$ and $w(z, x_{\mathrm{old}}) = q$;
- a Same-Half 2-Path (Lemma 2) between $z$ and $x_{\mathrm{old}}$;
- an Interval Pin (Lemma 1) at $z$ with bounds $[c_1, c_2] := [X_{\min} - B - p,\; X_{\min} + q - 1]$.

Suppose $\ell(x_{\mathrm{old}}) \in [X_{\min}, X_{\max}]$ and $\ell(x_{\mathrm{new}}) \in [X_{\min} - B - p,\; X_{\max} - B]$. Then:
1. *(Soundness)* Every valid labeling of $\mathrm{G}_{\mathrm{left}}(x_{\mathrm{new}}, x_{\mathrm{old}})$ satisfies **either**:
   - **(Branch 1 — big shift):** $\ell(x_{\mathrm{old}}) - \ell(x_{\mathrm{new}}) \ge p + q$ (hence $\ell(x_{\mathrm{new}}) \le X_{\max} - p - q$), **or**
   - **(Branch 2 — small shift):** $\ell(x_{\mathrm{new}}) \ge X_{\min} - B$ and $\ell(x_{\mathrm{old}}) - \ell(x_{\mathrm{new}}) \ge B$.
2. *(Completeness)* Conversely, if $\ell(x_{\mathrm{old}}) - \ell(x_{\mathrm{new}}) \ge p + q$, setting $\ell(z) = \ell(x_{\mathrm{old}}) - q$ yields a valid internal labeling; if $\ell(x_{\mathrm{new}}) \ge X_{\min} - B$ and $\ell(x_{\mathrm{old}}) - \ell(x_{\mathrm{new}}) \ge B$, setting $\ell(z) = c_1$ yields a valid internal labeling.

*Proof.* Since $B > W = X_{\max} - X_{\min}$, we have $\ell(x_{\mathrm{new}}) \le X_{\max} - B < X_{\min} \le \ell(x_{\mathrm{old}})$, so $\ell(x_{\mathrm{new}}) < \ell(x_{\mathrm{old}})$ strictly. Hence the direct edge of weight $B$ forces $\ell(x_{\mathrm{old}}) - \ell(x_{\mathrm{new}}) \ge B$. By Lemma 2, $\ell(x_{\mathrm{old}}) \le M - 1$ forces $\ell(z) \le M - 1$, so by Lemma 1, $\ell(z) \in [c_1, c_2]$. Consider the position of $\ell(z)$ relative to $\ell(x_{\mathrm{new}}) < \ell(x_{\mathrm{old}})$:
- If $\ell(z) > \ell(x_{\mathrm{old}})$, then $\ell(z) \ge \ell(x_{\mathrm{old}}) + q \ge X_{\min} + q = c_2 + 1 > c_2$, impossible.
- If $\ell(z) < \ell(x_{\mathrm{new}})$, then $\ell(x_{\mathrm{new}}) \ge \ell(z) + p \ge c_1 + p = X_{\min} - B$, giving Branch 2.
- If $\ell(x_{\mathrm{new}}) < \ell(z) < \ell(x_{\mathrm{old}})$, then $\ell(x_{\mathrm{new}}) + p \le \ell(z) \le \ell(x_{\mathrm{old}}) - q$, so $\ell(x_{\mathrm{old}}) - \ell(x_{\mathrm{new}}) \ge p + q$, giving Branch 1.

For completeness: in Branch 1, $z := \ell(x_{\mathrm{old}}) - q$ satisfies $z \ge X_{\min} - q \ge X_{\min} - B - p = c_1$ (as $B + p \ge q$), $z \le X_{\max} - q < X_{\min} < c_2$ (as $q > W$), $\ell(x_{\mathrm{old}}) - z = q$, and $z - \ell(x_{\mathrm{new}}) = \ell(x_{\mathrm{old}}) - \ell(x_{\mathrm{new}}) - q \ge p$. In Branch 2, $z := c_1$ satisfies $\ell(x_{\mathrm{new}}) - z \ge (X_{\min} - B) - (X_{\min} - B - p) = p$ and $\ell(x_{\mathrm{old}}) - z \ge X_{\min} - (X_{\min} - B - p) = B + p > q$. $\square$

By exact symmetry under $t \mapsto (X_0 + Y_0) - t$ inside $[1, M - 1]$, the **Right Branching Gadget** $\mathrm{G}_{\mathrm{right}}(y_{\mathrm{old}}, y_{\mathrm{new}})$ (with $w(y_{\mathrm{old}}, y_{\mathrm{new}}) = B$, $w(y_{\mathrm{old}}, z) = q$, $w(z, y_{\mathrm{new}}) = p$, Same-Half 2-Path on $(y_{\mathrm{old}}, z)$, and Interval Pin $[Y_{\max} - q + 1,\; Y_{\max} + B + p]$ at $z$) enforces for $\ell(y_{\mathrm{old}}) \in [Y_{\min}, Y_{\max}]$ and $\ell(y_{\mathrm{new}}) \in [Y_{\min} + B,\; Y_{\max} + B + p]$:
- **(Branch 1 — big shift):** $\ell(y_{\mathrm{new}}) - \ell(y_{\mathrm{old}}) \ge p + q$ (hence $\ell(y_{\mathrm{new}}) \ge Y_{\min} + p + q$), **or**
- **(Branch 2 — small shift):** $\ell(y_{\mathrm{new}}) \le Y_{\max} + B$ and $\ell(y_{\mathrm{new}}) - \ell(y_{\mathrm{old}}) \ge B$,
with exact completeness witnesses $\ell(z) = \ell(y_{\mathrm{old}}) + q$ (Branch 1) and $\ell(z) = Y_{\max} + B + p$ (Branch 2).

### Lemma 4 (2-Bit Coupler Gadget)
Suppose $x, y \in V$ satisfy $\ell(x) \in X_{\mathrm{low}} \cup X_{\mathrm{high}}$ and $\ell(y) \in Y_{\mathrm{low}} \cup Y_{\mathrm{high}}$, where:
$$Y_{\mathrm{low}} = [c_1, d_1], \quad Y_{\mathrm{high}} = [c_2, d_2], \quad X_{\mathrm{low}} = [a_1, b_1], \quad X_{\mathrm{high}} = [a_2, b_2],$$
with $1 \le c_1 \le d_1 < c_2 \le d_2 < a_1 \le b_1 < a_2 \le b_2 \le M - 1$ and $b_2 - a_2 = d_1 - c_1 = W$. Assume $(a_2 + b_2) - (c_1 + d_1) = 2 \Delta$ is even, and set $\alpha := \lfloor \Delta / 2 \rfloor$, $\beta := \Delta - \alpha$ (so $\alpha + \beta = \Delta$ and $\beta - \alpha \in \{0, 1\}$). Assume further that:
1. $a_2 - \alpha \ge 1$, $b_1 + \alpha \le M - 1$, $c_2 - \beta \ge 1$, $d_1 + \beta \le M - 1$;
2. $W_{uv} := \min\bigl((a_1 + \alpha) - (d_1 + \beta),\; (a_2 - \alpha) - (d_2 - \beta)\bigr) > W$.

Define the **2-Bit Coupler** $\mathrm{Coup}(x, y)$ as a 3-edge path $x \text{---} u \text{---} v \text{---} y$ with weights $w(x, u) = \alpha$, $w(u, v) = W_{uv}$, $w(v, y) = \beta$, together with Same-Half 2-Paths on $(x, u)$, $(u, v)$, and $(v, y)$, an Interval Pin $[a_2 - \alpha,\; b_1 + \alpha]$ at $u$, and an Interval Pin $[c_2 - \beta,\; d_1 + \beta]$ at $v$. Then:
1. *(Soundness)* No valid labeling can simultaneously have $\ell(x) \in X_{\mathrm{high}}$ and $\ell(y) \in Y_{\mathrm{low}}$.
2. *(Completeness)* For every pair $(\ell(x), \ell(y)) \in (X_{\mathrm{low}} \times Y_{\mathrm{low}}) \cup (X_{\mathrm{high}} \times Y_{\mathrm{high}}) \cup (X_{\mathrm{low}} \times Y_{\mathrm{high}})$, setting
   $$\ell(u) := \begin{cases} \ell(x) + \alpha & \text{if } \ell(x) \in X_{\mathrm{low}}, \\ \ell(x) - \alpha & \text{if } \ell(x) \in X_{\mathrm{high}}, \end{cases}
   \qquad
   \ell(v) := \begin{cases} \ell(y) + \beta & \text{if } \ell(y) \in Y_{\mathrm{low}}, \\ \ell(y) - \beta & \text{if } \ell(y) \in Y_{\mathrm{high}}, \end{cases}$$
   extends to a valid labeling of $\mathrm{Coup}(x, y)$.

*Proof.* By Lemma 2, $\ell(x), \ell(y) \le M - 1$ forces $\ell(u), \ell(v) \le M - 1$, so by Lemma 1, $\ell(u) \in [a_2 - \alpha,\; b_1 + \alpha]$ and $\ell(v) \in [c_2 - \beta,\; d_1 + \beta]$.
- If $\ell(x) \in X_{\mathrm{high}} = [a_2, b_2]$, then $\ell(x) + \alpha \ge a_2 + \alpha > b_1 + \alpha$ (since $b_1 < a_2$), so $|l(u) - l(x)| \ge \alpha$ forces $\ell(u) \le \ell(x) - \alpha \le b_2 - \alpha$, hence $\ell(u) \in [a_2 - \alpha,\; b_2 - \alpha]$.
- Symmetrically, if $\ell(y) \in Y_{\mathrm{low}} = [c_1, d_1]$, then $\ell(y) - \beta \le d_1 - \beta < c_2 - \beta$, forcing $\ell(v) \in [c_1 + \beta,\; d_1 + \beta]$.
- Therefore, if both $\ell(x) \in X_{\mathrm{high}}$ and $\ell(y) \in Y_{\mathrm{low}}$, using $\alpha + \beta = \Delta = \frac{a_2 + b_2 - c_1 - d_1}{2}$ and $b_2 - a_2 = d_1 - c_1 = W$:
  $$\ell(u) - \ell(v) \le (b_2 - \alpha) - (c_1 + \beta) = b_2 - c_1 - \Delta = \frac{(b_2 - a_2) + (d_1 - c_1)}{2} = W,$$
  $$\ell(v) - \ell(u) \le (d_1 + \beta) - (a_2 - \alpha) = d_1 - a_2 + \Delta = \frac{(b_2 - a_2) + (d_1 - c_1)}{2} = W.$$
  Hence $|\ell(u) - \ell(v)| \le W < W_{uv}$, violating edge $(u, v)$.

For completeness, verify the three allowed cases:
- If $(\ell(x), \ell(y)) \in X_{\mathrm{low}} \times Y_{\mathrm{low}}$, then $\ell(u) \in [a_1 + \alpha, b_1 + \alpha] \subseteq [a_2 - \alpha, b_1 + \alpha]$ (as $2\alpha > a_2 - a_1$, which holds since $\alpha > b_2 - a_1$), $\ell(v) \in [c_1 + \beta, d_1 + \beta] \subseteq [c_2 - \beta, d_1 + \beta]$, and $\ell(u) - \ell(v) \ge (a_1 + \alpha) - (d_1 + \beta) \ge W_{uv}$.
- If $(\ell(x), \ell(y)) \in X_{\mathrm{high}} \times Y_{\mathrm{high}}$, then $\ell(u) \in [a_2 - \alpha, b_2 - \alpha]$, $\ell(v) \in [c_2 - \beta, d_2 - \beta]$, and $\ell(u) - \ell(v) \ge (a_2 - \alpha) - (d_2 - \beta) \ge W_{uv}$.
- If $(\ell(x), \ell(y)) \in X_{\mathrm{low}} \times Y_{\mathrm{high}}$, then $\ell(u) \in [a_1 + \alpha, b_1 + \alpha] \subseteq [a_2 - \alpha, b_1 + \alpha]$ and $\ell(v) \in [c_2 - \beta, d_2 - \beta] \subseteq [c_2 - \beta, d_1 + \beta]$, and since $\beta > d_2 - c_1 > d_2 - d_1$ implies $d_2 - \beta < d_1 + \beta$, we have $\ell(u) - \ell(v) \ge (a_1 + \alpha) - (d_2 - \beta) > (a_1 + \alpha) - (d_1 + \beta) \ge W_{uv}$. $\square$

---

## 3. Exact Reduction from `PARTITION`

We reduce from the classical weakly $\mathsf{NP}$-complete problem **`PARTITION`**: given positive integers $a_1, \dots, a_n \in \mathbb{Z}_{\ge 1}$ ($n \ge 1$) with even sum $\sum_{k=1}^n a_k = 2 S$, decide whether there exists $I \subseteq \{1, \dots, n\}$ such that $\sum_{k \in I} a_k = S$.

### Closed-Form Parameters
Set $K := 4 S + 4$. For each $k = 1, \dots, n$, set:
$$D_k := B_k := q_k := K \cdot 3^{k - 1}, \qquad c_k^{(A)} := D_k + a_k, \qquad c_k^{(B)} := D_k.$$
For $\tau \in \{A, B\}$ and $k = 0, 1, \dots, n$, define the cumulative displacements:
$$\mathrm{dx}_{\min, k} := \sum_{i=1}^k B_i = K \frac{3^k - 1}{2}, \qquad \mathrm{dx}_{\max, k}^{(\tau)} := \sum_{i=1}^k \bigl(B_i + c_i^{(\tau)}\bigr), \qquad W_k^{(\tau)} := \mathrm{dx}_{\max, k}^{(\tau)} - \mathrm{dx}_{\min, k} = \sum_{i=1}^k c_i^{(\tau)},$$
and $\mathrm{TOT}_\tau := \sum_{k=1}^n (2 B_k + c_k^{(\tau)})$. Explicitly, $\mathrm{TOT}_A = \frac{3}{2} K (3^n - 1) + 2 S$ and $\mathrm{TOT}_B = \frac{3}{2} K (3^n - 1)$ (both integers since $K$ is even).

Observe the key super-increasing margin for every $k \in \{1, \dots, n\}$ and $\tau \in \{A, B\}$:
$$D_k - W_{k - 1}^{(\tau)} \;\ge\; K \cdot 3^{k-1} - \Bigl(K \frac{3^{k-1} - 1}{2} + 2 S\Bigr) \;=\; K \frac{3^{k-1} + 1}{2} - 2 S \;\ge\; K - 2 S \;=\; 2 S + 4 \;\ge\; 6. \tag{1}$$

Set $D_{\max} := \mathrm{dx}_{\max, n}^{(A)} = K(3^n - 1) + 2 S$ (even), and define:
$$\mathrm{GAP} := 10 D_{\max} + 100 \quad (\text{even}), \qquad Y_0 := \mathrm{GAP} + 2 D_{\max} + 100, \qquad X_0 := Y_0 + \mathrm{GAP},$$
$$M := X_0 + \mathrm{GAP} + 2 D_{\max} + 100, \qquad L := \lambda := 2 M.$$
Finally, set the target total and coupling edge weight:
$$T := \frac{3}{2} K (3^n - 1) + S = \frac{\mathrm{TOT}_A + \mathrm{TOT}_B}{2}, \qquad P := Q := \mathrm{GAP} - T.$$

### Graph Construction $G(a_1, \dots, a_n)$
We construct two 2-terminal series-parallel **staircase graphs** $G_A$ (with outer terminals $x_n^{(A)}, y_n^{(A)}$) and $G_B$ (with outer terminals $x_n^{(B)}, y_n^{(B)}$) as follows. For each $\tau \in \{A, B\}$:
1. Create vertices $x_0^{(\tau)}, x_1^{(\tau)}, \dots, x_n^{(\tau)}$ and $y_0^{(\tau)}, y_1^{(\tau)}, \dots, y_n^{(\tau)}$.
2. Attach Interval Pins $[X_0, X_0]$ at $x_0^{(\tau)}$ and $[Y_0, Y_0]$ at $y_0^{(\tau)}$, and a Same-Half 2-Path between $x_0^{(\tau)}$ and $y_0^{(\tau)}$.
3. For each step $k = 1, \dots, n$, writing $X_{\min, k-1}^{(\tau)} := X_0 - \mathrm{dx}_{\max, k-1}^{(\tau)}$, $X_{\max, k-1}^{(\tau)} := X_0 - \mathrm{dx}_{\min, k-1}$, $Y_{\min, k-1}^{(\tau)} := Y_0 + \mathrm{dx}_{\min, k-1}$, $Y_{\max, k-1}^{(\tau)} := Y_0 + \mathrm{dx}_{\max, k-1}^{(\tau)}$, and $p_k^{(\tau)} := c_k^{(\tau)}$:
   - Connect $x_k^{(\tau)}$ and $x_{k-1}^{(\tau)}$ via $\mathrm{G}_{\mathrm{left}}(x_k^{(\tau)}, x_{k-1}^{(\tau)})$ with parameters $(B_k, q_k, p_k^{(\tau)})$ AND a Same-Half 2-Path; attach an Interval Pin $[X_0 - \mathrm{dx}_{\max, k}^{(\tau)},\; X_0 - \mathrm{dx}_{\min, k}]$ at $x_k^{(\tau)}$.
   - Connect $y_{k-1}^{(\tau)}$ and $y_k^{(\tau)}$ via $\mathrm{G}_{\mathrm{right}}(y_{k-1}^{(\tau)}, y_k^{(\tau)})$ with parameters $(B_k, q_k, p_k^{(\tau)})$ AND a Same-Half 2-Path; attach an Interval Pin $[Y_0 + \mathrm{dx}_{\min, k},\; Y_0 + \mathrm{dx}_{\max, k}^{(\tau)}]$ at $y_k^{(\tau)}$.
   - Connect $x_k^{(\tau)}$ and $y_k^{(\tau)}$ via the 2-Bit Coupler $\mathrm{Coup}(x_k^{(\tau)}, y_k^{(\tau)})$ with bands:
     $$X_{\mathrm{low}} = [X_{\min, k-1}^{(\tau)} - B_k - c_k^{(\tau)},\; X_{\max, k-1}^{(\tau)} - B_k - c_k^{(\tau)}], \quad X_{\mathrm{high}} = [X_{\min, k-1}^{(\tau)} - B_k,\; X_{\max, k-1}^{(\tau)} - B_k],$$
     $$Y_{\mathrm{low}} = [Y_{\min, k-1}^{(\tau)} + B_k,\; Y_{\max, k-1}^{(\tau)} + B_k], \quad Y_{\mathrm{high}} = [Y_{\min, k-1}^{(\tau)} + B_k + c_k^{(\tau)},\; Y_{\max, k-1}^{(\tau)} + B_k + c_k^{(\tau)}].$$
4. Finally, couple $G_A$ and $G_B$ in a single cycle on their four outer terminals by adding:
   - edge $(x_n^{(A)}, y_n^{(B)})$ of weight $P$ in parallel with a Same-Half 2-Path between $x_n^{(A)}$ and $y_n^{(B)}$;
   - edge $(x_n^{(B)}, y_n^{(A)})$ of weight $Q$ in parallel with a Same-Half 2-Path between $x_n^{(B)}$ and $y_n^{(A)}$.

### Verification of Structural & Polynomial-Size Invariants
1. **Simple, connected, $K_4$-minor-free / series-parallel ($\mathrm{tw}(G) = 2$):**
   - No parallel edges or self-loops are ever created (every Same-Half 2-Path, branching gadget internal vertex $z$, coupler internal vertices $u, v$, and Interval Pin vertices $a, b$ are freshly allocated).
   - Removing the 1-cut Interval Pin triangles (each a $K_3$ block attached at a single cut-vertex), the core of each staircase $G_\tau$ is constructed inductively from the 2-terminal SP base $(x_0^{(\tau)}, y_0^{(\tau)})$ by series extensions with the 2-terminal SP blocks $\mathrm{G}_{\mathrm{left}}^{\mathrm{core}} \parallel \text{SH}$ and $\mathrm{G}_{\mathrm{right}}^{\mathrm{core}} \parallel \text{SH}$, and parallel composition with the 2-terminal SP coupler core $\mathrm{Coup}^{\mathrm{core}}(x_k^{(\tau)}, y_k^{(\tau)})$.
   - Gluing the cores of $G_A$ and $G_B$ via $\bigl(G_A^{\mathrm{core}} ; (e_P \parallel \mathrm{SH}_{AB}) ; G_B^{\mathrm{core}}\bigr) \parallel (e_Q \parallel \mathrm{SH}_{BA})$ is a series composition followed by a parallel composition, so the main biconnected block is 2-terminal series-parallel, and every other biconnected block is a $K_3$ Interval Pin triangle. Hence $G$ is simple, connected, and $K_4$-minor-free (a series-parallel graph / subgraph of a 2-terminal SP graph) with exact treewidth $\mathrm{tw}(G) = 2$ (as $G$ contains triangles).
2. **Exact graph size & polynomial binary encoding:**
   - $|V(G)| = 50 n + 16$ and $|E(G)| = 82 n + 22$.
   - All weights satisfy $1 \le w(e) \le L = O(S \cdot 3^n)$, so every weight and $\lambda = L$ has binary bit-length $O(n + \log S)$, strictly polynomial in the binary input length of $(a_1, \dots, a_n)$.
3. **Parameter inequalities for Lemmas 1–4:**
   - By (1), $B_k = q_k = D_k > W_{k-1}^{(\tau)} + 5$, $p_k^{(\tau)} = c_k^{(\tau)} \ge D_k > W_{k-1}^{(\tau)} + 5$, and $a_2 - b_1 = c_2 - d_1 = c_k^{(\tau)} - W_{k-1}^{(\tau)} \ge 6 > 0$.
   - All pin intervals lie strictly inside $[1, M - 1]$: for example, $c_{1,x} = X_0 - \mathrm{dx}_{\max, k}^{(\tau)} \ge X_0 - D_{\max} > 1$; $c_{2,x} \le X_0 + D_{\max} - 1 < M - 1$; $c_{1,y} \ge Y_0 - D_{\max} + 1 > 1$; $c_{2,y} \le Y_0 + D_{\max} < M - 1$.
   - In every coupler, $(a_2 + b_2) - (c_1 + d_1) = 2\mathrm{GAP} - 2(\mathrm{dx}_{\min, k-1} + \mathrm{dx}_{\max, k-1}^{(\tau)} + 2 B_k) = 2\Delta_k^{(\tau)}$ is even with $\Delta_k^{(\tau)} \in [8 D_{\max} + 100,\; 10 D_{\max} + 100]$, so $\alpha_k, \beta_k \in [4 D_{\max} + 50,\; 5 D_{\max} + 50]$ satisfy all range bounds of Lemma 4, $\alpha_k > b_2 - a_1$, $\beta_k > d_2 - c_1$, and
     $$W_{uv} \;\ge\; (X_0 - Y_0) - 2 D_{\max} - 1 \;=\; 8 D_{\max} + 99 \;>\; D_{\max} \;\ge\; W_{k-1}^{(\tau)}.$$
   - Finally, $P = Q = \mathrm{GAP} - T > 10 D_{\max} - \frac{3}{2} D_{\max} > 8 D_{\max} \ge 1$.

---

## 4. Correctness Proof (Soundness & Completeness)

### Soundness ($\text{Channel Assignment YES} \implies \text{PARTITION YES}$)
Suppose $\ell : V(G) \to [0, L]$ is a valid channel assignment. By Lemma 2, all main terminals $\{x_k^{(\tau)}, y_k^{(\tau)} : \tau \in \{A, B\}, 0 \le k \le n\}$ are connected by a spanning subgraph of Same-Half 2-Paths, so either all lie in $[0, M - 1]$ or all lie in $[M + 1, L]$. Replacing $\ell$ by $L - \ell$ if needed, assume without loss of generality that **all main terminals lie in $[0, M - 1]$**.

By Lemma 1 on the Interval Pins at $x_0^{(\tau)}, y_0^{(\tau)}, x_k^{(\tau)}, y_k^{(\tau)}$:
- $\ell(x_0^{(\tau)}) = X_0$ and $\ell(y_0^{(\tau)}) = Y_0$ for both $\tau \in \{A, B\}$;
- $\ell(x_k^{(\tau)}) \in [X_0 - \mathrm{dx}_{\max, k}^{(\tau)},\; X_0 - \mathrm{dx}_{\min, k}]$ and $\ell(y_k^{(\tau)}) \in [Y_0 + \mathrm{dx}_{\min, k},\; Y_0 + \mathrm{dx}_{\max, k}^{(\tau)}]$ for all $k = 1, \dots, n$.

Define displacements $dx_k^{(\tau)} := X_0 - \ell(x_k^{(\tau)})$ and $dy_k^{(\tau)} := \ell(y_k^{(\tau)}) - Y_0$ (with $dx_0^{(\tau)} = dy_0^{(\tau)} = 0$). For each $\tau \in \{A, B\}$ and each $k \in \{1, \dots, n\}$:
- By Lemma 3 on $\mathrm{G}_{\mathrm{left}}(x_k^{(\tau)}, x_{k-1}^{(\tau)})$, either **Branch 1 on $x$** holds ($\ell(x_k^{(\tau)}) \in X_{\mathrm{low}}$ and $dx_k^{(\tau)} - dx_{k-1}^{(\tau)} \ge B_k + c_k^{(\tau)}$), or **Branch 2 on $x$** holds ($\ell(x_k^{(\tau)}) \in X_{\mathrm{high}}$ and $dx_k^{(\tau)} - dx_{k-1}^{(\tau)} \ge B_k$).
- By Lemma 3 on $\mathrm{G}_{\mathrm{right}}(y_{k-1}^{(\tau)}, y_k^{(\tau)})$, either **Branch 1 on $y$** holds ($\ell(y_k^{(\tau)}) \in Y_{\mathrm{high}}$ and $dy_k^{(\tau)} - dy_{k-1}^{(\tau)} \ge B_k + c_k^{(\tau)}$), or **Branch 2 on $y$** holds ($\ell(y_k^{(\tau)}) \in Y_{\mathrm{low}}$ and $dy_k^{(\tau)} - dy_{k-1}^{(\tau)} \ge B_k$).
- By Lemma 4 on $\mathrm{Coup}(x_k^{(\tau)}, y_k^{(\tau)})$, the pair $(\ell(x_k^{(\tau)}), \ell(y_k^{(\tau)})) \in X_{\mathrm{high}} \times Y_{\mathrm{low}}$ (Branch 2 on both $x$ and $y$) is **impossible**.

Hence, letting $I_1 \subseteq [n]$ (resp. $I_2 \subseteq [n]$) be the set of indices $k$ where Branch 1 holds on $x_k^{(A)}$ (resp. $y_k^{(A)}$), we have **$I_1 \cup I_2 = [n]$**. Summing over $k = 1, \dots, n$:
$$dx_n^{(A)} \;\ge\; \sum_{k=1}^n B_k + \sum_{k \in I_1} c_k^{(A)}, \qquad dy_n^{(A)} \;\ge\; \sum_{k=1}^n B_k + \sum_{k \in I_2} c_k^{(A)},$$
and therefore
$$dx_n^{(A)} + dy_n^{(A)} \;\ge\; \mathrm{TOT}_A + \sum_{k \in I_1 \cap I_2} c_k^{(A)}. \tag{2}$$
Analogously, letting $J_1, J_2 \subseteq [n]$ denote the Branch-1 index sets for $x^{(B)}, y^{(B)}$, we have **$J_1 \cup J_2 = [n]$** and
$$dx_n^{(B)} + dy_n^{(B)} \;\ge\; \mathrm{TOT}_B + \sum_{k \in J_1 \cap J_2} D_k. \tag{3}$$

Now examine the two final connecting edges $(x_n^{(A)}, y_n^{(B)})$ (weight $P = \mathrm{GAP} - T$) and $(x_n^{(B)}, y_n^{(A)})$ (weight $Q = \mathrm{GAP} - T$). Since
$$\ell(x_n^{(A)}) \;\ge\; X_0 - D_{\max} \;=\; Y_0 + 9 D_{\max} + 100 \;>\; Y_0 + D_{\max} \;\ge\; \ell(y_n^{(B)}),$$
and similarly $\ell(x_n^{(B)}) > \ell(y_n^{(A)})$, the absolute values resolve deterministically:
$$\ell(x_n^{(A)}) - \ell(y_n^{(B)}) \ge \mathrm{GAP} - T \;\Longleftrightarrow\; dx_n^{(A)} + dy_n^{(B)} \le T, \tag{4}$$
$$\ell(x_n^{(B)}) - \ell(y_n^{(A)}) \ge \mathrm{GAP} - T \;\Longleftrightarrow\; dx_n^{(B)} + dy_n^{(A)} \le T. \tag{5}$$

Summing (4) and (5) and comparing with (2) + (3):
$$\mathrm{TOT}_A + \mathrm{TOT}_B + \sum_{k \in I_1 \cap I_2} c_k^{(A)} + \sum_{k \in J_1 \cap J_2} D_k \;\le\; \bigl(dx_n^{(A)} + dy_n^{(A)}\bigr) + \bigl(dx_n^{(B)} + dy_n^{(B)}\bigr) \;\le\; 2 T \;=\; \mathrm{TOT}_A + \mathrm{TOT}_B.$$
Since every $c_k^{(A)}, D_k > 0$, **every inequality above must hold with exact equality**:
1. $I_1 \cap I_2 = \emptyset$ and $J_1 \cap J_2 = \emptyset$, so $I_2 = [n] \setminus I_1$ and $J_2 = [n] \setminus J_1$;
2. $dx_n^{(A)} = \sum_{k=1}^n B_k + \sum_{k \in I_1} (D_k + a_k)$ and $dy_n^{(B)} = \sum_{k=1}^n B_k + \sum_{k \notin J_1} D_k$;
3. Equality in (4) yields $dx_n^{(A)} + dy_n^{(B)} = T = 2 \sum_{k=1}^n B_k + \sum_{k=1}^n D_k + S$, which simplifies to:
$$\sum_{k \in I_1} D_k - \sum_{k \in J_1} D_k \;=\; S - \sum_{k \in I_1} a_k. \tag{6}$$

Suppose for contradiction that $I_1 \neq J_1$, and let $k^* := \max(I_1 \triangle J_1)$. By (1):
$$\Bigl|\sum_{k \in I_1} D_k - \sum_{k \in J_1} D_k\Bigr| \;\ge\; D_{k^*} - \sum_{k=1}^{k^*-1} D_k \;\ge\; K \;=\; 4 S + 4 \;>\; S \;\ge\; \Bigl|S - \sum_{k \in I_1} a_k\Bigr|,$$
contradicting (6). Hence $I_1 = J_1$, and (6) gives $\sum_{k \in I_1} a_k = S$. Thus `PARTITION` is a YES instance. $\square$

### Completeness ($\text{PARTITION YES} \implies \text{Channel Assignment YES}$)
Conversely, suppose $I \subseteq \{1, \dots, n\}$ satisfies $\sum_{k \in I} a_k = S$. Define $\ell : V(G) \to [0, L]$ explicitly as follows:
- Set $\ell(x_0^{(\tau)}) := X_0$ and $\ell(y_0^{(\tau)}) := Y_0$ for $\tau \in \{A, B\}$.
- For each $\tau \in \{A, B\}$ and $k = 1, \dots, n$:
  $$\ell(x_k^{(\tau)}) := \ell(x_{k-1}^{(\tau)}) - \begin{cases} B_k + c_k^{(\tau)} & k \in I, \\ B_k & k \notin I, \end{cases}
  \qquad
  \ell(y_k^{(\tau)}) := \ell(y_{k-1}^{(\tau)}) + \begin{cases} B_k & k \in I, \\ B_k + c_k^{(\tau)} & k \notin I. \end{cases}$$
- Every Same-Half 2-Path midpoint $w_{\mathrm{sh}}$ is labeled $L$, and every Interval Pin pair $(a, b)$ is labeled $(0, L)$.
- In $\mathrm{G}_{\mathrm{left}}(x_k^{(\tau)}, x_{k-1}^{(\tau)})$, set $\ell(z) := \ell(x_{k-1}^{(\tau)}) - q_k$ if $k \in I$ and $\ell(z) := c_{1,x}^{(\tau)}$ if $k \notin I$; symmetrically in $\mathrm{G}_{\mathrm{right}}(y_{k-1}^{(\tau)}, y_k^{(\tau)})$, set $\ell(z) := c_{2,y}^{(\tau)}$ if $k \in I$ and $\ell(z) := \ell(y_{k-1}^{(\tau)}) + q_k$ if $k \notin I$.
- In $\mathrm{Coup}(x_k^{(\tau)}, y_k^{(\tau)})$, set $(\ell(u), \ell(v)) := (\ell(x_k^{(\tau)}) + \alpha_k^{(\tau)},\; \ell(y_k^{(\tau)}) + \beta_k^{(\tau)})$ if $k \in I$ and $(\ell(x_k^{(\tau)}) - \alpha_k^{(\tau)},\; \ell(y_k^{(\tau)}) - \beta_k^{(\tau)})$ if $k \notin I$.

By Lemmas 1–4, all internal edges of $G_A$ and $G_B$ are satisfied. Finally, since $\sum_{k \in I} a_k = \sum_{k \notin I} a_k = S$:
$$dx_n^{(A)} + dy_n^{(B)} = 2\sum_{k=1}^n B_k + \sum_{k \in I} (D_k + a_k) + \sum_{k \notin I} D_k = 2\sum_{k=1}^n B_k + \sum_{k=1}^n D_k + S = T,$$
$$dx_n^{(B)} + dy_n^{(A)} = 2\sum_{k=1}^n B_k + \sum_{k \in I} D_k + \sum_{k \notin I} (D_k + a_k) = 2\sum_{k=1}^n B_k + \sum_{k=1}^n D_k + S = T,$$
so $\ell(x_n^{(A)}) - \ell(y_n^{(B)}) = \mathrm{GAP} - T = P$ and $\ell(x_n^{(B)}) - \ell(y_n^{(A)}) = \mathrm{GAP} - T = Q$. Thus $\ell$ is a valid channel assignment of span $\lambda = L$. Finally, `Channel Assignment` is clearly in $\mathsf{NP}$ (checking $0 \le \ell(v) \le \lambda$ and $|\ell(u) - \ell(v)| \ge w(u, v)$ takes polynomial time in $|V|, |E|, \log \lambda$). This completes the proof of Theorem 1. $\blacksquare$

---

## 5. Independent Verification Summary (`verify.py`)

The standalone zero-float, zero-`ast.Div` verifier [`verify.py`](verify.py) (run with `.venv/bin/python -B -W error -u targets/fiala-1507.00640-ca-tw2/verify.py`) independently checks:
1. **Stage 0 (AST audit):** Zero float literals, zero `float()` calls, zero `ast.Div` nodes.
2. **Stage 1–2 (End-to-end verification across 24 YES and NO `PARTITION` instances, $n = 2 \dots 6$):**
   - Exact simplicity (zero self-loops, zero parallel edges), connectedness, $|V| = 50 n + 16$, $|E| = 82 n + 22$, and explicit width-`2` tree decomposition verified against all three tree-decomposition axioms (vertex cover, edge cover, running intersection);
   - Direct edge-by-edge verification of the constructive completeness witness $\ell_I$ on every YES instance;
   - Independent raw `ortools` CP-SAT solving directly on $(G, w, L)$ (with zero hints, zero symmetry breaking, and zero SP structure) confirming exact equivalence (`FEASIBLE` $\iff$ `PARTITION` YES) on all 24/24 instances.
