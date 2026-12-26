---
title: "Bender–Williamson (1998), p. 9 Conjecture: Not All Theorem 3.2 Nets Are k-Pass Periodic Sorters"
status: reported
outcome: disproved
owner: scout-2
updated: "2026-12-26T01:00:26Z"
source: "Edward A. Bender and S. Gill Williamson, Periodic Sorting Using Minimum Delay, Recursively Constructed Merging Networks, Electron. J. Combin. 5 (1998), #R5, 21 pp."
doi: 10.37236/1343
vor_url: "https://www.combinatorics.org/ojs/index.php/eljc/article/view/v5i1r5"
license: "Diamond OA; E-JC pre-2018 publication release agreement (author-retained copyright, irrevocable royalty-free license to publish/distribute/archive)"
identifiers: [doi:10.37236/1343]
---

# Bender–Williamson (1998), p. 9 Conjecture: Not All Theorem 3.2 Nets Are $k$-Pass Periodic Sorters

## Problem Statement

Let $\sigma = \{1, 2, \dots, n\}$ with $n = 2^k$ ($k \ge 1$), partitioned into $\sigma \vdash \{\alpha, \beta\}$ with $|\alpha| = |\beta| = n/2$. Recall from Edward A. Bender and S. Gill Williamson, *Periodic Sorting Using Minimum Delay, Recursively Constructed Merging Networks*, *The Electronic Journal of Combinatorics* **5** (1998), `#R5`, 21 pp. (`doi:10.37236/1343`, submitted December 6, 1996; revised August 25, 1997; accepted December 9, 1997):

- A comparator $c_{i:j}$ ($1 \le i < j \le n$) replaces $(u_i, u_j)$ by $(\min(u_i, u_j), \max(u_i, u_j))$.
- A network is a $k$-pass periodic sorter if passing any input sequence through $k$ copies of the network always produces sorted (nondecreasing) output.
- A partition $\sigma \vdash \{\alpha, \beta\}$ is *alternating* if $\alpha$ and $\beta$ contain alternating elements of $\sigma$ when listed in order (i.e., $\{\alpha, \beta\} = \{\{1, 3, \dots, n-1\}, \{2, 4, \dots, n\}\}$).
- Corollary 3.1.1 (p. 6) characterizes the $3^{n/2-1}$ minimum-delay ($k$-layer) recursive merging nets for $\sigma \vdash \{\alpha, \beta\}$ via binary trees of labels in $\{1, 2\}$, where label $1$ applies Theorem 3.1(i) (correction subnet $c_{2r:2r+1}$ for $1 \le r < |\tau|/2$, plus an optional comparator between the minimum and maximum lines of $\tau$) and label $2$ applies Theorem 3.1(ii) (correction subnet $c_{2r-1:2r}$ for $1 \le r \le |\tau|/2$).
- **Theorem 3.2 (p. 8):** *"Let $|\alpha| = |\beta|$ be a power of two and consider the recursive merging nets described in Corollary 3.1.1. For the $j$th layer, let $\lambda_j$ be the set of left ends of missing optional comparators and let $\rho_j$ be the missing right ends. Adding comparators of the form $c_{l:r}$ with $l \in \lambda_j$ and $r \in \rho_j$ does not destroy the merging capability of the net. In fact, such comparators have no effect because their inputs are always already in order."*

Immediately after Theorem 4.1 (p. 8, proving that all $3^{n/2-1}$ recursive merging nets of Corollary 3.1.1 are $k$-pass periodic sorters when $\sigma \vdash \{\alpha, \beta\}$ is alternating), Section 4 (p. 9) states:

> By Corollary 3.1.1(c), there are $3^{n/2-1}$ such nets. We conjecture the nets in Theorem 3.2 are $k$-pass periodic sorters whenever $\sigma \vdash \{\alpha, \beta\}$ is alternating. This has been verified up to $|\sigma| = 16$ by computer.

## Verdict

**Disproved (No).** Take $n = 64$ ($k = 6$), the alternating partition $\alpha = \{1, 3, \dots, 63\}$, $\beta = \{2, 4, \dots, 64\}$, and the canonical Canfield–Williamson recursive merging net $\mathrm{CW}_6$ (all internal tree vertices labeled $1$, no optional comparators used). In layer $2$ (the second layer from the input, i.e., $5$th layer up from the output), the $16$ subnets have missing optional comparators $(2s+1, 2s+34)$ for $s = 0, \dots, 15$, so $29 \in \lambda_2$ (from $s = 14$, subnet $\{29, 30, 61, 62\}$) and $36 \in \rho_2$ (from $s = 1$, subnet $\{3, 4, 35, 36\}$).

Adding the **single** Theorem 3.2 comparator $c_{29:36}$ to layer $2$ yields a $6$-layer, $162$-comparator valid Theorem 3.2 merging net $N^*$ that is **not** a $6$-pass periodic sorter: on the $64$-bit binary input
$$w = 0000001000001111110011100000110100010000010011010100100000001000,$$
the output after $6$ passes is $0^{42}101^{20}$, which has an inversion at positions $(43, 44)$ ($y_{43} = 1 > 0 = y_{44}$).

## Counterexample Overview

See [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md) for the complete self-contained specification, direct verification that $N^*$ is a Theorem 3.2 merging net (including a $3$-line direct proof that $c_{29:36}$ never swaps on merged inputs), and the exact pass-by-pass $6$-pass trace, and see [verify.py](verify.py) for the pure-integer verification script.

## Scope and Non-Claims

- This disproves the p. 9 conjecture at $|\sigma| = 64$ ($k = 6$) by adding a single comparator $c_{29:36}$ to the Canfield–Williamson network $\mathrm{CW}_6$ (a valid net in Theorem 3.2, keeping delay $6$ and every layer a disjoint matching).
- It does not contradict Theorem 4.1 (which excludes cross-subnet comparators $c_{l:r}$) or the paper's computer verification up to $|\sigma| = 16$.
- We do not claim minimality of $|\sigma| = 64$ (in particular, we do not exhaustively rule out a counterexample at $|\sigma| = 32$).
