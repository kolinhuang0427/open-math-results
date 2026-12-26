# Counterexample: Conjecture 86 of Li and Wu (*DMTCS* **16:2**, 2015, p. 156)

## Conjecture Statement

Let $G = (V, E)$ be a finite simple graph. Its *square* $G^2$ has vertex set $V$ and edges $\{u, v\}$ ($u \ne v$) whenever $d_G(u, v) \le 2$. An ordering $\pi = (\pi_1, \dots, \pi_n)$ of $V(H)$ ($n \ge 3$) is a *$2$-thick Hamiltonian vertex ordering* of $H$ if:
1. $\pi_i \pi_{i+1} \in E(H)$ for every $i \in \{1, \dots, n - 1\}$ (i.e., $\pi$ is a Hamiltonian path of $H$), and
2. $d_{H,\pi}(i) := |\{j \in \{i + 1, \dots, n\} : \pi_i \pi_j \in E(H)\}| \ge \min\{2, n - i\}$ for every $i \in \{1, \dots, n\}$.

Equivalently, $\pi$ is a Hamiltonian path of $H$ such that $d_{H,\pi}(i) \ge 2$ for all $i \in \{1, \dots, n - 3\}$ and $\{\pi_{n-2}, \pi_{n-1}, \pi_n\}$ induces a triangle $K_3$ in $H$. The class of graphs admitting a $2$-thick Hamiltonian vertex ordering is denoted $\mathcal{F}^2$ (rendered as a script $F^2$ in the source PDF, p. 131).

**Conjecture 86 (Li & Wu 2015, p. 156).** *Let $G$ be a connected graph such that $G^2$ is Hamiltonian. Then it holds $G^2 \in \mathcal{F}^2$.*

---

## Theorem 1 (Disproof for Every Order $n \ge 9$)

For every integer $n \ge 9$, define the graph $G_n$ on $n$ vertices
$$V(G_n) := \{x_1, x_2, x_3, s_1, s_2, s_3, t_1, t_2, t_3\} \cup \{\ell_1, \dots, \ell_{n-9}\}$$
with edge set
$$E(G_n) := \{x_1 x_2, x_2 x_3, x_3 x_1\} \cup \{x_i s_i, s_i t_i : i \in \{1, 2, 3\}\} \cup \{x_1 \ell_j : j \in \{1, \dots, n - 9\}\}.$$
(For $n = 9$, the leaf set $\{\ell_1, \dots, \ell_{n-9}\}$ is empty and $G_9$ is a triangle with a length-$2$ path attached to each vertex, having $9$ vertices and $9$ edges.)

**Claim.** *For every integer $n \ge 9$:*
1. *$G_n$ is a finite, simple, connected graph on $n$ vertices.*
2. *$G_n^2$ is Hamiltonian.*
3. *$G_n^2 \notin \mathcal{F}^2$ (indeed, $\mathcal{H}(G_n^2) = 1$).*

*Proof.*
1. Every $s_i$ is adjacent to $x_i$, every $t_i$ is adjacent to $s_i$, every $\ell_j$ is adjacent to $x_1$, and $\{x_1, x_2, x_3\}$ forms a triangle. Hence $G_n$ is finite, simple, and connected.

2. Consider the cyclic ordering of all $n$ vertices of $G_n$:
   $$C := \bigl(t_1,\, s_1,\, \ell_1,\, \ell_2,\, \dots,\, \ell_{n-9},\, x_2,\, t_2,\, s_2,\, x_3,\, t_3,\, s_3,\, x_1\bigr).$$
   (When $n = 9$, $s_1$ is immediately followed by $x_2$.) Every consecutive pair lies at distance at most $2$ in $G_n$:
   - $d_{G_n}(t_i, s_i) = 1$ for $i = 1, 2, 3$;
   - $d_{G_n}(x_2, t_2) = d_{G_n}(x_3, t_3) = d_{G_n}(x_1, t_1) = 2$ (via $s_2, s_3, s_1$);
   - $d_{G_n}(s_2, x_3) = d_{G_n}(s_3, x_1) = 2$ (via $x_2, x_3$);
   - if $n = 9$, $d_{G_n}(s_1, x_2) = 2$ (via $x_1$);
   - if $n \ge 10$, $d_{G_n}(s_1, \ell_1) = 2$ (via $x_1$), $d_{G_n}(\ell_j, \ell_{j+1}) = 2$ (via $x_1$) for $1 \le j \le n - 10$, and $d_{G_n}(\ell_{n-9}, x_2) = 2$ (via $x_1$).
   Hence $C$ is a Hamiltonian cycle of $G_n^2$, so $G_n^2$ is Hamiltonian (and in particular $G_n^2 \in \mathcal{F}^1$).

3. For each $i \in \{1, 2, 3\}$, the unique vertex at distance $1$ from $t_i$ in $G_n$ is $s_i$, and the unique vertex at distance $2$ from $t_i$ in $G_n$ is $x_i$ (since $N_{G_n}(s_i) = \{t_i, x_i\}$). Therefore
   $$N_{G_n^2}(t_i) = \{s_i, x_i\}, \qquad \deg_{G_n^2}(t_i) = 2 \qquad (i = 1, 2, 3).$$
   Moreover, for any distinct $i, j \in \{1, 2, 3\}$, the shortest path from $t_i$ to $t_j$ in $G_n$ is $t_i - s_i - x_i - x_j - s_j - t_j$, which has length $d_{G_n}(t_i, t_j) = 5 > 2$. Hence $\{t_1, t_2, t_3\}$ is an independent set in $G_n^2$.

   Suppose for contradiction that $G_n^2$ admits a $2$-thick Hamiltonian vertex ordering $\pi = (\pi_1, \dots, \pi_n)$. For every index $r \in \{2, \dots, n - 3\}$:
   - $\pi_{r-1} \in N_{G_n^2}(\pi_r)$ (since $\pi$ is a Hamiltonian path of $G_n^2$), and
   - $|N_{G_n^2}(\pi_r) \cap \{\pi_{r+1}, \dots, \pi_n\}| \ge 2$ (since $\pi$ is $2$-thick and $n - r \ge 3$).
   Because $\pi_{r-1} \notin \{\pi_{r+1}, \dots, \pi_n\}$, this forces $\deg_{G_n^2}(\pi_r) \ge 3$. Consequently, no vertex in $\{t_1, t_2, t_3\}$ can occupy any position $r \in \{2, \dots, n - 3\}$, so
   $$\{t_1, t_2, t_3\} \subseteq \{\pi_1, \pi_{n-2}, \pi_{n-1}, \pi_n\}.$$
   By the pigeonhole principle, at least two distinct vertices $t_i, t_j$ belong to $\{\pi_{n-2}, \pi_{n-1}, \pi_n\}$. Since $\pi$ is $2$-thick, the last three vertices $\{\pi_{n-2}, \pi_{n-1}, \pi_n\}$ must induce a triangle $K_3$ in $G_n^2$, forcing $t_i t_j \in E(G_n^2)$. This contradicts $d_{G_n}(t_i, t_j) = 5 > 2$.

   Therefore $G_n^2 \notin \mathcal{F}^2$ (and since $G_n^2$ is Hamiltonian, $\mathcal{H}(G_n^2) = 1$). $\blacksquare$

*(Note: in fact, step 3 proves the stronger obstruction that any graph $H$ on $n \ge 5$ vertices containing an independent set of three degree-$2$ vertices satisfies $H \notin \mathcal{F}^2$.)*

---

## Remark (Second Infinite Family: $C_m$ with $P_2$-Tails, $m \ge 3$)

For every integer $m \ge 3$, let $S_m$ be the $3m$-vertex graph obtained from the cycle $C_m = (x_1, \dots, x_m)$ by attaching a length-$2$ path $x_i - s_i - t_i$ to each $x_i$. Then $S_m$ is connected, $S_m^2$ has the Hamiltonian cycle
$$(t_1, s_1, x_2, t_2, s_2, \dots, x_m, t_m, s_m, x_1),$$
and $\{t_1, \dots, t_m\}$ is an independent set of $m \ge 3$ vertices of degree $2$ in $S_m^2$, so the exact same argument yields $S_m^2 \notin \mathcal{F}^2$. (Note $S_3 = G_9$.)

*(Remark: unlike Example 65 of the paper, where $S(K_{1,m})$ for $m \ge 5$ already fails $G^2 \in \mathcal{F}^1$, our families $G_n$ and $S_m$ have Hamiltonian squares $G^2 \in \mathcal{F}^1 \setminus \mathcal{F}^2$. Note $G_n$ is $1$-connected; whether every $2$-connected graph $G$ satisfies $G^2 \in \mathcal{F}^2$ is not addressed here.)*
