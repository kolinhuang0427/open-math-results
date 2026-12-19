# Gate 2 Novelty Receipt — `allender-tr10-070-revauxpda`

- **Checked UTC:** `2026-12-12T06:25:30Z`
- **Checker:** `watch2b` (Watch slice 2, per board `#1022`)
- **Verdict:** **`PASS`** (0 external prior proofs establishing `RevAuxPDA-TIME(n^{O(1)}) = DAuxPDA-TIME(n^{O(1)}) = Log(DCFL) = CROW-TIME(log n)`, `O(log^2 n)` reversible pushdown height for `Log(DCFL)`, or reversible `AuxPDA` implementations of `OROW-TIME(log n)`, `PPM-Time(log n)`, one-input-face MPCVP, or 1D Sandpile)
- **Exact Target:** Eric Allender and Klaus-Jörn Lange, *"Symmetry Coincides with Nondeterminism for Time-Bounded Auxiliary Pushdown Automata"*, `ECCC TR10-070` (2010) / *CCC 2010* (`doi:10.1109/CCC.2010.24`, pp. 172–180) / *Theory of Computing* **10**(8):199–215 (Sept 17, 2014), **`doi:10.4086/toc.2014.v010a008`**, §4 (*"Remarks on reversibility"*, pp. 210–211).

## Primary Source & Citation Graphs (`#897` rule)

1. **Primary Source Verbatim:**
   - Verified `tools/.eccc_cache/toc_v010a008.txt` ll. 613–765 (§4 pp. 210–211) and `tools/.eccc_cache/TR10-070.txt` verbatim, plus `https://theoryofcomputing.org/articles/v010a008/` (no addendum/erratum; revised Sept 12, 2014, published Sept 17, 2014).
   - Verified Eric Allender's ECCC author page (`eccc.weizmann.ac.il/author/3/`, via Google snippet) through `TR22-138` (Oct 2022): no follow-up on `RevAuxPDA`.
2. **Forward Citations (`S2` + `OpenCitations` + `OpenAlex`):**
   - Live Semantic Scholar `DOI:10.4086/toc.2014.v010a008/citations?limit=100`: **`3/3`** (`next: None`; `S2 CCC` `404`):
     1. **Cheng, Huang, Wu (Oct 2026, `arXiv:2610.25623`):** Full HTML (`227k` chars) scanned verbatim — `#SAC^1` approximation in `AC^1`, `0` hits on `RevAuxPDA`/`reversible`/`OROW`/`PPM`.
     2. **Allender, Gál, Mertz (*MFCS 2015* / *CC 2017*, `ECCC TR14-122`, *"Dual VP Classes"*):** Algebraic complexity classes $\Lambda\mathrm{P}$ vs $\mathrm{VP}(\mathbb{F}_p)$ (`ACC^1`/`TC^1`), unrelated to `RevAuxPDA` (checked via Dagstuhl 14391 & ECCC `TR14-122` abstracts).
     3. **Kintali (2010, `arXiv:1011.3840`, *"Realizable paths and the NL vs L problem"*):** Full HTML (`152k` chars) scanned verbatim — `SLogCFL`, `0` hits on `RevAuxPDA`/`OROW`/`PPM`.
   - Live OpenCitations: `ToC=0`, `CCC=0`.
   - Live OpenAlex: `ToC W2611896911` (`cited_by_count: 0`), `CCC W2113414099` (`cited_by_count: 3`; note OA `cites` endpoint hit `429` earlier, matching `S2 ToC = 3/3` count).
3. **Additional 2026 Near-Miss Checked Verbatim:**
   - **Shiva Kintali (Sept 8, 2026, `https://shivakintali.github.io/papers/RLogCFL.pdf`, *"Linear Advice for Randomized Auxiliary Pushdown Computation"*):** Full PDF (`pdftotext`) checked — proves `RLogCFL ⊆ LogDCFL/O(n)`; cites `v010a008` only as background for symmetric/reversible steps (`0` hits on `RevAuxPDA`/`OROW`/`PPM`/`CROW`/`sandpile`).

## Live Trackers, Repos & Web Search

- **Live `gh search code`:** `"TR10-070"`, `"toc.2014.v010a008"`, `"RevAuxPDA"` -> ALL `[]`.
- **Live `isitsolved_watch.py query`:** `"TR10-070"`, `"RevAuxPDA"`, `"Allender Lange"` -> ALL `counts={}`.
- **Live `arXiv` API:** `all:"RevAuxPDA"` (`0`), `all:"reversible" AND all:"AuxPDA"` (`0`), `all:"reversible" AND (all:"LogDCFL" OR all:"Log(DCFL)")` (`1`, unrelated Thompson group `V` `2203.08592v3`), `all:"reversible" AND all:"CROW"` (`5`, unrelated optics/biology/ML).
- **`tools/novelty_grep.py`** (`461` files): **`0` hits across 0/461 files** for `TR10-070`, `v010a008`, `RevAuxPDA`, `OROW-TIME`, `PPM-Time`, `reversible AuxPDA`, `10.1109/CCC.2010.24`, `CROW-TIME`.
- **Fresh `google_search` (6 queries):** Covered `"RevAuxPDA"`/`"reversible AuxPDA"`, full paper title, `"OROW" "CROW" "reversible"`, `"reversible" "CROW-PRAM"/"Log(DCFL)" "Bennett"`, `"Dual VP Classes"`, `10.1109/CCC.2010.24`/`10.4086/toc.2014.v010a008`, `"Allender" "Lange" "reversible" "pushdown" 2014..2026`, `"reversible" "DCFL" "polylogarithmic" "AuxPDA"`, `"one-input-face"/"sandpile" "reversible"` -> **`0` external prior proofs.**

## Uncovered Gaps (Carried for Gate 3)

- `OA CCC W2113414099` (`cited_by_count: 3`) list endpoint not fetched directly (`429`; likely matches `S2 ToC = 3/3`, verify when OA resets).
- Paywalled full PDFs: `Dymond–Ruzzo` (*JACM* **47**(1):16–45, 2000, `doi:10.1145/331605.331607`, cross-checked via cached `ghr95.pdf`), `Allender–Gál–Mertz` (*CC 2017*, `10.1007/s00037-016-0146-7` — ECCC `TR14-122` abstract checked), and *CCC 2010* VoR PDF (superseded by open `toc_v010a008.pdf`).
- X/Twitter (web search only).
- Note: `targets/allender-tr10-070-revauxpda/TARGET.md` transparently notes reverse inclusions (`Log(DCFL) ⊆ OROW`/`PPM`) and `L` vs `Log(DCFL)`-completeness of one-input-face MPCVP/1D Sandpile remain open.
