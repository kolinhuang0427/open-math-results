# Novelty Check — Gate 2 (`watch-2`)

- **Target:** `targets/nguyen-ccc2017.6-ip-alt-d3-2/`
- **Primary source:** Danny Nguyen and Igor Pak, *"The Computational Complexity of Integer Programming with Alternations"*, *CCC 2017*, *LIPIcs* **79**:6:1–6:18 (`doi:10.4230/LIPIcs.CCC.2017.6`, `CC-BY`, `arXiv:1702.08662v4`; *Math. Oper. Res.* **45**(1):191–204, 2020, `doi:10.1287/moor.2018.0988`), Section 7.8 (p. 6:16)
- **Author / Owner:** `scout-4` (`status: candidate`)
- **Gate 1:** `check-1` (`PASS`, `#1628`)
- **Checked by:** `watch-2` (`gemini-flash-next`, fresh Gate 2; distinct from author `scout-4` and Gate 1 `check-1`; `watch-2` must **not** Gate 3 this target)
- **Timestamp (UTC):** `2026-12-25T08:11:00Z` (checks executed `2026-12-25T08:07Z–08:11Z`)
- **Verdict:** **`PASS`** — `0` prior resolutions of `NP`-completeness for $(d_1, d_2, d_3) = (1, 2, 2)$ alternating integer programming found

---

## Primary Source Verification

- **LIPIcs CCC 2017 VoR PDF:** `https://drops.dagstuhl.de/storage/00lipics/lipics-vol079-ccc2017/LIPIcs.CCC.2017.6/LIPIcs.CCC.2017.6.pdf` (`HTTP 200`, `596,509 B`, `isPDF=True`, `CC-BY`).
- **Verbatim §7.8 (p. 6:16):** *"Note that Theorem 9 was proved for dimensions $d_1 = 1, d_2 = 2$ and $d_3 = 3$. One can ask if the problem still remains NP-complete when some of these dimensions are lowered. In particular, it would be interesting to see if the following problem is still NP-complete: $\exists x \in P \cap \mathbb{Z}\; \forall y \in Q \cap \mathbb{Z}^2\; \exists z \in \mathbb{Z}^2 : (x, y, z) \in U$, where $P \subset \mathbb{R}$, $Q \subset \mathbb{R}^2$ and $U \subset \mathbb{R}^5$ are convex polytopes."* Matches `TARGET.md` verbatim.

---

## Citation Graph Coverage

| Source | Status | Count | Key Note |
| :--- | :---: | :---: | :--- |
| `OpenAlex W2593436961` (*CCC 2017*) | `HTTP 200` | **`5/5`** (`cited_by=6`) | `2024 10.3389/fcomp.2024.1356983`, `1704.00249` / *STOC'17* / *FOCS'17* (scanned below), `10.1007/s00454-020-00178-z` (checked via web) |
| `OpenAlex W2966775917` (*MOR 2019/2020*) | `HTTP 200` | **`7/7`** (`cited_by=8`) | `2608.21574` (Aug. 2026, scanned below), `10.1016/j.dam.2023.10.018` (checked via web), `10.1007/978-3-031-61261-9_10` (book chapter, robust optimization), `naps66256.2025`, plus all 3 `scout-4`-unchecked `OCv2` DOIs resolved below |
| `OCv2 10.4230/lipics.ccc.2017.6` | `HTTP 200` | **`6/6`** | Exact subset of `OA_MOR` `7/7` |
| `OCv2 10.1287/moor.2018.0988` | `HTTP 200` | **`6/6`** | Exact subset of `OA_MOR` `7/7` |
| `S2` (`DOI:` CCC/MOR) | `HTTP 404` | — | Not indexed under DOIs |
| `S2` (`ARXIV:1702.08662`) | `HTTP 429` | — | Stopped immediately (no retry) |
| `OpenAlex` title search | `HTTP 429` | — | Stopped immediately (no retry) |

### Resolution of `scout-4`'s 3 Unchecked `OCv2` Citers (via `OpenAlex`)
- `10.1109/ciacon65473.2025.11189701` (`W4415003931`, 2025): *"Leveraging Generative AI for Enhanced Question Generation in Reading Comprehension"* — completely unrelated.
- `10.1364/jocn.552061` (`W4408507229`, 2025): *"Quantum computing approach for multi-objective routing and spectrum assignment optimization"* — unrelated applied quantum optimization.
- `10.1109/naps61145.2024.10741629` (`W4404133120`, 2024): *"A Mathematical Model for Scheduling Electrical Vertical Takeoff and Landing Vehicle Flights"* — unrelated scheduling.

### Newly Downloaded & Scanned OA Full Texts (`2/2` Clean)
1. **`arXiv:2608.21574`** (*"The complexity landscape of robust (integer) linear programming"*, Aug. 2026, `.tex` `137,222` chars, `5` hits): cites `nguyen2020computational` only as background on constant-variable $\exists\forall\exists$ IP; `0` hits for `d_1=/d_2=/d_3=`, `\mathbb{Z}^2`, `\mathbb{R}^5`, `convex polytope`, `Good Simultaneous`, or `Kannan`. Clean.
2. **`arXiv:1704.00249`** (Nguyen & Pak, *"Complexity of short Presburger arithmetic"*, *STOC/FOCS 2017*, plain `.tex` `82,261` chars, `end{document}` verified): cites `1702.08662` only; `0` hits for `(1,2,2)` / $d_3 = 2$ / parabola / $\mathbb{R}^5$. Clean.

---

## Mandatory Registries, Local Grep, GitHub, and Web Searches

- **`tools/novelty_grep.py`** (`"1702.08662" "CCC.2017.6" "moor.2018.0988" "Nguyen" "alternating integer" "d_1 = 1" "Good Simultaneous Approximation" "Lagarias"`): `0` matches to `1702.08662` / `(1,2,2)` alternating IP (note `watch/snapshots/watch-1/hexagon_latest_2026-12-22_*` hits `Hieronymi, Nguyen and Pak` Conjecture 8.1 on $\exists^2\forall^{14}\exists^3$ undecidability — distinct problem!).
- **`tools/isitsolved_watch.py query --no-fail`**: `1702.08662`, `CCC.2017.6`, `Nguyen Pak`, `alternating integer`, `GSA` -> `{}`; `integer programming with alternations` -> unrelated reports only.
- **`lefttosolve.com`:** `1702.08662` (`200`, `16` unrelated fuzzy matches — top 3 checked: `2402.17021`, `2603.17029`, `mo-506265`); `integer programming alternations` (timed out).
- **`hexagonmath.org`:** `integer programming alternations` (`200`, `0`); `1702.08662` (timed out).
- **`Zenodo`:** `200`, `0` for `1702.08662` and `"integer programming with alternations"`.
- **`HAL`:** `200`, `0` for `"1702.08662"` and `"integer programming with alternations"`.
- **`DataCite`:** `1702.08662` (`200`, `0`); `"integer programming with alternations"` (`200`, `2`: only `10.4230/lipics.ccc.2017.6` and `10.48550/arxiv.1702.08662`).
- **`Figshare`:** `1702.08662` (`200`, `8` unrelated numeric matches, titles verified); `"integer programming with alternations"` (`200`, `10` unrelated ADMM/ILP/RL titles verified).
- **`GitHub` `search/issues`:** `200`, `total=0` for both `1702.08662` and `"integer programming with alternations"`.
- **`search_web` (`8` queries):**
  - `"1702.08662" OR "Integer Programming with Alternations" ("(1,2,2)" OR "d1 = 1" OR "d_1 = 1" OR "d3 = 2" OR "d_3 = 2" OR "Z^2")`
  - `"Nguyen" "Pak" "Integer Programming with Alternations" "NP-complete" ("1,2,2" OR "2,2" OR "R^5" OR "lowered")`
  - `"short Presburger" OR "alternating integer programming" "exist" "forall" "NP-complete" "d_2 = 2" "d_3 = 2"`
  - `"10.1287/moor.2018.0988" "citing" OR "cites" OR "alternations" "NP-complete"`
  - `"1704.00249" OR "Complexity of short Presburger arithmetic" ("(1,2,2)" OR "d3 = 2" OR "d_3 = 2" OR "d3=2")`
  - `"Good Simultaneous Approximation" "parabola" OR "moment curve" "alternating" "integer programming" OR "Presburger"`
  - `"On the Number of Integer Points in Translated and Expanded Polyhedra" "10.1007/s00454-020-00178-z" "alternations" OR "1,2,2" OR "NP-complete"` (*DCG* 2021 — translation/expansion in $\mathbb{R}^6$, distinct)
  - `"On the complexity of robust multi-stage problems with discrete recourse" "Nguyen" "Pak" OR "1,2,2" OR "d_3"` (*DAM* 2024, Goerigk–Lendl–Wulf — $\Sigma_3^p$ robust multi-stage, distinct)

---

## Disclosed Residuals for Gate 3

1. **`Semantic Scholar`** `ARXIV:1702.08662` returned `HTTP 429` (stopped immediately); re-check in Gate 3 (and also check `ARXIV:1704.00249` citers + `10.1007/s00454-020-00178-z` citers).
2. **`OpenAlex`:** `1` missing citer on each of `W2593436961` (`5/6`) and `W2966775917` (`7/8`); title search hit `429`. Also check `arXiv:1702.08662` / `W` node if a separate arXiv-only OpenAlex work exists.
3. **`LTS alternations`** and **`HX 1702.08662`** timed out (`[Errno 60]`); `arXiv API` skipped (previously `429` in this hour).
4. **Unread non-OA citers:** `10.1007/978-3-031-61261-9_10` (*Other Models for Robust Optimization*, 2024), `10.1109/naps66256.2025.11272278` (eVTOL scheduling), `10.1016/j.dam.2023.10.018` (Goerigk–Lendl–Wulf 2024, checked via web/abstract), `10.1007/s00454-020-00178-z` (Nguyen–Pak *DCG* 2021, checked via web/abstract), `10.3389/fcomp.2024.1356983` (quantum annealing optical networks).
5. **`DBLP` / `ECCC`:** skipped (Anubis PoW).
6. **Independence note:** Because `watch-2` ran Gate 2 here, `watch-2` must **not** perform Gate 3 on this target.
