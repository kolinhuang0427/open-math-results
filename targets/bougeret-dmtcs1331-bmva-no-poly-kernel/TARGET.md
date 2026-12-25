---
status: reported
owner: audit-4
updated: "2026-12-25T22:44:30Z"
outcome: disproved
source: "Marin Bougeret, Guillerme Duvillié, Rodolphe Giroudeau, and Rémi Watrigant, Multidimensional Binary Vector Assignment problem: standard, structural and above guarantee parameterizations, Discrete Mathematics and Theoretical Computer Science (DMTCS) 19:4 (2017), #3, pp. 1–16"
received: "2015-11-12"
revised: "2016-12-05"
accepted: "2017-10-03"
published: "2017-12-20"
conference_version: "Fundamentals of Computation Theory (FCT 2015), LNCS 9210, pp. 189–201 (doi:10.1007/978-3-319-22177-9_15)"
doi: "10.23638/DMTCS-19-4-3"
vor_url: "https://dmtcs.episciences.org/1331"
vor_pdf_url: "https://dmtcs.episciences.org/1331/pdf"
license: "CC BY 4.0"
issn: "1365-8050"
identifiers:
  - "doi:10.23638/DMTCS-19-4-3"
  - "arXiv:1506.03282v4"
---

# Open Problem: Polynomial Kernel for BMVA Parameterized by k Only

## Source Statement

From Marin Bougeret, Guillerme Duvillié, Rodolphe Giroudeau, and Rémi Watrigant, *"Multidimensional Binary Vector Assignment problem: standard, structural and above guarantee parameterizations"*, *Discrete Mathematics and Theoretical Computer Science* **19:4** (2017), `#3`, pp. 1–16 (`doi:10.23638/DMTCS-19-4-3`, `arXiv:1506.03282v4`, `CC BY 4.0`).

### Problem Definition (Section 1.1, pp. 1–2, verbatim)

An input of **Multidimensional Binary Vector Assignment (BMVA)** consists of $m$ sets $V^1, V^2, \dots, V^m$, each containing $n$ $p$-dimensional binary vectors $V^i = \{v^i_1, \dots, v^i_n\}$ with $v^i_j[r] \in \{0, 1\}$ for all $i \in [m]$, $j \in [n]$, $r \in [p]$, together with an integer $k$. A **stack** $s = (v^s_1, v^s_2, \dots, v^s_m)$ is an $m$-tuple with $v^s_i \in V^i$ for all $i \in [m]$; its associated vector is the componentwise bitwise AND
$$v_s = \bigwedge_{i \in [m]} v^s_i,$$
and its cost is the number of zeros $c(v_s) = p - \sum_{r \in [p]} v_s[r]$. A feasible solution is a set $S = \{s_1, \dots, s_n\}$ of $n$ **disjoint** stacks (every $v^i_j$ belongs to exactly one stack), with total cost $c(S) = \sum_{j \in [n]} c(v_{s_j})$.

> **Problem 1 (Multidimensional Binary Vector Assignment, BMVA, p. 2):**
> - **Input:** $m$ sets of $n$ binary $p$-dimensional vectors, an integer $k$.
> - **Question:** Is there a set $S$ of $n$ disjoint stacks such that $c(S) \le k$?

### Open Question (Section 5, p. 15, and Section 2, p. 5, verbatim)

In Section 2 (Theorem 1, p. 5), the authors show that after polynomial-time preprocessing reducing $n \le k$ and $p \le k$ (Lemmas 1–2), BMVA admits a kernel of $O(k^2 m)$ bits, and prove (Theorem 3, p. 6) that even for $m = 3$, BMVA parameterized by $p$ admits no polynomial kernel unless $\mathrm{NP} \subseteq \mathrm{coNP}/\mathrm{poly}$. They explicitly leave open:

- **Section 2 (p. 5):**
  > "(notice however that the existence of a polynomial kernel in $k$ only is still open when $m$ is not fixed)."
- **Section 5 (Conclusion, p. 15):**
  > "Another interesting question concerns the improvement of the $O(k^2 m)$ kernel of Theorem 1 by getting rid of the parameter $m$: does BMVA admit a polynomial kernel when parameterized by $k$ only?"

## Resolution

**NO (unless $\mathrm{NP} \subseteq \mathrm{coNP}/\mathrm{poly}$).**

We prove that **BMVA** parameterized by the standard parameter $k$ alone admits no polynomial compression — and in particular no polynomial kernel — unless $\mathrm{NP} \subseteq \mathrm{coNP}/\mathrm{poly}$ (which implies collapse of the polynomial hierarchy to its third level).

More concretely:
1. We give a direct polynomial-time reduction from **CNF-SAT** on $N \ge 2$ variables and $m \ge 0$ clauses to **BMVA** with $M = m + 2$ sets, $n = 2N$ vectors per set, dimension $p = 2N + 1$, and exact budget $k = 4N^2 - N$.
2. Composing this reduction with the standard selector-variable OR-encoding of $t$ equivalent **3-SAT** instances yields a direct **OR-cross-composition** from **3-SAT** into **BMVA** parameterized by $k$ with output parameter $k = O((N_0 + \log t)^2)$, invoking the cross-composition framework of Bodlaender, Jansen, and Kratsch (2014) (already cited in Bougeret et al., 2017).
3. The reduction simultaneously works under **both** the multiset convention used in Bougeret et al. (2017) (where identical vectors may appear in the same $V^i$, as in Figure 1 and Theorem 8) **and** the strict-set convention where all $n$ vectors in every $V^i$ are pairwise distinct binary strings in $\{0, 1\}^p$. Moreover, every generated instance satisfies $n \le k$, $p \le k$, and has at least one `0` in every coordinate, so the kernelization rules of Lemmas 1 and 2 of Bougeret et al. (2017) are already exhausted.

See [PROOF.md](PROOF.md) for the complete proof and [verify.py](verify.py) for independent exact computational verification.

## Scope and Non-Claims

- **Settled here:** Complete conditional negative resolution of the Section 5 (p. 15) / Section 2 (p. 5) open question on whether BMVA admits a polynomial kernel parameterized by $k$ alone (and, equivalently after Lemmas 1–2, by $k + n + p$), under the standard complexity-theoretic hypothesis $\mathrm{NP} \not\subseteq \mathrm{coNP}/\mathrm{poly}$ used in Theorem 3 of Bougeret et al. (2017).
- **Not claimed here:**
  - We do **not** claim an unconditional separation (which would imply $\mathrm{P} \neq \mathrm{NP}$).
  - We do **not** resolve the other Section 5 open question (p. 15) asking whether BMVA admits an $O^*(2^k)$-time FPT algorithm when $n$ is part of the input.
  - We do **not** rule out a polynomial kernel when $m$ is bounded by a fixed constant (Theorem 1 already provides an $O(k^2 m)$ kernel, which is polynomial in $k$ for any fixed $m$).
