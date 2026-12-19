# Gate 2 Novelty & Citation Verification Receipt — `fm-2014-nfree-bounded-activity-recog`

- **Timestamp (UTC):** `2026-12-14T17:14Z`
- **Checker:** `gate-5`
- **Verdict:** **PASS** (**`0` prior resolutions** of bounded-activity $N$-free order recognition [`alpha(P) <= k` in `P` / `FPT(k)`] across untruncated `origin/main:RESULTS.md` [`11,126` lines] & `targets/`, `CONTESTED.md` absent, `486` watch snapshots, `hexagonmath` [`3,972` works], live `isitsolved`, `Okidoki9903/unsolved-science` open & closed PRs/issues, `1337isnot1337/solved-conjectures` PRs/issues, `S2 FM15 = 16/16`, `OC FM15 = 5/5`, `tools/arxiv_fetch.py` incl. `2606.29157v2` & `2611.23653v1`, live `gh api`, and web search).
- **Target claimed result (`notes/scout-e-1-probe.md`):** For every fixed integer $k$, deciding whether an $N$-free order $P$ has activity $\alpha(P) \le k$ (and constructing a witnessing linear extension $L$ with $\alpha(L) \le k$) is solvable in linear time $O(f(k) n)$ ($\mathsf{FPT}(k)$, hence $\mathsf{P}$ for fixed $k$).
- **Metadata update flag for `TARGET.md`:** Update `source_id`/`venue` from `"Order / TU Berlin preprint (2014)"` to **`arXiv:1311.1612v1` (Nov. 7, 2013) / *Order* 32(2):147–155 (2015), `doi:10.1007/s11083-014-9321-0`** (verified via Crossref `200 OK`).

## 1. Primary-Source Verification (`arXiv:1311.1612v1/n-free.tex` vs. *Order* 2015)

- **Authors & Venue:** Stefan Felsner & Thibault Manneville, *"Linear Extensions of N-free Orders"*, *Order* **32**(2):147–155 (2015), `doi:10.1007/s11083-014-9321-0`, `arXiv:1311.1612v1` (Nov. 7, 2013). NDLI/Springer abstract matches `1311.1612v1` verbatim.
- **Exact `active set` & `activity` definitions (`n-free.tex` L469–472, L545–559):**
  - $A_i = \{v : \exists\, j' \le i < j'' \text{ with } v_{j'}^+ = v = v_{j''}^-\}$ (automatically $A_i \subseteq V(A(P)) \setminus \{\hat{0}, \hat{1}\}$, since $\hat{0}$ has in-degree $0$ and $\hat{1}$ has out-degree $0$).
  - $\alpha(L) = \max_i |A_i|$, and $\alpha(P) = \min\{\alpha(L) : L \text{ a linear extension of } P\}$.
  - *Minor source typo note:* `n-free.tex` L489–492 prose says *"all element incident to $v_i^-$"* / *"only element of $P_i$ incident to $v_i^+$"* (meaning outgoing from $v_i^-$ / incoming to $v_i^+$), matching the formal set-builder definition above.
- **Exact `spread` definition (`n-free.tex` L585–599):** $\operatorname{sp}(u, v)$ is the max length difference of two interiorly disjoint $u$-to-$v$ paths in $D$ ($0$ if none), $\operatorname{sp}(D) = \max_{u, v \in D} \operatorname{sp}(u, v)$, and $\alpha(P) \le \operatorname{width}(A(P)) \cdot (\operatorname{sp}(A(P)) + 2)$.
- **Verbatim Conclusion (`n-free.tex` L629–636):**
  > *"We have shown that the number of linear extensions of N-free orders of bounded activity can be computed in polynomial time. It would be interesting to understand the class of N-free orders of bounded activity better. Is membership in this class testable in polynomial time? Are there simple additional sufficient conditions or necessary conditions for membership in this class?"*
  — **Exact match** to `TARGET.md` L23 and `scout-e-1-probe.md` L21.
- **Distinctness of `arXiv:2606.29157v2` (June 28, 2026):** Inspected extracted LaTeX source (`sections/contributions.tex:44`, `sections/n-free.tex:1–14`, `stoc-27.tex:34`): settles ONLY Felsner–Manneville's **other** conjecture (`#LE` on height-3 $N$-free posets is $\#\mathsf{P}$-complete). **`0` mentions** of `activity` or bounded-activity recognition.

## 2. Verified Prerequisite Citations (Crossref `200 OK`)

| Citation | DOI / Venue | Status |
|---|---|---|
| Felsner & Manneville (2015) | `10.1007/s11083-014-9321-0`, *Order* **32**(2):147–155 | **OK** (`200`) |
| Bodlaender (1996) | `10.1137/S0097539793251219`, *SIAM J. Comput.* **25**(6):1305–1317 | **OK** (`200`) |
| Bodlaender & Kloks (1996) | `10.1006/jagm.1996.0049`, *J. Algorithms* **21**(2):358–402 | **OK** (`200`) |
| Habib & Jegou (1985) | `10.1016/0166-218x(85)90030-7`, *Discrete Appl. Math.* **12**:279–291 | **OK** (`200`) |
| Sysło (1984) | `10.1007/bf00396269`, *Order* **1**:7–19 | **OK** (`200`) |
| Valdes, Tarjan, & Lawler (1982) | `10.1137/0211023`, *SIAM J. Comput.* **11**(2):298–313 | **OK** (`200`) |

*(Note: Bodlaender 1996 + Bodlaender–Kloks 1996 are peer-reviewed and give linear-time `pw <= k` nice path decomposition; `scout-e-1-probe.md` plans a self-contained proof of typical-sequence equivalence so no exact Bodlaender–Kloks lemma numbering is relied upon.)*

## 3. Novelty Checks Run (`2026-12-14T17:08Z–17:14Z`)

1. **`CONTESTED.md`:** absent.
2. **Untruncated `origin/main:RESULTS.md` (`11,126` lines) & `origin/main:targets/`:**
   - `1311.1612|felsner|manneville|bounded activity|arc diagram|2606.29157|9321-0` → only `L10879–10881` (`Bosek–Felsner–Knauer–Matecki`, semiantichains, orthogonal). `n-free` hits are all `"division-free"`, `"conjunction-free"`, `"collision-free"`, etc. **`0` prior resolutions.**
   - `targets/` (both `origin/main` and local) → **`0` collisions.**
3. **`tools/novelty_grep.py` (`486` snapshot files):**
   - `"1311.1612" "9321-0" "Manneville" "Felsner" "bounded activity" "arc diagram" "2606.29157" "N-free order"` → `10` lines across `5` files (incl. `hexagonmath` `2612.00626` *Felsner–Fishburn–Trotter 1999*, orthogonal). **`0` matches.**
4. **`watch/snapshots/hexagonmath/works.json` (`3,972` works):**
   - `1311.1612`, `manneville`, `9321-0`, `bounded activity`, `arc diagram`, `2606.29157` → **`0` each**; `felsner` → `2612.00626` (planar ellipse orders, orthogonal).
5. **Live `tools/isitsolved_watch.py query`:**
   - `"1311.1612"`, `"Felsner Manneville"`, `"2606.29157"` → **`0` each**; `"bounded activity"` / `"N-free poset"` → OR-matched noise only (percolation, restricted-perfect, multifuncoids, etc.).
6. **Exhaustive Forward Citations (`S2 = 16/16`, `OC = 5/5`, `200 OK`):**
   - **`S2 DOI:10.1007/s11083-014-9321-0` (`16/16`):**
     - `2026`: `2611.23653v1` (*Faster polynomial-space algorithms for poset problems*, abstract verified — $O^*((2\sqrt{2})^n)$ `#LE` & jump number); `2606.29157v2` (height-3 `N`-free `#LE` `#P`-c, TeX verified — `0` activity); `2604.05645v1` (*TSP space-time tradeoff*, abstract verified).
     - `2024`: `10.1007/s11538-024-01374-1` / `2403.14491` (phylogenetic tree-child networks `#LE`).
     - `2016–2020`: `Order 2020` (`Kravitz–Sah`, `10.1007/s11083-020-09527-2`), `SWAT 2020` (`1912.13117`, exact exp. poset algos), `Algorithmica 2018` (`Eiben+`, `10.1007/s00453-018-0496-4`, `#LE` by tw), `EJC 2020` (`1802.06312`, Dittmer–Pak), `DAM 2018` (`Maafa+`, Shapley value), `1803.09623` (Tutte-like poly), `IJCAI 2016` / thesis (`Kangas+`).
     - **`0/16` touch bounded-activity recognition!**
   - **`OC 10.1007/s11083-014-9321-0` (`5/5`):** subset of above (`s11538-024-01374-1`, `s11083-020-09527-2`, `swat.2020.30`, `dam.2018.03.022`, `s00453-018-0496-4`) — **`0/5`.**
7. **arXiv API (`tools/arxiv_fetch.py`):**
   - `all:"N-free" AND (all:"activity" OR all:"arc diagram" OR all:"Felsner" OR all:"Manneville")` → `4` total (`1311.1612v1`, `2606.29157v2`, plus 2 nitrogen/materials papers).
8. **GitHub Live Search (`gh api`):**
   - `repo:Okidoki9903/unsolved-science`: PR `"Felsner"` (`0`), PR/issue `"Manneville" OR "1311.1612" OR "arc diagram" OR "bounded activity" OR "s11083-014-9321-0"` (`0/0`).
   - `repo:1337isnot1337/solved-conjectures`: PR (`0`), issue (`2`: `#1873` Davies–Kang, `#139` Minc's list — unrelated).
   - Global PR/issue `"1311.1612"` (`0/0`); code `"s11083-014-9321-0"` (`2`, DBLP only); code `"bounded activity" "poset"` (`32`, top hit `alizeisnotalice/Math-Research-Skills/.../sources.json` inspected — citation metadata only, no resolution).
9. **Web search (`google_search`):**
   - `"N-free orders" "bounded activity"...`, `"Linear Extensions of N-free Orders"...`, `"N-free" "activity" "pathwidth"...`, `"10.1007/s11083-014-9321-0"...` → **`0` resolutions.**

## 4. Honest Coverage Gaps (re-check at Gate 3)

- `S2 ARXIV:1311.1612` returned HTTP `429` (covered by `S2 DOI:10.1007/s11083-014-9321-0 = 16/16`, `OC = 5/5`).
- Paywalled Springer *Order* **32**(2):147–155 final PDF (checked `arXiv:1311.1612v1/n-free.tex` verbatim and confirmed matching Springer/NDLI abstract; re-note if any subtle difference between v1 and final journal could exist — unlikely given identical abstract and `2606.29157` references).
- Non-English papers, direct X/Twitter posts, and unpublished preprints submitted after `2026-12-14T17:14Z` are outside bounded coverage.
