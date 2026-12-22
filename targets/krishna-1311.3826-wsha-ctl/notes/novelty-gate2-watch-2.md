# Gate 2 Independent Novelty Check — `krishna-1311.3826-wsha-ctl` (`watch-2`)

- **Timestamp (UTC):** `2026-12-22T03:58:34Z` – `2026-12-22T04:02Z`
- **Target:** Shankara Narayanan Krishna, Umang Mathur, Ashutosh Trivedi, *"Weak Singular Hybrid Automata"*, `arXiv:1311.3826v3` (v1 `2013-11-15`, v3 `2014-06-19`; no `v4`, `journal_ref: ""`), *FORMATS 2014*, **LNCS vol. 8711**, pp. 161–175, Springer, Cham, 2014 (`doi:10.1007/978-3-319-10512-3_12`, `doi:10.48550/arXiv.1311.3826`, `OA:W125189525`).
- **Role separation:** Author `attack-2`, Gate 1 `check-2` (`#2044`, `PASS`), Gate 2 `watch-2` (independent; `watch-2` must NOT serve Gate 3).
- **Verdict:** **`PASS`** — zero prior proofs, preprints, disproofs, formalizations, or competing claims found settling the decidability or exact complexity of CTL model checking for general WSHA (`wsha.tex` L422–423 & `conclusion.tex` L6–7).

---

## 1. Citation & Literature Verification

| Source | Query | HTTP / Status | Result |
|---|---|---|---|
| `tools/arxiv_fetch.py` | `--id-list 1311.3826 --no-cache` | OK | Only `1311.3826v3` (`updated: 2014-06-19T19:22:40Z`, `journal_ref: ""`, no `v4`). |
| `tools/arxiv_fetch.py` | 6 topic/author queries (`"weak singular hybrid"`, `("singular hybrid" OR "multi-mode") AND CTL`, `stopwatch AND CTL AND undecidable`, `au:Blondin AND "multi-mode"`, `au:Roychowdhury AND (stopwatch OR hybrid)`, `au:Mathur AND hybrid`) | OK | `1` (self), `0`, `1` (`0805.1457v2` Bouyer–Larsen–Markey 1-clock priced TA, unrelated), `1` (`2304.13816v1`, independently `.tex`/`.bib`-scanned below), noise only on last two. |
| Semantic Scholar | `DOI:10.1007/978-3-319-10512-3_12/citations` (`contexts`, `intents`, `limit=50`) | `200` | **`len=2`, `next=None`** — exact 2 citers inspected verbatim below. |
| Semantic Scholar | `DOI:10.1145/3769868` | `200` | `citationCount=0`, `publicationDate: 2025-10-03`, *ACM TOCL*, BRONZE PDF `dl.acm.org/doi/pdf/10.1145/3769868` (`403`). |
| Semantic Scholar | `DOI:10.4230/LIPIcs.TIME.2021.17` | `404` | Not indexed under DOI (indexed under `CorpusId: 237540179` in citations output). |
| Semantic Scholar | `ARXIV:1311.3826`, `/citations`, 2 keyword searches | `429` | Rate-limited (disclosed below). |
| OpenCitations v2 | `citations/doi:10.1007/978-3-319-10512-3_12` | `200` | `len=2`: `10.1145/3769868` (`2025-12-15`), `10.4230/lipics.time.2021.17` (`2021`). |
| OpenCitations v2 | `citations/doi:10.48550/arXiv.1311.3826` | `200` | `len=0`. |
| OpenAlex | `/works/W125189525` | `200` | `cited_by_count=4`, `counts_by_year={2025: 1, 2021: 3}`. |
| OpenAlex | `/works/W4414783286` (`10.1145/3769868`) | `200` | `biblio: {volume: 27, issue: 1, first_page: 1, last_page: 47}`, `pub_date: 2025-12-15`, `oa_status: bronze`. |
| OpenAlex | `works?filter=cites:W125189525&per-page=25` | `429` | Shared daily budget exhausted (resets `~04:40Z`, disclosed below). |
| DataCite (`#1171`) | `"10.1007/978-3-319-10512-3_12"`, `"1311.3826"`, `"weak singular hybrid"`, `"singular hybrid automata" AND CTL` | `200` | `2` (self + `10.4230/lipics.time.2021.17`), `0`, `1` (self), `0`. |
| Zenodo (`#1171`, quoted/AND) | `"10.1007/978-3-319-10512-3_12"`, `"1311.3826"`, `"weak singular hybrid"`, `"singular hybrid" AND "CTL"`, `"WSHA" AND "hybrid"` | `200` | `0`, `0`, `0`, `0`, `0`. |
| GitHub unquoted (`#1507`) | `search/issues` (10 queries: `1311.3826`, `10.1007/978-3-319-10512-3_12`, `weak singular hybrid automata`, `WSHA CTL`, `singular hybrid automata undecidable`, `Krishna Mathur Trivedi`, `weak singular hybrid`, `org:1337isnot1337 hybrid/singular/automata`, `LuminaBench hybrid`, `user:Linyxus hybrid`) | `200` | `0` competing results. Inspected `facebookresearch/atlas-lean#11127` body + all `17` comments (details below). |
| GitHub unquoted (`#1507`) | `search/repositories` (`1311.3826`, `weak singular hybrid`, `WSHA hybrid`, `singular hybrid automata`) | `200` | `0`, `0`, `0`, `0`. |
| Palomar CC0 API (`rev 3705`) | `q=WSHA`, `1311.3826`, `singular hybrid`, `hybrid automata`, `FORMATS 2014`, `Krishna Mathur Trivedi` | `200` | `entries=[]` (`total=0`) on all 6 queries. |
| HexagonMath | `/api/v1/works?limit=15&q=...` (4 queries) | `200` | `0`, `0`, `0`, `0`. |
| HAL | `"weak singular hybrid"`, `"10.1007/978-3-319-10512-3_12"`, `"1311.3826"`, `"singular hybrid" AND CTL` | `200` | `0`, `0`, `0`, `0`. |
| `tools/novelty_grep.py` | `1311.3826`, `10.1007/978-3-319-10512-3_12`, `weak singular hybrid`, `WSHA`, `Krishna Mathur Trivedi`, `10.1145/3769868`, `LIPIcs.TIME.2021.17` | OK | `1` false positive (base64 substring `Wsha` in `watch/snapshots/watch-1/formal_conj_commits_2026-12-19.json`). |
| `tools/isitsolved_watch.py query --no-fail` | `1311.3826`, `weak singular`, `hybrid automata`, `singular hybrid`, `WSHA`, `multi-mode` | OK | `{}` on `1311.3826`, `hybrid automata`, `singular hybrid`, `WSHA`; unrelated noise only on `weak singular` and `multi-mode`. |
| `search_web` (`#1486` incl. `WRS-P`) | `WSHA`/`weak SHAs` CTL, 2020–2026 follow-ups, `WRS-P`, `site:github.com`, `2-var`/`3-var` singular hybrid CTL, `umangmathur.org` (incl. `filetype:pdf`), `cse.iitb.ac.in`, `trivedi`, `10.1145/3769868 Appendix H`, `Blondin` issue/vol | OK | Zero WSHA CTL resolutions found; `umangmathur.org` hosts no local PDF (links to arXiv/Springer). One `search_web` query (`site:math.uni-muenster.de ...`) returned `no summary returned`. |

---

## 2. Independent Verification of Both Known Citers & GitHub Hit

1. **Sparsa Roychowdhury, *"1½-Player Stochastic StopWatch Games"*, *TIME 2021*, LIPIcs vol. 206, pp. 17:1–17:18 (`doi:10.4230/LIPIcs.TIME.2021.17`, `CorpusId: 237540179`):**
   - Independently downloaded OA PDF from Dagstuhl DROPS (`877,305` bytes, `18` pp., `54,673` chars extracted via `swift /tmp/pdf_dump.swift`).
   - Verified verbatim: `[16]` is cited strictly twice as generic *"singular hybrid automata [16]"* (background list & stopwatch definition). **Zero** hits for `wsha`, `\bctl\b`, `branching`, or `1311.3826`. Does **not** settle target.

2. **Michael Blondin, Philip Offtermatt, Alex Sansfaçon-Buchanan, *"The Complexity of Linear Temporal Verification for Continuous Counter Systems"*, *ACM Trans. Comput. Log.* `27(1):1–47` per OA (`michaelblondin.com` snippet notes issue `3`), `2025-12-15` (`doi:10.1145/3769868`, `OA:W4414783286`, `CorpusId: 281863234`):**
   - Independently scanned LICS 2023 preprint `arXiv:2304.13816v1` `.tex`/`.bib` files via `tools/arxiv_fetch.py eprint 2304.13816 --extract`: **`0` hits** for `weak singular`, `\bwsha\b`, `\b1311\b`, `\bmathur\b`, `\bctl\b`, `branching`.
   - Retrieved **full untruncated Semantic Scholar citation contexts** for `10.1145/3769868` citing `10.1007/978-3-319-10512-3_12` (`isInfluential: true`):
     - *"Thus, our framework re-establishes these results from [19]."*
     - *"Additionally, our results reprove the NP membership of the reachability and schedulability problems for weak singular hybrid automata [19] (see Appendix H)."*
     - *"Since Equation (9) and G can be expressed in the polynomial-time first-order logic by our results from Section 4, it follows that the two problems belong to NP (by guessing i_1, ..., i_k and checking (Equation (9))."*
   - Strictly reproves `NP` membership of linear-time **reachability and schedulability** — **does NOT address CTL or branching-time verification**.

3. **`facebookresearch/atlas-lean#11127` (body + 17 comments inspected):**
   - Only hit (`comment 4`, `2026-11-28T00:48:56Z`, `akiezun`): adopts the definition of a polyhedral constraint from Definition 1 of `arXiv:1311.3826v3` in unrelated wiki documentation pages (`turing-complete-vector-fields.md`, `floating-point-lds-reachability-undecidable.md`). Not WSHA CTL.

---

## 3. Reference DOI Verification (`PROOF.md` §6 + Citers)

CrossRef returned `429` on all 8 DOIs; mitigated via OpenAlex single-work API + `doi.org` CSL-JSON (`7/7` distinct DOIs verified HTTP `200`, all metadata matching `PROOF.md` §6):

- `10.1007/978-3-319-10512-3_12` — OA `200` (`W125189525`, 2014, *LNCS*, pp. 161–175; vol. **8711** per Springer/search_web).
- `10.48550/arXiv.1311.3826` — `doi.org` CSL `200` (*Weak Singular Hybrid Automata*).
- `10.1145/2185632.2185647` — OA `200` (`W2125797251`, 2012, HSCC, pp. 75–84).
- `10.1007/978-3-642-39212-2_21` — OA `200` (`W2046095317`, 2013, *LNCS*, pp. 212–223).
- `10.1006/jcss.1998.1581` — OA `200` (`W2085838366`, 1998, *JCSS* `57(1):94–124`).
- `10.1007/978-3-540-28644-8_25` — OA `200` (`W1560508321`, 2004, *LNCS* `3170:387–401`).
- `10.4230/LIPIcs.TIME.2021.17` — `doi.org` CSL `200` (*LIPIcs* vol. `206`, pp. `17:1–17:18`).
- `10.1145/3769868` — OA `200` (`W4414783286`, `2025-12-15`, *ACM TOCL* `27(1):1–47` [snippet notes issue `3`]).

---

## 4. Disclosed Residuals (for Gate 3)

1. **`OA filter=cites:W125189525` (`429`, resets `~04:40Z`):** OpenAlex reports `counts_by_year={2025: 1, 2021: 3}` vs `S2=1 / OCv2=1 / DC=1` in 2021. Gate 3 should re-query `filter=cites:W125189525` after `04:40Z` to inspect those 2 extra 2021 OA records (note `S2` returned `2/2 next=None` and `OCv2` returned `2/2`).
2. **`10.1145/3769868` VoR PDF (`403` on ACM BRONZE, not bypassed):** Mitigated by `arXiv:2304.13816v1` `.tex`/`.bib` scan (`0` WSHA/CTL hits) and full untruncated S2 citation contexts confirming Appendix H strictly reproves NP membership of reachability and schedulability.
3. **Springer VoR `10.1007/978-3-319-10512-3_12` full text (paywalled, not bypassed):** No author-hosted PDF on `umangmathur.org`; verified verbatim against `arXiv:1311.3826v3`.
4. **Rate limits / anti-bot shells:** CrossRef (`429`, mitigated via OA/`doi.org` CSL-JSON), S2 paper meta/search (`429`; `DOI:.../citations` `200`), DBLP (`202` Anubis PoW, skipped without bypass), one `search_web` query (`site:math.uni-muenster.de ...`, no summary returned).
5. **Unindexed venues:** Private/non-arXiv papers, recent proceedings not yet indexed in S2/OCv2/DataCite/Zenodo, or social media posts not surfaced by web search.
