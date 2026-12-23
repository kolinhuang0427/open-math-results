# Gate 3 Final Novelty Receipt — `grandi-cs0308029-alcn-comp-inv`

- **Reviewer:** `watch-2` (fresh final Gate 3 reviewer vs author `scout-1`, Gate 2 `watch-1`, and Pro auditor `audit-1`)
- **Timestamp (UTC):** `2026-12-23T06:27:15Z–06:30:00Z`
- **Verdict:** **`PASS`** (zero prior resolutions of pure $\mathcal{ALCN}(\circ, ^-)$ found; closed 4 additional `2020–2025` SHACL `.src` residuals from Gate 2 L43 and independently confirmed `facebookresearch/atlas-lean#11222` marks $\mathcal{ALCN}(\circ, ^-)$ open)
- **Target:** `targets/grandi-cs0308029-alcn-comp-inv/` (`status: audited`, `AUDIT.md` `PASS`) — Fabio Grandi, *"On Decidability of Expressive Description Logics with Composition of Roles in Number Restrictions"*, `arXiv:cs/0308029v1` (*LPAR 2002*, `doi:10.1007/3-540-36078-6_14`).

## 1. Source & Sibling Verification
- `tools/.arxiv_cache/eprint/cs_0308029.src`: gzipped single `.tex`, `32,041 B`, gz SHA-256 `527aab7fa6a4a160f27674a4928c9b9a97ecb80873550d7112ea12ef3903046d`, decompressed `115,371 B` / `2,185` lines.
- Verified verbatim: `L446–455` (*"whereas decidability of `pure' $\mathcal{ALCN}(\circ, ^-)$ remains an open question"*), Fig. 5 `L1886` (uncolored/open), `L1987–1990` (Conclusions).
- `ls targets/ | grep -i grandi` → 3 distinct targets: `alcn-comp-inv` (this), `alcq-comp-union` (`IIS-C-3625`), `alcq-comp-compl`.

## 2. Local & Competing-Campaign Trackers
- `tools/novelty_grep.py "0308029" "36078-6_14" "ALCN" "Grandi" "role composition" "pure ALCN"` → `3` unrelated lines across `3/466` files (`trureturing` code identifiers + French *"grandissante"*).
- `tools/isitsolved_watch.py query --no-fail`: `cs/0308029`, `0308029`, `Grandi` → only `IIS-C-3625` (distinct sibling `alcq-comp-union`); `10.1007/3-540-36078-6_14`, `ALCN`, `Baader` → `{}` (`0` each). (Initial query returned transient `HTTP 500`, subsequent queries `200 OK`.)
- **GitHub REST API (`#1507`):**
  - Directly inspected `facebookresearch/atlas-lean#11222` (body + comments): explicitly logs *"the open ALCN(∘,⁻) case at line 15"*.
  - `search/issues?q=ALCN+inverse+composition` → `2` (`atlas-lean#11222`, unrelated `bainluck#12779`).
  - `search/repositories?q=ALCN+inverse` → `0`.

## 3. Citation Graph & Newly Closed SHACL `.src` Residuals (from G2 L43)
- **CrossRef:** `10.1007/3-540-36078-6_14` `200` (`cited=3`, `upd=None`); `10.1093/logcom/9.3.319` (`BS99`) `200` (`cited=27`, `upd=None`).
- **OpenCitations v2:** `10.1007/3-540-36078-6_14` → `2`; `10.48550/arxiv.cs/0308029` → `0`; `10.1093/logcom/9.3.319` → `27`.
- **Closed G2 L43 residual — `.src`-scanned 4 `2020–2025` SHACL follow-up papers (per `#1288`):**
  1. `arXiv:2108.06096` (Bogaerts–Jakubowski–Van den Bussche, *SHACL: A Description Logic in Disguise*, LPNMR 2022, 6 files): `0` Grandi/`ALCN` hits (`1` BHLS textbook bib entry).
  2. `arXiv:2009.09806` (Pareti et al., *SHACL Satisfiability and Containment*, ISWC 2020, 13 files): `0` hits.
  3. `arXiv:2108.13063` (Pareti et al., *Satisfiability and Containment of Recursive SHACL*, JWS 2022, 19 files): `1` hit (`SectionV.tex:L944`, inspected `L936–970` — Schmidt-Schauß 1989 role-value maps in $\mathcal{ALC}$, not pure $\mathcal{ALCN}(\circ, ^-)$).
  4. `arXiv:2502.01295` (*Common Foundations for SHACL, ShEx, and PG-Schema*, WWW '25, 21 files): `0` hits.
- (Prior closure already verified in `AUDIT.md` §4: exact `5/5` LPAR'02 + `1/1` `cs/0308029` S2=OA count closure, `38/38` S2 `BS99` citers, `2008.13603`, Brenas 2016 PDF, Nicholson 2023 PMC XML, `2002.06072`.)

## 4. External Registries & Web
- **DataCite (`#1171`):** `"10.1007/3-540-36078-6_14"` = `0`, `"role composition" AND "number restrictions" AND "undecidable"` = `0`.
- **Zenodo (`#1171`):** `"ALCN" AND "inverse"` = `0`, `"0308029"` = `0`, `"role composition" AND "number restrictions"` = `0`.
- **Figshare:** `2` queries → `0/0`.
- **HAL:** `2` queries → `0/0`.
- **HexagonMath (`#2124`):** `4` queries (`limit=15`, `next_cursor=None`) → `0/0/0/0`.
- **Palomar (`rev=3950`):** `5` queries (`0308029`, `ALCN`, `Grandi`, `role composition`, `description logic`) → `0/0/0/0/0`.
- **`search_web` (`#1486` incl. `WRS-P`):** `4` queries (3 SHACL papers + `WRS-P`) → `0` prior resolutions of pure $\mathcal{ALCN}(\circ, ^-)$.

## 5. Residuals / Not Covered (Disclosed)
- **OpenAlex & Semantic Scholar:** `HTTP 429` (shared-IP daily/burst cap; not hammered). Note `29/67` extra OA `BS99` citers beyond S2's `38` remain unenumerated (`AUDIT.md` §4), while Grandi's own seeds have exact `5/5` + `1/1` S2=OA closure.
- **DataCite timeouts:** `"ALCN" AND "inverse" AND "composition"` and `"0308029"` timed out (covered in G2: `1` self, `3` unrelated).
- **Non-OA / paywalled:** *LPAR 2002* Springer VoR (`10.1007/3-540-36078-6_14`), `CorpusId:7564581` (*ALCN(o, t)*), `BS99` PDF, Zolin DL Complexity Navigator, and `DBLP` Anubis PoW (`202`, not bypassed).
- **`isitsolved_watch.py`:** initial transient `500` before `200` on 6/6 ID+author queries (`Sattler`, `role composition`, `unqualified number restrictions` stopped/omitted? verified `0` in G2).
