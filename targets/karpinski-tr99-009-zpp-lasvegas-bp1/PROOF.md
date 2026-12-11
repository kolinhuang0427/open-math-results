# Resolution of Karpinski–Mubarakzjanov's Conjecture on `LasVegas` vs `ZPP` for `OBDD` and `BP1`

**Target:** `targets/karpinski-tr99-009-zpp-lasvegas-bp1`  
**Source problem:** Marek Karpinski and Rustam Mubarakzjanov, *"A Note on Las Vegas OBDDs"*, ECCC Report `TR99-009` (March 1999), §1 (p. 2) and §3 (p. 5).

---

## Executive Summary

Karpinski and Mubarakzjanov (`TR99-009`, §1 p. 2) defined for branching-program models $\mathcal{M} \in \{\mathrm{OBDD}, \mathrm{BP1}, \mathrm{BP}k\}$ the randomized complexity classes
$$\mathrm{P}\text{-}\mathcal{M} \;\subseteq\; \mathrm{LasVegas}\text{-}\mathcal{M} \;\subseteq\; \mathrm{ZPP}\text{-}\mathcal{M} \;:=\; \mathrm{RP}\text{-}\mathcal{M} \cap \mathrm{coRP}\text{-}\mathcal{M},$$
proved $\mathrm{P\text{-}OBDD} = \mathrm{LasVegas\text{-}OBDD}$ (Theorem 1), $\mathrm{ZPP\text{-}BP1} \subseteq \mathrm{LasVegas\text{-}BP3}$ (Theorem 2), and $\mathrm{RP}_\pi\text{-}\mathrm{OBDD} \cap \mathrm{coRP}_\pi\text{-}\mathrm{OBDD} = \mathrm{LasVegas}_\pi\text{-}\mathrm{OBDD}$ under the *same* variable ordering $\pi$ and a *constant* number of random source branching programs (`RSP`s) (Theorem 3), and **conjectured** (`TR99-009`, §3 p. 5) that
$$\mathrm{LasVegas}\text{-}\mathrm{OBDD} = \mathrm{ZPP}\text{-}\mathrm{OBDD} \qquad \text{and} \qquad \mathrm{LasVegas}\text{-}\mathrm{BP1} = \mathrm{ZPP}\text{-}\mathrm{BP1}.$$

We **completely refute both parts of the conjecture** — proving in fact the strictly stronger separation $\mathrm{ZPP\text{-}OBDD} \not\subseteq \mathrm{LasVegas\text{-}BP1}$ — and complete the surrounding structural picture with three sharp companion results:

1. **Theorem 1 (Simultaneous Refutation for Both `OBDD` and `BP1`).** For every even $n \ge 2$, let $f_n : \{0,1\}^{n \times n} \to \{0,1\}$ ($N = n^2$ variables) be the row/column parity matrix function (introduced in two-way best-partition communication complexity by Jukna, `TR04-062` / *IPL* 2005):
   $$f_n(A) = 1 \iff \Bigl(\exists\, i \in [n] : \bigoplus_{j=1}^n A_{i,j} = 1\Bigr) \;\wedge\; \Bigl(\forall\, j \in [n] : \bigoplus_{i=1}^n A_{i,j} = 1\Bigr).$$
   - **(a) Polynomial-size `RP-OBDD` and `coRP-OBDD`:** For every $\varepsilon \in (0, 1)$ (including inverse-polynomial $\varepsilon(N) = N^{-c}$), letting $q = 2^t > (n-1)/\varepsilon$, $f_n$ is computed by a $\mathrm{coRP}\text{-}\mathrm{OBDD}$ (row-major ordering $\pi_{\mathrm{row}}$) of size at most $4 q^2 n(n-1) + 2q + 1$ and by an $\mathrm{RP}\text{-}\mathrm{OBDD}$ (column-major ordering $\pi_{\mathrm{col}}$) of size at most $q^2(2n+1)(n-1) + 2q + 1$, each with one-sided error at most $(n-1)/q < \varepsilon$, unbiased $(1/2, 1/2)$ random nodes, and a single top-level `RSP`. Hence $f_n \in \mathrm{ZPP\text{-}OBDD} \subseteq \mathrm{ZPP\text{-}BP1}$.
   - **(b) Exponential lower bound against all `LasVegas-BP1`s:** For every even $n \ge 2$ and every abstention bound $\delta \in [0, 1/2)$, every Las Vegas syntactic read-once branching program computing $f_n$ with zero error and abstention probability at most $\delta$ on every input has at least
     $$S_{\mathrm{det}}(B) \;\ge\; (1 - 2\delta) \cdot 2^{n/2} \;=\; (1 - 2\delta) \cdot 2^{\sqrt{N}/2}$$
     deterministic non-sink nodes. In particular, $f_n \notin \mathrm{LasVegas\text{-}BP1}$ (even for abstention $\delta = \frac{1}{2} - 2^{-o(\sqrt{N})}$), and hence
     $$\mathrm{P\text{-}OBDD} = \mathrm{LasVegas\text{-}OBDD} \;\subsetneq\; \mathrm{ZPP\text{-}OBDD}, \qquad \mathrm{LasVegas\text{-}BP1} \;\subsetneq\; \mathrm{ZPP\text{-}BP1}, \qquad \mathrm{ZPP\text{-}OBDD} \not\subseteq \mathrm{LasVegas\text{-}BP1}.$$

2. **Theorem 2 (Tightness of Read-Twice and Sharpness of the $\delta = 1/2$ Threshold).**
   - **(a) Tight simulation in `BP2`:** $\mathrm{ZPP\text{-}BP1} \subseteq \mathrm{LasVegas\text{-}BP2}$ (strictly tightening `TR99-009` Theorem 2 from `BP3` to `BP2`, with additive size $|B_1| + |B_2|$). Combined with Theorem 1, $\mathrm{LasVegas\text{-}BP1} \subsetneq \mathrm{ZPP\text{-}BP1} \subseteq \mathrm{LasVegas\text{-}BP2}$.
   - **(b) Sharp phase transition at $\delta = 1/2$:** For every even $n \ge 2$ and $q = 2^t$, $f_n$ admits a Las Vegas `BP1` of size at most $q^2(2n+1)(n-1) + 2q + 2n^2 - n + 5$ with zero error and abstention probability at most $\frac{1}{2} + \frac{n-1}{2q}$ (hence $\frac{1}{2} + N^{-c}$ in polynomial size). Thus the $\delta < 1/2$ threshold in Theorem 1(b) is exact.

3. **Theorem 3 (Unconditional Same-Ordering Collapse for OBDDs, Removing Constant-`RSP`).**
   For any fixed ordering $\pi$ of $n$ variables and any $h : \{0,1\}^n \to \{0,1\}$, if $h$ has an $\mathrm{RP}$ $\pi$-OBDD $B_1$ of total size $s_1$ (one-sided error $\le \varepsilon_1 < 1$) and a $\mathrm{coRP}$ $\pi$-OBDD $B_2$ of total size $s_2$ (one-sided error $\le \varepsilon_2 < 1$) — with **arbitrarily many random nodes / `RSP`s interleaved arbitrarily with deterministic nodes** — then setting $\delta := \max(\varepsilon_1, \varepsilon_2) < 1$, $h$ has a deterministic $\pi$-OBDD of total size at most
   $$3 + (n - 1) \cdot (s_1 s_2)^{\frac{1}{1 - \delta}}$$
   (in particular, $3 + (n - 1)(s_1 s_2)^2$ whenever $\varepsilon_1, \varepsilon_2 \le 1/2$). Thus $\mathrm{RP}_\pi\text{-}\mathrm{OBDD} \cap \mathrm{coRP}_\pi\text{-}\mathrm{OBDD} = \mathrm{LasVegas}_\pi\text{-}\mathrm{OBDD} = \mathrm{P}_\pi\text{-}\mathrm{OBDD}$ unconditionally for every fixed ordering $\pi$, completely removing the constant-`RSP` hypothesis of `TR99-009` Theorem 3 and isolating different variable orderings ($\pi_1 \ne \pi_2$) as the sole mechanism behind $\mathrm{LasVegas\text{-}OBDD} \subsetneq \mathrm{ZPP\text{-}OBDD}$.

---

## 1. Preliminaries and Model Definitions (`TR99-009`)

Following Karpinski–Mubarakzjanov (`TR99-009`, §1–§3), Sauerhoff (`TR97-030`, `TR98-018`), and Wegener (2000):

- **Randomized branching program (BP):** A finite directed acyclic graph (DAG) $B = (V, E)$ over Boolean input variables $X = \{x_1, \dots, x_N\}$ with a designated source $s \in V$ and a partition of $V$ into *deterministic branching nodes* $V_{\mathrm{det}}$ (each labeled by a variable $x_r \in X$ with one outgoing $0$-edge and one outgoing $1$-edge), *random nodes* $V_{\mathrm{rand}}$ (each carrying a discrete probability distribution over its finitely many outgoing edges; in our upper bounds every random node is an unbiased binary $(1/2, 1/2)$ coin flip), and *sinks* $V_{\mathrm{sink}}$ (out-degree $0$, labeled in $\{0, 1\}$ for Monte Carlo programs or $\{0, 1, ?\}$ for Las Vegas programs).
- **Computation:** On an input $a \in \{0,1\}^N$, computation starts at $s$; at a deterministic node labeled $x_r$, it follows the $a_r$-edge; at a random node, it samples an outgoing edge independently according to its transition distribution; it terminates upon reaching a sink and outputs that sink's label. The size $|B| := |V|$ is the total number of nodes, and $S_{\mathrm{det}}(B) := |V_{\mathrm{det}}| \le |B|$ is the number of deterministic non-sink nodes.
- **Syntactic read-$k$ (`BPk`) and ordered (`OBDD`) restrictions:**
  - $B$ is a *read-$k$-times branching program* (`BPk`, and `BP1` for read-once) if every directed path in $B$ contains at most $k$ nodes labeled by each variable $x_r \in X$.
  - $B$ is a *$\pi$-OBDD* (respecting a total order $\pi = (x_{\pi(1)}, \dots, x_{\pi(N)})$ on $X$) if on every directed path in $B$, whenever a node labeled $x_{\pi(u)}$ precedes a node labeled $x_{\pi(v)}$, we have $u < v$. An *OBDD* is a $\pi$-OBDD for some ordering $\pi$.
  - As in `TR99-009` §1 (p. 2), a *random source branching program* (`RSP`) is a subprogram rooted at a random node that has no incoming edge from another random node. (Every construction in Theorem 1(a) has a single top-level `RSP`, while Theorem 3 requires no bound on the number or placement of `RSP`s.)
- **Acceptance modes and complexity classes:** Let $h : \{0,1\}^N \to \{0,1\}$.
  - $B$ is an *$\mathrm{RP}$-program* for $h$ with error bound $\varepsilon \in [0, 1/2)$ (or more generally $\varepsilon \in [0, 1)$) if $\Pr[B(a) = 1] = 0$ whenever $h(a) = 0$, and $\Pr[B(a) = 1] \ge 1 - \varepsilon$ whenever $h(a) = 1$.
  - $B$ is a *$\mathrm{coRP}$-program* for $h$ with error bound $\varepsilon$ if $\Pr[B(a) = 1] = 1$ whenever $h(a) = 1$, and $\Pr[B(a) = 1] \le \varepsilon$ whenever $h(a) = 0$.
  - $B$ is a *Las Vegas program* for $h$ with abstention bound $\delta \in [0, 1/2)$ (or more generally $\delta \in [0, 1)$) if $\Pr[B(a) = 1 - h(a)] = 0$ (zero error) and $\Pr[B(a) = ?] \le \delta$ for all $a \in \{0,1\}^N$.
  - For $\mathcal{M} \in \{\mathrm{OBDD}, \mathrm{BP1}, \mathrm{BP2}, \dots\}$, a family $(h_N)$ lies in $\mathrm{P}\text{-}\mathcal{M}$ (resp. $\mathrm{RP}\text{-}\mathcal{M}$, $\mathrm{coRP}\text{-}\mathcal{M}$, $\mathrm{LasVegas}\text{-}\mathcal{M}$) if it is computed by polynomial-size deterministic (resp. $\mathrm{RP}$ with $\varepsilon < 1/2$, $\mathrm{coRP}$ with $\varepsilon < 1/2$, Las Vegas with $\delta < 1/2$) $\mathcal{M}$-programs. As in `TR99-009` (p. 2),
    $$\mathrm{ZPP}\text{-}\mathcal{M} \;:=\; \mathrm{RP}\text{-}\mathcal{M} \cap \mathrm{coRP}\text{-}\mathcal{M}.$$
    Crucially, for $\mathcal{M} = \mathrm{OBDD}$, membership in $\mathrm{RP\text{-}OBDD} \cap \mathrm{coRP\text{-}OBDD}$ allows the $\mathrm{RP}$-OBDD and the $\mathrm{coRP}$-OBDD to use *different* variable orderings $\pi_1, \pi_2$.

---

## 2. Proof of Theorem 1

For every even integer $n \ge 2$, let $X = \{x_{i,j} : 1 \le i,j \le n\}$ ($N = n^2$ variables), identified with $n \times n$ Boolean matrices $A = (A_{i,j}) \in \{0,1\}^{n \times n}$. Define $f_n : \{0,1\}^{n \times n} \to \{0,1\}$ by
$$f_n(A) = 1 \iff \Bigl(\exists\, i \in [n] : \bigoplus_{j=1}^n A_{i,j} = 1\Bigr) \;\wedge\; \Bigl(\forall\, j \in [n] : \bigoplus_{i=1}^n A_{i,j} = 1\Bigr).$$
(In words: $A$ has at least one odd-parity row and all columns of $A$ have odd parity.)

### 2.1. Proof of Theorem 1(a): Polynomial-Size `coRP-OBDD` and `RP-OBDD`

Fix any even $n \ge 2$ and any error threshold $\varepsilon \in (0, 1)$. Choose an integer $t \ge 1$ such that $q := 2^t > (n-1)/\varepsilon$ (taking the minimal such $t$ gives $q \le 2(n-1)/\varepsilon$ for $n \ge 2$, and $q = 2$ for $n = 2, \varepsilon > 1/2$; for constant $\varepsilon \in (0, 1/2)$ we have $q = O(n)$, and for $\varepsilon = N^{-c}$ we have $q = O(n^{2c+1})$). Let $\mathbb{F}_q = \mathbb{F}_{2^t}$ be the finite field of order $q$, which has characteristic $2$ and contains $\mathbb{F}_2 = \{0, 1\}$. We adopt the standard polynomial-evaluation convention $\alpha^0 := 1 \in \mathbb{F}_q$ for all $\alpha \in \mathbb{F}_q$ (including $\alpha = 0$).

#### Construction of $B_{\mathrm{coRP}}$ (Row-Major Ordering $\pi_{\mathrm{row}}$)

Order the variables in row-major order:
$$\pi_{\mathrm{row}} = (x_{1,1}, x_{1,2}, \dots, x_{1,n},\; x_{2,1}, \dots, x_{2,n},\; \dots,\; x_{n,1}, \dots, x_{n,n}).$$
The OBDD $B_{\mathrm{coRP}}$ is constructed as follows:

1. **Single top-level `RSP`:** Starting from the source, build a complete binary tree of depth $t$ consisting of $q - 1$ unbiased $(1/2, 1/2)$ random nodes. Identify its $q$ outgoing leaf pointers bijectively with the elements $\alpha \in \mathbb{F}_q$, so each $\alpha \in \mathbb{F}_q$ is selected with exact probability $1/q$.
2. **Deterministic sub-OBDD $G_\alpha$ for each $\alpha \in \mathbb{F}_q$:**
   Define the initial accumulator $a_0(\alpha) := \sum_{j=1}^n \alpha^{j-1} \in \mathbb{F}_q$. For each $(i, j) \in [n] \times [n]$, the nodes of $G_\alpha$ labeled by $x_{i,j}$ are indexed by triples $(a, r, h) \in \mathbb{F}_q \times \{0,1\} \times \{0,1\}$ (with $r = 0$ fixed whenever $j = 1$, $h = 0$ fixed whenever $i = 1$, and the single start state $(a_0(\alpha), 0, 0)$ at $(i, j) = (1, 1)$).
   From node $(\alpha; i, j; a, r, h)$, on reading $x_{i,j} = b \in \{0, 1\}$, set
   $$a' := a + b \cdot \alpha^{j-1} \in \mathbb{F}_q, \qquad r' := r \oplus b \in \{0, 1\},$$
   and direct the $b$-edge as follows:
   - if $j < n$, to $(\alpha; i, j+1; a', r', h)$;
   - if $j = n$ and $i < n$, to $(\alpha; i+1, 1; a', 0, h \vee r')$;
   - if $j = n$ and $i = n$, to the `1`-sink if $(h \vee r') = 1$ and $a' = 0$, and to the `0`-sink otherwise.

**Verification of $B_{\mathrm{coRP}}$:**
- *OBDD and `RSP` structure:* Every path traverses the depth-$t$ random tree once and then visits $x_{1,1}, x_{1,2}, \dots, x_{n,n}$ strictly in order $\pi_{\mathrm{row}}$. There is a single top-level `RSP` of $q - 1$ unbiased random nodes.
- *Size:* For each $\alpha \in \mathbb{F}_q$, $G_\alpha$ has $1$ node at $(1,1)$, at most $2q$ nodes at each $(1, j)$ ($2 \le j \le n$), at most $2q$ nodes at each $(i, 1)$ ($2 \le i \le n$), and at most $4q$ nodes at each $(i, j)$ ($2 \le i, j \le n$), totaling at most
  $$1 + 2q(n-1) + 2q(n-1) + 4q(n-1)^2 = 1 + 4q n(n-1)$$
  deterministic nodes per $\alpha$. Including the $q - 1$ random nodes and $2$ sinks,
  $$|B_{\mathrm{coRP}}| \;\le\; (q - 1) + q\bigl(1 + 4qn(n-1)\bigr) + 2 \;=\; 4q^2 n(n-1) + 2q + 1.$$
  For constant $\varepsilon \in (0, 1/2)$, $|B_{\mathrm{coRP}}| = O(n^4/\varepsilon^2) = O(N^2)$; for $\varepsilon = N^{-c}$, $|B_{\mathrm{coRP}}| = O(N^{2c+2}) = \mathrm{poly}(N)$.
- *Correctness and one-sided error:* Fix any $A \in \{0,1\}^{n \times n}$ and any $\alpha \in \mathbb{F}_q$. By induction along $\pi_{\mathrm{row}}$, upon leaving level $(n, n)$:
  - $h \vee r' = 1 \iff \exists\, i \in [n] : \bigoplus_{j=1}^n A_{i,j} = 1$;
  - since $\mathbb{F}_q$ has characteristic $2$, viewing $A_{i,j} \in \{0,1\} = \mathbb{F}_2 \subseteq \mathbb{F}_q$ gives
    $$a' = \sum_{j=1}^n \alpha^{j-1} + \sum_{i=1}^n \sum_{j=1}^n A_{i,j} \alpha^{j-1} = \sum_{j=1}^n \Bigl(1 + \sum_{i=1}^n A_{i,j}\Bigr) \alpha^{j-1} = P_A(\alpha),$$
    where $P_A(Z) := \sum_{j=1}^n c_j(A) Z^{j-1} \in \mathbb{F}_q[Z]$ with $c_j(A) := \bigl(1 + \sum_{i=1}^n A_{i,j}\bigr) \bmod 2 \in \mathbb{F}_2$.
  - If $f_n(A) = 1$, then $h \vee r' = 1$ and $c_j(A) = 0$ for every $j \in [n]$, so $P_A(Z) \equiv 0$ and $a' = P_A(\alpha) = 0$ for all $\alpha \in \mathbb{F}_q$. Thus $\Pr[B_{\mathrm{coRP}}(A) = 1] = 1$.
  - If $f_n(A) = 0$, either all rows of $A$ are even (so $h \vee r' = 0$ for all $\alpha$, giving $\Pr[B_{\mathrm{coRP}}(A) = 1] = 0$), or some column $j_0 \in [n]$ is even. In the latter case, $c_{j_0}(A) = 1 \ne 0$, so $P_A(Z) \in \mathbb{F}_q[Z]$ is a nonzero univariate polynomial of degree at most $n - 1$ over the field $\mathbb{F}_q$, and therefore has at most $n - 1$ roots in $\mathbb{F}_q$. Hence
    $$\Pr[B_{\mathrm{coRP}}(A) = 1] \;\le\; \Pr_{\alpha \in \mathbb{F}_q}[P_A(\alpha) = 0] \;\le\; \frac{n - 1}{q} \;<\; \varepsilon.$$

#### Construction of $B_{\mathrm{RP}}$ (Column-Major Ordering $\pi_{\mathrm{col}}$)

Order the variables in column-major order:
$$\pi_{\mathrm{col}} = (x_{1,1}, x_{2,1}, \dots, x_{n,1},\; x_{1,2}, \dots, x_{n,2},\; \dots,\; x_{1,n}, \dots, x_{n,n}).$$
Construct $B_{\mathrm{RP}}$ as follows:

1. **Single top-level `RSP`:** A depth-$t$ complete binary tree of $q - 1$ unbiased $(1/2, 1/2)$ random nodes choosing $\beta \in \mathbb{F}_q$ uniformly (exact probability $1/q$ each).
2. **Deterministic sub-OBDD $H_\beta$ for each $\beta \in \mathbb{F}_q$:**
   For each $(j, i) \in [n] \times [n]$, the nodes of $H_\beta$ labeled by $x_{i,j}$ are indexed by pairs $(a, c) \in \mathbb{F}_q \times \{0, 1\}$ (with $c = 0$ fixed whenever $i = 1$, and the single start state $(0, 0)$ at $(j, i) = (1, 1)$).
   From node $(\beta; j, i; a, c)$, on reading $x_{i,j} = b \in \{0, 1\}$, set
   $$a' := a + b \cdot \beta^{i-1} \in \mathbb{F}_q, \qquad c' := c \oplus b \in \{0, 1\},$$
   and direct the $b$-edge as follows:
   - if $i < n$, to $(\beta; j, i+1; a', c')$;
   - if $i = n$ and $c' = 0$, directly to the `0`-sink (column $j$ is even);
   - if $i = n$, $c' = 1$, and $j < n$, to $(\beta; j+1, 1; a', 0)$;
   - if $i = n$, $c' = 1$, and $j = n$, to the `1`-sink if $a' \ne 0$, and to the `0`-sink if $a' = 0$.

**Verification of $B_{\mathrm{RP}}$:**
- *OBDD and `RSP` structure:* Every path traverses the depth-$t$ random tree once and then tests variables strictly along $\pi_{\mathrm{col}}$ (possibly terminating early at the `0`-sink). There is a single top-level `RSP` of $q - 1$ unbiased random nodes.
- *Size:* Each $H_\beta$ has $1$ node at $(1,1)$, at most $q$ nodes at each $(j, 1)$ ($2 \le j \le n$), and at most $2q$ nodes at each $(j, i)$ ($1 \le j \le n$, $2 \le i \le n$), totaling at most $1 + q(n-1) + 2qn(n-1) = 1 + q(2n+1)(n-1)$ deterministic nodes per $\beta$. Including the $q - 1$ random nodes and $2$ sinks,
  $$|B_{\mathrm{RP}}| \;\le\; (q - 1) + q\bigl(1 + q(2n+1)(n-1)\bigr) + 2 \;=\; q^2(2n+1)(n-1) + 2q + 1.$$
- *Correctness and one-sided error:* Fix $A \in \{0,1\}^{n \times n}$ and $\beta \in \mathbb{F}_q$. Any path avoiding early termination verifies that every column $j \in [n]$ is odd, and upon leaving level $(n, n)$ holds (by characteristic $2$)
  $$a' = \sum_{j=1}^n \sum_{i=1}^n A_{i,j} \beta^{i-1} = \sum_{i=1}^n \Bigl(\sum_{j=1}^n A_{i,j}\Bigr) \beta^{i-1} = Q_A(\beta),$$
  where $Q_A(Z) := \sum_{i=1}^n r_i(A) Z^{i-1} \in \mathbb{F}_q[Z]$ with $r_i(A) := \bigl(\sum_{j=1}^n A_{i,j}\bigr) \bmod 2 \in \mathbb{F}_2$.
  - If $f_n(A) = 0$, either some column is even (short-circuiting to `0` for all $\beta$) or all columns are odd and all rows are even (so $Q_A(Z) \equiv 0$ and $a' = 0$ for all $\beta$). Thus $\Pr[B_{\mathrm{RP}}(A) = 1] = 0$.
  - If $f_n(A) = 1$, all columns are odd and some row $i_0$ is odd, so $Q_A(Z) \in \mathbb{F}_q[Z]$ is nonzero of degree at most $n - 1$ and has at most $n - 1$ roots in $\mathbb{F}_q$. Thus
    $$\Pr[B_{\mathrm{RP}}(A) = 1] \;=\; \Pr_{\beta \in \mathbb{F}_q}[Q_A(\beta) \ne 0] \;\ge\; 1 - \frac{n - 1}{q} \;>\; 1 - \varepsilon.$$

This proves Theorem 1(a): $f_n \in \mathrm{RP\text{-}OBDD} \cap \mathrm{coRP\text{-}OBDD} = \mathrm{ZPP\text{-}OBDD} \subseteq \mathrm{ZPP\text{-}BP1}$. $\square$

---

### 2.2. Proof of Theorem 1(b): Exponential Lower Bound Against Every `LasVegas-BP1`

Fix any even $n \ge 2$, and set $k := n^2/2 \in \mathbb{Z}_{\ge 2}$. Define the hard input subsets:
$$\mathcal{E} \;:=\; \Bigl\{A \in \{0,1\}^{n \times n} : \forall\, j \in [n],\; \bigoplus_{i=1}^n A_{i,j} = 1\Bigr\},$$
$$Z_0 \;:=\; \Bigl\{A \in \mathcal{E} : \forall\, i \in [n],\; \bigoplus_{j=1}^n A_{i,j} = 0\Bigr\} \;\subseteq\; f_n^{-1}(0).$$
Then $\mathcal{E} = f_n^{-1}(1) \sqcup Z_0$. Let us verify the exact cardinalities:
- $|\mathcal{E}| = 2^{n(n-1)} = 2^{n^2 - n}$, since each of the $n$ columns independently has $2^{n-1}$ odd assignments.
- $|Z_0| = 2^{(n-1)^2}$: the upper-left $(n-1) \times (n-1)$ submatrix can be chosen arbitrarily in $2^{(n-1)^2}$ ways; then $A_{i,n}$ ($1 \le i \le n-1$) is uniquely determined by row $i$ being even, and $A_{n,j}$ ($1 \le j \le n-1$) is uniquely determined by column $j$ being odd; finally, row $n$ being even requires
  $$A_{n,n} = \bigoplus_{j=1}^{n-1} A_{n,j} = \bigoplus_{j=1}^{n-1} \Bigl(1 \oplus \bigoplus_{i=1}^{n-1} A_{i,j}\Bigr) = (n - 1) \oplus \bigoplus_{i,j=1}^{n-1} A_{i,j} \pmod 2,$$
  while column $n$ being odd requires
  $$A_{n,n} = 1 \oplus \bigoplus_{i=1}^{n-1} A_{i,n} = 1 \oplus \bigoplus_{i,j=1}^{n-1} A_{i,j} \pmod 2.$$
  Since $n$ is even, $n - 1 \equiv 1 \pmod 2$, so both conditions agree identically. (In particular, $Z_0 \ne \emptyset$, as also directly witnessed by the matrix $x_0$ with row $1$ all-$1$ and rows $2, \dots, n$ all-$0$.)
- Consequently, $|f_n^{-1}(1)| = |\mathcal{E}| - |Z_0| = 2^{n^2 - n}\bigl(1 - 2^{-(n-1)}\bigr)$.

Let $\mu_{\mathcal{E}}$, $\mu_1$, and $\mu_0$ denote the uniform probability distributions on $\mathcal{E}$, $f_n^{-1}(1)$, and $Z_0$, respectively. Note that for every event $E \subseteq \{0,1\}^{n \times n}$,
$$\mu_{\mathcal{E}}(E) \;=\; \bigl(1 - 2^{-(n-1)}\bigr)\,\mu_1(E) + 2^{-(n-1)}\,\mu_0(E). \tag{1}$$

#### Lemma 1 (Reduction to a Single Deterministic Partial `BP1`)

*Let $B$ be a Las Vegas `BP1` computing $f_n$ with zero error and abstention probability $\Pr[B(A) = ?] \le \delta$ for all $A \in \{0,1\}^{n \times n}$, where $\delta \in [0, 1/2)$. Then there exists a deterministic syntactic read-once branching program $D$ with sinks in $\{0, 1, ?\}$ and $S \le S_{\mathrm{det}}(B)$ non-sink nodes such that $D$ never errs on $f_n$ (i.e. $D(A) \in \{f_n(A), ?\}$ for all $A$) and*
$$\mu_1\bigl(D^{-1}(1)\bigr) + \mu_0\bigl(D^{-1}(0)\bigr) \;\ge\; 2(1 - \delta) \;=\; 1 + (1 - 2\delta).$$

*Proof.* Because $B$ is a finite DAG, on any input $A$ every random node $u \in V_{\mathrm{rand}}(B)$ is visited at most once. Therefore, sampling one outgoing edge independently for every $u \in V_{\mathrm{rand}}(B)$ according to $u$'s transition distribution produces the exact same output distribution on every input $A$ as sampling on the fly. For each choice $\omega$ of outgoing edges from $V_{\mathrm{rand}}(B)$ (having nonzero probability), bypass every random node $u \in V_{\mathrm{rand}}(B)$ by redirecting all edges entering $u$ to the unique first non-random node reachable from $u$ via the chosen edges (and updating the source similarly if $s \in V_{\mathrm{rand}}(B)$). Since $B$ is a DAG, this is well-defined and yields a deterministic branching program $D_\omega$ whose non-sink nodes form a subset of $V_{\mathrm{det}}(B)$ (so $S_{\mathrm{det}}(D_\omega) \le S_{\mathrm{det}}(B)$). Every directed path in $D_\omega$ expands to a directed path in $B$ visiting the exact same sequence of deterministic nodes, so $D_\omega$ is syntactically read-once (`BP1`). Since $B$ never errs, every $D_\omega$ in the support satisfies $D_\omega(A) \in \{f_n(A), ?\}$ for all $A$.

For every $A \in f_n^{-1}(1)$, $\Pr_\omega[D_\omega(A) = 1] \ge 1 - \delta$, so $\mathbb{E}_\omega[\mu_1(D_\omega^{-1}(1))] \ge 1 - \delta$. Likewise, for every $A \in Z_0 \subseteq f_n^{-1}(0)$, $\Pr_\omega[D_\omega(A) = 0] \ge 1 - \delta$, so $\mathbb{E}_\omega[\mu_0(D_\omega^{-1}(0))] \ge 1 - \delta$. By linearity of expectation,
$$\mathbb{E}_\omega\bigl[\mu_1(D_\omega^{-1}(1)) + \mu_0(D_\omega^{-1}(0))\bigr] \;\ge\; 2(1 - \delta) = 1 + (1 - 2\delta).$$
Hence at least one $D = D_{\omega^*}$ in the support achieves the claimed bound. $\square$

---

#### Lemma 2 (Balanced Cut, Unique Partition, and Antichain Disjointness)

*Fix $D$ as in Lemma 1 (with $S$ non-sink nodes) and $k = n^2/2$. For each $A \in \{0,1\}^{n \times n}$, let $p_D(A)$ be the computation path of $A$ in $D$. Then:*
1. *For every $A \in D^{-1}(1)$, $p_D(A)$ tests all $n^2$ variables of $X$. Let $v_k(A)$ be the unique non-sink node reached on $p_D(A)$ immediately after testing the $k$-th variable, and set $V_{\mathrm{cut}} := \{v_k(A) : A \in D^{-1}(1)\}$ (so $|V_{\mathrm{cut}}| \le S$).*
2. *For every $v \in V_{\mathrm{cut}}$, there is a uniquely determined balanced partition $(U(v), W(v))$ of $X$ with $|U(v)| = |W(v)| = k$ such that every directed path in $D$ from the source to $v$ tests strictly before $v$ only variables in $U(v)$, and every directed path in $D$ from $v$ to any sink tests only variables in $W(v)$. Consequently, defining $E_v := \{A \in \{0,1\}^{n \times n} : p_D(A) \text{ visits } v\}$, there exist subsets $P(v) \subseteq \{0,1\}^{U(v)}$ and $Q_1(v), Q_0(v) \subseteq \{0,1\}^{W(v)}$ such that*
   $$E_v = P(v) \times \{0,1\}^{W(v)}, \qquad R_1(v) := E_v \cap D^{-1}(1) = P(v) \times Q_1(v), \qquad R_0(v) := E_v \cap D^{-1}(0) = P(v) \times Q_0(v).$$
3. *$V_{\mathrm{cut}}$ is an antichain in the DAG $D$ (no directed path connects any two distinct nodes in $V_{\mathrm{cut}}$). Therefore, the events $\{E_v : v \in V_{\mathrm{cut}}\}$ are pairwise disjoint subsets of $\{0,1\}^{n \times n}$.*

*Proof.*
1. If $A \in D^{-1}(1)$, then $f_n(A) = 1$, so all columns of $A$ are odd. Flipping any single entry $x_{i,j}$ changes column $j$ from odd to even, yielding $f_n(A \oplus e_{i,j}) = 0$. If $p_D(A)$ failed to test $x_{i,j}$, then $D(A \oplus e_{i,j}) = D(A) = 1$, contradicting that $D$ never errs. Hence $p_D(A)$ tests all $n^2$ variables, and since $k = n^2/2 < n^2$, $v_k(A)$ is a well-defined non-sink node of $D$.
2. Fix $v \in V_{\mathrm{cut}}$ and choose any witness $A^* \in D^{-1}(1)$ with $v_k(A^*) = v$. Let $U(v)$ be the set of $k$ variables tested along $p_D(A^*)$ strictly before $v$, and let $W(v) := X \setminus U(v)$ be the set of $n^2 - k = k$ variables tested along $p_D(A^*)$ at or after $v$.
   - Take any directed path $\gamma$ in $D$ from the source to $v$. Concatenating $\gamma$ with the suffix of $p_D(A^*)$ from $v$ to its `1`-sink yields a directed path in $D$. By the syntactic read-once property of $D$, $\gamma$ cannot test strictly before $v$ any variable in $W(v)$, so all variables tested on $\gamma$ strictly before $v$ lie in $U(v)$.
   - Symmetrically, take any directed path $\sigma$ in $D$ from $v$ to any sink. Concatenating the prefix of $p_D(A^*)$ from the source to $v$ (which tests all of $U(v)$) with $\sigma$ yields a directed path in $D$, so $\sigma$ cannot test any variable in $U(v)$; all variables tested on $\sigma$ lie in $W(v)$.
   Because every input $A = (a, b) \in \{0,1\}^{U(v)} \times \{0,1\}^{W(v)}$ reaches $v$ depending solely on $a = A|_{U(v)}$, and once at $v$ reaches a sink depending solely on $b = A|_{W(v)}$, the product representations of $E_v$, $R_1(v)$, and $R_0(v)$ follow immediately (and $(U(v), W(v))$ is independent of the choice of $A^*$).
3. Suppose for contradiction that there exist distinct $v_1, v_2 \in V_{\mathrm{cut}}$ and a directed path $\tau$ in $D$ from $v_1$ to $v_2$. Since $v_1 \ne v_2$ and $v_1$ is a non-sink node, the first node of $\tau$ is $v_1$, so $\tau$ contains at least $1$ variable test. Choose witnesses $A_1, A_2 \in D^{-1}(1)$ with $v_k(A_1) = v_1$ and $v_k(A_2) = v_2$. Concatenating the prefix of $p_D(A_1)$ from the source to $v_1$ ($k$ variable tests), the path $\tau$ (at least $1$ variable test), and the suffix of $p_D(A_2)$ from $v_2$ to its `1`-sink ($k$ variable tests) gives a directed path in $D$ testing at least $k + 1 + k = n^2 + 1$ variables. By the pigeonhole principle, some variable in $X$ is tested at least twice on this directed path, contradicting that $D$ is syntactically read-once. Thus no computation path $p_D(A)$ can visit two distinct nodes of $V_{\mathrm{cut}}$, so $\{E_v : v \in V_{\mathrm{cut}}\}$ are pairwise disjoint. $\square$

---

#### Lemma 3 (Column-Mixing Dichotomy and Exact Marginal Indistinguishability)

*Let $n \ge 2$ be even, and let $(U, W)$ be any balanced partition of $[n] \times [n]$ with $|U| = |W| = n^2/2$. Let $m(U)$ be the number of **mixed columns** (columns $j \in [n]$ intersecting both $U$ and $W$), and let $p_U(U)$ (resp. $p_W(U)$) be the number of columns contained entirely in $U$ (resp. entirely in $W$).*
1. *(Heavy column mixing: $m(U) \ge n/2 + 1$.) Every $1$-monochromatic rectangle $R = P \times Q \subseteq f_n^{-1}(1)$ with respect to $(U, W)$ satisfies*
   $$|R| \;\le\; 2^{n^2 - n - m(U)} \;\le\; 2^{n^2 - 3n/2 - 1}, \qquad \text{and hence} \qquad \mu_1(R) \;\le\; 2^{-n/2}.$$
2. *(Light column mixing: $m(U) \le n/2$.)*
   - *(i) $U$ contains at least one complete column: $p_U(U) \ge 1$.*
   - *(ii) Every event $E = P \times \{0,1\}^W$ depending only on $U$ satisfies exact marginal equality:*
     $$\mu_1(E) \;=\; \mu_0(E) \;=\; \mu_{\mathcal{E}}(E).$$

*Proof.*
1. Suppose $R = P \times Q \subseteq f_n^{-1}(1)$ is nonempty. For every $(a, b) \in P \times Q$, all $n$ columns of $(a, b)$ have odd parity:
   - Each pure-$U$ column $j$ satisfies $\bigoplus_{i=1}^n a_{i,j} = 1$, allowing at most $2^{n-1}$ choices in column $j$.
   - Each pure-$W$ column $j$ satisfies $\bigoplus_{i=1}^n b_{i,j} = 1$, allowing at most $2^{n-1}$ choices in column $j$.
   - For each mixed column $j$, fixing any $(a_*, b_*) \in P \times Q$, every $(a, b) \in P \times Q$ satisfies
     $$\bigoplus_{(i,j) \in U} a_{i,j} = 1 \oplus \bigoplus_{(i,j) \in W} b_{*,i,j} \qquad \text{and} \qquad \bigoplus_{(i,j) \in W} b_{i,j} = 1 \oplus \bigoplus_{(i,j) \in U} a_{*,i,j}.$$
     Because both $\mathrm{col}_j \cap U$ and $\mathrm{col}_j \cap W$ are nonempty and disjoint, fixing both partial parities leaves at most $2^{|\mathrm{col}_j \cap U| - 1} \cdot 2^{|\mathrm{col}_j \cap W| - 1} = 2^{n - 2}$ valid assignments to column $j$.
   Multiplying over the $n$ disjoint columns yields
   $$|R| \;\le\; \bigl(2^{n-1}\bigr)^{n - m(U)} \cdot \bigl(2^{n-2}\bigr)^{m(U)} \;=\; 2^{n^2 - n - m(U)} \;\le\; 2^{n^2 - n - (n/2 + 1)}.$$
   Since $n \ge 2$ gives $1 - 2^{-(n-1)} \ge 1/2$, we obtain
   $$\mu_1(R) \;=\; \frac{|R|}{2^{n^2 - n}\bigl(1 - 2^{-(n-1)}\bigr)} \;\le\; \frac{2^{-(n/2 + 1)}}{1/2} \;=\; 2^{-n/2}.$$

2. Now assume $m(U) \le n/2$.
   - *Proof of (i):* Each pure-$U$ column contains $n$ elements of $U$, each mixed column contains at most $n - 1$ elements of $U$, and each pure-$W$ column contains $0$ elements of $U$. Thus
     $$\frac{n^2}{2} = |U| \;\le\; p_U(U) \cdot n + m(U) \cdot (n - 1).$$
     If $p_U(U) = 0$, then $n^2/2 \le m(U)(n - 1) \le \frac{n}{2}(n - 1) = \frac{n^2}{2} - \frac{n}{2}$, impossible since $n \ge 2$. Therefore $p_U(U) \ge 1$.
   - *Proof of (ii):* Work over $\mathbb{F}_2^X$ with the standard non-degenerate bilinear pairing $\langle u, v \rangle = \sum_{e \in X} u_e v_e \pmod 2$. Let $\mathbf{c}_j \in \mathbb{F}_2^X$ be the indicator vector of column $j$ and $\mathbf{r}_i \in \mathbb{F}_2^X$ be the indicator vector of row $i$. Set
     $$K_{\mathcal{E}} := \operatorname{span}_{\mathbb{F}_2}\{\mathbf{c}_1, \dots, \mathbf{c}_n\}, \qquad K_{Z_0} := \operatorname{span}_{\mathbb{F}_2}\{\mathbf{c}_1, \dots, \mathbf{c}_n, \mathbf{r}_1, \dots, \mathbf{r}_n\}.$$
     Since $x_0 \in Z_0 \subseteq \mathcal{E}$, we have affine subspace representations $\mathcal{E} = x_0 + V_{\mathcal{E}}$ and $Z_0 = x_0 + V_{Z_0}$, where $V_{\mathcal{E}} = K_{\mathcal{E}}^\perp$ and $V_{Z_0} = K_{Z_0}^\perp$.

     Let $\pi_U : \mathbb{F}_2^X \to \mathbb{F}_2^U$ be the coordinate projection onto $U$. For any subspace $V = K^\perp \subseteq \mathbb{F}_2^X$, the pushforward of the uniform distribution on $x_0 + V$ under $\pi_U$ is uniform on $\pi_U(x_0) + \pi_U(V)$ (every image point has fiber size $|\ker(\pi_U) \cap V|$). Moreover, the orthogonal complement of $\pi_U(V)$ in $\mathbb{F}_2^U$ is
     $$\bigl(\pi_U(V)\bigr)^\perp = \{u \in \mathbb{F}_2^U : \tilde{u} \in V^\perp = K\} = \{\pi_U(v) : v \in K,\; \operatorname{supp}(v) \subseteq U\},$$
     where $\tilde{u} \in \mathbb{F}_2^X$ denotes $u$ extended by $0$ on $W$ (using $(K^\perp)^\perp = K$ in finite-dimensional spaces over $\mathbb{F}_2$).

     We claim that every $v \in K_{Z_0}$ with $\operatorname{supp}(v) \subseteq U$ already belongs to $K_{\mathcal{E}}$. Suppose for contradiction that $v \in K_{Z_0} \setminus K_{\mathcal{E}}$ satisfies $\operatorname{supp}(v) \subseteq U$, and write $v = \sum_{i \in R} \mathbf{r}_i + \sum_{j \in C} \mathbf{c}_j$ for some $R, C \subseteq [n]$.
     - If $R = \emptyset$, then $v = \sum_{j \in C} \mathbf{c}_j \in K_{\mathcal{E}}$, contradiction.
     - If $R = [n]$, then $\sum_{i=1}^n \mathbf{r}_i = \mathbf{1}_X = \sum_{j=1}^n \mathbf{c}_j$, so $v = \sum_{j \in [n] \setminus C} \mathbf{c}_j \in K_{\mathcal{E}}$, contradiction.
     Hence $\emptyset \ne R \ne [n]$. Pick $i_1 \in R$ and $i_2 \in [n] \setminus R$. For every column $j \in [n]$:
     - if $j \in C$, then $v_{i_2, j} = 0 + 1 = 1$, so $(i_2, j) \in \operatorname{supp}(v) \subseteq U$;
     - if $j \notin C$, then $v_{i_1, j} = 1 + 0 = 1$, so $(i_1, j) \in \operatorname{supp}(v) \subseteq U$.
     Thus *every* column $j \in [n]$ intersects $U$, which implies $p_W(U) = 0$ and hence $p_U(U) = n - m(U)$. Counting entries of $U$ column by column gives
     $$\frac{n^2}{2} = |U| \;\ge\; p_U(U) \cdot n + m(U) \cdot 1 \;=\; (n - m(U)) n + m(U) \;=\; n^2 - m(U)(n - 1).$$
     Rearranging yields
     $$m(U) \;\ge\; \frac{n^2/2}{n - 1} \;=\; \frac{n}{2} + \frac{n/2}{n - 1} \;>\; \frac{n}{2}.$$
     Since $m(U)$ and $n/2$ are integers, $m(U) \ge n/2 + 1$, contradicting $m(U) \le n/2$.

     Therefore $\{v \in K_{Z_0} : \operatorname{supp}(v) \subseteq U\} = \{v \in K_{\mathcal{E}} : \operatorname{supp}(v) \subseteq U\}$, which gives $(\pi_U(V_{Z_0}))^\perp = (\pi_U(V_{\mathcal{E}}))^\perp$, hence $\pi_U(V_{Z_0}) = \pi_U(V_{\mathcal{E}})$, and therefore the pushforward distributions $\pi_U(\mu_0)$ and $\pi_U(\mu_{\mathcal{E}})$ are **identical**. In particular, $\mu_0(E) = \mu_{\mathcal{E}}(E)$ for every event $E = P \times \{0,1\}^W$ depending only on $U$. Substituting $\mu_{\mathcal{E}}(E) = \mu_0(E)$ into (1) gives
     $$\bigl(1 - 2^{-(n-1)}\bigr)\,\mu_0(E) \;=\; \bigl(1 - 2^{-(n-1)}\bigr)\,\mu_1(E),$$
     and dividing by $1 - 2^{-(n-1)} > 0$ yields $\mu_1(E) = \mu_0(E) = \mu_{\mathcal{E}}(E)$. $\square$

---

#### Lemma 4 (Bound on Light-Mixing Nodes Visited by $Z_0 \cap D^{-1}(0)$)

*Let $v \in V_{\mathrm{cut}}$ satisfy $m(U(v)) \le n/2$ and $E_v \cap D^{-1}(0) \cap Z_0 \ne \emptyset$. Then*
$$\mu_1(R_1(v)) \;\le\; \mu_1(E_v) \;=\; \mu_{\mathcal{E}}(E_v) \;\le\; 2^{-(n - 1)} \;\le\; 2^{-n/2}.$$

*Proof.* Write $(U, W) := (U(v), W(v))$ and $E_v = P(v) \times \{0,1\}^W$. By definition of $V_{\mathrm{cut}}$, there exists $(a^*, b^*) \in R_1(v) = P(v) \times Q_1(v) \subseteq D^{-1}(1) \subseteq f_n^{-1}(1)$. By hypothesis, there also exists $(a_0, b_0) \in E_v \cap D^{-1}(0) \cap Z_0 = (P(v) \times Q_0(v)) \cap Z_0$.

Take any $a \in P(v)$.
1. Since $(a, b^*) \in P(v) \times Q_1(v) \subseteq f_n^{-1}(1)$ and $(a_0, b^*) \in P(v) \times Q_1(v) \subseteq f_n^{-1}(1)$, all $n$ columns of both $(a, b^*)$ and $(a_0, b^*)$ are odd. In particular:
   - for every pure-$U$ column $j$, $\bigoplus_{i=1}^n a_{i,j} = 1$;
   - for every mixed column $j$, $\bigoplus_{(i,j) \in U} a_{i,j} = 1 \oplus \bigoplus_{(i,j) \in W} b^*_{i,j} = \bigoplus_{(i,j) \in U} (a_0)_{i,j}$.
2. Now inspect the matrix $(a, b_0) \in P(v) \times Q_0(v) = R_0(v) \subseteq D^{-1}(0) \subseteq f_n^{-1}(0)$:
   - every pure-$U$ column $j$ has parity $\bigoplus_{i=1}^n a_{i,j} = 1$;
   - every pure-$W$ column $j$ has parity $\bigoplus_{i=1}^n (b_0)_{i,j} = 1$ (since $(a_0, b_0) \in Z_0 \subseteq \mathcal{E}$);
   - every mixed column $j$ has parity
     $$\Bigl(\bigoplus_{(i,j) \in U} a_{i,j}\Bigr) \oplus \Bigl(\bigoplus_{(i,j) \in W} (b_0)_{i,j}\Bigr) = \Bigl(\bigoplus_{(i,j) \in U} (a_0)_{i,j}\Bigr) \oplus \Bigl(\bigoplus_{(i,j) \in W} (b_0)_{i,j}\Bigr) = 1$$
     (again since $(a_0, b_0) \in Z_0 \subseteq \mathcal{E}$).
   Hence *all $n$ columns of $(a, b_0)$ are odd*. Because $f_n(a, b_0) = 0$, *all $n$ rows of $(a, b_0)$ must be even*. Therefore, for every $a \in P(v)$ and every row $i \in [n]$,
   $$\bigoplus_{(i,j) \in U} a_{i,j} \;=\; \bigoplus_{(i,j) \in W} (b_0)_{i,j} \;=:\; \alpha_i \in \{0, 1\}. \tag{2}$$

By Lemma 3(2)(i), $U$ contains at least one complete column $j^* \in [n]$. Let us count $|E_v \cap \mathcal{E}|$:
- Any matrix $A \in E_v \cap \mathcal{E}$ has $n - 1$ columns $j \ne j^*$ that are each odd, giving at most $(2^{n-1})^{n-1} = 2^{(n-1)^2}$ choices for all entries of $A$ outside column $j^*$.
- Once all entries outside column $j^*$ are fixed, since column $j^*$ lies entirely inside $U$, equation (2) uniquely forces every single entry of column $j^*$:
  $$A_{i, j^*} \;=\; \alpha_i \oplus \bigoplus_{\substack{j \ne j^* \\ (i,j) \in U}} A_{i,j} \qquad (i = 1, \dots, n).$$
Thus $|E_v \cap \mathcal{E}| \le 2^{(n-1)^2}$, so
$$\mu_{\mathcal{E}}(E_v) \;=\; \frac{|E_v \cap \mathcal{E}|}{|\mathcal{E}|} \;\le\; \frac{2^{(n-1)^2}}{2^{n^2 - n}} \;=\; 2^{-(n - 1)}.$$
By Lemma 3(2)(ii), $\mu_1(E_v) = \mu_{\mathcal{E}}(E_v)$, and since $n \ge 2$ implies $n - 1 \ge n/2$, we conclude $\mu_1(R_1(v)) \le \mu_1(E_v) \le 2^{-(n-1)} \le 2^{-n/2}$. $\square$

---

#### Completing the Proof of Theorem 1(b)

Partition $V_{\mathrm{cut}}$ (of size $|V_{\mathrm{cut}}| \le S \le S_{\mathrm{det}}(B)$) into three disjoint subsets:
- $V_{\mathrm{heavy}} := \{v \in V_{\mathrm{cut}} : m(U(v)) \ge n/2 + 1\}$,
- $V_{\mathrm{light,mixed}} := \{v \in V_{\mathrm{cut}} : m(U(v)) \le n/2 \text{ and } E_v \cap D^{-1}(0) \cap Z_0 \ne \emptyset\}$,
- $V_{\mathrm{light,pure}} := \{v \in V_{\mathrm{cut}} : m(U(v)) \le n/2 \text{ and } E_v \cap D^{-1}(0) \cap Z_0 = \emptyset\}$.

By Lemma 2(1) and Lemma 2(3), $D^{-1}(1) = \bigsqcup_{v \in V_{\mathrm{cut}}} R_1(v)$. Applying Lemma 3(1) on $V_{\mathrm{heavy}}$, Lemma 4 on $V_{\mathrm{light,mixed}}$, and Lemma 3(2)(ii) on $V_{\mathrm{light,pure}}$ yields:
$$\begin{aligned}
\mu_1\bigl(D^{-1}(1)\bigr)
&= \sum_{v \in V_{\mathrm{heavy}}} \mu_1\bigl(R_1(v)\bigr)
 + \sum_{v \in V_{\mathrm{light,mixed}}} \mu_1\bigl(R_1(v)\bigr)
 + \sum_{v \in V_{\mathrm{light,pure}}} \mu_1\bigl(R_1(v)\bigr) \\
&\le |V_{\mathrm{heavy}}| \cdot 2^{-n/2}
 + |V_{\mathrm{light,mixed}}| \cdot 2^{-n/2}
 + \sum_{v \in V_{\mathrm{light,pure}}} \mu_1(E_v) \\
&\le S \cdot 2^{-n/2} + \sum_{v \in V_{\mathrm{light,pure}}} \mu_0(E_v) \\
&= S \cdot 2^{-n/2} + \mu_0\Bigl(\bigsqcup_{v \in V_{\mathrm{light,pure}}} E_v\Bigr),
\end{aligned}$$
where the last equality uses the pairwise disjointness of $\{E_v : v \in V_{\mathrm{cut}}\}$ from Lemma 2(3).

By definition of $V_{\mathrm{light,pure}}$, the set $\bigsqcup_{v \in V_{\mathrm{light,pure}}} E_v$ is disjoint from $D^{-1}(0) \cap Z_0$. Since $\mu_0$ is supported on $Z_0$,
$$\mu_0\Bigl(\bigsqcup_{v \in V_{\mathrm{light,pure}}} E_v\Bigr) + \mu_0\bigl(D^{-1}(0)\bigr) \;\le\; 1.$$
Combining this with Lemma 1 gives
$$1 + (1 - 2\delta) \;\le\; \mu_1\bigl(D^{-1}(1)\bigr) + \mu_0\bigl(D^{-1}(0)\bigr) \;\le\; S \cdot 2^{-n/2} + 1.$$
Subtracting $1$ from both sides yields
$$S_{\mathrm{det}}(B) \;\ge\; S \;\ge\; (1 - 2\delta) \cdot 2^{n/2} \;=\; (1 - 2\delta) \cdot 2^{\sqrt{N}/2}.$$

For every constant $\delta < 1/2$ (and indeed even for $\delta = \frac{1}{2} - 2^{-o(\sqrt{N})}$), this is $2^{\Omega(\sqrt{N})}$, superpolynomial in $N = n^2$. Since every Las Vegas OBDD is a Las Vegas `BP1` (and $\mathrm{P\text{-}OBDD} = \mathrm{LasVegas\text{-}OBDD}$ by `TR99-009` Theorem 1), we conclude $f_n \notin \mathrm{LasVegas\text{-}BP1}$, proving:
$$\mathrm{P\text{-}OBDD} = \mathrm{LasVegas\text{-}OBDD} \;\subsetneq\; \mathrm{ZPP\text{-}OBDD}, \qquad \mathrm{LasVegas\text{-}BP1} \;\subsetneq\; \mathrm{ZPP\text{-}BP1}, \qquad \mathrm{ZPP\text{-}OBDD} \not\subseteq \mathrm{LasVegas\text{-}BP1}. \quad \square$$

---

## 3. Proof of Theorem 2 (Tightness of `BP2` and Sharpness at $\delta = 1/2$)

### 3.1. Proof of Theorem 2(a): $\mathrm{ZPP\text{-}BP1} \subseteq \mathrm{LasVegas\text{-}BP2}$

Let $h : \{0,1\}^N \to \{0,1\}$ be computed by an $\mathrm{RP\text{-}BP1}$ $B_1$ (error $\le \varepsilon_1 < 1/2$) and a $\mathrm{coRP\text{-}BP1}$ $B_2$ (error $\le \varepsilon_2 < 1/2$). Construct a randomized branching program $B$ by taking disjoint copies of $B_1$ and $B_2$, identifying every `0`-sink of $B_1$ with the source of $B_2$ (equivalently, redirecting every edge entering a `0`-sink of $B_1$ — and the source of $B_1$ itself if it is a `0`-sink — to the source of $B_2$, then deleting the `0`-sinks of $B_1$), and relabeling every `1`-sink of $B_2$ as `?`. The source of $B$ is the resulting image of the source of $B_1$.

- *Size:* $|B| \le |B_1| + |B_2|$ (and $|B| \le |B_1| + |B_2| - 1$ whenever $B_1$ contains at least one `0`-sink; if $B_1$ has no `0`-sink then $h \equiv 1$ and $B_1$ alone already computes $h$ with zero error and abstention $0$).
- *Syntactic read-twice (`BP2`):* Every directed path in $B$ is either a path inside $B_1$ (testing each variable at most once) or a path in $B_1$ followed by a path in $B_2$ (testing each variable at most once in $B_1$ and at most once in $B_2$, hence at most twice in $B$).
- *Zero error:* Reaching a `1`-sink of $B$ means $B_1$ accepted, which occurs with positive probability only when $h(a) = 1$. Reaching a `0`-sink of $B$ means $B_2$ rejected, which occurs with positive probability only when $h(a) = 0$.
- *Abstention probability:* Because $B_1$ and $B_2$ use disjoint random nodes:
  - If $h(a) = 1$: $B_2$ reaches its (relabeled `?`) `1`-sink with probability $1$, so $\Pr[B(a) = ?] = \Pr[B_1(a) = 0] \le \varepsilon_1 < 1/2$.
  - If $h(a) = 0$: $B_1$ reaches its `0`-sink (entering $B_2$) with probability $1$, so $\Pr[B(a) = ?] = \Pr[B_2(a) = 1] \le \varepsilon_2 < 1/2$.

Thus $B$ is a polynomial-size Las Vegas `BP2` for $h$ with abstention bound $\max(\varepsilon_1, \varepsilon_2) < 1/2$, proving $\mathrm{ZPP\text{-}BP1} \subseteq \mathrm{LasVegas\text{-}BP2}$ (tightening `TR99-009` Theorem 2 from `BP3` to `BP2`). $\square$

### 3.2. Proof of Theorem 2(b): Sharpness of the $\delta = 1/2$ Threshold on `BP1`

Fix even $n \ge 2$ and $q = 2^t$. Construct two disjoint read-once branching programs with sinks in $\{0, 1, ?\}$:
1. $B'_{\mathrm{RP}}$ (column-major): Identical to $B_{\mathrm{RP}}$ from Section 2.1, except that at the final level $(j = n, i = n)$ when $c' = 1$ and $a' = 0$, the edge goes to a `?`-sink instead of the `0`-sink (while an even column at any $i = n, c' = 0$ still goes directly to the `0`-sink!). Size $|B'_{\mathrm{RP}}| \le q^2(2n+1)(n-1) + 2q + 2$.
   - On $A \in f_n^{-1}(1)$: outputs `1` w.p. $\ge 1 - \frac{n-1}{q}$ and `?` w.p. $\le \frac{n-1}{q}$.
   - On $A \in Z_0$: outputs `?` w.p. $1$.
   - On $A \in f_n^{-1}(0) \setminus Z_0$ (some column is even): outputs `0` w.p. $1$.
2. $D_{\mathrm{row}}$ (deterministic, row-major): Reads row $1, \dots, n$ in order, tracking only the current row's running parity ($1$ bit; $1$ node at $j = 1$ and $2$ nodes at $j = 2, \dots, n$ per row). If any row finishes with odd parity, jump immediately to a `?`-sink; if all $n$ rows finish even, jump to the `0`-sink. Size $|D_{\mathrm{row}}| = n(2n - 1) + 2 = 2n^2 - n + 2$.
   - On $A \in Z_0$ (all rows even): outputs `0` w.p. $1$.
   - On $A \in f_n^{-1}(1)$ (some row odd): outputs `?` w.p. $1$.
   - On $A \in f_n^{-1}(0) \setminus Z_0$: outputs `0` or `?` (never `1`).

Let $B_{\mathrm{LV}}$ have a single unbiased $(1/2, 1/2)$ random root branching to $B'_{\mathrm{RP}}$ and $D_{\mathrm{row}}$. Then $B_{\mathrm{LV}}$ is a syntactic `BP1` of size at most $q^2(2n+1)(n-1) + 2q + 2n^2 - n + 5$ (polynomial for $q = \mathrm{poly}(n)$), has zero error on every input, and satisfies:
- if $A \in f_n^{-1}(1)$: $\Pr[B_{\mathrm{LV}}(A) = ?] \le \frac{1}{2} \cdot \frac{n-1}{q} + \frac{1}{2} \cdot 1 = \frac{1}{2} + \frac{n-1}{2q}$;
- if $A \in Z_0$: $\Pr[B_{\mathrm{LV}}(A) = ?] = \frac{1}{2} \cdot 1 + \frac{1}{2} \cdot 0 = \frac{1}{2}$;
- if $A \in f_n^{-1}(0) \setminus Z_0$: $\Pr[B_{\mathrm{LV}}(A) = ?] \le \frac{1}{2} \cdot 0 + \frac{1}{2} \cdot 1 = \frac{1}{2}$.

Choosing $q = 2^t > (n-1) N^c / 2$ yields a polynomial-size Las Vegas `BP1` for $f_n$ with abstention at most $\frac{1}{2} + N^{-c}$. Thus Theorem 1(b)'s barrier at $\delta < 1/2$ is tight. $\square$

---

## 4. Proof of Theorem 3 (Unconditional Same-Ordering Collapse for OBDDs)

Let $\pi$ be a fixed ordering of $n$ variables; without loss of generality, $\pi = (x_1, \dots, x_n)$. Let $h : \{0,1\}^n \to \{0,1\}$ be computed by an $\mathrm{RP}$ $\pi$-OBDD $B_1$ of total size $s_1$ (one-sided error $\le \varepsilon_1 < 1$) and a $\mathrm{coRP}$ $\pi$-OBDD $B_2$ of total size $s_2$ (one-sided error $\le \varepsilon_2 < 1$), with **no restriction on the number or placement of random nodes / `RSP`s**. Set $\delta := \max(\varepsilon_1, \varepsilon_2) \in [0, 1)$.

For each $l \in \{1, \dots, n-1\}$, consider the level-$l$ communication matrix $M_l \in \{0,1\}^{2^l \times 2^{n-l}}$ defined by $M_l(x, y) := h(x, y)$ for $x \in \{0,1\}^l$ and $y \in \{0,1\}^{n-l}$, and let $r_l$ be the number of pairwise distinct rows of $M_l$. By constructing the complete leveled $\pi$-OBDD whose level-$l$ nodes ($0 \le l \le n-1$, labeled by $x_{l+1}$) are indexed by the distinct rows of $M_l$ (with $r_0 = 1$ at the root and $2$ sinks), $h$ has a deterministic $\pi$-OBDD of total size at most $3 + \sum_{l=1}^{n-1} r_l$. Thus it suffices to prove that for every $l \in \{1, \dots, n-1\}$,
$$r_l \;\le\; (s_1 s_2)^{\frac{1}{1 - \delta}}. \tag{3}$$

### Lemma 5 (Concavity and Monotonicity of Unnormalized Binary Entropy)

*Define $\tilde{H} : [0, \infty)^2 \to [0, \infty)$ by $\tilde{H}(a, b) := 0$ if $a = 0$ or $b = 0$, and*
$$\tilde{H}(a, b) \;:=\; a \log_2\!\left(\frac{a + b}{a}\right) + b \log_2\!\left(\frac{a + b}{b}\right) \qquad (a > 0,\; b > 0).$$
*Then $\tilde{H}$ is continuous, positively homogeneous of degree $1$ ($\tilde{H}(\lambda a, \lambda b) = \lambda \tilde{H}(a, b)$ for $\lambda \ge 0$), monotone non-decreasing in each coordinate, and concave on $[0, \infty)^2$.*

*Proof.* Continuity at the boundary follows from $\lim_{t \to 0^+} t \log_2(1/t) = 0$ and $0 \le \tilde{H}(a, b) \le a + b$; positive homogeneity is immediate. On $(0, \infty)^2$, direct differentiation gives
$$\frac{\partial \tilde{H}}{\partial a} = \log_2\!\left(\frac{a+b}{a}\right) > 0, \qquad \frac{\partial \tilde{H}}{\partial b} = \log_2\!\left(\frac{a+b}{b}\right) > 0,$$
proving monotonicity on $(0, \infty)^2$ and, by continuity, on $[0, \infty)^2$. The second derivatives on $(0, \infty)^2$ are
$$\frac{\partial^2 \tilde{H}}{\partial a^2} = -\frac{b}{a(a+b)\ln 2}, \qquad \frac{\partial^2 \tilde{H}}{\partial a\,\partial b} = \frac{1}{(a+b)\ln 2}, \qquad \frac{\partial^2 \tilde{H}}{\partial b^2} = -\frac{a}{b(a+b)\ln 2}.$$
Hence for every $(u, v) \in \mathbb{R}^2$,
$$u^2 \frac{\partial^2 \tilde{H}}{\partial a^2} + 2uv \frac{\partial^2 \tilde{H}}{\partial a\,\partial b} + v^2 \frac{\partial^2 \tilde{H}}{\partial b^2} \;=\; -\frac{(bu - av)^2}{ab(a+b)\ln 2} \;\le\; 0,$$
so the Hessian is negative semidefinite everywhere on $(0, \infty)^2$. Thus $\tilde{H}$ is concave on $(0, \infty)^2$, and by continuity on $[0, \infty)^2$. $\square$

### Proof of (3)

Fix $l \in \{1, \dots, n-1\}$, let $r := r_l$ and $m := 2^{n-l}$, choose $r$ inputs $x^{(1)}, \dots, x^{(r)} \in \{0,1\}^l$ realizing the $r$ distinct rows of $M_l$, and enumerate $\{0,1\}^{n-l} = \{y_1, \dots, y_m\}$.

As in Lemma 1, since $B_1$ and $B_2$ are finite DAGs, independently sampling one outgoing edge at every random node of $B_1$ and every random node of $B_2$ (and bypassing random nodes) induces a finite probability distribution $\omega = (\omega_1, \omega_2)$ over pairs $(D_{1,\omega_1}, D_{2,\omega_2})$ of deterministic $\pi$-OBDDs of total sizes at most $s_1$ and $s_2$, respectively, reproducing the exact output distributions of $B_1$ and $B_2$ on every input.

For each $\omega = (\omega_1, \omega_2)$ and each $x \in \{x^{(1)}, \dots, x^{(r)}\}$:
- Follow the path of $x$ in $D_{1,\omega_1}$ until reaching the first node $\phi_{1,\omega_1}(x)$ that is either a sink or a deterministic node labeled by $x_j$ with $j > l$. Define $\phi_{2,\omega_2}(x)$ analogously in $D_{2,\omega_2}$, and set
  $$\phi_\omega(x) \;:=\; \bigl(\phi_{1,\omega_1}(x),\; \phi_{2,\omega_2}(x)\bigr).$$
  Because $\phi_{1,\omega_1}(x) \in V(B_1)$ and $\phi_{2,\omega_2}(x) \in V(B_2)$, the image of $\phi_\omega$ has cardinality $|\operatorname{im}(\phi_\omega)| \le s_1 s_2$.
- Because $D_{1,\omega_1}$ and $D_{2,\omega_2}$ are $\pi$-OBDDs, no node reachable from $\phi_{1,\omega_1}(x)$ or $\phi_{2,\omega_2}(x)$ tests any variable in $\{x_1, \dots, x_l\}$. Hence $D_{1,\omega_1}(x, y)$ and $D_{2,\omega_2}(x, y)$ are deterministic functions of $(\omega, \phi_\omega(x), y)$.
- Define the partial output $C_\omega(x, y) \in \{0, 1, ?\}$ by
  $$C_\omega(x, y) \;:=\; \begin{cases} 1 & \text{if } D_{1,\omega_1}(x, y) = 1, \\ 0 & \text{if } D_{2,\omega_2}(x, y) = 0, \\ ? & \text{if } D_{1,\omega_1}(x, y) = 0 \text{ and } D_{2,\omega_2}(x, y) = 1. \end{cases}$$
  By the one-sided zero-error properties of $B_1$ and $B_2$, $D_{1,\omega_1}(x, y) = 1 \implies h(x, y) = 1$ and $D_{2,\omega_2}(x, y) = 0 \implies h(x, y) = 0$, so the first two cases are mutually exclusive and $C_\omega(x, y) \in \{h(x, y), ?\}$ for every $(x, y)$ and every $\omega$ in the support. Moreover:
  - if $h(x, y) = 1$, $\Pr_\omega[C_\omega(x, y) = ?] = \Pr_{\omega_1}[D_{1,\omega_1}(x, y) = 0] \le \varepsilon_1 \le \delta$;
  - if $h(x, y) = 0$, $\Pr_\omega[C_\omega(x, y) = ?] = \Pr_{\omega_2}[D_{2,\omega_2}(x, y) = 1] \le \varepsilon_2 \le \delta$.
  Crucially, for fixed $\omega$ and $y$, $C_\omega(x, y)$ is a deterministic function of $\phi_\omega(x)$.

Now let $X$ be drawn uniformly from $\{x^{(1)}, \dots, x^{(r)}\}$, independently of $\omega$, and let $Y = (Y_1, \dots, Y_m) \in \{0,1\}^m$ be the corresponding row vector $Y_j := h(X, y_j)$. Because the $r$ rows are pairwise distinct, $X \leftrightarrow Y$ is a bijection, so $H(Y) = H(X) = \log_2 r$ (all entropies in bits).

Fix any $j \in \{1, \dots, m\}$ and any prefix $y_{<j} \in \{0,1\}^{j-1}$ with $\Pr[Y_{<j} = y_{<j}] > 0$. Let $q_0 := \Pr[Y_j = 0 \mid Y_{<j} = y_{<j}]$ and $q_1 := \Pr[Y_j = 1 \mid Y_{<j} = y_{<j}]$, so $H(Y_j \mid Y_{<j} = y_{<j}) = \tilde{H}(q_0, q_1)$. For each fixed $\omega$, since $C_\omega(X, y_j)$ is a deterministic function of $\phi_\omega(X)$, conditioning reduces entropy:
$$H\bigl(Y_j \mid Y_{<j} = y_{<j},\; \phi_\omega(X)\bigr) \;\le\; H\bigl(Y_j \mid Y_{<j} = y_{<j},\; C_\omega(X, y_j)\bigr).$$
Expand the right-hand side over the three values $c \in \{0, 1, ?\}$ of $C_\omega(X, y_j)$:
- When $c = 0$, zero error implies $Y_j = 0$ deterministically, so $H(Y_j \mid Y_{<j} = y_{<j}, C_\omega(X, y_j) = 0) = 0$.
- When $c = 1$, zero error implies $Y_j = 1$ deterministically, so $H(Y_j \mid Y_{<j} = y_{<j}, C_\omega(X, y_j) = 1) = 0$.
- When $c = ?$, letting $a_\omega := \Pr[Y_j = 0, C_\omega(X, y_j) = ? \mid Y_{<j} = y_{<j}]$ and $b_\omega := \Pr[Y_j = 1, C_\omega(X, y_j) = ? \mid Y_{<j} = y_{<j}]$, the contribution equals $\tilde{H}(a_\omega, b_\omega)$ (including all boundary cases $a_\omega = 0$ or $b_\omega = 0$).

Hence $H(Y_j \mid Y_{<j} = y_{<j}, \phi_\omega(X)) \le \tilde{H}(a_\omega, b_\omega)$. Observe that
$$\mathbb{E}_\omega[a_\omega] = \sum_{\substack{x : Y_{<j}(x) = y_{<j} \\ Y_j(x) = 0}} \Pr[X = x \mid Y_{<j} = y_{<j}] \cdot \Pr_\omega[C_\omega(x, y_j) = ?] \;\le\; \delta q_0,$$
and similarly $\mathbb{E}_\omega[b_\omega] \le \delta q_1$. Applying Jensen's inequality (concavity of $\tilde{H}$), monotonicity, and positive homogeneity from Lemma 5 yields
$$\mathbb{E}_\omega\bigl[H(Y_j \mid Y_{<j} = y_{<j}, \phi_\omega(X))\bigr] \;\le\; \mathbb{E}_\omega\bigl[\tilde{H}(a_\omega, b_\omega)\bigr] \;\le\; \tilde{H}\bigl(\mathbb{E}_\omega[a_\omega], \mathbb{E}_\omega[b_\omega]\bigr) \;\le\; \tilde{H}(\delta q_0, \delta q_1) \;=\; \delta\, H(Y_j \mid Y_{<j} = y_{<j}).$$

Averaging over $y_{<j}$ and summing over $j = 1, \dots, m$ via the chain rule gives
$$\mathbb{E}_\omega\bigl[H(Y \mid \phi_\omega(X))\bigr] \;=\; \sum_{j=1}^m \mathbb{E}_\omega\bigl[H(Y_j \mid Y_{<j}, \phi_\omega(X))\bigr] \;\le\; \delta \sum_{j=1}^m H(Y_j \mid Y_{<j}) \;=\; \delta\, H(Y).$$
On the other hand, for every fixed $\omega$, $\phi_\omega(X)$ is a deterministic function of $X$ (hence of $Y$), so $H(\phi_\omega(X) \mid Y) = 0$ and
$$H(Y) - H\bigl(Y \mid \phi_\omega(X)\bigr) \;=\; I\bigl(Y; \phi_\omega(X)\bigr) \;=\; H\bigl(\phi_\omega(X)\bigr) \;\le\; \log_2(s_1 s_2).$$
Taking the expectation over $\omega$:
$$(1 - \delta) \log_2 r \;=\; (1 - \delta) H(Y) \;\le\; H(Y) - \mathbb{E}_\omega\bigl[H(Y \mid \phi_\omega(X))\bigr] \;\le\; \log_2(s_1 s_2).$$
Dividing by $1 - \delta > 0$ and exponentiating establishes (3): $r_l \le (s_1 s_2)^{1/(1-\delta)}$. Hence the deterministic $\pi$-OBDD for $h$ has total size at most $3 + (n - 1)(s_1 s_2)^{1/(1-\delta)}$. *(Note: Taking $B_1 = B_2 = B$ for a single Las Vegas $\pi$-OBDD $B$ of size $s$ and abstention $\delta < 1$ requires only one map $\phi_\omega$ of image size $\le s$, recovering $r_l \le s^{1/(1-\delta)}$, i.e., $r_l \le s^2$ for $\delta \le 1/2$, matching [DHRS97], `TR99-009` Theorem 1, and the one-way Las Vegas communication/OBDD entropy framework of [HS01], [Kla00], and [HS03]; Theorem 3 extends this directly to arbitrary pairs $(B_1, B_2)$ of $\mathrm{RP}/\mathrm{coRP}$ $\pi$-OBDDs with unbounded interleaved `RSP`s and any $\varepsilon_1, \varepsilon_2 < 1$.)* $\square$

---

## 5. Exact Computational Verification Summary

The standalone pure-stdlib script `verify.py` (strictly exact `int` and `Fraction` arithmetic; zero `float`, `complex`, `/`, `**`, `pow()`, `random`, or external dependencies; self-checked via AST traversal) independently verifies:
- **Suite 1 (`AST_PURITY_OK`):** Strict AST purity self-check.
- **Suite 2:** Field axioms of $\mathbb{F}_{2^t}$ ($t = 2, 3, 4, 5$) via explicit irreducible polynomials over $\mathbb{F}_2$; explicit DAG construction, acyclicity, single top-level `RSP`, variable-ordering compliance ($\pi_{\mathrm{row}}$ and $\pi_{\mathrm{col}}$), and node-count formulas of $B_{\mathrm{coRP}}$ and $B_{\mathrm{RP}}$; exhaustive evaluation of exact acceptance probabilities over **all $16$ inputs ($n=2, q=4$)** and **all $65{,}536$ inputs ($n=4, q=8$)**, plus structural and witness checks for $n = 6$ ($q = 16$).
- **Suite 3:** Exact cardinalities of $\mathcal{E}$, $Z_0$, and $f_n^{-1}(1)$, explicit witness $x_0 \in Z_0$ ($n = 2, 4, 6, 8, 10$), and full sensitivity $n^2$ on all $1$-inputs ($n = 2, 4$).
- **Suite 4:** Exhaustive verification of Lemma 3 across **all $\binom{4}{2} = 6$** ($n = 2$) and **all $\binom{16}{8} = 12{,}870$** ($n = 4$) balanced partitions (checking $p_U \ge 1$, $\dim(K_{Z_0})_U = \dim(K_{\mathcal{E}})_U = p_U$, and exact marginal equality $\mu_1(A|_U = a) = \mu_0(A|_U = a) = \mu_{\mathcal{E}}(A|_U = a)$ for every light-mixing partition, and the exact heavy-mixing rectangle bound for every heavy-mixing partition), plus $n = 6$ boundary partitions.
- **Suite 5:** Exhaustive verification of Lemma 4 ($|E_v \cap \mathcal{E}| \le 2^{(n-1)^2}$) for **all $2^n$ target row-$U$ parity vectors $\alpha \in \{0,1\}^n$** across all light-mixing balanced partitions for $n = 2, 4$.
- **Suite 6:** Explicit DAG construction and exhaustive verification over all $16$ ($n=2$) and $65{,}536$ ($n=4$) inputs of the Theorem 2(a) Las Vegas `BP2` (syntactic read-twice verified) and Theorem 2(b) Las Vegas `BP1` (syntactic read-once verified, $\Pr[?] \le \frac{1}{2} + \frac{n-1}{2q}$).
- **Suite 7:** Exact rational verification of the Lemma 5 Hessian identity, explicit multi-interleaved-`RSP` same-ordering $\mathrm{RP}/\mathrm{coRP}$ $\pi$-OBDD example verifying Theorem 3, and exhaustive check of $f_2$ over all $4! = 24$ variable orderings.

---

## References

- **[DHRS97]** P. Ďuriš, J. Hromkovič, J. D. P. Rolim, and G. Schnitger, *"Las Vegas versus determinism for one-way communication complexity, finite automata, and polynomial-time computations"*, STACS 1997, LNCS 1200, pp. 117–128.
- **[HS01]** J. Hromkovič and G. Schnitger, *"On the power of Las Vegas for one-way communication complexity, OBDDs, and finite automata"*, *Information and Computation* 169(2):284–296 (2001), `DOI:10.1006/inco.2001.3040`.
- **[HS03]** M. Hirvensalo and S. Seibert, *"On the relationship between Las Vegas and deterministic one-way communication complexity"*, *RAIRO – Theoretical Informatics and Applications* 37(4):301–317 (2003).
- **[Juk05]** S. Jukna, *"On the P versus NP intersected with co-NP question in communication complexity"*, ECCC Report `TR04-062` (2004); *Information Processing Letters* 96(6):202–206 (2005), `DOI:10.1016/j.ipl.2005.08.003`.
- **[Kla00]** H. Klauck, *"On quantum and probabilistic communication: Las Vegas and one-way protocols"*, STOC 2000, pp. 644–651.
- **[KM99]** M. Karpinski and R. Mubarakzjanov, *"A Note on Las Vegas OBDDs"*, ECCC Report `TR99-009` (1999).
- **[Sau98]** M. Sauerhoff, *"Randomness and nondeterminism are incomparable for read-once branching programs"*, ECCC Report `TR98-018` (1998) and Comment 1.
- **[Weg00]** I. Wegener, *Branching Programs and Binary Decision Diagrams: Theory and Applications*, SIAM Monographs on Discrete Mathematics and Applications (2000).
