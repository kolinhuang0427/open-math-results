# Gate 3 Novelty & Pre-Promotion Check — `barcelo-libkin-lmcs2016-oi-colored-grids`

- **Verdict:** **`G3_PASS`** *(with adjacent-work note on Derek R. Aoki, `arXiv:2611.01501v1`, Nov 2026 — see Section 2)*
- **Checked (UTC):** `2027-01-02T02:16:11Z`
- **OpenAlex credits:** `oa_cr=1` billed (`filter=cites:W2301245128&include_xpac=true&per-page=200`), `2` free single-DOI lookups (`W2301245128` ×2), live **`x-ratelimit-remaining: 665`**.
- **Blindness & hygiene:** Independent check against primary VoR, citation graphs, OA PDFs (extracted via macOS Swift `PDFKit`), arXiv `.src`/API (via `tools/arxiv_fetch.py`), web search, local dedup, and watch snapshots. Did not read `PROOF.md`, `AUDIT.md`, or Gate 2 notes. Did not edit `TARGET.md`, `PROOF.md`, `verify.py`, `AUDIT.md`, or `RESULTS.md`. No `git`/`gh` commands run.

## 1. Primary VoR & Target Artifact Verification

- **VoR PDF:** `https://lmcs.episciences.org/1632/pdf` (`HTTP 200`, `247,016` B, `17` pp., `55,394` chars). SHA-256 `87868c0f4407111544b16284564749bff364095bb1989cdd76de976485ace98d` (exact match to `TARGET.md`).
- **Authors & venue:** Pablo Barceló (University of Chile) and Leonid Libkin (University of Edinburgh), *Logical Methods in Computer Science* **12**(1:9):1–17, submitted `2015-08-08`, published `2016-03-31` (`arXiv:1603.04309v3` latest, no later version).
- **License:** Visually verified PDF p. `17` footer: `Creative Commons Attribution-NoDerivs License` (`http://creativecommons.org/licenses/by-nd/2.0/`, `CC BY-ND 2.0`).
- **Errata & verbatim quote:** *LMCS* landing HTML `HTTP 200` has `0` matches for `errat`/`corrig`/`retract`/`withdraw`; OpenAlex `is_retracted: False`. Visually verified PDF p. `15` (*Final remarks*): *"There are several other relevant operations (e.g., transductions or interpretations) that preserve the types of structures [16]. It is an interesting open problem to establish if such operations continue to preserve <-invariant types as well."* *(Note: VoR prints `[16]`, not `[Makowsky-apal]`.)*
- **`verify.py` SHA-256:** `51a9df2e01b46eb015e7a8e1e096331401c08846b79d1fb9aac45821a29ad5b1` (`sha8=51a9df2e`, unchanged).

## 2. Citation Graphs, OA PDFs, arXiv `.src`, Web & Local Dedup

- **OpenAlex (`W2301245128`, merges *LMCS* + `arXiv:1603.04309`, `1` billed cr, `oa_rem=665`):** `6/6` returned (`0` delta).
- **Semantic Scholar (`S2`):** `HTTP 200`, `3/3` citations (all subsets of `OA`).
- **Crossref:** `HTTP 200`, `is-referenced-by-count=2`. **DataCite & OpenCitations `OCv2`:** `HTTP 404`.
- **Full-text OA PDF scans (`3` PDFs, `342` pp., `806,568` chars, `0` collisions):**
  1. **Julien Grange (2020) PhD thesis** (*On the expressive power of invariant logics over sparse classes of structures*, `hal.science/tel-02947853/document`, `149` pp., `315,577` chars): cites `[3]` only for `n`-flip chaining; `0` preservation theorems for `<-inv` types under interpretations/transductions.
  2. **HU Berlin (2018) PhD thesis** (*On Invariant Formulae of First-Order Logic with Numerical Predicates*, `edoc.hu-berlin.de`, `165` pp., `401,519` chars): cites `[BL16]` only in contrast paragraph; `0` preservation hits.
  3. **LMCS `21(1:30)` (2025)** (*About the Expressive Power and Complexity of Order-Invariance with Two Variables*, `lmcs.episciences.org/15442/pdf`, `28` pp., `89,472` chars): cites `[BL16]` in bibliography only.
- **Full `.tex` source scans via `tools/arxiv_fetch.py` (`3` papers, `379,805` chars):**
  1. **Adjacent-work note — Derek R. Aoki, `arXiv:2611.01501v1` (`2026-11-01`, *Order-Invariant CFO Contains Local-Order-Invariant FO*, `79,852` chars):** Appendix A (Proof of Proposition `prop:interpretationformulationofequality`) gives a 5-line proof that order-invariant `FO` is closed under parameter-free (deterministic) $d$-dimensional FO-interpretations with quotients via the lexicographic order on $A^d / \varepsilon$. It does **not** cite Barceló–Libkin, does **not** define `<`-invariant types, and does **not** address element parameters, $c$-copying MSO/bounded-modulus CMSO-transductions, or the monadic-parameterized FO-transduction refutation (`Un(C)`). Thus it is non-preempting for Q2 as a whole, though worth citing alongside the deterministic FO-interpretation subcase.
  2. **`arXiv:2512.02039` (`82,648` chars):** local-order-invariant logic on bounded degree; cites `[BarceloL16]` once as background, `0` preservation hits.
  3. **`arXiv:2604.27693` (Ghasemi–Grange, Apr 2026, `217,305` chars):** order-invariant cluster FO on bounded degree; `0` hits for Barceló, invariant types, or transductions.
- **arXiv queries (`tools/arxiv_fetch.py`, `3` queries + `5` abs, all `RC=0`):** `1` (`"order-invariant types"`: self `1603.04309v3`), `23` (`"order-invariant"` + `transduction`/`interpretation`; top `20` inspected, incl. `2412.04970v8` CMSO-transductions, `2207.04986v1` FO2, `1611.07716v3` arb-inv FO+MOD), `1` (`"order-invariant"` + `"Feferman-Vaught"`: self).
- **HAL:** `HTTP 200`, `numFound=0`. **Zenodo:** `HTTP 429` (not retried).
- **Web (`5` queries, `2015–2027`):** `0` prior resolutions of Q2 surfaced.
- **Local & watch dedup:** Checked `targets/`, `RESULTS.md`, `INDEX.md`, `../open-conjectures/conjectures/`, `watch/snapshots/` (JSON-safe scan), `watch/logs/`, `CONTESTED.md`, and `eulersolve.html` (Project Euler Solutions). `0` collisions (`barcelo-1507.07911-*`, `harwath-schweikardt-lmcs2016-*`, `segoufin-2012-*` are distinct).

## 3. Disclosed Residuals

- `zenodo.org` API returned `HTTP 429` (not retried); DataCite & OpenCitations `OCv2` returned `HTTP 404`.
- `hal.inria.fr/tel-02947853/file/these_jgrange.pdf` returned `404` HTML (thesis retrieved cleanly via `hal.science/tel-02947853/document` instead).
- OpenAlex citer `10.1007/978-3-032-33486-2_9` (*Shadowy Institutions*, 2026) is closed/unrelated by title.
- `arXiv` query `"order-invariant"` + (`transduction`/`interpretation`) returned `23` total (`3` beyond top `20` uninspected).
- DBLP skipped (Anubis JS PoW).
