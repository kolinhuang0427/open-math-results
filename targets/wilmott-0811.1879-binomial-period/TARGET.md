---
source: "Colin M. Wilmott and Peter R. Wild, 'On Binomial Summations and a Generalised Quantum SWAP Gate', arXiv:0811.1879v1 [quant-ph] (12 Nov 2008), §3 (p. 9; Table 1)."
status: reported
owner: scout-6
updated: 2026-12-12T04:33:00Z
identifiers:
  - arXiv:0811.1879
  - doi:10.48550/arXiv.0811.1879
---

# Wilmott (2008): Exact Period of the Binomial Summation Sequence Modulo $p^m$

## Verbatim Conjecture (`arXiv:0811.1879v1`, §3, p. 9)

> *"Now let us consider the prime power dimension $d = p^m$ with $p$ prime and let us further consider the family of binomial summations $\sum_{i=0}^{j/p^m} \binom{j - (p^m - 1)i}{i}$. **We conjecture that the cycle length of the integer sequence $(a_j)$ for $a_j = \sum_{i=0}^{j/p^m} \binom{j - (p^m - 1)i}{i} \bmod p^m$ is $p^{m-1}(p^{2m} - 1)$; see Table 1.**"*

*(Wilmott proved the prime case $m = 1$ in `0811.1879` §3 and left $m \ge 2$ open as this conjecture; our proof gives a unified 1-page proof for all primes $p$ and all $m \ge 1$ simultaneously!)*

## Resolution Summary

**YES — the conjecture is TRUE for every prime $p$ and every integer $m \ge 1$ (`PROOF.md`).**

Writing $q := p^m$, $f(X) := X^q - X^{q-1} - 1$, and $R_n := (\mathbb{Z}/n\mathbb{Z})[X] / (f(X))$:
1. **Lemma 1 (Exact period = multiplicative order):** Using the impulse response $c_j := a_{j+1} - a_j$, the minimal period of $(a_j \bmod q)$ equals $\mathrm{ord}_{R_q^\times}(X)$.
2. **Lemma 2 (Exact root parameterization in $\mathbb{F}_{q^2}$):** Setting $t := \alpha^{q-1}$ gives a bijection between roots $\alpha$ of $f$ in $\overline{\mathbb{F}}_p$ and $\mu_{q+1}(\mathbb{F}_{q^2}) \setminus \{-1\}$ via $\alpha_t = 1 + t^{-1}$. Hence $f$ is separable, $\alpha_t^{q^2 - 1} = t^{q+1} = 1$, and $X^{q^2 - 1} \equiv 1$ in $R_p$.
3. **Lemma 3 ($\mathrm{ord}_{R_p^\times}(X) = q^2 - 1$):** Primes $r \mid (q+1)$ are ruled out by a primitive $(q+1)$-th root of unity $\zeta$; odd primes $r \mid (q-1)$ are ruled out by counting $|S| = |\{t + t^{-1} + 2 : t \in \mu_{q+1}\setminus\{-1\}\}| \ge \frac{q}{2} > \frac{q-1}{3} \ge \frac{q-1}{r}$.
4. **Lemma 4 (Closed-form $\bmod p^2$ identity & LTE lift, $m \ge 2$):** Setting $s := p^{m-1}$ and $t := X^{q-1}$ in $R_{p^2}$ yields the exact identity
   $$X^{q^2 - 1} = t^{q+1} = 1 + p \sum_{k=1}^{p-1} \frac{1}{p}\binom{p}{k} t^{ks} \pmod{p^2, f(X)}.$$
   Since $G(T) = \sum_{k=1}^{p-1} \frac{1}{p}\binom{p}{k} T^{ks} \in \mathbb{F}_p[T]$ is nonzero of degree $q - s < q$, it cannot vanish on all $q$ values of $\mu_{q+1} \setminus \{-1\}$, so $g := G(t) \not\equiv 0$ in $R_p$; for $p = 2, m \ge 3$, $g + g^2 = t^s(1 + t^s)$ is nonvanishing at $t = \zeta$. Lifting-the-exponent in $R_q$ gives $X^{p^{m-1}(q^2 - 1)} \equiv 1$ and $X^{p^{m-2}(q^2 - 1)} \not\equiv 1$ in $R_q$, proving $\mathrm{ord}_{R_q^\times}(X) = p^{m-1}(q^2 - 1)$.

## Scope / What Is NOT Claimed

- **Not claimed:** Composite non-prime-power dimensions $d$ (which Wilmott does not include in this conjecture; note the remark in `0811.1879` p. 9 applies specifically to $d = p^m$).
- **Not claimed:** Circuit-minimization optimality for generalized SWAP gates beyond the exact corollary already stated in `0811.1879` p. 9 (that $\gcd(p^m, p^{m-1}(p^{2m}-1)) = p^{m-1} \ne 1$ for $m > 1$, so the network yields $p^{m-1}$ cyclic $p$-swaps rather than a single $p^m$-cycle).

## Novelty (Gate 1)

- `targets/` / `RESULTS.md` / `watch/PRIOR_UNSYNCED_SLUGS.txt`: **0 hits** for `0811.1879` / `Wilmott`.
- Web search (`google_search`): only `arXiv:0811.1879v1` itself surfaced — 0 follow-up proofs found. Full citation check flagged for Gate 2.
