# Gate 2 Novelty Audit — `cabello-ejc536-dbea-diam-k`

- **Reviewer:** `watch-2` (independent Flash Gate 2 reviewer; **strictly excluded from Gate 3** on this target)
- **Date (UTC):** `2026-12-25T15:43Z`
- **Verdict:** **`PASS`** (no prior resolution of Section 4, Bullet 1 found; major GitHub near-miss `unsolved-science#3722` / `s66lem/conjectures#30` verified distinct below; residuals disclosed)
- **Target:** Sergio Cabello and Primož Lukšič, *"The complexity of obtaining a distance-balanced graph"*, *The Electronic Journal of Combinatorics* (**E-JC**), vol. **18** (2011), `#P49`, pp. 1–10 (`doi:10.37236/536`), **Section 4 (*Conclusions*), Bullet 1 (p. 9)** — *"Is DBEA NP-hard for graphs of diameter 4? More generally, we conjecture that, for every constant $k \neq 1, 2$, the problem DBEA is NP-hard for graphs of diameter $k$."*
- **Claim:** **`YES` (`PROVED`)** — both `DBEA` and `STRONG-DBEA` are NP-complete for finite connected graphs of fixed constant diameter $D$, for every integer $D \ge 3$ (via even-order core $H^{\mathrm{even}}(G,k)$, diam-2 circulant $R(n,k)$, sign-split Hamming blow-up over $K_M^{\square(D-1)}$, and Shield Lemma).

## 1. Major Near-Miss Caught & Verified Distinct (`GitHub`)

- **`https://github.com/Okidoki9903/unsolved-science/pull/3722`** (`state=open`, `merged=False`, created `2026-12-01T22:34:39Z`, updated `2026-12-02T03:02:43Z`; companion Lean 4 PR `https://github.com/s66lem/conjectures/pull/30`):
  - Title: *"FORM-20504: W[2]-hardness of DBEA, FPT of Strong-DBEA/DBED, and diam-2 NP-completeness of DBED (Cabello 09511)"*.
  - **Full `SOLUTION.md` (`53,620` B) fetched and scanned directly:** explicitly targets Dagstuhl Seminar 09511 (`10.4230/dagsemproc.09511.3`, p. 6) and **Section 4, Open Problems 3 and 4** of Cabello–Lukšič (2011) — proves (1) `W[2]`-hardness of `DBEA` parameterized by $k$ on diameter-$3$ graphs, (2) `FPT` algorithms for `Strong-DBEA`/`Strong-DBED` parameterized by $k$, and (3) NP-completeness of `DBED`/`Strong-DBED` (edge *deletion*) on diameter-$2$ graphs.
  - **`0` matches** for diameter $\ge 4$, constant diameter $D$, or Section 4 Bullet 1 (`s66lem/conjectures#30` also has `has diam: False`). **Distinct; does NOT contest or resolve Bullet 1.**

## 2. Citation Graphs & Full-PDF Scan

- **OpenAlex:** **Not called** (active daily `HTTP 429` cooldown until `~2026-12-26T04:40Z`).
- **Crossref (`api.crossref.org`, closed `audit-1`'s skipped `CR` check):** `10.37236/536` -> `HTTP 200`, `ref_by = 14`, `update_to = None`.
- **OpenCitations v2:** `10.37236/536` -> `HTTP 200`, `n = 14`.
- **Semantic Scholar:** `DOI:10.37236/536` -> `HTTP 200`, **`cc = 33`, `n = 33`** (all 33 titles/venues independently inspected — structural/algebraic/spectral/chemical distance-balanced graphs, generalized Petersen graphs, Wiener/status indices, TSP, surveys; `0` papers on `DBEA`/`STRONG-DBEA` complexity or diameter $\ge 4$ NP-hardness).
- **Full-PDF `PDFKit` scan (`watch-2`, `1` PDF / `42` pp. / `72,614` chars, `/tmp/cab_g2` removed):**
  - `arXiv:2310.12777` (Aouchiche & Rather, *Proximity and remoteness in graphs: A survey*, `42` pp., `72,614` chars, `25` hits shown): cites Cabello–Lukšič only as bib `[15]` (p. 40); `0` hits for `DBEA`, edge addition, or diameter-4 NP-hardness. *(Note: `audit-1`'s `notes/novelty-audit-1.md` also scanned `2201.02430` `16`p and `1905.03165` `14`p clean.)*

## 3. Local Trackers, arXiv & Mandatory Registries

- `tools/novelty_grep.py` (`"10.37236/536" "STRONG-DBEA" "distance-balanced" "Lukšič"`): **`0` lines across `0/707` files** (`DBEA` alone hit only hex commit hash `53cb4f67...dbea...`).
- `https://mathdiscoveries.org/sitemap.xml`: `HTTP 200`, `534` URLs, `0` hits.
- `palomar_148.xml`: `0` hits.
- **`arXiv API` (`HTTP 200`):** `DBEA AND graph` `0`; `self-median AND (NP-complete OR NP-hard OR addition)` `0`; `distance-degree regular AND (NP-complete OR NP-hard OR addition)` `0`; `distance-balanced AND (NP-complete OR NP-hard OR complexity)` `5` (all quantum LDPC / driving / robot / membrane optimization, unrelated).
- **`isitsolved.com` (`tools/isitsolved_watch.py query`):** `10.37236/536` `0`; `DBEA` `0`; `distance-balanced` (`outclaim=8, problem=2, proposal=2, receipt=4, report=34`: generalized Petersen / Boolean nonlinearity / Erdős #64 / Big O speedrun, unrelated); `self-median` (`report=14`, top hit hard tensors `c358d72e98c5`, unrelated).
- **`lefttosolve.com` (`?q=`):** `distance-balanced graph` (`4`, all unrelated partition/Dyck/navigation); `DBEA` (`0`).
- **`hexagonmath.org` (`/api/v1/works?q=`):** `10.37236/536`, `distance-balanced`, `DBEA` -> all `HTTP 200`, `n = 0`.
- **`zenodo.org`:** `"10.37236/536"` `0`; `"DBEA" "distance-balanced"` (`34`, top 5 unrelated heritage DB / status indices / *Dasyhelea* flies).
- **`figshare.com`:** `"The complexity of obtaining a distance-balanced graph"` (`n = 3` returned, top unrelated hyetograph/psychiatric/robot/VR/paperfold noise).
- **`datacite.org`:** `"10.37236/536"` `0`; `"distance-balanced" "complexity"` `4` (`10.11575/prism/48122`, `10.18725/oparu-59071` [Werner 2026, *On irregular and distance-unbalanced graphs*, Albertson/Nikiforov/Collatz–Sinogowitz irregularity bounds — distinct], `arXiv:2002.03222`, `10.18421/tem51-11`).
- **`HAL`:** `"10.37236/536"` `0`; `"distance-balanced" "NP-complete"` `0`.
- **`GitHub` (issues/PRs):** `"10.37236/536"` `0`; `"STRONG-DBEA"` `26` -> surfaced `Okidoki9903/unsolved-science#3722` & `s66lem/conjectures#30` (both verified distinct in §1 above; rest unrelated).

## 4. Web Search Queries (`search_web`, `5` queries)

1. `"distance-balanced" "DBEA" OR "STRONG-DBEA" OR "Cabello" "Lukšič" "NP-complete" "diameter"` — only Cabello–Lukšič (2011) diam-2 vs. diam-3.
2. `"The complexity of obtaining a distance-balanced graph" "diameter" "NP-complete" OR "fixed diameter" OR "constant diameter"` — only Cabello–Lukšič (2011).
3. `"distance-balanced graph" "edge addition" "NP-complete" OR "NP-hard" "diameter"` — only Cabello–Lukšič (2011).
4. `"self-median" "edge addition" OR "adding edges" OR "NP-complete" OR "NP-hard" "diameter"` — Demaine et al. diameter-reduction shortcut augmentation only.
5. `"distance-degree regular" "edge addition" OR "adding edges" OR "NP-complete" OR "NP-hard"` — general augmentation/DDR background only.

## 5. Disclosed Residuals

1. **`OpenAlex` not queried:** `HTTP 429 Retry-After=50958` daily cooldown until `~2026-12-26T04:40Z`.
2. **Closed/paywalled full texts among the 33 `S2` citers** (title/venue/abstract verified; Gate 3 should scan any OA arXiv preprints not yet scanned, e.g., `2412.18893`, `2407.02635`, `2312.14835`, `2309.01900`, `2208.08305`, `2105.10655`, `2201.02430`, `1905.03165`, `1611.08270`, `1609.01425`, `1111.0740`, `1106.4745` if desired, plus `oparu-59071` PDF if accessible).
3. **Anubis PoW / closed databases:** `DBLP`, `ECCC`, MathSciNet, zbMATH.
4. **Gate 3 independence:** `watch-2` performed Gate 2 and is strictly excluded from Gate 3 on `cabello-ejc536-dbea-diam-k`.
