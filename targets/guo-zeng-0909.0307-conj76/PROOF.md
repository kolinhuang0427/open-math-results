# Disproof of Guo–Zeng (2009/2010) Conjecture 7.6

**Result.** Section 7 **`Conjecture 7.6`** of Victor J. W. Guo and Jiang Zeng, *Factors of binomial sums from the Catalan triangle* (`arXiv:0909.0307v2`, `0909.0307.src` lines 659–669), is **FALSE unconditionally on both branches** of its piecewise congruence.

Recall the Catalan triangle entries (`L83–L84`):
$$B_{n,k} := \frac{k}{n}\binom{2n}{n-k} = \binom{2n-1}{n-k} - \binom{2n-1}{n-k-1} \qquad (1 \le k \le n),$$
with the convention $\binom{2n-1}{-1} = 0$. Define
$$S(n, r, s) := \sum_{k=1}^{n} B_{n,k}^{r} B_{2n,k}^{s}, \qquad M(n, r, s) := \binom{4n}{n} 2^{\min\{2r,s\}-1}.$$
Conjecture 7.6 asserts that for all integers $n, r, s \ge 1$ with $r \not\equiv s \pmod 2$,
$$S(n, r, s) \equiv \begin{cases} \binom{4n}{n} 2^{\min\{2r,s\}-2}, & \text{if } n = \frac{2^a(2^{2b+1}+1)}{3}, \\ 0, & \text{otherwise,} \end{cases} \pmod{M(n, r, s)}.$$

*(Remark on the parameter domain of $a, b$: For integers $a, b \ge 0$, the odd part of $\frac{2^a(2^{2b+1}+1)}{3}$ is $\frac{2^{2b+1}+1}{3} \in \{1, 3, 11, 43, \dots\}$ since $2^{2b+1} \equiv -1 \pmod 3$. Allowing negative $b \in \mathbb{Z}$ produces no additional positive integers: for $b = -c$ with $c \ge 1$, $2^{1-2c}+1 = \frac{2^{2c-1}+1}{2^{2c-1}}$ yields $\frac{2^{a-(2c-1)}(2^{2(c-1)+1}+1)}{3}$, which already lies in the $a, b \ge 0$ set since integrality forces $a \ge 2c-1$.)*

---

## Theorem 1 (Disproof of the `if` Branch)

For $n = 1$, every odd $r \ge 1$, and every even $s > 2r$, the hypotheses of Conjecture 7.6 hold and $n = 1 = \frac{2^0(2^1+1)}{3}$ falls in the first (`if`) branch, yet
$$S(1, r, s) \equiv 0 \not\equiv 2^{2r} \pmod{2^{2r+1}}.$$
The smallest counterexample is $(n, r, s) = (1, 1, 4)$, where $S(1, 1, 4) = 16 \equiv 0 \not\equiv 4 \pmod 8$.

### Proof

For $n = 1$ we have $B_{1,1} = \frac{1}{1}\binom{2}{0} = 1$, $B_{2,1} = \frac{1}{2}\binom{4}{1} = 2$, and $\binom{4}{1} = 4 = 2^2$. Since $r$ is odd and $s$ is even, $r \not\equiv s \pmod 2$. Since $s > 2r$ and both $s, 2r$ are even, we have $s \ge 2r + 2$ and $\min\{2r, s\} = 2r$. Thus:
- modulus: $M(1, r, s) = 4 \cdot 2^{2r-1} = 2^{2r+1}$,
- predicted residue: $\binom{4}{1} 2^{2r-2} = 4 \cdot 2^{2r-2} = 2^{2r}$,
- actual sum: $S(1, r, s) = B_{1,1}^r B_{2,1}^s = 1^r \cdot 2^s = 2^s$.

Since $s \ge 2r + 2 > 2r + 1$, we have $2^{2r+1} \mid 2^s$, so $S(1, r, s) \equiv 0 \not\equiv 2^{2r} \pmod{2^{2r+1}}$. $\square$

*(Additional non-$n=1$ counterexamples on the `if` branch verified in [verify.py](verify.py): $(3, 1, 2)$ gives $S(3, 1, 2) = 208{,}120 = 473 \cdot 440 \equiv 0 \not\equiv 220 \pmod{440}$, and $(6, 1, 2)$ gives $S(6, 1, 2) = 37{,}951{,}665{,}057{,}768 = 140{,}983{,}629 \cdot 269{,}192 \equiv 0 \not\equiv 134{,}596 \pmod{269{,}192}$; likewise $(2,1,4), (4,1,4), (8,1,4), (11,1,2), (12,1,2)$ fail.)*

---

## Theorem 2 (Disproof of the `otherwise` Branch)

For $n = 7$, every even $r \ge 2$, and $s = 1$, the hypotheses of Conjecture 7.6 hold and $n = 7$ falls in the second (`otherwise`) branch, yet
$$S(7, r, 1) \equiv 4 \not\equiv 0 \pmod 8,$$
while $8 \mid \binom{28}{7} = M(7, r, 1)$. Consequently $M(7, r, 1) \nmid S(7, r, 1)$ for every even $r \ge 2$.

The minimal `otherwise`-branch counterexample with $n = 7$ is $(n, r, s) = (7, 2, 1)$, where
$$S(7, 2, 1) = 2{,}933{,}852{,}793{,}300 = 2{,}477{,}832 \cdot 1{,}184{,}040 + 592{,}020 \equiv 592{,}020 \not\equiv 0 \pmod{1{,}184{,}040}.$$

### Proof

First, $7$ is not of the form $\frac{2^a(2^{2b+1}+1)}{3}$ ($a, b \ge 0$): since $7$ is odd and $\frac{2^{2b+1}+1}{3}$ is an odd integer, we would need $a = 0$ and $2^{2b+1} = 3 \cdot 7 - 1 = 20$, which is not a power of $2$. Thus $n = 7$ lies in the `otherwise` branch.

Second, for any even $r \ge 2$ and $s = 1$, we have $r \not\equiv s \pmod 2$ and $\min\{2r, 1\} = 1$, so the modulus is $M(7, r, 1) = \binom{28}{7} = 1{,}184{,}040 = 8 \cdot 148{,}005$, which is divisible by $8$. The conjecture therefore requires $S(7, r, 1) \equiv 0 \pmod 8$.

The entries of rows $7$ and $14$ (for $1 \le k \le 7$) of the Catalan triangle are:
- $B_{7,1} = 429,\; B_{7,2} = 572,\; B_{7,3} = 429,\; B_{7,4} = 208,\; B_{7,5} = 65,\; B_{7,6} = 12,\; B_{7,7} = 1$,
- $B_{14,1} = 2{,}674{,}440,\; B_{14,2} = 4{,}345{,}965,\; B_{14,3} = 4{,}601{,}610,\; B_{14,4} = 3{,}749{,}460,\; B_{14,5} = 2{,}466{,}750,\; B_{14,6} = 1{,}332{,}045,\; B_{14,7} = 592{,}020$.

Evaluating each summand $T_k := B_{7,k}^r B_{14,k}$ modulo $8$ for any even $r \ge 2$:
1. **$k = 1$:** $B_{14,1} = 2{,}674{,}440 = 8 \cdot 334{,}305 \equiv 0 \pmod 8$, so $T_1 \equiv 0 \pmod 8$.
2. **$k \in \{2, 4, 6\}$:** $B_{7,2} = 572 = 4 \cdot 143$, $B_{7,4} = 208 = 4 \cdot 52$, and $B_{7,6} = 12 = 4 \cdot 3$ are all divisible by $4$. Since $r \ge 2$, $4^r$ is divisible by $16$, hence $T_2 \equiv T_4 \equiv T_6 \equiv 0 \pmod 8$.
3. **$k \in \{3, 5\}$:** $B_{7,3} = 429 \equiv 1 \pmod 4$ and $B_{7,5} = 65 \equiv 1 \pmod 4$, so $B_{7,3}^r \equiv B_{7,5}^r \equiv 1 \pmod 4$ for every $r \ge 1$. Since $B_{14,3}$ and $B_{14,5}$ are both even, for any integer $u \equiv 1 \pmod 4$ and any even $v$ we have $uv \equiv v \pmod 8$ (writing $u = 1 + 4t$ and $v = 2m$ gives $uv = v + 8tm$). Therefore
   $$T_3 + T_5 \equiv B_{14,3} + B_{14,5} = 4{,}601{,}610 + 2{,}466{,}750 = 7{,}068{,}360 = 8 \cdot 883{,}545 \equiv 0 \pmod 8.$$
4. **$k = 7$:** $B_{7,7} = 1$ and $B_{14,7} = 592{,}020 = 8 \cdot 74{,}002 + 4 \equiv 4 \pmod 8$, so $T_7 \equiv 4 \pmod 8$.

Summing all seven terms modulo $8$ gives $S(7, r, 1) \equiv 0 + 0 + 0 + 4 = 4 \not\equiv 0 \pmod 8$. Since $8 \mid M(7, r, 1)$, it follows that $S(7, r, 1) \not\equiv 0 \pmod{M(7, r, 1)}$ for every even $r \ge 2$. $\square$

*(Additional `otherwise`-branch counterexamples verified in [verify.py](verify.py): $(14, 2, 1)$ and $(15, 2, 1)$ also yield residue $M/2 \not\equiv 0 \pmod M$.)*

---

## Computational Verification Summary

[verify.py](verify.py) (pure stdlib, `ast`-only import, integer-only, zero floats/complex/`ast.Div`/`ast.Pow`/`pow`, with AST self-audit) runs three independent checks under `.venv/bin/python -B -W error -u`:
1. **Suite 1 — Catalan triangle identity & exact values:** checks $\frac{k}{n}\binom{2n}{n-k} = \binom{2n-1}{n-k} - \binom{2n-1}{n-k-1}$ for all $1 \le k \le n \le 30$, row sum $\sum_{k=1}^n B_{n,k} = \frac{1}{2}\binom{2n}{n}$, and every explicit $B_{7,k}, B_{14,k}, \binom{28}{7}$ and mod-$8$ congruence cited in Theorem 2.
2. **Suite 2 — Explicit counterexamples & infinite families:** verifies $(1,1,4)$, $(3,1,2)$, $(6,1,2)$, $(2,1,4)$, $(4,1,4)$, $(8,1,4)$, $(11,1,2)$, $(12,1,2)$ on the `if` branch; $(7,2,1)$, $(14,2,1)$, $(15,2,1)$ on the `otherwise` branch; the `if`-branch family $(1, r, s)$ for all odd $1 \le r \le 11$ and even $2r < s \le 2r+10$; and the `otherwise`-branch family $(7, r, 1)$ for all even $2 \le r \le 24$.
3. **Suite 3 — Domain classification & full scan:** verifies `is_special(n)` matches direct enumeration of $\{2^a(2^{2b+1}+1)/3 : a, b \ge 0\}$ for $1 \le n \le 20$ (`[1, 2, 3, 4, 6, 8, 11, 12, 16]`), checks $n = 7$ is non-special, and verifies the complete counterexample count over $1 \le n \le 12$, $1 \le r \le 5$, $1 \le s \le 6$ with $r \not\equiv s \pmod 2$.
