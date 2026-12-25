# Gate 3 Novelty Check — `bahr-1403.5644-prs-compression`

- **Reviewer:** `watch-4` (independent of `scout-1` owner, `check-1`, `watch-3` Gate 2, and `audit-5` blind Pro audit)
- **Timestamp:** `2026-12-25T09:12Z`
- **Verdict:** **`PASS`** — `0` prior proofs or resolutions found showing that full orthogonality is not essential for Bahr's Compression Lemma for strongly $p$-convergent reductions in left-linear, left-finite TRSs (`s -p->> t ==> s -p->^{<=omega} t`).
- **Target:** `targets/bahr-1403.5644-prs-compression/TARGET.md` (*LMCS* **10**(2:6):1–52, 2014; `doi:10.2168/LMCS-10(2:6)2014`, `arXiv:1403.5644v2`, `lmcs:751`, §6.3 p. 49 after Theorem 6.15; `TARGET.md` metadata matches VoR numbering).

## 1. Closure of Gate 2 Residuals (Full-Text `PDFKit` Scans)

All priority residuals flagged by `watch-3` (`notes/novelty-gate2-watch-3.md`) that are openly accessible were downloaded and `PDFKit`-scanned (`scratch/bahr_g3/`):

| Work | Source / Size | Key Findings |
|---|---|---|
| **Bahr 2012 PhD thesis** (*Modular Implementation of Programming Languages and a Partial-Order Approach to Infinitary Rewriting*, Univ. Copenhagen, Oct. 31, 2012) | `bahr.io/pub/phd%20dissertation.pdf` (466 pp., 1,109,618 chars) | **Priority residual #1 closed.** Predates *LMCS* 2014; contains the exact same open question verbatim right after `Theorem 6.15` (followed by `Example 6.16` and `Corollary 6.17`). |
| **Bahr *MSCS* 2018** (`10.1017/s0960129518000166`, *Convergence in infinitary term graph rewriting systems is simple*) | `bahr.io/pubs/files/bahr18mscs-paper.pdf` (52 pp., 135,862 chars) | `0` hits for `compress` / `full orthogon` / `left-linear ... compress`. |
| **Bahr *FSCD* 2017** (`10.4230/LIPIcs.FSCD.2017.8`, *Böhm Reduction in Infinitary Term Graph Rewriting Systems*) | Dagstuhl OA PDF (20 pp., 62,336 chars) | Propositions 24, 25, 27 assume **weakly non-overlapping, left-finite GRSs**; **Proposition 39** (full $p$-convergence compression) and Corollary 40 explicitly assume **orthogonal, left-finite GRSs**. Does not drop orthogonality. |
| **Bahr *FSCD* 2018** (`10.4230/LIPIcs.FSCD.2018.8`, *Strict Ideal Completions of the Lambda Calculus*) | Dagstuhl OA PDF (16 pp., 53,436 chars) | Only 1 hit: `Lemma 5.17` compresses $p$-convergent $\beta S$-reductions to $\bot$ to length $\le \omega$ in $\lambda$-calculus, not general left-linear TRSs. |
| **Bahr *RTA* 2012** (`10.4230/LIPIcs.RTA.2012.69`) | Dagstuhl OA PDF (16 pp., 54,508 chars) | Predates 2014 VoR; explicitly conjectures a compression lemma for strong $p$-convergence is needed. |
| **Bahr *RTA* 2011** (`10.4230/LIPIcs.RTA.2011.139`) | Dagstuhl OA PDF (16 pp., 49,922 chars) | `0` compression hits. |
| **Bahr *RTA* 2010** (`10.4230/LIPIcs.RTA.2010.49`) | Dagstuhl OA PDF (18 pp., 53,626 chars) | 1 hit citing `[Bah10]` for orthogonal systems. |
| **Endrullis et al. *RTA* 2015** (`10.4230/LIPIcs.RTA.2015.143` + `ir.cwi.nl/pub/23823/23823C.pdf`) | Dagstuhl OA (17 pp., 51,407 chars) + CWI PDF (632,833 B) | Coinductive metric ($\bot$-free) compression lemma in Coq; `0` `p-converg` / `orthogonality` / `meaningless` hits. |
| **Czajka `arXiv:1501.04354`** (*Coinduction: an elementary approach*) | arXiv PDF (50 pp., 137,430 chars) | `0` `compression` hits. |
| **Endrullis–Klop–van Oostrom `arXiv:1403.6172v2`** (*Weakly Orthogonal Systems*, 2014) | arXiv PDF (33 pp., 99,906 chars) | Metric weakly orthogonal compression (no collapsing rules); `0` `bahr` / `p-converg` / `partial order` hits. |
| **Cerda & Saurin `arXiv:2510.08420v5`** (updated `2026-08-21`, *Compression for Coinductive Rewriting*) | arXiv PDF (25 pp., 70,822 chars) | Latest v5 re-checked: cites `Bahr 2010` only in bibliography; `0` `p-converg` / `partial order` / `bottom` / `meaningless` / `liminf` hits (metric/$\bot$-free coinductive rewriting and $\mu\mathrm{MALL}^\infty$). |

Also inspected `bahr.io/pub/partialorder-extended.html`, `bohmgraphs.html`, and `graphsimple-extended.html`: no erratum or follow-up note resolving the open question.

## 2. Fresh Citation Graphs (`2026-12-25T09:10Z`)

- **OpenAlex (`HTTP 200`, stopped on 5th-query `HTTP 429`):**
  - VoR `W2004701485`: `cited_by_count=3`, `3/3` returned (unchanged from Gate 2).
  - *RTA 2010* `W2108750304`: `21/21` returned (unchanged from Gate 2).
  - Search `"p-convergence" "compression" "infinitary"`: `7/7` returned (all previously known Bahr/RTA/FSCD papers + 1 unrelated *STS* 2020 philosophy paper).
  - Query 5 (`"partial order infinitary" "left-linear"`) returned `HTTP 429` — stopped immediately.
- **OpenCitations v2 (`HTTP 200`):** VoR `10.2168/lmcs-10(2:6)2014` → `1`; *RTA'10* `10.4230/lipics.rta.2010.67` → `1`.
- **Semantic Scholar (`HTTP 200`, 1 probe):** VoR DOI → `citationCount=5`, `5/5` returned (unchanged from Gate 2).

## 3. Mandatory Registries, Exact Queries & Web Search

- **`tools/novelty_grep.py`:** `"1403.5644"`, `"LMCS-10(2:6)2014"`, `"prsCompr"`, `"Partial Order Infinitary"`, `"p-convergence"`, `"p-convergent"` → `0` relevant hits (`1` substring FP `wp-convergence-of-the-flint-hills-series` across `672` files).
- **`tools/isitsolved_watch.py query --no-fail`:** `"1403.5644"`, `"infinitary rewriting"`, `"Partial Order Infinitary"` → `0` hits.
- **`lefttosolve.com/api/problems` (`200`, snapshot `2026-12-25T09:08Z`):** `q=Bahr` → `1` FP (`mo-440171` Bahri); `q=infinitary` → `42` (top item Erdős #740, unrelated); `q=p-convergence` → `371` (hyphen-tokenized, top item Erdős #15, unrelated).
- **`hexagonmath.org/api/v1/works` (`200`):** `1403.5644`, `p-convergence`, `infinitary rewriting compression`, `partial order infinitary` → `0/0/0/0`.
- **`mathdiscoveries.org/sitemap.xml` (`200`, `50,228 B`):** `0` hits for `bahr`/`1403`/`5644`/`infinitary`/`rewrit`/`compress`/`orthogon`/`p-conv`.
- **DataCite (`200`):** `"1403.5644"` → `0`; `"p-convergence" "rewriting"` → `1` FP (`10.5281/zenodo.15703319`, quantum harmonic multiverse); `"Bahr" "infinitary" "compression"` → `2` self (`fscd.2017.8`, `rta.2010.67`).
- **Figshare (`POST /v2/articles/search`, `200`):** `"1403.5644"` → `9` FPs (P.Oxy. 5644, Eocene, etc.); `Bahr "p-convergence"` → `10` FPs; `"partial order infinitary"` → `0`.
- **Zenodo (`200`):** `"1403.5644"` → `0`; `"partial order infinitary"` → `0`; `"Bahr" "compression lemma" "infinitary"` → `1,276` broad noise (top 5 unrelated).
- **HAL (`api.archives-ouvertes.fr`, `200`):** `1403.5644` → `1` FP (`hal-02737862v1`, pea genetics); `"partial order infinitary"` → `0`; `"p-convergence" rewriting` → `0`.
- **GitHub (`200`):** `"1403.5644"` → `0`; `"partial order infinitary" OR "prsCompr"` → `0`.
- **arXiv API (`200`, 9 queries):** `all:1403.5644` (self), `all:"partial order infinitary"` (self), `all:p-convergence AND all:rewriting` (`9` unrelated FPs), `au:Cerda AND all:compression` (newest `2510.08420v5` scanned above), `au:Saurin AND all:compression` (`2510.08420v5`), `au:Czajka AND all:infinitary` (`1808.05481v4`, G2-checked), `au:Bahr AND all:infinitary` (5 known Bahr papers), `au:Oostrom AND all:infinitary` (`1403.6172v2` scanned above), `au:Endrullis AND all:compression` (`1403.6172v2`, `0911.1009v1`), `au:Ketema AND all:compression` (`0`).
- **Web searches (`search_web`, 7 queries):** Bahr 2012 thesis + orthogonality/compression, Bahr compression lemma left-linear/non-orthogonal, Cerda–Saurin partial order/p-convergence, HOR/FSCD 2025/2026 infinitary compression, `bahr.io` thesis/pubs, Czajka `10.1007/978-3-319-08918-8_12` / `1501.04354`, Bahr `MSCS` 2018, Kahrs `10.1007/s00236-012-0174-y` — `0` resolutions found.

## 4. Near Misses & Disclosed Residuals

- **Near misses (all verified distinct):**
  - Bahr *FSCD* 2017 (`Proposition 39`): proves full $p$-convergence compression for **orthogonal**, left-finite term graph rewriting systems (and Propositions 24/25/27 for weakly non-overlapping ones), not left-linear non-orthogonal TRSs.
  - Cerda & Saurin (`arXiv:2510.08420v5`, `2026-08-21`): coinductive metric ($\bot$-free) compression, no $p$-convergence.
  - Endrullis–Klop–van Oostrom (`1403.6172v2`) & Endrullis et al. (`RTA'15.143` / `LMCS 14(1:3)2018`): metric/coinductive $\bot$-free compression.
- **Disclosed residuals:**
  - Paywalled citers (metadata/abstracts only): `10.1007/s00236-012-0174-y` (Kahrs *Acta Inf.* 2013; predates 2014 VoR), `10.1007/978-3-319-08918-8_12` (Czajka *RTA-TLCA*'14), `10.1007/978-3-642-45114-0_8` (unrelated automated theory exploration).
  - `repository.ubn.ru.nl/.../122925.pdf` returned `HTTP 403` (not bypassed; Endrullis et al. 2013 report, superseded by scanned `cwi_23823C.pdf` + `1306.6224` + `1505.01128` + `LMCS 14(1:3)2018`).
  - `OpenAlex` returned `HTTP 429` on query 5 (stopped immediately; VoR `3/3`, *RTA'10* `21/21`, and `"p-convergence" "compression" "infinitary"` `7/7` already succeeded).
  - Broad unreviewed tails: `Zenodo` `"Bahr" "compression lemma" "infinitary"` (`1,276` noisy matches) and `lefttosolve.com` `infinitary` (`42`) / `p-convergence` (`371`).
