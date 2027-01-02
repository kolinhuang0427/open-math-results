# Gate 3 Independent Novelty Receipt — `burger-devilliers-vanvuuren-dmtcs2120-secure-stab-conj2`

- **Checker:** `watch-2` (independent of Gate 2)
- **Timestamp (UTC):** `2027-01-02T04:53:52Z`
- **Verdict:** **`G3_PASS`** *(with prominent closed-survey residual `KM2020` disclosed below)*
- **OpenAlex credits:** `oa_cr=1` billed (`filter=cites:W2396592704&include_xpac=true&per-page=200`; 1 single-DOI lookup at `0` cr), **`oa_rem=996`** (`997 -> 996`). No `search=` or `title_and_abstract.search:` used.
- **Target & Scope:** Conjecture 2 only (*DMTCS* **17:1**, 2015, §4.2 eq. (2), p. 114; restated §6 item 2, p. 116): $\mathcal{S}_n^{n-2} = \Lambda_n$ — candidate disproof $G = K_{1,3,3,3,3} \in \mathcal{S}_{13}^{11} \setminus \Lambda_{13}$ ($\gamma_s(G) = 3$, $C_{11}(G) = 0$, $C_{12}(G) \ge 1$). Does not resolve Conjecture 1.
- **Artifact Check:** `verify.py` SHA-256 `1c018a4eca7a1c5134fe173930078bcc8acd7f605604265fbcfe6342241014a1` (matches dispatch prefix `1c018a4e`).

## 1. Primary Published Source & Errata Check

- **Venue / VoR:** Anton Pierre Burger, Alewyn Petrus de Villiers, and Jan Harm van Vuuren, *"Edge stability in secure graph domination"*, *DMTCS* **17:1**, pp. 103–122 (`doi:10.46298/dmtcs.2120`, published `2015-03-16`; VoR SHA-256 `5d458d8c...ab2bdd`).
- **Errata / Retraction:** Episciences landing HTML (`https://dmtcs.episciences.org/2120`, `HTTP 200`, `155,438` B) shows `0` errata/corrigenda/retraction/addendum notices; OpenAlex `is_retracted=False` on `W2396592704` and all `3` citers; Crossref `update-to=None`.
- **Thesis Timing:** A. P. de Villiers's PhD dissertation (*Edge Criticality in Secure Graph Domination*, Stellenbosch Univ., December 2014) predates the 2015 *DMTCS* publication.

## 2. Citation Graph & Full-Text Inspection (`3/3` OpenAlex Citers + S2 Extras)

| Index / Query | Status | Hits | Details |
| :--- | :---: | :---: | :--- |
| OA `0`-cr `doi:10.46298/dmtcs.2120` | `200` | `1` | `W2396592704`, `cbc=3`, `retr=False` (`rem=997`) |
| OA `filter=cites:W2396592704&include_xpac=true&per-page=200` | `200` | `3/3` | Complete citer list below (`rem=996`) |
| Crossref `10.46298/dmtcs.2120` | `200` | `0` | `is-referenced-by-count=0`, `update-to=None` |
| OCv2 `doi:10.46298/dmtcs.2120` | `200` | `1` | `doi:10.1016/j.akcej.2018.09.004` (`W3037635478`) |
| S2 `DOI:10.46298/dmtcs.2120` | `200` | `4` | OA[2], OA[3], plus *DAM* 2019 convex domination & Kulli 2016 fuzzy domination |
| HAL (`"de Villiers" "secure domination"`) | `200` | `1` | Self-record `hal-01196864` only |
| Zenodo (`"secure domination stability"` / `"dmtcs.2120"`) | `200` | `0` | `0` hits |

### Citer-by-Citer Screening

1. **`W1668554195` — W. F. Klostermeyer & C. M. Mynhardt, *"Protecting a graph with mobile guards"*, *Appl. Anal. Discrete Math.* (2015, `arXiv:1407.5228`):** Fetched via `tools/arxiv_fetch.py pdf 1407.5228` (`31` pp., `73,390` chars via `swift` `PDFKit`). Cites Burger–de Villiers–van Vuuren in bibliography only; `0` hits on `p-stable`, `edge stability`, `Conjecture 2`, `Lambda_n`, or `K_{1,3,3,3,3}`. **CLEAR.**
2. **`W3037635478` — M. Dettlaff, M. Lemańska, J. Topp, R. Ziemann, P. Żyliński, *"Certified domination"*, *AKCE Int. J. Graphs Comb.* (2020, `arXiv:1606.03257`):** Fetched via `tools/arxiv_fetch.py pdf 1606.03257` (`18` pp., `46,428` chars via `swift` `PDFKit`). Bibliography ref `[5]` only; `0` hits on Conjecture 2. **CLEAR.**
3. **`W3094398332` — W. F. Klostermeyer & C. M. Mynhardt, *"Eternal and Secure Domination in Graphs"*, *Topics in Domination in Graphs*, Springer (2020, `doi:10.1007/978-3-030-51117-3_13`):** Unpaywall API (`HTTP 200`) confirms `is_oa=false`, `has_repository_copy=false`, `best_oa_location=null`. Paywalled survey chapter — not bypassed and prominently disclosed as residual below.
4. **S2 extras:** `10.1016/j.dam.2019.02.029` (convex dominating sets in maximal outerplanar graphs, ScienceDirect bronze, unrelated) and Kulli 2016 (inverse/fuzzy total edge domination, unrelated, no DOI).

## 3. Broad Web, Local Dedup & Residuals

- **Web searches (4 queries, 2015–2026):** Checked Burger–de Villiers–van Vuuren `dmtcs.2120` / edge stability `2015..2026`, `secure domination` stability / `K_{1,3,3,3,3}` / `Lambda_n`, de Villiers / Burger Stellenbosch thesis/publications, and Klostermeyer–Mynhardt 2020 chapter OA/stability. No disproof or resolution of Conjecture 2 found.
- **Local Deduplication & Watch Artifacts:** `RESULTS.md` = `0`; sibling read-only `../open-conjectures` = `0`; `IIS` (`dmtcs.2120`, `de Villiers`, `secure domination stability`) = `0/0/0`; `eulersolve.org` reachable (`HTTP 200`, `41,050` B).
- **Prominent Residuals (disclosed, not bypassed):**
  - `W3094398332` (`doi:10.1007/978-3-030-51117-3_13`, Klostermeyer–Mynhardt 2020 Springer survey chapter) is strictly closed (`is_oa=false`, no repository copy); recommend verifying manually if library access becomes available.
  - Later non-citing/paywalled papers (*Discrete Optimization* 2015, *Quaestiones Mathematicae* 2016, *DAM* 2019) not read in full; `dblp` Anubis JS PoW skipped; `MathSciNet` paywalled.
- **Overall Assessment:** No prior disproof, erratum, or retraction found across `3/3` OpenAlex citers (`2/2` OA PDFs scanned), `CR`, `OCv2`, `S2`, `HAL`, `Zenodo`, `IIS`, `DEDUP`, or web searches. `verify.py` SHA matches. **`G3_PASS`.**
