# Refutation of the Polynomial Length Property for $BA_2$ and of Tesson–Thérien Conjecture 4

## 1. Exact Primary Statement

From Pascal Tesson and Denis Thérien, *"The Computing Power of Programs over Finite Monoids"*, Electronic Colloquium on Computational Complexity (`ECCC`) Report `TR01-005` (2001, 14 pp.; journal version: *Journal of Automata, Languages and Combinatorics* **7**(2):247–258, 2002, `DOI:10.25596/jalc-2002-247`):

- **Definitions (`TR01-005`, Section 2.1, p. 3 & Section 2.2, pp. 4–5):**
  - The 6-element aperiodic Brandt inverse monoid is $BA_2 = \{1, a, b, ab, ba, 0\}$ with multiplication table (`TR01-005`, p. 3, Fig. 1):
    $$a^2 = b^2 = a \cdot ab = ab \cdot b = b \cdot ba = ba \cdot a = ab \cdot ba = ba \cdot ab = 0,$$
    $$a \cdot ba = ab \cdot a = a, \qquad b \cdot ab = ba \cdot b = b, \qquad (ab)^2 = ab, \qquad (ba)^2 = ba,$$
    with $1$ the two-sided identity and $0$ the two-sided zero.
  - For a finite alphabet $A$, an **$N$-input $M$-program of length $s$** is a sequence of instructions $\phi = (i_1, f_1)\cdots(i_s, f_s)$ with $i_j \in \{1, \dots, N\}$ and $f_j : A \to M$, together with an accepting subset $F \subseteq M$. On input $z = z_1 \cdots z_N \in A^N$, it evaluates to $\phi(z) = f_1(z_{i_1}) \cdots f_s(z_{i_s}) \in M$ and accepts $L(\phi) = \{z \in A^N : \phi(z) \in F\}$.
  - $M$ is **universal** if for every $N$ and every $L \subseteq A^N$, some $N$-input $M$-program recognizes $L$.
  - $M$ has the **polynomial length property (PLP)** if there is a constant $k$ such that for each $N$ and for every $N$-input $M$-program $\phi$, there exists an equivalent $N$-input $M$-program $\psi$ of length $N^k$ (equivalently, of length at most $N^k$, since any program can be padded with identity instructions $(1, c \mapsto 1)$ without changing its output).

- **Conjecture 4 (`TR01-005`, Section 2.2, p. 5):**
  > *"A monoid $M$ has the polynomial length property iff it is not universal"*

- **Concrete Open Problem for $BA_2$ (`TR01-005`, Section 4, p. 9 & Section 5, p. 12):**
  > *"We can show that $BA_2$ is not universal, but we are so far unable to prove that it has the PLP."* (`TR01-005`, p. 9, immediately above Lemma 13)
  > *"An important step would be to show that $BA_2$ for instance does have the PLP but it is unclear how or even if the proof of our theorem can help in achieving such a goal."* (`TR01-005`, Section 5, p. 12)

---

## 2. Main Result

We refute the Polynomial Length Property for $BA_2$ (with an explicit exponential length gap) over the binary alphabet $A = \{0, 1\}$, and thereby refute Conjecture 4, the conjectured variety characterization (`TR01-005`, pp. 6, 12), and closure of the PLP under division (`TR01-005`, pp. 5, 6, 10).

> **Theorem 1 (Exponential Lower Bound for $BA_2$-Programs).**
> For every integer $m \ge 4$, let $n := 4 + 2m$ and $N := 2n = 4m + 8$. There exists an explicit language $M_m = L_m \times L_m \subseteq \{0, 1\}^N$ such that:
> 1. $M_m$ is recognized by an explicit $N$-input $BA_2$-program $\Phi_m$ of length $2^{m+4}$ (with accepting subset $F = \{1, ab\}$).
> 2. Every $N$-input $BA_2$-program $\psi$ recognizing $M_m$ (over **any** accepting subset $F_\psi \subseteq BA_2$) has length at least
>    $$|\psi| \ge 2^m = 2^{(N - 8)/4}.$$
> By padding with $r \in \{0, 1, 2, 3\}$ dummy unused variables, for every $N \ge 24$ there exists an $N$-input $BA_2$-recognizable language requiring $BA_2$-program length at least $2^{\lfloor (N-8)/4 \rfloor}$. (Remark: direct evaluation shows $|L_m| < 2^{n-3}$ already holds for $m = 2, 3$, extending the bound down to $N \ge 16$.)

> **Corollary 1 ($BA_2$ Lacks PLP).**
> The 6-element aperiodic Brandt inverse monoid $BA_2$ does **not** have the polynomial length property (nor any subexponential length bound $2^{o(N)}$), over $A = \{0, 1\}$ and hence over every finite alphabet $|A| \ge 2$. (For any $|A| \ge 2$ with distinct letters $a_0, a_1 \in A$, extending each instruction $f_j : \{0, 1\} \to BA_2$ of $\Phi_m$ to $\hat{f}_j(a_1) := f_j(1)$ and $\hat{f}_j(c) := f_j(0)$ for $c \ne a_1$ yields an $N$-input $BA_2$-program over $A$, while restricting any equivalent $BA_2$-program over $A$ back to $\{a_0, a_1\}^N \cong \{0, 1\}^N$ preserves length and recognizes $M_m$, hence has length $\ge 2^m$.)

> **Corollary 2 (Refutation of Conjecture 4 and Variety Conjecture).**
> $BA_2$ is non-universal (`TR01-005`, Lemma 13, p. 9; proved self-containedly in Lemma 6 below). Moreover, $BA_2$ is aperiodic ($x^3 = x^2$ for all $x \in BA_2$, so every subgroup is trivial and hence nilpotent, giving $BA_2 \in \mathbf{M}_{\mathbf{nil}}$) and $BA_2 \prec U_1 \circ C_2$ (Lemma 7) with $U_1 \in \mathbf{J_1} \subseteq \mathbf{DA}$ and $C_2 \in \mathbf{G_2} \subseteq \mathbf{G}$, so $BA_2 \in \mathbf{J_1} * \mathbf{G_2} \subseteq (\mathbf{DA} * \mathbf{G}) \cap \mathbf{M}_{\mathbf{nil}}$. Yet $BA_2$ does not have the PLP. Hence **Conjecture 4** (`TR01-005`, p. 5) and the conjectured characterization $\mathrm{PLP} = (\mathbf{DA} * \mathbf{G}) \cap \mathbf{M}_{\mathbf{nil}}$ (`TR01-005`, pp. 6, 12) are **false**.

> **Corollary 3 (Non-Closure of PLP under Division).**
> By `TR01-005` Theorem 14 (p. 10), the wreath product $U_1 \circ C_2$ has the PLP, whereas $BA_2$ divides $U_1 \circ C_2$ (explicitly verified in Lemma 7 below) and lacks the PLP. Hence the class of finite monoids with the PLP is **not** closed under division and does **not** form a pseudovariety (answering `TR01-005`, pp. 5, 6, 10).

---

## 3. Complete Self-Contained Proof

Throughout, we fix $A = \{0, 1\}$. For any integer vector $w = (w_1, \dots, w_d) \in \mathbb{Z}^d$, $\|w\|_1 := \sum_{i=1}^d |w_i|$.

### Lemma 1 (Pure-Literal Normal Form and Prefix-Sum Characterization of $BA_2$)
Let $\psi = (i_1, f_1)\cdots(i_L, f_L)$ be any $d$-input $BA_2$-program of length $L \ge 0$ over $\{0, 1\}^d$. Then there exists an equivalent $d$-input $BA_2$-program $\tilde{\psi} = (j_1, g_1)\cdots(j_T, g_T)$ of length $T \le 4L$ computing the **exact same function** $\tilde{\psi}(z) = \psi(z)$ for every $z \in \{0, 1\}^d$, such that every instruction $(j_t, g_t)$ is a **pure-literal instruction** of one of the four forms:
- $(r, 0 \mapsto 1, 1 \mapsto a)$ (signed literal $+z_r$),
- $(r, 0 \mapsto 1, 1 \mapsto b)$ (signed literal $-z_r$),
- $(r, 0 \mapsto a, 1 \mapsto 1)$ (signed literal $+(1 - z_r) = -z_r + 1$),
- $(r, 0 \mapsto b, 1 \mapsto 1)$ (signed literal $-(1 - z_r) = +z_r - 1$).

Define $\sigma : \{1, a, b\} \to \{0, +1, -1\}$ by $\sigma(1) = 0, \sigma(a) = +1, \sigma(b) = -1$, and for each $t \in \{0, 1, \dots, T\}$ define the running prefix sum
$$P_t(z) := \sum_{s=1}^t \sigma\big(g_s(z_{j_s})\big) = w_t \cdot z + c_t \qquad (w_t \in \mathbb{Z}^d,\; c_t \in \mathbb{Z}),$$
with $P_0(z) \equiv 0$. Then:
1. For every $t \in \{0, 1, \dots, T\}$, $\|w_t\|_1 \le t \le 4L$.
2. For every $z \in \{0, 1\}^d$, the evaluation $\psi(z) = \tilde{\psi}(z) \in BA_2$ is uniquely determined by $(P_0(z), \dots, P_T(z))$ as follows:
   - $\psi(z) = 1 \iff g_s(z_{j_s}) = 1$ for all $s \in \{1, \dots, T\}$;
   - $\psi(z) = a \iff (\exists s : g_s(z_{j_s}) \ne 1) \land (\forall t : 0 \le P_t(z) \le 1) \land P_T(z) = 1$;
   - $\psi(z) = ab \iff (\exists s : g_s(z_{j_s}) \ne 1) \land (\forall t : 0 \le P_t(z) \le 1) \land P_T(z) = 0$;
   - $\psi(z) = b \iff (\exists s : g_s(z_{j_s}) \ne 1) \land (\forall t : -1 \le P_t(z) \le 0) \land P_T(z) = -1$;
   - $\psi(z) = ba \iff (\exists s : g_s(z_{j_s}) \ne 1) \land (\forall t : -1 \le P_t(z) \le 0) \land P_T(z) = 0$;
   - $\psi(z) = 0$ otherwise.

**Proof.**
Every element $m \in BA_2$ factors as a product of two elements of $\{1, a, b\}$:
$$1 = 1\cdot 1, \quad a = a\cdot 1, \quad b = b\cdot 1, \quad ab = a\cdot b, \quad ba = b\cdot a, \quad 0 = a\cdot a.$$
Given any instruction $(r, f)$ with $f(0) = p_1 p_2$ and $f(1) = q_1 q_2$ ($p_1, p_2, q_1, q_2 \in \{1, a, b\}$), replace $(r, f)$ by the two instructions $(r, 0 \mapsto p_1, 1 \mapsto q_1)(r, 0 \mapsto p_2, 1 \mapsto q_2)$, which evaluates to $p_1 p_2 = f(0)$ at $z_r = 0$ and $q_1 q_2 = f(1)$ at $z_r = 1$. Next, replace each resulting instruction $(r, 0 \mapsto p, 1 \mapsto q)$ ($p, q \in \{1, a, b\}$) by:
- empty ($0$ steps) if $p = q = 1$;
- itself ($1$ step) if exactly one of $p, q$ equals $1$;
- $(r, 0 \mapsto p, 1 \mapsto 1)(r, 0 \mapsto 1, 1 \mapsto q)$ ($2$ steps) if $p, q \in \{a, b\}$ (evaluating to $p \cdot 1 = p$ at $z_r = 0$ and $1 \cdot q = q$ at $z_r = 1$).

This produces an equivalent pure-literal program $\tilde{\psi}$ of length $T \le 4L$. Each step adds one of $\pm z_r$ or $\pm(1 - z_r)$, changing $w_t$ by $\pm e_r$, so $\|w_t\|_1 \le \|w_{t-1}\|_1 + 1 \le t \le 4L$ by the triangle inequality.

Part (2) follows by direct induction on $t = 0, 1, \dots, T$ for $\pi_t(z) := g_1(z_{j_1}) \cdots g_t(z_{j_t})$:
- Base $t = 0$: $\pi_0 = 1$, empty product has all factors $1$, $P_0 = 0$.
- Step $t - 1 \to t$: let $\gamma = g_t(z_{j_t}) \in \{1, a, b\}$.
  - If $\gamma = 1$, then $\pi_t = \pi_{t-1}$ and $P_t = P_{t-1}$, preserving all six cases.
  - If $\pi_{t-1} = 1$ (so $P_0 = \dots = P_{t-1} = 0$ and all prior factors are $1$): $\gamma = a$ gives $\pi_t = a, P_t = 1$ (all $P_s \in [0, 1]$); $\gamma = b$ gives $\pi_t = b, P_t = -1$ (all $P_s \in [-1, 0]$).
  - If $\pi_{t-1} = a$ (so $P_s \in [0, 1]$ for all $s < t$, $P_{t-1} = 1$): $\gamma = a$ gives $\pi_t = a^2 = 0$ and $P_t = 2 \notin [0, 1]$ while $P_{t-1} = 1 \notin [-1, 0]$; $\gamma = b$ gives $\pi_t = ab$ and $P_t = 0$ (all $P_s \in [0, 1]$).
  - If $\pi_{t-1} = ab$ (so $P_s \in [0, 1]$ for all $s < t$, $P_{t-1} = 0$, and some $s < t$ has $P_s = 1$ since not all prior factors are $1$): $\gamma = a$ gives $\pi_t = aba = a$ and $P_t = 1$; $\gamma = b$ gives $\pi_t = ab^2 = 0$ and $P_t = -1 \notin [0, 1]$ while $P_s = 1 \notin [-1, 0]$.
  - The cases $\pi_{t-1} = b$ and $\pi_{t-1} = ba$ are completely symmetric under swapping $a \leftrightarrow b$ and negating $P_t$.
  - If $\pi_{t-1} = 0$ (so neither $\forall s < t: P_s \in [0, 1]$ nor $\forall s < t: P_s \in [-1, 0]$ holds), then $\pi_t = 0$ and neither condition can hold up to $t$. $\blacksquare$

---

### Lemma 2 (Explicit Witness Set $X_m$, Recursive Walk $W_m$, and $BA_2$-Program $\Phi_m$)
Fix any integer $m \ge 1$ and set $n := 4 + 2m$. Label the $n$ Boolean variables as
$$u_1, u_2, u_3, u_4, \quad x_1, z_1, \quad x_2, z_2, \quad \dots, \quad x_m, z_m.$$
For any subset $S$ of variable names, write $\mathbf{1}_S \in \{0, 1\}^n$ for its indicator vector. Define the **witness set** $X_m \subseteq \{0, 1\}^n$ of size $2m + 6$ and the **excluded point** $y^* \in \{0, 1\}^n \setminus X_m$ by:
- **Level 0 (6 points):**
  $$\mathbf{1}_{\{u_4\}}, \quad \mathbf{1}_{\{u_1, u_2\}}, \quad \mathbf{1}_{\{u_1, u_3\}}, \quad \mathbf{1}_{\{u_2, u_4\}}, \quad \mathbf{1}_{\{u_3, u_4\}}, \quad \mathbf{1}_{\{u_2, u_3\}}.$$
- **Excluded point:** $y^* := \mathbf{1}_{\{u_1, u_2, u_3\}}$.
- **Level 1 (2 points):**
  $$\mathbf{1}_{\{u_1, u_2, u_3, u_4, x_1\}}, \qquad \mathbf{1}_{\{u_1, u_2, u_3, u_4, z_1\}}.$$
- **Level $k$ for each $k \in \{2, \dots, m\}$ (2 points each):**
  - If $k$ is **even**: $\mathbf{1}_{\{u_4, x_{k-1}, z_{k-1}, x_k\}}$ and $\mathbf{1}_{\{u_4, x_{k-1}, z_{k-1}, z_k\}}$.
  - If $k$ is **odd**: $\mathbf{1}_{\{u_2, u_4, x_{k-1}, z_{k-1}, x_k\}}$ and $\mathbf{1}_{\{u_2, u_4, x_{k-1}, z_{k-1}, z_k\}}$.

Define the target integer affine form $L^*_m : \{0, 1\}^n \to \mathbb{Z}$ by
$$L^*_m(x) := u_1 + u_2 + u_3 + u_4 + \sum_{k=1}^m (-1)^k 2^k (x_k + z_k) - 1.$$

Construct a sequence of pure-literal steps $W_m$ recursively as follows:
- Set $A_1 := (-x_1)(-z_1)$ and $B_1 := (-x_1)(-z_1)$.
- For $k = 2, 3, \dots, m$, form $A_k$ from $A_{k-1}$ and $B_k$ from $B_{k-1}$ by substituting every occurrence of a level-$(k-1)$ step $(\sigma_{k-1} v)$ (where $\sigma_{k-1} = (-1)^{k-1}$ and $v \in \{x_{k-1}, z_{k-1}\}$):
  - if $k$ is **even** ($\sigma_{k-1} = -1, \sigma_k = +1$): replace $(-v)$ by $(+x_k)(+z_k)(-v)$ in $A_{k-1}$, and replace $(-v)$ by $(-v)(+x_k)(+z_k)$ in $B_{k-1}$;
  - if $k$ is **odd** ($\sigma_{k-1} = +1, \sigma_k = -1$): replace $(+v)$ by $(+v)(-x_k)(-z_k)$ in $A_{k-1}$, and replace $(+v)$ by $(-x_k)(-z_k)(+v)$ in $B_{k-1}$.
- Finally, set
  $$W_m := (+u_1)\; A_m\; (+u_4)\; B_m\; (-(1 - u_3))\; (+u_2).$$

Let $W_m^{\mathrm{rev}}$ be the reverse sequence with every step negated, define the $n$-input $BA_2$-program $\phi_m := W_m \cdot W_m^{\mathrm{rev}}$, define
$$L_m := \{x \in \{0, 1\}^n : 0 \le P_t^{W_m}(x) \le 1 \text{ for all } t \in \{0, 1, \dots, |W_m|\}\},$$
and define the $2n$-input $BA_2$-program $\Phi_m(x, y) := \phi_m(x) \cdot \phi_m(y)$ on $(x, y) \in \{0, 1\}^n \times \{0, 1\}^n$ with accepting set $F := \{1, ab\}$. Then:
1. $|W_m| = 2^{m+2}$, $|\phi_m| = 2^{m+3}$, $|\Phi_m| = 2^{m+4}$, and the final prefix sum of $W_m$ is $P_{|W_m|}^{W_m}(x) = L^*_m(x)$.
2. $X_m \subseteq L_m$ and $y^* \notin L_m$ (specifically $P_{|W_m|}^{W_m}(y^*) = 2$).
3. Every variable coordinate takes both $0$ and $1$ on $X_m$.
4. $\Phi_m$ with accepting set $F = \{1, ab\}$ recognizes **exactly** $M_m := L_m \times L_m$.

**Proof.**
**(1)** By induction on $k = 1, \dots, m$, each of $A_k$ and $B_k$ contains exactly $2^k$ occurrences of level-$k$ steps: $2^{k-1}$ of $\sigma_k x_k$ and $2^{k-1}$ of $\sigma_k z_k$ (for $k = 1$: one $-x_1$ and one $-z_1$; each substitution $k-1 \to k$ replaces each of the $2^{k-1}$ level-$(k-1)$ steps by one copy of itself plus one $\sigma_k x_k$ and one $\sigma_k z_k$, adding $2^k$ new steps). Hence $|A_m| = |B_m| = \sum_{k=1}^m 2^k = 2^{m+1} - 2$, so $|W_m| = 4 + 2(2^{m+1} - 2) = 2^{m+2}$, $|\phi_m| = 2^{m+3}$, and $|\Phi_m| = 2^{m+4}$. Across $A_m$ and $B_m$ combined, each $x_k$ and $z_k$ appears $2^{k-1} + 2^{k-1} = 2^k$ times with sign $\sigma_k = (-1)^k$, while the four outer steps contribute $u_1 + u_4 - (1 - u_3) + u_2 = u_1 + u_2 + u_3 + u_4 - 1$. Thus $P_{|W_m|}^{W_m}(x) = L^*_m(x)$.

**(2)** Check every point of $X_m$ along $W_m$:
- *Level 0 points* have $x_k = z_k = 0$ for all $k \ge 1$, so $A_m$ and $B_m$ contribute $0$ at every step. Only the four steps $(+u_1), (+u_4), (-(1-u_3)), (+u_2)$ act:
  - $\mathbf{1}_{\{u_4\}}$: $0 \to 0 \to 1 \to 0 \to 0$;
  - $\mathbf{1}_{\{u_1, u_2\}}$: $0 \to 1 \to 1 \to 0 \to 1$;
  - $\mathbf{1}_{\{u_1, u_3\}}$: $0 \to 1 \to 1 \to 1 \to 1$;
  - $\mathbf{1}_{\{u_2, u_4\}}$: $0 \to 0 \to 1 \to 0 \to 1$;
  - $\mathbf{1}_{\{u_3, u_4\}}$: $0 \to 0 \to 1 \to 1 \to 1$;
  - $\mathbf{1}_{\{u_2, u_3\}}$: $0 \to 0 \to 0 \to 0 \to 1$.
  All prefixes lie in $\{0, 1\}$. On $y^* = \mathbf{1}_{\{u_1, u_2, u_3\}}$, the sequence is $0 \to 1 \to 1 \to 1 \to 2$, so $y^* \notin L_m$.
- *Level 1 points* have $x_k = z_k = 0$ for all $k \ge 2$, so only $(+u_1), (-x_1), (-z_1), (+u_4), (-x_1), (-z_1), (-(1-u_3)), (+u_2)$ act:
  - $\mathbf{1}_{\{u_1,u_2,u_3,u_4,x_1\}}$: $0 \to 1 \to 0 \to 0 \to 1 \to 0 \to 0 \to 0 \to 1$;
  - $\mathbf{1}_{\{u_1,u_2,u_3,u_4,z_1\}}$: $0 \to 1 \to 1 \to 0 \to 1 \to 1 \to 0 \to 0 \to 1$.
  All prefixes lie in $\{0, 1\}$.
- *Level $k$ points* ($2 \le k \le m$): take $p = \mathbf{1}_{S \cup \{x_{k-1}, z_{k-1}, w\}}$ with $w \in \{x_k, z_k\}$, where $S = \{u_4\}$ if $k$ is even and $S = \{u_2, u_4\}$ if $k$ is odd. On $p$, $u_1 = u_3 = 0$, $u_4 = 1$, $x_{k-1} = z_{k-1} = 1$, exactly one of $x_k, z_k$ equals $1$, and all variables of levels $j \notin \{k-1, k\}$ equal $0$. Because stages $k + 1, \dots, m$ insert only steps on variables of levels $j \ge k + 1$ (which evaluate to $0$ on $p$) and never reorder or delete steps of levels $\le k$, deleting all zero-valued steps from $A_m$ and $B_m$ leaves the exact concatenation of the $2^{k-1}$ contiguous triples produced at stage $k$:
  - If $k$ is even ($\sigma_{k-1} = -1, \sigma_k = +1$): each triple in $A_m$ is $(+x_k)(+z_k)(-v)$ ($v \in \{x_{k-1}, z_{k-1}\}$), which acts on $p$ as $(+1)(0)(-1)$ (for $w = x_k$) or $(0)(+1)(-1)$ (for $w = z_k$); starting from $0$, both preserve $0$ while tracing inside $\{0, 1\}$. Then $(+u_4)$ raises $0 \to 1$. Each triple in $B_m$ is $(-v)(+x_k)(+z_k)$, acting as $(-1)(+1)(0)$ or $(-1)(0)(+1)$; starting from $1$, both preserve $1$ while tracing inside $\{0, 1\}$. Finally $(-(1-u_3))$ drops $1 \to 0$ and $(+u_2)$ adds $0$ (staying at $0$).
  - If $k$ is odd ($\sigma_{k-1} = +1, \sigma_k = -1$): each triple in $A_m$ is $(+v)(-x_k)(-z_k)$, acting on $p$ as $(+1)(-1)(0)$ (for $w = x_k$) or $(+1)(0)(-1)$ (for $w = z_k$); starting from $0$, both preserve $0$ while tracing inside $\{0, 1\}$. Then $(+u_4)$ raises $0 \to 1$. Each triple in $B_m$ is $(-x_k)(-z_k)(+v)$, acting as $(-1)(0)(+1)$ or $(0)(-1)(+1)$; starting from $1$, both preserve $1$ while tracing inside $\{0, 1\}$. Finally $(-(1-u_3))$ drops $1 \to 0$ and $(+u_2)$ raises $0 \to 1$.
  Thus every prefix on every point of $X_m$ lies in $\{0, 1\}$, proving $X_m \subseteq L_m$.

**(3)** On $X_m$: $\mathbf{1}_{\{u_4\}}$ has $u_1 = u_2 = u_3 = 0, u_4 = 1$ and $x_k = z_k = 0$ for all $k$; $\mathbf{1}_{\{u_1, u_2\}}$ has $u_1 = u_2 = 1, u_4 = 0$; $\mathbf{1}_{\{u_1, u_3\}}$ has $u_3 = 1$; and the Level-$k$ points have $x_k = 1$ and $z_k = 1$. Thus every coordinate takes both $0$ and $1$ on $X_m$.

**(4)** Consider $\phi_m = W_m \cdot W_m^{\mathrm{rev}}$ on any $x \in \{0, 1\}^n$. The running prefix sums during $W_m^{\mathrm{rev}}$ simply retrace the prefix sums of $W_m$ in reverse order back to $P_{2|W_m|}^{\phi_m}(x) = 0$. Therefore:
- The set of prefix values visited by $\phi_m$ on $x$ equals the set of prefix values visited by $W_m$ on $x$, and the final sum is always $0$.
- By Lemma 1(2), $\phi_m(x) \in \{1, ab\}$ if and only if $0 \le P_t^{W_m}(x) \le 1$ for all $t$ (i.e., $x \in L_m$), and otherwise $\phi_m(x) \in \{ba, 0\}$ (never $a$ or $b$).
- Inspecting all $4 \times 4 = 16$ products of $\{1, ab, ba, 0\}$ in $BA_2$:
  - $\{1, ab\} \cdot \{1, ab\} = \{1, ab\} = F$,
  - $\{1, ab\} \cdot \{ba, 0\} \subseteq \{ba, 0\}$, $\{ba, 0\} \cdot \{1, ab\} \subseteq \{ba, 0\}$, and $\{ba, 0\} \cdot \{ba, 0\} \subseteq \{ba, 0\}$, all disjoint from $F = \{1, ab\}$.
Hence $\Phi_m(x, y) = \phi_m(x)\phi_m(y) \in \{1, ab\} \iff (x, y) \in L_m \times L_m$. $\blacksquare$

---

### Lemma 3 (Cardinality Upper Bound on $L_m$)
For every $m \ge 1$, $|L_m| \le 2^{m+4}$. Consequently, for every $m \ge 4$ (where $n = 4 + 2m$),
$$|L_m| \le 2^{m+4} < 2^{2m+1} = 2^{n - 3}.$$

**Proof.**
Every $x \in L_m$ satisfies $L^*_m(x) \in \{0, 1\}$, i.e.,
$$S(x, z) := \sum_{k=1}^m (-1)^k 2^k (x_k + z_k) = \big(L^*_m(x) + 1\big) - (u_1 + u_2 + u_3 + u_4) \in \{-3, -2, -1, 0, 1, 2\}.$$
Since $S(x, z)$ is even, $S(x, z) \in \{-2, 0, 2\}$. Fix any target integer $R \in \{-2, 0, 2\}$ and count solutions $(x_1, z_1, \dots, x_m, z_m) \in \{0, 1\}^{2m}$ to $S(x, z) = R$ iteratively from $k = 1$ to $m$:
- Dividing $S(x, z) = R$ by $2$ and reducing modulo $2$ determines the parity of $x_1 + z_1 \in \{0, 1, 2\}$. Whether that parity is odd ($\{1\}$: $2$ pairs) or even ($\{0, 2\}$: $2$ pairs), **at most $2$** of the $4$ choices for $(x_1, z_1) \in \{0, 1\}^2$ are valid.
- For each fixed $(x_1, z_1, \dots, x_{k-1}, z_{k-1})$, any valid extension requires $2^k$ to divide $R_k := R - \sum_{j=1}^{k-1} (-1)^j 2^j (x_j + z_j)$; if $2^k \nmid R_k$ there are $0$ extensions, and otherwise dividing by $2^k$ and reducing modulo $2$ fixes the parity of $x_k + z_k \in \{0, 1, 2\}$, again leaving **at most $2$** valid choices for $(x_k, z_k) \in \{0, 1\}^2$.

Thus for each fixed $R \in \{-2, 0, 2\}$, there are at most $2^m$ valid choices of $(x_1, z_1, \dots, x_m, z_m)$. Moreover, for a fixed choice of $(u_1, u_2, u_3, u_4) \in \{0, 1\}^4$, the unique even integer $R$ in $\{1 - \sum u_i, 2 - \sum u_i\}$ is completely determined by $\sum u_i$ (as one of those two consecutive integers is even and the other is odd). Hence
$$|L_m| \le \sum_{u \in \{0, 1\}^4} 2^m = 16 \cdot 2^m = 2^{m+4}.$$
For $m \ge 4$, $m + 4 < 2m + 1 = (4 + 2m) - 3 = n - 3$, so $|L_m| < 2^{n-3}$. $\blacksquare$

---

### Lemma 4 (Exponential Weight-Forcing Lemma)
Let $m \ge 1$ and let $Q(y) = w \cdot y + c$ ($w \in \mathbb{Z}^n, c \in \mathbb{Z}$) be **any** integer affine form on $\{0, 1\}^n$ such that:
1. $Q(y) \in \{0, 1\}$ for every $y \in X_m$, and
2. $Q(y^*) \notin \{0, 1\}$.

Then $\|w\|_1 \ge 2^{m+2}$.

**Proof.**
Since $Q(y^*) \in \mathbb{Z} \setminus \{0, 1\}$, either $Q(y^*) \ge 2$ or $Q(y^*) \le -1$. Replacing $Q$ by $1 - Q$ if $Q(y^*) \le -1$ negates $w$ (preserving $\|w\|_1$), keeps $(1 - Q)(X_m) \subseteq \{0, 1\}$, and gives $(1 - Q)(y^*) \ge 2$. Thus we assume without loss of generality that $Q(y^*) \ge 2$. Write $w(v)$ for the coordinate of $w$ corresponding to variable $v$.

**Step 1 (Level 0).** Verify coordinatewise in $\mathbb{Z}^n$ the exact identity
$$2 y^* + 2 \mathbf{1}_{\{u_4\}} = \mathbf{1}_{\{u_1, u_2\}} + \mathbf{1}_{\{u_1, u_3\}} + \mathbf{1}_{\{u_2, u_4\}} + \mathbf{1}_{\{u_3, u_4\}},$$
since both sides have weight $2$ on each of $u_1, u_2, u_3, u_4$ and $0$ on all $x_k, z_k$. Because the sums of coefficients on both sides equal $4$, applying the affine form $Q$ yields
$$4 \le 2 Q(y^*) + 2 Q(\mathbf{1}_{\{u_4\}}) = Q(\mathbf{1}_{\{u_1, u_2\}}) + Q(\mathbf{1}_{\{u_1, u_3\}}) + Q(\mathbf{1}_{\{u_2, u_4\}}) + Q(\mathbf{1}_{\{u_3, u_4\}}) \le 4,$$
using $Q(y^*) \ge 2$ and $Q(X_m) \subseteq \{0, 1\}$. Equality must hold throughout:
$$Q(y^*) = 2, \quad Q(\mathbf{1}_{\{u_4\}}) = 0, \quad Q(\mathbf{1}_{\{u_1, u_2\}}) = Q(\mathbf{1}_{\{u_1, u_3\}}) = Q(\mathbf{1}_{\{u_2, u_4\}}) = Q(\mathbf{1}_{\{u_3, u_4\}}) = 1.$$
Subtracting $Q(\mathbf{1}_{\{u_4\}}) = w(u_4) + c = 0$ from $Q(\mathbf{1}_{\{u_2, u_4\}}) = 1$ and $Q(\mathbf{1}_{\{u_3, u_4\}}) = 1$ gives
$$w(u_2) = 1, \qquad w(u_3) = 1.$$
From $Q(\mathbf{1}_{\{u_1, u_2\}}) = w(u_1) + w(u_2) + c = 1$ and $w(u_2) = 1$, we get $w(u_1) + c = 0 = w(u_4) + c$, hence $w(u_1) = w(u_4) = -c$. Finally, from $\mathbf{1}_{\{u_2, u_3\}} \in X_m$,
$$Q(\mathbf{1}_{\{u_2, u_3\}}) = w(u_2) + w(u_3) + c = 2 + c \in \{0, 1\} \implies c \in \{-2, -1\} \implies w(u_1) = w(u_4) = -c \ge 1.$$

**Step 2 (Level 1).** From $\mathbf{1}_{\{u_1, u_2, u_3, u_4, x_1\}} \in X_m$, using $w(u_1) + c = 0$, $w(u_2) = w(u_3) = 1$, and $w(u_4) \ge 1$:
$$1 \ge Q(\mathbf{1}_{\{u_1, u_2, u_3, u_4, x_1\}}) = (w(u_1) + c) + w(u_2) + w(u_3) + w(u_4) + w(x_1) \ge 3 + w(x_1) \implies -w(x_1) \ge 2.$$
Identically from $\mathbf{1}_{\{u_1, u_2, u_3, u_4, z_1\}} \in X_m$, $-w(z_1) \ge 2$.

**Step 3 (Levels $k = 2, \dots, m$).** Set $a_k := (-1)^k w(x_k)$ and $b_k := (-1)^k w(z_k)$ for $k = 1, \dots, m$. By Step 2, $a_1 \ge 2$ and $b_1 \ge 2$. We prove $a_k \ge 2^k$ and $b_k \ge 2^k$ by induction on $k$:
- If $k \ge 2$ is **even**, then $\mathbf{1}_{\{u_4, x_{k-1}, z_{k-1}, x_k\}} \in X_m$, and $w(u_4) + c = 0$ gives
  $$0 \le Q(\mathbf{1}_{\{u_4, x_{k-1}, z_{k-1}, x_k\}}) = (w(u_4) + c) + w(x_{k-1}) + w(z_{k-1}) + w(x_k) = -a_{k-1} - b_{k-1} + a_k,$$
  so $a_k \ge a_{k-1} + b_{k-1} \ge 2^{k-1} + 2^{k-1} = 2^k$. Identically, $\mathbf{1}_{\{u_4, x_{k-1}, z_{k-1}, z_k\}} \in X_m$ gives $b_k \ge 2^k$.
- If $k \ge 3$ is **odd**, then $\mathbf{1}_{\{u_2, u_4, x_{k-1}, z_{k-1}, x_k\}} \in X_m$, and $w(u_2) + w(u_4) + c = 1$ gives
  $$1 \ge Q(\mathbf{1}_{\{u_2, u_4, x_{k-1}, z_{k-1}, x_k\}}) = 1 + a_{k-1} + b_{k-1} - a_k,$$
  so $a_k \ge a_{k-1} + b_{k-1} \ge 2^k$. Identically, $\mathbf{1}_{\{u_2, u_4, x_{k-1}, z_{k-1}, z_k\}} \in X_m$ gives $b_k \ge 2^k$.

**Step 4 (Total $\ell_1$-norm).** Summing over all $4 + 2m$ coordinates:
$$\|w\|_1 = \sum_{i=1}^4 |w(u_i)| + \sum_{k=1}^m \big(|w(x_k)| + |w(z_k)|\big) \ge 4 + \sum_{k=1}^m (2^k + 2^k) = 4 + 2(2^{m+1} - 2) = 2^{m+2}. \quad \blacksquare$$

---

### Lemma 5 (Proof of Theorem 1 — Product Length Lower Bound)
Fix any $m \ge 4$, $n = 4 + 2m$, and $N = 2n = 4m + 8$. Let $\psi$ be any $N$-input $BA_2$-program of length $L$ with accepting set $F_\psi \subseteq BA_2$ recognizing $M_m = L_m \times L_m \subseteq \{0, 1\}^n \times \{0, 1\}^n$. Then $L \ge 2^m$.

**Proof.**
Apply Lemma 1 to obtain an equivalent pure-literal $BA_2$-program $\tilde{\psi}$ of length $T \le 4L$ with running prefix sums
$$P_t(x, y) = u_t \cdot x + v_t \cdot y + c_t \qquad (\|u_t\|_1 + \|v_t\|_1 \le t \le 4L,\; 0 \le t \le T).$$
Since $M_m$ is neither $\emptyset$ nor $\{0, 1\}^{2n}$ (as $X_m \times X_m \subseteq M_m$ and $(\mathbf{1}_{\{u_4\}}, y^*) \notin M_m$), we must have $T \ge 1$. Consider the very first pure-literal step $t = 1$ of $\tilde{\psi}$. By symmetry between the two $n$-bit blocks $(x, y) \leftrightarrow (y, x)$ of $L_m \times L_m$, assume without loss of generality that step $1$ queries a variable in the first block $x$, adding $\sigma_1 \ell(x)$ where $\sigma_1 \in \{+1, -1\}$ and $\ell(x) \in \{x_i, 1 - x_i\}$. By symmetry between $+1$ and $-1$ (negating every prefix sum swaps $a \leftrightarrow b$ and $ab \leftrightarrow ba$ while leaving $\|u_t\|_1, \|v_t\|_1$ unchanged), assume without loss of generality that $\sigma_1 = +1$, so $P_1(x, y) = \ell(x)$.

We split into two exhaustive cases according to whether $0 \in F_\psi$:

#### Case 1: $0 \notin F_\psi$.
By Lemma 2(3), every coordinate takes both $0$ and $1$ on $X_m$, so there exists $x^* \in X_m$ with $\ell(x^*) = 1$. For **every** $y \in \{0, 1\}^n$, step $1$ produces $a$ on $(x^*, y)$ and $P_1(x^*, y) = +1$. By Lemma 1(2), this immediately rules out $\tilde{\psi}(x^*, y) \in \{1, b, ba\}$ for every $y \in \{0, 1\}^n$, so $\tilde{\psi}(x^*, y) \in \{a, ab, 0\}$.

- For every $y \in X_m$, we have $(x^*, y) \in X_m \times X_m \subseteq M_m$, so $\tilde{\psi}(x^*, y) \in F_\psi \cap \{a, ab\}$. Hence by Lemma 1(2),
  $$0 \le P_t(x^*, y) \le 1 \qquad \text{for all } y \in X_m \text{ and all } t \in \{0, 1, \dots, T\}.$$
- Now consider the rejected point $(x^*, y^*) \notin M_m$ (since $y^* \notin L_m$). We claim $\tilde{\psi}(x^*, y^*) = 0$. Suppose for contradiction that $\tilde{\psi}(x^*, y^*) \in \{a, ab\} \setminus F_\psi$. Since $\tilde{\psi}(x^*, y) \in F_\psi \cap \{a, ab\}$ for every $y \in X_m$, the set $F_\psi \cap \{a, ab\}$ must be a singleton: either $\{a\}$ (forcing $P_T(x^*, y) = 1$ for all $y \in X_m$ and $P_T(x^*, y^*) = 0$) or $\{ab\}$ (forcing $P_T(x^*, y) = 0$ for all $y \in X_m$ and $P_T(x^*, y^*) = 1$). However, the affine identity from Lemma 4,
  $$2 y^* + 2 \mathbf{1}_{\{u_4\}} = \mathbf{1}_{\{u_1, u_2\}} + \mathbf{1}_{\{u_1, u_3\}} + \mathbf{1}_{\{u_2, u_4\}} + \mathbf{1}_{\{u_3, u_4\}},$$
  has all five right- and left-hand witness points in $X_m$; applying the affine function $y \mapsto P_T(x^*, y)$ forces $P_T(x^*, y^*) = \alpha$ whenever $P_T(x^*, y) = \alpha$ on $X_m$, a contradiction!

Therefore $\tilde{\psi}(x^*, y^*) = 0$. Since $P_1(x^*, y^*) = +1$, Lemma 1(2) guarantees an index $t^* \in \{1, \dots, T\}$ such that $P_{t^*}(x^*, y^*) \notin \{0, 1\}$. Setting $Q(y) := P_{t^*}(x^*, y) = v_{t^*} \cdot y + (u_{t^*} \cdot x^* + c_{t^*})$, we have $Q(X_m) \subseteq \{0, 1\}$ and $Q(y^*) \notin \{0, 1\}$. By Lemma 4,
$$4L \ge T \ge t^* \ge \|v_{t^*}\|_1 \ge 2^{m+2} \implies L \ge 2^m.$$

#### Case 2: $0 \in F_\psi$.
Set $\overline{F_\psi} := BA_2 \setminus F_\psi$; then $0 \notin \overline{F_\psi}$ and $(\tilde{\psi}, \overline{F_\psi})$ recognizes $\overline{M_m} = \overline{L_m \times L_m}$.

The half-cube $\{x \in \{0, 1\}^n : \ell(x) = 1\}$ has cardinality $2^{n-1} > 2^{n-3} > |L_m|$ (by Lemma 3, since $m \ge 4$), so it contains some element $u \in \{0, 1\}^n \setminus L_m$ with $\ell(u) = 1$. Since $u \notin L_m$, **every** point $(u, y)$ ($y \in \{0, 1\}^n$) lies in $\overline{M_m}$, so $\tilde{\psi}(u, y) \in \overline{F_\psi} \subseteq \{1, a, b, ab, ba\}$. Since $P_1(u, y) = \ell(u) = +1$, Lemma 1(2) forces $\tilde{\psi}(u, y) \in \{a, ab\}$ and hence
$$0 \le v_t \cdot y + (u_t \cdot u + c_t) \le 1 \qquad \text{for all } y \in \{0, 1\}^n \text{ and all } t \in \{0, 1, \dots, T\}.$$
Because $\max_{y \in \{0, 1\}^n} (v_t \cdot y) - \min_{y \in \{0, 1\}^n} (v_t \cdot y) = \|v_t\|_1$, this forces
$$\|v_t\|_1 \le 1 \qquad \text{for every } t \in \{0, 1, \dots, T\}.$$

Now fix any $x_0 \in L_m$ (for instance $x_0 = \mathbf{1}_{\{u_4\}}$) and restrict $(\tilde{\psi}, \overline{F_\psi})$ to the slice $\{x_0\} \times \{0, 1\}^n$, on which it recognizes $\overline{L_m}$. For each $t \in \{0, \dots, T\}$, since $\|v_t\|_1 \le 1$, the affine map $y \mapsto P_t(x_0, y)$ depends on at most **one** coordinate of $y$, so every condition of the form $P_t(x_0, y) \in I$ (for any interval or singleton $I \subseteq \mathbb{Z}$) defines a subcube of $\{0, 1\}^n$ (possibly empty). Moreover, every step $s \in \{1, \dots, T\}$ evaluates to $1$ on $(x_0, y)$ on a subcube of $y$ (it depends on at most one coordinate of $y$). Hence, defining:
- $C_1 := \{y \in \{0, 1\}^n : \tilde{\psi}(x_0, y) = 1\}$,
- $C_+ := \{y : \forall t,\; 0 \le P_t(x_0, y) \le 1\}$, $C_a := C_+ \cap \{y : P_T(x_0, y) = 1\}$, $C_{ab} := C_+ \cap \{y : P_T(x_0, y) = 0\}$,
- $C_- := \{y : \forall t,\; -1 \le P_t(x_0, y) \le 0\}$, $C_b := C_- \cap \{y : P_T(x_0, y) = -1\}$, $C_{ba} := C_- \cap \{y : P_T(x_0, y) = 0\}$,

all seven sets are subcubes of $\{0, 1\}^n$ (an intersection of subcubes is a subcube). Notice that:
- $C_a \cap C_1 = \emptyset$ and $C_b \cap C_1 = \emptyset$ (since $P_T = 0$ on $C_1$),
- $C_a \cup C_{ab} = C_+$ and $C_b \cup C_{ba} = C_-$.

Therefore, setting $C_+^{\mathrm{acc}} \in \{\emptyset, C_a, C_{ab}, C_+\}$ according to $\overline{F_\psi} \cap \{a, ab\}$ and $C_-^{\mathrm{acc}} \in \{\emptyset, C_b, C_{ba}, C_-\}$ according to $\overline{F_\psi} \cap \{b, ba\}$, Lemma 1(2) gives:
- if $1 \in \overline{F_\psi}$, then $\overline{L_m} = C_1 \cup C_+^{\mathrm{acc}} \cup C_-^{\mathrm{acc}}$;
- if $1 \notin \overline{F_\psi}$, then $\overline{L_m} = (C_+^{\mathrm{acc}} \cup C_-^{\mathrm{acc}}) \setminus C_1$ and $C_1 \subseteq L_m$.

In **both** subcases, $L_m \setminus C_1$ is non-empty: if $1 \in \overline{F_\psi}$ then $C_1 \subseteq \overline{L_m}$ so $L_m \setminus C_1 = L_m \supseteq X_m \ne \emptyset$; if $1 \notin \overline{F_\psi}$ then $C_1 \subseteq L_m \subsetneq \{0, 1\}^n$ is a proper subcube, whereas by Lemma 2(3) no proper subcube contains $X_m \subseteq L_m$, so $X_m \not\subseteq C_1$ and $L_m \setminus C_1 \ne \emptyset$.

Pick any point $p \in L_m \setminus C_1$. Because $p \notin C_1$ and $p \notin \overline{L_m}$, we have $p \notin C_1 \cup C_+^{\mathrm{acc}} \cup C_-^{\mathrm{acc}}$. For each non-empty subcube $D \in \{C_1, C_+^{\mathrm{acc}}, C_-^{\mathrm{acc}}\}$, there exists a coordinate $i_D \in \{1, \dots, n\}$ on which $D$ is fixed to $1 - p_{i_D}$. Fixing those at most three coordinates to match $p$ yields a subcube $K \subseteq \{0, 1\}^n$ of cardinality $|K| \ge 2^{n - 3}$ completely disjoint from $C_1 \cup C_+^{\mathrm{acc}} \cup C_-^{\mathrm{acc}}$, and therefore disjoint from $\overline{L_m}$. Thus $K \subseteq L_m$, giving $|L_m| \ge 2^{n-3}$, which contradicts Lemma 3 ($|L_m| < 2^{n-3}$).

Hence Case 2 is impossible, and Case 1 forces $L \ge 2^m = 2^{(N-8)/4}$.

Finally, for arbitrary $N \ge 24$, write $N = 4m + 8 + r$ with $m \ge 4$ and $r \in \{0, 1, 2, 3\}$, and consider $M_m \times \{0, 1\}^r \subseteq \{0, 1\}^N$: it is recognized by $\Phi_m$ (ignoring the $r$ dummy bits). Conversely, let $\psi = (i_1, f_1)\cdots(i_L, f_L)$ be any $N$-input $BA_2$-program recognizing $M_m \times \{0, 1\}^r$. Hardcode the $r$ dummy coordinates to $0$, turning every dummy-coordinate instruction $(i_j, f_j)$ into a constant $c_j := f_j(0) \in BA_2$. Since $M_m$ is non-constant, $\psi$ contains $q \ge 1$ instructions at indices $k_1 < \dots < k_q$ querying the first $4m + 8$ coordinates. Folding the product of all dummy constants before $k_1$ into $f_{k_1}$ on the left, and folding the product of all dummy constants between $k_s$ and $k_{s+1}$ (or after $k_q$ for $s = q$) into $f_{k_s}$ on the right, produces by associativity of $BA_2$ a $(4m + 8)$-input $BA_2$-program of length $q \le L$ recognizing $M_m$, so $L \ge q \ge 2^m = 2^{\lfloor (N-8)/4 \rfloor}$. $\blacksquare$

---

### Lemma 6 (Self-Contained Non-Universality of $BA_2$ — `TR01-005` Lemma 13)
For every $n \ge 5$, no $n$-input $BA_2$-program recognizes $\mathrm{PARITY}_n(x) = \big(\sum_{i=1}^n x_i \bmod 2\big)$. In particular, $BA_2$ is not universal.

**Proof.**
Suppose $(\psi, F)$ recognizes $\mathrm{PARITY}_n$ ($n \ge 5$). Convert $\psi$ to its pure-literal form $\tilde{\psi} = (j_1, g_1)\cdots(j_T, g_T)$ via Lemma 1 (clearly $T \ge 1$).

- **Subcase A: $0 \notin \mathrm{im}(\tilde{\psi})$.** Assume WLOG (flipping bit $j_1$ if needed, which replaces $\mathrm{PARITY}_n$ by its complement, and negating $P_t$ if needed) that step $1$ adds $+x_{j_1}$. On the $(n-1)$-dimensional subcube $H = \{x \in \{0, 1\}^n : x_{j_1} = 1\}$, every $x \in H$ satisfies $P_1(x) = +1$ and $\tilde{\psi}(x) \ne 0$, hence $\tilde{\psi}(x) \in \{a, ab\}$ and $0 \le P_T(x) \le 1$ for all $x \in H$. Thus $\max_{x \in H} P_T(x) - \min_{x \in H} P_T(x) \le 1$, so $P_T|_H$ depends on at most **one** coordinate outside $j_1$. Since $\tilde{\psi}(x) \in \{a, ab\}$ on $H$ is completely determined by $P_T(x) \in \{0, 1\}$, the restriction of $\mathrm{PARITY}_n$ to $H$ would depend on at most one of the $n - 1 \ge 4$ remaining coordinates, a contradiction.

- **Subcase B: $0 \in \mathrm{im}(\tilde{\psi})$.** Flipping input bits if needed (swapping $g_t(0) \leftrightarrow g_t(1)$ on steps querying flipped bits preserves the pure-literal property and preserves $\mathrm{PARITY}_n$ up to complementation), assume $\tilde{\psi}(0^n) = 0$. Since each step produces an element of $\{1, a, b\}$ and a product in $\{1, a, b\}^*$ equals $0$ in $BA_2$ iff it contains two $a$'s with no $b$ between them or two $b$'s with no $a$ between them, pick indices $1 \le p < q \le T$ such that $g_p(0) = g_q(0) = a$ (symmetric for $b$) and $g_t(0) = 1$ for all $p < t < q$. Let $\Delta P(x) := \sum_{t = p+1}^{q-1} \sigma(g_t(x_{j_t}))$; then $\Delta P(0^n) = 0$, so $\Delta P(x) = \sum_{r=1}^n \alpha_r x_r$ is linear in $x$. For every $r \in \{1, \dots, n\} \setminus \{j_p, j_q\}$, the weight-$1$ vector $e_r$ has opposite parity to $0^n$, so $\tilde{\psi}(e_r) \ne \tilde{\psi}(0^n) = 0$. Yet $g_p((e_r)_{j_p}) = g_p(0) = a$ and $g_q((e_r)_{j_q}) = g_q(0) = a$, so the intermediate product $u := \prod_{t=p+1}^{q-1} g_t((e_r)_{j_t}) \in BA_2$ must satisfy $a u a \ne 0$. Checking all six elements of $BA_2$ directly, $a u a \ne 0 \iff u = b$, which by Lemma 1(2) forces $\alpha_r = \Delta P(e_r) = -1$. Since $n \ge 5$, there exist three distinct indices $r_1, r_2, r_3 \in \{1, \dots, n\} \setminus \{j_p, j_q\}$. For the weight-$3$ vector $z := e_{r_1} + e_{r_2} + e_{r_3}$ (opposite parity to $0^n$), we get $\Delta P(z) = \alpha_{r_1} + \alpha_{r_2} + \alpha_{r_3} = -3 \notin \{-1, 0, 1\}$. By Lemma 1(2), every word in $\{1, a, b\}^*$ evaluating to a non-zero element of $BA_2$ has final $\sigma$-sum in $\{-1, 0, 1\}$, so the intermediate product on $z$ equals $0$ in $BA_2$. Thus $\tilde{\psi}(z) = 0 = \tilde{\psi}(0^n)$, contradicting $\mathrm{PARITY}_n(z) \ne \mathrm{PARITY}_n(0^n)$. $\blacksquare$

---

### Lemma 7 (Explicit Division $BA_2 \prec U_1 \circ C_2$ — Proof of Corollary 3)
Let $U_1 = (\{0, 1\}, \cdot)$ and $C_2 = (\{0, 1\}, + \bmod 2)$. In the wreath product $U_1 \circ C_2 = U_1^{C_2} \times C_2$ with multiplication $((f_0, f_1), g_1) \cdot ((h_0, h_1), g_2) = ((f_0 h_{g_1}, f_1 h_{1 - g_1}), g_1 + g_2 \bmod 2)$ (`TR01-005`, Section 2.1, p. 2), the 7-element subset
$$S := (U_1 \circ C_2) \setminus \{((1, 1), 1)\}$$
is a submonoid of $U_1 \circ C_2$, and the map $\theta : S \to BA_2$ defined by
$$\theta((1,1), 0) = 1, \quad \theta((1,0), 1) = a, \quad \theta((0,1), 1) = b, \quad \theta((1,0), 0) = ab, \quad \theta((0,1), 0) = ba, \quad \theta((0,0), 0) = \theta((0,0), 1) = 0$$
is a surjective monoid homomorphism.

**Proof.**
Notice $((f_0, f_1), g_1) \cdot ((h_0, h_1), g_2) = ((1, 1), 1)$ requires $f_0 = f_1 = h_0 = h_1 = 1$ and $g_1 + g_2 \equiv 1 \pmod 2$, so one of the two factors must equal $((1, 1), 1) \notin S$; hence $S$ is closed under multiplication and contains the identity $((1, 1), 0)$. The map $\theta$ is visibly surjective onto $BA_2$. Letting $Z = \{((0, 0), 0), ((0, 0), 1)\} = \theta^{-1}(0)$, $Z$ is a two-sided ideal of $S$, and on the five remaining elements direct calculation confirms:
- $a^2 \leftrightarrow ((1,0),1)((1,0),1) = ((0,0),0) \in Z$, $b^2 \leftrightarrow ((0,1),1)((0,1),1) = ((0,0),0) \in Z$,
- $ab \leftrightarrow ((1,0),1)((0,1),1) = ((1,0),0)$, $ba \leftrightarrow ((0,1),1)((1,0),1) = ((0,1),0)$,
- $(ab)a \leftrightarrow ((1,0),0)((1,0),1) = ((1,0),1) \leftrightarrow a$, $a(ba) \leftrightarrow ((1,0),1)((0,1),0) = ((1,0),1) \leftrightarrow a$,
- $(ba)b \leftrightarrow ((0,1),0)((0,1),1) = ((0,1),1) \leftrightarrow b$, $b(ab) \leftrightarrow ((0,1),1)((1,0),0) = ((0,1),1) \leftrightarrow b$,
- $(ab)(ba) = (ba)(ab) = ((0,0),0) \in Z$, $a(ab) = (ab)b = b(ba) = (ba)a = ((0,0),1) \in Z$,
- $(ab)^2 = ((1,0),0)$ and $(ba)^2 = ((0,1),0)$.

Thus $BA_2 \prec U_1 \circ C_2$. Combining this with `TR01-005` Theorem 14 (p. 10, proving $U_1 \circ C_2$ has the PLP) and Corollary 1 proves Corollary 3 (and also confirms $BA_2 \in \mathbf{J_1} * \mathbf{G_2} \subseteq (\mathbf{DA} * \mathbf{G}) \cap \mathbf{M}_{\mathbf{nil}}$ for Corollary 2). $\blacksquare$

---

## 4. Machine Verification Summary

The self-contained pure-Python zero-float verifier [verify.py](verify.py) (stdlib-only, AST-audited zero floats / zero `/` / zero `random`) executes four independent suites and prints `PASS`:
- **Suite 0:** AST self-audit confirming zero float literals, zero true-division nodes, zero float calls, zero non-stdlib/random imports.
- **Suite 1:** Verifies all $BA_2$ axioms, all $36$ pure-literal instruction decompositions ($\le 4$ steps each), the Lemma 1 prefix-sum bijection across all $3,280$ words in $\{1, a, b\}^{\le 7}$, the Lemma 6 uniqueness $a u a \ne 0 \iff u = b$, and the Lemma 7 division $\theta : S \twoheadrightarrow BA_2$ across all $49$ products in $S \subset U_1 \circ C_2$.
- **Suite 2:** Verifies Lemma 2 recursively for $m = 1..10$ ($n = 6..24$, $N = 12..48$, walk lengths $8..4096$): exact endpoint $L^*_m$, every step in $\{0, 1\}$ on all $2m+6$ points of $X_m$, $y^*$ hitting $2$ at the final step; plus exhaustive evaluation of $\phi_m$ over all $2^n$ inputs for $m = 1..5$ ($|L_m| = 12, 18, 24, 30, 36 = 6m+6$), and exhaustive evaluation of $\Phi_m$ over all $2^{2n}$ inputs for $m = 1$ ($4,096$ pairs) and $m = 2$ ($65,536$ pairs).
- **Suite 3:** Verifies Lemma 3's exact mod-2 solution bound ($\le 2^m$ per $R \in \{-2, 0, 2\}$) exhaustively for $m = 1..6$, and verifies Lemma 4's exact weight-forcing lower bound $\|w\|_1 \ge 2^{m+2}$ exhaustively over **all** rational/integer slabs separating $y^*$ from $X_m$ for $m = 1, 2, 3, 4$ via exact `fractions.Fraction` Gaussian elimination across all $2^{2m+1}$ free binary targets.
- **Suite 4:** Directly checks the Lemma 5 Case 2 3-subcube non-coverability obstruction across **all** $p \in L_m$ and **all** $\binom{n}{3}$ coordinate triples for $m = 2, 3, 4, 5$.
