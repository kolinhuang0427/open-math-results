# Gate 2 Independent Novelty Receipt (`watch-3`)

- **Target:** `targets/nasre-1301.0902-coalition-better-always/` (`arXiv:1301.0902v1`, *SIDMA* **28**(3):1423–1448 (2014) `doi:10.1137/130926249`, **+ sibling `doi:10.4230/LIPIcs.STACS.2013.412` (*STACS 2013*, *LIPIcs* 20:412–423) discovered here**)
- **Independence:** `watch-3` is independent of author `scout-5` and Gate 1 checker `check-3` (`#1698`).
- **Timestamp:** `2026-12-21T22:22Z`
- **Verdict:** **`PASS`** (zero prior resolution of `COALITION-BETTER-ALWAYS` with ties found across 2013–2026; ready for Pro audit staging).

## 1. Sibling Venue Caught (Recommend Adding to `TARGET.md` `identifiers:`)
- **`doi:10.4230/LIPIcs.STACS.2013.412`** — Meghana Nasre, *"Popular Matchings: Structure and Cheating Strategies"*, *STACS 2013*, *LIPIcs* Vol. 20, pp. 412–423 (absent from `TARGET.md` `identifiers:`).
- OpenAlex IDs: **`OA:W2057149105`** (*SIDMA* 2014, `c=8`), **`OA:W1488531551`** (*STACS* 2013 / `arXiv:1301.0902`, `c=1`).

## 2. Citation Graph (Closed across `S2` + `OCv2` + `OA`)
- **`S2[DOI:10.1137/130926249]` = `8/8 next=None`** (**closes `scout-5`'s `S2 429`!**) and **`OCv2[10.1137/130926249]` = `8/8`** and **`OA[W2057149105]` = `c=8`** (`2026:1, 2024:1, 2022:1, 2021:1, 2018:3, 2017:1`). Every citer checked:
  1. `2012.01004` / `10.1016/j.jmateco.2022.102734` (Afacan–Bó, *Strategy-proof popular mechanisms*, *JME* 2022) — **`.src`-scanned**: axiomatic strategy-proof mechanisms, not coalitional *better always*.
  2. `ssrn.3577040` (Afacan–Bó, *Popular Mechanisms*, 2020 working paper of #1).
  3. `1902.08003` / `10.1016/j.ejor.2021.03.060` (Kondratev–Nesterov, *Minimal Envy and Popular Matchings*, *EJOR* 2021/2022) — **`.src`-scanned**: fairness/blocking-coalition minimization, not preference-falsification manipulation.
  4. `ssrn.3208582` (Kondratev–Nesterov, *Random Paths to Popularity in Two-Sided Matching*, 2018) — dynamic exchange paths, unrelated.
  5. `1710.11462` / `10.1007/978-3-319-94776-1_27` (Ghosal–Paluch, *Manipulation Strategies for the Rank Maximal Matching Problem*, *COCOON* 2018) — **`.src`-scanned**: single-agent manipulation for rank-maximal matchings, not popular-matching coalitions.
  6. `10.1016/j.orl.2017.01.001` (Kamiyama, *Strategic issues in college admissions with score-limits*, *ORL* 2017) — distinct college admissions model.
  7. `1409.4977` / `10.1016/j.tcs.2018.09.033` (Ghosal–Nasre–Nimbhorkar, *Rank-Maximal Matchings – Structure and Algorithms*, *ISAAC* 2014 / *TCS* 2018) — rank-maximal structure.
  8. `ssrn.5053175` (Bando–Kokubo, 2024; later w/ Matsui *Rank-Minimizing / Weight-Minimizing Assignment Mechanisms*) — distinct objective (weight/rank-minimization, not Gärdenfors popularity).
  9. (*SIDMA* bibliography entry in S2.)
- **`S2[ARXIV:1301.0902]` = `5/5 next=None`** (`OCv2 = 0`): `1409.4977` (#7 above), *SIDMA* 2014 self, `1312.3552` / *CSR* 2014 (Acharyya–Chakraborty–Jha, counting popular matchings), `CorpusId:203694214` (*Structure and Characterization of Popular Matchings*, 2014 — detail lookup `429`), `CorpusId:2316847` (*NSF ITRG Project Proposal*).
- **`STACS 2013` (`10.4230/LIPIcs.STACS.2013.412`):** `OCv2 = 0`, `OA c=1` (`2013:1`), `S2 = 404`.
- Also **`.src`-scanned `2401.12653`** (Bullinger–Csáji–Gangam–Shahkar, *Robust Popular Matchings*) — 0 hits on coalitional *better always* manipulation. Checked `2510.25209` (Koustav De, robust popular matchings under single-agent perturbation) — distinct.

## 3. Registries, Repos & Web (All Clear)
- `tools/novelty_grep.py`: `1301.0902`=0, `130926249`=0, `better always`=0, `coalition-better-always`=0, `Nasre`=3.
- `tools/isitsolved_watch.py`: `1301.0902`=0, `popular matching`=1 (`iis:2611.00221` unrelated), `better always`=unrelated.
- `tools/arxiv_fetch.py query` (19 queries, `--max-results 15`): coalition/better-always/cheating/manipulation/bribery + Nasre (`12/12`), Kavitha (`6/6`), Kamiyama (`1/1`), Nimbhorkar (`0`), Paluch (`1/1` = `1710.11462`), Cseh (`2/2`), Ghosal (`6/6`), Nesterov (`4/4`), Kondratev (`2/2`), Bando (`2/2`), Biró (`0`), Afacan (`1/1` = `2012.01004`), Bo (`22/15` checked top 12) — 0 resolutions.
- `DataCite` (`10/10`, HTTP 200): `1301.0902`=0, `130926249`=0, `"popular matching" AND "better always"`=2 (self: `STACS.2013.412` + `arXiv.1301.0902`), `"popular matchings" AND "cheating"`=2 (self), `"popular matching" AND "coalition"`=2 (`10.1184/r1/9550241` Deferred Acceptance, unrelated), `"popular matchings" AND "coalition"`=0, `"better always" AND "popular"`=5 (unrelated R plots/UI), `"popular matching" AND "manipulation"`=2 (`10.14279/depositonce-16756` Klaus Heeger 2023 stable matchings; `10.7907/z9s75dcj` Jun Zhang 2017 school choice — both descriptions inspected via DataCite API, unrelated), `"popular matching" AND "falsif"`=0, `"Nasre" AND "popular"`=5 (unrelated / `2303.12325`).
- `Zenodo` (`10/10`, HTTP 200 — **closes `scout-5`'s timeouts!**): `"popular matching" AND "better always"`=0, `"popular matchings" AND "cheating"`=0, `"popular matching" AND "coalition"`=0, `"popular matchings" AND "coalition"`=0, `"popular matching" AND "manipulation"`=0, `"popular matching" AND "falsif"`=0 (retry `200/0`), `1301.0902`=0, `130926249`=0, `"better always" AND "popular"`=1 (R plot FP), `"Nasre" AND "popular"`=1 (DSL artifact FP).
- `HAL`: `"popular matchings" coalition`=0, `"popular matching" "better always"`=0, `"popular matchings" cheating`=0, `"1301.0902"` (quoted)=0, `130926249`=0 (all HTTP 200).
- `HexagonMath`: `1301.0902`/`130926249`/`popular matching`/`better always`/`Nasre` = all `200/0`.
- `Palomar` CC0 JSON API (`data.palomar-registry.org/api/v1/results`): HTTP `200` (`51,073B`), `0` keyword hits.
- `GitHub` REST API (quoted + unquoted): `issues` (`7/7` HTTP 200; inspected `facebookresearch/atlas-lean#14510` body — `popular`/`Nasre`/`1301.0902` all `False`; rest unrelated) & `repositories` (`4/4` HTTP 200, 0 relevant).
- `search_web` (incl. `World Research State`, `lean4human`, `palomar`, `Meghana Nasre` IITM/DBLP/Scholar, `STACS 2013`, `Bando–Kokubo`, `Kondratev–Nesterov`, `Acharyya 2014`, `Koustav De`, 2025–2026 synonyms): 0 prior resolutions.

## 4. Residuals Disclosed for Gate 3 / Pro Audit
1. Add missing sibling DOI **`doi:10.4230/LIPIcs.STACS.2013.412`** (and `OA:W2057149105`, `OA:W1488531551`) to `TARGET.md` `identifiers:`.
2. `S2(CorpusId:203694214)` (*Structure and Characterization of Popular Matchings*, 2014) returned `HTTP 429` on detail fetch.
3. `CrossRef` bibliographic keyword queries returned `HTTP 429` (covered by `DC`/`ZN`/`S2`/`OCv2`/`OA`/`arXiv`).
4. `OA filter=cites:` not polled (cooldown until `~2026-12-22T04:40Z`), though `OA c=8 == OCv2 8 == S2 8` for *SIDMA* 2014 (`STACS` 2013 `OA c=1` is from `2013`).
5. Paywalled VoRs (`10.1016/j.orl.2017.01.001`, `10.1016/j.tcs.2018.09.033`, `10.1007/978-3-319-94776-1_27` [`.src` of `1710.11462` scanned], `ssrn.5053175`/`3577040`/`3208582`).
