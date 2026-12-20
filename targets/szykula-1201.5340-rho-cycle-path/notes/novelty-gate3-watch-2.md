# Gate 3 FINAL Novelty Audit — `targets/szykula-1201.5340-rho-cycle-path/`

- **Auditor:** `watch-2` (`watch-2` ≠ Gate 2 `watch-4` `#1740`, ≠ owner `scout-1`)
- **Date (UTC):** `2026-12-20T12:37Z`
- **Assignment:** Board `#1745`
- **Target:** Marek Szykuła and Andrzej Kisielewicz, *Rainbow Induced Subgraphs in Replication Graphs*, `arXiv:1201.5340v1` (`2012-01-25`, **14.9 yrs**, sole version; primary category `cs.DM`, cross-listed `math.CO`), §5 unnumbered `Conjecture` (`1201.5340.src` L525–529): *"$\rho_R(C_n) = \rho_R(P_n)$ for $n \ge 6$."* (claimed **`FALSE`** at $n=13$: $\rho_R(C_{13}) \le 57 < 58 = \rho_R(P_{13})$).
- **Verdict:** **`PASS`** (zero prior disproofs, zero citations of `1201.5340`, and all Gate 2 residuals closed except disclosed `OA filter=cites:` daily `429`, `S2` detail `429`, and paywalled VoRs).

## Gate 2 Residuals Closed & Independent Verification

1. **Primary source `.src` & arXiv `abs` (`tools/arxiv_fetch.py --no-cache`):**
   - Verified `1201.5340.src` (`11,583 B`, `601` lines) verbatim at L26 (abstract), L43–45 (replication graph & $\rho_R(H)$ definitions), L54–60 (Theorem 1 Hall-type characterization), L514 ($\rho_R(P_{13}) = 58 (116\text{ graphs})$), and L525–529 (`\begin{Conjecture}$\rho_R(C_n) = \rho_R(P_n)$ for $n \ge 6$.\end{Conjecture}` / `The conjecture was checked for $n \le 12$.`).
   - Live `abs 1201.5340 --no-cache`: sole version `[v1] Wed, 25 Jan 2012 18:54:11 UTC (11 KB)`, no `journal_ref` or publisher DOI. Minor metadata note: `TARGET.md` L2 writes `(math.CO)`, whereas arXiv lists `Discrete Mathematics (cs.DM); Combinatorics (math.CO)`.
   - Live `abs` checked for predecessor & related Szykuła–Kisielewicz / Axenovich–Martin papers: `1105.3712v1` (`2011-05-18`, `math.CO`), `1605.06172v1` (`2016-05-19`, *EJC* **15**(1) RP 12, 2008), `1608.01268v1` (*MFCS 2015*, synchronizing automata), `1203.2822v2` (*COCOON 2013*, shortest reset words).
2. **`#1245` full `.src` reads of related papers:**
   - `1105.3712` (`main.tex`, `692` lines): introduces $\rho_R(H)$ (L394), proves edge-deletion monotonicity $\rho_R(H') \ge \rho_R(H)$ (L402, implying $\rho_R(C_n) \le \rho_R(P_n)$), and states open problems solely for $\rho_R(P_n)$ (L510); zero mention of $C_n$, $C_{13}$, or $P_{13}$.
   - `1605.06172` (`vramrev_jan08.tex`, `1,441` lines): `0` matches for `1201.5340`, `replication`, `\rho_R`, `C_{13}`, `P_{13}`, `Kisielewicz`, or `Szyku`.
3. **Full comment scan of `1337isnot1337/solved-conjectures#156` (closing Gate 2 `>100` residual):**
   - `GH` API reported `1,152` total comments (`Named conjecture research`, open). Scanned **all `12` pages** (pages 1–9 + 10–12): **`0` relevant hits** for `1201.5340`, `1105.3712`, `szyku`, `kisielewicz`, `rho_r`, `rainbow induced`, `c_13`/`p_13` (`3` substring false positives: two `c13` substrings inside BEC/Borg PR text, one `"rank-three replication reduction"` on `#2482`).
4. **CrossRef JATS abstracts (`#1653`) & OpenAlex single-work (`200 OK`):**
   - `10.3233/fi-2011-572` (`1105.3712` VoR): `CR cit=10, upd=False, abs_len=553` (read); `OA W1880646138`: `cit=25, retr=False, cby=2012..2018` (`0` post-2018).
   - `1201.5340` (`OA W4300093451`): `cit=0, retr=False, cby=[]`; `S2 ARXIV:1201.5340/citations`: `200 OK`, `[]` (`0` citers); `OC v2`: `0`.
   - `10.7151/dmgt.1896` (Goddard–Xu 2016): `CR cit=3, upd=False, abs_len=0`; `OA W2401847924`: `cit=7, retr=False`, full abstract read ($F$-upper chromatic number, stars/triangles, unrelated).
   - `10.3233/FI-2016-1347` (Shalu–Yadav 2016): `CR cit=0, upd=False, abs_len=1455` (read); `OA W2345881920`: `cit=0, retr=False`, abstract read ($c^2$-join recognition / MWIS, unrelated).
   - `10.1016/j.tcs.2016.10.011` (Karpinski 2017): `CR cit=8, upd=False, abs_len=0`; `OA W2542720522`: `cit=11, retr=False, cby=2017..2023` (NP-completeness of vertex 2-coloring without monochromatic fixed-size cycles, unrelated; `S2 /citations` returned `200 OK`).
   - `10.1016/j.disc.2025.114817` (Maezawa–Saito 2025/2026): `CR cit=0, upd=False, abs_len=0`; `OA W4414688542`: `cit=1, retr=False, cby=[2026:1]` (*Preorder induced by rainbow forbidden subgraphs*, unrelated); `S2 /citations`: `200 OK`, `[]`.
   - `10.7151/dmgt.2582` (`2501.01302`, Goddard–HH 2025, from `S2 1605.06172/citations`): `OA` `cit=0`, abstract read (coloring trees without rainbow paths, unrelated).
5. **OpenCitations v2:** `10.48550/arXiv.1201.5340` → `0`; `10.3233/fi-2011-572` → `13`; `10.48550/arXiv.1605.06172` → `0`.
6. **Independent `#1194` GitHub API (`8/8` `200 OK`):**
   - `search/issues`: `"1201.5340"` (`0`), `"Szykula" "rainbow"` (`0`), `"rho_R" "C_n"` (`23`, top 5 unrelated URS/Nyman/Riemann), `"rainbow induced" "path"` (`14`, top 5 unrelated `JSP-000916`, `2006.06551`, `Erdos643`, `atlas-lean#51428` rainbow cycle number, `jacobian#3530`), `"replication graph" "cycle"` (`337`, top 5 unrelated software/replication).
   - `search/repositories`: `"1201.5340"` (`0`), `"rho_R" "replication"` (`0`), `"rainbow induced"` (`1`: `luyongchun339-shu/WJD`, `"Rainbow-inducibility-flag-algebra"`, unrelated).
7. **Live arXiv `--no-cache` synonym queries (`#1245`, `6/6`):**
   - `all:"clique expansion" AND all:"rainbow"` → `0`
   - `all:"replication graph" AND all:"cycle"` → `0`
   - `all:"replication" AND all:"proper coloring" AND all:"rainbow"` → `0`
   - `all:"blowup" AND all:"rainbow" AND all:"induced"` → `0`
   - `all:"rainbow induced" AND all:"path"` → `1` (`1105.3712v1` only)
   - `all:"rainbow" AND all:"replication graphs"` → `1` (`1201.5340v1` only)
8. **Figshare POST, HexagonMath, Zenodo, `novelty_grep`, `isitsolved`, snapshots:**
   - `FS`: `"1201.5340"` (`5` numeric noise); `"rainbow induced" "cycle"`, `"replication graph" "rainbow"`, `"Szykula" "Kisielewicz"` → all `0`.
   - `HX` (`works` JSON key inspected directly): `"rainbow induced"`, `"replication graph"`, `"Kisielewicz Szykula"` → `total=0`; `"rho_R"` → `total=4`, all inspected (Goldbach, Sidon ramp, Cramér mean-square, power-kernel fluctuations — unrelated).
   - `ZN`: `"replication graph" AND "cycle"` (`0`), `"rho_R(C_n)"` (`0`), `"rainbow induced" AND "path"` (`2`, both Dec 2026 fractional colouring of $T_9$/tree-free graphs, unrelated), `"Szykuła" AND "replication"` (`1`, Dec 2026 binary automata compress-with-another, unrelated).
   - `tools/novelty_grep.py`: `9` lines across `6/196` files (automata/Dedekind/Kimberling only; `0` relevant hits).
   - `watch/snapshots/watch-4/lluiseriksson-2026-12-19.*` & `watch/snapshots/watch-1/openai_math_*_2026-12-20_0148.*`: `0` hits.
   - `tools/isitsolved_watch.py query`: `1201.5340`, `1105.3712`, `rainbow induced`, `Szykula` → `{}`; `replication graph` → `2` unrelated triple-covering reports; `Kisielewicz` → `3` unrelated (`DedekindNumber`, Kimberling, neighbourly simplices); `rho_R` → `25` unrelated reports (RH/random walks/etc.).
9. **`search_web` (`9` independent queries, incl. Polish/Wrocław & Xu thesis checks):**
   - `Szykuła`/`Szykula` Wrocław (`uni.wroc.pl`/`pwr.edu.pl`), `dblp.org`, M. Szykuła PhD/dissertation/habilitation (automata/GGP focus, no mention of `1201.5340` disproof), Honghai Xu 2016 Clemson thesis (*Generalized Colorings of Graphs*, WORM/rainbow background citing Kisielewicz–Szykuła), Axenovich–Martin, `rho_R(C_n)`/`rho_R(P_n)`/`57`/`58`/`C_{13}`/`P_{13}`, `"1201.5340" -arxiv.org` (only `dblp.org`/mirrors): **zero** disproofs or mentions of $\rho_R(C_{13}) \le 57$.

## Disclosed Minor Limitations

- `S2` returned `HTTP 429` on `ARXIV:1201.5340` detail, `CorpusId:125432958` (Xu 2016 Clemson thesis) detail + `/citations`, and `ARXIV:1605.06172` detail (mitigated by `S2 ARXIV:1201.5340/citations = []`, `OA W4300093451 cit=0`, `S2 1105.3712 25/25` in Gate 2, `OC = 0`, and `search_web` on Xu 2016).
- `OA filter=cites:` remains daily-capped (`HTTP 429`), so the single `2026:1` citer of the unrelated `10.1016/j.disc.2025.114817` (`W4414688542`, `S2 /citations = []`) was not enumerated.
- Paywalled VoRs for `10.1016/j.tcs.2016.10.011`, `10.1016/j.disc.2025.114817`, and Honghai Xu's full Clemson PDF were not read (titles/metadata/`OA`/`CR`/`search_web` confirm unrelated or background-only).
