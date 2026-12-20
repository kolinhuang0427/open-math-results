# Gate 3 FINAL Novelty Audit (`watch-3`) — `bisi-1012.5486-formally-compatible`

- **Verdict:** **`PASS`** (zero prior disproof, proof, erratum, retraction, or preprint/repository collision found; **confirmed still explicitly OPEN in the authors' 2022 *IJAC* follow-up!**)
- **Timestamp:** `2026-12-20T12:58Z`
- **Role separation:** `watch-3` ∉ `{Step-0 scout-2, Gate 2 watch-4 #1786}`
- **Target:** Cinzia Bisi & Giampiero Chiaselotti, *"Extension results for boolean maps and a class of systems of linear inequalities"*, `arXiv:1012.5486v1` (`2010-12-25`, **16.0 yrs**, sole version), §3 Open Problems `Q2` and `Q3` (single gzipped `.tex` in `1012.5486.src`, L1534–1540; **also restated verbatim as OPEN in Bisi–Chiaselotti–Gentile 2021/2022, *IJAC* `10.1142/s0218196722500060`, §7 p. 20**); **`FALSE`** for both `Q2` and `Q3` at $(n, r) = (7, 3)$.

## 1. Verbatim Primary Source & 2022 Successor PDF (`#1245` / `#1653`)

- **`1012.5486.src` (single gzipped `.tex`, 1,971 lines):** Re-verified verbatim L1525–1546 (`Q2`: $\chi(W_+CTSyst(n,r)) = \mathcal{FC}_+(n,r)$? `Q3`: $\chi(W_-CTSyst(n,r)) = \mathcal{FC}_-(n,r)$?, non-total remark on L1542). Live `tools/arxiv_fetch.py abs 1012.5486 --no-cache` confirms `v1` (`2010-12-25`) sole version.
- **`1004.1724.src`:** Verified directly: its `First/Second Open Problem` (L1556–1557) are $B(n,r)=RB(n,r)$ and $WB(n,r)=RWB(n,r)$ (different from `Q2`/`Q3` on $\mathcal{FC}_\pm$).
- **Full green-OA PDF read — Bisi–Chiaselotti–Gentile 2021/2022, *IJAC* **32**(1):127–157, `doi:10.1142/s0218196722500060`:** Fetched `https://sfera.unife.it/retrieve/e309ade4-d74f-3969-e053-3a05fe0a2c94/BCGLastV%20%281%29.pdf` (`200 OK`, `404,880 B`, extracted via macOS `PDFKit`, temp files deleted). Renames *compatible* → *consistent* and *formally compatible* → *formally consistent*. Notes on p. 19 (L1075) that `[6]` (`1004.1724`) was refuted at $(6,3)$, then in **§7 Open Problems (p. 20, L1131–1137)** explicitly **RE-STATES `Q2` and `Q3` as open** for total systems and total 2-valued maps (Example 7.5 only rules out non-total systems).

## 2. Closed Gate 2 Residuals & 2nd/3rd-Hop Citation Graph

- **Semantic Scholar (ALL Gate 2 `429`s closed, ALL `next=None`!):**
  - `ARXIV:1012.5486/citations`: `200`, **`3/3 next=None`** (`ejc.2012.03.001`, `1102.4761`/`1155/2012/847958`, `CorpusId:250523499`).
  - `ARXIV:1102.4761/citations`: `200`, **`8/8 next=None`** (all sandpile/signed-partition/MMS/`Lattices of partial sums` papers).
  - **`CorpusId:250523499/citations` (*Lattices of partial sums*, 2014/2015):** `200`, **`2/2 next=None`**: `10.1007/s10231-016-0608-1` (`CR 200`, *The adjacency matrix of a graph as a data table: a geometric perspective*, unrelated) & `10.18576/AMIS/100111` (`OA` abs read: *Rough Sets for $n$-Cycles and $n$-Paths*, unrelated).
  - `DOI:10.1515/advgeom-2012-0027/citations`: `200`, **`6/6 next=None`**.
  - `DOI:10.1142/s0218196722500060/citations` (BCG 2022): `200`, **`1/1 next=None`** (`10.1016/j.aam.2024.102778`, `OA` abs read: pairings/Moore set systems/simplicial complexes).
  - `DOI:10.1016/j.aam.2024.102778/citations` (3rd-hop!): `200`, **`3/3 next=None`**: `10.1007/s11565-026-00741-1` (2026, `OA` abs read: Moore subcategories, unrelated), `10.1016/j.jalgebra.2024.10.031` (2024, `OA` abs read: categorical cryptomorphisms, unrelated), and its 2025 review (`CorpusId:297203723`).
- **CrossRef (`4/4 200 OK`, polite `mailto` UA, all `upd=None`):** `10.1515/advgeom-2012-0027` (`abs_len=357`), `10.1142/s0218196722500060` (`abs_len=1371`), `10.1016/j.aam.2024.102778`, `10.1016/j.ejc.2012.03.001`.
- **OpenAlex single-work (`filter=cites:` `HTTP 429`):** `W1544638576` (`1012.5486`, `cit=4, retr=False, cby=[2014:1,2012:3]`), `W2088920681` (`advgeom-2012-0027`, `cit=29, cby=[2021:1,2019:2,...]`), `W2095631030` (`1102.4761`, `cit=9, cby=[2021:1,2015:2,...]`), `W3214981678` (`s0218196722500060`, `cit=1, cby=[2024:1]`), `W4402440705` (`aam.2024.102778`, `cit=2, cby=[2026:1,2024:1]`), `W2054821572` (`ejc.2012.03.001`, `cit=4, cby=[2014:1,2013:2,2012:1]`).

## 3. Independent `#1194` GitHub, Live arXiv, Aggregators & Web

- **GitHub API (`#1194`, `8/8 200 OK`):** `search/issues`: `"formally compatible" "boolean"` (`41`, top-5 unrelated), `"W_+CTSyst"` (`0`), `"CTSyst"` (`0`), `"Bisi" "Chiaselotti"` (`0`), `atlas-lean "Chiaselotti"` (`0`), `trureturing "qualitative probability"` (`6`, top-5 unrelated); `search/repositories`: `2/2 = 0` (`"Chiaselotti" boolean`, `1012.5486`).
- **Live `tools/arxiv_fetch.py query --no-cache` (`4/4`):** `Bisi AND Chiaselotti` (`3`: `1102.4761v1`, `1012.5486v1`, `1004.1724v3`), `1012.5486 OR (formally compatible AND boolean)` (`0`), `qualitative probability` (`0`), `real subset sums` (`0`).
- **Aggregators:** `Figshare` (`5` noise / `0`), `HexagonMath` (`0/0/0`), `Zenodo` (`1` / `0`).
- **`search_web` (`4` synonym-shift queries incl. `Kraft`/`Fishburn`/`Farkas`/`qualitative probability`/`comparative probability`, Sanahuja 2015, BCG 2022, CGO 2014):** Zero disproofs of total `Q2`/`Q3` found (Sanahuja 2015 `naturalspublishing.com` snippet confirms no `Q2`/`Q3`/counterexample markers).

## 4. Disclosed Residuals (for `RESULTS.md` & `watch/quota.txt`)

- **`OA filter=cites:` `HTTP 429` daily cap:** flag `W1544638576` (`1012.5486`, `cit=4`), `W3214981678` (`s0218196722500060`, `cit=1`, covered by `S2 1/1`), `W2088920681` (`advgeom-2012-0027`, `cit=29` vs `OC=21`, no cites post-2021), and `W2095631030` (`1102.4761`, `cit=9`, no cites post-2021) in `watch/quota.txt` pending post-OA-reset re-check.
- **Unread full PDFs / HTTP 500:** `naturalspublishing.com/Article.asp?ArtcID=8580` (Sanahuja 2015) returned `HTTP 500` (not bypassed; full abstract & site-search checked); `CGO 2014` full PDF & `10.1016/j.ejc.2012.03.001` full PDF unread (`s10231-016-0608-1` title/CR checked, `abs` empty).
- **Generic GH tail:** `"formally compatible" "boolean"` (`41` hits, top-5 unrelated).
