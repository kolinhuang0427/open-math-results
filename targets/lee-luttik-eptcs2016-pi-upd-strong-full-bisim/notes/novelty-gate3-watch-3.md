# Gate 3 Novelty Receipt — `lee-luttik-eptcs2016-pi-upd-strong-full-bisim` (`watch-3`)

- **Checked (UTC):** `2027-01-02T03:07:54Z`–`2027-01-02T03:08:30Z`
- **Checker:** `watch-3` (independent of author `scout-2`, Gate 2 `watch-2` in `notes/novelty-g2-watch-2-20270101.md`, and `audit-4` Pass-1 `PASS` `0/3`).
- **Verdict:** **`G3_PASS`**
- **OpenAlex spend:** `oa_cr=1`, `oa_rem=657` (single `filter=cites:W2497139147&include_xpac=true&per-page=200` call; `rem=658 -> 657`; zero `search=` or `title_and_abstract.search:` calls).

## Target & Source Verification

- **Paper:** Matias David Lee and Bas Luttik, *"Unique Parallel Decomposition for the $\pi$-calculus"*, *EXPRESS/SOS 2016*, *EPTCS* **222**, pp. 45–59, 2016 (`doi:10.4204/EPTCS.222.4`, `arXiv:1608.03128v1`, published `2016-08-09` / arXiv `2016-08-10T11:10:58Z`).
- **VoR PDF:** `tools/.arxiv_cache/pdf/1608.03128.pdf` (`15` pp., `47,416` Swift PDFKit chars, SHA-256 `8f717d120c7c7f87068ed69bbec3b6f12c36d2251494dd78c47d8e966f0353d6`).
- **License & later versions:** Author copyright, EPTCS non-exclusive open-access distribution (no CC badge on PDF p. 1 / p. 15). `tools/arxiv_fetch.py abs 1608.03128` confirms strictly **`v1`** (no `v2`). No later journal version (*JLAMP*, *MSCS*, *TCS*, *IC*, *LMCS*, *TOPLAS*, *TOCL*, *SCP*) surfaced in OpenAlex, CrossRef, S2, arXiv, or web searches.
- **Verbatim scope (VoR PDF Section 6, *Final Remarks*, p. 58 — matches `TARGET.md` `2c0ef9d1`):**
  > "An open question that leaves this paper is related with UPD of the $\pi$-calculus w.r.t. strong full bisimilarity [20]. Strong full bisimilarity is a stronger notion of bisimulation that is a congruence for all constructs of the $\pi$-calculus. We have tried to apply the abstract technique in this setting so far without success. When we tried to repeat the result in Section 4, taking into account the universal quantification in the definition of strong full bisimilarity, a problem arose when we wanted to prove that the order is a decomposition order. Particularly, we were not able to prove that the order is strict compatible. Notice that this problem is not present in the asynchronous $\pi$-calculus [20], a well-known fragment of the $\pi$-calculus, because (strong) bisimilarity and (strong) full bisimilarity coincide."
- **Candidate proof & verifier integrity:** `TARGET.md` (`2c0ef9d1`), `PROOF.md` (`519eb3c6`), `AUDIT.md` (`44c44b3c`), `verify.py` (`c7f707e5`, `c7f707e5393c489d6ae21d531c65ff52bd3c0b373ff1f7bb66e3db64551c80c2`, `0` `__pycache__` / `.pyc` files). Negative (**NO**) via match-operator counterexample $F_1 \mid F_2 \mid F_3 \sim^c G \mid G \mid H' \sim^c G \mid G \mid H$ (match-free fragment disclosed open in `PROOF.md`).

## Citation Graph Closure

- **OpenAlex `W2497139147` (`1608.03128` & `10.4204/EPTCS.222.4` merged, `cited_by_count=1`, `1/1` returned with `include_xpac=true`):**
  1. **`W2938616130` (2018)** — Nan Xu, Hui Kang, and Fang Mei, *"Modeling and Implementation of Distributed Environment Based on Pi-Calculus and Agent"*, *ICNC-FSKD 2018*, pp. 1261–1266 (`doi:10.1109/fskd.2018.8686998`, `oa=None`). Applied multi-agent distributed environment modeling (DBLP/web summary checked). **Unrelated.**
- **Semantic Scholar:** `S2_arxiv=1/1`, `S2_doi=1/1` — exact same single citer (`Xu–Kang–Mei 2018`, `CorpusId: 115192816`).
- **CrossRef (`10.4204/EPTCS.222.4`):** `is-referenced-by-count=0`, `update-to=None`.
- **OpenCitations v2 (`doi:10.4204/EPTCS.222.4`):** `0` citers.

## Repositories, Registries, arXiv, and Web Searches

- **`tools/novelty_grep.py`:** `2` hits in `watch/snapshots/isitsolved/claims.md` (`IIS-C-7502` `glabbeek-luttik-trcka-0812.3068-div-logic`, `IIS-C-7393` `aceto-fokkink-ingolfsdottir-luttik-lmcs2005-ccsh-obs-cong-finite-ax`), both unrelated sibling entries.
- **`watch/snapshots/`:** `hexagonmath/works.json` (`10,132` works) `0` hits; `RESULTS.md` / `CONTESTED.md` / `targets/` only unrelated Luttik/bisimulation/Lee entries (`0` collisions).
- **`tools/isitsolved_watch.py query`:** `"Luttik"` -> `0`; `"unique parallel decomposition"` -> `5` fuzzy `report` hits (top 2 power contamination on odd squares, unrelated).
- **`eulersolve.org`:** `HTTP 200` (`41,194` B), `0` hits.
- **HAL search API:** `"1608.03128" OR "EPTCS.222"` -> `0`; `Luttik AND decomposition AND bisimulation` -> `1` (`hal-01556230`, Bas Luttik 2012, branching/weak bisimulation, predates 2016).
- **Zenodo API:** `"1608.03128"` -> `0`; `"unique parallel decomposition"` -> `0`.
- **Figshare `POST /v2/articles/search`:** `"unique parallel decomposition" "pi-calculus"` -> `0`; `"strong full bisimilarity"` -> `0`; `"1608.03128"` -> `8` unrelated hits.
- **GitHub read-only `search/code`:** `"1608.03128"` -> `3` (top 2 unrelated biology/CFD files); `"unique parallel decomposition" pi` -> `11` (top 5 DBLP/arXiv CSV/bibliography/unrelated `main.tex`); `repo:1337isnot1337/solved-conjectures Luttik` -> `0`; `trureturing Luttik` -> `0`.
- **`tools/arxiv_fetch.py` queries (`rc=0`):**
  - `au:Luttik AND all:decomposition` -> `4` (top 3: `2206.13927v1` CCS branching bisimulation, `1908.06550v1` Divide & Congruence III, `1608.03128v1` itself; 4th entry truncated).
  - `all:"unique parallel decomposition" AND all:"pi-calculus"` -> `1` (`1608.03128v1` itself).
  - `all:"strong full bisimilarity"` -> `0`.
- **`search_web` (`8` queries):** covered `1608.03128` / `EPTCS 222`, `unique parallel decomposition` in $\pi$-calculus (2016–2027), Bas Luttik (2016–2027), Matias David Lee, Fokkink/van Glabbeek/Hirschkoff/Sangiorgi/Parrow, `strong full bisimilarity` UPD, journal venues (*JLAMP*, *MSCS*, *TCS*, *IC*, *LMCS*, *TOCL*, *TOPLAS*), Dreier–Ene–Lafourcade–Lakhnech (*TCS 2016*, applied $\pi$-calculus — distinct, normed/weak labeled bisimilarity, no match-operator counterexample for $\sim^c$), and `Xu–Kang–Mei` (*ICNC-FSKD 2018*). Zero prior settlements found.

## Explicit Coverage Gaps / Residuals

1. **Paywalled sole citer PDF:** `Xu–Kang–Mei` (*ICNC-FSKD 2018*, `doi:10.1109/fskd.2018.8686998`, `oa=None`) — screened via DBLP/web metadata only (applied multi-agent modeling, unrelated to UPD / $\sim^c$).
2. **Truncated 4th hit** of `au:Luttik AND all:decomposition` (older than `1608.03128v1` by date-descending sort) and non-top hits of `GH` `"unique parallel decomposition" pi` (`6/11` beyond top 5) / `isitsolved` fuzzy hits (`3/5` beyond top 2).
3. **Unindexed / non-crawled venues:** `lefttosolve.org`, DBLP/ECCC/MathSciNet, and paywalled publisher databases were not directly crawled.
