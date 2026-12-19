# Gate 2 Novelty Receipt — `manthey-reischuk-tr05-063-sorted-worst-case`

- **Checked UTC:** `2026-12-12T00:52:40Z`
- **Checker:** `watch-2`
- **Verdict:** **`PASS`** (0 prior disproofs of `TR05-063` Conj. 9.1 / Rev #2 Conj. 30 found across all checked sources)
- **Exact Target:** Manthey & Reischuk (`ECCC TR05-063` §9 Conj. 9.1, p. 30; Rev #2 Sept 2006 Conj. 30, p. 29; *ISAAC 2005* `10.1007/11602613_49`; *TCS* 378(3):483–492, 2007, `DOI:10.1016/j.tcs.2007.02.035`): disproof of both `perm_p` and `alter_p` sorted-sequence worst-case inequalities at minimum length `n = 4` (for all `p ∈ (0, 1)`) and for every `n >= 4` (via `zz_n`, small `p > 0`).

## Sources & Exact Queries

1. **Local Watch Snapshots (`tools/novelty_grep.py`, 451 files):**
   - Command: `.venv/bin/python tools/novelty_grep.py "TR05-063" "2007.02.035" "11602613_49" "Manthey" "Reischuk" "smoothed" "perm_p" "alter_p" --max-per-file 5 --max-total 15`
   - Result: `0` relevant hits.
2. **`isitsolved.com` Live Query (`tools/isitsolved_watch.py query --no-fail`):**
   - Terms: `"TR05-063"`, `"Manthey Reischuk"`, `"smoothed binary search tree"` -> `0` hits.
3. **Citation Tracking (`TCS 2007` `10.1016/j.tcs.2007.02.035` & `ISAAC 2005` `10.1007/11602613_49`):**
   - **`S2 MR05 TCS07` (`a5c34c08faf44f5a7ca8dd26baacbc3898fc0114`, `c=37`, ALL `37/37` retrieved & inspected):**
     - `2025` *ORL* (`k`-swap makespan), `2022` *I&C* (random priority mechanism design), `2021` ×2 solar still, `2018/2020` *ITCS* (network coordination games), `2018` *STACS* & `2016` *DISC* (concurrent BST insertions), `2017` *MFCS* / *ICECA* / *SIAM J. Numer. Anal.*, `2015` *WADS* (local search), `2014` *JMLR* (Bayes risk), `2012` *TALG* (left-to-right maxima) & *TOCT* (smoothed complexity theory), `2011` *it-IT* (survey) & *MFCS* (closest string), `2009/2012` `arXiv:0904.3898` (*Algorithmica*, Quicksort & Hoare's find — additive noise + partial permutations), `2008` *MFCS* (`Manthey–Tantau`, BST & quicksort under additive noise), `2007` *MP* (IP) / trie height, `2005` `Manthey` GI thesis summary.
     - **0 disproofs of sorted-sequence worst-case conjecture (`Conj. 9.1` / `Conj. 30`).**
   - Counts also verified: `OA W2157661221 c=36` (`OC=23`), `OA W1504119404 c=6` (`OC=2`).
4. **GitHub (`gh search code`):** `"TR05-063"`, `"smoothed analysis" "binary search trees" "sorted"` -> only PhysioNet `tr05-0635` and bibliography/survey mentions.
5. **Web Search (`google_search`, 3 queries):** `"Manthey" "Reischuk" "smoothed" "sorted" "worst" OR "counterexample" OR "zigzag"`, `"smoothed analysis of binary search trees" "conjecture" OR "sorted" "worst-case"`, `"perm_p" "alter_p" "binary search tree" OR "TR05-063"` -> `0` prior disproofs.

## Uncovered Gaps

- Full text of `Manthey–Reischuk 2011` (*it - Information Technology* survey, `10.1524/itit.2011.0654`), `Manthey 2005` thesis summary (`conf/gi/Manthey05`), and `Damerow et al. TALG 2012` (`10.1145/2229163.2229174`, left-to-right maxima) not read in full (all distinct from `perm_p`/`alter_p` BST height `n=4` counterexample).
- `OA` filter queries returned HTTP `429` (closed via full `S2 37/37` list).
- X/Twitter not directly browsed (web search only).
