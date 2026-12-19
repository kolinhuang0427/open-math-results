# Disproof of the Poly-Operations Conjecture for Poly Star (and Exact Complexity for $k = 1$)

**Primary-source statement** (N. Rampersad, B. Ravikumar, N. Santean, and J. Shallit, *"A Study on Unique Rational Operations"*, IU South Bend `TR-20071222-1` (2007) / *Theoret. Comput. Sci.* 410 (2009), pp. 2431–2441, lines `98–100`, `403–408`, and `1331–1332`):

For a language $L \subseteq \Sigma^*$, its *poly star* is
$$L^\diamond := \{ w \in \Sigma^+ \mid w \text{ has at least } 2 \text{ distinct factorizations into words of } L \setminus \{\varepsilon\} \} = L^* \setminus L^\circ.$$
*(Note $\varepsilon \notin L^\diamond$.)* The Conjecture (p. 10) states: *"The state complexity results on unique operations (which will be described in the sequel) hold for 'poly' operations as well."* In particular, for unique star (Theorem 3), if $L \setminus \{\varepsilon\}$ is accepted by a complete DFA of $m$ states with $k$ final states, then $\mathrm{sc}(L^\circ) \le U(m, k) := 3^{m-1} + (k+2)3^{m-k-1} - (2^{m-1} + 2^{m-k-1} - 2)$. For $k = 1$, $U(m, 1) = 2 \cdot 3^{m-1} - 3 \cdot 2^{m-2} + 2$.

---

## Theorem (Refutation of the Conjecture & Exact $k = 1$ State Complexity of Poly Star)

Let $L \subseteq \Sigma^*$ be a regular language such that $L \setminus \{\varepsilon\}$ is accepted by a complete DFA $A = (Q, \Sigma, \delta, 0, F)$ with $|Q| = m \ge 2$, $0 \notin F$, and $|F| = 1$.

1. **(Upper bound):** $\mathrm{sc}(L^\diamond) \le 2 \cdot 3^{m-1} - 1$ for all $m \ge 2$.
2. **(Exact sharpness for $m \ge 3$, refuting Theorem 3's bound for poly star):** For every $m \ge 3$, there exists a minimal complete DFA $E_m$ of $m$ states with $1$ final state ($0 \notin F$) over an alphabet of size $2m$ such that
   $$\mathrm{sc}(L(E_m)^\diamond) = 2 \cdot 3^{m-1} - 1 = U(m, 1) + 3 \cdot 2^{m-2} - 3 > U(m, 1).$$
   In particular, $\mathrm{sc}(L(E_3)^\diamond) = 17 > 14 = U(3, 1)$, $\mathrm{sc}(L(E_4)^\diamond) = 53 > 44 = U(4, 1)$, and $\mathrm{sc}(L(E_5)^\diamond) = 161 > 140 = U(5, 1)$, exceeding the unique star bound by $\Theta(2^m)$.
3. **(Boundary $m = 2, k = 1$):** $\mathrm{sc}(L^\diamond) \le 4 < 5 = U(2, 1)$ (and $4$ is attained).

*(Intuition: in unique star, all vectors in $\{0,2\}^m$ reject and are closed under transitions, collapsing into a single dead sink state. In poly star, vectors in $\{0,2\}^m$ with $v_{m-1} = 2$ accept while those with $v_{m-1} = 0$ reject and can transition to $v_{m-1} = 2$, so no sink collapse occurs.)*

---

## 1. The Poly-Star Automaton $B^\diamond$ and Upper Bound ($k = 1$)

Let $A = (Q, \Sigma, \delta, 0, \{m - 1\})$ with $Q = \{0, \dots, m - 1\}$, $m \ge 2$. Write $x \oplus y := \min(x + y, 2)$ on $\{0, 1, 2\}$, $e_r \in \{0, 1, 2\}^m$ for the $r$-th standard basis vector, and $W := \{v \in \{0, 1, 2\}^m \setminus \{\mathbf{0}\} : v_0 \ge v_{m-1}\}$.

Consider the complete DFA $B^\diamond = (W \cup \{\mathrm{init}\}, \Sigma, \delta_B, \mathrm{init}, F_B^\diamond)$, where $F_B^\diamond := \{v \in W : v_{m-1} = 2\}$ and for each $a \in \Sigma$:
- $\delta_B(\mathrm{init}, a) := e_{\delta(0, a)} \oplus \mathbf{1}_{\delta(0, a) = m - 1} e_0$;
- for $v \in W$, letting $v'_r := \bigoplus_{j : \delta(j, a) = r} v_j$ (empty sum $= 0$), set $\delta_B(v, a) := v' \oplus v'_{m-1} e_0$.

As in Theorem 3, for every $w \in \Sigma^+$ with $\delta_B(\mathrm{init}, w) = v$, each entry $v_r$ equals the number (capped at $2$) of factorizations $w = u_1 \cdots u_t z$ with $t \ge 0$, $u_i \in L \setminus \{\varepsilon\}$, $z \in \Sigma^*$, $\delta(0, z) = r$, and $(t, z) \ne (0, \varepsilon)$. Since $0 \notin F$, $v_{m-1}$ equals the number of factorizations of $w$ into $L \setminus \{\varepsilon\}$, capped at $2$ (for $w = a \in \Sigma$, $v_{m-1} = \mathbf{1}_{\delta(0,a)=m-1} \in \{0, 1\}$, correctly rejecting $a$; for $|w| \ge 2$, a factorization $w = u_1 \cdots u_t$ with $u_t = za$ ends at $j = \delta(0, z)$ with $\delta(j, a) = m - 1$). Also $\varepsilon \notin F_B^\diamond$. Hence $L(B^\diamond) = L^\diamond$.

Notice that for every $a \in \Sigma$, $\delta_B(e_0, a) = e_{\delta(0, a)} \oplus \mathbf{1}_{\delta(0, a) = m - 1} e_0 = \delta_B(\mathrm{init}, a)$, and neither $\mathrm{init}$ nor $e_0$ is in $F_B^\diamond$ (since $m \ge 2$, $(e_0)_{m-1} = 0$). Therefore $\mathrm{init}$ and $e_0$ are always equivalent, so $\mathrm{sc}(L^\diamond) \le |W|$. Counting $W$ by $v_{m-1} \in \{0, 1, 2\}$:
- $v_{m-1} = 0$: $3^{m-1} - 1$ nonzero vectors;
- $v_{m-1} = 1$: $2 \cdot 3^{m-2}$ vectors ($v_0 \in \{1, 2\}$);
- $v_{m-1} = 2$: $3^{m-2}$ vectors ($v_0 = 2$).

Thus $|W| = (3^{m-1} - 1) + 2 \cdot 3^{m-2} + 3^{m-2} = 2 \cdot 3^{m-1} - 1$, proving Part 1.

At $m = 2$, $W = \{(1, 0), (2, 0), (1, 1), (2, 1), (2, 2)\}$ has size $5$. We claim $(2, 0)$ and $(2, 1)$ are always equivalent in $B^\diamond$ (for any 2-state complete DFA $A$ with $F = \{1\}$): both are rejecting; for any letter $a \in \Sigma$, let $p = \delta(0, a)$ and $q = \delta(1, a)$.
- If $q = 0$: if $p = 1$, both $(2, 0)$ and $(2, 1)$ map to $(2, 2)$; if $p = 0$, both map to $(2, 0)$.
- If $q = 1$: if $p = 1$, both $(2, 0)$ and $(2, 1)$ map to $(2, 2)$; if $p = 0$, $(2, 0) \mapsto (2, 0)$ and $(2, 1) \mapsto (2, 1)$.

Hence $\delta_B((2, 0), a)$ and $\delta_B((2, 1), a)$ are either identical or equal to $\{(2, 0), (2, 1)\}$ for every $a \in \Sigma$! Since both reject, $(2, 0) \equiv (2, 1)$ unconditionally, giving $\mathrm{sc}(L^\diamond) \le 4 < 5 = U(2, 1)$. (And $4$ is achieved by $A = (\{0,1\}, \{a, b\}, F=\{1\})$ with $a(0)=1, a(1)=0$, $b(0)=0, b(1)=1$: states $(1,0) \xrightarrow{a} (1,1) \xrightarrow{a} (2,1) \xrightarrow{a} (2,2)$ are all reachable and pairwise distinguishable via $\varepsilon, a, a^2$.) This proves Part 3.

---

## 2. Sharpness for All $m \ge 3$ ($k = 1$): The Witness $E_m$

For $m \ge 3$, let $Q = \{0, \dots, m - 1\}$, $q_0 = 0$, $F = \{m - 1\}$, $N := \{1, \dots, m - 2\}$ (nonempty since $m \ge 3$), and
$$\Sigma := \{\mathrm{id}, c\} \cup \{e_{0 \to r} : 1 \le r \le m - 1\} \cup \{e_{m-1 \to r} : 0 \le r \le m - 2\}$$
(size $2m$), where $\mathrm{id}$ is the identity, $c(i) = (i + 1) \bmod m$, and $e_{i \to j}$ maps $i \mapsto j$ and fixes all other states. Clearly $E_m$ is a minimal complete DFA with $m$ states and $1$ final state (reachable and pairwise distinguished by powers of $c$).

Since $\mathrm{init} \equiv e_0$, we prove that in $B^\diamond$ (restricted to $W$ with start state $e_0 = \delta_B(\mathrm{init}, \mathrm{id})$), every state in $W$ is reachable from $e_0$ and all pairs of distinct states in $W$ are distinguishable. Write $v \in W$ as $(v_0, v_N, v_{m-1})$.

### 2.1. Reachability of all $2 \cdot 3^{m-1} - 1$ states in $W$
1. **$(1, v_N, 0)$ for all $v_N \in \{0, 1, 2\}^N$:** For any $r \in N$, the word $e_{0 \to m-1} e_{m-1 \to r}$ maps $(1, u_N, 0) \mapsto (1, u_N, 1) \mapsto (1, u_N \oplus e_r, 0)$ (the first step sends $1$ to $m - 1$, restoring coordinate $0$ to $1$; the second moves it into $r \in N$, clearing $m - 1$ and leaving coordinate $0$ at $1$). Applying $(e_{0 \to m-1} e_{m-1 \to r})^{v_r}$ across all $r \in N$ from $e_0 = (1, \mathbf{0}, 0)$ reaches $(1, v_N, 0)$.
2. **$(2, v_N, 0)$ for all $v_N \in \{0, 1, 2\}^N$:** Apply $e_{0 \to m-1} e_{m-1 \to 0}$ to $(1, v_N, 0)$, giving $(1, v_N, 1) \mapsto (2, v_N, 0)$.
3. **$(0, v_N, 0)$ for all $v_N \in \{0, 1, 2\}^N \setminus \{\mathbf{0}\}$:** Pick $r \in N$ with $v_r \ge 1$, and let $u_N$ replace $v_r$ by $v_r - 1$. Apply $e_{0 \to r}$ to $(1, u_N, 0)$, obtaining $(0, v_N, 0)$.
4. **$(1, v_N, 1)$ for all $v_N \in \{0, 1, 2\}^N$:** Apply $e_{0 \to m-1}$ to $(1, v_N, 0)$.
5. **$(2, v_N, 1)$ for all $v_N \in \{0, 1, 2\}^N$:** Apply $\mathrm{id}$ to $(1, v_N, 1)$.
6. **$(2, v_N, 2)$ for all $v_N \in \{0, 1, 2\}^N$:** Apply $e_{0 \to m-1}$ to $(2, v_N, 0)$.

This covers every state of $W$.

### 2.2. Pairwise distinguishability of all states in $W$
Let $v, w \in W$ be distinct, and pick $j \in Q$ with $v_j \ne w_j$. Note that for any $j \in N = \{1, \dots, m - 2\}$, reading $c^{m - 1 - j}$ moves the entry at $j$ through $j + 1, \dots, m - 1$ without ever passing through $0$, so it lands unchanged at coordinate $m - 1$ (regardless of $v_0, w_0$).

- **Case 1: $2 \in \{v_j, w_j\}$.**
  - If $j = m - 1$, then $\varepsilon$ distinguishes $v$ from $w$ (accepting $2$ and rejecting $0, 1$).
  - If $j \in N$, then $c^{m - 1 - j}$ places $v_j$ and $w_j$ at coordinate $m - 1$, distinguishing $v$ from $w$.
  - If $j = 0$, apply $e_{m-1 \to 1} e_{0 \to m-1}$ (well-defined since $m \ge 3$, so $1 \in N$): the first letter clears coordinate $m - 1$ to $0$ without changing coordinate $0$, and the second moves coordinate $0$ into $m - 1$, producing $(m-1)$-th coordinates $v_0$ and $w_0$, which distinguishes $v$ from $w$.

- **Case 2: $\{v_j, w_j\} = \{0, 1\}$.** Swapping if needed, assume $v_j = 0$ and $w_j = 1$.
  - *Subcase 2a: $j = m - 1$.* Here $v_{m-1} = 0$ and $w_{m-1} = 1$, so $w_0 \in \{1, 2\}$. If $v_0 \ne w_0$ and $2 \in \{v_0, w_0\}$, Case 1 applies at coordinate $0$. Otherwise $(v_0, w_0) \in \{(0, 1), (1, 1), (2, 2)\}$:
    - If $(v_0, w_0) \in \{(0, 1), (1, 1)\}$, apply $e_{0 \to m-1}$: coordinate $m - 1$ becomes $v_0 \oplus 0 \in \{0, 1\}$ for $v$ (rejects) and $1 \oplus 1 = 2$ for $w$ (accepts).
    - If $(v_0, w_0) = (2, 2)$, apply $e_{0 \to 1} e_{0 \to m-1}$: first $e_{0 \to 1}$ moves $2$ from coordinate $0$ to $1 \in N$, leaving $v'_0 = 0, v'_{m-1} = 0$ and $w'_0 = 1, w'_{m-1} = 1$; then $e_{0 \to m-1}$ yields $(m-1)$-th coordinates $0$ for $v$ (rejects) and $2$ for $w$ (accepts).
  - *Subcase 2b: $j \in N$.* Apply $c^{m - 1 - j}$, which moves $v_j = 0$ and $w_j = 1$ unchanged to coordinate $m - 1$, reducing directly to Subcase 2a.
  - *Subcase 2c: $j = 0$.* Here $v_0 = 0$ (forcing $v_{m-1} = 0$) and $w_0 = 1$ (forcing $w_{m-1} \in \{0, 1\}$). If $w_{m-1} = 1$, Subcase 2a applies directly; if $w_{m-1} = 0$, apply $e_{0 \to m-1}$, giving $(m-1)$-th coordinates $0$ for $v$ and $1$ for $w$, which reduces to Subcase 2a.

Hence all $2 \cdot 3^{m-1} - 1$ states of $W$ are reachable and pairwise distinguishable, so $\mathrm{sc}(L(E_m)^\diamond) = 2 \cdot 3^{m-1} - 1$. Since
$$2 \cdot 3^{m-1} - 1 - U(m, 1) = (2 \cdot 3^{m-1} - 1) - (2 \cdot 3^{m-1} - 3 \cdot 2^{m-2} + 2) = 3 \cdot 2^{m-2} - 3 > 0$$
for every $m \ge 3$, the poly-operations Conjecture is false. $\square$

---

## 3. Verification

Run `.venv/bin/python -B -W error -u targets/rampersad-2009-poly-star-conjecture/verify.py` (pure Python stdlib, exact integer arithmetic, zero floats). It checks brute-force agreement with the exact definition of $L^\diamond$, exact bound $4 < 5$ over all $2^2 = 4$ transformations on $\{0, 1\}$ at $m = 2, k = 1$ (plus $(2,0)\equiv(2,1)$), minimality and exact minimized DFA size $2 \cdot 3^{m-1} - 1 > U(m, 1)$ for $m = 3, 4, 5, 6$, and every constructive reachability and distinguishing word in Section 2 for $m = 3, 4$.
