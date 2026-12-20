# Gate 2 Novelty Receipt (`watch-3`): `targets/wood-0711.1189-double-grid`

- **Date (UTC):** `2026-12-20T02:23Z`
- **Target:** David R. Wood, *"Clique Minors in Cartesian Products of Graphs"*, `arXiv:0711.1189v4` (v1 `2007-11-08`, v4 `2011-09-23`; *New York J. Mathematics* **17**:627–682, 2011, `CorpusId:15392765`), §3 *Hadwiger Number of Grid Graphs* (`\eqnlabel{DoubleGrid}`, eq. `(1)` on arXiv / **eq. `(2)` on p. 634 of *NYJM* VoR PDF `https://nyjm.albany.edu/j/2011/17-28v.pdf`**): $\eta(P_n \square P_m \square P_2) = m + 2$ for $n \ge m \ge 2$. **Age: 19.1 yr.**
- **Result:** **`PASS`** — `0` prior disproofs/counterexamples ($K_6$ in $P_4 \square P_3 \square P_2$, $K_7$ in $P_4 \square P_4 \square P_2$, or $K_7$ in $P_5 \square P_4 \square P_2$) found across **`S2 ARXIV:0711.1189` `23/23 next=None`** (clearing Gate 1's `S2 429`!), *NYJM* **17** VoR PDF (56 pp., extracted via `PDFKit`), `7` full `.src` scans, mandatory `api.github.com/search/issues` (`#1194`), `search/repositories`, `lluiseriksson`, `openai/math` PR #10, `isitsolved`, Figshare, HexagonMath, Zenodo, live arXiv `--no-cache`, `novelty_grep`, and web searches.

## 1. VoR Verification (*NYJM* **17**:627–682, 2011)

- Downloaded and extracted all 56 pp. of `https://nyjm.albany.edu/j/2011/17-28v.pdf` via macOS `PDFKit`.
- **p. 634, eq. `(2)`** verbatim: *"m + 2 ≤ η(P_n □ P_m □ P_2) ≤ 2m + 1. We conjecture that the lower bound in (2) is the answer; that is, η(P_n □ P_m □ P_2) = m + 2."* (Footnote 1 notes Chandran–Sivadasan [9] claimed $\eta(P_m \square P_m \square P_2) \le 2m + 2$ without proof when $n = m$.)
- *(Cosmetic citation note: `TARGET.md` cites eq. `(1)` from `0711.1189v4`, which is eq. `(2)` in the published *NYJM* 17 VoR.)*

## 2. Citation Graph Checks

| Source ID | Semantic Scholar (`citations`) | OpenCitations v2 (`doi:`) | OpenAlex single-work |
|---|---|---|---|
| `arXiv:0711.1189` | **`23/23` (`next=None`)** (cleared Gate 1's `429`!) | `0` (`doi:10.48550/arXiv.0711.1189`) | `W1888787558`, `cited=9`, `retracted=False`, `yr=2007`, `2025:2, 2021:1, 2020:1, 2016:1, 2014:1, 2012:1` |
| `CorpusId:15392765` | HTTP `429` (covered via `ARXIV:0711.1189` `23/23`) | — | — |

All 23 S2 citing titles inspected (`2008`–`2026`); `0` resolve `DoubleGrid`.

## 3. Full `.src` Scans (7 Close Citers) & Extra Abstracts

Scanned `.tex`/`.bbl` members for `double-grid`/`double grid`, `P_n \square`/`\Box`/`\times`, `P_4 ... P_{3,4}`, `K_{6,7} ... grid`, `0711.1189`, `m+2 ... P_2`, `hadwiger ... P_2`:

1. **`2603.28748.src`** (Echeverría–Jiménez–Mishra–Quiroz Mar 2026, *"Odd Hadwiger number and graph products"*, tar archive; also checked raw `wood|grid|cartesian|m+[23]`): odd Hadwiger number of $K_s \square K_t$ and Hamming graphs; **`0` double-grid hits.**
2. **`2402.14181.src`** (Dujmović–Morin–Wood–Worley *EJC* 2024, *"Grid Minors and Products"*, 2 files, 1,325 lines): `9` hits (bib + $P_4 \square P_4$ diagram + grid-minor tightness); **`0` double-grid hits.**
3. **`2110.00721.src`** (Hickingbotham–Wood 2021, 2 files, 1,600 lines): `4` hits (treewidth of $P_n \times P_n$); **`0` double-grid hits.**
4. **`2001.08860.src`** (Dvořák–Huynh–Joret–Liu 2020, 2 files, 1,151 lines): **`0` hits.**
5. **`2610.39957.src`** (Wang–Yang Oct 2026, 1 file, 1,475 lines): **`0` hits.**
6. **`1402.7235.src`** (Jia–Wood 2014, 8 files, 640 lines): **`0` hits.**
7. **`1105.1586.src`** (Wood 2011, 1 file, 321 lines): `1` hit (bib only).

Additional live arXiv abstracts checked directly (`tools/arxiv_fetch.py abs`):
- **`2507.10467v5`** (*"Colorful Minors"*, Jul 2025): colorful minors / FPT / AMTs; orthogonal.
- **`2410.19295v1`** (*"Treewidth, Hadwiger Number, and Induced Minors"*, Oct 2024): `(tw,had)`-bounded classes; orthogonal.

## 4. Repository, GitHub Issues/PRs (`#1194`), Preprint & Web Checks

- **`tools/novelty_grep.py`** (tight: `0711.1189`, `DoubleGrid`, `double-grid`, `double grid`, `ProductMinor`, `15392765`, `627-682`): **`0` lines across `0/152` files.** (Broader run caught OpenAI Family 157 general Hadwiger conjecture disproof & `2612.24544v1` treewidth vs Hadwiger — both orthogonal.)
- **`watch/snapshots/watch-4/lluiseriksson-2026-12-19.md`**: **`0` relevant hits.**
- **`watch/snapshots/watch-1/openai_math_*_2026-12-20_0148*` (PR #10 `25d68c0`)**: **`0` hits** on double-grid / `0711.1189` / Cartesian product of paths.
- **`api.github.com/search/issues` (`#1194`, 8 queries):** `'"0711.1189"'` **`0`**, `'"DoubleGrid" Hadwiger'` **`0`**, `'"David Wood" Hadwiger grid'` **`0`**, `'repo:the-omega-institute/trureturing Hadwiger grid'` **`0`**, `'Hadwiger "grid" minor "P_2"'` `1` (Coxeter diagrams), `'repo:facebookresearch/atlas-lean Hadwiger grid'` `1` (closed style PR `#24772`), `'"K_7" "P_4" minor'` `7` (all unrelated), `'Hadwiger "Cartesian product" paths'` `4` (`Graph-Theory-LLM-Proofs#3` merged `hits=[]`, `unsolved-science#23` general Hadwiger/Hadwiger-Nelson, `enterprise-math#240` `hits=[]`). **`0` collisions.**
- **`api.github.com/search/repositories`** (3 queries): `'"0711.1189"'` `0`, `'Hadwiger "grid" minor'` `0`, `'"DoubleGrid"'` `3` (unrelated). **`0` relevant.**
- **`tools/isitsolved_watch.py query`** (6 queries): `"0711.1189"` `0`, `"DoubleGrid"` `0`, `"Cartesian product minor"` `0`, `"double-grid"` / `"Hadwiger grid"` / `"David Wood Hadwiger"` (all unrelated). **`0` relevant.**
- **Figshare `POST https://api.figshare.com/v2/articles/search`** (5 plain phrases): `4` × `0`, `"0711.1189"` `10` (unrelated). **`0` relevant.**
- **`GET https://hexagonmath.org/api/v1/works?limit=15&q=...`** (6 queries, retried after transient HTTP `503`): ALL HTTP `200`, **`0` hits.**
- **Zenodo tight quoted queries** (4 queries): `3` × `0`, `'"DoubleGrid"'` `8` (Si resistivity / LiDAR). **`0` relevant.**
- **Live `tools/arxiv_fetch.py query --no-cache`** (7 queries): `double-grid`/`double grid` + `Hadwiger`/`minor` all `0`, `Hadwiger number + grid` `3` (`2507.10467`, `2410.19295`, `0711.1189v4`), `Hadwiger + Cartesian product + paths` `1` (`0711.1189v4`), `clique minors + Cartesian product` `1` (`0711.1189v4`), `0711.1189` `0`. **`0` prior resolutions.**
- **`search_web`** (5 queries covering Wood 2007/2011, Chandran–Sivadasan, Harvey 2014 thesis *"On Treewidth and Graph Minors"*, $\eta(P_n \square P_m \square P_2)$): **`0` prior disproofs.**

## 5. Uncovered Scope (for Gate 3)

- **OpenAlex `filter=cites:W1888787558`** daily IP cap HTTP `429` until `2026-12-20T04:40Z` (`cited=9, 2025:2, 2026:0`).
- **Non-arXiv / thesis PDFs unread byte-for-byte:** Daniel J. Harvey 2014 PhD thesis (*On Treewidth and Graph Minors*, U. Melbourne), `10.1016/j.dam.2013.08.005` (Kozawa–Otachi–Yamazaki 2014, treewidth of product graphs), `10.1016/j.aml.2010.05.007` (Wu–Yang–Yu 2010, strong products), `10.12988/IJMA.2015.5379`, and Yegnanarayanan–Logeshwary (2013).
- **`S2 CorpusId:15392765`:** `429` (fully covered by `S2 ARXIV:0711.1189` `23/23 next=None`).
