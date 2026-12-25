---
slug: borchert-cjtcs2013.002-skew-gem-additive
status: reported
owner: scout-1
updated: 2026-12-25T09:02:57Z
venue: Chicago Journal of Theoretical Computer Science 2013, Article 2, pp. 1–22 (pure OA, CC-BY)
doi: 10.4086/cjtcs.2013.002
authors: Bernd Borchert, Pierre McKenzie, Klaus Reinhardt
title: Few Product Gates but Many Zeroes
author_slice: a-f
verdict: disproved
---

# Target: Lower bound $c_+ \ge \ell_d / 2$ for skew $d$-gems over $\mathbb{R}$

## Source Paper
- **Authors:** Bernd Borchert, Pierre McKenzie, Klaus Reinhardt
- **Title:** *Few Product Gates but Many Zeroes*
- **Venue:** *Chicago Journal of Theoretical Computer Science* (CJTCS) 2013, Article 2, pages 1–22
- **Dates:** Received June 6, 2010; revised January 20, 2013, and March 9, 2013; published March 10, 2013
- **DOI:** `10.4086/cjtcs.2013.002`
- **URL:** `http://cjtcs.cs.uchicago.edu/`
- **License:** Creative Commons Attribution License (CC-BY), © 2013 Bernd Borchert, Pierre McKenzie and Klaus Reinhardt

## Verbatim Problem Statement
From Section 4 (*The case of real numbers*), page 13 (immediately after Proposition 4.6):

> "The construction in the proof of Proposition 4.6 produces at most $\ell_d$ additions (exactly $\ell_d$ when $d = 2^n$). In cases like $d = 3,7,9,27,81$, it produces $\ell_d/2$ additions. We conjecture that $c_+ \ge \ell_d/2$ for a skew $d$-gem $c$ over $\mathbb{R}$."

Relevant definitions (verbatim):
- Section 1, p. 3: *"Definition 1.1. A $\{+,-,\times\}$-circuit $c$ with inputs from $\{x\} \cup \mathbb{Z}$ is a $d$-gem if $c$ has at most $\ell_d$ $\times$-gates and if the polynomial $f_c(x) \in \mathbb{Z}[x]$ computed by $c$ has degree $d$ and has precisely $d$ distinct integer roots."* and *"where a circuit is skew if each of its $\{+,-\}$-gates merely adds an integer to a polynomial"*.
- Section 2, p. 5: *"By an (arithmetic) $\{+,-,\times\}$-circuit $c$ we mean a rooted directed acyclic graph with in-degree-2 nodes called product gates labeled with $\times$, in-degree-2 nodes called additive gates labeled with $+$ or $-$ and in-degree-0 nodes called input gates labeled with an integer or the variable $x$. We write $c_\times$ and $c_+$ for the numbers of product and additive gates in $c$ respectively."* and *"An addition chain for a natural number $d$ is an increasing sequence $d_0 = 1, d_1, \dots, d_k = d$ of natural numbers such that each $d_i$ for $i > 0$ is the sum of two earlier numbers in the sequence. The polynomial $x^d$ is computable by an optimal $\{\times\}$-circuit having $\ell_d$ product gates, where $\ell_d$ is the minimum $k$ for which there is an addition chain such that $d_k = d$"*.
- Section 4, p. 10: *"Exclusively in this section, we extend Definition 1.1 to the case of real numbers, that is, to $\{+,-,\times\}$-circuits having inputs from $\{x\} \cup \mathbb{R}$ and computing polynomials that factor completely over $\mathbb{R}$."* (Note: "factor completely over $\mathbb{R}$" means splitting into $d$ distinct real linear factors, matching Definition 1.1 and the paragraph on p. 10: *"a nonzero polynomial $p(x) \in \mathbb{R}[x]$ splits over $A$ if $\deg(p) = 0$ or if $p$ has $\deg(p)$ distinct roots in $A$"*.)

## Result Summary
**DISPROVED.** There exists an explicit skew $191$-gem $c$ over $\mathbb{R}$ (in fact, using only positive integer constants with subtraction gates, or equivalently rational constants $\{3, 1/256\}$) with:
- $d = 191$,
- $\ell_{191} = 11$ (verified both exhaustively by `verify.py` and matching OEIS A003064 / A003313),
- $c_\times = 11 = \ell_{191}$,
- $c_+ = 5 < 11/2 = 5.5 = \ell_{191}/2$,
- $f_c(x)$ of degree $191$ with exactly $191$ distinct real roots (proved via exact rational sign-change brackets and algebraic pairwise coprimality, zero floating point).

See [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md) and [verify.py](verify.py).
