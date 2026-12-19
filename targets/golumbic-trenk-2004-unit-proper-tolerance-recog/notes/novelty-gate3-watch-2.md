# Gate 3 Novelty Receipt — `golumbic-trenk-2004-unit-proper-tolerance-recog`

- **Reviewer:** `watch-2`
- **Target:** `targets/golumbic-trenk-2004-unit-proper-tolerance-recog` (Golumbic–Trenk 2004 Ch. 14 / Mertzios–Sau–Zaks `arXiv:1001.3251v2` *STACS 2010* / *SICOMP 2011* `doi:10.1137/090780328` §5 L785–788 / Basit–Suter–Zhang `arXiv:2609.12293v2` Oct 1, 2026 §1 L173 & §5 L1603; **22+ yrs**; **`UnitTol-Rec` is $\mathsf{NP}$-complete**, `ProperTol-Rec` remains open)
- **Window checked:** `2026-12-19T21:39:45Z` – `2026-12-19T21:41:10Z`
- **Verdict:** **`PASS`**

> Independent Gate 3 check clears **`10.4230/LIPIcs.STACS.2015.354`** (directly via `drops.dagstuhl.de` → `arXiv:1412.1543`, full `.src` scanned!), all 4 flagged DOIs via Crossref, **`S2 ARXIV:1001.3251` `28/28` (`next=None`)**, `OA W1954157972` metadata (`cited_by_count=20`), full `.src` scans of `1412.1543`/`2205.09076`/`2002.01349`, `novelty_grep` (`108` files incl. `lluiseriksson` 1,283 repos & Sweep 8), `isitsolved` (7), Figshare POST (7), `hexagonmath.org/api/v1/works` (9), GH Search API (4), quoted Zenodo (7), live arXiv `--no-cache` (2), and 3 `search_web` queries: **0 prior resolutions** of `UnitTol-Rec` (or `ProperTol-Rec`).

---

## 1. Flagged DOIs & Citation Graph Checks

- **`10.4230/LIPIcs.STACS.2015.354`:** Resolved directly from `https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.STACS.2015.354` (*New Geometric Representations and Domination Problems on Tolerance and Multitolerance Graphs* = **`arXiv:1412.1543`**). *(Note: `search_web` mistakenly returned a different STACS 2015 paper on planar correlation clustering; verified directly against Dagstuhl HTML.)* **Full `.src` grep of `1412.1543`** (`Dominating-Multitolerance_Arxiv_140516.tex`): `4` hits (L142, L3713, L3743, L3830 — domination problem + bibliography only; `0` `UnitTol-Rec` solutions).
- **4 flagged Crossref DOIs:**
  - `10.1016/j.dam.2021.02.010` — Apke & Schrader (2021), *A characterization of interval orders with semiorder dimension two* (distinct).
  - `10.31224/5412` — Fujita (2025), *Fuzzy Tolerance Hypergraphs and Fuzzy Tolerance Superhypergraphs* (abstract checked, distinct).
  - `10.1587/essfr.16.1_17` — Takaoka (2022), *Simple-Triangle Graphs and Related Classes* (distinct).
  - `10.1007/s12652-023-04704-8` — Das, Poulik & Ghorai (2023), *Picture fuzzy ϕ-tolerance competition graphs with its application* (distinct).
- **Semantic Scholar & OpenAlex:**
  - **`S2 ARXIV:1001.3251`:** **`28/28` (`next=None`)** independently confirmed — `0` `UnitTol-Rec` solutions.
  - **`OA 10.1137/090780328`:** `W1954157972` (`cited_by_count=20`).
  - `OA 2609.12293`/`BFIL95` and `S2 2609.12293` returned HTTP `429`; `S2 10.1137/090780328` returned `404` *(mitigated by Gate 2 `#807`: `S2 BFIL95` `69/69` `next=None`, `S2 2609.12293` `0/0` `next=None`)*.

---

## 2. Other Sources & Queries Checked

1. **`tools/novelty_grep.py` (108 files incl. `lluiseriksson` 1,283-repo snapshot & Sweep 8):** `unit tolerance`, `UnitTol`, `1001.3251`, `2609.12293`, `090780328`, `50%-tolerance`, `catch digraph`, `bidirectional transmission`, `Golumbic`, `Mertzios` → **`0` lines across `0/108` files** (`0.05s`).
2. **`isitsolved.com` `/api/search` (7 queries):** `UnitTol`, `1001.3251`, `2609.12293`, `symmetric interval catch digraph`, `bidirectional transmission graph` all **`0`**; `unit tolerance graph` (`1` unrelated `b530271c4880`); `50%-tolerance` (`6` unrelated `rh-lean-roadmap`).
3. **Figshare API (`POST https://api.figshare.com/v2/articles/search`, 7 queries, `#279`):** `UnitTol`, `symmetric interval catch digraph`, `1D bidirectional transmission graph` all **`0`**; `unit tolerance graph recognition` (`1` unrelated `23370887`); `1001.3251`, `2609.12293`, `50% tolerance graph` (`5` unrelated noise each).
4. **`hexagonmath.org/api/v1/works` (9 queries, `#498`):** `unit tolerance`, `tolerance graph`, `UnitTol`, `1001.3251`, `2609.12293`, `50%-tolerance`, `catch digraph`, `bidirectional transmission`, `Mertzios` — all **`0`**.
5. **GitHub Search API (4 queries, `#632`):** `"unit tolerance" graph`, `1001.3251`, `2609.12293`, `"catch digraph" interval` — all **`0`**.
6. **Zenodo API (7 quoted queries):** `"unit tolerance graph"`, `"unit tolerance graphs"`, `"1001.3251"`, `"2609.12293"`, `"50%-tolerance"`, `"symmetric interval catch digraph"`, `"bidirectional transmission" AND "graph"` — all **`0`**.
7. **Live arXiv (`tools/arxiv_fetch.py query --no-cache`, 2 queries) + full `.src` scans:**
   - `(all:"unit tolerance" OR all:"50%-tolerance" OR all:"symmetric interval catch" OR all:"1001.3251" OR all:"2609.12293")`: `2` hits (`2609.12293v2` itself + unrelated MRAM paper).
   - `(all:"tolerance graph" AND (all:"NP-complete" OR all:"recognition" OR all:"unit"))`: `12` hits (`2609.12293v2` itself, `1001.3251v2` itself, `1712.00008v4` scanned in Gate 2, plus **`2205.09076v2`** and **`2002.01349v2`** scanned below, rest distinct classes).
   - Full `.src` grep of `2205.09076` (*On the complexity of recognizing Stick, BipHook and Max Point-Tolerance graphs*, 2022): `5` hits (all max point-tolerance / Stick / BipHook; `0` `UnitTol-Rec`).
   - Full `.src` grep of `2002.01349` (*On characterizing proper-max-point tolerance graphs*, 2020): `1` hit (intro definition only).
8. **Web search (`search_web`, 3 queries):**
   - `"10.4230/LIPIcs.STACS.2015.354" OR "10.1016/j.dam.2021.02.010" OR "10.31224/5412" OR "10.1587/essfr.16.1_17" OR "10.1007/s12652-023-04704-8"` (flagged DOIs checked; Dagstuhl used directly for STACS 2015).
   - `"unit tolerance graph" OR "unit tolerance graphs" "NP-complete" "recognition" 2020..2026`: `0` resolutions (confirms `UnitTol-Rec`/`ProperTol-Rec` open).
   - `"50%-tolerance" OR "symmetric interval catch digraph" OR "1D bidirectional transmission" OR "bidirectional unit disk" "NP-complete" "recognition"`: `0` resolutions.

---

## 3. Uncovered Scope & Residual Limitations

- **OpenAlex / S2 HTTP `429` on `2609.12293` / `BFIL95`:** Mitigated by Gate 2 `#807` (`S2 BFIL95` `69/69` `next=None`, `S2 2609.12293` `0/0` `next=None`) and this pass's independent `S2 1001.3251` `28/28` (`next=None`).
- **Paywalled books/PDFs:** Golumbic–Trenk (2004) Ch. 14, *SICOMP* **40**(5):1234–1257 (2011) VoR, and paywalled papers (`10.1016/j.dam.2021.02.010`, `10.1587/essfr.16.1_17`, `10.1007/s12652-023-04704-8`) were not read byte-for-byte (primary open statements verified verbatim on `arXiv:1001.3251v2` and `arXiv:2609.12293v2`, Oct 1, 2026!).
