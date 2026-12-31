# Disproof of Pantone and Vatter's Strong Wilf-Equivalence Conjecture for Generalized Factor Order Over $\mathbb{P}$

- **Target:** `targets/pantone-1403.5014-conj-wilf/`
- **Verdict:** **FALSE (Disproved)** — Conjecture 1.2 (`conj-wilf`) is disproved unconditionally by an explicit infinite 3-parameter family of length-$8$ rearrangements, with smallest family instance $(u, v) = (31323323, 31332323)$ over $\{1, 2, 3\}$.
- **Primary Source:** Jay Pantone & Vincent Vatter, *"On the Rearrangement Conjecture for Generalized Factor Order Over $\mathbb{P}$"*, `arXiv:1403.5014v2` (v1 2014-03-20, v2 2014-09-11; *DMTCS* proc. FPSAC 2014, `doi:10.46298/dmtcs.2394`, `HAL hal-01207582`), Section 1, Conjecture 1.2 (`\label{conj-wilf}`, `rearrangement.tex` lines 177–180).
- **Verifier:** [`verify.py`](verify.py) (100% pure-stdlib, strict zero-float & zero-`/` exact integer multivariate polynomial arithmetic over $\mathbb{Z}[x, A, C, B, z]$ and $\mathbb{Z}[x, y]$).

---

## 1. Verbatim Conjecture and Main Disproof

Let $\mathbb{P} = \{1, 2, 3, \dots\}$ be the positive integers with the usual linear order. For a word $w = w_1 \cdots w_L \in \mathbb{P}^*$, let $|w| := L$ be its length and $\|w\| := \sum_{i=1}^L w_i$ its weight. Given $u \in \mathbb{P}^k$, a length-$k$ factor $v = w_{s} w_{s+1} \cdots w_{s+k-1}$ of $w$ *dominates* $u$ (is an *embedding* of $u$ in $w$) if $v_j \ge u_j$ for all $1 \le j \le k$. Let $\eta_u(w)$ denote the number of factors of $w$ dominating $u$, and define the trivariate generating function
$$A_u(x, y, z) := \sum_{w \in \mathbb{P}^*} x^{|w|} y^{\|w\|} z^{\eta_u(w)}.$$
Following Kitaev–Liese–Remmel–Sagan (*Electron. J. Combin.* **16**(2), #R22, 2009, `doi:10.37236/88`) and Pantone–Vatter (`arXiv:1403.5014v2`), two words $u, v \in \mathbb{P}^*$ are **Wilf-equivalent** if $A_u(x, y, 0) = A_v(x, y, 0)$, and **strongly Wilf-equivalent** if $A_u(x, y, z) = A_v(x, y, z)$.

After proving that strongly Wilf-equivalent words must be rearrangements of each other (Theorem 1.1), Pantone and Vatter posed the following conjecture (`arXiv:1403.5014v2`, Conjecture 1.2, `rearrangement.tex` lines 177–180):

> **Conjecture 1.2 (`conj-wilf`, Pantone–Vatter 2014).** *If two words in $\mathbb{P}^\ast$ are Wilf-equivalent then they are strongly Wilf-equivalent.*

We disprove Conjecture 1.2 unconditionally via an explicit infinite family of counterexamples, proved completely by hand through a $6$-state minimal-cluster automaton whose equations collapse via the cyclotomic factorization $(1 + t + t^2)(1 + t^3) = (1 + t)(1 + t^2 + t^4)$ at $z = -1$ (and independently cross-checked via literal avoiding-word DFAs and exact word enumeration).

**Theorem 1 (Infinite Counterexample Family to Conjecture 1.2).**
*For every triple of positive integers $1 \le a < c < b$, consider the two length-$8$ rearrangements*
$$u(a, c, b) := b\,a\,b\,c\,b\,b\,c\,b, \qquad v(a, c, b) := b\,a\,b\,b\,c\,b\,c\,b \;\in\; \mathbb{P}^8.$$
*Then:*
1. *$u(a, c, b)$ and $v(a, c, b)$ are **Wilf-equivalent**: $A_{u(a,c,b)}(x, y, 0) = A_{v(a,c,b)}(x, y, 0)$ (equivalently, $M_{u(a,c,b)}(x, y, -1) = M_{v(a,c,b)}(x, y, -1)$).*
2. *$u(a, c, b)$ and $v(a, c, b)$ are **not strongly Wilf-equivalent**: $M_{u(a,c,b)}(x, y, z) - M_{v(a,c,b)}(x, y, z)$ vanishes through degree $12$ in $x$, and at degree $13$ equals*
   $$[x^{13}]\Big(M_{u(a,c,b)}(x, y, z) - M_{v(a,c,b)}(x, y, z)\Big) \;=\; z^3 (z + 1)\, y^{11b}(y^a - y^c)(y^c - y^b) \;\neq\; 0.$$
   *Consequently, at length $13$ and weight $W_0 := 11b + a + c$,*
   $$[x^{13} y^{11b + a + c}]\Big(A_{u(a,c,b)}(x, y, z) - A_{v(a,c,b)}(x, y, z)\Big) \;=\; (z - 1)^3 z \;=\; z^4 - 3 z^3 + 3 z^2 - z \;\neq\; 0.$$
*In particular, setting $(a, c, b) = (1, 2, 3)$ gives the concrete length-$8$, weight-$20$ counterexample*
$$u = 31323323, \qquad v = 31332323 \;\in\; \{1, 2, 3\}^8,$$
*which are Wilf-equivalent yet disagree already on length-$13$, weight-$36$ words (with unique $4$-embedding witness $w^* = 3132333333333$, having $\eta_u(w^*) = 4$ and $\eta_v(w^*) = 3$).*

*(Corollary: By Proposition 5.1(b) of `arXiv:1403.5014v2`, prepending $r \ge 0$ copies of $1$ gives counterexamples $1^r u(a, c, b)$ and $1^r v(a, c, b)$ of every length $k \ge 8$. Note also that $u(a,c,b)$ and $v(a,c,b)$ are rearrangements of one another, so the original Rearrangement Conjecture of Kitaev–Liese–Remmel–Sagan (2009) is **not** refuted by this family—rather, Theorem 1 demonstrates that it cannot be proved via Pantone–Vatter's strong-Wilf-equivalence route.)*

---

## 2. Minimal-Cluster Automaton Formulation

Recall from Section 2 of Pantone–Vatter (`arXiv:1403.5014v2`, `rearrangement.tex` lines 231–263) that for any $u \in \mathbb{P}^k$, an *$m$-cluster* of $u$ is a word $c \in \mathbb{P}^*$ together with $m$ marked length-$k$ factors dominating $u$ whose starting positions $1 = i_1 < i_2 < \cdots < i_m = |c| - k + 1$ satisfy $1 \le i_{r+1} - i_r \le k - 1$ for all $1 \le r \le m - 1$. The cluster is *minimal* if no entry of $c$ can be decreased without destroying a marked embedding; thus a minimal $m$-cluster is uniquely determined by its shift sequence $\mathbf{d} = (d_1, \dots, d_{m-1}) \in \{1, \dots, k-1\}^{m-1}$ (where $d_r = i_{r+1} - i_r$), with length $L(\mathbf{d}) = k + \sum_{r=1}^{m-1} d_r$ and entry $c_p = \max\{u_{p - i_r + 1} : 1 \le r \le m,\; i_r \le p < i_r + k\}$ for each $1 \le p \le L(\mathbf{d})$.

The minimal-cluster generating function $M_u(x, y, z) := \sum_{m \ge 1} z^m \sum_{\text{minimal } m\text{-clusters } c} x^{|c|} y^{\|c\|}$ is linked to $A_u(x, y, z)$ by the Goulden–Jackson cluster identities (`rearrangement.tex` §2):
$$C_u(x, y, z) = M_u\!\left(\frac{x}{1 - y}, y, z\right), \qquad A_u(x, y, z) = \frac{1}{1 - \frac{xy}{1 - y} - C_u(x, y, z - 1)}. \tag{1}$$
In particular, $u$ and $v$ are Wilf-equivalent if and only if $M_u(x, y, -1) = M_v(x, y, -1)$, and strongly Wilf-equivalent if and only if $M_u(x, y, z) = M_v(x, y, z)$.

**Lemma 1 (Exact Finite-State Minimal-Cluster Automaton).**
*Fix $u = (u_1, \dots, u_k) \in \mathbb{P}^k$ ($k \ge 2$). Define a directed edge-weighted graph whose vertices (states) are the tuples $h = (h_1, \dots, h_{k-1}) \in \mathbb{P}^{k-1}$ reachable from the initial state $h^{(0)} := (u_2, \dots, u_k)$ under the following $k - 1$ shifts $d \in \{1, \dots, k - 1\}$:*
- *Transition $h \xrightarrow{d} h'$: has next state*
  $$h'_j := \begin{cases} \max(h_{d+j},\, u_{j+1}) & \text{if } 1 \le j \le k - 1 - d, \\ u_{j+1} & \text{if } k - d \le j \le k - 1, \end{cases}$$
  *and transition weight $z\, x^d\, y^{h_1 + \cdots + h_{d-1} + \max(h_d, u_1)}$ (where empty sum is $0$).*
- *Termination at state $h$: has final weight $x^{k-1} y^{h_1 + \cdots + h_{k-1}}$.*

*Then the state space $\mathcal{S}_u$ is finite (of size $\le 2^{k-2}$), the vector $\mathbf{F} = (F(h))_{h \in \mathcal{S}_u} \in \mathbb{Z}[y, z][[x]]^{\mathcal{S}_u}$ of completion generating functions from each state is the unique formal power series solution of the linear system*
$$F(h) \;=\; x^{k-1} y^{\|h\|} \;+\; \sum_{d = 1}^{k - 1} z\, x^d\, y^{h_1 + \cdots + h_{d-1} + \max(h_d, u_1)}\, F\big(\delta_u(h, d)\big) \qquad (h \in \mathcal{S}_u), \tag{2}$$
*and $M_u(x, y, z) = z\, x\, y^{u_1}\, F(h^{(0)})$.*

*Proof.* Reading the marked starts $1 = i_1 < i_2 < \cdots < i_m$ from left to right, immediately after placing the $r$-th copy of $u$ at $i_r$, no subsequent copy $i_{r+1} \ge i_r + 1$ can touch any position $\le i_r$, while positions $i_r + 1, \dots, i_r + k - 1$ hold current column maxima $h = (h_1, \dots, h_{k-1})$. Placing the initial copy at $i_1 = 1$ finalizes position $1$ (contributing $z x y^{u_1}$) and yields $h^{(0)} = (u_2, \dots, u_k)$. When the next copy is placed at $i_{r+1} = i_r + d$ ($1 \le d \le k - 1$), positions $i_r + 1, \dots, i_r + d - 1$ are untouched by $i_{r+1}$ and all later copies (finalized as $h_1, \dots, h_{d-1}$), position $i_r + d$ is updated to $\max(h_d, u_1)$ and finalized (as no later copy starts at $\le i_{r+1}$), and the new active $(k-1)$-suffix is precisely $\delta_u(h, d)$. When $r = m$ (termination), the remaining $k - 1$ active positions are finalized with weight $x^{k-1} y^{\|h\|}$. Since every state $h$ is the pointwise maximum of $(u_2, \dots, u_k)$ with a subset of at most $k - 2$ left-shifted copies of $u$, $|\mathcal{S}_u| \le 2^{k-2}$. Because every transition carries a positive power $x^d$ ($d \ge 1$), the matrix $I - z T_u(x, y)$ of (2) is congruent to $I \pmod{x}$, hence invertible over $\mathbb{Z}[y, z][[x]]$, giving uniqueness of $\mathbf{F}$. $\blacksquare$

---

## 3. Proof of Theorem 1(1): Exact Wilf-Equivalence for All $1 \le a < c < b$

Fix any integers $1 \le a < c < b$, and abbreviate the formal weight monomials
$$A := y^a, \qquad C := y^c, \qquad B := y^b, \qquad t := B x, \qquad \alpha := \frac{A}{B}, \qquad \gamma := \frac{C}{B}, \qquad \lambda := \frac{B - C}{C} = \frac{1}{\gamma} - 1.$$
Because every comparison $\max(x_1, x_2)$ among letters of $u(a, c, b) = b a b c b b c b$ and $v(a, c, b) = b a b b c b c b$ depends solely on the strict ordering $a < c < b$, the minimal-cluster automata $\mathcal{S}_u$ and $\mathcal{S}_v$ are independent of the specific numerical values of $a, c, b$.

### Step 1: The Explicit 6-State Automata and Exact 6-to-3 Collapse

Directly applying Lemma 1 yields **exactly $6$ reachable states** for $u = b a b c b b c b$:
$$F_1 := F(b^7), \quad F_5 := F(b^5 c b), \quad F_3 := F(c b^4 c b), \quad F_2 := F(b^2 c b^2 c b), \quad F_0 := F(a b c b^2 c b), \quad F_4 := F(c b c b^2 c b),$$
with complete transition table (each entry $(j, w)$ denotes transition to $F_j$ with finalized $y$-weight $w$ at shift $d$, and $r_i$ is the termination $y$-weight at $x^7$):

| State $F_i$ (suffix) | $r_i$ (at $x^7$) | $d=1$ | $d=2$ | $d=3$ | $d=4$ | $d=5$ | $d=6$ | $d=7$ |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| $F_1$ ($b\,b\,b\,b\,b\,b\,b$) | $B^7$ | $(1, B)$ | $(5, B^2)$ | $(5, B^3)$ | $(5, B^4)$ | $(2, B^5)$ | $(2, B^6)$ | $(0, B^7)$ |
| $F_5$ ($b\,b\,b\,b\,b\,c\,b$) | $B^6 C$ | $(1, B)$ | $(5, B^2)$ | $(2, B^3)$ | $(5, B^4)$ | $(4, B^5)$ | $(2, B^6)$ | $(0, B^6 C)$ |
| $F_3$ ($c\,b\,b\,b\,b\,c\,b$) | $B^5 C^2$ | $(1, B)$ | $(5, B C)$ | $(2, B^2 C)$ | $(5, B^3 C)$ | $(4, B^4 C)$ | $(2, B^5 C)$ | $(0, B^5 C^2)$ |
| $F_2$ ($b\,b\,c\,b\,b\,c\,b$) | $B^5 C^2$ | $(1, B)$ | $(3, B^2)$ | $(2, B^3)$ | $(5, B^3 C)$ | $(4, B^4 C)$ | $(2, B^5 C)$ | $(0, B^5 C^2)$ |
| $F_0$ ($a\,b\,c\,b\,b\,c\,b$) | $A B^4 C^2$ | $(1, B)$ | $(3, A B)$ | $(2, A B^2)$ | $(5, A B^2 C)$ | $(4, A B^3 C)$ | $(2, A B^4 C)$ | $(0, A B^4 C^2)$ |
| $F_4$ ($c\,b\,c\,b\,b\,c\,b$) | $B^4 C^3$ | $(1, B)$ | $(3, B C)$ | $(2, B^2 C)$ | $(5, B^2 C^2)$ | $(4, B^3 C^2)$ | $(2, B^4 C^2)$ | $(0, B^4 C^3)$ |

Similarly, $v = b a b b c b c b$ has **exactly $6$ reachable states**:
$$G_1 := G(b^7), \quad G_5 := G(b^5 c b), \quad G_3 := G(c b^4 c b), \quad G_2 := G(b^3 c b c b), \quad G_0 := G(a b^2 c b c b), \quad G_4 := G(c b^2 c b c b),$$
with complete transition table:

| State $G_i$ (suffix) | $r_i$ (at $x^7$) | $d=1$ | $d=2$ | $d=3$ | $d=4$ | $d=5$ | $d=6$ | $d=7$ |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| $G_1$ ($b\,b\,b\,b\,b\,b\,b$) | $B^7$ | $(1, B)$ | $(5, B^2)$ | $(5, B^3)$ | $(2, B^4)$ | $(2, B^5)$ | $(2, B^6)$ | $(0, B^7)$ |
| $G_5$ ($b\,b\,b\,b\,b\,c\,b$) | $B^6 C$ | $(1, B)$ | $(2, B^2)$ | $(5, B^3)$ | $(2, B^4)$ | $(4, B^5)$ | $(2, B^6)$ | $(0, B^6 C)$ |
| $G_3$ ($c\,b\,b\,b\,b\,c\,b$) | $B^5 C^2$ | $(1, B)$ | $(2, B C)$ | $(5, B^2 C)$ | $(2, B^3 C)$ | $(4, B^4 C)$ | $(2, B^5 C)$ | $(0, B^5 C^2)$ |
| $G_2$ ($b\,b\,b\,c\,b\,c\,b$) | $B^5 C^2$ | $(1, B)$ | $(2, B^2)$ | $(3, B^3)$ | $(2, B^4)$ | $(4, B^4 C)$ | $(2, B^5 C)$ | $(0, B^5 C^2)$ |
| $G_0$ ($a\,b\,b\,c\,b\,c\,b$) | $A B^4 C^2$ | $(1, B)$ | $(2, A B)$ | $(3, A B^2)$ | $(2, A B^3)$ | $(4, A B^3 C)$ | $(2, A B^4 C)$ | $(0, A B^4 C^2)$ |
| $G_4$ ($c\,b\,b\,c\,b\,c\,b$) | $B^4 C^3$ | $(1, B)$ | $(2, B C)$ | $(3, B^2 C)$ | $(2, B^3 C)$ | $(4, B^3 C^2)$ | $(2, B^4 C^2)$ | $(0, B^4 C^3)$ |

Notice why both $6$-state systems collapse identically to $3$ unknowns for **all** $z$:
- Since $u_1 = v_1 = b = \max\{a, c, b\}$ and every adjacent pair in $u$ (and in $v$) contains $b$, shift $d = 1$ from *every* state finalizes $\max(h_1, b) = b$ (weight $z t$) and enters $b^7$.
- For every shift $d \ge 2$ and for termination, the leading letter $h_1$ is finalized immediately (multiplying the weight by $y^{h_1}$) and disappears from the next state.

Therefore, for any two states sharing the same $6$-letter tail, $F(h) - z t F_1$ is strictly proportional to $y^{h_1}$! Defining
$$U_1 := \frac{F_1}{B}, \qquad U_2 := \frac{F_5 - z t F_1}{B}, \qquad U_3 := \frac{F_2 - z t F_1}{B},$$
and analogously $V_1 := G_1/B$, $V_2 := (G_5 - z t G_1)/B$, $V_3 := (G_2 - z t G_1)/B$, we obtain identically for all $z$:
$$F_1 = B U_1, \quad F_5 = B(z t U_1 + U_2), \quad F_3 = z t B U_1 + C U_2, \quad F_2 = B(z t U_1 + U_3), \quad F_0 = z t B U_1 + A U_3, \quad F_4 = z t B U_1 + C U_3,$$
and identically for $(G_i)$ in terms of $(V_1, V_2, V_3)$. Moreover,
$$M_u(x, y, z) = z t (z t B U_1 + A U_3), \qquad M_v(x, y, z) = z t (z t B V_1 + A V_3). \tag{3}$$

Substituting these expressions into the rows for $F_1/B$, $(F_5 - z t F_1)/B$, and $(F_2 - z t F_1)/B$ (respectively $G_1/B$, $(G_5 - z t G_1)/B$, and $(G_2 - z t G_1)/B$) gives two exact $3 \times 3$ linear systems with the **identical** right-hand side $\mathbf{r} = B^{-1} t^7 (1, \gamma, \gamma^2)^T$:

**System for $u$ (Rows U0, U1, U2):**
$$\begin{aligned}
\text{(U0):}\quad & \big(1 - z t - z^2(t^3 + t^4 + t^5 + t^6 + t^7 + t^8)\big) U_1 - z t^2(1 + t + t^2) U_2 - z t^5(1 + t + \alpha t^2) U_3 = B^{-1} t^7, \\
\text{(U1):}\quad & -z^2 t^3(1 + t + t^2 + t^3 + t^4 + \gamma t^5) U_1 + \big(1 - z t^2 - z t^4\big) U_2 - z t^3(1 + \gamma t^2 + t^3 + \alpha\gamma t^4) U_3 = B^{-1} \gamma t^7, \\
\text{(U2):}\quad & -z^2 t^3\big(1 + t + \gamma t^2 + \gamma t^3 + \gamma t^4 + \gamma^2 t^5\big) U_1 - z \gamma t^2(1 + t^2) U_2 + \big(1 - z t^3 - z\gamma^2 t^5 - z\gamma t^6 - z\alpha\gamma^2 t^7\big) U_3 = B^{-1} \gamma^2 t^7.
\end{aligned}$$

**System for $v$ (Rows V0, V1, V2):**
$$\begin{aligned}
\text{(V0):}\quad & \big(1 - z t - z^2(t^3 + t^4 + t^5 + t^6 + t^7 + t^8)\big) V_1 - z t^2(1 + t) V_2 - z t^4(1 + t + t^2 + \alpha t^3) V_3 = B^{-1} t^7, \\
\text{(V1):}\quad & -z^2 t^3(1 + t + t^2 + t^3 + t^4 + \gamma t^5) V_1 + \big(1 - z t^3\big) V_2 - z t^2(1 + t^2 + \gamma t^3 + t^4 + \alpha\gamma t^5) V_3 = B^{-1} \gamma t^7, \\
\text{(V2):}\quad & -z^2 t^3\big(1 + t + t^2 + \gamma t^3 + \gamma t^4 + \gamma^2 t^5\big) V_1 - z \gamma t^3 V_2 + \big(1 - z t^2 - z t^4 - z\gamma^2 t^5 - z\gamma t^6 - z\alpha\gamma^2 t^7\big) V_3 = B^{-1} \gamma^2 t^7.
\end{aligned}$$

### Step 2: Exact Elimination of $U_2$ and $V_2$

Form $\text{(U2)} - \gamma \cdot \text{(U1)}$ and $\text{(V2)} - \gamma \cdot \text{(V1)}$. Notice that:
- The right-hand side cancels identically: $B^{-1} \gamma^2 t^7 - \gamma \cdot B^{-1} \gamma t^7 = 0$.
- The coefficient of $U_2$ is $-z\gamma t^2(1 + t^2) - \gamma(1 - z t^2 - z t^4) = -\gamma$, and the coefficient of $V_2$ is $-z\gamma t^3 - \gamma(1 - z t^3) = -\gamma$.
- All higher terms in $\gamma^2 t^5, \gamma t^6, \alpha\gamma^2 t^7$ cancel identically!

Dividing by $\gamma = C/B$ (using $(1 - \gamma)/\gamma = \lambda$ and $1/\gamma = B/C = 1 + \lambda$) solves explicitly for $U_2$ and $V_2$ for **all** $z$:
$$U_2 \;=\; -\lambda t^3 z^2 (1 + t)\, U_1 \;+\; \Big(\frac{B}{C} - \lambda t^3 z\Big) U_3, \tag{4u}$$
$$V_2 \;=\; -\lambda t^3 z^2 (1 + t + t^2)\, V_1 \;+\; \Big(\frac{B}{C} - \lambda t^2(1 + t^2) z\Big) V_3. \tag{4v}$$

### Step 3: Cyclotomic Collapse at $z = -1$

Now set $z = -1$ and define the two auxiliary linear combinations
$$W_u := (1 + t + t^2) U_2 - t^2 U_3, \qquad W_v := (1 + t) V_2.$$
Observe first that at $z = -1$, Rows (U0) and (U1) depend on $U_2$ exclusively through $W_u$, and match Rows (V0) and (V1) (in terms of $W_v$) **term for term**:
- In (U0) at $z = -1$:
  $$t^2(1 + t + t^2) U_2 + t^5(1 + t + \alpha t^2) U_3 \;=\; t^2 W_u + t^4(1 + t + t^2 + \alpha t^3) U_3,$$
  which is identical to (V0) at $z = -1$ with $(U_1, W_u, U_3)$ replaced by $(V_1, W_v, V_3)$!
- In (U1) at $z = -1$: using the elementary factorization $1 + t^2 + t^4 = (1 - t + t^2)(1 + t + t^2)$,
  $$(1 + t^2 + t^4) U_2 + t^3(1 + \gamma t^2 + t^3 + \alpha\gamma t^4) U_3 \;=\; (1 - t + t^2) W_u + t^2(1 + t^2 + \gamma t^3 + t^4 + \alpha\gamma t^5) U_3,$$
  while in (V1) at $z = -1$, using $1 + t^3 = (1 - t + t^2)(1 + t)$,
  $$(1 + t^3) V_2 + t^2(1 + t^2 + \gamma t^3 + t^4 + \alpha\gamma t^5) V_3 \;=\; (1 - t + t^2) W_v + t^2(1 + t^2 + \gamma t^3 + t^4 + \alpha\gamma t^5) V_3,$$
  again **100% identical**!

Second, substitute (4u) into $W_u$ and (4v) into $W_v$ at $z = -1$. Using $\frac{B}{C} = 1 + \lambda$ and the cyclotomic factorization
$$(1 + t + t^2)(1 + t^3) \;=\; 1 + t + t^2 + t^3 + t^4 + t^5 \;=\; (1 + t)(1 + t^2 + t^4),$$
we obtain for $W_u$:
$$\begin{aligned}
W_u &= (1 + t + t^2)\Big(-\lambda t^3(1 + t) U_1 + (1 + \lambda + \lambda t^3) U_3\Big) - t^2 U_3 \\
    &= -\lambda t^3(1 + t)(1 + t + t^2) U_1 + \Big((1 + t) + \lambda(1 + t + t^2)(1 + t^3)\Big) U_3 \\
    &= -\lambda t^3(1 + t)(1 + t + t^2) U_1 + \Big((1 + t) + \lambda(1 + t)(1 + t^2 + t^4)\Big) U_3 \\
    &= -\lambda t^3(1 + t)(1 + t + t^2) U_1 + (1 + t)\Big(\frac{B}{C} + \lambda t^2(1 + t^2)\Big) U_3.
\end{aligned}$$
Meanwhile, directly from (4v) at $z = -1$:
$$W_v \;=\; (1 + t) V_2 \;=\; -\lambda t^3(1 + t)(1 + t + t^2) V_1 + (1 + t)\Big(\frac{B}{C} + \lambda t^2(1 + t^2)\Big) V_3.$$
Thus $W_u$ and $W_v$ are the **exact same linear expression** in $(U_1, U_3)$ and $(V_1, V_3)$!

### Step 4: Uniqueness of the Reduced $2 \times 2$ Formal Power Series Solution

Substituting $W_u$ into (U0)–(U1) and $W_v$ into (V0)–(V1) at $z = -1$ produces the **exact same** $2 \times 2$ linear system
$$M^{(2)}(x) \begin{pmatrix} U_1 \\ U_3 \end{pmatrix} = \mathbf{r}^{(2)}(x), \qquad M^{(2)}(x) \begin{pmatrix} V_1 \\ V_3 \end{pmatrix} = \mathbf{r}^{(2)}(x)$$
over $\mathbb{Q}(A, C, B)[[x]]$. Evaluating at $x = 0$ (i.e., $t = 0$):
- Row 0 gives $1 \cdot U_1 + 0 \cdot U_3$;
- Row 1 gives $0 \cdot U_1 + 1 \cdot W_u|_{t=0} = \frac{B}{C} U_3$.

Hence $M^{(2)}(0) = \operatorname{diag}(1, B/C)$, whose determinant $\frac{B}{C}$ is invertible in $\mathbb{Q}(A, C, B)$. Therefore $M^{(2)}(x)$ is invertible in $\mathrm{GL}_2(\mathbb{Q}(A, C, B)[[x]])$, forcing $U_1 = V_1$ and $U_3 = V_3$ identically at $z = -1$. By (3) and (1), $M_{u(a,c,b)}(x, y, -1) = M_{v(a,c,b)}(x, y, -1)$ and $A_{u(a,c,b)}(x, y, 0) = A_{v(a,c,b)}(x, y, 0)$. Thus $u(a, c, b)$ and $v(a, c, b)$ are **Wilf-equivalent** for every $1 \le a < c < b$. $\blacksquare$

*(Remark on why the collapse fails for $z \neq -1$: for general $z$, the analogous difference in the $U_3$/$V_3$ factor is $(1 + t + t^2)(1 - z t^3) - (1 + t)(1 - z t^2 - z t^4) = t^2(1 + z)$, which vanishes if and only if $z = -1$.)*

---

## 4. Proof of Theorem 1(2): Failure of Strong Wilf-Equivalence

### 4.1 Lengths $L \le 12$ Match Identically

For $L \in \{8, 9, 10, 11, 12\}$ (shift sums $L - 8 \in \{0, 1, 2, 3, 4\}$), there are $1 + 1 + 2 + 4 + 8 = 16$ shift compositions in total. Every single composition yields the exact same $(m, \text{weight})$ pair for $u(a, c, b)$ and $v(a, c, b)$:
- **$L = 8$:** $\mathbf{d} = ()$ [$m = 1$]: $u \mapsto b a b c b b c b$, $v \mapsto b a b b c b c b$, both weight $a + 2c + 5b$.
- **$L = 9$:** $\mathbf{d} = (1)$ [$m = 2$]: both $b^9$ ($9b$).
- **$L = 10$:** $\mathbf{d} = (1, 1)$ [$m = 3$]: both $b^{10}$ ($10b$); $\mathbf{d} = (2)$ [$m = 2$]: $u \mapsto b a b c b^4 c b$, $v \mapsto b a b^4 c b c b$, both $a + 2c + 7b$.
- **$L = 11$:** $\mathbf{d} = (1, 1, 1)$ [$m = 4$]: both $b^{11}$ ($11b$); $(1, 2)$ [$m = 3$]: both $b^9 c b$ ($c + 10b$); $(2, 1)$ [$m = 3$]: both $b a b^9$ ($a + 10b$); $(3)$ [$m = 2$]: $u \mapsto b a b^4 c b^2 c b$, $v \mapsto b a b^2 c b^4 c b$, both $a + 2c + 8b$.
- **$L = 12$:** $(1, 1, 1, 1)$ [$m = 5$] and $(1, 2, 1)$ [$m = 4$]: both $b^{12}$ ($12b$); $(1, 1, 2)$ [$m = 4$] and $(1, 3)$ [$m = 3$]: both $b^{10} c b$ ($c + 11b$); $(2, 1, 1)$ [$m = 4$] and $(3, 1)$ [$m = 3$]: both $b a b^{10}$ ($a + 11b$); $(2, 2)$ [$m = 3$] and $(4)$ [$m = 2$]: $u \mapsto b a b c b^6 c b$, $v \mapsto b a b^6 c b c b$, both $a + 2c + 9b$.

Thus $[x^L](M_{u(a,c,b)}(x, y, z) - M_{v(a,c,b)}(x, y, z)) = 0$ for all $L \le 12$.

### 4.2 Exact 16-Row Enumeration at Length $L = 13$

At length $L = 13$ (shift sum $5$), there are $2^4 = 16$ shift compositions $\mathbf{d} \in \{1, \dots, 5\}^{m-1}$:

| $m$ | Shift $\mathbf{d}$ | Minimal cluster of $u = b a b c b b c b$ | Weight ($u$) | Minimal cluster of $v = b a b b c b c b$ | Weight ($v$) | Match? |
| :-: | :--- | :--- | :--- | :--- | :--- | :-: |
| 6 | $(1,1,1,1,1)$ | $b^{13}$ | $13b$ | $b^{13}$ | $13b$ | = |
| 5 | $(1,1,1,2)$ | $b^{11} c b$ | $12b + c$ | $b^{11} c b$ | $12b + c$ | = |
| 5 | $(1,1,2,1)$ | $b^{13}$ | $13b$ | $b^{13}$ | $13b$ | = |
| 5 | $(1,2,1,1)$ | $b^{13}$ | $13b$ | $b^{13}$ | $13b$ | = |
| 5 | $(2,1,1,1)$ | $b a b^{11}$ | $12b + a$ | $b a b^{11}$ | $12b + a$ | = |
| 4 | $(1,1,3)$ | $b^{11} c b$ | $12b + c$ | $b^{11} c b$ | $12b + c$ | = |
| 4 | $(1,3,1)$ | $b^{13}$ | $13b$ | $b^{13}$ | $13b$ | = |
| 4 | $(2,1,2)$ | $b a b^9 c b$ | $11b + a + c$ | $b a b^9 c b$ | $11b + a + c$ | = |
| 4 | $(3,1,1)$ | $b a b^{11}$ | $12b + a$ | $b a b^{11}$ | $12b + a$ | = |
| 2 | $(5)$ | $b a b c b b c b c b b c b$ | $8b + a + 4c$ | $b a b b c b c b b c b c b$ | $8b + a + 4c$ | = |
| 3 | $(2,3)$ | $b a b c b^4 c b^2 c b$ | $9b + a + 3c$ | $b a b^4 c b^4 c b$ | $10b + a + 2c$ | *swaps* |
| 3 | $(3,2)$ | $b a b^4 c b^4 c b$ | $10b + a + 2c$ | $b a b^2 c b^4 c b c b$ | $9b + a + 3c$ | *swaps* |
| **3** | **$(1,4)$** | $b^{11} c b$ | **$12b + c$** | $b^9 c b c b$ | **$11b + 2c$** | **DIFF** |
| **4** | **$(1,2,2)$** | $b^{11} c b$ | **$12b + c$** | $b^9 c b c b$ | **$11b + 2c$** | **DIFF** |
| **3** | **$(4,1)$** | $b a b c b^9$ | **$11b + a + c$** | $b a b^{11}$ | **$12b + a$** | **DIFF** |
| **4** | **$(2,2,1)$** | $b a b c b^9$ | **$11b + a + c$** | $b a b^{11}$ | **$12b + a$** | **DIFF** |

The first $10$ compositions match individually, and the pair $(2, 3), (3, 2)$ ($m = 3$) swaps weights symmetrically. Only the final $4$ compositions contribute to the difference, giving
$$[x^{13}]\Big(M_{u(a,c,b)}(x, y, z) - M_{v(a,c,b)}(x, y, z)\Big) = (z^3 + z^4)\Big(y^{11b + a + c} + y^{12b + c} - y^{11b + 2c} - y^{12b + a}\Big) = z^3(z + 1)\, y^{11b}(y^a - y^c)(y^c - y^b). \tag{5}$$

Because $1 \le a < c < b$, we have strict inequalities
$$11b + a + c \;<\; \min\big(11b + 2c,\; 12b + a,\; 12b + c\big).$$
Hence $y^{11b + a + c}$ is the unique lowest-degree $y$-monomial in (5), with coefficient $z^3(z + 1) \neq 0$, proving $M_{u(a,c,b)}(x, y, z) \neq M_{v(a,c,b)}(x, y, z)$.

### 4.3 Exact Word-Level Discrepancy in $A_u(x, y, z) - A_v(x, y, z)$

By (1),
$$A_u(x, y, z) - A_v(x, y, z) \;=\; \frac{C_u(x, y, z - 1) - C_v(x, y, z - 1)}{\big(1 - \frac{xy}{1-y} - C_u(x, y, z - 1)\big)\big(1 - \frac{xy}{1-y} - C_v(x, y, z - 1)\big)}.$$
Since $M_u(x, y, z) - M_v(x, y, z) \in x^{13} \mathbb{Z}[y, z][[x]]$ and its unique lowest-$(x, y)$ monomial is $x^{13} y^{11b + a + c} z^3(z + 1)$, substituting $x \mapsto \frac{x}{1 - y} = x + x y + x y^2 + \cdots$ and $z \mapsto z - 1$ gives
$$C_u(x, y, z - 1) - C_v(x, y, z - 1) \;=\; x^{13} y^{11b + a + c}(z - 1)^3 z \;+\; O\big(x^{13} y^{11b + a + c + 1}\big) \;+\; O(x^{14}).$$
Because the denominator equals $1 + O(x)$, extracting the coefficient of $x^{13} y^{11b + a + c}$ yields
$$[x^{13} y^{11b + a + c}]\Big(A_{u(a,c,b)}(x, y, z) - A_{v(a,c,b)}(x, y, z)\Big) \;=\; (z - 1)^3 z \;=\; z^4 - 3 z^3 + 3 z^2 - z \;\neq\; 0.$$
This completes the proof of Theorem 1. $\blacksquare$

### 4.4 Concrete Smallest Witness: $(u, v) = (31323323, 31332323)$

Setting $(a, c, b) = (1, 2, 3)$ yields $u = 31323323$ and $v = 31332323$ (length $8$, weight $20$, $11b + a + c = 36$). Across all $\binom{35}{12} = 834{,}451{,}800$ words $w \in \mathbb{P}^{13}$ of weight $36$, exact counting (verified directly without clusters in `verify.py`) gives:

| Embeddings $m$ | Words with $\eta_{31323323}(w) = m$ | Words with $\eta_{31332323}(w) = m$ | Difference ($u - v$) |
| :-: | ---: | ---: | ---: |
| $0$ | $826{,}587{,}321$ | $826{,}587{,}321$ | $0$ |
| $1$ | $7{,}620{,}853$ | $7{,}620{,}854$ | $-1$ |
| $2$ | $239{,}332$ | $239{,}329$ | $+3$ |
| $3$ | $4{,}225$ | $4{,}228$ | $-3$ |
| $4$ | $69$ | $68$ | $+1$ |

Every word of length $13$ and weight $36$ with $\eta_v(w) \ge 4$ also satisfies $\eta_u(w) \ge 4$; the **unique** extra $4$-embedding word for $u$ is
$$w^* := 3132333333333 \qquad (|w^*| = 13,\; \|w^*\| = 36),$$
which embeds $u = 31323323$ at the $4$ starting positions $\{1, 3, 5, 6\}$ (`31323333`, `32333333`, `33333333`, `33333333`) but embeds $v = 31332323$ only at the $3$ starting positions $\{3, 5, 6\}$ (position $1$ fails because $w^*_4 = 2 < 3 = v_4$).

*(Note: $(a, c, b) = (1, 2, 3)$ yields the smallest instance $(31323323, 31332323)$ within the Theorem 1 family $u(a, c, b), v(a, c, b)$ for $1 \le a < c < b$. No global minimality claim over all words of smaller length or weight is asserted here. Because $u(a, c, b)$ and $v(a, c, b)$ are rearrangements of each other, the original Rearrangement Conjecture of Kitaev–Liese–Remmel–Sagan (2009) remains open.)*

---

## 5. Computational Verification (`verify.py`)

Running `.venv/bin/python -B -W error -u targets/pantone-1403.5014-conj-wilf/verify.py` (100% pure stdlib, zero floats, zero `/` operators) independently verifies:
1. **`AST_ZERO_FLOAT_AND_NO_DIV_OK`:** Strict AST self-check confirming zero float literals, zero `float` references, zero float libraries, and zero `/` or `/=` operators.
2. **`AUTOMATON_AND_REDUCED_2X2_PROOF_OK`:** Independently derives the $6$-state automata of $u(a,c,b)$ and $v(a,c,b)$ from the definition, verifies the $6 \to 3$ tail collapse for general $z$, the exact Step 2 elimination equations (4u)–(4v), the Step 3 cyclotomic identity $W_u = W_v$ at $z = -1$, and the identical invertible $2 \times 2$ polynomial system with $\det M^{(2)}(0) = B/C$.
3. **`FULL_6X6_EXACT_POLY_DET_OK`:** Computes exact fraction-free Bareiss determinants of the full $6 \times 6$ matrices $I - z T_u$ and $I - z T_v$ over $\mathbb{Z}[x, A, C, B, z]$, confirming $(\mathrm{num}_u \mathrm{den}_v - \mathrm{num}_v \mathrm{den}_u)|_{z=-1} = 0$ identically and exact divisibility by $-B^{11} x^{13} z^3 (A - C)(B - C)(z + 1)$ with unit constant term.
4. **`LITERAL_AVOIDING_DFA_OK`:** Builds the literal Kitaev–Liese–Remmel–Sagan prefix-matching avoiding-word DFA (zero reliance on clusters) for $(31323323, 31332323)$ ($20$ vs. $19$ states) and $(41424424, 41442424)$, solving via Bareiss elimination over $\mathbb{Z}[x, y]$ to confirm $A_u(x, y, 0) = A_v(x, y, 0)$ identically and cross-checking the Goulden–Jackson identity (1).
5. **`BRUTE_FORCE_CLUSTERS_L8_TO_L13_OK`:** Directly enumerates all shift compositions for $L = 8 \dots 13$ over symbolic $(a < c < b)$, verifying exact equality for $L \le 12$ and exact formula (5) at $L = 13$.
6. **`LITERAL_WORD_COUNTS_L13_W36_OK`:** Directly computes the exact embedding counts over all $\binom{35}{12} = 834{,}451{,}800$ words in $\mathbb{P}^{13}$ of weight $36$ and certifies $w^* = 3132333333333$ as the unique extra $4$-embedding word.

---

## 6. Prior-Art & Citation Audit (Verified Live 2026-12-31)

All references were verified live via CrossRef, OpenAlex single-work endpoints, OpenCitations v2, arXiv (`tools/arxiv_fetch.py`), and web search:
- **Primary source:** J. Pantone & V. Vatter, *"On the Rearrangement Conjecture for Generalized Factor Order Over $\mathbb{P}$"*, `arXiv:1403.5014v2` (v1 2014-03-20, v2 2014-09-11; sole/latest version); *DMTCS* proc. FPSAC 2014 (*"The Rearrangement Conjecture"*), `doi:10.46298/dmtcs.2394`, `HAL hal-01207582` (v1, 2014; no journal VoR). OpenAlex `W2604619812` (merged): `cited_by_count = 5`, `counts_by_year = {2019: 1, 2018: 4}` (**`0` citations in `2020–2026`**). CrossRef `refby = 2` (`update-to: None`); OpenCitations v2: `dmtcs.2394 = 2`, `arXiv:1403.5014 = 0`; Semantic Scholar `ARXIV:1403.5014`: **`7/7` (`next = None`)** (`DOI`: `404`). All **`5/5`** OpenAlex citers and all **`7/7`** Semantic Scholar citers were full-text `.tex` scanned clean:
  1. J. Fidler, D. Glasscock, B. Miceli, J. Pantone & M. Xu, *"Shift equivalence in the generalized factor order"*, *Arch. Math.* **110**(6), 539–547 (2018), `doi:10.1007/s00013-018-1170-4`, `arXiv:1612.09003v1` (OpenAlex `W2567618548`: `cited_by_count = 2`, `counts_by_year = {2019: 1, 2018: 1}`, **`0` in `2020–2026`**; S2 `0/0`; `OCv2 = 0`; leaves Conjecture 1.2 open).
  2. J. Bloom & D. Saracino, *"On criteria for rook equivalence of Ferrers boards"*, *Eur. J. Combin.* **76**, 199–207 (2019), `doi:10.1016/j.ejc.2018.08.006`, `arXiv:1808.04221` (OpenAlex `W2886770328`: `cited_by_count = 2`, `counts_by_year = {2020: 1, 2019: 1}`; S2 `2/2`; unrelated Ferrers-board rook equivalence).
  3. I. Michos & C. Savvidou, *DMTCS* **21**(2), #3 (2019), `doi:10.23638/DMTCS-21-2-3`, `arXiv:1803.08818` (super-strong Wilf equivalence of permutations; unrelated).
  4. D. Hadjiloucas, I. Michos & C. Savvidou, *Electron. J. Combin.* (2018), `doi:10.37236/6808`, `arXiv:1611.04014` (super-strong Wilf equivalence of permutations; unrelated).
  5. T. Dwyer & S. Elizalde, *Adv. in Appl. Math.* (2018), `doi:10.1016/j.aam.2018.04.007`, `arXiv:1801.08262` (consecutive patterns in permutations; unrelated).
  6. S. Elizalde, *"A survey of consecutive patterns in permutations"* (`arXiv:1504.07265`, 2015; explicitly cites Conjecture 1.2 as open).
  7. Preprint duplicate of `arXiv:1612.09003` (FGMPX 2016).
- **Originating paper:** S. Kitaev, J. Liese, J. Remmel & B. E. Sagan, *"Rationality, Irrationality, and Wilf Equivalence in Generalized Factor Order"*, *Electron. J. Combin.* **16**(2), #R22 (2009), `doi:10.37236/88`, `arXiv:0806.3469` (FPSAC 2009 extended abstract `doi:10.46298/dmtcs.2688`; OpenAlex `W2953281255`: `cited_by_count = 10`, **`0` in `2019–2026`**; S2 `18/18 next = None`; `OCv2 = 5`; sole post-2019 S2 citer `arXiv:2102.07269` scanned clean).
- **Cluster method background:** I. P. Goulden & D. M. Jackson, *J. Lond. Math. Soc.* **s2-20**(3), 567–576 (1979), `doi:10.1112/jlms/s2-20.3.567`; S. Elizalde & M. Noy, *Adv. in Appl. Math.* **49**(3–5), 351–374 (2012), `doi:10.1016/j.aam.2012.08.003`.
- **Database, code & web searches:** `zbMATH Open`, `Zenodo`, `Figshare`, `HAL`, `arXiv`, and web searches (`"31323323" OR "31332323"`, `"Wilf-equivalent" "strongly Wilf-equivalent" "generalized factor order" counterexample`): `0` prior counterexamples or resolutions found.
