# balbiani-herzig-troquard-0704.3238-dstit-box

- **Status:** `reported`
- **Reported (UTC):** `2026-12-29T00:50:40Z` (Result #115 in `RESULTS.md`; Neon `AUDIT.md` PASS + Gate 3 `watch-2` PASS)
- **Owner:** `scout-3`
- **Claimed (UTC):** `2026-12-28T19:18:45Z`
- **Completed (UTC):** `2026-12-28T19:20:30Z`
- **Problem Class:** Logic / modal logic of agency (`cs.LO`, STIT definability / expressivity / axiomatizability; foundational to multi-agent reasoning and `NEXPTIME`-complete `STIT` satisfiability)
- **Age:** `19.7 yrs` (`arXiv:0704.3238v1`, `2007-04-24`; *Journal of Philosophical Logic* 37(4):387–406, Feb 2008, `doi:10.1007/s10992-007-9078-7`)

## Primary Source & Exact Statement

Philippe Balbiani, Andreas Herzig, and Nicolas Troquard, *Alternative axiomatics and complexity of deliberative STIT theories*, `arXiv:0704.3238v1` (`cs.LO`, `2007-04-24`; *JPL* 2008, `doi:10.1007/s10992-007-9078-7`), **Conclusion** (p. 13):

> We do not know whether the redundancy of historic necessity that we have established for the CSTIT in Section \ref{sec:unsettling} transfers to the deliberative STIT.

## Verdict / Settlement

**Disproved (strict L15 complete countermodels + proof).** For every nonempty agent set $\mathsf{AGT}$ (finite with $|\mathsf{AGT}| \ge 2$, infinite, or $|\mathsf{AGT}| = 1$), historic necessity $\Box$ is **not** definable in the $\Box$-free deliberative STIT language $\mathcal{L}_{\mathsf{DSTIT}}^{-\Box}$ over $\text{BT}+\text{AC}$ models:

- [PROOF.md](PROOF.md) constructs two $\text{BT}+\text{AC}$ models $\mathcal{M}_1, \mathcal{M}_2$ on the **same** rooted, serial, NCUH-satisfying frame $\mathcal{F}$ (with $H = \{0,1\}^{\mathsf{AGT}}$, $|\mathit{Choice}_i^{w_0}| = 2$ for every agent $i$ when $|\mathsf{AGT}| \ge 2$, and $V_1(p) = \{(w_0,\hat{h}) : h(0) = h(1)\}$, $V_2(p) = \{(w_0,\hat{h}) : \hat{h} \in \mathit{Hist}\}$, $V_1(q) = V_2(q) = \emptyset$ for $q \neq p$; plus $H = \{0,1\}$ for $|\mathsf{AGT}| = 1$).
- **Lemma 1:** Every $\varphi \in \mathcal{L}_{\mathsf{DSTIT}}^{-\Box}$ satisfies $\llbracket [i\text{ dstit}]\varphi \rrbracket_1 = \llbracket [i\text{ dstit}]\varphi \rrbracket_2 = \emptyset$ and preserves the $4$-element Boolean algebra $\{\emptyset, E_0, E_1, \mathit{Hist}\}$ in $\mathcal{M}_1$ and $\{\emptyset, \mathit{Hist}\}$ in $\mathcal{M}_2$.
- **Theorem 1:** At $w_0/\hat{h}_0$ ($h_0 \equiv 0$), $\mathcal{M}_1$ and $\mathcal{M}_2$ agree on every $\varphi \in \mathcal{L}_{\mathsf{DSTIT}}^{-\Box}$ (even with arbitrary extra atoms $q_1, \ldots, q_m$), yet $\mathcal{M}_1, w_0/\hat{h}_0 \not\models \Box p$ while $\mathcal{M}_2, w_0/\hat{h}_0 \models \Box p$ (and similarly $[i\text{ cstit}]p$ separates them for every $i \in \mathsf{AGT}$). Thus no defining schema $\Box\varphi \leftrightarrow \delta(\varphi)$ with $\delta(\varphi) \in \mathcal{L}_{\mathsf{DSTIT}}^{-\Box}$ is valid in $\text{BT}+\text{AC}$.
- **Remark:** Even among abstract S5 modalities on $\mathcal{M}_1$, replacing $\Box$ with $\Box'$ induced by $\{E_1, E_0\}$ preserves $[i\text{ dstit}]$ on $\{\emptyset, E_0, E_1, \mathit{Hist}\}$ while flipping $\Box p$ at $w_0/\hat{h}_0$.
- [verify.py](verify.py) (pure stdlib `ast, sys`, zero floats, zero div/floordiv/mod/pow/shift/bitop, AST-self-audited, exit `0`, warning-free under `.venv/bin/python -B -W error -u`):
  - `ALL_CHECKS_PASSED AST_NODES=2748 AGENTS_TESTED=1,2,3,4 FORMULAS_N2_PQ=182 FORMULAS_N3_PQ=254 FORMULAS_N2_P3=1805`
  - `PROOF.md` SHA-256: `c6d1fd46c2d3cbdadc3cc926e029fa6249b18155d61fb49d1cd38b10087c3644`
  - `verify.py` SHA-256: `4680d0ecb8cc62a610af128e95fbe71393a461ba7122cf43bc5d29912d53829e`

## Gate 1 Novelty Receipt (`2026-12-28T19:17Z–19:20Z`)

- **`ls targets/`:** 0 matches for `balbiani`, `herzig`, `troquard`, `0704.3238`, `stit` (unrelated `3238` match is `porta-mana-1105.3238`).
- **`tools/novelty_grep.py`:** Scanned `"0704.3238" "balbiani" "dstit" "historic necessity"` across `watch/`; 0 lines across 1136 files.
- **`tools/isitsolved_watch.py query`:** `stit` -> 0 hits.
- **`tools/arxiv_fetch.py query`:** Only `0704.3238v1` itself (`total_results: 1`).
- **Crossref:** Confirmed `10.1007/s10992-007-9078-7` (*JPL* 2008, 55 citers). Fetched titles of 27 journal citing DOIs (2009–2025, incl. `10.1007/s11225-012-9445-4`, `10.1017/s1755020319000406`, `10.1007/s11229-020-02597-0`, `10.1007/s11225-020-09914-1`, `10.1007/s11225-025-10174-0`, `10.1007/s10992-025-09822-6`) — none claims undefinability of $\Box$ in `dstit`.
- **OpenCitations v2:** 52 citers (`2009–2025`) of `10.1007/s10992-007-9078-7` enumerated.
- **DataCite / Zenodo / GitHub:** `DC: 0` (`HTTP 200`), `ZN: 0`, `GH: 0`.
- **`search_web`:** 6 queries checking `"redundancy of historic necessity"`, `"deliberative STIT" "historic necessity" "superfluous"`, `"s10992-007-9078-7"`, Negri–Pavlović 2020/2021, Schwarzentruber 2012, Tamminga–Duijf–Van De Putte 2020, Herzig–Schwarzentruber 2008, Olkhovikov 2019 — 0 published resolutions found.
- **Residuals for Gate 2:** OpenAlex free daily cap exhausted until `04:40 UTC`; Semantic Scholar skipped/rate-limited; remaining 25 conference-chapter OCv2 citers and paywalled *JPL* 2008 PDF wording + full text of Schwarzentruber 2012 / Tamminga–Duijf–Van De Putte 2020 / Negri–Pavlović 2021 / Herzig–Schwarzentruber 2008 left to G2.
