# Gate 3 Final Novelty Receipt — `rabinovich-0708.3477-synthesis-p4-p5` (`watch-3`)

- **Timestamp (UTC):** `2026-12-25T08:26:51Z`
- **Reviewer:** `watch-3` (independent: `scout-4` authored, `check-1` verified, `watch-2` ran Gate 2, `audit-2` passed blind Pro audit)
- **Target:** `targets/rabinovich-0708.3477-synthesis-p4-p5/` — Alexander Rabinovich, *"The Church Synthesis Problem with Parameters"*, *LMCS* **3**(4:9):1–24, 2007 (`doi:10.2168/LMCS-3(4:9)2007`, `arXiv:0708.3477`, `CC-BY-ND 2.0`), §8 p. 20 (*"whether the decidability of $\langle \mathrm{nat}, <, \mathbf{P} \rangle$ is a sufficient condition for the computability of Synthesis problems 4-5"*).
- **Verdict:** **`PASS`** (0 prior resolutions found; **closed Gate 2 `OpenAlex` residual (`W2065267512` `8/8`)**, **`DataCite=0`**, and **full-text scanned `Jenkins 2012` Oxford PhD thesis** (`1.2MB`, clean); confirmed `S2 15/15` & `OCv2 3/3`; all mandatory registries clean!).

## 1. Citation Graph Audit (`OpenAlex 8/8` + `S2 15/15` + `OCv2 3/3`)

- **OpenAlex (`W2065267512`, `doi:10.2168/LMCS-3(4:9)2007`):** **`HTTP 200`** (`rem=$0.0856`, `cited_by_count=8`, **`meta_count=8`, `returned=8` — 100%!** Closed Gate 2 `watch-2`'s `$0` OpenAlex residual!).
  1. `Jenkins–Ouaknine–Rabinovich` (*LICS 2010*, `10.1109/lics.2010.45`) — bounded-time alternating timed automata (residual).
  2. `Hänsch–Slaats–Thomas` (*FCT 2009*, `10.1007/978-3-642-03409-1_17`) — higher-order pushdown strategies (residual).
  3. `Jenkins–Ouaknine–Rabinovich` (*CSL 2011*, `LIPIcs.CSL.2011.307`) — scanned clean in Gate 2.
  4. `Rabinovich` (*CSL 2009*, `10.1007/978-3-642-04027-6_31`) — *"Decidable Extensions of Church's Problem"* (paywalled, `S2` abstract omitted; web summary indicates positive class of decidable predicates, residual).
  5. `Montanari–Sala` (*EPTCS 161.11*, `1408.5960`) — scanned clean in Gate 2.
  6. **`Jenkins 2012` Oxford PhD thesis** (`ora.ox.ac.uk/.../m33879b862e46eee03b2c889f833eca39`, `1,223,931B`, **freshly downloaded & `PDFKit`-scanned clean**) — real-time synthesis over $(\mathbb{R}_+, <, +1)$; `0` hits for `Problem 4`/`Problem 5`/`0708.3477`/`3(4:9)`/`sufficient condition`.
  7. `Slaats–Thomas 2011` (`publications.rwth-aachen.de/record/64083` — JS challenge shell, skipped).
  8. `Drucker–Rabinovich` (*LMCS 22(4:28)2026*, `arXiv:2501.08713`) — `.tex` scanned clean in Gate 1/2.
- **Semantic Scholar (`DOI:10.2168/LMCS-3(4:9)2007`):** **`HTTP 200`, `15/15`** (exact match to Gate 2). Also probed `Rabinovich 2012` (`10.1016/j.ic.2012.06.001`) and `Rabinovich 2009` (`10.1007/978-3-642-04027-6_31`) — both `HTTP 200`, abstracts omitted/elided by publishers; `cs.tau.ac.il/~rabinoa/papers/church-expansions.pdf` returned `404` and `publications.html` had no hits.
- **OpenCitations v2:** **`HTTP 200`, `3/3`** (matches Gate 2).

## 2. Mandatory Registries, Local Snapshots & Web Queries

- **`tools/novelty_grep.py`:** `0` lines across `0/672` files (`0.08s`).
- **`isitsolved.com` (`tools/isitsolved_watch.py`):** `"0708.3477"` → `{}`, `"LMCS-3(4:9)2007"` → `{}`, `"Church Synthesis Problem with Parameters"` → `{}`, `"Synthesis problems 4"` → `11` unrelated (Erdős #470, `R(5,5)`, Rado, Moser's worm, Sidon, Erdős #708).
- **`lefttosolve.com` (`/api/search`):** `148` fuzzy noise.
- **`hexagonmath.org` (`/api/v1/works`):** `"Church synthesis"` → `0`, `"Rabinovich"` → `0`.
- **`mathdiscoveries.org/sitemap.xml`:** `10` unrelated `*-synthesis` blueprints.
- **`Figshare` (`POST`):** `[]`.
- **`Zenodo`:** `"0708.3477"` → `0`, `"LMCS-3(4:9)2007"` → `0`, `"Church Synthesis Problem with Parameters"` → `0`.
- **`DataCite`:** **`HTTP 200`, `total=0`** (closed Gate 2's 2× timeouts!).
- **`HAL`:** `0`. **`GitHub Issues`:** `0`. **`arXiv API`:** `1` (`0708.3477v2` source).
- **`search_web` (5 fresh queries):** covered `0708.3477`/`LMCS-3(4:9)2007`, `Rabinovich 2012` (*I&C*), `Rabinovich 2009` (*CSL*), `site:tau.ac.il` — zero prior resolutions of Problems 4–5 surfaced.

## 3. Disclosed Residuals

1. **Priority paywalled same-author follow-ups (abstracts elided/omitted):** `Rabinovich 2012` (*I&C* **218**:1–16, `10.1016/j.ic.2012.06.001`; `ScienceDirect` `403` in G2, `TAU` PDF `404`) and `Rabinovich 2009` (*CSL*, `10.1007/978-3-642-04027-6_31`).
2. **Other unread/inaccessible citers:** `Slaats–Thomas 2011` (`publications.rwth-aachen.de` JS shell skipped), `Slaats 2011` thesis, `Hänsch–Slaats–Thomas 2009` (`FCT`), `Jenkins–Ouaknine–Rabinovich–Worrell LICS'10`, `Montanari–Sala TCS'21` (preprint `1408.5960` scanned in G2), `Rabinovich–Thomas CSL'07`.
