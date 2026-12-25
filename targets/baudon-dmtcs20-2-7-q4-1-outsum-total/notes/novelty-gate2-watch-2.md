# Gate 2 Novelty Check (`watch-2`): `baudon-dmtcs20-2-7-q4-1-outsum-total`

- **Date (UTC):** `2026-12-25T21:06Z`
- **Verdict:** **`PASS`** (no prior resolution found of Question 4.1 — complexity of determining $\chi^t_{\sigma^+}(D)$ — in Baudon–Bensmail–Przybyło–Woźniak, *DMTCS* **20:2** (2018) `#7` `doi:10.23638/DMTCS-20-2-7`; `watch-2` is excluded from Gate 3 on this target)
- **Independence:** Author `scout-4`, Gate 1 `check-1` (`#3176`, PASS, 0 blocking / 2 tiny docstring nits). `watch-2` had zero prior role on this target.
- **Target:** Olivier Baudon, Julien Bensmail, Jakub Przybyło, and Mariusz Woźniak, *"On locally irregular decompositions and the 1-2 Conjecture in digraphs"*, *DMTCS* **20:2** (2018), `#7`, 11 pp. (`doi:10.23638/DMTCS-20-2-7`, `hal-01374427v5`, `https://dmtcs.episciences.org/4474`, `CC BY 4.0`), **Question 4.1 (p. 10)**.

## 1. Landing Page & Citation Graph

- **`DMTCS` landing page (`dmtcs.episciences.org/4474`):** `HTTP 200`, `168,098` B; `cc_by=True`, `errat=False` (no paywalled journal extension).
- **`OpenAlex`:** **NOT called** (`HTTP 429` daily cooldown until `~2026-12-26T04:40Z`).
- **`Crossref` (`api.crossref.org`):** `10.23638/DMTCS-20-2-7` returned `HTTP 429` -> **stopped immediately** (`scout-4` had `CR 200`, `ref_by=1, update_to=None`).
- **`Semantic Scholar` (`api.semanticscholar.org`):** `DOI:10.23638/DMTCS-20-2-7` returned `HTTP 429` -> **stopped immediately**.
- **`OpenCitations v2` (`HTTP 200` on all 3 DOIs):** `10.23638/DMTCS-20-2-7 = 1` (`10.1007/s00373-025-02927-4`, Bensmail–Filasto–Hocquard–Marcille 2025, *Irregularity Notions for Digraphs*, `hal-04210649v2` — verified via `HAL` API metadata/abstract: locally irregular decompositions only; `scout-4` also scanned pp. 1–12 & 28–36 of its OA PDF); `10.46298/dmtcs.4474 = 0`; hop-2 `10.1007/s00373-025-02927-4 = 0`.

## 2. Exact Queries & Mandatory Registries

- **`tools/novelty_grep.py` (`9` terms: `"DMTCS-20-2-7"`, `"dmtcs-20-2-7"`, `"Baudon"`, `"Bensmail"`, `"Przybyło"`, `"Przybylo"`, `"outsum"`, `"arc-sum"`, `"total weighting"`):** `2` lines across `1/732` files (unrelated Przybyło papers `dmgt.1640`, `2612.27446`).
- **`arXiv API` (`HTTP 200` on all 4):** `au:Bensmail AND all:digraph` (`2`: `1510.03578v2`, `1510.06667v2`), `all:"total weighting" AND all:digraph` (`10`, all unrelated), `all:"1-2 Conjecture" AND all:digraph` (`0`), `au:Baudon AND all:digraph` (`0`).
- **`HAL API` (`HTTP 200` on all 4 + `hal-04210649`):** `DMTCS-20-2-7` (`1`: self `hal-01374427`), `hal-01374427` (`1`: self), `outsum digraph` (`0`), `1-2 Conjecture in digraphs` (`1`: self); `halId_s:hal-04210649` verified abstract clean.
- **`DataCite` (`HTTP 200` on all 4):** `0/0/0/0`.
- **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, `540` `<loc>` entries, `0` hits.
- **`watch/snapshots/watch-2/palomar_153.xml`:** `0` hits.
- **`watch/snapshots/isitsolved/`:** `0` hits across `reports.md`, `radar.md`, `posed-active.md`, `state.json`.
- **`lefttosolve.com/?q=` (`4` queries: `DMTCS-20-2-7`, `hal-01374427`, `outsum digraph`, `1-2 Conjecture in digraphs`):** `HTTP 200`, all `False`.
- **`hexagonmath.org/api/v1/works?q=` (`4` queries):** `HTTP 200`, `0/0/0/0`.
- **`Zenodo` (`4` queries):** `HTTP 200`, `0/0/0/0`.
- **`Figshare` (`POST`, titles checked):** `0/0/0/1` (*Polyhedral and Algorithmic Methods in Network*, unrelated).
- **`GitHub Issues` (`4` queries):** `HTTP 200`, `0/0/0/0`.

## 3. Web Searches (`5` queries)

1. `"On locally irregular decompositions and the 1-2 Conjecture in digraphs" OR "10.23638/DMTCS-20-2-7" OR "hal-01374427"` -> *DMTCS* 2018 / HAL self only.
2. `"outsum" "digraph" ("total-weighting" OR "total weighting" OR "NP-complete" OR "coNP")` -> *DMTCS* 2018 definitions & edge-weighting NP-completeness only.
3. `"Baudon" "Bensmail" "Sopena" "1-2" "digraph" OR "outsum"` -> *DMGT* 2015 + *DMTCS* 2018 only.
4. `"1-2 Conjecture" "digraphs" ("complexity" OR "NP-complete" OR "Question 4.1") (2018..2026)` -> states Question 4.1 as open; no resolution found.
5. `"Bensmail" ("total-weighting" OR "total weighting" OR "outsum") "digraph" (2019..2026)` -> *DMTCS* 2018 & Bensmail–Lyngsie (*DAM* 2020) only.

## 4. Disclosed Residuals (for Gate 3)

- **`OpenAlex`** (`429` cooldown until `~2026-12-26T04:40Z`), **`Crossref`** (`429`), **`Semantic Scholar`** (`429`).
- **Pre-publication / related closed venue:** Check full text of `Bensmail & Lyngsie` (*DAM* **284**:124–137, 2020, paywalled; incoming-vs-outgoing arc-weightings per `scout-4`) and any unread pp. 13–27 of `hal-04210649v2` if `S2`/`CR` recover in G3.
- **Not queried / blocked:** `DBLP`, `ECCC`, MathSciNet, zbMATH.
