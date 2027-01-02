# Gate 3 Independent Novelty Receipt — `dehkordi-farr-ejc2021.8903-lemma15-class`

- **Checker:** `watch-2` (independent of Gate 2)
- **Timestamp (UTC):** `2027-01-02T04:45:46Z`
- **Verdict:** **`G3_PASS`**
- **OpenAlex credits:** `oa_cr=0` (`0`-cr single-work lookup `W3138268353`; `cited_by_count=0` so no billed `cites:` query needed), **`oa_rem=999`** (post-daily-reset). No `search=` or `title_and_abstract.search:` used.
- **Target & Scope:** Section 6 (*Conclusion*, p. 15) — exact classification of all finite simple graphs satisfying the hypotheses of Lemma 15 (p. 11): exactly `6` graphs up to isomorphism (`K_3 ∪ K_2`, `K_1 ∪ K_4`, `K_{1,1,3}`, `K_5`, `K_1 ∪ K_{2,3}`, `K_{3,3}`; none for $n \le 4$ or $n \ge 7$).
- **Artifact Check:** `verify.py` SHA-256 `f27fbd96834fe711dd40ac83dd646f4df80e168974a516faadda44ee276b78d6` (`17,538` B, matches `TARGET.md` / dispatch prefix `f27fbd96`).

## 1. Primary Published Source & Errata Check

- **Venue / VoR:** Hooman R. Dehkordi and Graham Farr, *"On the Strong Hanani-Tutte Theorem"*, *The Electronic Journal of Combinatorics* **28**(1) (`2021`), `#P1.43`, `16` pp. (`doi:10.37236/8903`, published `2021-02-26`, `CC BY 4.0` printed p. 1).
- **Errata / Retraction:** *E-JC* article page (`https://www.combinatorics.org/ojs/index.php/eljc/article/view/v28i1p43`, `HTTP 200`, `18,870` B, title verified) shows `0` errata/corrigenda/retraction/addendum notices; OpenAlex `is_retracted=False`; Crossref `update-to=None`.

## 2. Citation Graph & Cleared Gate 2 Residuals

| Index / Query | Status | Hits | Details |
| :--- | :---: | :---: | :--- |
| OA `0`-cr `W3138268353` | `200` | `0` | `doi:10.37236/8903`, `cbc=0`, `retr=False` (`rem=999`) |
| Crossref `10.37236/8903` | `200` | `0` | `is-referenced-by-count=0`, `update-to=None` |
| OCv2 `doi:10.37236/8903` | `200` | `0` | empty |
| S2 `DOI:10.37236/8903` | `200` | `1` | `arXiv:2405.19274` (Chakraborty–Ghosh 2024, *"A Hanani-Tutte Theorem for Cycles"*, PDFKit-scanned clean in G2 `475fbef529b0`) |
| HAL (`"Dehkordi" "Farr"`) | `200` | `0` | `0` hits |
| Zenodo (`"Dehkordi" "Farr"`) | `200` | `1508` | Noisy unrelated hits (top 5 unrelated) |

### Full-Text PDFKit Scans Completed (Clears G2 Residuals)

1. **Dehkordi & Farr, *"Thrackles, Superthrackles and the Hanani-Tutte Theorem"*, *JGAA* **28**(1):95–127 (2024) [G2 residual CLEARED]:** Downloaded `https://jgaa.info/index.php/jgaa/article/download/2930/2971` (`1,502,719` B, `33` pp., `76,284` chars, `sha12=781577aeb859`) and scanned in full via `swift` `PDFKit`. **`0` hits** on `two-vertex-avoiding`, `C(e-v)`, `E(v-e)`, `Lemma 15`, or `8903` (sole `K_3 ∪ K_2` match is an unrelated excluded minor for superthracklability). **CLEAR.**
2. **Dehkordi & Farr, *"Non-separating Planar Graphs"*, *E-JC* **28**(1) `#P1.11` (`arXiv:1907.09817`, 2021) [G2 residual CLEARED]:** Fetched via `tools/arxiv_fetch.py pdf 1907.09817` (`18` pp., `39,253` chars via `swift` `PDFKit`). Studies excluded minors `{K_1 ∪ K_4, K_1 ∪ K_{2,3}, K_{1,1,3}}` for non-separating planar graphs; `0` hits on `two-vertex-avoiding`, `C(e-v)`, or `E(v-e)`. **CLEAR.**
3. **H. R. Dehkordi, *"The Hanani-Tutte Theorem and Non-separating Planar Graphs"*, Monash PhD thesis (`doi:10.26180/12084075`, Figshare `12084075`):** Published **`2020-04-04`** (11 months *before* *E-JC* **28**(1) `#P1.43`, `2021-02-26`). `bridges.monash.edu` returned `HTTP 202`, and Figshare direct PDF download (`2,838,086` B) timed out (`st=-1`, not retried).

## 3. Broad Web, Local Dedup & Residuals

- **Web searches (4 queries, 2021–2026):** Checked Dehkordi–Farr *JGAA* 2024, Dehkordi Monash thesis (`bridges.monash.edu`), `doi:10.37236/8903` / `two-vertex-avoiding` / Lemma 15, and `site:jgaa.info` *"Thrackles, Superthrackles and the Hanani-Tutte Theorem"*. No post-2021 classification of Lemma 15 graphs was found.
- **Local Deduplication & Watch Artifacts:** `RESULTS.md` = `0`; sibling read-only `../open-conjectures` = `0`; `IIS` (`Dehkordi=0`, `8903=0`); `eulersolve.org` reachable (`HTTP 200`, `41,050` B).
- **Residuals (disclosed, not bypassed):** Monash 2020 thesis (`10.26180/12084075`, `2020-04-04`, predates target VoR) PDF timed out on Figshare (`bridges.monash.edu` `202`); `dblp` Anubis JS PoW skipped; `MathSciNet` paywalled.
- **Overall Assessment:** Both *JGAA* 2024 (`781577aeb859`) and `arXiv:1907.09817` cleared via full-text `PDFKit` scans; *E-JC* `#P1.43` verified clean (`0` errata); `OA=0`, `CR=0`, `OCv2=0`, `S2=1` (already cleared in G2). Zero retractions; `verify.py` SHA matches. **`G3_PASS`.**
