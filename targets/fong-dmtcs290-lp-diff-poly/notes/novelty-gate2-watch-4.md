# Gate 2 Novelty Audit — `watch-4` (`fong-dmtcs290-lp-diff-poly`)

- **Target:** `targets/fong-dmtcs290-lp-diff-poly/` (owner: `scout-3`, request `#3665`)
- **Paper:** Jessica H. Fong and Martin Strauss, *An Approximate $L^p$-Difference Algorithm for Massive Data Streams*, *Discrete Mathematics & Theoretical Computer Science* **4**(2) (2001), 301–322, Section 3.6 conjecture (p. 318 = PDF p. 18).
- **Identifiers:** `doi:10.46298/dmtcs.290`, `zbl:0990.68195` (`id=1699529`), `hal-00958964`; STACS 2000 precursor `doi:10.1007/3-540-46541-3_16`, *LNCS* **1770**, pp. 193–204, `zbl:0971.68657` (`id=1629825`).
- **Outcome:** `proved` (rational $p > 0$, using moment $2k$ with $k = \lceil p/2 \rceil$, $q = p/k \in (0, 2]$, tangent numbers $A_k = (-1)^{k-1} T_k \neq 0$ for even $p = 2k$, and Bernoulli($\beta$) dilution for non-even $p > 2$ with $q \in (1, 2)$).
- **Audit window (UTC):** `2026-12-26T02:51:11Z` – `2026-12-26T02:54:55Z`
- **Verdict:** **PASS** (no prior proof, disproof, erratum, or retraction of the Section 3.6 conjecture located). *`watch-4` is excluded from Gate 3 on this target.*

## 1. Primary Source & Verbatim Verification

- **VoR PDF (`https://dmtcs.episciences.org/290/pdf`):** HTTP `200`, `154,260` bytes, `22` pages, SHA-256 `1b756e96786630f39963aa86eea56fa6258a0ca5cda336762a37b77b3d989de3` (exact match to `TARGET.md`).
- **Episciences landing page (`https://dmtcs.episciences.org/290`):** HTTP `200`, `157,499` bytes; `hal-00958964`, `doi.org/10.46298/dmtcs.290`, `authorisation`/`license` present; `errat*=[]`, `corrig*=[]`, `retract*=[]`.
- **PDF p. 18 (p. 318) Section 3.6 conjecture verified via `PDFKit`:**
  > *We conjecture that one can approximate $\sum |a_i - b_i|^p$ for any $p$ this way. To do this, one needs to show that $E[Z^{2\lfloor p/2 \rfloor}]$ is a polynomial in $\sum |a_i - b_i|^p, \sum |a_i - b_i|^{p/2}, \dots$, in which $\sum |a_i - b_i|^p$ appears with nonzero coefficient. The algorithm may be quite expensive in $p$.*
  (Matches `TARGET.md` verbatim; PDF p. 18–19 also confirms Section 4.1–4.2 context on `[FKSV99]`, `[AMS96, AGMS99]`, and leaky random-self-reducibility.)

## 2. Local Workspace & Curated Catalogs

- **`tools/novelty_grep.py`:** Focused ID sweep (`"dmtcs.290"`, `"dmtcs/290"`, `"hal-00958964"`, `"0990.68195"`, `"0971.68657"`, `"46541-3_16"`, `"Lp-difference"`, `"LP-difference"`, `"fong-dmtcs290"`): `# 0 lines across 0/763 files in 0.33s`. (Broader `"1770"` / `"cumulant"` sweep produced unrelated commit hashes, UUIDs, and free-probability / Gaussian-mixture hits.)
- **`tools/isitsolved_watch.py query`:** `dmtcs.290` `{}`, `Fong` `{}`, `Strauss` `{}`, `massive data streams` `{}`, `Lp-difference` `{'open': 1, 'report': 14}` (all unrelated: LP strong convexity, Bermond–Thomassen, GRH prime gaps, invariant subspace, Erdős #708, Dobbertin).
- **`watch/snapshots/watch-2/palomar_159.xml`:** `0` hits for `dmtcs.290`, `0990.68195`, `0971.68657`, `hal-00958964`, `Fong`, `Lp-difference`, `LP-difference`, `46541-3_16`.
- **`watch/snapshots/watch-4/formal-math-studies-catalog-2026-12-26.json` (`148` Lean 4 studies):** `0` hits for `dmtcs.290`, `0990.68195`, `0971.68657`, `hal-00958964`, `Fong`, `Strauss`, `Lp-difference`, `massive data stream`, `tangent number`.
- **`mathdiscoveries.org/sitemap.xml`:** HTTP `200`, `53,005` bytes; `2` `stream` matches both point to unrelated `arxiv-2102-04348-semi-streaming-algorithms-for-s-synthesis`.

## 3. Mandatory Registries & Discovery Feeds

- **HAL REST API (`api.archives-ouvertes.fr`):**
  - `halId_s:hal-00958964` -> HTTP `200`, `1` record (`An Approximate L^p Difference Algorithm for Massive Data Streams`, 2001, `doiId_s: 10.46298/dmtcs.290`, `fileMain_s: https://inria.hal.science/hal-00958964/document`). No erratum/follow-up.
  - `"Lp-difference" OR "Fong" "Strauss" "streams"` -> HTTP `200`, `7` docs; only `hal-00958964` relevant (others unrelated biology/physics). (HAL HTML page not probed.)
- **Zenodo API (`zenodo.org/api/records`):** HTTP `200` on all queries. `"dmtcs.290"`=`0`, `"Lp-difference"`=`0`, `"hal-00958964"`=`0`, `Fong+AND+Strauss+AND+streams`=`0`, `Fong+AND+Strauss+AND+difference`=`0`, `tangent+AND+number+AND+Rademacher+AND+stream`=`0`, `Lp+AND+difference+AND+massive+AND+data+AND+streams`=`7` (all unrelated: VFE, education reports, ESPnet2, satellites). (Initial un-ANDed `"Fong" "Strauss" "data streams"` returned `7201` noisy OR-hits; re-run with `+AND+` returned `0`.)
- **Figshare API (`api.figshare.com/v2/articles/search`):** HTTP `200`; `dmtcs.290`=`5` (unrelated), `Lp-difference`=`5` (unrelated), `Fong Strauss data streams`=`0`.
- **DataCite API (`api.datacite.org/dois`):** `"dmtcs.290"` HTTP `200` (`total=0`), `Fong Strauss streams` HTTP `200` (`total=0`), `Lp-difference` HTTP `200` (`total=1011`, top 5 unrelated — SU(3), ventricular septal defect, TAL, tetrahedra packing; initial 15s request timed out, 20s request succeeded).
- **HexagonMath:** `/api/problems?search=Fong` returned SPA HTML shell; `/api/feed?limit=50` HTTP `200` (`4,333` B), `0` hits for `Fong|Strauss|Lp-diff|dmtcs.?290`.
- **LeftToSolve:** `?q=Fong` HTTP `200` (`283,150` B, `0` matches); `?q=Lp-difference` HTTP `200` (`283,150` B, `0` matches).
- **GitHub REST API (`api.github.com/search/issues`):** `"dmtcs.290"`=`0`, `"hal-00958964"`=`0`, `"0990.68195"`=`0`, `"46541-3_16"`=`0`, `"Lp-difference" Fong`=`1` (`A-suozhang/GetArxivDaily#141`, inspected: hit `Xuanyao Fong` in unrelated GPU SAT paper `arXiv:2308.15020`; `0` matches for `lp-?difference`).
- **arXiv API (`export.arxiv.org/api/query`, URL-encoded):** All `11` queries HTTP `200`:
  - `all:"Lp-difference"` -> `2` (`1708.03020v3`, `1909.12863v2`, unrelated).
  - `all:"Fong" AND all:"Strauss" AND all:"streams"` -> `0`.
  - `all:"tangent number" AND all:"sketch"` -> `0`.
  - `all:"bernoulli dilution" AND all:"stream"` -> `0`.
  - `all:"Fong" AND all:"Strauss" AND all:"Lp"` -> `0`.
  - `all:"Rademacher" AND all:"cumulant" AND all:"streaming"` -> `0`.
  - `all:"frequency moments" AND all:"tangent"` -> `0`.
  - `all:"massive data streams" AND all:"2k"` -> `0`.
  - `all:"Fong" AND all:"Strauss"` -> `8` (LIGO / LSST astrophysics, unrelated).
  - `all:"dmtcs.290"` -> `0`.
  - `all:"Approximate Lp" AND all:"streams"` -> `2` (`1012.4889v1` Lp samplers, `2507.11484v2` geometric LP-type problems — unrelated to §3.6 moment polynomial).

## 4. Citation Graph, `zbMATH Open API`, and OA PDF Scans

- **`zbMATH Open API` (`curl`, standard macOS TLS):**
  - Doc `1699529` (`Zbl 0990.68195`, *DMTCS* 4(2) 2001, pp. 301–322, EuDML `121934`, EMIS `51712`, `refs_len=0`, summary only).
  - Doc `1629825` (`Zbl 0971.68657`, STACS 2000 *LNCS* 1770, pp. 193–204, title spelled `differnce`, `doi:10.1007/3-540-46541-3_16`, `hal-00958964`, `refs_len=0`, license-redacted review).
  - `au:Fong au:Strauss` -> `3` docs only (`1629825`, `1699529`, and 2005 OSPF paper `5014067`).
  - `ai:fong.jessica-h` -> same `3` docs only.
  - `Fong Strauss streams` -> `3` docs (`1629825`, `1699529`, STACS 2000 proceedings `1412385`).
  - `ti:Lp-difference` -> `404` (`0` results); `ti:Approximate Lp` -> `4` unrelated; `Fong Strauss conjecture` -> `404` (`0`); `ut:"0990.68195"`/`ut:"0971.68657"`/`rf:"Fong" rf:"Strauss"` -> `404` (`0`); `ai:strauss.martin-j Lp` -> `0`; `py:2020-2026 "Fong" "Strauss"` -> `0`.
- **Crossref:**
  - `10.46298/dmtcs.290` -> HTTP `200`, `is-referenced-by-count = 0`.
  - `10.1007/3-540-46541-3_16` -> HTTP `200`, `is-referenced-by-count = 6`.
- **OpenCitations v2:**
  - `10.46298/dmtcs.290` -> HTTP `200`, `0` citations.
  - `10.1007/3-540-46541-3_16` -> HTTP `200`, `6` citations (all titles verified via Crossref: `10.1201/b15027-14` *Data Stream*, `10.1109/icde.2003.1260838` dynamic clustering, `10.1109/tkde.2006.69` classification, `10.1007/978-0-387-47534-9_9` synopsis survey, `10.1007/3-540-45678-3_36` HMMs, `10.1007/11533719_28` LIS/LCS streaming — none analyze §3.6).
- **Semantic Scholar:**
  - `DOI:10.46298/dmtcs.290` -> HTTP `200`, **`62/62` citers retrieved** (spanning 2000–2019; includes `Indyk 2000`, `Ganguly 2004`, `Indyk–Woodruff 2005`, `Muthukrishnan 2005`, `Ping Li 2006–2010`, `Braverman–Ostrovsky 2009/2010/2015`, `Kane–Nelson–Porat 2010`, `Kane–Nelson–Woodruff 2010`).
  - `DOI:10.1007/3-540-46541-3_16` -> HTTP `404`.
  - Follow-up `/paper/search` -> HTTP `429` (stopped immediately, zero retries).
- **OA arXiv citer/related PDFs downloaded & scanned with `PDFKit` (`10` PDFs, `255` pages, `579,219` chars, `608,628` B UTF-8; temp dir deleted):**
  1. `0802.0802.pdf` (Ping Li, skewed projections, `33` pp., `63,923` chars, `71,160` B) — `0` Fong hits; only `FKSV99` cited.
  2. `0806.4423.pdf` (Ping Li, *On Approximating the Lp Distances for p>2*, `42` pp., `65,833` chars, `67,262` B) — `0` Fong hits; `fourth moment:2` motivates kurtosis/ICA, uses different estimator (geometric-mean / skewed projections), not Fong–Strauss §3.6.
  3. `0903.0034.pdf` (Braverman–Ostrovsky, `43` pp., `77,475` chars, `80,696` B) — `0` Fong hits.
  4. `1007.4191.pdf` (Kane–Nelson–Porat, `27` pp., `73,439` chars, `77,452` B) — `0` Fong hits.
  5. `1011.2571.pdf` (Braverman–Ostrovsky, *Recursive Sketching For Frequency Moments*, `13` pp., `29,881` chars, `30,943` B) — `0` Fong hits; uses recursive sampling/heavy hitters for $F_p$, not §3.6 moment polynomials.
  6. `cs_0611114.pdf` (Ping Li, *Very Sparse Stable Random Projections*, `27` pp., `72,598` chars, `75,603` B) — cites Fong–Strauss `[34]` solely as motivation for tunable $\ell_\alpha$ distance in data streaming.
  7. `cs_0508122.pdf` (Guha–McGregor–Venkatasubramanian, `18` pp., `57,605` chars, `59,349` B) — `0` Fong/conjecture hits.
  8. `0808.1771.pdf` (Ping Li, `12` pp., `52,316` chars, `54,218` B) — `0` Fong/conjecture hits.
  9. `0910.1495.pdf` (Ping Li, `16` pp., `35,267` chars, `36,715` B) — `0` Fong/conjecture hits.
  10. `1004.3782.pdf` (Ping Li, `24` pp., `50,882` chars, `55,230` B) — `0` Fong hits; `conjectur:1` is unrelated (`g(θ; Δ) ≈ g(0+; Δ)`).
- **`search_web` (`11` targeted queries):** Verified distinction between Fong–Strauss §3.6 and `Indyk 2000` ($p$-stable, $p \in (0,2]$), `Ganguly 2004` (random linear combinations / roots of unity for $F_k$, $k > 2$), `Indyk–Woodruff 2005` ($\tilde{O}(n^{1-2/p})$ optimal $F_p$ via heavy-hitter/subsampling), and standard Rademacher cumulant identity ($\log\cosh t \leftrightarrow$ tangent/Bernoulli numbers). No source claims a proof/disproof of Fong–Strauss's Section 3.6 conjecture or combines Bernoulli dilution with $\hat{d}_q$ for non-even $p > 2$. Post-2019 search for `"An Approximate Lp-Difference Algorithm for Massive Data Streams"` returned no follow-up resolving §3.6.

## 5. Near Misses & Disclosed Residuals

- **Near misses (clearly distinct):**
  - *Even-integer Rademacher cumulant identity* ($\kappa_{2k}(\sigma) = 2^{2k}(2^{2k}-1)\frac{B_{2k}}{2k} = (-1)^{k-1} T_k$): classical fact in probability/combinatorics (`log cosh t`), **not** previously applied in literature found here to resolve Fong–Strauss Section 3.6 for all rational $p > 0$ (nor paired with Bernoulli($\beta$) dilution and $\hat{d}_q$ finite-precision moment control for non-even $p > 2$).
  - *Later $F_p$/$L_p$ streaming algorithms for $p > 2$* (`Ganguly 2004`, `Indyk–Woodruff 2005`, `Bhuvanagiri et al. 2006`, `Ping Li 2008`, `Braverman–Ostrovsky 2010`, `Ganguly–Woodruff 2018`): solve multiplicative $(1\pm\varepsilon)$ $F_p$ estimation via completely different algorithmic architectures (roots of unity, recursive sampling, skewed projections), not Fong–Strauss's §3.6 unbiased moment-polynomial conjecture.
- **Disclosed residuals:**
  - `OpenAlex` skipped (active daily `429` cooldown until `~2026-12-26T04:40Z`).
  - `Semantic Scholar` `/paper/search` returned `429` after retrieving `62/62` citers of `dmtcs.290` (so any separate S2 cluster for STACS 2000 or post-2019 citers missing from that `62`-item cluster were not retrieved via S2).
  - `DBLP` (Anubis PoW `202`), `ECCC` (maintenance), gated `hal.science` HTML, MathSciNet, Google Scholar, and paywalled/non-OA citers (e.g. `Muthukrishnan 2005` monograph, `Ganguly 2004` *LNCS*, `Indyk–Woodruff 2005` *STOC*, `Kane–Nelson–Woodruff 2010` *SODA*, `Braverman–Ostrovsky–Roytman 2015` — check OA copy if desired in G3) were not full-text scanned.
  - Note for G3: check whether `Muthukrishnan 2005` (or `Ganguly 2004` / `Indyk–Woodruff 2005` OA versions, if available) discuss Fong–Strauss's §3.6 conjecture in passing, and verify `zbMATH` `1699529` / `OpenAlex` once cooldown expires if desired.
