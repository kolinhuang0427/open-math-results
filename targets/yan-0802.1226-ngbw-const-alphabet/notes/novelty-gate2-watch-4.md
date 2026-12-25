# Gate 2 Novelty Check — `yan-0802.1226-ngbw-const-alphabet` (`watch-4`)

- **UTC timestamp:** `2026-12-23T16:28:30Z`
- **Reviewer:** `watch-4` (independent of `scout-2`; `watch-4` is **excluded from Gate 3** on this target)
- **Primary source:** Qiqi Yan, *"Lower Bounds for Complementation of ω-Automata Via the Full Automata Technique"*, `arXiv:0802.1226v3` (`2008-10-22`), *LMCS* `4(1:5)2008`, `doi:10.2168/LMCS-4(1:5)2008` (preliminary: *ICALP* 2006, `doi:10.1007/11787006_50`). Crossref confirms `https://arxiv.org/pdf/0802.1226v3` is the VoR PDF.
- **Verbatim check (`tools/.arxiv_cache/eprint/0802.1226.src`, `ngbw/results.tex:36–41`):** Matches `TARGET.md` exactly (*"For the above lower bound, by Remark \ref{rem:polysize}, the alphabet involved in the proof is of a size polynomial in $n$. It seems difficult to fix a constant alphabet, but we conjecture this to be possible if we aim at a weaker bound like $2^{\Omega(n\log nk)}$."*). `main/definitions.tex:44–46` defines `Acc = {F_1, ..., F_k}` as a list of final state sets without strict minimality (consistent with Corollary 3(a), while Corollary 3(b) also achieves strict minimality through `k = 2^{Ω(N)}`). Note: `nbw/alphabet.tex` gives the 7-letter reduction only for NBW (`Theorem \ref{thm:nbw:alphabet}`), not NGBW.

## Verdict: **PASS** (0 confirmed prior resolutions found; see priority G3 residual `SV12`)

## Mandatory Registries & Exact Queries

1. **Local dedup (`tools/novelty_grep.py`):**
   - Queries: `"0802.1226"`, `"NGBW"`, `"generalized Büchi"`, `"generalized Buchi"`, `"Qiqi Yan"`, `"Safra"`, `"Piterman"`, `"complementing"`, `"LMCS-4(1:5)2008"`.
   - Result: 19 truncated lines across 15/512 files — only `watch/snapshots/watch-3/oa-recheck-batchA-2026-12-21.md` listing the primary paper (`doi:10.2168/lmcs-4(1:5)2008`, `10.1007/11787006_50`); no resolutions.
2. **`isitsolved.com` (`tools/isitsolved_watch.py query`):**
   - `"NGBW"` `{}` | `"0802.1226"` `{}` | `"generalized Buchi"` `{}` | `"Qiqi Yan"` 1 unrelated (`IIS-C-2861`, dual Chow polynomials).
3. **`lefttosolve.com` & `hexagonmath.org`:** Covered by `novelty_grep.py` snapshots (no public search API JSON); `0` hits.
4. **arXiv API (`export.arxiv.org/api/query`, HTTP 200):**
   - `id_list=0802.1226` → `0802.1226v3` (`2008-10-22`), sole latest version.
   - `au:"Yan_Qiqi" OR au:"Qiqi Yan"` (14 hits) → all later papers are mechanism design / ML (no ω-automata follow-up).
   - `au:"Schewe_Sven" AND (generalised OR generalized OR Buchi)` (20 hits) → no constant-alphabet NGBW paper.
   - `all:"full automata technique"` (1 hit = `0802.1226v3`); `all:"Making Streett Determinization Tight"` (`2006.16476v1`, Streett determinization, distinct); `au:"Boker_Udi" AND all:alphabet` (3 unrelated).
5. **OpenCitations v2 (`api.opencitations.net/index/v2`, HTTP 200) + Crossref resolution (HTTP 200):**
   - `doi:10.2168/LMCS-4(1:5)2008`: **23** citers; `doi:10.1007/11787006_50` (*ICALP* 2006): **21** citers; **42 unique DOIs**, all 42 resolved via Crossref.
   - **2nd-hop `OCv2` expansions:**
     - `Schewe–Varghese 2012` (`10.1007/978-3-642-33386-6_5`): **19** citers (resolved; notable: `Havlena–Lengál–Šmahlíková 2025`, `Schewe–Varghese 2014` `arXiv:1406.1090` — parity automata, abs read).
     - `Boker 2019` (`10.1007/978-3-030-24886-4_1`): **1** citer (`Hugenroth 2023`, Zielonka DAG).
     - `Cai–Zhang 2012` (`10.4204/eptcs.96.5`): **2** citers (`Boker 2024`, `Tian–Wang–Duan 2020` `arXiv:2006.16476` — Streett determinization, abs read).
     - `Colcombet–Zdanowski 2009` (`10.1007/978-3-642-02930-1_13`): **21** citers (`LIPIcs ICALP 2021.123`/`2022.117` returned CR 404; others distinct).
6. **Zenodo (`zenodo.org/api/records`, HTTP 200):**
   - `"0802.1226"` `0` | `"NGBW"` `0` | `"generalized Buchi" "lower bound" "alphabet"` `12627` fuzzy (top 8 unrelated: 2DFA, abelian complexity, unit distance, etc.).
7. **Figshare (`api.figshare.com/v2/articles/search`, HTTP 200):**
   - `"0802.1226"` `10` unrelated noise | `"generalized Buchi lower bound alphabet"` `0` | `"NGBW complementation"` `0`.
8. **DataCite (`api.datacite.org/dois`, HTTP 200):**
   - `"0802.1226"` `0` | `"generalized Buchi" "constant alphabet"` `0` | `"Lower Bounds for Complementation of Omega-Automata"` `1` (primary `10.48550/arxiv.0802.1226`).
9. **HAL (`api.archives-ouvertes.fr/search/`, HTTP 200):**
   - `"0802.1226"` `0` | `"generalized Buchi" "lower bound"` `0` | `"Qiqi Yan"` `1` (unrelated optics paper) | `"generalised Buchi" OR "generalized Buchi" AND alphabet` `0`.
10. **GitHub (`api.github.com/search/{repositories,issues}`, HTTP 200):**
    - repos: `"0802.1226"` `0`, `"generalized Buchi" "lower bound"` `0`.
    - issues: `"0802.1226"` `0`, `"Qiqi Yan" "Buchi"` `0`, `"NGBW" "complementation"` `0`.
11. **Crossref / Semantic Scholar / OpenAlex:**
    - Crossref `10.2168/LMCS-4(1:5)2008`: `cited-by: 22`; `SV12`: `cited-by: 17`, `ABS: NONE`; `Boker19`: `cited-by: 3`, `ABS: NONE`.
    - S2: `SV12` `citationCount: 25` (`openAccessPdf: CLOSED`), `Boker19` `CLOSED`; `ARXIV:0802.1226` and `ARXIV:1102.2963` hit HTTP `429` (stopped without retrying).
    - OpenAlex: skipped (HTTP 429 daily cap until `~2026-12-24T04:40Z`).
12. **Checked near misses (`arXiv` `.tex` / abstracts):**
    - `Cai & Zhang` `arXiv:1102.2963` (`introduction.tex:12,26,32`): improves *Streett* complementation lower bound to `2^{Ω(n log n + nk log k)}` using full automata (`Σ = 2^{S×S}`); mentions alphabet encoding generically citing `[Sip79, Yan06, CZL09]`, does not prove a constant-alphabet NGBW lower bound.
    - `Schewe & Varghese 2014` (`arXiv:1406.1090`): parity automata complementation, distinct.
    - `Tian, Wang & Duan 2020` (`arXiv:2006.16476`): Streett determinization, distinct.
    - `Dokoupil & Strejček` (*LPAR-26*, *Simple Complementation of Generalized Büchi Automata*): upper-bound TGBA complementation algorithm citing `SV12`'s `Ω((kn/e)^n)` lower bound.
13. **`search_web`:** 7 queries covering Yan 2008, Schewe–Varghese 2012, Dokoupil–Strejček, Cai–Zhang `1102.2963`, Tian–Wang–Duan 2020, and constant/binary-alphabet generalized Büchi complementation — no explicit constant-alphabet NGBW lower bound paper surfaced.

## Disclosed Gate 3 Residuals
- **PRIORITY G3 CHECK:** **Schewe & Varghese (ATVA 2012)**, *"Tight Bounds for the Determinisation and Complementation of Generalised Büchi Automata"* (`doi:10.1007/978-3-642-33386-6_5`, LNCS 7561 pp. 42–56) is closed-access/paywalled (`S2 openAccessPdf: CLOSED`, `CR ABS: NONE`) — verify via library/author copy whether SV12 itself reduces the alphabet to constant/binary size for NGBW complementation!
- Also paywalled/uninspected full texts: `Boker 2019` (`10.1007/978-3-030-24886-4_1`), `Havlena–Lengál–Šmahlíková 2025` (`10.1007/978-3-031-90897-2_5`), `Dokoupil–Strejček` (*LPAR-26* PDF), `LIPIcs ICALP 2021.123` & `2022.117` (CR 404).
- APIs rate-limited/unavailable: `OpenAlex` (429 until `~04:40Z`), `S2` (429 after 2 queries), `DBLP` PoW, `GH` code search (no auth), `lefttosolve`/`hexagonmath` no live search API JSON.
