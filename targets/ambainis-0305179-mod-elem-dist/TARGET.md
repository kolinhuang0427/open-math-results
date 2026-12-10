---
source: Andris Ambainis, "Polynomial Degree and Lower Bounds in Quantum Complexity: Collision and Element Distinctness with Small Range", arXiv:quant-ph/0305179v3 [quant-ph] (29 May 2003; v3: 29 Apr 2005) / Theory of Computing 1(3):37–46 (2005), DOI:10.4086/toc.2005.v001a003, main.tex Open Problem 1 (L632–655)
status: reported
owner: "attack-331"
started: 2026-12-10
updated: 2026-12-10T13:08:30Z
identifiers:
  - arXiv:quant-ph/0305179
  - doi:10.4086/toc.2005.v001a003
  - modified-element-distinctness
  - one-to-one-vs-three-collision
  - approximate-polynomial-degree
scout: scout-25
---

# Target: Approximate Degree and Quantum Query Complexity of 1-to-1 vs 3-Collision (Ambainis 2003)

## Exact Problem Statement

From Andris Ambainis, *"Polynomial Degree and Lower Bounds in Quantum Complexity: Collision and Element Distinctness with Small Range"*, `arXiv:quant-ph/0305179v3` (`main.tex`, Open Problem 1, L632–655; published in *Theory of Computing* **1**(3):37–46, 2005, `DOI:10.4086/toc.2005.v001a003`):

> "1. **Modified element distinctness problem.**
> Say we are given $f:[N]\rightarrow [N]$ and we are promised that either $f$ is one-to-one or there are $i, j, k$ such that $f(i)=f(j)=f(k)$. We would like to know which of these two is the case. What is the quantum query complexity of this problem?
>
> The problem is quite similar to element distinctness in which we have to distinguish one-to-one function from one having $f(i)=f(j)$ for some $i, j$ with $i\neq j$. The known $O(N^{2/3})$ quantum algorithm still applies, but the $\Omega(N^{2/3})$ quantum lower bound of \cite{AS} (by a reduction from the collision problem) breaks down. The best lower bound that we can prove is $\Omega(N^{1/2})$ by a reduction from Grover's search. Improving this bound to $\Omega(N^{2/3})$ is an open problem.
>
> This problem is also similar to element distinctness if we look at it in our new $z_1$, $\ldots$, $z_M$ representation. For element distinctness, a polynomial $Q$ must satisfy $Q(1, \ldots, 1)\in[1-\epsilon, 1]$ and $Q(z_1, \ldots, z_N)\in[0, \epsilon]$ if $z_1+\cdots+z_N=N$ and $z_i\geq 2$ for some $i$. For our new problem, we must have $Q(1, \ldots, 1)\in[1-\epsilon, 1]$ and $Q(z_1, \ldots, z_N)\in[0, \epsilon]$ if $z_1+\cdots+z_N=N$ and $z_i\geq 3$ for some $i$. In the first case, degree $\Omega(N^{2/3})$ is needed \cite{AS}. In the second case, no such lower bound is known."

### Primary Definitions (`main.tex` §2–3)

- **Input and promise:** Given oracle access to $f : [N] \to [M]$ (with $M \ge N$; by Ambainis's Theorem 3.1, the $\epsilon$-approximate polynomial degree is independent of $M \ge N$), promised that either:
  - **YES:** $f$ is one-to-one ($z_1 = \dots = z_M = 1$ for $M = N$, where $z_j := |f^{-1}(j)|$), or
  - **NO:** there exist distinct $i, j, k \in [N]$ with $f(i) = f(j) = f(k)$ (i.e., $z_j \ge 3$ for some $j \in [M]$).
- **Approximate degree reformulation (Lemma 3.4):** Fix constant $\epsilon \in (0, 1/2)$. Find the minimum degree $d$ of a real polynomial $Q(z_1, \dots, z_N)$ satisfying:
  - $Q(1, \dots, 1) \in [1 - \epsilon, 1]$,
  - $Q(z_1, \dots, z_N) \in [0, \epsilon]$ for all non-negative integers $z_1, \dots, z_N$ with $\sum_{r=1}^N z_r = N$ and $\max_r z_r \ge 3$,
  - $Q(z_1, \dots, z_N) \in [0, 1]$ for all non-negative integers $z_1, \dots, z_N$ with $\sum_{r=1}^N z_r = N$.
- By the polynomial method (Beals et al. 2001), any bounded-error quantum query algorithm using $T$ queries produces such a polynomial of degree $\le 2T$, so $\widetilde{\deg}_\epsilon \le 2 Q_2$.

### Concrete Open Goals

- **Primary goal (lower bound):** Prove that the bounded-error quantum query complexity (or stronger, the $\epsilon$-approximate polynomial degree in the $(z_1, \dots, z_N)$ representation) of distinguishing one-to-one $f : [N] \to [N]$ from $f$ having a $3$-collision ($z_j \ge 3$ for some $j$) is $\Omega(N^{2/3})$ — or any $\Omega(N^{1/2 + c})$ improvement over $\Omega(N^{1/2})$!
- **Alternative (upper bound):** Show that the promise allows an $o(N^{2/3})$-query quantum algorithm (or an $o(N^{2/3})$-degree approximating polynomial $Q(z_1, \dots, z_N)$).
- *(Scope note: Do not conflate this with standard $3$-distinctness where YES has no $3$-collision and NO has a $3$-collision; here YES is strictly one-to-one, so $2$-collisions are excluded by the promise, making the problem potentially easier than $3$-distinctness and eliminating the Aaronson–Shi collision reduction.)*

### Origin Year & P vs NP Connection

- **Origin year:** **2003** (`arXiv:quant-ph/0305179`, May 2003; *Theory of Computing* **1**(3):37–46, 2005).
- **Connection to P vs NP:** Understanding the approximate degree of symmetric promise properties on multiplicity vectors $(z_1, \dots, z_N)$ separates polynomial-method lower bounds from reduction-based lower bounds in query complexity, a core testbed for circuit/polynomial-threshold and oracle separations on the road to P vs NP.

## Gate 1 Novelty Verification (`2026-12-10T11:10:15Z`)

- `targets/` collision check: `OK` — no matching slug or arXiv ID `quant-ph/0305179`.
- `tools/novelty_grep.py "0305179"`: `0` lines across `0/172` files.
- `tools/isitsolved_watch.py query "quant-ph/0305179" --no-fail`: `counts={}`.
- `watch/snapshots/openai-math/tree.txt`: `0` hits.
- Web literature check (2005–2026): Searched `"modified element distinctness"`, `"one-to-one" "f(i)=f(j)=f(k)" "quantum" "Ambainis"`; retrieved Ambainis (*ToC* 2005) and follow-up work on $k$-distinctness and collision/ED dual polynomials (Bun–Thaler 2015, etc.), with no resolution found for the $\Omega(N^{2/3})$ lower bound on the promise 1-to-1 vs 3-collision problem. (Note: Gate 2 should specifically inspect Bun–Thaler 2015 `arXiv:1503.07261`, Belovs 2012, and Zhandry 2015 to double-check for partial/full bounds on this exact promise.)
- **Cached primary source:** `tools/.arxiv_cache/eprint/quant-ph_0305179/main.tex` (`arXiv:quant-ph/0305179v3`, 29 Apr 2005).
