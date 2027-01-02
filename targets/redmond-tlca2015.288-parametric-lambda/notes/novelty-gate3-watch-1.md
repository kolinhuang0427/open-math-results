# Gate 3 Novelty & Pre-Promotion Check — `redmond-tlca2015.288-parametric-lambda`

- **Verdict:** **`G3_PASS`**
- **Checked (UTC):** `2027-01-02T01:38:29Z`
- **OpenAlex credits:** `oa_cr=1` billed (`filter=cites:W2295950492&include_xpac=true&per-page=200`), `2` free single-DOI lookups (`W2295950492`, `W2229623334`), live **`x-ratelimit-remaining: 678`**.
- **Blindness & hygiene:** Independent check against primary VoR, citation graphs, OA PDFs, GitHub API, arXiv API (via `tools/arxiv_fetch.py`), web search, local dedup, and watch snapshots. Did not read `PROOF.md`, `AUDIT.md`, or Gate 2 notes. Did not edit `TARGET.md`, `PROOF.md`, `verify.py`, `AUDIT.md`, or `RESULTS.md`. No `git`/`gh` commands run.

## 1. Primary VoR & Target Artifact Verification

- **VoR PDF:** `https://drops.dagstuhl.de/storage/00lipics/lipics-vol038-tlca2015/LIPIcs.TLCA.2015.288/LIPIcs.TLCA.2015.288.pdf` (`HTTP 200`, `485,468` B, `14` pp., `39,890` chars). SHA-256 `27b63518253840647d1b88bcc7b05562ef9b9faf3dceee537e19e0ba3c303022` (exact match to `TARGET.md`).
- **License:** Compiled PDF p. `1` footer prints `© Brian F. Redmond; licensed under Creative Commons License CC-BY` (no version digit); DataCite (`HTTP 200`, updated `2024-01-15T06:46:03.000Z`, `citCount=0`) lists `Creative Commons Attribution 3.0 Unported license` (`cc by 3.0`, `https://creativecommons.org/licenses/by/3.0/legalcode`).
- **Errata & verbatim quote:** Dagstuhl landing page `HTTP 200` has `0` matches for `errat`/`corrig`/`retract`/`withdraw`/`addend`; OpenAlex `is_retracted: False`. Visual inspection of PDF p. `12` (printed p. `299`, Section 5 *Conclusion*) confirms the exact conjecture verbatim, including italicized *exactly*: *"However, if we change the final clause in the definition of $\Phi$ to specify that $x$ occurs *exactly* once in $P$, we conjecture that this smaller set of input values also characterizes polynomial time. In this case, the encoding of polynomial bounded TMs might follow that in [11]."*
- **`verify.py` SHA-256:** `6a17598e6e9556261bb5a7cc95ccb813299fb6e51b4af350fb00163018b03598` (`sha8=6a17598e`, unchanged).

## 2. Citation Graphs, OA PDFs, GitHub, arXiv, Web & Local Dedup

- **OpenAlex (`W2295950492`, `1` billed cr, `oa_rem=678`):** `cited_by_count=1`, `filter=cites:W2295950492&include_xpac=true&per-page=200` returned `1/1` (`0` delta): `W4220779078` (U. Dal Lago, *Math. Struct. Comput. Sci.* **32**:760–776, 2022, `10.1017/S0960129521000505`, `hybrid` `CCBY`). Downloaded and extracted all `17` PDF pp. (`361,303` B, `63,629` chars): single passing sentence grouping Redmond `(2007, 2015, 2016)` on categorical/rewriting ramifications of soft linear logic; `0` hits for `exactly once`.
- **DataCite (`10.4230/LIPIcs.TLCA.2015.288`):** `HTTP 200`, `citCount=0`, `cc by 3.0`.
- **Crossref:** `HTTP 404` (LIPIcs metadata is registered via DataCite).
- **OpenCitations `OCv2`:** `HTTP 404` (not indexed / `0` records).
- **Semantic Scholar (`S2`):** `HTTP 200`, `1/1` citation (same Dal Lago 2022 *MSCS* survey).
- **Redmond 2016 *Information and Computation* (`10.1016/j.ic.2015.12.013`, `W2229623334`):** Cited inside *TLCA 2015* itself as `[12]` (pre-2015 bounded combinatory logic manuscript on `BCK`/`W`). Free OA lookup shows `any_repository_has_fulltext: False` (no green-OA/arXiv preprint), `oa_status=bronze`; `S2` returns `4/4` citers: Dal Lago (2022, scanned above), `arXiv:2106.11729` (*A Bibliography of Combinators*, abstract verified via `tools/arxiv_fetch.py`), a 2016 intersection-type subtyping paper, and *TLCA 2015* itself.
- **GitHub API (`"parametric lambda"`):** `HTTP 200`, `total_count=1`: `jaiyalas/ParametricLambda` (last updated `2017-02-11`, Haskell). Inspected repository tree and `README.md` via GitHub API: unfinished prototype for classic Ronchi Della Rocca–Paolini input sets (`Lambda`, `gamma`, `Gamma`, `Lambda_I`, `Xi`, `Var U Lambda-NF0`); `0` relation to Redmond, exact-once linearity, or polynomial-time complexity.
- **HAL:** `HTTP 200`, `numFound=0`.
- **Zenodo:** `HTTP 200`, `1` unrelated astrophysics hit (`10.5281/zenodo.21340794`).
- **arXiv (`tools/arxiv_fetch.py`, `4` queries + `1` abs lookup, all `RC=0`):** `0` (`"parametric lambda"`), `0` (`au:Redmond` + `lambda`), `0` (`"input values"` + `"polynomial time"` + `"lambda calculus"`), `2` (`"Ronchi Della Rocca"` + `"polynomial time"`: `1410.6298v1`, `1006.0030v1`, both pre-2015 typed systems) — `0` collisions.
- **Web (`8` queries, incl. `2015–2027`, Mairson–Terui 2003, and Univ. of Calgary thesis check):** `0` collisions; no single-author Univ. of Calgary thesis by Redmond found indexed under `prism.ucalgary.ca` for lambda/combinatory logic.
- **Local & watch dedup:** Checked `targets/`, `RESULTS.md`, `INDEX.md`, `../open-conjectures/conjectures/`, `watch/snapshots/` (JSON-safe scan), `watch/logs/`, `CONTESTED.md`, and `eulersolve.html` (Project Euler Solutions). `0` collisions (unrelated Terui targets exist: `atassi-baillot-terui`, `basaldella-terui`, `terui-1804.11066`).

## 3. Disclosed Residuals

- `sciencedirect.com/science/article/pii/S0890540115001443/pdf` (Redmond 2016 *I&C* **248**:215–226, `bronze` OA) returned `HTTP 403` HTML bot gate (not bypassed; confirmed via *TLCA 2015* `[12]` citation and abstract summary to be bounded combinatory logic, `BCK`/`W`).
- Crossref `HTTP 404` (DataCite-registered LIPIcs DOI) and OpenCitations `OCv2` `HTTP 404`.
- DBLP skipped (Anubis JS PoW).
- `1` uninspected 2016 subtyping citer of *I&C* 2016 (*Extracting a formally verified Subtyping Algorithm for Intersection Types from Ideals and Filters*, unrelated title).
- Pre-2015 Redmond doctoral thesis / *LFCS 2007* (categorical models of SLL) not read in full; non-citing literature.
