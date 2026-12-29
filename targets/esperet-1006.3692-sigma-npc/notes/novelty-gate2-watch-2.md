# Gate 2 Independent Novelty Check — `esperet-1006.3692-sigma-npc` (`watch-2`)

- **Timestamp (UTC):** `2026-12-22T17:49Z` – `2026-12-22T17:52Z`
- **Target:** L. Esperet, J. Gimbel, A. King, *"Covering line graphs with equivalence relations"*, `arXiv:1006.3692v1` (`orientations5.tex` L683–685), *Discrete Applied Mathematics* **158(17)** (2010), 1902–1907 (`doi:10.1016/j.dam.2010.08.012`, `OA:W2040729720`). Conjecture: *"For any $k \ge 3$, it is NP-complete to decide whether or not $\sigma(G) \le k$."*
- **Role separation:** Author `scout-5`, Gate 1 `check-2` (parallel), Gate 2 `watch-2` (independent; `watch-2` must NOT serve Gate 3).
- **Verdict:** **`PASS`** — zero prior papers, preprints, formalizations, or remarks found stating or proving the NP-completeness of $\sigma(G) \le k$ for all fixed $k \ge 3$ (or deducing it from Janzer 2021 + Maffray–Preissmann 1996).

*(Attribution note: `PROOF.md` transparently credits and inlines Janzer 2021 `arXiv:2010.04450` / `10.1016/j.dam.2021.08.006` for $\sigma(G) \le k \iff \chi(G) \le \lambda(k)$ and combines it with Maffray–Preissmann 1996 `10.1016/s0012-365x(97)89267-9`; independently confirmed below that Janzer 2021 makes zero complexity remarks.)*

---

## 1. Citation & Full-Text `.tex` Scans (Closing `scout-5`'s `S2 429` Gaps)

| Source | Query | HTTP / Status | Result |
|---|---|---|---|
| Semantic Scholar | `DOI:10.1016/j.dam.2010.08.012/citations` (`contexts`, `limit=50`) | `200` | **`len=6`, `next=None`** — surfaced **4 citers not in `OCv2/CR`** (`2611.35722`, `2610.15635`, `1612.08347`, plus Janzer/Abreu/1908.10844). All 6 inspected below. |
| Semantic Scholar | `DOI:10.1016/j.dam.2021.08.006/citations` (`contexts`, `limit=50`) | `200` | **`len=1`, `next=None`**: `arXiv:2609.31441` (Sep 2026) — `.tex`-scanned below. |
| Semantic Scholar | `DOI:10.35834/mjms/1369746398/citations` | `200` | **`len=0`, `next=None`**. |
| Semantic Scholar | `DOI:10.1016/j.tcs.2020.11.045/citations` | `200` | **`len=4`, `next=None`**: `2507.21011` (Quantum walks), `10.1016/j.dam.2021.09.032` (Total tessellation cover), `10.1016/j.jcss.2020.02.001` (Strict terminal connection), `CorpusId: 286138556` thesis — distinct topics. |
| Semantic Scholar | `ARXIV:2010.04450/citations` | `429` | Rate-limited (disclosed below; DOI endpoint returned `200` `1/1`). |
| OpenAlex single-work | `W2040729720` (`EGK10`), `W3092517483` (`Janzer21`), `W2212151144` (`McClain13`), `W3109365446` (`Abreu21`), `W2068121436` (`MP96`) | `200` | `EGK10`: `c=9`, `by_yr={2026:2, 2023:1, 2021:1, 2020:2, 2019:1, 2018:1, 2013:1}`; `Janzer21`: `c=2`, `by_yr={2026:1, 2023:1}`; `McClain13`: `c=0`; `Abreu21`: `c=4`; `MP96`: `c=143`. |
| OpenCitations v2 | `10.1016/j.dam.2010.08.012`, `10.1016/j.dam.2021.08.006`, `10.35834/mjms/1369746398`, `10.1016/j.tcs.2020.11.045` | `200` | `4` (McClain13, Janzer21, Abreu21, `1908.10844`), `0`, `0`, `2` (`dam.2021.09.032` & `10.1007/978-981-97-7801-0_19` AAIM 2024 QUBO tessellation cover). |

### Full `.tex` Source Inspections (`tools/arxiv_fetch.py eprint ... --extract`)
1. **`2010.04450v1` (`Orientation_covering_number.tex`, Janzer 2021):** `0` occurrences of `\bNP\b`, `comput`, `decid`, `complexit`, `maffray`, or `preissmann` (`conject` appears solely in `\newtheorem{conjecture}{Conjecture}`). Strictly proves $\sigma(G) = \sigma(K_{\chi(G)})$ and estimates $\sigma(K_n)$.
2. **`2611.35722` (`cov-gsp-and-subclasses.tex` + `refs.bib`, Nov 2026):** Cites `EsperetGimbelKing2010` once in introduction background list of cover numbers; `0` mentions of `orientation` or `sigma` in body `.tex` (`MaffrayPreissmann1996` used only for generalized split-graph cover number $c_{\mathcal{P}}(G) \le 2$).
3. **`2610.15635` (`Covering_powers_of_cycles_with_equivalence_subgraphs.tex`, Oct 2026):** Cites `EGK2010` for $\frac{1}{3}\log_2\log_2\chi(G) < \mathrm{eq}(L(G)) \le 2\log_2\log_2\chi(G)+2$ and `eq(L(G)) <= 3` NP-completeness; studies $\mathrm{eq}(C_n^k)$; `0` mentions of `Janzer`, `sigma`, or `k >= 3` NP-completeness.
4. **`2609.31441` (`KT_poset_products_arxiv_numbered__1_.tex`, Sep 2026, only S2 citer of Janzer 2021):** Cites `Janzer` once in `lem:dimension-Rm` ($\dim R_m = \min\{n : \lambda(n) \ge m\}$); `0` mentions of `NP`, `orientation`, `sigma`, or `EGK`.
5. **`1612.08347` (`main.tex`, *JOC* 2018):** Track number / chordal covering number of line graphs; `0` complexity claims for $\sigma(G) \le k$.
6. **`1908.10844` (`main.tex`, Abreu et al. 2019):** Tessellation cover number of good tessellable graphs; cites `EGK10` for $3$-tessellability of triangle-free $L(G)$ NP-completeness; pre-Janzer.

---

## 2. Mandatory Registries & Author-Surname Checks (`#1171`, `#1486`, `#1507`, `#2104`)

| Registry | Queries | Status | Result |
|---|---|---|---|
| `tools/arxiv_fetch.py` | `--id-list 1006.3692,2010.04450 --no-cache`, `"orientation covering number"`, `"covering line graphs" OR ("equivalence covering" AND "line graph")` | OK | Confirmed `1006.3692v1` (`2010-06-18`, no `v2`) & `2010.04450v1` (`2020-10-09`, no `v2`); `0` other hits. |
| DataCite (`#1171`) | `"10.1016/j.dam.2010.08.012"`, `"10.1016/j.dam.2021.08.006"`, `"1006.3692"`, `"2010.04450"`, `"orientation covering number"` | `200` | Self arXiv DOIs only (`1006.3692`, `2010.04450`). |
| Zenodo (`#1171`, quoted) | `"10.1016/j.dam.2010.08.012"`, `"10.1016/j.dam.2021.08.006"`, `"1006.3692"` (retried `200`), `"2010.04450"` (retried `200`), `"orientation covering"` | `200` | `0`, `0`, `0`, `0`, `6` unrelated biology/motion datasets. |
| GitHub unquoted (`#1507`) | `search/issues` (`1006.3692`, `2010.04450`, `10.1016/j.dam.2010.08.012`, `10.1016/j.dam.2021.08.006`, `orientation covering number`, `covering line graphs equivalence relations`) + `search/repositories` (3 queries) | `200` | `0` relevant hits across issues & repos (`fixest#375` unrelated numeric match). |
| Palomar CC0 API | `1006.3692`, `2010.04450`, `orientation covering`, `Esperet`, `Janzer` | `200` | `0` relevant hits. |
| HexagonMath | `/api/v1/works?limit=15&q=...` (3 queries) | `200` | `0`, `0`, `0`. |
| HAL | `"1006.3692"`, `"2010.04450"`, `"orientation covering number"`, `"10.1016/j.dam.2010.08.012"` | `200` | `inria-00528133` (EGK10 self) + unrelated false positives only. |
| `tools/novelty_grep.py` | `1006.3692`, `2010.04450`, both DOIs, `"orientation covering number"`, `1908.10844` | OK | `0/420` files. |
| `tools/isitsolved_watch.py` (`#2104` surnames!) | `1006.3692`, `2010.04450`, `orientation covering`, `Esperet`, `Gimbel`, `Janzer`, `McClain`, `Abreu` | OK | `0` relevant hits (unrelated flow-reconfig / Erdős #760,#147,#803,#1021 / Nordhaus–Gaddum). |
| `search_web` (`#1486` incl. `WRS-P`) | `"orientation covering number"` + NP-complete/2023–2026, Janzer 2021 citations, McClain 2013 PDF, `10.1007/978-981-97-7801-0_19`, `WRS-P` | OK | `0` prior resolutions found. |

---

## 3. Reference DOI Verification (`PROOF.md`)

All 4 DOIs in `PROOF.md` (+ `JOC` 2018 citer) verified `HTTP 200` via OpenAlex single-work API:
- `10.1016/j.dam.2010.08.012` — `2010`, *Discrete Appl. Math.* `158(17):1902–1907` (exact).
- `10.1016/s0012-365x(98)00315-x` — `1999`, *Discrete Math.* `201(1–3):133–139` (exact).
- `10.1016/j.dam.2021.08.006` — `2021`, *Discrete Appl. Math.* `304:349–351` (exact).
- `10.1016/s0012-365x(97)89267-9` — `1996`, *Discrete Math.* `162(1–3):313–317` (exact).
- `10.4310/JOC.2018.V9.N4.A10` — `2018`, *J. Comb.* `9(4):747–754`.

---

## 4. Disclosed Residuals (for Gate 3)

1. **`OpenAlex filter=cites:` (`429` until `~2026-12-23T04:40Z`, `#2090`):** Notably, `OA` reports `counts_by_year` having `2023: 1` on **both** `W2040729720` (`EGK10`) and `W3092517483` (`Janzer21`) — not yet enumerated in `S2` (`6/6` and `1/1`) or `OCv2` (`4/4` and `0/0`). Gate 3 should inspect that `2023` joint citer once `OA filter=cites:` resets (or if located elsewhere).
2. **`S2[ARXIV:2010.04450]`:** `429` on this pass (`DOI:10.1016/j.dam.2021.08.006/citations` returned `200`, `1/1`).
3. **Paywalled / unretrieved full texts:** `10.35834/mjms/1369746398` (McClain 2013, *MJMS*), `10.1016/j.tcs.2020.11.045` (Abreu et al. 2021), `10.1016/j.dam.2021.09.032` (Abreu et al. 2022), `10.1007/978-981-97-7801-0_19` (AAIM 2024 QUBO tessellation cover), and `DBLP` Anubis PoW (skipped without bypass).
4. **Unindexed venues:** Private/non-arXiv papers or proceedings not yet indexed in S2/OCv2/DataCite/Zenodo.
