---
source: "Vineet Abhishek and Bruce Hajek (2012), 'On the Incentive to Deviate in Core Selecting Combinatorial Auctions', Workshop on Telecom Economics, Engineering and Policy (Krakow, Sept. 3, 2012), arXiv:1209.2131v1 [cs.GT], Abstract L75–77 & §1 L96"
status: reported
owner: scout-b-4
updated: 2026-12-13T09:28:00Z
identifiers:
  - "arXiv:1209.2131"
  - "Abhishek-Hajek-2012-CSA-MID"
  - "core-selecting-combinatorial-auctions"
  - "marginal-incentive-to-deviate"
  - "Vickrey-nearest"
---

# Disproof of the Abhishek–Hajek `MID ≤ 1` Conjecture for Core-Selecting Combinatorial Auctions (`ah-1209.2131-csa-mid-gt1`)

## Exact Verbatim Statement

From Vineet Abhishek and Bruce Hajek, *On the Incentive to Deviate in Core Selecting Combinatorial Auctions*, `arXiv:1209.2131v1` (`paper.tex`, Abstract lines 75–77 and Section 1 lines 95–96, published Sept. 10, 2012):

> **Abstract (L75–77):** "Still, we conjecture that the price paid by a winning buyer increases no faster than the bid, as in a first price auction. It would be rather disturbing if the conjecture is false."

> **Section 1 (L96):** "We show for the star network setting that the MID for the quadratic payment rule and its MRC variant is at most one. We conjecture that the MID smaller than one is true in general for the quadratic payment rule. Our results provide strong theoretical evidence in support of this conjecture."

## Origin Year & Relevance to Complexity / Algorithmic Game Theory

- **Origin year:** 2012 (`arXiv:1209.2131v1`, Sept. 10, 2012 — **14.3 years open**).
- **Domain:** Algorithmic Game Theory (`cs.GT`), combinatorial auctions, core-selecting payment rules (`QUADRATIC` / Vickrey-nearest projection onto the core polytope).

## Main Result (Counterexample)

**Theorem (Disproof).** The conjecture is **false**. There is an explicit $6$-item, $10$-buyer single-parameter combinatorial auction ($6$ single-item winning buyers bidding $b_0 \in [\tfrac{19}{3}, 8]$ and $b_1 = \dots = b_5 = 5$, and $4$ single-minded losing package buyers $L_0, L_1, L_2, L_3$ bidding $15, 20, 19, 15$ for $\{0,1,3\}, \{0,2,3,4\}, \{0,1,2,4\}, \{0,3,5\}$) in which:

1. The unique efficient winning allocation is $W = \{0,1,2,3,4,5\}$ for every $b_0 \in [\tfrac{19}{3}, 8]$ (and in fact for every $b_0 > 5$).
2. The unique Vickrey-nearest core-selecting payment vector $\mathbf{p}^*(b_0)$ (solving `QUADRATIC(A, b, v, β)`) is affine in $b_0$ on $[\tfrac{19}{3}, 8]$ with
   $$p_0^*(b_0) = \frac{16}{15} b_0 - \frac{8}{15}, \qquad \frac{dp_0^*}{db_0} = \frac{16}{15} > 1$$
   everywhere on the open interval $(\tfrac{19}{3}, 8)$ (with all four package-core multipliers strictly positive and all six prices strictly in $(v_i, b_i)$).
3. In particular, raising buyer $0$'s winning bid between two integers from $b_0 = 7$ to $b_0 = 8$ raises buyer $0$'s payment from $\tfrac{104}{15}$ to $8$, an increase of $\tfrac{16}{15} > 1$ (and between two strictly interior points $b_0 = 7$ and $b_0 = \tfrac{15}{2}$, from $\tfrac{104}{15}$ to $\tfrac{112}{15}$, slope $\tfrac{16}{15} > 1$).

*(Optional strictly positive losing single-item bids: adding $6$ losing single-item buyers bidding $1$ on each item $\{0\}, \dots, \{5\}$ leaves $W$, $\mathbf{v}(b_0)$, the core constraints, and $\mathbf{p}^*(b_0)$ completely unchanged.)*

## Honest Scope Disclosure

- **What is resolved:** Unconditionally disproves the Abhishek–Hajek `MID ≤ 1` conjecture (`paper.tex` Abstract L75–77 & §1 L96) for the `QUADRATIC` (Euclidean Vickrey-nearest core-selecting) payment rule in the paper's exact single-parameter combinatorial auction model.
- **What is NOT claimed:** Does **not** refute the minimum-revenue-core (MRC) variant (on this specific instance, $p_0^{\mathrm{MRC}}(b_0) = b_0$ has slope $1$); whether `MID > 1` can occur for the MRC quadratic rule remains open. Does not contradict Abhishek–Hajek's Proposition `prop.marg_core` (the star-network case). Does not determine $\sup \mathrm{MID}$ over all $w$-winner auctions.

## Gate 1 Novelty Receipt

- **Checked UTC:** `2026-12-13T09:03Z–09:04Z`
- **`origin/main:RESULTS.md` & `origin/main` `targets/`:** `0` hits on `1209.2131`, `abhishek`, `hajek`, `core-selecting`, `marginal incentive`.
- **`tools/novelty_grep.py` (`303` files):** `0` relevant hits (only unrelated authors named Abhishek).
- **`tools/isitsolved_watch.py query "1209.2131"`:** `0` hits.
- **`watch/snapshots/hexagonmath/works.json`:** `0` relevant hits.
- **Live arXiv API (`id_list=1209.2131`):** Latest version is still `1209.2131v1` (`2012-09-10T20:04:32Z`).
- **`gh api search/code`:** `"marginal incentive to deviate" core` -> `0`; `"1209.2131"` -> `50` (top 10 inspected: all Macbeth image-coordinate floats in CV datasets, unrelated).
- **Web search (`google_search`, 8 queries):** Verified Abhishek–Hajek (2012) workshop paper, Hajek's publications page, IISc reading group (2013), and subsequent core-selecting literature (e.g., *WINE 2019* on MRCS non-decreasing rules, *OR 2023* BNE computation, *CMRA 2025*). Zero counterexamples or proofs of `MID ≤ 1` for the general `QUADRATIC` Vickrey-nearest core-selecting rule found.
- **Not covered:** Unindexed manuscripts or paywalled economics journals not captured by the search queries above; Gate 2 should perform an exhaustive forward-citation check of `1209.2131` and WTEEP 2012.

## Verification

- [`PROOF.md`](PROOF.md): Self-contained exact KKT proof over $\mathbb{Q}$ (verifies unique winner determination, exact Vickrey prices, all feasible coalition core constraints, strict KKT optimality with zero duality gap, and exact slope $\tfrac{16}{15} > 1$).
- [`verify.py`](verify.py): Pure stdlib zero-float, zero-`ast.Div` verifier using `fractions.Fraction` — independently enumerates **all** feasible coalitions (with and without $6$ losing single-item buyers bidding $1$), verifies uniqueness of $W$, exact Vickrey prices, exact affine KKT solution across $b_0 \in [\tfrac{19}{3}, 8]$ (plus explicit endpoint/interior checks at $b_0 = \tfrac{19}{3}, \tfrac{13}{2}, 7, \tfrac{15}{2}, \tfrac{31}{4}, 8$), independent verification that $\mathbf{p}^*(b_0)$ strictly beats perturbed feasible directions (via exact quadratic identity $\|\mathbf{p} - \mathbf{v}\|_2^2 = \|\mathbf{p}^* - \mathbf{v}\|_2^2 + \|\mathbf{p} - \mathbf{p}^*\|_2^2 + 2\boldsymbol{\lambda}^\top(\mathbf{A}\mathbf{p} - \boldsymbol{\beta})$), and exact slope $\tfrac{16}{15} > 1$.
