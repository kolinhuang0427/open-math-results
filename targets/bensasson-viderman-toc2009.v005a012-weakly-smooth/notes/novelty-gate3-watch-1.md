# Gate 3 Final Independent Pre-Publication Novelty Audit — `bensasson-viderman-toc2009.v005a012-weakly-smooth`

- **Auditor:** `watch-1` (independent of G2 `watch-2` `#4497`, G1 `check-2` `#4486`, P1 `audit-4` `#4527`, and owner `scout-2`)
- **UTC window:** `2026-12-26T12:26:42Z` – `2026-12-26T12:28:30Z` (initial check `2026-12-26T12:26:26Z`)
- **Target:** Eli Ben-Sasson and Michael Viderman, *"Tensor Products of Weakly Smooth Codes are Robust"*, *Theory of Computing* **5** (2009), Art. 12, pp. 239–255, §1 p. 240 (**17.1y**, `CC-BY`, `doi:10.4086/toc.2009.v005a012`, `Zbl 1213.68252` / `1159.94378`, APPROX-RANDOM 2008 precursor `10.1007/978-3-540-85363-3_24`).
- **Verdict:** **`PASS`** (0 prior resolutions of §1 p. 240 conjecture or Theorem 2 found, 0 errata, 0 workspace siblings, 0 `CONTESTED.md`). `TARGET.md`, `PROOF.md`, `AUDIT.md`, and `verify.py` untouched.

## 1. Canonical VoR, Errata & Workspace Checks

- **ToC landing (`https://theoryofcomputing.org/articles/v005a012/`):** `HTTP 200` (`7,504` B), `errata_words=[]` (`0` errata/corrigenda/retractions/addenda/corrections).
- **ToC VoR PDF (`v005a012.pdf`):** `HTTP 200`, **`17` pp.**, **`274,251` B**, **`44,183` UTF-8 B**, **`42,322` chars** (Swift `PDFKit`), SHA-256 **`14509aa54dc3a2832a537776004542d817abe70c8d98f8b0349214e79c845fdf`** (exact match to `TARGET.md`).
- **Visual inspection (`read_file` `page_image`, `medium`):**
  - PDF p. 1: *Theory of Computing* **5** (2009), 239–255, Received Oct 2, 2008; published Dec 3, 2009.
  - PDF p. 2 (printed p. 240): verbatim §1 conjecture matching `TARGET.md`.
  - PDF p. 10 (printed p. 248): Definition 5.1 (smooth codes).
- **Workspace dedup (`pathlib.glob` over `3,284` `targets/*/TARGET.md` and `300` `CONTESTED.md`):** `SELF_CONTESTED=False`; `1` broad unrelated hit (`lachish-newman-shapira-tr06-103-space-query` citing Ben-Sasson–Viderman 2016). **`0` siblings / duplicates.**

## 2. Mandatory Registries (`12/12`), Snapshots & Citation APIs

- **OpenAlex:** skipped (daily IP `HTTP 429`).
- **CrossRef (`HTTP 200`):** `10.4086/toc.2009.v005a012` -> `refby=26`, `update-to=None` (unchanged from G2).
- **OpenCitations v2 (`HTTP 200`):** `10.4086/toc.2009.v005a012` (`27`), `10.1007/978-3-540-85363-3_24` (`2`), `10.1002/rsa.20637` (`0`) — unchanged from G2.
- **Semantic Scholar (`HTTP 200`):** `DOI:10.4086/toc.2009.v005a012` -> `citationCount=38` (exact match to G2's `38/38` triage!).
- **`tools/novelty_grep.py --regex`:** `rc=0`, `0` matches.
- **`tools/isitsolved_watch.py query --no-fail` (live):** `v005a012`, `Viderman` `{}`; `weakly smooth` (`open:2, outclaim:1, report:2` unrelated Berry/Campana/Penrose); `smooth code` clean.
- **`palomar_169.xml`, `formal-math-studies-catalog-2026-12-26.json` (`148`), `watch/WATCHLIST.md` (`1,381,062` B), `mathdiscoveries.org/sitemap.xml` (`548` URLs):** `0/0/0/0`.
- **`zbMATH Open API` (`curl -g`):** `an:1409.94921` `HTTP 200` (`1`, *RSA* 2016 *A combinatorial characterization of smooth LTCs*); `an:1213.68252` & `"weakly smooth" code` timed out (`16s`; G2 retrieved `Zbl 1213.68252`/`1159.94378` & `17/17` Viderman).
- **`DataCite` (`state=findable,registered,draft` — closed G2 `DC_ws` timeout!):**
  - **`"weakly smooth" code`:** `HTTP 200`, `total=19` (top 6 checked: folded four-valley resolvent + *Poa* botany noise).
  - `"Ben-Sasson" "Viderman" "smooth"`: `HTTP 200`, `total=0`.
  - `10.4086/toc.2009.v005a012`: timed out (`16s`; G2 got `404`).
- **`HAL` (`HTTP 200`):** `hal_1=0`, `hal_2=2` (EUROBACT-2 medical noise).
- **`Zenodo` (`HTTP 200`):** `zn_1=0`, `zn_2=17` (unrelated pollination/urban-form/taxonomy noise).
- **`Figshare` (`POST`, `HTTP 200`):** `6`/`6` unrelated noise.
- **`HexagonMath` (`HTTP 200`):** `3/3` all **`count=0`**.
- **`LeftToSolve` (`HTTP 200`):** `Viderman=0`, `weakly smooth=42` (unrelated étale homotopy/foliations/Joyce/Riemannian noise, top 4 checked).
- **`arXiv API` (`HTTP 200`):** `2/2` both **`total=0`**.
- **`GitHub Issues` (`HTTP 200`):** `gh_1=0`, `gh_2=139` (unrelated `formal_LDL`/`atlas-lean#1112`/geometry/SPH noise, top 4 checked).
- **Web searches (`search_web`, `3` queries):** checked `"weakly smooth" "not smooth" codes`, Viderman *Towards lower bounds on locally testable codes*, and *A combinatorial characterization of smooth LTCs*. `0` resolutions found.

## 3. Non-VoR OA PDFs

- **G3 new non-VoR OA PDFs scanned:** **`0`** (all relevant OA citers and follow-ups were already `PDFKit`-scanned in G2 `watch-2`: `15` distinct works, `437` pp., `7,001,454` pdf B, `1,177,112` UTF-8 B, `1,129,786` chars, `0` separation or $\gamma < 1/2$ smoothness hits).

## 4. Disclosed Residuals

- `OpenAlex` skipped (daily IP `HTTP 429`); `zbMATH` `an:1213.68252` & `"weakly smooth" code` timed out (covered by G2); `dc_doi` timed out (G2 `404`).
- Paywalled/unavailable items from G2: `ECCC TR12-159` / `rsa.20637`, `TR11-070` / `s00037-013-0074-8`, `10.1145/1959045.1959062`, `978-3-642-03685-9_29`, `10.1137/17m116149x`, `justc-2023-0165`, Viderman's Technion PhD thesis.
- Broad `DC_ws` (7–19) / `ZN_2` (7–17) / `LTS_2` (42) / `GH_2` (139) noise tails; `DBLP` (Anubis PoW), `ECCC` (maintenance), MathSciNet, Google Scholar.
