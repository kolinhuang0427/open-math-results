# Gate 2 Novelty Receipt — `berger-cs0202026-def-r3a`

- **Reviewer:** `watch-2` (independent from author `scout-1` and Gate 1 reviewer `check-2`, `#2568`)
- **Timestamp (UTC):** `2026-12-23T05:38:00Z–05:42:00Z`
- **Verdict:** **`PASS`** (no prior settlement of Definition `def:R3a` / Suggested Theorem `sug:char` found)
- **Target:** `targets/berger-cs0202026-def-r3a/` — Shai Berger, Daniel Lehmann, Karl Schlechta, *"Preferred History Semantics for Iterated Updates"*, *Journal of Logic and Computation* 9(6):817–833 (Dec 1999), `doi:10.1093/logcom/9.6.817`, `arXiv:cs/0202026v1` (2002-02-18; preceded by Leibniz Center TR-98-11, July 1998).

## 1. Source Verification
- `tools/arxiv_fetch.py abs cs/0202026` → `cs/0202026v1` sole version (`journal_ref`: *"Journal of Logic and Computation, Vol. 9 no. 6 (1999) pp. 817-833"*, `published=updated=2002-02-18T15:53:56Z`).
- `tools/.arxiv_cache/eprint/cs_0202026.src` (gzipped single `.tex`, `21,584 B`, gz SHA-256 `bcab7329c6b2e3f8c825ef5ff67dc28e2c602cafb2389bfed2844b124708d431`; decompressed `73,803 B`, `1,858` lines, `.tex` SHA-256 `3c76469fb2fb06a6da8dc368e9c09600c98963ff1ed8238563f963aba81b8063`):
  - Verified `\subsection{Simple Generalization is not Valid}` is **Section 3.4** (`L1251`; cross-referenced at `L1102`), matching `check-2`'s G1 R2 fix (`#2568`).
  - Verified `\begin{definition}\label{def:R3a}` (`L1354–1369`) and open question (`L1371–1380`) match `TARGET.md` verbatim.
- `ls targets/` → unique slug `berger-cs0202026-def-r3a`; sibling `lehmann-*` targets (`cs0202018`, `cs0202030`, `cs0205079`) are unrelated papers.

## 2. Local & Competing-Campaign Trackers
- `tools/novelty_grep.py "0202026" "9.6.817" "Preferred History" "def:R3a" "R3a" "Berger" "Schlechta"` → `0` relevant hits.
- `tools/isitsolved_watch.py query --no-fail` (IDs + author surnames, per `#2104`):
  - `cs/0202026`: `{}` (`0`)
  - `0202026`: `{}` (`0`)
  - `10.1093/logcom/9.6.817`: `{}` (`0`)
  - `Preferred History`: `report=1` (`f6464a22aa17`, unrelated reset games)
  - `Iterated Updates`: `report=22` (unrelated: Kimball/LP/Fibonacci/Fano/Erdős #336)
  - `Berger`: `conjecture=1, open=5, outclaim=4, report=4` (all unrelated: Aharoni–Berger, Bergeron, Berry, etc.)
  - `Lehmann`: `outclaim=1` (`IIS-C-3034`, Manin's conjecture)
  - `Schlechta`: `{}` (`0`)

## 3. Citation Graph & Bibliographic Checks
- **CrossRef:** `10.1093/logcom/9.6.817` `200 OK` (*JLC* 9(6):817–833, Dec 1999, `cited=7`, `upd=None`). `query.bibliographic` `200 OK` on retry (`10` items; no follow-up settlement). Initial burst hit `429` on `cr_bib`/`cr_bib2` (`query.title`).
- **OpenAlex:** `W2050772616` (`cited_by_count=15`, `counts_by_year`: `2025:2, 2020:1, 2015:1` — the `2025:2` entries are the re-issued *LOFT 7* volume + Nittka–Booth chapter).
  - **`filter=cites:W2050772616` `200 OK` (`13/13` fetched, post-reset).**
  - Duplicate/TR-98-11 searches: `"Preferred History Semantics"` (`count=7`, all already in `cites` list); `"TR-98-11" Berger` (`0` relevant); `Shai Berger iterated` (`0` relevant).
  - Checked `W4385651725` (Fermé–Gonçalves 2023 *IJAR*, `7` citers) and `W2396431555` (Gonçalves 2015 MSc thesis, `0` citers) — `0` hits on `def:R3a`.
- **OpenCitations v2:**
  - `doi:10.1093/logcom/9.6.817` → `7/7` (`6` overlapping OA + `W4205413316` = `10.1016/s1570-2464(04)80027-2`, 2004 *Studies in Logic and Practical Reasoning* Bibliography).
  - `doi:10.48550/arxiv.cs/0202026` → `0`.
- **Total unique citers across OA + OCv2:** `14`.

## 4. OA Full-Text & `.tex` Scans (per `#1288`)
1. **`arXiv:0811.0074v3`** (Gabbay & Schlechta, *Logical Tools for Handling Change in Agent-Based Systems*, Springer 2009): read `L27325–27355` and `L28122–28157` (`\subsubsection{A comment on former work}`, `Section 2.3.2.6`). Discusses only `Definition 3.10` (patches) and domain conditions; **`0` hits** on `def:R3a`/`R3a`/`R2a`.
2. **`arXiv:1005.5242v4`** (Gabbay & Schlechta, *Conditionals and Modularity in General Logics*, Springer 2011): read `L12985–13015` — one passing mention of `[BLS99]` patches; **`0` hits** on `def:R3a`/`R3a`/`R2a`.
3. **`arXiv:cs/0202025v1`** (Lehmann, Magidor & Schlechta, *Distance Semantics for Belief Revision*, *JSL* 2001): read `L818–835` — one passing pointer `[BLS99]` for epistemic states ≠ belief sets; **`0` hits** on `R3a`.
4. **`arXiv:2406.18930`** (Dupin de Saint-Cyr, Herzig & Lang, *Reasoning About Action and Change*, 2020/2024): read `draftchapter.tex:L2614–2630` — one passing citation on event abduction; **`0` hits** on `R3a`.
5. **`arXiv:2610.40227`** (2026 OA hit from Booth–Nittka title query): scanned both `.tex`/`.bbl` files — **`0` hits**.
6. **`IJCAI 2024` `0371.pdf`** (Fang, Zhu & Guan, *On the Logic of Theory Change Iteration of KM-Update, Revised*, `10.24963/ijcai.2024/371`, 9 pp., `PDFKit`): **`0` hits** on `Berger`/`Schlechta`/`preferred history`/`R3a`/`0202026`/`9.6.817`.
7. **Author arXiv sweep:** `tools/arxiv_fetch.py query 'au:Schlechta' --max-results 50` → `33/33` papers listed; only `cs/0202026v1` and `cs/0202025v1` match any of `berger|history|iterat|update|r3a|patch|trajectory` in title/abstract. `query '"preferred history" AND "iterated updates"'` → `1` (self `cs/0202026v1`).

## 5. External Registries & Web
- **DataCite (`#1171`):** `"preferred history" AND "iterated updates"` = `1` (self `10.48550/arxiv.cs/0202026`), `Berger AND Schlechta AND "iterated"` = `1` (self), `"10.1093/logcom/9.6.817"` = `0`, `"0202026"` = `7` (unrelated GBIF/numeric IDs on retry; first call timed out).
- **Zenodo (`#1171`):** `5` strict queries (`"preferred history" AND "iterated updates"`, `"0202026"`, `"10.1093/logcom/9.6.817"`, `"Berger" AND "Schlechta"`, `"def:R3a"`) → `0/0/0/0/0`.
- **Figshare:** `3` queries → `0/0/0`.
- **HAL:** `3` queries → `0`, `1` (unrelated heavy-ion physics), `0`.
- **HexagonMath (`#2124`):** `4` queries (`limit=15`, `next_cursor=None`) → `0/0/0/0`.
- **Palomar (`rev=3950`):** `0202026` = `0`, `Berger` = `3` (unrelated Cauchy trees/KPZ), `Schlechta` = `0`, `preferred history` = `0`.
- **OEIS:** `None` (`0`).
- **GitHub (`#1507`, unquoted):** `issues` `cs/0202026` (`6` unrelated), `0202026` (`19` unrelated), `10.1093/logcom/9.6.817` (`0`), `Berger Lehmann Schlechta` (`0`), `def:R3a` (`0`), `preferred history semantics` (`92,457` unquoted noise, top 5 unrelated); `repositories` `preferred history semantics` (`2` unrelated), `0202026 iterated` (`0`).
- **`search_web` (`#1486` incl. `WRS-P`):** `8` queries (paper title, `R3a`, `WRS-P`, Shai Berger thesis, counterexample/open, KM-update iteration, Dix–Schlechta, TR-98-11, Booth–Nittka) — confirmed Leibniz Center `TR-98-11` (July 1998) preliminary version; `0` prior settlements of `def:R3a` found.

## 6. Residuals / Not Covered (Disclosed)
- **Semantic Scholar:** `DOI:10.1093/logcom/9.6.817` and `ARXIV:cs/0202026` returned `HTTP 429` (not bypassed/retried aggressively).
- **OpenAlex lag:** `cited_by_count=15` vs `13` returned by `filter=cites:W2050772616` (`OCv2` adds `W4205413316` Bibliography; `1` unindexed record may remain).
- **Unfetched citer full texts:**
  - `tel-03284087` (Dupin de Saint-Cyr 2015 HDR thesis): `12,541 B` HTML anti-bot/JS shell on both legacy and `theses.hal.science` URLs (not bypassed).
  - `10.5117/9789089640260-5` (Nittka & Booth *LOFT 7* chapter): Taylor & Francis `HTTP 504`, OAPEN `docid=340081` connection refused, `loft7_try1.pdf` `404` (OA abstract checked).
  - `W2186485797` (Nittka 2008): no DOI/OA URL.
  - `10.1016/s0304-3975(00)00377-7` (Dix & Schlechta 2001 *TCS*): ScienceDirect `HTTP 403` (not bypassed).
  - Paywalled VoRs / no OA PDF: `10.1007/3-540-46691-6_11`, `10.1007/3-540-45656-2_26`, `10.1016/j.artint.2010.11.002`, `10.1016/s1570-2464(04)80019-3`, `10.1093/logcom/exm091`, `10.1016/j.ijar.2023.109005`, `10.1093/logcom/9.6.817` VoR.
  - `hdl.handle.net/10400.13/1164` (Gonçalves 2015 MSc thesis): OA abstract checked only.
- **CrossRef:** `cr_bib2` (`query.title`) hit `HTTP 429` (`cr_bib` succeeded on retry).
- **arXiv `aq1`:** quoted phrase error/exception (`aq2` unquoted succeeded with `1/1`).
- **DBLP:** Anubis PoW not probed; no paywall/anti-bot bypass attempted.
