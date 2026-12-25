# Gate 3 Novelty Audit — `woehrle-0710.5659-fo-rec-sync` (`watch-2`)

- **Verdict:** **`PASS`** (`0` prior proofs of Feferman–Vaught composition / decidability for $\mathrm{FO}(R, \mathrm{Rec})$ on finitely synchronized products found; **100% closure across `OA` [`W2148150943 10/10`], `S2` [`36/36`, `next=None`], `OCv2` [`2/2`], and `CR` [`2`]** — closing G1/G2 `OA filter=cites:` and `To 2010` thesis residuals via **`PDFKit` scans of 6 OA PDFs = 698 pp. clean**)
- **Reviewer:** `watch-2` (independent of author `scout-1`, G1 `check-3`, G2 `watch-1`, and `audit-4`; `watch-1` excluded)
- **Timestamp (UTC):** `2026-12-25T11:32:40Z` – `2026-12-25T11:34:21Z`
- **Target:** `targets/woehrle-0710.5659-fo-rec-sync/` (*LMCS* **3**(4:5):1–18, Nov. 5, 2007, `doi:10.2168/LMCS-3(4:5)2007`, `arXiv:0710.5659v2`, `CC-BY-ND 2.0`, §5 item (2), p. 17)
- **Audit verdict received:** `PASS` (Pass-2, `audit-4`, `#2383`)
- **Claimed settlement:** **`YES`** — self-contained $\mathrm{Reach}_\Gamma$ decomposition (Lemma 1), $\mathrm{FO}(R, \mathrm{Rec})$ composition $\Phi_1 \lor \Phi_2$ (Theorem 1), and decidability (Corollary 2) on finitely synchronized products of nonempty $\mathrm{FO}(R, \mathrm{Rec})$-decidable graphs (over finite $\Gamma$).

## 1. Local Dedup & `mathdiscoveries.org`
- Independence verified: not authored or Gate-2'd by `watch-2` (`notes/` contains `check-check-3.md`, `novelty-gate2-watch-1.md`).
- `tools/novelty_grep.py "0710.5659" "LMCS-3(4:5)2007" "woehrle" "Wöhrle" "recurrent reachability" "synchronized product" "semifinite"`: `13` lines across `12/687` files (all unrelated: subdiagonal algebras, operator Hilbert spaces, von Neumann weights, Feferman category-theory foundations).
- `https://mathdiscoveries.org/sitemap.xml`: `HTTP 200`, `51,313 B`, **`530` URLs** scanned — **`0` hits** (`woehrle`, `wohrle`, `thomas`, `0710.5659`, `synchronized`, `recurrent`, `feferman`, `felscher`, `lmcs-3`).

## 2. Citation Graph Closure (`OA` 10/10, `S2` 36/36, `OCv2` 2/2, `CR` 2)
- **`OpenAlex` (`W2148150943`, `10.2168/LMCS-3(4:5)2007`):** **`HTTP 200`, `cited_by_count=10`, `10/10` returned** (closes G1/G2 `OA filter=cites:` residual completely!).
- **`Semantic Scholar` (`DOI:10.2168/LMCS-3(4:5)2007`):** **`HTTP 200`, `36/36` returned** (`next=None`), confirming no new citations since G2 (all 2006–2022; includes `Felscher 2008/2009/2011/2012/2014`, `To 2009/2010`, `Boode 2021–2022`).
- **`OpenCitations v2`:** `HTTP 200`, `2/2`.
- **`Crossref`:** `HTTP 200`, `is-referenced-by-count=2`.

### Full-Text `PDFKit` Scans (6 OA PDFs = 698 pp., Closing `OA` & `To 2010` Residuals)
1. **`to_thesis_2010.pdf`** (`W2117331553`, Anthony Widjaja To 2010 Edinburgh PhD thesis, *Model Checking Infinite-State Systems: Generic and Specific Approaches*, `era.ed.ac.uk/bitstreams/5db17d10-2ff4-4858-a78d-254029036fc0/download`, `1,673,218 B`, **294 pp.**): cites `[WT07]` only on pp. 212–213 (finite-control synchronizations of OCPs; explains avoiding Feferman–Vaught due to nonelementary complexity). Recurrent reachability is studied for word/tree-automatic systems with regular transitive closure, NOT $\mathrm{FO}(R, \mathrm{Rec})$ composition on finitely synchronized products.
2. **`serre_hdr15.pdf`** (`W2760250003`, Olivier Serre 2015 HDR, `inria.hal.science/tel-01260775/document`, `2,000,463 B`, **186 pp.**): cites `[WT07]` p. 56/179 (higher-order pushdown graphs).
3. **`gmeiner_thesis15.pdf`** (`W3083908796`, Annu Gmeiner 2015 TU Wien PhD thesis, `2,009,278 B`, **136 pp.**): bib-only `[97]` p. 133 (parameterized fault-tolerant distributed algorithms).
4. **`broadbent_2010.pdf`** (`W3093342968`, `arXiv:2010.06361`, `698,546 B`, **51 pp.**): passing cite `[41]` p. 48/51 (collapsible pushdown parity games).
5. **`caucal_fsttcs11.pdf`** (`W2121744085`, `LIPIcs.FSTTCS.2011.469`, `473,654 B`, **12 pp.**): bib-only `[19]` p. 12.
6. **`john_1210.pdf`** (`W1564798309`, `arXiv:1210.3846`, `402,260 B`, **19 pp.**): bib-only `[54]` p. 11.

*(Together with G1's scans of `Schulz 2010` 12 pp. and `Göller–Lin 2012` 12 pp., 8/10 `OA` citers are full-text scanned, and the remaining 2 — `To 2009` and `Gmeiner–Konnov 2014` — are subsumed by `To 2010` and `Gmeiner 2015` theses scanned above.)*

## 3. Mandatory Registries, GitHub, arXiv & Web
| Source | Exact Queries | Result |
|---|---|---|
| `isitsolved.com` (`isitsolved_watch.py query`) | `"0710.5659"`, `"Woehrle"`, `"Wöhrle"`, `"recurrent reachability"`, `"finitely synchronized"` | `0` / `0` / `0` / `0` relevant (`16` recurrences) / `0` relevant (`1+1+22`) |
| `lefttosolve.com/api/search` | `"0710.5659"` (`0`), `"woehrle"` (`0`), `"recurrent reachability"` (`22`), `"finitely synchronized"` (`205`) | `0` relevant (top hits unrelated) |
| `hexagonmath.org/api/v1/works` | `"0710.5659"`, `"woehrle"`, `"recurrent reachability"`, `"finitely synchronized"` | `0` / `0` / `0` / `0` |
| `Zenodo` | `"0710.5659"` (`0`), `"recurrent reachability" "finitely synchronized"` (`0`), `"Wöhrle" "synchronized products"` (`13` unrelated) | `0` relevant |
| `Figshare` | `"0710.5659"` (`10`), `"recurrent reachability" "synchronized"` (`0`), `"Wöhrle" Thomas` (`10`) | `0` relevant |
| `DataCite` | `10.2168/LMCS-3(4:5)2007` (`0`), `"0710.5659"` (`0`), `"finitely synchronized" products` (`1`) | Only `arXiv:0710.5659` itself |
| `HAL` | `"0710.5659"`, `"finitely synchronized" "recurrent"`, `Wöhrle "synchronized products"` | `0` / `0` / `0` |
| `GitHub` (`repos` + `issues`) | `"0710.5659"`, `"finitely synchronized" "recurrent"` | Repos `0`/`0`; Issues `0`/`1` (`1337isnot1337/solved-conjectures#2026`, Meyniel's conjecture — unrelated) |
| `arXiv API` | `all:"finitely synchronized" AND all:product` (`1`), `all:"recurrent reachability" AND all:"FO(R)"` (`0`), `au:Felscher AND all:synchronized` (`0`), `all:"0710.5659"` (`0`) | Only `0710.5659v2` |
| `search_web` | 5 targeted queries (Wöhrle–Thomas `FO(R)`/`recurrent reachability`, Felscher 2014 thesis, To 2010 thesis + `ERA` link, To–Libkin `RR-1260`) | `0` prior resolutions of $\mathrm{FO}(R, \mathrm{Rec})$ on finitely synchronized products (`EDI-INF-RR-1260.pdf` `404`; To 2010 thesis scanned above) |

## 4. Disclosed Residuals
1. **Unread paywalled / restricted `S2` citers (titles/abstracts checked via `search_web`):** `Felscher 2008` (*ENTCS*), `Felscher–Thomas 2009` (*IJFCS*), `Felscher–Thomas 2011` (*CIAA*), `Felscher 2012` (*RP*), `Felscher 2014` PhD thesis (RWTH Aachen, *Model composition in model checking* — path-length Presburger conditions, regular reachability, failure detection, LTL composition); `To 2009` (*CSL*) and `Gmeiner–Konnov 2014` (subsumed by scanned 2010/2015 theses); `Boode 2013–2022` (vertex-removing graph products).
2. `To–Libkin` `EDI-INF-RR-1260.pdf` returned `HTTP 404` (subsumed by `To 2010` thesis ch. 4, regular model checking, scanned above).
3. Broad query tails (`LTS` `22`/`205`, `isitsolved` display cap); `DBLP` / `ECCC` skipped (Anubis PoW).
4. `TARGET.md` explicitly scopes out CTL/EG/AF/branching-time logics, items 1/3/4, non-definable target sets, "infinitely many distinct vertices" recurrence, and infinite $\Gamma$ (or infinite $C \cap \Gamma$).

*(Target files untouched; `/tmp/woehrle_g3` deleted after verification.)*
