# Proof of Conjecture `lem:gen` (`arXiv:1303.0041v1`, §8)

## Statement

Let $m \ge 4$ be an integer, and let $\mathcal{C}_{1^m}$ be the undirected reflexive $m$-cycle. Let $\mathcal{E}_m$ be the edge gadget of Madelaine–Martin (`arXiv:1303.0041v1`, §4, line 193; Figures `surhomcref4.pdf` and `surhomcref56.pdf`):

- $\mathcal{E}_m$ contains $m$ vertex-disjoint copies of $\mathcal{C}_{1^m}$, indexed by $r \in \{0, 1, \dots, m-1\}$, each with vertices labelled $0, 1, \dots, m-1$ (shifting the paper's $1$-indexed labels $1, \dots, m$ down by $1$ to $\mathbb{Z}/m\mathbb{Z}$). All vertices in $\mathcal{E}_m$ have self-loops.
- For each $r \in \{0, \dots, m-2\}$ and each $k \in \mathbb{Z}/m\mathbb{Z}$, vertex $k$ of copy $r$ is adjacent to vertices $k$ and $k + 1 \pmod m$ of copy $r+1$.
- The last copy ($r = m - 1$) retains its vertex labels $0, \dots, m-1$ (corresponding to $\{1, \dots, m\}$ in the source).
- In the first copy ($r = 0$):
  - If $m = 2q$ is even ($q \ge 2$), vertex $q$ (source label $m/2 + 1$) is labelled $y$, and a reflexive path $p_0, p_1, \dots, p_{q-1}$ of length $q - 1 = m/2 - 1$ is attached with $p_0$ identified with vertex $0$ (source label $1$) and $p_{q-1}$ labelled $x$.
  - If $m = 2q + 1$ is odd ($q \ge 2$), vertex $q + 1$ (source label $(m+1)/2 + 1$) is labelled $y$, a reflexive vertex $p_0$ is joined to both vertex $0$ and vertex $1$ (source labels $1$ and $2$, forming a triangle with them), and a reflexive path $p_0, p_1, \dots, p_{q-1}$ of length $q - 1 = (m-3)/2$ ends at $p_{q-1}$, labelled $x$.

*(Remark on inter-copy orientation: if instead vertex $k$ of copy $r$ is joined to vertices $k$ and $k - 1 \pmod m$ of copy $r+1$, the automorphism of each copy sending $k \mapsto -k \pmod m$ for even $m$, or $k \mapsto 1 - k \pmod m$ for odd $m$, maps this graph isomorphically onto $\mathcal{E}_m$ while fixing $y$ and $\{0\}$ [even $m$] or $\{0, 1\}$ [odd $m$], so the theorem holds identically for both orientations.)*

**Theorem (Conjecture `lem:gen`, `arXiv:1303.0041v1`, §8, L351–354).**
For every integer $m \ge 4$, every non-surjective homomorphism $f : \mathcal{C}_{1^m} \to \mathcal{C}_{1^m}$ on the labelled copy $r = m-1$ of $\mathcal{E}_m$, and every pair $i, j \in \mathbb{Z}/m\mathbb{Z}$, the partial map $f_{ij}$ extending $f$ by $x \mapsto i$ and $y \mapsto j$ extends to a graph homomorphism $F : \mathcal{E}_m \to \mathcal{C}_{1^m}$.

---

## Proof

Identify $V(\mathcal{C}_{1^m})$ with $\mathbb{Z}/m\mathbb{Z}$, where $u, v \in \mathbb{Z}/m\mathbb{Z}$ are adjacent if and only if $u - v \in \{-1, 0, 1\} \pmod m$. Let $\pi : \mathbb{Z} \to \mathbb{Z}/m\mathbb{Z}$ denote reduction modulo $m$. Clearly $|\tilde{u} - \tilde{v}| \le 1$ in $\mathbb{Z}$ implies $\pi(\tilde{u}) \sim \pi(\tilde{v})$ in $\mathcal{C}_{1^m}$.

Call a sequence $g = (g(0), \dots, g(m-1)) \in \mathbb{Z}^m$ (indices read modulo $m$) **valid** if $|g(k+1) - g(k)| \le 1$ for all $k \in \mathbb{Z}/m\mathbb{Z}$. For valid sequences $g, h \in \mathbb{Z}^m$, write $g \prec h$ if
$$|g(k) - h(k)| \le 1 \qquad\text{and}\qquad |g(k) - h(k+1)| \le 1 \qquad \text{for all } k \in \mathbb{Z}/m\mathbb{Z}.$$
Whenever $g_0 \prec g_1 \prec \dots \prec g_{m-1}$ is a chain of valid sequences, assigning vertex $k$ of copy $r$ the value $\pi(g_r(k))$ yields a homomorphism on the subgraph of $\mathcal{E}_m$ induced by the $m$ copies of $\mathcal{C}_{1^m}$: every self-loop is valid because $\mathcal{C}_{1^m}$ is reflexive, every within-copy edge $(k, k+1)$ maps to an edge by validity of $g_r$, and every inter-copy edge between $k$ in copy $r$ and $k$ or $k+1$ in copy $r+1$ maps to an edge because $g_r \prec g_{r+1}$.

### Lemma 1 (Clamping step)
Let $h \in \mathbb{Z}^m$ be a valid sequence satisfying $\mu \le h(k) \le M$ for all $k \in \mathbb{Z}/m\mathbb{Z}$. Let $\ell, u \in \mathbb{Z}$ satisfy
$$\ell \le u, \qquad \ell \le \mu + 1, \qquad u \ge M - 1.$$
Define $g(k) := \min(\max(h(k), \ell), u)$. Then $g$ is valid, $\ell \le g(k) \le u$ for all $k$, and $g \prec h$.

*Proof.* Clearly $\ell \le g(k) \le u$ since $\ell \le u$. The clamp map $\mathrm{cl}(t) = \min(\max(t, \ell), u)$ satisfies $\mathrm{cl}(t) \le \mathrm{cl}(t') \le \mathrm{cl}(t) + 1$ whenever $t \le t' \le t + 1$ (both $\max(\cdot, \ell)$ and $\min(\cdot, u)$ preserve this relation). Hence $|h(k+1) - h(k)| \le 1$ implies $|g(k+1) - g(k)| \le 1$, so $g$ is valid.

Now fix $k \in \mathbb{Z}/m\mathbb{Z}$ and consider three cases for $h(k)$:
1. If $\ell \le h(k) \le u$, then $g(k) = h(k)$, so $|g(k) - h(k)| = 0 \le 1$ and $|g(k) - h(k+1)| = |h(k) - h(k+1)| \le 1$.
2. If $h(k) < \ell$, then since $h(k) \ge \mu \ge \ell - 1$ we must have $h(k) = \ell - 1$ and $g(k) = \ell$. Thus $|g(k) - h(k)| = 1$. Moreover, $\ell - 1 \le \mu \le h(k+1) \le h(k) + 1 = \ell$, so $h(k+1) \in \{\ell - 1, \ell\}$ and $|g(k) - h(k+1)| \le 1$.
3. If $h(k) > u$, then since $h(k) \le M \le u + 1$ we must have $h(k) = u + 1$ and $g(k) = u$. Thus $|g(k) - h(k)| = 1$. Moreover, $u = h(k) - 1 \le h(k+1) \le M \le u + 1$, so $h(k+1) \in \{u, u + 1\}$ and $|g(k) - h(k+1)| \le 1$.

Hence $g \prec h$. $\square$

### Lemma 2 (Collapsing to a constant)
Let $h \in \mathbb{Z}^m$ be a valid sequence with $\mu \le h(k) \le M$ for all $k$, and let $s \ge 0$ and $c \in \mathbb{Z}$ satisfy $M - s \le c \le \mu + s$. Then there exists a chain of valid sequences $z_0 \prec z_1 \prec \dots \prec z_s = h$ such that $z_0(k) = c$ for all $k \in \mathbb{Z}/m\mathbb{Z}$.

*Proof.* We induct on $s$. For $s = 0$, $M \le c \le \mu$ forces $\mu = M = c$, so $h(k) = c$ for all $k$ and $z_0 = h$ works.

For $s \ge 1$, set $\ell = \min(\mu + 1, c)$ and $u = \max(M - 1, c)$. Then $\ell \le c \le u$, $\ell \le \mu + 1$, and $u \ge M - 1$. By Lemma 1, the clamped sequence $z_{s-1}$ is valid, satisfies $\ell \le z_{s-1}(k) \le u$ for all $k$, and satisfies $z_{s-1} \prec h$. Furthermore, since $s - 1 \ge 0$, $M - s \le c$, and $c \le \mu + s$:
$$u - (s - 1) = \max(M - s, c - (s - 1)) \le c \le \min(\mu + s, c + (s - 1)) = \ell + (s - 1).$$
By the induction hypothesis applied to $z_{s-1}$ with bounds $[\ell, u]$ and parameter $s - 1$, there exists a chain $z_0 \prec \dots \prec z_{s-1}$ with $z_0 \equiv c$. Appending $z_{s-1} \prec h$ completes the induction. $\square$

### Lemma 3 (Expanding from a constant)
Let $g \in \mathbb{Z}^m$ be a valid sequence, $t \ge 0$, and $c \in \mathbb{Z}$ such that $c - t \le g(k) \le c + t$ for all $k \in \mathbb{Z}/m\mathbb{Z}$. Then there exists a chain of valid sequences $g = w_0 \prec w_1 \prec \dots \prec w_t$ such that $w_t(k) = c$ for all $k \in \mathbb{Z}/m\mathbb{Z}$.

*Proof.* Define the index-reversed sequence $\bar{g}(k) := g(-k)$ (indices modulo $m$). Then $\bar{g}$ is valid and satisfies $c - t \le \bar{g}(k) \le c + t$ for all $k$, so applying Lemma 2 with $\mu = c - t$, $M = c + t$, and $s = t$ yields a valid chain $z_0 \prec z_1 \prec \dots \prec z_t = \bar{g}$ with $z_0 \equiv c$. Set $w_r(k) := z_{t-r}(-k)$ for $0 \le r \le t$. Then each $w_r$ is valid, $w_0 = g$, $w_t \equiv c$, and for every $0 \le r < t$ and $k \in \mathbb{Z}/m\mathbb{Z}$:
$$|w_r(k) - w_{r+1}(k)| = |z_{t-r}(-k) - z_{t-r-1}(-k)| \le 1,$$
$$|w_r(k) - w_{r+1}(k+1)| = |z_{t-r}(-k) - z_{t-r-1}(-k-1)| \le 1$$
(since $z_{t-r-1} \prec z_{t-r}$ applied at index $k' = -k - 1$ gives $|z_{t-r-1}(-k-1) - z_{t-r}(-k)| \le 1$). Thus $w_r \prec w_{r+1}$ for all $0 \le r < t$. $\square$

### Main construction

Let $f : \mathbb{Z}/m\mathbb{Z} \to \mathbb{Z}/m\mathbb{Z}$ be a non-surjective homomorphism and let $i, j \in \mathbb{Z}/m\mathbb{Z}$.

**Step 1 (Lifting $f$ to $\mathbb{Z}$).** Since $f$ is non-surjective, there exists $a \in \{0, 1, \dots, m-1\}$ not in the image of $f$. Set $I_a := \{a + 1, a + 2, \dots, a + m - 1\} \subset \mathbb{Z}$. The projection $\pi|_{I_a}$ is a bijection onto $(\mathbb{Z}/m\mathbb{Z}) \setminus \{\pi(a)\}$. For any $u, v \in I_a$, we have $|u - v| \le m - 2$; since $m \ge 4$, we cannot have $|u - v| \in \{m - 1, m\}$, so $\pi(u) - \pi(v) \in \{-1, 0, 1\} \pmod m$ if and only if $|u - v| \le 1$. Defining $\tilde{f}(k)$ to be the unique element of $I_a$ with $\pi(\tilde{f}(k)) = f(k)$ therefore produces a valid sequence $\tilde{f} \in \mathbb{Z}^m$ with $\pi \circ \tilde{f} = f$. Setting $\mu := \min_k \tilde{f}(k)$ and $M := \max_k \tilde{f}(k)$, we have $0 \le M - \mu \le m - 2$.

**Step 2 (Choosing the meeting copy and constant).** Let
$$s := \left\lceil \frac{M - \mu}{2} \right\rceil, \qquad t := (m - 1) - s, \qquad c := \left\lfloor \frac{\mu + M}{2} \right\rfloor, \qquad q := \left\lfloor \frac{m}{2} \right\rfloor.$$
Since $M - \mu \le m - 2$, we have
$$s \le \left\lceil \frac{m - 2}{2} \right\rceil = \left\lfloor \frac{m - 1}{2} \right\rfloor,$$
and hence
$$t = (m - 1) - s \ge (m - 1) - \left\lfloor \frac{m - 1}{2} \right\rfloor = \left\lceil \frac{m - 1}{2} \right\rceil = \left\lfloor \frac{m}{2} \right\rfloor = q.$$
(In particular, $s \ge 0$ and $t \ge q \ge 2$.) Also, $2s \ge M - \mu$ implies $M - s \le (\mu + M)/2 \le \mu + s$; since $M - s$ and $\mu + s$ are integers,
$$M - s \le \left\lfloor \frac{\mu + M}{2} \right\rfloor = c \le \mu + s.$$

**Step 3 (Choosing copy $0$ and the attachment to $x$).** The interval $J := [c - q, c + q] \cap \mathbb{Z}$ contains $2q + 1 \ge m$ consecutive integers, so there exists $\tilde{j} \in J$ with $\pi(\tilde{j}) = j$. We define a valid sequence $g_0 \in \mathbb{Z}^m$ with all entries in $J \subseteq [c - t, c + t]$ and extend $\pi \circ g_0$ to the vertices $p_0, \dots, p_{q-1}$ according to the parity of $m$:

- **Case 1: $m = 2q$ is even ($q \ge 2$).** Let $i_0 \in \{0, \dots, m-1\}$ represent $i$, and define $\tilde{i}' \in J$ by
  $$\tilde{i}' := \begin{cases} \tilde{j} & \text{if } j \neq i + q \pmod m, \\ \tilde{j} + 1 & \text{if } j = i + q \pmod m \text{ and } \tilde{j} < c + q, \\ \tilde{j} - 1 & \text{if } j = i + q \pmod m \text{ and } \tilde{j} = c + q. \end{cases}$$
  Since $q \ge 2$, we have $\tilde{i}' \in J$, $|\tilde{i}' - \tilde{j}| \le 1$, and $\pi(\tilde{i}') \neq i + q \pmod m$. Define
  $$g_0(0) := \tilde{i}', \qquad g_0(k) := \tilde{j} \quad \text{for } k \in \{1, 2, \dots, m - 1\}.$$
  Then $g_0$ is valid (adjacent pairs differ by $0$ or $|\tilde{i}' - \tilde{j}| \le 1$), every entry lies in $J \subseteq [c - t, c + t]$, and $g_0(q) = \tilde{j}$ (since $1 \le q \le m - 1$), so $y \mapsto \pi(\tilde{j}) = j$. Moreover, because every element of $(\mathbb{Z}/m\mathbb{Z}) \setminus \{i + q\}$ lies at cyclic distance $d \le q - 1$ from $i$ in $\mathcal{C}_{1^m}$, we can pick $\sigma \in \{+1, -1\}$ such that $\pi(\tilde{i}') + d\sigma \equiv i \pmod m$ with $0 \le d \le q - 1$. Set
  $$F(p_u) := \pi(\tilde{i}') + \min(u, d)\,\sigma \pmod m \qquad (0 \le u \le q - 1).$$
  Then $F(p_0) = \pi(g_0(0))$, consecutive path vertices differ by $0$ or $\pm 1 \pmod m$, and $F(x) = F(p_{q-1}) = \pi(\tilde{i}') + d\sigma = i$.

- **Case 2: $m = 2q + 1$ is odd ($q \ge 2$).** Define $g_0(k) := \tilde{j}$ for all $k \in \mathbb{Z}/m\mathbb{Z}$. Then $g_0$ is valid, all entries lie in $J \subseteq [c - t, c + t]$, and $g_0(q + 1) = \tilde{j}$, so $y \mapsto j$. Since $\mathcal{C}_{1^{2q+1}}$ has diameter $q$, the cyclic distance $d$ from $j$ to $i$ satisfies $0 \le d \le q$; pick $\sigma \in \{+1, -1\}$ such that $j + d\sigma \equiv i \pmod m$. Set
  $$F(p_u) := j + \min(u + 1, d)\,\sigma \pmod m \qquad (0 \le u \le q - 1).$$
  Then $F(p_0) = j$ if $d = 0$ and $F(p_0) = j + \sigma$ if $d \ge 1$; in both cases $F(p_0)$ is adjacent to $j = \pi(g_0(0)) = \pi(g_0(1))$ in $\mathcal{C}_{1^m}$, so both triangle edges $(p_0, 0)$ and $(p_0, 1)$ in copy $0$ are preserved. Consecutive vertices $p_u, p_{u+1}$ differ by $0$ or $\pm 1 \pmod m$, and $F(x) = F(p_{q-1}) = j + \min(q, d)\,\sigma = j + d\sigma = i$.

**Step 4 (Assembling the chain).** By Lemma 3 applied to $g_0$, there is a valid chain $g_0 = w_0 \prec w_1 \prec \dots \prec w_t$ with $w_t \equiv c$. By Lemma 2 applied to $\tilde{f}$, there is a valid chain $z_0 \prec z_1 \prec \dots \prec z_s = \tilde{f}$ with $z_0 \equiv c$. Since $w_t = z_0 \equiv c$ and $t + s = m - 1$, concatenating them yields a valid chain
$$g_0 \prec g_1 \prec \dots \prec g_{m-1} = \tilde{f}$$
of length $m$ (setting $g_r := w_r$ for $0 \le r \le t$ and $g_{t+r'} := z_{r'}$ for $1 \le r' \le s$). Assigning $F(\text{copy } r, k) := \pi(g_r(k))$ for all $0 \le r \le m - 1$ and $k \in \mathbb{Z}/m\mathbb{Z}$, together with the values $F(p_u)$ from Step 3, defines a graph homomorphism $F : \mathcal{E}_m \to \mathcal{C}_{1^m}$ extending $f$ on copy $m - 1$ with $F(x) = i$ and $F(y) = j$. $\square$

---

## Mechanical Verification

Executed via pure stdlib, zero-float script `verify.py` (`.venv/bin/python -B -W error -u targets/madelaine-1303.0041-conj-lemgen/verify.py`), which constructs $\mathcal{E}_m$ directly from the source specification (for both inter-copy orientations) and verifies every edge, loop, boundary label, and extension condition:

- Exhaustive over all non-surjective homomorphisms $f$ and all $(i, j) \in [m]^2$ for $m \in \{4, 5, 6\}$ in both orientations (`76,094` exact checks: `1,216`×2 for $m=4$, `6,375`×2 for $m=5$, `30,456`×2 for $m=6$).
- Deterministic extremal + random stress suite for $m \in \{7, 8, 9, 10, 11, 12, 15, 20, 25\}$ in both orientations (`7,668` exact checks; **`83,762` total exact graph-homomorphism extensions verified**).

## Scope & Caveats

- This proves Conjecture `lem:gen` of `arXiv:1303.0041v1` verbatim for all $m \ge 4$.
- Note that the motivating complexity consequence ($\mathrm{QCSP}(\mathcal{C}_{1^m})$ is $\mathsf{PSPACE}$-complete for all $m \ge 4$) is already known independently from Larivière–Larose–Pazmiño Pullas (`arXiv:2206.11390v2` / *Algebra Universalis* 2023), which proves all reflexive digraph cycles of girth $\ge 4$ are Słupecki; `2206.11390v2` does not address Conjecture `lem:gen` or $\mathcal{E}_m$.
- Internal verification and auditing are not external peer review.
