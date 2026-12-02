# Proof of Tightness for Hypercube Walks with Bounded Transition Counts (`TR00-077` / `BKS95`)

## Main Result

**Theorem 1 (Resolution of the Beigel–Kummer–Stephan / Tantau Hypercube Walk Conjecture).**
*For all positive integers $n, k \ge 1$ satisfying $nk \le 2^n$, there exists a self-avoiding walk on $\mathbb{B}^n = \{0,1\}^n$ whose transition counts are all equal to $k$ (in particular, at most $k$) and which visits:*
- *exactly $nk + 1$ distinct bitstrings (a simple path of length $nk$) when $k$ is odd; and*
- *exactly $nk$ distinct bitstrings (a simple cycle of length $nk$) when $k$ is even.*

Combining Theorem 1 with **Fact 28** and **Theorem 27** of Till Tantau (`ECCC TR00-077 rev 01`, pp. 10–11) immediately yields:

**Corollary 2 (Exact Verboseness Threshold for Selectivity Closures).**
*Let $C$ be any reasonable computational model with $FC \subseteq \mathrm{FREC}$, and let $n, k \ge 1$ be positive integers with $nk \le 2^n$. Define*
$$m^*(n, k) := \begin{cases} nk + 1 & \text{if } k \text{ is odd,} \\ nk & \text{if } k \text{ is even.} \end{cases}$$
*Then all languages in $\mathrm{E}_{k\text{-tt}}^C(C[\mathrm{SEL}])$ and $\mathrm{R}_{k\text{-tt}}^C(C[\mathrm{SEL}])$ are $(m^*(n, k), n)$-verbose, and are **not** $(m^*(n, k) - 1, n)$-verbose.*

*(Proof of Corollary 2: By Fact 28, every walk on $\mathbb{B}^n$ with transition counts at most $k$ visits at most $m^*(n, k)$ bitstrings, so Theorem 27 `(3) -> (1),(2)` gives $(m^*(n, k), n)$-verboseness. Conversely, Theorem 1 produces a walk with transition counts at most $k$ visiting $m^*(n, k) > m^*(n, k) - 1$ bitstrings, so Theorem 27 `(1),(2) -> (3)` rules out $(m^*(n, k) - 1, n)$-verboseness.)*

---

## Definitions and Inductive Invariants

Identify $\mathbb{B}^n = \{0, 1\}^n$ with $\{0, \dots, 2^n - 1\}$ via bit positions $0, 1, \dots, n - 1$, and denote the $i$-th standard basis vector by $e_i$ ($0 \le i < n$). A *simple path* of length $L$ is a sequence $(w_0, \dots, w_L)$ of $L + 1$ pairwise distinct vertices with $w_t \oplus w_{t+1} = e_{b_t}$; a *simple cycle* of length $L$ is a sequence $(w_0, \dots, w_{L-1})$ of $L$ pairwise distinct vertices with $w_t \oplus w_{(t+1) \bmod L} = e_{b_t}$. Its *transition sequence* is $b = (b_0, \dots, b_{L-1})$.

We say a cyclic transition sequence $b = (b_0, \dots, b_{L-1})$ on $\{0, \dots, n-1\}$ has a **permutation window** of length $n$ at index $s$ if $\{ b_{(s+j) \bmod L} : 0 \le j < n \} = \{0, 1, \dots, n-1\}$.

We prove by strong induction on $n \ge 1$ the following two invariants:

- **$\mathcal{I}_1(n)$ (Tight $k$-walks for all $nk \le 2^n$):** For every integer $k$ with $1 \le k \le \lfloor 2^n / n \rfloor$:
  1. if $k$ is odd, $\mathbb{B}^n$ has a simple path of length $nk$ ($nk+1$ distinct vertices) with transition counts $(k, \dots, k)$;
  2. if $k$ is even, $\mathbb{B}^n$ has a simple cycle of length $nk$ ($nk$ distinct vertices) with transition counts $(k, \dots, k)$ **and** containing a permutation window of length $n$.
- **$\mathcal{I}_2(n)$ (Balanced $2^n$-cycles with a permutation window, for $n \ge 4$):** Write $2^n = n(2A) + 2R$ with $A = \lfloor 2^{n-1} / n \rfloor$ and $0 \le R < n$. Then $\mathbb{B}^n$ has a Hamiltonian cycle $G_n$ of length $2^n$ containing a permutation window of length $n$, whose transition counts $(c_0, \dots, c_{n-1})$ are all even, lie in $\{2A, 2A+2\}$, and satisfy $c_{n-2} = c_{n-1}$ (specifically: if $R \le n-2$, put $c_i = 2A+2$ for $0 \le i < R$ and $c_i = 2A$ otherwise; if $R = n-1$, put $c_{n-3} = 2A$ and all other $c_i = 2A+2$).

Note that we do **not** assume Bhat–Savage (1996) as an external black box: $\mathcal{I}_2(n)$ is self-contained and proved simultaneously with $\mathcal{I}_1(n)$.

---

## Base Cases ($1 \le n \le 13$)

Explicit transition sequences for $n \in \{1, 2, 3, 4, 5\}$ ($k \in \{1..6\}$) and $G_4, G_5$ are constructed explicitly (`verify.py`, Suite 0), and the constructions of Lemmas 1–3 below execute deterministically across all $n \in \{6, \dots, 13\}$ and all $1 \le k \le \lfloor 2^n/n \rfloor$ (`1,391` cases verified across $n=1..13$ in `verify.py`, Suite 1):
- $n=1, k=1$: `[0]` (vertices `0, 1`, length `1`); $k=2$: `[0, 0]` (vertices `0, 1`, length `2`, perm window at `0`).
- $n=2, k=1$: `[0, 1]`; $k=2$: `[0, 1, 0, 1]` (perm window at `0`).
- $n=3, k=2$: `[1, 2, 1, 0, 2, 0]` (perm window at `1`).
- $n=4, k=3$: `[2, 0, 3, 2, 1, 0, 1, 2, 1, 3, 0, 3]`; $k=4$ and $G_4$: `[0, 1, 0, 2, 3, 2, 0, 1, 2, 1, 3, 1, 0, 3, 2, 3]` (perm window at `1`).
- $n=5, k=5$: `[2, 0, 2, 3, 1, 0, 1, 4, 1, 2, 4, 3, 4, 2, 0, 3, 1, 2, 3, 0, 3, 4, 0, 1, 4]`; $k=6$: `[4, 2, 4, 1, 2, 3, 0, 3, 2, 1, 2, 4, 3, 1, 0, 3, 0, 2, 1, 3, 4, 0, 1, 0, 4, 0, 1, 2, 4, 3]` (perm window at `2`).
- $G_5$: `[0, 2, 1, 3, 4, 2, 0, 1, 0, 4, 0, 1, 0, 3, 0, 4, 2, 0, 2, 1, 2, 3, 4, 0, 3, 1, 3, 4, 1, 3, 2, 4]` (counts `(8, 6, 6, 6, 6)`, perm window at `0`).

---

## Step 1: Horizontal Ladder Lemma ($n-1 \to n$ for $k \le \lfloor 2^{n-1}/(n-1) \rfloor$)

**Lemma 1.** *Assume $\mathcal{I}_1(n-1)$ holds with $n \ge 3$. Then every $1 \le k \le \lfloor 2^{n-1}/(n-1) \rfloor$ satisfies $\mathcal{I}_1(n)$.*

*Proof.* Write $x^+ := x \oplus e_{n-1}$ for $x \in \mathbb{B}^{n-1} \times \{0\} \subset \mathbb{B}^n$.
- **Odd $k = 2m + 1$:** Let $(w_0, \dots, w_{(n-1)k})$ be the simple path from $\mathcal{I}_1(n-1)$. Since $2m - 1 = k - 2 < (n-1)k$ (as $n-1 \ge 2$), the $m$ edges $(w_{2j}, w_{2j+1})$ for $0 \le j \le m - 1$ are pairwise vertex-disjoint and avoid $w_{(n-1)k}$. Replacing each $(w_{2j}, w_{2j+1})$ by the 3-edge detour $w_{2j} \to w_{2j}^+ \to w_{2j+1}^+ \to w_{2j+1}$ and appending the final edge $w_{(n-1)k} \to w_{(n-1)k}^+$ yields a simple path in $\mathbb{B}^n$ of $nk+1$ distinct vertices (those of the original path in layer $0$, plus $2m+1 = k$ distinct vertices in layer $1$), preserving all transition counts on $0, \dots, n-2$ at $k$ and using bit $n-1$ exactly $2m + 1 = k$ times.
- **Even $k = 2m$:** Rotate the simple cycle $(w_0, \dots, w_{(n-1)k-1})$ from $\mathcal{I}_1(n-1)$ so that a permutation window of length $n-1$ occupies edges $0, 1, \dots, n-2$ (between vertices $w_0, \dots, w_{n-1}$). Since $(n-1) + (k-1) < (n-1)k$ for all $n \ge 3, k \ge 2$ (as $n + k - 2 < nk - k \iff (n-2)(k-1) > 0$), the $m$ edges $(w_{n-1+2j}, w_{n-1+2j+1})$ for $0 \le j \le m - 1$ are pairwise vertex-disjoint and strictly follow edge $n-2$ without wrapping into $\{0, \dots, n-2\}$. Replacing each by $w \to w^+ \to v^+ \to v$ yields a simple cycle of length $nk$ in $\mathbb{B}^n$ with transition counts $(k, \dots, k)$, whose first $n$ transitions are $b_0, \dots, b_{n-2}$ followed by $n-1$ (at $w_{n-1} \to w_{n-1}^+$), forming a permutation window of length $n$. $\square$

---

## Step 2: $P \square C_4$ Lifting Framework ($n-2 \to n$)

Let $C$ be a simple cycle of length $L$ in $\mathbb{B}^{n-2}$ containing a length-$(n-2)$ permutation window, and let $k_0, \dots, k_{n-3}, k_{\mathrm{v}}$ be even positive integers with $V := k_0 + \dots + k_{n-3} + 2k_{\mathrm{v}}$ even. Set $r := k_{\mathrm{v}} - 1$ (odd) and $d := 2L - V/2$.

### Lemma 2 (Even-Cycle $P \square C_4$ Construction)
*Rotate $C$ so a permutation window of length $n-2$ occupies edges $0, \dots, n-3$, and delete edge $L-1$ to obtain a simple path $P = (u_0, \dots, u_{L-1})$ with transition sequence $\tau = (\tau_0, \dots, \tau_{L-2})$ and coordinate counts $c'_i$. Suppose $d \ge 0$ and for every $0 \le i \le n-3$, $\mathrm{need}_i := (k_i - 2c'_i)/2$ satisfies $0 \le \mathrm{need}_i \le c'_i$. Suppose further that there exists $F \subseteq \{1, \dots, L-2\}$ (avoiding edge $0$) with $|\{t \in F : \tau_t = i\}| = \mathrm{need}_i$ such that $(\{0, \dots, L-1\}, F)$ has at least $d$ interior isolated vertices (vertices $t \in \{1, \dots, L-2\}$ with $t-1, t \notin F$). Then $\mathbb{B}^n$ contains a simple cycle of length $V$ with transition counts $(k_0, \dots, k_{n-3}, k_{\mathrm{v}}, k_{\mathrm{v}})$ and a length-$n$ permutation window.*

*Proof.* View $\mathbb{B}^n = \mathbb{B}^2 \times \mathbb{B}^{n-2}$ via $(y, u) \mapsto (y \cdot 2^{n-2}) + u$, identifying $\mathbb{B}^2$ with the $4$-cycle $00 \xrightarrow{n-1} 01 \xrightarrow{n-2} 11 \xrightarrow{n-1} 10 \xrightarrow{n-2} 00$ (rows $0, 1, 3, 2$). Set $|F| = \sum \mathrm{need}_i = V/2 - L - k_{\mathrm{v}} + 1$. The graph $(\{0, \dots, L-1\}, F)$ has $L - |F| = d + r$ connected components (intervals). Choose a set $S$ of $d$ interior isolated vertices (so $0, L-1 \notin S$), leaving $r$ nonempty interval blocks $B_1, \dots, B_r$ (with $B_1 = \{0\}$ since $0 \notin F$ and $0 \notin S$). Construct the cycle in $\mathbb{B}^n$ as follows:
1. Traverse columns $t = 0, \dots, L-1$ left to right, tracking active row $y \in \{00, 11\}$ starting at $00$:
   - If $t \in S$, visit $(y, u_t)$ and advance to $t+1$ in row $y$.
   - If $t = a$ starts block $B_j = [a..b]$: if $y = 00$, trace $(00, u_a) \to \dots \to (00, u_b) \to (01, u_b) \to \dots \to (01, u_a) \to (11, u_a) \to \dots \to (11, u_b)$ and set $y \leftarrow 11$; if $y = 11$, reverse rows $00 \leftrightarrow 11$ and set $y \leftarrow 00$. Advance to $b+1$.
2. Because $r$ is odd, after column $L-1$ we end at $(11, u_{L-1})$. Step $(11, u_{L-1}) \to (10, u_{L-1})$ (flipping bit $n-1$), walk back along row $10$ from $L-1$ down to $0$, and close via $(10, u_0) \to (00, u_0)$ (flipping bit $n-2$).

Check all properties:
- Every $t \in S$ visits $2$ rows ($\{00 \text{ or } 11, 10\}$) and every $t \notin S$ visits all $4$ rows, all pairwise distinct, giving $4L - 2d = V$ vertices.
- Every edge $\tau_t$ inside a block ($t \in F$) is traversed $3$ times on $\{00, 01, 11\}$ plus $1$ time on $10$ ($4$ total); every other $\tau_t$ ($t \notin F$) is traversed $2$ times; thus bit $i \le n-3$ has count $2c'_i + 2\,\mathrm{need}_i = k_i$.
- Each of the $r$ blocks flips bit $n-1$ once and bit $n-2$ once; closing flips bit $n-1$ at $L-1$ and bit $n-2$ at $0$, giving $r+1 = k_{\mathrm{v}}$ for both $n-2$ and $n-1$.
- Because $B_1 = \{0\}$, the return along row $10$ finishes with transitions $\tau_{n-3}, \dots, \tau_0$, followed immediately by $(10, u_0) \to (00, u_0)$ (bit $n-2$) and $(00, u_0) \to (01, u_0)$ (bit $n-1$), giving a permutation window of length $n$. $\square$

### Lemma 3 (Odd-Path $P \square C_4$ Construction)
*Let $C$ be a simple cycle of length $L_{\mathrm{full}}$ in $\mathbb{B}^{n-2}$ containing a length-$(n-2)$ permutation window, and let $k \ge 5$ be odd ($k' := k - 1$ even). Rotate $C$ so the permutation window occupies the last $n-2$ edges of the path $P_{\mathrm{all}} = (u_0, \dots, u_{L_{\mathrm{full}}-1})$ obtained by deleting the following edge. Set $L_0 := L_{\mathrm{full}} - (n-2)$, let $P_{\mathrm{pref}}$ be the prefix $(u_0, \dots, u_{L_0-1})$ with transition counts $c_p[i]$, and suppose $0 \le \mathrm{need}_i := (k' - 2c_p[i])/2 \le c_p[i]$ for all $0 \le i \le n-3$. Let $r_{\max} := L_0 - \sum_i \mathrm{need}_i$ and $d_{\mathrm{skip}} := \max(0, r_{\max} - k')$. Suppose there exists $F \subseteq \{0, \dots, L_0 - 2\}$ with $|\{t \in F : \tau_t = i\}| = \mathrm{need}_i$ having at least $d_{\mathrm{skip}}$ interior isolated vertices in $\{1, \dots, L_0 - 2\}$, and suppose $v_n := k - r \le \frac{3(n-2)+1}{2}$ where $r := r_{\max} - d_{\mathrm{skip}}$. Then $\mathbb{B}^n$ contains a simple path of length $nk$ ($nk+1$ distinct vertices) with transition counts $(k, \dots, k)$.*

*Proof.* Pick $d_{\mathrm{skip}}$ interior isolated vertices $S$ in $P_{\mathrm{pref}}$, leaving $r = r_{\max} - d_{\mathrm{skip}}$ blocks on $\{0, \dots, L_0 - 1\}$. First walk backward along row $10$ from $(10, u_{L_0-1})$ down to $(10, u_0)$, step $(10, u_0) \to (00, u_0)$ (bit $n-2$), and traverse the $r$ blocks and $d_{\mathrm{skip}}$ skipped columns of $\{0, \dots, L_0 - 1\}$ exactly as in Lemma 2 (without closing to row $10$), ending at $(y_0, u_{L_0-1})$ where $y_0 = 00$ if $r$ is even and $y_0 = 11$ if $r$ is odd. This prefix uses $2c_p[i] + 2\,\mathrm{need}_i = k'$ of each bit $i \le n-3$, $r$ of bit $n-1$, and $r+1$ of bit $n-2$.

It remains to step once through each of the $d_{\mathrm{tail}} := n-2$ tail edges $\tau_{L_0-1}, \dots, \tau_{L_{\mathrm{full}}-2}$ (a permutation of $\{0, \dots, n-3\}$, bringing every coordinate $0 \le i \le n-3$ to $k'+1 = k$) while adding $v_n = k - r$ flips of bit $n-1$ and $v_{n-1} = k - (r + 1) = v_n - 1$ flips of bit $n-2$ across the $d_{\mathrm{tail}}$ tail columns $L_0, \dots, L_{\mathrm{full}}-1$. Note that $v_n \ge 1$ by definition of $d_{\mathrm{skip}}$ ($r \le k' = k-1$). Order the $4$-cycle $C_4$ cyclically as $c_0=00, c_1=01, c_2=11, c_3=10$. From **any** vertex $c_s$ ($s \in \{0,1,2,3\}$) on $C_4$:
- taking $0$ steps uses $(0,0)$ flips of `(bit n-1, bit n-2)`;
- taking $1$ step in the appropriate direction uses $(1,0)$ or $(0,1)$;
- taking $2$ steps uses $(1,1)$;
- taking $3$ steps in the two directions uses $(2,1)$ and $(1,2)$ respectively.

Thus at each tail column $j \in \{0, \dots, d_{\mathrm{tail}}-1\}$ we can realize any pair $(a_j, b_j) \in \{(0,0), (1,0), (0,1), (1,1), (2,1), (1,2)\}$ independently. Since $1 \le v_n \le \frac{3d_{\mathrm{tail}}+1}{2}$:
- if $v_n \le d_{\mathrm{tail}}$: take one $(1,0)$, $(v_n-1)$ copies of $(1,1)$, and $(d_{\mathrm{tail}} - v_n)$ copies of $(0,0)$;
- if $v_n > d_{\mathrm{tail}}$: set $q := v_n - d_{\mathrm{tail}} \in \{1, \dots, \lfloor (d_{\mathrm{tail}}+1)/2 \rfloor\}$, and take $q$ copies of $(2,1)$, $q-1$ copies of $(1,2)$, and $d_{\mathrm{tail}} - (2q - 1) \ge 0$ copies of $(1,1)$.

In both cases the vertical flip totals are $(v_n, v_n - 1)$, bringing bits $n-1$ and $n-2$ to $k$. All vertices visited across $\{0, \dots, L_{\mathrm{full}}-1\}$ are pairwise distinct, and since the resulting graph is a simple path of $nk$ edges, it visits $nk + 1$ distinct vertices. $\square$

---

## Step 3: Verification of All Inequalities for $n \ge 14$

Assume $n \ge 14$ and that $\mathcal{I}_1(m), \mathcal{I}_2(m)$ hold for all $m < n$. Let $k$ satisfy $\lfloor 2^{n-1}/(n-1) \rfloor < k \le \lfloor 2^n/n \rfloor$; note $k > 2^{n-1}/(n-1) \ge 2^{13}/13 > 630$. All bounds below use elementary integer arithmetic (`verify.py`, Suite 2 checks every $n \in [14, 200]$).

### 3.1. Proof of $\mathcal{I}_2(n)$ ($G_n$)
Apply Lemma 2 with $C = G_{n-2}$ ($L = 2^{n-2}$), $V = 2^n$ (so $d = 0$, no isolated vertices needed), and target counts $(k_0, \dots, k_{n-1})$ from $\mathcal{I}_2(n)$. Write $2^{n-2} = (n-2)(2a) + 2r_0$ ($0 \le r_0 < n-2$) and $2^n = n(2A) + 2R$ ($0 \le R < n$). Then $c'_i \in [2a-1, 2a+2]$ and $k_i \in \{2A, 2A+2\}$.
- Lower bound $2c'_i \le k_i$: $2(2a+2) \le \frac{2^{n-1}}{n-2} + 4 \le \frac{2^n}{n} - 2 < 2A$ for all $n \ge 7$ (at $n=14$: $\frac{8192}{12}+4 < 687 < 1170$).
- Upper bound $k_i \le 4c'_i - 2$ (allowing avoidance of edge $0$): $4c'_i - 2 \ge 4(2a-1) - 2 > \frac{2^n}{n-2} - 14 > \frac{2^n}{n} + 2 \ge k_i$ for all $n \ge 9$ (at $n=14$: $\frac{16384}{12} - 14 > 1351 > 1172$).

Thus $\mathrm{need}_i \in [0, c'_i - 1]$, edge $0$ is avoided, and Lemma 2 yields $G_n$ satisfying $\mathcal{I}_2(n)$.

### 3.2. Proof of $\mathcal{I}_1(n)$ for Even $k$ ($\lfloor 2^{n-1}/(n-1) \rfloor < k \le \lfloor 2^n/n \rfloor$)
Let $2b$ be the smallest even integer such that $(n-2)(2b) \ge \frac{nk}{4}$ (note $\frac{nk}{4}$ may be half-integer, handled identically). Set $k_0 = \dots = k_{n-1} = k$.
- **Case A ($(n-2)(2b) \le 2^{n-2}$):** Apply Lemma 2 to $C = H(n-2, 2b)$ (from $\mathcal{I}_1(n-2)$, length $L = (n-2)(2b)$) with $k_i = k$. Here $c'_0 = 2b-1$ and $c'_i = 2b$ ($i \ge 1$).
  - Since $2b - 2 < \frac{nk}{4(n-2)}$, $2c'_i \le 2(2b) < \frac{nk}{2(n-2)} + 4 < k$ (true since $\frac{n-4}{2(n-2)}k > 4$ for $n \ge 14, k \ge 632$).
  - Since $L < \frac{nk}{4} + 2(n-2)$, we have $0 \le d = 2L - \frac{nk}{2} \le 4(n-2) - 1 = 4n - 9$.
  - Avoid edge $0$ and the last $d+1$ edges $\{L-d-2, \dots, L-2\}$ when forming $F$; this avoids at most $d+2 \le 4n - 7$ edges of each coordinate, creating $d$ interior isolated vertices $\{L-d-1, \dots, L-2\}$. Feasibility requires $c'_i - \mathrm{need}_i = \frac{4c'_i - k}{2} \ge 4n - 7$. Indeed, $(n-2)(2b) \ge \frac{nk}{4} \implies 4(2b) \ge k + \frac{2k}{n-2}$, so
    $$\frac{4(2b-1) - k}{2} \ge \frac{k}{n-2} - 2 > \frac{2^{n-1}}{(n-1)(n-2)} - 2 \ge \frac{8192}{156} - 2 = 50.51 > 49 = 4(14) - 7$$
    for $n = 14$, and for $n \ge 15$ the LHS grows by a factor of at least $2\frac{n-2}{n} \ge \frac{12}{7}$ at each step (adding $> 37$ per step for $n \ge 14$).
- **Case B ($(n-2)(2b) > 2^{n-2}$):** Apply Lemma 2 to $C = G_{n-2}$ ($L = 2^{n-2}$). By minimality of $2b$, $2^{n-2} < (n-2)(2b) < \frac{nk}{4} + 2(n-2)$, so $0 \le d = 2 \cdot 2^{n-2} - \frac{nk}{2} \le 4(n-2) - 1$, again avoiding at most $d+2 \le 4n - 7$ edges. Meanwhile this Case B trigger forces $\frac{nk}{4} > 2^{n-2} - 2(n-2)$, i.e. $k > \frac{2^n}{n} - 8$, so $2c'_i \le 2(2a+2) \le \frac{2^{n-1}}{n-2} + 4 < \frac{2^n}{n} - 8 < k$ for all $n \ge 14$, and
  $$c'_i - \mathrm{need}_i = \frac{4c'_i - k}{2} \ge \frac{4(2a-1) - 2^n/n}{2} > \frac{2^n}{n(n-2)} - 6 \ge \frac{16384}{168} - 6 = 91.52 > 49 = 4(14) - 7$$
  for all $n \ge 14$.

### 3.3. Proof of $\mathcal{I}_1(n)$ for Odd $k$ ($\lfloor 2^{n-1}/(n-1) \rfloor < k \le \lfloor 2^n/n \rfloor$)
Set $k' := k - 1 \ge 630$ (even). Let $2b$ be the smallest even integer such that $(n-2)(2b-1) \ge \frac{nk'}{4}$.
- **Case Ao ($(n-2)(2b) \le 2^{n-2}$):** Apply Lemma 3 to $C = H(n-2, 2b)$ ($L_0 = (n-2)(2b-1)$). Deleting the perm window and following edge leaves $c_p[i] \in \{2b-2, 2b-1\}$.
  - $2b - 2 < \frac{nk'}{4(n-2)} + 1 \implies 2c_p[i] \le 2(2b-1) < \frac{nk'}{2(n-2)} + 4 < k'$.
  - $r_{\max} - k' = 2L_0 - \frac{nk'}{2} - 1 \in [-1, 4(n-2) - 2]$. If $r_{\max} = k' - 1 = k - 2$, then $d_{\mathrm{skip}} = 0$ and $v_n = 2 \le \frac{3(n-2)+1}{2}$. Otherwise $0 \le d_{\mathrm{skip}} \le 4n - 10$ and $v_n = 1$; avoiding the last $d_{\mathrm{skip}} + 1 \le 4n - 9$ edges of $P_{\mathrm{pref}}$ leaves $d_{\mathrm{skip}}$ interior isolated vertices, feasible since
    $$c_p[i] - \mathrm{need}_i = \frac{4c_p[i] - k'}{2} \ge \frac{4(2b-2) - k'}{2} \ge \frac{k'}{n-2} - 4 > \frac{2^{n-1}}{(n-1)(n-2)} - 4 - \frac{2}{n-2} > 48.3 > 47 = 4(14) - 9$$
    for all $n \ge 14$.
- **Case Bo ($(n-2)(2b) > 2^{n-2}$):** Apply Lemma 3 to $C = G_{n-2}$ ($L_0 = 2^{n-2} - (n-2)$). Deleting the perm window and following edge gives $c_p[i] \in [2a-2, 2a+1]$.
  - By minimality of $2b$, $(n-2)(2b - 3) < \frac{nk'}{4}$, so $2^{n-2} < (n-2)(2b) < \frac{nk'}{4} + 3(n-2)$ (in particular $k' > \frac{2^n - 12(n-2)}{n} > \frac{2^n}{n} - 12$, giving $2c_p[i] \le 2(2a+1) \le \frac{2^{n-1}}{n-2} + 2 < \frac{2^n}{n} - 12 < k'$ for $n \ge 14$) and $2L_0 - \frac{nk'}{2} - 1 \le 4(n-2) - 3 = 4n - 11$.
  - If $r_{\max} \ge k'$, then $d_{\mathrm{skip}} = r_{\max} - k' \le 4n - 11$ and $v_n = 1$; avoiding the last $d_{\mathrm{skip}} + 1 \le 4n - 10$ edges is feasible since
    $$c_p[i] - \mathrm{need}_i \ge \frac{4(2a-2) - k'}{2} > \frac{2^n}{n(n-2)} - 8 \ge \frac{16384}{168} - 8 = 89.52 > 46 = 4(14) - 10$$
    for all $n \ge 14$.
  - If $r_{\max} < k'$, then $d_{\mathrm{skip}} = 0$ and $v_n = k - r_{\max} = 2(n-2) + 2 - \frac{2^n - n(k-1)}{2}$. Since $n \ge 3$ and $k$ is odd, $nk \ne 2^n$ (indeed $2^n/n$ is an integer only when $n=2^r$, and $2^{2^r - r}$ is even for $r \ge 2$). Moreover $2^n - n(k-1)$ is even (as $2^n$ and $n(k-1)$ are both even), and since $nk \le 2^n - 1$ (and $nk \le 2^n - 2$ when $n$ is even), we always have $\frac{2^n - n(k-1)}{2} \ge \frac{n+1}{2}$. Therefore
    $$v_n \le 2n - 2 - \frac{n+1}{2} = \frac{3n - 5}{2} = \frac{3(n-2) + 1}{2},$$
    satisfying the hypothesis of Lemma 3.

This closes the induction for all $n \ge 1$ and all $1 \le k \le \lfloor 2^n / n \rfloor$. $\square$
