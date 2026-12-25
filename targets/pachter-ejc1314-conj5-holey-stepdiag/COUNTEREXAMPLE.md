# Counterexample to Pachter (1997), Conjecture 5 (Squareness Clause)

## 1. Coordinates and Interpretation of Step-Diagonal Removal

Index the cells of the $2n \times 2n$ square grid by $(r, c) \in \{0, 1, \dots, 2n-1\}^2$, with row $r$ increasing upward from the bottom edge and column $c$ increasing rightward from the left edge.

- The **holey square** $H(n, m)$ ($0 \le m < n$) removes the central $2m \times 2m$ block
  $$\{n - m, \dots, n + m - 1\} \times \{n - m, \dots, n + m - 1\}.$$
- In Figure 3 of Pachter (1997, p. 8), for $n = 4$ ($8 \times 8$ grid), the $4$ black horizontal dominoes occupy the first four positions of the general step-diagonal
  $$d_t = \{(t, t),\, (t, t+1)\}, \qquad t = 0, 1, \dots, n - 1.$$
  Notice that for $H(n, m)$, the dominoes $d_0, d_1, \dots, d_{n-m-1}$ run stepwise from the lower-left corner $(0,0)$ right up to the lower-left corner $(n-m, n-m)$ of the central hole, and deleting all $n - m$ of them forces a unique domino tiling ($\#G = 1$).
- **Why "removal of $k$ edges" means deleting $k$ dominoes (endpoint-pair deletion):** Each domino corresponds to an edge of the grid (matching edge) whose inclusion in a tiling deletes its two endpoint squares. This matches Figure 3 (*"place $n$ dominoes so as to ensure the remaining figure has only one tiling"*), leaves $\#G = 1$ when all $n$ dominoes are removed, and reproduces Conjectures 2 and 3 on $2n \times 2n$ for $n = 2, 3, 4, 5$ (see Table 1). By contrast, deleting only the primal grid edges (without their endpoint squares) on the $4 \times 4$ grid leaves $13$ tilings when both edges are removed (which is not a perfect square, contradicting Conjecture 2).

## 2. Primary Counterexample: $H(4, 1)$, $k = 2$

Take $n = 4$, $m = 1$: the $8 \times 8$ square grid with central $2 \times 2$ hole $\{3, 4\} \times \{3, 4\}$ removed ($60$ remaining cells, $n - m = 3$).

Remove the first $k = 2$ consecutive step-diagonal dominoes from the lower-left corner:
$$d_0 = \{(0,0), (0,1)\}, \qquad d_1 = \{(1,1), (1,2)\}.$$

The resulting $56$-cell polyomino $G$ is:

```
r=7:  . . . . . . . .
r=6:  . . . . . . . .
r=5:  . . . . . . . .
r=4:  . . . # # . . .
r=3:  . . . # # . . .
r=2:  . . . . . . . .
r=1:  . X X . . . . .
r=0:  X X . . . . . .
      0 1 2 3 4 5 6 7
```

(`.` = active cell, `#` = central $2 \times 2$ hole, `X` = deleted step-diagonal dominoes $d_0, d_1$.)

Its exact number of domino tilings is
$$\#G = 53{,}858 = 2^1 \cdot 26{,}929.$$

Since
$$164^2 = 26{,}896 < 26{,}929 < 27{,}225 = 165^2,$$
the odd part $2r + 1 = 26{,}929$ is **not** a perfect square. This refutes the consecutive-removal squareness clause of Conjecture 2 as extended to all holey squares by Conjecture 5.

By $D_4$ symmetry of $H(4, 1)$, starting the step-diagonal vertically along $\{(0,0),(1,0)\}, \{(1,1),(2,1)\}$ (or from any other outer corner) produces an isomorphic region with the exact same count $53{,}858$.

Even if one instead orders the $3$ step-diagonal dominoes inward from the hole corner ($d_2$ first, then $d_1$), the squareness clause still fails immediately:
- Removing $d_2 = \{(2,2),(2,3)\}$ gives $353{,}604 = 2^2 \cdot 88{,}401$, with $297^2 = 88{,}209 < 88{,}401 < 88{,}804 = 298^2$.
- Removing $d_2$ and $d_1$ gives $60{,}282 = 2^1 \cdot 30{,}141$, with $173^2 = 29{,}929 < 30{,}141 < 30{,}276 = 174^2$.

## 3. Verification Tables

### Table 1: Positive controls for unpunctured squares $H(n, 0)$ ($2n \times 2n$)

| $(n, m)$ | $k=0$ | $k=1$ | $k=2$ | $k=3$ | $k=4$ | $k=5$ |
|---|---|---|---|---|---|---|
| $(2, 0)$ | $2^2 \cdot 3^2$ | $2^1 \cdot 3^2$ | $2^0 \cdot 1^2$ | — | — | — |
| $(3, 0)$ | $2^3 \cdot 29^2$ | $2^2 \cdot 29^2$ | $2^1 \cdot 11^2$ | $2^0 \cdot 1^2$ | — | — |
| $(4, 0)$ | $2^4 \cdot 901^2$ | $2^3 \cdot 901^2$ | $2^2 \cdot 351^2$ | $2^1 \cdot 45^2$ | $2^0 \cdot 1^2$ | — |
| $(5, 0)$ | $2^5 \cdot 89893^2$ | $2^4 \cdot 89893^2$ | $2^3 \cdot 35307^2$ | $2^2 \cdot 5009^2$ | $2^1 \cdot 197^2$ | $2^0 \cdot 1^2$ |

### Table 2: Holey squares $H(n, m)$ with $k$ consecutive dominoes $d_0, \dots, d_{k-1}$ removed

| $(n, m)$ | $n - m$ | $k$ | $\#G$ | Factorization $2^{n-m-k}(2r+1)$ | Odd part square? |
|---|---|---:|---:|---|---|
| $(3, 1)$ | $2$ | $0$ | $1{,}444$ | $2^2 \cdot 361$ | Yes ($19^2$) |
| $(3, 1)$ | $2$ | $1$ | $722$ | $2^1 \cdot 361$ | Yes ($19^2$) |
| $(3, 1)$ | $2$ | $2$ | $1$ | $2^0 \cdot 1$ | Yes ($1^2$) |
| $(4, 2)$ | $2$ | $0$ | $66{,}564$ | $2^2 \cdot 16{,}641$ | Yes ($129^2$) |
| $(4, 2)$ | $2$ | $1$ | $33{,}282$ | $2^1 \cdot 16{,}641$ | Yes ($129^2$) |
| $(4, 2)$ | $2$ | $2$ | $1$ | $2^0 \cdot 1$ | Yes ($1^2$) |
| $(4, 1)$ | $3$ | $0$ | $1{,}113{,}032$ | $2^3 \cdot 139{,}129$ | Yes ($373^2$) |
| $(4, 1)$ | $3$ | $1$ | $556{,}516$ | $2^2 \cdot 139{,}129$ | Yes ($373^2$) |
| **$(4, 1)$** | **$3$** | **$2$** | **$53{,}858$** | **$2^1 \cdot 26{,}929$** | **No** ($164^2 < 26{,}929 < 165^2$) |
| $(4, 1)$ | $3$ | $3$ | $1$ | $2^0 \cdot 1$ | Yes ($1^2$) |
| $(5, 1)$ | $4$ | $0$ | $44{,}708{,}565{,}136$ | $2^4 \cdot 2{,}794{,}285{,}321$ | Yes ($52{,}861^2$) |
| $(5, 1)$ | $4$ | $1$ | $22{,}354{,}282{,}568$ | $2^3 \cdot 2{,}794{,}285{,}321$ | Yes ($52{,}861^2$) |
| **$(5, 1)$** | **$4$** | **$2$** | **$1{,}577{,}868{,}964$** | **$2^2 \cdot 394{,}467{,}241$** | **No** ($19{,}861^2 < 394{,}467{,}241 < 19{,}862^2$) |
| **$(5, 1)$** | **$4$** | **$3$** | **$2{,}423{,}906$** | **$2^1 \cdot 1{,}211{,}953$** | **No** ($1{,}100^2 < 1{,}211{,}953 < 1{,}101^2$) |
| $(5, 1)$ | $4$ | $4$ | $1$ | $2^0 \cdot 1$ | Yes ($1^2$) |
| $(5, 2)$ | $3$ | $0$ | $206{,}695{,}112$ | $2^3 \cdot 25{,}836{,}889$ | Yes ($5{,}083^2$) |
| $(5, 2)$ | $3$ | $1$ | $103{,}347{,}556$ | $2^2 \cdot 25{,}836{,}889$ | Yes ($5{,}083^2$) |
| **$(5, 2)$** | **$3$** | **$2$** | **$10{,}676{,}402$** | **$2^1 \cdot 5{,}338{,}201$** | **No** ($2{,}310^2 < 5{,}338{,}201 < 2{,}311^2$) |
| $(5, 2)$ | $3$ | $3$ | $1$ | $2^0 \cdot 1$ | Yes ($1^2$) |

### Table 3: Single-domino removals confirming the step-diagonal definition (Conjecture 3)

For each tested holey square, removing any single domino $d_t = \{(t,t),(t,t+1)\}$ ($0 \le t < n - m$) produces an odd part divisible by the square root of the odd part of $\#H(n, m)$:

- $H(4, 1)$ (root $373$): $t=0 \mapsto 2^2 \cdot 373 \cdot 373$, $t=1 \mapsto 2^2 \cdot 373 \cdot 153$, $t=2 \mapsto 2^2 \cdot 373 \cdot 237$.
- $H(5, 1)$ (root $52{,}861$): $t=0 \mapsto 2^3 \cdot 52{,}861 \cdot 52{,}861$, $t=1 \mapsto 2^3 \cdot 52{,}861 \cdot 20{,}653$, $t=2 \mapsto 2^3 \cdot 52{,}861 \cdot 36{,}025$, $t=3 \mapsto 2^3 \cdot 52{,}861 \cdot 21{,}909$.
- $H(5, 2)$ (root $5{,}083$): $t=0 \mapsto 2^2 \cdot 5{,}083 \cdot 5{,}083$, $t=1 \mapsto 2^2 \cdot 5{,}083 \cdot 2{,}131$, $t=2 \mapsto 2^2 \cdot 5{,}083 \cdot 3{,}223$.

This confirms that $d_0, \dots, d_{n-m-1}$ is indeed the step-diagonal placement of Pachter (1997). Note that for $n - m = 2$ (such as $H(3,1)$ and $H(4,2)$), $k \in \{0, 1, 2\}$ automatically yields square odd parts (since $k=1$ shares the odd part of $k=0$ by removing a corner domino of a square region with $2$-fold forcing, and $k=2$ leaves $1$ tiling), so $H(4, 1)$ at $k = 2$ is the smallest possible counterexample.

## 4. Independent Computational Verification

The script [verify.py](verify.py) (pure exact integer arithmetic; zero floats, divisions, or third-party imports; verified by its own AST self-audit) computes every domino-tiling count above by **two completely independent exact algorithms**:

1. **Exact profile (broken-profile) transfer-matrix dynamic programming** across cells in row-major order.
2. **Exact bipartite Kasteleyn determinant** (horizontal edges weighted $+1$, vertical edges in column $c$ weighted $(-1)^c$, yielding a $\{-1, 0, +1\}$ matrix whose determinant has absolute value equal to the number of domino tilings), evaluated modulo the three primes $p_1 = 1{,}000{,}000{,}007$, $p_2 = 1{,}000{,}000{,}009$, and $p_3 = 998{,}244{,}353$ and reconstructed exactly via the Chinese Remainder Theorem (since $p_1 p_2 p_3 > 9.9 \times 10^{26} \gg 2 \cdot \#H(5,1)$).

Why the orientation works: every elementary $1 \times 1$ face of the full grid contains two horizontal edges (each $+1$) and two vertical edges in columns $c$ and $c+1$ (weighted $(-1)^c$ and $(-1)^{c+1}$), so the product of edge weights around every elementary face is $(+1)(+1)(-1)^c(-1)^{c+1} = -1$. For any simple cycle $C$ of length $L$ in the full grid enclosing $v_{\mathrm{int}}$ vertices, $e_{\mathrm{int}}$ interior edges, and $f_{\mathrm{int}}$ elementary faces, double-counting face–edge incidences gives $4 f_{\mathrm{int}} = 2 e_{\mathrm{int}} + L$ (so $e_{\mathrm{int}} \equiv L/2 \pmod 2$), and Euler's formula gives $(L + v_{\mathrm{int}}) - (L + e_{\mathrm{int}}) + f_{\mathrm{int}} = 1$, hence $f_{\mathrm{int}} \equiv L/2 + 1 + v_{\mathrm{int}} \pmod 2$. Since each interior edge belongs to two enclosed elementary faces and contributes $(\pm 1)^2 = +1$, the edge-weight product around $C$ is $(-1)^{f_{\mathrm{int}}} = (-1)^{L/2 + 1 + v_{\mathrm{int}}}$. In particular, whenever $v_{\mathrm{int}}$ is even — which holds for the central $2m \times 2m$ hole ($v_{\mathrm{int}} = 4m^2$, $L = 8m+4$, $f_{\mathrm{int}} = (2m+1)^2$, product $-1$) and for every interior connected union of deleted dominoes (each domino removing two adjacent vertices) — the product around $C$ equals $(-1)^{L/2 + 1}$, while domino deletions touching the outer boundary (such as $d_0, \dots, d_{k-1}$) simply merge into the outer face without creating new bounded faces. Therefore every cycle bounding a union of faces enclosing an even number of removed vertices satisfies Kasteleyn's bipartite sign condition (so swapping two perfect matchings along any even alternating cycle preserves sign), and $|\det(M)|$ equals the exact number of domino tilings for every region checked in Suite 4.

Both algorithms agree identically on every entry checked, and [verify.py](verify.py) exits with status `0`.
