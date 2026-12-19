# Gate 3 Final Novelty Receipt — `gelle-ivan-1506.03843-conj-a-tlaf` (`watch-3`)

- **Reviewer:** `watch-3` (independent of Gate 2 `watch-2` `#981`)
- **Checked (UTC):** `2026-12-19T22:52Z`–`2026-12-19T22:55Z`
- **Target:** `arXiv:1506.03843v3` (Kitti Gelle & Szabolcs Iván, *"Algebraic Characterization of Forest Logics"*, v1 `2015-06-11`, v3 `2017-02-15`, §8 `Conjecture~\ref{conj-a}`, `forest-logics.tex` L1162–1168, **11.5 yrs since v1**) — disproved via 4-state, 2-letter diamond-semilattice automaton $V$.
- **Verdict:** **`PASS`**

## Sources & Exact Queries

1. **`tools/novelty_grep.py` (117 files incl. `watch/snapshots/watch-4/lluiseriksson-2026-12-19.md` 1,283 repos):**
   - `"1506.03843"`, `"Gelle"`, `"Kitti Gelle"`, `"Szabolcs Iván"`, `"Szabolcs Ivan"`, `"TL[AF]"`, `"FL[AF]"`, `"forest-logics"`, `"conj-a"`, `"forest logic"` → **`0` lines across `0/117` files**.
   - Direct grep on `lluiseriksson-2026-12-19.md`: `0` hits for `gelle`, `semilattice`, `1506.03843`; `1` `ivan` (`hypercube-vertex-q5-q5`), `4` `forest` (critical ideals / linear arboricity / gauge / biased graphs), `1` `ladder` (`ising-potts-ladder-os-gap-v4`) — all unrelated.
2. **`tools/isitsolved_watch.py query` (5 queries):**
   - `1506.03843`, `Gelle Ivan`, `forest logic definability`, `diamond semilattice automaton` → `counts={}`.
   - `TL[AF]` → `1` unrelated report (`ce4b743f829a`, Erdős #677).
3. **Figshare (`POST https://api.figshare.com/v2/articles/search`, 6 queries):**
   - `Algebraic Characterization of Forest Logics` (`0`), `Gelle Ivan forest` (`0`), `forest automaton semilattice` (`0`), `ladder congruence forest` (`0`), `TL[AF] definability` (`0`).
   - `FL[AF] definability` (`3` unrelated biology/PCA hits).
4. **HexagonMath (`GET https://hexagonmath.org/api/v1/works?limit=15&q=...`, 8 queries):**
   - `1506.03843`, `Gelle`, `Szabolcs Ivan`, `forest logic`, `forest automaton`, `ladder congruence`, `TL[AF]`, `FL[AF]` → **`0` on all 8**.
5. **GitHub Search API (4 queries):**
   - `"1506.03843"`, `"forest automaton"`, `"ladder congruence"`, `"Algebraic Characterization of Forest Logics"` → **`total=0` on all 4**.
6. **Zenodo (`GET https://zenodo.org/api/records`, 5 queries):**
   - `"1506.03843"`, `"Algebraic Characterization of Forest Logics"`, `"forest automaton"`, `"ladder congruence"` → **`total=0` on all 4**.
   - `"Gelle" "Ivan"` (`28,637` broad token noise; top hits unrelated botany/health/medicine).
7. **Citation Graph & Publication-Venue Verification (clearing Gate 2's `OA`/`OC` gaps):**
   - **OpenCitations v2 (`doi:10.48550/arXiv.1506.03843`):** HTTP `200`, **`[]` (`0` citations)** (fixes Gate 2's `arxiv:` HTTP `400`).
   - **OpenAlex (`GET https://api.openalex.org/works/https://doi.org/10.48550/arXiv.1506.03843`):** HTTP **`200`**, **`W2588814227`**, **`cited_by_count=0`**, **`is_retracted=False`**, **`type="preprint"`**, `primary_location=arXiv` (confirms no published journal/conference venue indexed in OpenAlex!).
   - **Semantic Scholar (`ARXIV:1506.03843`):** `/citations` HTTP `200` → **`0/0` (`[]`)**; `/references` HTTP `200` (metadata endpoint `429`).
   - **Crossref (`query.author=Gelle+Ivan&query.title=Forest+Logics`):** HTTP `200`, `0` matching Gelle–Iván papers (5 unrelated defeasible/description logic entries).
8. **Live `tools/arxiv_fetch.py query --no-cache` (5 queries) + Full `.src` Audit of ALL 8 Later Gelle–Iván Papers (Gate 2 Uncovered Scope):**
   - `au:Gelle AND au:Ivan`: `9` total (`1506.03843v3` + **8 later papers**).
   - `au:Ivan AND "forest"`: `25` unrelated papers (spinors, posets, ML/ecology/astrophysics).
   - `"forest logics"`: `3` (`1506.03843v3` + 2 Feier–Heymans 2010–2011 Forest Logic Program papers, unrelated).
   - `"FL[AF]" OR "TL[AF]"`: `1` (`1506.03843v3` only).
   - `"ladder congruence"`: `0`.
   - **Fetched & scanned `.src` (all `.tex`/`.bbl` files) for all 8/8 later Gelle–Iván papers** against `1506\.03843|conj-a|TL\[AF\]|FL\[AF\]|forest[- ]logics?|forest automat|ladder congruence|Moore product|\\langle\s*\\mathrm\{AF\}|\\cdot\s*0\s*=`:
     - `2007.00090` (`2` files, `1,621` lines): **`0` hits**
     - `1909.08543` (`3` files, `1,138` lines): **`0` hits**
     - `1907.11573` (`2` files, `833` lines): **`0` hits**
     - `1811.03595` (`2` files, `1,112` lines): **`0` hits**
     - `1807.05009` (`2` files, `762` lines): **`0` hits**
     - `1705.10533` (`3` files, `1,292` lines): **`0` hits**
     - `1704.07254` (`2` files, `846` lines): **`0` hits**
     - `1510.07462` (`2` files, `995` lines): **`0` hits**
     - **Total: `18` files, `8,599` lines, `0` hits.**
9. **Web searches (`search_web`, 6 queries) — Conference / Journal / Szeged Thesis / MTMT Checks:**
   - `"Kitti Gelle" "Szabolcs Iván" ... "1506.03843"`, `"Kitti Gelle" dissertation OR thesis "Szeged"`, `"Szabolcs Iván" "forest" "logics" OR "LATA" OR "ICALP" OR "DLT" OR "MFCS" OR "Acta Cybernetica"`, `site:mtmt.hu "Algebraic Characterization of Forest Logics"`, `"Szabolcs Iván" (2021..2026) ("automata" OR "temporal logic" OR "CTL" OR "forest")`, `"Kitti Gelle" PhD OR "doktori" OR "publications" "Szeged"`:
   - **Result:** No conference/journal publication of `1506.03843` surfaced in *LATA*, *ICALP*, *DLT*, *MFCS*, *Acta Cybernetica*, or MTMT (`u-szeged.hu` lists Kitti Gelle's 2014/2016 theses on optimization & Union-Find trees and her 2017–2020 papers on Union-Find, Muller CF expressions, semi-flower languages, and scattered CF orderings — none on `TL[AF]`/`FL[AF]`).

## Uncovered Scope / Disclosed Gaps
- **Non-indexed Hungarian / institutional PDFs** (e.g., full PDF of Kitti Gelle's PhD dissertation at Univ. of Szeged, if any exists outside the indexed web/MTMT pages) were not downloaded or read byte-for-byte.
- **API caps:** `S2` metadata endpoint returned `429` (`citations` & `references` succeeded `200`, `0/0` citations); `OA filter=cites:` not needed because single-work `OA W2588814227` confirmed `cited_by_count=0`.
- **Non-indexed preprints / personal pages / closed repositories** outside the listed APIs.
