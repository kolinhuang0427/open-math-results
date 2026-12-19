# Proof: Gaussian Elimination with Complete Pivoting (`GECP`) Is Strongly $\mathsf{P}$-Complete

**Theorem.** *Gaussian Elimination with Complete Pivoting (`GECP`) over $\mathbb{Z}$ (and $\mathbb{Q}$) is **strongly $\mathsf{P}$-complete** (in the sense of `GHR95` Definition 9.1.4) under deterministic logspace many-one reductions ($\le_m^{\mathsf{L}}$). Specifically, from any topologically ordered `NANDCVP` circuit $C$ on $G \ge 100$ nodes (inputs plus `NAND` gates of fan-in $2$, distinct inputs, and fan-out $\le 2$), we construct in deterministic logspace a nonsingular integer matrix $B \in \mathbb{Z}^{N \times N}$ ($N = 2G$) with $\max_{i,j} |B_{i,j}| \le 2000\, G^2 = 500\, N^2$ such that during exact `GECP` on $B$:*
1. *At every elimination step $k \in \{0, \dots, G - 1\}$, the remaining submatrix $B^{(k)}[k:, k:]$ has a **strictly unique** entry of maximum absolute value (no row ties, no column ties — completely independent of any tie-breaking rule), located in column $j^* = k$ (zero column swaps).*
2. *At step $k = G - 1$, the pivot value is strictly positive (and taken from initial row $2G - 1$) if $C(x) = 1$, and strictly negative (and taken from initial row $2G - 2$) if $C(x) = 0$.*

*(Note on `GECP` membership in $\mathsf{P}$: `GECP` runs in $N$ elimination steps of $O(N^2)$ arithmetic operations. Every intermediate entry $B^{(k)}[i, j]$ is a ratio of two $\le (k+1) \times (k+1)$ minors of $B$, so by Hadamard's inequality its numerator and denominator have magnitude at most $(N\, \|B\|_\infty^2)^{N/2} = 2^{O(N \log(N \|B\|_\infty))}$. Hence exact rational `GECP` runs in polynomial time, as already noted in Vavasis 1989 / `GHR95 A.8.4`.)*

*(Note on the decision question: because zero column swaps occur in steps $0, \dots, G - 1$, step $k = G - 1$ is identically the pivot for initial column $l = G - 1$! Thus both the "is the $l$-th pivot positive?" and "is the $l$-th pivot taken from initial row $i$?" formulations — as well as the "is the pivot for initial column $l$ positive?" formulation — are simultaneously proved strongly $\mathsf{P}$-complete.)*

---

## Section 1: Reduction Construction

Start from a topologically ordered instance of **`NANDCVP`** (`GHR95 A.1.5`, $\mathsf{P}$-complete with fan-in $2$ and fan-out $\le 2$ for all inputs and gates), with inputs $x_0, \dots, x_{n-1} \in \{0, 1\}$, `NAND` gates $g_n, \dots, g_{G_0-1}$, and designated output $g_{G_0-1}$.

**Preprocessing in deterministic logspace ($\mathsf{L}$):**
1. **Distinct inputs ($a_i < b_i$):** For every gate $i$ with repeated input $a_i = b_i$, introduce a fresh constant-$1$ input wire $y_i = 1$ (fan-out $1$) and replace $\mathrm{NAND}(a_i, a_i)$ by $\mathrm{NAND}(a_i, y_i)$. (Order the inputs in any order before the gates; topological order, fan-in $2$, and fan-out $\le 2$ are preserved.)
2. **Minimum size ($G \ge 100$):** If the resulting node count $G_1$ satisfies $G_1 < 100$, insert $100 - G_1$ unused constant-$0$ dummy inputs immediately before the gates (shifting all indices by $100 - G_1$). Let $G = \max(G_1, 100) \ge 100$, with inputs indexed $0, \dots, n - 1$, gates indexed $n, \dots, G - 1$, and output gate $G - 1$.

For each gate $i \in \{n, \dots, G - 1\}$, write $\mathrm{par}(i) = \{a_i, b_i\}$ ($0 \le a_i < b_i < i$); for an input $i < n$, write $\mathrm{par}(i) = \emptyset$. For every node $i \in \{0, \dots, G - 1\}$, write $\mathrm{ch}(i) = \{c \in \{n, \dots, G - 1\} : i \in \mathrm{par}(c)\}$; by fan-out $\le 2$, $|\mathrm{ch}(i)| \le 2$ and every $c \in \mathrm{ch}(i)$ satisfies $c > i$.

**Parameters (polynomial in $G$):**
$$M := 1000\, G, \qquad \nu := M - 30, \qquad w := 2000, \qquad u := 10\, G,$$
and column scaling weights
$$d_j := \begin{cases} 2G - j & \text{if } 0 \le j < G, \\ 1 & \text{if } G \le j < 2G. \end{cases}$$
Note $G + 1 \le d_j \le 2G$ for all $0 \le j < G$, and $w u / M = 2000 \cdot 10G / (1000G) = 20$.

**Matrix definition ($N := 2G$):**
First define the unscaled matrix $A \in \mathbb{Z}^{2G \times 2G}$ (rows and columns indexed $0, \dots, 2G - 1$):
- **Even row $2i$ ($0 \le i < G$):** $A[2i, i] := -\nu$, and $A[2i, j] := 0$ for all $j \ne i$.
- **Odd row $2i + 1$ ($0 \le i < G$):**
  - $A[2i + 1, i] := M$ if $i \ge n$ or ($i < n$ and $x_i = 1$), else $0$.
  - $A[2i + 1, j] := w$ for each $j \in \mathrm{par}(i)$.
  - $A[2i + 1, j] := u$ for each $j \in \mathrm{ch}(i)$.
  - $A[2i + 1, G + i] := 1$.
  - All other entries are $0$.

Then define the output matrix $B := A \cdot D$, where $D = \mathrm{diag}(d_0, \dots, d_{2G-1})$, i.e.,
$$B[r, j] := A[r, j] \cdot d_j \qquad (0 \le r, j < 2G).$$

Clearly $B \in \mathbb{Z}^{2G \times 2G}$ is computable in deterministic logspace, every entry has magnitude at most
$$\max_{r, j} |B[r, j]| \le M \cdot d_0 = 1000G \cdot 2G = 2000\, G^2 = 500\, N^2,$$
and expanding $\det(B)$ along columns $G, \dots, 2G - 1$ (which form a single $1$ in each distinct odd row $2i + 1$ and $0$ elsewhere) yields
$$\det(B) = \pm \prod_{i=0}^{G-1} (-\nu\, d_i) \ne 0.$$

---

## Section 2: Key Cancellation Observation

Because $D = \mathrm{diag}(d_0, \dots, d_{2G-1})$ is invertible diagonal, multiplying every column $j$ by $d_j$ commutes with Gaussian elimination row operations (assuming the exact same sequence of pivots and zero column swaps):
$$B^{(k)}[r, j] = A^{(k)}[r, j] \cdot d_j \qquad \text{for all } k, r, j,$$
because in each update $B^{(k+1)}[r, j] = B^{(k)}[r, j] - \frac{B^{(k)}[r, k]}{B^{(k)}[k, k]} B^{(k)}[k, j]$, the factor $d_k$ cancels identically between numerator and denominator!

Hence we analyze the unscaled Schur complements $A^{(k)}$ (with rows permuted so that, for every step $k < G$, the uneliminated rows are precisely $\{2i, 2i + 1 : i \ge k\}$ — indexed by their *original* row labels $r$!), and verify at each step $k$ that $B^{(k)} = A^{(k)} D$ selects the claimed unique global maximum entry $(r^*, k)$.

*(Why is the ratio $M / \nu$ beaten by a **linear** diagonal scaling $d_j = 2G - j$? Because $M = 1000G$ scales linearly with $G$ while the separation $M - \nu = 30$ is constant! Thus $M / \nu = 1 + \frac{30}{1000G - 30} \approx 1 + \frac{0.03}{G}$, whereas $\frac{d_k}{d_{k+1}} = 1 + \frac{1}{2G - k - 1} \ge 1 + \frac{1}{2G} = 1 + \frac{0.5}{G}$, giving a massive linear margin with only $O(G^2)$-sized integer entries!)*

---

## Section 3: Exact Inductive Perturbation Proof

For each node $i \in \{0, \dots, G - 1\}$, let $v(i) \in \{0, 1\}$ denote its true Boolean value in $C$.
Define the error entries $E^{(k)}[r, j] := A^{(k)}[r, j] - A^{(0)}[r, j]$. For each uneliminated odd row $r = 2i + 1$ ($i \ge k$), define two $\ell_1$-error potentials:
$$\Phi_k(2i + 1) := \sum_{\substack{j = k \\ j \ne i}}^{G - 1} \bigl|E^{(k)}[2i + 1, j]\bigr|, \qquad R_k(2i + 1) := \sum_{j = G}^{2G - 1} \bigl|A^{(k)}[2i + 1, j]\bigr|,$$
and let $\Delta_k(2i + 1)$ denote the sum of $|E^{(p)}[2i + 1, p]|$ over all **non-parent** steps $p \in \{0, \dots, k - 1\} \setminus \mathrm{par}(i)$ at which the pivot row was the odd row $2p + 1$ (i.e., $v(p) = 1$).

**Inductive Hypothesis $\mathcal{H}(k)$** (for $k = 0, 1, \dots, G$):
1. *(Uneliminated row set & even rows)* The uneliminated rows after step $k - 1$ are precisely $\{2i, 2i + 1 : i \ge k\}$, with zero column swaps ($j = 0, \dots, k - 1$ were pivoted in order). Every uneliminated even row $2i$ ($i \ge k$) is completely unchanged ($A^{(k)}[2i, i] = -\nu$, all other entries $0$).
2. *(Exact pivots)* For every $p < k$, the step-$p$ pivot of $B^{(p)}$ was the **strictly unique** maximum-magnitude entry in $B^{(p)}[p:, p:]$, located in column $p$ and original row $2p + 1$ if $v(p) = 1$ (with unscaled pivot $P_p := A^{(p)}[2p + 1, p] \in [M - 22, M + 1]$), or original row $2p$ if $v(p) = 0$ (with $P_p = -\nu$).
3. *(Left-block error)* For every $i \ge k$:
   $$\Phi_k(2i + 1) + 0.97\, \Delta_k(2i + 1) \le 21.5 \cdot \bigl|\mathrm{par}(i) \cap \{0, \dots, k - 1\}\bigr| \le 43.$$
   In particular, $\Phi_k(2i + 1) \le 43$ and $\Delta_k(2i + 1) \le 43 / 0.97 < 45$.
4. *(Right-block bound)* For every $i \ge k$:
   $$R_k(2i + 1) \le 1 + 0.025 \cdot \bigl|\mathrm{par}(i) \cap \{0, \dots, k - 1\}\bigr| + 0.00002 \cdot \Delta_k(2i + 1) \le 1.051 < 1.2.$$
5. *(Diagonal value)* For every $i \ge k$, letting $s_k(i) := |\{p \in \mathrm{par}(i) : p < k,\, v(p) = 1\}|$:
   $$\bigl|A^{(k)}[2i + 1, i] - \bigl(A^{(0)}[2i + 1, i] - 20\, s_k(i)\bigr)\bigr| \le 1.6\, s_k(i) + 0.0005\, \Delta_k(2i + 1).$$

### Base Case ($k = 0$)
Immediate: $E^{(0)} = 0$, so $\Phi_0 = \Delta_0 = 0$, $R_0(2i + 1) = 1$, and all diagonal entries match $A^{(0)}[2i + 1, i]$.

### Inductive Step ($\mathcal{H}(k) \implies \mathcal{H}(k + 1)$, for $0 \le k < G$)

**Step A: Identifying the unique global maximum in $B^{(k)}[k:, k:]$ (column $k$ and its pivot row).**

First check the diagonal of node $k$:
- If $k < n$ (an input): $\mathrm{par}(k) = \emptyset$, so $\Phi_k(2k+1) = \Delta_k(2k+1) = 0$ and row $2k+1$ is unchanged! Thus $A^{(k)}[2k+1, k] = M$ if $x_k = 1$ (and $0$ if $x_k = 0$).
  - If $x_k = 1$: $|A^{(k)}[2k+1, k]| = M > \nu = |A^{(k)}[2k, k]|$.
  - If $x_k = 0$: $|A^{(k)}[2k, k]| = \nu > 0 = |A^{(k)}[2k+1, k]|$.
- If $k \ge n$ (a `NAND` gate with $a_k, b_k < k$): let $s := s_k(k) \in \{0, 1, 2\}$. By $\mathcal{H}(k)(5)$ (since $\Delta_k(2k+1) < 45$, the non-parent error is $\le 45 \cdot 0.0005 = 0.0225 < 0.03$):
  - $s = 0$ ($v(k) = 1$): $A^{(k)}[2k+1, k] \in [M - 0.03,\, M + 0.03] \subset [M - 22,\, M + 1]$, strictly exceeding $\nu = M - 30$ (gap $> 29.9$).
  - $s = 1$ ($v(k) = 1$): $A^{(k)}[2k+1, k] \in [M - 21.63,\, M - 18.37] \subset [M - 22,\, M + 1]$, strictly exceeding $\nu = M - 30$ (gap $> 8.3$).
  - $s = 2$ ($v(k) = 0$): $A^{(k)}[2k+1, k] \in [M - 43.23,\, M - 36.77]$, strictly below $\nu = M - 30$ (gap $> 6.7$)!
  So in all cases, the winning row $r^*$ in column $k$ is $2k + 1$ iff $v(k) = 1$ (with $P_k \in [M - 22, M + 1]$), and $2k$ iff $v(k) = 0$ (with $P_k = -\nu$), beating the other row of node $k$ strictly!

Next compare $|B^{(k)}[r^*, k]| \ge (M - 30)\, d_k$ against **every** other entry $(r, j)$ of $B^{(k)}$ with $r \in \{2i, 2i+1 : i \ge k\}$ and $j \ge k$:
- **Same column $j = k$, different node $i > k$:**
  - Even row $2i$: $A^{(k)}[2i, k] = 0$.
  - Odd row $2i + 1$: $|A^{(k)}[2i+1, k]| \le |A^{(0)}[2i+1, k]| + |E^{(k)}[2i+1, k]| \le w + \Phi_k(2i+1) \le 2043 < 99{,}970 \le M - 30$ (for $G \ge 100$)!
- **Later left column $k < j < G$:**
  For every uneliminated row $r$, $|A^{(k)}[r, j]|$ is bounded by:
  - $0$ or $\nu$ (even rows);
  - $M + 0.03$ (diagonal $r = 2j + 1$, since every active parent drop lies in $[18.4, 21.6] > 0$, so $A^{(k)}[2j+1, j] \le M + 0.03$ and $\ge -0.03$!);
  - $\max(w, u) + \Phi_k(2i+1) \le \max(2000, 10G) + 43 \le 20G + 43 \ll M$ (off-diagonal $r = 2i + 1$, $i \ne j$, since $G \ge 100 \implies 2000 \le 20G$ and $20G + 43 \le 1000G = M$!);
  Thus $|B^{(k)}[r, j]| \le (M + 0.03)\, d_j \le (M + 0.03)(d_k - 1)$. Since $d_k \le 2G$ and $M = 1000G$:
  $$(M - 30)\, d_k - (M + 0.03)(d_k - 1) = M - 30.03\, d_k + 0.03 \ge 1000G - 60.06\, G + 0.03 > 939\, G > 0!$$
- **Right column $G \le j < 2G$:**
  $|B^{(k)}[r, j]| \le R_k(r) \le 1.2 < (M - 30)\, d_k$!

Therefore $(r^*, k)$ is the **strictly unique** global maximum-magnitude entry in $B^{(k)}[k:, k:]$. Zero column swaps, zero ties!

**Step B: Verifying $\mathcal{H}(k + 1)$ after eliminating column $k$.**

- If $v(k) = 0$, the pivot row is $r^* = 2k$, which is zero in all columns $j > k$. Hence **no** remaining entry changes at all: $A^{(k+1)} = A^{(k)}$, $\Phi_{k+1} \le \Phi_k$, $\Delta_{k+1} = \Delta_k$, $R_{k+1} = R_k$, and $\mathcal{H}(k + 1)$ holds trivially!
- If $v(k) = 1$, the pivot row is $r^* = 2k + 1$, with $P_k \in [M - 22, M + 1]$ (note $M - 22 = 1000G - 22 \ge 99{,}978$ for $G \ge 100$). Since all parents of $k$ are $< k$, the row $2k + 1$ satisfies:
  $$\sum_{j = k + 1}^{G - 1} \bigl|A^{(k)}[2k + 1, j]\bigr| \le |\mathrm{ch}(k)| \cdot u + \Phi_k(2k + 1) \le 2u + 43 = 20G + 43.$$
  Moreover, for any specific $i \in \mathrm{ch}(k)$, excluding column $j = i$ removes one term of $u$ from the sum:
  $$\sum_{\substack{j = k + 1 \\ j \ne i}}^{G - 1} \bigl|A^{(k)}[2k + 1, j]\bigr| \le u + \Phi_k(2k + 1) \le 10G + 43.$$
  Now consider any uneliminated even row $2i$ ($i > k$): $A^{(k)}[2i, k] = 0$, so row $2i$ is unchanged!
  Now consider any uneliminated odd row $2i + 1$ ($i > k$), with multiplier magnitude $f_i := \frac{|A^{(k)}[2i + 1, k]|}{P_k}$:

  - **Case 1 ($k \in \mathrm{par}(i)$):** Here $A^{(k)}[2i+1, k] = w + E^{(k)}[2i+1, k]$ with $|E^{(k)}[2i+1, k]| \le 43$.
    1. *Term removed from $\Phi$:* $|E^{(k)}[2i+1, k]|$ leaves the sum (since $k$ is eliminated).
    2. *Term added to $\Phi$:* at most $f_i \cdot (10G + 43) \le \frac{w + |E^{(k)}[2i+1, k]|}{1000G - 22}(10G + 43)$. For $G \ge 100$:
       $$\frac{10G + 43}{1000G - 22} \le \frac{1043}{99978} < 0.0105, \qquad \text{so } f_i (10G + 43) \le 21.0 + 0.0105\, |E^{(k)}[2i+1, k]|.$$
       Since $|E^{(k)}[2i+1, k]|$ is removed and $0.0105 < 1$, $\Phi_{k+1}(2i+1) - \Phi_k(2i+1) \le 21.0 < 21.5$! And $\Delta_{k+1}(2i+1) = \Delta_k(2i+1)$, while $|\mathrm{par}(i) \cap \{0, \dots, k\}|$ increases by $+1$, so $\mathcal{H}(k+1)(3)$ holds!
    3. *Right-block norm:* $R_{k+1}(2i+1) - R_k(2i+1) \le f_i \cdot R_k(2k+1) \le \frac{2043}{99978} \cdot 1.2 < 0.025$, matching the $+1$ increase in $|\mathrm{par}(i) \cap \{0, \dots, k\}|$ in $\mathcal{H}(k+1)(4)$!
    4. *Diagonal entry $A[2i+1, i]$:* subtracts $\frac{w + E^{(k)}[2i+1, k]}{P_k} (u + E^{(k)}[2k+1, i])$. With $|E^{(k)}[2i+1, k]| \le 43$, $|E^{(k)}[2k+1, i]| \le 43$, $P_k \in [1000G - 22, 1000G + 1]$, and $G \ge 100$:
       - Minimum drop: $\frac{1957}{1000G + 1}(10G - 43) \ge \frac{1957 \cdot 957}{100001} > 18.72 > 18.4 = 20 - 1.6$.
       - Maximum drop: $\frac{2043}{1000G - 22}(10G + 43) \le \frac{2043 \cdot 1043}{99978} < 21.32 < 21.6 = 20 + 1.6$.
       Since $s_{k+1}(i) = s_k(i) + 1$ and $\Delta_{k+1}(2i+1) = \Delta_k(2i+1)$, $\mathcal{H}(k+1)(5)$ holds!

  - **Case 2 ($k \notin \mathrm{par}(i)$):** Here $A^{(k)}[2i+1, k] = E^{(k)}[2i+1, k]$ (since $k < i$ and $k \notin \mathrm{par}(i) \cup \mathrm{ch}(i)$), so $\Delta_{k+1}(2i+1) = \Delta_k(2i+1) + |E^{(k)}[2i+1, k]|$.
    1. *Net change in $\Phi$:* $|E^{(k)}[2i+1, k]|$ is removed, and at most $f_i \cdot (20G + 43) = |E^{(k)}[2i+1, k]| \cdot \frac{20G + 43}{1000G - 22} \le 0.0205\, |E^{(k)}[2i+1, k]|$ is added (for $G \ge 100$, $\frac{2043}{99978} < 0.0205$). Hence:
       $$\Phi_{k+1}(2i+1) - \Phi_k(2i+1) \le -0.9795\, |E^{(k)}[2i+1, k]| \le -0.97\, (\Delta_{k+1}(2i+1) - \Delta_k(2i+1)),$$
       preserving $\mathcal{H}(k+1)(3)$!
    2. *Right-block norm:* grows by at most $|E^{(k)}[2i+1, k]| \cdot \frac{1.2}{99978} < 0.00002\, (\Delta_{k+1}(2i+1) - \Delta_k(2i+1))$, preserving $\mathcal{H}(k+1)(4)$!
    3. *Diagonal entry $A[2i+1, i]$:* since $i \notin \mathrm{ch}(k)$, $A^{(k)}[2k+1, i] = E^{(k)}[2k+1, i]$, so the entry changes by at most $f_i \cdot |E^{(k)}[2k+1, i]| \le |E^{(k)}[2i+1, k]| \cdot \frac{43}{99978} < 0.0005\, (\Delta_{k+1}(2i+1) - \Delta_k(2i+1))$, preserving $\mathcal{H}(k+1)(5)$!

Every part of $\mathcal{H}(k + 1)$ holds!

---

## Section 4: Conclusion

Applying $\mathcal{H}(G)$ at step $k = G - 1$ (initial column $G - 1$):
- If $C(x) = v(G - 1) = 1$, the pivot entry is taken from initial row $2G - 1$ and equals $P_{G-1} d_{G-1} \ge (M - 22)(G + 1) > 0$.
- If $C(x) = v(G - 1) = 0$, the pivot entry is taken from initial row $2G - 2$ and equals $-\nu\, d_{G-1} = -(M - 30)(G + 1) < 0$.

Since $B \in \mathbb{Z}^{2G \times 2G}$ is nonsingular, logspace-computable, has $\max_{i,j} |B_{i,j}| \le 2000\, G^2 = 500\, N^2$, and has a strictly unique global maximum entry (with zero column swaps and zero row/column ties) at every step $k = 0, \dots, G - 1$, `GECP` is **strongly $\mathsf{P}$-complete**. $\blacksquare$
