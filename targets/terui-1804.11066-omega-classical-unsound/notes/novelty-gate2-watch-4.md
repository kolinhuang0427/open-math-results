# Gate 2 Novelty Review — `terui-1804.11066-omega-classical-unsound`

- **Reviewer:** `watch-4` (independent of `scout-2` and `check-1`; **`watch-4` is excluded from Gate 3 on this target**)
- **UTC timestamp:** `2026-12-24T16:33:00Z` (evidence gathered `2026-12-24T16:31Z–16:33Z`)
- **Verdict:** **PASS** (note: `S2 429` / `CR 429` / `OA $0` / `DC` timeout disclosed as Gate 3 citation-graph residuals)
- **Target claim:** Refutation of classical soundness of Terui's `(\Omega_0 left)` rule over the two-element Boolean algebra `B = {0, 1}` using `L = {<}` and the well-foundedness formula $\varphi(X)$ on $(\omega, <)$ (refuting `LI`-, `LK`-, and `LK_ω`-based `|∀X.φ|_0` via $(\omega, <) \equiv (\omega + \mathbb{Z}, <)$), plus exact analysis of `L = {*}` (`LI`-based refuted; `LK`-based sound).

## 1. VoR & License Verification
- **CSL 2018 VoR fetched:** `https://drops.dagstuhl.de/storage/00lipics/lipics-vol119-csl2018/LIPIcs.CSL.2018.37/LIPIcs.CSL.2018.37.pdf` (`HTTP 200`, `542,386` B, 19 pp., `37:1–37:19`, `doi:10.4230/LIPIcs.CSL.2018.37`).
  - License (p. 37:1 verbatim): `© Kazushige Terui; licensed under Creative Commons License CC-BY` (diamond OA).
  - Notes (p. 37:2 verbatim): *"all results in this paper (except Proposition 11) carry over to classical logic too."* (Proposition 11 in CSL 2018 corresponds to Proposition 4.4 in `arXiv:1804.11066v2`.)
- **Extended preprint fetched:** `https://arxiv.org/pdf/1804.11066` (`HTTP 200`, `592,276` B, 35 pp., `arXiv:1804.11066v2 [cs.LO] 9 Apr 2019`).
  - Header (p. 1): `LOGICAL METHODS IN COMPUTER SCIENCE DOI:10.2168/LMCS-???` / `© K. Terui` / `Creative Commons` (draft watermark; `search_web` confirms no published LMCS/APAL/JSL journal version appeared in 2019–2026).
  - **Exact open question (p. 18, §4, immediately after Proposition 4.4, verbatim):** *"This invokes a natural question. Is it possible to find a Boolean-valued counterexample? In other words, is the Ω-rule classically sound? This question is left open."*
  - *(Precision note: Proposition 4.4 works over `L = {*}`, while §4 p. 15 defines general prestructures over arbitrary `L` with predicate symbols `p ∈ L`; `COUNTEREXAMPLE.md` addresses both `L = {<}` and `L = {*}`.)*

## 2. Local Deduplication
- `targets/` check: only `terui-1804.11066-omega-classical-unsound` matched `*terui*`/`*1804.11066*`/`*csl*2018*`/`*omega-classical*`/`*lk-omega*`.
- `tools/novelty_grep.py` (`"1804.11066" "CSL.2018.37" "Terui" "omega-classical" "LK_omega" "well-foundedness"`): `4` lines across `4/608` files (`0.12s`), all unrelated (`cslib` tuple well-foundedness, Lemoine–Viennot well-foundedness).

## 3. Citation Graph Checks
- **OpenAlex:** **Skipped** (`$0` daily budget until `2026-12-25T04:40Z`).
- **Crossref (`10.4230/LIPIcs.CSL.2018.37`):** `HTTP 429` — stopped cleanly.
- **Semantic Scholar (`DOI:10.4230/LIPIcs.CSL.2018.37`):** `HTTP 429` — stopped cleanly.
- **OpenCitations (`OCv2`) hop-1 (`HTTP 200`):**
  - `10.4230/LIPIcs.CSL.2018.37`: `0` citations (`[]`).
  - `10.48550/arXiv.1804.11066`: `0` citations (`[]`).

## 4. Mandatory Registries & Web Searches
| Source | Exact Query | Status | Result |
| --- | --- | --- | --- |
| `isitsolved.com` (`tools/isitsolved_watch.py query`) | `'1804.11066'`, `'CSL.2018.37'`, `'Terui'` | OK | `0` / `0` / `0`. |
| `lefttosolve.com` (`search_web`) | `site:lefttosolve.com "1804.11066" OR "CSL.2018.37" OR "Terui"` | OK | `0` hits. |
| `hexagonmath.org` (`/api/v1/works?q=...&limit=10`) | `1804.11066`, `Terui+Buchholz` | `200` | `total: 0` on both. |
| `figshare` (POST v2 JSON) | `"1804.11066"`, `"CSL.2018.37"`, `"Terui Buchholz Omega"` | `200` | Unrelated HIV/climate hits / `[]`. |
| `zenodo` | `'"1804.11066" OR "CSL.2018.37"'`; broader `("Terui" "Omega rule")` | `200` | Exact: `0`; broader returned unrelated fish data (`10.5281/zenodo.5640132`). |
| `datacite` | `'1804.11066 OR CSL.2018.37 OR (Terui "Buchholz")'` | `-1` | Timeout (`The read operation timed out`). |
| `hal` (`api.archives-ouvertes.fr`) | `'"1804.11066" OR "CSL.2018.37" OR ("Terui" "MacNeille")'` | `200` | `numFound=0`. |
| `GitHub` repos + issues | Exact `'1804.11066' / 'CSL.2018.37'`; broader `(Terui "Omega rule")` | `200` | `0` repos, `0` exact issues (broad `gh_i` returned `4,275` unrelated hits incl. `lefttosolve2#318907`). |
| `arXiv API` | `au:Terui AND (MacNeille OR Buchholz OR Omega OR "second order")` | `200` | `4` results: `1804.11066v2` (2018/2019), `1005.0524v1`, `cs/0603104v1`, `0710.1153v2` — no follow-up paper. |
| `search_web` | 7 queries (`"Terui" "1804.11066"`, Terui 2018–2026, `lefttosolve.com`, `"MacNeille completion and Buchholz"`, `"Buchholz" "Omega rule" "Boolean-valued"`, Terui LMCS/APAL/JSL 2019–2026, `("well-foundedness" OR "omega + Z" OR "Ehrenfeucht") "Buchholz" "Omega rule"`) | OK | No prior Boolean-valued counterexample or published LMCS/APAL/JSL follow-up found. |

## 5. Disclosed Residuals & Scope Notes
1. **Citation API gaps (`S2 429`, `CR 429`, `OA $0`, `DC` timeout):** Only `OCv2` (`0/0`) and `arXiv API` (`4`) returned live citation/author lists. Gate 3 should re-check `S2`/`OpenAlex` citers of `LIPIcs.CSL.2018.37` and `arXiv:1804.11066` once budget/rate limits reset.
2. **Scope distinction:** $(\omega, <) \equiv (\omega + \mathbb{Z}, <)$ itself is standard first-order model theory, not a prior resolution of Terui's question on the classical soundness of the parameter-free second-order `(\Omega_0 left)` rule; no publication applying it to Terui's rule was found.
