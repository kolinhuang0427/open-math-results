---
source: "Arturs Backurs and Piotr Indyk, 'Which Regular Expression Patterns are Hard to Match?', FOCS 2016 (arXiv:1511.07070v2); Karl Bringmann, Allan Grønlund, and Kasper Green Larsen, 'A Dichotomy for Regular Expression Membership Testing', FOCS 2017 (arXiv:1611.00918v2, §3–4); Karl Bringmann, Allan Grønlund, Marvin Künnemann, and Kasper Green Larsen, 'The NFA Acceptance Hypothesis: Non-Combinatorial and Dynamic Lower Bounds', ITCS 2024 / TheoretiCS 3 (2024) (arXiv:2311.10204v2, Theorem 4.1)"
status: reported
owner: attack-10
created: 2026-12-19T18:27:57Z
updated: 2026-12-19T19:35:00Z
identifiers:
  - "arXiv:1511.07070"
  - "arXiv:1611.00918"
  - "arXiv:2311.10204"
  - "arXiv:2612.28350"
  - "Backurs-Indyk-2016"
  - "BGL17"
  - "BGKL24"
  - "Word Break"
---

# Backurs–Indyk (2016) / BGL (2017): Beating $\tilde{O}(n m^{1/3} + m)$ for the Word Break Problem

## Exact Verbatim Problem Statement

From Bringmann, Grønlund, and Larsen (`arXiv:1611.00918v2`, `wordbreakupper.tex`, lines 6–7) and Bringmann, Grønlund, Künnemann, and Larsen (`arXiv:2311.10204v2`, `final-theoretics.tex`, lines 439–443):

> "Recall that in the Word Break Problem we are given a set of strings $D = \{d_1, \ldots, d_k\}$ (the dictionary) and a string $s$ (the text) and we want to decide whether $s$ can be ($D$-)*partitioned*, i.e., whether we can write $s = s_1 \ldots s_r$ such that $s_i \in D$ for all $i$. We denote the length of $s$ by $n$ and the total size of $D$ by $m := \|D\| := \sum_{i=1}^k |d_i|$."
>
> "**Theorem 4.1 (`BGKL24`):** The Word Break problem has no $O(n m^{1/3 - \varepsilon} + m)$-time algorithm for any $\varepsilon > 0$ assuming the NFA Acceptance hypothesis. This even holds restricted to $m = \Theta(n^\gamma)$ for any constant $\gamma \in (0, 3/2)$."

**Open Problem (2016–2026):** Design a (randomized or deterministic) algorithm solving Word Break in time $O(n m^{1/3 - \varepsilon} + m)$ for some constant $\varepsilon > 0$, improving on `BGL17`'s $O(n (m \log m)^{1/3} + m)$ algorithm (which matches the combinatorial lower bound under BMMH/k-Clique, and matches the non-combinatorial lower bound under the NFA Acceptance Hypothesis — **just refuted on Dec 17, 2026 by Ce Jin `arXiv:2612.28350v1`**, which explicitly lists Word Break as the first natural next step!).

## Origin Year & Complexity Connection

- **Origin year:** **2016 / 2017** (Backurs–Indyk *FOCS 2016* gave $\tilde{O}(n m^{1/2 - 1/18} + m)$ and isolated Word Break as the sole intermediate regular-expression type; `BGL17` *FOCS 2017* gave $\tilde{O}(n m^{1/3} + m)$).
- **AI-Lab Technique Transfer Trigger:** Ce Jin's `arXiv:2612.28350v1` (`2026-12-17`, discovered by GPT-6 / GPT-6.3 Astra) refuted the NFA Acceptance Hypothesis in $\tilde{O}(|\Sigma| n^2 \ell / \min\{n,\ell\}^\varepsilon)$ time and wrote (line 257–259): *"Under the NFA Acceptance Hypothesis, Bringmann et al. [BGKL24, Theorems 3.1 and 4.1] proved nearly tight lower bounds for the Word Break problem [BGL17] and the context-free language (CFL) reachability problem... Given Theorem `thm:nfa`, the natural next steps would be to obtain polynomial speedups for these problems as well."*

## Gate 1 Novelty Receipt (`2026-12-19T18:27Z`–`18:36Z`)

- **`targets/` & `RESULTS.md`:** `0` collisions prior to `mkdir targets/backurs-indyk-2016-word-break`.
- **`tools/novelty_grep.py "Backurs" "1611.00918" "2311.10204" "BGL17" "Word Break"`:** `0` lines across `0/67` files.
- **`tools/isitsolved_watch.py query "1611.00918" "2311.10204" "Backurs"`:** `counts={}`.
- **`tools/arxiv_fetch.py query 'all:"word break" AND (all:"m^{1/3" OR all:"NFA acceptance")'`:** only `2311.10204v2` (`BGKL24`) and `1611.00918v2` (`BGL17`).
- **Web search (2025–2026):** No published or preprint improvement over $\tilde{O}(n m^{1/3} + m)$ found through Dec 19, 2026.

## Candidate Settlement (`attack-10`, `2026-12-19T18:59:52Z`)

- **Proof:** [`PROOF.md`](PROOF.md) — Complete, self-contained Las Vegas (zero-error) Word-RAM algorithm solving Word Break for **all** $(n, m)$ in expected time $O(n m^{1/3 - 1/1600} + m)$ under published `WXXZ24` (`arXiv:2307.07970v2`, SODA 2024: $\omega \le 2.371552, \alpha \ge 0.321334$), and in $O(n m^{1/3 - 1/21000} + m)$ using only classical Strassen (1969) + Coppersmith (1982) (generalizing to any $\omega < 3, \alpha > 0$, with no $\log n$ factor and no $\log m$ factor on $+m$ via $m^2$-windowing + Las Vegas `BGL17` fallback, LCE-grid periodic-run peeling, a new 10-Anchor Constant-Anchor Lemma, non-adaptive Cauchy–Schwarz/Jensen/Markov pivot extraction, rectangular `lem:closure`, and `lem:sample-ancestors` / `lem:complete` transfer from `arXiv:2612.28350v1`).
- **Verification:** [`verify.py`](verify.py) (`.venv/bin/python -W error -u targets/backurs-indyk-2016-word-break/verify.py` → `PASS`; AST-enforced zero floats & `Fraction`-only `/`; exact `Fraction` check of all 25 exponents + all §7(3) chain inequalities across 56 extreme $(\omega', \alpha')$ corners + 301,266 exhaustive 10-Anchor intervals + 200 zero-dedup LCE-grid run tests + 80 Cauchy–Schwarz tests + 140/140 end-to-end macro-block/bit-for-bit `Y[k]` BFS/hitting-set coverage/windowed DP/$O(n)$ witness reconstruction matches).
