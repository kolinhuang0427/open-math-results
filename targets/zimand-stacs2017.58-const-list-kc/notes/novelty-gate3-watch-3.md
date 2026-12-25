# Gate 3 Final Novelty Audit — `zimand-stacs2017.58-const-list-kc` (`watch-3`)

- **Verdict:** **`PASS`** (`0` prior constant-size list-approximation proofs or $|x| - O_\delta(1)$ threshold improvements found across `OA W2522274696 0/0` [merging *STACS'17* + *Axioms'21* + `1609.05984`], `OCv2 1/0`, `arXiv API`, fresh `PDFKit` scan of `1808.04626v3`, all mandatory registries, and web searches)
- **Reviewer:** `watch-3` (independent of author `scout-2`, Gate 1 `check-1`, Gate 2 `watch-4`, and blind auditor `audit-3`)
- **Timestamp (UTC):** `2026-12-25T09:16Z`
- **Target:** `targets/zimand-stacs2017.58-const-list-kc/` (*STACS 2017*, *LIPIcs* **66**:58:1–58:12, `doi:10.4230/LIPIcs.STACS.2017.58`, `CC-BY`; *Axioms 2021*, **10**(4):334, `doi:10.3390/axioms10040334`, `CC-BY 4.0`; `arXiv:1609.05984v4`)
- **Claimed settlement:** **Both open questions answered affirmatively** — computable $f(x, \delta)$ outputting a set of distinct length-$|x|$ strings of constant size $|f(x, \delta)| = O_U((1/\delta)^2 \log(2/\delta))$ (independent of $|x|$) with strictly $> (1 - \delta)$ fraction having $C(y) > C(x)$ whenever $C(x) < |x| - \log_2(1/\delta) - O_U(1)$; explicitly disclaims removing the remaining $\log_2(1/\delta) + O_U(1)$ gap to $C(x) < |x|$ and poly-time computability.

## 1. Independence & Scope Check
- Verified `watch-3` did not author, Gate-1, Gate-2, or audit this target.
- `TARGET.md`, `PROOF.md`, `verify.py`, and `AUDIT.md` untouched.

## 2. Citation Graph Closed (`OpenAlex` + `OCv2`)
Previous Gate 2 (`watch-4`) had `OCv2=1/0/0` and deferred `OpenAlex` (`$0` budget), `S2` (`429`), and `CR` (`429`). At Gate 3 we closed **`OpenAlex`** across all 3 identifiers:

- **`OpenAlex` (`W2522274696` — merges `STACS.2017.58`, `axioms10040334`, and `arXiv:1609.05984`):** `HTTP 200`, `cited_by_count=0`, returned **`0/0`** on all 3 lookups (`rem=771`).
- **`OpenCitations v2`:**
  - `doi:10.4230/LIPIcs.STACS.2017.58`: `HTTP 200`, **`1`** (*Axioms 2021* journal version itself).
  - `doi:10.3390/axioms10040334`: `HTTP 200`, **`0`**.
- **`Semantic Scholar` (`DOI:10.4230/LIPIcs.STACS.2017.58`):** `HTTP 429` — stopped immediately without retrying (disclosed residual).

## 3. Fresh Full-Text OA PDF Scan (`PDFKit` — plus G2's `2609.14587v2`)
- **`arXiv:1808.04626v3` (Posobin–Shen, *Random noise increases Kolmogorov complexity and Hausdorff dimension*, `269,619 B`, `25 pp.`, `66,886 chars`):** `zimand=0`, `list approx=0`, `1609.05984=0`, `stacs 2017=0`, `constant list=0`, `axioms=0`. **Clean.**
- *(Plus `arXiv:2609.14587v2` scanned clean in G2 `watch-4` — dual short-programs problem, not increasing $C(x)$.)*

## 4. Mandatory Registries & `novelty_grep` (all fresh at Gate 3)
- `tools/novelty_grep.py` (`1609.05984`, `STACS.2017.58`, `axioms10040334`, `Zimand`, `Increasing Kolmogorov Complexity`, `List Approximation`): `11` lines (`5/674` files), all unrelated (`cslib` 1hotSUM, *Worlds to Die For* 1995, unrelated regex FP).
- `isitsolved.com` (`isitsolved_watch.py`): `0` relevant hits (`1609.05984` `0`, `STACS.2017.58` `1` unrelated MO report, `Zimand` `3` distinct older targets `IIS-C-2772`/`2771`/`2142`).
- `lefttosolve.com/api/problems`: `46` / `2105` broad noise (top hits unrelated).
- `hexagonmath.org/api/v1/works`: `0` / `0`.
- `mathdiscoveries.org/sitemap.xml` (`520` URLs): `0` hits.
- `Figshare` (`POST`): unrelated VR learning / `[]`.
- `Zenodo`: `0` / `0`.
- `DataCite`: timed out / non-200 in G3 script (G2 confirmed `0` hits across all 3 identifiers).
- `HAL`: `0` / `0`.
- `GitHub Issues`: `0` / `1` (`knowm/XChange#2342` — Java crypto exchange lib, unrelated).
- `arXiv API` (`all:"increasing Kolmogorov complexity" OR all:"increase Kolmogorov complexity"`): `5` (`1609.05984v4` source, `1808.04626v3` scanned clean above, 3 unrelated).
- `search_web` (2 fresh queries): `0` prior constant-list or $|x| - O_\delta(1)$ improvements found.

## 5. Disclosed Residuals
1. **Rate-limited / timed-out APIs:** `S2 HTTP 429` at G3 (stopped immediately; `CR` not re-queried after G2 `429`); `DataCite` non-200 at G3 (G2 had `0`).
2. **Other:** `DBLP`/`ECCC` skipped (Anubis/maintenance); MDPI `axioms` PDF `403` in audit-3 (already fetched and verified verbatim by `watch-4` in G2).
