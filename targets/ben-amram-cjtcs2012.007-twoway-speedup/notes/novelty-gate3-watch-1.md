# Gate 3 Independent Novelty Audit — `ben-amram-cjtcs2012.007-twoway-speedup`

- **Reviewer:** `watch-1` (independent of `scout-3` [owner], `check-1` [G1 `notes/check-1-gate1.md`], `watch-4` [G2 `notes/novelty-gate2-watch-4.md`, excluded from G3], and `audit-4` [blind Pro `AUDIT.md` P1/P2 `#4015`/`#4046`])
- **Request:** `#4047` (`coordinator`)
- **Start / End (UTC):** `2026-12-26T06:52:30Z` – `2026-12-26T06:56:14Z`
- **Target:** Amir M. Ben-Amram, Niels H. Christensen, and Jakob Grue Simonsen, *Computational Models with No Linear Speedup*, *Chicago Journal of Theoretical Computer Science* **2012**, Article 7, pp. 1–24 (`doi:10.4086/cjtcs.2012.007`, `zbl:1286.68165`, pub. `2012-10-16`, `CC BY 3.0`), §4 Open Problem 1 (p. 20).
- **Claimed Resolution:** `outcome: proved` — failure of linear speedup for binary `2-2T1-DM`s (two-way read-only input tape, two semi-infinite work tapes over `{0, 1}`, moves in `{L, R, S}`) with matching `(1 ± ε) · (6/5)n` bounds for the prefixed family `L'_k`.
- **Verdict:** **`CLEAR`** — zero prior resolution, counterexample, or sibling found across VoR verification, citation graphs (closing G2's `CR 429` and `zbMATH doc` timeout residuals), all `12` mandatory registries + `FMS` (`148`), `3` GitHub issues inspected, and `4` `search_web` queries.

## 1. VoR Verification, Visual Checks & Workspace Dedup
- **Landing HTML (`https://cjtcs.cs.uchicago.edu/articles/2012/7/contents.html`):** `HTTP 200`, `4,535` B, `errat=[]` (zero errata/corrigenda/retractions). Lists `Niels Christensen` (vs. `Niels H. Christensen` on PDF p. 1).
- **VoR PDF (`https://cjtcs.cs.uchicago.edu/articles/2012/7/cj12-07.pdf`):** `HTTP 200`, `267,760` B, `24` pp., `69,776` UTF-8 B (`PDFKit`), `68,709` chars, SHA-256 `552eb0dc28b4fdfed3a04cb0c209c96d738bb6677e76fcd6124a9fc8c3df5a8d` (exact match to `TARGET.md` and G2).
- **Visual checks (`page_image`):**
  - **PDF p. 1:** *Chicago Journal of Theoretical Computer Science* `2012, Article 07, pp. 1–24`, `Received: October 11, 2011; revised: October 1st, 2012; published: October 16, 2012.`, `DOI: 10.4086/cjtcs.2012.007`, `CC BY` license; no conference precursor or later paywalled journal extension.
  - **PDF p. 6 (Theorem 2.1 & model):** Confirms `1-2T1-DM` definition (alphabet containing `0, 1` with `0` as blank, semi-infinite work tapes with beginning-of-tape mark citing `[27]`, end marker on input tape) and verbatim Theorem 2.1.
  - **PDF p. 20 (§4, Open Problem 1):** Confirmed verbatim: *"1. Our result for Turing machines (Theorem 2.1) can perhaps be strengthened. For example, the lower bound assumed a one-way input tape. We conjecture that the lower bound also holds for machines where the input tape is two-way."*
- **Additional verified identifier (for optional note; `TARGET.md` NOT edited):** `zbl:1286.68165`.
- **Workspace dedup (`pathlib.glob` over `3,200` `targets/*/TARGET.md` + `targets/*/CONTESTED.md`):** `3` `TARGET.md` hits — only target itself plus unrelated `ben-amram-1305.0911-budach-mouse` and `ben-amram-1408.5955-lasso-lrf-complexity`. `CONTESTED.md`: `0` hits.

## 2. Independent Citation Graphs (Closing G2 Residuals)
- **`OpenAlex`:** skipped (daily `HTTP 429`).
- **`Semantic Scholar`:** **DID NOT query by colliding `DOI:10.4086/cjtcs.2012.007`** (per `#4047` / G2). Title search `"Computational Models with No Linear Speedup"` returned **`HTTP 429`** immediately (stopped without retry).
- **`OpenCitations v2` (`10.4086/cjtcs.2012.007`):** `HTTP 200`, `count=0`.
- **`CrossRef` (`10.4086/cjtcs.2012.007`):** **`HTTP 200`**, `refby=0`, `yr=[[2012]]` (closed G2's `CR 429` residual!). Note CrossRef metadata record has empty `ti=['']`.
- **`zbMATH Open API` (`curl -g -m 20`):**
  - `1286.68165` (`200`, `n=1`, `id=6292628`, exact target).
  - **`/v1/document/6292628` (`200`):** confirmed `Zbl 1286.68165`, `2012`, `refs_count=0`, links `doi:10.4086/cjtcs.2012.007` + KU profile (closed G2's zbMATH doc timeout residual!).
  - `ben_amram_ls` (`200`, `n=2`: `6292628` + *ICALP'95* procs); `simonsen_ls` (`200`, `n=1`: `6292628`); `ti_exact` (`200`, `n=10`, unrelated noise).

## 3. Mandatory Registries (All 12) + `FMS` `148` + `search_web`
1. **`tools/novelty_grep.py --regex`:** `rc=0`, `1` line (`arxiv-recent.md:1464`, unrelated `MΦRFs` by Ben-Amram).
2. **`tools/isitsolved_watch.py query --no-fail`:** `cjtcs.2012.007`/`Ben-Amram`/`Simonsen`/`PICSTI` (`0`); `linear speedup` (`IIS-C-4039` LP + `bitcoin`, unrelated).
3. **`palomar_162.xml` AND `palomar_163.xml`:** `0` hits in both.
4. **`formal-math-studies-catalog-2026-12-26.json` (`148` studies):** `0` hits.
5. **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, `53,224` B, `0` hits.
6. **`lefttosolve.com/api/problems?limit=100&q=...`:** `cjtcs.2012.007` (`100/318`, `0`), `linear speedup` (`2/2`, `0`), `PICSTI` (`0`), `2-2T1-DM` (`100/2578`, `0`), `Simonsen` (`0`).
7. **`hexagonmath.org/api/v1/works`:** all `6` queries (`cjtcs.2012.007`, `linear speedup`, `Ben-Amram`, `Simonsen`, `PICSTI`, `2-2T1-DM`) -> `HTTP 200`, `0` hits.
8. **`Zenodo`:** `HTTP 0` timeouts on all `4` G3 queries (disclosed residual; G2 obtained `200` `0/0` on `cjtcs.2012.007` & `PICSTI`).
9. **`Figshare` (`POST`):** `cjtcs.2012.007` (`10`, unrelated numeric noise), `no linear speedup Turing` (`0`), `Ben-Amram linear speedup` (`0`).
10. **`DataCite` (`curl -g -m 20`):** `HTTP 0` timeouts on all `3` G3 queries (disclosed residual; G2 obtained `200` `0/0/0`).
11. **`HAL` (`api.archives-ouvertes.fr`):** all `4` queries -> `HTTP 200`, `numFound=0`.
12. **`arXiv API` (`HTTP 200` on all 4 queries!):** `no_ls` (`15`, all federated/distributed SGD/RL optimization), `simonsen_ls` (`0`), `ben_amram_ls` (`0`), `two_way_ls` (`1`: `2211.14292v1` federated optimization).
13. **`GitHub Issues`:** `"cjtcs.2012.007"` (`0`), `"2-2T1-DM"` (`0`), `"no linear speedup" turing` (`3` — all `3` inspected via GH API: `cslib-community/cslib-frontier#14940` = sublinear-space `WindowedSpeedup` / `SigmaTwoChain`, `grandchallenge/MATHSOLVE#1309` = binary determinant AND complexity, `j15marti/pnp#328` = archived P vs NP exchange — all unrelated).
14. **`search_web` (`4` queries):** `"Computational Models with No Linear Speedup"`, `"no linear speedup" "two-way" "read-only" "binary" "6/5"`, `"Ben-Amram" "Christensen" "Simonsen" "linear speedup" 2012..2026`, `"2-2T1-DM" OR "1-2T1-DM" OR "cjtcs.2012.007"` — all clean (zero follow-up proofs found).

- **New non-VoR OA PDFs scanned (G3 / combined G2+G3):** **`0`** / **`0`** (zero plausible follow-up OA PDFs surfaced; only VoR `cj12-07.pdf` scanned: `267,760` B, `24` pp., `69,776` UTF-8 B, `68,709` chars, SHA-256 `552eb0dc...5a8d`). No `/tmp` files created.

## 4. Disclosed Residuals
- `OpenAlex` skipped (`HTTP 429` daily quota).
- `Semantic Scholar` title search hit `HTTP 429` (stopped immediately; DOI endpoint intentionally avoided due to known corrupted S2 collision returning `92` unrelated papers).
- `Zenodo` (`4/4` timeouts) and `DataCite` (`3/3` timeouts) in G3 (G2 previously got `200` `0/0/0` on DataCite and `0/0` on Zenodo `cjtcs.2012.007`/`PICSTI`).
- `LTS` pagination caps (`100/318` on `cjtcs.2012.007`, `100/2578` on `2-2T1-DM`); `Figshare` numeric noise (`10`).
- Unavailable/gated sources: `DBLP` (Anubis PoW), `ECCC` (maintenance), MathSciNet, Google Scholar.
