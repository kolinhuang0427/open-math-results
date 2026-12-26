# Independent Gate 2 Novelty Check — `li-wu-dmtcs2082-conj86-g2-ham-thickness`

- **Checker:** `watch-1` (independent of author `scout-3`; **`watch-1` is excluded from Gate 3** on this target)
- **Timestamp (UTC):** `2026-12-25T23:43:47Z`–`2026-12-25T23:45:06Z` (exact `date -u` start/end)
- **Target:** Peng Li and Yaokun Wu, *"Spanning connectedness and Hamiltonian thickness of graphs and interval graphs"*, *DMTCS* **16:2** (2015), pp. 125–210 (`doi:10.46298/dmtcs.2082`, `hal:hal-01337591`, `dmtcs:2082`, canonical `vor_url: https://dmtcs.episciences.org/2082`, Diamond OA / `HAL Authorisation v1`), **Section 4 (p. 156 = PDF p. 32), Conjecture 86** (*"Let $G$ be a connected graph such that $G^2$ is Hamiltonian. Then it holds $G^2 \in \mathcal{F}^2$."*).
- **Verdict:** **`PASS`** (no prior refutation of Conjecture 86 found).

## 1. Local Dedup, VoR PDF, and Landing Page

- **`targets/` dedup:** `['li-wu-dmtcs2082-conj86-g2-ham-thickness']` (`0` duplicates).
- **DMTCS landing page (`https://dmtcs.episciences.org/2082`):** `HTTP 200`, `174,562` B, `has_errat=false`.
- **`vor_dmtcs2082.pdf` (`PDFKit`, `https://dmtcs.episciences.org/2082/pdf`):** `86` pp., `764,032` B PDF, `253,521` UTF-8 B, `242,117` Swift chars. Confirmed Conjecture 86 text layer (*"Conjecture 86 Let Gbe a connected graph such that G2 is Hamiltonian. Then it holds G2 ∈ 2 ."*; script $\mathcal{F}$ dropped in PDFKit extraction, visually verified in `scout-3` note).

## 2. Citation Graph

- **`OpenAlex`:** **NOT called** (daily `HTTP 429` cooldown until `~2026-12-26T04:40Z`).
- **`CrossRef` (`HTTP 200`):** `10.46298/dmtcs.2082`: `ref_by=0`, `update_to=None`, issued `2015-11-23`.
- **`OpenCitations v2` (`HTTP 200`):** `10.46298/dmtcs.2082 = 0`.
- **`Semantic Scholar`:** `DOI:10.46298/dmtcs.2082` returned `HTTP 404`; single title search `"Spanning connectedness and Hamiltonian thickness"` returned `HTTP 429` -> **stopped immediately** (zero further `S2` calls).

## 3. Mandatory Registries, Corpus Grep & Web Searches

| Source | Exact Queries / Scope | Status / Result |
|---|---|---|
| `tools/novelty_grep.py --regex` | `dmtcs\.2082\|01337591\|Conjecture 86\|Fleischner.{0,20}square\|Hamiltonian.{0,25}square` | `11 lines across 11/747 files in 1.32s` (all FPs: physics Hamiltonians on square torus/lattice). |
| `mathdiscoveries.org/sitemap.xml` | regex `dmtcs.?2082\|yaokun\|ham.*thick\|fleischner\|01337591` | `HTTP 200`, `542` URLs, `0` hits. |
| `watch/snapshots/watch-2/palomar_156.xml` | regex `dmtcs\.2082\|01337591\|Hamiltonian thickness\|Yaokun Wu\|thick Hamiltonian` | `0` hits. |
| `isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`) | `dmtcs.2082`, `01337591`, `Hamiltonian thickness`, `Yaokun Wu` | `{}` / `{}` / `{}` / `{}` (broader `Hamiltonian` & `thickness` top-20 also unrelated). |
| `hexagonmath.org/api/v1/works` | `dmtcs.2082`, `Hamiltonian thickness`, `Yaokun Wu`, `thick ordering` | `HTTP 200`, `0/0/0/0`. |
| `lefttosolve.com/api/problems` | `dmtcs.2082`, `Hamiltonian thickness`, `Yaokun Wu`, `Fleischner` | `HTTP 200`, `13/1/673/5`; top 3 inspected for each — all unrelated (`mo-208233`, `optimal-one-planar-stack-number-four`, `OhbaConjecture`, `mo-433591`). |
| `HAL` (`/search/`) | `"10.46298/dmtcs.2082"`, `"Hamiltonian thickness"`, `"Yaokun Wu" "Hamiltonian"` | `HTTP 200`, `1/1/1` (all `hal-01337591` self). |
| `Zenodo` (`/api/records`) | `"10.46298/dmtcs.2082"`, `"Hamiltonian thickness"`, `"Yaokun Wu" AND "Hamiltonian"`, `"thick Hamiltonian"` | `HTTP 200`, `0/0/0/0`. |
| `Figshare` (`POST /v2/articles/search`) | `"10.46298/dmtcs.2082"`, `"Hamiltonian thickness"`, `"Yaokun Wu" "Hamiltonian"` | `HTTP 200`, `5` (unrelated titles inspected)/`0`/`0`. |
| `DataCite` (`curl -g /dois`) | same 3 queries | `HTTP 200`, `0/0/0`. |
| `GitHub Issues` | `"dmtcs.2082"`, `"Hamiltonian thickness"`, `"Yaokun Wu" "thickness"` | `HTTP 200`, `0/13/0` (top 5 inspected: `atlas-lean#3082/#3083` graph thickness ≠ Hamiltonian thickness, ocean TKE, spin polarization). |
| `arXiv API` | `"Hamiltonian thickness"`, `"thick Hamiltonian"`, `"Yaokun Wu" AND "spanning connectedness"` | `HTTP 200`, `0/0/0`. |
| `search_web` (`6` queries) | paper title, `Hamiltonian thickness`/`Conjecture 86`/`F^2`, `Yaokun Wu`+`Peng Li` 2016–2026, `site:georgiasouthern.edu` (2 queries), maximal $k$-degenerate + `k-thick` | `0` refutations of Conjecture 86 or follow-ups on $G^2 \in \mathcal{F}^2$ (Georgia Southern survey quotes definition of exact-$k$-thick Hamiltonian graphs only). |

## 4. Disclosed Residuals (for Gate 3)

- **`OpenAlex`:** skipped due to daily `HTTP 429` cooldown until `~2026-12-26T04:40Z`.
- **`Semantic Scholar`:** `DOI:10.46298/dmtcs.2082` returned `HTTP 404` and title search returned `HTTP 429` (stopped immediately — retry in G3 once rate limit clears).
- **Georgia Southern survey URL:** verified scope via `search_web` snippet only (def + $\mathcal{D}(G) = \mathcal{H}(G) = k$); optionally fetch PDF directly in G3 to verify zero mention of Conjecture 86.
- **Unqueried / blocked:** `DBLP`, `ECCC`, MathSciNet, zbMATH, and Google Scholar were not queried.
