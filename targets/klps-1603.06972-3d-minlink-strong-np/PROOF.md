# Proof: `MinLinkPath^{2,3}` (3D Diffuse Reflection) Is Strongly $\mathsf{NP}$-Hard

## 1. Problem Statement and Main Theorem

Following Kostitsyna, Löffler, Polishchuk, and Staals (`arXiv:1603.06972`, §1.1 & §2.1), given a closed connected 3D polyhedral domain $D := \mathrm{Box} \setminus \operatorname{int}(\mathcal{O}) \subset \mathbb{R}^3$ (where $\mathcal{O}$ is the **union** of finitely many solid polyhedral obstacles with integer vertex coordinates inside $\mathrm{Box}$ — the standard regular closed domain convention, so flush obstacles merge seamlessly with no unmerged internal 2D seam faces, while allowing solid wedges/collars to meet along $0$-width slits/pinholes as in `1603.06972`, `L632`) and two points $s, t \in \partial D$, the problem **`MinLinkPath^{2,3}`** (3D diffuse reflection minimum-link path) asks for a polygonal path $\pi = (q_0, q_1, \dots, q_k)$ with $q_0 = s$, $q_k = t$, every bend $q_i \in \partial D$, and every closed segment $\overline{q_{i-1} q_i} \subset D$, minimizing the number of links $k$.

**Theorem 1.** *There is a polynomial-time reduction from `3-SAT` mapping any formula $\Phi$ on $n \ge 1$ variables and $m \ge 1$ clauses to an instance $(D(\Phi), s, t, K)$ of `MinLinkPath^{2,3}` such that:*
1. *$K = 2n + m(2n + 2) + 1 = O(nm)$, and $D(\Phi)$ has $O(nm)$ vertices and faces.*
2. *Every vertex of $D(\Phi)$, as well as $s$ and $t$, has **exact integer coordinates** inside the bounding box $[0, 160K] \times [-200, 1300] \times [0, 40]$.*
3. *There exists a valid `MinLinkPath^{2,3}` path from $s$ to $t$ in $D(\Phi)$ with at most $K$ links (in fact, exactly $K$ links) if and only if $\Phi$ is satisfiable.*

*Consequently, `MinLinkPath^{2,3}` is **strongly $\mathsf{NP}$-hard**: unless $\mathsf{P} = \mathsf{NP}$, it admits no pseudopolynomial-time algorithm (even when the $y$- and $z$-dimensions are bounded by absolute constants and all input coordinates are $O(nm)$-bounded integers).*

*(Scope note: Our reduction proves strong $\mathsf{NP}$-hardness for `MinLinkPath^{2,3}` in general closed 3D polyhedral domains with $0$-width knife-edge slits between solid wedge prisms. It does not address 2D `MinLinkPath^{1,2}`, free-bend `MinLinkPath^{3,3}`, edge-bend `MinLinkPath^{1,3}`, terrain-restricted `MinLinkPath^{2,3}`, or non-touching positive-clearance obstacles. As in `1603.06972` §2.1, intermediate bends of a valid $K$-link path use $O(n)$-bit rational coordinates.)*

---

## 2. Two-Stack Base-$3$ Cantor Encoding

For any bit $b \in \{0, 1\}$, set $\sigma(b) := -1$ if $b = 0$ and $\sigma(b) := +1$ if $b = 1$. Given a bit sequence $\mathbf{b} = (b_1, \dots, b_r) \in \{0, 1\}^r$, define its Cantor encoding
$$E(\mathbf{b}) := \sum_{i=1}^r \frac{4\,\sigma(b_i)}{3^i} \in (-2, 2),$$
with $E(\emptyset) := 0$. Note that $|E(\mathbf{b})| \le \sum_{i=1}^r 4 \cdot 3^{-i} = 2(1 - 3^{-r}) < 2$, and for $r \ge 1$:
- if $b_1 = 0$, then $E(\mathbf{b}) = -\frac{4}{3} + \frac{1}{3} E(b_2, \dots, b_r) \in (-2, -\frac{2}{3})$;
- if $b_1 = 1$, then $E(\mathbf{b}) = +\frac{4}{3} + \frac{1}{3} E(b_2, \dots, b_r) \in (+\frac{2}{3}, +2)$.

**Lemma 1 (Uniqueness of $\{-1, +1\}$ Base-$3$ Expansions).** *Let $n \ge 1$, let $(a_1, \dots, a_n) \in \{-1, +1\}^n$ and $(p_1, \dots, p_n) \in \{-1, +1\}^n$, and define $u_0 := \sum_{i=1}^n 4 a_i 3^{-i}$ and $u_t := 3 u_{t-1} - 4 p_t$ for $t = 1, \dots, n$. Then $u_n = 0$ if and only if $p_t = a_t$ for every $t \in \{1, \dots, n\}$.*

*Proof.* By induction, $u_n = 3^n u_0 - \sum_{t=1}^n 4 p_t 3^{n-t} = 4 \sum_{t=1}^n (a_t - p_t) 3^{n-t}$. If $a_t = p_t$ for all $t$, then $u_n = 0$. Conversely, if $a \ne p$, let $t^*$ be the smallest index with $a_{t^*} \ne p_{t^*}$. Then $|a_{t^*} - p_{t^*}| = 2$ and $|a_t - p_t| \le 2$ for all $t > t^*$, so
$$|u_n| \ge 4\Bigl(2 \cdot 3^{n-t^*} - \sum_{t=t^*+1}^n 2 \cdot 3^{n-t}\Bigr) = 4\bigl(3^{n-t^*} + 1\bigr) \ge 8 > 0. \qquad \square$$

---

## 3. Optical Chamber Architecture and Exact Atomic Gates

We build a chain of $K = 2n + m(2n + 2) + 1$ **legs** indexed $j = 0, 1, \dots, K - 1$. Leg $j$ spans $x \in [160j,\; 160(j+1)]$, $y \in [-200, 1300]$, $z \in [0, 40]$. Define the alternating reference planes:
- $z_j := 0$ if $j$ is even, and $z_j := 40$ if $j$ is odd.
- For each $j \in \{1, \dots, K - 1\}$, place a **divider wall** $W_j$ on the plane $x = 160j$ (spanning all $y \in [-200, 1300]$):
  - if $j$ is odd ($z_j = 40$): $W_j$ blocks $z \in [0, 35]$, leaving only $z \in (35, 40]$ open;
  - if $j$ is even ($z_j = 0$): $W_j$ blocks $z \in [5, 40]$, leaving only $z \in [0, 5)$ open.
- The outer boundary of $D(\Phi)$ is the closed box $[0, 160K] \times [-200, 1300] \times [0, 40]$. Set $s := (0, 0, 0)$ and $t := (160K, 0, z_K)$.

**Lemma 2 (Minimum Link Count and Alternating Bends).** *Every valid path $\pi = (q_0, q_1, \dots, q_\ell)$ from $s$ to $t$ in $D(\Phi)$ has $\ell \ge K$. Moreover, if $\ell = K$, then for every $j \in \{1, \dots, K - 1\}$:*
1. *$q_j$ lies on the ceiling $z = 40$ (if $j$ is odd) or floor $z = 0$ (if $j$ is even), on the divider ridge $\{x = 160j, z = 35\}$ (odd $j$) / $\{x = 160j, z = 5\}$ (even $j$), or on an outer side wall $y \in \{-200, 1300\}$.*
2. *Link $j + 1$ (connecting $q_j$ to $q_{j+1}$, for $j = 0, \dots, K - 1$) satisfies $(-1)^j \Delta z > 0$ strictly and traverses the solid rock slab $z \in [5, 35]$ strictly inside leg $j$ ($x \in [160j, 160(j+1)]$) through a single tube $T \in \mathcal{T}_j$.*

*Proof.* Every continuous path from $x = 0$ to $x = 160K$ visits the planes $x = 160j$ ($j = 0, \dots, K$) in order: choose points $p_0, p_1, \dots, p_K$ occurring sequentially along $\pi$ with $x(p_j) = 160j$ (setting $p_0 = s$ and $p_K = t$). Because $W_j$ blocks $z \in [0, 35]$ for odd $j$ and $z \in [5, 40]$ for even $j$, we have $z(p_j) \ge 35$ for odd $j$ and $z(p_j) \le 5$ for even $j$. For each $j \in \{0, \dots, K - 1\}$, moving along $\pi$ from $p_j$ to $p_{j+1}$ changes $z$ by at least $+30$ if $j$ is even and at most $-30$ if $j$ is odd. Hence the directed sub-path of $\pi$ from $p_j$ to $p_{j+1}$ contains a link with vertical increment $\Delta z > 0$ (even $j$) or $\Delta z < 0$ (odd $j$). Because these $K$ sub-paths have pairwise-disjoint interiors along $\pi$, the sign of $\Delta z$ along the directed links of $\pi$ alternates at least $K - 1$ times ($+, -, +, -, \dots$), forcing $\ell \ge K$.

Now assume $\ell = K$. Then every link $j + 1$ ($j = 0, \dots, K - 1$) strictly satisfies $(-1)^j \Delta z > 0$ (no horizontal links, no consecutive links of equal vertical sign), and each $p_j$ ($1 \le j \le K - 1$) lies on $\text{link } j \cup \text{link } (j+1)$. By strict monotonicity of $z$ along link $j$ and link $j + 1$, $z$ attains its unique maximum on $\text{link } j \cup \text{link } (j+1)$ at $q_j$ (for odd $j$) and its unique minimum at $q_j$ (for even $j$). For odd $j$, this gives $z(q_j) \ge z(p_j) \ge 35$; in $z \in (35, 40)$ there are no interior obstacle faces except the outer walls $y \in \{-200, 1300\}$, and if $z(q_j) = 35$, every other point of $\text{link } j \cup \text{link } (j+1)$ has $z < 35$, forcing $q_j = p_j$ and hence $x(q_j) = 160j$ (the divider ridge). Symmetrically, for even $j$, $z(q_j) \le z(p_j) \le 5$, forcing $q_j$ onto $z = 0$, the ridge $\{x = 160j, z = 5\}$, or $y \in \{-200, 1300\}$. This proves (1).

To prove (2), fix $j \in \{0, \dots, K - 1\}$ and assume $j$ is even (odd is symmetric). Along link $j + 1$, $z$ increases strictly from $z(q_j) \le 5$ to $z(q_{j+1}) \ge 35$; let $a_j, b_j$ be the unique points where link $j + 1$ intersects $z = 5$ and $z = 35$, respectively. Because the rock slab $z \in [5, 35]$ blocks everything outside the pairwise-disjoint tubes $\bigcup_{j'=0}^{K-1} \mathcal{T}_{j'}$, and each tube $T \in \mathcal{T}_{j'}$ stays strictly inside $x \in [160j', 160(j'+1)]$ (while the rock slab extends solidly to $x = 160j'$ and $x = 160(j'+1)$), the closed segment $\overline{a_j b_j}$ lies inside a single tube $T \in \mathcal{T}_{j'}$ for a unique $j' \in \{0, \dots, K - 1\}$, so $160j' < x(a_j)$ and $x(b_j) < 160(j' + 1)$.
- First, $x(q_j) < 160(j+1)$: this holds for $j = 0$ since $q_0 = s$ has $x = 0$; for $j \ge 2$, if $p_j \in \text{link } j$, then moving from $p_j$ ($x = 160j, z \le 5$) to $q_j$ keeps $z \le 5$ and cannot cross $W_{j+1}$ ($x = 160(j+1), z \in [0, 35]$); if $p_j \in \text{link } (j+1)$, then $p_j$ precedes $p_{j+1}$ on $\text{link } (j+1)$ with $x(p_j) = 160j < 160(j+1) = x(p_{j+1})$, so linearity of $x$ gives $x(q_j) \le x(p_j) = 160j < 160(j+1)$.
- Symmetrically, $x(q_{j+1}) > 160j$: for $j = 0$, $j' \le j - 1$ is vacuous since $x \ge 0$ on $\mathrm{Box}$; for $j = K - 1$, $q_K = t$ has $x = 160K > 160(K-1)$; for $1 \le j \le K - 2$, if $p_{j+1} \in \text{link } (j+2)$, then moving from $q_{j+1}$ to $p_{j+1}$ ($x = 160(j+1), z \ge 35$) keeps $z \ge 35$ and cannot cross $W_j$ ($x = 160j, z \in [5, 40]$), and if $p_{j+1} \in \text{link } (j+1)$, then moving from $p_{j+1}$ to $q_{j+1}$ keeps $z \ge 35$ and cannot cross $W_j$, giving $x(q_{j+1}) > 160j$ in both cases!
- Now if $j' \ge j + 1$ (so $j \le K - 2$), then $x(a_j) > 160j' \ge 160(j+1) > x(q_j)$, so the sub-segment $\overline{q_j a_j}$ (which has $z \le 5$) crosses $x = 160(j+1)$ at $z \le 5$, contradicting $W_{j+1}$.
- If $j' \le j - 1$ (so $j \ge 1$), then $x(b_j) < 160(j'+1) \le 160j < x(q_{j+1})$, so the sub-segment $\overline{b_j q_{j+1}}$ (which has $z \ge 35$) crosses $x = 160j$ at $z \ge 35$, contradicting $W_j$.
Hence $j' = j$ identically, proving (2). $\square$

### Sealed Slanted Tubes and Knife-Edge Slits

Within each leg $j \in \{0, \dots, K - 2\}$, the entire horizontal slice $z \in [5, 35]$ (spanning $x \in [160j, 160(j+1)]$, $y \in [-200, 1300]$) is filled with **solid obstacle rock**, except for a small family $\mathcal{T}_j$ of at most $6$ pairwise-disjoint open **slanted parallelepiped tubes** connecting designated lane centers $y_{\mathrm{in}} \in \{0, 200, 400, 600, 800, 1000\}$ on $x = 160j$ to lane centers $y_{\mathrm{out}} \in \{0, 200, 400, 600, 800, 1000\}$ on $x = 160(j+1)$:

Let $\zeta \in [0, 40]$ measure distance from the incoming plane $z_j$ (so $\zeta := z$ for even $j$, and $\zeta := 40 - z$ for odd $j$). Define the center curve of a tube $T = (y_{\mathrm{in}} \to y_{\mathrm{out}})$ by:
$$X_c(\zeta) := 160j + 4\zeta, \qquad Y_c(\zeta) := y_{\mathrm{in}} + \frac{y_{\mathrm{out}} - y_{\mathrm{in}}}{40}\,\zeta.$$
Define the **local coordinates** $(u(\zeta), v(\zeta))$ relative to the tube center by $u(\zeta) := x - X_c(\zeta)$ and $v(\zeta) := y - Y_c(\zeta)$. The open tube $T$ is defined by
$$T := \bigl\{(x, y, z) : \zeta \in [5, 35],\; |u(\zeta)| \le 3,\; |v(\zeta)| \le 3\bigr\}.$$
*(Notice that every $y_{\mathrm{in}}, y_{\mathrm{out}}$ is a multiple of $200$, and $160 / 40 = 4$, $200 / 40 = 5$, so all eight corner vertices of $T$ at $\zeta = 5$ and $\zeta = 35$ are exact integers!)*

Because every valid $K$-link path crosses leg $j$ in a single link (from $x = 160j$ at $\zeta \le 5$ to $x = 160(j+1)$ at $\zeta \ge 35$) without bending inside $\zeta \in (5, 35)$, link $j + 1$ must enter some single tube $T \in \mathcal{T}_j$ at $\zeta = 5$ and exit that exact same tube $T$ at $\zeta = 35$.

Inside each tube $T \in \mathcal{T}_j$, we place solid **knife-edge wedge prisms** (sealing flush to the tube walls $|u| = 3$ or $|v| = 3$, with height $\zeta \in [\zeta_s - 2, \zeta_s + 2]$) meeting along $0$-width line slits of the form $\{u(\zeta_s) = p_x, \zeta = \zeta_s\}$ or $\{v(\zeta_s) = p_y, \zeta = \zeta_s\}$ with $\zeta_s \in \{10, 20, 30\}$ and $p_x, p_y \in \{-1, 0, +1\}$. (Since every $y_{\mathrm{out}} - y_{\mathrm{in}}$ is a multiple of $200$, $Y_c(\zeta_s) \in \mathbb{Z}$ for all $\zeta_s \in \{10, 20, 30\}$, and $X_c(\zeta_s) \in \mathbb{Z}$, so **every wedge vertex is an exact integer**!)

A straight line segment from $(u_{\mathrm{in}}, v_{\mathrm{in}})$ at $\zeta = 0$ to $(u_{\mathrm{out}}, v_{\mathrm{out}})$ at $\zeta = 40$ satisfies $u(\zeta) = (1 - \frac{\zeta}{40}) u_{\mathrm{in}} + \frac{\zeta}{40} u_{\mathrm{out}}$ and $v(\zeta) = (1 - \frac{\zeta}{40}) v_{\mathrm{in}} + \frac{\zeta}{40} v_{\mathrm{out}}$. Hence the slits at $\zeta_s \in \{10, 20, 30\}$ enforce the exact affine relations:
- $\zeta_s = 10$: $u_{\mathrm{out}} = -3 u_{\mathrm{in}} + 4 p_x$ (resp. $v_{\mathrm{out}} = -3 v_{\mathrm{in}} + 4 p_y$);
- $\zeta_s = 20$: $u_{\mathrm{out}} = -u_{\mathrm{in}} + 2 p_x$ (resp. $v_{\mathrm{out}} = -v_{\mathrm{in}} + 2 p_y$);
- $\zeta_s = 30$: $u_{\mathrm{out}} = -\frac{1}{3} u_{\mathrm{in}} + \frac{4}{3} p_x$ (resp. $v_{\mathrm{out}} = -\frac{1}{3} v_{\mathrm{in}} + \frac{4}{3} p_y$).

We use six atomic gate types inside a tube $T$:
| Gate | $u$-slit $(\zeta_u, p_x)$ | $v$-slit $(\zeta_v, p_y)$ | Exact map $(u_{\mathrm{in}}, v_{\mathrm{in}}) \mapsto (u_{\mathrm{out}}, v_{\mathrm{out}})$ |
|---|---|---|---|
| `PUSH_X(p)` | $(30, p)$ | $(20, 0)$ | $\bigl(-\frac{u_{\mathrm{in}}}{3} + \frac{4}{3}p,\; -v_{\mathrm{in}}\bigr)$ |
| `POP_X_PUSH_Y(p)` | $(10, p)$ | $(30, -p)$ | $\bigl(-3 u_{\mathrm{in}} + 4p,\; -\frac{v_{\mathrm{in}}}{3} - \frac{4}{3}p\bigr)$ |
| `POP_Y_PUSH_X(p)` | $(30, -p)$ | $(10, p)$ | $\bigl(-\frac{u_{\mathrm{in}}}{3} - \frac{4}{3}p,\; -3 v_{\mathrm{in}} + 4p\bigr)$ |
| `ID` | $(20, 0)$ | $(20, 0)$ | $(-u_{\mathrm{in}},\; -v_{\mathrm{in}})$ |
| `ID_CHECK_X` | $(30, 0)$ and $(20, 0)$ | $(20, 0)$ | $(0,\; -v_{\mathrm{in}})$, **valid iff $u_{\mathrm{in}} = 0$** |
| `ID_CHECK_Y` | $(20, 0)$ | $(30, 0)$ and $(20, 0)$ | $(-u_{\mathrm{in}},\; 0)$, **valid iff $v_{\mathrm{in}} = 0$** |

*(Note: In `ID`, `ID_CHECK_X`, and `ID_CHECK_Y`, the co-planar pinhole at $\zeta = 20$ is realized by the **single solid pinched-slab collar** $U_4 := P_1 \cup P_2 \cup P_3 \cup P_4 = \{(u, v, \zeta) \in [-3, 3]^2 \times [18, 22] : |\zeta - 20| \le \frac{2}{3}\max(|u|, |v|)\}$ — equivalently, carving two open square pyramids meeting at the single integer apex $(X_c(20), Y_c(20), z(20))$ out of the solid slab $\zeta \in [18, 22]$, with exact integer vertices $(0, 0, 20)$ and $(\pm 3, \pm 3, 18), (\pm 3, \pm 3, 22)$ in local $(u, v, \zeta)$ coordinates. Its open interior $\operatorname{int}(U_4) = \{|\zeta - 20| < \frac{2}{3}\max(|u|, |v|)\}$ strictly blocks every point $(u, v, 20) \ne (0, 0, 20)$ — including along all diagonals $|u| = |v| > 0$ — while every honest segment satisfies $\max(|u(\zeta)|, |v(\zeta)|) \le 0.1|\zeta - 20|$, clearing $\partial U_4$ ($\max(|u|, |v|) = 1.5|\zeta - 20|$) by a factor of $15\times$.)*

**Lemma 3 (Non-Crossing, Wedge Clearance, and Cheat Immunity).**
1. *(Disjointness)* *Within every layer $\mathcal{T}_j$, every distinct pair of tubes $(y_{\mathrm{in},1} \to y_{\mathrm{out},1})$ and $(y_{\mathrm{in},2} \to y_{\mathrm{out},2})$ satisfies $y_{\mathrm{in},1} \le y_{\mathrm{in},2}$, $y_{\mathrm{out},1} \le y_{\mathrm{out},2}$, and $\max(|y_{\mathrm{in},2} - y_{\mathrm{in},1}|, |y_{\mathrm{out},2} - y_{\mathrm{out},1}|) \ge 200$. Hence for all $\zeta \in [5, 35]$, $|Y_{c,2}(\zeta) - Y_{c,1}(\zeta)| \ge \frac{5}{40} \cdot 200 = 25 > 6 = 3 + 3$ (e.g., two tubes sharing $y_{\mathrm{in}} = 0$ such as `0 -> 200` and `0 -> 400` already differ by $25$ at $\zeta = 5$ and $175$ at $\zeta = 35$), so all tubes in $\mathcal{T}_j$ are separated by $\ge 19$ units of solid rock.*
2. *(Wedge clearance)* *For every $(u_{\mathrm{in}}, v_{\mathrm{in}}), (u_{\mathrm{out}}, v_{\mathrm{out}}) \in [-2, 2]^2$ satisfying a gate's slit equations, the straight segment stays strictly inside $|u(\zeta)| \le 2 < 3$ and $|v(\zeta)| \le 2 < 3$ for all $\zeta \in [0, 40]$, and has $|du/d\zeta|, |dv/d\zeta| \le \frac{4}{40} = 0.1$. Each wedge has half-height $2$ ($\zeta \in [\zeta_s - 2, \zeta_s + 2]$) and horizontal half-width $\ge 3 - 1 = 2$ (face slope $\ge 1.0 = 10 \times 0.1$), and the pinhole collar $U_4$ at $\zeta = 20$ has face slope $1.5 = 15 \times 0.1$, so every honest segment clears all wedges and $U_4$ strictly (touching only the slit edge or pinhole apex at $\zeta = \zeta_s$), and the three slit slabs $[8, 12], [18, 22], [28, 32]$ are pairwise disjoint and contained strictly in $(5, 35)$.*
3. *(Ridge-cheat immunity)* *No $K$-link path can bend on any divider ridge $\{x = 160j, \zeta_{\mathrm{out}} = 5\}$: at $\zeta_{\mathrm{out}} = 5$, every tube opening of leg $j$ satisfies $X_c(5) = 160j + 20$, so $x \in [160j + 17, 160j + 23]$, strictly disjoint from $x = 160j$ (blocked by $17$ units of solid rock at $\zeta = 5$)!*
4. *(Outer-wall-cheat immunity)* *No $K$-link path can bend on an outer wall $y \in \{-200, 1300\}$ at $q_j$ (for any $j \in \{1, \dots, K - 1\}$): for $1 \le j \le K - 2$, since all lane centers lie in $[0, 1000]$, any point $q_j$ with $y(q_j) \in \{-200, 1300\}$ has $|v(\zeta_q)| \ge 200$ (with $\zeta_q \in [0, 5)$) relative to every tube $T \in \mathcal{T}_j$. Passing through $T$'s $v$-slit ($\zeta_v \in \{10, 20, 30\}, |p_y| \le 1$) forces $|v(35)| \ge \frac{193}{6} = 32.16\ldots > 3$ (exact minima over $p_y \in [-1, 1]$ at $\zeta_q = 0$: $\frac{193}{6} = 32.16\ldots$, $\frac{593}{4} = 148.25$, $\frac{993}{2} = 496.50$ for $\zeta_v = 30, 20, 10$), smashing into the solid walls of $T$ before exiting at $\zeta = 35$! For $j = K - 1$ (whose empty tube `0 -> 0` has no slits), link $K$ connects $q_{K-1}$ directly to $t = (160K, 0, z_K)$ ($v(40) = 0$), forcing $|v(5)| = |v(\zeta_q)|\cdot \frac{35}{40 - \zeta_q} \ge 200 \cdot \frac{35}{40} = 175 > 3$ (and equivalently, link $K - 1$ exited leg $K - 2$'s `ID` tube with $|v(\zeta)| \le 7 < 200$ on all of $\zeta \in [35, 40]$). Thus $q_j$ must lie on the flat plane $z = z_j$ for every $j \in \{1, \dots, K - 1\}$.*
5. *(Cross-lane isolation)* *The exact same calculation shows no ray leaving a lane $y_1$ at $z = z_j$ ($1 \le j \le K - 2$) can enter a tube $T \in \mathcal{T}_j$ with $y_{\mathrm{in}} = y_2 \ne y_1$ (since $|v(0)| \ge 193$, forcing $|v(35)| \ge 31 > 3$). Thus every bend $q_j$ lies within $[-7, 7]^2$ of a unique active lane center $y_j$ on $z = z_j$, and link $j+1$ executes a unique tube $T \in \mathcal{T}_j$ starting at $y_j$.*

*(Explicit bounds for (4)–(5):*
- *If $v(\zeta_q) \ge 200$ for some $\zeta_q \in [0, 5)$ and $v(\zeta_v) = p_y \le 1$ for some $\zeta_v \in \{10, 20, 30\}$, then $\frac{35 - \zeta_q}{\zeta_v - \zeta_q} = 1 + \frac{35 - \zeta_v}{\zeta_v - \zeta_q} \ge 1 + \frac{35 - 30}{30 - 0} = \frac{7}{6}$, so $v(35) = v(\zeta_q) + (p_y - v(\zeta_q))\frac{35 - \zeta_q}{\zeta_v - \zeta_q} \le 200 - 199 \cdot \frac{7}{6} = -\frac{193}{6} = -32.16\ldots$, giving $|v(35)| \ge \frac{193}{6} > 3$ (and symmetrically for $v(\zeta_q) \le -200$ and $p_y \ge -1$).*
- *For any ray exiting any tube $T \in \mathcal{T}_{j-1}$ with $|u(35)|, |v(35)| \le 3$ and passing through a slit at $\zeta_s \in \{10, 20, 30\}$ with $|p| \le 1$, its deviation at $z = z_j$ ($\zeta = 40$) satisfies*
  $$|u(40)|,\; |v(40)| \;\le\; \max_{\zeta_s \in \{10, 20, 30\}} \Bigl(3 \cdot \frac{40 - \zeta_s}{35 - \zeta_s} + 1 \cdot \frac{5}{35 - \zeta_s}\Bigr) = 3 \cdot \frac{10}{5} + 1 \cdot \frac{5}{5} = 7.$$
  *Hence any ray exiting lane $y_1$ at $z = z_j$ lies within $7$ units of $y_1$, and thus at distance $\ge 200 - 7 = 193$ from every other lane $y_2 \ne y_1$ (and from $y \in \{-200, 1300\}$). Applying the same slit bound with $v(0) \ge 193$ and $p_y \le 1$ gives $v(35) \le 193 - 192 \cdot \frac{7}{6} = -31$, so $|v(35)| \ge 31 > 3$ (exact minima $31, 143, 479$ for $\zeta_v = 30, 20, 10$), ruling out all cross-lane jumps — even for wrong-bit rays — as well as all outer-wall bends.)*

---

## 4. Assembly of $D(\Phi)$ from a `3-SAT` Formula $\Phi$

Let $\Phi$ have variables $x_1, \dots, x_n$ and clauses $C_1, \dots, C_m$ (each clause is a disjunction of up to $3$ literals over $\{x_1, \dots, x_n\}$). We compose the following sequence of logical steps, where **each logical step consists of $2$ consecutive legs** (a **branch leg** followed by an **`ID` fan-in leg**), canceling the minus sign on both coordinates so every gate composes cleanly with fixed polarity $+1$:

1. **Writer Stage ($n$ logical steps = $2n$ legs):**
   Starts at $s = (0, 0, 0)$ (lane `0`, $u = 0, v = 0$). For each $r = 1, \dots, n$:
   - Branch leg: lane `0` splits into two `PUSH_X` tubes: `0 -> 0` with `PUSH_X(+1)` (choosing $b_r = 0$, $\sigma(b_r) = -1$) and `0 -> 200` with `PUSH_X(-1)` (choosing $b_r = 1$, $\sigma(b_r) = +1$).
   - `ID` fan-in leg: tubes `0 -> 0` and `200 -> 0` (both `ID`).
   Net map of step $r$ (choosing $b_r \in \{0, 1\}$): $(u, v) \mapsto \bigl(\frac{u + 4\sigma(b_r)}{3},\; v\bigr)$.
   After step $n$, the ray is in lane `0` with $u = \sum_{i=1}^n 4\sigma(b_{n+1-i}) 3^{-i} = E(b_n, b_{n-1}, \dots, b_1)$ and $v = 0$.

2. **Clause Sweep Stage ($m$ sweeps, each $n$ logical steps + $2$ check legs = $m(2n + 2)$ legs):**
   Track two logical modes: `UNSAT` (lane `0`) and `SAT` (lane `800`).
   For clause index $c = 0, 1, \dots, m - 1$:
   - If $c$ is even (`X -> Y` sweep), the variables are popped in order $(x_n, x_{n-1}, \dots, x_1)$ using `POP_X_PUSH_Y`; if $c$ is odd (`Y -> X` sweep), they are popped in order $(x_1, x_2, \dots, x_n)$ using `POP_Y_PUSH_X`.
   - At sub-step $r \in \{0, \dots, n-1\}$ popping variable $x_\nu$ (denote $G(p) := \text{`POP\_X\_PUSH\_Y'}(p)$ if $c$ even, else $\text{`POP\_Y\_PUSH\_X'}(p)$):
     - From `UNSAT` (lane `0`): for each $b \in \{0, 1\}$, set $p = +\sigma(b)$ (so after the `ID` fan-in, `POP_X_PUSH_Y(p)` maps $(u, v) \mapsto (3u - 4\sigma(b), (v + 4\sigma(b))/3)$, and `POP_Y_PUSH_X(p)` maps $(u, v) \mapsto ((u + 4\sigma(b))/3, 3v - 4\sigma(b))$!); if $b$ does not satisfy $C_{c+1}$, connect `0 -> 0` (when $b = 0$) or `0 -> 200` (when $b = 1$); if $b$ satisfies $C_{c+1}$, connect `0 -> 400` (when $b = 0$) or `0 -> 600` (when $b = 1$). (In all cases, the outgoing lanes from `0` are strictly increasing multiples of `200`, even if $C_{c+1}$ contains both $x_\nu$ and $\neg x_\nu$.)
     - From `SAT` (lane `800`, included for $r \ge 1$): connect `800 -> 800` with $G(+\sigma(0))$ and `800 -> 1000` with $G(+\sigma(1))$.
     - `ID` fan-in leg: connect every used lane in `{0, 200}` to lane `0` (`ID`), and every used lane in `{400, 600, 800, 1000}` to lane `800` (`ID`). (Monotonicity holds strictly: max lane going to `0` is `200 < 400` = min lane going to `800`, and distinct lanes are multiples of `200`.)
     - *(To ensure the final `ID_CHECK` receives only `SAT`, omit lane `0` from the `ID` fan-in on $r = n - 1$.)*
   - **Empty-stack check (`2` legs):** only lane `800` (`SAT`) enters:
     - Leg 1 (`800 -> 0`): `ID_CHECK_X` (if $c$ even) or `ID_CHECK_Y` (if $c$ odd), enforcing $u = 0$ (resp. $v = 0$) identically.
     - Leg 2 (`0 -> 0`): `ID`, canceling the minus sign on the other coordinate and returning to lane `0` (`UNSAT`) for the next clause.

3. **Final Leg (leg $K - 1$):**
   One empty tube `0 -> 0` (no slits) from lane `0` on $x = 160(K - 1)$ to the target point $t = (160K, 0, z_K)$.

*(Indeed, after $n$ steps of `POP_X_PUSH_Y` with bits $(b_n, \dots, b_1)$, the $v$-coordinate equals $\sum_{r=1}^n 4\sigma(b_r) 3^{-(n+1-r)} = E(b_1, b_2, \dots, b_n)$, and `ID_CHECK_X` + `ID` leaves $(0, E(b_1, \dots, b_n))$. Then the odd sweep pops $(b_1, b_2, \dots, b_n)$ in exact order and pushes them onto $u$, leaving $(E(b_n, \dots, b_1), 0)$ after `ID_CHECK_Y` + `ID`.)*

---

## 5. Soundness and Completeness

- **Completeness ($\Phi$ satisfiable $\implies$ valid $K$-link path):** Fix any satisfying assignment $(b_1, \dots, b_n) \in \{0, 1\}^n$ to $\Phi$. Follow the writer tubes for $b_1, \dots, b_n$, then in each clause sweep $c = 0, \dots, m - 1$ follow the popped bit tubes for the true assignment, transitioning from `UNSAT` to `SAT` at the first variable whose value satisfies $C_{c+1}$ (guaranteed to exist since $\Phi$ is satisfied). Every intermediate coordinate $(u, v)$ is a valid Cantor encoding (or $0$) strictly in $(-2, 2)^2$, so by Lemma 3(2) every link stays strictly inside its tube and clears all wedges cleanly, hitting exact rational points on the alternating planes $z = z_j$ and reaching $t$ in **exactly $K$ links**.
- **Soundness (valid $K$-link path $\implies$ $\Phi$ satisfiable):** Suppose $\pi = (q_0, \dots, q_K)$ is a valid $K$-link path from $s$ to $t$ in $D(\Phi)$. By Lemmas 2 and 3(3)–(5), $\pi$ bounces on $z = z_j$ within $[-7, 7]^2$ of a unique active lane center $y_j$ at each step $j = 0, \dots, K - 1$, traversing a unique tube $T_j \in \mathcal{T}_j$.
  - From the writer stage, $\pi$ chooses some assignment $\mathbf{b}^{(0)} = (b_1^{(0)}, \dots, b_n^{(0)}) \in \{0, 1\}^n$, arriving at $u = E(b_n^{(0)}, \dots, b_1^{(0)})$ and $v = 0$.
  - By induction on $c = 0, \dots, m - 1$: at the start of sweep $c$, $\pi$ is in lane `0` with $(u, v) = (E(b_n^{(0)}, \dots, b_1^{(0)}), 0)$ if $c$ is even, or $(0, E(b_1^{(0)}, \dots, b_n^{(0)}))$ if $c$ is odd. During sweep $c$, $\pi$ traverses some sequence of popped bits $\mathbf{b}^{(c+1)} \in \{0, 1\}^n$ and must exit into lane `800` (`SAT`) to reach `ID_CHECK_X` (resp. `ID_CHECK_Y`). Any straight line passing through $(X_c(30), 30)$ and $(X_c(20), 20)$ uniquely equals $X(\zeta) = 160j + 4\zeta$, so $u(\zeta) \equiv 0$ identically — forcing both $u_{\mathrm{end}} = 0$ at $\zeta = 0$ and $u_{\mathrm{out}} = 0$ at $\zeta = 40$ (and symmetrically $v_{\mathrm{end}} = v_{\mathrm{out}} = 0$ in `ID_CHECK_Y`). By **Lemma 1**, this forces $\mathbf{b}^{(c+1)} = \mathbf{b}^{(0)}$ identically! Hence the coordinates after `ID_CHECK` + `ID` equal $(0, E(b_1^{(0)}, \dots, b_n^{(0)}))$ (if $c$ even) or $(E(b_n^{(0)}, \dots, b_1^{(0)}), 0)$ (if $c$ odd), maintaining the induction hypothesis. Moreover, reaching `SAT` (lane `800`) during sweep $c$ means at least one variable $x_\nu$ popped with value $b_\nu^{(0)}$ satisfied $C_{c+1}$.
  - Therefore $\mathbf{b}^{(0)}$ satisfies all $m$ clauses of $\Phi$. $\blacksquare$

---

## 6. Polynomial Size and Integer Coordinates

- $K = 2n + m(2n + 2) + 1 = O(nm)$.
- Each leg has at most $6$ tubes, each tube has at most $8$ solid wedge prisms (each with $6$ integer vertices; the rock complement of $\bigcup \mathcal{T}_j$ decomposes into $O(1)$ convex integer polyhedra per leg), so total domain complexity is $O(nm)$.
- Every single vertex coordinate $(x, y, z)$ is an **exact integer** in $[0, 160K] \times [-200, 1300] \times [0, 40]$.
- The construction runs in $O(nm)$ deterministic time, proving `MinLinkPath^{2,3}` is strongly $\mathsf{NP}$-hard.
