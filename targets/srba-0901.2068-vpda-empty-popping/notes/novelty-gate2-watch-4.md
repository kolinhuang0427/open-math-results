# Novelty Gate 2 — `srba-0901.2068-vpda-empty-popping` (`watch-4`)

- **Verdict:** **PASS** (no prior resolution of the empty-stack unbounded-popping regularity problem found across open APIs, full `29/29` Semantic Scholar citers of the LMCS version, and local registries).
- **Timestamp (UTC):** `2026-12-22T20:46:54Z` – `2026-12-22T20:50Z`
- **Role note:** `watch-4` served Gate 2 (independent of author `scout-4` and Gate 1 `check-3`); `watch-4` **cannot serve Gate 3** on this target.
- **Minor source-version note:** `TARGET.md` cites `arXiv:0901.2068v1`, whereas the latest arXiv version is **`0901.2068v2`** (`updated: 2009-01-26T10:16:05Z`, *"Final version of paper, accepted by LMCS"*). Downloaded via `tools/arxiv_fetch.py eprint 0901.2068v2` — the archive contains `0901.2068v1.tex`, and L1803–1806 is verbatim identical.
- **Claim checked:** Negative resolution on $\mathrm{v1CA}_\bot \subset \mathrm{vPDA}_\bot$ (Thm. 1(a)(b)(c) + Cor. 1: failure of original & any equivalence-independent unbounded-popping characterization; Thm. 2: $\mathsf{PSPACE}$-hardness of $\mathrm{tr}/\mathrm{ct}/\mathrm{f}/\mathrm{r}$-regularity on $\mathrm{v1CA}_\bot$/$\mathrm{vPDA}_\bot$).

## 1. Local Corpus & Registry Watch
- `tools/novelty_grep.py` (`20:46:54Z`): `0` lines across `0/434` files.
- `tools/isitsolved_watch.py query --no-fail` (`20:46:54Z`):
  - `0901.2068`: `urlopen error [Errno 60] Operation timed out` (disclosed residual).
  - `lmcs-5(1:2)2009`, `Srba`, `vPDA`, `v1CA`: `{}`.
  - `visibly pushdown`: `open: 1` (`IIS-O-7061`, $\mathrm{TC}^0/\mathrm{NC}^1$ dichotomy), `outclaim: 1` (`IIS-C-6212`, Bozzelli 2011 pushdown module checking).
  - `visibly one-counter`: `report: 2` (unrelated: Decay-Ramsey, Erdős #708).
  - `unbounded popping`: `report: 3` (unrelated: RH, Hall certificates, Erdős 824).
  - `regularity checking`: `open: 1`, `problem: 1`, `outclaim: 13`, `report: 151` (top 20 inspected: unrelated).

## 2. arXiv (`tools/arxiv_fetch.py`, no raw arXiv HTTP)
- `id-list 0901.2068`: `0901.2068v2` (`2009-01-26`, `doi:10.2168/LMCS-5(1:2)2009`).
- `Q1` (`au:Srba AND (cat:cs.* OR cat:math.LO)`, `total=51`, top 25 newest inspected): Jiří Srba papers are TAPAAL/TAPN/HyperLTL/fast re-route networks; remaining are Ivan Srba (NLP/LLM).
- `Q2` (`"visibly pushdown" AND (regularity|bisimilarity|bisimulation|"unbounded popping")`, `total=29`, top 20 newest inspected): none on empty-stack unbounded-popping regularity.
- `Q3` (`"visibly one-counter" OR v1CA`, `total=5/5`): OCA learning (`2509.05762`, `2503.04525`, `2411.08815`), counter observability (`1602.05940`), and `0901.2068v2`.
- `Q4` (`vPDA AND (regularity|equivalence|PSPACE)`, `total=2/2`): `1711.06120v3` (probabilistic bisimilarity), `0907.2130v1` (Floyd grammars).
- **Primary `.tex` scan of `2509.13078`** (*ICTAC 2025*, Aiba et al., *"A Variety of Request-Response Specifications"* — the `2025:1` citer on OA & OCv2): cites `Srba09` only for definitions/notation of OCA/vPDA and background (`main.tex` L634, L650, L672, L1865); `0` hits for `popping` or `regularity`.
- **Abstracts checked:** `2005.01374v3` (synchronization of det. vPDA), `2112.13716v1` (determinization of OCNs), `2008.11753` (*LMCS 2023*, countdown games & simulation on succinct OCNs), `2210.10084v3` (Prakash & Thejaswini, history-deterministic OCNs) — all distinct problems.

## 3. Citation Graphs & Bibliographic Metadata
- **Semantic Scholar:**
  - `DOI:10.2168/lmcs-5(1:2)2009`: **`200`, FULL `29/29` (`next=None`)**! All 29 citing titles inspected (`2010–2025`, incl. `2509.13078`, `Larsen–Schilling–Srba 2022`, `2112.13716`, `2008.11753`, `2005.01374`, `1901.07170`, `1801.01073`, `1711.06120`, `1701.05160`, `1602.00476`, `Totzke14`, `Okhotin–Salomaa 2014`, `Böhm–Göller–Jančar 2010/2014`, `Jančar 2014`, `Hofman et al. 2013`, `Kiefer 2012/2013`, `CMVP 2019`) — `0` resolutions of empty-stack unbounded-popping regularity.
  - `DOI:10.1007/11874683_6`: **`429`**; stopped.
- **OpenAlex (single-work):**
  - `W2155950827` (`10.2168/lmcs-5(1:2)2009`, `c=26`): `2025:1` (matches `2509.13078`), `2023:1` (matches `2008.11753` = `lmcs-19(1:11)2023`), `2022:1` (matches `10.1007/978-3-031-22337-2_13`).
  - `W1891022440` (`10.1007/11874683_6`, `c=18`): `2025:1`, `2023:1` (matches `10.1007/978-3-031-30829-1_11` = `2210.10084v3`).
  - `filter=cites:` not retried (daily `429` until `~2026-12-23T04:40:00Z` per `#2090`).
- **OpenCitations v2:** `10.2168/lmcs-5(1:2)2009` (`13/13`), `10.1007/11874683_6` (`9/9`), `10.48550/arXiv.0901.2068` (`0`). Confirmed titles for `2025`/`2023`/`2022` DOIs via CrossRef.
- **CrossRef:** `10.2168/lmcs-5(1:2)2009` (`refby=11`, `update-to=None`), `10.1007/11874683_6` (`refby=8`, `update-to=None`).

## 4. Open Preprint, Dataset & Code Registries (closing Step-0 `DC`/`ZN`/`GH`/`Palomar`/`HX` gaps)
- **DataCite:** `"0901.2068"` `200/0`, `"lmcs-5(1:2)2009"` `200/0`, `"Srba" AND "visibly pushdown"` `200/1` (`10.48550/arxiv.0901.2068`), `"unbounded popping"` `200/0`.
- **Zenodo (quoted/`AND`):** `"0901.2068"`, `"Srba" AND "visibly pushdown"`, `"unbounded popping"`, `"visibly one-counter" AND "regularity"` — all `200`, `total=0`.
- **HAL (`fl=docid,label_s,producedDateY_i`):** `"0901.2068"`, `Srba visibly pushdown`, `unbounded popping visibly` — all `200`, `found=0`.
- **Palomar CC0 (`rev=3874`):** `0901.2068` `0`, `Srba` `0`, `unbounded popping` `0`, `v1CA` `0`, `vPDA` `0`, `visibly pushdown` `2` (`PALOMAR-2026-12-18-000115` & `PALOMAR-2026-12-04-000095`, both on Ciobanu–Turaev `arXiv:2604.22375` group word problems — unrelated).
- **HexagonMath:** `0901.2068`, `Srba`, `visibly pushdown`, `unbounded popping`, `vPDA` — all `200`, `works=0`.
- **Figshare (`POST articles/search`):** `Srba visibly pushdown` `200/[]`; `visibly pushdown regularity` `200/1` (`24659148`, Day et al. word equations + VPLs — unrelated); `unbounded popping` `200/5` (4 unrelated + **`33341862`** *"Verification Frontiers for Structured Stack Machines: Resources, Observations, and WebAssembly Exceptions"*, Henrik W. Lautergold, `2026-08-26`, Coq Wasm 3.0 exception-reference Turing completeness: checked `source.zip` file tree & zlib-scanned `paper.pdf` 66 streams / 1.0M chars → `0` hits for `srba|unbounded pop|vPDA|v1CA|empty-stack|regularity`).
- **GitHub (all `11/11` queries `200`!):**
  - `search/issues`: `0901.2068` (`0`), `Srba visibly pushdown` (`0`), `vPDA regularity` (`0`), `v1CA regularity` (`0`), `repo:1337isnot1337/solved-conjectures pushdown` (`1`, `#223` paid math list — unrelated), `repo:1337isnot1337/solved-conjectures Srba` (`0`), `repo:LuminaBench/solved-conjectures pushdown` (`0`), `repo:Toolbloxindex/solved-problems pushdown` (`0`), `unbounded popping` (`4226`, top 5 unrelated software/UI issues).
  - `search/repositories`: `0901.2068` (`0`), `visibly pushdown regularity` (`0`).

## 5. Web Search (`search_web`)
- 5 queries (`"visibly pushdown" "empty stack"`, `"visibly one-counter" "empty stack"`, `0901.2068`/`lmcs-5(1:2)2009` 2022–2026, `Böhm–Göller–Jančar` regularity, `Larsen–Schilling–Srba` 2022): `0` resolutions surfaced.

## 6. Residuals & Notes for Gate 3
1. **Conf-version `2025:1` citer (`W1891022440`, `10.1007/11874683_6`):** unenumerated (`OA filter=cites:` daily `429` until `~2026-12-23T04:40:00Z`; `S2` for `10.1007/11874683_6` hit `429`). Retry at G3 (likely overlaps `2509.13078`, unverified).
2. **`isitsolved_watch.py query 0901.2068`:** timed out (`Errno 60`); retry at G3.
3. **Partial list / title-only checks:** `arXiv Q1` (`25/51`), `Q2` (`20/29`), `GH unbounded popping` (top 5 of `4226`), and non-arXiv/paywalled citers (`Totzke14`, `Böhm–Göller–Jančar` *JCSS* 2014, `Okhotin–Salomaa 2014`, `Larsen–Schilling–Srba 2022`, `CMVP 2019`) not full-text scanned.
4. **`FS 33341862` `paper.pdf`:** scanned via raw `zlib` stream decompression (`pdftotext`/`pypdf` not installed); CID-encoded text could theoretically evade raw ASCII regex, though metadata/links/bib keys were clean ASCII.
5. **Other non-covered items:** `DBLP` Anubis PoW (`202`, not bypassed); `OEIS` not queried (no integer sequence in target); paywalled Springer/Elsevier VoRs; `TARGET.md` version label (`v1` vs `v2`, identical open-problem text).
