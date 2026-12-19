# Counting Perfect Matchings in Arbitrary Graphs Modulo $2^k$ in $\oplus\mathrm{L}$

**Target:** Mark Braverman, Raghav Kulkarni, and Sambuddha Roy, *"Parity Problems in Planar Graphs"*, ECCC TR07-035 (2007), §7 (p. 25); *CCC 2007* (`DOI:10.1109/CCC.2007.23`); journal version *"Space-Efficient Counting in Graphs on Surfaces"*, *Comput. Complex.* (2009) (`DOI:10.1007/s00037-009-0266-4`).

We prove affirmatively that for every constant integer $k \ge 1$, counting the number of perfect matchings modulo $2^k$ in any undirected graph $G$ (ignoring any self-loops, and outputting $0$ if $|V(G)|$ is odd) — and more generally computing the Hafnian $\mathrm{Haf}(A) \bmod 2^k$ of any symmetric integer matrix $A \in \mathbb{Z}^{2n \times 2n}$ with zero diagonal (binary-encoded entries) — lies in $\oplus\mathrm{L}$ (in the sense that for every fixed $r \in \{0, \dots, 2^k - 1\}$, deciding $\mathrm{Haf}(A) \equiv r \pmod{2^k}$ lies in $\oplus\mathrm{L}$, every output bit $\mathrm{bit}_j(\mathrm{Haf}(A) \bmod 2^k)$ for $0 \le j < k$ lies in $\oplus\mathrm{L}$, and computing the full $k$-bit residue lies in $\mathrm{FL}^{\oplus\mathrm{L}}$, hence in logspace-uniform $\mathrm{NC}^2$).

*(Note: the remaining questions in TR07-035 §7 — permanent modulo non-constant powers of $2$, higher-genus-free proof of Theorem 17, and $\mathbb{Z}_2$-rank of planar adjacency matrices — are not addressed here.)*

---

## 1. Preliminaries and Definitions

Let $V = \{0, 1, \dots, 2n - 1\}$ with its standard linear order $<$. An undirected edge of $K_{2n}$ is written $e = (a, b)$ with $a < b$. Let $\mathrm{PM}(K_{2n})$ denote the set of all perfect matchings of $K_{2n}$.

For a symmetric matrix $A \in \mathbb{Z}^{2n \times 2n}$ with $A_{ii} = 0$, the **Hafnian** is
$$\mathrm{Haf}(A) := \sum_{M \in \mathrm{PM}(K_{2n})} \mathrm{wt}_A(M), \qquad \mathrm{wt}_A(M) := \prod_{(u, v) \in M} A_{u, v}.$$
When $A$ is the adjacency matrix of a simple undirected graph $G = (V, E)$ (or of a loopless graph obtained by zeroing the diagonal, since self-loops never participate in perfect matchings), $\mathrm{Haf}(A) = \#\mathrm{PM}(G)$. If $|V(G)|$ is odd, $\#\mathrm{PM}(G) = 0$, which is decided and output immediately in $O(\log |V(G)|)$ space.

Define the **canonical skew-symmetric matrix** $T = T(A) \in \mathbb{Z}^{2n \times 2n}$ by
$$T_{u, v} := \begin{cases} A_{u, v} & \text{if } u < v, \\ -A_{u, v} & \text{if } u > v, \\ 0 & \text{if } u = v. \end{cases}$$
The **Pfaffian** of any skew-symmetric matrix $B \in \mathbb{Z}^{2m \times 2m}$ (on an ordered vertex set $W = \{w_0 < \dots < w_{2m-1}\}$) is
$$\mathrm{Pf}(B) := \sum_{M \in \mathrm{PM}(K_W)} \mathrm{sgn}(\sigma_M) \prod_{(u, v) \in M} B_{u, v},$$
where $\sigma_M$ is the permutation listing the edges $(u_1, v_1), \dots, (u_m, v_m)$ of $M$ with $u_t < v_t$ and $u_1 < u_2 < \dots < u_m$, i.e. $(\sigma_M(0), \sigma_M(1), \dots, \sigma_M(2m-1)) = (u_1, v_1, \dots, u_m, v_m)$. (By convention $\mathrm{Pf}(\emptyset) = \mathrm{Haf}(\emptyset) = 1$.)

Two vertex-disjoint edges $e = (a, b)$ and $f = (c, d)$ ($a < b$, $c < d$) **cross** if either $a < c < b < d$ or $c < a < d < b$. Let $\mathrm{Cross}(K_{2n})$ be the set of all unordered crossing pairs $\{e, f\}$ in $K_{2n}$ (so $|\mathrm{Cross}(K_{2n})| = \binom{2n}{4}$). For any (partial or perfect) matching $E_0 \subseteq E(K_{2n})$, define its **crossing number** and **sign** by
$$\mathrm{cr}(E_0) := \bigl|\bigl\{\{e, f\} \in \mathrm{Cross}(K_{2n}) : e, f \in E_0\bigr\}\bigr|, \qquad \mathrm{sgn}(E_0) := (-1)^{\mathrm{cr}(E_0)}.$$
For a partial matching $E_0$ and an edge $g$ vertex-disjoint from $E_0$, write
$$c(E_0, g) := \bigl|\{e \in E_0 : e \text{ crosses } g\}\bigr|.$$

**Lemma 1 (Crossing parity equals permutation sign).** For any ordered vertex set $W$ of size $2m$ and any perfect matching $M \in \mathrm{PM}(K_W)$, we have $\mathrm{sgn}(\sigma_M) = (-1)^{\mathrm{cr}(M)}$.

*Proof.* Consider two distinct edges $e_i = (u_i, v_i)$ and $e_j = (u_j, v_j)$ of $M$ with $i < j$, so $u_i < u_j$, $u_i < v_i$, and $u_j < v_j$. Within each edge, $u_i < v_i$ contributes $0$ inversions to $\sigma_M$. Between the pairs $(u_i, v_i)$ and $(u_j, v_j)$: since $u_i < u_j < v_j$, the entry $u_i$ forms $0$ inversions with $\{u_j, v_j\}$; the entry $v_i$ forms $0$ inversions if $v_i < u_j$, $1$ inversion if $u_j < v_i < v_j$ (precisely when $e_i$ and $e_j$ cross), and $2$ inversions if $v_i > v_j$. In every case the inversion count between $e_i$ and $e_j$ is congruent modulo $2$ to $\mathbf{1}[e_i \text{ crosses } e_j]$. Summing over all $i < j$ yields $\mathrm{inv}(\sigma_M) \equiv \mathrm{cr}(M) \pmod 2$. $\square$

*(In particular, crossing is determined purely by the relative order of endpoints, so for any subset $W \subseteq V$ with the induced order, $\mathrm{cr}$ and $\mathrm{sgn}$ agree between $W$ and $V$.)*

---

## 2. Exact Crossing-Pair Binomial Pfaffian Congruence

For any partial matching $E_0$ of $K_{2n}$, let $V(E_0)$ be the set of $2|E_0|$ vertices covered by $E_0$, and let $W(E_0) := V \setminus V(E_0)$ with the induced order. Define the skew-symmetric matrix $T^{(E_0)}$ indexed by $W(E_0)$ via
$$T^{(E_0)}_{u, v} := (-1)^{c(E_0, (u, v))} T_{u, v} \qquad (u, v \in W(E_0), \ u \neq v),$$
and $T^{(E_0)}_{u, u} := 0$. (Here $(u, v)$ denotes the unordered edge $\{\min(u,v), \max(u,v)\}$.)

**Theorem 2 (Exact congruence modulo $2^k$).** For every integer $k \ge 1$, every $n \ge 0$, and every symmetric matrix $A \in \mathbb{Z}^{2n \times 2n}$ with zero diagonal,
$$\mathrm{Haf}(A) \equiv \sum_{s=0}^{k-1} (-2)^s \sum_{\substack{S \in \binom{\mathrm{Cross}(K_{2n})}{s} \\ E_S \text{ is a matching}}} \mathrm{sgn}(E_S) \left(\prod_{(u, v) \in E_S} A_{u, v}\right) \mathrm{Pf}\bigl(T^{(E_S)}\bigr) \pmod{2^k},$$
where for each $S \in \binom{\mathrm{Cross}(K_{2n})}{s}$, $E_S := \bigcup_{\{e, f\} \in S} \{e, f\}$ denotes the set of distinct edges appearing in pairs of $S$ (for $s = 0$, $S = \emptyset$ and $E_\emptyset = \emptyset$).

*Proof.* For every perfect matching $M \in \mathrm{PM}(K_{2n})$, set $c := \mathrm{cr}(M) \ge 0$. By the binomial theorem,
$$(-1)^c = (1 - 2)^c = \sum_{s=0}^{c} (-2)^s \binom{c}{s} \equiv \sum_{s=0}^{k-1} (-2)^s \binom{c}{s} \pmod{2^k},$$
since $2^k \mid (-2)^s$ for all $s \ge k$ (and $\binom{c}{s} = 0$ for $s > c$). Multiplying both sides by $(-1)^c$ gives
$$1 = (-1)^{2c} \equiv \sum_{s=0}^{k-1} (-2)^s \binom{\mathrm{cr}(M)}{s} (-1)^{\mathrm{cr}(M)} \pmod{2^k}.$$
Multiply by $\mathrm{wt}_A(M)$ and sum over all $M \in \mathrm{PM}(K_{2n})$:
$$\mathrm{Haf}(A) \equiv \sum_{s=0}^{k-1} (-2)^s \sum_{M \in \mathrm{PM}(K_{2n})} \binom{\mathrm{cr}(M)}{s} (-1)^{\mathrm{cr}(M)} \mathrm{wt}_A(M) \pmod{2^k}.$$
For a fixed $M \in \mathrm{PM}(K_{2n})$ and $0 \le s \le k - 1$, let $\mathrm{Cross}(M) := \{\{e, f\} \in \mathrm{Cross}(K_{2n}) : e, f \in M\}$; then $|\mathrm{Cross}(M)| = \mathrm{cr}(M)$, so $\binom{\mathrm{cr}(M)}{s}$ counts the $s$-element subsets $S \in \binom{\mathrm{Cross}(K_{2n})}{s}$ such that $E_S \subseteq M$. Note that whenever $E_S \subseteq M$, $E_S$ is automatically a (partial) matching. Exchanging the order of summation gives
$$\sum_{M \in \mathrm{PM}(K_{2n})} \binom{\mathrm{cr}(M)}{s} (-1)^{\mathrm{cr}(M)} \mathrm{wt}_A(M) = \sum_{\substack{S \in \binom{\mathrm{Cross}(K_{2n})}{s} \\ E_S \text{ is a matching}}} \sum_{\substack{M \in \mathrm{PM}(K_{2n}) \\ E_S \subseteq M}} (-1)^{\mathrm{cr}(M)} \mathrm{wt}_A(M).$$
Now fix any $S$ for which $E_S$ is a matching. Writing each $M \supseteq E_S$ uniquely as $M = E_S \sqcup M'$ with $M' \in \mathrm{PM}(K_{W(E_S)})$, the unordered pairs of distinct edges of $M$ partition into pairs in $E_S$, pairs in $M'$, and cross pairs between $E_S$ and $M'$. Hence
$$\mathrm{cr}(M) = \mathrm{cr}(E_S) + \mathrm{cr}(M') + \sum_{g \in M'} c(E_S, g),$$
so $(-1)^{\mathrm{cr}(M)} = \mathrm{sgn}(E_S) \cdot (-1)^{\mathrm{cr}(M')} \cdot \prod_{g \in M'} (-1)^{c(E_S, g)}$. Also $\mathrm{wt}_A(M) = \bigl(\prod_{(u,v)\in E_S} A_{u,v}\bigr) \prod_{(u,v)\in M'} T_{u,v}$ (since $T_{u,v} = A_{u,v}$ for $u < v$). By Lemma 1 applied to $W(E_S)$,
$$\begin{aligned}
\sum_{\substack{M \in \mathrm{PM}(K_{2n}) \\ E_S \subseteq M}} (-1)^{\mathrm{cr}(M)} \mathrm{wt}_A(M)
&= \mathrm{sgn}(E_S) \left(\prod_{(u,v) \in E_S} A_{u,v}\right) \sum_{M' \in \mathrm{PM}(K_{W(E_S)})} \mathrm{sgn}(\sigma_{M'}) \prod_{(u,v) \in M'} \bigl((-1)^{c(E_S, (u,v))} T_{u,v}\bigr) \\
&= \mathrm{sgn}(E_S) \left(\prod_{(u,v) \in E_S} A_{u,v}\right) \mathrm{Pf}\bigl(T^{(E_S)}\bigr).
\end{aligned}$$
Substituting back yields the claimed congruence. $\square$

*(Remark: when pairs in $S$ share an edge, $E_S$ is the deduplicated union, so $|E_S| \le 2s$ and each edge of $E_S$ appears exactly once in $\prod_{(u,v)\in E_S} A_{u,v}$. Note also that every term depends only on $A_{u,v} \bmod 2^k$.)*

---

## 3. Computing $\mathrm{Haf}(A) \bmod 2^k$ via a Uniform-Depth Logspace Machine

Recall that $\mathrm{GapL}$ is the class of functions $f : \{0, 1\}^* \to \mathbb{Z}$ of the form $f(x) = \#\mathrm{acc}_{\widehat{M}}(x) - \#\mathrm{rej}_{\widehat{M}}(x)$ for some nondeterministic logspace Turing machine $\widehat{M}$.

We recall the classical combinatorial Pfaffian characterization of Mahajan, Subramanya, and Vinay (1999/2004; see also Rote 2001, Theorem 4, eq. (21)):

**Fact 3 (MSV 1999/2004; Rote 2001, Theorem 4).** Let $B \in \mathbb{Z}^{2m \times 2m}$ ($m \ge 1$) be a skew-symmetric matrix indexed by $\{0, 1, \dots, 2m-1\}$. Let $M_0 = \{(2t, 2t+1) : 0 \le t < m\}$ with mate map $\mu(t) = t \oplus 1$ and matrix $B_0$ having $(B_0)_{2t, 2t+1} = +1$ and $(B_0)_{2t+1, 2t} = -1$. An *$M_0$-alternating clow* of even length $2\ell$ is a sequence $(c_0, c_1, \dots, c_{2\ell-1})$ with even head $c_0 < c_r$ for all $r \ge 1$, $c_{2t+2} = \mu(c_{2t+1})$ for $0 \le t < \ell - 1$, and $c_{2\ell-1} = c_0 + 1$ (so the forced $M_0$-edges are $(c_1, c_2), (c_3, c_4), \dots, (c_{2\ell-1}, c_0)$). An *$M_0$-alternating clow sequence* $\mathcal{C} = (C_1, \dots, C_q)$ is a sequence of $M_0$-alternating clows with strictly increasing heads and total length $2m$. Then, as an exact identity over $\mathbb{Z}$,
$$\mathrm{Pf}(B) = \sum_{\mathcal{C}} (-1)^q \prod_{r=1}^q \prod_{t=0}^{\ell_r - 1} B_{c^{(r)}_{2t},\, c^{(r)}_{2t+1}}\, (B_0)_{c^{(r)}_{2t+1},\, c^{(r)}_{2t+2}}$$
(indices mod $2\ell_r$). Equivalently, writing $m$ consecutive $B$-steps:
- start with any even $h \in \{0, 2, \dots, 2m-2\}$ and $v \in \{h+1, \dots, 2m-1\}$, with running weight $B_{h, v}$;
- for each of the next $m - 1$ steps, given $(h, v)$:
  - if $v = h + 1$, close the current clow (note $(B_0)_{h+1, h} \cdot (-1) = (-1)(-1) = +1$, so no sign change), pick any even $h' > h$ and $v' \in \{h'+1, \dots, 2m-1\}$, multiply by $B_{h', v'}$, and move to $(h', v')$;
  - if $v > h + 1$, take the forced $M_0$-edge $v \to \mu(v)$ (multiplying by $(B_0)_{v, \mu(v)} = (-1)^{v \bmod 2}$), pick any $v' \in \{h+1, \dots, 2m-1\}$, multiply by $B_{\mu(v), v'}$, and move to $(h, v')$;
- after $m$ total $B$-steps, retain only states with $v = h + 1$ (again $(B_0)_{h+1, h} \cdot (-1) = +1$).

**Lemma 4.** Fix a constant integer $k \ge 1$. There exists a nondeterministic logspace Turing machine $M$ with three leaf labels $\{\mathrm{acc}, \mathrm{rej}, \mathrm{neu}\}$ such that on every symmetric zero-diagonal matrix $A \in \mathbb{Z}^{2n \times 2n}$ (with binary-encoded entries of total input bit-length $N$):
1. $M$ uses $O(k \log n) = O(\log N)$ work space;
2. every computation path of $M$ is a full binary branching sequence of exact uniform depth $L_0(n)$ (with $L_0(n) = k$ for $n < 2k$, and $L_0(n) = \lceil \log_2 k \rceil + 4(k-1)\lceil \log_2(2n) \rceil + k + n(2\lceil \log_2(2n) \rceil + k)$ for $n \ge 2k$), so $\#\mathrm{acc}_M(A) + \#\mathrm{rej}_M(A) + \#\mathrm{neu}_M(A) = 2^{L_0(n)}$;
3. $\#\mathrm{acc}_M(A) - \#\mathrm{rej}_M(A) \equiv \mathrm{Haf}(A) \pmod{2^k}$.

*(In particular, replacing each $\mathrm{neu}$ leaf of $M$ by a 1-bit split into one $\mathrm{acc}$ and one $\mathrm{rej}$ leaf gives a standard 2-outcome $\mathrm{GapL}$ machine $\widehat{M}$ with $\#\mathrm{acc}_{\widehat{M}}(A) - \#\mathrm{rej}_{\widehat{M}}(A) \equiv \mathrm{Haf}(A) \pmod{2^k}$. Note that $\widehat{M}$ need not have uniform depth, whereas Theorem 5 below uses the 3-outcome uniform-depth machine $M$ directly.)*

*Proof.* For $n < 2k$, deterministically enumerate all $(2n - 1)!! = O(1)$ matchings to compute $\mathrm{Haf}(A) \bmod 2^k \in \{0, \dots, 2^k - 1\}$ in $O(k)$ space (reading only the least significant $k$ bits and sign bit of each matrix entry as in Step 2 below). Then read $L_0(n) = k$ binary bits $c \in \{0, \dots, 2^k - 1\}$, outputting $\mathrm{acc}$ if $c < \mathrm{Haf}(A) \bmod 2^k$ and $\mathrm{neu}$ otherwise. This gives $\#\mathrm{acc}_M - \#\mathrm{rej}_M = \mathrm{Haf}(A) \bmod 2^k$ and $\#\mathrm{acc}_M + \#\mathrm{rej}_M + \#\mathrm{neu}_M = 2^k$.

Assume now $n \ge 2k$. Set $b := \lceil \log_2(2n) \rceil$ and $w_s := (-2)^s \bmod 2^k \in \{0, \dots, 2^k - 1\}$ for $0 \le s < k$. Maintain a 1-bit flag `dead` (initially $0$): whenever a validity check fails or a zero weight occurs, set `dead := 1`, keep consuming all remaining scheduled binary choices, and output $\mathrm{neu}$ at the final step. (Note that `dead = 1` produces exclusively $\mathrm{neu}$ leaves, contributing $0$ to both $\#\mathrm{acc}_M$ and $\#\mathrm{rej}_M$.)

1. **Guess $S$ ($\lceil \log_2 k \rceil + 4(k-1)b$ binary bits):** Read $\lceil \log_2 k \rceil$ bits for $s$ (if $s \ge k$, set `dead := 1`). Read $k - 1$ quadruples $p_t = (a_t, c_t, b_t, d_t) \in \{0, \dots, 2^b - 1\}^4$. For $t > s$, require $p_t = (0, 0, 0, 0)$; for $1 \le t \le s$, require $0 \le a_t < c_t < b_t < d_t < 2n$ and (if $t \ge 2$) $p_{t-1} <_{\mathrm{lex}} p_t$ (else set `dead := 1`). Each valid $S \in \binom{\mathrm{Cross}(K_{2n})}{s}$ has a unique encoding.
2. **Check matching and compute $w_S$ ($k$ binary bits):** Form the deduplicated edge list $E_S$ (at most $2s \le 2k - 2$ edges) and check in $O(k^2)$ comparisons that all endpoints in $E_S$ are pairwise distinct (else `dead := 1`). Count $\mathrm{cr}(E_S)$ in $O(k^2)$ comparisons to obtain $\mathrm{sgn}(E_S) \in \{+1, -1\}$. For each edge $(u, v) \in E_S$, scan the binary representation of $A_{u,v}$ with a $k$-bit register to extract $A_{u,v} \bmod 2^k \in \{0, \dots, 2^k - 1\}$ without division (in two's complement, keep the least significant $k$ bits; in sign-magnitude, keep the least significant $k$ bits and negate modulo $2^k$ if the sign bit is negative). Compute
   $$w_S := \bigl(w_s \cdot \mathrm{sgn}(E_S) \cdot \prod_{(u,v) \in E_S} (A_{u,v} \bmod 2^k)\bigr) \bmod 2^k \in \{0, \dots, 2^k - 1\}.$$
   Read $k$ bits for $r_0 \in \{0, \dots, 2^k - 1\}$; if $r_0 \ge w_S$, set `dead := 1`.
3. **Evaluate $\mathrm{Pf}(T^{(E_S)}) \bmod 2^k$ via Fact 3 ($n(2b + k)$ binary bits):** Let $2m := 2n - 2|E_S|$. Since $n \ge 2k$ and $|E_S| \le 2k - 2$, we have $2m \ge 4$, so $m \ge 2$ (and $m \le n$). Any index $i \in \{0, \dots, 2m-1\}$ maps deterministically in $O(k \log n)$ space to the $i$-th vertex $\mathrm{rem}[i]$ of $W(E_S)$ by scanning $0, \dots, 2n-1$ while skipping the $\le 4k - 4$ vertices of $V(E_S)$. Define $B_{i, i} := 0$, and for $i \neq j$ compute $B_{i, j} := T^{(E_S)}_{\mathrm{rem}[i], \mathrm{rem}[j]} \bmod 2^k \in \{0, \dots, 2^k - 1\}$ deterministically in $O(k \log n)$ space by counting $c = c(E_S, (\mathrm{rem}[i], \mathrm{rem}[j]))$ over the $\le 2k - 2$ edges in $E_S$ and reducing $(-1)^{c + \mathbf{1}[i > j]} A_{\mathrm{rem}[i], \mathrm{rem}[j]}$ modulo $2^k$.

   Simulate the $m$-step branching process of Fact 3 using state `(h, v, sign_bit)` and step counter $t = 1, \dots, n$:
   - At step $t = 1$: read $(h, v, r)$ using $2b + k$ bits; require $h$ even, $0 \le h < v < 2m$, and $r < B_{h, v}$ (else `dead := 1`), and set `sign_bit := 0`.
   - At step $2 \le t \le m$: read $(u_1, u_2, r)$ using $2b + k$ bits.
     - If $v = h + 1$: require $u_1$ even, $h < u_1 < u_2 < 2m$, and $r < B_{u_1, u_2}$ (else `dead := 1`); update $(h, v) := (u_1, u_2)$.
     - If $v > h + 1$: require $u_1 = 0$, $h < u_2 < 2m$, and $r < B_{v \oplus 1, u_2}$ (else `dead := 1`, which in particular kills $u_2 = v \oplus 1$ since $B_{v \oplus 1, v \oplus 1} = 0$); update `sign_bit := sign_bit ^ (v mod 2)` and $v := u_2$.
   - At step $m < t \le n$: read $2b + k$ bits and require all $0$ (else `dead := 1`).
   - After step $n$: if `dead = 0` and $v = h + 1$, output $\mathrm{acc}$ if `sign_bit = 0` and $\mathrm{rej}$ if `sign_bit = 1`; otherwise output $\mathrm{neu}$.

Every path in Steps 1–3 reads exactly $L_0(n) = \lceil \log_2 k \rceil + 4(k-1)b + k + n(2b + k)$ binary bits (for $n \ge 2k$; and $L_0(n) = k$ for $n < 2k$) and terminates in $\{\mathrm{acc}, \mathrm{rej}, \mathrm{neu}\}$. Every surviving path (`dead = 0`, $v = h + 1$) contributes $(-1)^{\text{sign\_bit}}$ with multiplicity $w_S \prod B_{i,j}$, and all dead/unclosed paths terminate in $\mathrm{neu}$. By Fact 3 and Theorem 2,
$$\#\mathrm{acc}_M(A) - \#\mathrm{rej}_M(A) \equiv \sum_{s=0}^{k-1} (-2)^s \sum_{\substack{S \in \binom{\mathrm{Cross}(K_{2n})}{s} \\ E_S \text{ matching}}} \mathrm{sgn}(E_S) \left(\prod_{(u,v)\in E_S} A_{u,v}\right) \mathrm{Pf}\bigl(T^{(E_S)}\bigr) \equiv \mathrm{Haf}(A) \pmod{2^k}.$$
The total work space is $O(k \log n) = O(\log N)$ (for constant $k$). $\square$

---

## 4. Extracting Modulo $2^k$ Residues in $\oplus\mathrm{L}$ (and $\mathrm{NC}^2$)

**Theorem 5 (Main Theorem).** For every constant integer $k \ge 1$:
1. For every $j \in \{0, 1, \dots, k - 1\}$, computing the $j$-th binary digit $\mathrm{bit}_j(\mathrm{Haf}(A) \bmod 2^k)$ of $\mathrm{Haf}(A) \bmod 2^k$ (for symmetric zero-diagonal $A \in \mathbb{Z}^{2n \times 2n}$ with binary entries) is in $\oplus\mathrm{L}$.
2. For every fixed residue $r \in \{0, 1, \dots, 2^k - 1\}$, the decision language $\{A : \mathrm{Haf}(A) \equiv r \pmod{2^k}\}$ is in $\oplus\mathrm{L}$.
3. Computing the full $k$-bit value $\mathrm{Haf}(A) \bmod 2^k$ lies in $\mathrm{FL}^{\oplus\mathrm{L}}$, and hence in logspace-uniform $\mathrm{NC}^2$.

In particular, counting the number of perfect matchings modulo $2^k$ in arbitrary undirected graphs (outputting $0$ if $|V(G)|$ is odd and ignoring any self-loops) is in $\oplus\mathrm{L}$ (and logspace-uniform $\mathrm{NC}^2$).

*Proof.* Let $M$ be the 3-outcome uniform-depth-$L_0(n)$ logspace machine from Lemma 4 (note $L_0(n) \ge k$ for all $n \ge 0$). Construct a standard (2-outcome accept/reject) nondeterministic logspace machine $M'$ that runs $M$ for its $L_0(n)$ binary choices and then reads $k$ additional binary bits representing $c \in \{0, \dots, 2^k - 1\}$:
- if $M$ ended in $\mathrm{acc}$, $M'$ accepts iff $c = 0$ ($1$ accepting continuation);
- if $M$ ended in $\mathrm{rej}$, $M'$ accepts iff $c \le 2^k - 2$ ($2^k - 1$ accepting continuations);
- if $M$ ended in $\mathrm{neu}$, $M'$ rejects for all $c$ ($0$ accepting continuations).

Then every computation path of $M'$ is a full binary choice string in $\{0, 1\}^{L'(n)}$ of **exact uniform depth** $L'(n) := L_0(n) + k$ (for every $n \ge 0$, with $L'(n) \ge 2k > k$), and its accepting path count satisfies
$$a(A) := \#\mathrm{acc}_{M'}(A) = \#\mathrm{acc}_M(A) + (2^k - 1)\#\mathrm{rej}_M(A) \ge 0, \qquad a(A) \equiv \#\mathrm{acc}_M(A) - \#\mathrm{rej}_M(A) \equiv \mathrm{Haf}(A) \pmod{2^k}.$$

**Proof of (1).** Fix $j \in \{0, \dots, k - 1\}$ and set $t := 2^j$ (a constant, $1 \le t \le 2^{k-1}$). Define a nondeterministic logspace machine $M_j$ that simulates $t$ copies of $M'$ in lockstep for $\ell = 1, \dots, L'(n)$, storing all $t$ configurations (total space $t \cdot O(\log N) = O(\log N)$) together with $t - 1$ comparison bits $\mathrm{lt}_1, \dots, \mathrm{lt}_{t-1} \in \{0, 1\}$ (initially all $0$). At each step $\ell \in \{1, \dots, L'(n)\}$, $M_j$ guesses $(b_1, \dots, b_t) \in \{0, 1\}^t$; for each $u = 1, \dots, t - 1$, if $\mathrm{lt}_u = 0$ and $b_u > b_{u+1}$, $M_j$ rejects immediately; if $\mathrm{lt}_u = 0$ and $b_u < b_{u+1}$, $M_j$ sets $\mathrm{lt}_u := 1$; then $M_j$ advances every copy $u$ using binary choice $b_u$. At step $L'(n)$, $M_j$ accepts iff all $t$ copies accept and $\mathrm{lt}_1 = \dots = \mathrm{lt}_{t-1} = 1$.

Because every path of $M'$ has exact binary length $L'(n)$, the accepting paths of $M_j$ are in exact bijection with strictly lexicographically increasing $t$-tuples $(x^{(1)}, \dots, x^{(t)}) \in (\{0, 1\}^{L'(n)})^t$ of accepting choice strings of $M'$, so
$$\#\mathrm{acc}_{M_j}(A) = \binom{a(A)}{2^j}.$$
By Lucas's theorem (writing $a(A) = \sum_i \mathrm{bit}_i(a(A)) 2^i$), $\binom{a(A)}{2^j} \equiv \mathrm{bit}_j(a(A)) \pmod 2$. Since $j < k$ and $a(A) \equiv \mathrm{Haf}(A) \pmod{2^k}$, we have $\mathrm{bit}_j(a(A)) = \mathrm{bit}_j(\mathrm{Haf}(A) \bmod 2^k)$, proving (1).

**Proof of (2).** Fix $r \in \{0, \dots, 2^k - 1\}$. Construct a machine $M'_r$ of **exact uniform binary depth** $1 + L'(n)$ as follows: read $1$ initial binary bit $b_0$;
- if $b_0 = 0$, run $M'$ (exact depth $L'(n)$);
- if $b_0 = 1$, read $k$ binary bits representing $c \in \{0, \dots, 2^k - 1\}$, then read $L'(n) - k = L_0(n)$ binary bits $d \in \{0, 1\}^{L_0(n)}$, and accept iff $c < 2^k - r$ and $d = 0^{L_0(n)}$.

Then every path of $M'_r$ is a binary choice string in $\{0, 1\}^{1 + L'(n)}$, and the $b_0 = 1$ branch contributes exactly $2^k - r$ accepting paths (for $r = 0$, all $2^k$ values of $c$ satisfy $c < 2^k$). Hence
$$a_r(A) := \#\mathrm{acc}_{M'_r}(A) = a(A) + (2^k - r) \ge 0.$$
Applying the exact same lockstep $t$-tuple simulation ($t = 2^j$) to $M'_r$ yields a logspace machine $M_{j,r}$ with $\#\mathrm{acc}_{M_{j,r}}(A) = \binom{a_r(A)}{2^j} \equiv \mathrm{bit}_j(a_r(A)) \pmod 2$ for each $j = 0, \dots, k - 1$.

Now $\mathrm{Haf}(A) \equiv r \pmod{2^k}$ iff $a_r(A) \equiv 0 \pmod{2^k}$ iff $\mathrm{bit}_j(a_r(A)) = 0$ for all $j = 0, \dots, k - 1$. Let $\widetilde{M}_{j,r}$ branch once at the start into an immediate accepting path and a run of $M_{j,r}$, so $\#\mathrm{acc}_{\widetilde{M}_{j,r}}(A) = 1 + \#\mathrm{acc}_{M_{j,r}}(A) \equiv 1 - \mathrm{bit}_j(a_r(A)) \pmod 2$. Define $N_r$ to run $\widetilde{M}_{0,r}, \widetilde{M}_{1,r}, \dots, \widetilde{M}_{k-1,r}$ sequentially, accepting iff all $k$ accept. Then $N_r$ runs in $O(\log N)$ space and
$$\#\mathrm{acc}_{N_r}(A) = \prod_{j=0}^{k-1} \#\mathrm{acc}_{\widetilde{M}_{j,r}}(A) \equiv \prod_{j=0}^{k-1} \bigl(1 - \mathrm{bit}_j(a_r(A))\bigr) \equiv \mathbf{1}\bigl[\mathrm{Haf}(A) \equiv r \pmod{2^k}\bigr] \pmod 2.$$
Hence $\{A : \mathrm{Haf}(A) \equiv r \pmod{2^k}\} \in \oplus\mathrm{L}$.

**Proof of (3).** A deterministic logspace machine with $\oplus\mathrm{L}$ oracle queries the $k$ machines $M_0, \dots, M_{k-1}$ from (1) to output the $k$ bits of $\mathrm{Haf}(A) \bmod 2^k$. Since every $\oplus\mathrm{L}$ predicate is computable in logspace-uniform $\mathrm{NC}^2$ — namely, the parity of accepting paths of length $T$ in the clocked (layered) polynomial-size configuration graph of $M_j$ is an entry of $G_j^T$ over $\mathbb{F}_2$, computed by repeated matrix squaring in depth $O(\log^2 N)$ — so is $\mathrm{Haf}(A) \bmod 2^k$. $\square$

---

## 5. Exact Machine Verification

The zero-float script `verify.py` (copied identically in `notes/verify_hafnian_mod_2k.py`) verifies every component:
1. Lemma 1 ($\mathrm{sgn}(\sigma_M) = (-1)^{\mathrm{cr}(M)}$) exhaustively on all $(2n-1)!!$ matchings for $n = 1, \dots, 5$.
2. Fact 3 (the exact MSV $M_0$-alternating clow sequence DP) against exact subset-DP Pfaffian over $\mathbb{Z}$ on random skew-symmetric matrices of sizes $2, 4, 6, 8, 10$.
3. Theorem 2 (using MSV DP mod $2^k$ on $T^{(E_S)}$ with all entries reduced mod $2^k$) against exact Hafnian mod $2^k$ on $K_4, K_6, K_8, K_{3,3}, K_{4,4}, C_6, C_8, K_3 \sqcup K_3, K_4 \sqcup K_4$ and random signed/weighted symmetric matrices (including overlapping crossing pairs for $s = 2, 3$ and $k = 1, \dots, 4$).
4. Explicit path-by-path simulation of the 3-outcome uniform-depth machine $M$ (verifying $\#\mathrm{acc}_M + \#\mathrm{rej}_M + \#\mathrm{neu}_M = 2^{L_0(n)}$ exactly!), its uniform-depth-$L'(n)$ 2-outcome machine $M'$, the uniform-depth-$(1+L'(n))$ machine $M'_r$, exact Lucas bit extraction $\binom{a}{2^j} \bmod 2$, and exact product $\prod_j (1 + \binom{a_r}{2^j}) \bmod 2$ for all $r \in \{0, \dots, 2^k - 1\}$ on $K_4$, $C_4$, and a weighted $K_4$ ($n=2, k=1$ in full $2^{L_0(n)}$ schedule, and $n=2, k=2, 3$ in exact MSV schedule).

---

## References

- M. Braverman, R. Kulkarni, and S. Roy, *Parity Problems in Planar Graphs*, ECCC TR07-035 (2007) / CCC 2007; *Space-Efficient Counting in Graphs on Surfaces*, Comput. Complex. (2009), `DOI:10.1007/s00037-009-0266-4`.
- S. Datta and K. Jaiswal, *Parallel Polynomial Permanent Mod Powers of 2 and Shortest Disjoint Cycles*, MFCS 2021 / `arXiv:2106.00714`.
- M. Mahajan, P. R. Subramanya, and V. Vinay, *A Combinatorial Algorithm for Pfaffians*, ECCC TR99-030 (1999) / *The combinatorial approach yields an NC algorithm for computing Pfaffians*, Discrete Appl. Math. 143(1–3):1–16 (2004), `DOI:10.1016/j.dam.2004.01.001`.
- G. Rote, *Division-Free Algorithms for the Determinant and the Pfaffian: Algebraic and Combinatorial Approaches*, LNCS 2122:119–135 (2001).
