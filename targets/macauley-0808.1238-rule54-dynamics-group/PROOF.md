# Proof of Conjecture `\ref{conj:54}`: $G_{54} \cong \mathrm{Alt}_{2^n - 1}$ for All $n \ge 5$

## 1. Statement and Conventions

From Matthew Macauley, Jon McCammond, and Henning S. Mortveit, *"Dynamics Groups of Asynchronous Cellular Automata"*, `arXiv:0808.1238v2` (v2 Jun 24, 2011; *J. Algebraic Combin.* **33**(1):11–35, 2011, `doi:10.1007/s10801-010-0231-y`), Section 5, Conjecture 5.11 (`\label{conj:54}`, `dynamics-rev.tex` L1423–1445):

> **Conjecture (Rule $54$, `\label{conj:54}`).** *For all $n > 4$, $G_{54} \cong \mathrm{Alt}_{2^n - 1}$.*

For any integer $n \ge 5$, index coordinates of $\mathbb{F}_2^n$ by $\mathbb{Z}/n\mathbb{Z}$, writing a state $y \in \mathbb{F}_2^n$ as the string $y_0 y_1 \cdots y_{n-1}$. Elementary cellular automaton rule $54 = (00110110)_2$ defines the local update map $f^{(54)}(y_{i-1}, y_i, y_{i+1}) = y_i \oplus (y_{i-1} \lor y_{i+1})$:
- $f^{(54)}(0, 0, 0) = 0$, $f^{(54)}(0, 1, 0) = 1$,
- $f^{(54)}(a, b, c) = 1 - b$ for all $(a, c) \neq (0, 0)$.

Let $F_i : \mathbb{F}_2^n \to \mathbb{F}_2^n$ ($i \in \mathbb{Z}/n\mathbb{Z}$) apply $f^{(54)}$ to coordinate $i$ and leave all other coordinates fixed. Clearly $F_i^2 = \mathrm{id}$, $F_i(0^n) = 0^n$, and $G_{54} := \langle F_0, \dots, F_{n-1} \rangle$ acts faithfully on $X_n := \mathbb{F}_2^n \setminus \{0^n\}$ (which has size $2^n - 1$).

*(Conventions: permutations act on the **left**, $(pq)(x) = p(q(x))$; conjugation is ${}^p q = p q p^{-1}$; commutator is $[p, q] = p q p^{-1} q^{-1}$; cycle $(a, b, c)$ sends $a \mapsto b \mapsto c \mapsto a$.)*

**Theorem.** *For every integer $n \ge 5$, $G_{54} = \mathrm{Alt}(X_n) \cong \mathrm{Alt}_{2^n - 1}$.*

The proof is completely self-contained (zero external theorems).

---

## 2. Lemma 1 (Evenness: $G_{54} \le \mathrm{Alt}(X_n)$)

*Proof.* For each $i \in \mathbb{Z}/n\mathbb{Z}$, a state $y \in \mathbb{F}_2^n$ is fixed by $F_i$ if and only if $y_{i-1} = y_{i+1} = 0$. There are $2^{n-2}$ such fixed states (including $0^n$), so $F_i$ moves exactly $2^n - 2^{n-2} = 3 \cdot 2^{n-2}$ states of $X_n$, partitioning them into $3 \cdot 2^{n-3}$ disjoint $2$-cycles. Since $n \ge 5$, $3 \cdot 2^{n-3}$ is even, so every generator $F_i$ belongs to $\mathrm{Alt}(X_n)$. Hence $G_{54} \le \mathrm{Alt}(X_n)$. $\square$

*(Bibliographic note: `arXiv:0808.1238v2` `dynamics-rev.tex` L1432–1433 writes $2^{n-3}$ rather than $3 \cdot 2^{n-3}$ for the number of $2$-cycles in $F_i$; the parity conclusion is unaffected since both are even for all $n \ge 5$.)*

---

## 3. Lemma 2 ($2$-Transitivity of $G_{54}$ on $X_n$)

Let $e_0 := 1 0^{n-1} \in X_n$ (so $(e_0)_0 = 1$ and $(e_0)_i = 0$ for all $i \neq 0$), and let $H := \mathrm{Stab}_{G_{54}}(e_0) = \{g \in G_{54} : g(e_0) = e_0\}$.

**Step 2a (Transitivity on $X_n$).** Given any $x \in X_n$, choose $j$ with $x_j = 1$. Repeatedly applying $F_i$ to any coordinate $i$ having $x_i = 0$ and $x_{i-1} = 1$ sets all coordinates to $1$, mapping $x \mapsto 1^n$. Hence $G_{54}$ is transitive on $X_n$.

**Step 2b (Action of $L = (F_0 F_1)^3$ and $R = (F_0 F_{n-1})^3$).** Consider the $2$-coordinate map $(F_a F_b)^3$ (left action $F_a \circ F_b$) acting on $(y_a, y_b)$ with adjacent fixed boundary bits $(b_L, b_R)$ (for $L = (F_0 F_1)^3$, $(a, b) = (0, 1)$ and $(b_L, b_R) = (y_{n-1}, y_2)$; for $R = (F_0 F_{n-1})^3$, $(a, b) = (0, n - 1)$ and $(b_L, b_R) = (y_1, y_{n-2})$). Direct evaluation on all $4 \times 4 = 16$ cases of $(b_L, b_R; y_a, y_b)$ gives:
- $(b_L, b_R) = (0, 0)$: $(F_a F_b)^3 = \mathrm{id}$.
- $(b_L, b_R) = (0, 1)$: $(F_a F_b)^3 = (00, 01, 10, 11)$ *(a $4$-cycle)*.
- $(b_L, b_R) = (1, 0)$: $(F_a F_b)^3 = (00, 11, 01, 10)$ *(a $4$-cycle)*.
- $(b_L, b_R) = (1, 1)$: $(F_a F_b)^3 = (00, 11)(10, 01)$ *(swaps $y_b = 0 \leftrightarrow y_b = 1$)*.

Note that in $e_0 = 1 0^{n-1}$, since $n \ge 5$, the indices $0, 1, 2, n - 2, n - 1$ are all distinct, and:
- $F_0$ fixes $e_0$ (since $(e_0)_{n-1} = (e_0)_1 = 0$),
- $F_2, F_3, \dots, F_{n-2}$ each fix $e_0$ (since their neighbors all lie in $\{1, \dots, n - 1\}$, where $e_0$ is $0$),
- $L = (F_0 F_1)^3$ fixes $e_0$ (since $(e_0)_{n-1} = (e_0)_2 = 0$),
- $R = (F_0 F_{n-1})^3$ fixes $e_0$ (since $(e_0)_1 = (e_0)_{n-2} = 0$).

Hence $F_0, F_2, \dots, F_{n-2}, L, R \in H$.

**Step 2c (Transitivity of $H$ on $X_n \setminus \{e_0\}$).** Let $x \in X_n \setminus \{e_0\}$ be arbitrary; we map $x$ to $1^n$ using elements of $H$:
1. Since $x \neq 0^n$ and $x \neq e_0$, there is some $j \in \{1, \dots, n - 1\}$ with $x_j = 1$. Repeatedly applying $F_i \in H$ ($2 \le i \le n - 2$) to any coordinate $i \in \{2, \dots, n - 2\}$ with $x_i = 0$ and either $x_{i-1} = 1$ or $x_{i+1} = 1$ sets $x_2 = x_3 = \dots = x_{n-2} = 1$. (Since $n \ge 5$, $2 < n - 2$, so both $x_2 = 1$ and $x_{n-2} = 1$ hold.)
2. Applying $R \in H$ (which acts on $(y_0, y_{n-1})$ with $b_R = x_{n-2} = 1$):
   - if $x_1 = 0$, then $(b_L, b_R) = (0, 1)$, so $R$ is a $4$-cycle on $(y_0, y_{n-1})$; applying $R$ at most $3$ times yields $x_{n-1} = 1$;
   - if $x_1 = 1$, then $(b_L, b_R) = (1, 1)$, so $R = (00, 11)(10, 01)$ on $(y_0, y_{n-1})$; applying $R$ once if $x_{n-1} = 0$ yields $x_{n-1} = 1$.
   *(Note: $R$ leaves $x_1, \dots, x_{n-2}$ unchanged.)*
3. Now $x_{n-1} = 1$ and $x_2 = \dots = x_{n-2} = 1$.
   - If $x_1 = 0$: apply $F_0 \in H$ if necessary so that $x_0 = 0$ (since $x_{n-1} = 1$, $F_0$ always flips $y_0$). Then $(x_0, x_1) = (0, 0)$ with $(b_L, b_R) = (x_{n-1}, x_2) = (1, 1)$, so applying $L \in H$ yields $(x_0, x_1) = (1, 1)$.
   - If $x_1 = 1$: apply $F_0 \in H$ if necessary so that $x_0 = 1$.
   In both cases the resulting state is $1^n$.

Therefore $H$ acts transitively on $X_n \setminus \{e_0\}$. Combined with Step 2a, $G_{54}$ is $2$-transitive on $X_n$. $\square$

---

## 4. Lemma 3 (Existence of a Single $3$-Cycle in $G_{54}$ for All $n \ge 5$)

We first record two elementary commutator identities (verified directly under left action $(pq)(x) = p(q(x))$):
- **(I1)** If $p, q, r, s, t$ are $5$ distinct points, then $[(p, q, r), (p, s, t)] = (p, q, s)$:
  indeed, $p \mapsto t \mapsto t \mapsto p \mapsto q$, $q \mapsto q \mapsto p \mapsto s \mapsto s$, $s \mapsto p \mapsto r \mapsto r \mapsto p$, while $r \mapsto r \mapsto q \mapsto q \mapsto r$ and $t \mapsto s \mapsto s \mapsto t \mapsto t$.
- **(I2)** If $a, b, c, c'$ are $4$ distinct points, then $[(a, b, c), (a, b, c')] = (a, b)(c, c')$:
  letting $p = (a, b, c)$ and $q = (a, b, c')$, we trace $p q p^{-1} q^{-1}$ from right to left:
  - $a \xrightarrow{q^{-1}} c' \xrightarrow{p^{-1}} c' \xrightarrow{q} a \xrightarrow{p} b$,
  - $b \xrightarrow{q^{-1}} a \xrightarrow{p^{-1}} c \xrightarrow{q} c \xrightarrow{p} a$,
  - $c \xrightarrow{q^{-1}} c \xrightarrow{p^{-1}} b \xrightarrow{q} c' \xrightarrow{p} c'$,
  - $c' \xrightarrow{q^{-1}} b \xrightarrow{p^{-1}} a \xrightarrow{q} b \xrightarrow{p} c$.
- **(I3)** If $a, b, c, c', c''$ are $5$ distinct points, then $[(a, b)(c, c'), (a, b)(c, c'')] = (c, c', c'')$:
  indeed, $(a, b)$ commutes with all of $(c, c')$ and $(c, c'')$ and squares to $\mathrm{id}$, while $(c, c')(c, c'')(c, c')(c, c'')$:
  - $c \mapsto c'' \mapsto c'' \mapsto c \mapsto c'$,
  - $c' \mapsto c' \mapsto c \mapsto c'' \mapsto c''$,
  - $c'' \mapsto c \mapsto c' \mapsto c' \mapsto c$.

**Step 3a (Localized $3$-cycle $g_i = (F_{i+2} F_{i+1} F_i)^8$).** For any $i \in \mathbb{Z}/n\mathbb{Z}$ (with $n \ge 5$), $F_{i+2} F_{i+1} F_i$ (left action: apply $F_i$, then $F_{i+1}$, then $F_{i+2}$) leaves all coordinates outside $\{i, i+1, i+2\}$ unchanged and reads only the fixed boundary bits $(b_L, b_R) = (y_{i-1}, y_{i+3})$. Direct evaluation on all $4 \times 8 = 32$ cases of $(b_L, b_R; y_i, y_{i+1}, y_{i+2})$ gives the cycle decomposition of $F_{i+2} F_{i+1} F_i$:
- $(b_L, b_R) = (0, 0)$: $(100, 111, 001, 010)(110, 011, 101)$ (fixing $000$);
- $(b_L, b_R) = (0, 1)$: $(000, 001, 010, 101, 110, 011, 100, 111)$ (an $8$-cycle);
- $(b_L, b_R) = (1, 0)$: $(000, 111, 001, 110, 011, 101, 010, 100)$ (an $8$-cycle);
- $(b_L, b_R) = (1, 1)$: $(000, 111)(010, 101)(100, 001, 110, 011)$.

Since $8 \equiv 0 \pmod{2}$, $8 \equiv 0 \pmod{4}$, $8 \equiv 0 \pmod{8}$, and $8 \equiv 2 \pmod{3}$, the $8$-th power $g_i := (F_{i+2} F_{i+1} F_i)^8 \in G_{54}$ acts as the exact $3$-cycle
$$g_i : (011, 110, 101) \quad \text{on } (y_i, y_{i+1}, y_{i+2}) \quad \text{if } (y_{i-1}, y_{i+3}) = (0, 0),$$
and as the **identity** on all other states!

**Step 3b (Overlap commutator $u_1 = [g_0, g_1]$).** Since $n \ge 5$, the coordinate sets $\{0, 1, 2\}$ and $\{1, 2, 3\}$ overlap on $\{1, 2\}$, while the combined read/write window $(y_{n-1}, y_0, y_1, y_2, y_3, y_4)$ consists of $6$ coordinates (with $y_4 = y_{n-1}$ when $n = 5$).
- A state is moved by $g_0$ iff $y_{n-1} = y_3 = 0$ and $(y_0, y_1, y_2) \in \{011, 101, 110\}$.
- A state is moved by $g_1$ iff $y_0 = y_4 = 0$ and $(y_1, y_2, y_3) \in \{011, 101, 110\}$.
- A state is moved by **both** $g_0$ and $g_1$ iff $y_{n-1} = y_0 = y_3 = y_4 = 0$ and $(y_1, y_2) = (1, 1)$, i.e., $(y_{n-1}, y_0, y_1, y_2, y_3, y_4) = (0, 0, 1, 1, 0, 0)$.

For each fixed $w \in \{0, 1\}^{n-6}$ (when $n \ge 6$; empty when $n = 5$), the $3$-cycles of $g_0$ and $g_1$ containing $p_w = 01100\,w\,0$ are $(p_w, 11000\,w\,0, 10100\,w\,0)$ and $(p_w, 01010\,w\,0, 00110\,w\,0)$ (fixing all other coordinates, and disjoint for distinct $w$). By **(I1)**, their commutator $u_1 = [g_0, g_1] \in G_{54}$ equals
$$u_1 = \prod_{w \in \{0, 1\}^{n-6}} \big(11000\,w\,0,\; 01010\,w\,0,\; 01100\,w\,0\big)$$
(with $w$ and the trailing $0$ written as empty when $n = 5$, i.e. $u_1 = (11000, 01010, 01100)$).

In particular, for **$n = 5$**, $u_1$ is already a **single $3$-cycle** in $G_{54}$!

**Step 3c (2-Step Pumping Lemma for $n \ge 6$).** For any $m$ with $4 \le m \le n - 1$, call $s \in G_{54}$ an **$m$-pinned triple** if there exist three distinct $m$-bit words $a, b, c \in \{0, 1\}^m$ with $a_{m-1} = b_{m-1} = 0$ and $c_{m-1} = 1$ such that
$$s = \prod_{w \in \{0, 1\}^{\max(0,\, n - m - 2)}} \big(a\,0\,w\,0,\;\; b\,0\,w\,0,\;\; c\,0\,w\,0\big)$$
(when $m = n - 1$, the trailing $0$ is omitted and $s = (a\,0, b\,0, c\,0)$ is already a single $3$-cycle; when $m = n - 2$, $w$ is empty and $s = (a\,00, b\,00, c\,00)$ is already a single $3$-cycle).

*Claim:* If $s \in G_{54}$ is an $m$-pinned triple with $4 \le m \le n - 3$, then
$$v := [s,\, {}^{F_m} s] \qquad \text{and} \qquad s' := [v,\, {}^{F_{m+1}} v]$$
produce an **$(m + 2)$-pinned triple** $s' \in G_{54}$ with words $(a', b', c') = (c\,00, c\,10, c\,11)$ (of length $m' = m + 2 \le n - 1$).

*Proof of Claim.* Note that $m, m + 1 \in \{4, \dots, n - 2\}$, so neither $F_m$ nor $F_{m+1}$ modifies $y_0, \dots, y_{m-1}$ or $y_{n-1}$.
1. **Action of $F_m$ on $s$:** For any state $x$ moved by $s$, we have $x_m = 0$ and $x_{n-1} = 0$.
   - If $x_{m+1} = 1$: since $m \le n - 3$, coordinate $m + 1 \in \{5, \dots, n - 2\}$ is a free bit (distinct from $n - 1$). For every $x \in \{a\,0\,w\,0, b\,0\,w\,0, c\,0\,w\,0\}$ with $w_0 = 1$, $F_m$ flips $x_m$ from $0$ to $1$. Hence on $\{y_{m+1} = 1\}$, the support of ${}^{F_m} s$ lies in $\{y_m = 1\}$, disjoint from the support of $s$ (which lies in $\{y_m = 0\}$). Thus $v = [s, {}^{F_m} s]$ acts as $\mathrm{id}$ on $\{y_{m+1} = 1\}$.
   - If $x_{m+1} = 0$: write $w = 0\,w'$ ($w' \in \{0, 1\}^{\max(0, n - m - 3)}$, empty if $m = n - 3$, in which case $y_{m+1} = y_{n-2}$ and $y_{m+2} = y_{n-1} = 0$). Since $a_{m-1} = b_{m-1} = 0$ and $y_{m+1} = 0$, $F_m$ fixes $a\,00\,w'\,0$ and $b\,00\,w'\,0$; since $c_{m-1} = 1$, $F_m$ maps $c\,00\,w'\,0 \mapsto c\,10\,w'\,0$. Thus on each slice $w'$, $s = (a\,00\,w'\,0, b\,00\,w'\,0, c\,00\,w'\,0)$ and ${}^{F_m} s = (a\,00\,w'\,0, b\,00\,w'\,0, c\,10\,w'\,0)$, whose $4$ points are distinct. By **(I2)**,
     $$v = \prod_{w'} (a\,00\,w'\,0,\; b\,00\,w'\,0)(c\,00\,w'\,0,\; c\,10\,w'\,0).$$
2. **Action of $F_{m+1}$ on $v$:** Every state moved by $v$ has $y_{m+1} = 0$ and $y_{n-1} = 0$.
   - If $m \le n - 4$, coordinate $m + 2 \le n - 2$ is free. For every state moved by $v$ with $y_{m+2} = 1$, $F_{m+1}$ flips $y_{m+1}$ from $0$ to $1$, making the support of ${}^{F_{m+1}} v$ disjoint from that of $v$ on $\{y_{m+2} = 1\}$; thus $s' = [v, {}^{F_{m+1}} v]$ acts as $\mathrm{id}$ on $\{y_{m+2} = 1\}$.
   - On $\{y_{m+2} = 0\}$ (which holds automatically when $m = n - 3$, since then $y_{m+2} = y_{n-1} = 0$!): write $w' = 0\,w''$ ($w'' \in \{0, 1\}^{\max(0, n - m - 4)}$). Since $y_m = 0$ on $a\,00, b\,00, c\,00$ and $y_{m+2} = 0$, $F_{m+1}$ fixes $a\,000, b\,000, c\,000$; since $y_m = 1$ on $c\,10$, $F_{m+1}$ maps $c\,100 \mapsto c\,110$. By **(I3)**, on each slice $w''$,
     $$s' = (c\,000\,w''\,0,\; c\,100\,w''\,0,\; c\,110\,w''\,0)$$
     (omitting the trailing $0$ when $m + 2 = n - 1$, where $y_{m+2} = y_{n-1} = 0$ is already the final coordinate).
   The three $(m+2)$-bit words $a' = c\,00$, $b' = c\,10$, $c' = c\,11$ are distinct and satisfy $a'_{m+1} = b'_{m+1} = 0$, $c'_{m+1} = 1$. Hence $s'$ is an $(m + 2)$-pinned triple! $\square$

*(Base cases for Step 3c:*
- **Odd $n \ge 7$:** $u_1^{-1} = \prod_w (1100\,0\,w\,0, 0110\,0\,w\,0, 0101\,0\,w\,0)$ is a **$4$-pinned triple** ($a = 1100, b = 0110, c = 0101$, $a_3 = b_3 = 0, c_3 = 1$). Applying the Claim $(n - 5)/2$ times takes $m = 4 \to 6 \to \cdots \to n - 1$, producing a **single $3$-cycle**!
- **Even $n \ge 6$:** Define $u_2 := [u_1,\, {}^{F_3 F_4} u_1] \in G_{54}$ (left action: apply $F_4$, then $F_3$). Note $4 \le n - 2$ for all $n \ge 6$, so $y_5$ is $y_{n-1} = 0$ when $n = 6$ and a free bit when $n \ge 8$:
  - When $n \ge 8$ and $y_5 = 1$: $F_4$ flips $y_4$ from $0$ to $1$ on all three states (and $F_3$ does not touch $y_4$), killing the overlap with $u_1$, so $u_2 = \mathrm{id}$ on $\{y_5 = 1\}$.
  - When $y_5 = 0$ (all states if $n = 6$): apply $F_4$ then $F_3$ to $(110000, 010100, 011000)$:
    - $110000 \xrightarrow{F_4} 110000 \xrightarrow{F_3} 110000$ (fixed),
    - $010100 \xrightarrow{F_4} 010110 \xrightarrow{F_3} 010010$ (since $y_2 = 0, y_4 = 1 \implies F_3$ flips $y_3$),
    - $011000 \xrightarrow{F_4} 011000 \xrightarrow{F_3} 011100$ (since $y_2 = 1, y_4 = 0 \implies F_3$ flips $y_3$).
    Thus $u_1 = (110000, 010100, 011000)$ and ${}^{F_3 F_4} u_1 = (110000, 010010, 011100)$ share **only** $110000$ (all $5$ states distinct). By **(I1)**, $u_2 = [u_1, {}^{F_3 F_4} u_1]$ equals
    $$\prod_{w'} (11000\,0\,w'\,0,\; 01010\,0\,w'\,0,\; 01001\,0\,w'\,0)$$
    (with $w'$ empty when $n = 6$, yielding $(110000, 010100, 010010)$), which is a **$5$-pinned triple** ($a = 11000, b = 01010, c = 01001$, $a_4 = b_4 = 0, c_4 = 1$)! For $n = 6$, this is already a single $3$-cycle; for even $n \ge 8$, applying the Claim $(n - 6)/2$ times takes $m = 5 \to 7 \to \cdots \to n - 1$, producing a **single $3$-cycle**!*

*(Exact permutation orientation of $u_1$ and $u_2$ is checked for every $n = 5, \dots, 12$ in [verify.py](verify.py), confirming `cycles = 1, len = 3` in every case!)* $\square$

---

## 5. Lemma 4 (Self-Contained Proof of Jordan's Theorem for $2$-Transitive Groups)

**Lemma 4.** *Let $G$ be a $2$-transitive permutation group on a finite set $X$ with $|X| \ge 4$. If $G$ contains a $3$-cycle, then $\mathrm{Alt}(X) \le G$.*

*Proof.* Recall first that for any finite set $S$ with $|S| \ge 3$, the $3$-cycles on $S$ generate $\mathrm{Alt}(S)$: every even permutation is a product of pairs of transpositions, and under left action $(x, y)(x, z) = (x, z, y)$ while $(x, y)(z, w) = (x, y, z)(y, z, w)$ for distinct $x, y, z, w$.

Choose a subset $Y \subseteq X$ of **maximum** cardinality containing at least $3$ points such that $G$ contains every $3$-cycle supported on $Y$ (and hence $\mathrm{Alt}(Y) \le G$). (Such a $Y$ exists since $G$ contains some $3$-cycle $(a, b, c)$, which together with its inverse $(a, c, b)$ gives all $3$-cycles on $\{a, b, c\}$.)

Suppose for contradiction that $Y \neq X$, and pick $w \in X \setminus Y$. Fix distinct $a, b, c \in Y$. By $2$-transitivity, there exists $g \in G$ such that $g(a) = a$ and $g(b) = w$. Setting $d := g(c)$, we obtain the $3$-cycle $g(a, b, c)g^{-1} = (a, w, d) \in G$.

- *Case 1 ($d \in Y$):* For every pair of distinct $x, y \in Y$, we show $(w, x, y) \in G$:
  - If $|Y| \ge 4$: $\mathrm{Alt}(Y) \le G$ is $2$-transitive on $Y$ (given distinct $x, y \in Y$, pick $\pi \in \mathrm{Sym}(Y)$ mapping $(a, d) \mapsto (x, y)$; if $\pi$ is odd, compose with a transposition on two points of $Y \setminus \{x, y\}$). Conjugating $(w, d, a) = (a, w, d) \in G$ by $\pi \in \mathrm{Alt}(Y)$ gives $(w, y, x) \in G$ and its inverse $(w, x, y) \in G$.
  - If $|Y| = 3$: let $z$ be the unique element of $Y \setminus \{a, d\}$ (note $d = g(c) \neq g(a) = a$), so $Y = \{a, z, d\}$. Now $G$ contains $\alpha = (a, w, d)$ and $\gamma = (a, z, d) \in \mathrm{Alt}(Y)$. Conjugating $\alpha$ by $\gamma$ gives $(z, w, a) \in G$, and conjugating $\alpha$ by $\gamma^2 = (a, d, z)$ gives $(d, w, z) \in G$. Together with $\mathrm{Alt}(Y)$ and inverses, this gives all $8$ $3$-cycles on $Y \cup \{w\} = \{a, z, d, w\}$: $(a, z, d)^{\pm 1}$, $(a, w, d)^{\pm 1}$, $(z, w, a)^{\pm 1}$, and $(d, w, z)^{\pm 1}$.
  Thus in both subcases, $G$ contains every $3$-cycle on $Y \cup \{w\}$, contradicting the maximality of $Y$.

- *Case 2 ($d \notin Y$):* Then $w, d \notin Y$ are distinct from $a, b, c \in Y$, so conjugating $(a, b, c)$ by $(a, w, d)$ yields $(w, b, c) \in G$ (with $b, c \in Y$). Applying Case 1 with $(w, b, c)$ in place of $(a, w, d)$ again yields every $3$-cycle on $Y \cup \{w\}$, contradicting the maximality of $Y$.

Hence $Y = X$, so $\mathrm{Alt}(X) \le G$. $\square$

---

## 6. Proof of the Theorem

For every $n \ge 5$, $|X_n| = 2^n - 1 \ge 31 \ge 4$.
- By Lemma 1, $G_{54} \le \mathrm{Alt}(X_n)$.
- By Lemmas 2 and 3, $G_{54}$ is $2$-transitive on $X_n$ and contains a $3$-cycle.
- By Lemma 4, $\mathrm{Alt}(X_n) \le G_{54}$.

Hence $G_{54} = \mathrm{Alt}(X_n) \cong \mathrm{Alt}_{2^n - 1}$ for all $n \ge 5$. $\square$

---

## 7. Verification Summary

See [verify.py](verify.py) (pure stdlib, zero-float, zero-`ast.Div`, zero-`ast.Pow`), which independently verifies:
- All $16$ cases of $(F_a F_b)^3$ across $(b_L, b_R) \in \{0, 1\}^2$ (Lemma 2, Step 2b).
- All $32$ cases of $g_0 = (F_2 F_1 F_0)^8$ (left action) across $(b_L, b_R) \in \{0, 1\}^2$ (Lemma 3, Step 3a).
- Exact commutator identities **(I1)–(I3)** and Jordan's $|Y| = 3$ $A_4$ subcase (Lemma 4).
- Exact parity ($3 \cdot 2^{n-3}$ transpositions), exact $2$-transitivity of $H = \langle F_0, F_2, \dots, F_{n-2}, L, R \rangle$ on $X_n \setminus \{e_0\}$ (explicitly executing the Step 2c algorithm on every $x \in X_n \setminus \{e_0\}$!), and exact closed-form single $3$-cycle word of Lemma 3 (Step 3c) for **every** $n = 5, 6, 7, 8, 9, 10, 11, 12$!
