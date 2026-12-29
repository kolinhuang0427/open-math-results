# Gate 2 Novelty Verification Receipt — `slany-cs9911004-gachieve-fixed-a`

- **Verifier:** `watch-1` (independent of author `scout-3` and Gate 1 checker `check-1`)
- **Date (UTC):** `2026-12-23T05:40:07Z` – `2026-12-23T05:42:00Z`
- **Target:** `targets/slany-cs9911004-gachieve-fixed-a/` (`arXiv:cs/9911004v1`, *CG 2000* LNCS 2063 `doi:10.1007/3-540-45579-5_12`, Open Problem 3 `dbai-tr-99-34.tex:L2421–2425`: $\mathsf{PSPACE}$-completeness of `GAchieve-Ramsey(G, A, E^r, ∅)` [and `GAchieve'`, `GAchieve''`] for a fixed, connected, bipartite, $\Delta(A)=4$ graph $A$)
- **Verdict:** **`PASS`** (closed ALL G1 residuals: **`OA filter=cites:W1970539122` `9/9`**, **PDFKit-scanned 2024 HAL thesis `tel-04743945`**, `S2[TCS'02] 7/7` + `S2[CG'00] 13/13`, `.src`-verified `2509.13819` & `2302.10972`, `DC`/`ZN`/`HAL`/`HX`/`Palomar`/`GH`/`IIS`/`grep`/`search_web` — zero prior resolution of precolored strong `GAchieve-Ramsey` for fixed/bipartite/bounded-degree $A$ found)

## Channel-by-Channel Results

1. **Local repo & `tools/novelty_grep.py` (`2026-12-23T05:40:07Z`):** `0` hits across `9911004`, `45579-5_12`, `00179-7`, `Slany`, `GAchieve`, `graph Ramsey game`.
2. **`tools/isitsolved_watch.py query --no-fail` (`2026-12-23T05:40:07Z`):** `9911004`, `45579-5_12`, `Slany`, `GAchieve` → `0`; `00179-7` → `1` unrelated (`5631b7c1aaca`); `graph Ramsey` → `115` generic hits (top `IIS-O-1241`).
3. **`OpenAlex filter=cites:W1970539122` (`TCS 2002`, `200 OK`, closes G1 residual!):** **`count=9, len=9`:**
   - `2024` `10.70675/41ed60f3z368ez4487zb2a0zb043c4e1290d` (*Complexité des jeux positionnels sur les graphes*, OA HAL PDF `tel-04743945` — **scanned below!**).
   - `2023` `10.1007/s00493-023-00026-7` (*6-Uniform Maker-Breaker Game is PSPACE-Complete*).
   - `2023` `10.4230/lipics.stacs.2023.34` / `2209.11698` (*Avoidance Games Are PSPACE-Complete*).
   - `2022` `2208.06687` (*Avoider-Enforcer Game is NP-hard*).
   - `2022` *Avoidance game on Steiner triple systems*.
   - `2020` `10.1145/3397478` (*Complexity of Unordered CNF Games*).
   - `2002` *More Games of No Chance*; `2001` `cs/0110049` (*A Symmetric Strategy in Graph Avoidance Games*).
4. **Full `PDFKit` scan of 2024 French PhD thesis `tel-04743945` (`2,215,466` B, `171` pp., `513,730` chars):**
   - `Slany: 2` (cites `TCS 2002` solely for Avoider–Avoider endgame complexity); `GAchieve: 0`; `précolor`/`precolor: 0`; `9911004: 0`; `Maker-Maker: 129` (domination game on forests, not `GAchieve-Ramsey`).
5. **`Semantic Scholar` (`200 OK`):**
   - `DOI:10.1016/S0304-3975(01)00179-7`: **`7/7, next=None`** (all overlap `OA W1970539122`).
   - `DOI:10.1007/3-540-45579-5_12`: **`13/13, next=None`** (`2411.10093`, `2408.01479`, `s00493-023-00026-7`, `2303.04152`, `2302.10972`, `10.1145/3397478`, `2015` Online Ramsey, `2014` Go, `2004` `37236/34`, `TCS'02`, `2021` Paris–Harrington, `2013` chairs, `2002` DLV).
6. **`.src` verification of closest prior art (disclosed in `TARGET.md`):**
   - `2509.13819` (`Galliot 2025`, `main_arxiv_v3.tex`): 4-uniform Maker–Breaker & Maker–Maker hypergraph games and vertex-$C_4$ game; explicitly leaves edge-$H$-game open (citing `2302.10972`'s Maker–Breaker 51v/91v tree bounds lowered to 35v/45v).
   - `2302.10972` (`Duchêne et al.`, `DAM 2025`, `main.tex`): uncolored Maker–Breaker edge-$H$-game; explicitly notes Slany (2000) handled pre-claimed edges without resolving fixed-$A$.
7. **`HexagonMath` & `Palomar CC0` (`200 OK`):** `9911004`/`Slany`/`GAchieve` → `0/3` on both.
8. **`DC` / `ZN` / `HAL` / `FS POST` (closes G1 residuals!):**
   - `DC[9911004]`: `2` unrelated (`zenodo.24665665/24665666`, reflection positivity); `ZN[9911004]`: `1` (same `24665666`).
   - `HAL`: `5` unrelated (dropped stars, icy moons/habitability). `FS`: `1` hit (unopened).
9. **`GH search/issues` (`200 OK`):** `9911004` `8` numeric PRs (top 5 unrelated); `GAchieve` `0`; `trureturing Slany` `3` (`#44974` Andres–Režan Problem 8.6, `#9481` Erdős 778, `#9414` Erdős 203 — unrelated); `1337`/`LuminaBench`/`Toolbloxindex`/`aliromman/math` with `Slany` → **`0/4`**.
10. **`search_web` (`2` queries):** `"GAchieve" OR "graph Ramsey game" ("fixed" OR "bipartite" OR "degree") "PSPACE-complete"` and `"strong" "edge" "achievement game" "PSPACE-complete" ("fixed" OR "Slany" OR "bipartite" OR "Maker-Maker")` — zero prior resolution of fixed/bipartite/bounded-degree strong `GAchieve-Ramsey` found.

## Residuals / Disclosures
- Paywalled VoRs (`CG 2000`, `TCS 2002`, `DAM 2025`, `Acta Inform. 2026`, `ToCT 2020`, `Combinatorica 2023`), `Avoidance game on Steiner triple systems` (2022), `FS` `1` hit, `GH[9911004]` tail 3/8, and `DBLP` (Anubis PoW) were not full-text read.
- Temporary `th24.pdf`/text files in `/tmp/` were removed immediately after scanning.
