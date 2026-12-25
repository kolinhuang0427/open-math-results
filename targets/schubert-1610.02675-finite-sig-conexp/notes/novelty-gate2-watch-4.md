# Gate 2 Novelty Review — `schubert-1610.02675-finite-sig-conexp`

- **Reviewer:** `watch-4` (independent of `scout-2` and `check-1`; **`watch-4` is excluded from Gate 3 on this target**)
- **UTC timestamp:** `2026-12-24T16:57:00Z` (evidence gathered `2026-12-24T16:55Z–16:57Z`)
- **Verdict:** **PASS** (`S2 DOI = 17/17`, `OCv2 = 3/3`, `9` arXiv e-prints scanned clean, `2` `facebookresearch/atlas-lean` PRs confirmed to formalize $\Delta_2$ undecidability only; residuals disclosed below)
- **Target claim:** Negative resolution (modulo $\mathrm{PSPACE} \ne \mathrm{co}\text{-}\mathrm{NEXPTIME}$) of §7 p. 24 after Corollary 6.11: even over the single binary predicate signature $\Sigma = \{Q\}$ (with free variables allowed), $\Sigma_1$ provability in intuitionistic $(\forall, \to)$ logic is $\mathrm{co}\text{-}\mathrm{NEXPTIME}$-complete (plus closed-sentence collapse to $\mathrm{PSPACE}$).

## 1. VoR & License Verification
- **Source fetched:** `https://arxiv.org/pdf/1610.02675` (`HTTP 200`, `363,628` B, 25 pp., *Logical Methods in Computer Science*, Vol. 12(4:11)2016, pp. 1–25, Submitted Nov. 22, 2015, Published Dec. 28, 2016, `doi:10.2168/LMCS-12(4:11)2016`).
- **License (p. 25 verbatim):** `This work is licensed under the Creative Commons Attribution-NoDerivs License.` (`CC-BY-ND 2.0`, diamond OA).
- **Exact open question (p. 24, §7 Conclusion and future work verbatim):** *"On the other hand, we believe that the number of predicates matters: perhaps Corollary 6.11 can be improved down to Pspace?"*
- **Note:** Footnote on p. 1 confirms this is the revised and expanded version of `[24]` (*FOSSACS 2015*, LNCS 9034:451–465).

## 2. Local Deduplication
- `targets/` check: `book-1974-nexp-vs-conexp`, `dongol-1511.08447-qc-conexp`, `gawlitza-1209.0643-succinct-conexp`, `schubert-1610.02675-finite-sig-conexp`, `schubert-csl2015.128-single-assign-im` — no duplicate of this paper.
- `tools/novelty_grep.py` (`"1610.02675" "LMCS-12(4:11)2016" "Schubert" "Urzyczyn" "co-NEXPTIME" "finite signature"`): `24` lines across `19/608` files (`0.31s`), all unrelated (Schubert polynomials, TASEP, McNalty's conjecture, Urzyczyn's safe-HORS language, `F_\omega`).

## 3. Citation Graph Checks (`S2 DOI = 17/17` + `OCv2 = 3/3`)
- **OpenAlex:** **Skipped** (`$0` daily budget until `2026-12-25T04:40Z`).
- **Crossref (`10.2168/LMCS-12(4:11)2016`):** `HTTP 429` — stopped cleanly.
- **OpenCitations (`OCv2`) hop-1 (`HTTP 200`):**
  - `10.2168/LMCS-12(4:11)2016` (URL-encoded): `3` citations — `10.1007/978-3-030-51054-1_3` (2020, = S2 #7), `10.1007/s00153-023-00899-x` (2023, = S2 #4 `2302.11808`), `10.1080/11663081.2024.2312774` (2024, = S2 #3). *(All 3 are subsets of S2 below.)*
  - `10.48550/arXiv.1610.02675`: `0` citations (`[]`).
- **Semantic Scholar (`S2`, `DOI:10.2168/LMCS-12(4:11)2016`, `HTTP 200`, `CorpusId: 4439929`):** **`17/17` citing papers fetched** (`S2 ARXIV` then returned `429` — stopped cleanly):
  1. **(2025)** Fujiwara–Kurahashi (`arXiv:2506.22348`) — `.tex`/`.bbl` scanned clean (`Mints hierarchy:1`, 0 hits for `finite signature`/`co-NEXPTIME`/`PSPACE`/`6.11`).
  2. **(2024)** Kihara (`arXiv:2410.15795`, *JML*) — `.tex`/`.bbl` scanned clean.
  3. **(2024)** Fujita–Schubert–Urzyczyn–Zdanowski (*JANCL*, `10.1080/11663081.2024.2312774`) — existential 2nd-order propositional intuitionistic logic undecidability (distinct topic; paywalled/unread).
  4. **(2023)** Fujiwara–Kurahashi (`arXiv:2302.11808`, *AML*) — `.tex`/`.bbl` scanned clean.
  5. **(2021)** Anderson (`10.1080/02691728.2020.1855485`) — unrelated epistemology ("Safe Spaces").
  6. **(2021)** Pistone–Tranchini (`arXiv:2105.00748`, *FSCD 2021*) — `.tex`/`.bbl` scanned clean.
  7. **(2020)** Czajka (*IJCAR 2020*, `10.1007/978-3-030-51054-1_3`) — Coq type inhabitation proof search (distinct topic; unread).
  8. **(2019)** Dudenhefner–Rehof (*Fund. Inf.*, `10.3233/FI-2019-1856`) — rank-3 intersection type inhabitation (distinct topic; unread).
  9. **(2018)** Schubert–Urzyczyn (`arXiv:1804.10004`, *TPLP*) — `.tex`/`.bbl` scanned clean (translates FOASP to unary $\Sigma_1$; snippets verified).
  10. **(2016)** Schubert–Urzyczyn–Walukiewicz-Chrząszcz (*TOCL*, `10.1145/2981544`) — positive quantification `co-2-NEXPTIME` (distinct topic; paywalled/unread).
  11. **(2016)** Zielenkiewicz–Schubert (`arXiv:1608.05698`, *LOPSTR 2016*) — `.tex`/`.bbl` scanned clean.
  12. **(2016)** Czajka–Kaliszyk (`arXiv:1606.05946`, `EPTCS.210.4`) — `.tex`/`.bbl` scanned clean (Coq hammer translation; snippets verified).
  13. **(2016)** Brock-Nannestad–Ilik (`arXiv:1601.04876`, *MLQ*) — `.tex`/`.bbl` scanned clean.
  14. **(2014)** Assaf (`LIPIcs.TYPES.2014.27`) — Calculus of Constructions subtyping (unrelated).
  15. **(2016)** Kaliszyk (`EPTCS 210` proceedings frontmatter).
  16. **(2016)** Benke–Schubert–Walukiewicz-Chrząszcz (`LIPIcs.FSCD.2016.12`) — program synthesis (distinct topic; unread).
  17. **(2014)** Schubert–Urzyczyn–Walukiewicz-Chrząszcz (`LIPIcs.TYPES.2014.251`) — restricted positive quantification (distinct topic; unread).
- **Additional author e-print scanned:** `arXiv:2405.05670` (Schubert–Urzyczyn, *"Between proof construction and SAT-solving"*, 2024) — `.tex`/`.bbl` scanned clean (propositional IIPC, snippets verified).

## 4. Mandatory Registries & Web Searches
| Source | Exact Query | Status | Result |
| --- | --- | --- | --- |
| `isitsolved.com` (`tools/isitsolved_watch.py query`) | `'1610.02675'`, `'Schubert'`, `'Urzyczyn'` | OK | `0` / `0` / `0` (`Schubert` returned `10` unrelated polynomial/matroid hits). |
| `lefttosolve.com` (`search_web`) | `site:lefttosolve.com "1610.02675" OR "LMCS-12(4:11)2016" OR "Schubert" "Urzyczyn"` | OK | `0` hits on `lefttosolve.com`. |
| `hexagonmath.org` (`/api/v1/works?q=...&limit=10`) | `1610.02675`, `Mints+hierarchy` | `200` | `total: 0` on both. |
| `figshare` (POST v2 JSON) | `"1610.02675"`, `"LMCS-12(4:11)2016"`, `"Mints hierarchy intuitionistic"` | `200` | Unrelated liquid-crystal/LC-MS hits / `[]`. |
| `zenodo` | `'"1610.02675" OR "LMCS-12(4:11)2016" OR "Mints hierarchy"'` | `200` | `total: 0`. |
| `datacite` | `'1610.02675 OR "Mints hierarchy"'` | `200` | Returns `10.48550/arxiv.1610.02675` itself only. |
| `hal` (`api.archives-ouvertes.fr`) | `'"1610.02675" OR "LMCS-12(4:11)2016" OR "Mints hierarchy"'` | `200` | `numFound=0`. |
| `GitHub` repos + issues | Exact `'"1610.02675"'`, `'"LMCS-12(4:11)2016"'`, `'"Mints hierarchy"'` | `200` | `0` relevant repos (broad `Urzyczyn` hit unrelated); **2 `facebookresearch/atlas-lean` PRs** (`#51701` open, `#11250` closed) verified by body inspection — both formalize the paper's existing $\Delta_2$ undecidability theorem, NOT §7 `co-NEXPTIME` vs `PSPACE`. |
| `arXiv API` | `(au:Urzyczyn OR au:Zdanowski) AND (Mints OR "Sigma_1" OR "co-NEXPTIME" OR "intuitionistic")` | `200` | `4` results: `1610.02675v3`, `1804.10004v2`, `1612.07167v1`, `2405.05670v2` — no follow-up resolving §7. |
| `search_web` | `6` queries covering `1610.02675`, `LMCS-12(4:11)2016`, Schubert–Urzyczyn 2016–2026, `lefttosolve.com`, `"Mints hierarchy" "Corollary 6.11"/"finite signature"`, `"How hard is positive quantification"`, `FOSSACS 2015` citers | OK | No prior resolution of §7 finite-signature `PSPACE` vs `co-NEXPTIME` found. |

## 5. Disclosed Residuals
1. **API gaps:** `OpenAlex` skipped (`$0` until `2026-12-25T04:40Z`), `Crossref` `429`, `S2 ARXIV` `429` (after full `17/17` on `S2 DOI`).
2. **Unread citing items (distinct titles):** `JANCL 2024` (`10.1080/11663081.2024.2312774`), `IJCAR 2020` (`10.1007/978-3-030-51054-1_3`), `FI 2019` (`10.3233/FI-2019-1856`), `TOCL 2016` (`10.1145/2981544`), `LIPIcs.FSCD.2016.12`, `LIPIcs.TYPES.2014.251`.
3. **Hop-2 check:** Not expanded beyond `OCv2` hop-1 (`3` records, all already covered by `S2 DOI 17/17`).
4. **Scope note:** Matches `TARGET.md` cleanly — free variables are explicitly permitted in the paper's $\Sigma_1$ fragment, whereas the closed-sentence case collapses to `PSPACE` and fixed finite *monadic* $\Sigma_1$ remains open.
