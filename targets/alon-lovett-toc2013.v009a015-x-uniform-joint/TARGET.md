---
slug: alon-lovett-toc2013.v009a015-x-uniform-joint
title: "Joint statistical proximity and support containment for almost (X x X)-uniform group-action distributions"
source: "Noga Alon and Shachar Lovett, Almost k-Wise vs. k-Wise Independent Permutations, and Uniformity for General Group Actions, Theory of Computing, Vol. 9, Article 15, pp. 559-577 (published May 30, 2013; doi:10.4086/toc.2013.v009a015; CC BY 3.0)"
status: reported
outcome: proved
owner: scout-2
updated: 2026-12-26T08:20:32Z
doi: "10.4086/toc.2013.v009a015"
vor_url: "https://theoryofcomputing.org/articles/v009a015/"
vor_pdf_url: "https://theoryofcomputing.org/articles/v009a015/v009a015.pdf"
vor_pdf_sha256: "b189314524623df6b261fa5090d5dcbe9e4cde44dced92b972cdf18b0918ed79"
license: "CC BY 3.0"
identifiers: ["doi:10.4086/toc.2013.v009a015", "precursor:10.1007/978-3-642-32512-0_30"]
---

# Joint Statistical Proximity and Support Containment for Almost $(X \times X)$-Uniform Distributions

## Exact Primary Statement (Verbatim)

From Noga Alon and Shachar Lovett, *Almost $k$-Wise vs. $k$-Wise Independent Permutations, and Uniformity for General Group Actions*, *Theory of Computing* **9**(15), pp. 559–577 (`doi:10.4086/toc.2013.v009a015`, published `2013-05-30`, `19` pp., `279,249` B, SHA-256 `b189314524623df6b261fa5090d5dcbe9e4cde44dced92b972cdf18b0918ed79`, `CC BY 3.0`), Section 6 (*Summary and open problems*, p. 574 / PDF p. 16):

> We showed that almost $X$-uniform (or almost $X \times X$-uniform) distributions are close to $X$-uniform distributions in two ways: they are statistically close to some $X$-uniform distribution $\mu'$, and they support a $X$-uniform distribution $\mu''$. It may be possible that both can be realized by the same $X$-uniform distribution, i. e., that $\mu' = \mu''$. We leave this as an open problem.

(In Section 1.1, p. 564, Theorem 1.4 shows that an $\varepsilon$-almost $X$-uniform distribution $\mu$ on a finite group $G$ acting on a finite set $X$ satisfies $\mathrm{dist}(\mu, \mu') = \sum_{g \in G} |\mu(g) - \mu'(g)| \le 3\varepsilon |X|^4$ for some $X$-uniform $\mu'$; Theorem 1.6 shows that an $\varepsilon$-almost $(X \times X)$-uniform distribution $\mu$ with $\varepsilon < 0.5 |X|^{-7}$ supports some $X$-uniform $\mu''$.)

## Result Summary

**Affirmative resolution (with sharpened threshold and matching distance exponent):** For every finite group $G$ acting on a finite nonempty set $X$, and every probability distribution $\mu$ on $G$ that is almost $(X \times X)$-uniform with error $0 \le \varepsilon < \frac{1}{2}|X|^{-4}$, there exists a single $X$-uniform probability distribution $\mu'$ on $G$ such that:

1. $\operatorname{supp}(\mu') \subseteq \operatorname{supp}(\mu)$ (in fact, $(1 - 2\varepsilon |X|^4)\,\mu'(g) \le \mu(g)$ for every $g \in G$), and
2. $\mathrm{dist}(\mu, \mu') = \sum_{g \in G} |\mu(g) - \mu'(g)| \le 4\varepsilon |X|^4$.

This simultaneously improves Theorem 1.6's threshold from $\frac{1}{2}|X|^{-7}$ to $\frac{1}{2}|X|^{-4}$ and recovers Theorem 1.4's $O(\varepsilon |X|^4)$ distance bound with constant $4$ (for $X = \emptyset$, $\mu' = \mu$ is trivial). For $G = S_n$ acting on $X = [n]_k$, this yields a $k$-wise independent $\mu'$ supported on $\operatorname{supp}(\mu)$ with $\mathrm{dist}(\mu, \mu') \le 4\varepsilon (n)_k^4 \le 4\varepsilon n^{4k}$ whenever $\mu$ is $\varepsilon$-almost $([n]_k \times [n]_k)$-uniform with $\varepsilon < \frac{1}{2}(n)_k^{-4}$ (and $\mathrm{dist}(\mu, \mu') \le 4\varepsilon n^{6k-1}$ when $\mu$ is $\varepsilon$-almost $2k$-wise independent on distinct $2k$-tuples with $2k \le n$ and $\varepsilon < \frac{1}{2}n^{-(6k-1)}$).

### Proof Idea (Completely Self-Contained)

1. **Primal–dual LP:** Maximize $t \in [0, 1]$ such that there exists an $X$-uniform $\mu'$ with $t\mu' \le \mu$ pointwise (which automatically gives $\operatorname{supp}(\mu') \subseteq \operatorname{supp}(\mu)$ and $\mathrm{dist}(\mu, \mu') \le 2(1 - t)$). By strong LP duality, $t^* = \min_{L \in V_X^0} \mathbb{E}_{g \sim \mu}[(1 + L(g))_+]$, where $V_X^0$ is the real space of zero-mean functions spanned by entries of $R_X(\cdot) - R_X(U_G)$.
2. **Sharpened moment bounds:** For any real $L_0 \in V_X^0$ normalized to $\mathbb{E}_G[L_0^2] = 1$, Maschke's theorem, Schur's lemma, Cauchy–Schwarz, and the unitary decomposition of $R_{X \times X} = R_X \otimes \overline{R_X}$ give $\|L_0\|_\infty < |X|^{1.5}$, $|\mathbb{E}_\mu[L_0]| \le \varepsilon |X|^{2.5}$, and $|\mathbb{E}_\mu[L_0^2] - 1| \le \varepsilon |X|^3$.
3. **Two-case lower bound:** Writing $L = \sigma L_0$ ($\sigma > 0$), for $0 < \sigma \le 2|X|^{1.5}$ use $(1 + u)_+ \ge 1 + u$ to obtain $\mathbb{E}_\mu[(1 + \sigma L_0)_+] \ge 1 - 2\varepsilon |X|^4$; for $\sigma > 2|X|^{1.5}$ use $(1 + u)_+ \ge u_+ = (|u| + u)/2$ and $|L_0| \ge L_0^2 / |X|^{1.5}$ to obtain $\mathbb{E}_\mu[(1 + \sigma L_0)_+] > 1 - 2\varepsilon |X|^4 > 0$.

## Scope and Non-Claims

- **What is proved:** Complete affirmative resolution of the joint proximity + support-containment problem ($\mu' = \mu''$) in the almost $(X \times X)$-uniform regime of Theorem 1.6 — with **no** external preprint dependencies (relies solely on finite-group representation theory, Maschke's theorem, Schur's lemma, Cauchy–Schwarz, and finite-dimensional LP duality).
- **Almost $X$-uniform alone:** As already implicit in Theorem 1.6, the almost $(X \times X)$-uniformity hypothesis cannot be weakened to almost $X$-uniformity with $\varepsilon = O(1/|X|)$ (e.g., for $G = \mathbb{F}_2^n$, even $n$, $X = [n] \times \mathbb{F}_2$, the uniform distribution on Hamming weight $\frac{n}{2} + 1$ has $\varepsilon = \frac{1}{n} = \frac{2}{|X|}$ yet supports no $1$-wise independent distribution).
- **Constant $4$ vs. $3$:** We obtain $\mathrm{dist}(\mu, \mu') \le 4\varepsilon |X|^4$ under $\varepsilon < \frac{1}{2}|X|^{-4}$; we do not claim the exact constant $3$ of Theorem 1.4.
- **Second open problem in §6 not claimed:** The explicit construction of small $k$-wise independent permutation families (paragraph 2 of §6) is not part of this target.
- **Review and formalization status:** This proof is **not externally peer-reviewed and not formalized in Lean 4**.

## Verification

Command (exit `0`, zero `__pycache__`, strictly pure `+`/`-`/`*` integers with zero imports, zero floats, zero division/modulo/exponentiation, and zero bitwise/shift operations):

```text
.venv/bin/python -B -W error -u targets/alon-lovett-toc2013.v009a015-x-uniform-joint/verify.py
```

Verbatim stdout:

```text
OK: all exact pure-integer checks passed
```

## Files

- `PROOF.md`: complete self-contained proof of the Main Theorem and permutation Corollary, plus the remark on almost $X$-uniform alone.
- `verify.py`: pure-integer zero-float verifier checking Schur's lemma, exact Frobenius decomposition (2) on $S_3$ and $\mathbb{Z}_3$ (Eisenstein integers), exact primal–dual LP optimality certificates, weak duality across exact integer dual functions, the Step 3 two-case inequality grid, permutation corollary bounds, and the $\mathbb{F}_2^4$ weight-$3$ remark.
