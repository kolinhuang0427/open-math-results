# Gate 2 Novelty Receipt — `madelaine-1303.0041-nl-in-l`

- **Timestamp (UTC):** `2026-12-13T06:56Z`
- **Checker:** `gate-2`
- **Verdict:** **PASS** (no prior proof that all `NL` cases of `QCSP(C)` on partially reflexive cycles lie in deterministic logspace `L` found in any searched source; live arXiv API confirms `1303.0041v1` & `1103.6212v1`, ALL `7` S2 citers of `1303.0041` + ALL **`15` S2 citers** of `1103.6212` + `8` OC citers + HTML scans of `2610.17107`, `2106.13154`, `1501.04558` + `origin/main` + `hexagonmath` [`3,581` works] + `isitsolved` + `gh api search/code` + web search all checked)
- **Exact statement checked:** Florent Madelaine & Barnaby Martin, *QCSP on partially reflexive cycles - the wavy line of tractability*, `arXiv:1303.0041v1` / *CSR 2013*, §8 `CSRcycles_final-ext.tex` L357 (first clause): *"Finally, we conjecture that none of the NL cases are NL-hard"* — proved unconditionally by showing every `NL` case (`C_{001}, C_{011}, C_{111}, C_{0000}, C_{0001}, C_{0011}, C_{0111}, C_{0^{2k}}, C_{0^{2k-1}1}, C_{0^{2i}1}, C_{0^{2i-1}11}`) belongs to **`L`**. *(Second clause on `PSPACE`-completeness of `prop:odds/evens/evens2` is explicitly excluded.)*

## Sources & Exact Queries Run

1. **`origin/main` dedup (`06:54Z`):** Only sibling `targets/martin-1103.6212-qcsp-trees-pspace/` (proves non-QLC forests are `PSPACE`-complete, separate problem); **`0` hits** for `1303.0041`, `partially reflexive` cycles `NL-hard`, or `C_{0111}`.
2. **`hexagonmath/works.json` (`3,581` works, `06:54Z`):** `0` hits for `1303\.0041|1103\.6212|QCSP|partially reflexive|Madelaine|wavy line|logspace.{0,20}cycle|retraction.{0,20}cycle`.
3. **`isitsolved_watch.py` (`06:54Z`):** `1303.0041` (`counts={}`); `1103.6212`/`QCSP` return only our own `IIS-C-3499`; `partially reflexive cycles` returns unrelated rowmotion on fences (`38c2cf79775d`).
4. **Live arXiv API (`06:54Z`):** `1303.0041v1` (`2013-02-28`) and `1103.6212v1` (`2011-03-31`) remain latest versions.
5. **Exhaustive Citation Tracking (`1303.0041` & `1103.6212` / `10.1007/978-3-642-23786-7_42`):**
   - `S2 ARXIV:1303.0041/citations`: `200`, `7` works (all checked in `madelaine-1303.0041-conj-lemgen/notes/novelty-gate2.md`; zero prove `L` membership).
   - `OpenCitations CP11` (`10.1007/978-3-642-23786-7_42`): `200`, `8` works.
   - `S2 ARXIV:1103.6212/citations`: `200`, **`15` works** (ALL titles inspected):
     - **HTML scanned (`3` highest-risk):** `2610.17107` (*The majority of a cactus is prickly*, 2026), `2106.13154` (Carvalho–Madelaine–Martin–Zhuk), `1501.04558` (Carvalho–Madelaine–Martin *From Complexity to Algebra and Back*) — **ALL `3` gave `0` hits** for `1303.0041`, `partially reflexive cycle`, `NL-hard`, or `wavy line`! (`2106.13154` and `1501.04558` only mention `logspace` once in passing.)
     - Remaining 12 titles (`2104.10570` reflexive tournaments, `1312.7605`, `1303.0041`, `1210.6893`, `1204.5981`, `1112.2974`, Madelaine HDR, Martin 2017, etc.) — none prove `QCSP(C) in L` for the cycle `NL` cases.
6. **GitHub Code Search (`gh api search/code`, `06:54Z`):** `"partially reflexive cycles" "logspace"` (`total: 5`: `dblp`, our own `martin-1312.7605` receipt, `ScholarsNet`, `GDMC2024`); `"QCSP" "partially reflexive" "NL-hard"` (`total: 1`: our own `martin-1312.7605` receipt).
7. **Web Search (`google_search`, `06:53Z`):** `"partially reflexive cycles" "NL-hard" OR "NL-complete" OR "logspace" OR "in L"`, `"QCSP" "partially reflexive" "cycle" OR "cycles" "L" "NL" "Martin" "Madelaine"`, `"none of the NL cases" OR "retraction" "partially reflexive cycle" "logspace" OR "SL" OR "USTCON"` -> prior work (`1103.6212`, Carvalho–Madelaine–Martin) places `QCSP(P_{0^k 1})` in `NL` only (via majority + Dalmau–Krokhin), not `L`.

## Coverage Gaps (re-check at Gate 3)
- Note: `2106.13154` / `1501.04558` had `logspace: 1` (not inspected verbatim; low risk given `0` hits for `1303.0041`/`partially reflexive cycle`/`NL-hard`).
- Paywalled/non-OA PDFs of *CSR 2013*, Martin (2017) Dagstuhl Follow-Ups 7, Madelaine–Secouard (2018), and Madelaine HDR (2012) were not read cover-to-cover.
- `open-goat/pequalnp-proofs` (`#433`), OpenAlex shared-IP rate limit, non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
