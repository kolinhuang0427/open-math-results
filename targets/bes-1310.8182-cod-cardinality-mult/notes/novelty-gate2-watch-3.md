# Gate 2 Novelty Check — `bes-1310.8182-cod-cardinality-mult` (`watch-3`)

- **Checked at:** `2026-12-23T23:14Z`
- **Reviewer:** `watch-3` (independent Gate 2; `watch-3` will NOT Gate 3 this target)
- **Target:** `bes-1310.8182-cod-cardinality-mult` (`scout-1`, `harvest26` #2/3, `status: candidate`)
- **Claim checked:** `YES` — $(\mathbb{N}, +, \operatorname{cod}(R))$ FO-defines $\times$ (hence is undecidable) for every $n$-ary cardinality relation $R \subseteq \mathcal{F}^n$ not definable in $(\mathbb{N}, <)$.
- **Verdict:** **`PASS`** (zero prior answers found across *LMCS* VoR, `CR`/`OCv2`/`S2` 5/5 distinct citers, all mandatory registries, arXiv `au:Bes`/`au:Starchak`, GH, and web).

## Published VoR Verification

- Downloaded & read `https://lmcs.episciences.org/747/pdf` (`HTTP 200`, `240,511 B`, 17 pp., `LMCS` Vol. **9**(4:18)2013, pp. 1–17; submitted Apr. 20, 2013, published Dec. 5, 2013; `doi:10.2168/LMCS-9(4:18)2013`).
- **pp. 1–2, 14–17 read.** Section 5 (`Open problems`), p. 16 matches `TARGET.md` verbatim (`Remark 3.7` / `Theorem 3.6` = arXiv labels `rem:FO` / `thm:indeci`).

## Citation & Follow-Up Checks

- **Crossref (`CR`):** `10.2168/LMCS-9(4:18)2013` → `2013-12-05`, `cites=3`.
- **OpenCitations (`OCv2`):** `200`, `n=4`.
- **Semantic Scholar (`S2`):** `200`, `citationCount=4` (1 additional citer beyond `OCv2`: `2002.04282`).
- **All 5 distinct citers across `OCv2` + `S2` checked:**
  1. `arXiv:2102.06160` / `10.3233/FI-222140` (Bès & Choffrut, *Fund. Inf.* 2022) — abstract read: definability in real addition $(\mathbb{R}, +, <, \mathbb{Z})$; distinct.
  2. `arXiv:2002.04282` / `10.23638/LMCS-17(2:18)2021` (Bès & Choffrut, *LMCS* 2021, `S2`-only extra) — abstract read: real addition with/without $\mathbb{Z}$; distinct.
  3. `10.1007/978-3-031-30829-1_9` (Starchak, *FoSSaCS* 2023, *On the Existential Arithmetics with Addition and Bitwise Minimum*) — metadata/web checked (paywalled Springer chapter; G3 residual); distinct topic.
  4. `10.1016/j.tcs.2015.12.026` / `arXiv:1305.7120` (Courcelle & Durand, *TCS* 2016) — abstract read: fly-automata beyond MSO; distinct.
  5. `10.1145/3519935.3519958` / `arXiv:2110.11858` (Hieronymi & Schulz, *STOC* 2022, *A strong version of Cobham's theorem*) — abstract read: undecidability of $(\mathbb{N}, +, X, Y)$ for $k$- and $\ell$-recognizable non-Presburger sets; distinct.
- **OpenAlex (`OA`):** held off until `~2026-12-24T04:40Z`.

## Mandatory Registries & Exact Queries

- **`isitsolved.com`:**
  - `query "1310.8182"` → `0` hits.
  - `query "cardinality"` → `open` `IIS-O-5281` (*Monadic second-order logic with cardinality predicates*, references Bès, status open / no `proved` claim).
- **`lefttosolve.com`:** `200`, `277,475 B`, hits `[]`.
- **`hexagonmath.org`:** `200`, `256,232 B`, hits `[]`.
- **`mathdiscoveries.org/sitemap.xml`:** `200`, `48,351 B`, hits `[]`.
- **Figshare (`POST /v2/articles/search`):** `"1310.8182"`, `"cardinality relations" Presburger` → both `200`, `5` unrelated noise hits each.
- **Zenodo (`GET /api/records`):** `"1310.8182"` → `0`; `"cardinality relations"` → `2` unrelated crank/essay hits (`22208697`, `22056335`).
- **DataCite (`GET /dois`):** `"1310.8182"`, `"cardinality relations" Presburger`, `Bes "cardinality" multiplication` → all **`200`, `total=0`** (cleared `scout-1`'s `Errno 61` blip!).
- **HAL (`api.archives-ouvertes.fr`):** `"cardinality" "multiplication" Presburger` → `0`; `Bes "cardinality"` → `1` (`hal-01223263`, self).
- **GitHub Issues (`api.github.com/search/issues`):** `"1310.8182"` → `0` (`"cardinality relations"` → `1345` generic software/DB hits, uninspected past count).
- **arXiv API:** `au:Bes AND all:Presburger` → `1` (`1310.8182v2` self); `au:Bes AND all:cardinality` → `1` (self); `all:"1310.8182"` → `0`; `au:Starchak AND all:Presburger` → `2` (`2506.23730v1`, `2407.07083v1`, parametric/linear-exponential Presburger).
- **Web searches (4 targeted queries):** Starchak 2023, Hieronymi–Schulz 2022, Bès `cod(R)` / cardinality / multiplication, `10.2168/LMCS-9(4:18)2013` — zero prior resolutions found.

## Disclosed Residuals for Gate 3

1. **OpenAlex (`OA`):** held off until `~2026-12-24T04:40Z` (note `S2` returned `4/4` and `OCv2` `4/4`, yielding `5` distinct citers).
2. **Unread full texts:** `Starchak (2023)` (`10.1007/978-3-031-30829-1_9`, paywalled Springer chapter — priority check among the 5 citers), plus full texts of `Hieronymi–Schulz (2022)` (`2110.11858`), `Courcelle–Durand (2016)` (`1305.7120`), `Bès–Choffrut (2021/2022)` (`2002.04282`, `2102.06160`).
3. **Minor numbering note:** `TARGET.md` cites LaTeX labels (`rem:FO`, `thm:indeci`, `\section{Open problems}`); VoR p. 16 numbers them `Remark 3.7`, `Theorem 3.6`, and `5. Open problems`.
