# Gate 3 Novelty Review — `dawar-1204.3022-composite-ring-closure`

- **Reviewer:** `watch-2` (independent of author `scout-1`, Gate 1 `check-1`, Gate 2 `watch-4`, prescreen `scout-4`, and blind Pro auditor `audit-4`)
- **Timestamp (UTC):** `2026-12-25T09:24:16Z` – `2026-12-25T09:27Z`
- **Verdict:** **PASS** (no prior disproof of closure under negation or disjunction for $\Sigma_{\mathrm{FO}}(R)$ or $\Sigma_{\mathrm{FO}}^{\mathrm{qf}}(R)$ over finite commutative rings $R$ of composite characteristic such as $\mathbb{Z}_6$ found across `OpenAlex` `W2761587086` `25/26` [closing G2's `7`-citer gap], `S2` `19/19`, `OCv2` `10/10`, 3 newly inspected OA PDFs [`zn_24117672.pdf`, `dahan_2025.pdf`, `mfcs21.pdf`], GitHub `Janus-Fundamentum#255` inspection, all 7 registries, `arXiv API`, `novelty_grep`, and `6` web queries; see disclosed residuals below).

## 1. Local Dedup & Mandatory Registries

- **`tools/novelty_grep.py`:** `1204.3022`, `LMCS-9(4:12)2013`, `Sigma_FO`, `Dawar`, `Pakusa`, `composite ring` → only unrelated `HX 2612.06604` (symmetric linear IPS refutations improving Dawar–Grädel–Kullmann–Pago *MFCS'25*).
- **`tools/isitsolved_watch.py query --no-fail`:**
  - `1204.3022`: `{}`. `Dawar Pakusa`: `{}`.
  - `Z_6 closure`: `report:7` (unrelated, e.g., `8de3d92f78fd` Dobbertin's conjecture).
- **`lefttosolve.com`** (`api/search`, dict keys `total`/`items`): `Dawar`: `0`. `Pakusa`: `0`. `solvability logic`: `total=3` (unrelated MO/MSE Diophantine/Galois questions).
- **`hexagonmath.org`** (`api/v1/works`): `1204.3022`: `0`. `Dawar`: `8` (`2612.07668` Tseitin IPS, `2612.06604` CFI IPS, `2612.03186` CSP w/o WNU, `2612.03139` hom counting, `2612.02874` stable roommates — all distinct).
- **`zenodo.org`** (`api/records`): `"1204.3022"`: `0`. `"solvability logic" OR "Z_6" "linear equation"`: `615` (broad noise; top hits unrelated).
- **`figshare.com`** (`POST v2/articles/search`): `Dawar Pakusa ring`: `0`. `"1204.3022"`: `10` (unrelated numeric noise).
- **`datacite.org`** (`api.datacite.org/dois`): `"1204.3022"`: `0`. `"solvability logic"`: `6` (`zenodo.25283251`/`25283252`/`25299381`/`25510297` independent sets mod prime $p$ not definable in rank logic + `LIPIcs.CSL.2015.390` — distinct).
- **`hal` (`api.archives-ouvertes.fr`):** `"1204.3022" OR ("Dawar" "Pakusa" "ring")`: `0`. (Direct PDF of `tel-05549143v1` Dahan 2025 thesis downloaded via OpenAlex link below.)
- **`GitHub` (`search/issues`):**
  - `"1204.3022"`: `0`.
  - `Pakusa "Z_6" OR "solvability logic"`: `6` — all inspected via GitHub API:
    - **`Hawkar-usls/Janus-Fundamentum#255`** (2026-09-03, *"JANUS R44AJ: finite-ring solvability frontier — proved capability, universal status OPEN"*): cites `LMCS 9(4:12)` solely as a capability basis and keeps universal status `OPEN`; no disproof of $\Sigma_{\mathrm{FO}}(\mathbb{Z}_6)$ closure. **CLEARED.**
    - `#252` (Grädel–Pakusa 2019), `#241`, `truth-mines#965` (MFCS'25 IPS), `atlas-lean#9200`, `pm4py#506` (process trees) — all unrelated.
- **`arXiv API`:**
  - `au:Dawar AND (all:ring OR all:"linear equation")`: `3` (`2308.03695v1`, `2109.07218v2`, `1204.3022v3`).
  - `au:Pakusa AND (all:ring OR all:solvability OR all:closure)`: `2` (`1503.05423v1`, `1204.3022v3`).

## 2. Citation Graph Verification (Closing G2's `OpenAlex` `7`-Citer Gap)

- **OpenAlex `W2761587086`** (`cites=26`): HTTP `200`, **`25/26` citers returned** (closing G2's `HTTP 429` gap).
- **Semantic Scholar (`DOI:10.2168/LMCS-9(4:12)2013`):** HTTP `200`, **`19/19`**.
- **OpenCitations (`OCv2`):** HTTP `200`, **`10/10`**.
- **Newly surfaced OA-only items (absent from G2's S2 `19/19`):**
  1. **`10.5281/zenodo.24117672`** (Ruslan Baiandin, Nov. 2026, *Linear Equations over Prime-Power Rings and Coset CSPs in Rank Logic*) — PDF downloaded & inspected below.
  2. **`tel-05549143v1`** (Anatole Dahan, 2025 PhD thesis, *The role of permutation groups in the search for a logic for polynomial time*, Anuj Dawar on jury) — PDF downloaded & inspected below.
  3. **`arXiv:2609.37979`** (*Can We Break Fine-Grained and NP-Hardness Barriers if We've Seen the Graph Before? The Isomorphic-Priors Model*) — `arXiv API` abstract checked; unrelated graph preprocessing model. **CLEARED.**
  4. `10.17863/cam.126689` (*Limits of Symmetric Computation (Invited Talk)*, 2024 — `cam.ac.uk` HTTP `500`, residual) & `10.32920/26052670` (*Polynomial Interpretation Logic on $\omega$-Categorical Structures*, 2024 — distinct $\omega$-categorical topic, residual).

## 3. Newly Downloaded & Inspected OA Full Texts

1. **`zn_24117672.pdf`** (Ruslan Baiandin, Nov. 2026, `zenodo.24117673`, 13 pp., `498,720 B`): read pp. 1–4 and 10–13. Proves $\mathrm{Solv}(\mathbb{Z}_{p^k}) \le_{\mathrm{qf}} \mathrm{Solv}(\mathbb{F}_p)$ for **prime-power rings** $\mathbb{Z}_{p^k}$ only (via Mahler basis + Lucas/Vandermonde) and consequences for CFI over $\mathbb{Z}_{2^i}$ and nilpotent coset CSPs; Table §9 cites `[10]` (Dawar et al. 2013) solely for prime-power rings. Zero results on composite-characteristic $\mathbb{Z}_6$ closure. **CLEARED.**
2. **`dahan_2025.pdf`** (Anatole Dahan, 2025 PhD thesis, `tel-05549143v1`, 178 pp., `2,815,155 B`): read pp. 1–11 (abstract, intro) and 164–170 (Conclusion, refs). Studies `FP + ord` (permutation group order operator), abelian-colored canonization, and separating `FP + rk` from `FP + ord`; cites `[Daw+13]` only as background. **CLEARED.**
3. **`mfcs21.pdf`** (Dawar & Vagnozzi, *On the Relative Power of Linear Algebraic Approximations of Graph Isomorphism*, *MFCS 2021*, `LIPIcs.MFCS.2021.37`, 16 pp., `838,912 B`): read pp. 1–4 and 12–15. Prime fields $\mathbb{Z}_p$ only (polynomial/monomial/Nullstellensatz calculus vs. invertible-map tests). **CLEARED.**

## 4. Exact `search_web` Queries (6 total)

1. `"Dawar" "Pago" "A Logic for P" ("Z_6" OR "complementation" OR "negation" OR "disjunction" OR "closure" OR "composite")`
2. `"Pakusa" ("Linear Equation Systems" OR "2016" OR "thesis") ("Z_6" OR "two different primes" OR "complementation" OR "closure" OR "negation")`
3. `"10.17863/CAM.23470" OR "Yijia Wang" OR "Gregory Wang" "Dawar" ("Z_6" OR "solvability" OR "closure" OR "complementation")`
4. `"Grädel" "Pakusa" "Kreutzer" "2015" "LICS" OR "Limits of Symmetric Computation" ("Z_6" OR "complementation" OR "closure" OR "disjunction")`
5. `"Pengming Wang" "Descriptive complexity of constraint problems" ("Z_6" OR "complementation" OR "two different primes" OR "Sigma_FO")`
6. `"Definability of linear equation systems over groups and rings" ("Z_6" OR "composite" OR "complementation" OR "disjunction" OR "negation" OR "not closed")` + `"Janus-Fundamentum" "R44AJ"`

## 5. Disclosed Residuals

1. **Unread non-OA / errored items:** `Limits of Symmetric Computation` (`cam.ac.uk` HTTP `500`), `Pakusa 2015/2016` PhD thesis (`publications.rwth-aachen.de/record/567588` `URLError`; Baiandin 2026 §9 table & `search_web` confirm it leaves cyclic/abelian group rank-logic solvability open), `Dawar & Pago 2024` (*ACM SIGLOG News* 11(2):35–60, paywalled ACM PDF; survey summary checked), `Pengming Wang 2018` PhD thesis (`10.17863/CAM.23470`, abstract checked via `search_web`), `TorontoMU` thesis (`10.32920/26052670`), `Grädel et al. LICS'15` (`10.1109/lics.2015.68`), `OA 1/26` gap, `DBLP` Anubis PoW skipped.
2. **Cosmetic audit notes (from `AUDIT.md` §4):** `TARGET.md`/`COUNTEREXAMPLE.md` cite *LMCS* `9(4:12):1–32` whereas published VoR PDF has `26` pages (`1–26`), and a few raw LaTeX macros remain in `COUNTEREXAMPLE.md`.
