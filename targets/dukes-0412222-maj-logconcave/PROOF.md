# Disproof of Dukes (2004/2007) Conjecture 4.1(i)

**Result.** Conjecture 4.1(i) (`\label{myconjecture}`, part (i)) of W. M. B. Dukes, *Permutation statistics on involutions* (`arXiv:math/0412222v1`, Section 4, lines 821–825) is **FALSE for every integer $n \ge 4$**.

Recall that for $I_n = \{\sigma \in S_n : \sigma^2 = \mathrm{id}\}$, $\mathrm{Des}(\sigma) = \{i \in \{1,\dots,n-1\} : \sigma_i > \sigma_{i+1}\}$, $\mathrm{maj}(\sigma) = \sum_{i \in \mathrm{Des}(\sigma)} i$, and
$$\mathcal{I}_n^{\mathrm{maj}}(q) = \sum_{\sigma \in I_n} q^{\mathrm{maj}(\sigma)}.$$
Write $a_{n,i} := [q^i]\mathcal{I}_n^{\mathrm{maj}}(q)$ for $0 \le i \le \binom{n}{2}$. A sequence $(a_0, a_1, \dots, a_d)$ is log-concave if $a_i^2 \ge a_{i-1} a_{i+1}$ for all $1 \le i \le d-1$.

---

## Theorem 1 (Universal Failure for Every $n \ge 4$)

For every integer $n \ge 4$,
$$a_{n,0} = 1, \qquad a_{n,1} = 1, \qquad a_{n,2} = 2.$$
Consequently, at $i = 1$ (which satisfies $1 \le i \le \binom{n}{2} - 1$ since $\binom{n}{2} \ge 6$ for $n \ge 4$),
$$a_{n,1}^2 = 1^2 = 1 < 2 = 1 \cdot 2 = a_{n,0}\, a_{n,2}.$$
Hence $\{[q^i]\mathcal{I}_n^{\mathrm{maj}}(q)\}_{i=0}^{\binom{n}{2}}$ is not log-concave for any $n \ge 4$.

### Proof

Fix $n \ge 4$ and let $\sigma = \sigma_1 \sigma_2 \cdots \sigma_n \in I_n$ be written in one-line notation, so $\sigma(\sigma(k)) = k$ for all $k \in \{1,\dots,n\}$.

1. **$a_{n,0} = 1$.** We have $\mathrm{maj}(\sigma) = 0$ if and only if $\mathrm{Des}(\sigma) = \emptyset$, i.e. $\sigma_1 < \sigma_2 < \dots < \sigma_n$. The unique such permutation in $S_n$ is the identity $\mathrm{id} = 12\cdots n$, which satisfies $\mathrm{id}^2 = \mathrm{id}$. Thus $a_{n,0} = 1$.

2. **$a_{n,1} = 1$.** Since every descent position $j \ge 2$ contributes at least $2$ to $\mathrm{maj}(\sigma)$, we have $\mathrm{maj}(\sigma) = 1$ if and only if $\mathrm{Des}(\sigma) = \{1\}$, i.e.
   $$\sigma_1 > \sigma_2 < \sigma_3 < \dots < \sigma_n.$$
   Therefore $\sigma_2$ is strictly smaller than every other entry of $\sigma$, forcing $\sigma_2 = 1$. Because $\sigma$ is an involution, $\sigma_1 = \sigma(\sigma_2) = 2$. The remaining values $\{3,\dots,n\}$ must appear in strictly increasing order in positions $3,\dots,n$, so $\sigma_k = k$ for all $3 \le k \le n$. This uniquely gives the transposition $(1,2) = 2134\cdots n \in I_n$, which indeed has $\mathrm{Des}((1,2)) = \{1\}$ and $\mathrm{maj}((1,2)) = 1$. Thus $a_{n,1} = 1$.

3. **$a_{n,2} = 2$.** The only subset of $\{1,\dots,n-1\}$ whose elements sum to $2$ is $\{2\}$, so $\mathrm{maj}(\sigma) = 2$ if and only if $\mathrm{Des}(\sigma) = \{2\}$, i.e.
   $$\sigma_1 < \sigma_2 > \sigma_3 < \sigma_4 < \dots < \sigma_n.$$
   The minimum value $1$ must occur at a local minimum of the sequence $\sigma_1,\dots,\sigma_n$, so either $\sigma_1 = 1$ or $\sigma_3 = 1$.

   - *Case 1: $\sigma_1 = 1$.* Then $\{\sigma_2,\dots,\sigma_n\} = \{2,\dots,n\}$ satisfies $\sigma_2 > \sigma_3 < \sigma_4 < \dots < \sigma_n$, so $\sigma_3$ is the minimum of $\{2,\dots,n\}$, giving $\sigma_3 = 2$. Since $\sigma$ is an involution, $\sigma_2 = \sigma(\sigma_3) = 3$. The remaining entries $\sigma_4 < \dots < \sigma_n$ must equal $4,\dots,n$. This yields $(2,3) = 13245\cdots n \in I_n$, which indeed satisfies $\mathrm{Des}((2,3)) = \{2\}$ and $\mathrm{maj}((2,3)) = 2$.

   - *Case 2: $\sigma_3 = 1$.* Since $\sigma$ is an involution, $\sigma_1 = \sigma(\sigma_3) = 3$. Then $\sigma_2 > \sigma_1 = 3$, so $\sigma_2 \ge 4$. Hence the value $2$ cannot lie in $\{\sigma_1,\sigma_2,\sigma_3\}$ and must lie in $\{\sigma_4,\dots,\sigma_n\}$ (which is nonempty because $n \ge 4$). Because $\sigma_4 < \dots < \sigma_n$, we must have $\sigma_4 = 2$. Since $\sigma$ is an involution, $\sigma_2 = \sigma(\sigma_4) = 4$. The remaining entries $\sigma_5 < \dots < \sigma_n$ (empty if $n = 4$) must equal $5,\dots,n$. This yields $(1,3)(2,4) = 34125\cdots n \in I_n$, which indeed satisfies $\mathrm{Des}((1,3)(2,4)) = \{2\}$ and $\mathrm{maj}((1,3)(2,4)) = 2$.

   Since $(2,3) \ne (1,3)(2,4)$, we obtain $a_{n,2} = 2$.

4. **Failure of log-concavity.** For every $n \ge 4$, $a_{n,1}^2 = 1 < 2 = a_{n,0} a_{n,2}$. By symmetry of $\mathcal{I}_n^{\mathrm{maj}}(q)$ (Dukes, Corollary 2.4, `math_0412222.src` `L395–L397`), the symmetric index $i = \binom{n}{2} - 1$ also fails with $a_{n,\binom{n}{2}-1}^2 = 1 < 2 = a_{n,\binom{n}{2}-2} a_{n,\binom{n}{2}}$. $\square$

*(Remark: Even the paper's own printed example $\mathcal{I}_{10}^{\mathrm{maj}}(x) = 1 + x + 2x^2 + 4x^3 + \dots + 2x^{43} + x^{44} + x^{45}$ at `L840–L845` exhibits this exact failure at $i = 1$ and $i = 44$.)*

---

## Theorem 2 (Non-Boundary Interior Failures)

Even if one excludes the boundary indices $i = 1$ and $i = \binom{n}{2} - 1$ (restricting to $2 \le i \le \binom{n}{2} - 2$), log-concavity still fails. By exact exhaustive enumeration of $I_n$ (verified in [verify.py](verify.py)):

- **$n = 4$** ($|I_4| = 10$): $\mathcal{I}_4^{\mathrm{maj}}(q) = 1 + q + 2q^2 + 2q^3 + 2q^4 + q^5 + q^6$; fails at $i \in \{1, 5\}$.
- **$n = 5$** ($|I_5| = 26$): fails at $i \in \{1, 9\}$.
- **$n = 6$** ($|I_6| = 76$): $a_{6,3} = 4$, $a_{6,4} = 5$, $a_{6,5} = 7$, so at interior index **$i = 4$**,
  $$a_{6,4}^2 = 25 < 28 = a_{6,3}\, a_{6,5}$$
  (and symmetrically at $i = 11$, $5^2 = 25 < 28 = 7 \cdot 4$). Full failure set: $i \in \{1, 4, 11, 14\}$.
- **$n = 7$** ($|I_7| = 232$): fails at $i \in \{1, 20\}$.
- **$n = 8$** ($|I_8| = 764$): fails at interior indices **$i = 5$** ($10^2 = 100 < 112 = 7 \cdot 16$), **$i = 9$** ($37^2 = 1369 < 1380 = 30 \cdot 46$), **$i = 11$** ($52^2 = 2704 < 2760 = 46 \cdot 60$), and their symmetric twins $i \in \{17, 19, 23\}$. Full failure set: $i \in \{1, 5, 9, 11, 17, 19, 23, 27\}$.
- **$n = 9$** ($|I_9| = 2620$): fails at interior indices **$i = 5$** ($11^2 = 121 < 126 = 7 \cdot 18$), **$i = 7$** ($26^2 = 676 < 684 = 18 \cdot 38$), and symmetric twins $i \in \{29, 31\}$. Full failure set: $i \in \{1, 5, 7, 29, 31, 35\}$.
- **$n = 10$** ($|I_{10}| = 9496$): matches Dukes's printed $\mathcal{I}_{10}^{\mathrm{maj}}(x)$ (`L840–L845`) in all 46 coefficients; fails at $i \in \{1, 44\}$.

---

## Computational Verification Summary

[verify.py](verify.py) (pure stdlib, integer-only, zero floats/complex/`ast.Div`/`ast.Pow`/`pow`, with AST self-audit) runs three independent checks under `.venv/bin/python -B -W error -u`:
1. **Suite 1 — Exact brute-force enumeration** of all involutions in $I_n$ for $1 \le n \le 10$, checking $|I_n|$ against the recurrence $I_n = I_{n-1} + (n-1)I_{n-2}$, symmetry $a_{n,i} = a_{n,\binom{n}{2}-i}$, the universal identity $(a_{n,0}, a_{n,1}, a_{n,2}) = (1, 1, 2)$ for $4 \le n \le 10$, exact match of all 46 coefficients of $\mathcal{I}_{10}^{\mathrm{maj}}(q)$ with Dukes's printed `L840–L845`, and exact failure index lists including interior failures at $n = 6, 8, 9$.
2. **Suite 2 — Independent generating-function cross-check** for $1 \le n \le 10$ via the Adin–Brenti–Roichman identity (with the corrected factor $(t;q)_{n+1}$), asserting coefficient-for-coefficient equality with Suite 1.
3. **Suite 3 — Explicit witness check** verifying all involutions in $I_6$ with $\mathrm{maj} \in \{3,4,5\}$ ($4, 5, 7$ respectively) and checking the universal witnesses $\mathrm{id}, (1,2), (2,3), (1,3)(2,4)$ in $I_n$ for $4 \le n \le 25$.
