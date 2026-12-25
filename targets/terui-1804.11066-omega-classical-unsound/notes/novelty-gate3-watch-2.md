# Gate 3 Novelty Audit — `terui-1804.11066-omega-classical-unsound`

- **Reviewer:** `watch-2` (independent of `scout-2`, `check-1`, `watch-4`, and `audit-3`; `watch-4` excluded)
- **UTC timestamp:** `2026-12-25T13:47:17Z` (evidence gathered `2026-12-25T13:45:03Z`–`2026-12-25T13:48Z`)
- **Verdict:** **PASS**
- **Target:** Kazushige Terui, *"MacNeille Completion and Buchholz' Omega Rule for Parameter-Free Second Order Logics"*, *CSL 2018*, *LIPIcs* Vol. **119**, pp. 37:1–37:19 (`doi:10.4230/LIPIcs.CSL.2018.37`), and extended preprint `arXiv:1804.11066v2` [cs.LO] (Apr. 9, 2019; *LMCS* special issue draft unpublished).
- **Target Claim:** Over `L = {<}` (one binary predicate, no constants/functions) and the two-element Boolean algebra `B = {0, 1}`, the rule `(\Omega^\flat)` (*LIPIcs* 119 p. 37:7) / `(\Omega_0 left)` (`arXiv:1804.11066v2` p. 13) fails to be classically sound for `LI`-, `LK`-, and `LK_\omega`-based index sets (via well-foundedness `\varphi(X)` on `(\omega, <)` and `(\omega, <) \equiv (\omega + \mathbb{Z}, <)` via an explicit `3^r`-gap Ehrenfeucht–Fraïssé strategy); on `L = {*}`, the literal `LI`-indexed rule is already refuted in `B = {0, 1}` while the `LK`-indexed rule is sound on predicate-free languages.

## 1. Local Deduplication & MathDiscoveries Sitemap
- **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, `51,741` B, `534` URLs, **`0` hits** for target identifiers.
- **`tools/novelty_grep.py`:** `4` lines across `3/697` files (`0.13s`):
  - `watch/snapshots/watch-1/cslib_atom_2026-12-19_1956.xml:73` (`KnasterTarskiMacNeilleCantorNormalFormAndGoodstein #18699`) — unrelated.
  - `watch/snapshots/watch-1/cslib_atom_2026-12-23_1215.xml:583` (`MacNeille.lean`) — unrelated.
  - `watch/snapshots/watch-3/arxiv-recent.md:261,267` (`2612.29269v1`, termination of Buchholz hydras) — unrelated.

## 2. Citation Graph Audit (100% OpenAlex Closure)
Closes Gate 2's OpenAlex `$0` budget residual completely (`3/3` citing works returned and full-text PDFKit-scanned, `298` pp. total).

- **OpenAlex (`10.4230/LIPIcs.CSL.2018.37` and `10.48550/arXiv.1804.11066`):** `HTTP 200` on both; canonical work `W2963572521` (*"MacNeille Completion and Buchholz' Omega Rule for Parameter-Free Second Order Logics"*), `cited_by_count=3`, **`3/3` returned** on both queries:
  1. **2019 — `W2981115739` — Frederik Möllerström Lauridsen**, *"Cuts and completions : Algebraic aspects of structural proof theory"* (PhD thesis, University of Amsterdam; no DOI; OA PDF `https://pure.uva.nl/ws/files/39881066/Thesis.pdf`, `6,580,564` B, `253` pp.):
     - Swift `PDFKit` full-text scan:
       - Narrow regex (`1804.11066|CSL.2018.37|buchholz|Ω-?rule|omega[- ]rule|classically\s+sound|proposition\s*11|soundness.{0,25}classical|classical.{0,25}unsound|unsound.{0,25}omega|ehrenfeucht|omega\s+interpretation`): **`2` hits**, both in bibliography entry `[243]` on p. 235.
       - Exhaustive `[243]` citation scan (`\[243\]|,\s*243\b|\b243,|Terui.{0,25}(2018|\[243)`): **`7` hits total** — p. 19 (general non-classical logics example list), p. 21 (footnote 4, applications of algebraic proof theory), p. 116 (Heyting frames `[243, Sec. 6.1]`, Definition 4.2.1), p. 117 (Theorem 4.2.2 `[243, Lem. 13]` and further details), p. 235 (bibliography `[243]`).
     - **Assessment:** Clean (cites only Heyting frames / algebraic proof theory background; zero discussion of Prop. 11 / Prop. 4.4 / classical soundness).
  2. **2021 — `W2994866553` — John Harding, Frederik Möllerström Lauridsen**, *"Hyper-MacNeille Completions of Heyting Algebras"* (*Studia Logica*, `doi:10.1007/s11225-021-09941-6`; OA PDF `https://arxiv.org/pdf/1912.09166`, `379,945` B, `27` pp.):
     - Swift `PDFKit` full-text scan (`1804.11066|CSL.2018.37|buchholz|Ω-?rule|Ω-?rule|omega[- ]rule|classically\s+sound|proposition\s*4\.4|proposition\s*11|parameter-free|\[53\]`): **`9` hits total** — p. 1 (general reference to `[53]` for second-order logic), pp. 14–15 (their own `Proposition 4.4` on polarity relation `(s,a) N (t,b) iff f(s,a) <= g(t,b)`), p. 27 (bibliography `[53]`).
     - **Assessment:** Clean.
  3. **2026 — `W7170152442` — Jun Suzuki, Charles Grellois, Katsuhiko Sano**, *"Phase Semantic Cut-elimination for Intuitionistic Linear Logic with Least and Greatest Fixed Points"* (`doi:10.4204/eptcs.449.14`, `arXiv:2607.20187`; OA PDF `https://arxiv.org/pdf/2607.20187`, `300,255` B, `18` pp.):
     - Swift `PDFKit` full-text scan (`terui|1804.11066|CSL.2018.37|buchholz|Ω-?rule|omega[- ]rule|boolean-?valued|classically\s+sound|proposition\s*11|proposition\s*4\.4|well-?foundedness|ehrenfeucht`): **`11` hits total** — p. 16 (proposes applying phase semantics to `μIMALL_ω` with `ω`-rules, remarking *"Given that Terui [24] established cut-elimination for second-order intuitionistic logic with similar Ω-rules using algebraic semantics, this approach appears feasible."*), pp. 17–18 (bibliography `[8]`, `[15]`, `[24]`).
     - **Assessment:** Clean (zero discussion of Boolean-valued counterexamples or classical soundness of `(\Omega^\flat)`/`(\Omega_0 left)`).
- **OpenCitations (`OCv2`):** `HTTP 200` — `0` citations for `10.4230/LIPIcs.CSL.2018.37`, `0` citations for `10.48550/arXiv.1804.11066`.
- **Semantic Scholar (`S2`):** `HTTP 429` (`Retry-After=None`) — stopped cleanly without retrying.
- **Crossref (`CR`):** `HTTP 404` on both `10.4230/LIPIcs.CSL.2018.37` and `10.48550/arXiv.1804.11066` (expected for LIPIcs/arXiv DOIs).

## 3. Mandatory Registries, GitHub, arXiv API & Web Searches
| Source | Exact Query | Status | Result |
| --- | --- | --- | --- |
| `isitsolved.com` (`tools/isitsolved_watch.py query`) | `'1804.11066'`, `'CSL.2018.37'`, `'Terui'`, `'MacNeille Buchholz'` | `rc=0` | `0` / `0` / `0` / `0`. |
| `lefttosolve.com` | `1804.11066`, `terui`, `macneille buchholz` | OK | `0` / `0` / `2` (`mo-442447`, `mo-304470`, general Dedekind–MacNeille completion questions). |
| `hexagonmath.org` | `1804.11066`, `Terui`, `Buchholz omega rule` | OK | `0` / `0` / `0`. |
| `zenodo` | `"1804.11066"`, `"CSL.2018.37"`, `"MacNeille Completion and Buchholz"` | OK | `0` / `0` / `0`. |
| `figshare` | `"1804.11066"`, `"Terui" "MacNeille"` | `200` | `10` unrelated fuzzy-token hits (HIV research, `raw_material_import_KOR_1501_2405`, Lenborough Hoard coins, fossil pollen; `page_size=10`, earlier probe `n=5`) / `0`. |
| `datacite` | `"1804.11066"`, `"CSL.2018.37"`, `"MacNeille Completion and Buchholz"` | `200`/`-1`/`200` | `0` / timeout (`HTTP -1`) / `2` (`10.4230/lipics.csl.2018.37` and `10.48550/arxiv.1804.11066` selves). |
| `hal` | `"1804.11066"`, `"Terui" "Buchholz"` | OK | `0` / `0`. |
| `GitHub` repos & issues | `"1804.11066"`, `"Terui" "Buchholz"` | OK | `0` / `0` repos; `0` / `0` issues. |
| `arXiv API` | `terui` (author/MacNeille/Buchholz/Omega), `buchholz_omega` | OK | `terui`: `4` (`1804.11066v2`, `1005.0524v1`, `0710.1153v2`, `0603104v1`); `buchholz_omega`: `2` (`1804.11066v2`, `0904.4742v2`). No follow-up paper. |
| `search_web` | `"Terui" ("1804.11066" OR "CSL.2018.37") ("Boolean-valued" OR "classically sound" OR "counterexample" OR "well-foundedness")` | OK | Returned only Terui's own `arXiv:1804.11066` and CSL 2018 VoR. |
| `search_web` | `"MacNeille Completion and Buchholz" "Omega rule" (2024 OR 2025 OR 2026 OR LMCS OR APAL OR JSL)` | OK | Returned only Terui's own CSL 2018 / `arXiv:1804.11066` (no published LMCS/APAL/JSL journal extension or follow-up found). |

## 4. Disclosed Residuals
1. **Rate-limited / unavailable APIs:** `Semantic Scholar` returned `HTTP 429` (`Retry-After=None`, stopped cleanly); `Crossref` returned `HTTP 404` on both DOIs; `DataCite` timed out (`HTTP -1`) on `"CSL.2018.37"` (while returning `0` on `"1804.11066"` and `2` self-records on the title query).
2. **Closed vs. remaining:** OpenAlex `W2963572521` closed Gate 2's citation-graph gap (`3/3` citing works retrieved and full-text PDFKit-scanned, all clean). No non-OA citing work was found in OpenAlex.
3. **Figshare fuzzy match:** `FIG["1804.11066"]` matched unrelated records on numeric substrings (`1501`–`2000` etc.); top 10 inspected and cleared, no further pagination run.
4. **No bypass:** No CAPTCHA, Anubis PoW, paywall, or 403/429 was bypassed.
