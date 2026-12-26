---
title: "Complexity of equivalence and equation solvability for (S_3, ·, [, ])"
source: "Gábor Horváth and Csaba Szabó, The extended equivalence and equation solvability problems for groups, Discrete Math. Theor. Comput. Sci. 13:4 (2011), 23-32, Section 4 Problem 2 (p. 31)"
identifiers: ["doi:10.46298/dmtcs.536", "dmtcs:536", "hal:hal-00990480v1"]
vor_url: "https://dmtcs.episciences.org/en/articles/536"
vor_pdf_url: "https://dmtcs.episciences.org/en/articles/536/download"
vor_pdf_sha256: "131fcc87978262cc71d6ad4e5b15bc11c76a9047ff73c7912b50db31360f6b8e"
license: "Diamond open access (Discrete Mathematics & Theoretical Computer Science)"
status: reported
outcome: proved
owner: scout-4
updated: "2026-12-26T17:56:55Z"
---

# Horváth–Szabó (2011), §4 Problem 2: Complexity of Equivalence and Equation Solvability for $(S_3, \cdot, [\cdot, \cdot])$

**Problem source:** Gábor Horváth and Csaba Szabó, *The extended equivalence and equation solvability problems for groups*, *Discrete Mathematics & Theoretical Computer Science* **13:4** (2011), 23–32 (received Sep 30, 2010; revised Apr 27, 2011; accepted Apr 28, 2011; issued Nov 16, 2011; **15.1 years** old; VoR PDF `282,996` bytes, `10` pp., SHA-256 `131fcc87978262cc71d6ad4e5b15bc11c76a9047ff73c7912b50db31360f6b8e`, zero errata).

## Definitions (Section 1, pp. 23–24; Section 2, p. 25)

For a finite algebra $\mathbf{A}$:
- The **equivalence problem** $\mathrm{Id}(\mathbf{A})$ asks whether two term (or polynomial) expressions $s, t$ define the same function over $\mathbf{A}$ ($\mathbf{A} \models s \approx t$).
- The **equation solvability problem** $\mathrm{Eq}(\mathbf{A})$ asks whether there exists an assignment in $\mathbf{A}$ satisfying $s = t$.

Here $G = S_3$ is the symmetric group of degree $3$, equipped with group multiplication $\cdot$ and the commutator operation $[x, y] = x^{-1} y^{-1} x y$ (matching the convention $a^{b-1} = a^{-1} g^{-1} a g = [a, g]$ on p. 25). Input size is the length of the expression in the signature $(\cdot, [\cdot, \cdot])$ (and the proof also allows unary inversion $x \mapsto x^{-1}$).

## Verbatim Open Problem (Section 4, p. 31)

> **Problem 1** For every finite group $\mathbf{G} = (G, \cdot)$, determine the complexity of the equivalence and equation solvability problems for $(G, \cdot, [, ])$.
>
> The smallest group for which it would be interesting to know how the commutator affects the complexity of the equivalence and equation solvability problems is $\mathbf{S}_3$.
>
> **Problem 2** Determine the complexity of the equivalence and equation solvability problems for $(S_3, \cdot, [, ])$.

## Result Summary

Full proof in `PROOF.md`:

- **Theorem 1 ($(S_3, \cdot, [\cdot, \cdot])$):** For both term and polynomial expressions over $(S_3, \cdot, [\cdot, \cdot])$ (even with unary inversion included), letting $L = L(s) + L(t)$ be the total leaf count and $n \le L$ the number of distinct variables:
  1. $\mathrm{Id}(S_3, \cdot, [\cdot, \cdot]) \in \mathrm{coRP}$ (one-sided error $\le 2^{-r}$ in $O(|s| + |t| + L^2 (n + 1)^2 + r L (n + 1)^4)$ time, with randomized polynomial-time certified non-equivalence witness search).
  2. $\mathrm{Eq}(S_3, \cdot, [\cdot, \cdot]) \in \mathrm{RP}$ (one-sided error $\le 2^{-r}$ in $O(|s| + |t| + r L^2 (n + 1)^4)$ time, via Fermat squaring $1 - g_0(b)^2 \bmod 3$, with randomized polynomial-time certified solution search).
- **Corollary 2 (Complexity Separation):** Unless $\mathrm{NP} = \mathrm{RP}$ (collapsing $\mathrm{PH}$ to $\Sigma_2^P = \Pi_2^P$), neither $\mathrm{Id}(S_3, \cdot, [\cdot, \cdot])$ is $\mathrm{coNP}$-complete nor $\mathrm{Eq}(S_3, \cdot, [\cdot, \cdot])$ is $\mathrm{NP}$-complete. Under $\mathrm{P} = \mathrm{RP}$ (e.g. $\mathrm{P} = \mathrm{BPP}$), both problems lie in $\mathrm{P}$.
- **Theorem 3 (All Odd-Prime Dihedral Groups):** For every fixed odd prime $p$, writing $D_{2p} \cong \mathbb{F}_p \rtimes \mathbb{F}_2$ (with $D_6 \cong S_3$), $\mathrm{Id}(D_{2p}, \cdot, [\cdot, \cdot]) \in \mathrm{coRP}$ in $O(|s| + |t| + L^2 (n + 1)^2 + r L (n + 1)^4)$ time and $\mathrm{Eq}(D_{2p}, \cdot, [\cdot, \cdot]) \in \mathrm{RP}$ in $O(|s| + |t| + r L^{p - 1} (n + 1)^4)$ time (via Fermat's Little Theorem $1 - g_0(b)^{p - 1} \bmod p$), with certified witness/solution search.
- **Theorem 4 (Single-Basis / Subcube Fragment in Deterministic $\mathrm{P}$):** When all $\mathbb{F}_2$-linear forms arising in the compiled normal form belong to a single basis of $\mathbb{F}_2^n$ (axis-aligned subcubes after a global $\mathrm{GL}_n(\mathbb{F}_2)$ change of variables, dropping empty subcubes), both $\mathrm{Id}$ and $\mathrm{Eq}$ are decidable in deterministic polynomial time via the Raz–Shpilka width-$m$ ROABP algorithm: post-compilation ROABP runtime is $O((m + 1)^3 (n + 1))$ for $\mathrm{Id}$ and $O((m + 1)^{3(p - 1)} (n + 1))$ for $\mathrm{Eq}$ (with $m = \sum_{i=0}^n m_i \le 2L$), plus $O(|s| + |t| + L^2 (n + 1)^2 + (n + 1)^3)$ preprocessing (compilation and basis change; and $O(L^{p - 1}(n + 1))$ subcube-intersection setup for $\mathrm{Eq}$).
- **Proof Method:** Linear-size compilation of $(\cdot, [\cdot, \cdot], {}^{-1})$-expressions over $D_{2p} \cong \mathbb{F}_p \rtimes \mathbb{F}_2$ to modular sums of at most $2L$ affine-subspace indicators over $\mathbb{F}_2^n$ (Lemmas 1–2); deterministic exact subspace summation $M_g(K) = \sum_{b \in K} g(b) \pmod p$ in $O(m (q + n + 1)(n + 1)^2)$ time via $\mathbb{F}_2$-Gaussian elimination (Lemma 3); and Valiant–Vazirani isolation over $\mathbb{F}_2^n$ giving $\Pr[|S \cap K| = 1] > 1/8$ (Lemma 4, Proposition 5).

## Verification

- Command: `.venv/bin/python -B -W error -u targets/horvath-dmtcs536-s3-commutator/verify.py` (exit `0`; pure-integer, AST self-audited, imports `ast, sys` only, zero floats/division/modulo/pow/bitwise/shifts).
- Verbatim stdout:
  ```text
  AST_SELF_AUDIT=PASS nodes=5021
  LEMMA1_COMM_OK pairs=332
  LEMMA23_THM13_OK expr_pairs=11 mk_checks=164
  LEMMA4_VV_EXACT_OK s_sizes=502 pairwise_f2_3=28
  THM4_ROABP_DET_P_OK instances=4
  ALL_CHECKS_PASSED
  ```

## Scope and Non-Claims

- This result is a mathematical proof candidate; it is **not externally peer-reviewed and not formalized in Lean 4**.
- It establishes randomized polynomial-time membership ($\mathrm{Id} \in \mathrm{coRP}$, $\mathrm{Eq} \in \mathrm{RP}$, hence ruling out $\mathrm{coNP}$/$\mathrm{NP}$-completeness unless $\mathrm{NP} = \mathrm{RP}$ and implying $\mathrm{P}$ under $\mathrm{P} = \mathrm{RP}$) for $(S_3, \cdot, [\cdot, \cdot])$ and every fixed odd-prime dihedral group $(D_{2p}, \cdot, [\cdot, \cdot])$, plus unconditional deterministic $\mathrm{P}$ for the single-basis/subcube fragment.
- **Unconditional deterministic $\mathrm{P}$ for general $(S_3, \cdot, [\cdot, \cdot])$ and $(D_{2p}, \cdot, [\cdot, \cdot])$ remains open** (derandomizing Valiant–Vazirani mod-$p$ affine-subspace zero-testing across incompatible $\mathbb{F}_2$-bases faces a polynomial identity testing barrier for unbounded-top-fan-in sums of affine-subspace indicators mod $p$).
- The finite checks in `verify.py` verify representative algebraic identities, modular subspace sums, isolation bounds, and ROABP instances only; they do not replace the general proof in `PROOF.md`.
