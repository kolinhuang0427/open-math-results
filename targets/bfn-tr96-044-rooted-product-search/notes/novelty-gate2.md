# Gate 2 Novelty Receipt — `bfn-tr96-044-rooted-product-search`

- **Checked UTC:** `2026-12-12T01:28:10Z`
- **Checker:** `watch-2`
- **Verdict:** **`PASS`** (0 prior disproofs of additive `O(1)` tightness of `w(P_1 × P_2) <= w(P_1) + w(P_2)` for rooted posets/trees found across all checked sources)
- **Exact Target:** Ben-Asher, Farchi & Newman (`ECCC TR96-044` §6 Open Problem 3, p. 10; Rev. 1 §6 Open Problem 4, p. 13; *SICOMP* 28(6):2090–2102, 1999, `DOI:10.1137/S009753979731858X`): explicit rooted trees `T_k` with `w(T_k) = k^2 + 3k + 3` and `w(T_k × T_k) <= 2w(T_k) - (k + 1)` (`gap >= k + 1 = Ω(√w(T_k)) -> ∞`).

## Sources & Exact Queries

1. **Local Watch Snapshots (`tools/novelty_grep.py`, 452 files):**
   - Command: `.venv/bin/python tools/novelty_grep.py "TR96-044" "9731858X" "Ben-Asher" "Farchi" "rooted poset" "product of posets" "Optimal Search in Trees" --max-per-file 5 --max-total 15`
   - Result: `0` relevant hits (`WilfArchive` substring match on `farchi`, unrelated `math.LO`).
2. **`isitsolved.com` Live Query (`tools/isitsolved_watch.py query --no-fail`):**
   - Terms: `"TR96-044"`, `"Ben-Asher Farchi"`, `"Optimal Search in Trees"`, `"product of posets search"` -> `0` relevant hits.
3. **Published Version & Citation Tracking (`DOI:10.1137/S009753979731858X`):**
   - Counts: `CR=44`, `OA W322156364 c=79`, `S2 c=79`, **`OC n=46` — ALL `2018+` & keyword-matched OC citers resolved:**
     - `2026-02` `Dereniowski–Wrosz` *TCS* (monotonic query times), `2026` `Szyfelbein` (non-uniform costs), `2025` `arXiv:2504.17887` (`k`-up-modular costs), `2025` `arXiv:2511.06564` (non-uniform average-case), `2025` `Lu–Wang–Tao` (interactive graph search), `2025` `Boczkowski–Feige–Korman` (noisy advice), `2025` `Høgemo` (avg search time), `2024` `Cardinal–Merino–Mütze` (elimination trees), `2023` `Lu–Martens–Niewerth` (POMS), `2023` `Bose–Cardinal–Iacono`, `2023` `Courtiel–Dorbec–Lecoq` (git bisect), `2023` `Borowiecki–Dereniowski–Osula` (bicriteria tree-depth), `2022` `arXiv:2203.06006`, `2021` `arXiv:2107.05753`, `2017` `Dagan–Filmus–Gabizon`, `2016` `Emamjomeh-Zadeh–Kempe–Singhal` & `Cicalese–Keszegh–Lidický`, `2008` `Dereniowski` (`10.1016/j.dam.2008.03.007`), `2007` `Cheng–Chen–Yin` (`10.1016/j.tcs.2006.10.027`, division poset), `2006` `Onak–Parys`.
     - **0 disproofs of `w(P_1 × P_2) >= w(P_1) + w(P_2) - O(1)`.**
   - Also inspected **`arXiv:2610.12438`** (Nov 3, 2026, *Parallel Edge Ranking of Trees*): uses vertex-gluing *rooted product* `T ⊙ T` (where `er(T ⊙ T) = 2 er(T)`), NOT Cartesian poset product `P_1 × P_2`.
4. **GitHub (`gh search code`):** `"TR96-044"`, `"S009753979731858X"` -> bibliography refs only.
5. **Web Search (`google_search`, 5 queries):** `"Ben-Asher" "Farchi" "Newman" "product" "posets" OR "trees"`, `"searching in posets" "product" "additive" OR "tight" OR "w(P_1" OR "Cartesian"`, `"search number" OR "optimal search" "product of trees" OR "product of posets"`, `"edge ranking" "Cartesian product" "trees" OR "rooted trees"`, `"TR96-044" OR "S009753979731858X" "product"` -> `0` prior disproofs.

## Uncovered Gaps

- `10.4230/lipics.stacs.2025.29` and `10.4230/lipics.mfcs.2017.20` returned HTTP `404` on Crossref (verify titles on DROPS during Gate 3 if desired).
- `S2 /citations` returned HTTP `429` (`~33` non-OC citers outside `OC=46` vs `OA=79` remain unlisted; check `OA cites:W322156364` or `S2 e9e0a13854da039f3fc5974343d858db8ac48325` during Gate 3).
- Full text of paywalled `Dereniowski (2008)` (`10.1016/j.dam.2008.03.007`) and `Cheng–Chen–Yin (2007)` (`10.1016/j.tcs.2006.10.027`) not read in full.
- X/Twitter not directly browsed (web search only).
