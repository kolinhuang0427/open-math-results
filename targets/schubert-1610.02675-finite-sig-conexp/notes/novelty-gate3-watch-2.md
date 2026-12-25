# Gate 3 Independent Novelty Audit — `schubert-1610.02675-finite-sig-conexp` (`watch-2`)

- **Reviewer:** `watch-2` (independent of `scout-2`, `audit-3`, and Gate 2 reviewer `watch-4` — `watch-2` neither authored nor Gate-2'd this target)
- **UTC timestamp:** `2026-12-25T12:00:00Z` (evidence gathered `2026-12-25T11:55Z–12:00Z`)
- **Primary source:** Aleksy Schubert, Paweł Urzyczyn, and Konrad Zdanowski, *"On the Mints Hierarchy in First-Order Intuitionistic Logic"*, *Logical Methods in Computer Science* **12**(4:11):1–25 (`2016`), `doi:10.2168/LMCS-12(4:11)2016`, `arXiv:1610.02675v3` (`OA:W2949087362`); preliminary version *FOSSACS 2015*, LNCS 9034:451–465, `doi:10.1007/978-3-662-46678-0_29` (`OA:W340875578`).
- **Target claim:** Negative answer (assuming $\mathrm{PSPACE} \ne \mathrm{co}\text{-}\mathrm{NEXPTIME}$) to §7 p. 24 after Corollary 6.11 (*"perhaps Corollary 6.11 can be improved down to Pspace?"*): even for $\Sigma = \{Q\}$ (one binary predicate, free variables allowed), $\Sigma_1$ provability in intuitionistic $(\forall, \to)$ logic is $\mathrm{co}\text{-}\mathrm{NEXPTIME}$-complete; closed $\Sigma_1$ sentences collapse to $\mathrm{PSPACE}$.
- **Verdict:** **`PASS`** — **zero** prior resolutions found across all refreshed citation graphs, registries, GitHub, `mathdiscoveries.org`, and **126 pages** of newly scanned citing PDFs (including 3 of `watch-4`'s unread items plus a newly surfaced 2024 `OA` citer).

---

## 1. Citation Graph Closure (Closes G2 `OpenAlex` & `Crossref` Gaps)

| Source | Identifier / Query | HTTP | Result |
| --- | --- | --- | --- |
| **OpenAlex (`LMCS'16`)** | `W2949087362` (`10.2168/LMCS-12(4:11)2016`) `filter=cites:` | `200` | `cited_by_count=8`, **`7/7` returned**. All match G2 `S2` except **new citer** `2024 W4403797114` (`arXiv:2409.18089`, Brunner–Morgan–Pinto, *Some contributions to presheaf model theory* — PDFKit-scanned clean below). |
| **OpenAlex (`FOSSACS'15`)** | `W340875578` (`10.1007/978-3-662-46678-0_29`) `filter=cites:` | `200` | `cited_by_count=10`, **`9/9` returned**. All overlap `S2 LMCS'16` except `2021 W2951910900` (`10.1093/logcom/exab069`, Zielenkiewicz–Schubert *JLC 2021/22*, journal version of `arXiv:1608.05698` scanned in G2; OUP PDF returned `403`, stopped cleanly). |
| **Semantic Scholar (`LMCS'16`)** | `DOI:10.2168/LMCS-12(4:11)2016` | `200` | **`17/17` returned (`next=None`)**, matching G2. Surfaced author-hosted OA PDF `http://www.mimuw.edu.pl/%7Ealx/positive2conexp.pdf` for *TOCL 2016* (`10.1145/2981544`) — PDFKit-scanned clean below. |
| **OpenCitations v2 (`LMCS'16`)** | `doi:10.2168/LMCS-12(4:11)2016` | `200` | `n=3` (subset of `S2 17/17`). |
| **Crossref (`LMCS'16`)** | `10.2168/LMCS-12(4:11)2016` | `200` | `is-referenced-by-count=3` (closes G2 `CR 429`). |

---

## 2. Independent Full-Text PDFKit Scans (4 PDFs, 126 Pages Total)

Regex: `(?i)(co-?nexp|conexp|pspace|finite\s+signature|single\s+(binary|predicate)|corollary\s*6\.11|6\.11|mints\s+hierarchy|single-?symbol|arity-?bounded|1610\.02675|LMCS-12\(4:11\)|FOSSACS\s*2015)`.

1. **`positive2conexp.pdf`** (`18` pp., `317,898` B — Schubert–Urzyczyn–Walukiewicz-Chrząszcz, *ACM TOCL 2016*, `10.1145/2981544`, closes G2 unread): **`1` hit** (p. 17: *"A related issue is the complexity of other classes of the Mints hierarchy..."* — remark only, no §7 resolution).
2. **`arx_2409_18089.pdf`** (`69` pp., `766,179` B — Brunner–Morgan–Pinto 2024, `arXiv:2409.18089`, **new `OA` citer**): **`1` hit** (p. 69 bibliography entry only).
3. **`fscd2016_12.pdf`** (`16` pp., `547,639` B — Benke–Schubert–Walukiewicz-Chrząszcz, *LIPIcs.FSCD.2016.12*, closes G2 unread): `22` broad hits (all $\Sigma_1$ `EXPSPACE`-completeness and closed ML `PSPACE`-completeness), **`0` narrow hits** (`co-NEXP`, `finite signature`, `single binary/predicate`, `6.11`, `arity-bounded`).
4. **`types2014_251.pdf`** (`23` pp., `649,934` B — Schubert–Urzyczyn–Walukiewicz-Chrząszcz, *LIPIcs.TYPES.2014.251*, closes G2 unread): **`1` hit** (p. 23 bibliography entry only).

*(Direct download of `https://pmc.ncbi.nlm.nih.gov/articles/PMC7324019/pdf/` for Czajka IJCAR 2020 returned `21,528` B HTML viewer/gate; skipped without bypass. `https://academic.oup.com/logcom/article-pdf/32/3/554/43365799/exab069.pdf` returned HTTP `403`; skipped without bypass.)*

---

## 3. Mandatory Registries, `mathdiscoveries.org`, GitHub, Local Grep & arXiv

| Source | Exact Queries | HTTP / Status | Result |
| --- | --- | --- | --- |
| **`mathdiscoveries.org/sitemap.xml`** | Live sitemap fetch + keyword match | `200` (`51,528` B, `532` URLs) | **`0` hits**. |
| `isitsolved.com` (`tools/isitsolved_watch.py query`) | `1610.02675`, `Mints hierarchy`, `Urzyczyn`, `Zdanowski`, `Corollary 6.11` | `rc=0`/`2` | `0` / `0` / `0` / `0` / `outclaim:3, report:181` (unrelated: Rényi CMI, Frankl height 5, pair-correlation constants). |
| `lefttosolve.com` (`/api/search`) | `1610.02675`, `mints hierarchy`, `urzyczyn`, `zdanowski` | `200` | `0` / `1` (`mo-471046` inverted iterative hierarchy) / `0` / `1` (`mo-224992` Grzegorczyk). |
| `hexagonmath.org` (`/api/v1/works`) | `1610.02675`, `Mints hierarchy`, `Urzyczyn`, `Zdanowski` | `200` | `0` / `0` / `1` (System $F_\omega$ typability) / `0`. |
| `zenodo.org` | `"1610.02675"`, `"Mints hierarchy"`, `"Urzyczyn" "Zdanowski"` | `200` | `0` / `0` / `33` (unrelated molluscs/microbiome/history). |
| `api.figshare.com` (v2 POST) | `"1610.02675"`, `"Mints hierarchy"`, `"Urzyczyn" intuitionistic` | `200` | `8` (unrelated spectroscopy/coins/fungi) / `0` / `10` (unrelated risk/slope/fracture). |
| `api.datacite.org` | `10.2168/LMCS-12(4:11)2016`, `"1610.02675"`, `"Mints hierarchy"` | `200` | `0` / `0` / `3` (`1610.02675`, `LIPIcs.FSCD.2016.12`, `1804.10004` — all checked). |
| `HAL` (`api.archives-ouvertes.fr`) | `"1610.02675"`, `"Mints hierarchy"`, `Schubert Urzyczyn Zdanowski` | `200` | `0` / `0` / `0`. |
| **GitHub API (inspected)** | `issues:"1610.02675"`, `repos:"Mints hierarchy"`, `issues:"Mints hierarchy"` | `200` | `issues:"1610.02675"`=`2` (`facebookresearch/atlas-lean#51701` $\Delta_2$ undecidability & `#11250` roadmap — verified, neither touches §7); `repos:"Mints hierarchy"`=`3` (all `MinT hierarchical reconciliation` forecasting repos); `issues:"Mints hierarchy"`=`89` (top 3: `atlas-lean#51701`, `#37740` [closed syntax-only PR, body verified via core API], `#11250`; rest of top 15 are ID-minting/unrelated). |
| `arXiv API` | `mints_hier`, `suz_intuitionistic`, `1610_02675` | `200` | `2` (`1804.10004v2`, `1610.02675v3`) / `5` (`2405.05670v2`, `1804.10004v2`, `1612.07167v1`, `1610.02675v3`, `1608.05698v1`) / `0`. |
| `tools/novelty_grep.py` | `"1610.02675" "LMCS-12(4:11)" "Mints hierarchy" "Corollary 6.11"` | `rc=0` | `0` lines across `0/687` files (`0.09s`). |
| `search_web` | 3 queries (`1610.02675`/§7, `LIPIcs.FSCD.2016.12`/`TYPES.2014.251`, `FOSSACS 2015` DOI) | OK | Clean; no prior resolution found. |

---

## 4. Disclosed Residuals

1. **Unread / gated citing items:** `PMC7324019` (Czajka *IJCAR 2020*, HTML viewer returned — not bypassed; distinct Coq proof-search topic), `10.1093/logcom/exab069` (Zielenkiewicz–Schubert *JLC 2021/22*, OUP `403` — not bypassed; `arXiv:1608.05698` predecessor scanned clean in G2), `10.1080/11663081.2024.2312774` (*JANCL 2024*, paywalled; distinct 2nd-order propositional undecidability), and `10.3233/FI-2019-1856` (*FI 2019*, rank-3 intersection type inhabitation, distinct topic).
2. **OA metadata lag:** `OA` reports `cited_by_count=8` with `7` returned (*LMCS'16*) and `10` with `9` returned (*FOSSACS'15*).
3. **GH noise tail:** Only top `15/89` hits of `issues:"Mints hierarchy"` were inspected (ranks 4–15 are unrelated software ID-minting PRs/issues).
4. **Gate 2 items not re-downloaded:** G2's `9` scanned arXiv `.tex`/`.bbl` sources were not redundantly re-downloaded; `watch-2` independently closed `OA`, `CR`, `FOSSACS'15`, `MD`, and `4` previously unread/new PDFs (`126` pp.).

---

## 5. Verdict

**`PASS` (Gate 3).** Ready for `clerk` publication.
