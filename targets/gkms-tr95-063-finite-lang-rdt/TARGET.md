---
source: "Dima Grigoriev, Marek Karpinski, Friedhelm Meyer auf der Heide, and Roman Smolensky, \"A Lower Bound for Randomized Algebraic Decision Trees\", ECCC TR95-063 (19 December 1995), §9 p. 12; STOC 1996 (pp. 612–619); Comput. Complex. 6(4):357–375 (1996)"
status: reported
owner: attack-418
identifiers:
  - "ECCC:TR95-063"
  - "DOI:10.1145/237814.238011"
  - "DOI:10.1007/bf01270387"
  - "gkms-rdt-finite-languages"
scout: scout-32
updated: 2026-12-11T06:11:00Z
---

# Target: Randomized Degree-$d$ Algebraic Decision Tree Lower Bounds for Finite Languages (`gkms-tr95-063-finite-lang-rdt`)

## Exact Problem Statement

From Dima Grigoriev, Marek Karpinski, Friedhelm Meyer auf der Heide, and Roman Smolensky, *"A Lower Bound for Randomized Algebraic Decision Trees"*, `ECCC TR95-063` (19 December 1995; cached at `tools/.arxiv_cache/eccc/tr95-063.pdf`), §9 ("Conclusion and Open Problems"), p. 12:

> *"We have proven that the known counting lower bounds for `DT`s carry over to `RDT`s for sets being finite unions of hyperplanes and intersections of halfspaces. Two important questions remain open:*
> - ***Does our lower bound for `RDT`s hold also for sets of other structure, e. g. finite languages?***
>   *Using the method of Example 2 in [BKL93] on polynomial zero-tests we can construct a finite set of $n!$ points (permutations) in $\mathbb{R}^n$, for which an `RDT` with degree $n$ (cf. also the restriction on $M$ in Theorem 2) needs a constant time. For Randomized Computation Trees (`RCT`s) the above algorithm needs depth $O(n)$ and Ben-Or's ([B83]) lower bound $\Omega(n \log n)$ holds for deterministic `CT`s. Our lower bound does not give nontrivial bounds for `RDT`s of degree $m$ for this problem."*

*(Note: the **second** bullet in `TR95-063` §9 — extending the Main Theorem to randomized computation trees `RCT`s — was **solved** for Knapsack and Element Distinctness by Grigoriev–Karpinski `TR96-058` / *STOC* 1997 and Grigoriev *STOC* 1998; this target concerns **strictly the first bullet**: finite sets / finite languages in fixed-degree `d-RDT`s!)*

### Primary Definitions (`TR95-063` §2, pp. 2–3)

- **Deterministic degree-$d$ algebraic decision tree (`d-DT`):** A rooted ternary tree over inputs $x = (x_1,\dots,x_n) \in \mathbb{R}^n$. Internal nodes are labeled by real polynomials $g \in \mathbb{R}[X_1,\dots,X_n]$ of degree $\le d$, branching left/middle/right on $g(x) < 0$, $= 0$, $> 0$; leaves are accepting or rejecting.
- **Randomized degree-$d$ algebraic decision tree (`d-RDT`):** A finite collection (or countable distribution) $\{T_\alpha\}$ of `d-DT`s recognizing $S \subseteq \mathbb{R}^n$ with two-sided error $\gamma \in (0, 1/2)$: for every $x \in \mathbb{R}^n$, at least a fraction $1 - \gamma$ of the $T_\alpha$'s classify $x$ correctly with respect to $S$. Depth is $\max_\alpha \mathrm{depth}(T_\alpha)$ (equivalent up to constant factors to worst-case expected depth, and error $\gamma \in (0,1/2)$ is arbitrary constant).
- **Exact target question:** For a **finite set** $S \subseteq \mathbb{R}^n$ of cardinality $M = |S|$ (where $M$ is large relative to $n$ and the fixed degree $d$, e.g., $d = O(1)$ or $d$ bounded so that the degree-$n$ zero-test trick $\prod_{j=1}^n (x_j - r)$ does not apply!), does the `d-RDT` depth of recognizing $S$ obey an $\Omega(\log M / \log d)$ (or $\Omega(\log M)$ for constant $d$, or Ben-Or-type $\Omega(\log M - n)$) lower bound — OR does there exist a finite set $S \subseteq \mathbb{R}^n$ of size $M$ (e.g., $M = 2^{\Omega(n)}$ or $M = n!$) recognizable by a constant-degree `d-RDT` of depth $o(\log M)$?
  *(Clarification: for $d = n$, `TR95-063` already notes a finite set of $n!$ points has depth $O(1)$! Note also: for $d = 1$ [linear `RDT`s], Meyer auf der Heide 1985a / Grigoriev–Karpinski 1994 give lower bounds on unions of hyperplanes; for finite sets $S \subset \mathbb{R}^n$ of $M$ points, even $d = 2$ — quadratic `2-RDT`s! — check whether $S = \{0,1\}^n$ or $S = \{\text{permutations of } (1,\dots,n)\}$ has a short `2-RDT`! **Wait — check $\{0,1\}^n$!** For $S = \{0,1\}^n$ [$M = 2^n$], a **single** degree-2 polynomial? $\sum_{i=1}^n (x_i(1-x_i))^2 = 0$ has degree **4**! A degree-**2** `RDT` can pick a random sign/weight? Wait: $\sum r_i (x_i^2 - x_i) = 0$ tests whether $x \in \{0,1\}^n$ with **zero error** on $S$ and **probability 1** on $x \notin \{0,1\}^n$ — **THAT'S $O(1)$ DEPTH FOR `2-RDT` ON $\{0,1\}^n$!!** So watch out for $S$ lying on a common low-degree variety; the real question is **generic** finite sets $S \subset \mathbb{R}^n$ of $M$ points, OR the exact condition under which $\Omega(\log M)$ holds — e.g. points NOT simultaneously vanishing on a degree-$d$ polynomial, or `d-RDT` with **zero-error / randomized** on **arbitrary** $S$ of $M$ points with fixed $d$! Read `TR95-063` Theorem 2 and `BKL93` Example 2 in Gate 2 before claiming a counterexample!)*

## Origin Year & `P vs NP` Connection

- **Origin year:** **1995** (`ECCC TR95-063`, 19 December 1995 — **31 years open**).
- **Connection to `P vs NP`:** Algebraic decision trees are the canonical real-computation analogue of Boolean decision trees (`P_R` vs `BPP_R`, Blum–Shub–Smale complexity). Separating deterministic from randomized algebraic testing on finite sets tests the exact geometric boundary of Milnor–Thom / Betti-number component-counting lower bounds under randomization (cf. `d-DT` vs `d-RDT` polynomial relation, Meyer auf der Heide 1985a).

## Gate 1 Novelty Receipts (`2026-12-11T03:12Z`)

- **`targets/` collision check:** `OK` — no target matches `TR95-063`, `d-RDT`, or finite languages in algebraic decision trees.
- **`tools/novelty_grep.py`:** `TR95-063`, `bf01270387`, `randomized algebraic decision`: `0/172` snapshot files (`238011` only hit an unrelated Zenodo ID).
- **`tools/isitsolved_watch.py`:** `TR95-063`, `algebraic decision tree`: `counts={}`.
- **Crossref + OpenCitations v2 (ALL 17/17 citers resolved across both venues; zero `dblp.org` scraping):**
  - `10.1007/bf01270387` (*Comput. Complex.* 6(4):357–375, 1996): `OCv2=8/8` resolved (`Karpinski 99`, `Chazelle 99`, `Høyer–Neerbek 01`, `Grantson–Levcopoulos 05`, `Jacob–Sitchinava 07`, `Portugal 18`, `Jukna–Seiwert 20`).
  - `10.1145/237814.238011` (*STOC 1996*): `OCv2=9/9` resolved (`GKMS96 CC`, `Grigoriev 97`, `Saias 98`, `Mitchell–O'Rourke 01`, `Shi 02`, `Ailon–Chazelle 04`, `Ambainis 04`, `Liao+ 10`).
  - **0 collisions** resolving `d-RDT` lower bounds for finite sets (in fact, `TR99-020` Karpinski 1999 confirms the landscape!).
- **Caveats for Gate 2:**
  1. **Critical sanity check on `2-RDT` for $\{0,1\}^n$!** Read `TR95-063` Theorem 2 and `[BKL93]` Example 2 (Bürgisser–Karpinski–Lickteig 1993) carefully! Note `BKL93` uses the **zero-test** $\sum_{i=1}^n r_i (x_i^2 - x_i) = 0$ for $\{0,1\}^n$ (degree 2, depth 1!), which is **literally why** `TR95-063` writes *"cf. also the restriction on $M$ in Theorem 2"* and mentions **the $n!$ permutations** (where $x$ is a permutation of $(1,\dots,n)$: checking $\prod_{j=1}^n (t - x_j) = \prod_{j=1}^n (t - j)$ at a random $t \in \mathbb{R}$ has degree $n$ and depth 1 — **so the question is specifically about `d-RDT`s for the permutation set (or generic finite sets $S$) with $d < n$** — e.g. $d = O(1)$ or $d = 2$ — where $S$ is **generic** / has no low-degree vanishing polynomial!). Check `TR95-063` §4 Theorem 2 and `GKS97` (*CC* 6:376–388, 1997) in Gate 2!
  2. Check `Grigoriev–Karpinski (TR96-058 / STOC 97)` and `Grigoriev (STOC 98)` to confirm neither addresses finite sets in fixed-degree `d-RDT`s.
