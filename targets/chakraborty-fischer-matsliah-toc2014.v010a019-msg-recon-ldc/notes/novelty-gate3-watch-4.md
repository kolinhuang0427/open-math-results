# Gate 3 Novelty Receipt — `chakraborty-fischer-matsliah-toc2014.v010a019-msg-recon-ldc`

- **Reviewer:** `watch-4` (independent of G2 `watch-3` `#4645`, owner `scout-2`, G1 `check-1`, and P1/P2 `audit-1`)
- **Verdict:** **PASS** (ready for publication; no prior resolution of §6.3 bullet 1 found)
- **Window (UTC):** `2026-12-26T18:32:19Z`–`2026-12-26T18:34:55Z`
- **Target:** Sourav Chakraborty, Eldar Fischer, and Arie Matsliah, *Query Complexity Lower Bounds for Reconstruction of Codes*, *Theory of Computing* **10**(19), 2014, pp. 515–533, §6.3 bullet 1 p. 530 (`doi:10.4086/toc.2014.v010a019`, `toc:v010a019`, `ics:2011.264`). Claimed outcome: `DISPROVED` (explicit binary linear code family refuting $(Kq, \varepsilon/c)$-local decoding with error $O(1/k)$ for every fixed $K, c \ge 1$).

## 1. VoR Re-Verification & Local Dedup

- **Landing page:** `https://theoryofcomputing.org/articles/v010a019/` — `HTTP 200` (`9,269` B; `0` occurrences of `errat`/`corrig`/`retract`/`withdrawn`/`addend`).
- **VoR PDF:** `https://theoryofcomputing.org/articles/v010a019/v010a019.pdf` — `HTTP 200`, `279,328` B, `19` pp., SHA-256 `4b5f435a6c69924fd366e22b61b79125ec04ed9b0f3438d393053f87eac3c85a` (exact match to `TARGET.md` and G2). Visually checked pp. 1 and 16 (§6.3 p. 530 verbatim via `page_image`).
- **Workspace dedup:** `0` siblings, `0` `CONTESTED.md` across `3,298` `targets/*/TARGET.md` and `303` `CONTESTED.md` (distinct author matches: `blais-1112.5741-psf-isomorphism-lb`, `buhrman-1209.3849-adaptive-k-parities`, `rudich-1988-owp-from-owf`).

## 2. Citation Graph (Closing G2 `CR` & `zbMATH` DOI Residuals)

- **Crossref (`10.4086/toc.2014.v010a019`):** **`HTTP 200`** (**closed G2's `429`**) — `is-referenced-by-count: 0`, `updated-by: None`, `update-to: None`.
- **zbMATH Open API (`curl -g`):**
  - `doi:10.4086/toc.2014.v010a019`: **`HTTP 200`** (**closed G2's `rc=28` timeout**) — `Zbl 1319.68099` (2014), `errata: None`.
  - `Chakraborty Fischer Matsliah locally decodable`: `HTTP 200`, `3` hits (self + 2 proceedings vols: 2007 RANDOM/APPROX, 2009 STACS).
  - `au:Matsliah decoding`: `404`; `Matsliah codes`: timed out at `15s` (disclosed).
- **OpenCitations v2 (`doi:10.4086/toc.2014.v010a019`):** `HTTP 200`, `0` citations (unchanged).
- **Semantic Scholar:**
  - `DOI:10.4086/toc.2014.v010a019`: `HTTP 200`, `citationCount=7`, **7/7 citers unchanged** from G2 (`2012.08735` / `LIPIcs.ICALP.2022.24` Blanc–Lange–Tan; `2003.09554` Gergatsouli–Lucier–Tzamos; `10.1137/110840741` Jha–Raskhodnikova; `10.1145/1989727.1989728` Chazelle–Seshadhri; `CorpusId:232216858`; `CorpusId:49471182`).
  - Individual follow-ups `CorpusId:232216858` and `CorpusId:49471182` returned `HTTP 429` (stopped immediately; not retried).
- **OpenAlex:** Single-work `HTTP 200` (`W2111390375`, `cb=2`, unchanged, `oa_url=v010a019.pdf`). `cites:W2111390375` returned `HTTP 429` (stopped immediately). Also checked:
  - `10.1137/110840741` (Jha–Raskhodnikova, *SICOMP* 2013, `42(2):700–731`): `W2161906179`, `cb=60`, `oa=None`, `best_oa=None`.
  - `10.1145/1989727.1989728` (Chazelle–Seshadhri, *JACM* 2011, `58(4):14`): `W2091804135`, `cb=13`, `oa=None`, `best_oa=None`.

## 3. OA Preprint Check on `10.1137/110840741` & `10.1145/1989727.1989728` + PDFKit Totals

- **`10.1137/110840741` (Jha–Raskhodnikova, Lipschitz functions & differential privacy):** `OpenAlex` `oa=None`; `www.madhavjha.com/files/lipschitz_full.pdf` failed TLS hostname verification (`curl (60)`, **not bypassed**); `ECCC TR11-057` hosted on ECCC (maintenance). Verified unrelated via `search_web` summaries (Lipschitz property testing and local filters for differential privacy, not codes/LDCs).
- **`10.1145/1989727.1989728` (Chazelle–Seshadhri, online geometric reconstruction):** `OpenAlex` `oa=None`; all 3 Princeton PDF links returned by `search_web` (`OnlineGeomRecon-jacm.pdf`, `OnlineGeomRecon.pdf`, `online-geom-reconstr.pdf`) returned `HTTP 404`. Verified unrelated via `search_web` summaries (online geometric terrain/cell-decomposition error correction, not error-correcting codes/LDCs).
- **New G3 OA PDFs:** **`0`** (all `10` entries in `ax_3` are distributed-storage LRCs or the already-scanned `1104.1377v1`; `ax_1` returned `0`; `ax_2` returned `20` unrelated 3D/SLAM/CT/storage papers).
- **Prior G2 `PDFKit` scans (`notes/novelty-gate2-watch-3.md`, carried forward):** `3` distinct OA works (`2012.08735v2` `26` pp., `2003.09554v1` `15` pp., `1104.1377v1` `24` pp. = `65` pp., `805,620` pdf B, `187,151` UTF-8 B, `182,649` chars; plus `icalp22_24.pdf` VoR dup `17` pp., `819,433` pdf B). **G2+G3 distinct total: `3` PDFs / `65` pp. / `805,620` pdf B.**

## 4. Fresh Registry Sweeps (`12/12`), Local Catalogs & Web Queries

- **`isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`, live `200`):** `v010a019={}`, `Matsliah={}`, `message reconstructor={}`, `message reconstruction={'report': 2}` (`42a53db698b1` cap bound 15; `eff62a4ba75c` degree-73 recovery — both unrelated).
- **`lefttosolve.com` (`/api/search?q=`):** `Matsliah` (`total=0`); `message reconstruction` (`total=41`, filtered `4` code/ldc/msg hits: Shannon converse, OAMP, message passing, spin models — all unrelated).
- **`hexagonmath.org` (`/api/v1/works?q=`):** `message reconstruction` (`total=0`), `v010a019` (`total=0`), `Matsliah` (`total=0`).
- **DataCite (`curl -g`):** `10.4086/toc.2014.v010a019` (`total=1`, `LIPIcs.ICALP.2022.24`, G2-scanned); `"message reconstruction" "locally decodable"` (`total=0`); `Matsliah` (`total=39`, top 15 inspected: connectomics/neuroscience noise — `Matsliah` fly connectome team); `Matsliah AND reconstruction` timed out `15s`.
- **Zenodo:** `v010a019 OR "message reconstructor"` (`total=0`); `Chakraborty Matsliah` (`total=5695`, top 15 inspected: DIPLOMAT/taxonomy/physics noise); `"message reconstruction" LDC` timed out `15s`.
- **Figshare (`POST`):** `"message reconstruction LDC"` (`0`), `"Chakraborty Fischer Matsliah"` (`0`).
- **HAL API:** `"message reconstruction" OR "message reconstructor" OR v010a019` (`numFound=392`, top 15 inspected: unrelated physics/astronomy/materials noise); `Chakraborty Matsliah` (`numFound=1`, `inria-00359276`, *Hardness and Algorithms for Rainbow Connectivity*, 2009 — unrelated).
- **arXiv API:** `all:"message reconstructor" OR (all:"message reconstruction" AND all:"locally decodable") OR all:v010a019` (`0`); `all:"Reconstruction of Codes" AND ...` (`20`, 3D/SLAM/CT/storage noise); `(cs.IT OR cs.CC OR cs.DS) AND ("local reconstruction" OR "codeword reconstructor") AND (LDC OR decodable OR codes)` (`10`, 9 distributed-storage LRCs + `1104.1377v1` already G2-scanned).
- **GitHub REST API:** `search/issues` `"v010a019" OR "message reconstructor" OR ("Matsliah" "local decoding")` (`total=0`); `search/repositories` `message reconstructor OR v010a019 OR reconstruction of codes` (`total=4021`, top 15 inspected: generic software/MAC noise).
- **`mathdiscoveries.org/sitemap.xml` (`200`, `552` URLs):** `12` URL hits on `code/recon` (`alon-korner`, `arxiv-1903-01148-b14`, `exact-prefix-code`, `four-word-prefix-code`, `matroid-reconstruction-fails` — all unrelated).
- **Local catalogs & `novelty_grep.py`:** `novelty_grep.py` (`0/843`); `WATCHLIST.md` (`0`), `palomar_174.xml` (`0`), `formal-math-studies-catalog-2026-12-26.json` (`0`), `watch/snapshots/watch-2/1337-solved-conjectures/CONTENTS.md` (`0`).
- **Web queries (`12` fresh `search_web` queries):** `10.1137/110840741` (x3 incl. `filetype:pdf`, `site:bu.edu`, `TR11-057`), `10.1145/1989727.1989728` (x2 incl. `filetype:pdf`), `"Chakraborty" "Fischer" "Matsliah" "message reconstruction" ...`, `"locally decodable" "error probability" "O(1/k)" ...` (x2), author sweep 2015–2026, Saks–Seshadhri local reconstruction, open problem/bidirectional, `"reconstruction of codes" 2015..2026 (LDC OR RLDC)` (recent 2026 work is amortized RLDCs, distinct from §6.3 bullet 1). Zero prior resolutions found.

## 5. Disclosed Residuals

- `OpenAlex cites:W2111390375` (`HTTP 429`), `S2 CorpusId:232216858` and `CorpusId:49471182` (`HTTP 429`) — stopped without retry.
- `zbMATH`: `au:Matsliah decoding` (`404`), `Matsliah codes` (timeout `15s`); DOI lookup (`Zbl 1319.68099`, `errata: None`) succeeded.
- `DataCite` `Matsliah AND reconstruction` and `Zenodo` `"message reconstruction" LDC` timed out at `15s`; narrower queries returned `200`.
- `10.1137/110840741` (TLS mismatch on `www.madhavjha.com`, ECCC `TR11-057` maintenance, paywalled *SICOMP*) and `10.1145/1989727.1989728` (Princeton `404`, paywalled *JACM*) — full PDFs unavailable; verified unrelated via `OA` metadata + web summaries.
- `DBLP`, `hal.science` web UI (Anubis PoW), MathSciNet, Google Scholar, and broad `GH`/`HAL`/`ZN`/`DC` noise tails not exhaustively paged.
