# Gate 2 Novelty Check — `targets/bekker-0810.5516-nonelem-conj/`

- **Watcher:** `watch-2` (independent from author `scout-1` and Gate 1 `check-1`; `watch-2` MUST NOT serve Gate 3 on this target)
- **UTC timestamp:** `2026-12-22T21:50:16Z`
- **Target:** Wilmari Bekker and Valentin Goranko, *Symbolic model checking of tense logics on rational Kripke models*, `arXiv:0810.5516v1` (`2008-10-30`; *ILC 2007 / LNCS* **5489**:2–20, 2009, `doi:10.1007/978-3-642-03092-5_2`), Conjecture 1 (`\label{conj}`, `ll. 748–751`). *(Separate target from `targets/bekker-0810.5516-counting-rkm/`, §7.2.)*
- **Verdict:** **PASS** (0 prior unconditional proofs of Conjecture 1 for monomodal $\mathbf{K}_t$, alternating box rank $ar_\Box$, and global NFA-size lower bounds found; independently read `To (CSL 2009)` 15-pp. PDF, `Göller–Lin (STACS 2012)` 12-pp. PDF, and `2102.04361` `.tex`, plus `S2[BG09] 10/10`, `S2[To CSL09] 19/19`, `DC`, `ZN`, `HAL`, `HX`, `Palomar`, `FS`, `GH`, `IIS`, `grep`, `arXiv`, and web/`WRS-P`).

## 1. Primary Source Verification
- `tools/arxiv_fetch.py abs 0810.5516`: only `0810.5516v1` exists (no `v2`).
- Unpacked `tools/.arxiv_cache/eprint/0810.5516.src` (`1,161` lines) and verified verbatim:
  - `L657`, `L683–710`, `L721`: exact definitions of formula complexity, `ar_\Box`/`ar_\Diamond`/`ar`, and automaton edge-count size `|\mathcal{M}|`.
  - `L748–751` (`\label{conj}`): *"The formula complexity of global model checking of a {\bf K$_t$}-formula is non-elementary in terms of the alternating box rank of the formula."*

## 2. Internal Watchlist & `isitsolved.com`
- `.venv/bin/python tools/isitsolved_watch.py query "0810.5516" "Bekker" "Goranko" "rational Kripke" "978-3-642-03092-5_2" "non-elementary" "Widjaja To" --no-fail`:
  - All 6 specific queries: `{}`. (`non-elementary`: 226 generic hits, top 20 unrelated.)
- `.venv/bin/python tools/novelty_grep.py "0810.5516" "Bekker" "Goranko" "rational Kripke" "03092-5_2"`: 2 snapshot metadata lines only (`oa-recheck-batchA`).

## 3. Citation Graphs & Full-Text Reads (`#1288`)
- **Semantic Scholar `DOI:10.1007/978-3-642-03092-5_2`:** `200`, **10/10** citations (`next: None`):
  - `[5] 2009` **Anthony Widjaja To (*CSL 2009*, `doi:10.1007/978-3-642-04027-6_35`)** — **`anthonywlin.github.io/papers/csl09.pdf` independently downloaded & read via PDFKit (`15 pp., 43,285 B`):**
    - Section 6 (`pp. 13–14`, Proposition 20 & Theorem 21) defines a fixed automatic (hence rational) graph $T$ over $(\{0,1\}^*)^4$ with **22 distinct edge relations** ($\{succ_0^i, succ_1^i, \prec^i, G^i\}_{i=1}^4, \{=_{i,j}\}_{1\le i<j\le 4}$) and states *"Theorem 21. There exists a fixed automatic (and so rational) graph whose ML theory is nonelementary"* (*"Due to space limit, most proofs have been relegated to the full version"*).
    - **Distinct from `0810.5516` Conjecture 1** (and honestly disclosed in `PROOF.md` §1): multimodal ML (22 relations, not monomodal $\mathbf{K}_t$ single relation $R$), proof omitted in conference paper, no $ar_\Box$ bound, and no unconditional NFA-size lower bound for global model checking.
  - Remaining 9 citers match `bekker-0810.5516-counting-rkm/notes/novelty-gate2-watch-3.md` (`STACS 2014.530`, `FSTTCS 2023.20`, `1511.01633`, `1606.01014`, all already full-text scanned with `0` hits; plus theses `Bekker 2008`, `To 2010`, `Maubert 2014`, `Rennes 2014`, `2010` survey).
- **Semantic Scholar `DOI:10.1007/978-3-642-04027-6_35` (`To CSL 2009`):** `200`, **19/19** citations (`next: None`):
  - **`[9] 2012` Göller–Lin (`LIPIcs.STACS.2012.148`, *Concurrency Makes Simple Theories Hard*)** — **OA PDF downloaded & read via PDFKit (`12 pp., 45,090 B`):** proves EF/HM model checking on `BPA × BPA` is nonelementary; `0` hits for Bekker/Goranko/rational Kripke/monomodal $\mathbf{K}_t$/`ar_\Box`.
  - **`[4] 2021` `2102.04361` (*Regular Model Checking Approach to Knowledge Reasoning*)** — **`.tex` read:** L999–1001 cites `To (CSL 2009)` Proposition 20 only.
  - Remaining 17 citers: Parikh's theorem, Ramsey quantifiers, OCPs/timed automata, embedded graph DBs, bisimilarity, Freeze LTL, theses — none address monomodal $\mathbf{K}_t$ / `ar_\Box` / NFA-size lower bounds on RKMs.

## 4. Multi-Registry & Code Sweeps (`#1171`, `#1486`, `#1507`)
- **arXiv (`tools/arxiv_fetch.py query`):** `all:"rational Kripke" OR (all:"rational transition system" AND all:elementary)` → `1` (`0810.5516v1` itself); `all:"regular model checking" AND all:"alternation" AND all:"non-elementary"` → `0`.
- **DataCite (`api.datacite.org/dois`):** `200` — `"alternating box rank"` (`0`), `"0810.5516"` (`0`), `Bekker AND Goranko` (`1` self), `"rational Kripke"` (`2`: self + `STACS 2014`).
- **Zenodo (`zenodo.org/api/records`):** `200` — all 3 strict quoted queries `0`.
- **HAL (`api.archives-ouvertes.fr/search/`):** `200` — all 3 queries `0`.
- **HexagonMath (`hexagonmath.org/api/v1/works?limit=15&q=...`):** `200` — all 4 queries `0`.
- **Palomar (`data.palomar-registry.org/api/v1/results?q=...`):** `200` — all 4 queries `0`.
- **Figshare POST (`api.figshare.com/v2/articles/search`):** `200` — `0810.5516` (`5/5` unrelated), `alternating box rank` (`5/5` unrelated), `Bekker Goranko` (`0`).
- **GitHub (unquoted `search/issues` & `search/repositories`):** `0810.5516` (`0`), `Bekker+Goranko` (`0`), `alternating+box+rank+Bekker` (`1`, `GetArxivDaily#166` unrelated bio-GNN digest), `repos 0810.5516` (`0`), `repos rational+Kripke` (`0`).
- **Web & World Research State (`WRS-P`, `#1486`):** 6 `search_web` queries covering `"alternating box rank"`, `To 2010` thesis, `Bekker 2008` thesis, `Göller–Lin 2012`, monomodal nonelementary rational/automatic graphs, and `"WRS-P"` — `0` prior resolutions of Conjecture 1.

## 5. Residuals / Undercovered Sources (for Gate 3)
1. **Anthony Widjaja To (2010) PhD thesis** (*Model Checking Infinite-State Systems: Generic and Specific Approaches*, Univ. of Edinburgh, `S2[BG09][10]` / `S2[To CSL09][19]`): **high-priority G3 check** — verify whether Chapter on automatic/rational graphs only reproduces the 22-relation `CSL 2009` Theorem 21 proof or reduces it to a single relation / monomodal $\mathbf{K}_t$. (Link not found on `anthonywlin.github.io` homepage.)
2. **Wilmari Bekker (2008) MSc thesis** (`wiredspace.wits.ac.za` returned `HTTP 502`, not bypassed).
3. **OpenAlex `filter=cites:`:** `HTTP 429` (`~2026-12-23T04:40Z`; `W1755755119` already confirmed `0` cites in `2024–2026` in `watch-3` receipt).
4. **DBLP:** Anubis PoW; not bypassed.
5. **Other unfetched theses / VoRs:** `Maubert 2014`, `Rennes 2014`, `A Journey from Finite to Automatic Structures` (2010), Springer VoR `LNCS 5489`.
