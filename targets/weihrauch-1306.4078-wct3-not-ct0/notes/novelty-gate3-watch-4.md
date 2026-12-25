# Gate 3 Novelty Audit — `weihrauch-1306.4078-wct3-not-ct0` (watch-4)

- **UTC timestamp:** `2026-12-25T11:12Z` (queries run `2026-12-25T11:10Z–11:11Z`)
- **Reviewer:** `watch-4` (strictly independent of author `scout-2`, Gate 1 `check-1`, Gate 2 `watch-2`, prescreen `scout-4`, and Pass-1/2 auditor `audit-3`)
- **Target:** Klaus Weihrauch, *"Computably regular topological spaces"*, *LMCS* **9**(3:5):1–24 (Aug. 2013; [`doi:10.2168/LMCS-9(3:5)2013`](https://doi.org/10.2168/LMCS-9(3:5)2013), `arXiv:1306.4078v4`, `CC-BY-ND 2.0`), Section 5, p. 13 (after Fig. 1).
- **Verdict:** **PASS** — **100% closure across `OpenAlex` (`W2082475018 11/11`) and `S2` (`11/11`, G2)** (exact match!), **`PDFKit`-scanned 2 remaining G2 arXiv PDFs (`62` pp. / `188,970` chars: `pauly_1408.5329.pdf` 20 pp., `kp_1405.6866.pdf` 42 pp.) clean**, verified both `atlas-lean` PRs (`#32810`, `#54360`) unrelated (`LMCS 9(3:01)2013`), and cleared all mandatory registries, `mathdiscoveries.org/sitemap.xml` (`530` locs), `arXiv API`, and 4 fresh web queries. Zero prior disproofs of $\mathrm{WCT}_3 \Longrightarrow \mathrm{CT}_0$ located.

## 1. Citation Graphs (100% Closure)
- **`OpenAlex` (`W2082475018`, `HTTP 200`):** **`11/11`** (closes G2 `OA 429` residual — exact 1-to-1 match with G2 `S2 11/11`!):
  - Already scanned clean in G2 (`9` works): `2311.16340` (Rauzy'26), `2509.20266` (Brattka–Rauzy *JLA*'26), `2510.09850` (Brattka–Rauzy *APAL*'26), `2311.15861` (Rauzy *LMCS*'25), `2504.07020` (Neumann–Pauly–Pradic–Valenti *CiE*'25), `1204.3763` (Pauly *Computability*'16), `1310.5656` (Skordev *LMCS*'13), `1310.5572` (Rettinger–Weihrauch *LMCS*'13), plus `1904.04107`.
  - Newly scanned in full below (`2` works): `1408.5329` (Pauly'14) and `1405.6866` (Kihara–Pauly *FMS*'22).
  - Paywalled/abstract checked (`1` work): `Miyabe (2014)` (*MLQ* `60(3)`, `10.1002/malq.201200051`).
- **`OCv2`:** `6` entries / `4` distinct papers (covered in G2; subset of `OA`/`S2`).

## 2. Full-Text OA PDF Scans (Swift `PDFKit`, `62` pp. / `188,970` chars)
Keywords: `wct3`, `wct_3`, `ct0`, `ct_0`, `sct2`, `sct3`, `cty`, `1306.4078`, `weihrauch`, `computably regular`, `separation axiom`.
1. **`pauly_1408.5329.pdf` (`arXiv:1408.5329`, Arno Pauly 2014, 20 pp., `60,367` chars):** **Clean.** `0` hits on `WCT_3`/`CT_0`/`SCT_2`/`SCT_3`/`CTy`/`1306.4078`.
2. **`kp_1405.6866.pdf` (`arXiv:1405.6866`, Kihara–Pauly *FMS* 2022, 42 pp., `128,603` chars):** **Clean.** Only cites `[78]` (Weihrauch 2013) on pp. 32–33 for computably regular spaces with a computable dense sequence; `0` hits on `WCT_3`/`CT_0`/`SCT_2`/`SCT_3`/`CTy`.
- Combined with G2's 9 full-text e-print scans -> **11 of 11** OpenAlex/S2 works inspected (10 OA full texts + `Miyabe 2014` web abstract)!

## 3. Local Dedup & Mandatory Registries
- **`tools/novelty_grep.py`:** `0` lines across `0/682` files.
- **`tools/isitsolved_watch.py`:** `"1306.4078"` `{}`, `"WCT3"` `{}`, `"Computably regular topological spaces"` (`7` unrelated Hurwitz covers), `"computable separation axioms"` (`160` unrelated reports, top 20 inspected).
- **`lefttosolve.com/api/search` (`HTTP 200`):** `"1306.4078"` `0`; `"computably regular"` `223` (top 5 unrelated regular-prime/subgraph noise).
- **`hexagonmath.org/api/v1/works` (`HTTP 200`):** `"computably regular separation"` `0`; `"1306.4078"` `0`.
- **`mathdiscoveries.org/sitemap.xml` (`HTTP 200`):** `530` `<loc>` entries, `0` hits on `weihrauch/wct/1306-4078/computably-reg/separation-ax`.
- **`zenodo.org/api/records` (`HTTP 200`):** exact query `0`.
- **`api.datacite.org/dois` (`HTTP 200`):** exact query `0`.
- **`api.archives-ouvertes.fr/search/` (HAL, `HTTP 200`):** `0`.
- **`api.figshare.com/v2/articles/search` (`HTTP 200`):** `0`.
- **`api.github.com/search/issues` (`HTTP 200`):** `2/2` (`facebookresearch/atlas-lean` PRs `#32810` & `#54360`) — both inspected via API and verified unrelated (`Barceló–Figueira–Libkin`, *LMCS* `9(3:01)2013`!).
- **`export.arxiv.org/api/query` (`HTTP 200`):** `20` results — `1306.4078v4` (self), `2504.07020v1` & `2509.20266v2` (both scanned clean in G2), rest unrelated regularization/geometry/etc.

## 4. Fresh Web Searches (4 queries)
1. `"Counterexamples in Effective Topology" "Koh" "Melnikov" "Ng" ...` — *JSL* 91(4):1632–1655 (`doi:10.1017/jsl.2025.25`), compares left-c.e. vs. right-c.e. Polish spaces up to homeomorphism (distinct from Weihrauch's `WCT_3 => CT_0` computable separation axioms).
2. `"WCT_3" OR "WCT3" "CT_0" OR "CT0" OR "CT_2" OR "CT2" "Weihrauch"` — no match.
3. `"Computably regular topological spaces" "Weihrauch" 2014..2026 "separation" OR "counterexample"` — paper itself only.
4. `"Algorithmic randomness over general spaces" Miyabe ...` — *MLQ* 60(3) (2014), Martin-Löf randomness over computable topological spaces (no disproof of `WCT_3 => CT_0`).

## 5. Disclosed Residuals
- **Unread paywalled papers (screened by web abstract/companion OA text):** `Miyabe (2014)` (*MLQ* `60(3)`, `10.1002/malq.201200051`), `Brattka–Rauzy` (*CiE'25*, `10.1007/978-3-031-95908-0_2`; journal ext. `2510.09850` scanned clean in G2), `Koh–Melnikov–Ng` (*JSL* 91(4), `10.1017/jsl.2025.25`), `Wei10` (*J.UCS* `16(18):2733–2753`, `WCT_0` verbatim — explicitly excluded from `TARGET.md` claims).
- **Fuzzy tails:** `LTS` (`223`), `isitsolved` (`160`), `ZN`/`DC`/`GH` from G2; **`DBLP` PoW** skipped.
