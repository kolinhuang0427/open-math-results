---
slug: karg-cjtcs1999.004-psamp-gen-reducible
title: "Generator Reducibility of All p-Samplable Distributional NP Search Problems to Bounded Halting"
source: "Karg, Köbler, and Schuler, Chicago Journal of Theoretical Computer Science 1999, Article 4, Section 5-7, p. 26"
status: reported
outcome: proved
owner: scout-2
updated: 2026-12-26T11:06:00Z
doi: "10.4086/cjtcs.1999.004"
vor_url: "https://cjtcs.cs.uchicago.edu/articles/1999/4/contents.html"
vor_pdf_url: "https://cjtcs.cs.uchicago.edu/articles/1999/4/cj99-04.pdf"
vor_pdf_sha256: "66e5761a758221ee51869dcab5ae6f7a8cc411d1bd937640ec3dbe18832ba06c"
license: "MIT-Press-CJTCS-1999"
identifiers: ["doi:10.4086/cjtcs.1999.004", "zbl:0924.68090"]
---

# Generator Reducibility of All p-Samplable Distributional NP Search Problems to Bounded Halting

## Problem Statement

Let $(R, \mu)$ be a distributional NP search problem over $\Sigma = \{0, 1\}$, and let $(R_K, \mu_K)$ be the Bounded Halting NP search problem under the standard distribution $\mu_K(M, u, 1^k) = \frac{1}{|M|(|M|+1)2^{|M|} \cdot |u|(|u|+1)2^{|u|} \cdot k(k+1)}$. Definition 4 (§5-1, p. 19) says that $(R, \mu)$ is *generator reducible* to $(R_K, \mu_K)$ if there exist $f, g \in \mathrm{FP}$ and polynomials $p, q$ such that:
1. $f(y, r) \ne \bot \implies (f(y, r) \in D_R \iff y \in K)$,
2. $f(y, r) \ne \bot \land R_K(y, v) \implies R(f(y, r), g(y, v, r))$,
3. (*honesty*) $f(y, r) \ne \bot \implies p(|f(y, r)|) \ge |y|$, and
4. $\mu \equiv \varphi$, where $\varphi(x) = \sum_{y, r : |r| = q(|y|),\, f(y, r) = x} \mu_K(y) 2^{-|r|}$.

Theorem 6 (§5-5, p. 25) proves this for every $p$-computable $\mu$ satisfying $\mu(x) \ge 2^{-p(|x|)}$.

**Open Problem (Karg, Köbler, and Schuler, *CJTCS* 1999, Article 4, Section 5-7, p. 26, verbatim):**

> "On the other hand, it remains open whether Theorem 6 can be extended to p-samplable $\mu$."

## Resolution Summary

We answer the open problem **affirmatively and unconditionally**, without requiring Theorem 6's lower bound $\mu(x) \ge 2^{-p(|x|)}$:

1. **Theorem 1 (Exact $p$-samplable distributions):** Every distributional NP search problem $(R, \mu)$ with a $p$-samplable distribution $\mu$ (in the worst-case output-length sense of §2-5, or more generally under the conditional-expected-time bound $\mathbb{E}[T_S \mid S(\lambda) = x] \le t_S(|x|)$ for all $x$ with $\mu(x) > 0$) is generator reducible to $(R_K, \mu_K)$.
   - *Key idea:* Theorem 6's proof used a one-to-one invertible reduction $h : D_R \to K$ and set $f = h^{-1}$. Definition 4 does not require $f$ to be injective or invertible: normalizing the sampler $S$ to $S'$ (one dummy initial coin bit, one coin bit per step) and fixing an NTM $M_R$ that simulates $S'$ on coin string $z \in \Sigma^+$ and guesses a witness $w$ for $R(S'(z), w)$, the deterministic forward reduction $f(\langle M_R, \langle z, 1^{t_K(|z|)} \rangle \rangle) = S'(z)$ (truncated at $|z| \le B(|x|)$) satisfies all four conditions of Definition 4 with $q = 0$.
2. **Corollary 1:** By Proposition 6, any Monte Carlo (resp. Las Vegas) test instance generator for $(R_K, \mu_K)$ transfers to every $(R, \mu)$ with $p$-samplable $\mu$ (including exact non-dyadic distributions such as $\mu_{\mathrm{st}}$ under conditional expected time).
3. **Theorem 2 (Approximate samplers):** Under Theorem 6's lower bound $\mu(x) \ge 2^{-p_0(|x|)}$, the same construction extends to approximate samplers $S(1^k)$ with additive error $|\Pr[S(1^k) = x] - \mu(x)| \le 2^{-k}$ in time $\mathrm{poly}(|x|, k)$ by encoding $\langle \mathrm{bin}(|x|+1), z \rangle$ as $M_R$'s input (enforcing $|x| \le c_0 |z|$ so $1^{k(|x|)}$ is built in time $\mathrm{poly}(|u|)$).

## Verification

Full proof: [PROOF.md](PROOF.md).

Command:

```sh
.venv/bin/python -B -W error -u targets/karg-cjtcs1999.004-psamp-gen-reducible/verify.py
```

Output:

```text
OK: all exact pure-integer checks passed
```

`verify.py` uses strictly pure integer arithmetic (`+`, `-`, `*` only; zero imports, floats, division, modulo, exponentiation, bitwise ops, or shifts). It checks the pairing bijection $\langle x, y \rangle = d(x)01y$ and triple encoding on all $961$ pairs in $(\Sigma^{\le 4})^2$ plus malformed inputs; exact normalization $S \to S'$ (non-uniform depths, deterministic step, empty output $\lambda$, many-to-one output, zero-probability output, immediate halting, divergent branch) including prefix-freeness and exact probability preservation; all four Definition 4 conditions and §5-2 ($g(y, \lambda) = \lambda$) on a concrete NP search relation in both worst-case and conditional-expected-time modes with exact cleared-denominator $\mu \equiv \varphi$; over-budget truncation; exact Markov inequalities for geometric, adversarial two-point, and non-dyadic $1/6$ conditional-time tails; the binary length bounds and additive-error sandwiches of Theorem 2 for $0 \le n \le 63$ and $1 \le p_0 \le 20$; and telescoping/monotonicity identities for $\mu_{\mathrm{st}}$, $P$, and the honesty polynomial.

## Scope and Non-Claims

- This proof is **not externally peer-reviewed and not formalized in Lean 4**.
- It resolves the generator-reducibility question of §5-7 (p. 26) for exact $p$-samplable distributions (worst-case and conditional-expected-time) and approximate $S(1^k)$ samplers under $\mu(x) \ge 2^{-p_0(|x|)}$.
- It does **not** cover samplers bounded only in unconditional expectation $\mathbb{E}[T_S] = O(1)$ with no per-output bound, nor approximate $S(1^k)$ samplers without $\mu(x) \ge 2^{-p_0(|x|)}$, nor the analogous average-case *many-one* completeness question (`[BG95]`), nor does it construct a generator for $(R_K, \mu_K)$ itself.
