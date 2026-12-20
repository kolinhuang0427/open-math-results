# Disproof of `Conjecture \ref{lambdasup}` (`arXiv:0705.0315v3`, *CPC* 19(2):161–182)

**Result:** **FALSE** unconditionally at $(n, m, k) = (2, 2, 2)$, which lies inside the stated scope $n \ge 2$, $m \ge 2$, $m \ge n$, and $k \ge n$.

Specifically, `Conjecture \ref{lambdasup}` (`dst-smf.tex` L1153–1157; also L333–338) asserts that for $m \ge n \ge 2$ and $k \ge 1$,
$$\lambda_n(m, k) = \left\lceil \frac{m}{n}\left\lceil \frac{k}{n} \right\rceil + \frac{k}{n} \right\rceil.$$
At $(n, m, k) = (2, 2, 2)$, the right-hand side is
$$\left\lceil \frac{2}{2}\left\lceil \frac{2}{2} \right\rceil + \frac{2}{2} \right\rceil = \lceil 1 \cdot 1 + 1 \rceil = 2.$$
We construct an explicit $14$-vertex, $21$-arc simple oriented (loopless, no multiple arcs, no directed $2$-cycles, weakly connected) $2$-labelled digraph $D_1$ with $\Delta^-(D_1) = 2$ and prove $\lambda_2(D_1) = 3 > 2$, whence $\lambda_2(2, 2) \ge 3 > 2$.

---

## Definitions (matching `dst-smf.tex` L98–106, L190–191, L316–328)

A simple digraph $D = (V, A)$ (no loops, no parallel arcs) is *$m$-labelled* if every arc $a \in A$ carries a label $\ell(a) \in \{1, \dots, m\}$. Given a positive integer $n$, an *$n$-fibre colouring* of $D$ is a map $\phi : A \to \Lambda$ such that for every vertex $v \in V$ and every colour $\omega \in \Lambda$,
$$\mathrm{in}(v, \omega) + \mathrm{out}(v, \omega) \le n,$$
where:
- $\mathrm{in}(v, \omega) = |\{(u, v) \in A : \phi(u, v) = \omega\}|$ is the number of arcs entering $v$ coloured $\omega$, and
- $\mathrm{out}(v, \omega) = |\{l \in \{1, \dots, m\} : \exists\, (v, w) \in A \text{ with } \ell(v, w) = l \text{ and } \phi(v, w) = \omega\}|$ is the number of distinct labels appearing on arcs leaving $v$ coloured $\omega$.

Then $\lambda_n(D)$ is the minimum $|\Lambda|$ for which an $n$-fibre colouring $\phi : A \to \Lambda$ exists, and $\lambda_n(m, k) = \max\{\lambda_n(D) : D \text{ is } m\text{-labelled and } \Delta^-(D) \le k\}$.

---

## Construction of $D_1$ (and Sink-Free $2$-In-Regular Variant $D_2$)

Let $X = \{0, 1, 2, 3, 4, 5, 6\} = \mathbb{Z}_7$ and $S = \{s_0, s_1, s_2, s_3, s_4, s_5, s_6\}$ be disjoint $7$-element sets, and set $V = X \sqcup S$ ($|V| = 14$). Define the $2$-labelled digraph $D_1 = (V, A_1)$ ($|A_1| = 21$) with arc labels in $\{1, 2\}$ by:
- **Label $1$ ($14$ arcs):** for each $i \in \mathbb{Z}_7$, include $(i + 1, i)$ and $(i + 3, i)$ (arithmetic modulo $7$).
- **Label $2$ ($7$ arcs):** for each $i \in \mathbb{Z}_7$, include $(i, s_i)$.

Also define $D_2 = (V, A_2)$ ($|A_2| = 28$) by adding to $D_1$ the $7$ label-$2$ arcs $(s_i, s_{i+1})$ for $i \in \mathbb{Z}_7$.

### Structural checks

1. **Simple and oriented (no loops, no multiple arcs, no $2$-circuits):**
   - Within $X$, the label-$1$ arcs are precisely $\{(u, v) : v - u \in \{-1, -3\} = \{6, 4\} \pmod 7\}$. Neither $0$ nor any opposite pair $\{d, -d\}$ lies in $\{4, 6\}$ (since $-\{4, 6\} = \{3, 1\}$ is disjoint from $\{4, 6\}$), so there are no loops, no duplicate arcs, and no directed $2$-cycles in $X$.
   - The arcs $(i, s_i)$ go from $X$ to $S$ and are pairwise distinct; no arc goes from $S$ to $X$.
   - In $D_2$, the additional arcs $(s_i, s_{i+1})$ have difference $+1 \pmod 7$ inside $S$; since $1 \notin \{0, -1\}$ in $\mathbb{Z}_7$, they create no loops, duplicates, or $2$-cycles.
2. **Labels:** every arc has label in $\{1, 2\}$, so both $D_1$ and $D_2$ are $2$-labelled.
3. **Maximum indegree:**
   - For each $i \in \mathbb{Z}_7$, the arcs entering $i$ in both $D_1$ and $D_2$ are precisely $(i+1, i)$ and $(i+3, i)$, so $d^-(i) = 2$.
   - For each $i \in \mathbb{Z}_7$, the only arc entering $s_i$ in $D_1$ is $(i, s_i)$, so $d^-_{D_1}(s_i) = 1$; in $D_2$, the arcs entering $s_i$ are $(i, s_i)$ and $(s_{i-1}, s_i)$, so $d^-_{D_2}(s_i) = 2$.
   - Hence $\Delta^-(D_1) = \Delta^-(D_2) = 2$. (Moreover, $D_1$ and $D_2$ are both weakly connected, and $D_2$ is $2$-in-regular with no sinks and no sources.)
4. **Fano plane structure:** for $i \in \mathbb{Z}_7$, let $L_i = \{i, i+1, i+3\} \subseteq \mathbb{Z}_7$. The $7$ triples $\mathcal{L} = \{L_i : i \in \mathbb{Z}_7\}$ form the Fano plane $\mathrm{PG}(2, 2)$ (every pair of distinct elements of $\mathbb{Z}_7$ lies in a unique line $L_i$, and every pair of distinct lines intersects in a unique element).

---

## Theorem 1 ($\lambda_2(D_1) \ge 3$ and $\lambda_2(D_2) \ge 3$)

Neither $D_1$ nor $D_2$ admits a $2$-fibre $2$-colouring. Consequently, $\lambda_2(2, 2) \ge \lambda_2(D_1) \ge 3 > 2$.

### Proof

Since $D_1$ is a labelled subdigraph of $D_2$, any $2$-fibre $2$-colouring of $D_2$ restricts to a $2$-fibre $2$-colouring of $D_1$; thus it suffices to prove that $D_1$ has no $2$-fibre $2$-colouring.

Suppose for contradiction that $\phi : A_1 \to \{0, 1\}$ is a $2$-fibre $2$-colouring of $D_1$. Fix any vertex $i \in X$.
- Vertex $i$ has indegree $2$, so
  $$\mathrm{in}(i, 0) + \mathrm{in}(i, 1) = d^-(i) = 2.$$
- Vertex $i$ has outgoing label-$1$ arcs $(i, i-1)$ and $(i, i-3)$, so at least one colour $\omega \in \{0, 1\}$ appears on a label-$1$ arc leaving $i$; write $\mathrm{out}_1(i, \omega) \in \{0, 1\}$ for the indicator that such an arc has colour $\omega$. Then $\mathrm{out}_1(i, 0) + \mathrm{out}_1(i, 1) \ge 1$.
- Vertex $i$ has an outgoing label-$2$ arc $(i, s_i)$; writing $\mathrm{out}_2(i, \omega) \in \{0, 1\}$ for its colour indicator, we have $\mathrm{out}_2(i, 0) + \mathrm{out}_2(i, 1) = 1$.
- Since $\mathrm{out}(i, \omega) = \mathrm{out}_1(i, \omega) + \mathrm{out}_2(i, \omega)$ and $\mathrm{in}(i, \omega) + \mathrm{out}(i, \omega) \le 2$ for each $\omega \in \{0, 1\}$, summing over $\omega \in \{0, 1\}$ yields
  $$4 \le \sum_{\omega \in \{0, 1\}} \bigl(\mathrm{in}(i, \omega) + \mathrm{out}_1(i, \omega) + \mathrm{out}_2(i, \omega)\bigr) \le 2 + 2 = 4.$$

Therefore equality holds in every term. In particular, $\mathrm{out}_1(i, 0) + \mathrm{out}_1(i, 1) = 1$, which means both outgoing label-$1$ arcs $(i, i-1)$ and $(i, i-3)$ receive the same colour; denote this common colour by $c(i) \in \{0, 1\}$.

Now consider any $i \in X$ and let $a = c(i) \in \{0, 1\}$. Then $\mathrm{out}_1(i, a) = 1$, and the two incoming arcs to $i$ are $(i+1, i)$ and $(i+3, i)$, which have colours $c(i+1)$ and $c(i+3)$ respectively (since $(i+1, i)$ is an outgoing label-$1$ arc of $i+1$, and $(i+3, i)$ is an outgoing label-$1$ arc of $i+3$). If $c(i) = c(i+1) = c(i+3) = a$, then $\mathrm{in}(i, a) = 2$ and $\mathrm{out}(i, a) \ge \mathrm{out}_1(i, a) = 1$, so
$$\mathrm{in}(i, a) + \mathrm{out}(i, a) \ge 3 > 2,$$
a contradiction. Hence $c : \mathbb{Z}_7 \to \{0, 1\}$ must be a proper $2$-colouring of the Fano plane $(\mathbb{Z}_7, \mathcal{L})$ (no line $L_i$ is monochromatic).

Finally, we show the Fano plane $(\mathbb{Z}_7, \mathcal{L})$ is not $2$-colourable (self-contained 4-line proof). Suppose $c : \mathbb{Z}_7 \to \{0, 1\}$ leaves no line monochromatic. By the pigeonhole principle, one colour class $C \subseteq \mathbb{Z}_7$ has size $|C| \ge 4$. Each of the $\binom{|C|}{2} \ge 6$ unordered pairs in $C$ lies in a unique line of $\mathcal{L}$, and each line contains at most $2$ points of $C$ (since no line is monochromatic), hence at most $\binom{2}{2} = 1$ pair from $C$. Thus the $7$ lines cover at least $\binom{|C|}{2}$ pairs; moreover, if $|C| \ge 5$, then $\binom{|C|}{2} \ge 10 > 7$, impossible. So $|C| = 4$, and $6$ of the $7$ lines meet $C$ in $2$ points while the remaining $7 - 6 = 1$ line meets $C$ in $k$ points. Counting incidences $(x, L)$ with $x \in C$ and $x \in L$: every point of $\mathbb{Z}_7$ lies in exactly $3$ lines, so the total incidence count is $3|C| = 12$; on the other hand, the $6$ lines with $2$ points contribute $6 \cdot 2 = 12$, so the $7$th line $L^*$ contains $0$ points of $C$ — i.e., $L^* \subseteq \mathbb{Z}_7 \setminus C$. Since $|L^*| = 3 = |\mathbb{Z}_7 \setminus C|$, we have $L^* = \mathbb{Z}_7 \setminus C$, so $L^*$ is monochromatic of the opposite colour, a contradiction!

(Also independently verified by enumerating all $2^7 = 128$ colourings $c : \mathbb{Z}_7 \to \{0, 1\}$ in `verify.py`.) $\square$

---

## Theorem 2 ($\lambda_2(D_1) = \lambda_2(D_2) = 3$)

The following explicit $3$-colouring $\phi_2 : A_2 \to \{0, 1, 2\}$ is a valid $2$-fibre $3$-colouring of $D_2$, and its restriction $\phi_1 = \phi_2|_{A_1}$ is a valid $2$-fibre $3$-colouring of $D_1$. Thus $\lambda_2(D_1) = \lambda_2(D_2) = 3$.

| $i \in \mathbb{Z}_7$ | $(i+1, i)$ [$\ell=1$] | $(i+3, i)$ [$\ell=1$] | $(i, s_i)$ [$\ell=2$] | $(s_i, s_{i+1})$ [$\ell=2$, $D_2$ only] |
|---|---:|---:|---:|---:|
| $0$ | $2$ | $1$ | $1$ | $1$ |
| $1$ | $1$ | $1$ | $0$ | $1$ |
| $2$ | $1$ | $0$ | $0$ | $1$ |
| $3$ | $1$ | $0$ | $0$ | $1$ |
| $4$ | $1$ | $0$ | $0$ | $1$ |
| $5$ | $1$ | $0$ | $2$ | $1$ |
| $6$ | $2$ | $2$ | $1$ | $0$ |

Every vertex $v \in V$ and every colour $\omega \in \{0, 1, 2\}$ satisfies $\mathrm{in}(v, \omega) + \mathrm{out}(v, \omega) \le 2$ (checked explicitly for all $14 \times 3 = 42$ vertex–colour pairs in `verify.py`).

### Remark on non-splitting multicasts

In the underlying WDM model (`dst-smf.tex` L316–322), a vertex is allowed to split arcs of the same label onto different wavelengths. Under the stricter variant requiring every multicast $(v, l)$ to be monochromatic, the set of valid colourings is only smaller, so $\lambda_2(D_1) \ge 3$ holds *a fortiori* (and the proof of Theorem 1 shows the exact same contradiction).

### Verification

Run:
```bash
.venv/bin/python -B -W error -u targets/amini-0705.0315-wdm-fibre-lambdasup/verify.py
```
`verify.py` is pure-stdlib, exact-integer (zero floats, zero complex, zero `ast.Div`, zero `ast.Pow`, zero `pow`, with AST self-audit), and checks:
1. Structural validity of $D_1$ and $D_2$ (loopless, simple, digon-free, weakly connected, labels $\in \{1, 2\}$, $\Delta^- = 2$, $D_2$ $2$-in-regular and sink/source-free).
2. Fano plane axioms for $\mathcal{L} = \{\{i, i+1, i+3\} : i \in \mathbb{Z}_7\}$ and exhaustive check of all $2^7 = 128$ colourings $c : \mathbb{Z}_7 \to \{0, 1\}$ (every colouring has a monochromatic line).
3. Direct zero-slack deduction of Theorem 1 (and exact integer check of the conjectured value $\lceil (m/n)\lceil k/n\rceil + k/n\rceil = 2$ at $(n, m, k) = (2, 2, 2)$).
4. Exact verification of the explicit $2$-fibre $3$-colourings $\phi_1$ of $D_1$ and $\phi_2$ of $D_2$ across all $14 \times 3 = 42$ vertex–colour pairs.
