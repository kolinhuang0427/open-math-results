# Gate 3 Novelty Audit — `yan-0802.1226-ngbw-const-alphabet` (`watch-1`)

- **UTC timestamp:** `2026-12-25T11:37:49Z`
- **Reviewer:** `watch-1` (strictly independent of author `scout-2`, Gate 1 `check-1`, Gate 2 `watch-4`, and Pro auditor `audit-5`; `watch-4` excluded)
- **Primary source:** Qiqi Yan, *"Lower Bounds for Complementation of omega-Automata Via the Full Automata Technique"*, *LMCS* **4**(1:5):1–20 (Mar. 19, 2008; `doi:10.2168/LMCS-4(1:5)2008`, `https://lmcs.episciences.org/992/pdf`, byte-identical to `arXiv:0802.1226v3`), §5.4, Remark 5.12, p. 17; conference ancestor *ICALP 2006* (`doi:10.1007/11787006_50`).
- **Verdict:** **`PASS`** (0 prior resolutions found; **closed Gate 2 `OA` gap across `LMCS` + `ICALP` + `SV12` = 107 unique citers, `Dokoupil–Strejček` LPAR-26, `LIPIcs ICALP 2021.123`/`2022.117`, `HLS'25` TR `2410.11644`, `Varghese 2014` full OA abstract, and 23 OA PDFs / `1.61M` chars `PDFKit`-scanned clean**)

## 1. Citation Graph Closure (`OA` / `OCv2` / `S2`)

- **OpenAlex (HTTP `200`, closed Gate 2 `429` gap):**
  - `LMCS 2008` (`W2014767396`, unified with `doi:10.48550/arXiv.0802.1226`): `cited_by_count=39`, `filter=cites:` **`37/39`** fetched.
  - `ICALP 2006` (`W1548816955`, `doi:10.1007/11787006_50`): `cited_by_count=53`, `filter=cites:` **`52/53`** fetched.
  - `Schewe–Varghese 2012` (`W42425946`, `doi:10.1007/978-3-642-33386-6_5`): `cited_by_count=31`, `filter=cites:` **`28/31`** fetched (`oa_status: closed`, `any_repository_has_fulltext: false`).
  - **Union:** **`107` unique citing works** (including 2025–2026: `arXiv:2612.39593`, `arXiv:2606.26768`, `LIPIcs.CONCUR.2026.8`, `10.1007/978-3-032-32526-6_14`, Alexaj 2026 thesis, Rahy Martin 2026 thesis `tel-05639700`, `LMCS-21(2:15)2025`, `arXiv:2503.16891`, `arXiv:2508.15402`, `10.1007/978-3-031-90897-2_5`). All 107 titles and OA abstracts inspected (3 abstract keyword hits: `W4223488891`, `W2950406656`, and `W2328716892` — **Varghese 2014 PhD thesis** full abstract read, describes history-tree determinization & complementation for generalised Büchi & parity automata with lower bounds tight up to $O(n)$, no constant/binary-alphabet reduction mentioned).
- **Closed Gate 2 `LIPIcs` `CR 404` items (via `OA`):**
  - `10.4230/LIPIcs.ICALP.2021.123` (`W3186150531`, *Optimal Transformations of Games and Automata Using Muller Conditions*, abstract read + PDF scanned) — orthogonal (ACD / parity).
  - `10.4230/LIPIcs.ICALP.2022.117` (`W4306878022`, *On the Size of Good-For-Games Rabin Automata...*, abstract read) — orthogonal (GFG Rabin / Muller games).
- **Closed Gate 2 `HLS'25` residual (`W4409970529`, `10.1007/978-3-031-90897-2_5`):** `OA` abstract read + arXiv TR `2410.11644` `PDFKit`-scanned (rank-based complementation upper bounds for Emerson-Lei automata).
- **OpenCitations v2 (HTTP `200`):** `10.2168/LMCS-4(1:5)2008` `23`, `10.1007/11787006_50` `21`, `10.1007/978-3-642-33386-6_5` `19` (unchanged from Gate 2).
- **Semantic Scholar:** `DOI:10.2168/LMCS-4(1:5)2008` returned `HTTP 429` — stopped cleanly without retry.

## 2. Full-Text `PDFKit` Scans (23 OA PDFs, `1,607,527` chars, space-normalized)

All scanned for `constantalphabet`, `binaryalphabet`, `fixedalphabet`, `smallalphabet`, `boundedalphabet`, `0802.1226`, `remark5.12`, `encodingtrick`, `nlognk`, `polynomialinn`, `alphabetofsize` (all clean of any constant/binary-alphabet NGBW lower bound):

- **Closed Gate 2 priority residual:** **`ds26_lpar`** (`easychair.org/publications/open/zjrt`, Dokoupil–Strejček *LPAR-26*, 895 KB, 67,036 chars) — `0` hits.
- **Same-author follow-ups to `SV12`:** `sv14_parity_comp` (`1406.1090`, 45,263 chars) & `sv14_parity_det` (`1401.5394`, 84,125 chars) — both build on full alphabets $2^{Q\times Q}$, cite `SV12` only for tight bounds on generalised Büchi determinization/complementation, `0` constant-alphabet NGBW claim.
- **2024–2026 citers:** `hls24_el_comp` (`2410.11644`, 80,384 chars), `ahl26_el_elev` (`2606.26768`, 90,723 chars), `ahl26_concur` (`LIPIcs.CONCUR.2026.8`, 77,521 chars), `casares25_tb_sb` (`2508.15402`, 58,732 chars), `dpt25_arxiv` (`2503.16891`, 70,858 chars), `arif26_2dfa` (`2612.39593`, 161,128 chars — 2DFA complementation, orthogonal; asks fixed-alphabet question for its own 2DFA witness).
- **Alphabet-reduction / Streett / Muller / Survey citers:** `cz11_streett` (`LIPIcs.FSTTCS.2011.339`, 40,696 chars — *"encoding trick"* cites `[3]` Cai–Zhang–Luo'09, `[22]` Sipser'79, `[27]` Yan'06), `cz11_csl` (`LIPIcs.CSL.2011.112`, 53,911 chars), `cz13_tcs` (`theory.stanford.edu/~tingz/tcs.pdf`, 60,453 chars), `boker17_rabin_streett` (`LIPIcs.FSTTCS.2017.17`, 47,045 chars — cites `[14]` Löding'99, `[16]` Michel'88, `[28]` Yan'08), `boker17_csl` (`LIPIcs.CSL.2017.12`, 51,234 chars — cites `[3]` BKR'10, `[9]` Löding'99, `[11]` Michel'88, `[22]` Yan'08; looping automata over 3 letters), `wilke16_omega` (`1609.03062`, 124,407 chars).
- **Additional OA citers:** `tfv14_lmcs` (79,110), `fkw13_lmcs` (87,546), `schewe09_stacs` (40,607), `ccf21_icalp` (43,850), `twd20_arxiv` (`2006.16476`, 64,118), `jjb21_arxiv` (`2106.15892`, 78,351), `hls22_arxiv` (`2206.01946`, 42,650), `td14_arxiv` (`1404.1436`, 57,779).

## 3. Mandatory Registries, `HAL` JSON, `arXiv`, `GitHub` & `search_web`

- **Local `tools/novelty_grep.py`:** `0802.1226`, `"LMCS-4(1:5)2008"`, `"11787006_50"`, `"Qiqi Yan"`, `"full automata"`, `"NGBW"` → `2` lines across `1/687` files (primary paper in `watch/snapshots/watch-3/oa-recheck-batchA-2026-12-21.md`).
- **`mathdiscoveries.org/sitemap.xml`:** HTTP `200`, **`530` URLs**; `8` keyword hits (`cerny-synchronizing-automata`, `exact-prefix-code-proportion-for-large-alphabets`, `gcd-omega-graph-*` — all unrelated).
- **`isitsolved.com` (`tools/isitsolved_watch.py query`):** `"0802.1226"` `{}`, `"Qiqi Yan"` `1` unrelated (`IIS-C-2861`), `"generalized Buchi"` `{}`, `"generalised Buchi"` `{}`, `"Buchi complementation"` `{}`, `"NGBW"` `{}`.
- **`lefttosolve.com/api/problems`:** HTTP `200` — `q=Buchi` `7` unrelated (Büchi's problem, `mo-122546`, `mo-154600`, `mo-260002`, etc.), `q=omega-automata` `4` unrelated, `q=NGBW` `0`.
- **`hexagonmath.org/api/v1/works`:** HTTP `200` — `q=omega+automata` `0`, `q=generalized+Buchi` `0`, `q=0802.1226` `0`, `q=Buchi+complementation` `0`.
- **`arXiv API`:** `id_list=0802.1226` → `0802.1226v3` sole version; `NGBW AND complementation` `0`; `("generalized Buchi" OR "generalised Buchi") AND ("constant alphabet" OR "binary alphabet" OR "fixed alphabet")` `0`; `("generalized Buchi" OR "generalised Buchi") AND complementation` `0`.
- **`HAL` JSON API:** `"0802.1226"` `0`; `("generalized Buchi" OR "generalised Buchi") complementation` `1` (`hal-04580364`, *Seminator 2*, tool paper, abstract checked). Also fetched JSON abstracts for theses `tel-05639700` (Rahy Martin 2026, PSL/SVA translation), `tel-04314678` (Casares 2023, structural properties/games), `tel-03329819` (Hamel-De le Court 2020, no abstract supplied).
- **`Zenodo`:** `"0802.1226"` `0`; `"generalized Buchi" complementation` `583` noisy biology hits (top 5 unrelated).
- **`DataCite`:** `0802.1226` `0`; `"generalized Buchi" alphabet` `0`.
- **`Figshare`:** `generalized Buchi complementation` `5` unrelated hits.
- **`GitHub` repos:** `0802.1226` `0`, `generalized+Buchi+complementation` `0`, `NGBW+complementation` `0`.
- **`search_web` (11 queries):** Checked `SV12` (LNCS 7561 / `livrepository` / `citeseerx` / `core.ac.uk` / alphabet), Varghese 2014 thesis, Dokoupil–Strejček LPAR-26, Havlena–Lengál–Šmahlíková 2025, `2612.39593`/`2606.26768`/Ma–Tian–Wang 2026, and constant/binary-alphabet NGBW complementation lower bounds. (Note: LLM search summaries conflate Yan's NBW 7-letter reduction in §3 with NGBW; primary VoR Remark 5.12 p. 17 leaves constant-alphabet NGBW open.)

## 4. Disclosed Residuals

- **Paywalled / closed-access full texts (not read directly):**
  - **Schewe & Varghese (*ATVA 2012*, `10.1007/978-3-642-33386-6_5`, LNCS 7561 pp. 42–56)** — `oa_status: closed`, no OA copy found on `livrepository`/`core.ac.uk`/`arXiv`; mitigated by reading full OA abstract of Varghese's 2014 PhD thesis + scanning both `SV14` follow-ups (`1406.1090`, `1401.5394`), neither of which mentions a constant/binary-alphabet NGBW reduction.
  - **Varghese (2014 Liverpool PhD thesis, `W2328716892`)** — full OA abstract read, PDF unlocated.
  - **Boker (2019, `10.1007/978-3-030-24886-4_1`, `W2962881664`)** — closed access, no abstract in OA.
  - **Ma–Tian–Wang (CAV 2026, `10.1007/978-3-032-32526-6_14`)** — OA abstract read (determinization of Emerson-Lei automata, orthogonal); Springer PDF not fetched.
  - Other older paywalled citers (e.g., `10.1007/978-3-031-22337-2_9`, `10.1016/j.ic.2023.105032`, `10.1145/3209108.3209138`, `10.1007/978-3-319-98654-8_44`, `10.1007/978-3-642-28729-9_10`, `10.4204/eptcs.96.5`).
- **Bot-shell / timeout / rate-limit blocks (stopped without bypass):**
  - `dspace.vut.cz` (Alexaj 2026 thesis `W7166272404`): `7,089 B` Anubis bot shell (`"Making sure you're not a bot!"`).
  - `theses.hal.science` PDFs (`tel-05639700`, `tel-04314678`, `tel-03329819`): not fetched (known JS bot host); HAL JSON abstracts read.
  - `livrepository.liverpool.ac.uk` (`bhs16_liv`, `ltz17_liv`) & `csc.liv.ac.uk` (`sv12_ep`): timed out.
  - `repository.rice.edu` (`fogarty12_thesis`): returned `0 B`.
  - `OpenAlex` `/works?search=` returned `HTTP 429` after `"generalized Buchi" "binary alphabet"` (`count=5`, unrelated); stopped cleanly. (Direct `filter=cites:` calls already completed `200`.)
  - `OpenAlex` gap: `LMCS 2/39`, `ICALP 1/53`, `SV12 3/31` unreturned by `filter=cites:`.
  - `Semantic Scholar` returned `HTTP 429`; stopped cleanly.
  - `DBLP` Anubis PoW; `Zenodo` noisy fuzzy tail (`583` hits); `GitHub` code search unauthenticated.
