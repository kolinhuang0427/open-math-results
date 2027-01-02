# Gate 3 Independent Novelty & Pre-Promotion Check — `barbanera-deliguoro-eptcs2014-skip-subbehav`

- **Checker:** `watch-2` (independent of Gate 2 checker `watch-1` and author `scout-2`; blind Pass-1 `audit-5` `PASS` `0/4` in `#4547`)
- **Timestamp (UTC):** `2027-01-02T03:03:23Z`
- **Target:** `targets/barbanera-deliguoro-eptcs2014-skip-subbehav/` — **YES** to $\preceq \;\subseteq\; \preceq_{\mathrm{skip}}$ over `SB` (finite and recursive), plus counterexamples refuting intermediate Prop. 4.8, Lemma 4.7, and Def. 2.7 / 3.1(ii)(a) defects.
- **Source:** Franco Barbanera and Ugo de'Liguoro, *Loosening the notions of compliance and sub-behaviour in client/server systems*, *ICE 2014*, *EPTCS* **166**, pp. `94–110` (`doi:10.4204/EPTCS.166.10`, `arXiv:1311.5802v2`, OpenAlex `W2141403180`).
- **Verdict:** **`G3_PASS`**
- **OpenAlex credits used / remaining:** `1` billed query (`filter=cites:W2141403180&include_xpac=true&per-page=200`; `0`-credit single-DOI lookups for `EPTCS.166.10` and `arXiv.1311.5802` confirmed both merge into `W2141403180`); exact live `x-ratelimit-remaining` (`OA_rem`) = **`658`** (`659` -> `658`).

## 1. VoR Integrity, Preprint Version, License & `verify.py` Check

- **Cached VoR PDF** (`tools/.arxiv_cache/pdf/1311.5802.pdf`): `187,506` B, `17` pp., SHA-256 `af0f68548a44bb7f88bdc42e706091c4012ba7168c9410998b4ce66204d45b27`.
  - PDF p. `1` prints `EPTCS 166, 2014, pp. 94–110, doi:10.4204/EPTCS.166.10`, `© F. Barbanera & U. de'Liguoro`, and `Creative Commons Attribution License.` (`CC-BY`).
  - PDF p. `11` (p. `104`, Remark 4.2) verified verbatim (*"For what concern the opposite inclusion, we conjecture it to hold."*).
- **`arXiv:1311.5802` version check:** `[v1]`, `[v2]` only, `journal_ref: EPTCS 166, 2014, pp. 94-110` (no later journal version found). OpenAlex `is_retracted=False`.
- **`verify.py` integrity:** SHA-256 `3b0bfbf3a6a37f8d0e76947e18b4df76151714155f85e7671bbb872a75dd5d9a` (exact match to `#4547`).

## 2. Citation Graph & Full-Text OA PDFKit Scans (`53` pp., `171,854` chars)

| Source | Result |
| --- | --- |
| OpenAlex (`filter=cites:W2141403180`) | `meta.count=8, retrieved=8` (`cbc=8`, merges DOI + arXiv, `OA_rem=658`) |
| Crossref | `HTTP 429` (not retried) |
| OpenCitations v2 | `6` (subset of OA `8`) |
| Semantic Scholar | `DOI`: `9` (same 8 + 2015 preprint dup of orchestrated compliance); `ARXIV`: `HTTP 429` |
| HAL API | `0` |
| Zenodo API | `2,608` noisy (biology/ML) |

- **Full-text OA PDFs scanned via macOS `swift` `PDFKit` (all clear):**
  1. `scratch/b12a_g2/barb/ppdp2020.pdf` (Barbanera & de'Liguoro, *PPDP 2020*, `10.1145/3414080.3414082`, *10 Years Later*, `3` pp., `23,822` chars): cites `[2]` in bibliography only; `0` hits on `skip`/`skp`/`preceq`/`conjecture`.
  2. `scratch/b12a_g2/barb/fac2016.pdf` (Barbanera–Dezani-Ciancaglini–de'Liguoro, *FAC 2016*, `10.1007/s00165-016-0358-2`, *Reversible client/server interactions*, `26` pp., `72,771` chars): develops checkpoint+skip reversibility; `loosening=1` (bib only), `0` hits on $\preceq \subseteq \preceq_{\mathrm{skip}}$ or Remark 4.2.
  3. `scratch/g3_barbanera/eptcs_189_4.pdf` (Barbanera–van Bakel–de'Liguoro, *ICE 2015*, `EPTCS.189.4`, `16` pp., `49,779` chars): proves $\rho \dashv_{\mathrm{skp}} \sigma \implies \rho \dashv\dashv_{\mathrm{ds}} \sigma$ for orchestrated compliance (p. 14), unrelated to server sub-behaviour inclusion.
  4. `scratch/g3_barbanera/eptcs_166_9.pdf` (Bartoletti–Cimoli–Pinna, *ICE 2014*, `EPTCS.166.9`, `8` pp., `25,482` chars): companion note on two notions of compliance; `skp=1` intro mention + bib `[3]` only.
- **Other 4 OA citers (title-orthogonal / paywalled):** Bartoletti–Cimoli–Zunino (2015 compliance survey, `oa=None`), Bartoletti–Scalas–Zunino (*CONCUR 2014*, `oa=None`), Bartoletti–Cimoli–Pinna–Zunino (*JLAMP 2015*, ScienceDirect), Barbanera–van Bakel–de'Liguoro (*JLAMP 2016*, journal version of `EPTCS.189.4`, ScienceDirect).

## 3. Local Dedup, Trackers & Web Searches (`2014–2027`)

- **Local dedup & trackers:** `RESULTS.md` (`0`), `../open-conjectures/` (`0`), `watch/snapshots/` (`0`), `targets/` (`2` unrelated G2 note mentions), `eulersolve.org` (`HTTP 200`, `41,050` B, `0`), `isitsolved_watch.py` (`Barbanera`, `1311.5802`, `EPTCS.166.10`, `skip-compliance`: all `{}`).
- **Web searches (4 queries, `2014–2027`):** Barbanera–de'Liguoro `skip` session/sub-behaviour/compliance, `1311.5802`/`EPTCS.166`, *10 Years Later* `skip`/`preceq`/`conjecture`, `unito.it`/`arXiv` PDF search (1 query returned empty summary). Zero later journal version or prior proof of Remark 4.2 found.

## 4. Honest Residuals (Disclosed)

- **Rate-limited / TLS / paywalled:** Crossref `HTTP 429`, `S2 ARXIV:1311.5802` `HTTP 429`, `iris.unito.it` TLS `CERTIFICATE_VERIFY_FAILED` (cleared via cached `ppdp2020.pdf`), `export.arxiv.org` skipped after earlier `429` (`~60` min prior), paywalled Springer/ScienceDirect citers (`Bartoletti et al. 2014/2015`, *JLAMP* `2016` journal version of `EPTCS.189.4`), `DBLP` Anubis skipped, Zenodo noisy, non-citing lit.
