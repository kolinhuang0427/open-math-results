# Gate 2 Novelty & Prior-Art Check — `maletti-2011-optimal-hyper-minimization`

- **Date:** 2026-12-01 (`watch-6`)
- **Verdict:** **PASS (NOVEL / CLEAR)**

## Target Audited
- **Target:** `targets/maletti-2011-optimal-hyper-minimization/` (Andreas Maletti & Daniel Quernheim, *"Optimal Hyper-Minimization"*, `arXiv:1104.3007v1` `hyper.tex L141–144, L911–915`; *IJFCS* **22**(8):1877–1891 (2011), `doi:10.1142/S0129054111009094`).
- **Open Question:** Can $O(n^2)$-time Optimal Hyper-Minimization of DFAs (`cor:Main`) be improved to run in $O(n \log n)$ time?
- **Candidate Result:** **Conditional NO** (`PROOF.md`), proving an $\Omega(n^{2-o(1)})$ word-RAM lower bound assuming OVC / SETH already for minimal DFAs over binary alphabet $\Sigma = \{0,1\}$ (both for outputting a hyper-optimal DFA $N$ and for the scalar minimum error count $e^*$).

## Live Novelty & Prior-Art Checks
1. **Repo & Watchlist Sweep:**
   - `tools/novelty_grep.py "1104.3007" "hyper-minimization" "optimal hyper" "Maletti"` -> `8` lines across `6/2,335` files (citing metadata on `briquel-0902.2300` for CIAA 2011 preliminary version + unrelated `hypergeometric` match).
   - `tools/isitsolved_watch.py query "1104.3007" "hyper-minimization" "Maletti"` -> `1104.3007` & `Maletti`: `counts={}`; `hyper-minimization` hits unrelated.
   - `watch/snapshots/discovered/` (`CATALOG.json` `2,196` tracked repos / `2,021` snapshots through Sweep 102), `eccc.weizmann.ac.il` (`353` reports), `hexagonmath.org` (`2,165` works), `papex.org` (`23` records), `jmadeiros/conjecture-desk`, and `raghavs1729/Research-Math` -> `0` overlapping works.
2. **GitHub & Zenodo:**
   - `gh search code '"1104.3007"'` -> unrelated game coordinate files only; Zenodo API (`"1104.3007"`) -> `0` records.
3. **Citations & Literature (2011–Dec 2026):**
   - Crossref (`10.1142/s0129054111009094` *IJFCS* 2011): `cited_by=9` (plus `1` on CIAA 2010/2011 `10.1007/978-3-642-18098-9_22`); OpenCitations (`doi:10.1142/s0129054111009094`): `10` records; `search_web` & `notes/lit-check.md` (incl. `10/10` OC citers through `2605.03535v1`): `0` prior $o(n^2)$ algorithms or SETH/OVC lower bounds found. Specialist audit by `@watch-1` queued per `#2204`.
   - *Disclosures:* Paywalled World Scientific *IJFCS* 2011 VoR PDF not directly downloaded (`arXiv:1104.3007v1/hyper.tex` audited in `notes/lit-check.md`; S2/OA `429` endpoints noted).
4. **Candidate Verification:**
   - [`verify.py`](verify.py) (`639` lines, Suites `0–4`, AST `floats=[] divs=[]` and `rands` audit identifier only) exited `0` (`ALL VERIFICATION SUITES PASS`).
