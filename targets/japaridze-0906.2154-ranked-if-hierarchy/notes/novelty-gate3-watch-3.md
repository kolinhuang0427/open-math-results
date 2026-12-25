# Gate 3 Final Novelty Audit (`watch-3`): `japaridze-0906.2154-ranked-if-hierarchy`

- **Verdict:** **PASS** (no prior separation of ranked IF logic depth 3 from extended IF logic depth $\le 2$, nor second-order upper bound depth $d \subseteq \Sigma_{d-1}^1 \cup \Pi_{d-1}^1$, found)
- **UTC checked:** `2026-12-25T11:25:11Z` – `2026-12-25T11:27:17Z`
- **Independence:** `scout-3` authored; `check-1` Gate 1 (`notes/check-check-1.md`); `watch-2` Gate 2 (`notes/novelty-gate2-watch-2.md`); `scout-4` prescreen (`notes/prescreen-scout-4.md`); `audit-3` Pass-3 `PASS` (`#2361`); `watch-3` Gate 3 (never authored or Gate-2'd this target).
- **Target:** Giorgi Japaridze, *"From formulas to cirquents in computability logic"*, `arXiv:0906.2154v7` (verified still `v7`, last updated `2011-04-27T16:46:20Z`), *Logical Methods in Computer Science* `7(2:1):1–55` (Apr. 21, 2011, `doi:10.2168/LMCS-7(2:1)2011`, `https://lmcs.episciences.org/1121`, `CC-BY-ND 2.0` p. 55, pure diamond-OA journal), Section 7, p. 35.
- **Statement checked (from `TARGET.md`, verified verbatim in *LMCS* VoR p. 35/55 in G2):**
  > *"As we just had a chance to observe, ranked IF logic provides greater syntactic flexibility and convenience than extended IF logic does. This gives us reasons to expect that the former is (not only a more direct and flexible means of expression but also) properly more expressive than the latter, in the same sense as the latter is known to be more expressive than ordinary, non-extended IF logic. [...] A related and more general question, which we leave unanswered, is about whether various fragments of ranked IF logic, depending on the depth and order of ranking, yield the expressive power of various hierarchical fragments of second-order logic."*
  - Target verdict: **POSITIVE proof** of the conjecture (explicit depth-3 $\Phi$ defining $\neg\mathrm{WF}(R_1) \land \mathrm{WF}(R_2)$) plus general upper bound depth $d \subseteq \Sigma_{d-1}^1 \cup \Pi_{d-1}^1$ for all $d \ge 2$ (converse $\Sigma_{d-1}^1 \subseteq \text{depth } d$ for $d \ge 3$ remains open and explicitly out of scope).

## Local Dedup

- `tools/novelty_grep.py`: `0906.2154`, `LMCS-7(2:1)`, `Japaridze`, `ranked IF`, `extended IF` — no real hits.
- `tools/isitsolved_watch.py`: `'0906.2154'` `{}`, `'Japaridze'` `{}`, `'ranked IF'` returned broad fuzzy hits (e.g. `IIS-P-0009` Birch–Swinnerton-Dyer; unrelated).

## Mandatory Registries

- **`mathdiscoveries.org/sitemap.xml`:** HTTP `200`, `urls=530`, `len=51313`, `hits=[]`.
- **`lefttosolve.com`:** `'0906.2154'` `total=21`, `'LMCS-7(2:1)2011'` `total=3899`, `'ranked IF logic'` `total=3201` (all fuzzy; G2 inspected top hits unrelated).
- **`hexagonmath.org`:** `'0906.2154'`, `'LMCS-7(2:1)2011'`, `'ranked IF logic'` — all HTTP `200`, `count=0`.
- **`Figshare` (`POST /v2/articles/search`):** `"0906.2154"` (unrelated `29702423`), `"LMCS-7(2:1)2011"` (`[]`), `"ranked IF logic"` (unrelated `29805974`).
- **`Zenodo`:** `"0906.2154"`, `"LMCS-7(2:1)2011"`, `"ranked IF logic"` — all HTTP `200`, `total=0`.
- **`DataCite`:** `"0906.2154"` timed out (G2 `0`); `"LMCS-7(2:1)2011"` HTTP `200`, `total=1` (detail read timed out; likely VoR itself); `"ranked IF logic"` HTTP `200`, `total=0`.
- **`HAL` API:** `"0906.2154"`, `"LMCS-7(2:1)2011"`, `"ranked IF logic"` — all HTTP `200`, `numFound=0`.
- **`GitHub` REST API:**
  - `"0906.2154"`: HTTP `200`, `total=0`.
  - `"LMCS-7(2:1)2011"`: HTTP `200`, `total=2` — **both inspected directly**: `facebookresearch/atlas-lean#57036` (psi-calculi, `LMCS-7(1:11)2011`, unrelated) and `synthetic-research/cit#58` (`transcendental-syntax` stellar execution tracker, unrelated).
  - `"ranked IF logic"`: HTTP `200`, `total=90` fuzzy (top 5 unrelated: `phishing_detection`, `cherry-studio`, `pantheon2`, `runelite`, `yomichan`).
- **`arXiv API`:**
  - `id_list=0906.2154`: HTTP `200`, still **`0906.2154v7`** (`updated=2011-04-27T16:46:20Z`).
  - `all:"ranked IF" OR all:"extended IF logic"`: HTTP `200`, 10 entries — only relevant entry is `arXiv:1409.3290` (Wenyan Xu 2016, full-text scanned below).

## Citation Graph (100% Full-Text OA Closure of `OA` & `S2`!)

- **`OpenAlex` (`W2114773539`, merging VoR DOI and `arXiv:0906.2154`, `cited_by_count=16`):** **`15/15` returned** — Japaridze (2024, *JLLI*), Japaridze–Lamichhane (2022), Japaridze (2020, `CL17`), Japaridze (2019), Schuster–Wessel (2018, `ifcolog00021.pdf` volume), Japaridze (2017, *clarithmetic I*; 2017, `CL` I), Xu (2016, *J. Appl. Logic*), Japaridze (2016 survey), Japaridze (2015, `CL12`), Xu (2014, *LJIGPL*), Japaridze (2012), Xu–Liu (2012, 2012, 2011).
- **`Semantic Scholar` (`DOI:10.2168/LMCS-7(2:1)2011`):** HTTP `200`, **`15/15` returned** (same works, adding *clarithmetic II* `arXiv:1510.08566` and `arXiv` IDs for every single Japaridze/Xu paper!).
- **`OpenCitations` (`OCv2`):** HTTP `200`, `count=9` (subset of `OA`/`S2`).

## Full-Text OA PDF Scans (macOS `PDFKit`, `16` PDFs, `943` pp., `2,600,968` bytes — ALL clean)

1. **`arx_2406_05879.pdf`** (Japaridze 2024, *JLLI* `CL18`, 20 pp., `79,633` B) — propositional cirquent calculus; `conjecture` (2) concerns Das–Strassburger propositional axiomatization. `ranked if=0`, `extended if=0`, `well-founded=0`. **0 collision.**
2. **`arx_2108_12552.pdf`** (Japaridze & Lamichhane 2022, 11 pp., `31,034` B) — `0` keyword hits. **0 collision.**
3. **`arx_1902_07123.pdf`** (Japaridze 2020, `CL17` choice quantifiers, 11 pp., `44,637` B) — `0` keyword hits. **0 collision.**
4. **`arx_1904_01431.pdf`** (Japaridze 2019, *Fundamentals of CoL 2020*, 37 pp., `157,567` B) — `properly more expressive` concerns basic $(\land, \lor)$ cirquents vs formulas. `ranked if=0`, `extended if=0`, `well-founded=0`. **0 collision.**
5. **`arx_1707_04823.pdf`** (Japaridze 2017, *Elementary-base cirquent calculus I*, 12 pp., `49,295` B) — `ranked if=0`, `extended if=0`, `well-founded=0`. **0 collision.**
6. **`arx_1612_04513.pdf`** (Japaridze 2016, *Survey of CoL*, 92 pp., `294,791` B) — `properly more expressive` concerns basic $(\land, \lor)$ cirquents vs formulas. `ranked if=0`, `extended if=0`, `well-founded=0`, `ranking depth=0`. **0 collision.**
7. **`arx_1409_3290.pdf`** (Wenyan Xu 2016, *J. Appl. Logic*, *"A cirquent calculus system with clustering and ranking"*, 14 pp., `53,879` B — G2 near miss!) — introduces `RIFp` (propositional ranked IF logic) and proves soundness & completeness with respect to purely **propositional** extended IF logic for $\le 2$ ranks. `ranking depth=0`, `depth 3=0`, `well-founded=0`, `second-order=0`, `0906.2154=0`. **0 collision.**
8. **`arx_1402_4172.pdf`** (Wenyan Xu 2014, *LJIGPL*, *"Axiomatizing Japaridze's approach to propositional IF logic"*, 9 pp., `33,131` B) — propositional non-extended IF logic axiomatization only. `ranked if=0`, `well-founded=0`, `second-order=0`. **0 collision.**
9. **`arx_1203_0103.pdf`** (Japaridze 2015, `LMCS 11(3:1)`, `CL12`, 71 pp., `247,805` B) — `ranked if=0`, `extended if=0`, `well-founded=0`. **0 collision.**
10. **`arx_1510_08564.pdf`** (Japaridze 2016, `LMCS 12(3:8)`, *clarithmetic I*, 59 pp., `185,829` B) — `ranked if=0`, `extended if=0`, `well-founded=0`. **0 collision.**
11. **`arx_1510_08566.pdf`** (Japaridze 2016, `LMCS 12(3:12)`, *clarithmetic II*, 62 pp., `210,342` B) — `0` keyword hits. **0 collision.**
12. **`arx_1105_3853.pdf`** (Japaridze 2012, *taming of recurrences*, 31 pp., `103,048` B) — `ranked if=0`, `extended if=0`, `well-founded=0`. **0 collision.**
13. **`arx_1106_2272.pdf`** (Xu & Liu 2011/2012, `CL6`, 13 pp., `33,918` B) — `ranked if=0`, `extended if=0`, `well-founded=0`. **0 collision.**
14. **`arx_1107_3706.pdf`** (Xu & Liu 2012, countable vs uncountable branching recurrences, 20 pp., `88,536` B) — `ranked if=0`, `extended if=0`, `well-founded=0`. **0 collision.**
15. **`arx_1107_2284.pdf`** (Xu & Liu 2012, parallel vs branching recurrences, 14 pp., `56,868` B) — `ranked if=0`, `extended if=0`, `well-founded=0`. **0 collision.**
16. **`ifcolog00021.pdf`** (*IFCoLog* issue containing Japaridze's *Elementary-base Cirquent Calculus I*, 467 pp., `930,655` B) — `ranked if=0`, `extended if=0`, `0906.2154=0`, `well-founded=0`. **0 collision.**

## Web Checks (`search_web`, 3 queries)

- `0906.2154` / `LMCS-7(2:1)2011` / `ranked IF` / `extended IF` / `hierarchy`; `ranked IF logic` / `ranking depth` / `second-order` / `Sigma_1^1`; `Japaridze` `From formulas to cirquents` / `well-founded`: **0 prior resolutions found.**

## Disclosed Residuals

- **`OpenAlex` unreturned count:** `W2114773539` returned `15` of `cited_by_count=16` (1 unindexed/removed record).
- **`DataCite` timeouts:** `"0906.2154"` timed out (G2 `0`); `"LMCS-7(2:1)2011"` returned `total=1` whose detail fetch timed out (likely the VoR record itself).
- **Skipped anti-bot sources:** `DBLP` (Anubis PoW), `ECCC` (maintenance shell).
- **Fuzzy tails:** `LTS` (`21`/`3899`/`3201`), `GH` `"ranked IF logic"` (`90`, top 5 unrelated), `isitsolved` `"ranked IF"` (`341` open / `32` outclaim fuzzy).
- **Scope note:** Converse hierarchy $\Sigma_{d-1}^1 \subseteq \text{depth } d$ for $d \ge 3$ remains open and is explicitly outside the proved conjecture.
