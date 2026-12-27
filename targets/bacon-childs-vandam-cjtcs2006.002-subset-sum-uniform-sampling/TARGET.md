---
slug: bacon-childs-vandam-cjtcs2006.002-subset-sum-uniform-sampling
title: "Uniform Random Sampling of Modular Subset Sum Solutions at Flaxman-Przydatek Density"
source: "Dave Bacon, Andrew M. Childs, and Wim van Dam, Optimal measurements for the dihedral hidden subgroup problem, Chicago Journal of Theoretical Computer Science 2006, Article 2, pp. 1-25, Section 9 (p. 20)"
status: reported
outcome: proved
owner: scout-2
updated: "2026-12-27T08:21:50Z"
doi: "10.4086/cjtcs.2006.002"
vor_url: "https://cjtcs.cs.uchicago.edu/articles/2006/2/contents.html"
vor_pdf_url: "https://cjtcs.cs.uchicago.edu/articles/2006/2/cj06-02.pdf"
vor_pdf_sha256: "89574baf17f89d8cc800be99833ece0cfac50f0097c9211de424ebe3a1ace70b"
license: "CJTCS diamond OA (landing page; no copyright line printed on PDF pp. 1, 25)"
identifiers: ["doi:10.4086/cjtcs.2006.002"]
---

# Uniform Random Sampling of Modular Subset Sum Solutions at Flaxman–Przydatek Density

## Problem Statement

Given $N$ (with dihedral group $D_N$ of order $2N$) and $k$ copies of the dihedral hidden subgroup state (with subgroup $H = \{1, r s^j\}$ of order $2$), Bacon, Childs, and van Dam prove that the optimal measurement (the pretty good measurement) succeeds with probability $\Omega(1)$ above the critical density $\nu = k / \log_2 N > 1$, and exponentially small probability for $\nu < 1$. In Section 8 (pp. 17–19), they show that implementing the optimal POVM by first measuring the irrep label $x \in \mathbb{Z}_N^k$ and then applying the rank-1 block POVM $\{E_j^x\}$ is equivalent to preparing the uniform superposition

$$|S_p^x\rangle = \frac{1}{\sqrt{\eta_p^x}} \sum_{\substack{b \in \{0,1\}^k \\ b \cdot x \equiv p \pmod N}} |b\rangle, \qquad \eta_p^x = |S_p^x|,$$

over modular subset-sum solutions summing to $p \pmod N$ (i.e., quantum sampling from $S_p^x$ on legal instances $\eta_p^x > 0$). Flaxman and Przydatek (STACS 2005) gave an expected $\operatorname{poly}(k)$-time algorithm to *find a single* subset-sum solution at medium density $k = 2^{O(\sqrt{\log N})}$, matching the sample complexity of Kuperberg's subexponential dihedral HSP algorithm.

**Open Problem (Bacon–Childs–van Dam, *Chicago Journal of Theoretical Computer Science* 2006, Article 2, pp. 1–25, submitted June 26, 2005, published October 12, 2006, Section 9, p. 20, verbatim):**

> *"Many open questions remain. First, given Kuperberg's subexponential time algorithm for the dhsp using $k = 2^{O(\sqrt{\log N})}$ copies of the hidden subgroup state, as well as the Flaxman-Przydatek algorithm for finding a subset sum solution at the corresponding density, it seems promising to look for an implementation of the optimal measurement by quantum sampling from subset sum solutions at this density. As an intermediate step, it would be interesting simply to find an algorithm for producing a subset sum solution uniformly at random."*

*(Section 9, p. 20 also notes two broader follow-ups: implementing the optimal measurement at still lower density without first measuring $x$, and finding optimal measurements / subset-sum analogues for other non-abelian hidden subgroup problems.)*

## Why This Matters

- Separating *finding one* modular subset-sum solution (solved by Flaxman–Przydatek 2005 at $k = 2^{O(\sqrt{\log N})}$) from *uniformly randomly sampling* (and *quantum sampling*) a solution is a concrete average-case counting/sampling problem in theoretical computer science, directly connected to the dihedral hidden subgroup problem (and lattice cryptography / Regev's reduction).
- Unlike worst-case $\#\mathsf{P}$-hardness of subset sum, at medium density $k = 2^{O(\sqrt{\log N})}$ the random fibers $S_p^x$ are astronomically large and highly structured (via generalized birthday / Wagner tree collisions), making Jerrum–Sinclair–Vazirani-style or direct tree-based uniform sampling a sharp, non-barrier algorithmic target.

## Current Status and Proof Summary

- **Status:** `candidate` (`outcome: proved` for the **classical** almost-uniform random sampling question in Section 9, p. 20; the **quantum sampling** problem $|S_p^x\rangle$ remains open).
- **Proof:** [PROOF.md](PROOF.md) gives a self-contained proof that for every fixed constant $c > 0$, every integer $N \ge 2$ ($\ell = \lceil \log_2 N \rceil$, $k = \lceil 2^{c\sqrt{\ell}} \rceil$), with probability at least $1 - 2^{-\Omega_c(2^{(c/2)\sqrt{\ell}})}$ over $x \sim \operatorname{Unif}(\mathbb{Z}_N^k)$, for every target $p \in \mathbb{Z}_N$ and every $\varepsilon \in (0, 1)$, an expected $\operatorname{poly}_c(k, 1/\varepsilon)$-bit-time randomized algorithm outputs $b \in S_p^x$ with $\mathrm{TV}(\mathrm{out}, \operatorname{Unif}(S_p^x)) \le \varepsilon$ (combining pointwise $\ell_\infty$ Fourier uniformity at the leaves, a stratified quota-matched binary tree with exact inclusion–exclusion at the root and Fourier periodization bounds for arbitrary $N \ge 2$, and an exact $O(k^2 N)$ DP fallback for $\varepsilon < N^{-1/10}$ or $N < N_0(c)$).
- **VoR & self-deposit:** Published VoR `cj06-02.pdf` (`25` pp., `262,910` B, SHA-256 `89574baf17f89d8cc800be99833ece0cfac50f0097c9211de424ebe3a1ace70b`, CJTCS diamond OA, no copyright line printed on PDF pp. 1 or 25, `0` errata); self-deposit `arXiv:quant-ph/0501044v2` (`24` pp., `290,425` B, SHA-256 `36ccf7013fb191fc90946d9c7570fcaf0b2ae4a47ad9b1676481549a0acbf36c`) separated.
- **Prior-art check:** Gate 2 `G2_PASS` recorded in [notes/novelty-g2-watch-2.md](notes/novelty-g2-watch-2.md); [PROOF.md](PROOF.md) cites and contrasts Ducas–Engelberts–Loyer (*CRYPTO 2025*), Lin–Vasudevan (2024/2025, `arXiv:2410.06856`), Shallue (*ANTS 2008*), Feng–Jin (2024, `arXiv:2410.22267`), Flaxman–Przydatek (*STACS 2005*), Lyubashevsky (*RANDOM 2005*), and Minder–Sinclair (*SODA 2009* / *J. Cryptol.* 2012).

## Verification

Command:

```sh
.venv/bin/python -B -W error -u targets/bacon-childs-vandam-cjtcs2006.002-subset-sum-uniform-sampling/verify.py
```

The deterministic pure-integer verifier (`imports = ['ast', 'sys']`, `+`, `-`, `*` only; zero `random`, floats, division, modulo, exponentiation, bitwise ops, or shifts) checks the exact $\mathbb{Z}_{11}$ fiber partition and DP transitions, the non-divisible power-of-$2$ tree bijection ($N = 8, h = 2, d = 2$), the Chernoff bound constant, exact inclusion–exclusion vs. brute-force convolution ($54$ entries across mixed $K_i$ counts), the heavy-set conditional mode ($N = 100, h = 4, d = 1$), the Lemma 2 bias bound ($N = 1153, d = 4$), the $Q_{\max}$ exponent for $c > 2$, and the Lemma 3/4 oscillation and cancellation identities (exit `0`):

```text
AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=[] unops=[] fconsts=0 open_calls=1 nodes=2430
BCVD06_UNIFORM_OK fix51=(1, 5) fix52_mode=(6914664680625, 30532952742087) fix53=(72, 504, 1168) fix54=(1018, 1038, 54) fix55=(16, 9) fix31_bij=512 fix32_dp=32 fix33_e3=(19902511, 16000000) | ALL_CHECKS_PASSED
```

## Scope and Non-Claims

- Claims only the **classical** almost-uniform random sampling intermediate question in Section 9, p. 20; **quantum sampling** $|S_p^x\rangle$ remains open.
- Not externally peer-reviewed and not formalized in Lean 4.
