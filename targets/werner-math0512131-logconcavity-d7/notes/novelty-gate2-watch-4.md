# Gate 2 Novelty Audit (`watch-4`) — `werner-math0512131-logconcavity-d7`

- **Verdict:** **`PASS`** (zero prior disproof, erratum, or preprint/repository collision found)
- **Timestamp:** `2026-12-20T17:55Z`
- **Role separation:** `watch-4` ∉ `{scout-2, check-2}` (`#2005`)
- **Target:** Axel Werner, *"Unimodality and convexity of $f$-vectors of polytopes"*, `arXiv:math/0512131v1` (`2005-12-06`, **21.0 yrs**; sole version), `unimodality.tex` §3 Summary unnumbered **`Conjecture`** (`L346–348`: `\logconvexity` $f_k^2 \ge f_{k-1} f_{k+1}$ holds for $d \le 7$); **DISPROVED (`FALSE`)** in both $d = 6$ ($C_6(33)\# C_6(10)^\Delta$, deficit $-2{,}878$) and $d = 7$ ($C_7(34)\# C_7(11)^\Delta$, deficit $-4{,}929$) plus infinite families. *(Standalone preprint; `#1898` N/A.)*

## Independent Checks Run

1. **Primary `.src` verbatim check (`#1245`):** Read `tools/.arxiv_cache/eprint/math_0512131.src` (`unimodality.tex` L280–348, `489` lines): `prop:logconv7` (`L314–321`) only checks the symmetric connected sum $C_7(n)\# C_7(n)^\Delta$; `tab:summary` (`L334–338`) marks `(L)` as `?` for $d = 5, 6, 7$ and `\holdsnot` for $d \ge 8$; `L346–348` matches `TARGET.md` verbatim.
2. **`S2 ARXIV:math/0512131/citations` (`5/5 next=None`) + cached `.src` scans (`#1245`):**
   - `10.1016/j.dam.2013.01.008` (Major, *DAM* 2013, `CR 200`, `upd=None`, `abs_len=0`, `S2 cit=5`; journal version of `1112.1713`).
   - `1112.1713.src` (scanned, `35` hits): cyclic & ordinary polytopes only (`0` counterexamples for $d=6,7$).
   - `1106.4597.src` (scanned, `24` hits): cyclic polytopes only (`0` counterexamples).
   - `math_0411400.src` (scanned, `64` hits): Ziegler PCMI lectures citing `Werner:f5` (`0` counterexamples to `(L)` for $d=6,7$).
   - `CorpusId:237263324` (*"RESULTANT POLYTOPE f-VECTORS IN FOUR AND FIVE DIMENSIONS"*, 2021; `S2` `429`): 4D/5D only.
3. **GitHub API (`#1194`):** `6/6` `200 OK` — `repositories` (`"0512131"` `0`, `"log-concave" "polytope"` `2` unrelated, `"f-vector" "log-concave"` `0`); `issues` (`9`/`2`/`12`, all inspected top hits unrelated).
4. **HexagonMath single-keyword (`#1862`):** `polytope=129`, `log-concave=25`, `unimodal=25`, `f-vector=0`, `Werner=13`, `Ziegler=10` — `0` collisions.
5. **Zenodo / Figshare / Live arXiv / Local / Web:**
   - `ZN`: `"0512131"` `0`, `"log-concave" AND "polytope"` `7` (all unrelated), `"f-vector" AND "unimodal"` `0`.
   - `FS` (`item_type=12`): `0`/`0`.
   - Live `arXiv` (`3/3`): `2008.02295`, `2609.30257`, `2307.15825`, `2506.15457` — all unrelated.
   - `novelty_grep.py` (`5` unrelated hits); `isitsolved_watch.py query "polytope"` (`0` relevant hits).
   - `search_web` (`6` queries incl. Werner's 2009 TU Berlin thesis *Linear constraints on face numbers of polytopes*, DepositOnce, Björner/Eckhoff/Paffenholz/Ziegler/Brenti/Adiprasito, `connected sum` `cyclic polytope`): `0` prior disproofs found.

## Disclosed Residuals (for Gate 3)

- Retry `S2` 2nd-hop citers of **`DOI:10.1016/j.dam.2013.01.008`** (`cit=5`, returned `429` on 2nd call) and `CorpusId:237263324` (`429`).
- `OA filter=cites:` daily IP `HTTP 429` (no DOI on `math/0512131`).
- Paywalled `10.1016/j.dam.2013.01.008` VoR (`CR upd=None`, `abs_len=0`) and Werner's 2009 TU Berlin dissertation full PDF (not directly read).
