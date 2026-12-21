# Disproof of $(n \log(1/\epsilon))^{O(k)}$ Minmax Approximation (`arXiv:0806.4344`, Even at $k = 2$)

- **Target:** `targets/hansen-0806.4344-nxkxn-minmax/` (`status: candidate`, `owner: scout-4`).
- **Primary Source:** K. A. Hansen, T. D. Hansen, P. B. Miltersen, and T. B. Sørensen, *"Approximability and Parameterized Complexity of Minmax Values"*, `arXiv:0806.4344` (*WINE 2008*, LNCS 5385, `doi:10.1007/978-3-540-92185-1_74`), §*Conclusions and open problems*, `main.tex` L865–869.
- **Verbatim Open Problem:**
  > *"We leave as an open problem if the minmax value of an $n \times k \times n$ 0-1 game can be approximated within $\epsilon$ in time $(n \log(1/\epsilon))^{O(k)}$."*
  Here Player 1 (the threatened player, $n$ pure strategies) faces Players 2 and 3 (the two "bullies", $k$ and $n$ pure strategies respectively) with Player 1 payoffs $A_{i,j,\ell} \in \{0, 1\}$, and Player 1's minmax value is
  $$v_1^*(A) = \min_{y \in \Delta_k,\; z \in \Delta_n} \;\max_{i \in [n]} \;\sum_{j=1}^k \sum_{\ell=1}^n A_{i,j,\ell}\, y_j\, z_\ell.$$
  (From `main.tex` L860–866, "within $\epsilon$" denotes additive error $\epsilon > 0$; the note below also holds for multiplicative error $(1+\epsilon)$ since $v_1^* \approx \frac{1}{2}$.)
- **Answer:** **NO (assuming $\mathsf{P} \ne \mathsf{NP}$), even for $k = 2$** and $\epsilon = 2^{-O(r)}$ (where $N = O(r^3 + m)$).
- **Non-claims:** This does not rule out $(n/\epsilon)^{O(k)}$ algorithms (already proved in `0806.4344` L859–864), constant-additive approximation for $n \times k \times n$, or $k = 1$ (standard 2-player zero-sum matrix game, in $\mathsf{P}$).
- **Technique Transfer:** Inspired by the 1-parameter bilinear McCormick encoding of Boveroux–Carvalho–Lodi–Louveaux (`arXiv:2610.20422`, Oct 2026, §3.1, adapting Matsui 1996; verified `0` overlap with `0806.4344` in `notes/lit-report-lit-batch-8.md`). We replace Matsui's $p = n^{n^4}$ with a self-contained **base-$5$ McCormick gap lemma** and a **6-copy $\tau = \frac{1}{2}$** exact $\{0, 1\}$ encoding of $\{-3,-2,-1,0,1,2,3\}$ parametric inequalities, making the entire proof completely self-contained from `3-SAT`.

---

## Main Theorem

**Theorem 1.** *There is a deterministic polynomial-time reduction mapping any `3-SAT` instance $\phi$ on $r \ge 1$ variables and $m \ge 1$ clauses to an $N \times 2 \times N$ $0$–$1$ game $A_\phi$ (with Player 1 payoff slices $M_0, M_1 \in \{0, 1\}^{N \times N}$, and Players 2, 3 payoffs identically $0$), where $N = O(r^3 + m)$, together with an explicit rational $\eta^* = 2^{-O(r)}$ (formula in §4) computable in polynomial time, such that:*
1. *If $\phi$ is satisfiable, then $v_1^*(A_\phi) \le \frac{1}{2}$.*
2. *If $\phi$ is unsatisfiable, then $v_1^*(A_\phi) > \frac{1}{2} + \eta^*$.*

*Consequently, setting $\epsilon := \eta^* / 2 = 2^{-O(r)}$, any algorithm approximating the minmax value of an $N \times k \times N$ $0$–$1$ game within additive error $\epsilon$ in time $(N \log(1/\epsilon))^{O(k)}$ decides `3-SAT` in time $(O(r^3 + m) \cdot O(r))^{O(2)} = \mathrm{poly}(r, m)$ at $k = 2$, implying $\mathsf{P} = \mathsf{NP}$.*

*(Note: For $k = 2$, writing $y = (1 - s, s)$ with $s \in [0, 1]$, we have $v_1^*(A_\phi) = \min_{s \in [0, 1],\, z \in \Delta_N} \max_{i \in [N]} ((1 - s) M_0 + s M_1)_i \cdot z$. A multiplicative $(1+\epsilon')$-approximation with $\epsilon' = \eta^*/4$ also separates $\le \frac{1}{2}$ from $> \frac{1}{2} + \eta^*$.)*

---

## Proof

### 1. Self-Contained Base-$5$ McCormick Gap Lemma

Let $\phi$ be a `3-SAT` instance on $r \ge 1$ variables $x_1, \dots, x_r$ and $m \ge 1$ clauses $C_1, \dots, C_m$ (each clause is a disjunction of $3$ literals; repeated literals within a clause are allowed). Set $n := 2r \ge 2$, and introduce variables $u = (u_1, \dots, u_n)$ representing $(x_1, \dots, x_r, \bar{x}_1, \dots, \bar{x}_r)$ and variables $v_{ij}$ for all $1 \le j < i \le n$. Write $C_q = (a_q, b_q, c_q) \in \{1, \dots, n\}^3$. Consider the constraints:
- (C1) $u_i + u_{r+i} = 1$ for $1 \le i \le r$;
- (C2) $u_{a_q} + u_{b_q} + u_{c_q} \ge 1$ for $1 \le q \le m$;
- (C3) $0 \le u_i \le 1$, $0 \le v_{ij} \le 1$, and $v_{ij} \ge u_i + u_j - 1$ for $1 \le j < i \le n$.

Define $W := \sum_{i=1}^n 5^i = \frac{5(5^n - 1)}{4}$ (note $W \ge 30$ since $n \ge 2$) and
$$S(u) := \sum_{i=1}^n 5^i u_i, \qquad V(u, v) := \sum_{i=1}^n 25^i u_i + 2 \sum_{1 \le j < i \le n} 5^{i+j} v_{ij}.$$

**Lemma 1 (Base-$5$ McCormick Gap).** *For all $u \in [0, 1]^n$ and all $v_{ij} \ge \max(0, u_i + u_j - 1)$ ($1 \le j < i \le n$), writing $e_i := u_i(1 - u_i) \ge 0$,*
$$V(u, v) - S(u)^2 \ge \frac{1}{2} \sum_{i=1}^n 25^i e_i \ge 0.$$

*Proof.* First observe that for all $a, b \in [0, 1]$,
$$ab - \max(0, a + b - 1) \le a(1 - a).$$
Indeed, if $a + b \le 1$, then $b \le 1 - a$, so $ab - 0 \le a(1 - a)$; if $a + b > 1$, then $1 - b < a$, so $ab - (a + b - 1) = (1 - a)(1 - b) \le (1 - a)a$.

Expanding $S(u)^2 = \sum_{i=1}^n 25^i u_i^2 + 2 \sum_{1 \le j < i \le n} 5^{i+j} u_i u_j$ gives
$$V(u, v) - S(u)^2 = \sum_{i=1}^n 25^i e_i - 2 \sum_{i=1}^n \sum_{j=1}^{i-1} 5^{i+j} (u_i u_j - v_{ij}) \ge \sum_{i=1}^n 25^i e_i \left(1 - 2 \sum_{d=1}^{i-1} 5^{-d}\right).$$
Since $\sum_{d=1}^{i-1} 5^{-d} < \sum_{d=1}^\infty 5^{-d} = \frac{1}{4}$, the factor satisfies $1 - 2 \cdot \frac{1}{4} = \frac{1}{2}$ for every $i \ge 1$. $\square$

**Corollary 2 (Robust SAT/UNSAT Gap).** *For $\delta \in [0, \frac{1}{1000 W^2}]$ ($n \ge 2$), consider the perturbed system:*
- *$\mathrm{(C1_\delta)}$: $|u_i + u_{r+i} - 1| \le \delta$ ($1 \le i \le r$);*
- *$\mathrm{(C2_\delta)}$: $u_{a_q} + u_{b_q} + u_{c_q} \ge 1 - \delta$ ($1 \le q \le m$);*
- *$\mathrm{(C3_\delta)}$: $-\delta \le u_i \le 1 + \delta$, $v_{ij} \ge -\delta$, and $v_{ij} \ge u_i + u_j - 1 - \delta$ ($1 \le j < i \le n$);*
- *$\mathrm{(C4_\delta)}$: $s \in [0, 1]$, $|S(u) - W s| \le \delta W$, and $V(u, v) - W s \cdot S(u) \le \delta W^2$.*

*Then:*
1. *If $\phi$ is satisfiable, $\mathrm{(C1_0)}$–$\mathrm{(C4_0)}$ admit an exact solution with $u \in \{0, 1\}^n$, $v_{ij} = u_i u_j$, $s = S(u)/W \in [0, 1]$, and $V(u, v) - W s \cdot S(u) = 0$.*
2. *If $\phi$ is unsatisfiable, $\mathrm{(C1_\delta)}$–$\mathrm{(C4_\delta)}$ have no solution for $\delta \le \frac{1}{1000 W^2}$.*

*Proof.* (1) Immediate since $u_i^2 = u_i$ implies $V(u, v) = S(u)^2 = W s \cdot S(u)$.

For (2), suppose $(u, v, s)$ solves $\mathrm{(C1_\delta)}$–$\mathrm{(C4_\delta)}$. Clamp $u'_i := \min(1, \max(0, u_i)) \in [0, 1]$, so $|u_i - u'_i| \le \delta$, and define $v'_{ij} := \max(0, u'_i + u'_j - 1)$. Check $v_{ij} \ge v'_{ij} - 3\delta$: if $v'_{ij} = 0$, then $v_{ij} \ge -\delta \ge -3\delta$; if $v'_{ij} = u'_i + u'_j - 1$, then $v_{ij} \ge u_i + u_j - 1 - \delta \ge (u'_i - \delta) + (u'_j - \delta) - 1 - \delta = v'_{ij} - 3\delta$.

Since $\sum_{i=1}^n 5^i = W$ and $\sum_{i=1}^n 25^i + 2\sum_{1\le j<i\le n} 5^{i+j} = W^2$, we have $|S(u) - S(u')| \le W\delta$ and $V(u, v) \ge V(u', v') - 3 W^2 \delta$. Next, we show $W s \cdot S(u) - S(u')^2 \le 5 W^2 \delta$:
- If $S(u) < 0$, then since $W > 0$ and $s \ge 0$, we have $W s \cdot S(u) - S(u')^2 \le 0 \le 5 W^2 \delta$.
- If $S(u) \ge 0$, then $0 \le S(u) \le S(u') + W\delta$ and $0 \le W s \le S(u) + W\delta \le S(u') + 2 W\delta$. Since $0 \le S(u') \le W$ and $\delta \le 1$,
  $$W s \cdot S(u) \le (S(u') + 2W\delta)(S(u') + W\delta) = S(u')^2 + 3 W\delta S(u') + 2 W^2 \delta^2 \le S(u')^2 + 5 W^2 \delta.$$

Combining with $V(u, v) - W s \cdot S(u) \le \delta W^2$ yields
$$V(u', v') - S(u')^2 \le V(u, v) + 3 W^2 \delta - (W s \cdot S(u) - 5 W^2 \delta) \le 9 W^2 \delta \le \frac{9}{1000} < 1.$$

On the other hand, we have $|u'_i + u'_{r+i} - 1| \le 3\delta < \frac{1}{4}$ for all $1 \le i \le r$, and $u'_{a_q} + u'_{b_q} + u'_{c_q} \ge 1 - 4\delta > \frac{3}{4}$ for all $1 \le q \le m$ (since $W \ge 30$). If every $u'_i$ belonged to $[0, \frac{1}{4}) \cup (\frac{3}{4}, 1]$, rounding $\tilde{u}_i := 0$ if $u'_i < \frac{1}{4}$ and $\tilde{u}_i := 1$ if $u'_i > \frac{3}{4}$ would satisfy $\tilde{u}_i + \tilde{u}_{r+i} = 1$ (two values $< \frac{1}{4}$ sum to $< \frac{1}{2}$, and two values $> \frac{3}{4}$ sum to $> \frac{3}{2}$) and $\tilde{u}_{a_q} + \tilde{u}_{b_q} + \tilde{u}_{c_q} \ge 1$ (three values $< \frac{1}{4}$ sum to $< \frac{3}{4}$), yielding a satisfying assignment of $\phi$ — contradiction! Thus some $i \in \{1, \dots, n\}$ satisfies $u'_i \in [\frac{1}{4}, \frac{3}{4}]$, so $e_i = u'_i(1 - u'_i) \ge \frac{3}{16}$, and Lemma 1 gives
$$V(u', v') - S(u')^2 \ge \frac{1}{2} \cdot 25^1 \cdot \frac{3}{16} = \frac{75}{32} > 1,$$
a contradiction. $\square$

---

### 2. Six-Copy $\{0, 1\}$ Encoding of $\{-3, -2, -1, 0, 1, 2, 3\}$ Parametric Constraints

Given $R \ge 1$ nonnegative variables $z = (z_1, \dots, z_R)$ and a finite family of pairs $(c^{(0)}, c^{(1)}) \in \{-3, -2, -1, 0, 1, 2, 3\}^R \times \{-3, -2, -1, 0, 1, 2, 3\}^R$, introduce $6$ copies $z^{(1)}, \dots, z^{(6)}$ forming a vector $\mathbf{z} \in \Delta_{6R}$. Construct $\{0, 1\}$-rows of length $6R$ for $(M_0, M_1)$ as follows:
1. **Copy-sum rows ($\binom{6}{3} = 20$ rows, identical in $M_0, M_1$):** For each $3$-element subset $T \subset \{1, \dots, 6\}$, put $1$ on all entries $z^{(a)}_j$ with $a \in T$ and $0$ elsewhere.
2. **Twin-equality rows ($6R$ rows, identical in $M_0, M_1$):** For each $a \in \{1, \dots, 6\}$ (taking copy indices modulo $6$ in $\{1, \dots, 6\}$) and each $j \in \{1, \dots, R\}$, put $1$ on $\{z^{(a)}_j\} \cup \{z^{(a+1)}_k : k \ne j\} \cup \{z^{(a+2)}_k : 1\le k\le R\} \cup \{z^{(a+3)}_k : 1\le k\le R\}$ and $0$ elsewhere.
3. **Constraint rows:** For each pair $(c^{(0)}, c^{(1)})$, put row $r(c^{(0)})$ in $M_0$ and row $r(c^{(1)})$ in $M_1$, where $r(c)$ puts $1$ on $z^{(1)}_j, \dots, z^{(c_j + 3)}_j$ (exactly $c_j + 3 \in \{0, \dots, 6\}$ copies of variable $j$) and $0$ elsewhere.

**Lemma 3 (6-Copy Exactness and Stability).** *Let $\eta \ge 0$, and suppose $\mathbf{z} \in \Delta_{6R}$ and $s \in [0, 1]$ satisfy $((1 - s) M_0 + s M_1)\mathbf{z} \le (\frac{1}{2} + \eta)\mathbf{1}$. Put $S_a := \sum_{j=1}^R z^{(a)}_j$ and $z_j := z^{(1)}_j$. Then:*
1. *$|S_a - \frac{1}{6}| \le 2\eta$ for all $a \in \{1, \dots, 6\}$.*
2. *$|z^{(a)}_j - z_j| \le 35\eta$ for all $a \in \{1, \dots, 6\}$ and $j \in \{1, \dots, R\}$.*
3. *For every encoded constraint $(c^{(0)}, c^{(1)})$,*
   $$\big((1 - s) c^{(0)} + s c^{(1)}\big) \cdot z \le (7 + 210 R)\eta.$$
*Conversely, if $z \in \mathbb{R}_{\ge 0}^R$ satisfies $\sum_{j=1}^R z_j = \frac{1}{6}$ and $((1-s)c^{(0)} + s c^{(1)})\cdot z \le 0$ for every constraint, then setting $z^{(1)} = \dots = z^{(6)} = z$ satisfies $\mathbf{z} \in \Delta_{6R}$ and $((1-s)M_0 + sM_1)\mathbf{z} \le \frac{1}{2}\mathbf{1}$ identically.*

*Proof.* (1) For any distinct $a, b \in \{1, \dots, 6\}$, choose a $2$-element subset $U \subset \{1, \dots, 6\} \setminus \{a, b\}$. From the rows for $\{b\} \cup U$ and $\{1, \dots, 6\} \setminus (\{a\} \cup U)$ (together with $\sum_{c=1}^6 S_c = 1$), we obtain $S_b + \sum_{u\in U} S_u \le \frac{1}{2} + \eta$ and $S_a + \sum_{u\in U} S_u \ge \frac{1}{2} - \eta$, hence $S_b - S_a \le 2\eta$. By symmetry $|S_a - S_b| \le 2\eta$. Summing over $b \in \{1, \dots, 6\}$ yields $|6 S_a - 1| \le 5 \cdot 2\eta = 10\eta$, so $|S_a - \frac{1}{6}| \le \frac{5}{3}\eta \le 2\eta$.

(2) Row $(a, j)$ gives $z^{(a)}_j - z^{(a+1)}_j + S_{a+1} + S_{a+2} + S_{a+3} \le \frac{1}{2} + \eta$. By (1), $S_{a+1} + S_{a+2} + S_{a+3} \ge \frac{1}{2} - 6\eta$, so $z^{(a)}_j - z^{(a+1)}_j \le 7\eta$. For any $a \in \{2, \dots, 6\}$, telescoping forward from $1$ to $a$ gives $z^{(1)}_j - z^{(a)}_j \le (a - 1) \cdot 7\eta \le 35\eta$, and telescoping forward from $a$ to $1$ gives $z^{(a)}_j - z^{(1)}_j \le (7 - a) \cdot 7\eta \le 35\eta$.

(3) For any $c \in \{-3, \dots, 3\}^R$,
$$r(c) \cdot \mathbf{z} = \sum_{j=1}^R \sum_{a=1}^{c_j + 3} z^{(a)}_j = 3 S_1 + c \cdot z + \sum_{j=1}^R \sum_{a=1}^{c_j + 3} (z^{(a)}_j - z_j).$$
Since $3 S_1 \ge \frac{1}{2} - 6\eta$ and the double sum contains at most $6R$ terms each of absolute value at most $35\eta$, we get $r(c) \cdot \mathbf{z} \ge \frac{1}{2} - (6 + 210 R)\eta + c \cdot z$. Taking the convex combination $(1 - s) r(c^{(0)}) + s r(c^{(1)})$ and applying the upper bound $\frac{1}{2} + \eta$ gives $((1 - s) c^{(0)} + s c^{(1)}) \cdot z \le (7 + 210 R)\eta$.

The converse is immediate: all copy-sum rows evaluate to $3 \cdot \frac{1}{6} = \frac{1}{2}$, all twin-equality rows evaluate to $\frac{1}{2}$, and each constraint row evaluates to $\frac{1}{2} + ((1-s)c^{(0)} + s c^{(1)})\cdot z \le \frac{1}{2}$. $\square$

---

### 3. Binary Ladders and Construction of $M_0, M_1 \in \{0, 1\}^{N \times N}$

Set $L := \lceil \log_2(2 W^2) \rceil$ (so $2^L \ge 2 W^2$ and $2^{L+1} > 2 W^2$, with $L = O(n)$). Let $K := n + \binom{n}{2}$ be the number of base variables $a \in \{u_1, \dots, u_n\} \cup \{v_{ij} : 1 \le j < i \le n\}$. Set
$$M := L + \lceil \log_2(24 K) \rceil + 2, \qquad w_0^* := \frac{1}{24 \cdot 2^M}.$$
Note $M \ge L + 2 > L$ and $K \cdot 2^{L+1} \cdot w_0^* \le \frac{K \cdot 2^{L+1}}{24 \cdot 96 K 2^L} = \frac{1}{1152} < \frac{1}{12}$.

Let $z \in \mathbb{R}_{\ge 0}^R$ consist of:
- **Halving ladder:** $d_0, d_1, \dots, d_M$ ($M + 1$ variables; write $w_0 := d_M$);
- **Doubling ladders:** for each base variable $a$, variables $a_0, a_1, \dots, a_L$ ($K(L + 1)$ variables);
- **Slack variable:** $\sigma$ ($1$ variable).

Thus $R = M + K(L + 1) + 2 = O(r^3)$. Add the following constraints (all entries in $\{-3, -2, -1, 0, 1, 2, 3\}$):
1. **Anchor $d_0 = \frac{1}{24}$** (2 identical-in-$(M_0, M_1)$ rows):
   $$3 d_0 - \sum_{j \ne d_0} z_j \le 0, \qquad \sum_{j \ne d_0} z_j - 3 d_0 \le 0.$$
2. **Halving ladder** ($2M$ rows, $1 \le \ell \le M$):
   $$2 d_\ell - d_{\ell-1} \le 0, \qquad d_{\ell-1} - 2 d_\ell \le 0.$$
3. **Doubling ladders** ($2KL$ rows, each base variable $a$ and $1 \le \ell \le L$):
   $$a_\ell - 2 a_{\ell-1} \le 0, \qquad 2 a_{\ell-1} - a_\ell \le 0.$$
4. **Scaled $\mathrm{(C1)}$–$\mathrm{(C3)}$** ($2r + m + n + \binom{n}{2}$ rows):
   - $u_{i,0} + u_{r+i,0} - w_0 \le 0$ and $w_0 - u_{i,0} - u_{r+i,0} \le 0$ ($1 \le i \le r$);
   - $w_0 - u_{a_q,0} - u_{b_q,0} - u_{c_q,0} \le 0$ ($1 \le q \le m$; repeated literals yield coefficient $-2$ or $-3$, still in $\{-3,\dots,3\}$);
   - $u_{i,0} - w_0 \le 0$ ($1 \le i \le n$), and $u_{i,0} + u_{j,0} - w_0 - v_{ij,0} \le 0$ ($1 \le j < i \le n$). (Nonnegativity $u_{i,0}, v_{ij,0} \ge 0$ is automatic from $z \ge 0$.)
5. **Scaled $\mathrm{(C4)}$** (3 parametric rows with all coefficients strictly in $\{-1, 0, 1\}$):
   Every integer coefficient appearing below has magnitude strictly less than $2^{L+1}$:
   - $5^i \le W < 2^L$ and $25^i \le W^2 < 2^L$ ($1 \le i \le n$),
   - $-W^2 < 25^i - W \cdot 5^i \le 0$ ($1 \le i \le n$),
   - $2 \cdot 5^{i+j} < W^2 < 2^L$ ($1 \le j < i \le n$),
   - $W < W^2 < 2^L$.

   Define coefficient vectors using the exact signed binary expansion of each integer over the disjoint ladder variables:
   - $\mathrm{bin}_S$: expands $\sum_{i=1}^n 5^i u_{i,0}$ over $\{u_{i,\ell}\}$;
   - $\mathrm{bin}_V$: expands $\sum_{i=1}^n 25^i u_{i,0} + 2\sum_{j<i} 5^{i+j} v_{ij,0}$ over $\{u_{i,\ell}, v_{ij,\ell}\}$;
   - $\mathrm{bin}_{V-WS}$: expands $\sum_{i=1}^n (25^i - W \cdot 5^i) u_{i,0} + 2\sum_{j<i} 5^{i+j} v_{ij,0}$ over $\{u_{i,\ell}, v_{ij,\ell}\}$;
   - $\mathrm{bin}_{W w_0}$: expands $W d_M$ over $\{d_{M-\ell} : 0 \le \ell \le L\}$ (valid since $M > L$).

   Because $\mathrm{bin}_S$ and $\mathrm{bin}_{W w_0}$ use disjoint variables, all combined vectors lie in $\{-1, 0, 1\}^R$. Add the 3 parametric rows $(c^{(0)}, c^{(1)})$:
   - $(\mathrm{bin}_S,\; \mathrm{bin}_S - \mathrm{bin}_{W w_0})$ (encodes $S - W s w_0 \le 0$);
   - $(-\mathrm{bin}_S,\; \mathrm{bin}_{W w_0} - \mathrm{bin}_S)$ (encodes $W s w_0 - S \le 0$);
   - $(\mathrm{bin}_V,\; \mathrm{bin}_{V - WS})$ (encodes $V - W s S \le 0$).

Let $N$ be the total number of rows:
$$N = 20 + 6R + 2 + 2M + 2KL + 2r + m + n + \binom{n}{2} + 3 = O(r^3 + m) > 6R.$$
Duplicate column $0$ (copying its exact entries in both $M_0$ and $M_1$) exactly $N - 6R$ times to obtain square matrices $M_0, M_1 \in \{0, 1\}^{N \times N}$. Because duplicate columns produce identical payoffs for every row $i$, merging their probabilities onto column $0$ preserves the minmax value $v_1^*(A_\phi)$ identically. Every matrix entry is in $\{0, 1\}$, and $M_0, M_1$ are constructed in deterministic time $\mathrm{poly}(N) = \mathrm{poly}(r, m)$.

---

### 4. Exact Threshold $\eta^*$ and Completion of Proof

Define
$$\eta^* := \frac{1}{192{,}000 (K + 1) (7 + 210 R) W^2 \cdot 2^{L + M}}.$$
Since $W < 2 \cdot 5^n$, $L, M = O(n)$, and $K, R = O(n^3)$, we have $\log_2(1/\eta^*) = O(n) = O(r)$, so $\eta^*$ and $\epsilon = \eta^*/2$ have polynomial bit-length.

**SAT case ($v_1^*(A_\phi) \le \frac{1}{2}$).** If $\phi$ has a satisfying assignment $x \in \{0, 1\}^r$, set $u = (x, 1-x) \in \{0, 1\}^n$, $v_{ij} = u_i u_j$, and $s = S(u)/W \in [0, 1]$. Set $d_\ell := \frac{1}{24 \cdot 2^\ell}$ ($0 \le \ell \le M$), $a_\ell := 2^\ell a w_0^*$ for every base variable $a \in \{u_i, v_{ij}\}$ ($0 \le \ell \le L$), and
$$\sigma := \frac{1}{6} - \sum_{\ell=0}^M d_\ell - \sum_a \sum_{\ell=0}^L a_\ell.$$
Since $\sum_{\ell=0}^M d_\ell < \frac{1}{12}$ and $\sum_a \sum_{\ell=0}^L a_\ell \le K \cdot 2^{L+1} w_0^* < \frac{1}{12}$, we have $\sigma > 0$, $z \in \mathbb{R}_{\ge 0}^R$, and $\sum_{j=1}^R z_j = \frac{1}{6}$. All constraints (1)–(5) hold with $\le 0$ (for (5), $S(u) = W s$ and $V(u, v) = S(u)^2 = W s S(u)$). By Lemma 3, setting $\mathbf{z} = (z, z, z, z, z, z, 0, \dots, 0) \in \Delta_N$ and $y = (1 - s, s) \in \Delta_2$ gives $((1-s)M_0 + sM_1)\mathbf{z} \le \frac{1}{2}\mathbf{1}$, so $v_1^*(A_\phi) \le \frac{1}{2}$.

**UNSAT case ($v_1^*(A_\phi) > \frac{1}{2} + \eta^*$).** Suppose for contradiction that $v_1^*(A_\phi) \le \frac{1}{2} + \eta^*$. By compactness, some $s \in [0, 1]$ and $\mathbf{z}' \in \Delta_N$ satisfy $((1-s)M_0 + sM_1)\mathbf{z}' \le (\frac{1}{2} + \eta^*)\mathbf{1}$. Merging the $N - 6R$ duplicate columns into column $0$ yields $\mathbf{z} \in \Delta_{6R}$ satisfying the same inequality on the original $6R$ columns. Let $\tau_0 := (7 + 210 R)\eta^*$. Note that $\tau_0 \le \frac{1}{192{,}000 (K+1) W^2 \cdot 2^{L+M}} \le \frac{1}{48 \cdot 2^M} = \frac{1}{2} w_0^*$.

By Lemma 3:
- **Anchor:** $3 d_0 - (S_1 - d_0) \le \tau_0$ and $(S_1 - d_0) - 3 d_0 \le \tau_0$, so $|4 d_0 - \frac{1}{6}| \le \tau_0 + 2\eta^* \le 2\tau_0$, giving $|d_0 - \frac{1}{24}| \le \frac{1}{2}\tau_0 \le \tau_0$.
- **Halving ladder:** $|2 d_\ell - d_{\ell-1}| \le \tau_0$ gives $|d_\ell - \frac{1}{2} d_{\ell-1}| \le \frac{1}{2}\tau_0$. By induction on $\ell$, $|d_\ell - \frac{1}{24\cdot 2^\ell}| \le \tau_0$ for all $0 \le \ell \le M$ (base $\ell=0$ holds; step: $\frac{1}{2}\tau_0 + \frac{1}{2}\tau_0 = \tau_0$). In particular, $|w_0 - w_0^*| \le \tau_0$, so $w_0 \ge \frac{1}{2} w_0^* = \frac{1}{48 \cdot 2^M} > 0$, and for every $0 \le \ell \le L$,
  $$|d_{M-\ell} - 2^\ell w_0| \le |d_{M-\ell} - 2^\ell w_0^*| + 2^\ell |w_0^* - w_0| \le (2^\ell + 1)\tau_0 \le 2^{\ell+1}\tau_0.$$
- **Doubling ladders:** $|a_\ell - 2 a_{\ell-1}| \le \tau_0$. By induction on $\ell$, $|a_\ell - 2^\ell a_0| \le (2^\ell - 1)\tau_0 < 2^\ell \tau_0$ for all $0 \le \ell \le L$ (base $\ell=0$: $0$; step: $\tau_0 + 2(2^{\ell-1} - 1)\tau_0 = (2^\ell - 1)\tau_0$).
- **Scaled solution:** Set $\hat{u}_i := u_{i,0} / w_0 \ge 0$ and $\hat{v}_{ij} := v_{ij,0} / w_0 \ge 0$.
  - From (4) divided by $w_0 \ge \frac{1}{48 \cdot 2^M}$, $\mathrm{(C1_\delta)}$–$\mathrm{(C3_\delta)}$ hold with error $\le 48 \cdot 2^M \tau_0 \le 192(K+1)2^{L+M}\tau_0 \le \delta := \frac{1}{1000 W^2}$.
  - From (5), $\mathrm{bin}_S$ approximates $\sum_i 5^i u_{i,0} = w_0 S(\hat{u})$ within $n \sum_{\ell=0}^L 2^\ell \tau_0 < n \cdot 2^{L+1} \tau_0$; $\mathrm{bin}_{W w_0}$ approximates $W w_0$ within $\sum_{\ell=0}^L 2^{\ell+1} \tau_0 < 2^{L+2} \tau_0$; $\mathrm{bin}_V$ and $\mathrm{bin}_{V-WS}$ approximate $w_0 V(\hat{u}, \hat{v})$ and $w_0(V(\hat{u},\hat{v}) - W S(\hat{u}))$ within $K \sum_{\ell=0}^L 2^\ell \tau_0 < K \cdot 2^{L+1}\tau_0$. Including the Lemma 3 slack $\tau_0$, each of the 3 rows in (5) has total error at most
    $$\tau_0 + (n + 2) 2^{L+1} \tau_0 \le (K + 1) 2^{L+2} \tau_0$$
    (since $n \ge 2 \implies K = n + \binom{n}{2} \ge n + 1 \implies n + 2 \le K + 1$, and $1 + (K+1)2^{L+1} \le (K+1)2^{L+2}$).
  - Dividing by $w_0 \ge \frac{1}{48 \cdot 2^M}$ gives $|S(\hat{u}) - W s| \le 192(K+1)2^{L+M}\tau_0 \le \delta \le \delta W$ and $V(\hat{u}, \hat{v}) - W s \cdot S(\hat{u}) \le 192(K+1)2^{L+M}\tau_0 \le \delta \le \delta W^2$.

Hence $(\hat{u}, \hat{v}, s)$ satisfies $\mathrm{(C1_\delta)}$–$\mathrm{(C4_\delta)}$ with $\delta = \frac{1}{1000 W^2}$. By Corollary 2, $\phi$ is satisfiable — contradiction! Thus $v_1^*(A_\phi) > \frac{1}{2} + \eta^*$ whenever $\phi$ is unsatisfiable. $\blacksquare$

---

## Verification

Run:
```bash
.venv/bin/python -B -W error -u targets/hansen-0806.4344-nxkxn-minmax/verify.py
```
(Exact zero-float, zero-complex, zero-`ast.Div`, zero-`ast.Pow` verification of Lemma 1, Corollary 2 constants, Lemma 3 exactness & error chain, full square $N \times N$ $\{0, 1\}$ construction of $M_0, M_1$, and exact `Fraction` SAT feasibility $((1-s)M_0 + sM_1)\mathbf{z} \le \frac{1}{2}\mathbf{1}$; exits `0` and prints `PASS`.)
