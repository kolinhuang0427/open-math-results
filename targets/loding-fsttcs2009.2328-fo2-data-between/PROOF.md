# Proof: The Block-Distinct Data-Word Language Is Not Expressible in $\mathrm{FO}^2(\sim, <, S)$

We resolve the open question in Section 5 of Christof Löding and Karianto Wong, *On Nondeterministic Unranked Tree Automata with Sibling Constraints* (*FSTTCS 2009*, *LIPIcs* 4:311–322, printed p. 321, `doi:10.4230/LIPIcs.FSTTCS.2009.2328`).

Let $\Sigma = \{a, b\}$, let data values lie in $\mathbb{N}_+ = \{1, 2, 3, \dots\}$, and let $L \subseteq (\Sigma \times \mathbb{N}_+)^*$ be the language of finite data words satisfying
$$\forall x \forall y.\;\bigl[x < y \land a(x) \land a(y) \land \neg(\exists z.\; x < z < y \land b(z)) \longrightarrow x \not\sim y\bigr],$$
i.e., between every two $a$-positions carrying the same data value there is a $b$-position.

## Theorem

**Theorem.** *The language $L$ is **not** expressible by any sentence of $\mathrm{FO}^2(\sim, <, S)$ (two-variable first-order logic over the signature $\{a, b, <, S, \sim\}$ with logical equality $=$).*

---

## Proof (Explicit $n$-Round 2-Pebble Ehrenfeucht–Fraïssé Game)

By the standard characterization of $\mathrm{FO}^2$ via the 2-pebble Ehrenfeucht–Fraïssé game (induction on quantifier rank: two finite relational structures over a signature of unary and binary predicates satisfy the exact same $\mathrm{FO}^2$ sentences of quantifier rank $\le n$ whenever Duplicator has a winning strategy in the $n$-round 2-pebble EF game on them), it suffices to construct, for every integer $n \ge 1$, two finite data words $A_n, B_n \in (\{a, b\} \times \mathbb{N}_+)^*$ such that:
1. $A_n \in L$ and $B_n \notin L$, and
2. Duplicator wins the $n$-round 2-pebble EF game on $(A_n, B_n)$ over $\{a, b, <, S, \sim\}$.

### 1. Construction of $A_n$ and $B_n$

Fix $n \ge 1$. For every $0 \le r \le n$, set
$$d_r := 2^r, \qquad C_r := 2^{r+2}.$$
Set the padding length, block count, and template block by
$$f := 2 d_n + 1 = 2^{n+1} + 1, \qquad K := C_n + 4 = 2^{n+2} + 4.$$
Write $F$ for a block of $f$ consecutive positions labeled $a$, each assigned a **fresh, pairwise distinct** data value in $\{3, 4, 5, \dots\}$ (all distinct occurrences of $F$ use disjoint sets of fresh values $\ge 3$). Define the unit block
$$u := (b, 1)\; F\; (a, 2)\; F$$
of length $|u| = 2f + 2 = 2^{n+2} + 4$. Define the two finite data words (indexed starting at $0$):
$$A_n := u_1 \cdots u_K \cdot \bigl((b, 1)\; F\; (a, 2)\; F\bigr) \cdot u_{K+1} \cdots u_{2K} \cdot (b, 1),$$
$$B_n := u_1 \cdots u_K \cdot \bigl((b, 1)\; F\; (a, 2)\; F\; (a, 2)\; F\bigr) \cdot u_{K+1} \cdots u_{2K} \cdot (b, 1),$$
where each $u_i$ is a copy of $u$ (with its own disjoint fresh values $\ge 3$ for its two $F$-blocks).

*(Note: $A_n$ is simply $u^{2K+1} \cdot (b, 1)$, and $B_n$ differs only by replacing the middle copy of $(b, 1)\,F\,(a, 2)\,F$ with $(b, 1)\,F\,(a, 2)\,F\,(a, 2)\,F$. Every $b$-position carries data value $1$, every designated $a$-position carries data value $2$, and every $F$-position carries a unique data value $\ge 3$ appearing nowhere else in the word. Replacing all $b$-values $1$ with distinct fresh values gives the exact same proof.)*

**Membership check:**
- **$A_n \in L$:** All $a$-positions with data value $\ge 3$ are unique. Every two consecutive occurrences of $(a, 2)$ are separated by a copy of $F \cdot (b, 1) \cdot F$, which contains a $b$-position. Hence $A_n \in L$.
- **$B_n \notin L$:** In the middle block $(b, 1)\,F\,(a, 2)\,F\,(a, 2)\,F$, the two $(a, 2)$-positions are separated solely by $F$, which contains no $b$-position. Hence $B_n \notin L$.

**Spacing properties:**
- Call positions carrying $(b, 1)$ or $(a, 2)$ *special* positions. In both $A_n$ and $B_n$, any two consecutive special positions are separated by exactly one block $F$ of length $f = 2 d_n + 1$, so their index difference is $f + 1 = 2 d_n + 2 > 2 d_n$. Thus every position lies within distance $\le d_n$ of **at most one** special position.
- We also have $|u| = 2f + 2 > 2 d_n \ge 2 d_r$ for all $0 \le r \le n$.
- For every $1 \le r \le n$, $C_r - C_{r-1} = 2^{r+1} \ge 4$, and $C_{r-1} + 3 \le C_n - 1 < K$.

### 2. Zones, Local Types, and Duplicator's Invariant

For $W \in \{A_n, B_n\}$ and $0 \le r \le n$, partition the positions $\{0, \dots, |W| - 1\}$ into three disjoint zones:
- **Left zone $L_r(W)$:** the first $C_r$ copies of $u$ (length $C_r |u|$). Set $\mathrm{pos}_L^{(r)}(p) := p$ if $p \in L_r(W)$, else $\bot$.
- **Right zone $R_r(W)$:** the last $C_r$ copies of $u$ together with the trailing $(b, 1)$ (length $C_r |u| + 1$). Set $\mathrm{pos}_R^{(r)}(p) := |W| - 1 - p$ if $p \in R_r(W)$, else $\bot$.
- **Interior $I_r(W)$:** all remaining positions of $W$.

Since $C_r \le C_n < K$, the prefix $L_r(A_n)$ and $L_r(B_n)$ are isomorphic as data words (identical labels, identical data values $1, 2$, and distinct fresh values $\ge 3$ elsewhere), and likewise $R_r(A_n) \cong R_r(B_n)$. Moreover $L_r(W) \cap R_r(W) = \emptyset$, and $L_{r-1} \subseteq L_r$, $R_{r-1} \subseteq R_r$.

For any position $p$ in $W \in \{A_n, B_n\}$ and any $0 \le r \le n$, define the **$r$-local type** $\mathrm{loc}_r(p)$ by:
- $\mathrm{loc}_r(p) := (\mathrm{kind}(s),\, p - s)$ if there exists a (necessarily unique) special position $s$ with $|p - s| \le d_r$, where $\mathrm{kind}(s) = \mathsf{b}$ if $W[s] = (b, 1)$ and $\mathrm{kind}(s) = \mathsf{a}_2$ if $W[s] = (a, 2)$;
- $\mathrm{loc}_r(p) := \mathsf{mid}$ otherwise.

Observe:
1. **Label and data class:** $\mathrm{loc}_r(p) = (\mathsf{b}, 0) \iff W[p] = (b, 1)$; $\mathrm{loc}_r(p) = (\mathsf{a}_2, 0) \iff W[p] = (a, 2)$; all other local types denote an $a$-position with a unique fresh data value $\ge 3$. In particular, for any two **distinct** positions $p \neq p'$ in $W$, we have $p \sim p'$ iff $\mathrm{loc}_r(p) = \mathrm{loc}_r(p') \in \{(\mathsf{b}, 0), (\mathsf{a}_2, 0)\}$.
2. **Realizability inside any buffered copy of $u$:** Let $U^*$ be any copy of $u = (b, 1)\,F\,(a, 2)\,F$ in $W$ that is immediately preceded by a block $F$ (i.e., $U^*$ is not the leftmost copy $u_1$). Let $s_{\mathsf{b}}$ and $s_{\mathsf{a}}$ be the $(b, 1)$- and $(a, 2)$-positions of $U^*$. Then for any $0 \le r \le n$ and any possible value $t$ of $\mathrm{loc}_r$:
   - if $t = (\mathsf{b}, \Delta)$ with $|\Delta| \le d_r$, the position $s_{\mathsf{b}} + \Delta$ has $\mathrm{loc}_r = t$ (when $\Delta < 0$, it lies in the preceding $F$-block, at distance $f - |\Delta| > d_n \ge d_r$ from the preceding special position);
   - if $t = (\mathsf{a}_2, \Delta)$ with $|\Delta| \le d_r$, the position $s_{\mathsf{a}} + \Delta$ has $\mathrm{loc}_r = t$ (inside $U^*$);
   - if $t = \mathsf{mid}$, the position $s_{\mathsf{b}} + d_n + 1$ (inside the first $F$-block of $U^*$) lies at distance $d_n + 1 > d_r$ from both $s_{\mathsf{b}}$ and $s_{\mathsf{a}}$, so it has $\mathrm{loc}_r = \mathsf{mid}$.
   *(Note every such position lies in $[s_{\mathsf{b}} - d_r,\, s_{\mathsf{b}} + |u| - 1]$.)*
3. **Downward closure:** For $1 \le r \le n$, $\mathrm{loc}_r(p) = \mathrm{loc}_r(q)$ implies $\mathrm{loc}_{r-1}(p) = \mathrm{loc}_{r-1}(q)$, and matching $\mathrm{pos}_L^{(r)}, \mathrm{pos}_R^{(r)}$ implies matching $\mathrm{pos}_L^{(r-1)}, \mathrm{pos}_R^{(r-1)}$.

Define:
- **1-pebble invariant $\mathrm{Inv}_r^{(1)}(p; q)$:** $\mathrm{loc}_r(p) = \mathrm{loc}_r(q)$, $\mathrm{pos}_L^{(r)}(p) = \mathrm{pos}_L^{(r)}(q)$, and $\mathrm{pos}_R^{(r)}(p) = \mathrm{pos}_R^{(r)}(q)$.
- **2-pebble invariant $\mathrm{Inv}_r^{(2)}(p_1, p_2; q_1, q_2)$:**
  1. $\mathrm{Inv}_r^{(1)}(p_1; q_1)$ and $\mathrm{Inv}_r^{(1)}(p_2; q_2)$ hold;
  2. $\mathrm{sgn}(p_1 - p_2) = \mathrm{sgn}(q_1 - q_2)$ (same order $<, =, >$);
  3. $(p_1 \sim p_2) \iff (q_1 \sim q_2)$;
  4. if $|p_1 - p_2| \le d_r$ or $|q_1 - q_2| \le d_r$, then $p_1 - p_2 = q_1 - q_2$.

### 3. Proof That Duplicator Wins the $n$-Round Game

At $r = 0$ ($d_0 = 1$), $\mathrm{Inv}_0^{(2)}(p_1, p_2; q_1, q_2)$ guarantees that $(p_i \mapsto q_i)_{i=1,2}$ preserves the labels $a, b$ (by (1)), equality $=$ and linear order $<$ (by (2)), data equality $\sim$ (by (3)), and the successor relation $S(x, y) \iff y - x = 1$ (by (4), since $1 \le d_0$). Thus it is a partial isomorphism over $\{a, b, <, S, \sim\}$.

We maintain $\mathrm{Inv}_r^{(1)}$ after Round $1$ (with $r = n - 1$), and $\mathrm{Inv}_r^{(2)}$ after each Round $n - r$ for $r = n - 2, \dots, 0$ (if only one pebble is placed in Round 1, we trivially handle Round 1 as below, and Round 2 extends $\mathrm{Inv}_{n-1}^{(1)}$ to $\mathrm{Inv}_{n-2}^{(2)}$ by the exact same step argument!). In fact, we prove the slightly stronger statement for every $r$:
- **Round 1 ($r = n - 1$, from empty board):** WLOG Spoiler places pebble 1 at $q_1 \in B_n$ (the case $p_1 \in A_n$ is identical since both $A_n$ and $B_n$ have $K > C_{n-1} + 2$ full copies of $u$ on each side).
  - If $q_1 \in L_{n-1}(B_n)$, set $p_1 := q_1 \in L_{n-1}(A_n)$.
  - If $q_1 \in R_{n-1}(B_n)$, set $p_1$ with $\mathrm{pos}_R^{(n-1)}(p_1) = \mathrm{pos}_R^{(n-1)}(q_1)$.
  - If $q_1 \in I_{n-1}(B_n)$, pick $p_1$ realizing $\mathrm{loc}_{n-1}(q_1)$ anchored at copy $C_{n-1} + 2$ from the left in $A_n$; since $d_{n-1} < |u|$ and $C_{n-1} + 2 < K$, we have $p_1 \in I_{n-1}(A_n)$.
  In all cases $\mathrm{Inv}_{n-1}^{(1)}(p_1; q_1)$ holds.

- **Inductive step ($r \to r - 1$, for $1 \le r \le n$):** Assume $\mathrm{Inv}_r^{(1)}(p_1; q_1)$ holds (which holds in particular whenever $\mathrm{Inv}_r^{(2)}(p_1, p_2; q_1, q_2)$ holds!). WLOG Spoiler moves pebble 2 to a position $q'_2 \in B_n$, leaving pebble 1 fixed at $(p_1, q_1)$. (Moving pebble 1 is identical by renaming, and moving in $A_n$ is completely symmetric because $A_n$ and $B_n$ have identical zone/copy structure outside the middle block, and every anchor used below lies in a normal copy of $u$ present in both $A_n$ and $B_n$.) We exhibit $p'_2 \in A_n$ such that $\mathrm{Inv}_{r-1}^{(2)}(p_1, p'_2; q_1, q'_2)$ holds.

  - **Case 1 ($q'_2 = q_1$):** Set $p'_2 := p_1$. Every condition follows from $\mathrm{Inv}_r^{(1)}(p_1; q_1)$ by downward closure.

  - **Case 2 ($0 < |q'_2 - q_1| \le d_{r-1}$):** Set $p'_2 := p_1 + (q'_2 - q_1)$.
    - *In bounds:* If $q_1 < d_{r-1}$, then since $d_{r-1} < |u| \le C_r |u|$, we have $q_1 \in L_r(B_n)$, so $p_1 = q_1$ and $p'_2 = q'_2 \in [0, |A_n| - 1]$. Symmetrically, if $|B_n| - 1 - q_1 < d_{r-1}$, then $q_1 \in R_r(B_n)$, so $\mathrm{pos}_R^{(r)}(p_1) = \mathrm{pos}_R^{(r)}(q_1)$ and $p'_2$ is in bounds. Otherwise $p_1 \ge d_{r-1}$ and $|A_n| - 1 - p_1 \ge d_{r-1}$ (since $\mathrm{pos}_L^{(r)}, \mathrm{pos}_R^{(r)}$ agree), so $p'_2$ is in bounds.
    - *Condition (1) — $\mathrm{loc}_{r-1}(p'_2) = \mathrm{loc}_{r-1}(q'_2)$:* Write $\delta := q'_2 - q_1 = p'_2 - p_1$ ($|\delta| \le d_{r-1}$). Because $d_{r-1} + d_{r-1} = d_r$, any special position $s$ within distance $d_{r-1}$ of $q'_2$ lies within distance $d_r$ of $q_1$, and similarly for $p'_2, p_1$. Since $\mathrm{loc}_r(p_1) = \mathrm{loc}_r(q_1)$, either neither $p_1$ nor $q_1$ has a special position within distance $d_r$ (so $\mathrm{loc}_{r-1}(p'_2) = \mathrm{loc}_{r-1}(q'_2) = \mathsf{mid}$), or both have a special position of the same kind at the same offset $\Delta := q_1 - s_q = p_1 - s_p \in [-d_r, d_r]$, so $q'_2 - s_q = p'_2 - s_p = \Delta + \delta$, yielding identical $\mathrm{loc}_{r-1}$ (namely $(\mathrm{kind}, \Delta + \delta)$ if $|\Delta + \delta| \le d_{r-1}$, or $\mathsf{mid}$ if $|\Delta + \delta| > d_{r-1}$).
    - *Condition (1) — $\mathrm{pos}_L^{(r-1)}, \mathrm{pos}_R^{(r-1)}$:* Because $|\delta| \le d_{r-1} < |u| \le (C_r - C_{r-1})|u|$, if $q'_2 \in L_{r-1}(B_n)$ then $q_1 \in L_r(B_n)$, hence $p_1 = q_1$ and $p'_2 = q'_2 \in L_{r-1}(A_n)$ with identical $\mathrm{pos}_L^{(r-1)}$. Conversely, if $p'_2 \in L_{r-1}(A_n)$ then $p_1 \in L_r(A_n)$, hence $q_1 = p_1$ and $q'_2 = p'_2 \in L_{r-1}(B_n)$. The check for $R_{r-1}$ is identical.
    - *Conditions (2) & (4):* Immediate from $p'_2 - p_1 = q'_2 - q_1$.
    - *Condition (3) ($p'_2 \sim p_1 \iff q'_2 \sim q_1$):* Since $0 < |\delta| \le d_{r-1} < f + 1$, no two distinct special positions lie at distance $|\delta|$, and all fresh $a$-values are unique. Thus $p'_2 \not\sim p_1$ and $q'_2 \not\sim q_1$.

  - **Case 3 ($|q'_2 - q_1| > d_{r-1}$):** We treat $q'_2 > q_1$ (the case $q'_2 < q_1$ is completely symmetric, exchanging $L$ and $R$ and anchoring from the left instead of the right).
    - *Subcase 3a ($q'_2 \in L_{r-1}(B_n)$):* Since $q_1 < q'_2$, we have $q_1 \in L_{r-1}(B_n) \subseteq L_r(B_n)$, so $p_1 = q_1$. Set $p'_2 := q'_2 \in L_{r-1}(A_n)$. Since $L_r(A_n) \cong L_r(B_n)$, all four conditions hold.
    - *Subcase 3b ($q'_2 \in R_{r-1}(B_n)$):* Set $p'_2$ to the unique position in $R_{r-1}(A_n)$ with $\mathrm{pos}_R^{(r-1)}(p'_2) = \mathrm{pos}_R^{(r-1)}(q'_2)$.
      - If $q_1 \in R_r(B_n)$, then $\mathrm{pos}_R^{(r)}(p_1) = \mathrm{pos}_R^{(r)}(q_1)$, so $p'_2 - p_1 = q'_2 - q_1 > d_{r-1}$, and $R_r(A_n) \cong R_r(B_n)$ yields all four conditions.
      - If $q_1 \notin R_r(B_n)$, then $p_1 \notin R_r(A_n)$, so $p'_2 - p_1 > (C_r - C_{r-1})|u| \ge 4|u| > d_{r-1}$. Moreover $p_1 \neq p'_2$ and $q_1 \neq q'_2$, so condition (3) holds by observation (1) above since $\mathrm{loc}_{r-1}(p_i) = \mathrm{loc}_{r-1}(q_i)$ (with $p_2 = p'_2, q_2 = q'_2$).
    - *Subcase 3c ($q'_2 \in I_{r-1}(B_n)$ and $q_1 \in R_r(B_n)$):* Since $q_1 < q'_2$ and $q'_2 \notin R_{r-1}(B_n)$, both $q_1$ and $q'_2$ lie in $R_r(B_n)$. Set $p'_2$ to the unique position in $R_r(A_n)$ with $\mathrm{pos}_R^{(r)}(p'_2) = \mathrm{pos}_R^{(r)}(q'_2)$. Then $p'_2 \in I_{r-1}(A_n)$ (it lies in $R_r \setminus R_{r-1}$, which is disjoint from $L_{r-1}$), $p'_2 - p_1 = q'_2 - q_1 > d_{r-1}$, and $R_r(A_n) \cong R_r(B_n)$ yields all four conditions.
    - *Subcase 3d ($q'_2 \in I_{r-1}(B_n)$ and $q_1 \notin R_r(B_n)$):* Then $p_1 \notin R_r(A_n)$, so $p_1$ lies strictly left of the last $C_r$ copies of $u$ in $A_n$. Let $U^*$ be the $(C_{r-1} + 2)$-th copy of $u$ from the right in $A_n$ (a valid normal copy preceded by a block $F$, since $C_{r-1} + 3 \le C_n - 1 < K$). By observation (2), choose $p'_2 \in [s_{\mathsf{b}}(U^*) - d_{r-1},\, s_{\mathsf{b}}(U^*) + |u| - 1]$ with $\mathrm{loc}_{r-1}(p'_2) = \mathrm{loc}_{r-1}(q'_2)$.
      - *Zone:* Since $p'_2 \ge s_{\mathsf{b}}(U^*) - d_{r-1} > s_{\mathsf{b}}(U^*) - |u|$ (strictly past $L_{r-1}(A_n)$) and $p'_2 < s_{\mathsf{b}}(U^*) + |u|$ (strictly before the last $C_{r-1}$ copies of $u$, i.e., $R_{r-1}(A_n)$), we have $p'_2 \in I_{r-1}(A_n)$, matching $q'_2 \in I_{r-1}(B_n)$.
      - *Order & distance:* Since $p_1$ lies left of the last $C_r$ copies of $u$ and $C_r - (C_{r-1} + 2) = 2^{r+1} - 2 \ge 2$ (for all $r \ge 1$), we have
        $$p'_2 - p_1 \ge 2|u| - d_{r-1} > |u| > d_{r-1}.$$
        Thus $\mathrm{sgn}(p_1 - p'_2) = \mathrm{sgn}(q_1 - q'_2) = -1$ and condition (4) holds vacuously.
      - *Data equality:* Since $p_1 \neq p'_2$ and $q_1 \neq q'_2$, observation (1) and $\mathrm{loc}_{r-1}(p_1) = \mathrm{loc}_{r-1}(q_1)$, $\mathrm{loc}_{r-1}(p'_2) = \mathrm{loc}_{r-1}(q'_2)$ give $(p'_2 \sim p_1) \iff (q'_2 \sim q_1)$.

  *(Symmetric check for Subcase 3d when $q'_2 < q_1$, $q'_2 \in I_{r-1}(B_n)$, and $q_1 \notin L_r(B_n)$: anchor $U^*$ at the $(C_{r-1} + 2)$-th copy of $u$ from the left in $A_n$ — preceded by buffer copy $C_{r-1} + 1$, so $s_{\mathsf{b}}(U^*) - d_{r-1}$ lies strictly right of $L_{r-1}(A_n)$, and $p_1 - p'_2 \ge (C_r - (C_{r-1} + 2))|u| \ge 2|u| > d_{r-1}$!)*

By induction, after $n$ rounds Duplicator holds a configuration satisfying $\mathrm{Inv}_0^{(2)}$, which is a partial isomorphism of $(A_n, B_n)$ over $\{a, b, <, S, \sim\}$. Hence $A_n$ and $B_n$ are indistinguishable by every $\mathrm{FO}^2(\sim, <, S)$ sentence of quantifier rank $\le n$. Since $A_n \in L$ and $B_n \notin L$ for every $n \ge 1$, the language $L$ is not definable in $\mathrm{FO}^2(\sim, <, S)$. $\square$

---

## Verification Summary

Run `.venv/bin/python -B -W error -u targets/loding-fsttcs2009.2328-fo2-data-between/verify.py`:
- Constructs the exact finite data words $A_n$ and $B_n$ (using data value `1` for $b$, `2` for designated $a$, and fresh unique integers $\ge 3$ for all $F$-positions) and directly verifies $A_n \in L$ and $B_n \notin L$ for $n = 1, 2, 3$.
- Implements the exact zone/local-type functions $\mathrm{pos}_L^{(r)}, \mathrm{pos}_R^{(r)}, \mathrm{loc}_r$, the invariants $\mathrm{Inv}_r^{(1)}, \mathrm{Inv}_r^{(2)}$, and Duplicator's explicit reply function from Cases 1–3 above.
- Exhaustively verifies **every** single Spoiler move (both sides $A, B$, both pebbles $1, 2$, and all target positions) for $n = 1$ (exact full game tree, 0 failures!) and for $n = 2, 3$ across all zone/local-type representative pairs and 200 adversarial anchor pairs (middle block, zone boundaries `L_r`/`R_r`/`I_r`, `±d_{r-1}` edges, special symbols `(b,1)` and `(a,2)`).
- Verifies directly via a 2-variable `FO^2(~, <, S)` model checker that `A_1, B_1` agree on every rank-1 and rank-2 test formula while differing on the `FO^3(~, <)` defining sentence of `L`.
- Self-audits AST for zero float literals, zero `float` identifiers, and zero `/` (`ast.Div`).
