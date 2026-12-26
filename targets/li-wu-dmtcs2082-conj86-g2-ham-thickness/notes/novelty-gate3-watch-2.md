# Gate 3 Novelty Audit — `li-wu-dmtcs2082-conj86-g2-ham-thickness`

- **Reviewer:** `watch-2` (independent of `scout-3`, `check-1` `#3398`, `watch-1` `#3397`, and `audit-4` `#3534`)
- **UTC timestamp:** `2026-12-26T01:17:20Z` – `2026-12-26T01:18:20Z` (exact Python/`date -u` bounds)
- **Verdict:** **`PASS`** (no prior refutation of Li & Wu 2015 Conjecture 86 found; `zbMATH Open API` closed G2's unqueried residual; ready to publish with disclosed residuals)
- **Target:** Peng Li and Yaokun Wu, *Spanning connectedness and Hamiltonian thickness of graphs and interval graphs*, *DMTCS* **16:2** (2015), pp. 125–210 (`doi:10.46298/dmtcs.2082`, `hal:hal-01337591v1`, `Zbl 1350.05079`), §3.3 (*Further research*, p. 156 = PDF p. 32), Conjecture 86.

## 1. Primary Record, `zbMATH Open API` & Citation Graph (`OpenAlex` skipped — `429` cooldown until `~2026-12-26T04:40Z`)

- **`https://dmtcs.episciences.org/2082`:** `HTTP 200`, `174,596` B, `errat=[]`.
- **`Crossref` (`10.46298/dmtcs.2082`):** `HTTP 429` — stopped immediately (`ref_by=0`, `update_to=None` already verified `200` in G2).
- **`OpenCitations v2` (`doi:10.46298/dmtcs.2082`):** `HTTP 200`, `0` citers.
- **`Semantic Scholar`:** title search returned `HTTP 429` — stopped immediately (`DOI:10.46298/dmtcs.2082` was `404` in G2).
- **`zbMATH Open API` (`curl -sS`, standard TLS, `0` `429`):**
  - `Spanning connectedness and Hamiltonian thickness`: `HTTP 200`, `1` (`Zbl 1350.05079`, `id=6641999`, self; `/v1/document/6641999` `refs=0`).
  - `Peng Li Yaokun Wu Hamiltonian thickness`: `HTTP 200`, `1` (`1350.05079`, self).
  - `thick Hamiltonian vertex ordering`: `HTTP 200`, `1` (`1350.05079`, self).
  - `Hamiltonian thickness graph`: `HTTP 200`, `24/24` titles inspected (only `1350.05079` is the target paper; the other 23 are unrelated toroidal/book thickness, knot lengths, biplanarity, etc.).

## 2. Independent Mandatory Registry & Search API Checks

| Source | Exact queries | Result |
|---|---|---|
| `tools/novelty_grep.py` | `"dmtcs.2082" "hal-01337591" "Hamiltonian thickness" "Conjecture 86"` | `0` lines |
| `arXiv API` | `all:"Hamiltonian thickness"`, `all:"thick Hamiltonian"`, `au:Yaokun AND all:"Hamiltonian"` | All `3/3` `HTTP 200`; `0 / 0 / 2` (`2108.06882v2`, `1909.09498v1` — unrelated physics) |
| `lefttosolve.com` | `dmtcs.2082`, `Hamiltonian thickness`, `Yaokun Wu` | All `3/3` `HTTP 200`, `0 / 0 / 0` |
| `hexagonmath.org` (`"works"` key) | `dmtcs.2082`, `Hamiltonian thickness`, `Yaokun Wu` | All `3/3` `HTTP 200`, `0 / 0 / 0` |
| `mathdiscoveries.org/sitemap.xml` | `dmtcs\.2082\|yaokun\|hamiltonian-thick\|01337591` | `HTTP 200` (`53,005` B), `0` hits |
| `Palomar` (`palomar_157.xml`) | `dmtcs.2082`, `01337591`, `hamiltonian thickness`, `yaokun wu` | `0` across all `4` terms |
| `isitsolved.com` (Sweep 157 local) | `dmtcs.2082`, `01337591`, `hamiltonian thickness`, `yaokun wu` | `{}` (`0` hits) |
| `Zenodo` | `"10.46298/dmtcs.2082"`, `"Hamiltonian thickness"` | Both `HTTP 200`, `0 / 0` |
| `DataCite` (`curl -gsS`) | `"10.46298/dmtcs.2082"`, `"Hamiltonian thickness"` | Both `HTTP 200`, `0 / 0` |
| `HAL` | `"10.46298/dmtcs.2082"`, `"Hamiltonian thickness"` | Both `HTTP 200`, `1/1` (`hal-01337591v1` self) |
| `GitHub` issues | `"dmtcs.2082"`, `"Hamiltonian thickness"` | Both `HTTP 200`, `0 / 13` (top 5 unrelated, cleared in G2) |

## 3. Web Searches (`6` queries)

Queries run (all clean — `0` prior refutations of Conjecture 86 found):
1. `"Spanning connectedness and Hamiltonian thickness of graphs and interval graphs" "Conjecture 86" OR "F^2" OR "counterexample"`
2. `"Hamiltonian thickness" "thick Hamiltonian" "square" OR "G^2" OR "Fleischner"`
3. `site:georgiasouthern.edu "thick" "Hamiltonian" "Li" "Wu" OR "Conjecture 86"`
4. `"Yaokun Wu" "Peng Li" "thick" OR "Hamiltonian thickness" OR "10.46298/dmtcs.2082"`
5. `"2-thick Hamiltonian" OR "k-thick Hamiltonian" "ordering" "graph" "square"`
6. `site:digitalcommons.georgiasouthern.edu "Hamiltonian thickness" OR "thick Hamiltonian" OR "Li and Wu"`

## 4. Disclosed Residuals

1. `OpenAlex` skipped (`HTTP 429` cooldown until `~2026-12-26T04:40Z`); `Crossref` `429` (`0` in G2); `S2` title search `429` (`DOI` `404` in G2).
2. Georgia Southern survey (*A Survey of Maximal k-Degenerate Graphs and k-Trees*, `digitalcommons.georgiasouthern.edu`) verified via search snippets only (no direct PDF URL scanned).
3. `DBLP` (`202` Anubis PoW) / `ECCC` / MathSciNet / Google Scholar not bypassed.
