# Complete Classification and Disproof of Yang–Song–Perkowski–Wu (2005) Conjecture 1

**Target:** `yspw-0509192-pvalued-toffoli` (Guowu Yang, Xiaoyu Song, Marek Perkowski, and Jinzhao Wu, *"Realizing Ternary Quantum Switching Networks without Ancilla Bits"*, `arXiv:quant-ph/0509192v1`, 27 Sep 2005; *J. Phys. A: Math. Gen.* 38(44):9655–9664, 2005, `doi:10.1088/0305-4470/38/44/006`; `Ternary6.tex`, Conjecture 1 `\label{con:allgen}`).
**Verifier:** `verify.py` (exact integer permutation arithmetic, zero floating point).

---

## Definitions and Statement

Fix integers $p \ge 3$ and $n \ge 1$, and identify the state space with $\mathbb{Z}_p^n$ ($|V| = p^n$). In `Ternary6.tex` (replacing modulo $3$ with modulo $p$), the gate set consists of:
- **Swap gates** $E_{i,j}$ ($1 \le i < j \le n$): $(E_{i,j}(x))_i = x_j$, $(E_{i,j}(x))_j = x_i$, and $(E_{i,j}(x))_r = x_r$ for $r \notin \{i, j\}$.
- **Not gates** $N_j$ ($1 \le j \le n$): $(N_j(x))_j = x_j + 1 \pmod p$, and $(N_j(x))_r = x_r$ for $r \ne j$.
- **Toffoli gate** $T$ (for $n \ge 2$): $(T(x))_1 = x_1 + 1 \pmod p$ if $x_2 = x_3 = \cdots = x_n = 1$, and $T(x) = x$ otherwise.

Let $G_{p,n} := \langle \{E_{i,j}\}_{1 \le i < j \le n} \cup \{N_j\}_{1 \le j \le n} \cup \{T\} \rangle \le S_{p^n}$ (for $n = 1$, $G_{p,1} := \langle N_1 \rangle \le S_p$, since no Swap gate exists and $T$ either does not apply or coincides with $N_1$).

*(Convention: functional composition $f \circ g$ applies $g$ first, then $f$; cycle notation $(a, b, c)$ maps $a \mapsto b \mapsto c \mapsto a$.)*

### Theorem (Exact Classification of $G_{p,n}$)

For every integer $p \ge 3$ and every integer $n \ge 1$:
1. **($n = 1$):** $G_{p,1} = \langle N_1 \rangle \cong \mathbb{Z}_p \subsetneq S_p$ (order $p < p!$).
2. **($n \ge 2$, $p \not\equiv 1 \pmod 4$):** $G_{p,n} = S_{p^n}$ (all $n \times n$ $p$-valued reversible circuits are generated).
3. **($n \ge 2$, $p \equiv 1 \pmod 4$):** $G_{p,n} = A_{p^n} \subsetneq S_{p^n}$ (index $2$; exactly half of all $n \times n$ $p$-valued reversible circuits are generated).

In particular, **Conjecture 1 is FALSE** for every $p \equiv 1 \pmod 4$ (smallest counterexample: the prime $p = 5$ at $n = 2$, where $G_{5,2} = A_{25} \subsetneq S_{25}$), as well as for $n = 1$ and all $p \ge 3$. Moreover, for $n \ge 2$ and $p \equiv 1 \pmod 4$, even adding *all* $k$-controlled $(+1 \bmod p)$ Toffoli gates (for any $1 \le k \le n - 1$, any control polarities, and any target wire) keeps the generated group inside $A_{p^n}$, because each such gate is a product of $p^{n - 1 - k}$ disjoint $p$-cycles and $p - 1$ is even.

*(Near-miss disclosure: Boykett, Kari, and Salo, `arXiv:1602.04967` l. 342, compute the parity $\frac{|A|(|A|-1)}{2}|A|^{n-2}$ of a wire swap on $A^n$, noting it is even for $n=2$ and $|A| \equiv 0, 1 \pmod 4$, in the context of different gate families; they do not mention Conjecture 1 of YSPW 2005, do not treat $T$ or $N_j$, and do not prove $A_{p^n} \subseteq G_{p,n}$.)*

---

## Proof

### Part 1: $n = 1$

For $n = 1$, $N_1(x) = x + 1 \pmod p$ has order $p$, so $|G_{p,1}| = p < p! = |S_p|$ for all $p \ge 3$. (Hence $G_{p,1} \subsetneq S_p$.)

### Part 2: Parity of Generators for $n \ge 2$

Recall that a $k$-cycle in $S_M$ has sign $(-1)^{k-1}$, and the sign map $\mathrm{sgn} : S_M \to \{\pm 1\}$ is a group homomorphism.

1. **Not gate $N_j$:** For each of the $p^{n-1}$ assignments to $(x_r)_{r \ne j}$, $N_j$ acts as a single $p$-cycle on coordinate $j$. Hence $N_j$ is a product of $p^{n-1}$ disjoint $p$-cycles, so
   $$\mathrm{sgn}(N_j) = (-1)^{(p-1) p^{n-1}} = +1$$
   for all $p \ge 3$ and $n \ge 2$ (if $p$ is odd, $p - 1$ is even; if $p$ is even, $p^{n-1}$ is even since $n \ge 2$).

2. **Toffoli gate $T$:** $T$ acts as the single $p$-cycle $((0,1,\dots,1), (1,1,\dots,1), \dots, (p-1,1,\dots,1))$ and fixes all other $p^n - p$ points. Hence
   $$\mathrm{sgn}(T) = (-1)^{p-1} = \begin{cases} -1 & \text{if } p \text{ is even}, \\ +1 & \text{if } p \text{ is odd}. \end{cases}$$

3. **Swap gate $E_{i,j}$ ($i < j$):** For each of the $p^{n-2}$ assignments to the remaining $n - 2$ coordinates, $E_{i,j}$ fixes the $p$ points with $x_i = x_j$ and swaps the $\binom{p}{2} = \frac{p(p-1)}{2}$ unordered pairs of distinct values $\{a, b\} \subset \mathbb{Z}_p$ via disjoint transpositions. Hence
   $$\mathrm{sgn}(E_{i,j}) = (-1)^{p^{n-2} \cdot p(p-1)/2}.$$
   When $p$ is odd, both $p^{n-2}$ and $p$ are odd, so
   $$\mathrm{sgn}(E_{i,j}) = (-1)^{(p-1)/2} = \begin{cases} -1 & \text{if } p \equiv 3 \pmod 4, \\ +1 & \text{if } p \equiv 1 \pmod 4. \end{cases}$$

*(Also, any $k$-controlled $(+1 \bmod p)$ gate fixing $k$ distinct control coordinates to specific values and incrementing another coordinate mod $p$ is a product of $p^{n-1-k}$ disjoint $p$-cycles, hence has sign $(-1)^{(p-1)p^{n-1-k}} = +1$ whenever $p$ is odd.)*

From (1)–(3):
- If $p \equiv 1 \pmod 4$ and $n \ge 2$, then $\mathrm{sgn}(N_j) = \mathrm{sgn}(T) = \mathrm{sgn}(E_{i,j}) = +1$ for all generators, so $G_{p,n} \subseteq A_{p^n} \subsetneq S_{p^n}$.
- If $p \not\equiv 1 \pmod 4$ and $n \ge 2$, then either $p$ is even ($\mathrm{sgn}(T) = -1$) or $p \equiv 3 \pmod 4$ ($\mathrm{sgn}(E_{1,2}) = -1$), so $G_{p,n}$ contains at least one odd permutation.

Since $[S_{p^n} : A_{p^n}] = 2$, Parts 2 and 3 of the Theorem follow immediately once we prove Lemma 1 below.

---

### Part 3: Proof that $A_{p^n} \subseteq G_{p,n}$ for All $p \ge 3$ and $n \ge 2$

**Lemma 1.** For all integers $p \ge 3$ and $n \ge 2$, $G_{p,n}$ contains all $3$-cycles of $S_{p^n}$, and hence $A_{p^n} \subseteq G_{p,n}$.

**Proof.** Let $V = \mathbb{Z}_p^n$, and let $e_1, \dots, e_n$ denote the standard basis vectors (with arithmetic in $\mathbb{Z}_p^n$ modulo $p$).

**Step 1 (All line $p$-cycles lie in $G_{p,n}$).** For any coordinate $i \in [n]$ and any $v \in V$, define the line $L_i(v) := \{v + t e_i : t \in \mathbb{Z}_p\}$ and the line $p$-cycle $\gamma_{i,v} \in S_V$ by
$$\gamma_{i,v}(x) := \begin{cases} x + e_i & \text{if } x \in L_i(v), \\ x & \text{otherwise.} \end{cases}$$
Notice $\gamma_{1, (1,\dots,1)} = T \in G_{p,n}$. For any $i \in [n]$ and $v \in V$, let $\pi \in G_{p,n}$ be $\mathrm{id}$ if $i = 1$ and $E_{1,i}$ if $i > 1$, and let $\tau := \prod_{j \ne i} N_j^{v_j - 1} \in G_{p,n}$ (note $N_j$ commutes with $N_r$ for $j \ne r$, and $\tau$ maps $(1,\dots,1)$ in coordinates $[n] \setminus \{i\}$ to $(v_j)_{j \ne i}$ while preserving coordinate $i$). Let $g := \tau \circ \pi \in G_{p,n}$. Then $g(L_1(1,\dots,1)) = L_i(v)$ and for every $x \in L_i(v)$, $g^{-1}(x) \in L_1(1,\dots,1)$ has its first coordinate incremented by $1$ under $T$, which $g$ maps to $x + e_i$; for $x \notin L_i(v)$, $g^{-1}(x) \notin L_1(1,\dots,1)$ is fixed by $T$, so $g(T(g^{-1}(x))) = x$. Hence $\gamma_{i,v} = g \circ T \circ g^{-1} \in G_{p,n}$.

**Step 2 (Corner $3$-cycles from commutators).** Fix any $u \in V$, any distinct coordinates $i, j \in [n]$ (possible since $n \ge 2$), and any nonzero offsets $a, b \in \mathbb{Z}_p \setminus \{0\}$. Set $\alpha := \gamma_{i,u}^a \in G_{p,n}$ and $\beta := \gamma_{j,u}^b \in G_{p,n}$. Then $\alpha$ shifts $L_i(u)$ by $+a e_i$ (fixing $V \setminus L_i(u)$) and $\beta$ shifts $L_j(u)$ by $+b e_j$ (fixing $V \setminus L_j(u)$). Note that $L_i(u) \cap L_j(u) = \{u\}$, and since $a, b \not\equiv 0 \pmod p$, the three points $u$, $u + a e_i$, and $u + b e_j$ are pairwise distinct, with $\alpha(u) = u + a e_i \ne u$ and $\beta(u) = u + b e_j \ne u$.

Compute $\sigma := \beta \circ \alpha \circ \beta^{-1} \circ \alpha^{-1} \in G_{p,n}$ on every $x \in V$:
- $u \xrightarrow{\alpha^{-1}} u - a e_i \xrightarrow{\beta^{-1}} u - a e_i \xrightarrow{\alpha} u \xrightarrow{\beta} u + b e_j$ (since $-a \not\equiv 0 \pmod p$, so $u - a e_i \notin L_j(u)$).
- $u + b e_j \xrightarrow{\alpha^{-1}} u + b e_j \xrightarrow{\beta^{-1}} u \xrightarrow{\alpha} u + a e_i \xrightarrow{\beta} u + a e_i$ (since $b, a \not\equiv 0 \pmod p$).
- $u + a e_i \xrightarrow{\alpha^{-1}} u \xrightarrow{\beta^{-1}} u - b e_j \xrightarrow{\alpha} u - b e_j \xrightarrow{\beta} u$ (since $-b \not\equiv 0 \pmod p$).
- $x \in L_i(u) \setminus \{u, u + a e_i\}$: then $\alpha^{-1}(x) = x - a e_i \in L_i(u) \setminus \{u\}$ (since $x \ne u + a e_i$), so $\beta^{-1}$ fixes it, $\alpha$ maps it back to $x \ne u$, and $\beta$ fixes $x$. Output: $x$.
- $x \in L_j(u) \setminus \{u, u + b e_j\}$: then $\alpha^{-1}$ fixes $x$, $\beta^{-1}(x) = x - b e_j \in L_j(u) \setminus \{u\}$ (since $x \ne u + b e_j$), so $\alpha$ fixes it, and $\beta$ maps it back to $x$. Output: $x$.
- $x \notin L_i(u) \cup L_j(u)$: fixed by all four maps. Output: $x$.

Therefore $\sigma = (u,\; u + b e_j,\; u + a e_i) \in G_{p,n}$!

*(Remark: Step 2 holds for all $p \ge 2$, since $u - a e_i \ne u$ whenever $a \not\equiv 0 \pmod p$.)*

**Step 3 (All $3$-cycles via star equivalence relation).** Fix $u_0 := (0, \dots, 0) \in V$. Define a relation $\sim$ on $V \setminus \{u_0\}$ by:
$$x \sim y \iff x = y \text{ or } (u_0, x, y) \in G_{p,n}.$$
- *Reflexive:* by definition.
- *Symmetric:* $(u_0, y, x) = (u_0, x, y)^{-1} \in G_{p,n}$.
- *Transitive:* if $x, y, z \in V \setminus \{u_0\}$ are pairwise distinct with $\pi := (u_0, x, y) \in G_{p,n}$ and $(u_0, y, z) \in G_{p,n}$, then $\pi(u_0) = x$, $\pi(y) = u_0$, and $\pi(z) = z$, so conjugating gives
  $$\pi \circ (u_0, y, z) \circ \pi^{-1} = (x, u_0, z) = (u_0, z, x) \in G_{p,n},$$
  and taking its inverse yields $(u_0, x, z) \in G_{p,n}$.

Thus $\sim$ is an equivalence relation on $V \setminus \{u_0\}$. We show all $v \in V \setminus \{u_0\}$ lie in a single equivalence class $K$ by induction on the Hamming weight $d(v) := |\{i \in [n] : v_i \ne 0\}| \ge 1$:
- *Base case ($d(v) = 1$):* Take $K$ to be the equivalence class of $e_1$. For any $i \in [n] \setminus \{1\}$ and any $a \in \mathbb{Z}_p \setminus \{0\}$, Step 2 at $u = u_0$ with $(i, j) = (i, 1)$ and offsets $(a, 1)$ gives $(u_0, e_1, a e_i) \in G_{p,n}$, so $a e_i \sim e_1$, i.e., $a e_i \in K$. For $i = 1$ and any $a \in \mathbb{Z}_p \setminus \{0\}$, we have $e_2 \in K$ (since $n \ge 2$) and Step 2 at $u_0$ with $(1, 2)$ and $(a, 1)$ gives $(u_0, e_2, a e_1) \in G_{p,n}$, so $a e_1 \sim e_2 \in K$, hence $a e_1 \in K$. Thus all weight-$1$ vertices belong to $K$.
- *Inductive step ($d(v) = d \ge 2$):* Pick two distinct coordinates $i, j \in [n]$ with $v_i \ne 0$ and $v_j \ne 0$. Let $w := v - v_i e_i$ and $w' := v - v_j e_j$. Both have Hamming weight $d - 1 \ge 1$ and are distinct (since $w_i = 0 \ne v_i = w'_i$), and both belong to $K$ by the induction hypothesis. Since $w \sim w'$, we have $(u_0, w, w') \in G_{p,n}$. Applying Step 2 at $u = v$ with offsets $(-v_i, -v_j)$ gives $\tau := (v, w', w) \in G_{p,n}$ (check: $w' = v + (-v_j) e_j$, $w = v + (-v_i) e_i$, so Step 2 gives $(v, w', w) \in G_{p,n}$). Conjugating $(u_0, w, w')$ by $\tau = (v, w', w)$ (which fixes $u_0$ since $d(u_0) = 0 < d - 1 < d$, and sends $w \mapsto v$, $w' \mapsto w$) yields
  $$\tau \circ (u_0, w, w') \circ \tau^{-1} = (u_0, v, w) \in G_{p,n},$$
  so $v \sim w \in K$, hence $v \in K$.

Therefore $K = V \setminus \{u_0\}$, so $(u_0, x, y) \in G_{p,n}$ for all distinct $x, y \in V \setminus \{u_0\}$. For any three pairwise distinct $a, b, c \in V \setminus \{u_0\}$,
$$(u_0, a, b) \circ (u_0, b, c) = (a, b, c) \in G_{p,n}$$
(since right-to-left: $u_0 \mapsto b \mapsto u_0$, $b \mapsto c \mapsto c$, $c \mapsto u_0 \mapsto a$, and $a \mapsto a \mapsto b$).

Since $G_{p,n}$ contains all $3$-cycles on $V$ (and $|V| = p^n \ge 9 \ge 3$), and the $3$-cycles generate $A_V$, we conclude $A_{p^n} \subseteq G_{p,n}$. $\square$

*(Remark: Combining Part 2 and Lemma 1 yields $G_{p,n} = A_{p^n}$ for $p \equiv 1 \pmod 4$, $n \ge 2$, and $G_{p,n} = S_{p^n}$ for $p \not\equiv 1 \pmod 4$, $n \ge 2$.)*
