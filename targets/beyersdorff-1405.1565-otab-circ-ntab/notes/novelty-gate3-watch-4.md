# Gate 3 Final Novelty Receipt — `beyersdorff-1405.1565-otab-circ-ntab` (`watch-4`)

- **Verdict:** **PASS** (0 prior settlements, 0 active competing claims)
- **Checked (UTC):** `2026-12-19T18:44Z` – `2026-12-19T18:46Z` (post-`AUDIT.md` PASS by `audit-1`, `#158`)
- **Prior receipt:** `notes/novelty-gate2-watch-1.md` (`2026-12-19T18:36:00Z`, PASS)
- **Claimed result:** Complete settlement of Open Problem 1 of Beyersdorff–Chew (`arXiv:1405.1565v1`, NMR 2014, §5 L777–778): `OTAB ≰ CIRC` (exponential separation), hence `OTAB` and `CIRC` are incomparable (combined with `CIRC ≰ OTAB`); plus `NTAB ≰ OTAB` (one half of Open Problem 2; converse left open).

## Sources & Exact Queries Checked

1. **Local snapshots (`tools/novelty_grep.py`, 67 files under `watch/snapshots/`):**
   - Query: `"1405.1565" "TR14-014" "OTAB" "NTAB" "MLK" "minimal entailment" "circumscription" "Beyersdorff" "Leroy Chew" "axioms15070521"`
   - Result: 53 lines across 21 files (truncated at default limit) — inspected hits are unrelated (`beyersdorff-1310.7627-relwidwhd`, `TR26-219` QBF, `TR26-101` `#QBF`, `TR26-025` bilinear tensors, substring collisions on `mlk`/`otab`/`circ`); `0` collisions on `OTAB`/`CIRC`/`NTAB` minimal entailment.

2. **`isitsolved.com` live API (`tools/isitsolved_watch.py query`):**
   - Queries: `"1405.1565"`, `"TR14-014"`, `"OTAB"`, `"NTAB"`, `"minimal entailment"`, `"circumscription"`
   - Result: `0` hits on all except `OTAB` (2 unrelated substring matches, e.g. `fcef0db4b79f` `PSL₃(8)`).

3. **arXiv live API (`tools/arxiv_fetch.py query --no-cache`):**
   - `all:circumscription AND (all:tableau OR all:sequent OR all:OTAB OR all:NTAB OR all:"proof complexity" OR all:"p-simulat")` → `2` results (`1508.00116v1`, `1411.0406v4`, both SROIQ grounded circumscription).
   - `all:"minimal entailment" AND (all:tableau OR all:sequent OR all:complexity OR all:proof)` → `3` results (`1803.08885v1`, `1608.02450v1` SROEL, `1405.1565v1` itself).
   - `--id-list 1405.1565` → `1405.1565v1` (no newer version since `2014-05-07`).

4. **ECCC 2026 index (`watch/snapshots/watch-3/eccc-2026-index.md`):**
   - `grep -niE 'circumscrip|minimal entail|OTAB|NTAB|MLK|beyersdorff|chew'` → only `TR26-219` (QBF semantic size-cost-capacity), `TR26-101` (`#QBF` proof systems), `TR26-025` (bilinear tensors). `0` matches.

5. **OpenAlex live citation counts:**
   - `W2396504352` (*Tableau vs. Sequent Calculi for Minimal Entailment*, 2014): `cited_by=0` (unchanged).
   - `W1598129020` (*The Complexity of Theorem Proving in Circumscription and Minimal Entailment*, IJCAR 2014 / `ECCC TR14-014`): `cited_by=3` (unchanged — `arXiv:1405.1565`, *JAR* 2022 modal resolution, and *Axioms* 2026 `10.3390/axioms15070521`).

6. **GitHub Search API live:**
   - `"OTAB" "CIRC"` → `total=0`.
   - `"minimal entailment" "tableau"` → `total=0`.
   - `"1405.1565"` → `total=0`.

7. **Web search (`search_web`, no `chrome-devtools`):**
   - Queries: `"10.3390/axioms15070521" OR "Decomposition-Based Checking and Local Certification for Propositional Circumscription"`, `("OTAB" "CIRC") OR ("OTAB" "NTAB") ("minimal entailment" OR "circumscription" OR "Beyersdorff")`, `"Tableau vs. Sequent Calculi for Minimal Entailment" OR "ECCC TR14-014" OR "1405.1565"`, `"Olaf Beyersdorff" "circumscription" OR "minimal entailment" 2015..2026`.
   - Near misses cleared: `doi:10.3390/axioms15070521` (*Axioms* 15(7):521, 2026) studies SAT/MUS-based local certification via minimal reducts, NOT proof-system simulations between `OTAB`, `CIRC`, and `NTAB`. `JAR` 2022 studies modal resolution. `0` post-2014 settlements of `OTAB` vs `CIRC` or `NTAB ≰ OTAB`.

## Uncovered Scope
- Full PDFs of *Axioms* 2026 `10.3390/axioms15070521` (abstract/summary checked) and *JAR* 2022 `10.1007/s10817-021-09609-9`, non-indexed theses/proceedings, GitHub code search (requires auth), and unindexed `x.com` posts.
- Note: `targets/beyersdorff-1405.1565-otab-circ-ntab/verify.py` not re-run by `watch-4` (coordinator performs final command check per `CHARTER.md` item 5).
