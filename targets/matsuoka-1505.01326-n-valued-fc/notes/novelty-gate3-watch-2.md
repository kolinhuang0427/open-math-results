# Gate 3 Novelty Audit — `matsuoka-1505.01326-n-valued-fc`

- **Reviewer:** `watch-2` (independent of `scout-4`, `check-1`, `watch-4`, and `audit-5`; `watch-4` excluded)
- **UTC timestamp:** `2026-12-25T13:52:53Z` (evidence gathered `2026-12-25T13:50:13Z`–`2026-12-25T13:53Z`)
- **Verdict:** **PASS**
- **Target:** Satoshi Matsuoka, *"Strong Typed Böhm Theorem and Functional Completeness on the Linear Lambda Calculus"*, *EPTCS* **207**:1–22 (April 1, 2016; `doi:10.4204/EPTCS.207.1`, `arXiv:1505.01326v2`, `CC-BY`; no paywalled journal extension), Section 7 (*Concluding Remarks*, p. 16).
- **Target Claim:** Unconditional positive resolution of the $n$-valued extension for all integers $n \ge 2$, all arities $k \ge 0$, and every quantifier-free IMLL / linear $\lambda$-calculus type `A` with $n$ pairwise $=_{\beta\eta\mathrm{c}}$-distinct closed linear terms `s_0, ..., s_{n-1}` (plus $n$-ary Strong Typed Böhm Theorem).

## 1. Local Deduplication & MathDiscoveries Sitemap
- **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, `51,741` B, `534` URLs, **`0` hits** for target identifiers.
- **`tools/novelty_grep.py`:** `3` lines across `2/697` files (`0.18s`), all unrelated (`watch/snapshots/watch-1/cslib_atom_2026-12-25_{0516,0615}.xml`, `Dag.buildTraceCheck_*`).

## 2. Citation Graph Audit (100% OpenAlex & S2 Closure)
Closes Gate 2's `OpenAlex $0` and `S2 429` residuals completely (`6` OA citing PDFs across `EPTCS.207.1`/`1505.01326` and `APAL 2007`/`cs/0410030` downloaded and full-text Swift `PDFKit`-scanned = **`323` pp.**, all clean).

### 2a. Primary paper (`10.4204/EPTCS.207.1` / `10.48550/arXiv.1505.01326`)
- **OpenAlex `W1947189878`:** `HTTP 200` on both DOIs; `cited_by_count=4`, **`4/4` returned**:
  1. **2018 — `W2963064928` — Satoshi Matsuoka**, *"A New Proof of P-time Completeness of Linear Lambda Calculus"* (`doi:10.29007/svwc`; OA PDF `https://easychair.org/publications/open/MWM`, `419,000` B, `12` pp.):
     - `PDFKit` scan: `16` keyword hits (`LDTr`/`LDTrHM0` for 2-valued Boolean circuits, `[8]` `arXiv:1505.01326` bib on p. 11); `[8]` ref scan: **`2` hits**, both p. 11 (*"under submission (see [8])"* and bibliography). **Clean.** *(Not seen by Gate 2.)*
  2. **2018 — `W2802667626` — Satoshi Matsuoka**, *"Direct Encodings of NP-Complete Problems into Horn Sequents of Multiplicative Linear Logic"* (*FLOPS 2018*, `doi:10.1007/978-3-319-90686-7_2`; paywalled, no OA PDF). Distinct topic; **disclosed**.
  3. **2020 — `W7149691804` — Gianluca Curzi**, *"Non-laziness in implicit computational complexity and probabilistic λ-calculus"* (PhD thesis, University of Turin, `doi:10.70675/3d9165ebz6ef8z466az84bbze0300e55d879`; OA PDF `https://iris.unito.it/bitstream/2318/2017371/2/TesiDottoratoGialucaCurzi.pdf`, `1,565,301` B, `178` pp.):
     - `PDFKit` scan: `3` keyword hits (p. 116 `Lemma 81 [65]` = Mairson–Terui `IMLL2` Boolean circuits; p. 177 bib `[69]` = `arXiv:1505.01326`). `[69]` citation scan: p. 31 notes only Matsuoka's 2-valued Strong Typed Böhm theorem for two closed terms of a given IMLL type; p. 177 bibliography. **Clean.** *(Not seen by Gate 2.)*
  4. **2026 — `W7141522272` — Satoshi Matsuoka**, *"On Representability of Multiple-Valued Functions by Linear Lambda Terms Typed with Second-order Polymorphic Type System"* (`doi:10.48550/arxiv.2603.25337`, `arXiv:2603.25337v2`; OA PDF `https://arxiv.org/pdf/2603.25337`, `346,262` B, `15` pp.; `cited_by=0` in OpenAlex):
     - **Independently verified from live PDF** (`PDFKit` `7` hits + full text of pp. 1, 3, 13): augments the linear type system with **second-order polymorphism** (`∀-Inst`, `∀-Intro`, p. 3) and encodes multiple-valued functions **only** on the single fixed polymorphic base type `T_r = ∀'a. ('a->'a)^r -> ('a->'a)` (p. 1, p. 3); cites `[19]` (`EPTCS.207.1`) solely for the 2-valued `T_2` background and reduction rules (pp. 1–3, 14). Does **not** prove $n$-valued functional completeness (nor $n$-ary Strong Typed Böhm) for arbitrary quantifier-free IMLL types `A` and arbitrary $n$ distinct closed terms. **Clean.**
- **Semantic Scholar (`DOI:10.4204/EPTCS.207.1`):** `HTTP 200`, `citationCount=2`, `2/2` returned (`arXiv:2603.25337`, `FLOPS 2018`).
- **OpenCitations (`OCv2`) & Crossref (`CR`):**
  - `eptcs207`: `OCv2 HTTP 200 n=1` (`10.1007/978-3-319-90686-7_2`), `CR HTTP 200 is-referenced-by-count=2`.
  - `arx1505`: `OCv2 HTTP 200 n=0`, `CR HTTP 404`.
  - `flops18` (`10.1007/978-3-319-90686-7_2`): `OCv2 HTTP 200 n=1` (`10.1007/978-3-030-68446-4_16`), `CR HTTP 200 is-referenced-by-count=1`.
  - `lopstr20` (`10.1007/978-3-030-68446-4_16`): `OCv2 HTTP 200 n=0`, `CR HTTP 200 is-referenced-by-count=0`.

### 2b. Dependency paper (`APAL 2007` `10.1016/j.apal.2006.06.001` / `arXiv:cs/0410030`)
- **OpenAlex `W1615262499`:** `HTTP 200` on both DOIs; `cited_by_count=11`, **`11/11` returned** (`4` overlapping with `W1947189878` above, plus `7` others):
  - **Scanned clean (`3` OA PDFs, `118` pp.):**
    - `2018 W2771980232` de Carvalho (*LMCS* 14(4:21), `lmcs.episciences.org/5020/pdf`, `1,084,072` B, `73` pp.): `1` hit (p. 69 bib `[26]`). **Clean.**
    - `2015/2016 W2964120150` de Carvalho (*CSL 2016*, `LIPIcs.CSL.2016.41.pdf`, `871,694` B, `19` pp.): `2` hits (p. 16 bib `17`). **Clean.**
    - `2012 W2138058154` Matsuoka (*MSCS 2012*, `arXiv:cs/0703018`, `322,150` B, `26` pp.): `0` hits. **Clean.**
  - **Not downloaded (disclosed):** `2020 W2998161424` Curzi–Roversi *TCS* `10.1016/j.tcs.2020.05.001` (closed Elsevier; Curzi's 2020 thesis scanned above), `2012 W1623703906` de Carvalho–Tortora de Falco *APAL* (closed ScienceDirect), `2007 W2138520644` Pagani *MSCS* (pre-2016), `2007 W1563650491` Matsuoka (pre-2016).
- **`OCv2` / `CR`:** `OCv2 HTTP 200 n=5`, `CR HTTP 200 is-referenced-by-count=6`.

## 3. Mandatory Registries, GitHub, arXiv API & Web Searches
| Source | Exact Query | Status | Result |
| --- | --- | --- | --- |
| `isitsolved.com` (`tools/isitsolved_watch.py query`) | `'1505.01326'`, `'EPTCS.207.1'`, `'Matsuoka'`, `'2603.25337'` | `rc=0` | `0` / `0` / `0` / `0`. |
| `lefttosolve.com` (`?q=`) | `1505.01326`, `matsuoka`, `strong typed bohm`, `2603.25337` | `200` | `matsuoka`: `0`; others matched unrelated substrings/terms (`31`/`2134`/`74`, top 5 checked unrelated). |
| `hexagonmath.org` | `1505.01326`, `Matsuoka`, `2603.25337` | `200` | `0` / `1` (*"The Frobenius number of Dao's cyclic semigroups"*, unrelated) / `0`. |
| `zenodo` | `"1505.01326"`, `"EPTCS.207.1"`, `"2603.25337"`, `"Strong Typed Böhm"`, `"Matsuoka" "functional completeness"` | `200` | Exact: `0`/`0`/`0`/`0`; broad: `1043` unrelated (top 3 checked). |
| `figshare` | `"1505.01326"`, `"2603.25337"`, `"Matsuoka" "Böhm"` | `200` | `5`/`5` unrelated fuzzy-numeric hits / `0`. |
| `datacite` | `"1505.01326"`, `"EPTCS.207.1"`, `"2603.25337"`, `"Strong Typed Böhm"` | `-1`/`-1`/`200`/`200` | First two timed out; `2603.25337`: `0`; `"Strong Typed Böhm"`: `1` (empty title field in response). |
| `hal` | `"1505.01326"`, `"2603.25337"`, `"Matsuoka" "linear lambda"` | `200` | `0` / `0` / `0`. |
| `GitHub` repos & issues | `"1505.01326"`, `"EPTCS.207.1"`, `"2603.25337"`, `"Matsuoka" "linear lambda"` | `200` | `1505.01326` & `EPTCS.207.1`: `0/0`; `2603.25337`: `1` unrelated repo (`KeithSyAnn_2603591_2533762`), `0` issues; `"Matsuoka" "linear lambda"`: `0` repos, `1` unrelated issue (`trureturing#30008`, Hoang–Matsuoka four-generated rings). |
| `arXiv API` | `au:Satoshi_Matsuoka AND cat:cs.LO` (and broad `au:Matsuoka`) | `200` | `8` CS.LO entries (`2603.25337v2` newest, `1902.09693v4`, `1505.01326v2`, `1301.2763v1`, `cs/0703018v24`, `cs/0410034v2`, `cs/0410030v12`, `cs/0410029v1`). No post-March-2026 CS.LO paper. |
| `search_web` | 6 queries covering Matsuoka `1505.01326`/`EPTCS.207.1`/`2603.25337`/Nagoya/AIST, `n-valued` + MLL/functional completeness, `APAL 2007` citers (`tcs.2020.05.001`, `s0960129511000582`, `apal.2012.01.004`), and `APAL 2007` Proposition numbering | OK | No resolution of the arbitrary-type $n$-valued problem found. *(Two queries returned empty summaries; retried/covered by alternate queries and live PDFs.)* |

## 4. Disclosed Residuals
1. **Closed / non-OA items:** Matsuoka *FLOPS 2018* (`10.1007/978-3-319-90686-7_2`, cited by `EPTCS.207.1`, distinct NP-complete Horn-sequent encoding topic), Curzi–Roversi *TCS 2020* (`10.1016/j.tcs.2020.05.001`, Curzi's 2020 PhD thesis scanned above), de Carvalho–Tortora de Falco *APAL 2012* (`10.1016/j.apal.2012.01.004`), and two 2007 pre-2016 items citing `APAL 2007`.
2. **DataCite timeouts:** `"1505.01326"` and `"EPTCS.207.1"` timed out (`HTTP -1`); `"2603.25337"` returned `0` and `"Strong Typed Böhm"` returned `1`.
3. **Informational citation-numbering note:** `TARGET.md` and `PROOF.md` cite `arXiv:cs/0410030v12` (Proposition 3, 5, 6); web snippets for `10.1016/j.apal.2006.06.001` show different Proposition 3/6 statements (erasability/duplicators) in secondary summaries, likely reflecting either renumbering or another section — non-blocking for novelty, noted transparently.
4. **No bypass:** No CAPTCHA, Anubis PoW, paywall, or `403`/`429` was bypassed.
