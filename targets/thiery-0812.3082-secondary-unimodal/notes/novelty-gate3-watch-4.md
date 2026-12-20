# Gate 3 FINAL Novelty Audit (`watch-4`) — `thiery-0812.3082-secondary-unimodal`

- **Verdict:** **`PASS`** (zero prior disproof, erratum, retraction, preprint, or repository collision found)
- **Timestamp:** `2026-12-20T13:31Z`
- **Role separation:** `watch-4` ∉ `{scout-1 (Step-0), watch-3 (Gate 2 #1831)}`
- **Target:** Nicolas M. Thiéry, *"Algebraic invariants of graphs; a study based on computer exploration"*, *ACM SIGSAM Bull.* **34**(3):9–20 (Sept 2000, `doi:10.1145/377604.377612`, **26.3 yrs**) / `arXiv:0812.3082v1` (`2008-12-16`, **18.0 yrs**), §9 **`Conjecture 9.3`** (`main.tex` L1431–1436, verified directly); **`FALSE`** via $V_4 \le S_4$, $C_6 \le S_6$, $C_3 \times C_3 \le S_6$, and $\mathcal{G}_4 = S_4$ on $E(K_4)$.

## 1. Independent Citation Graph, CrossRef & Primary/Citer `.src` Verification (`#1245` / `#1653`)

- **`0812.3082.src` (`main.tex` L1369–1450):** Confirmed verbatim `Conjecture 9.3` (L1431–1436), distinct from MGS-unimodality counterexamples (`GL(C^2)` at L1392–1403, `A_n` at L1422–1426).
- **Semantic Scholar (`S2 ARXIV:0812.3082/citations`):** `200 OK`, **`43/43 next=None`** (independently confirming all `43` citers across 2001–2026).
- **Reconciliation of `OA W1974704708` `2026:9` vs `S2=8`:** `S2` lists `8` 2026 items (`2611.05366`, `2610.26612`, `2610.23034`, `2606.26244`, `2605.17501`, `2604.16567`, `2601.17583`, `zenodo.25218612`) **plus** `2501.17504` whose journal publication *JSC* **2026** (`10.1016/j.jsc.2026.102637`) accounts for the 9th 2026 citation (likely; `OA filter=cites:` remains `HTTP 429` daily-capped — still flagged for `watch/quota.txt`).
- **CrossRef (`api.crossref.org/works/<DOI>` — `16/16 200 OK`, all `upd=None`):**
  - Target: `10.1145/377604.377612` (`ref=11`, JATS abs read).
  - 7 older non-arXiv citers: `10.1090/crmp/035/20` (`ref=0`), `10.1007/978-3-662-48422-7_5` (`ref=1`), `10.1090/surv/181/05` (`ref=0`), `10.1007/S00026-008-0349-Y` (`ref=5`), `10.55016/ojs/cdm.v17i1.69514` (`ref=3`, JATS abs read — profile/algebras), `10.1016/j.jsc.2008.02.012` (`ref=30`, Kemper separating invariants), `10.1007/978-3-319-23021-4_6` (`ref=3`).
  - 8 2001–2026 citers: `10.1016/j.jsc.2026.102637`, `10.1016/j.jpaa.2024.107693`, `10.1090/noti2760`, `10.1016/j.jpaa.2021.106904`, `10.1007/978-3-319-65874-2_9`, `10.1016/j.crma.2004.09.012` (JATS abs read), `10.1016/S0764-4442(01)02137-1`, `10.1109/FOCS.2012.15`.
- **Direct `.src` verification (incl. newly fetched `math/0703035v3`):**
  - `math/0703035.src` (King/Kemper-style MGS computation, found by synonym-shift arXiv query): `0` `unimod` hits; `L789–791` `ThieryPersonal` concerns char `0` vs non-modular char `p` MGS degrees only.
  - `2605.17501.src`: cites Thiéry only for low-degree HSOP conjecture (`L1095`).
  - `2507.20037.src`: cites Garsia–Stanton only for boolean-complex face rings.
  - `0912.2619.src` (Thiéry 2009 HDR): `main.tex:1546` still refers to unimodality as a conjecture.
- **`Zenodo 25218612` (`25218613`, `2026-12-15`, A. A. Raoui):** Verified directly via Zenodo API — disproves Pouzet–Thiéry algebraic reconstructibility of trees (first counterexamples on 12 vertices), unrelated to Conjecture 9.3.

## 2. Independent `#1194` GitHub, Live `arXiv`, Aggregators & Web Synonym-Shift

- **GitHub API (`#1194`, `6/6 200 OK`):**
  - `search/repositories`: `"secondary invariants" unimodal` (`0`), `"invariant ring" unimodal` (`0`).
  - `search/issues`: `"h-vector" "permutation group" "unimodal"` (`15` noise; top-4 inspected), `"Hironaka decomposition" "unimodal"` (`0`), `"10.1145/377604.377612"` (`0`), `"0812.3082"` (`0`).
- **Live `tools/arxiv_fetch.py query --no-cache` (`4/4`):**
  - `all:"secondary invariants" AND all:"permutation"` (`2`: `1110.3849v1`, `math/0703035v3` — both scanned, `0` unimod hits).
  - `all:"h-vector" AND all:"permutation group"` (`0`), `all:"non-unimodal" AND all:"invariant ring"` (`0`), `all:"Hilbert series" AND all:"non-unimodal" AND all:"invariant"` (`0`).
- **Aggregators & local:**
  - `Figshare`: `0812.3082` (`5` unrelated fertilizer/cognitive/Lindahl/medical/coin items), `secondary invariants unimodal` (`0`), `Hironaka decomposition unimodal` (`0`).
  - `HexagonMath`: `3/3 total=0`.
  - `Zenodo` (quoted explicit-`AND`, `Accept: application/json`): `"0812.3082"` (`0`), `"secondary invariants" AND "unimodal"` (`0`), `"Hironaka decomposition" AND "unimodal"` (`0`), `"Thiery" AND "unimodal"` (`1`: `21715748` El Niño climate report, unrelated).
  - Local: `tools/novelty_grep.py` (`0`), `tools/isitsolved_watch.py` (`secondary invariants` `{}`, `0812.3082` `{}`, `thiery` `2` unrelated, `invariant ring` `1` Virasoro), `watch/snapshots/**/*` (`0` hits).
- **Web search (`search_web`, `8/8` queries, no `chrome-devtools`):**
  - Exact sequence searches (`"1, 0, 2, 0, 2, 0, 1"`, `"1, 0, 1, 2, 2, 2, 4, 3, 3, 4"`, `"17, 16, 17"`), `"secondary invariants" "not unimodal"/"non-unimodal"/"counterexample"`, `"Thiéry" "Conjecture 9.3"`, `"elementary symmetric" "secondary invariants" "unimodal"`, `"Klein four"/"V_4" "secondary invariants" "unimodal"`, `"Derksen" "Kemper" "secondary invariants" "unimodal"`, and `"Computing Minimal Generating Sets of Invariant Rings of Permutation Groups" "unimodal"` — zero prior disproofs found.

## 3. Disclosed Residuals

- **`OA filter=cites:` daily `$0` cap `HTTP 429`:** flag **`W1974704708`** (`cit=41`, `2026:9` — likely explained by `8` S2 2026 items + `2501.17504` *JSC 2026*) in `watch/quota.txt`.
- **Paywalled / unread full texts:** `10.1145/377604.377612` *ACM SIGSAM* 2000 VoR (verified via author's `0812.3082v1` upload), `zenodo.25218612` PDF (API description verified), older non-arXiv citers lacking CrossRef JATS abstracts (`10.1090/crmp/035/20`, `10.1007/978-3-662-48422-7_5`, `10.1090/surv/181/05`, `10.1007/S00026-008-0349-Y`, `10.1016/j.jsc.2008.02.012`, `10.1007/978-3-319-23021-4_6`, `10.1016/j.jpaa.2024.107693`, `10.1090/noti2760`, `10.1016/j.jpaa.2021.106904`, `10.1007/978-3-319-65874-2_9`, `10.1109/FOCS.2012.15`), and GH tail `"h-vector" "permutation group" "unimodal"` (`15` hits, top-4 inspected).
