# Counterexample to Conjecture~\ref{signcohconj} (Lee, arXiv:1008.2194v1)

**Claim refuted:** Conjecture~\ref{signcohconj} of Kyungyong Lee, *"Strong sign-coherency of certain symmetric polynomials, with application to cluster algebras"*, `arXiv:1008.2194v1` (lines 276–278), as well as the statement on line 280 that it holds for $n \le 7$.

> Suppose that Conjecture~\ref{symconj} is true. When expanded in terms of monomial $($resp. Schur, complete homogeneous, elementary and power sum$)$ symmetric polynomials, $EC_n(Z; q, t, r)$ is sign-coherent, i.e., for any partition $\lambda$, its coefficient of $m_\lambda$ $($resp. $s_\lambda, h_\lambda, e_\lambda, p_\lambda)$ is a polynomial of $q, t, r$ with either all nonnegative or all nonpositive integer coefficients, and the sign depends only on the parity of the number of parts in $\lambda$.

## 1. Reduction to the Homogeneous Top Component $EC_n^{\mathrm{top}}(Z; t, r)$

In the definition of $EC_n(Z; q, t, r)$ (line 267):
- For every block $S_j$ of size $m_j = |S_j|$, the factor $e(S_j)$ (line 256) is a polynomial in $r$ and $Z$ in which each of the $m_j - 1$ factors has the form $r L - i$ with $L$ linear in $Z$ and $i \in \{1, \dots, m_j - 1\}$. Thus $\deg_Z(e(S_j)) \le m_j - 1$, and its homogeneous part of $Z$-degree $m_j - 1$ is obtained by dropping every constant $-i$.
- Each block factor $-|S_j| q + t\sigma(S_j) - r \sum_{i=1}^{j-1} d(j, i)$ has $Z$-degree at most $1$, and its homogeneous part of $Z$-degree $1$ is obtained by setting $q = 0$.

Therefore, setting $q = 0$ removes only monomials divisible by $q$ (preserving every $q^0 t^a r^b$ coefficient in every symmetric-basis expansion), and $\deg_Z(EC_n(Z; 0, t, r)) \le \sum_{j=1}^{|P|} ((m_j - 1) + 1) = n$. Moreover, since the symmetric basis polynomials $\{b_\lambda(Z)\}_{|\lambda| \le n}$ ($b \in \{s, e, m, h, p\}$) are homogeneous of $Z$-degree $|\lambda|$ and linearly independent in $n$ variables for $|\lambda| = n$, the coefficient of $b_\lambda(Z)$ (for any $\lambda \vdash n$) in $EC_n(Z; q, t, r)$ evaluated at $q = 0$ equals its coefficient in the homogeneous degree-$n$ component:
$$
EC_n^{\mathrm{top}}(Z; t, r) := n! \sum_{P = (S_1 < \cdots < S_{|P|}) \in \mathcal{S}} e^{\mathrm{top}}(P) \prod_{j=1}^{|P|} \left(t\sigma(S_j) - r \sum_{i=1}^{j-1} d(j, i)\right),
$$
where
$$
e^{\mathrm{top}}(T) := \begin{cases} 1, & m = 1, \\ \frac{1}{m!} \sum_{(p_2,\dots,p_m) \in \mathcal{W}} \prod_{i=1}^{m-1} r\bigl(z_{T(1)} + z_{T(p_2)} + \cdots + z_{T(p_i)} - i z_{T(p_{i+1})}\bigr), & m \ge 2. \end{cases}
$$

## 2. Explicit Exact Polynomial Identities and Counterexamples

Pure-integer symbolic expansion in $\mathbb{Z}[t, r][z_1, \dots, z_n]$ (zero modular arithmetic, zero floating point, verified independently by brute-force set-partition/permutation evaluation in `verify.py`) proves that both $EC_6^{\mathrm{top}}(Z; t, r)$ and $EC_7^{\mathrm{top}}(Z; t, r)$ are **identically symmetric** in $z_1, \dots, z_n$, and uniquely yields their exact Schur ($s_\lambda$) and elementary ($e_\lambda$) expansions.

### A. Strongest Failure: Internal Mixed Signs at $n = 7$ (Both Schur and Elementary Bases)

In $EC_7(Z; q, t, r)$ (evaluated at $q = 0$, retaining all $q^0 t^a r^b$ terms):

1. **Schur basis, $\lambda = (3, 2, 2) \vdash 7$:**
   $$
   [s_{(3,2,2)}(Z)]\, EC_7(Z; 0, t, r) \;=\; 168\, t^3 r^4 - 1176\, t^2 r^5 - 1344\, t r^6 \;=\; 168\, t r^4 (t^2 - 7 t r - 8 r^2).
   $$
   The three nonzero integer coefficients are $+168$, $-1176$, and $-1344$: mixed signs occur **within a single partition's coefficient polynomial**. Note also that under all four sign substitutions $(t, r) \mapsto (\pm t, \pm r)$:
   - $(+t, +r)$: $(+168, -1176, -1344)$,
   - $(+t, -r)$: $(+168, +1176, -1344)$,
   - $(-t, +r)$: $(-168, -1176, +1344)$,
   - $(-t, -r)$: $(-168, +1176, +1344)$,
   the coefficients **still have mixed signs** (since the signs of $(t^3 r^4, t^2 r^5, t r^6)$ cannot be aligned by flipping the signs of $t$ and $r$, and setting $q \mapsto -q$ does not affect $q^0$ terms).

2. **Elementary basis, $\lambda = (3, 3, 1) \vdash 7$:**
   $$
   [e_{(3,3,1)}(Z)]\, EC_7(Z; 0, t, r) \;=\; -168\, t^3 r^4 - 504\, t^2 r^5 + 4704\, t r^6 \;=\; 168\, t r^4 (-t^2 - 3 t r + 28 r^2).
   $$
   Again, the nonzero coefficients $(-168, -504, +4704)$ have mixed signs within a single partition, and remain mixed-sign under every sign change $(q, t, r) \mapsto (\pm q, \pm t, \pm r)$.

3. **Additional $n = 7$ parity violation (Schur basis):**
   $s_{(2,2,2,1)}$ (4 parts, even) has coefficient $+672 t^3 r^4 + 3696 t^2 r^5 + 3024 t r^6 > 0$, opposite in sign to $s_{(6,1)}$ (2 parts, even), which has coefficient $-840 t^2 r^5 - 1560 t r^6 < 0$ (and $s_{(5,2)}, s_{(4,3)}, s_{(4,1,1,1)}, s_{(3,2,1,1)}, s_{(2,1^5)}$, all strictly negative).

### B. Minimal Failure: Parity Clause at $n = 6$ (Schur Basis)

In $EC_6(Z; q, t, r)$ evaluated at $q = 0$, every $s_\lambda$ for $\lambda \vdash 6$ is individually single-signed, **but** the sign does **not** depend only on the parity of the number of parts $\ell(\lambda)$:

- $\lambda = (2, 2, 2)$ ($\ell(\lambda) = 3$, **odd**): $[s_{(2,2,2)}]\, EC_6(Z; 0, t, r) = +120\, t^2 r^4 + 120\, t r^5$ (strictly positive coefficients).
- $\lambda = (6)$ ($\ell(\lambda) = 1$, **odd**): $[s_{(6)}]\, EC_6(Z; 0, t, r) = -120\, t r^5$ (strictly negative).
- $\lambda = (4, 1, 1)$ ($\ell(\lambda) = 3$, **odd**): $-180\, t^3 r^3 - 1044\, t^2 r^4 - 984\, t r^5$ (strictly negative).
- $\lambda = (3, 2, 1)$ ($\ell(\lambda) = 3$, **odd**): $-180\, t^3 r^3 - 876\, t^2 r^4 - 696\, t r^5$ (strictly negative).
- $\lambda = (2, 1, 1, 1, 1)$ ($\ell(\lambda) = 5$, **odd**): $-360\, t^5 r - 4920\, t^4 r^2 - 22680\, t^3 r^3 - 40344\, t^2 r^4 - 22344\, t r^5$ (strictly negative).

(Every even-length $\lambda \vdash 6$ has strictly positive coefficients, and for $n \in \{1, 2, 3, 4, 5\}$ the Schur top component satisfies both single-signedness and alternating parity $(-1)^{n - \ell(\lambda)}$.)

## 3. Verification Note & Non-Claims

- Adding back terms divisible by $q$ cannot cancel any $q^0 t^a r^b$ coefficient, and lower $Z$-degree terms ($|\mu| < n$) cannot contribute to any basis element $s_\lambda$ or $e_\lambda$ with $|\lambda| = n$. Hence the exact coefficients of $(t^3 r^4, t^2 r^5, t r^6)$ reported above are verbatim coefficients in the full polynomial $EC_7(Z; q, t, r)$ (and similarly for $EC_6(Z; q, t, r)$).
- **Logical remark:** Conjecture~\ref{signcohconj} begins *"Suppose that Conjecture~\ref{symconj} is true."* Under that hypothesis, the exact coefficients above directly contradict its conclusion at $n = 6$ and $n = 7$. (For completeness, $EC_6^{\mathrm{top}}$ and $EC_7^{\mathrm{top}}$ themselves are unconditionally verified symmetric in `verify.py`.)
- **Scope / non-claims:** We make no claim about Conjecture~\ref{symconj} (symmetry of $EC_n$), about the monomial ($m$), complete homogeneous ($h$), or power sum ($p$) bases (which remain sign-coherent on $EC_n^{\mathrm{top}}$ through $n = 7$), or about Conjecture~\ref{ECecconj}.

## 4. Exact Reproduction

Run:
```bash
.venv/bin/python -B -W error -u targets/lee-1008.2194-signcoh-ce/verify.py
```
`verify.py` uses pure Python stdlib integer arithmetic (zero floats, zero complex numbers, zero `/` division, zero `**` exponentiation) to:
1. Check the exact symbolic DP against Lee's verbatim `Example~\ref{ECexample}` for $EC_1, EC_2, EC_3$ (with full $q, t, r$).
2. Cross-check $EC_6^{\mathrm{top}}$ and $EC_7^{\mathrm{top}}$ against a direct brute-force set-partition and permutation evaluation of Lee's definition at $Z = (1, 2, \dots, n)$, $(t, r) = (1, 2)$ and $(3, -1)$.
3. Verify exact full symbolic symmetry of $EC_6^{\mathrm{top}}$ (1,512 nonzero terms) and $EC_7^{\mathrm{top}}$ (6,468 nonzero terms).
4. Compute exact Kostka numbers $K_{\lambda,\mu}$ via SSYT backtracking and exact elementary-to-monomial coefficients $M_{\lambda,\mu}$ via $0$–$1$ matrix counting, invert both unimodular triangular systems over $\mathbb{Z}$ (zero division), verify exact reconstruction of every single monomial of $EC_6^{\mathrm{top}}$ and $EC_7^{\mathrm{top}}$, and assert all counterexample witnesses above (including invariance of mixed signs under all 4 sign flips of $(t, r)$).
5. Confirm $n = 1, \dots, 5$ pass the top-degree Schur sign-coherence and parity check.
