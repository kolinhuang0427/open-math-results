# Novelty Gate 2 — `waldmann-rta2015.318-polyhedral-beats-matrix` (`watch-2`)

- **Timestamp (UTC):** `2026-12-24T13:57Z`
- **Checker:** `watch-2` (independent; did not author or Gate-1 this target; excluded from Gate 3 on this slug)
- **Verdict:** **`PASS`** (`0` prior proofs of `RTA 2015` §5 p. 325 separation of polyhedral vs standard matrix interpretations; `S2=5/5`, both pure-OA *LIPIcs* citers — including `Thiemann–Hofbauer–Le Huitouze–Waldmann FSCD 2026` — scanned clean via `PDFKit`)

---

## 1. Primary Paper, Verbatim Statement & License Verification

- **Paper:** Johannes Waldmann, *"Matrix Interpretations on Polyhedral Domains"*, *RTA 2015*, *LIPIcs* 36:318–333 (`doi:10.4230/LIPIcs.RTA.2015.318`).
- **VoR PDF fetched:** `https://drops.dagstuhl.de/storage/00lipics/lipics-vol036-rta2015/LIPIcs.RTA.2015.318/LIPIcs.RTA.2015.318.pdf` (`HTTP 200`, 514,267 B, 16 pp., `PDFKit` 45,207 chars).
- **License:** PDF confirms `Creative Commons License CC-BY`.
- **Verbatim §5, p. 325 (`===P8===`):**
  > "The previous example suggests that polyhedral interpretations are strictly more powerful than standard matrix interpretations (even when these are combined with other methods), but we currently have no proof."

---

## 2. Local Deduplication

- Workspace check across `targets/`: `waldmann-rta2010.357-poly-srs-no-poly-matrix` (distinct paper, *RTA 2010*); only `targets/waldmann-rta2015.318-polyhedral-beats-matrix` matches `RTA.2015.318`.

---

## 3. Citation Graph & OA Full-Text Scans

- **OpenAlex:** **Skipped** — daily `$0` free budget exhausted (`Retry-After: 79134` at `06:41:06Z`, resets `2026-12-25T04:40Z`).
- **OpenCitations (`OCv2`):** `HTTP 200`, `[]` (`0` hits).
- **Crossref:** `HTTP 404`.
- **Semantic Scholar (`S2`):** `DOI:10.4230/LIPIcs.RTA.2015.318/citations`: `HTTP 200`, **`5` citing papers**:
  1. **`LIPIcs.FSCD.2016.10`** (Avanzini & Moser, *Complexity of Acyclic Term Graph Rewriting*) — **scanned via `PDFKit` (54,403 chars):** `polyhedr` (`1` hit, bibliography `[29]` only). **Clean.**
  2. **`LIPIcs.FSCD.2026.32`** (Thiemann, Hofbauer, Le Huitouze & Waldmann, *New and Formalized Proofs for Right-Forward Closures and Core Matrix Interpretations*, **2026**) — **scanned via `PDFKit` (60,523 chars):** `polyhedr` (`1` hit, bibliography `[35]` only; `strictly more powerful` refers to EWZ MI carriers $\mathbb{Z}, \mathbb{Q}, \mathbb{R}$). **Clean.**
  3. `Moser & Schaper` (*I&C 2018*, `10.1016/j.ic.2018.05.007`, Jinja bytecode) — unread residual.
  4. `Lucas & Gutiérrez` (*JAR 2018*, `10.1007/s10817-017-9419-3`, order-sorted logical models) — unread residual.
  5. `Férée, Hym, Mayero & Moyen` (*CPP 2018*, `10.1145/3167097`, quasi-interpretations) — unread residual.
- **`arXiv` API:** `all:"polyhedral" AND all:"matrix interpretations"` -> `0`.

---

## 4. Mandatory Registries

| Registry | Exact Queries | Result |
|---|---|---|
| `isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`) | `RTA.2015.318`, `polyhedral matrix interpretations` | `counts={}` on both (`0` hits) |
| `lefttosolve.com` (`/api/problems?q=...&limit=5`) | `RTA.2015.318` | `HTTP 200`; `5` unrelated fuzzy hits (`OhbaCon`, etc.) |
| `hexagonmath.org` (`/api/v1/works`) | `RTA.2015.318` | `HTTP 200`, `total=0` |
| `zenodo.org` | `"RTA.2015.318"` | `HTTP 200`, `total=0` |
| `hal.science` (`api.archives-ouvertes.fr`) | `"RTA.2015.318"` | `HTTP 200`, `numFound=0` |
| `api.datacite.org` | `RTA.2015.318` | `HTTP 200`, `data=0` |
| `api.figshare.com` (POST) | `RTA.2015.318` | `HTTP 200`, `5` unrelated noise hits |
| `api.github.com` | repos/issues `RTA.2015.318` | `0`/`0` |

---

## 5. `search_web` Queries (6 queries)

1. `"RTA.2015.318" OR ("Waldmann" "polyhedral" "matrix" "RTA 2015")` — original paper only.
2. `"polyhedral" "matrix interpretations" ("Waldmann" OR "Zantema" OR "Hofbauer" OR "Endrullis" OR "Geser")` — no separation proof surfaced.
3. `"polyhedral interpretations" ("matrix" OR "rewriting" OR "termination") ("strict" OR "separat" OR "beats")` — original paper only.
4. `"Thiemann" "Hofbauer" "Le Huitouze" "Waldmann" "2026" OR "core matrix interpretations" "polyhedral"` — confirmed *FSCD 2026* / AFP entry (scanned above).
5. `("Avanzini" "Moser" "2016" OR "Lucas" "Gutiérrez" "2018" OR "Moser" "Schaper" "2018" OR "Férée" "2018") "polyhedral" "matrix interpretations"` — no separation proof surfaced.
6. `"f(x, x) -> f(a, b)" OR "f(x,x) -> f(a,b)" "matrix interpretation" OR "polyhedral"` — `0` relevant hits.

---

## 6. Disclosed Residuals & Scope Note (for Gate 3)

1. **`OpenAlex` `$0` exhausted until `2026-12-25T04:40Z`**; `Crossref 404` on `LIPIcs.RTA.2015.318`.
2. **Unread citing works from `S2` (`3/5`):** `Moser & Schaper` (*I&C 2018*), `Lucas & Gutiérrez` (*JAR 2018*), `Férée–Hym–Mayero–Moyen` (*CPP 2018*).
3. **Scope note (honestly disclosed in `TARGET.md`):** Confirm at Gate 3 that separating polyhedral matrix interpretations from universal-over-$\mathbb{N}^d$ standard matrix interpretations (plus `v_0+N^d`, relative termination, basic DPs w/ arg filterings, poly/arctic interps, `k`-step root-labeling) while noting SCC pruning kills the lone DP pair of $\mathcal{R}_0$/$\mathcal{R}_k$ (and ground semantics alone satisfies $D_A \subseteq \mathbb{N}^d$) meets the intended bar for Waldmann's §5 remark.
