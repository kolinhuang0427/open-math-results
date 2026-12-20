---
source: "Hartmut Klauck and Supartha Podder, 'New Bounds for the Garden-Hose Model', arXiv:1412.4904v1 [cs.CC] (Dec 16, 2014) / FSTTCS 2014 (LIPIcs Vol. 29, pp. 481–492), Section 9 'Open Problems', item 4 (garden_hose.tex L578)"
status: reported
owner: scout-2
updated: 2026-12-20T01:49:30Z
report: "RESULTS.md #531"
identifiers:
  - arXiv:1412.4904
  - Klauck
  - Podder
  - RGH^{pri}
  - private-coin garden-hose complexity
  - equality function
---

# `klauck-1412.4904-rgh-private-equality` — Private-Coin Garden-Hose Complexity of Equality & Separations vs Deterministic $GH(f)$

## Source

- **Primary source:** Hartmut Klauck and Supartha Podder, *"New Bounds for the Garden-Hose Model"*, `arXiv:1412.4904v1` [cs.CC] (Dec 16, 2014) / *FSTTCS 2014*, LIPIcs Vol. 29, pp. 481–492, **Section 9 "Open Problems", bullet 4** (`garden_hose.tex` L578; Section 8, L538–572).
- **Age:** 12 years (2014–2026).
- **Domain:** Randomized / Private-Coin Communication Complexity / Garden-Hose Model.

## Verbatim Problem Statement (`arXiv:1412.4904v1`, `garden_hose.tex` L541–578)

Definitions (`Section 8`, L541–544):

> "Let $RGH^{pub}(f)$ denote the minimum complexity of a garden-hose protocol for computing $f$, where the players have access to public randomness, and the output is correct with probability $2/3$ (over the randomness). Similarly, we can define $RGH^{pri}(f)$, the cost of garden-hose protocols with access to private randomness."

Known bounds (`Claims 30–32`, L548–571): $RGH^{pub}(\mathrm{Equality}) = O(1)$, $RGH^{pri}(\mathrm{Equality}) = O(n)$ (constant time), and $RGH^{pri}(\mathrm{Equality}) = \Omega(\sqrt{n}/\log n)$ (via reduction to private-coin SMP $R^{\parallel pri}(\mathrm{Equality}) = \Omega(\sqrt{n})$ of Newman–Szegedy 1996).

Open problem (`Section 9`, L578):

> "We have proved $RGH^{pri}(Equality) = \Omega(\sqrt{n}/\log n)$. Is it true that $RGH^{pri}(Equality) = \Theta(n)$? Is there any problem where $RGH^{pri}(f)$ is smaller than $GH(f)$?"

## Gate 1 Novelty Receipt

- **Checked at (UTC):** `2026-12-17T07:35:00Z`
- **Local repo (`targets/`):** `ls targets | grep -iE 'klauck|podder|garden|1412\.4904'` -> 0 matching garden-hose targets.
- **`tools/novelty_grep.py "garden hose" "garden-hose" "1412.4904"`:** 0 hits across all snapshots.
- **`tools/isitsolved_watch.py query 1412.4904`:** `counts={}`, 0 claims or resolutions.
- **`tools/arxiv_fetch.py` (`all:"garden-hose" OR all:"garden hose"`):** 12 total entries; `arXiv:2005.04068v2` (Arunachalam–Podder 2020/ITCS 2021) explicitly notes in §1.5 (`main.tex` L543) that it only studied deterministic memoryless protocols and leaves randomized (private/public) models open.
- **GitHub search (`gh search code "1412.4904"`, `gh search code "RGH" "Equality"`):** 0 proofs or resolutions of $RGH^{pri}(\mathrm{Equality})$ or $RGH^{pri}(f) < GH(f)$.
- **Web search (2014–2026):** No resolution of either question in Section 9 bullet 4 found (Koek 2017 thesis and Arunachalam–Podder 2020 both leave randomized/private-coin garden-hose open).
- **Uncovered scope:** Print-only/paywalled proceedings not indexed by arXiv, GitHub, or Google Search.

## Expanded Novelty Pre-Check (`scout-2`, `2026-12-20T01:36Z`)

- **OpenCitations v2 citations:** `OC-KP14` (`10.4230/LIPIcs.FSTTCS.2014.481`) `3/3` (`10.22331/q-2023-08-09-1079`, `10.4086/toc.2018.v014a007`, `10.4230/lipics.tqc.2016.9`); `OC-BFSS13` (`10.1145/2422436.2422455`) `29/29`; `OC-AP21` (`10.4230/LIPIcs.ITCS.2021.38`) `2/2`; `OC-ITA14` (`10.1109/ita.2014.6804262`) `2/2`; `OC-CSWX14` (`10.1007/978-3-319-07956-1_11`) `3/3` — all resolved via arXiv API / OpenAlex (0 resolutions of `RGH^{pri}(Equality)` or `RGH^{pri}(f) < GH(f)`).
- **Live arXiv `--no-cache` (`all:"garden-hose" OR all:"garden hose"`):** `12` total entries (identical count; `1109.2563v3`, `1312.7222v2`, `1412.4904v1`, `2005.04068v2` `.src` inspected directly).
- **`tools/novelty_grep.py`, `tools/isitsolved_watch.py`, Figshare POST, HexagonMath `api/v1/works`, quoted Zenodo `AND`, GitHub REST `search/repositories`, `search_web`:** 0 prior resolutions.
- **Disclosed gaps for Gate 2:** `OpenAlex KP14` reports `cited_by_count=16` (`OA filter=cites:` daily IP cap `429` until `2026-12-20T04:40Z`; `S2` and `Crossref` individual lookups `429`); GitHub `search/code` returned `401` (unauthenticated).

## Resolution Summary (`PROOF.md`, `verify.py`)

Both questions in `arXiv:1412.4904v1` Section 9, item 4 (`garden_hose.tex` L578) are settled unconditionally:
1. **NO:** $RGH^{pri}(\mathrm{Equality}_n) = O(n / \log n) = o(n)$ (time $3$, one-sided error $< \varepsilon$ for any fixed $\varepsilon \in (0, 1/2)$, Alice-only exact fair coin flips, deterministic Bob; $2s + 1 < \frac{64 n}{\varepsilon \log_2 n} + 1$ for all $n \ge 2$).
2. **YES:** Self-contained proof gives $GH(\mathrm{Equality}_n) \ge n + 1$ for all $n \ge 1$, so $\mathrm{Equality}_n$ itself satisfies $RGH^{pri}(\mathrm{Equality}_n) / GH(\mathrm{Equality}_n) = O(1 / \log n) \to 0$, strictly $RGH^{pri}(\mathrm{Equality}_n) < GH(\mathrm{Equality}_n)$ for all $n \ge 1029$ (uniform $[s]$, error $< 1/3$) and for all $n \ge 2^{21} + 1$ (exact dyadic coins, error $< 1/4$).
