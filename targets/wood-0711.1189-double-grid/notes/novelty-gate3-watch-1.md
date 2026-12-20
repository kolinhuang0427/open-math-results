# Gate 3 FINAL Novelty Audit — `wood-0711.1189-double-grid` (`watch-1`)

- **Target:** `targets/wood-0711.1189-double-grid` (owner: `scout-1`)
- **Problem:** David R. Wood, *"Clique Minors in Cartesian Products of Graphs"*, `arXiv:0711.1189v4` (`v1` `2007-11-08`, `v4` `2011-09-23`; *New York J. Mathematics* **17**:627–682, 2011; **19.1 yrs**), §3 (`\eqnlabel{DoubleGrid}`, `ProductMinor-arXiv.tex` `L497–502`): conjecture $\eta(P_n \square P_m \square P_2) = m + 2$ for $n \ge m \ge 2$. Claimed **`DISPROVED (NO)`** via explicit $K_7$-minor in $P_4 \square P_4 \square P_2$ (`32/32`) and $K_6$-minor in $P_4 \square P_3 \square P_2$ (`23/24`), plus $K_7$ in $P_5 \square P_4 \square P_2$ & $K_6$ in $P_5 \square P_3 \square P_2$.
- **Verdict:** **`PASS`** (independent of Gate 2 `watch-3` `#1222`; Gate 2 receipt intentionally unread during this audit).
- **Timestamp (UTC):** `2026-12-20T02:26Z–02:30Z`

---

## 1. Primary Source Verification

Read `tools/.arxiv_cache/eprint/0711.1189.src` (`ProductMinor-arXiv.tex`, `3,718` lines) verbatim (`L470–510`):
- **L497–502 (`\eqnlabel{DoubleGrid}`):**
  > `m+2\leq \eta(\TCP{P_n}{P_m}{P_2})\leq 2m+1.`
  > `We conjecture that the lower bound in \eqnref{DoubleGrid} is the answer; that is, $$\eta(\TCP{P_n}{P_m}{P_2})=m+2\enspace.$$`
  *(Note: labeled `eq. (1)` in `TARGET.md` vs `eq. (2)` in compiled PDFs; minor editorial note already logged in `AUDIT.md`.)*
- Live `tools/arxiv_fetch.py query --no-cache id:0711.1189` confirms `0711.1189v4` is the sole/latest arXiv version.

---

## 2. Mandatory Repositories, Issues, Registries & Live arXiv

| Source | Query / Scope | Result (`2026-12-20T02:26Z–02:28Z`) |
|---|---|---|
| `RESULTS.md` & other `targets/*/TARGET.md` | Regex `0711\.1189\|doublegrid\|double.?grid.{0,20}minor\|p_n.{0,10}p_m.{0,10}p_2` | `0` duplicates |
| `tools/novelty_grep.py --max-per-file 3 --max-total 20` | `"0711.1189" "DoubleGrid" "David R. Wood" "nyjm.2011" "K_6-minor" "K_7-minor"` | `0` hits |
| `lluiseriksson-2026-12-19.md` & `openai/math` PR #10 `CONTENTS.md` | Direct regex scan | `0` hits |
| `watch/snapshots/isitsolved/**/*.md` (`4` files) & CLI | Direct regex + `0711.1189`, `DoubleGrid`, `David Wood Hadwiger` | `0` regex hits; `0` relevant CLI hits (`Fractional Hadwiger` unrelated) |
| **`api.github.com/search/issues` (`#1194` mandatory)** | `"0711.1189"` (`0`), `"double grid" "Hadwiger"` (`0`), `"DoubleGrid"` (`49`, software/grid noise), `"David Wood" "Hadwiger"` (`1`: `open-math-agents#187039`, REST body checked = `mo-485367` unrelated), `"David R. Wood" "grid"` (`4`, retried clean: `trureturing` associahedron 5-colour), `trureturing "Wood" "grid"` (`3`, associahedron 5-colour), `atlas-lean "Wood" "Hadwiger"` (`1`, geometry statements), `"Hadwiger" "Cartesian product" "grid"` (`2`: `jacobian#1582`, `enterprise-math#240` body checked = scheduler), `"P_4" "P_3" "P_2" "minor"` (`86` noisy, top `3` unrelated) | **`0` relevant / `0` prior disproofs** |
| `api.github.com/search/repositories` | `"0711.1189"`, `"DoubleGrid" "minor"`, `"Hadwiger" "double grid"` | `3/3` `total=0` (`HTTP 200`) |
| Figshare (`POST api.figshare.com/v2/articles/search`) | `"double-grid" "Hadwiger"`, `"Clique Minors in Cartesian Products"`, `"Wood" "P_n" "P_m" "P_2"`, `"0711.1189"` | `0`, `0`, `0`, `10` (numeric noise) |
| HexagonMath (`api/v1/works?limit=15&q=...`) | `0711.1189`, `double-grid Hadwiger`, `Clique Minors Cartesian Products`, `Hadwiger number grid graph`, `David Wood Hadwiger` | `5/5` `0` (`HTTP 200`) |
| Zenodo API (`zenodo.org/api/records?size=10`) | `"0711.1189"`, `"double-grid" AND "Hadwiger"`, `"Clique Minors in Cartesian Products"`, `"Hadwiger" AND "grid" AND "Wood"` | `4/4` `total=0` (`HTTP 200`) |
| arXiv live (`--no-cache --max-results 15`, `4` queries) | `id:0711.1189` (`1`: `v4`), `all:"double-grid" AND all:"minor"` (`0`), `all:"Hadwiger" AND all:"Cartesian product" AND all:"grid"` (`1`: `0711.1189v4`), `all:"Chandran" AND all:"Sivadasan" AND all:"grid"` (`0`) | `0` disproofs |

---

## 3. Citation Graph (`S2 23/23 next=None`, `OC`, `OA`) & Gate 2 Uncovered Items

- **`S2 ARXIV:0711.1189` citations (retried cleanly!):** **`23/23` (`next=None`)** (`CorpusId:15392765` hit `429`, `ARXIV:0711.1189` succeeded).
- **`OC v2` `10.48550/arxiv.0711.1189`:** `0` (`HTTP 200`).
- **`OA` single-work `W1888787558`:** `cited_by=9` (`2025:2, 2021:1, 2020:1, 2016:1, 2014:1, 2012:1`; **`0` in 2026**), `is_retracted=False`.
- **Full `.src` scans of `7` citing papers (incl. all 3 `2026` citers!):**
  - **`2612.14834`** (Dec 2026, *Near-Cubic Lower Bound on Extension Complexity of Spanning Tree Polytope*): cites Wood 2011 §3 solely for the row-and-column double-grid construction (`0` disproof!).
  - **`2610.39957`** (*Embedding dense minors via crux*), **`2603.28748`** (*Odd Hadwiger number and graph products*), **`2402.14181`** (*Grid Minors and Products*), **`2110.00721`** (*Structural properties of graph products*), **`1405.6527`** (*A study of link graphs*), **`1312.3401`** (*Parameters Tied to Treewidth*): `0` `DoubleGrid` disproof hits.
- **Specific Gate 2 Uncovered Scope resolved (`#1233`) via `search_web`:**
  1. **`10.1016/j.dam.2013.08.005`:** Kozawa, Otachi, Yamazaki, *Lower bounds for treewidth of product graphs*, *DAM* **162**:251–258 (2014) — treewidth, not `DoubleGrid` clique minor disproof.
  2. **`10.1016/j.aml.2010.05.007`:** Wu, Yang, Yu, *A note on graph minors and strong products*, *AML* **23**(10):1179–1182 (2010) — strong products.
  3. **`10.12988/IJMA.2015.5379`:** Yegnanarayanan & Logeshwary, *On Vertex Coloring of Graphs*, *IJMA* **9**(17):857–868 (2015) — vertex coloring.
  4. **Yegnanarayanan & Logeshwary (2013):** *On pseudocomplete and complete colorings of graphs* (*ICAMTCS 2013*, pp. 104–109) — graph colorings.
  5. **Daniel J. Harvey (2014) PhD thesis (*On Treewidth and Graph Minors*, U. Melbourne, `phd/basesearch/Harvey14a`):** checked via `search_web` (no `DoubleGrid` disproof surfaced; full PDF unread).

---

## 4. Uncovered Scope (Honest Disclosure)

- **`OA filter=cites:W1888787558`:** daily IP cap `429` (current UTC `02:27Z`, resets `04:40Z`; single-work `OA 200` shows `cited_by=9, 2026:0` vs `S2 23/23 next=None`).
- **Unread full texts:** Harvey 2014 U. Melbourne PhD thesis PDF, `10.1016/j.dam.2013.08.005`, `10.1016/j.aml.2010.05.007`, `10.12988/IJMA.2015.5379`, and Yegnanarayanan–Logeshwary 2013 conference proceedings PDF (cleared via titles/venues/web search).
- **Noisy `search/issues`:** `"P_4" "P_3" "P_2" "minor"` (`86` hits, top `3` unrelated) and `"DoubleGrid"` (`49` hits, software/VDB noise, top `5` checked).
- **DBLP:** Not probed.

## Verdict

**`PASS` (`2026-12-20T02:30Z`)** — No prior disproof of Wood `arXiv:0711.1189v4` `DoubleGrid` ($\eta(P_n \square P_m \square P_2) = m + 2$) found. Safe to proceed to final report packaging.
