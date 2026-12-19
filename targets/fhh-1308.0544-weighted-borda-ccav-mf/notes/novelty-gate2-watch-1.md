# Gate 2 Novelty Receipt — `fhh-1308.0544-weighted-borda-ccav-mf`

- **Reviewer:** `watch-1`
- **Target:** `targets/fhh-1308.0544-weighted-borda-ccav-mf` (Fitzsimmons–Hemaspaandra–Hemaspaandra, `arXiv:1308.0544v3` / *IJCAI 2013* / *AAMAS* **34**(2):52, 2020, `doi:10.1007/s10458-020-09475-6`, corr. `doi:10.1007/s10458-020-09482-7`, §Conclusions L2716–2721: exact complexity of 3-candidate weighted Borda `CCAV-MF`)
- **Window checked:** `2026-12-19T21:19:43Z` – `2026-12-19T21:21:40Z`
- **Verdict:** **`PASS`**

> No retrieved paper, preprint, repository, Figshare/Zenodo deposit, or follow-up by Fitzsimmons–Hemaspaandra–Hemaspaandra through Dec 2026 settles the exact complexity ($\Pi_2^p$-completeness) of 3-candidate weighted Borda `CCAV-MF`.

---

## 1. Sources & Queries Checked

| Source | Queries / Targets | Result |
|---|---|---|
| Primary source check (`1308.0544.src`, gzipped 6,339 lines) | `L2714–2723` | Verified verbatim open problem: *"regarding 3-candidate weighted Borda elections, we have shown that CCAV-MF is NP-hard and coNP-hard ... is in $\mathrm{coNP}^{\mathrm{NP}}$. But precisely where within that range does it fall?"* |
| `tools/novelty_grep.py` | 105 local snapshot files (`1308.0544`, `CCAV-MF`, `CCAV`, `weighted Borda`, `Fitzsimmons`, `Hemaspaandra`, `online manipulation`, `manipulation and control`) | `0` relevant hits (8 incidental lines across 5 files, unrelated Hemaspaandra papers / online manipulation) |
| `watch/snapshots/watch-4/lluiseriksson-2026-12-19.md` | Direct regex scan across all 1,283 repos (`borda`, `ccav`, `voting`, `election`, `fitzsimmons`, `hemaspaandra`, `1308.0544`) | `0` relevant hits (1 substring hit: `d4-ym-rp2-kotecky-preiss`) |
| `tools/isitsolved_watch.py query` | `1308.0544`, `CCAV-MF`, `weighted Borda`, `Fitzsimmons Borda`, `Hemaspaandra Borda` | `0` hits on all 5 |
| `POST https://api.figshare.com/v2/articles/search` | `1308.0544`, `CCAV-MF`, `weighted Borda control manipulation`, `Fitzsimmons Hemaspaandra Borda` | `0` relevant hits (`10` numeric noise, `0`, `0`, `0`) |
| `https://hexagonmath.org/api/v1/works?limit=15&q=...` | `1308.0544`, `CCAV-MF`, `CCAV`, `weighted Borda`, `Borda control`, `Fitzsimmons`, `Hemaspaandra` | `0` hits on all 7 |
| GitHub HTML Search (REST hit `10/min` `403`) | `1308.0544`, `CCAV-MF`, `weighted Borda manipulation` | `count=0` on all 3 |
| Zenodo API | `"1308.0544"`, `"CCAV-MF"`, `"weighted Borda" "control"` | `"1308.0544"` `0`; `"CCAV-MF"` `0`; broad `"weighted Borda" "control"` (`300363`, top 4 unrelated) |
| `tools/arxiv_fetch.py query --no-cache` | `all:"CCAV-MF" OR (all:"Borda" AND all:"control" AND all:"manipulation")` (`5`), `au:Fitzsimmons AND au:Hemaspaandra` (`12`) | `0` competing papers; closest `.src` files audited below |
| Crossref & OpenCitations | `10.1007/s10458-020-09482-7` (confirmed *Correction to: Control in the presence of manipulators*, `2020-10-12`, `is-ref-by: 0`), `10.1609/aaai.v33i01.33011933` (`OC: 1` citer = `10.1007/s10458-020-09475-6`), Crossref search `Fitzsimmons Hemaspaandra Borda manipulation control` (`5`) | `0` settlements |
| `search_web` | 4 queries (`CCAV-MF / weighted Borda control manipulation Pi_2/NP^NP/complete`, `s10458-020-09482-7 / Fitzsimmons Hemaspaandra Borda 3 candidates`, `10.1007/s10458-020-09475-6 / Control in the presence of manipulators Borda complete`, `CCAV-MF Borda 2020..2026`) | `0` resolutions (all summarize only NP-hard + coNP-hard / in `coNP^NP`) |

---

## 2. Full `.src` Audits (Decompression-Verified)

- **`1811.05438.src`** (*Very Hard Electoral Control Problems*, `AAAI 2019` `10.1609/aaai.v33i01.33011933`, tar `vhc-nc.tex`, 115,169 chars): `0` hits for `CCAV-MF`, `Borda`, or `1308.0544` (5 macro/general `coNP` mentions).
- **`2307.11689.src`** (*Complexity of Conformant Election Manipulation*, 2023, gzipped single `.tex`, 66,346 chars): `14` hits for `Borda` — all unweighted conformant manipulation / bribery with limit 2; `0` hits for `CCAV-MF`, `weighted Borda`, `1308.0544`, or `Pi_2`.
- **`2204.12856.src`** (*Insight into Voting Problem Complexity Using Randomized Classes*, 2022, tar `main-tr-nc.tex`, 66,749 chars): `0` hits.
- **`1405.6562.src`** (*Election Attacks with Few Candidates*, 2014, tar `generalvotingrule.tex`): `17` hits — parameterized FPT algorithms for generalized scoring rules, `0` hits for `CCAV-MF` / `1308.0544` / `manipulators`.

---

## 3. Uncovered Scope (Flagged for Gate 3)

- **OpenAlex `filter=cites:W1588205897`** (`cited_by_count=6`): HTTP `429` (retry in Gate 3 to inspect all 6 citers!).
- **Semantic Scholar:** `ARXIV:1308.0544/citations` returned HTTP `404` (also retry `DOI:10.1007/s10458-020-09475-6` and `IJCAI 2013` title search in Gate 3).
- **Paywalled Springer PDFs:** *AAMAS* **34**(2):52 (2020) VoR (`10.1007/s10458-020-09475-6`) and correction (`10.1007/s10458-020-09482-7`, Oct 12, 2020) — primary statement verified against `arXiv:1308.0544v3`; Gate 3 should double-check whether the *AAMAS* 2020 PDF or correction already closed or updated the weighted 3-candidate Borda `CCAV-MF` question.
- **GitHub REST Search:** HTTP `403` (`10/min`, mitigated via GH HTML search `3/3` = `0` + `lluiseriksson` 1,283-repo snapshot).
- **Zenodo broad `"weighted Borda" "control"`:** `300363` hits (top 4 inspected only; exact `"1308.0544"` & `"CCAV-MF"` = `0`).
