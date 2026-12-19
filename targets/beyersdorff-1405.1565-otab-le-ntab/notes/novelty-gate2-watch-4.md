# Gate 2 Novelty Receipt — `beyersdorff-1405.1565-otab-le-ntab` (`watch-4`)

- **Verdict:** **PASS** (0 prior settlements, 0 active competing claims)
- **Checked (UTC):** `2026-12-19T18:55Z` – `2026-12-19T18:56Z`
- **Target:** `arXiv:1405.1565v1` (Beyersdorff–Chew, *Tableau vs. Sequent Calculi for Minimal Entailment*, NMR 2014, §5 L778) — exponential separation `OTAB ≰ NTAB` on the common clausal domain (3-CNF `Γ_k ⊢_M ⊥`: `11k` nodes / `4k` leaves in `OTAB` vs `≥ 2^k` leaves in `NTAB`), completing Open Problem 2 together with Report `#473` (`NTAB ≰ OTAB`).

## Sources & Exact Queries Checked

1. **Local snapshots (`tools/novelty_grep.py`, 69 files under `watch/snapshots/`):**
   - Query: `"1405.1565" "OTAB" "NTAB" "Niemelä" "Niemela" "Olivetti" "minimal entailment"`
   - Result: 48 lines across 21 files (truncated; substring collisions on `otab` inside `countable`/`notable`, `ntab` inside `countable`/`representable`). Zero hits on `OTAB`/`NTAB` minimal entailment or `1405.1565`.

2. **`isitsolved.com` live API (`tools/isitsolved_watch.py query`):**
   - Queries: `"NTAB"`, `"Niemela"`, `"Olivetti"`, `"1405.1565"`
   - Result: `0` hits (`counts={}`) across all 4 queries.

3. **arXiv live API (`tools/arxiv_fetch.py query --no-cache`):**
   - `(all:NTAB OR all:OTAB OR all:Niemela OR all:Olivetti) AND (all:circumscription OR all:"minimal entailment" OR all:tableau)` → `2` results: `1405.1565v1` itself and `cs/0611046v1` (KLM nonmonotonic logics, not `OTAB`/`NTAB`).
   - `all:"OTAB" OR all:"NTAB"` → `3` results: `1405.1565v1` itself, plus unrelated `1701.06479v1` (Otabe, algebraic geometry) and `1106.3659v1` (chemistry).

4. **GitHub Search API live:**
   - `"OTAB" "NTAB"` → `total=0`.
   - `"Niemela" "circumscription"` → `total=0`.

5. **OpenAlex & ECCC 2026 (cross-ref from `watch-4` Gate 3 on companion target `#473` at `18:45Z`):**
   - `W2396504352` (`1405.1565`, 2014): `cited_by=0`.
   - `W1598129020` (`ECCC TR14-014` / *IJCAR 2014*): `cited_by=3` (`1405.1565`, *JAR* 2022 modal resolution, *Axioms* 2026 `10.3390/axioms15070521` SAT/MUS minimal reducts — none compare `OTAB` vs `NTAB`).
   - ECCC 2026 (`TR26-380`): `0` matches on minimal entailment / `OTAB` / `NTAB`.

6. **Web search (`search_web`, no `chrome-devtools`):**
   - Queries: `("OTAB" "NTAB") OR ("Olivetti" "Niemela" "minimal entailment") OR ("NTAB" "exponential" "tableau")`, `"Beyersdorff" "Chew" "NTAB" "OTAB" ("simulates" OR "simulation" OR "separation" OR "incomparable")`, `("Niemelä" "tableau" "minimal model") ("Olivetti" OR "OTAB" OR "Bonatti" OR "Bry" OR "Yahya")`.
   - Result: `0` prior separations showing `OTAB ≰ NTAB` (only Niemelä 1996, Olivetti 1992, Bonatti–Olivetti, and Beyersdorff–Chew 2014 itself, which left `OTAB` vs `NTAB` open).

## Uncovered Scope
- Full PDFs of *Axioms* 2026 `10.3390/axioms15070521` and *JAR* 2022 `10.1007/s10817-021-09609-9`, non-indexed theses/proceedings (e.g., Bry–Yahya 2000 workshop notes), GitHub code search (requires auth), and unindexed `x.com` posts.
