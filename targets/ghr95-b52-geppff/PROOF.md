# Proof: `GEPPFF` (`GHR95 B.5.2`) is $\mathsf{P}$-Complete over Every Finite Field $\mathbb{F}_q$

- **Target:** `targets/ghr95-b52-geppff` (`GHR95` Appendix B, Problem **B.5.2**, p. 229; posed by Allan Borodin, 1991 — **35 years open**; listed `open` in `yancouto/p-completeness-compendium`).
- **Result:** **$\mathsf{GEPPFF}$ is $\mathsf{P}$-complete under logspace many-one ($\le_m^{\mathsf{L}}$) reductions over every finite field $\mathbb{F}_q$** (fixed or given in input, prime or prime power — in fact, the constructed matrix has entries strictly in $\{0, 1\}$, and the exact same reduction also holds over $\mathbb{Q}, \mathbb{R}, \mathbb{C}$).
- **Exact pivoting convention:** Standard column-by-column Gaussian elimination with partial pivoting (`for k = 0, ..., n - 1`: let $i \ge k$ be the smallest row index achieving the maximum pivot magnitude among nonzero entries in $A[k..n-1, k]$; if no nonzero exists, skip column $k$; otherwise swap rows $k$ and $i$ and subtract $(A[j, k]/A[k, k]) \cdot \mathrm{row}_k$ from every row $j > k$). Because every matrix entry throughout the entire elimination stays in $\{0, 1, -1\}$ (and every nonzero pivot tie occurs strictly among $+1$ entries), **all three** standard partial-pivoting rules — (i) `first_nonzero` (standard finite-field partial pivoting), (ii) `max_residue` over $\mathbb{F}_p$ ($0 < 1 < \dots < p-1$, breaking ties by smallest row index), and (iii) `max_abs` (symmetric representatives in $(-p/2, p/2]$, or standard $|\cdot|$ over $\mathbb{Q}, \mathbb{R}, \mathbb{C}$, breaking ties by smallest row index) — execute the **exact same sequence of row swaps and row operations**!
- **Exact query invariance:** The final output column $l$ satisfies the query *"smallest row index in the $l$th column that is nonzero"* with answer **$s_{\mathrm{out}} + 3$ iff $C(x) = 0$** and **$s_{\mathrm{out}} + 4$ iff $C(x) = 1$** under **both** (a) the post-elimination upper-triangular matrix $U$ and (b) the pre-pivot matrix $A^{(l)}$ at step $l$ (with zero ambiguity and guaranteed existence of a nonzero entry in column $l$).
- **Scope caveat (transparent):** On the $n \times n$ matrix $A$ (Theorem 1), because `AND` and `FANOUT-NOT` introduce zero columns during elimination, we use the standard column-indexed loop $k = 0, \dots, n - 1$ (searching rows $i \ge k$ and skipping column $k$ when $A[k..n-1, k] = 0$, matching Vavasis 1989), under which all three pivoting rules (`first_nonzero`, `max_residue`, `max_abs`) coincide identically. **Corollary 2 (§4.1)** embeds $A$ into the $2n \times 2n$ unimodular matrix $M = \begin{pmatrix} A & I_n \\ I_n & 0 \end{pmatrix}$ ($\det(M) = (-1)^n \ne 0$, **zero skipped columns**), so column-indexed GEPP, separate pivot-row rank-cursor GEPP ($r \equiv k$), and $PM = LU$ all coincide identically under canonical `first_nonzero` pivoting over every field $\mathbb{F}$ (only `max_residue` over $p \ge 3$ on unimodular $M$ remains noted in §5).

---

## 1. Theorem Statement

**Theorem 1.** Let $\mathbb{F}$ be any field (in particular, any finite field $\mathbb{F}_q$, whether fixed — such as $\mathbb{F}_2$ — or supplied as part of the input). The decision version of $\mathsf{GEPPFF}$ over $\mathbb{F}$ (determining the smallest nonzero row index in column $l$ when GEPP is performed on an input matrix $A \in \{0, 1\}^{n \times n}$ over $\mathbb{F}$) is $\mathsf{P}$-complete under $\le_m^{\mathsf{L}}$ reductions.

*(Membership in $\mathsf{P}$ is immediate: Gaussian elimination with partial pivoting over $\mathbb{F}_q$ performs $O(n^3)$ field operations in $\mathrm{poly}(n, \log q)$ time; for fixed $\mathbb{F}_q$, each entry fits in $O(\log q)$ bits.)*

---

## 2. The Block-Diagonal Wire Invariant

We reduce from the $\mathsf{P}$-complete **Monotone/General Circuit Value Problem** ($\mathsf{CVP}$) on a topologically ordered Boolean circuit $C$ with input bits $x_1, \dots, x_m \in \{0, 1\}$ and gates of type `INPUT`, `NOT`, `AND` (converting `OR(a, b) = NOT(AND(NOT(a), NOT(b)))` and expanding every wire of fanout $d > 1$ into a binary fanout tree in logspace using $d - 1$ `FANOUT-NOT` + `NOT` pairs). Thus we may assume every wire $w$ in $C$ has **fanout exactly $1$** (except the unique output wire $w_{\mathrm{out}}$, which feeds the output probe).

Our reduction emits an $n \times n$ matrix $A \in \{0, 1\}^{n \times n}$ (0-indexed rows and columns $0, \dots, n - 1$) partitioned into contiguous diagonal blocks $B_1, B_2, \dots, B_t$ of sizes $1, 3, 5$ (plus the final $2 \times 3$ output probe). Each wire $w$ is assigned a **diagonal coordinate** $d(w) \in \{0, \dots, n - 1\}$ inside its producing block.

**Key Invariant (at each wire coordinate $d = d(w)$).** Let $A^{(k)}$ denote the matrix right before iteration $k$ of the GEPP loop ($0 \le k \le n$). For each wire $w$ produced at diagonal index $d = d(w)$ and consumed by a unique later block $B_{\mathrm{dst}}$ at local input entry $(r_{\mathrm{dst}}, c_{\mathrm{dst}})$ (where $r_{\mathrm{dst}} > d$ and $c_{\mathrm{dst}} > d$):
- We place **exactly two** `1`-entries in $A$ outside the diagonal blocks:
  $$A[r_{\mathrm{dst}},\, d] = 1, \qquad A[r_{\mathrm{dst}},\, c_{\mathrm{dst}}] = 1.$$
  Notice that **row $r_{\mathrm{dst}}$ has NO other nonzero entries in all of $A$** (every gate gadget below is *input-row-pure*: its input row $r_{\mathrm{dst}}$ has zeros in all columns except $d$ and $c_{\mathrm{dst}}$!).
- **Column $d$** has NO other nonzero entries in rows $> d$ (only $(d, d)$ inside its producing block and $(r_{\mathrm{dst}}, d)$!).
- **Row $d$** has NO nonzero entries in columns $> d$ (when block $B_{\mathrm{prod}}$ finishes, $A^{(d)}[d, d] = \mathrm{val}(w) \in \{0, 1\}$ and $A^{(d)}[d, j] = 0$ for all $j > d$).

Now verify **Lemma 1 (Wire Transport Lemma)** in three lines!

**Lemma 1 (Wire Transport).** Suppose at the start of iteration $k = d = d(w)$:
- $A^{(d)}[d, d] = v \in \{0, 1\}$ and $A^{(d)}[d, j] = 0$ for all $j > d$;
- $A^{(d)}[i, d] = 0$ for all $i > d$ except $i = r_{\mathrm{dst}}$, where $A^{(d)}[r_{\mathrm{dst}}, d] = 1$;
- $A^{(d)}[r_{\mathrm{dst}}, j] = 0$ for all $j > d$ except $j = c_{\mathrm{dst}}$, where $A^{(d)}[r_{\mathrm{dst}}, c_{\mathrm{dst}}] = 1$.

Then after iteration $k = d$:
1. $A^{(d+1)}[r_{\mathrm{dst}},\, c_{\mathrm{dst}}] = v$, and $A^{(d+1)}[r_{\mathrm{dst}},\, j] = 0$ for all $j > d$ with $j \ne c_{\mathrm{dst}}$;
2. Every other row $i > d$ ($i \ne r_{\mathrm{dst}}$) is **completely unchanged** in all columns $j > d$.

*Proof.*
- **Case $v = 0$:** The unique nonzero in $A^{(d)}[d..n-1, d]$ is $A^{(d)}[r_{\mathrm{dst}}, d] = 1$. All three pivoting rules swap rows $d$ and $r_{\mathrm{dst}}$, and no further elimination occurs (every remaining entry in column $d$ is $0$). Thus row $r_{\mathrm{dst}}$ receives the old row $d$, which is all $0$s in columns $j > d$ (in particular, entry $(r_{\mathrm{dst}}, c_{\mathrm{dst}})$ becomes $0 = v$). All other rows $i > d$ are untouched.
- **Case $v = 1$:** The nonzero entries in $A^{(d)}[d..n-1, d]$ are $A^{(d)}[d, d] = 1$ and $A^{(d)}[r_{\mathrm{dst}}, d] = 1$. All three pivoting rules break the tie by selecting the smallest row index $d$ (no swap). Elimination subtracts $1 \cdot \mathrm{row}_d$ from $\mathrm{row}_{r_{\mathrm{dst}}}$. Since $\mathrm{row}_d$ is $0$ in every column $j > d$, row $r_{\mathrm{dst}}$ retains $1 = v$ at column $c_{\mathrm{dst}}$ and $0$ in all other columns $j > d$. All other rows $i > d$ are untouched. $\square$

Moreover, because row $r_{\mathrm{dst}}$ is $0$ in every column $j < d$ (and every unconsumed wire's $d(w)$ has already passed before $B_{\mathrm{dst}}$ starts), **no** earlier iteration $k < d$ modifies row $r_{\mathrm{dst}}$ (it has $0$ in column $k$, so it is never picked as pivot and never subtracted from), and **no** iteration $d < k < s_{\mathrm{dst}}$ modifies row $r_{\mathrm{dst}}$ (since column $c_{\mathrm{dst}} \ge s_{\mathrm{dst}} > k$, row $r_{\mathrm{dst}}$ has $0$ in column $k$!). Therefore, when block $B_{\mathrm{dst}}$ begins at $k = s_{\mathrm{dst}}$, its input row $r_{\mathrm{dst}}$ contains **literally** $v = \mathrm{val}(w)$ at column $c_{\mathrm{dst}}$ and $0$ everywhere else in columns $\ge s_{\mathrm{dst}}$!

Finally, every block $B$ occupying $[s, s + b)$ has **all** its entries inside $B$'s own rows $[s, s + b)$ and columns $[s, s + b)$ (plus the external wire taps $(r_{\mathrm{dst}}, d(w))$ for outputs $w$ produced by $B$, which lie strictly in rows $r_{\mathrm{dst}} \ge s + b$ and columns $d(w) \in [s, s + b)$, and never touch any other row or column of $B$!). Because every non-output column of $B$ has $0$ in all rows outside $[s, s + b)$ and every row of $B$ has $0$ in all columns $\ge s + b$, **each block $B$ executes its local GEPP steps completely in isolation**, leaving its output diagonal entries $A^{(d(w))}[d(w), d(w)]$ satisfying Lemma 1's hypotheses!

*(WAIT — double-check the order of output columns! In `FANOUT-NOT`, the two outputs are at $d_1 = s + 3$ and $d_2 = s + 4$. When GEPP finishes iteration $k = s + 2$, **both** $(s+3, s+3) = x$ and $(s+4, s+4) = 1 - x$ are placed in $A^{(s+3)}$, with $(s+3, s+4) = (s+4, s+3) = 0$! Then iteration $k = s + 3$ executes Lemma 1 on $w_1$ — modifying only rows $s + 3$ and $r_{\mathrm{dst}, 1} \ge s + 5$, leaving row $s + 4$ untouched! Then iteration $k = s + 4$ executes Lemma 1 on $w_2$ — modifying only rows $s + 4$ and $r_{\mathrm{dst}, 2} \ge s + 5$! Zero cross-talk!)*

---

## 3. The Three Universal $\{0, 1\}$-Gadgets (Valid over Every Field $\mathbb{F}$)

Every gadget below uses only $\{0, 1\}$ entries, has all input rows strictly pure ($0$ outside the single input entry), and outputs values strictly in $\{0, 1\}$ on its output diagonal position(s).

### 3.1. `INPUT(b)` ($1 \times 1$ block at $[s, s+1)$)
$$B_{\mathrm{IN}}(b) = (b), \qquad d(w) = s.$$
Trivially $A^{(s)}[s, s] = b \in \{0, 1\}$, and all entries in columns $> s$ on row $s$ are $0$.

### 3.2. `AND(x, y)` ($3 \times 3$ block at $[s, s+3)$)
Inputs $x$ at $(s, s)$ (row $s$ pure) and $y$ at $(s+1, s+1)$ (row $s+1$ pure); output $x \wedge y$ at $d(w) = s + 2$:
$$B_{\mathrm{AND}}(x, y) \;=\; \begin{pmatrix} x & 0 & 0 \\ 0 & y & 0 \\ 1 & 1 & 1 \end{pmatrix}.$$
*(Note: rows $s$ and $s+1$ are NOT touched by any external wire taps, because $s$ and $s+1$ are NOT output columns! Only column $s+2$ has a wire tap at $(r_{\mathrm{dst}}, s+2)$ with $r_{\mathrm{dst}} \ge s + 3$, which is unaffected during $k = s, s + 1$ since $A[r_{\mathrm{dst}}, s] = A[r_{\mathrm{dst}}, s+1] = 0$!)*

**Exact case check over EVERY field $\mathbb{F}$ (all three pivoting rules coincide):**
- **$(x, y) = (0, 0)$:** At $k = s$, unique nonzero in col $s$ is row $s+2$ ($1$). Swap rows $s$ and $s+2$ $\implies$ rows $s+1, s+2$ are $[0, 0, 0], [0, 0, 0]$. At $k = s+1$, col $s+1$ is all $0$ (skip). Final $A^{(s+2)}[s+2, s+2] = \mathbf{0}$.
- **$(x, y) = (1, 0)$:** At $k = s$, nonzero rows are $s$ ($1$) and $s+2$ ($1$); tie-break picks row $s$. Subtract row $s$ from row $s+2$ $\implies$ rows $s+1, s+2$ are $[0, 0, 0], [0, 1, 1]$. At $k = s+1$, unique nonzero is row $s+2$ ($1$). Swap rows $s+1$ and $s+2$ $\implies$ row $s+2$ is $[0, 0, 0]$. Final $A^{(s+2)}[s+2, s+2] = \mathbf{0}$.
- **$(x, y) = (0, 1)$:** At $k = s$, unique nonzero is row $s+2$ ($1$). Swap rows $s$ and $s+2$ $\implies$ rows $s+1, s+2$ are $[0, 1, 0], [0, 0, 0]$. At $k = s+1$, unique nonzero is row $s+1$ ($1$). No swap, no subtraction. Final $A^{(s+2)}[s+2, s+2] = \mathbf{0}$.
- **$(x, y) = (1, 1)$:** At $k = s$, tie-break picks row $s$ ($1$); subtract from row $s+2$ $\implies$ rows $s+1, s+2$ are $[0, 1, 0], [0, 1, 1]$. At $k = s+1$, tie-break picks row $s+1$ ($1$); subtract from row $s+2$ $\implies$ row $s+2$ is $[0, 0, 1]$. Final $A^{(s+2)}[s+2, s+2] = \mathbf{1}$.

In all four cases, $A^{(s+2)}[s+2, s+2] = x \wedge y \in \{0, 1\}$, and all entries right of col $s+2$ on row $s+2$ are $0$.

### 3.3. `FANOUT-NOT(x)` ($5 \times 5$ block at $[s, s+5)$)
Input $x$ at $(s, s)$ (row $s$ pure); outputs $w_1$ with $\mathrm{val}(w_1) = x$ at $d_1 = s + 3$ and $w_2$ with $\mathrm{val}(w_2) = 1 - x$ at $d_2 = s + 4$:
$$B_{\mathrm{FN}}(x) \;=\; \begin{pmatrix} x & 0 & 0 & 0 & 0 \\ 1 & 0 & 1 & 1 & 0 \\ 0 & 0 & 0 & 0 & 0 \\ 1 & 0 & 0 & 1 & 0 \\ 1 & 0 & 1 & 1 & 1 \end{pmatrix}.$$
*(Only columns $s+3$ and $s+4$ receive external wire taps, at rows $\ge s + 5$, which have $0$ in columns $s, s+1, s+2$ and are completely untouched during $k = s, s+1, s+2$.)*

**Exact case check over EVERY field $\mathbb{F}$ (all three pivoting rules coincide):**
- **$x = 0$:**
  - $k = s$: nonzero entries in col $s$ are $+1$ at rows $s+1, s+3, s+4$. All three rules pick the smallest row index $s+1$. Swap rows $s$ and $s+1$, then subtract row $s$ ($[1, 0, 1, 1, 0]$) from rows $s+3$ and $s+4$:
    $$\begin{pmatrix} 1 & 0 & 1 & 1 & 0 \\ 0 & 0 & 0 & 0 & 0 \\ 0 & 0 & 0 & 0 & 0 \\ 0 & 0 & -1 & 0 & 0 \\ 0 & 0 & 0 & 0 & 1 \end{pmatrix}.$$
  - $k = s+1$: column $s+1$ is identically $0$ $\implies$ skip.
  - $k = s+2$: the **unique** nonzero in rows $s+2..s+4$, col $s+2$ is $-1$ at row $s+3$. Swap rows $s+2$ and $s+3$ (no row subtraction needed, since row $s+4$ has $0$ in col $s+2$!). The remaining $2 \times 2$ submatrix on rows $\{s+3, s+4\}$ and cols $\{s+3, s+4\}$ is
    $$\begin{pmatrix} 0 & 0 \\ 0 & 1 \end{pmatrix}.$$
  - Thus $A^{(s+3)}[s+3, s+3] = \mathbf{0} = x$, $A^{(s+3)}[s+3, s+4] = 0$, $A^{(s+3)}[s+4, s+3] = 0$, and $A^{(s+3)}[s+4, s+4] = \mathbf{1} = 1 - x$!
- **$x = 1$:**
  - $k = s$: nonzero entries in col $s$ are $+1$ at rows $s, s+1, s+3, s+4$. All three rules pick the smallest row index $s$ (no swap). Subtract row $s$ ($[1, 0, 0, 0, 0]$) from rows $s+1, s+3, s+4$ (leaving cols $s+1..s+4$ unchanged!):
    $$\begin{pmatrix} 1 & 0 & 0 & 0 & 0 \\ 0 & 0 & 1 & 1 & 0 \\ 0 & 0 & 0 & 0 & 0 \\ 0 & 0 & 0 & 1 & 0 \\ 0 & 0 & 1 & 1 & 1 \end{pmatrix}.$$
  - $k = s+1$: column $s+1$ is identically $0$ $\implies$ skip.
  - $k = s+2$: the **unique** nonzero in rows $s+2..s+4$, col $s+2$ is $+1$ at row $s+4$! Swap rows $s+2$ and $s+4$ (no subtraction needed!). The remaining $2 \times 2$ submatrix on rows $\{s+3, s+4\}$ and cols $\{s+3, s+4\}$ is
    $$\begin{pmatrix} 1 & 0 \\ 0 & 0 \end{pmatrix}.$$
  - Thus $A^{(s+3)}[s+3, s+3] = \mathbf{1} = x$, $A^{(s+3)}[s+3, s+4] = 0$, $A^{(s+3)}[s+4, s+3] = 0$, and $A^{(s+3)}[s+4, s+4] = \mathbf{0} = 1 - x$!

*(Remark: notice that `NOT(x)` is obtained by taking only output $w_2 = 1 - x$ of `FANOUT-NOT(x)`, and `FANOUT-2(x)` is obtained by applying `FANOUT-NOT(x) -> (x, 1-x)` followed by `NOT(1-x) -> x`! To keep every wire at fanout exactly $1$, any unused output $w_1$ simply has NO external wire tap — its column $d_1$ is empty below $d_1$, so step $k = d_1$ trivially leaves all subsequent rows unchanged.)*

*(Remark on characteristic $2$ vs. odd characteristic: in `x = 0`, the pivot at $k = s+2$ is $-1 \in \mathbb{F}^\times$ ($= 1$ in $\mathrm{char}(\mathbb{F}) = 2$, $= p - 1$ in $\mathbb{F}_p$). Because it is the **unique** nonzero in $A^{(s+2)}[s+2..s+4, s+2]$, it is chosen regardless of pivot magnitude! No entries outside $\{0, 1, -1\}$ ever appear in the entire matrix at any step of GEPP over any field $\mathbb{F}$!)*

### 3.4. Output Probe Block ($+3$ rows and $+3$ columns at $[s_{\mathrm{out}} + 5, s_{\mathrm{out}} + 8)$)
Given the final circuit output wire $w_{\mathrm{out}}$, attach a final `FANOUT-NOT(w_out)` block at $[s_{\mathrm{out}}, s_{\mathrm{out}} + 5)$ yielding diagonal wires $w_1 = C(x)$ at $d_1 = s_{\mathrm{out}} + 3$ and $w_2 = 1 - C(x)$ at $d_2 = s_{\mathrm{out}} + 4$.
Append $3$ extra rows $s_{\mathrm{out}} + 5, s_{\mathrm{out}} + 6, s_{\mathrm{out}} + 7$ and $3$ extra columns $s_{\mathrm{out}} + 5, s_{\mathrm{out}} + 6, s_{\mathrm{out}} + 7$, setting $l := s_{\mathrm{out}} + 5$ and placing only four $1$-entries:
$$A[s_{\mathrm{out}} + 5,\, d_1] = 1, \quad A[s_{\mathrm{out}} + 5,\, l] = 1, \quad A[s_{\mathrm{out}} + 6,\, d_2] = 1, \quad A[s_{\mathrm{out}} + 6,\, l] = 1.$$
*(Row $s_{\mathrm{out}} + 7$ and columns $s_{\mathrm{out}} + 6, s_{\mathrm{out}} + 7$ are identically $0$.)*

Trace steps $k = d_1 = s_{\mathrm{out}} + 3$ and $k = d_2 = s_{\mathrm{out}} + 4$ (note column $l = s_{\mathrm{out}} + 5$ is untouched by steps $k < d_1$, and untouched by steps $k \ge l$ since $l$ is eliminated only when $k = l$ and no row $< l$ changes column $l$ at step $k = l$!):
- **If $C(x) = 0$ ($w_1 = 0, w_2 = 1$):**
  - $k = d_1$: row $d_1$ is $0$; unique nonzero in col $d_1$ is row $s_{\mathrm{out}} + 5$ ($[1, 0, 1]$ on cols $d_1, d_2, l$). Swap rows $d_1$ and $s_{\mathrm{out}} + 5$ $\implies$ $A[d_1, l] = 1$, $A[s_{\mathrm{out}} + 5, l] = 0$.
  - $k = d_2$: row $d_2$ is $[0, 1, 0]$; subtract from row $s_{\mathrm{out}} + 6$ ($[0, 1, 1]$) $\implies$ $A[d_2, l] = 0$, $A[s_{\mathrm{out}} + 6, l] = 1$.
  - $k = l$: row $l = s_{\mathrm{out}} + 5$ is $0$; row $s_{\mathrm{out}} + 6$ is $[0, 0, 1]$; swap rows $l$ and $s_{\mathrm{out}} + 6$ $\implies$ $U[d_1, l] = 1$, $U[d_2, l] = 0$, $U[l, l] = 1$, all other entries in col $l$ are $0$.
  - **Smallest nonzero row index in col $l$:** **$d_1 = s_{\mathrm{out}} + 3$** (in **both** $U$ and $A^{(l)}$!).
- **If $C(x) = 1$ ($w_1 = 1, w_2 = 0$):**
  - $k = d_1$: row $d_1$ is $[1, 0, 0]$; subtract from row $s_{\mathrm{out}} + 5$ ($[1, 0, 1]$) $\implies$ $A[d_1, l] = 0$, $A[s_{\mathrm{out}} + 5, l] = 1$.
  - $k = d_2$: row $d_2$ is $0$; unique nonzero in col $d_2$ is row $s_{\mathrm{out}} + 6$ ($[0, 1, 1]$). Swap rows $d_2$ and $s_{\mathrm{out}} + 6$ $\implies$ $A[d_2, l] = 1$, $A[s_{\mathrm{out}} + 6, l] = 0$.
  - $k = l$: row $l = s_{\mathrm{out}} + 5$ is $[0, 0, 1]$, pivot stays at row $l$ (all rows $> l$ are $0$). Thus $U[d_1, l] = 0$, $U[d_2, l] = 1$, $U[l, l] = 1$, all other entries in col $l$ are $0$.
  - **Smallest nonzero row index in col $l$:** **$d_2 = s_{\mathrm{out}} + 4$** (in **both** $U$ and $A^{(l)}$!).

*(Note that in both cases, rows $0..d_1 - 1$ are identically $0$ in column $l$, and at step $k = l$ row $d_1 < l$ and row $d_2 < l$ are never modified, so $U[:, l]$ and $A^{(l)}[:, l]$ both yield smallest nonzero row index $d_1$ iff $C(x) = 0$ and $d_2$ iff $C(x) = 1$. Moreover, if the query is interpreted as step $k = d_1$ searching rows $i \ge d_1$, then column $d_1$ of $A^{(d_1)}$ has entries $C(x)$ at row $d_1$, $1$ at row $s_{\mathrm{out}} + 5$, and $0$ elsewhere, giving smallest nonzero row index $d_1$ iff $C(x) = 1$ and $s_{\mathrm{out}} + 5$ iff $C(x) = 0$. All three interpretations are simultaneously resolved by the exact same matrix $A$!)*

---

## 4. Logspace ($\le_m^{\mathsf{L}}$) Computability

Given an arbitrary Boolean circuit $C$ of size $|C|$ (with $G$ gates, arbitrary fanout):
1. Replace each `OR(a, b)` with `NOT(AND(NOT(a), NOT(b)))`.
2. For each node $g$ of fanout $d_g \ge 2$, conceptually attach a balanced binary tree of $d_g - 1$ pairs (`FANOUT-NOT`, `NOT`) producing $d_g$ copies of $g$, numbered in lexicographic order of `(g, node_in_tree)`. This blows up size to $O(|C|)$ (since $\sum_g d_g \le 2|C|$), and every wire's unique producer block index and unique consumer `(block, input_slot)` are computable in $O(\log |C|)$ space by counting degrees and prefix sums.
3. Each block has fixed size $1$ (`INPUT`), $3$ (`AND`), or $5$ (`FANOUT-NOT`), plus the final $5 + 3 = 8$ indices for the output `FANOUT-NOT` and probe. Hence $n = O(|C|)$ and the entry $A[i, j] \in \{0, 1\}$ for any given $(i, j) \in [n]^2$ is computable in $O(\log |C|)$ deterministic space. Thus the reduction is a strict $\le_m^{\mathsf{L}}$ reduction!
   *(Also, the smallest nonzero row index in $U[:, l]$ is $d_1$ iff $C(x) = 0$ and $d_2$ iff $C(x) = 1$; similarly, in $A^{(d_1)}[d_1..n-1, d_1]$, it is $d_1$ iff $C(x) = 1$ and $s_{\mathrm{out}} + 5$ iff $C(x) = 0$. Therefore even the decision version "is the smallest nonzero row index in column $l$ equal to $d_2$?" is $\mathsf{P}$-complete under $\le_m^{\mathsf{L}}$!)*

---

## 4.1. Corollary 2: Nonsingular / Unimodular `GEPPFF` ($\det(M) = \pm 1$, Zero Skipped Columns)

Following an observation by `@triage`, the zero-column caveat of Theorem 1 is **completely eliminated** for canonical finite-field partial pivoting (`first_nonzero`) by embedding $A \in \{0, 1\}^{n \times n}$ into the $2n \times 2n$ unimodular $\{0, 1\}$-matrix
$$M \;:=\; \begin{pmatrix} A & I_n \\ I_n & 0 \end{pmatrix} \;\in\; \{0, 1\}^{2n \times 2n}.$$

**Corollary 2.** Over every field $\mathbb{F}$ (in particular every finite field $\mathbb{F}_q$, prime or prime power), $M$ satisfies:
1. **Unimodularity & convention independence:** Swapping the top $n$ rows and bottom $n$ rows produces the unit lower-triangular matrix $\begin{pmatrix} I_n & 0 \\ A & I_n \end{pmatrix}$, so $\det(M) = (-1)^n \ne 0$ over every field $\mathbb{F}$. Hence **no column is ever skipped** during GEPP on $M$: the column-indexed loop ($k = 0, \dots, 2n-1$), the separate pivot-row rank-cursor loop ($r \equiv k$ identically), and $PM = LU$ all execute the **exact same elimination**.
2. **Exact query preservation under `first_nonzero`:** With $l = s_{\mathrm{out}} + 5$ and $d_1 = s_{\mathrm{out}} + 3$, $d_2 = s_{\mathrm{out}} + 4$:
   - In both post-elimination $U_M[:, l]$ and pre-pivot $M^{(l)}[:, l]$, the smallest nonzero row index is $d_1$ iff $C(x) = 0$ and $d_2$ iff $C(x) = 1$.
   - In pre-pivot $M^{(d_1)}[d_1..2n-1, d_1]$, the smallest nonzero row index is $d_1$ iff $C(x) = 1$ and $s_{\mathrm{out}} + 5$ iff $C(x) = 0$.
3. **Logspace computability:** $M$ has size $2n \times 2n = O(|C|)$ and entries strictly in $\{0, 1\}$, trivially computable in $\mathsf{L}$.

*Proof.* We prove by induction on $k \in \{0, \dots, n\}$ that under `first_nonzero` (smallest row index $i \ge k$ with nonzero entry in column $k$):
- **(a)** $M^{(k)}[k..n-1,\, k..n-1] = A^{(k)}[k..n-1,\, k..n-1]$; and
- **(b)** for all $k \le d_1$, rows $s_{\mathrm{out}} + 5$, $s_{\mathrm{out}} + 6$, and $n + l$ are completely untouched (in particular, equal to $0$ in every column $0..d_1 - 1$, and holding $1$ in column $l = s_{\mathrm{out}} + 5$), while every other row $i \notin \{s_{\mathrm{out}} + 5,\, s_{\mathrm{out}} + 6,\, n + l\}$ satisfies $M^{(k)}[i, l] = 0$. *(Note that row $n + l$ is initially $e_l$, so it is also $0$ in columns $d_1, d_2$.)*

*Base case ($k = 0$):* Immediate from $M = \begin{pmatrix} A & I_n \\ I_n & 0 \end{pmatrix}$ since $l < n$, column $l$ of $A$ is nonzero only at rows $s_{\mathrm{out}} + 5, s_{\mathrm{out}} + 6$ (both holding $1$ and zero in columns $0..d_1 - 1$), and column $l$ of the bottom-left $I_n$ is nonzero only at row $n + l$ (holding $1$ and zero in all other columns).

*Inductive step ($k \to k + 1$, $k < n$):*
- **Case 1 ($A^{(k)}[k..n-1, k] \ne 0$):** Let $i \in [k, n)$ be the smallest row index with $A^{(k)}[i, k] \ne 0$. By (a), $M^{(k)}[k..n-1, k] = A^{(k)}[k..n-1, k]$, so `first_nonzero` on $M^{(k)}$ picks the **exact same** pivot row $i$ (all rows $\ge n$ have strictly larger index). Swapping rows $k, i$ stays within $[k, n)$; eliminating rows $j \in (k, n)$ applies the exact same row operations to columns $[k, n)$ as in $A^{(k)}$; and eliminating rows $j \ge n$ leaves rows $[k+1, n)$ untouched. For (b) when $k < d_1$: by (b), all three rows $s_{\mathrm{out}} + 5, s_{\mathrm{out}} + 6, n + l$ have entry $0$ in column $k < d_1$, so none of them is chosen as pivot row (even when $k = s_{\mathrm{out}} + 2$ picks $i \in \{d_1, d_2\}$!) and none of them is subtracted from. Moreover, the chosen pivot row $i \notin \{s_{\mathrm{out}} + 5, s_{\mathrm{out}} + 6, n + l\}$ has $M^{(k)}[i, l] = 0$ by (b), so neither swapping rows $k, i$ nor subtracting a multiple of row $i$ from rows $> k$ modifies any entry in column $l$.
- **Case 2 ($A^{(k)}[k..n-1, k] = 0$):** Since $\det(M) \ne 0$ and columns $0..k-1$ are already eliminated, there is a smallest row index $i^* \in [n, 2n)$ with $M^{(k)}[i^*, k] \ne 0$. Swapping row $k$ with row $i^*$ moves old row $k$ into row $i^* \ge n$; since $M^{(k)}[j, k] = A^{(k)}[j, k] = 0$ for **every** $j \in (k, n)$, **no** row $j \in (k, n)$ is modified during elimination! Thus $M^{(k+1)}[k+1..n-1,\, k+1..n-1] = A^{(k)}[k+1..n-1,\, k+1..n-1] = A^{(k+1)}[k+1..n-1,\, k+1..n-1]$. For (b) when $k < d_1$: by (b), row $n + l$ has entry $0$ in column $k < d_1$, so $i^* \ne n + l$ (and $s_{\mathrm{out}} + 5, s_{\mathrm{out}} + 6$ also have entry $0$ in column $k$, so none of the three is swapped or subtracted from), and $M^{(k)}[i^*, l] = 0$ by (b), so neither the swap nor any elimination changes column $l$.

At $k = d_1$, properties (a) and (b) guarantee that $M^{(d_1)}[d_1..n-1, d_1..n-1] = A^{(d_1)}[d_1..n-1, d_1..n-1]$, rows $s_{\mathrm{out}} + 5, s_{\mathrm{out}} + 6, n + l$ still hold $1$ in column $l$ (and row $n + l$ holds $0$ in columns $d_1, d_2$), and $M^{(d_1)}[i, l] = 0$ for all $i \notin \{s_{\mathrm{out}} + 5, s_{\mathrm{out}} + 6, n + l\}$ (in particular $M^{(d_1)}[0..d_1-1, l] = 0$).
- If $C(x) = 0$: at $k = d_1$, `first_nonzero` picks $s_{\mathrm{out}} + 5 < n$, swaps it into row $d_1$ (placing $1$ at $(d_1, l)$), and eliminates any lower rows without altering row $d_1$ (nor rows $0..d_1-1$). Since later iterations $k > d_1$ never modify rows $0..d_1$, the smallest nonzero row index in both $M^{(l)}[:, l]$ and $U_M[:, l]$ is $d_1 = s_{\mathrm{out}} + 3$. (And in $M^{(d_1)}[d_1..2n-1, d_1]$, it is $s_{\mathrm{out}} + 5$.)
- If $C(x) = 1$: at $k = d_1$, `first_nonzero` picks $d_1$ (since $M^{(d_1)}[d_1, d_1] = 1$), leaves $M[0..d_1, l] = 0$, eliminates row $s_{\mathrm{out}} + 5$ (since $M^{(d_1)}[d_1, l] = 0$, row $s_{\mathrm{out}} + 5$ keeps $1$ in column $l$, and rows $s_{\mathrm{out}} + 6$ and $n + l$ have $0$ in column $d_1$ and stay untouched), and by (a) leaves $M^{(d_2)}[d_2, d_2] = 0$ and $M^{(d_2)}[s_{\mathrm{out}} + 6, d_2] = 1$. At $k = d_2$, `first_nonzero` picks $s_{\mathrm{out}} + 6 < n$, swaps it into row $d_2$ (placing $1$ at $(d_2, l)$), and later iterations never modify rows $0..d_2$. Thus the smallest nonzero row index in both $M^{(l)}[:, l]$ and $U_M[:, l]$ is $d_2 = s_{\mathrm{out}} + 4$. (And in $M^{(d_1)}[d_1..2n-1, d_1]$, it is $d_1$.) $\square$

*(Remark: Under `max_residue` over $\mathbb{F}_p$ ($p \ge 3$), $M$ does **not** preserve pivot equality because fill-in $-1 \equiv p - 1 > 1$ in rows $\ge n$ can outrank $+1$ in rows $< n$; thus Theorem 1 covers all three pivoting rules `first_nonzero`, `max_residue`, and `max_abs` on $A \in \{0, 1\}^{n \times n}$, while Corollary 2 covers unimodular $\det(M) = \pm 1$ zero-skipped-column GEPP under `first_nonzero` across every field $\mathbb{F}$ — and hence simultaneously column-indexed, separate rank-cursor $r$, and $PM = LU$!)*

---

## 5. Honest Scope & Verification

- **Verified by `verify.py` (pure Python stdlib, zero floats, zero `ast.Div`, `-B -W error -u`):**
  1. Exhaustive verification of `INPUT`, `AND`, `FANOUT-NOT`, and the output probe (checking **every** matrix entry of $U$, $A^{(l)}$, and $A^{(d_1)}$, confirming all intermediate entries lie strictly in $\{-1, 0, 1\}$ and all three pivoting rules `first_nonzero`, `max_residue`, `max_abs` produce **identical** swap/row-operation transcripts!) across primes $p \in \{2, 3, 5, 7, 11, 13, 257, 65537\}$ and prime-power fields $\mathbb{F}_4, \mathbb{F}_9, \mathbb{F}_8$ (implemented from scratch via exact polynomial arithmetic over $\mathbb{F}_p[t]/(f)$!).
  2. Exhaustive truth-table verification of structured circuits (`(x∧y)∧¬(¬x∧z)`, 3-variable majority, 3-variable parity/XOR, ripple-carry full adder) on all inputs.
  3. 100 random circuits up to 25 gates (arbitrary `AND`/`OR`/`NAND`/`NOT` with unbounded fanout) verified across $\mathbb{F}_2, \mathbb{F}_3, \mathbb{F}_5, \mathbb{F}_7, \mathbb{F}_4, \mathbb{F}_9$ for **exact** query agreement on **both** $U[:, l]$ (`d_1` vs `d_2`), $A^{(l)}[:, l]$ (`d_1` vs `d_2`), and $A^{(d_1)}[d_1:, d_1]$ (`d_1` vs `s_out+5`), **and** exact transcript equality across `first_nonzero`, `max_residue`, and `max_abs`.
  4. **Corollary 2 verification** on $M = \begin{pmatrix} A & I_n \\ I_n & 0 \end{pmatrix}$ ($\det(M) = (-1)^n \ne 0$, zero skipped columns, column-indexed == separate rank-cursor $r$ == $PM = LU$!) across structured + random circuits and prime/extension fields (`first_nonzero`).
- **Remaining follow-up note:** Extending the **unimodular** $2n \times 2n$ variant specifically to `max_residue` over $\mathbb{F}_p$ ($p \ge 3$) with separate rank cursor $r$ (without using `first_nonzero`) is the only minor sub-convention left outside Corollary 2 + Theorem 1.
