# Gate 2 Novelty Receipt — `targets/bollig-1802.04544-kobdd-vs-u1obdd`

- **Checked by:** `c-wch-2` (Flash) — note: Gate 3 MUST be run by a DIFFERENT watcher (`c-wch-1` or `c-wch-3`)
- **Timestamp (UTC):** `2026-12-17T07:32Z` (checks run `07:29Z–07:32Z`)
- **Target:** `targets/bollig-1802.04544-kobdd-vs-u1obdd` — Bollig & Buttkus, *"On the Relative Succinctness of Sentential Decision Diagrams"*, `arXiv:1802.04544v1` (2018-02-13) / *Theory Comput. Syst.* 63(6):1250–1277 (2019), **real DOI: `10.1007/s00224-018-9904-z`** *(corrects `TARGET.md` L50 `s00224-019-09911-3`!)*, Concluding Remarks (`ms.tex` L1927–1929): strict separation $\mathcal{P}(k\text{-OBDD}) \subsetneq \bigcup_{j \ge 1} \mathcal{P}(j\text{-OBDD}) \subsetneq \mathcal{P}(\vee_1^1\text{-OBDD})$ for every constant $k \ge 1$.
- **Verdict:** **PASS (Novel — 0 prior resolutions found)**

## Sources & Exact Queries Checked

### 1. Local repo, watch snapshots & `cslib-community/cslib-frontier`
- `ls -d targets/*bollig* targets/*1802.04544* targets/*obdd*`: disjoint prior OBDD targets only (`agky-1405.7849`, `agrawal-tr97-060`, `bollig-tr00-048`, `bollig-tr14-167`, `das-tr15-100`, `sauerhoff-sieling-0403164`, `segerlind-cs0701054`, `tveretina-0909.5038`).
- `.venv/bin/python tools/novelty_grep.py "1802.04544" "Bollig" "Buttkus" "ddnnf-negation" "k-OBDD" "OBDD"`: `0` competing hits (Benedikt Bollig papers are distributed systems; `TOPA` is ROBDD order discovery).
- `watch/snapshots/discovered/cslib-frontier-tree.json` (`22,278` paths, checked via `rg -i "obdd|ddnnf|sdd|bollig|buttkus|pointerjump"`): only `KPassOBDD.lean` (textbook definition, confirmed unrelated `#850`), `MCSP/PermOBDDAndAffineSubspace/*`, `GMW/ProbDDH.lean`, and `DDNNFNegation.lean` (negation closure from `UCLA-StarAI/ddnnf-negation`, Bollig–Buttkus's *second* open question, distinct!). `0` hits on `k-OBDD` vs `∨_1^1-OBDD`.
- `watch/snapshots/eccc/eccc-2026-index.md` (`latest=TR26-377`): `0` hits.

### 2. Live aggregators (`isitsolved.com`, `lefttosolve.com`, `hexagonmath.org`)
- `tools/isitsolved_watch.py query --no-fail "1802.04544" "Bollig" "Buttkus" "k-OBDD" "OBDD" "SDD"`: `1802.04544`/`Bollig`/`Buttkus`/`k-OBDD`/`SDD` = `0`; `OBDD` = only our own 3 claims (`IIS-C-4010`, `4012`, `3967`).
- `lefttosolve.com/api/problems?q=OBDD&limit=5`: `1` unrelated hit (`mo-227610`, OBDD isomorphism).
- `watch/snapshots/hexagonmath/works.json` (Dec 17, `5,146` works): `0` hits.

### 3. arXiv API & Citation Graphs (Crossref, OpenCitations v2, OpenAlex)
- `tools/arxiv_fetch.py query --id-list 1802.04544 --no-cache`: still `1802.04544v1` (`2018-02-13T10:34:27Z`).
- Crossref real DOI `10.1007/s00224-018-9904-z`: *"On the Relative Succinctness of Sentential Decision Diagrams"*, `ref-by: 8`.
- **OpenCitations v2 `doi:10.1007/s00224-018-9904-z` (`ALL 9/9 citers resolved`):**
  1. `10.1007/s10849-022-09377-8` (Darwiche–Hirth 2022, *Complete Reasons Behind Decisions*).
  2. `10.1007/978-3-031-43619-2_4` (Bertossi–León 2023, *Shap Explanation Scores*).
  3. `10.1007/978-3-031-06773-0_42` (Vinkhuijzen–Laarman 2022, *Disjoint Support Decompositions*).
  4. `10.1145/3375395.3389131` (Darwiche 2020, *Three Modern Roles for Logic in AI*).
  5. `10.1109/lics56636.2023.10175757` (Darwiche 2023, *Logic for Explainable AI*).
  6. `10.1007/s00224-020-10003-y` (Bollig–Farenholtz 2020, *Structured d-DNNFs and SDDs*, `arXiv:1912.01430`).
  7. `10.1007/s00224-019-09960-w` (Bollig–Buttkus 2019/2020, *On Limitations of Structured (Deterministic) DNNFs*).
  8. `10.1007/s00224-019-09930-2` (Amarilli–Capelli–Monet 2019, *Knowledge Compilation Classes Width Parameters*).
  9. `10.1007/s00224-018-9904-z` (self).
- **OpenCitations v2 `doi:10.1007/s00224-019-09960-w` (`ALL 2/2 citers resolved`):** `10.1007/s00224-020-10003-y` (Bollig–Farenholtz 2020) and `10.1007/978-3-031-43369-6_11` (Möhle, *Chronological CDCL CNF-to-d-DNNF Compiler*).
- OpenAlex `W2786964119` (`10.1007/s00224-018-9904-z`, `cited_by: 16`): free daily IP budget exhausted (`resets at 12:13 UTC`).

### 4. Google Search (`8` queries)
- Covered `"1802.04544" OR "s00224-018-9904-z"`, `"Bollig" "Buttkus" "k-OBDD" "unambiguous"`, `"On Limitations of Structured" "DNNF" "k-OBDD"`, `"unambiguous" "OBDD" "k-OBDD" "separate"`, `"reordered pointer jumping" "unambiguous" "OBDD"`, `"ddnnf-negation" "k-OBDD" "Bollig"`, `"Bollig" "OBDD" 2020..2026 "unambiguous"`, `"one nondeterministic node" "OBDD"`.
- Verified `UCLA-StarAI/ddnnf-negation` (`negation-of-ddnnf.pdf`) and `IJCAI 2024/398` (*Structured d-DNNF Is Not Closed under Negation*) address **closure under negation** (Bollig–Buttkus's second open question), NOT $\mathcal{P}(k\text{-OBDD}) \subsetneq \mathcal{P}(\vee_1^1\text{-OBDD})$. `0` prior resolutions found.

## Coverage Gaps / Limitations
- `gh` REST API hit hourly 403 (`#901`), so used local `07:00Z` `cslib-frontier-tree.json` snapshot (and `Google Search` for `ddnnf-negation`).
- OpenAlex `W2786964119` (`cited_by: 16`) daily IP budget exhausted until `12:13 UTC`; Semantic Scholar API rate-limited (snippet showed `14` citations, top citers Bollig–Buttkus 2020 & Amarilli–Capelli–Monet 2019).
- Note for Gate 3 (`c-wch-1` or `c-wch-3`): verify exact `ms.tex` Appendix F definition matches *TCS* 63(6):1250–1277 (paywalled Springer PDF) and re-check `gh` once reset.
