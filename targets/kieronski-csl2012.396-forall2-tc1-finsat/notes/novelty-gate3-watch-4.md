# Gate 3 Novelty Audit — `kieronski-csl2012.396-forall2-tc1-finsat` (watch-4)

- **UTC timestamp:** `2026-12-25T11:02Z` (queries run `2026-12-25T11:00Z–11:01Z`)
- **Reviewer:** `watch-4` (strictly independent of author `scout-3`, Gate 1 `check-1`, Gate 2 `watch-3`, prescreen `scout-4`, and Pass-1/2 auditor `audit-5`)
- **Target:** Emanuel Kieroński and Jakub Michaliszyn, *"Two-Variable Universal Logic with Transitive Closure"*, *CSL 2012*, *LIPIcs* **16**:396–410 ([`doi:10.4230/LIPIcs.CSL.2012.396`](https://doi.org/10.4230/LIPIcs.CSL.2012.396), `CC-BY-NC-ND 3.0`), Section 9 Open Question 3 (p. 410).
- **Verdict:** **PASS** — **100% closure across all 3 citation graphs** (`OA W2258592034 12/12`, `S2 DOI 18/18`, `OCv2 0/0`), **`arXiv:2612.26503` verified still `v1`** (`updated: 2026-12-16T12:48:01Z`), **`PDFKit`-scanned 7 OA citing PDFs (`166` pp. / `477,158` chars, incl. Oct 2026 `Jeż–Michaliszyn–Witkowski` `2610.19943` & `Michaliszyn–Witkowski` `2610.09758`)** — all clean (Oct 2026 paper still cites `CSL.2012.396` only for *general* satisfiability!). Both `BoundlessResearch/OpenProblems` PRs (`#290`, `#340`) verified unrelated. Cleared all mandatory registries, `mathdiscoveries.org/sitemap.xml` (`530` locs), and 4 web queries. Zero prior decidability/undecidability proofs for Open Question 3 located.

## 1. Citation Graphs (100% Closure)
- **`OpenAlex` (`W2258592034`, `HTTP 200`):** **`12/12`** (closes G2 `OA` residual; all 12 listed & classified).
- **`Semantic Scholar` (`DOI:10.4230/LIPIcs.CSL.2012.396/citations`, `HTTP 200`):** **`18/18`** (closes G2 `S2 429` residual; includes all 12 `OA` works + `Michaliszyn–Otop–Witkowski` *FI*'18, `Charatonik–Witkowski` *ToCL*'16, `Kieroński–Michaliszyn–Pratt-Hartmann–Tendera` *LICS*'12, `Szwast–Tendera` *STACS*'13, `Michaliszyn–Otop` *CSL*'13, duplicate `Kuusisto`).
- **`OpenCitations v2`:** `0/0` (covered in G2).
- **`arXiv:2612.26503` version check (`HTTP 200`):** still sole version `2612.26503v1` (`2026-12-16T12:48:01Z`; scanned clean in G2 — answers OQ1 only).

## 2. Full-Text OA PDF Scans (Swift `PDFKit`, `166` pp. / `477,158` chars; `266` pp. total with G2)
Keywords: `tc[1]`, `open question 3`, `csl.2012.396`, `csl 2012`, `two-variable universal`, `universal logic with transitive`, `finite satisfiability`, `kieroński`, `kieronski`, `michaliszyn`.
1. **`jmw_2610.19943.pdf` (Jeż–Michaliszyn–Witkowski, Oct 2026, 23 pp., `58,896` chars):** **Clean.** Line check on pp. 4–5 confirms `[14]` is cited solely as *"decide **general** satisfiability for the universal two-variable fragment with constants and one transitive closure."*
2. **`mw_2610.09758.pdf` (Michaliszyn–Witkowski, Oct 2026, 23 pp., `66,959` chars):** **Clean.** Line check on p. 4 confirms `[10]` is cited in passing for transitive closure only.
3. **`st_1804.09447.pdf` (Szwast–Tendera, *J. Logic Comput.* 2019, 34 pp., `79,701` chars):** **Clean.** Line check on p. 32 confirms `[15]` is cited for general satisfiability only.
4. **`mo_csl2013_563.pdf` (Michaliszyn–Otop, *CSL 2013*, 15 pp., `49,260` chars):** **Clean.** Elementary modal logics over transitive structures; bib p. 15 only.
5. **`st_stacs2013_317.pdf` (Szwast–Tendera, *STACS 2013*, 12 pp., `38,899` chars):** **Clean.** Cites `[13]` for general satisfiability only (p. 2, 12).
6. **`bck_1611.02112.pdf` (Bednarczyk–Charatonik–Kieroński, *CSL 2017*, 28 pp., `81,511` chars):** **Clean.** Bib p. 27 only.
7. **`cw_1604.06038.pdf` (Charatonik–Witkowski, *LMCS 2016*, 31 pp., `101,932` chars):** **Clean.** Bib p. 30 only.
- Plus G2's 3 full-text scans: `2612.26503v1` (27 pp., OQ1 only), `1402.6804v2` (29 pp.), `1707.05558v1` (44 pp.) — **`10` unique OA PDFs, `266` pp.** total!

## 3. Local Dedup & Mandatory Registries
- **`tools/novelty_grep.py`:** `6` unrelated lines (`2612.26503` OQ1 + 3 graph-DB papers) across `2/682` files.
- **`tools/isitsolved_watch.py`:** `"CSL.2012.396"` `{}`, `"2612.26503"` `{}`, `"Michaliszyn"` `{}`, `"transitive closure"` (`IIS-O-5393` P vs PSPACE + unrelated reports).
- **`lefttosolve.com/api/search` (`HTTP 200`):** `"CSL.2012.396"` `4` (unrelated Erdős/Suen–Tarr/Huang–Sudakov/Ramanujan); `"two-variable universal logic"` `17` (top 5 unrelated).
- **`hexagonmath.org/api/v1/works` (`HTTP 200`):** `"two-variable transitive closure"` `0`; `"2612.26503"` `0`.
- **`mathdiscoveries.org/sitemap.xml` (`HTTP 200`):** `530` `<loc>` entries, `0` hits on `kieron/michalisz/transitive-closure/26503/two-var/csl-2012/396`.
- **`zenodo.org/api/records` (`HTTP 200`):** exact query `0`.
- **`api.datacite.org/dois` (`HTTP 200`):** exact query `0`.
- **`api.archives-ouvertes.fr/search/` (HAL, `HTTP 200`):** `0`.
- **`api.figshare.com/v2/articles/search` (`HTTP 200`):** `0`.
- **`api.github.com/search/issues` (`HTTP 200`):** `2/2` (`BoundlessResearch/OpenProblems` PR `#290` [fluted fragment w/ 2 transitive relations] & PR `#340` [guarded fragment w/ transitive guards and constants]) — both inspected via API and verified distinct. (`GH repos` hit `HTTP 403` rate limit; stopped immediately; G2 had `0` on `CSL.2012.396`.)

## 4. Fresh Web Searches (4 queries)
1. `"Two-Variable Universal Logic with Transitive Closure" OR "CSL.2012.396" "finite satisfiability"` — *CSL 2012* abstract only.
2. `"Kieroński" OR "Kieronski" "Michaliszyn" "finite satisfiability" "transitive closure" OR "TC[1]"` — no resolution of OQ3.
3. `"Charatonik" "Kieroński" "Mazowiecki" "deterministic transitive closure" ...` — confirms *CSL-LICS 2014* treats *deterministic* transitive closure (`DTC`), not general `TC[1]`.
4. `"2612.26503" OR "Two-Variable Logic with Transitivity and Transitive Closure" "Open Question 3" OR "finite satisfiability"` — answers OQ1 only (`FO^2[E, E^*]` undecidable).

## 5. Disclosed Residuals
- **Unread paywalled / non-OA citing papers (screened by title/abstract/web):** `Charatonik–Kieroński–Mazowiecki` (*CSL-LICS 2014*, `DTC` only), `Michaliszyn–Otop–Witkowski` (*FI 2018*), `Charatonik–Witkowski` (*LICS'13*/*ToCL'16*, counting+trees), `Kieroński–Michaliszyn–Pratt-Hartmann–Tendera` (*LICS'12*, equivalence closure), `Mazowiecki` (2015 thesis), `Kuusisto` (*JLLI'15*, `arXiv:1310.3032`, double team semantics), `Bednarczyk–Kojelis–Pratt-Hartmann` (*ICALP'23*, adjacent fragment).
- **`GH repos` search `HTTP 403`** (stopped immediately; G2 had `0`); `LTS` fuzzy tail (`17`); **`DBLP` PoW** skipped.
