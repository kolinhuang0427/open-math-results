# Pairwise Incomparability of $\mathcal{L}(\mathcal{S}\text{-DWA})$, $\mathcal{L}(\mathcal{L}\text{-DWA})$, $\mathcal{L}(\mathcal{U}\text{-DWA})$, and $\mathcal{L}(\mathcal{C}\text{-DWA})$

## Main Theorem

Let $\mathcal{S}$, $\mathcal{L}$, $\mathcal{U}$, and $\mathcal{C}$ denote the four canonical polite (blind, one-pass) scanning strategies shown in Figure 3(a–d) of Lonati and Pradella (*DMTCS* **12:4**, 2010, pp. 73–94; called $\mathcal{S}, \mathcal{J}, \mathcal{U}, \mathcal{C}$ in *RAIRO Theor. Inform. Appl.* **45:1**, 2011, pp. 163–180), defined explicitly by the next-position functions $\eta_{\mathcal{S}}, \eta_{\mathcal{L}}, \eta_{\mathcal{U}}, \eta_{\mathcal{C}}$ in Section 1 below.

**Theorem 1.** The four deterministic picture language classes
$$
\mathcal{L}(\mathcal{S}\text{-DWA}), \quad \mathcal{L}(\mathcal{L}\text{-DWA}), \quad \mathcal{L}(\mathcal{U}\text{-DWA}), \quad \mathcal{L}(\mathcal{C}\text{-DWA})
$$
are **pairwise incomparable**: for every ordered pair $(\mu, \nu)$ of distinct strategies in $\{\mathcal{S}, \mathcal{L}, \mathcal{U}, \mathcal{C}\}$, there exists a finite-alphabet picture language $L \in \mathcal{L}(\mu\text{-DWA}) \setminus \mathcal{L}(\nu\text{-DWA})$.

Explicitly, the 12 non-inclusions are witnessed by five concrete languages:

| Language | Alphabet | In | Not in | Cells resolved |
| :--- | :--- | :--- | :--- | :--- |
| $L_{\mathrm{lft}}$ | $\{0,1\}$ | $\mathcal{S}$ | $\mathcal{L}, \mathcal{U}, \mathcal{C}$ | $\mathcal{S}\setminus\mathcal{L},\ \mathcal{S}\setminus\mathcal{U},\ \mathcal{S}\setminus\mathcal{C}$ |
| $L_{\mathrm{bot\text{-}wide}}$ | $\{0,1,2\}$ | $\mathcal{U}$ | $\mathcal{S}, \mathcal{L}, \mathcal{C}$ | $\mathcal{U}\setminus\mathcal{S},\ \mathcal{U}\setminus\mathcal{L},\ \mathcal{U}\setminus\mathcal{C}$ |
| $L_{\mathrm{top\text{-}wide}}$ | $\{0,1,2\}$ | $\mathcal{L}$ | $\mathcal{U}, \mathcal{C}$ | $\mathcal{L}\setminus\mathcal{U},\ \mathcal{L}\setminus\mathcal{C}$ |
| $L_{\mathrm{mid\text{-}dup}}$ | $\{0,1,2,3\}$ | $\mathcal{C}$ | $\mathcal{S}, \mathcal{L}, \mathcal{U}$ | $\mathcal{C}\setminus\mathcal{S},\ \mathcal{C}\setminus\mathcal{L},\ \mathcal{C}\setminus\mathcal{U}$ |
| $L_{\mathrm{bht}}$ | $\{0,1,2,3\}$ | $\mathcal{L}$ | $\mathcal{S}$ | $\mathcal{L}\setminus\mathcal{S}$ |

*(This covers all $3 + 3 + 2 + 3 + 1 = 12$ ordered pairs. In particular, $\mathcal{L}(\mathcal{S}\text{-DWA}) \setminus \mathcal{L}(\mathcal{C}\text{-DWA})$ and $\mathcal{L}(\mathcal{C}\text{-DWA}) \setminus \mathcal{L}(\mathcal{S}\text{-DWA})$ were previously shown in Propositions 5.2–5.3 of the source paper; our proof also supplies complete, rigorous proofs for all pairs including those two.)*

---

## 1. Conventions and Exact Canonical Strategies

We index an $N \times M$ picture $p$ with $0$-based coordinates $(r, c) \in \{0,\dots,N-1\} \times \{0,\dots,M-1\}$, where row $0$ is the top border, row $N-1$ is the bottom border, column $0$ is the left border, and column $M-1$ is the right border. Directions are $\mathrm{Dirs} = \{\mathrm{U}, \mathrm{D}, \mathrm{L}, \mathrm{R}\}$ corresponding to $\uparrow, \downarrow, \leftarrow, \rightarrow$, with offsets $(-1,0),(1,0),(0,-1),(0,1)$ and opposites $-\mathrm{U}=\mathrm{D}$, $-\mathrm{L}=\mathrm{R}$. For a polite strategy $\mu = \langle \eta, c_s, d_s \rangle$ and dimensions $N \times M$, let $t(r,c) \in \{1,\dots,NM\}$ be the unique step such that $\mu_{N\times M}(t(r,c)) = (r,c)$.

Recall Definition 3.2 of the source paper: at step $t \ge 1$ at position $y = \mu_{N\times M}(t)$ with incoming direction $d_t$, the set $D_t$ consists of all directions $e \in \mathrm{Dirs}$ whose edge $y_e$ belongs to the outer border or to $\mathrm{edges}(\mu_{N\times M}(s))$ for some $s < t$. Thus $E_{t+1} = E_t \cup \mathrm{edges}(y)$ (so visiting $y$ also marks the opposite edge of every unvisited neighbor of $y$), $d_{t+1} = \eta(D_t, d_t)$, and $\mu_{N\times M}(t+1) = y + d_{t+1}$. Note that $-d_t \in D_t$ and $d_{t+1} \notin D_t$ are required whenever $t < NM$.

The four canonical next-position functions (all starting at corner $c_s = \mathrm{tl}$, i.e., $(0,0)$) are:

- **$\mathcal{S}$ ($d_s = \mathrm{R}$, 11 entries):**
  - $(\{\mathrm{L},\mathrm{U}\}, \mathrm{D}) \mapsto \mathrm{R}$, $(\{\mathrm{L},\mathrm{U}\}, \mathrm{R}) \mapsto \mathrm{R}$,
  - $(\{\mathrm{R},\mathrm{U}\}, \mathrm{D}) \mapsto \mathrm{L}$, $(\{\mathrm{R},\mathrm{U}\}, \mathrm{L}) \mapsto \mathrm{L}$,
  - $(\{\mathrm{D},\mathrm{L},\mathrm{U}\}, \mathrm{D}) \mapsto \mathrm{R}$, $(\{\mathrm{D},\mathrm{L},\mathrm{U}\}, \mathrm{R}) \mapsto \mathrm{R}$,
  - $(\{\mathrm{D},\mathrm{R},\mathrm{U}\}, \mathrm{D}) \mapsto \mathrm{L}$, $(\{\mathrm{D},\mathrm{R},\mathrm{U}\}, \mathrm{L}) \mapsto \mathrm{L}$,
  - $(\{\mathrm{L},\mathrm{R},\mathrm{U}\}, \mathrm{D}) \mapsto \mathrm{D}$, $(\{\mathrm{L},\mathrm{R},\mathrm{U}\}, \mathrm{L}) \mapsto \mathrm{D}$, $(\{\mathrm{L},\mathrm{R},\mathrm{U}\}, \mathrm{R}) \mapsto \mathrm{D}$.

- **$\mathcal{L}$ ($d_s = \mathrm{R}$, 16 entries):**
  - $(\{\mathrm{D},\mathrm{R}\}, \mathrm{L}) \mapsto \mathrm{U}$, $(\{\mathrm{D},\mathrm{R}\}, \mathrm{U}) \mapsto \mathrm{U}$,
  - $(\{\mathrm{L},\mathrm{U}\}, \mathrm{D}) \mapsto \mathrm{R}$, $(\{\mathrm{L},\mathrm{U}\}, \mathrm{R}) \mapsto \mathrm{R}$,
  - $(\{\mathrm{R},\mathrm{U}\}, \mathrm{D}) \mapsto \mathrm{D}$, $(\{\mathrm{R},\mathrm{U}\}, \mathrm{L}) \mapsto \mathrm{L}$,
  - $(\{\mathrm{D},\mathrm{L},\mathrm{R}\}, \mathrm{L}) \mapsto \mathrm{U}$, $(\{\mathrm{D},\mathrm{L},\mathrm{R}\}, \mathrm{U}) \mapsto \mathrm{U}$,
  - $(\{\mathrm{D},\mathrm{L},\mathrm{U}\}, \mathrm{D}) \mapsto \mathrm{R}$, $(\{\mathrm{D},\mathrm{L},\mathrm{U}\}, \mathrm{R}) \mapsto \mathrm{R}$,
  - $(\{\mathrm{D},\mathrm{R},\mathrm{U}\}, \mathrm{D}) \mapsto \mathrm{L}$, $(\{\mathrm{D},\mathrm{R},\mathrm{U}\}, \mathrm{L}) \mapsto \mathrm{L}$, $(\{\mathrm{D},\mathrm{R},\mathrm{U}\}, \mathrm{U}) \mapsto \mathrm{L}$,
  - $(\{\mathrm{L},\mathrm{R},\mathrm{U}\}, \mathrm{D}) \mapsto \mathrm{D}$, $(\{\mathrm{L},\mathrm{R},\mathrm{U}\}, \mathrm{L}) \mapsto \mathrm{D}$, $(\{\mathrm{L},\mathrm{R},\mathrm{U}\}, \mathrm{R}) \mapsto \mathrm{D}$.

- **$\mathcal{U}$ ($d_s = \mathrm{D}$, 20 entries):**
  - $(\{\mathrm{D},\mathrm{L}\}, \mathrm{R}) \mapsto \mathrm{R}$, $(\{\mathrm{D},\mathrm{L}\}, \mathrm{U}) \mapsto \mathrm{U}$,
  - $(\{\mathrm{D},\mathrm{R}\}, \mathrm{L}) \mapsto \mathrm{L}$, $(\{\mathrm{D},\mathrm{R}\}, \mathrm{U}) \mapsto \mathrm{U}$,
  - $(\{\mathrm{L},\mathrm{U}\}, \mathrm{D}) \mapsto \mathrm{D}$, $(\{\mathrm{L},\mathrm{U}\}, \mathrm{R}) \mapsto \mathrm{D}$,
  - $(\{\mathrm{R},\mathrm{U}\}, \mathrm{D}) \mapsto \mathrm{D}$, $(\{\mathrm{R},\mathrm{U}\}, \mathrm{L}) \mapsto \mathrm{D}$,
  - $(\{\mathrm{D},\mathrm{L},\mathrm{R}\}, \mathrm{L}) \mapsto \mathrm{U}$, $(\{\mathrm{D},\mathrm{L},\mathrm{R}\}, \mathrm{R}) \mapsto \mathrm{U}$, $(\{\mathrm{D},\mathrm{L},\mathrm{R}\}, \mathrm{U}) \mapsto \mathrm{U}$,
  - $(\{\mathrm{D},\mathrm{L},\mathrm{U}\}, \mathrm{D}) \mapsto \mathrm{R}$, $(\{\mathrm{D},\mathrm{L},\mathrm{U}\}, \mathrm{R}) \mapsto \mathrm{R}$, $(\{\mathrm{D},\mathrm{L},\mathrm{U}\}, \mathrm{U}) \mapsto \mathrm{R}$,
  - $(\{\mathrm{D},\mathrm{R},\mathrm{U}\}, \mathrm{D}) \mapsto \mathrm{L}$, $(\{\mathrm{D},\mathrm{R},\mathrm{U}\}, \mathrm{L}) \mapsto \mathrm{L}$, $(\{\mathrm{D},\mathrm{R},\mathrm{U}\}, \mathrm{U}) \mapsto \mathrm{L}$,
  - $(\{\mathrm{L},\mathrm{R},\mathrm{U}\}, \mathrm{D}) \mapsto \mathrm{D}$, $(\{\mathrm{L},\mathrm{R},\mathrm{U}\}, \mathrm{L}) \mapsto \mathrm{D}$, $(\{\mathrm{L},\mathrm{R},\mathrm{U}\}, \mathrm{R}) \mapsto \mathrm{D}$.

- **$\mathcal{C}$ ($d_s = \mathrm{D}$, 12 entries):**
  - $(\{\mathrm{D},\mathrm{L}\}, \mathrm{R}) \mapsto \mathrm{R}$, $(\{\mathrm{D},\mathrm{R}\}, \mathrm{U}) \mapsto \mathrm{U}$,
  - $(\{\mathrm{L},\mathrm{U}\}, \mathrm{D}) \mapsto \mathrm{D}$, $(\{\mathrm{R},\mathrm{U}\}, \mathrm{L}) \mapsto \mathrm{L}$,
  - $(\{\mathrm{D},\mathrm{L},\mathrm{R}\}, \mathrm{R}) \mapsto \mathrm{U}$, $(\{\mathrm{D},\mathrm{L},\mathrm{R}\}, \mathrm{U}) \mapsto \mathrm{U}$,
  - $(\{\mathrm{D},\mathrm{L},\mathrm{U}\}, \mathrm{D}) \mapsto \mathrm{R}$, $(\{\mathrm{D},\mathrm{L},\mathrm{U}\}, \mathrm{R}) \mapsto \mathrm{R}$,
  - $(\{\mathrm{D},\mathrm{R},\mathrm{U}\}, \mathrm{L}) \mapsto \mathrm{L}$, $(\{\mathrm{D},\mathrm{R},\mathrm{U}\}, \mathrm{U}) \mapsto \mathrm{L}$,
  - $(\{\mathrm{L},\mathrm{R},\mathrm{U}\}, \mathrm{D}) \mapsto \mathrm{D}$, $(\{\mathrm{L},\mathrm{R},\mathrm{U}\}, \mathrm{L}) \mapsto \mathrm{D}$.

On $3 \times 4$, these produce verbatim the four grids of Figure 3(a–d) (p. 81):
$$
\mathcal{S}: \begin{smallmatrix}1&2&3&4\\8&7&6&5\\9&10&11&12\end{smallmatrix},\qquad
\mathcal{L}: \begin{smallmatrix}1&2&3&4\\10&9&8&5\\11&12&7&6\end{smallmatrix},\qquad
\mathcal{U}: \begin{smallmatrix}1&12&9&8\\2&11&10&7\\3&4&5&6\end{smallmatrix},\qquad
\mathcal{C}: \begin{smallmatrix}1&10&9&8\\2&11&12&7\\3&4&5&6\end{smallmatrix}.
$$
Moreover, $\eta_{\mathcal{L}}$ is the unique completion of Figure 3(b) whose cyclic movement sequence follows the nested L-like graph $\mathcal{J}$ (transpose of $(1\mathrm{v}4\mathrm{h}3\mathrm{h}4\mathrm{v})^\omega$), and $\eta_{\mathcal{U}}$ is the unique completion of Figure 3(c) realizing $(1\mathrm{v}4\mathrm{h}3\mathrm{v}2\mathrm{v}3\mathrm{h}4\mathrm{v})^\omega$ (Example 3.7 and Example 4.2 of Lonati & Pradella 2011).

*(In Example 7, p. 82, and Table 2, p. 86, Lonati and Pradella list $d_s = \mathrm{R}$ for $\mathcal{C}$ and $\mathcal{U}$; since $D_1 = \{\mathrm{L},\mathrm{U}\}$ on every $N, M \ge 2$ and $\eta(\{\mathrm{L},\mathrm{U}\}, \mathrm{R}) = \eta(\{\mathrm{L},\mathrm{U}\}, \mathrm{D}) = \mathrm{D}$ — and similarly for $1 \times M$ and $N \times 1$ — both $d_s \in \{\mathrm{R}, \mathrm{D}\}$ induce the exact same scanning function $\mu_{N \times M}$ and language class $\mathcal{L}(\mu\text{-DWA})$ for all $N, M \ge 1$. Note also that $(\{\mathrm{L},\mathrm{R},\mathrm{U}\}, \mathrm{D}) \mapsto \mathrm{D}$ ensures $\mathcal{S}$ is one-pass, hence polite, on $N \times 1$ grids for all $N \ge 1$.)*

**Note on totalization.** By the construction in Proposition 5.1 (pp. 86–87), every $\mu$-DWA $\tau = \langle \Sigma, K, \delta, \mu, F \rangle$ can be converted into an equivalent $\mu$-DWA $\tau' = \langle \Sigma, K', \delta', \mu, F \rangle$ with $|K'| \le |K| + 1$ (adding one sink color $\bot$ and keeping the same accepting set $F$) that never halts prematurely and therefore visits all $NM$ positions of every $N \times M$ input picture. Throughout Section 3, we assume $\tau$ is totalized with $k := |K'| \ge 2$ and $c := \lceil \log_2 k \rceil$ (so $k \le 2^c$).

---

## 2. General Traversal Structure for Arbitrary $N, M \ge 2$

Each claim below follows by straightforward induction on the remaining unvisited sub-rectangle $[r_0 .. r_1] \times [c_0 .. c_1]$, checking each entry of $\eta$ at the straight segments and corners.

**Lemma T1 ($\mathcal{S}$-snake).** For all $N \ge 2, M \ge 2$, $\mathcal{S}$ visits row $r$ left-to-right $(r,0) \to (r,M-1)$ for even $r$, and right-to-left $(r,M-1) \to (r,0)$ for odd $r$. For even $r$, the head enters $(r,0)$ with $d = \mathrm{D}$ (or $d = \mathrm{R}$ at $r = 0$); for odd $r$, it enters $(r,M-1)$ with $d = \mathrm{D}$. For $N$ odd, $\mathcal{S}$ terminates at $(N-1, M-1)$ with $d = \mathrm{R}$; for $N$ even, at $(N-1, 0)$ with $d = \mathrm{L}$.

*Proof.* On an even row $r$ with rows $0..r-1$ already visited, $(r,0)$ has $D = \{\mathrm{L},\mathrm{U}\}$ (or $\{\mathrm{D},\mathrm{L},\mathrm{U}\}$ if $r = N-1$) and $d \in \{\mathrm{R},\mathrm{D}\}$, so $\eta_{\mathcal{S}}$ sends it $\mathrm{R}$. Each $(r,c)$ ($0 < c < M-1$) has left edge colored by $(r,c-1)$, top edge by $(r-1,c)$ (or border), and right edge unvisited, so $D = \{\mathrm{L},\mathrm{U}\}$ (or $\{\mathrm{D},\mathrm{L},\mathrm{U}\}$ if $r=N-1$) and $d = \mathrm{R} \mapsto \mathrm{R}$. At $(r,M-1)$, $D = \{\mathrm{L},\mathrm{R},\mathrm{U}\}$ and $d = \mathrm{R} \mapsto \mathrm{D}$ (unless $r = N-1$, terminating). Odd rows are symmetric under $\mathrm{L} \leftrightarrow \mathrm{R}$. $\square$

**Lemma T2 ($\mathcal{L}$-peeling).** For all $N \ge 2, M \ge 2$, $\mathcal{L}$ executes alternating pairs of L-shaped passes indexed by $j = 0, 1, \dots$:
- While the unvisited sub-rectangle $R_{2j} = [2j .. N-1] \times [0 .. M-1-2j]$ has height $\ge 2$ and width $\ge 2$, the head enters $(2j,0)$ with $d = \mathrm{R}$ (if $j=0$) or $d = \mathrm{D}$ (if $j \ge 1$), traverses row $2j$ left-to-right to $(2j, M-1-2j)$ (using $D = \{\mathrm{L},\mathrm{U}\}$ and turning $\mathrm{D}$ at $D = \{\mathrm{L},\mathrm{R},\mathrm{U}\}$), traverses column $M-1-2j$ top-to-bottom to $(N-1, M-1-2j)$ (using $D = \{\mathrm{R},\mathrm{U}\}$ and turning $\mathrm{L}$ at $D = \{\mathrm{D},\mathrm{R},\mathrm{U}\}$), and steps to $(N-1, M-2-2j)$ with $d = \mathrm{L}$.
- If the remaining sub-rectangle $R_{2j+1} = [2j+1 .. N-1] \times [0 .. M-2-2j]$ has width $\ge 1$, the head sees $D = \{\mathrm{D},\mathrm{R}\}$ (or $\{\mathrm{D},\mathrm{L},\mathrm{R}\}$ if $M-2-2j = 0$) with $d = \mathrm{L}$ and goes $\mathrm{U}$ up column $M-2-2j$ to $(2j+1, M-2-2j)$ (turning $\mathrm{L}$ at $D = \{\mathrm{D},\mathrm{R},\mathrm{U}\}$). If $M-2-2j \ge 1$, it traverses row $2j+1$ right-to-left to $(2j+1,0)$ (using $D = \{\mathrm{R},\mathrm{U}\}$ or $\{\mathrm{D},\mathrm{R},\mathrm{U}\}$ when $2j+1 = N-1$) and turns $\mathrm{D}$ at $D = \{\mathrm{L},\mathrm{R},\mathrm{U}\}$ into $(2j+2,0)$ (unless $2j+1 = N-1$, terminating at $(N-1,0)$ with $d = \mathrm{L}$).
- If $R_{2j}$ has width $1$ (i.e., $M = 2j+1$ is odd) and height $\ge 1$, the head enters $(2j,0)$ with $d = \mathrm{D}$, sees $D = \{\mathrm{L},\mathrm{R},\mathrm{U}\}$, and goes straight $\mathrm{D}$ down column $0$ to $(N-1,0)$, terminating with $d = \mathrm{D}$.

*Proof.* Verify at each step that the invariant "all cells outside $R_s$ are visited, all cells inside $R_s$ are unvisited" uniquely determines $D_t$ to match the listed entries of $\eta_{\mathcal{L}}$. On row $2j$, every $(2j,c)$ ($0 \le c < M-1-2j$) has visited neighbors on $\mathrm{L}$ and $\mathrm{U}$ (or borders) and unvisited neighbors on $\mathrm{R}$ and $\mathrm{D}$ (since $N-1 \ge 2j+1$), giving $D = \{\mathrm{L},\mathrm{U}\}$. On column $M-1-2j$ ($2j < r < N-1$), $D = \{\mathrm{R},\mathrm{U}\}$. At $(N-1, M-1-2j)$, $D = \{\mathrm{D},\mathrm{R},\mathrm{U}\}$ and $d = \mathrm{D} \mapsto \mathrm{L}$. On column $M-2-2j$, $(r, M-2-2j)$ for $2j+1 < r \le N-1$ has $D = \{\mathrm{D},\mathrm{R}\}$ (when $M-2-2j \ge 1$) or $\{\mathrm{D},\mathrm{L},\mathrm{R}\}$ (when $M-2-2j = 0$) and $d \in \{\mathrm{L},\mathrm{U}\} \mapsto \mathrm{U}$. On row $2j+1$ ($0 < c < M-2-2j$), $D = \{\mathrm{R},\mathrm{U}\}$ (or $\{\mathrm{D},\mathrm{R},\mathrm{U}\}$ if $2j+1 = N-1$) and $d = \mathrm{L} \mapsto \mathrm{L}$. At $(2j+1,0)$, $D = \{\mathrm{L},\mathrm{R},\mathrm{U}\}$ and $d = \mathrm{L} \mapsto \mathrm{D}$ (or terminates at $(N-1,0)$ with $d = \mathrm{L}$ if $2j+1 = N-1$). Finally, when $M = 2j+1$ is odd and $N \ge M$, entering $(2j, 0)$ with $d = \mathrm{D}$ gives $D = \{\mathrm{L},\mathrm{R},\mathrm{U}\}$ and $\eta_{\mathcal{L}}$ moves straight $\mathrm{D}$ to $(N-1, 0)$ (terminating with $d = \mathrm{D}$). *(These cover both regimes invoked below: $M \ge N - 1$ with $N \ge 2$ even, and $M$ odd with $N \ge M$.)* $\square$

*(Remark: for $M \ge N - 1$ with $N \ge 2$ even, the peeling terminates at $j = N/2 - 1$ with $(N-1, 0)$, $d = \mathrm{L}$, before column $0$ is exhausted; for $M = 2h + 1$ odd with $N \ge M$, the peeling completes $j = 0,\dots,h-1$ and then runs straight down column $0$ from $(2h, 0)$ to $(N-1, 0)$ terminating with $d = \mathrm{D}$.)*

**Immediate consequences of Lemma T2:**
1. **(L-wide)** If $N \ge 2$ is even and $M - k \ge N - 1$ ($k \ge 1$), then $\mathcal{L}$ scans $[0..N-1] \times [0..k-1]$ row-by-row as a pure top-to-bottom horizontal snake (even rows $\mathrm{L}\to\mathrm{R}$, odd rows $\mathrm{R}\to\mathrm{L}$), terminating at $(N-1, 0)$ with $d = \mathrm{L}$. Every head turn ($d_t \neq d_{t+1}$) outside column $0$ lies in columns $[k .. M-1]$ (specifically, the leftmost turn column on row $N-1$ is $M - N + 1 \ge k$).
2. **(L-tall)** If $M = 2h + 1 \ge 3$ is odd and $r_0 \ge M - 1$ with $N > r_0$, then $\mathcal{L}$ scans $[r_0 .. N-1] \times [0..M-1]$ column-by-column as a pure right-to-left vertical snake: columns $M-1, M-3, \dots, 0$ move $\mathrm{D}$, columns $M-2, M-4, \dots, 1$ move $\mathrm{U}$, terminating at $(N-1, 0)$ with $d = \mathrm{D}$. Every turn except the bottom transitions $(N-1, c) \to (N-1, c-1)$ (entering $\mathrm{U}$ columns) lies in rows $[0 .. r_0 - 1]$.
3. **(L-right-strip)** On an $N \times N$ square ($N \ge 2m + 2$), columns $[N-m .. N-1]$ are traversed first among columns in order $N-1, N-2, \dots, N-m$ alternating $\mathrm{D}, \mathrm{U}, \mathrm{D}, \mathrm{U}, \dots$ across all rows $[q_1 .. q_2 - 1]$ whenever $q_1 \ge m$ and $q_2 \le N - m$.

**Lemma T3 ($\mathcal{U}$-peeling).** For all $N \ge 2$ even and $M \ge 2N - 1$, $\mathcal{U}$ executes $N/2$ pairs of nested U-shaped passes indexed by $j = 0, 1, \dots, N/2 - 1$:
- Pass $2j$ (outer): enters $(0, 2j)$ with $d = \mathrm{D}$ (if $j=0$) or $d = \mathrm{R}$ (if $j \ge 1$), goes $\mathrm{D}$ down column $2j$ to $(N-1-2j, 2j)$, turns $\mathrm{R}$ along row $N-1-2j$ to $(N-1-2j, M-1-2j)$, and turns $\mathrm{U}$ up column $M-1-2j$ to $(0, M-1-2j)$.
- Pass $2j+1$ (inner): turns $\mathrm{L}$ onto $(0, M-2-2j)$, goes $\mathrm{D}$ down column $M-2-2j$ to $(N-2-2j, M-2-2j)$, turns $\mathrm{L}$ along row $N-2-2j$ to $(N-2-2j, 2j+1)$, and turns $\mathrm{U}$ up column $2j+1$ to $(0, 2j+1)$.
At $j = N/2 - 1$, row $N-2-2j$ is row $0$, so pass $2j+1$ traverses row $0$ right-to-left from $(0, M-N+1)$ to $(0, N-1)$ and terminates at $(0, N-1)$ with $d = \mathrm{L}$.

*Proof.* Straightforward induction on $j$: before pass $2j$, the unvisited region is $[0 .. N-1-2j] \times [2j .. M-1-2j]$, and before pass $2j+1$, it is $[0 .. N-2-2j] \times [2j+1 .. M-2-2j]$. Checking $D_t$ at each segment and corner yields exactly the entries of $\eta_{\mathcal{U}}$: $\mathrm{D}$ along left/right descending arms ($D = \{\mathrm{L},\mathrm{U}\}$ or $\{\mathrm{R},\mathrm{U}\}$), $\mathrm{R}$ along row $N-1-2j$ ($D = \{\mathrm{D},\mathrm{L}\}$ or $\{\mathrm{D},\mathrm{L},\mathrm{U}\}$ when $N-1-2j=0$), $\mathrm{U}$ along ascending arms ($D = \{\mathrm{D},\mathrm{R}\}$ or $\{\mathrm{D},\mathrm{L}\}$), $\mathrm{L}$ along row $N-2-2j$ ($D = \{\mathrm{D},\mathrm{R}\}$ or $\{\mathrm{D},\mathrm{R},\mathrm{U}\}$ when $N-2-2j = 0$), and turns at every corner ($D$ of size $3$). For $j = N/2 - 1$, the remaining unvisited cells lie strictly in row $0$, columns $[N-1 .. M-N+1]$, so at $(0, M-N+1)$ the head arrives with $d = \mathrm{D}$, turns $\mathrm{L}$ (via $(\{\mathrm{D},\mathrm{R},\mathrm{U}\}, \mathrm{D}) \mapsto \mathrm{L}$), and runs straight $\mathrm{L}$ (via $(\{\mathrm{D},\mathrm{R},\mathrm{U}\}, \mathrm{L}) \mapsto \mathrm{L}$) to $(0, N-1)$, terminating with $d = \mathrm{L}$. $\square$

*(Remark: the exact same induction holds on any $N \times N$ square for the first $m$ columns from the right, $c = N-1, N-2, \dots, N-m$, whenever $N \ge 2m + 2$: columns $N-1, N-2, \dots, N-m$ alternate $\mathrm{U}, \mathrm{D}, \mathrm{U}, \mathrm{D}, \dots$ across all rows $[q_1 .. q_2 - 1]$ with $q_1 \ge m$ and $q_2 \le N - m$.)*

**Lemma T4 ($\mathcal{C}$-spiral).** For all $N \ge 2, M \ge 2$, $\mathcal{C}$ executes concentric counterclockwise rings $j = 0, 1, \dots, \lfloor \min(N,M)/2 \rfloor - 1$:
- Ring $j$ traverses column $j$ downward $(j,j) \to (N-1-j, j)$, row $N-1-j$ rightward to $(N-1-j, M-1-j)$, column $M-1-j$ upward to $(j, M-1-j)$, and row $j$ leftward to $(j, j+1)$ (turning $\mathrm{D}$ into $(j+1, j+1)$ if another ring remains).
In particular, if $N \ge 6$ is even and $M \ge N + 2$, then after ring $N/2 - 1$ finishes at $(N/2 - 1, N/2)$ with $d = \mathrm{L}$, all $NM$ cells have been visited; every turn lies in columns $[0 .. N/2] \cup [M - N/2 .. M - 1]$; the bottom rows $N-1, N-2, \dots, N/2$ are traversed strictly left-to-right in that order; the top rows $0, 1, \dots, N/2 - 1$ are traversed strictly right-to-left in that order; and row $N/2 - 1$ is the unique row in the middle columns $[N/2 + 1 .. M - N/2 - 1]$ at which both $\mathrm{U}$ and $\mathrm{D}$ edges are already colored when the head visits it.

*Proof.* Immediate induction on $j$: before ring $j$, the unvisited region is $[j .. N-1-j] \times [j .. M-1-j]$, whose four outer segments match the 12 entries of $\eta_{\mathcal{C}}$ directly. For row $r$ in the middle columns, if $r \ge N/2$ (bottom half, ring $N-1-r$), row $r-1$ belongs to ring $r$ (if $r = N/2$) or a later ring, so $\mathrm{U}$ is unvisited; if $r \le N/2 - 2$ (top half, ring $r$), row $r+1$ belongs to a later ring, so $\mathrm{D}$ is unvisited; if $r = N/2 - 1$ (top of final ring $N/2 - 1$), row $N/2 - 2$ was visited on ring $N/2 - 2$ and row $N/2$ was visited earlier on ring $N/2 - 1$, so both $\mathrm{U}$ and $\mathrm{D}$ are colored. $\square$

---

## 3. Two Communication-Complexity Lower-Bound Lemmas

Fix a totalized $\mu$-DWA $\tau = \langle \Sigma, K, \delta, \mu, F \rangle$ with $k := |K| \ge 2$ and $c := \lceil \log_2 k \rceil$. Let $V = \{0,\dots,N-1\} \times \{0,\dots,M-1\}$. For any integer $t \in \{1, \dots, NM - 1\}$, define the **time cut**
$$
\mathrm{Cut}(t) := \bigl\{ \{u, v\} \text{ adjacent in } V : t(u) \le t < t(v) \bigr\}.
$$
For any subset $A \subseteq V$ with $t^* := \max_{v \in A} t(v)$, define:
- $E_{\mathrm{in}}(A) := \bigl\{ (u, v) : u \in V \setminus A,\ v \in A,\ u \text{ adj. } v,\ t(u) < t(v) \bigr\}$,
- $E_{\mathrm{out}}(A) := \bigl\{ (u, v) : u \in A,\ v \in V \setminus A,\ u \text{ adj. } v,\ t(u) < t(v) \bigr\}$,
- $E_{\mathrm{fb}}(A) := \bigl\{ (u, v) \in E_{\mathrm{out}}(A) : t(v) < t^* \bigr\}$.

**Lemma 1 (Time-Cut Set-Membership Lemma).** Suppose $L \subseteq \Sigma^{++}$ and for some integer $R \ge 1$ and constant $m := \lceil R c \rceil + 1$ there exist $N, M$, a partition $V = A \sqcup B \sqcup F$, a fixed labeling of $F$, a family $\mathcal{W} \subseteq \Sigma^n$ of size $|\mathcal{W}| = 2^n$, and bijections identifying labelings of $A$ with subsets $S \in \binom{\mathcal{W}}{m}$ and labelings of $B$ with strings $w \in \mathcal{W}$ such that:
1. For all $S \in \binom{\mathcal{W}}{m}$ and $w \in \mathcal{W}$, the resulting picture $p(S, w)$ satisfies $p(S, w) \in L \iff w \in S$;
2. $t^* := \max_{v \in A} t(v) < \min_{v \in B} t(v)$;
3. $|\mathrm{Cut}(t^*)| \le R n$;
4. $\binom{2^n}{m} > k^{R n}$ (which holds for all $n$ sufficiently large relative to $k$ and $R$).

Then $L \notin \mathcal{L}(\mu\text{-DWA})$.

*Proof.* Because $\mu$ is blind, the head position $\mu(t^* + 1)$ and direction $d_{t^* + 1}$ depend only on $N, M, t^*$. Because $B$ is disjoint from $\{v \in V : t(v) \le t^*\}$, the colors assigned by $\tau$ to all edges in $\mathrm{Cut}(t^*)$ during steps $1, \dots, t^*$ form a tuple $\Phi(S) \in K^{\mathrm{Cut}(t^*)}$ depending only on $S$ (not on $w$). During steps $t^* + 1, \dots, NM$, every cell in $\{t > t^*\}$ reads from $\{t \le t^*\}$ only the colors on $\mathrm{Cut}(t^*)$, and $t^* < NM$ ensures the final tile $\mu(NM)$ lies in $\{t > t^*\}$. Thus $\tau$'s acceptance decision on $p(S, w)$ depends only on $(\Phi(S), w)$.

Since $|K^{\mathrm{Cut}(t^*)}| \le k^{Rn} < \binom{2^n}{m}$, by the pigeonhole principle there exist distinct $S_1, S_2 \in \binom{\mathcal{W}}{m}$ with $\Phi(S_1) = \Phi(S_2)$. Pick $w^* \in S_1 \setminus S_2$ (which exists because $|S_1| = |S_2| = m$ and $S_1 \neq S_2$). Then $p(S_1, w^*) \in L$ and $p(S_2, w^*) \notin L$, yet $\tau$ outputs the same decision on both, a contradiction. $\square$

*(Remark on condition 4: for $2^n \ge 2m$, $\binom{2^n}{m} \ge \frac{(2^n/2)^m}{m!} = \frac{2^{mn - m}}{m!}$, while $k^{Rn} \le 2^{Rcn}$. Since $m \ge Rc + 1$, we have $(m - Rc)n \ge n > m + \log_2(m!)$ for all $n > m + \log_2(m!)$.)*

**Lemma 2 ($E_{\mathrm{in}} / E_{\mathrm{fb}}$ Set-Membership Lemma).** Suppose $L \subseteq \Sigma^{++}$ and for $m := 2c + 3$ (a constant depending only on $k$) there exist $N, M$, a partition $V = A \sqcup B \sqcup F$, a fixed labeling of $F$, a family $\mathcal{W} \subseteq \Sigma^n$ of size $|\mathcal{W}| = 2^n$, and bijections identifying labelings of $A$ with $S \in \binom{\mathcal{W}}{m}$ and labelings of $B$ with $w \in \mathcal{W}$ such that:
1. $p(S, w) \in L \iff w \in S$ for all $S \in \binom{\mathcal{W}}{m}$, $w \in \mathcal{W}$;
2. $t^* := \max_{v \in A} t(v) < NM$;
3. $|E_{\mathrm{in}}(A)| \le m$, $|E_{\mathrm{fb}}(A)| \le m - 1$, and $|E_{\mathrm{out}}(A)| \le 2n + 2m$;
4. Setting $M_K := k^{m \cdot k^{m-1}}$ and $W_0 := \lceil 2^n / M_K \rceil$, we have $\binom{W_0}{m} > k^{2n + 2m}$ (which holds for all $n$ sufficiently large relative to $k$).

Then $L \notin \mathcal{L}(\mu\text{-DWA})$.

*Proof.* For each $w \in \mathcal{W}$ and each tuple $\gamma \in K^{E_{\mathrm{fb}}(A)}$, simulate the totalized automaton $\tau$ on the steps $\{t \in \{1, \dots, t^*\} : \mu(t) \in V \setminus A\}$ using the fixed labels on $F$ and $w$ on $B$: whenever a cell $\mu(t) \in V \setminus A$ has an already-colored edge shared with $A$, that edge necessarily lies in $E_{\mathrm{fb}}(A)$ (because $t(u) < t < t^*$), so we supply its color from $\gamma$; every other already-colored edge of $\mu(t)$ was colored at an earlier step $t' < t$ in $V \setminus A$ (or is `#`), so it is already uniquely determined. Since every edge $(u, v) \in E_{\mathrm{in}}(A)$ has $u \in V \setminus A$ and $t(u) < t(v) \le t^*$, this simulation outputs a well-defined tuple $\sigma_B(w)(\gamma) \in K^{E_{\mathrm{in}}(A)}$.

The number of functions $K^{E_{\mathrm{fb}}(A)} \to K^{E_{\mathrm{in}}(A)}$ is at most $k^{|E_{\mathrm{in}}(A)| \cdot k^{|E_{\mathrm{fb}}(A)|}} \le k^{m \cdot k^{m-1}} = M_K$. By the pigeonhole principle, there exist a function $\sigma^* : K^{E_{\mathrm{fb}}(A)} \to K^{E_{\mathrm{in}}(A)}$ and a subset $\mathcal{W}_0 \subseteq \mathcal{W}$ of size $|\mathcal{W}_0| \ge W_0 = \lceil 2^n / M_K \rceil$ such that $\sigma_B(w) = \sigma^*$ for all $w \in \mathcal{W}_0$.

Now fix any $S \in \binom{\mathcal{W}_0}{m}$ and any $w \in \mathcal{W}_0$. By induction on $t = 1, \dots, t^*$, every color assigned on $A$ (and in particular on all edges of $E_{\mathrm{out}}(A)$, which includes $E_{\mathrm{fb}}(A)$) in the true run of $\tau$ on $p(S, w)$ depends solely on $S$ and $\sigma^*$ (and the fixed labels on $F$), NOT on $w$:
- At step $t \le t^*$ with $v = \mu(t) \in A$, every already-colored edge of $v$ is either `#`, an internal edge from an earlier cell in $A$ (determined by $S, \sigma^*$ by induction), or an edge $e = (u, v) \in E_{\mathrm{in}}(A)$ colored at $t(u) < t$.
- Because $\sigma_B(w) = \sigma^*$, the color of $e$ equals $\sigma^*(\gamma(S, w))[e]$, and since $\tau$ runs causally, $\sigma^*(\gamma(S, w))[e]$ depends only on the restriction of $\gamma(S, w)$ to edges of $E_{\mathrm{fb}}(A)$ colored strictly before $t(u) < t$ — which are determined by $S, \sigma^*$ by the induction hypothesis.

Thus there is a well-defined map $\Phi : \binom{\mathcal{W}_0}{m} \to K^{E_{\mathrm{out}}(A)}$ such that for every $S \in \binom{\mathcal{W}_0}{m}$ and $w \in \mathcal{W}_0$, the actual colors placed on $E_{\mathrm{out}}(A)$ by $\tau$ on $p(S, w)$ equal $\Phi(S)$. Once $\Phi(S)$ is fixed, simulating $\tau$ on $\{t \in \{1, \dots, NM\} : \mu(t) \in V \setminus A\}$ with input $w$ on $B$ reads from $A$ only $\Phi(S)$ (since every edge from $A$ to $V \setminus A$ entering a cell of $V \setminus A$ lies in $E_{\mathrm{out}}(A)$). Because $t^* < NM$, the final tile $\mu(NM)$ lies in $V \setminus A$, so $\tau$'s acceptance decision depends solely on $(\Phi(S), w)$.

Since $|K^{E_{\mathrm{out}}(A)}| \le k^{2n + 2m} < \binom{W_0}{m} \le \binom{|\mathcal{W}_0|}{m}$, there exist distinct $S_1, S_2 \in \binom{\mathcal{W}_0}{m}$ with $\Phi(S_1) = \Phi(S_2)$. Choosing $w^* \in S_1 \setminus S_2$ gives $w^* \in \mathcal{W}_0$, $p(S_1, w^*) \in L$, and $p(S_2, w^*) \notin L$, yet $\tau$ makes the same decision on both — contradiction. $\square$

*(Remark on condition 4: for $n$ large enough that $W_0 \ge 2m$, $\binom{W_0}{m} \ge \frac{(W_0/2)^m}{m!} \ge \frac{2^{mn - m}}{m! \cdot M_K^m}$. Since $m = 2c + 3$ and $k^{2n + 2m} \le 2^{2cn + 2cm}$, the exponent gap is $3n - (m + \log_2(m!) + m \log_2 M_K + 2cm) > 0$ for all sufficiently large $n$.)*

*(Note: in applying Lemma 1 and Lemma 2 with a factor $N \ge C n$, $m$ depends only on $k$, so we simply take $N$ sufficiently large relative to $k$.)*

---

## 4. The Five Separating Languages and Complete Proof of Theorem 1

For each language below, we state its exact definition, construct an explicit deterministic $\mu$-DWA (with finite color set $K$, verified directly against the exact language definition on positive, negative, and single-cell-mutation test pictures in `verify.py`), and prove non-membership in the target classes via Lemma 1, Lemma 2, or a $1$-edge cut.

### 4.1. $L_{\mathrm{lft}} \in \mathcal{L}(\mathcal{S}\text{-DWA}) \setminus \bigl(\mathcal{L}(\mathcal{L}\text{-DWA}) \cup \mathcal{L}(\mathcal{U}\text{-DWA}) \cup \mathcal{L}(\mathcal{C}\text{-DWA})\bigr)$

**Definition.** $L_{\mathrm{lft}} \subseteq \{0,1\}^{++}$ is the set of binary pictures $p$ of size $N \times M$ with $N \ge 3$ odd and $M \ge 2$ such that there exists $c \in \{1, \dots, M-1\}$ with column $c$ equal to column $0$ (i.e., $p(r, c) = p(r, 0)$ for all $0 \le r < N$).

**Membership in $\mathcal{L}(\mathcal{S}\text{-DWA})$.** Let
$$
K = \{\#\} \cup \{(\mathrm{H}, 0, b_0, b_p, a) : b_0 \in \{0,1\},\ b_p \in \{0,1,-\},\ a \in \{0,1\}\} \cup \{(\mathrm{H}, 1)\}
$$
$$
\cup\ \{(\mathrm{V}, 0, \mu) : \mu \in \{0,1,-\}\} \cup \{(\mathrm{V}, 1, \mu, b) : \mu \in \{0,1,-\},\ b \in \{0,1\}\},
$$
so $|K| = 23$. By Lemma T1, $\mathcal{S}$ sweeps even rows $0, 2, \dots, N-1$ left-to-right and odd rows $1, 3, \dots, N-2$ right-to-left, ending at $(N-1, M-1)$ with $d = \mathrm{R}$ (since $N$ is odd; if $N$ is even, the head reaches the bottom-right corner with $d = \mathrm{D}$, where $\delta$ is undefined, rejecting).
- On even row $r = 0$: at $(0,0)$, broadcast $b_0 = p(0,0)$ rightward as $(\mathrm{H}, 0, b_0, -, 0)$ and emit $(\mathrm{V}, 0, -)$ downward. At $(0,c)$ ($c \ge 1$), emit $(\mathrm{V}, 0, [p(0,c) = b_0])$ downward and propagate $(\mathrm{H}, 0, b_0, -, 0)$ rightward (or `#` at $c = M-1$).
- On odd row $r$: moving leftward, propagate $(\mathrm{H}, 1)$ horizontally and copy the match flag $\mu$ from $\mathrm{U}$ together with the pixel $p(r,c)$ downward as $(\mathrm{V}, 1, \mu, p(r,c))$.
- On even row $r \ge 2$: at $(r,0)$ (identified by $\mu = -$ on $\mathrm{U}$), read $b_p = p(r-1,0)$ from $\mathrm{U}$ and $b_0 = p(r,0)$, and broadcast $(\mathrm{H}, 0, b_0, b_p, 0)$ rightward (emitting $(\mathrm{V}, 0, -)$ downward, or `#` on row $N-1$). At $(r,c)$ ($c \ge 1$), receive $(\mu', b')$ from $\mathrm{U}$, update $\mu := [\mu' = 1 \wedge b' = b_p \wedge p(r,c) = b_0]$, update $a_{\mathrm{new}} := [a = 1 \vee \mu = 1]$, emit $(\mathrm{V}, 0, \mu)$ downward (or `#` on row $N-1$), and emit $(\mathrm{H}, 0, b_0, b_p, a_{\mathrm{new}})$ rightward (or `#` at $c = M-1$).

By Definition 4.1, $\delta$ is not invoked at the final cell ($\Delta_A = \mathrm{Dirs}$), and $F \subset \Sigma_{4K}$ depends solely on the complete final tile. Take $F$ to be the set of all complete tiles $(a, (\mathrm{V}, 1, \mu', b'), (\mathrm{H}, 0, b_0, b_p, a_{\mathrm{ok}}), \#, \#)$ with $a \in \{0,1\}$, $\mu' \ne -$, and $a_{\mathrm{ok}} = 1 \lor (\mu' = 1 \land b' = b_p \land a = b_0)$. On odd $N$, $(N-1, M-1)$ has $D = \#$, $R = \#$, and this exact tile shape (accepting iff some $c \in \{1, \dots, M-1\}$ equals column $0$); on even $N$, $(N-1, 0)$ has $L = \#$ (not $(\mathrm{H}, 0, \dots)$), and on $1 \times M$ or $N \times 1$ at least one of $U, L$ is `#`, so all reject. Thus $L_{\mathrm{lft}} \in \mathcal{L}(\mathcal{S}\text{-DWA})$.

**Non-membership in $\mathcal{L}(\mathcal{L}\text{-DWA})$, $\mathcal{L}(\mathcal{U}\text{-DWA})$, $\mathcal{L}(\mathcal{C}\text{-DWA})$.** Given any totalized $\mu$-DWA ($\mu \in \{\mathcal{L}, \mathcal{U}, \mathcal{C}\}$) with $k = |K|$ colors, $c = \lceil \log_2 k \rceil$, set $m := 2c + 3$. Choose odd $N$ sufficiently large relative to $k$ with $N \ge 4m + 4$, set $q_1 := m$, $q_2 := N - m$, and $n := q_2 - q_1 = N - 2m \ge N/2$. Partition $V = A \sqcup B \sqcup F$ with:
- $A := [q_1 .. q_2 - 1] \times [N - m .. N - 1]$ (an $n \times m$ rectangle of $m$ column strings of length $n$),
- $B := [q_1 .. q_2 - 1] \times \{0\}$ (one column string of length $n$),
- $F := V \setminus (A \cup B)$, labeled $p(0, c') = 1$ for $c' \in \{1, \dots, N - m - 1\}$ and $0$ everywhere else.

For $\mathcal{W} = \{0,1\}^n$, every $S \in \binom{\mathcal{W}}{m}$ and $w \in \mathcal{W}$ yield a picture $p(S, w) \in \{0,1\}^{N \times N}$ where no column $c' \in \{1, \dots, N - m - 1\}$ can equal column $0$ (since $p(0, c') = 1 \neq 0 = p(0, 0)$), and columns $N-m..N-1$ agree with column $0$ outside $[q_1 .. q_2 - 1]$; thus $p(S, w) \in L_{\mathrm{lft}} \iff w \in S$.

By Lemma T2(3), Lemma T3 (remark), and Lemma T4, each of $\mathcal{L}, \mathcal{U}, \mathcal{C}$ traverses columns $N-1, N-2, \dots, N-m$ strictly monotonically across rows $[q_1 .. q_2 - 1]$ (alternating $\mathrm{D}, \mathrm{U}$ for $\mathcal{L}$; alternating $\mathrm{U}, \mathrm{D}$ for $\mathcal{U}$; all $\mathrm{U}$ for $\mathcal{C}$), and visits column $N - m - 1$ (and column $0$) strictly after $t^*(A) = \max_{v \in A} t(v)$. Hence:
- $t^*(A) < N^2$ (since column $0$ has $t > t^*(A)$ for $\mathcal{L}$, and column $N-m-1$ has $t > t^*(A)$ for $\mathcal{L}, \mathcal{U}, \mathcal{C}$);
- $|E_{\mathrm{in}}(A)| = m$ (exactly one entry edge at the start of each of the $m$ vertical passes through $A$);
- $|E_{\mathrm{fb}}(A)| = m - 1$ (exactly one exit edge between pass $j$ and pass $j+1$ for $0 \le j \le m-2$; the exit of the last pass $j = m-1$ goes to a cell with $t > t^*(A)$, and all left-side edges of column $N-m$ go to column $N-m-1$ with $t > t^*(A)$);
- $|E_{\mathrm{out}}(A)| \le n + 2m \le 2n + 2m$.

Lemma 2 yields $L_{\mathrm{lft}} \notin \mathcal{L}(\mathcal{L}\text{-DWA}) \cup \mathcal{L}(\mathcal{U}\text{-DWA}) \cup \mathcal{L}(\mathcal{C}\text{-DWA})$. $\square$

---

### 4.2. $L_{\mathrm{bot\text{-}wide}} \in \mathcal{L}(\mathcal{U}\text{-DWA}) \setminus \bigl(\mathcal{L}(\mathcal{S}\text{-DWA}) \cup \mathcal{L}(\mathcal{L}\text{-DWA}) \cup \mathcal{L}(\mathcal{C}\text{-DWA})\bigr)$

**Definition.** $L_{\mathrm{bot\text{-}wide}} \subseteq \{0,1,2\}^{++}$ is the set of pictures $p$ of size $N \times M$ with $N \ge 2$ even such that there exist integers $k_L \ge N$, $k_R \ge N - 1$ with $M - k_L - k_R \ge 1$ where:
- $p(r, c) = 2$ for all $0 \le r < N$ and all $c \in [0 .. k_L - 1] \cup [M - k_R .. M - 1]$;
- $p(r, c) \in \{0,1\}$ for all $0 \le r < N$ and all $c \in [k_L .. M - k_R - 1]$;
- there exists $r \in \{0, \dots, N - 2\}$ such that $p(r, k_L..M-k_R-1) = p(N-1, k_L..M-k_R-1)$.

**Membership in $\mathcal{L}(\mathcal{U}\text{-DWA})$.** Let
$$
K = \{\#, \mathrm{W}, \mathrm{WP}, (\mathrm{WP}, 0), (\mathrm{WP}, 1)\} \cup \{(\mathrm{V}, b, a) : b, a \in \{0,1\}\} \cup \{(\mathrm{H}, \rho, a) : \rho, a \in \{0,1\}\},
$$
so $|K| = 13$. On any picture accepted by the automaton (with accepting set $F \subset \Sigma_{4K}$ consisting of all complete tiles with label $2$, $U = \#$, $D = \mathrm{W}$, $L = \mathrm{W}$, and $R = (\mathrm{WP}, 1)$ or $R = (\mathrm{H}, \rho, a)$ with $\rho = 1 \lor a = 1$ — independent of $d$ per Definition 4.1, and distinguishing even $N$ [which ends moving $\mathrm{L}$ with $L = \mathrm{W}$] from odd $N$ [which ends moving $\mathrm{R}$ with $R = \mathrm{W}$]):
- Vertical edges carry $\mathrm{W}$ (or `#`) on label-$2$ cells and $(\mathrm{V}, b, a)$ (or `#`) on label-$\{0,1\}$ cells, forcing every column to be monochromatic in $\{2\}$ vs. $\{0,1\}$.
- Every turn ($d_{t+1} \neq d_t$) and the final cell (with $d = \mathrm{L}$ on the top border, forcing $N$ even) must have label $2$. Moreover, moving horizontally in the wings, $\mathrm{W}$ precedes entering $\{0,1\}$, $\mathrm{H}$ runs across $\{0,1\}$, and $\mathrm{WP}$ follows exiting $\{0,1\}$; a turn $\to \mathrm{U}$ requires $\mathrm{WP}$ (forbidding empty middle), a turn $\to \mathrm{D}$ requires $\mathrm{W}$ (at the top row's upper-wing U-turns). By Lemma T3, this holds iff $k_L \ge N$, $k_R \ge N - 1$, $M - k_L - k_R \ge 1$, and every row is in $2^+ \{0,1\}^+ 2^+$.
- Inside the middle $\{0,1\}$ block, $\mathcal{U}$ sweeps a pure bottom-to-top horizontal snake (row $N-1$ moving $\mathrm{R}$, row $N-2$ moving $\mathrm{L}$, ..., row $0$ moving $\mathrm{L}$). Row $N-1$ emits $(\mathrm{V}, p(N-1,c), 0)$ upward. Each row $r \le N-2$ enters from $\mathrm{W}$, picks up the accumulated flag $a$ from $\mathrm{D}$ (which came from the *last* $\{0,1\}$ cell of row $r+1$ directly below, since consecutive rows alternate direction!), computes the running prefix match $\rho$ against $b = p(N-1,c)$ along $(\mathrm{H}, \rho, a)$, and writes $(\mathrm{V}, b, [a=1 \vee \rho=1])$ upward. On row $0$ (moving $\mathrm{L}$), exiting $\{0,1\}$ sets $(\mathrm{WP}, [\rho=1 \vee a=1])$ (or if $M-k_L-k_R=1$ and $k_L = N$, the final cell $(0, N-1)$ reads $(\mathrm{H}, \rho, a)$ directly). The final tile accepts iff the accumulated match bit is $1$.

Conversely, every $p \in L_{\mathrm{bot\text{-}wide}}$ satisfies these invariants by Lemma T3 and is accepted. Hence $L_{\mathrm{bot\text{-}wide}} \in \mathcal{L}(\mathcal{U}\text{-DWA})$.

**Non-membership in $\mathcal{L}(\mathcal{S}\text{-DWA})$, $\mathcal{L}(\mathcal{L}\text{-DWA})$, $\mathcal{L}(\mathcal{C}\text{-DWA})$.** Given any totalized $\mu$-DWA ($\mu \in \{\mathcal{S}, \mathcal{L}, \mathcal{C}\}$) with $k = |K|$, $c = \lceil \log_2 k \rceil$, set $m := 9c + 2$ (for $\mathcal{S}, \mathcal{L}$) or $m := 2c + 3$ (for $\mathcal{C}$). Take even $N$ sufficiently large with $N \ge 2m + 2$, set $M := 3N$, $k_L = k_R := N$, and $n := N - 1$. Set $\mathcal{W} = \{0,1\}^n$ (encoding length-$N$ rows via $w \mapsto (w, 1) \in \{0,1\}^{N-1} \times \{1\}$). Partition $V = A \sqcup B \sqcup F$ with:
- $A := [0 .. m-1] \times [N .. 2N-1]$ (holding $S \in \binom{\mathcal{W}}{m}$ appended with $1$ in column $2N-1$),
- $B := \{N-1\} \times [N .. 2N-1]$ (holding $(w, 1)$),
- $F := V \setminus (A \cup B)$, labeled $2$ on columns $[0..N-1] \cup [2N..3N-1]$ and $0$ on $[m .. N-2] \times [N .. 2N-1]$.

Since every $(w, 1)$ ends with $1$ while every row in $[m..N-2]$ ends with $0$, we have $p(S, w) \in L_{\mathrm{bot\text{-}wide}} \iff w \in S$.
- **For $\mathcal{S}$:** by Lemma T1, $t^*(A) = m \cdot 3N$ (or $3Nm - N$ for odd $m$, finishing row $m-1$) $< (N-1)(3N) + 1 \le \min_{v \in B} t(v)$, and $|\mathrm{Cut}(t^*)| \le 3N + 1 \le 4N$ (one horizontal row cut plus at most one vertical step). Since $n = N - 1$, take $R = 5$ (so $|\mathrm{Cut}(t^*)| \le 4N \le 5n$ for $N \ge 5$, or directly $m = 5c + 1$); using $R = 5$ gives $m = 9c + 2 \ge 5c + 1$, so Lemma 1 yields $L_{\mathrm{bot\text{-}wide}} \notin \mathcal{L}(\mathcal{S}\text{-DWA})$.
- **For $\mathcal{L}$:** by Lemma T2, at $t^*(A)$ on row $m - 1$ (with $m - 1 < N - 1$), all visited cells lie in rows $[0 .. m - 1]$ and columns $[3N - m .. 3N - 1]$ (with row $m - 1$ traversed in columns $[N .. 2N - 1]$ strictly before row $N - 1$ is reached in those columns). Thus $t^*(A) < \min_{v \in B} t(v)$, and the boundary edges between visited and unvisited cells consist of at most $3N - m$ horizontal edges below rows $m - 2$ and $m - 1$, at most $N - m$ vertical edges left of column $3N - m$, and at most $3$ edges on row $m - 1$, giving $|\mathrm{Cut}(t^*)| \le 4N - 2m + 3 \le 4N \le 5n$ (for $N \ge 5$, since $m \ge 11$). Lemma 1 yields $L_{\mathrm{bot\text{-}wide}} \notin \mathcal{L}(\mathcal{L}\text{-DWA})$.
- **For $\mathcal{C}$:** by Lemma T4, rings $j = 0, \dots, m-1$ traverse rows $0, 1, \dots, m-1$ strictly right-to-left across columns $[N .. 2N-1]$. Thus $t^*(A) < 3N^2$ (the final ring ends at row $N/2 - 1 > m - 1$), $|E_{\mathrm{in}}(A)| = m$ (one entry edge per row from column $2N$), $|E_{\mathrm{fb}}(A)| = m - 1$ (one exit edge per row $0..m-2$ to column $N-1$, returning to the next ring before $t^*(A)$; row $m-1$'s left exit goes to $(m-1, N-1)$ after $t^*(A)$), and $|E_{\mathrm{out}}(A)| \le N + 2m = n + 1 + 2m \le 2n + 2m$. Lemma 2 yields $L_{\mathrm{bot\text{-}wide}} \notin \mathcal{L}(\mathcal{C}\text{-DWA})$. $\square$

---

### 4.3. $L_{\mathrm{top\text{-}wide}} \in \mathcal{L}(\mathcal{L}\text{-DWA}) \setminus \bigl(\mathcal{L}(\mathcal{U}\text{-DWA}) \cup \mathcal{L}(\mathcal{C}\text{-DWA})\bigr)$

**Definition.** $L_{\mathrm{top\text{-}wide}} \subseteq \{0,1,2\}^{++}$ is the set of pictures $p$ of size $N \times M$ with $N \ge 2$ even such that there exists $k \in \{1, \dots, M\}$ with $M - k \ge N - 1$ where:
- $p(r, c) \in \{0,1\}$ for all $0 \le r < N$ and $c \in [0 .. k - 1]$;
- $p(r, c) = 2$ for all $0 \le r < N$ and $c \in [k .. M - 1]$;
- there exists $r \in \{1, \dots, N - 1\}$ such that $p(r, 0..k-1) = p(0, 0..k-1)$.

**Membership in $\mathcal{L}(\mathcal{L}\text{-DWA})$.** Let
$$
K = \{\#, \mathrm{W}, \mathrm{WL}, \mathrm{WP}\} \cup \{(\mathrm{V}, b, a) : b, a \in \{0,1\}\} \cup \{(\mathrm{H}, \rho, a) : \rho, a \in \{0,1\}\},
$$
so $|K| = 12$, where $\mathrm{WL}$ marks leftward horizontal steps inside the label-$2$ wing (and $\mathrm{W}$ marks vertical or rightward label-$2$ edges). By Lemma T2(1), for $N$ even and $M - k \ge N - 1$, $\mathcal{L}$ scans $[0..N-1] \times [0..k-1]$ as a pure top-to-bottom horizontal snake ending at $(N-1, 0)$ with $d = \mathrm{L}$, and every turn outside column $0$ lies in columns $[k .. M-1]$ (label $2$). Vertical edge tags ($\mathrm{W}$ for $2$, $(\mathrm{V}, b, a)$ for $\{0,1\}$) enforce that each column is monochromatic in $\{2\}$ vs. $\{0,1\}$; horizontal transitions ($\mathrm{H} \to \mathrm{WP}$ going $\mathrm{R}$, $\mathrm{W}/\mathrm{WL} \to \mathrm{H}$ going $\mathrm{L}$, turns on $2$ with $\mathrm{R} \to \mathrm{D}$ requiring $\mathrm{WP}$) enforce every row is in $\{0,1\}^+ 2^+$; and the $d$-free accepting set $F \subset \Sigma_{4K}$ — consisting of complete tiles with label $a \in \{0,1\}$, $D = \#$, $L = \#$, $U = (\mathrm{V}, b, a_{\mathrm{ok}})$, and either $R = \mathrm{WL}$ (with $a_{\mathrm{ok}} = 1 \lor a = b$) or $R = (\mathrm{H}, \rho, a_{\mathrm{ok}})$ (with $a_{\mathrm{ok}} = 1 \lor (\rho = 1 \land a = b)$) — enforces $N$ even and $k \ge 1$ purely from the final tile (on odd $N$, $(N-1, 0)$ is entered either vertically from a $\mathrm{W}$-labeled neighbor or rightward from $(\mathrm{H},\dots)$ with $L \ne \#$, so $R \notin \{\mathrm{WL}, (\mathrm{H},\dots)\}$ or $L \ne \#$). Row $0$ writes $(\mathrm{V}, p(0,c), 0)$ downward; each row $r \ge 1$ tracks the running row-match $\rho$ against $b = p(0,c)$ and propagates the accumulated flag $a_{\mathrm{ok}}$ downward at the turn adjacent to column $0$ (even-to-odd transition via $\mathrm{D}$) or the exit adjacent to the right wing (odd-to-even transition via $\mathrm{V}$). Thus $L_{\mathrm{top\text{-}wide}} \in \mathcal{L}(\mathcal{L}\text{-DWA})$.

**Non-membership in $\mathcal{L}(\mathcal{U}\text{-DWA})$, $\mathcal{L}(\mathcal{C}\text{-DWA})$.** Given a totalized $\mu$-DWA ($\mu \in \{\mathcal{U}, \mathcal{C}\}$) with $k_c = |K|$, $c = \lceil \log_2 k_c \rceil$, set $m := 9c + 2$ (for $\mathcal{U}$) or $m := 2c + 3$ (for $\mathcal{C}$). Take even $N$ sufficiently large with $N \ge 4m + 4$, set $M := 2N$, $k := N$, $q_1 := m$, $q_2 := N - 1$, and $n := q_2 - q_1 = N - 1 - m \ge N/2$. Partition $V = A \sqcup B \sqcup F$ with:
- $A := [N - m .. N - 1] \times [q_1 .. q_2 - 1]$ (an $m \times n$ rectangle holding $S \in \binom{\mathcal{W}}{m}$, $\mathcal{W} = \{0,1\}^n$),
- $B := \{0\} \times [q_1 .. q_2 - 1]$ (holding $w \in \mathcal{W}$),
- $F := V \setminus (A \cup B)$, labeled $2$ on columns $[N .. 2N - 1]$, $1$ on $[1 .. N - m - 1] \times \{0\}$, and $0$ everywhere else.

Since $p(0, 0) = 0 = p(r, 0)$ for $r \in [N-m..N-1]$ while $p(r, 0) = 1$ for $r \in [1..N-m-1]$, we have $p(S, w) \in L_{\mathrm{top\text{-}wide}} \iff w \in S$.
- **For $\mathcal{U}$:** by Lemma T3, since $q_1 = m$ and $q_2 = N - 1 < 2N - m$, passes $0, 1, \dots, m - 1$ finish all of $A$ at time $t^*(A)$ strictly before row $0$ is visited in columns $[m .. 2N - 1 - m]$ (so $t^*(A) < \min_{v \in B} t(v)$). At step $t^*(A)$, every unvisited cell lies inside $[0 .. N - m] \times [m .. 2N - 1 - m]$ (plus at most one partial segment of row $N - m$), so $|\mathrm{Cut}(t^*)| \le 2(N - m) + (2N - 2m) + 3 = 4N - 4m + 3 \le 4N \le 8n$ (since $n \ge N/2$). Apply Lemma 1 with $R = 8$ (so $m = 9c + 2 \ge 8c + 1$). Hence $L_{\mathrm{top\text{-}wide}} \notin \mathcal{L}(\mathcal{U}\text{-DWA})$.
- **For $\mathcal{C}$:** by Lemma T4, rings $j = 0, \dots, m-1$ traverse rows $N-1, N-2, \dots, N-m$ strictly left-to-right across $[q_1 .. q_2 - 1]$. Thus $t^*(A) < 2N^2$, $|E_{\mathrm{in}}(A)| = m$ (one edge per row from column $q_1 - 1$), $|E_{\mathrm{fb}}(A)| = m - 1$ (one edge per row $N-1..N-m+1$ exiting to column $q_2$ and returning to the next ring before $t^*(A)$; row $N-m$'s right exit leads to $(N-m, q_2)$ after $t^*(A)$), and $|E_{\mathrm{out}}(A)| = n + 2m \le 2n + 2m$. Lemma 2 yields $L_{\mathrm{top\text{-}wide}} \notin \mathcal{L}(\mathcal{C}\text{-DWA})$. $\square$

---

### 4.4. $L_{\mathrm{mid\text{-}dup}} \in \mathcal{L}(\mathcal{C}\text{-DWA}) \setminus \bigl(\mathcal{L}(\mathcal{S}\text{-DWA}) \cup \mathcal{L}(\mathcal{L}\text{-DWA}) \cup \mathcal{L}(\mathcal{U}\text{-DWA})\bigr)$

**Definition.** $L_{\mathrm{mid\text{-}dup}} \subseteq \{0,1,2,3\}^{++}$ is the set of pictures $p$ of size $N \times M$ with $N \ge 6$ even such that there exist integers $k_L \ge N/2 + 1$, $k_R \ge N/2$ with $M - k_L - k_R \ge 1$ where:
- $p(r, c) = 2$ for all $0 \le r < N$ and $c \in [0 .. k_L - 1] \cup [M - k_R .. M - 1]$;
- $p(N/2 - 1, c) = 3$ for all $c \in [k_L .. M - k_R - 1]$;
- $p(r, c) \in \{0,1\}$ for all $r \neq N/2 - 1$ and $c \in [k_L .. M - k_R - 1]$;
- there exists $r \in [1 .. N/2 - 2]$ with $p(r, k_L..M-k_R-1) = p(0, k_L..M-k_R-1)$, AND there exists $r' \in [N/2 .. N - 2]$ with $p(r', k_L..M-k_R-1) = p(N-1, k_L..M-k_R-1)$.

**Membership in $\mathcal{L}(\mathcal{C}\text{-DWA})$.** Let
$$
K = \{\#\} \cup \{(\mathrm{W}, s_t, s_b), (\mathrm{WP}, s_t, s_b), (\mathrm{H}, \mathrm{S}, s_t, s_b) : s_t, s_b \in \{0,1\}\}
$$
$$
\cup\ \{(\mathrm{H}, \sigma, \rho, s_t, s_b) : \sigma \in \{\mathrm{B},\mathrm{T}\},\ \rho, s_t, s_b \in \{0,1\}\} \cup \{(\mathrm{VB}, b), (\mathrm{VT}, b) : b \in \{0,1\}\},
$$
so $|K| = 33$. By Lemma T4, on $N \ge 6$ even with $k_L \ge N/2 + 1$, $k_R \ge N/2$, $M - k_L - k_R \ge 1$, every turn and the final cell $(N/2 - 1, N/2)$ (with $d = \mathrm{L}$) lie in the $2$-wings; the bottom half ($r = N-1, N-2, \dots, N/2$) is traversed left-to-right in that order; the top half ($r = 0, 1, \dots, N/2 - 2$) is traversed right-to-left in that order; and row $N/2 - 1$ (moving $\mathrm{L}$) is the unique middle row where both $\mathrm{U}$ and $\mathrm{D}$ are already colored (on odd $N$, the unique such row is traversed with $d = \mathrm{R}$, rejecting label $3$; on $N = 4$, no row $r \in [1 .. N/2 - 2]$ exists, so $s_t$ stays $0$).
- Vertical edges enforce strict column uniformity: $\mathrm{W}/\mathrm{WP}$ for $2$, $(\mathrm{VB}, b)$ for bottom-half $\{0,1\}$ (carrying $b = p(N-1,c)$ upward), $(\mathrm{VT}, b)$ for top-half $\{0,1\}$ (carrying $b = p(0,c)$ downward), and label $3$ requires $(\mathrm{VT}, \cdot)$ on $\mathrm{U}$ and $(\mathrm{VB}, \cdot)$ on $\mathrm{D}$ with $d = \mathrm{L}$.
- **Crucially, to avoid prefix-match leaks between consecutive same-direction rows**, the two cumulative match flags $(s_t, s_b) \in \{0,1\}^2$ are carried around the $2$-wing spiral: each row $r$ in the bottom (resp. top) half computes only the full-row match $\rho$ along $(\mathrm{H}, \mathrm{B}/\mathrm{T}, \rho, s_t, s_b)$, and only when exiting the middle block into the right (resp. left) $2$-wing is $s_b$ (resp. $s_t$) OR-ed with $\rho$ and forwarded as $(\mathrm{WP}, s_t, s_b)$ around the corner into $(\mathrm{W}, s_t, s_b)$ for the next ring. (Vertical wing edges pass $(s_t, s_b)$ unchanged; horizontal wing edges write dummy $(\mathrm{W}, 0, 0)$ on $\mathrm{U}/\mathrm{D}$ since no vertical corner reads $(s_t, s_b)$ from a horizontal segment.)
- On the separator row $N/2 - 1$ (all $3$s, moving $\mathrm{L}$), $(s_t, s_b)$ is forwarded unchanged as $(\mathrm{H}, \mathrm{S}, s_t, s_b)$ to the left wing and into the final cell $(N/2 - 1, N/2)$. The $d$-free accepting set $F \subset \Sigma_{4K}$ consists of all complete tiles with label $2$, $U, D \in \{(\mathrm{W},\cdot,\cdot), (\mathrm{WP},\cdot,\cdot)\}$, $L = (\mathrm{W}, s'_t, s'_b)$, and either $R = (\mathrm{WP}, 1, 1)$ or $R = (\mathrm{H}, \mathrm{S}, 1, 1)$ (distinguishing even $N$, which ends moving $\mathrm{L}$ with $L = (\mathrm{W}, \cdot, \cdot)$, from odd $N$, which ends moving $\mathrm{R}$ with $R = (\mathrm{W}, \cdot, \cdot)$). Thus $L_{\mathrm{mid\text{-}dup}} \in \mathcal{L}(\mathcal{C}\text{-DWA})$.

**Non-membership in $\mathcal{L}(\mathcal{S}\text{-DWA})$, $\mathcal{L}(\mathcal{L}\text{-DWA})$, $\mathcal{L}(\mathcal{U}\text{-DWA})$.** Given a totalized $\mu$-DWA ($\mu \in \{\mathcal{S}, \mathcal{L}, \mathcal{U}\}$) with $k = |K|$, $c = \lceil \log_2 k \rceil$, set $m := 9c + 2$. Take even $N$ sufficiently large with $N \ge 4m + 6$, set $M := 3N$, $k_L = k_R := N$, and $n := N - 1$, $\mathcal{W} = \{0,1\}^n$ (mapped to $(w, 1) \in \{0,1\}^{N-1} \times \{1\}$). In all cases, row $N/2 - 1$ on $[N..2N-1]$ is all $3$s and columns $[0..N-1] \cup [2N..3N-1]$ are all $2$s.
- **For $\mathcal{S}$ and $\mathcal{L}$ (bottom half):** fix all top-half middle rows $[0..N/2-2] \times [N..2N-1]$ to $1$ (so the top-half condition always holds). Let $A := [N/2 .. N/2 + m - 1] \times [N .. 2N - 1]$ (holding $S \in \binom{\mathcal{W}}{m}$ appended with $1$), $B := \{N-1\} \times [N .. 2N - 1]$ (holding $(w, 1)$), and set remaining bottom-half rows $[N/2 + m .. N - 2] \times [N .. 2N - 1]$ to $0$. Then $p(S, w) \in L_{\mathrm{mid\text{-}dup}} \iff w \in S$.
  - For $\mathcal{S}$ (Lemma T1): $t^*(A) < \min_{v \in B} t(v)$ (since $N/2 + m - 1 < N - 1$) and $|\mathrm{Cut}(t^*)| \le 3N + 1 \le 4N \le 5n$.
  - For $\mathcal{L}$ (Lemma T2): setting $r_{\mathrm{last}} := N/2 + m - 1 < N - 1$, layer $r_{\mathrm{last}}$ finishes $A$ strictly before row $N-1$ is reached in columns $[N .. 2N-1]$ (so $t^*(A) < \min_{v \in B} t(v)$), and the boundary between visited and unvisited cells has size at most $4N - 2 r_{\mathrm{last}} + 3 \le 4N \le 5n$ (since $r_{\mathrm{last}} \ge 2$).
  Applying Lemma 1 with $R = 5$ (since $m = 9c + 2 \ge 5c + 1$) gives $L_{\mathrm{mid\text{-}dup}} \notin \mathcal{L}(\mathcal{S}\text{-DWA}) \cup \mathcal{L}(\mathcal{L}\text{-DWA})$.
- **For $\mathcal{U}$ (top half):** fix all bottom-half middle rows $[N/2 .. N - 1] \times [N .. 2N - 1]$ to $1$ (so the bottom-half condition always holds). Let $A := [1 .. m] \times [N .. 2N - 1]$ (holding $S$ appended with $1$), $B := \{0\} \times [N .. 2N - 1]$ (holding $(w, 1)$), and set remaining top-half rows $[m + 1 .. N/2 - 2] \times [N .. 2N - 1]$ to $0$. Then $p(S, w) \in L_{\mathrm{mid\text{-}dup}} \iff w \in S$. By Lemma T3, $\mathcal{U}$ visits all of rows $1 .. N-1$ in columns $[N .. 2N-1]$ before returning right-to-left along row $0$ from $(0, 2N + 1)$ to $(0, N - 1)$. Specifically, at $t^*(A)$ (when row $1$ finishes columns $[N .. 2N-1]$), the only unvisited cells lie in rows $0$ and $1$ within columns $[N - 2 .. 2N + 1]$ (at most $N + 4$ cells across row $0$), so $t^*(A) < \min_{v \in B} t(v)$ and $|\mathrm{Cut}(t^*)| \le N + 8 \le 4N \le 5n$. Lemma 1 yields $L_{\mathrm{mid\text{-}dup}} \notin \mathcal{L}(\mathcal{U}\text{-DWA})$. $\square$

---

### 4.5. $L_{\mathrm{bht}} \in \mathcal{L}(\mathcal{L}\text{-DWA}) \setminus \mathcal{L}(\mathcal{S}\text{-DWA})$

**Definition.** $L_{\mathrm{bht}} \subseteq \{0,1,2,3\}^{++}$ is the set of pictures $p$ of size $N \times M$ with $M = 2h + 1$, $h \ge 2$ even (i.e., $M \ge 5$ and $M \equiv 1 \pmod 4$), such that there exists $r_0 \ge M - 1$ with $N - r_0 \ge h + 1$ where:
- $p(i, j) = 2$ for all $0 \le i < r_0$ and all $0 \le j < M$;
- for all $r_0 \le i < N$, $p(i, h) = 3$ and $p(i, j) \in \{0,1\}$ for all $j \neq h$;
- the bottom row is a marked palindrome: $p(N-1, h + 1 .. M - 1) = p(N-1, 0 .. h - 1)^R$ (i.e., $p(N-1, j) = p(N-1, M - 1 - j)$ for all $0 \le j < h$).

**Membership in $\mathcal{L}(\mathcal{L}\text{-DWA})$.** Let
$$
K = \{\#, \mathrm{W}, \mathrm{VR}, \mathrm{VUL}\} \cup \{(\mathrm{H}, \phi, x) : \phi \in \{\mathrm{R}, \mathrm{L}\},\ x \in \{0,1,-\}\}
$$
$$
\cup\ \{(\mathrm{VM}, c_1) : c_1 \in \{0,1,-\}\} \cup \{(\mathrm{VL}, c_1, c_2), (\mathrm{VU}, c_1, c_2) : c_1, c_2 \in \{0,1,-\}\},
$$
so $|K| = 31$. By Lemma T2(2), for $M = 2h + 1$ odd ($h$ even) and $r_0 \ge M - 1$, $\mathcal{L}$ visits all turns (other than bottom $\mathrm{U}$-column entries) inside rows $[0 .. r_0 - 1]$ (label $2$) and sweeps the bottom region $[r_0 .. N - 1] \times [0 .. M - 1]$ as a pure right-to-left vertical column snake: columns $M-1, M-3, \dots, 0$ move $\mathrm{D}$ and columns $M-2, M-4, \dots, 1$ move $\mathrm{U}$, terminating at $(N-1, 0)$ with $d = \mathrm{D}$. (If $h$ is odd, column $0$ moves $\mathrm{U}$ and ends at row $0$, rejecting.)

Write row offset from the bottom as $r' := N - 1 - i \in \{0, \dots, N - 1 - r_0\}$ and let $w_j := p(N-1, M-1-j)$ for $0 \le j < h$. The automaton shifts $w_j$ strictly upward in the right half ($c > h$) and strictly downward in the left half ($c < h$) using constant-size ($2$-bit) vertical buffers:
- **Right half (phase $\mathrm{R}$, columns $c = M-1, M-2, \dots, h+1$):**
  - On $\mathrm{D}$ columns ($c = M-1, M-3, \dots, h+1$): pass incoming horizontal bit $x$ straight left (or emit $p(N-1, c)$ at $r' = 0$, requiring $x = -$ if $c < M-1$); emit $\mathrm{VR}$ downward.
  - On $\mathrm{U}$ columns ($c = M-2, M-4, \dots, h+2$): maintain a $2$-bit upward shift register $(\mathrm{VU}, b_1, b_2)$ initialized at $r' = 0$ (entered from $\mathrm{L}$) to $(b_1, b_2) = (x, p(N-1, c))$ while emitting $-$ left; at $r' \ge 1$, emit $b_2$ left and update $(b_1, b_2) \leftarrow (x, b_1)$.
  By induction on $s = 0, 1, \dots, h/2 - 1$, column $c = M - 1 - 2s$ ($\mathrm{D}$) emits $w_j$ at height $r' = 2s - j$ for $0 \le j \le 2s$ (and $-$ elsewhere), and column $c = M - 2 - 2s$ ($\mathrm{U}$) emits $w_j$ at height $r' = 2s + 2 - j$ for $0 \le j \le 2s + 1$ (and $-$ elsewhere). In particular, column $h+1$ ($\mathrm{U}$, $s = h/2 - 1$) emits $w_j$ at height $r' = h - j$ for $0 \le j \le h - 1$, reaching maximum height $r' = h$. Entering the top label-$2$ wing from a $\mathrm{U}$ column requires $(\mathrm{VU}, -, -)$, which holds **if and only if** $N - r_0 \ge h + 1$ (since $w_0$ is emitted at $r' = h$, clearing both buffer slots before row $r_0 - 1$ iff $N - 1 - r_0 \ge h$).
- **Middle column $c = h$ (label $3$, $\mathrm{D}$, switches phase $\mathrm{R} \to \mathrm{L}$):** uses a $1$-bit downward shift register $(\mathrm{VM}, c_1)$, emitting $c_1$ left (initially $-$ at row $r_0$) and updating $c_1 \leftarrow x$; at $r' = 0$, requires $x = -$. Thus column $h$ emits $w_j$ at height $r' = h - 1 - j$ for $0 \le j \le h - 1$.
- **Left half (phase $\mathrm{L}$, columns $c = h-1, h-2, \dots, 0$):**
  - On $\mathrm{U}$ columns ($c = h-1, h-3, \dots, 1$): at $r' = 0$ (entered from $\mathrm{L}$), check $x = p(N-1, c)$ and emit $-$ left with $\mathrm{VUL}$ upward; at $r' \ge 1$, pass $x$ straight left.
  - On interior $\mathrm{D}$ columns ($c = h-2, h-4, \dots, 2$): maintain a $2$-bit downward shift register $(\mathrm{VL}, c_1, c_2)$ initialized to $(-,-)$ at row $r_0$, emitting $c_2$ left and updating $(c_1, c_2) \leftarrow (x, c_1)$; at $r' = 0$, require $x = -$ and check $c_1 = p(N-1, c)$.
  - On column $0$ ($\mathrm{D}$, $L = \#$): shift downward by $1$ only, requiring $c_1 = -$ and $c_2 = -$ on every non-bottom row (so no bit is ever discarded) and $x = -$ at $r' = 0$. The $d$-free accepting set $F \subset \Sigma_{4K}$ consists of all complete tiles with label $a \in \{0,1\}$, $D = \#$, $L = \#$, $R = (\mathrm{H}, \mathrm{L}, -)$, and $U = (\mathrm{VL}, a, -)$, accepting iff $p(N-1, 0) = w_0$ (and forcing $h_R = h_L$, hence $M = 2h + 1 \equiv 1 \pmod 4$).
  By induction, column $h - 1 - 2s$ ($\mathrm{U}$) checks $p(N-1, h-1-2s) = w_{h-1-2s}$ and emits $w_j$ at $r' = h - 1 - 2s - j$ for $0 \le j < h - 1 - 2s$; column $h - 2 - 2s$ ($\mathrm{D}$, $c > 0$) checks $p(N-1, h-2-2s) = w_{h-2-2s}$ and emits $w_j$ at $r' = h - 3 - 2s - j$ for $0 \le j < h - 2 - 2s$; finally column $0$ receives $w_0$ at $r' = 1$, shifts it to $r' = 0$, and accepts iff $p(N-1, 0) = w_0$.

Note that label $2$ is allowed only above row $r_0$ (cannot touch bottom border or `end`), label $3$ is enforced on the entire column $h$ below row $r_0$ (and nowhere else), and labels $\{0,1\}$ appear on all other bottom-region cells. Hence $L_{\mathrm{bht}} \in \mathcal{L}(\mathcal{L}\text{-DWA})$.

**Non-membership in $\mathcal{L}(\mathcal{S}\text{-DWA})$.** Suppose for contradiction that a totalized $\mathcal{S}$-DWA $\tau = \langle \{0,1,2,3\}, K, \delta, \mathcal{S}, F \rangle$ recognizes $L_{\mathrm{bht}}$. Choose even $h \ge 2$ with $2^h > |K|$, and set $M := 2h + 1$, $r_0 := M$, $N := 2M$ (so $r_0 \ge M - 1$ and $N - r_0 = M = 2h + 1 \ge h + 1$). For any $u, w \in \{0,1\}^h$, let $p(u, w) \in \{0,1,2,3\}^{N \times M}$ have rows $0..r_0-1$ equal to $2$, rows $r_0..N-2$ equal to $3$ in column $h$ and $0$ elsewhere, and row $N-1$ equal to $u \cdot 3 \cdot w$. Then $p(u, w) \in L_{\mathrm{bht}} \iff u = w^R$.

By Lemma T1, $\mathcal{S}$ visits all of rows $0..N-2$ (which are identical for all $u, w$) strictly before row $N-1$, and then traverses row $N-1$ strictly right-to-left: $(N-1, M-1) \to \dots \to (N-1, h) \to (N-1, h-1) \to \dots \to (N-1, 0)$. For each $w \in \{0,1\}^h$, let $\kappa(w) \in K$ be the color placed on the left edge of $(N-1, h)$ (which depends only on $w$ and the fixed rows $0..N-2$, not on $u$). Since $2^h > |K|$, there exist $w_1 \neq w_2 \in \{0,1\}^h$ with $\kappa(w_1) = \kappa(w_2)$. Then the computation of $\tau$ on cells $(N-1, h-1) \to \dots \to (N-1, 0)$ receives identical colors from row $N-2$ and identical color $\kappa(w_1) = \kappa(w_2)$ from $(N-1, h)$ on both $p(w_1^R, w_1)$ and $p(w_1^R, w_2)$, hence terminates with the exact same tile at $(N-1, 0)$. Yet $p(w_1^R, w_1) \in L_{\mathrm{bht}}$ and $p(w_1^R, w_2) \notin L_{\mathrm{bht}}$, a contradiction. Thus $L_{\mathrm{bht}} \notin \mathcal{L}(\mathcal{S}\text{-DWA})$. $\square$

---

## 5. Summary of All 12 Pairwise Non-Inclusions

| Ordered pair | Separating language | Membership proof | Non-membership proof |
| :--- | :--- | :--- | :--- |
| $\mathcal{L}(\mathcal{S}\text{-DWA}) \not\subseteq \mathcal{L}(\mathcal{L}\text{-DWA})$ | $L_{\mathrm{lft}}$ | §4.1 (`|K|=23`) | §4.1 + Lemma 2 ($|E_{\mathrm{in}}|=m, |E_{\mathrm{fb}}|=m-1$) |
| $\mathcal{L}(\mathcal{S}\text{-DWA}) \not\subseteq \mathcal{L}(\mathcal{U}\text{-DWA})$ | $L_{\mathrm{lft}}$ | §4.1 (`|K|=23`) | §4.1 + Lemma 2 ($|E_{\mathrm{in}}|=m, |E_{\mathrm{fb}}|=m-1$) |
| $\mathcal{L}(\mathcal{S}\text{-DWA}) \not\subseteq \mathcal{L}(\mathcal{C}\text{-DWA})$ | $L_{\mathrm{lft}}$ | §4.1 (`|K|=23`) | §4.1 + Lemma 2 ($|E_{\mathrm{in}}|=m, |E_{\mathrm{fb}}|=m-1$) |
| $\mathcal{L}(\mathcal{L}\text{-DWA}) \not\subseteq \mathcal{L}(\mathcal{S}\text{-DWA})$ | $L_{\mathrm{bht}}$ | §4.5 (`|K|=31`) | §4.5 ($1$-edge cut) |
| $\mathcal{L}(\mathcal{L}\text{-DWA}) \not\subseteq \mathcal{L}(\mathcal{U}\text{-DWA})$ | $L_{\mathrm{top\text{-}wide}}$ | §4.3 (`|K|=12`) | §4.3 + Lemma 1 ($|\mathrm{Cut}(t^*)| \le 4N$) |
| $\mathcal{L}(\mathcal{L}\text{-DWA}) \not\subseteq \mathcal{L}(\mathcal{C}\text{-DWA})$ | $L_{\mathrm{top\text{-}wide}}$ | §4.3 (`|K|=12`) | §4.3 + Lemma 2 ($|E_{\mathrm{in}}|=m, |E_{\mathrm{fb}}|=m-1$) |
| $\mathcal{L}(\mathcal{U}\text{-DWA}) \not\subseteq \mathcal{L}(\mathcal{S}\text{-DWA})$ | $L_{\mathrm{bot\text{-}wide}}$ | §4.2 (`|K|=13`) | §4.2 + Lemma 1 ($|\mathrm{Cut}(t^*)| \le 3N+1$) |
| $\mathcal{L}(\mathcal{U}\text{-DWA}) \not\subseteq \mathcal{L}(\mathcal{L}\text{-DWA})$ | $L_{\mathrm{bot\text{-}wide}}$ | §4.2 (`|K|=13`) | §4.2 + Lemma 1 ($|\mathrm{Cut}(t^*)| \le 4N$) |
| $\mathcal{L}(\mathcal{U}\text{-DWA}) \not\subseteq \mathcal{L}(\mathcal{C}\text{-DWA})$ | $L_{\mathrm{bot\text{-}wide}}$ | §4.2 (`|K|=13`) | §4.2 + Lemma 2 ($|E_{\mathrm{in}}|=m, |E_{\mathrm{fb}}|=m-1$) |
| $\mathcal{L}(\mathcal{C}\text{-DWA}) \not\subseteq \mathcal{L}(\mathcal{S}\text{-DWA})$ | $L_{\mathrm{mid\text{-}dup}}$ | §4.4 (`|K|=33`) | §4.4 + Lemma 1 ($|\mathrm{Cut}(t^*)| \le 3N+1$) |
| $\mathcal{L}(\mathcal{C}\text{-DWA}) \not\subseteq \mathcal{L}(\mathcal{L}\text{-DWA})$ | $L_{\mathrm{mid\text{-}dup}}$ | §4.4 (`|K|=33`) | §4.4 + Lemma 1 ($|\mathrm{Cut}(t^*)| \le 4N$) |
| $\mathcal{L}(\mathcal{C}\text{-DWA}) \not\subseteq \mathcal{L}(\mathcal{U}\text{-DWA})$ | $L_{\mathrm{mid\text{-}dup}}$ | §4.4 (`|K|=33`) | §4.4 + Lemma 1 ($|\mathrm{Cut}(t^*)| \le N+8$) |

---

## Scope and Non-Claims

- This proof completely resolves Open Problem #2 of Lonati and Pradella (*DMTCS* **12:4**, 2010, §6, p. 92) for the four fixed-orientation canonical polite scanning strategies $\mathcal{S}, \mathcal{L}, \mathcal{U}, \mathcal{C}$ of Figure 3(a–d) (and equivalently $\mathcal{S}, \mathcal{J}, \mathcal{U}, \mathcal{C}$ of *RAIRO Theor. Inform. Appl.* **45:1**, 2011, Fig. 2 & Examples 3.7, 4.2), showing all four classes $\mathcal{L}(\mu\text{-DWA})$ are pairwise incomparable.
- We do **not** claim to resolve Open Problem #1 (`Scan-DREC` vs. `UREC`), Open Problem #3 (`Scan-DREC` vs. deterministic 4-way automata), or relations among all dihedral/rotational closures of $\mathcal{L}(\mathcal{L}\text{-DWA})$, $\mathcal{L}(\mathcal{U}\text{-DWA})$, `Snake-DREC`, and $\mathcal{L}(\mathcal{C}\text{-DWA})$.
- We do **not** classify all finite completions of Figure 3(b, c) beyond the canonical nested L-like ($\eta_{\mathcal{L}}$) and nested U-like ($\eta_{\mathcal{U}}$) strategies (e.g., completions that revert to a spiral, snake, or vertical snake after a finite bootstrap).
- This proof is not externally peer-reviewed and has not been formalized in Lean 4; `verify.py` performs exact pure-integer simulation and cut verification over finite test families (`STRATEGIES_OK`, `DWAS_OK`, `CUTS_OK`).
