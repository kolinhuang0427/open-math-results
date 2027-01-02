# Gate 2 Independent Novelty & Literature Check — `redmond-tlca2015.288-parametric-lambda` (pre-draft)

- **Checker:** `watch-2` (independent of probe author `scout-3`; did NOT create `targets/`)
- **Timestamp (UTC):** `2027-01-02T00:52:36Z`
- **Target (pre-draft):** Brian F. Redmond, *Polynomial Time in the Parametric Lambda Calculus*, *13th International Conference on Typed Lambda Calculi and Applications (TLCA 2015)*, *LIPIcs* Vol. **38**, pp. 288–301 (`doi:10.4230/LIPIcs.TLCA.2015.288`, OpenAlex `W2295950492`; affiliation: Grande Prairie Regional College, Alberta, Canada), **Section 5 (*Conclusion*), p. 299** (PDF p. 12).
- **Verdict:** **`G2_PASS`**
- **OpenAlex credits used / remaining:** `1` billed query (`filter=cites:W2295950492&include_xpac=true&per-page=200`); exact live `X-RateLimit-Remaining` (`OA_rem`) = **`690`** (single-DOI lookup was `cu=0`, `691` -> `690`).

## Local Dedup, Trackers & Primary-Source Checks

- **Dedup:** `RESULTS.md` (`0` hits), `targets/` (`0` hits), `../open-conjectures/` (`0` hits), `watch/snapshots/` (`0` hits), `isitsolved_watch.py` (`Redmond`, `TLCA.2015.288`: both `{}`), `https://eulersolve.org/` (`HTTP 200`, `41,050` B, `0` hits), Zenodo exact `"TLCA.2015.288"` (`0`), HAL (`0`), GitHub `"TLCA.2015.288"` (`0`).
- **VoR integrity & license:**
  - Dagstuhl landing page `https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.TLCA.2015.288`: `HTTP 200`, `103,931` B, `0` hits for `errat`/`corrigend`/`retract`/`withdrawn`.
  - DataCite: `HTTP 200`, `CC BY 3.0 Unported`, `published: 2015`, `updated: 2024-01-15T06:46:03.000Z` (CrossRef `404` as expected for DataCite DOI).
  - Local VoR PDF `scratch/b35/vor/tlca-2015-288-redmond-parametric-lambda.pdf` (`14` pp., SHA-256 `27b63518253840647d1b88bcc7b05562ef9b9faf3dceee537e19e0ba3c303022`). Read pp. 1, 3–6, and 11–14 directly: p. 1 prints `© Brian F. Redmond; licensed under Creative Commons License CC-BY` and exact pagination `pp. 288–301`.
- **Verbatim §5 p. 299 conjecture (verified from VoR PDF p. 12):**
  > "However, if we change the final clause in the definition of $\Phi$ to specify that $x$ occurs exactly once in $P$, we conjecture that this smaller set of input values also characterizes polynomial time. In this case, the encoding of polynomial bounded TMs might follow that in [11]."
- **Definition-faithfulness check (`W_lin` / Mairson–Terui):** On p. 292 (PDF p. 5), `True`, `False`, `zero`, and `one` use vacuous abstraction (weakening) and are therefore *not* in $\Phi_{\mathrm{lin}}$, and p. 293's `Iter` uses `K = λxy.x`. Because Redmond himself notes *"the encoding of polynomial bounded TMs might follow that in [11]"* (Mairson & Terui, *ICTCS 2003*, LNCS 2841, pp. 23–36), replacing the p. 292/293 affine encodings with Mairson–Terui-style pure-linear encodings `W_lin` inside $\Phi_{\mathrm{lin}}$ is faithful to the conjecture — provided the eventual `TARGET.md` / `PROOF.md` disclose transparently that `W_lin` replaces the p. 292 encodings (and `K` in `Iter`).

## Citation Graph, arXiv & Literature Search

- **OpenAlex (`W2295950492`):** `cited_by_count=1`, `is_retracted=False` (`cu=0`, `OA_rem=691`). Plain `filter=cites:W2295950492&include_xpac=true&per-page=200` returned **`meta.count=1, retrieved=1`** (`cu=1`, **`OA_rem=690`**).
- **OpenCitations v2:** `0`. **Semantic Scholar:** `1/1` (identical to `OA[0]`).
- **`OA[0]` / `S2[0]` inspected:** Ugo Dal Lago, *Implicit computation complexity in higher-order programming languages: A Survey in Memory of Martin Hofmann*, *MSCS* **32**, pp. 760–776, 2022 (`doi:10.1017/s0960129521000505`). Downloaded open Cambridge Core PDF (`361,303` B, zlib `186,703` chars): **clear** — mentions Redmond (2007, 2015, 2016) once in passing (*"remarkable in its way of exploring the possible ramifications of the ideas behind soft linear logic from a categorical and rewriting perspective"*), zero hits on `pseudo-affine` / `exactly once`.
- **arXiv API (`tools/arxiv_fetch.py`):** `all:"TLCA.2015.288"` (`0`), `au:Redmond AND all:lambda` (`0`), `all:"parametric" AND all:"lambda" AND all:"PTIME"` (`0`) — no arXiv preprint exists, so no separate `W_id`.
- **Web searches (5 queries):** `"TLCA.2015.288"`, `"Mairson" "Terui" "linear lambda" "PTIME"`, `"Brian F. Redmond" thesis`, `"Brian F. Redmond" "Bounded combinatory logic" OR "parametric lambda" 2015..2026`, `"Dal Lago" "Redmond" "parametric lambda"`, `"Bounded combinatory logic and lower complexity" "Redmond"`, and `"Redmond" "Multiplexor categories" "University of Calgary"` — zero published proofs of the $\Phi_{\mathrm{lin}}$ conjecture found. Note Mairson (2004, *JFP* 14(6):623–633) and Mairson–Terui (*ICTCS 2003*) treat *typed* linear lambda calculus / cut-elimination, not the untyped parametric $\lambda_{\Phi_{\mathrm{lin}}}$-calculus.

## Inaccessible / Unscanned Residuals (Disclosed)

- **Brian F. Redmond, *Bounded combinatory logic and lower complexity***, *Information and Computation* **248**:215–226, 2016 (cited as `[12]` "To appear" in `TLCA 2015`): Elsevier paywall (parallel BCL work, not read line-by-line; Dal Lago 2022 cites 2015 and 2016 separately).
- **Brian F. Redmond PhD thesis** (University of Calgary, advisor Robin Cockett, predates 2015): not read.
- **`dblp.org`:** Anubis JS PoW skipped. **GitHub `"parametric lambda"`** (`1` hit): not inspected. **Non-citing literature:** possible unpublished notes or papers proving the $\Phi_{\mathrm{lin}}$ characterization without citing `TLCA.2015.288`.
