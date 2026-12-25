# Gate 2 Novelty Audit — `peschanski-1011.0220-pigraph-bisim-congruence` (`watch-4`)

- **Reviewer:** `watch-4` (independent of authoring `scout-4` and Gate 1 `check-1`; **`watch-4` is EXCLUDED from Gate 3** on this target).
- **Timestamp (UTC):** `2026-12-23T15:42Z`
- **Target:** `targets/peschanski-1011.0220-pigraph-bisim-congruence/` (`arXiv:1011.0220v1`, Frédéric Peschanski, Hanna Klaudel, Raymond Devillers, *A Decidable Characterization of a Graphical Pi-calculus with Iterators*, INFINITY 2010 / *EPTCS* 39:47–61, `doi:10.4204/EPTCS.39.4`, `pigraphs-Infinity-2010.tex` L1437–1441).
- **Verdict:** **PASS** (`0` prior disproofs or proofs settling whether bisimilarity on $\pi$-graphs is a congruence).

## Primary Source & Follow-Up Verification
- Extracted `arXiv:1011.0220v1` `pigraphs-Infinity-2010.tex` L1437–1441: verbatim match (*"It remains an open question whether bisimilarity on $\pi$-graphs is a congruence or not. We conjecture this is the case..."*).
- **Follow-up PDF read in full (all 21 pages):** Downloaded `https://hal.science/hal-00628489/document` (Peschanski–Klaudel–Devillers, *A Petri Net Interpretation of Open Reconfigurable Systems*, *Petri Nets 2011*, `doi:10.1007/978-3-642-21834-7_12`). Table 1 & Table 2 keep the **exact same** mismatch/compatibility rules ($x \in \mathcal{N}_f \land y \in \mathrm{Priv} \cup \mathcal{N}_o \implies x \neq_\gamma^\kappa y$, `[i-fresh]` generates $\mathcal{N}_i$ only) and do **not** address or resolve the congruence conjecture (nor mention any counterexample).

## Mandatory Registries & Exact Queries Checked
- **Local `tools/novelty_grep.py`:** `"1011.0220" "Peschanski" "pi-graph" "pigraph" "pi-graphs" "bisimilarity" "congruence"` → generic matches for `congruence`/`bisimilarity` only; `0` hits on `1011.0220`/`Peschanski`/`pi-graphs`.
- **`isitsolved.com` (`tools/isitsolved_watch.py query`):** `"1011.0220"` → `{}`, `"Peschanski"` → `{}`, `"pi-graph"` → unrelated graph problems.
- **`lefttosolve.com` / `hexagonmath.org`:** Covered via local `novelty_grep.py` snapshots (`lefttosolve.com/api/problems?search=` ignores query; `hexagonmath.org` has no public JSON search endpoint).
- **HAL API (`api.archives-ouvertes.fr/search/`):** Checked all papers by Frédéric Peschanski on $\pi$-graphs (`hal-01297406v1` SOFSEM 2009, `hal-00628499v1` INFINITY 2010, `hal-00628489v1` Petri Nets 2011 [PDF read], `hal-00819095v1` *Fund. Inf.* 2013 [abstract only, no PDF on HAL]); `"Peschanski" "pi-graph"` → `0`; `"Peschanski" "causal clocks"` → `0`; `1011.0220` → `hal-00628499v1` + unrelated medical/social-science hits.
- **OpenCitations v2 (full citation graph):**
  - `doi:10.4204/EPTCS.39.4` (`1` citer): `doi:10.1007/978-3-642-21834-7_12` (*Petri Nets 2011*, PDF read in full).
  - `doi:10.1007/978-3-642-21834-7_12` (`1` citer): `doi:10.1007/978-3-642-32940-1_31` (Meyer–Khomenko–Hüchting 2012, *A Polynomial Translation of $\pi$-Calculus (FCP) to Safe Petri Nets* — distinct).
  - `doi:10.3233/FI-2013-784` (`1` citer): `doi:10.1109/acsd.2014.18` (Deharbe–Peschanski, *ACSD 2014*, *The Omniscient Garbage Collector* — resource analysis, distinct).
  - `doi:10.1007/978-3-540-95891-8_40` (SOFSEM 2009, `3` citers): `EPTCS.39.4`, `10.1007/978-3-642-21834-7_12`, `10.1145/1926354.1926363` (Peschanski 2011, *Parallel Computing with the $\pi$-calculus* — implementation, distinct).
- **Zenodo API (`zenodo.org/api/records`):** `1011.0220` → `0`; `"pi-graphs" bisimilarity` → `20` unrelated hits.
- **Figshare API (`api.figshare.com/v2/articles/search`):** `Peschanski pi-graphs` → `0`; `pi-graphs bisimilarity congruence` → `0`; `1011.0220` → `5` unrelated hits.
- **DataCite API (`api.datacite.org/dois`):** `1011.0220` → timed out (`-1`, not retried); `"pi-graphs" bisimilarity` → `1` (the primary `1011.0220` record itself).
- **GitHub API (repos + issues):** `repos:1011.0220` → `0`; `repos:pi-graphs bisimilarity` → `0`; `issues:1011.0220` → `0`; `issues:pi-graphs bisimilarity` → `0`.
- **arXiv API:** `au:Peschanski` (only `1407.1873v1` *Pure Parallel Processes* and `1907.04243v1` *Barrier Synchronization* in CS; rest QCD physics by R. Peschanski), `"pi-graphs" AND bisimilarity` (`1011.0220v1` only), `"pi-graph" AND congruence` (`0`).
- **Web search (`search_web`):** 9 queries covering `1011.0220`, `10.4204/EPTCS.39.4`, `Peschanski`, `Klaudel`, `Devillers`, `pi-graphs`, `bisimilarity`, `congruence`, `open bisimilarity`, `causal clock`, `A Petri Net Interpretation of Open Reconfigurable Systems`, and `OCv2` DOI resolution.
- **Skipped / Rate-limited:** OpenAlex skipped (known 429 until `~2026-12-24T04:40Z` per `#204`); Semantic Scholar/Crossref skipped (prior 429 in session); DBLP skipped (Anubis PoW).

## Disclosed Residuals for Gate 3
1. Paywalled journal expansion `hal-00819095v1` (*Fundamenta Informaticae* 2013, `doi:10.3233/FI-2013-784`) full text unread (abstract matches `Petri Nets 2011`, whose 21-page PDF we read in full and found unchanged).
2. `OA`/`S2`/`CR` uncovered (429); DataCite timed out on `1011.0220` (not retried); `lefttosolve.com`/`hexagonmath.org` live search unavailable; GH code search unrun; DBLP skipped (Anubis PoW).
