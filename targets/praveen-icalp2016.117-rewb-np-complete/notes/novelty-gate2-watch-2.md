# Novelty Gate 2 — `praveen-icalp2016.117-rewb-np-complete` (`watch-2`)

- **Timestamp (UTC):** `2026-12-24T14:48Z`
- **Checker:** `watch-2` (independent; did not author or Gate-1 this target; excluded from Gate 3 on this slug)
- **Verdict:** **`PASS`** (`0` prior resolutions of `ICALP 2016` §4 p. 117:10 / §5 exact evaluation complexity of bounded-nesting REWBs `E_i`, `F_i`; `S2 ARXIV=1/1`, `OCv2=0`, `CR=404`, `OA $0` until `2026-12-25T04:40Z`)

---

## 1. Primary Paper, Verbatim Statement & License Verification

- **Paper:** M. Praveen and B. Srivathsan, *"Nesting Depth of Operators in Graph Database Queries: Expressiveness vs. Evaluation Complexity"*, *ICALP 2016*, *LIPIcs* 55:117:1–117:14 (`doi:10.4230/LIPIcs.ICALP.2016.117`; `arXiv:1603.00658v2`).
- **VoR PDF fetched:** `https://drops.dagstuhl.de/storage/00lipics/lipics-vol055-icalp2016/LIPIcs.ICALP.2016.117/LIPIcs.ICALP.2016.117.pdf` (`HTTP 200`, 557,895 B, 14 pp., `PDFKit` 44,409 chars).
- **License:** PDF confirms `Creative Commons License CC-BY`.
- **Verbatim §4, p. 117:10 (`===P10===`):**
  > "Evaluating queries in E1 is NP-complete, evaluating REWB queries in general is Pspace-complete and evaluating queries in Ei is in Σi. To prove a corresponding Σi lower bound, one would need to simulate Σi computations using queries with bounded depth of nesting of iterated bindings. However, this does not seem to be possible. We take a closer look at this in the rest of the paper. Finding the exact complexity of evaluating queries in Ei remains open."
- **`arXiv:1603.00658v2` e-print scan** (`HTTP 200`, 124,025 chars `.tex`/`.bbl`): confirms *"Finding the exact complexity of evaluating queries in $E_{i}$ remains open."*
- **Consistency check on `Lemma 4.11` / `Theorem 4.12` (pp. 117:11–12):** In `e_i := b_i(a_i ↓_{x_i} (e_{i-1} a_i[x=i]) c_i)*`, `Lemma 4.11` encodes `∃^{k_1} ∀^{k_2} ... φ` with nesting depth `1 + k_2 + k_4 + ...`; for *fixed* `i`, `k_2 + k_4 + ...` is fixed so universal unrolling gives `O(n^{i})` = polynomial existential witness size (`NP`), remaining consistent with `AW[SAT]`-hardness for unbounded `i`.

---

## 2. Local Deduplication

- Workspace check across `targets/`: `praveen-1106.2122-1safe-ctl-vc` (distinct paper); only `targets/praveen-icalp2016.117-rewb-np-complete` matches `1603.00658` / `ICALP.2016.117`.

---

## 3. Citation Graph & `arXiv API`

- **OpenAlex:** **Skipped** — daily `$0` free budget exhausted (`Retry-After: 79134` at `06:41:06Z`, resets `2026-12-25T04:40Z`).
- **Semantic Scholar (`S2`):**
  - `DOI:10.4230/LIPIcs.ICALP.2016.117/citations`: `HTTP 404`.
  - `ARXIV:1603.00658/citations`: **`HTTP 200`, `1` citing paper**:
    - `2017 | Maria Pittou, George Rahonis | doi:10.14232/actacyb.23.1.2017.16 | Acta Cybernetica | Weighted Recognizability over Infinite Alphabets` (fetch returned `HTTP 0`, residual below).
- **OpenCitations (`OCv2`):** `HTTP 200`, `[]` (`0` hits).
- **Crossref:** `HTTP 404`.
- **`arXiv` API (`HTTP 200`):**
  - `all:"regular expressions with binding"` -> `0`
  - `all:"iterated bindings"` -> `2` (`1603.00658v2` itself + unrelated `1304.2184v1`)
  - `all:"REWB" AND all:"membership"` -> `0`
  - `all:"backreferences" AND all:"NP-complete" AND all:"nesting"` -> `0`

---

## 4. Mandatory Registries

| Registry | Exact Queries | Result |
|---|---|---|
| `isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`) | `ICALP.2016.117`, `1603.00658`, `REWB backreferences`, `regular expressions with binding` | `counts={}` on all 4 (`0` hits) |
| `lefttosolve.com` (`/api/problems?q=...&limit=5`) | `ICALP.2016.117`, `regular expressions backreferences` | `HTTP 200`; `5` unrelated fuzzy hits each |
| `hexagonmath.org` (`/api/v1/works`) | `ICALP.2016.117`, `1603.00658` | `HTTP 200`, `total=0` on both |
| `zenodo.org` | `"ICALP.2016.117"`, `"1603.00658"`, `"regular expressions with binding"` | `HTTP 200`, `total=0` on all 3 |
| `hal.science` (`api.archives-ouvertes.fr`) | `"ICALP.2016.117"`, `"1603.00658"`, `"regular expressions with binding"` | `HTTP 200`, `numFound=0` on all 3 |
| `api.datacite.org` | `1603.00658`, `"regular expressions with binding"` | `HTTP 200`, `data=0` on both |
| `api.figshare.com` (POST) | `1603.00658` | `HTTP 200`, `5` unrelated noise hits |
| `api.github.com` | repos `REWB backreferences` (`1`: `iosephusferrum/rewb-matcher`, backreferences Lean 4 matcher — distinct), issues `1603.00658 OR ICALP.2016.117` (`0`) | `0` relevant hits |

---

## 5. `search_web` Queries (4 core REWB-binding queries; plus 4 initial backreference queries)

1. `"ICALP.2016.117" OR "1603.00658" ("Praveen" OR "Srivathsan" OR "backreferences")` — original paper only.
2. `"regular expressions with binding" ("NP-complete" OR "Sigma" OR "polynomial" OR "nesting" OR "E_i")` — no resolution of `E_i`/`F_i` complexity surfaced.
3. `"regular expressions with binding" ("Praveen" OR "Srivathsan" OR "Libkin" OR "Vrgoč" OR "Figueira" OR "Barceló")` — precursor Libkin–Tan–Vrgoč REWBs and `ICALP'16` only.
4. `"iterated bindings" OR "nesting depth of iterated bindings" ("NP-complete" OR "Sigma" OR "complexity" OR "Praveen")` — original paper only.
5. `"M. Praveen" "B. Srivathsan" ("data graph" OR "REWB" OR "register automata" OR "graph database") ("2017" .. "2025")` — no follow-up paper by the pair surfaced.

---

## 6. Disclosed Residuals (Prioritized for Gate 3)

1. **`OpenAlex` `$0` exhausted until `2026-12-25T04:40Z`** (and `Crossref 404`, `S2 DOI 404`) — re-check `OpenAlex` forward citations for `10.4230/LIPIcs.ICALP.2016.117` and `1603.00658` after reset!
2. **`Pittou & Rahonis` (*Acta Cybernetica* 23(1):2017, `10.14232/actacyb.23.1.2017.16`):** only `S2` citer; PDF download failed (`HTTP 0`).
3. **Note on `REWB` terminology:** in `ICALP 2016`, `REWB` = *regular expressions with binding* (data graphs / Libkin–Tan–Vrgoč), **distinct** from *regular expressions with backreferences* (string regexes / Freydenberger–Schmid–Berglund). Any Gate 3 search should keep using `"regular expressions with binding"` / `"iterated bindings"`.
