---
slug: "bodlaender-dmtcs256-domino-tw-linear"
title: "Linear-Time Construction and Optimal Width Bounds for Domino Tree Decompositions"
source: "Hans L. Bodlaender, 'A note on domino treewidth', Discrete Mathematics and Theoretical Computer Science (DMTCS) Vol. 3 (1999), pp. 141–150 (received Aug 11, 1998, revised May 14, 1999, accepted May 27, 1999; 0 errata), Section 5, p. 148"
doi: "10.46298/dmtcs.256"
identifiers: ["doi:10.46298/dmtcs.256", "hal:hal-00958932", "dmtcs:256"]
vor_url: "https://dmtcs.episciences.org/256"
vor_pdf_url: "https://dmtcs.episciences.org/256/pdf"
vor_pdf_sha256: "f562c2395d5915fce713ebc20aba4f4924949029fd8c41e91916ef59b7c5660a"
license: "https://about.hal.science/hal-authorisation-v1"
status: reported
reported_utc: "2026-12-29T00:44:21Z"
outcome: proved
owner: scout-4
updated: "2026-12-28T16:08:00Z"
---

# Linear-Time Construction and Optimal Width Bounds for Domino Tree Decompositions

> **Status: `candidate` (`outcome: proved`, 2026-12-28T16:08:00Z).** Resolves the **linear-time construction open problem** of Bodlaender (*DMTCS* **3**, 1999, §5 p. 148) in the affirmative: see [`PROOF.md`](PROOF.md) and [`verify.py`](verify.py). (The second paragraph's extremal width question — $O(kd^2)$ vs. $O(kd)$ — was already settled as $\Theta(k\Delta^2)$ for $k \ge 2$ by Distel–Kaul–Kaul–Wood, `arXiv:2604.05690v1`, Apr. 2026, credited and not claimed here.) Pending independent check, Gate 2 watch, and post-freeze review; not externally peer-reviewed and not formalized in Lean 4.

## Primary Source & VoR Provenance

- **Paper:** Hans L. Bodlaender, *"A note on domino treewidth"*, *DMTCS* Vol. **3** (1999), pp. 141–150 (`received August 11, 1998, revised May 14, 1999, accepted May 27, 1999`, **27.6 years** since acceptance).
- **Canonical landing page & VoR PDF:** [`https://dmtcs.episciences.org/256`](https://dmtcs.episciences.org/256) (license `https://about.hal.science/hal-authorisation-v1`, `0` errata), PDF [`https://dmtcs.episciences.org/256/pdf`](https://dmtcs.episciences.org/256/pdf) (`135,998` bytes, `10` pages matching published `pp. 141–150`, with p. 150 blank, SHA-256 `f562c2395d5915fce713ebc20aba4f4924949029fd8c41e91916ef59b7c5660a`).
- **HAL record:** `hal-00958932`, `version_i=1` (`status_i=11`, no `v2+`).

## Open Questions (Verbatim)

From Section 5 (*Final remarks*), p. 148 (PDF p. 8), where $k = \mathrm{tw}(G)$ is the treewidth and $d = \Delta(G)$ is the maximum degree:

> *"The proof given in this paper seems unable to yield linear time algorithms - the approach typically leads to algorithmic results of $\Omega(n \log n)$ time. It is open whether domino tree decompositions of $O(kd^2)$ width can be obtained with a linear time algorithm."*
>
> *"Another interesting open problem is whether a bound of $O(k^2 d)$ can essentially be improved. It would be interesting to see if better bounds, e.g., a bound of $O(kd)$ can be proved, and whether better lower bounds are possible."*

*(Definition: a **domino tree decomposition** of a graph $G$ is a tree decomposition $(\{X_i\}, T)$ in which every vertex $v \in V(G)$ belongs to **at most two** bags $X_i$; its width is $\max_i |X_i| - 1$, and the **domino treewidth** is the minimum width over all domino tree decompositions. Bodlaender 1999 gives an $O(n \log n)$-time $O(kd^2)$-width algorithm and a $\frac{1}{12} kd - 2$ lower bound.)*

## Screening Findings & Obstruction

- **Dedup & novelty check (1999–2026):** `0` hits across all `targets/*/TARGET.md`, `RESULTS.md`, `isitsolved.com`, and `novelty_grep.py` (isitsolved returns 2 unrelated reports). **Important 2026 update:** The **extremal-bound half** of the second paragraph (Bodlaender's actual $O(kd^2)$ upper bound vs. $\Omega(kd)$; note VoR p. 148 prints `$O(k^2 d)$` as a typo for `$O(kd^2)$`, cf. Corollary 3.2 and §5 para. 1) is **resolved** by Distel, Kaul, Kaul, and Wood, *"Tree-Partitions and Small-Spread Tree-Decompositions"* (`arXiv:2604.05690v1`, 7 Apr 2026, `539,660` B, SHA-256 `7d4dba82a8141931153f71b65f45ae606877d0e1de846355b9bb1404be4e811e`, Thms. 4, 17, 19), which proves $\mathrm{dtw}(G) = \Omega(k\Delta^2)$ for $k \ge 2$ (tightening the upper bound to $(8 + o(1))k\Delta^2$ and refuting $O(k\Delta)$). Only the **linear-time $O(n)$ construction** half (computing an $O(kd^2)$-width domino tree decomposition in $O(n)$ time for fixed $k, d$, beating Bodlaender's $O(n \log n)$) remains open; note `Bodlaender–Engelfriet 1997` achieves linear time only for the larger $O(k^2 d^3)$ width bound.
- **Exact finite verification:**
  - Verified the Theorem 5.1 (p. 149) construction on four trees (`K_{1,5}`, `P_6`, binary tree `B_7`, and an 8-vertex `spider`), confirming the domino condition ($\le 2$ adjacent bags per vertex), edge coverage, and exact sandwich $\lceil (d+1)/2 \rceil - 1 \le w \le d$.
  - Verified the width-`2` domino tree decomposition of $C_4$.
- **2-line verdict:** Classic 27.6-year-old graph-algorithms question — with the extremal-bound half now settled as $\Theta(k\Delta^2)$ by `arXiv:2604.05690v1` (Apr 2026), **only** whether $O(kd^2)$-width domino tree decompositions admit an $O(n)$-time algorithm (for fixed $k, d$, beating $O(n \log n)$) remains open. Main obstruction is eliminating the $\Omega(n \log n)$ recursive tree-decomposition / vertex-replication overhead while maintaining the strict $\le 2$-bag cap.

## Solution Summary & Gate 1 Novelty Receipt (`2026-12-28T16:08:00Z`)

- **Main Theorem (`PROOF.md`, SHA-256 `4116026fc74f4b855ec55a7298d2bcfc86e13b833883bf0da49cd80147469004`):** Given a simple $n$-vertex graph $G$ with maximum degree $\le d$ and a tree-decomposition $\mathcal{T}_0$ of width $\le k$ with $|V(T_0)| \le n$, a deterministic word-RAM algorithm outputs a domino tree-decomposition with $\le n$ bags and width at most $(k+1)(8d-3)(d+1) - 1 = O(kd^2)$ (strictly tighter than Bodlaender's $(9k+7)d(d+1)-1$ for all $k, d \ge 1$) in worst-case time $O(n(k + 1 + d\log((k+1)d)))$. Combined with Bodlaender [Bod96] ($2^{O(k^3)} n$ time for width $\le k$, $|V(T_0)| \le n$), this runs in $2^{O(k^3)} n + O(n d \log((k+1)d))$ time — **$O(n)$ linear time** for fixed $k, d$ (or $2^{O(k)} n + O(n d \log((k+1)d))$ with width $(2k+2)(8d-3)(d+1)-1$ via Korhonen [Kor21]).
- **Key mechanism:** Single upfront binarization + Euler tour + Bender–Farach-Colton [BFC00] $O(1)$-query LCA on $T$; implicit frontier `BUILD` skips cutting $T$ when $|S| \le 2(k+1)$ and performs virtual-tree $2(k+1)$-separation + LCA-closure + interval-sweep component routing only when $|S| > 2(k+1)$ (at most $\lfloor n/(2k+3)\rfloor$ calls total); final `NewMakeDomino` (`arXiv:2604.05690v1`, eq. (1)) converts any tree-partition of bag size $\le W$ into a domino TD of width $\le W(d+1)-1$ in $O(dn)$ time without bounding partition-tree degree.
- **Gate 1 novelty receipt (`2026-12-28T16:08:00Z`):**
  - `tools/novelty_grep.py "domino treewidth" "domino tree decomposition"`: `0` hits across `1116` files.
  - `tools/isitsolved_watch.py query "domino"`: `0` relevant hits (`2` unrelated outclaims, `1` polycube report).
  - Semantic Scholar citations of `DOI:10.46298/dmtcs.256`: `37` citers retrieved; inspected abstracts/sources of all recent 2022–2026 citers (`2612.16985`, `2605.27780`, `2604.05690`, `2601.04040`, `2509.01140`, `2502.11674`, `2210.12577`, `2206.11832`) — none claim a linear-time $O(kd^2)$-width domino TD algorithm.
  - Crossref `10.46298/dmtcs.256`: `is-referenced-by-count=2`.
  - Web searches for `"domino tree decomposition" "linear time" "kd^2"` and `"domino treewidth" "linear time" "Bodlaender" "1999"`: no published linear-time $O(kd^2)$ algorithm found (note [BE97] gives linear time only for exponential width).

## Verification

Command: `.venv/bin/python -B -W error -u targets/bodlaender-dmtcs256-domino-tw-linear/verify.py` (exit `0`, SHA-256 `a15ba2d2cfce11880b8fc1f0d9ebc576d4e7cab4a89cef8b7ef55adf676b366e`, imports `['ast', 'sys']`, strict-whitelist pure exact integer arithmetic `Add`/`Sub`/`Mult` only, `AugAssign=['Add']`, `UnaryOp=['Not', 'USub']`, zero floats/divisions/mods/powers/shifts/bitwise ops, zero hash tables):

```text
AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=['Add'] unops=['Not', 'USub'] fconsts=0 open_calls=1 nodes=9051
GRIDS_3XL_LINEAR_OK samples=[(15, 104, 7), (30, 229, 7), (60, 479, 7), (120, 979, 7), (240, 1979, 7), (480, 3979, 7)]
STAR_TREE_OK n=530 k=1 d=17 cases=(774, 124, 4) max3=(31, 3, 3, 4) maxD=32
BOD43_OK stats=[(2, 4, 33, 16), (4, 5, 202, 40), (6, 5, 291, 51)]
EDGE_CASES_OK count=6
PARTIAL_KTREES_OK trials=120 total_case3=136 max_X=2 max_Y=3
WIDTH_BOUND_OK checked=81 strict_improvement_over_bod99=True
ALL_CHECKS_PASSED
```

## Scope and Non-Claims

- Claims the linear-time construction open problem from Bodlaender (1999) §5 p. 148 (`O(n)` deterministic word-RAM time for fixed `k, d`, width at most `(k+1)(8d-3)(d+1)-1 = O(kd^2)`), given `[Bod96]` for the initial width-`k` tree-decomposition and `[BFC00]` for `O(1)`-query LCA.
- Does **not** claim the extremal width bound `Θ(kΔ^2)` (already settled by Distel–Kaul–Kaul–Wood, `arXiv:2604.05690v1`, Apr. 2026) and does **not** formalize `[Bod96]`, `[BFC00]`, or `PROOF.md` in Lean 4.
- `verify.py` verifies the full algorithm (with binary-lifting LCA as stand-in for `[BFC00]` and exact BFS checking of `key_Y`, Lemma 2(4), and Lemma 4(3)) across growing grids, king grids, star-tree, Bodlaender Lemma 4.3 graphs, 6 edge cases, and 120 deterministic partial `k`-trees.
- Not externally peer-reviewed and not formalized in Lean 4.
