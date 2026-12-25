# Novelty Gate 2 — `mundhenk-stacs2011.368-superint-2var-mc` (`watch-2`)

- **Timestamp (UTC):** `2026-12-24T13:54Z`
- **Checker:** `watch-2` (independent; did not author or Gate-1 this target; excluded from Gate 3 on this slug)
- **Verdict:** **`PASS`** (`0` prior resolutions of `STACS 2011` §7 p. 378 `LC_2` / `k`-tabular superintuitionistic `MC`/`TAUT` $\mathsf{NC}^1$-completeness; `1012.3828v3` scanned clean; `S2 DOI=1/1`, `S2 ARXIV 429`, `OA $0` until `2026-12-25T04:40Z`)

---

## 1. Primary Paper, Verbatim Statements & License Verification

- **Paper:** Martin Mundhenk and Felix Weiß, *"The model checking problem for propositional intuitionistic logic with one variable is AC1-complete"*, *STACS 2011*, *LIPIcs* 9:368–379 (`doi:10.4230/LIPIcs.STACS.2011.368`; `arXiv:1012.3828v1..v3`).
- **VoR PDF fetched:** `https://drops.dagstuhl.de/storage/00lipics/lipics-vol009-stacs2011/LIPIcs.STACS.2011.368/LIPIcs.STACS.2011.368.pdf` (`HTTP 200`, 836,895 B, 12 pp., `PDFKit` 35,487 chars).
- **License:** PDF confirms `Creative Commons License NC-ND` (`CC-BY-NC-ND 3.0`).
- **Verbatim §7 Conclusion, p. 378 (`===P11===`):**
  > "There are superintuitionistic logics with two variables between Boolean logic and KC2 (see below). The exact complexity of the model checking problem for these logics is open."
  > "A superintuitionistic logic between Boolean logic and KC [7]. Non-trivial hardness results for LC2 are not known. It would be interesting to investigate exactly the complexity jump from LC2 to KC2."
  *(Exact wording: "between Boolean logic and KC is LC[7]. Non-trivial hardness results for LC2 are not known.")*
- **Note:** `TARGET.md` cites title as *"The complexity of model checking for intuitionistic logics"* (the running header on p. 378; exact paper title on p. 1 is *"The model checking problem for propositional intuitionistic logic with one variable is AC1-complete"*).

---

## 2. Local Deduplication

- Workspace check across `targets/`: `mundhenk-0806.4130-hl-us-trans-sat`, `mundhenk-1107.1963-{bpl0-k40-impl,ipci-impl-nc1,s42-s4-impl,tree-semantics-nc}` (all distinct; `1107.1963` handles disjunction-free implicational fragments `IPC_i^⇒`). Only `targets/mundhenk-stacs2011.368-superint-2var-mc` targets `STACS.2011.368`.

---

## 3. Citation Graph & Precursor / ArXiv Revision Checks

- **OpenAlex:** **Skipped** — daily `$0` free budget exhausted (`Retry-After: 79134` at `06:41:06Z`, resets `2026-12-25T04:40Z`).
- **Semantic Scholar (`S2`):**
  - `DOI:10.4230/LIPIcs.STACS.2011.368/citations`: `HTTP 200`, **`1` item** (`Mundhenk & Weiß, RP 2010`, `10.1007/978-3-642-15349-5_10` — precursor, paywalled residual).
  - `ARXIV:1012.3828/citations`: **`HTTP 429`** — stopped immediately without retrying.
- **OpenCitations (`OCv2`):** `HTTP 200`, **`1` item** (`arxiv:1012.3828v1` self-ref).
- **Crossref:** `HTTP 404`.
- **`arXiv:1012.3828v3` e-print scan** (`77,589` chars `.tex`/`.bbl`): `BD_d`/`bounded depth` (`0`), `k-tabular`/`locally tabular` (`0`), `Non-trivial hardness` (`0`), `LC` (macro only, `10`). **Clean.**
- **`arXiv` API topic searches (`HTTP 200`):** `all:"superintuitionistic" AND all:"model checking"` -> `1` (`1012.3828v3` itself); `all:"LC_2" AND all:"NC^1"` -> `0`.

---

## 4. Mandatory Registries

| Registry | Exact Queries | Result |
|---|---|---|
| `isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`) | `STACS.2011.368`, `1012.3828`, `superintuitionistic model checking` | `counts={}` on all 3 (`0` hits) |
| `lefttosolve.com` (`/api/problems?q=...&limit=5`) | `STACS.2011.368`, `superintuitionistic model checking` | `HTTP 200`; `5` unrelated fuzzy hits each |
| `hexagonmath.org` (`/api/v1/works`) | `STACS.2011.368`, `1012.3828` | `HTTP 200`, `total=0` on both |
| `zenodo.org` | `"STACS.2011.368"`, `"1012.3828"` | `HTTP 200`, `total=0` on both |
| `hal.science` (`api.archives-ouvertes.fr`) | `"STACS.2011.368"`, `"1012.3828"` | `HTTP 200`, `numFound=0` on both |
| `api.datacite.org` | `1012.3828` | `HTTP 200`, `data=0` |
| `api.figshare.com` (POST) | `1012.3828` | `HTTP 200`, `5` unrelated noise hits |
| `api.github.com` | repos/issues `1012.3828` (`0`/`0`), issues `STACS.2011.368` (`0`) | `0` hits |

---

## 5. `search_web` Queries (4 queries)

1. `"STACS.2011.368" OR "1012.3828" Mundhenk` — original paper only.
2. `("Mundhenk" "Weiß" OR "Mundhenk" "Weiss") "superintuitionistic" ("model checking" OR "tautology" OR "NC1" OR "journal" OR "thesis")` — original paper only.
3. `"superintuitionistic" ("LC_2" OR "BD_d" OR "k-tabular" OR "two variables") ("NC1" OR "model checking" OR "tautology")` — confirms `IPC_2`/`KC_2` P-complete, `IPC_1` AC^1, no `LC_2`/`BD_d` NC^1 result surfaced.
4. `("Meier" "Müller" "Mundhenk" "Vollmer" "2012" OR "Weiß" "2011" OR "2012" OR "2013") "superintuitionistic" "model checking"` — surfaced `Bull. EATCS 108:49–89 (2012)` survey (residual below).

---

## 6. Disclosed Residuals (Prioritized for Gate 3)

1. **`OpenAlex` `$0` exhausted until `2026-12-25T04:40Z`** & **`S2 ARXIV:1012.3828` `429`** (forward citations under-covered — re-check `OpenAlex` / `S2` after reset).
2. **Meier, Müller, Mundhenk & Vollmer (`Bull. EATCS 108:49–89, 2012`)** survey — check if it cites any follow-up on `LC_2` / `BD_d` / `k`-tabular superintuitionistic logics.
3. **Mundhenk & Weiß (*RP 2010*, `10.1007/978-3-642-15349-5_10`)** precursor & any Felix Weiß PhD thesis (Univ. Jena, ~2012–2013).
4. **Minor bibliographic note:** `TARGET.md` uses the running header *"The complexity of model checking for intuitionistic logics"* rather than p. 1 title *"The model checking problem for propositional intuitionistic logic with one variable is AC1-complete"*.
5. `Crossref 404` on `LIPIcs.STACS.2011.368`.
