# Disproof of `Conjecture \ref{pi(G) <= pi(Gnd)}` (`arXiv:0905.3949v2`)

**Claim (`arXiv:0905.3949v2`, L1228–1232):** *Let $G$ be any $n$-vertex graph with diameter $d$. Then $\pi(G) \le \pi(G_{n,d})$.*

**Verdict: FALSE.** For **every integer $d \ge 5$**, the odd cycle $G = C_{2d+1}$ has $n = 2d+1$ vertices and diameter $d$, yet $\pi(C_{2d+1}) > \pi(G_{2d+1, d})$. In particular:
- **Smallest counterexample:** $G = C_{11}$ ($n = 11$, $d = 5$), where $\pi(C_{11}) = 43 > 42 = \pi(G_{11, 5})$ (gap $+1$).
- **Smallest even-diameter (tree-comparison) counterexample:** $G = C_{13}$ ($n = 13$, $d = 6$), where $\pi(C_{13}) = 85 > 78 = \pi(G_{13, 6})$ (gap $+7$).
- **Exponential divergence:** $\pi(C_{2d+1}) - \pi(G_{2d+1, d}) = \frac{1}{3} 2^d - \Theta(2^{d/2}) \to +\infty$ as $d \to \infty$.

All proofs below are completely self-contained and verified by exact integer arithmetic in [verify.py](verify.py).

---

## 1. Lower Bound on Odd Cycles $\pi(C_{2d+1})$

**Lemma 1.** *For every integer $d \ge 1$,*
$$\pi(C_{2d+1}) \ge 2 a_d + 1 = \frac{2^{d+2} - (-1)^d}{3}, \qquad \text{where } a_d := \left\lfloor \frac{2^{d+1}}{3} \right\rfloor.$$

*Proof.* Label the vertices of $C_{2d+1}$ cyclically as $0, 1, \dots, 2d$ (indices modulo $2d+1$), and choose root $r = 0$. Clearly $|V(C_{2d+1})| = 2d+1$ and $\operatorname{diam}(C_{2d+1}) = d$.

Define the initial distribution $D_0$ of size $2a_d$ by $D_0(d) = D_0(d+1) = a_d$ and $D_0(v) = 0$ for all $v \notin \{d, d+1\}$. Note that since $3 \nmid 2^{d+1}$, we have $3 a_d \le 2^{d+1} - 1$. (More precisely, $2^{d+1} \equiv 2 \pmod 3$ for even $d$ giving $a_d = (2^{d+1}-2)/3$ and $2a_d + 1 = (2^{d+2}-1)/3$; $2^{d+1} \equiv 1 \pmod 3$ for odd $d$ giving $a_d = (2^{d+1}-1)/3$ and $2a_d + 1 = (2^{d+2}+1)/3$.)

Suppose for contradiction that some finite sequence of legal pebbling moves starting from $D_0$ places at least one pebble on vertex $0$. Truncate the sequence immediately before the **first** move that places a pebble on $0$; thus $D(0) = 0$ holds throughout the truncated sequence, and the final distribution $D^*$ satisfies either $D^*(1) \ge 2$ or $D^*(2d) \ge 2$.

Partition $V(C_{2d+1}) \setminus \{0\} = L \sqcup R$ with $L = \{1, \dots, d\}$ and $R = \{d+1, \dots, 2d\}$. For any distribution $D$ with $D(0) = 0$, define the two nonnegative integer potentials
$$W_L(D) = \sum_{i=1}^{d} 2^{d-i} D(i), \qquad W_R(D) = \sum_{i=d+1}^{2d} 2^{i-(d+1)} D(i),$$
and the two linear combinations
$$\Phi_1(D) = 2 W_L(D) + W_R(D), \qquad \Phi_2(D) = W_L(D) + 2 W_R(D).$$

Check every legal pebbling move $u \to v$ that stays within $L \cup R$:
1. $i \to i-1$ ($2 \le i \le d$): $(\Delta W_L, \Delta W_R) = (-2 \cdot 2^{d-i} + 2^{d-i+1}, 0) = (0, 0) \implies (\Delta \Phi_1, \Delta \Phi_2) = (0, 0)$.
2. $i \to i+1$ ($1 \le i \le d-1$): $(\Delta W_L, \Delta W_R) = (-2 \cdot 2^{d-i} + 2^{d-i-1}, 0) = (-3 \cdot 2^{d-i-1}, 0) \implies \Delta \Phi_1, \Delta \Phi_2 < 0$.
3. $i \to i+1$ ($d+1 \le i \le 2d-1$): $(\Delta W_L, \Delta W_R) = (0, -2 \cdot 2^{i-(d+1)} + 2^{i-d}) = (0, 0) \implies (\Delta \Phi_1, \Delta \Phi_2) = (0, 0)$.
4. $i \to i-1$ ($d+2 \le i \le 2d$): $(\Delta W_L, \Delta W_R) = (0, -2 \cdot 2^{i-(d+1)} + 2^{i-d-2}) = (0, -3 \cdot 2^{i-d-2}) \implies \Delta \Phi_1, \Delta \Phi_2 < 0$.
5. $d \to d+1$: $(\Delta W_L, \Delta W_R) = (-2, +1) \implies (\Delta \Phi_1, \Delta \Phi_2) = (-3, 0)$.
6. $d+1 \to d$: $(\Delta W_L, \Delta W_R) = (+1, -2) \implies (\Delta \Phi_1, \Delta \Phi_2) = (0, -3)$.

In every case, $\Delta \Phi_1 \le 0$ and $\Delta \Phi_2 \le 0$. Because $W_L(D_0) = W_R(D_0) = a_d$, we have
$$\Phi_1(D^*) \le \Phi_1(D_0) = 3 a_d \le 2^{d+1} - 1, \qquad \Phi_2(D^*) \le \Phi_2(D_0) = 3 a_d \le 2^{d+1} - 1.$$
Yet if $D^*(1) \ge 2$, then $W_L(D^*) \ge 2 \cdot 2^{d-1} = 2^d$, so $\Phi_1(D^*) = 2 W_L(D^*) + W_R(D^*) \ge 2^{d+1}$, contradiction. Symmetrically, if $D^*(2d) \ge 2$, then $W_R(D^*) \ge 2 \cdot 2^{d-1} = 2^d$, so $\Phi_2(D^*) = W_L(D^*) + 2 W_R(D^*) \ge 2^{d+1}$, contradiction.

Thus $D_0$ is unsolvable for $r = 0$, proving $\pi(C_{2d+1}) \ge 2a_d + 1 = \frac{2^{d+2}-(-1)^d}{3}$. $\square$

*(Remark: by Pachter–Snevily–Voxman 1995 and `Proposition \ref{t pebbling cycles}` in `arXiv:0905.3949v2` L299, equality holds: $\pi(C_{2d+1}) = \frac{2^{d+2}-(-1)^d}{3}$, e.g. $\pi(C_{11}) = 43$ and $\pi(C_{13}) = 85$.)*

---

## 2. Exact Pebbling Number of $G_{2d+1, d}$

**Lemma 2 (Single-leg delivery).** *Let $P = (u_0, u_1, \dots, u_\ell)$ ($\ell \ge 1$) be an induced path in a graph $G$ whose internal vertices $u_1, \dots, u_{\ell-1}$ have degree $2$ and whose endpoint $u_\ell$ has degree $1$. From any distribution putting $s = \sum_{i=1}^{\ell} D(u_i)$ pebbles on $V(P) \setminus \{u_0\}$, there is a finite sequence of pebbling moves wholly within $P$ that delivers at least $\lfloor s / 2^\ell \rfloor$ pebbles to $u_0$ (without removing any pebble initially on $u_0$ or touching $V(G) \setminus V(P)$).*

*Proof.* Repeatedly apply any move $u_i \to u_{i-1}$ ($1 \le i \le \ell$) while some $u_i$ has at least $2$ pebbles. Each move strictly decreases $\sum_{i=1}^{\ell} i \cdot D(u_i) \ge 0$, so the process terminates. Track $W_P = \sum_{i=1}^{\ell} 2^{\ell-i} D(u_i) + 2^\ell \cdot d_0$, where $d_0$ counts pebbles delivered to $u_0$ via $u_1 \to u_0$. Every move $u_i \to u_{i-1}$ changes $W_P$ by $-2 \cdot 2^{\ell-i} + 2^{\ell-(i-1)} = 0$. Initially $W_P = \sum_{i=1}^\ell 2^{\ell-i} D(u_i) \ge \sum_{i=1}^\ell D(u_i) = s$. At termination, $D'(u_i) \le 1$ for all $1 \le i \le \ell$, so $\sum_{i=1}^\ell 2^{\ell-i} D'(u_i) \le \sum_{i=1}^\ell 2^{\ell-i} = 2^\ell - 1$. Hence $2^\ell d_0 \ge s - (2^\ell - 1)$. Writing $s = 2^\ell q + r$ with $0 \le r \le 2^\ell - 1$, we obtain $2^\ell d_0 \ge 2^\ell q + (r + 1 - 2^\ell) > 2^\ell (q - 1)$; as $d_0$ is an integer, $d_0 \ge q = \lfloor s / 2^\ell \rfloor$. $\square$

**Lemma 3 (Path-prefix delivery).** *Let $L = (u_0, u_1, \dots, u_m)$ ($m \ge 1$) be a path with endpoint $u_m$ of degree $1$ and internal vertices of degree $2$, let $a \in \{1, \dots, m\}$, and suppose a distribution $D$ puts $M$ pebbles on $u_0$, $D(u_i)$ pebbles on $u_i$ ($1 \le i \le m$), and $D(u_a) = 0$. If $u_a$ is not reachable using moves within $L$, then*
$$M + \sum_{i=1}^{a-1} D(u_i) \le 2^a - 1 \qquad \text{and} \qquad \sum_{i=a+1}^{m} D(u_i) \le 2^{m-a} - 1.$$

*Proof.* For the second inequality: if $a = m$ the sum is $0 = 2^0 - 1$; if $a < m$, apply Lemma 2 to the subpath $(u_a, u_{a+1}, \dots, u_m)$ of length $\ell = m - a$. For the first inequality: repeatedly move $u_i \to u_{i+1}$ ($0 \le i \le a-1$) while some $u_i$ has at least $2$ pebbles (this terminates because $\sum_{i=0}^{a-1} (a - i) D(u_i)$ strictly decreases). The potential $W_A = \sum_{i=0}^{a-1} 2^i D(u_i) + 2^a d_a$ (where $d_a$ counts pebbles moved into $u_a$) is invariant under every move $u_i \to u_{i+1}$ (change $-2 \cdot 2^i + 2^{i+1} = 0$). Since $u_a$ is unreachable, $d_a = 0$ at termination and $D'(u_i) \le 1$ for all $0 \le i \le a-1$, so
$$M + \sum_{i=1}^{a-1} D(u_i) \le M + \sum_{i=1}^{a-1} 2^i D(u_i) = W_A = \sum_{i=0}^{a-1} 2^i D'(u_i) \le \sum_{i=0}^{a-1} 2^i = 2^a - 1. \qquad \square$$

**Proposition 4 (Exact value of $\pi(G_{2d+1, d})$).** *For every integer $d \ge 2$,*
$$\pi(G_{2d+1, d}) = \begin{cases} 2^{2m} + 2^{m+1} - 2 & \text{if } d = 2m \ge 2, \\ 2^{2m+1} + 3 \cdot 2^m - 2 & \text{if } d = 2m+1 \ge 3. \end{cases}$$

*Proof.*
**Case 1: Even $d = 2m$ ($m \ge 1$, $n = 4m+1$).** By `arXiv:0905.3949v2` L1149–1154, $\lfloor (n-1)/m \rfloor = \lfloor 4m/m \rfloor = 4$ and $n - m \cdot 4 - 1 = 0$. Thus $G_{4m+1, 2m}$ is a tree with center $v$ and four internally disjoint paths (legs) $L_1, L_2, L_3, L_4$ of length $m$ starting at $v$. (Order: $1 + 4m = 4m+1$; diameter: $2m$.)

*Lower bound:* Let $r$ be the leaf of $L_1$. Put $2^{2m}-1$ pebbles on the leaf of $L_2$, and $2^m-1$ pebbles on each of the leaves of $L_3$ and $L_4$. Total size is $2^{2m} + 2^{m+1} - 3 = N - 1$. To show $r$ is unreachable, truncate any purported sequence immediately before the first pebble reaches $r$, and define $W_j(D) = \sum_{i=1}^m 2^{m-i} D(u_{j,i})$ for $j \in \{2, 3, 4\}$ (where $L_j = (v = u_{j,0}, u_{j,1}, \dots, u_{j,m})$) together with $W_1(D) = D(v) + \sum_{i=1}^{m-1} 2^i D(u_{1,i})$. Track the integer effective supply
$$E(D) := W_1(D) + \lfloor W_2(D)/2^m \rfloor + \lfloor W_3(D)/2^m \rfloor + \lfloor W_4(D)/2^m \rfloor.$$
Check every legal move before the first pebble enters $r$:
- Moving inward within $L_j \setminus \{v\}$: $\Delta W_j = 0 \implies \Delta E = 0$.
- Moving outward within $L_j$ ($j \ge 2$): $\Delta W_j < 0 \implies \Delta E \le 0$.
- Moving $u_{j,1} \to v$ ($j \ge 2$): $\Delta W_1 = +1$ and $\Delta W_j = -2^m \implies \Delta \lfloor W_j/2^m \rfloor = -1 \implies \Delta E = 0$.
- Moving $v \to u_{j,1}$ ($j \ge 2$): $\Delta W_1 = -2$ and $\Delta W_j = +2^{m-1} \implies \Delta \lfloor W_j/2^m \rfloor \le +1 \implies \Delta E \le -1 < 0$!
- Moving outward within $L_1 \setminus \{r\}$: $\Delta W_1 = 0 \implies \Delta E = 0$.
- Moving inward within $L_1$: $\Delta W_1 < 0 \implies \Delta E \le 0$.
Initially $E(D_0) = 0 + \lfloor (2^{2m}-1)/2^m \rfloor + \lfloor (2^m-1)/2^m \rfloor + \lfloor (2^m-1)/2^m \rfloor = (2^m - 1) + 0 + 0 = 2^m - 1$. Yet placing a pebble on $r = u_{1,m}$ requires $D(u_{1,m-1}) \ge 2$, which implies $W_1(D) \ge 2 \cdot 2^{m-1} = 2^m$ and hence $E(D) \ge 2^m$, contradiction! Thus $\pi(G_{4m+1, 2m}) \ge 2^{2m} + 2^{m+1} - 2$. *(This also matches `arXiv:0905.3949v2` L1184–1189.)*

*Upper bound:* Let $D$ be any distribution of size $N = 2^{2m} + 2^{m+1} - 2$ and let $r \in V(G_{4m+1, 2m})$ be any target with $D(r) = 0$. By symmetry assume $r$ lies on $L_1 = (v = u_0, u_1, \dots, u_m)$, say $r = u_a$ with $0 \le a \le m$. For $j \in \{2, 3, 4\}$, let $s_j = \sum_{u \in L_j \setminus \{v\}} D(u) = 2^m q_j + r_j$ with $0 \le r_j \le 2^m - 1$. By Lemma 2, moves inside $L_2, L_3, L_4$ deliver $q_2 + q_3 + q_4$ pebbles to $v$, producing $M_v := D(v) + q_2 + q_3 + q_4$ pebbles on $v$, with
$$D(v) + s_2 + s_3 + s_4 \le D(v) + \sum_{j=2}^4 (2^m q_j + 2^m - 1) \le 2^m M_v + 3(2^m - 1).$$
- If $a = 0$ ($r = v$): if $M_v \ge 1$ we are done; otherwise $M_v = 0$, so $D(v) + s_2 + s_3 + s_4 \le 3(2^m - 1)$, forcing $s_1 = \sum_{i=1}^m D(u_i) \ge N - 3(2^m - 1) = 2^{2m} - 2^m + 1 \ge 2^m$ (for all $m \ge 1$). Lemma 2 on $L_1$ then delivers $\ge 1$ pebble to $v$.
- If $1 \le a \le m$: suppose $r = u_a$ is unreachable. By Lemma 3 applied to $L_1$ with $M = M_v$, we have $M_v + \sum_{i=1}^{a-1} D(u_i) \le 2^a - 1$ and $\sum_{i=a+1}^m D(u_i) \le 2^{m-a} - 1$. Summing all vertices gives
  $$N = |D| \le \bigl(2^m M_v + 3(2^m - 1)\bigr) + \sum_{i=1}^{a-1} D(u_i) + (2^{m-a} - 1)$$
  $$\le 2^m\Bigl(M_v + \sum_{i=1}^{a-1} D(u_i)\Bigr) + 3(2^m - 1) + (2^{m-a} - 1)$$
  $$\le 2^m(2^a - 1) + 3(2^m - 1) + (2^{m-a} - 1) = 2^{m+a} + 2^{m+1} + 2^{m-a} - 4.$$
  - If $a = m$: the RHS equals $2^{2m} + 2^{m+1} + 1 - 4 = 2^{2m} + 2^{m+1} - 3 = N - 1 < N$, contradiction.
  - If $1 \le a \le m-1$: then $2^{m+a} \le 2^{2m-1}$ and $2^{m-a} \le 2^{m-1}$, so the RHS is at most $2^{2m-1} + 2^{m+1} + 2^{m-1} - 4 = (2^{2m} + 2^{m+1} - 2) - (2^{2m-1} - 2^{m-1} + 2) < N$ (since $2^{2m-1} \ge 2^{m-1}$ for all $m \ge 1$), contradiction.

Hence $\pi(G_{4m+1, 2m}) = 2^{2m} + 2^{m+1} - 2$.

**Case 2: Odd $d = 2m+1$ ($m \ge 1$, $n = 4m+3$).** By `arXiv:0905.3949v2` L1156–1162, $q := \lfloor n/(m+1) \rfloor = \lfloor (4m+3)/(m+1) \rfloor = 3$ (since $3m+3 \le 4m+3 < 4m+4$) and remainder $n - 3(m+1) = m$. Thus $G_{4m+3, 2m+1}$ consists of a triangle $K_3$ on hubs $\{h_0, h_1, h_2\}$ with two length-$m$ legs $L_{0,a}, L_{0,b}$ attached to $h_0$, one length-$m$ leg $L_1$ attached to $h_1$, and one length-$m$ leg $L_2$ attached to $h_2$. (Order: $3 + 4m = 4m+3$; diameter: $2m+1$.)

*Lower bound:* Take root $r$ to be the leaf of $L_2$. Place $2^{2m+1} - 1$ pebbles on the leaf of $L_1$, $2^{m+1} - 1$ pebbles on the leaf of $L_{0,a}$, and $2^m - 1$ pebbles on the leaf of $L_{0,b}$. Total size is $N - 1 = 2^{2m+1} + 3 \cdot 2^m - 3$. Using the same floored effective-supply invariant as in Case 1: define $W_L(D) = \sum_{i=1}^m 2^{m-i} D(u_i)$ for each leg $L \in \{L_{0,a}, L_{0,b}, L_1\}$, $W_2(D) = D(h_2) + \sum_{i=1}^{m-1} 2^i D(u_{2,i})$, and
$$F_0(D) = D(h_0) + \lfloor W_{L_{0,a}}(D)/2^m \rfloor + \lfloor W_{L_{0,b}}(D)/2^m \rfloor, \qquad F_1(D) = D(h_1) + \lfloor W_{L_1}(D)/2^m \rfloor,$$
$$E(D) = W_2(D) + \lfloor F_0(D)/2 \rfloor + \lfloor F_1(D)/2 \rfloor.$$
Check every legal move before the first pebble reaches $r$ (note $\lfloor (x + y)/k \rfloor$ increases by at most $\lceil y/k \rceil$):
- Moves within any leg $L \in \{L_{0,a}, L_{0,b}, L_1\}$: $\Delta W_L \le 0 \implies \Delta F_0, \Delta F_1, \Delta E \le 0$.
- Moves from leg $L \in \{L_{0,a}, L_{0,b}\}$ to $h_0$ (resp. $L_1$ to $h_1$): $\Delta W_L = -2^m$ and $\Delta D(h_0) = +1$, so $\Delta F_0 = 0$ (resp. $\Delta F_1 = 0$) and $\Delta E = 0$.
- Moves from $h_0$ into $L \in \{L_{0,a}, L_{0,b}\}$ (resp. $h_1$ into $L_1$): $\Delta D(h_0) = -2$ and $\Delta W_L = +2^{m-1}$, so $\Delta \lfloor W_L/2^m \rfloor \le +1$ and $\Delta F_0 \le -1$ (resp. $\Delta F_1 \le -1$), hence $\Delta E \le 0$.
- Moves $h_0 \to h_2$ or $h_1 \to h_2$: $\Delta F_i = -2$ and $\Delta W_2 = +1$, so $\Delta \lfloor F_i/2 \rfloor = -1$ and $\Delta E = 0$.
- Moves $h_2 \to h_0$ or $h_2 \to h_1$: $\Delta W_2 = -2$ and $\Delta F_i = +1$, so $\Delta \lfloor F_i/2 \rfloor \le +1$ and $\Delta E \le -1$.
- Moves $h_0 \leftrightarrow h_1$: $\Delta F_i = -2, \Delta F_{1-i} = +1 \implies \Delta(\lfloor F_0/2 \rfloor + \lfloor F_1/2 \rfloor) \le -1 + 1 = 0$, so $\Delta E \le 0$.
- Moves within $L_2 \setminus \{r\}$: $\Delta W_2 \le 0 \implies \Delta E \le 0$.
Initially $F_0(D_0) = 0 + \lfloor (2^{m+1}-1)/2^m \rfloor + \lfloor (2^m-1)/2^m \rfloor = 1 + 0 = 1$, $F_1(D_0) = \lfloor (2^{2m+1}-1)/2^m \rfloor = 2^{m+1} - 1$, and $W_2(D_0) = 0$, so $E(D_0) = 0 + \lfloor 1/2 \rfloor + \lfloor (2^{m+1}-1)/2 \rfloor = 2^m - 1$. Yet placing a pebble on $r$ requires $D(u_{2,m-1}) \ge 2$, which implies $W_2(D) \ge 2^m$ and hence $E(D) \ge 2^m$, contradiction! Thus $\pi(G_{4m+3, 2m+1}) \ge 2^{2m+1} + 3 \cdot 2^m - 2$.

*Upper bound:* Let $D$ be any distribution of size $N = 2^{2m+1} + 3 \cdot 2^m - 2$ and let $r$ be any target with $D(r) = 0$. By symmetry, $r$ lies either on $L_2$ (with $h^* = h_2$, and the other two hubs $h', h'' = h_0, h_1$ carrying $3$ legs in total: $L_{0,a}, L_{0,b}, L_1$), or on $L_{0,a}$ (with $h^* = h_0$, carrying one extra leg $L_{0,b}$ directly at $h^*$, and the other two hubs $h', h'' = h_1, h_2$ carrying legs $L_1, L_2$).

- **Subcase 2a ($r \in L_2$, $h^* = h_2$):** Use Lemma 2 on $L_{0,a}, L_{0,b}, L_1$ to deliver $q_{0,a}, q_{0,b}, q_1$ pebbles to $h_0, h_0, h_1$, forming $M_0 = D(h_0) + q_{0,a} + q_{0,b}$ on $h_0$ and $M_1 = D(h_1) + q_1$ on $h_1$, with
  $$D(h_0) + s_{0,a} + s_{0,b} + D(h_1) + s_1 \le 2^m(M_0 + M_1) + 3(2^m - 1).$$
  Then move $\lfloor M_0/2 \rfloor$ pebbles from $h_0$ to $h_2$ and $\lfloor M_1/2 \rfloor$ from $h_1$ to $h_2$, yielding $M^* := D(h_2) + \lfloor M_0/2 \rfloor + \lfloor M_1/2 \rfloor$ pebbles on $h^* = h_2$. Since $M_0 + M_1 \le 2(\lfloor M_0/2 \rfloor + \lfloor M_1/2 \rfloor) + 2 = 2(M^* - D(h_2)) + 2$ and $D(h_2) \le 2^{m+1} D(h_2)$, we obtain
  $$S_{\text{rest}} := D(h_0) + s_{0,a} + s_{0,b} + D(h_1) + s_1 + D(h_2) \le 2^{m+1} M^* + 2^{m+1} + 3(2^m - 1) = 2^{m+1} M^* + 5 \cdot 2^m - 3.$$
- **Subcase 2b ($r \in L_{0,a}$, $h^* = h_0$):** Use Lemma 2 on $L_{0,b}, L_1, L_2$ to deliver $q_{0,b}, q_1, q_2$ pebbles to $h_0, h_1, h_2$, forming $M_1 = D(h_1) + q_1$ and $M_2 = D(h_2) + q_2$, then move $\lfloor M_1/2 \rfloor + \lfloor M_2/2 \rfloor$ to $h_0$, yielding $M^* := D(h_0) + q_{0,b} + \lfloor M_1/2 \rfloor + \lfloor M_2/2 \rfloor$ on $h^* = h_0$. Since $2^m q_{0,b} \le 2^{m+1} q_{0,b}$, $2^m(M_1 + M_2) \le 2^{m+1}(\lfloor M_1/2 \rfloor + \lfloor M_2/2 \rfloor) + 2^{m+1}$, and $D(h_0) \le 2^{m+1} D(h_0)$, we obtain the **exact same inequality**:
  $$S_{\text{rest}} := D(h_0) + s_{0,b} + D(h_1) + s_1 + D(h_2) + s_2 \le 2^{m+1} M^* + 5 \cdot 2^m - 3.$$

In both subcases, let $L^* = (h^* = u_0, u_1, \dots, u_m)$ be the leg containing $r = u_a$ ($0 \le a \le m$):
- If $a = 0$ ($r = h^*$): if $M^* \ge 1$ we are done; else $M^* = 0$, so $S_{\text{rest}} \le 5 \cdot 2^m - 3$, forcing $s^* = \sum_{i=1}^m D(u_i) \ge N - (5 \cdot 2^m - 3) = 2^{2m+1} - 2^{m+1} + 1 \ge 2^m$ (for all $m \ge 1$). Lemma 2 on $L^*$ then delivers $\ge 1$ pebble to $h^*$.
- If $1 \le a \le m$: suppose $r = u_a$ is unreachable. By Lemma 3 applied to $L^*$ with $M = M^*$, we have $M^* + \sum_{i=1}^{a-1} D(u_i) \le 2^a - 1$ and $\sum_{i=a+1}^m D(u_i) \le 2^{m-a} - 1$. Summing all vertices gives
  $$N = |D| \le (2^{m+1} M^* + 5 \cdot 2^m - 3) + \sum_{i=1}^{a-1} D(u_i) + (2^{m-a} - 1)$$
  $$\le 2^{m+1}\Bigl(M^* + \sum_{i=1}^{a-1} D(u_i)\Bigr) + 5 \cdot 2^m - 3 + (2^{m-a} - 1)$$
  $$\le 2^{m+1}(2^a - 1) + 5 \cdot 2^m + 2^{m-a} - 4 = 2^{m+a+1} + 3 \cdot 2^m + 2^{m-a} - 4.$$
  - If $a = m$: the RHS equals $2^{2m+1} + 3 \cdot 2^m + 1 - 4 = 2^{2m+1} + 3 \cdot 2^m - 3 = N - 1 < N$, contradiction.
  - If $1 \le a \le m-1$: then $2^{m+a+1} \le 2^{2m}$ and $2^{m-a} \le 2^{m-1}$, so the RHS is at most $2^{2m} + 3 \cdot 2^m + 2^{m-1} - 4 = N - (2^{2m} - 2^{m-1} + 2) < N$ (since $2^{2m} > 2^{m-1}$ for all $m \ge 1$), contradiction.

Hence $\pi(G_{4m+3, 2m+1}) = 2^{2m+1} + 3 \cdot 2^m - 2$. $\square$

*(Note: only the upper bounds of Proposition 4 are needed to refute `Conjecture \ref{pi(G) <= pi(Gnd)}`; the matching lower bounds are included for completeness.)*

---

## 3. Main Disproof Theorem

**Theorem 1.** *For every integer $d \ge 5$, the graph $G = C_{2d+1}$ has $n = 2d+1$ vertices and diameter $d$, and satisfies $\pi(C_{2d+1}) > \pi(G_{2d+1, d})$. Hence `Conjecture \ref{pi(G) <= pi(Gnd)}` in `arXiv:0905.3949v2` is false.*

*Proof.* Combine Lemma 1 and Proposition 4:
- **Even $d = 2m \ge 6$ ($m \ge 3$):**
  $$\pi(C_{4m+1}) - \pi(G_{4m+1, 2m}) \ge \frac{2^{2m+2} - 1}{3} - \bigl(2^{2m} + 2^{m+1} - 2\bigr) = \frac{2^{2m} - 6 \cdot 2^m + 5}{3} = \frac{(2^m - 1)(2^m - 5)}{3} > 0,$$
  since $2^m \ge 8 > 5$. For $m = 3$ ($n = 13, d = 6$): $\pi(C_{13}) \ge 85 > 78 = \pi(G_{13, 6})$, gap $+7$.
- **Odd $d = 2m+1 \ge 5$ ($m \ge 2$):**
  $$\pi(C_{4m+3}) - \pi(G_{4m+3, 2m+1}) \ge \frac{2^{2m+3} + 1}{3} - \bigl(2^{2m+1} + 3 \cdot 2^m - 2\bigr) = \frac{2^{2m+1} - 9 \cdot 2^m + 7}{3} = \frac{(2^m - 1)(2^{m+1} - 7)}{3} > 0,$$
  since $2^{m+1} \ge 8 > 7$. For $m = 2$ ($n = 11, d = 5$): $\pi(C_{11}) \ge 43 > 42 = \pi(G_{11, 5})$, gap $+1$.

$\blacksquare$

*(Small-$d$ sanity table: $d=2, n=5$: $5 < 6$; $d=3, n=7$: $11 < 12$; $d=4, n=9$: $21 < 22$; $d=5, n=11$: **$43 > 42$**; $d=6, n=13$: **$85 > 78$**; $d=7, n=15$: **$171 > 150$**; $d=8, n=17$: **$341 > 286$**; $d=9, n=19$: **$683 > 558$**; $d=10, n=21$: **$1365 > 1086$**.)*

---

## References

1. D. S. Herscovici, B. D. Hester, and G. H. Hurlbert, *t-Pebbling and Extensions*, `arXiv:0905.3949v2` [math.CO] (2011); *Graphs and Combinatorics* **29**(4), 955–975 (2013, online 2012-03-24). `doi:10.1007/s00373-012-1152-4`
2. L. Pachter, H. S. Snevily, and B. Voxman, *On pebbling graphs*, Congressus Numerantium **107**, 65–80 (1995). `MR1369255`
3. D. Moews, *Pebbling graphs*, Journal of Combinatorial Theory, Series B **55**(2), 244–252 (1992). `doi:10.1016/0095-8956(92)90043-W`
4. L. Postle, *Pebbling graphs of fixed diameter*, Journal of Graph Theory **75**(4), 302–310 (2014, online 2013-02-21). `doi:10.1002/jgt.21736`
