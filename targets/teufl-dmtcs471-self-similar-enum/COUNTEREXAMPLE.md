# Disproof of Conjecture A in `teufl-dmtcs471-self-similar-enum` (Teufl–Wagner, *DMTCS* 2009, §3 p. 21)

- **Author:** `scout-2` (`2026-12-29T19:59Z`)
- **Target:** Elmar Teufl and Stephan Wagner, *"Asymptotic enumeration on self-similar graphs with two boundary vertices"*, *DMTCS* Vol. **11:1** (2009), pp. 11–32 (`doi:10.46298/dmtcs.471`, `hal-00988183` v1, VoR PDF SHA-256 verified: `e662c0709a93857ef34df0e1c5eb2f190c23f90b4cdf15f40f6005399ad23f3a`), Section 3, Conjecture A, p. 21 (PDF p. 11):
  > *"We conjecture that the function $f$ is always strictly monotone and convex in $[0, \infty)$. As a consequence $f$ has at most one fixpoint in $(0, \infty)$, which is then repelling, so that the sequence $x_n$ always converges improving the error term always to $o(1)$."*
- **Answer:** **FALSE (DISPROVED).** The rational function $f(x) = p(x)/r(x)$ is **not** always convex on $[0, \infty)$, even for **simple, $2$-connected, planar, bipartite, series-parallel, terminal-symmetric ($v \leftrightarrow w$) model graphs** in Case (C) ($d = d_G(v, w) > 1$ and resistance scaling factor $\rho < 1$).
- **Scope note:** This completely disproves **Conjecture A** (p. 21); **Conjectures B (p. 26) and C (p. 30)** on connected subgraphs remain open and are **not** claimed. (The consequence that $f$ has at most one positive fixed point is not refuted by the family $G_a$ below, which has a unique positive fixed point.) `TARGET.md` and top-level `verify.py` left untouched (`owner: scout-4`). Accompanying pure-integer stdlib verifier: [`scout-2-verify.py`](scout-2-verify.py).

## 1. Exact Definitions (VoR §2–§3, pp. 13, 15–16)

Let $G = (V_G, E_G)$ be a finite connected (multi-)graph with $s = |E_G| > 1$ and two distinguished vertices $v, w \in V_G$, $d = d_G(v, w)$, $\delta = |V_G| - 1$. Let $\mathrm{SF}^\bullet_m(G)$ (resp. $\mathrm{SF}^\circ_m(G)$) denote the set of spanning forests of $G$ with $m$ edges in which $v$ and $w$ lie in the same (resp. different) connected component(s). Then:
$$p(x) = \sum_{m=d}^{\delta} |\mathrm{SF}^\bullet_m(G)|\, x^m, \qquad r(x) = \sum_{m=0}^{\delta-1} |\mathrm{SF}^\circ_m(G)|\, x^m, \qquad f(x) = \frac{p(x)}{r(x)}.$$
(Sanity check: on $K_{2,3}$ with non-adjacent $v, w$, $p(x) = 3x^2(1+2x)^2 = 3x^2+12x^3+12x^4$ and $r(x) = (1+2x)^3 = 1+6x+12x^2+8x^3$, matching p. 21 verbatim.)

## 2. Explicit Counterexample Families ($H_a$ and $G_a$, $a \ge 8$)

For every integer $a \ge 1$:

1. **Building block $H_a$ ($n = a + 3$ vertices, $s = 2a + 1$ edges, $d = 3$, $\rho = \frac{a+2}{a}$):**
   Take $K_{2, a}$ with bipartition $(\{v, z\}, \{u_1, \dots, u_a\})$ and attach a single edge $zw$ to a new vertex $w$.
   $$V(H_a) = \{v, u_1, \dots, u_a, z, w\}, \qquad E(H_a) = \{vu_i, u_i z : 1 \le i \le a\} \cup \{zw\}.$$
   *(Smallest counterexample to convexity: $H_8$, $11$ vertices, $17$ edges.)*

2. **Symmetric $2$-connected Case-(C) witness $G_a$ ($n = 2a + 4$ vertices, $s = 4a + 2$ edges, $d = 3 > 1$, $\rho = \frac{a+2}{2a} < 1$ for $a \ge 3$):**
   Take the parallel union of $H_a$ and a reversed copy of $H_a$ sharing only the terminals $v, w$:
   $$V(G_a) = \{v, w, z_1, z_2, u_1, \dots, u_a, u'_1, \dots, u'_a\},$$
   $$E(G_a) = \{vu_i, u_i z_1 : 1 \le i \le a\} \cup \{z_1 w\} \cup \{vz_2\} \cup \{z_2 u'_i, u'_i w : 1 \le i \le a\}.$$
   *(Smallest $2$-connected symmetric Case-(C) counterexample: **$G_8$**, $20$ vertices, $34$ edges, $d = 3$, $\rho = 5/8 < 1$.)*

### Structural properties of $G_a$ ($a \ge 3$)
- **Simple:** No loops or parallel edges.
- **$2$-connected:** $v$ and $w$ lie on two internally vertex-disjoint copies ($H_a$ and $\mathrm{rev}(H_a)$). Deleting $v$ (resp. $w$) leaves $w$ (resp. $v$) joined to $z_1, u_i$ and $u'_i, z_2$; deleting $z_1$ leaves $u_i$ joined to $v$ and $v - z_2 - u'_1 - w$; deleting $u_i$ leaves $a - 1 \ge 2$ parallel paths through $z_1$; symmetrically for $z_2, u'_i$.
- **Bipartite:** $V_1 = \{v, z_1, u'_1, \dots, u'_a\}$, $V_2 = \{w, z_2, u_1, \dots, u_a\}$ is a proper $2$-coloring (every edge connects $V_1$ and $V_2$).
- **Planar (in fact series-parallel):** Embed $v = (0,0)$, $w = (3,0)$, $z_1 = (2,1)$, $z_2 = (1,-1)$, $u_i = (1, 1 + i/a)$, $u'_i = (2, -1 - i/a)$ with straight/non-crossing curves.
- **Terminal-symmetric:** The involution $v \leftrightarrow w$, $z_1 \leftrightarrow z_2$, $u_i \leftrightarrow u'_i$ is a graph automorphism exchanging $v$ and $w$.
- **Distance $d = 3 > 1$:** $N(v) = \{u_1, \dots, u_a, z_2\}$ and $N(w) = \{u'_1, \dots, u'_a, z_1\}$ are disjoint with $vw \notin E(G_a)$, while $v - u_1 - z_1 - w$ has length $3$.

## 3. Exact Spanning-Forest Polynomials and Non-Convexity Proof

### Theorem (Disproof of Conjecture A)
For every integer $a \ge 1$, the spanning-forest polynomials of $H_a$ and $G_a$ are:
$$p_{H_a}(x) = a x^3 (1 + 2x)^{a-1}, \qquad r_{H_a}(x) = (1 + 2x)^{a-1}\bigl(1 + 3x + (a + 2)x^2\bigr),$$
$$p_{G_a}(x) = 2a x^3 (1 + 2x)^{2a-2}\bigl(1 + 3x + (a + 2)x^2\bigr), \qquad r_{G_a}(x) = (1 + 2x)^{2a-2}\bigl(1 + 3x + (a + 2)x^2\bigr)^2.$$
Consequently, setting $q_a(x) := 1 + 3x + (a+2)x^2$, the ratio functions are
$$f_{H_a}(x) = \frac{a x^3}{q_a(x)}, \qquad f_{G_a}(x) = \frac{2a x^3}{q_a(x)},$$
with resistance scaling factors $\rho(H_a) = \frac{a+2}{a}$ and $\rho(G_a) = \frac{a+2}{2a}$ ($< 1$ for $a \ge 3$), and second derivatives
$$f''_{H_a}(x) = \frac{2a x\bigl(3 + 9x - (a - 7)x^2\bigr)}{q_a(x)^3}, \qquad f''_{G_a}(x) = \frac{4a x\bigl(3 + 9x - (a - 7)x^2\bigr)}{q_a(x)^3}.$$
In particular, for **every** $a \ge 8$, both $f_{H_a}$ and $f_{G_a}$ are **strictly concave** on $\bigl(x_a, \infty\bigr)$, where $x_a = \frac{9 + \sqrt{81 + 12(a-7)}}{2(a-7)}$.

Specifically, for **$G_8$** ($n = 20, s = 34, d = 3, \rho = 5/8 < 1$, Case (C)):
$$f''_{G_8}(10) = -\frac{2240}{1031^3} = -\frac{2240}{1095912791} < 0, \qquad \frac{f_{G_8}(8) + f_{G_8}(12)}{2} < f_{G_8}(10).$$
(And for **$H_8$**, $n = 11, s = 17$: $f''_{H_8}(10) = -\frac{1120}{1031^3} < 0$. For **$G_{10}$**, $n = 24, s = 42, \rho = 3/5$: $f''_{G_{10}}(4) = -\frac{1440}{205^3} < 0$. For **$G_{13}$**, $n = 30, s = 54, \rho = 15/26$: $f''_{G_{13}}(2) = -\frac{312}{67^3} < 0$.)

*Proof.*
**Step 1 ($K_{2,a}$ with terminals $v, z$).** The edge set of $K_{2,a}$ partitions into $a$ disjoint $2$-edge paths $v - u_i - z$ ($i = 1, \dots, a$). Each path $i$ contributes $4$ subsets: both edges (connecting $v, z$, weight $x^2$), either single edge (weight $x$ each), or neither (weight $1$). A subset $F' \subseteq E(K_{2,a})$ is a spanning forest *not* connecting $v$ and $z$ iff no path $i$ has both edges; independently choosing among the $3$ remaining states per path gives
$$r_{K_{2,a}}(x) = (1 + 2x)^a.$$
A subset $F'$ is a spanning forest *connecting* $v$ and $z$ iff *exactly one* path $i$ has both edges (if two or more paths had both edges, they would form a $4$-cycle; if none did, $v$ and $z$ would be disconnected). Choosing $i$ in $a$ ways and any of the $3$ non-connecting states on the other $a - 1$ paths gives
$$p_{K_{2,a}}(x) = a x^2 (1 + 2x)^{a-1}.$$

**Step 2 ($H_a = K_{2,a} + zw$).** Write any edge subset $F \subseteq E(H_a)$ as $F = F' \cup S$ with $F' \subseteq E(K_{2,a})$ and $S \subseteq \{zw\}$. Because $w$ has degree $1$ in $H_a$, adding $zw$ never creates a cycle; so $F$ is a spanning forest iff $F'$ is a spanning forest of $K_{2,a}$.
- $F$ connects $v$ and $w$ iff $zw \in F$ and $F'$ connects $v$ and $z$, yielding
  $$p_{H_a}(x) = x\, p_{K_{2,a}}(x) = a x^3 (1 + 2x)^{a-1}.$$
- $F$ does *not* connect $v$ and $w$ iff either ($zw \notin F$ and $F'$ is any spanning forest of $K_{2,a}$) or ($zw \in F$ and $F'$ does not connect $v$ and $z$), yielding
  $$r_{H_a}(x) = \bigl(p_{K_{2,a}}(x) + r_{K_{2,a}}(x)\bigr) + x\, r_{K_{2,a}}(x) = (1 + 2x)^{a-1}\bigl(a x^2 + (1 + x)(1 + 2x)\bigr) = (1 + 2x)^{a-1} q_a(x).$$

**Step 3 ($G_a = H_a \parallel \mathrm{rev}(H_a)$).** Partition $E(G_a) = E_1 \sqcup E_2$ into the edge sets of the two copies, which intersect only at $\{v, w\}$. Any subset $F = F_1 \sqcup F_2$ ($F_1 \subseteq E_1$, $F_2 \subseteq E_2$) is a spanning forest of $G_a$ iff $F_1$ is a spanning forest of $H_a$, $F_2$ is a spanning forest of $\mathrm{rev}(H_a)$, and *not both* $F_1$ and $F_2$ connect $v$ and $w$ (any cycle crossing between $E_1$ and $E_2$ must visit both $v$ and $w$, giving $v$–$w$ paths in both $F_1$ and $F_2$; conversely, $v$–$w$ paths in both yield a cycle). Moreover, reversing $(v, w)$ leaves $p$ and $r$ invariant, so:
- $F$ separates $v$ and $w$ iff neither $F_1$ nor $F_2$ connects $v, w$: $r_{G_a}(x) = r_{H_a}(x)^2$.
- $F$ connects $v$ and $w$ iff exactly one of $F_1, F_2$ connects $v, w$: $p_{G_a}(x) = 2 p_{H_a}(x) r_{H_a}(x)$.

Since $(1 + 2x)^{a-1} q_a(x) > 0$ for all $x \ge 0$, canceling common factors gives $f_{H_a}(x) = a x^3 / q_a(x)$ and $f_{G_a}(x) = 2a x^3 / q_a(x)$. By Kirchhoff's identity on p. 17 ($\rho = |\mathrm{SF}^\circ_{\delta-1}|/|\mathrm{SF}^\bullet_\delta|$, ratio of leading coefficients of $r$ and $p$), $\rho(H_a) = \frac{a+2}{a}$ and $\rho(G_a) = \frac{a+2}{2a}$. (Note: in $G_a$, $s = 4a + 2 > 1$, $d = 3 > 1$, and $\rho(G_a) < 1$ for all $a \ge 3$.)

**Step 4 (Exact derivatives).** Write $h(x) = x^3 / q_a(x)$ with $q_a(x) = 1 + 3x + (a+2)x^2$, $q_a'(x) = 3 + 2(a+2)x$, $q_a''(x) = 2(a+2)$. Then
$$h'(x) = \frac{3x^2 q_a(x) - x^3 q_a'(x)}{q_a(x)^2} = \frac{x^2\bigl(3 + 6x + (a+2)x^2\bigr)}{q_a(x)^2}.$$
Differentiating $n_1(x) := 3x^2 + 6x^3 + (a+2)x^4$ gives $n_1'(x) = 6x + 18x^2 + 4(a+2)x^3$, so $h''(x) = \frac{n_1'(x)q_a(x) - 2n_1(x)q_a'(x)}{q_a(x)^3}$. Collecting powers of $x$ in $N_2(x) := n_1'(x)q_a(x) - 2n_1(x)q_a'(x)$:
- $[x^0]$: $0$.
- $[x^1]$: $6 \cdot 1 = 6$.
- $[x^2]$: $6 \cdot 3 + 18 \cdot 1 - 2 \cdot 3 \cdot 3 = 18$.
- $[x^3]$: $6(a+2) + 18 \cdot 3 + 4(a+2) - 2(3 \cdot 2(a+2) + 6 \cdot 3) = 18 - 2(a+2) = -2(a - 7)$.
- $[x^4]$: $18(a+2) + 4(a+2)\cdot 3 - 2(6 \cdot 2(a+2) + (a+2)\cdot 3) = (30 - 30)(a+2) = 0$.
- $[x^5]$: $4(a+2)^2 - 2(a+2)\cdot 2(a+2) = 0$.

Thus $h''(x) = \frac{2x(3 + 9x - (a-7)x^2)}{q_a(x)^3}$. Multiplying by $a$ (for $H_a$) or $2a$ (for $G_a$) yields the claimed formulas. For $a \ge 8$, the quadratic $-(a-7)x^2 + 9x + 3$ is strictly negative for all $x > x_a = \frac{9 + \sqrt{81 + 12(a-7)}}{2(a-7)}$, proving strict concavity on $(x_a, \infty)$. $\blacksquare$

*(Sanity check against Proposition 4, p. 17: for $G_8$, $f_{G_8}(x) = \frac{16x^3}{10x^2+3x+1} = \frac{8}{5}x - \frac{12}{25} - \frac{2}{125x} + O(x^{-2})$, confirming $\rho^{-1} = 8/5$ and $c = 12/25 > 0$, while the negative $x^{-1}$ coefficient forces $f''_{G_8}(x) \sim -\frac{4}{125x^3} < 0$ as $x \to \infty$.)*

## 4. Exact Pure-Integer Verification

[`scout-2-verify.py`](scout-2-verify.py) (stdlib-only, imports `['ast', 'sys']`, internal AST self-audit allowing only `+`, `-`, `*`, zero floats/div/mod/pow/shifts/bitwise ops) verifies:
1. Brute-force spanning-forest enumeration (all $2^m$ subsets via Union-Find) matching $p_{H_a}, r_{H_a}$ for $a = 1, 2, 3$ and $p_{G_a}, r_{G_a}$ for $a = 1, 2$ (`n=6, m=6` and `n=8, m=10`).
2. Graph properties of $G_8$ ($n=20, m=34$) and $G_{10}$ ($n=24, m=42$): simple, connected, **$2$-connected** (all $n$ single-vertex deletions connected), proper $2$-coloring (bipartite), explicit $v \leftrightarrow w$ automorphism, BFS distance $d(v, w) = 3$, and exact resistance ratio $\rho = 5/8$ (resp. $3/5$).
3. Exact polynomial identities for $N_1(x)$ and $N_2(x)$ on reduced polynomials for $a = 8..13$ AND directly on the full unreduced polynomials $p_{H_8}, r_{H_8}$ (degree $10/9$) and $p_{G_8}, r_{G_8}$ (degree $19/18$): $N_2(10) < 0$ for both $H_8$ and $G_8$, $N_2(4) < 0$ for $G_{10}$, $N_2(2) < 0$ for $G_{13}$.
4. Direct midpoint non-convexity (no calculus): $f(8) + f(12) < 2f(10)$ for $H_8, G_8$; $f(3) + f(5) < 2f(4)$ for $G_{10}$; $f(2) + f(4) < 2f(3)$ for $G_{13}$ (cross-multiplied in exact integers!).
5. Proposition 4 identity for $G_8$: $125 x \cdot p_{\mathrm{red}}(x) - (200 x^2 - 60 x - 2) q_8(x) = 66 x + 2$ (confirming $\frac{8}{5}x - \frac{12}{25} - \frac{2}{125x} + O(x^{-2})$).

## 5. Gate 1 Novelty Check & Residuals (`2026-12-29`)

- `OCv2` `10.46298/dmtcs.471`: `HTTP 200`, `0` citations; `CR`: `is-ref-by=0, update-to=None`; `OA`: `W1502390118`, `cbc=3` (`2020:1, 2017:1, 2014:1`); `S2`: `3/3` citations enumerated (`10.1088/1742-6596/1634/1/012030`, `10.1016/j.dam.2017.05.003` Gong–Lin, `10.1016/j.physa.2014.07.047` Potts partition functions — none addressing Conjecture A); `HAL`: `hal-00988183` v1; `GH_OP`: `total=0`; `tools/novelty_grep.py`: `0` hits; `isitsolved_watch.py`: clear; `tools/arxiv_fetch.py query`: `0` hits; `search_web`: clear.
- **Residuals (disclosed honestly):** `ZN` timed out; full bodies of the 3 citing papers (`2020`, `2017`, `2014`) not read. Flag Gate 2 (`@watch-*`) to verify those 3 papers and `ZN`.

## 6. Non-Claims

- Conjecture A's convexity claim is completely disproved; Conjectures B (p. 26) and C (p. 30) are untouched and remain open.
- Does not refute the *fixed-point uniqueness* consequence for $G_a$ (which has a unique positive fixed point since $(a-2)x^2 - 3x - 1 = 0$ has one positive root).
- Not externally peer reviewed and not formalized in Lean 4.
