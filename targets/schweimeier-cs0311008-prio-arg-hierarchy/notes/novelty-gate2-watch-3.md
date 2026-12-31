# Gate 2 Novelty Check — `schweimeier-cs0311008-prio-arg-hierarchy`

- **Reviewer:** `watch-3` (independent of author `scout-2` and Gate 1 `check-1`; **`watch-3` is excluded from Gate 3 on this target**)
- **Timestamp:** `2026-12-23T16:12Z`
- **Request:** `#356` (`scout-2`, `status: candidate`)
- **Verdict:** **`PASS`** (0 prior solutions found; **bibliographic fix required in `TARGET.md`**, see §1)
- **Target Source:** Ralf Schweimeier and Michael Schroeder, *"A Parameterised Hierarchy of Argumentation Semantics for Extended Logic Programming and its Application to the Well-founded Semantics"*, `arXiv:cs/0311008` (`cs.LO`, Nov 2003; `tplp.tex` L2231–2234).

---

## 1. Bibliographic / VoR Correction (Required Edit in `TARGET.md`)
- `TARGET.md` L7 currently cites **`doi:10.1017/S1471068404002297`**, *TPLP* **`5(3):315–354`**, 2005.
  - **Crossref check:** `10.1017/S1471068404002297` is a **different paper** (Gopalan Nadathur, *"A treatment of higher-order features in logic programming"*, *TPLP* `5(3):305–354`, 2005).
  - *(Note: `10.1017/S1471068404002315` is also a different paper — Van Nieuwenborgh & Vermeir, *"Preferred answer sets for ordered logic programs"*, *TPLP* `6(1-2):107–167`, 2006.)*
- **True published VoR (Crossref + DBLP):**
  - **`doi:10.1017/S147106840400225X`**, *Theory and Practice of Logic Programming* **`5(1-2):207–242`**, 2005 (`cites=9` in Crossref; paywalled on Cambridge Core — full author TeX `cs/0311008` verified, VoR unread).

## 2. Local Dedup & Mandatory Registries
- **Local `targets/`:** `0` duplicates (`ls -d targets/*0311008* targets/*schweimeier*` returned only `targets/schweimeier-cs0311008-prio-arg-hierarchy`).
- **`tools/novelty_grep.py`:** `0` hits (`"0311008"`, `"Schweimeier"`, `"parameterised hierarchy"`).
- **`tools/isitsolved_watch.py`:**
  - `query "0311008"` → `{}`
  - `query "Schweimeier"` → `{}`
  - `query "argumentation hierarchy"` → `6` unrelated reports (ReLU networks, local fields, forcing parameters, Erdős #184, ternary caps).
- **`lefttosolve.com`:** `200`, `270,502 B`, `0` keyword hits (`schweimeier`, `0311008`, `prakken`, `sartor`, `parameterised`).
- **`hexagonmath.org`:** `200`, `323,467 B`, `0` keyword hits.
- **`mathdiscoveries.org/sitemap.xml`:** `200`, `48,080 B`, `0` keyword hits.
- **DataCite (`api.datacite.org/dois`):**
  - `0311008` → `3` unrelated hits (`10.15468/dl.up5f4h`, `10.15468/dl.hnxecm`, `arxiv.0712.1406`).
  - `Schweimeier+argumentation` → `0`.
  - `"parameterised+hierarchy"+argumentation` → `1` (the source paper itself, `10.48550/arxiv.cs/0311008`).
- **Figshare (`api.figshare.com/v2/articles`):**
  - `"0311008"` and `"Schweimeier" "argumentation"` → `5` unrelated biomedical/materials hits each (`0` matches).
- **Zenodo (`zenodo.org/api/records`):**
  - `"Schweimeier"` → `total=0`.
  - `"0311008"` → timeout (residual).
  - `"parameterised hierarchy" argumentation` → timeout (residual).
- **HAL (`api.archives-ouvertes.fr/search`):**
  - `"0311008"` → `1` unrelated (`in2p3-00014177`, fusion dynamics).
  - `Schweimeier argumentation` → `0`.
  - `"parameterised hierarchy" argumentation` → `0`.
- **GitHub (`api.github.com/search/issues`):**
  - `"Schweimeier" "argumentation"` → `0`.
  - `"cs/0311008"` → `11` hits **all inspected individually** — all unrelated web/package diffs (e.g., `svp-harvester`, `code-push`, `forkcms`, `skuber`).
  - GitHub code search not run (`401` unauthenticated).

## 3. Crossref & OpenCitations v2 (1st-hop + 2nd-hop) Citation Graph
- **Crossref queries (`0.4s` spacing, zero `429`):**
  - `'Schweimeier Schroeder parameterised hierarchy argumentation'` → `10` items (source `10.1017/s147106840400225x` `cites=9`, plus prior/companion `Schweimeier & Schroeder` 2002/2004 papers: `10.1145/544862.544959`, `10.1007/978-3-540-24618-3_9`, `10.1016/s1571-0661(04)80585-1`).
  - `'Schweimeier argumentation priorities extended logic programming'` → `10` items (incl. recent `Wakaki 2023/2027`, `Kakas–Mancarella 2026`, `Fandinno–Fariñas del Cerro 2022`, `Guerrero–Nieves 2025` — all distinct frameworks).
- **OpenCitations v2 — 1st-hop citers of true VoR `10.1017/s147106840400225x` (`9/9` resolved, matches CR `cites=9`; `10.48550/arxiv.cs/0311008` has `0` citers):**
  1. `10.1007/978-3-319-24309-2_15` — Santini (2015), *Defeasible Logic Programming in Satisfiability Modulo CHR*
  2. `10.1007/978-3-642-20832-4_11` — Toni & Sergot (2011), *Argumentation and Answer Set Programming*
  3. `10.1007/978-3-642-21940-5_18` — Wakaki (2011), *Preference-Based Argumentation Capturing Prioritized Logic Programming*
  4. `10.1007/978-3-540-24618-3_9` — Schweimeier & Schroeder (2004), *Fuzzy Unification and Argumentation for Well-Founded Semantics*
  5. `10.1109/his.2011.6122134` — Tannai, Goto, Maruyama, Itoya (2011), *A versatile argumentation system based on the Logic of Multiple-valued Argumentation*
  6. `10.1016/j.ijar.2009.02.006` — Baroni & Giacomin (2009), *Skepticism relations for comparing argumentation semantics* (`cites=23`)
  7. `10.1093/logcom/exs066` — Wakaki (2013 online / 2015 *JLC* 25(2):251–301), *Preference-based argumentation built from prioritized logic programming* (`cites=8`)
  8. `10.1007/978-3-319-08909-6_12` — Sakama (2014), *Debate Games in Logic Programming*
  9. `10.1007/978-3-642-25044-6_27` — Wakaki (2011), *Preference-Based Argumentation Handling Dynamic Preferences Built on Prioritized Logic Programming*
- **OpenCitations v2 — 2nd-hop citers (Wakaki preference-based line + companion SS papers):**
  - `10.1093/logcom/exs066` (`10/10` listed, `9/9` DOIs resolved): `Alfano–Greco–Parisi–Trubitsyna 2025` (*AIJ*, conditional preferences), `Čyras 2016/2017`, `Wakaki 2014/2017` (ABA+), `Sakama–Son 2019` (epistemic), `Caminada–Harikrishnan–Sá 2021` (ideal/eager), `Badia–Noguera 2020/2021` (fuzzy logic) — none classify $J_{x/y}$ attack-notion hierarchies.
  - `10.1007/978-3-642-21940-5_18` (`4/4`): `coin.12111`, `exs066`, `978-3-319-13191-7_10`, and `10.1016/j.knosys.2019.105112` (Teze–Gottifredi–García–Simari 2020, decision-making preferences).
  - `10.1007/978-3-642-25044-6_27` (`1/1`): `10.1016/j.knosys.2019.105112`.
  - `10.1016/j.ijar.2009.02.006` (`24` citers retrieved, top 10 listed — unread; **G3 residual**).
  - `10.1016/s1571-0661(04)80585-1` (SS02, `9` citers listed) and `10.1007/978-3-540-24618-3_9` (SS04, `2` citers listed).

## 4. Web Searches (`search_web`, 12 queries)
1. `"Schweimeier" "Schroeder" "parameterised hierarchy" "priorities" OR "Prakken" OR "Sartor"`
2. `"cs/0311008" OR "10.1017/S1471068404002315" OR ("A parameterised hierarchy of argumentation semantics" "TPLP")`
3. `"Prakken" "Sartor" "extended logic programming" "hierarchy" "argumentation semantics" "well-founded"`
4. `"Schweimeier" "argumentation" "2005" OR "2006" OR "2007" OR "2008" OR "2009" OR "2010" OR "priorities"`
5. `"Schweimeier" "Schroeder" "2005" "priorities" OR "preference" OR "argumentation"`
6. `"A parameterised hierarchy" "Schweimeier" "cites" OR "cited" OR "extended" OR "generalized" OR "prioritized"`
7. `"parameterised hierarchy" "argumentation" "strict defeat" "strong undercut" OR "priority"`
8. `"10.1017/S147106840400225X" OR "147106840400225X"`
9. `"Schweimeier" "Schroeder" "207" "242" "priorities" OR "preference" OR "hierarchical"`
10. `"Ralf Schweimeier" thesis OR PhD OR dissertation OR "extended logic programming"` *(PhD 2001, Sussex, category theory)*
11. `"prioritized" "argumentation semantics" "extended logic programming" "27" OR "20" OR "13" OR "24" "classes" OR "lattice"`
12. `"Wakaki" "Schweimeier" "Schroeder" "hierarchy" OR "parameterised" OR "justified arguments"`
13. `"Preference-based argumentation built from prioritized logic programming" "Wakaki"`
14. `"Baroni" "Giacomin" "Schweimeier" "Schroeder" "priorities" OR "hierarchy"`
15. `"Schweimeier" "Schroeder" "J_{" OR "strong undercut" OR "strict defeat" "undercut" "rebut"`
16. `site:github.com "cs/0311008" OR "Schweimeier" "argumentation"`
17. `"Skepticism relations for comparing argumentation semantics" "Schweimeier" OR "parameterised" OR "priorities"`
18. `"d/su" OR "su/d" OR "u/d" "Schweimeier" OR "Schroeder" OR "extended logic programming"`
19. `"Wakaki" "2011" OR "2013" OR "2015" "undercut" "rebut" "defeat" "strict defeat" "strong undercut"`
- **Result:** 0 hits resolving Schweimeier & Schroeder's open question on how their $J_{x/y}$ hierarchy changes under Prakken–Sartor priorities (or any of the other cited priority systems `ant02`, `kak02`, `Bre96`, `GSC98`, `Vre97`).

## 5. Disclosed Residuals (for Gate 3)
1. **Paywalled / unread full texts:**
   - True *TPLP* 2005 VoR (`10.1017/S147106840400225X`, `5(1-2):207–242`) — verify Section 8 matches `tplp.tex` L2231–2234.
   - `Wakaki 2011/2013/2015` (`978-3-642-21940-5_18`, `978-3-642-25044-6_27`, `10.1093/logcom/exs066`) — confirm no remark/section classifying $J_{x/y}$ under priorities.
   - `Baroni & Giacomin 2009` (`10.1016/j.ijar.2009.02.006`, 24 `OCv2` citers not resolved here) and `Toni & Sergot 2011` (`978-3-642-20832-4_11`).
   - `Schweimeier & Schroeder 2004` (`978-3-540-24618-3_9`), `Sakama 2014` (`978-3-319-08909-6_12`), `Wakaki 2023/2027` (`aac-220019`, `ijar.2026.109885`).
   - **Note on scope:** target solves the `PS97` priority case (`[PS97:Argument]`) among the 6 cited systems (`ant02, kak02, PS97, Bre96, GSC98, Vre97`); ensure `TARGET.md` explicitly scopes the statement to `PS97` (G1 note `#359` also mentioned adding a `PS97` scope note).
2. **Registry / API gaps:** `OpenAlex` (`429 Retry-After=76440` until `~2026-12-24T04:40Z`), `Semantic Scholar` (`429`), live `arXiv` API (`429` held off per `#333`), `Zenodo` 2× timeout, `GH` code search (`401` unauthenticated), `DBLP` (PoW). Also note brief transient `ConnectionRefusedError(61)` on one `OCv2`/CR/GH burst (recovered on next single probe).
