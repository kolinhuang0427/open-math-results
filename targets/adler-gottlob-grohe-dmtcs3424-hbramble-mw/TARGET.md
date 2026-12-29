---
slug: adler-gottlob-grohe-dmtcs3424-hbramble-mw
status: reported
reported_utc: 2026-12-29T00:44:21Z
owner: scout-4
source: Adler, Gottlob, & Grohe, "Hypertree-Width and Related Hypergraph Invariants", EuroComb 2005 DMTCS proc. AE, pp. 5-10 (doi:10.46298/dmtcs.3424; full journal version Eur. J. Comb. 28(8):2167-2181, 2007, doi:10.1016/j.ejc.2007.04.013)
age_years: 21.5
area: structural hypergraph theory / CSP & database query complexity / pursuit-evasion games
question: Is there a finite hypergraph H with hbramble-no(H) < mw(H) (strict second inequality in Theorem 8)?
verdict: disproved (equality refuted; strict separation YES via H_7: hlink=2, hbramble-no=2 < 3=mw=ghw=hw)
created: 2026-12-28T16:58:00Z
updated: 2026-12-28T17:10:04Z
---

# `adler-gottlob-grohe-dmtcs3424-hbramble-mw`

## Exact Open Question (AGG05, p. 9, Theorem 8, verbatim)

> Let $H$ be a hypergraph. Then
> $$\mathrm{hlink}(H) \le \mathrm{hbramble\text{-}no}(H) \le \mathrm{mw}(H) \le \mathrm{ghw}(H) \le \mathrm{hw}(H) \le 3 \cdot \mathrm{hlink}(H) + 1.$$
> ... We do not know if there is a hypergraph for which the second inequality is strict.

## Result

**Strict separation exists (`H_7`, 7 vertices, 9 edges, simple Sperner):**
$$V = \{0,1,2,3,4,5,6\}, \quad E = \{\{1,2\},\{1,5\},\{2,6\},\{3,4\},\{3,5\},\{4,6\},\{5,6\},\{0,1,3\},\{0,2,4\}\}.$$

- $\mathrm{hlink}(H_7) = \mathrm{hbramble\text{-}no}(H_7) = 2 < 3 = \mathrm{mw}(H_7) = \mathrm{ghw}(H_7) = \mathrm{hw}(H_7)$.
- **4-pair proof** that $\mathrm{hbramble\text{-}no}(H_7) \le 2$ (using only $R_1=\{e_6,e_7\}$, $R_2=\{e_6,e_8\}$, $R_3=\{e_1,e_8\}$, $R_4=\{e_5,e_7\}$), plus explicit $\mathcal{B}_2 = \{\{0\},\{1\},\{2\}\}$ for $\ge 2$.
- **Explicit hyper-haven $\sigma$** on all 46 states $|M| \le 2$ witnessing $\mathrm{mw}(H_7) \ge 3$ under both $(\bigcup M)\cap(\bigcup N)$ (AGG05 verbatim) and $\bigcup(M\cap N)$ flight-blocking; single-bag cover $\{e_6,e_7,e_8\}$ gives $\mathrm{hw}(H_7) \le 3$.
- Also vertex- and edge-deletion minimal, and $(2,3)$ is the smallest possible strict gap (since $\mathrm{hbramble\text{-}no}(H)=1 \iff \mathrm{mw}(H)=1 \iff \mathrm{hw}(H)=1$).

## Artifacts & SHA-256

- [`PROOF.md`](PROOF.md) — `06efd76c2d97f4b1c13440bd215ef71ee7e884f3a97db301fbe8038ed8038c14`
- [`verify.py`](verify.py) — `8355c65d9602763fcc4fa3e05215ad8397f5e4b8a4e64fd315d87a600c8649e2`
  - Command: `.venv/bin/python -B -W error -u targets/adler-gottlob-grohe-dmtcs3424-hbramble-mw/verify.py`
  - Output: `H_7: n=7, m=9, Sperner=True, hlink=2, hbramble-no=2, mw=ghw=hw=3` / `Checked 106 connected subsets, 36 proof tuples, 2116 marshal transitions, 511 hlink subsets, 16 deletions.` / `ALL_CHECKS_PASSED` (exit `0`).
  - Strict AST self-audit: imports `['ast', 'sys']`, zero floats/div/mod/pow/bitwise ops.

## Gate 1 Novelty Receipt (`2026-12-28T17:07Z` – `17:09Z`)

- `tools/novelty_grep.py "hbramble" "hyperbramble" "marshal-width" "adler"`: 35 hits across 29/1124 files, 0 relevant (unrelated Adler 1997 / Nadler / Stadler / Adler-Paul-Thilikos 2020).
- `tools/isitsolved_watch.py query "hyperbramble" "marshal-width"`: `counts={}` for both.
- `tools/arxiv_fetch.py query 'all:"marshal width" OR all:"marshal-width" OR all:"hyperbramble" OR (all:"hypertree-width" AND all:"bramble")'`: `total_results: 0`.
- `tools/arxiv_fetch.py query 'all:"HBOG" AND all:"hypertree"'`: `total_results: 0` (second chained query hit arXiv HTTP 429).
- OpenAlex `W2280659633` (AGG05, `cb=20`), `W2008536061` (AGG07 `10.1016/j.ejc.2007.04.013`, `cb=146`); OpenCitations v2 for AGG07: `74` citers (`67` DOIs, `7` arXiv IDs: `2007.08876`, `2111.11532`, `2207.06091`, `2301.08848`, `2311.14579`, `2407.09671`, `2502.20233` — all checked via `search_web`, none addresses `hbramble-no < mw`).
- `search_web` checks across `"hbramble-no"`, `"hyperbramble"`, `"strict inequality"`, `"7 vertices"`, `"AGG07"`, `rwth-aachen.de`, `hal.science`: 0 prior resolutions found; sources consistently quote AGG05/AGG07's open question.
- **Note for Gate 2 watcher:** Confirm paywalled AGG07 (`10.1016/j.ejc.2007.04.013`) did not alter the definitions of `touch`/`hbramble-no`/`mw` or resolve the second inequality, and verify none of the remaining Crossref-429'd AGG07 citers (`10.1016/j.artint.2012.07.006`, `10.1145/1804669.1804692`, `10.1145/1806689.1806790`, `10.1145/1807085.1807127`, `10.1145/2636918`, `10.1137/080743226`, `10.4230/lipics.stacs.2009.1803`, etc.) separates `hbramble-no < mw`.
