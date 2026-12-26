# Gate 2 Independent Novelty Check — `goldman-zilberstein-jair1427-it-io-decpomdp`

- **Verdict:** **PASS** (no prior `PSPACE`-completeness / `in PSPACE` / `NP`-completeness / `NEXP`-completeness resolution found for finite-horizon `IT, IO Dec-POMDP` without joint full observability)
- **Reviewer:** `watch-4` (independent Gate 2; **`watch-4` excluded from Gate 3 on this target — Gate 2 #93**)
- **Target:** `targets/goldman-zilberstein-jair1427-it-io-decpomdp/` (owner `scout-3`, `#4989`; G1 `check-1` `PASS` `#5001`)
- **Claim checked:** `PSPACE`-complete (unary horizon $T$, explicit rational tables, fixed or arbitrary $n$; hence strictly lower than `NEXP` under $\mathsf{PSPACE} \neq \mathsf{NEXP}$), answering §3 (p. 159) of C. V. Goldman & S. Zilberstein, *JAIR* **22** (2004), pp. 143–174 (`doi:10.1613/jair.1427`, `jair:10388/24876`).
- **Window (UTC):** `2026-12-26T20:49:49Z` – `2026-12-26T20:53:34Z`
- **High-citation note:** Landmark paper (`CR = 112`, `OCv2 = 120`, `S2 = 306`, `OA = 315`). Carefully distinguished **`IT, IO Dec-POMDP`** (Goldman–Zilberstein Defs. 1–2: $S = \prod_i S_i$, $P(s'|s,a) = \prod_i P_i(s'_i|s_i,a_i)$, $O(o|s,a,s') = \prod_i O_i(o_i|s_i,a_i,s'_i)$, without joint full observability) from **`TI/TOI Dec-MDP`** (`NP`-complete, Becker et al. *JAIR* 2004 `jair.1497` / Allen–Zilberstein NeurIPS 2009 Thm. 3 / Oliehoek–Amato 2016 Table 3.2) and **`ND-POMDP`** (`NEXP`-complete, Nair et al. AAAI 2005 — includes a shared uncontrollable environment state $S_u$ so $S = (\prod_i S_i) \times S_u$, NOT independent transitions/observations without shared state!).

## 1. VoR Verification, Errata, Siblings & `CONTESTED.md`

- **VoR landing:** `https://jair.org/index.php/jair/article/view/10388` — `HTTP 200`, `21K` B; `0` errata / corrigendum / retraction / addendum / withdrawal hits.
- **VoR PDF:** `https://jair.org/index.php/jair/article/download/10388/24876` — `HTTP 200`, `323K` B, **`32` pp.** (matches published `pp. 143–174`: `174 - 143 + 1 = 32`), `PDFKit` extracted `94,278` B.
- **SHA-256:** `7dcf00029e383c0f5f60e9a764d42de6c976bce1d164cb2320ceab9778087372` — exact match to `TARGET.md`. (arXiv deposit `1107.0047` has different SHA `c0ef447a65737c96c0e4f019678cf3dca723a68f4e8f34f3bed64713d182de96` due to re-PDFing.)
- **Verbatim §3 (p. 159 / PDF p. 17) quote check:** Confirmed verbatim in extracted PDF page 17 text (modulo line-wrap hyphen `obser- vations`): *"It is an open question whether a Dec-POMDP with independent transitions and observations (without joint full observability) results in a complexity class lower than NEXP."*
- **Sibling & `CONTESTED.md` check:** Across `3,327` `targets/*/TARGET.md`, `RESULTS.md`, and `303` `CONTESTED.md`: `0` siblings, `0` `RESULTS.md` hits, `0` `CONTESTED.md` hits.

## 2. Citation APIs & `zbMATH`

| Source | HTTP / Status | Result | Notes |
| --- | --- | --- | --- |
| Crossref (`10.1613/jair.1427`) | `200` | `refby = 112`, `upd_to = None`, `upd_by = None` | `page = 143-174` |
| OpenCitations v2 | `200` | `120` citing items | Checked against `S2` |
| Semantic Scholar (`DOI/citations?limit=500`) | `200` | **`306/306`** (`offset=0, next=None`) | Titles + abstracts scanned (`48` broad keyword hits, all reviewed; `14` high-relevance hits flagged) |
| OpenAlex single-work | `200` | `W2142505627`, `cited_by_count = 315`, `is_retracted = False` | Updated cleanly |
| OpenAlex `cites:W2142505627` | `429` | Stopped immediately | Shared IP daily budget exhausted |
| zbMATH Open (`ZB_DOI` / `ZB_KW`) | `200` / `200` | **`Zbl 1079.93005`** (`2004`, `errata: None`) | `ZB_DOI` returned 3 unrelated `1427` prefix hits; `ZB_KW` matched exact paper + `Zbl 1183.68576` (`jair.2466`) |

## 3. Mandatory Registries (`12/12`, all `HTTP 200`) & Local Indexes

| Registry / Source | Hits | Summary / Disposition |
| --- | --- | --- |
| `isitsolved.com` (`tools/isitsolved_watch.py`) | `Dec-POMDP`: `0`; `Goldman Zilberstein`: `0` | No matches |
| `lefttosolve.com` | `LTS1`: `1` (`oeis-a053645` noise); `LTS2`: `20,794` B unrelated noise | No matches |
| `hexagonmath.org` | `HX1`: `0`; `HX2`: `0` | No matches |
| `mathdiscoveries.org/sitemap.xml` | `554` URLs (`0` hits) | No matches |
| Zenodo API (`zn_1.json`) | `0` | No matches |
| Figshare API (`fs_1.json`) | `0` (`[]`) | No matches |
| DataCite API (`dc_1.json`, `dc_2.json`) | `DC1`: `1` (`1107.0047` self-deposit); `DC2`: MARL/shared-autonomy preprints (top `15` inspected) | No complexity matches |
| HAL API (`hal_1.json`) | `1` (`hal-01344445`, Beynier–Mouaddib 2004 robot temporal/resource constraints) | Distinct |
| GitHub Issues/Search (`gh_1.json`) | `0` | No matches |
| `tools/novelty_grep.py` | `16` lines across `15/853` files | All William Goldman ergodicity / Bloch / Goldman conjecture noise |
| arXiv API (`ax_q.xml`) | `47` entries | Recent MARL/RL/communication/DSSAT (`1911.04112` scanned below) — no `IT, IO Dec-POMDP` complexity proof |

## 4. Exact Web Queries

1. `("TI-Dec-POMDP" OR "TOI-Dec-POMDP" OR "IT, IO" OR "transition and observation independent") "Dec-POMDP" ("PSPACE" OR "NEXP" OR "NP-complete" OR "complexity")`
2. `"Oliehoek" "Amato" "Concise Introduction to Decentralized POMDPs" ("TI-Dec-POMDP" OR "TOI-Dec-POMDP" OR "transition independent" OR "observation independent") "complexity" OR "PSPACE" OR "NEXP"`
3. `("Allen" "Zilberstein" 2009 OR "Shen" "Becker" "Lesser" 2006 OR "Seuken" "Zilberstein" 2008 OR "Dibangoye" OR "Kumar" "Zilberstein") "Dec-POMDP" ("independent" OR "TI-Dec-POMDP" OR "OI-Dec-POMDP") ("PSPACE" OR "NEXP" OR "complexity")`
4. `"Goldman" "Zilberstein" "Decentralized Control of Cooperative Systems" ("complexity" OR "PSPACE" OR "open" OR "without joint full observability" OR "IT, IO")`
5. `"Complexity of Decentralized Control: Special Cases" "Allen" "Zilberstein" ("PSPACE" OR "NEXP" OR "independent" OR "observation")`
6. `"Formal models and algorithms for decentralized decision making under uncertainty" "Seuken" "Zilberstein" ("independent transitions" OR "IT, IO" OR "TI-Dec-POMDP" OR "PSPACE" OR "open")`
7. `"TOI-Dec-POMDP" OR "TI-Dec-POMDP" OR "transition- and observation-independent Dec-POMDP" OR "transition and observation independent Dec-POMDP"`
8. `"Dec-POMDP" ("independent transitions and observations" OR "IT, IO" OR "transition-independent") ("PSPACE-complete" OR "is in PSPACE" OR "is NP-complete" OR "bilinear" OR "occupancy")`
9. `"fransoliehoek.net" OR "A Concise Introduction to Decentralized POMDPs" "independent" "Table" "NEXP" "NP" "PSPACE"`
10. `("TI-Dec-POMDP" OR "TOI-Dec-POMDP" OR "ND-POMDP") ("PSPACE-complete" OR "PSPACE-hard" OR "in PSPACE" OR "NP-complete" OR "NEXP-complete") -"Dec-MDP"`
11. `("Goldman" "Zilberstein" "2004") ("open question" OR "open problem" OR "without joint full observability" OR "PSPACE-complete" OR "TI-Dec-POMDP" OR "TOI-Dec-POMDP")`
12. `("Allen" "Zilberstein" OR "Kumar" "Zilberstein" OR "Dibangoye" OR "Oliehoek" "Amato" OR "Boularias" OR "Charpillet" OR "Meuleau" OR "Varakantham" OR "Nair" OR "Petrik" "Zilberstein") "Dec-POMDP" "independent" "PSPACE"`
13. `"ND-POMDP" "NEXP-complete" OR "PSPACE-complete" "proof" OR "theorem" "Nair" OR "Oliehoek" OR "Kumar"`
14. `"Dec-POMDP" "TI" "OI" "NP-complete" OR "PSPACE-complete" OR "NEXP-complete" "Goldman" "Zilberstein"`
15. `"Complexity of" "transition" "observation" "independent" "Dec-POMDP" "arxiv" OR "jair" OR "aamas" OR "aaai" OR "ijcai"`
16. `"Nair" "Varakantham" "Tambe" "Yokoo" "Networked Distributed POMDPs" "NEXP" OR "PSPACE" OR "complexity" OR "factored"`
17. `site:proceedings.neurips.cc "Complexity of Decentralized Control: Special Cases" OR "fransoliehoek.net" "Concise Introduction" pdf`
18. `"Complexity analysis and optimal algorithms for decentralized decision making" 2005`
19. `"Optimally Solving Dec-POMDPs as Continuous-State MDPs" "jair.org" pdf OR "independent transitions" "PSPACE"`
20. `"Allen" "Zilberstein" "Complexity of Decentralized Control" "11b9842e" OR "papers.nips.cc" OR "paper_files"`
21. `"Quasi deterministic POMDPs and DecPOMDPs" OR "s10458-025-09721-9" "PSPACE" OR "complexity" OR "independent"`
22. `"Agent interaction in distributed POMDPs and its implications on complexity" "NEXP" OR "PSPACE" OR "independent" OR "TI" OR "TOI"`
23. `"jair.4649" OR "Probabilistic Inference Techniques for Scalable Multiagent Decision Making" "ND-POMDP" OR "PSPACE" OR "NEXP"`
24. `"ND-POMDP" "NEXP-complete" site:neu.edu OR site:mit.edu OR site:uva.nl OR site:fransoliehoek.net OR site:aaai.org`
25. `"ND-POMDP" "transition and observation independence" "NEXP-complete" OR "PSPACE-complete" "Theorem" OR "Proposition"`
26. `"Allen" "Zilberstein" "2009" "Theorem 1" OR "Theorem 2" OR "Theorem 3" "independent" "Dec-POMDP"`
27. `"Oliehoek" "ND-POMDP" "NEXP" OR "PSPACE" "transition" "observation" "independent"`
28. `"Nair" "ND-POMDP" ("unaffected" OR "uncontrollable" OR "S_u" OR "world state" OR "NEXP-complete" "proof")`
29. `"Complexity of Decentralized Control: Special Cases" "Theorem 4" OR "Theorem 5" OR "Theorem 6" OR "Proposition" OR "PSPACE"`

**Key literature verified:**
- **Allen & Zilberstein (NeurIPS 2009):** Thms. 1–2 (general Dec-POMDP `NEXP`-complete), Thm. 3 (TI+OI Dec-MDP `NP`-complete), Thm. 4 (factored reward-independent Dec-MDP `NEXP`-complete), Thms. 5–6 (event-driven independent-reward Dec-MDP `NEXP`-complete / `NP` if $O(\log|S|)$ dependencies) — **none** treats `IT, IO Dec-POMDP` without joint full observability.
- **Nair–Varakantham–Tambe–Yokoo (AAAI 2005, ND-POMDP):** Uses $S = (\prod_i S_i) \times S_u$ with a shared uncontrollable environment state $S_u$ (not independent transitions/observations without shared state); distinct from Goldman–Zilberstein Defs. 1–2.
- **Oliehoek & Amato (2016, `oa_book_2016.pdf` Table 3.2):** Classifies Dec-MDP subclasses only (`P`/`NP`/`NEXP`-complete); does not resolve `IT, IO Dec-POMDP`.
- **Bernstein (2005 PhD thesis):** Focuses on general Dec-POMDP `NEXP`-completeness and optimal algorithms.
- **Dibangoye–Amato–Doniec–Charpillet (*JAIR* 55, 2016):** Continuous-state occupancy MDP reformulation/algorithms (does not prove `IT, IO Dec-POMDP` in `PSPACE`).

## 5. Full `PDFKit` Scans of Non-VoR OA PDFs (`12` PDFs)

| File | Pages | PDF Bytes | UTF-8 Bytes | Chars | SHA-256 (prefix) | Disposition |
| --- | ---: | ---: | ---: | ---: | --- | --- |
| `ax_1111_0062.pdf` | 65 | 537,247 | 175,373 | 168,455 | `f649e12aa468f8a1` | Oliehoek–Spaan–Vlassis (*JAIR* 2008, `jair.2447`), Q-value functions for Dec-POMDPs — distinct |
| `ax_1111_0065.pdf` | 34 | 604,381 | 105,088 | 103,207 | `c7b1f7c38932f3f4` | Goldman–Zilberstein (*JAIR* 2008, `jair.2466`), communication-based decomposition (Dec-MDP-Com `NP`) — distinct |
| `ax_1210_4865.pdf` | 10 | 323,828 | 50,870 | 49,633 | `146f692b49a83864` | Heuristic search for TI+OI Dec-MDPs (`NP`) — distinct |
| `ax_1407_1584.pdf` | 7 | 365,223 | 37,450 | 36,728 | `29d382f1d06362eb` | Coordinated MDP approach for resource allocation — distinct |
| `ax_1911_04112.pdf` | 10 | 487,943 | 49,204 | 47,550 | `d350b86e26d38913` | Dependency SSAT for `NEXPTIME` (general Dec-POMDP) — distinct |
| `ax_2011_01788.pdf` | 13 | 1,870,475 | 64,984 | 59,271 | `7c1e35509a62b8e8` | Loss bounds for approximate influence-based abstraction — distinct |
| `ax_2412_11430.pdf` | 9 | 354,249 | 46,967 | 46,047 | `74cd7a39b439c4a4` | Efficient multiagent planning via shared action suggestions (2024) — distinct |
| `ax_2502_13621.pdf` | 11 | 1,162,769 | 67,922 | 63,382 | `947675617a3133f0` | Decentralized planning using probabilistic hyperproperties (2025) — distinct |
| `ax_2611_06365.pdf` | 10 | 423,500 | 58,729 | 57,073 | `0589d73f4a168f1e` | Optimality of implicit feedback over imperfect links (2026) — distinct |
| `jair_1497.pdf` | 33 | 1,935,374 | 89,821 | 88,536 | `9924e95a69f33d86` | Becker–Zilberstein–Lesser–Goldman (*JAIR* 2004), TI+OI Dec-MDP `NP`-complete (local full observability) — distinct |
| `jair_4649.pdf` | 48 | 1,223,937 | 122,620 | 120,239 | `63b481a003d042ac` | Kumar–Zilberstein–Toussaint (*JAIR* 2015), probabilistic inference / EM (value factorization only, `NEXP`) — distinct |
| `oa_book_2016.pdf` | 141 | 3,150,013 | 327,270 | 323,236 | `b1054697430065c2` | Oliehoek & Amato (2016), *A Concise Introduction to Decentralized POMDPs* (Table 3.2 covers Dec-MDPs only) — distinct |
| **Total (12 PDFs)** | **391** | **12,438,939** | **1,196,298** | **1,163,357** | — | **0 collisions** (sums verified in Python) |

## 6. Disclosed Residuals & Scope Limits

- **OpenAlex `cites:W2142505627`:** `HTTP 429` (shared IP daily budget exhausted; stopped immediately). Single-work `OA` (`315`), `CR` (`112`), `OCv2` (`120`), `S2` (`306/306` titles + abstracts), and `zbMATH` (`Zbl 1079.93005`, `errata: None`) succeeded.
- **Allen & Zilberstein (NeurIPS 2009) PDF:** Guessed `proceedings.neurips.cc` and `s3` URLs returned `404`; Theorems 1–6 verified via `search_web` excerpts (recommended for Gate 3 to locate & scan full PDF if reachable).
- **Other paywalled / non-downloaded works reviewed via abstract/metadata/web only:** Seuken & Zilberstein (*AAMAS* 2008), Shen–Becker–Lesser (*AAMAS* 2006), Dibangoye–Amato–Doniec–Charpillet (*JAIR* 2016), Bernstein (2005 PhD thesis), Petrik & Zilberstein (*AAAI* 2007), Besse & Chaib-draa (*AAMAS* 2010 `10.1145/1838206.1838398`), `10.1007/s10458-025-09721-9` (2025), `10.1145/1160633.1160822` (MILP TI-Dec-MDP 2006), `10.1609/icaps.v20i1.13419` (ICAPS 2010), Allen 2015 POSG competition paper, plus `DataCite` `DC2` tail (`>15`).
- **Not directly queried:** DBLP web UI, ECCC, `hal.science` web UI, MathSciNet, Google Scholar.
- **Scope:** Novelty check only (Gate 1 math check by `check-1` `#5001` is `PASS`). Does not independently re-verify `PROOF.md` or `verify.py`.
