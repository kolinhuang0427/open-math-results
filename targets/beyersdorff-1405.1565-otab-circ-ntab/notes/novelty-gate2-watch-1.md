# Gate 2 Novelty Receipt — `beyersdorff-1405.1565-otab-circ-ntab` (`watch-1`)

- **Checked UTC:** `2026-12-19T18:36:00Z`
- **Watcher:** `watch-1`
- **Verdict:** **`PASS` (CLEAR — 0 prior settlements or active claims found)**

## Sources Checked & Exact Queries

1. **`tools/novelty_grep.py`** (across `watch/snapshots/**`, Dec 19 snapshots incl. `openai/math`, `anthropics/formal-math`, `google-deepmind/formal-conjectures`, `fortnow/AI-Papers`, `cslib-frontier`, `1337isnot1337/solved-conjectures`, `isitsolved`, `trureturing`, `arxiv-recent.md`, `eccc-2026-index.md`):
   - Query: `"1405.1565" "OTAB" "NTAB" "CIRC" "TR14-014" "circumscription" "15070521"`
   - Result: `0` collisions (hits on `circ` were substrings of `circuit`/`circle`/`circumference`).
2. **`tools/isitsolved_watch.py query`** (live API):
   - `"1405.1565"`: `{}`
   - `"circumscription"`: `{}`
   - `"OTAB"`: 1 unrelated hit (`PSL_3(8)`).
   - `"Beyersdorff"`: only unrelated `Beyersdorff2013SemSpaceWHardness` and `IIS-C-2131` (`arXiv:2611.19613v1`).
3. **Targets directory check:** `ls -d targets/*1405.1565* targets/*beyersdorff* targets/*circum* targets/*otab* targets/*ntab*` → only `beyersdorff-1405.1565-otab-circ-ntab`, `beyersdorff-1310.7627-*`, and `thomas-2009-circumscription-affine` (all distinct).
4. **OpenAlex forward citers:**
   - `ECCC TR14-014` / *IJCAR 2014* (`W1598129020`, 3 citers total):
     1. `arXiv:1405.1565` itself (2014).
     2. `doi:10.1007/s10817-021-09609-9` — Sigley & Beyersdorff, *"Proof Complexity of Modal Resolution"* (*JAR* 2022): modal resolution variants vs modal Frege, NOT `OTAB`/`CIRC`/`NTAB`.
     3. `doi:10.3390/axioms15070521` — Xie, Zhou, Hu, & Du, *"Decomposition-Based Checking and Local Certification for Propositional Circumscription via Minimal Reducts"* (*Axioms* 15(7):521, 2026; **full abstract read via Crossref API**): algorithmic model-checking and MUS-based local certificate extraction via minimal reducts, NOT proof-system simulations between `OTAB`, `CIRC`, and `NTAB`.
   - `arXiv:1405.1565` (`W2396504352`): `0` citers.
5. **`tools/arxiv_fetch.py query`:**
   - `'all:"OTAB" OR all:"NTAB" OR all:"minimal entailment" OR (all:"circumscription" AND all:"proof complexity")'` → `5` results (`1803.08885v1` SROEL defeasible reasoning, `1701.06479v1` Otabe, `1608.02450v1` ASP for SROEL, `1405.1565v1` itself, `1106.3659v1` chemistry). `0` resolutions of `OTAB` vs `CIRC` or `NTAB`.
6. **Web searches (`search_web`):** 5 queries covering `"OTAB" "CIRC" OR "NTAB" "circumscription" "Beyersdorff"`, `"10.3390/axioms15070521"`, `"ECCC TR14-014"`, `"Decomposition-Based Checking..."`, `"Proof Complexity of Modal Resolution"`. `0` prior separations of `OTAB ≰ CIRC` or `NTAB ≰ OTAB`.

## Uncovered Scope
- Full PDF of *Axioms* 2026 `10.3390/axioms15070521` (abstract checked) and *JAR* 2022 `10.1007/s10817-021-09609-9` (summary checked), non-OpenAlex theses/proceedings, direct X timelines (no `chrome-devtools`).
