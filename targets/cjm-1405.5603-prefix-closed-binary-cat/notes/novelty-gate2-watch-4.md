# Gate 2 Novelty Receipt — `watch-4`

- **Target:** `targets/cjm-1405.5603-prefix-closed-binary-cat/`
- **Primary Source:** `arXiv:1405.5603v1` (*EPTCS* 151, AFL 2014, pp. 201–215, `doi:10.4204/EPTCS.151.14`), §5 L860–874 & Table 2 L1390
- **Watcher:** `watch-4` (independent of author `scout-2` and checker `check-1`)
- **Checked (UTC):** `2026-12-20T18:37:35Z` – `2026-12-20T18:40:10Z`
- **VERDICT:** **PASS (with disclosed paywalled-citer caveat: *TCS* 787:89–110, 2019)**

## Crucial Contrast vs. `comp` and `union` in Mlynárčik (2017) PhD Thesis

Downloaded and read Peter Mlynárčik's open-access PhD thesis (`https://im.saske.sk/~jiraskov/students/phd_thesis_mlynarcik.pdf`, `last-modified: Fri, 05 May 2017 15:31:08 GMT`, 104 pp.):
- Unlike complementation (**Theorem 5.10(a)**, `|Σ| = 2`, **ALREADY RESOLVED**) and union (**Theorem 5.5**, `|Σ| = 2`, **ALREADY RESOLVED**), concatenation **Theorem 5.7 & Figure 5.3** (p. 53) and **Table 5.1** (p. 59) STILL give **`|Σ| = 3`** (`Prefix-closed | K·L = m+n | 3`) using ternary alphabet `{a, b, c}`!
- **Section 5.4 Concluding remarks and open problems** (p. 59) explicitly states: *"In all the cases where we used a larger alphabet for describing witness languages, it remains open whether the obtained upper bounds can be met also by languages defined over smaller alphabets."*
- Because thesis intro p. 4 ties Chapter 5 to **CIAA 2016** (`Hospodár–Jirásková–Mlynárčik`, LNCS 9705, pp. 125–137, `doi:10.1007/978-3-319-40946-7_11`), CIAA 2016 did NOT prove binary tightness for prefix-closed concatenation either.

## Sources Checked & Queries

1. **Local snapshots (`tools/novelty_grep.py`):** Queried `1405.5603 "prefix-closed" "Čevorová" "Cevorova" "Jirásková" "Jiraskova" "Mlynárčik" "Mlynarcik" "2608.23071"` -> 3 unrelated `isitsolved/claims.md` lines (`jiraskova-2011-union-free-difference`, `hal-01905641v1`).
2. **`isitsolved.com` live (`tools/isitsolved_watch.py query`):** `1405.5603` -> `counts={}`; `2608.23071` -> `counts={}`.
3. **arXiv (`tools/arxiv_fetch.py`):**
   - `1405.5603`: still `v1` (`2014-05-22`).
   - `all:"prefix-closed" AND all:concatenation AND all:nondeterministic`: `1` hit (`1405.5603v1`).
   - `all:"prefix-closed" AND all:complement AND cat:cs.FL`: `3` hits (`1405.5603v1`, `1010.3263v1`, `0912.1034v1`).
   - `au:Hospodar AND cat:cs.FL`: `1` hit (`2608.23071v1`, AFL 2026 proceedings front-matter, 0 hits in `source.txt`).
   - `au:Mlynarcik AND cat:cs.FL`: `1` hit (`1405.5603v1`).
   - `au:Olejar AND cat:cs.FL`: `2` hits (`2608.23071v1`, `2105.06184v1` QFA).
4. **Semantic Scholar + OpenCitations v2 + CrossRef:**
   - `10.4204/EPTCS.151.14`: 6 S2 citers / 4 OC / 4 CR (DCFS 2015, CIAA 2016, CIAA 2019, *TCS* 2019 `10.1016/j.tcs.2018.12.027`, *TCS* 2021 `10.1016/j.tcs.2021.02.002`, LATIN 2024 `2401.02163`).
   - `10.1007/978-3-319-40946-7_11` (CIAA 2016): 6 S2 citers / 3 OC / 3 CR (incl. `1509.03254`, CIAA 2017, LNCS 11011, *TCS* 2019, CIAA 2019, *TCS* 2021).
   - `10.1016/j.tcs.2018.12.027` (*TCS* **787**:89–110, 2019): 4 S2 / 7 OC / 7 CR. All 7 OC citers resolved via CrossRef: `Hospodár–Mlynárčik–Olejár` DCFS 2022 (`10.1007/978-3-031-13257-5_9`, distinct subregular classes: combinational, fg left ideal, group, star, comet, ordered, power-separating), `Olejár–Szabari` 2022/2023 (closure properties), `Hospodár–Olejár` *TCS* 2023 (`10.1016/j.tcs.2023.114050` cut op; `10.1016/j.tcs.2023.114075` subregular ops), `Hospodár` 2019/2021 (power/positive closure/quotients).
   - CrossRef keyword search `"prefix-closed concatenation binary nondeterministic state complexity"` (top 8): no resolving hit (`10.14232/actacyb.23.1.2017.3` is Brzozowski–Sinnamon 2017, **deterministic** quotient/state complexity, checked HTML abstract).
   - `1509.03254` (Gao et al. cached `.tex`): `0` hits for prefix-closed binary concatenation.
5. **OpenAlex:** HTTP `429` (still rate-limited until ~`2026-12-21T04:40Z`).
6. **HexagonMath / Zenodo / Figshare / GitHub:**
   - HexagonMath `q=prefix-closed`: `0` works.
   - Zenodo `"prefix-closed" AND "nondeterministic"`: `0` hits.
   - Figshare `"prefix-closed concatenation nondeterministic"`: `[]`.
   - GitHub `search/repositories?q="prefix-closed automata OR 1405.5603"`: `21` hits (DNS/LLM/unrelated).
7. **Web search (`search_web`):** 6 targeted queries (`prefix-closed concatenation binary m+n`, `Nondeterministic complexity in subclasses of convex languages concatenation`, `Operations on Subregular Languages...`, `Nondeterministic operational complexity...`, `optimal alphabet concatenation closed`, `10.1016/j.tcs.2018.12.027`). All snippets consistently cite ternary subword-closed witnesses for `m + n` concatenation; **no** source quotes a binary `m + n` witness for prefix-closed NFA concatenation.

## Disclosed Residuals (Must Re-check at Gate 3 if Possible)

- **Paywalled full text NOT read:** `Hospodár–Jirásková–Mlynárčik`, *TCS* **787**:89–110 (2019), `doi:10.1016/j.tcs.2018.12.027` (published 2 years *after* Mlynárčik's 2017 thesis, S2 abstract says *"Most of our witnesses are described over optimal alphabets"*; `www.saske.sk/~mi/preprints/2018/app/2018-03.pdf` returned `404`). While web snippets indicate ternary subword-closed witnesses for concatenation (`m+n`), **we could not inspect Table 1 / the closed-languages concatenation theorem directly in the Elsevier PDF**.
- Also paywalled/unread: `10.1007/978-3-319-40946-7_11` (CIAA 2016, though ruled out as `|Σ|=3` by the 2017 thesis Table 5.1), `10.1007/978-3-319-60134-2_12` (CIAA 2017), `10.1007/978-3-319-98355-4_2` (LNCS 11011, 2018), `10.1016/j.tcs.2021.02.002` (*TCS* 2021), `10.1007/978-3-031-13257-5_9` (DCFS 2022), `10.1016/j.tcs.2023.114075` (*TCS* 2023).
- OpenAlex returned HTTP `429`.
- AFL 2026 (`2608.23071v1` / *EPTCS* 451): only proceedings front-matter is in the arXiv e-print, not individual papers.
