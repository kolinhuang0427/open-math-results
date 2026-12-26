# Proof: Existence of a Surjective 1D Number-Conserving Cellular Automaton in $K_2 \cap C_3$

See [TARGET.md](TARGET.md) for the exact problem statement and source reference, and [verify.py](verify.py) for exact pure-integer verification.

## Main Theorem

**Theorem.** *There exists a one-dimensional cellular automaton $A = (1, S, N, f)$ with $4$ states $S = \{0, 1, 2, 3\}$ and radius $6$ ($N = (-6, -5, \dots, 6)$) such that:*
1. *$A$ is **bijective** on $S^{\mathbb{Z}}$ (with explicit radius-$6$ inverse $A^{-1}$), hence **surjective** (and $A_F$ is bijective on $C_F$);*
2. *$A$ is **number-conserving** (`FNC`, `PNC`, and `NC`), with quiescent state $0$ ($A(0^{\mathbb{Z}}) = 0^{\mathbb{Z}}$);*
3. *$A \in C_3$ (there exists $c \in C_F$ with $\sup_{t \in \mathbb{N}} \ell(A^t(c)) = \infty$, in fact $\ell(A^t(c)) = 2t + 6$);*
4. *$A$ has a **blocking word** $V = 3^{13}$ (which both stays fixed forever and blocks all information flow) and has equicontinuity points (e.g. $3^{\mathbb{Z}}$), while $0^{\mathbb{Z}}$ is not an equicontinuity point; hence $A \in K_2$.*

*In particular, the class of surjective one-dimensional number-conserving cellular automata in $K_2 \cap C_3$ is **non-empty**.*

---

## 1. Construction

Let $S = \{0, 1, 2, 3\}$ and $C = S^{\mathbb{Z}}$. (Here $3$ acts as an immovable wall state, and $1, 2$ form two-cell counter-propagating gliders: `12` moves left and `21` moves right.)

For any ordered pair $(a, b) \in \{(2, 1), (1, 2)\}$, any configuration $c \in C$, and any position $i \in \mathbb{Z}$, define the local predicates:
$$\begin{aligned}
L_{a,b}(c, i) &:\iff c_{i-1} = a \;\land\; \{c_i, c_{i+1}\} = \{0, b\} \;\land\; c_{i+2} \neq a \;\land\; c_{i+3} \neq a, \\
R_{a,b}(c, i) &:\iff c_{i+2} = a \;\land\; \{c_i, c_{i+1}\} = \{0, b\} \;\land\; c_{i-1} \neq a \;\land\; c_{i-2} \neq a, \\
T_{a,b}(c, i) &:\iff L_{a,b}(c, i) \lor R_{a,b}(c, i).
\end{aligned}$$
*(Intuitively, $T_{a,b}(c, i)$ marks a pair $\{i, i+1\}$ containing one $0$ and one $b$ immediately adjacent to an anchor $a$, provided there is no second anchor $a$ within distance $2$ on the opposite side of $\{i, i+1\}$. State $3$ is never equal to $a$, $b$, or $0$.)*

Define $I_{a,b} : C \to C$ cellwise by
$$I_{a,b}(c)_i := \begin{cases}
c_{i+1} & \text{if } T_{a,b}(c, i), \\
c_{i-1} & \text{if } T_{a,b}(c, i - 1), \\
c_i & \text{otherwise.}
\end{cases}$$

Finally, define the global map
$$A := I_{1,2} \circ I_{2,1} : C \to C.$$

*(In words: first $I_{2,1}$ swaps adjacent $(0, 1)$-pairs next to a $2$-anchor while keeping all $2$s and $3$s fixed; then $I_{1,2}$ swaps adjacent $(0, 2)$-pairs next to a $1$-anchor while keeping all $1$s and $3$s fixed.)*

---

## 2. Well-Definedness and Locality

**Lemma 1.** *For every $(a, b) \in \{(2, 1), (1, 2)\}$, every $c \in C$, and every $i \in \mathbb{Z}$, the conditions $T_{a,b}(c, i)$ and $T_{a,b}(c, i - 1)$ cannot both hold. Hence $I_{a,b}$ is a well-defined one-dimensional cellular automaton of radius $3$, and $A = I_{1,2} \circ I_{2,1}$ is a one-dimensional cellular automaton with $S = \{0, 1, 2, 3\}$ and neighborhood $N = (-6, -5, \dots, 6)$ (radius $r = 6$).*

**Proof.** Suppose for contradiction that both $T_{a,b}(c, i)$ and $T_{a,b}(c, i - 1)$ hold.
- Since $T_{a,b}(c, i - 1)$ holds, $\{c_{i-1}, c_i\} = \{0, b\}$, so $c_{i-1} \neq a$ (as $a \notin \{0, b\}$). Thus $L_{a,b}(c, i)$ is false, so $R_{a,b}(c, i)$ must hold; in particular, $c_{i+2} = a$.
- Since $T_{a,b}(c, i)$ holds, $\{c_i, c_{i+1}\} = \{0, b\}$, so $c_{i+1} \neq a$. Thus $R_{a,b}(c, i - 1)$ is false, so $L_{a,b}(c, i - 1)$ must hold; in particular, $c_{(i-1)+3} = c_{i+2} \neq a$.

Contradiction. Hence $T_{a,b}(c, i)$ and $T_{a,b}(c, i - 1)$ are mutually exclusive, so $I_{a,b}$ is well-defined and swaps pairwise disjoint adjacent pairs $\{j, j+1\}$ satisfying $T_{a,b}(c, j)$.

For locality: $T_{a,b}(c, i)$ reads indices in $\{i-2, i-1, i, i+1, i+2, i+3\}$, and $T_{a,b}(c, i-1)$ reads indices in $\{i-3, i-2, i-1, i, i+1, i+2\}$. Thus $I_{a,b}(c)_i$ depends only on $(c_{i-3}, \dots, c_{i+3})$ (radius $3$, translation-invariant). Composing two radius-$3$ cellular automata yields a translation-invariant cellular automaton $A = I_{1,2} \circ I_{2,1}$ of radius $3 + 3 = 6$, i.e., $N = (-6, -5, \dots, 6)$. $\square$

---

## 3. Bijectivity (Surjectivity) and Quiescent State

**Lemma 2.** *For every $(a, b) \in \{(2, 1), (1, 2)\}$, the map $I_{a,b} : C \to C$ is an involution: $I_{a,b}(I_{a,b}(c)) = c$ for all $c \in C$. Consequently, $A = I_{1,2} \circ I_{2,1}$ is a bijection on $C$ (hence surjective) with explicit radius-$6$ inverse $A^{-1} = I_{2,1} \circ I_{1,2}$. Moreover, $A(0^{\mathbb{Z}}) = 0^{\mathbb{Z}}$.*

**Proof.** Fix $c \in C$ and let $c' := I_{a,b}(c)$.

1. **Invariance of the $\{a, 3\}$-skeleton:** By definition, $I_{a,b}$ only swaps pairs $\{j, j+1\}$ with $\{c_j, c_{j+1}\} = \{0, b\}$. Since $\{0, b\} \cap \{a, 3\} = \emptyset$, no cell holding $a$ or $3$ is ever swapped, and no cell holding $0$ or $b$ ever receives $a$ or $3$. Therefore, for every $k \in \mathbb{Z}$,
   $$c'_k = a \iff c_k = a \qquad \text{and} \qquad c'_k = 3 \iff c_k = 3. \tag{1}$$

2. **Invariance of trigger sites:** We prove that $T_{a,b}(c', j) \iff T_{a,b}(c, j)$ for every $j \in \mathbb{Z}$.
   - *($\Leftarrow$)* If $T_{a,b}(c, j)$ holds, then $c'_j = c_{j+1}$ and $c'_{j+1} = c_j$, so $\{c'_j, c'_{j+1}\} = \{c_j, c_{j+1}\} = \{0, b\}$. By (1), all equality/inequality conditions on state $a$ in $L_{a,b}(\cdot, j)$ and $R_{a,b}(\cdot, j)$ hold in $c'$ identically as in $c$. Hence $T_{a,b}(c', j)$ holds.
   - *($\Rightarrow$)* Suppose $T_{a,b}(c', j)$ holds. Then $\{c'_j, c'_{j+1}\} = \{0, b\}$, and by (1) the state-$a$ conditions of $L_{a,b}(c, j)$ or $R_{a,b}(c, j)$ already hold in $c$. We claim neither $T_{a,b}(c, j - 1)$ nor $T_{a,b}(c, j + 1)$ holds:
     - Suppose for contradiction that $T_{a,b}(c, j - 1)$ holds. Then $\{c_{j-1}, c_j\} = \{0, b\}$, so $c'_{j-1} = c_j \in \{0, b\}$ (hence $c'_{j-1} \neq a$). This rules out $L_{a,b}(c', j)$, so $R_{a,b}(c', j)$ must hold, giving $c'_{j+2} = a$ and therefore $c_{j+2} = a$ by (1). Now $L_{a,b}(c, j - 1)$ fails because it requires $c_{(j-1)+3} = c_{j+2} \neq a$, and $R_{a,b}(c, j - 1)$ fails because it requires $c_{(j-1)+2} = c_{j+1} = a$, which by (1) gives $c'_{j+1} = a \notin \{0, b\}$. Contradiction.
     - Symmetrically, suppose for contradiction that $T_{a,b}(c, j + 1)$ holds. Then $\{c_{j+1}, c_{j+2}\} = \{0, b\}$, so $c'_{j+2} = c_{j+1} \in \{0, b\}$ (hence $c'_{j+2} \neq a$). This rules out $R_{a,b}(c', j)$, so $L_{a,b}(c', j)$ must hold, giving $c'_{j-1} = a$ and therefore $c_{j-1} = a$ by (1). Now $R_{a,b}(c, j + 1)$ fails because it requires $c_{(j+1)-2} = c_{j-1} \neq a$, and $L_{a,b}(c, j + 1)$ fails because it requires $c_{(j+1)-1} = c_j = a$, which by (1) gives $c'_j = a \notin \{0, b\}$. Contradiction.
     
     Since neither $T_{a,b}(c, j - 1)$ nor $T_{a,b}(c, j + 1)$ holds, either $T_{a,b}(c, j)$ holds (done), or neither cell $j$ nor cell $j + 1$ participates in any swap, so $(c_j, c_{j+1}) = (c'_j, c'_{j+1})$, whence $\{c_j, c_{j+1}\} = \{0, b\}$ and $T_{a,b}(c, j)$ holds.

3. **Involution:** Since $T_{a,b}(c', j) = T_{a,b}(c, j)$ for all $j \in \mathbb{Z}$, applying $I_{a,b}$ to $c'$ swaps back the exact same pairwise disjoint adjacent pairs $\{j, j+1\}$:
   - if $T_{a,b}(c, i)$ holds, then $I_{a,b}(c')_i = c'_{i+1} = c_i$;
   - if $T_{a,b}(c, i-1)$ holds, then $I_{a,b}(c')_i = c'_{i-1} = c_i$;
   - otherwise, $I_{a,b}(c')_i = c'_i = c_i$.
   Thus $I_{a,b}(I_{a,b}(c)) = c$ for all $c \in C$.

Therefore $A = I_{1,2} \circ I_{2,1}$ is a bijection on $C$ with inverse $A^{-1} = I_{2,1} \circ I_{1,2}$, so $A$ is surjective. Finally, in $0^{\mathbb{Z}}$ no cell equals $1$ or $2$, so $T_{2,1}$ and $T_{1,2}$ are identically false and $A(0^{\mathbb{Z}}) = 0^{\mathbb{Z}}$. $\square$

---

## 4. Number Conservation

**Lemma 3.** *$A$ is number-conserving (`FNC`, `PNC`, and `NC`).*

**Proof.** Let $c \in C_F$ be any finite configuration, and let $(a, b) \in \{(2, 1), (1, 2)\}$. Only finitely many positions $j \in \mathbb{Z}$ have $c_j = b$, so the set $J = \{j \in \mathbb{Z} : T_{a,b}(c, j)\}$ is finite. By Lemma 1, the pairs $\{j, j + 1\}$ for $j \in J$ are pairwise disjoint, and $I_{a,b}(c)$ is obtained from $c$ by transposing $c_j$ and $c_{j+1}$ for each $j \in J$ while leaving all other cells unchanged. Hence $I_{a,b}(c) \in C_F$ and
$$\sum_{i \in \mathbb{Z}} I_{a,b}(c)_i = \sum_{j \in J} (c_{j+1} + c_j) + \sum_{i \notin \bigcup_{j \in J} \{j, j+1\}} c_i = \sum_{i \in \mathbb{Z}} c_i.$$
(In fact, $I_{a,b}$ preserves the entire multiset of cell states.) Applying this first to $I_{2,1}$ and then to $I_{1,2}$ gives $A(c) \in C_F$ and $\sum_{i \in \mathbb{Z}} A(c)_i = \sum_{i \in \mathbb{Z}} c_i$ for all $c \in C_F$. Thus $A$ is `FNC`, and by the equivalence `FNC` $\iff$ `PNC` $\iff$ `NC` recalled in Durand–Formenti–Grange–Róka (2003, §2.1, p. 130–131), $A$ is number-conserving. *(For `PNC` directly, the same pairwise-disjoint transposition argument applies modulo the period $\pi(c)$, because $T_{a,b}(c, j)$ is $\pi(c)$-periodic and cannot hold simultaneously at $j$ and $j+1 \pmod{\pi(c)}$ by Lemma 1.)* $\square$

*(Remark: By Proposition 2 of Durand–Formenti–Grange–Róka 2003, surjectivity and number conservation also imply that $A_F$ is bijective, which we also see directly since $I_{a,b}$ maps $C_F$ to $C_F$ as an involution. Likewise, Theorem 4 implies $A$ is regular; directly, placing a $3$ at the boundary of any finite word $w \in S^L$ restricts the bijection $A$ to a permutation of the finite set $S^L$ inside the period of $(3w)^{\mathbb{Z}}$, so every cylinder contains a temporally periodic point!)*

---

## 5. Membership in $C_3$ (Unbounded Pattern Growth)

**Lemma 4.** *$A \in C_3$.*

**Proof.** For each integer $t \ge 0$, define the finite configuration $c^{(t)} \in C_F$ by
$$c^{(t)}_i := \begin{cases}
1 & \text{if } i \in \{-t - 3,\; t + 3\}, \\
2 & \text{if } i \in \{-t - 2,\; t + 2\}, \\
0 & \text{otherwise.}
\end{cases}$$
(In particular, $c^{(0)}$ has the finite block `1200021` on $[-3, 3]$ and $0$ elsewhere.)

We verify by direct evaluation that $A(c^{(t)}) = c^{(t+1)}$ for every $t \ge 0$:

1. **Action of $I_{2,1}$ on $c^{(t)}$** (anchor $2$ at $\{-t-2, t+2\}$, mover $1$ at $\{-t-3, t+3\}$):
   A pair $\{j, j+1\}$ can satisfy $T_{2,1}(c^{(t)}, j)$ only if it contains a $1$ and is adjacent to a $2$. The four candidate pairs adjacent to the two $2$s are:
   - $j = -t - 4$: $(c^{(t)}_{-t-4}, c^{(t)}_{-t-3}) = (0, 1)$, $c^{(t)}_{j+2} = c^{(t)}_{-t-2} = 2$, and $c^{(t)}_{-t-5} = c^{(t)}_{-t-6} = 0 \neq 2$. So $R_{2,1}(c^{(t)}, -t - 4)$ holds.
   - $j = -t - 1$: $(c^{(t)}_{-t-1}, c^{(t)}_{-t}) = (0, 0)$ (no $1$), so $T_{2,1}$ fails.
   - $j = t$: $(c^{(t)}_{t}, c^{(t)}_{t+1}) = (0, 0)$ (no $1$), so $T_{2,1}$ fails.
   - $j = t + 3$: $(c^{(t)}_{t+3}, c^{(t)}_{t+4}) = (1, 0)$, $c^{(t)}_{j-1} = c^{(t)}_{t+2} = 2$, and $c^{(t)}_{t+5} = c^{(t)}_{t+6} = 0 \neq 2$. So $L_{2,1}(c^{(t)}, t + 3)$ holds.
   
   (Notice $-t - 4 < t + 3$ and the swapped pairs $\{-t-4, -t-3\}$ and $\{t+3, t+4\}$ are disjoint since $t \ge 0$.) Therefore $d^{(t)} := I_{2,1}(c^{(t)})$ has:
   $$d^{(t)}_i = \begin{cases}
   1 & \text{if } i \in \{-t - 4,\; t + 4\}, \\
   2 & \text{if } i \in \{-t - 2,\; t + 2\}, \\
   0 & \text{otherwise.}
   \end{cases}$$

2. **Action of $I_{1,2}$ on $d^{(t)}$** (anchor $1$ at $\{-t-4, t+4\}$, mover $2$ at $\{-t-2, t+2\}$):
   The four candidate pairs adjacent to the two $1$s are:
   - $j = -t - 6$: $(d^{(t)}_{-t-6}, d^{(t)}_{-t-5}) = (0, 0)$ (no $2$), so $T_{1,2}$ fails.
   - $j = -t - 3$: $(d^{(t)}_{-t-3}, d^{(t)}_{-t-2}) = (0, 2)$, $d^{(t)}_{j-1} = d^{(t)}_{-t-4} = 1$, and $d^{(t)}_{j+2} = d^{(t)}_{-t-1} = 0$, $d^{(t)}_{j+3} = d^{(t)}_{-t} = 0$ (since $t \ge 0$ gives $-t-4 < -t-1 < -t < t+4$). So $L_{1,2}(d^{(t)}, -t - 3)$ holds.
   - $j = t + 2$: $(d^{(t)}_{t+2}, d^{(t)}_{t+3}) = (2, 0)$, $d^{(t)}_{j+2} = d^{(t)}_{t+4} = 1$, and $d^{(t)}_{j-1} = d^{(t)}_{t+1} = 0$, $d^{(t)}_{j-2} = d^{(t)}_{t} = 0$ (since $t \ge 0$ gives $-t-4 < t < t+1 < t+4$). So $R_{1,2}(d^{(t)}, t + 2)$ holds.
   - $j = t + 5$: $(d^{(t)}_{t+5}, d^{(t)}_{t+6}) = (0, 0)$ (no $2$), so $T_{1,2}$ fails.
   
   The swapped pairs $\{-t-3, -t-2\}$ and $\{t+2, t+3\}$ are disjoint (since $t \ge 0$ gives $-t - 2 < t + 2$). Therefore $A(c^{(t)}) = I_{1,2}(d^{(t)})$ has $1$ at $\{-t-4, t+4\}$, $2$ at $\{-t-3, t+3\}$, and $0$ elsewhere — which is exactly $c^{(t+1)}$.

By induction, $A^t(c^{(0)}) = c^{(t)}$ for every $t \in \mathbb{N}$. Thus $m(c^{(t)}) = -t - 3$, $M(c^{(t)}) = t + 3$, and $\ell(A^t(c^{(0)})) = M(c^{(t)}) - m(c^{(t)}) = 2t + 6 \to \infty$ as $t \to \infty$. Hence $A \in C_3$. $\square$

---

## 6. Membership in $K_2$ (Blocking Word, Equicontinuity Points, Not Equicontinuous)

**Lemma 5.** *$A \in K_2$.*

**Proof.** Recall that $A \in K_2$ means $A$ has at least one equicontinuity point and is not equicontinuous (equivalently, has a blocking word and is not in $K_1$).

1. **Blocking word and equicontinuity point:** By equation (1) in Lemma 2 (applied to both $I_{2,1}$ and $I_{1,2}$), for every $c \in C$ and every $i \in \mathbb{Z}$, $c_i = 3 \implies A(c)_i = 3$. In particular, for the word $V = 3^{13}$ (odd length $13 \ge r = 6$) and $v_t := 3^{13}$ for all $t \in \mathbb{N}$, every $c \in [V]_{-6}$ satisfies $A^t(c) \in [v_t]_{-6}$ for all $t \in \mathbb{N}$. (Moreover, $V = 3^{13}$ blocks all information flow across $[-6, 6]$: if $c, c' \in [V]_{-6}$ agree on $[-6, \infty)$, then for any $i \ge 7$ the radius-$6$ window $[i-6, i+6]$ lies in $[1, \infty) \subseteq [-6, \infty)$ so $A(c)_i = A(c')_i$, while for $i \in [-6, 6]$ we have $A(c)_i = 3 = A(c')_i$; by induction $A^t(c)$ and $A^t(c')$ agree on $[-6, \infty)$ for all $t \ge 0$, and symmetrically on $(-\infty, 6]$.)

   Directly, $x := 3^{\mathbb{Z}}$ is an equicontinuity point of $A$: given any $\varepsilon > 0$, choose an integer $M \ge 0$ with $2^{-M} < \varepsilon$ and set $\delta := 2^{-M}$. For any $y \in C$ with $d(x, y) \le \delta$, we have $y_i = 3$ for all $|i| < M$, hence $A^t(y)_i = 3 = x_i = A^t(x)_i$ for all $|i| < M$ and all $t \in \mathbb{N}$, so $d(A^t(x), A^t(y)) \le 2^{-M} < \varepsilon$ for all $t \in \mathbb{N}$. *(By Proposition 7 of Durand–Formenti–Grange–Róka 2003, every configuration containing infinitely many occurrences of $3^{13}$ on both sides of $0$ is also an equicontinuity point.)*

2. **Not equicontinuous ($A \notin K_1$):** This follows immediately from $A \in C_3$ and Proposition 12 of Durand–Formenti–Grange–Róka (2003, $K_1 \cap C_3 = \emptyset$). We also give a direct 3-line proof that $0^{\mathbb{Z}}$ is not an equicontinuity point: for each $t \ge 0$, define $g^{(t)} \in C_F$ by $g^{(t)}_{-t} = 1$, $g^{(t)}_{-t+1} = 2$, and $0$ elsewhere. The exact same single-side evaluation as in Lemma 4 (no right glider present) gives $A(g^{(t)}) = g^{(t+1)}$, hence $A^t(\sigma^{-m}(g^{(0)})) = \sigma^{-m}(g^{(t)})$ for all $m, t \ge 0$. Fix $\varepsilon = 1/2$ and any $\delta > 0$, and choose $m \ge 1$ with $2^{-m} < \delta$. Setting $y := \sigma^{-m}(g^{(0)})$ (which has `12` at positions $(m, m+1)$ and $0$ elsewhere), we have $d(0^{\mathbb{Z}}, y) = 2^{-m} < \delta$, yet $A^m(y)_0 = g^{(0)}_0 = 1 \neq 0 = A^m(0^{\mathbb{Z}})_0$, so $d(A^m(0^{\mathbb{Z}}), A^m(y)) = 2^0 = 1 > \varepsilon$.

Thus $A$ has equicontinuity points and is not equicontinuous, so $A \in K_2$. $\square$

---

## 7. Conclusion

Combining Lemmas 1–5, $A = I_{1,2} \circ I_{2,1}$ is a one-dimensional, $4$-state, radius-$6$, bijective (hence surjective), number-conserving cellular automaton in $K_2 \cap C_3$. $\blacksquare$

---

## Scope and Non-Claims

- Exhibits a concrete surjective (in fact, bijective / reversible) 1D number-conserving cellular automaton in $K_2 \cap C_3$ with $s = 4$ states and radius $r = 6$ ($N = (-6, \dots, 6)$), answering the open question noted in Section 5 (p. 138) of Durand–Formenti–Grange–Róka (2003).
- Does **not** claim minimality of the state count $s = 4$ or the radius $r = 6$ (e.g., whether a surjective NCA in $K_2 \cap C_3$ exists with $s \le 3$ or $r \le 5$).
- Does **not** ask or resolve whether a *non-bijective* surjective NCA exists in $K_2 \cap C_3$ (our $A$ is bijective; `dmtcs.2301` asks simply for a *surjective* NCA in $K_2 \cap C_3$).
- Does **not** claim anything about other open questions in the paper (e.g., nonlinear conservation laws, Takesue's invariants, or whether the identity is the only surjective NCA in $K_1 \cap C_2$).
- [verify.py](verify.py) checks exact finite domains, algebraic invariants, orbits, and mutation tests in pure integer arithmetic (zero floats; exact-integer `%` used only for periodic ring indexing and disclosed in [verify.py](verify.py)). It is not a formal proof-assistant development.
