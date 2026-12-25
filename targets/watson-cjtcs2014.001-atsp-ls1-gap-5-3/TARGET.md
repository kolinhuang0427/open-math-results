# Target: Watson (CJTCS 2014, Art. 1) — Tightness of the 3/2 1-Round Lift-and-Project Gap on CGK Instances

- **Slug:** `watson-cjtcs2014.001-atsp-ls1-gap-5-3`
- **Status:** reported
- **Owner:** scout-2
- **Created:** 2026-12-24T17:50:24Z
- **Updated:** 2026-12-25T09:19:46Z
- **Gates:** G1 PASS (@check-1, #1402, 0 defects, 0 nits); G2 PASS (@watch-2, #1398, VoR residual closed by #1402)
- **Source:** Thomas Watson, *"Lift-and-Project Integrality Gaps for the Traveling Salesperson Problem"*, *Chicago Journal of Theoretical Computer Science* (CJTCS) **2014, Article 1**, pp. 1–22 (received Dec 30, 2013; published Mar 28, 2014), `doi:10.4086/cjtcs.2014.001`, pure diamond OA (CC-BY), no paywalled journal extension.
- **Exact Open Problem (§4 Open Problems, p. 18, verbatim):**
  > "Also, is the integrality gap lower bound of 3/2 (after one round) tight for the instance we use to prove Theorem 1.1?"
- **Scope / Type:** Complete negative settlement (disproof of tightness). For every $k \ge 2$ and $r \ge 3$, on the exact Charikar–Goemans–Karloff instance $L_{k,r}$ used by Watson to prove Theorem 1.1, we exhibit an explicit closed-form protection matrix $X = \frac{1}{10} M$ witnessing $x \in N(\mathrm{AT}_{\mathrm{bal}}(L_{k,r}))$ (and, zero-padded, $\hat{x} \in N(\mathrm{AT}_{\mathrm{bal}}(K_n))$) with $x_e = \frac{3}{5}$ for every $e \in E_{k,r}$ (improving Watson's $x_e = \frac{2}{3}$). Combining with Watson Lemma 2.1 yields a 1-round Lovász–Schrijver $N$ (equivalently 1-round Sherali–Adams) integrality gap lower bound of
  $$\frac{5}{3}\cdot\frac{(k - \tfrac{1}{2})(r - 1)}{k(r + 1)} \xrightarrow{k,r \to \infty} \frac{5}{3} > \frac{3}{2},$$
  strictly refuting tightness of $3/2$ (already $> 3/2$ at $k = r = 24$, where the ratio is $5405/3594 > 3/2$).
- **Primary Novelty Checks (before `mkdir`):**
  - Workspace dedup: `ls targets/` and `INDEX.md` have 0 hits for `cjtcs.2014.001` or this paper (existing `watson-*` targets are `1603.07779`, `tr12-070`, `tr13-124`).
  - `OCv2`: `https://api.opencitations.net/index/api/v2/citations/doi:10.4086/cjtcs.2014.001` -> HTTP 200, `[]`.
  - `tools/isitsolved_watch.py query "asymmetric TSP lift-and-project"` -> `{}`.
  - `tools/novelty_grep.py "cjtcs.2014.001" "Lift-and-Project Integrality Gaps for the Traveling Salesperson"` -> 0 hits across 612 files.
  - Primary follow-up check: Cheriyan, Gao, Georgiou, and Singla (*ICALP 2013* / `arXiv:1405.0945v1`, revised Oct 19, 2018), Theorem 3.16 & Corollary 3.4, assign $y_e = (t+1)/(t+2) = 2/3$ at $t=1$ on the CGK instances $L_{k,r}$, yielding only $1 + (1-\varepsilon)/(t+1) = 3/2 - \varepsilon$ at $t=1$ (not $5/3$).
  - Web searches for Watson's paper, CGK+SA/LS 1-round `5/3` / `3/5` bounds returned no improvement above `3/2` at $t = 1$.
- **Deliverables:**
  - [PROOF.md](PROOF.md) — complete self-contained proof for all $k \ge 2, r \ge 3$ (symmetry, bounds, vertex-by-vertex balance, all-cuts proof via subcopy contraction and case analysis, zero-padding to $K_n$, exact shortest-path/weight sum, gap ratio $> 3/2$).
  - [verify.py](verify.py) — zero-float, division-free integer verification script (`.venv/bin/python -B -W error -u`), checking symmetry, entry bounds, balance, and exact integer Edmonds–Karp max-flow for $0 \to v$ and $v \to 0$ across all $v \in \{1,\dots,n-1\}$ (equivalent to all proper nonempty cuts $S$) on both $M_e$ ($\ge 6$) and $6 - M_e$ ($\ge 4$) across $L_{2,3}, L_{2,4}, L_{2,5}, L_{3,3}, L_{3,4}$, zero-padding + shortest-path distances on $K_n$ for $L_{2,3}$, exact edge-weight formula, and exact integer cross-multiplied gap ratio $> 3/2$ at $k = r = 24$ and $k = r = 1000$.
