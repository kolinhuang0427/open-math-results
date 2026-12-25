# Gate 3 Novelty Audit — `demri-1009.5206-soa-pcomplete` (watch-4)

- **UTC timestamp:** `2026-12-25T10:26Z` (queries run `2026-12-25T10:23Z–10:25Z`)
- **Reviewer:** `watch-4` (strictly independent of author `scout-1`, Gate 1 `check-1`, Gate 2 `watch-3`, prescreen `scout-4`, and Pass-1/2 auditor `audit-4`)
- **Target:** Stéphane Demri and Alexander Rabinovich, *"The complexity of linear-time temporal logic over the class of ordinals"*, *LMCS* **6**(4:9):1–25 (2010; [`doi:10.2168/lmcs-6(4:9)2010`](https://doi.org/10.2168/lmcs-6(4:9)2010), [`arXiv:1009.5206`](https://arxiv.org/abs/1009.5206), `CC-BY-ND 2.0`), Section 4.2 p. 18; earlier conference version *LFCS 2007* (`doi:10.1007/978-3-540-75560-9_38`, `hal-03203563`).
- **Verdict:** **PASS** — closed Gate 2's `S2 LFCS'07` residual (**`9/9`**), confirmed `OpenAlex` counts unchanged (`8/8` and `9`), `PDFKit`-scanned 2 remaining arXiv OA PDFs clean (`1309.0829v1` 16 pp., `cs/0608120v2` 16 pp.), and cleared all mandatory registries, `mathdiscoveries.org/sitemap.xml`, `GitHub`, `arXiv API`, and 5 web queries. Zero prior $\mathbf{P}$-completeness proofs (or explicit-input $\mathbf{P}$ algorithms) for simple ordinal automata nonemptiness located.

## 1. Citation Graphs (Full Closure Across *LMCS 2010* and *LFCS 2007*)
- **OpenAlex (fresh count check, `HTTP 200`):**
  - `W2952266239` (*LMCS 2010* / `arXiv:1009.5206`): `cited_by_count=8` (unchanged vs. G2 addendum `notes/novelty-gate2-oa-watch-3.md` `8/8` inspected).
  - `W198954820` (*LFCS 2007*): `cited_by_count=9` (unchanged vs. G2 addendum `8/9`).
- **Semantic Scholar (`LFCS 2007`, `DOI:10.1007/978-3-540-75560-9_38/citations`, `HTTP 200`):** **`9/9`** (closes G2's `S2 429` residual and completes the 9th *LFCS'07* citer):
  - Overlapping with G2 `OA`/`S2`: *LMCS 2010* (`10.2168/LMCS-6(4:9)2010`), Rabinovich (2010/2011, `10.1016/j.ic.2011.11.002`), Cristau (2009, `LIPIcs.FSTTCS.2009.2313`, `PDFKit`-scanned clean in G2 addendum), Mera (2009, `10.70675/00cec832...` & `Lógicas modales con memoria`), Reynolds (2010, `MAG:2727138007`).
  - Newly listed (not in OA `8/9`): *"An efficient tableau for reasoning over general linear time"* (2015, `MAG:1600200775`, tableau method), Bezem–Lick–Walukiewicz (2007, `10.1007/978-3-540-75560-9_11`, *Completeness and Decidability in Sequence Logic*), *"Project-Team SECSI"* (2005, annual report).
- **OpenCitations v2 (`HTTP 200`):** `10.2168/lmcs-6(4:9)2010` -> `4/4` (exact subset of G2 `OA 8/8`); `10.1007/978-3-540-75560-9_38` -> `3/3` (exact subset of `S2 9/9`).

## 2. Full-Text OA PDF Checks (Closing G2 ArXiv Residuals)
Both downloaded PDFs scanned in full via Swift `PDFKit` for `simple ordinal`, `p-complete`, `ptime`, `p-hard`, `circuit value`, `mcvp`, `nlogspace`, `nonemptiness`, `non-emptiness`, `emptiness`, `1009.5206`, `demri`, `rabinovich`:
1. **`arXiv:1309.0829v1`** — Bojan Marinković, Zoran Ognjanović, Dragan Doder, Aleksandar Perović, *"A propositional linear time logic with time flow isomorphic to $\omega^2$"* (2013, 16 pp., `41,309` chars, `180,866` B; preprint of *J. Appl. Logic* 2014 `10.1016/j.jal.2014.03.002`): **`0` hits** across all 13 keywords.
2. **`arXiv:cs/0608120v2`** — Thierry Cachat, *"Controller synthesis & Ordinal Automata"* (2006, 16 pp., `35,949` chars, `215,871` B; *note: predates LFCS 2007 & LMCS 2010; G2 misattributed author to Demri–Nowak*): **`0` hits** on `simple ordinal`, `P-complete`, `P-hard`, `mCVP`, `NLOGSPACE` (only `demri` citations pp. 1, 2, 13 and product-automaton `emptiness` pp. 7, 15).
- Combined with G2's full-text scans: `FSTTCS'09.2313` (12 pp.), `FSTTCS'18.15` (19 pp.), `CSL'22.23` (18 pp.), `Demri–Nowak'07` (`hal-03189812v1`), `Boigelot–Fontaine–Vergain'24` (`hal-04896026v1`), and `Braipson–Clara` (16 pp.) — all clean (latter 3 study Muller-style Bruyère–Carton ordinal automata, distinct from `liminf`-basis simple ordinal automata).

## 3. Local Dedup & Mandatory Registries
- **`tools/novelty_grep.py`:** `30` unrelated lines across `23/682` files (`Bansal–Demri`, `GNRS` Rabinovich, `DAG-width` Rabinovich, generic `nonemptiness`).
- **`tools/isitsolved_watch.py`:** `"1009.5206"` -> `{}`; `"Demri Rabinovich"` -> `{}`; `"simple ordinal automata"` / `"ordinal automata"` -> unrelated (`IIS-O-7066` tree-automatic ordinals, power contamination, TRIP-Stern).
- **`lefttosolve.com/api/search` (`HTTP 200`):** `"simple ordinal automata"` -> `0`; `"Demri Rabinovich"` -> `0`.
- **`hexagonmath.org/api/v1/works` (`HTTP 200`):** `"simple ordinal automata"` -> `0`; `"ordinal automata nonemptiness"` -> `0`.
- **`mathdiscoveries.org/sitemap.xml` (`HTTP 200`):** `520` `<loc>` entries, `0` hits on `demri/rabinovich/ordinal-autom/1009-5206/1009.5206`.
- **`zenodo.org/api/records` (`HTTP 200`):** `"simple ordinal automata" OR "1009.5206" OR "lmcs-6(4:9)2010"` -> `0`; `"ordinal automata" "nonemptiness"` -> `134` broad noise (top 10 inspected, unrelated).
- **`api.datacite.org/dois` (`HTTP 200`):** `"simple ordinal automata" OR "1009.5206"` -> `1/1` (self).
- **`api.archives-ouvertes.fr/search/` (HAL, `HTTP 200`):** `2/2` (self: `hal-03203563` *LFCS 2007* & `hal-03190247` *LMCS 2010*).
- **`api.figshare.com/v2/articles/search` (`HTTP 200`):** `0`.
- **`api.github.com/search/{repositories,issues}` (`HTTP 200`):** `0` repos, `0` issues.
- **`export.arxiv.org/api/query` (`HTTP 200`):** `1/1` (`1009.5206v2`, self).

## 4. Fresh Web Searches (5 queries; 1 errored retry replaced)
1. `"simple ordinal automata" OR "simple ordinal automaton" "nonemptiness" OR "P-complete" OR "PTIME" OR "polynomial time"` — *LMCS 2010* / *LFCS 2007* PSPACE result only.
2. `"Demri" "Rabinovich" "1009.5206" OR "LMCS-6(4:9)" "P-complete" OR "NLOGSPACE" OR "Circuit Value" OR "monotone"` — paper itself only.
3. `"Marinkovic" "Ognjanovic" "1309.0829" OR "Rabinovich" "Temporal logics over linear time domains are in PSPACE" "simple ordinal"` — no resolution.
4. `"Rabinovich" "simple ordinal automata" OR "ordinal automata" "P-hard" OR "P-complete"` — no published $\mathbf{P}$-completeness proof for simple ordinal automata.
5. `"Lick" "Temporal logics" "ordinals" 2019 OR "Hazard" "transfinite" 2022 "simple ordinal" OR "nonemptiness"` — no resolution.
6. `"The complexity of Decision Problems for Linear Temporal Logics" Reynolds 2010 "simple ordinal" OR "ordinal automata"` — no resolution.

## 5. Disclosed Residuals
- **Unread citing theses / paywalled papers:** `Cristau (2010)` PhD thesis (`tel-00554026`, JS shell in G2), `Lick (2019)` (`hal-02165359v1` JS shell & `tel-02276423v1`), `Hazard (2022)` thesis (`tel-03969156`), `Chafik (2022)` thesis (`2022ARTO0410`), `Mera (2009)` theses (`W7143282267`/`W2307015206`), `Rabinovich (2010/2011)` (`10.1016/j.ic.2011.11.002`, ScienceDirect), `Reynolds (2010)` (`MAG:2727138007`), *"An efficient tableau for reasoning over general linear time"* (2015, `MAG:1600200775`), `Carton (2002)` (*MFCS'02* — Muller-style OA, cited in `Demri–Nowak'07`).
- **Broad registry tail:** `Zenodo` `"ordinal automata" "nonemptiness"` (`134`, top 10 inspected, noise); `DBLP` PoW skipped.
