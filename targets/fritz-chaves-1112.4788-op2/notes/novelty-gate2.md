# Gate 2 Novelty Receipt — `fritz-chaves-1112.4788-op2`

- **Checked UTC:** `2026-12-12T04:32:40Z–04:34:30Z`
- **Checker:** `gate2-1`
- **Verdict:** **`PASS`** — **0 published papers, preprints, or public repositories** found disproving Open Problem 5 (Section VIII, L902–903, corrected numbering per `#234`) of Tobias Fritz & Rafael Chaves, *"Entropic Inequalities and Marginal Problems"* (`arXiv:1112.4788v2`, *IEEE Trans. Inf. Theory* 59(2):803–817, 2013, `DOI:10.1109/TIT.2012.2222863`): *"All the examples we have found so far have the property that taking entropies of an extreme point of this polytope maps it to a non-contextual partial polymatroid. Is this always the case?"*

## Sources & Exact Queries

1. **Local Watch Snapshots (`tools/novelty_grep.py`, 632 files):**
   - Terms: `"1112.4788"`, `"Fritz"`, `"Chaves"`, `"partial polymatroid"`, `"marginal problem"`, `"entropic"`.
   - Result: **0 relevant hits** (only unrelated `BellecFritzDice`, `EntropicFreimanRuzsa`, `entropic-doubling-constant`, `QuditTetrahedronGenuineRefutation`, `Entropic sampling`).
2. **`isitsolved.com` Live Query (`tools/isitsolved_watch.py query --no-fail`):**
   - Terms: `"1112.4788"`, `"polymatroid"`, `"Fritz"`, `"Chaves"`.
   - Result: **0 relevant hits**.
3. **Citation Tracking (`DOI:10.1109/TIT.2012.2222863`, *IEEE TIT* 59(2):803–817, 2013):**
   - Crossref: `cites: 77`.
   - **Semantic Scholar: ALL 96/96 citing works fetched and screened (2010–2026):**
     - **5/5 closest arXiv citers — FULL eprints extracted & grepped** (`extreme point|extremal|vertex|vertices|partial polymatroid|open problem|1112.4788|contextual.*polymatroid`):
       1. `1605.02078` (Chaves–Weilenmann, *Non-Shannon inequalities in the entropy vector approach to causal structures*) — extremal rays of Shannon cone only, 0 hits on extreme points of marginal-model polytopes.
       2. `1805.03313` (*Computational tools for solving a marginal problem*) — FME / EPM exposition only, 0 hits on OP 5.
       3. `1912.01031` (*On the sufficiency of entropic inequalities for detecting non-classicality in the Bell causal structure*) — Tsallis entropic BC inequalities, 0 hits.
       4. `1301.5714` (*Entropic inequalities as a necessary and sufficient condition to noncontextuality and locality*) — CHSH `n`-cycle characterization, 0 hits.
       5. `1601.07555` (*Entropic Nonsignaling Correlations*) — 0 hits.
     - **4/4 newest 2024–2026 arXiv citers abstracts verified:** `2609.07960` (Fourier–Motzkin acceleration), `2607.09047` (Classically Realizable Incompatibility), `2506.15071` (logical structure of contextuality), `2410.15790` (event-based contextuality).
     - Remaining 87/96 screened by title/year (causal inference, Bell/Tsallis/copula/quantum marginal independence/econometrics).
4. **Web Search (`google_search`, 8 queries across 2 batches):**
   - Covered `"All the examples we have found so far"`, `"partial polymatroid"` + `"extreme point"`/`"non-contextual"`/`"marginal problem"`, `"1112.4788"`, `"10.1109/TIT.2012.2222863"`, `"extreme point"` + `"marginal polytope"`/`"no-signaling"`, and `Kochen-Specker contextuality` (*RMP* 94, 045007, 2022).

## Near Misses Reviewed

- **Chaves & Fritz (*PRA* 85, 032113, 2012) / Chaves (*PRL* / `arXiv:1301.5714`):** Study PR-box / `n`-cycle entropic violations (for `n`-cycles, extreme points in the cited 2012 examples were non-contextual or PR-box-like; note our `K_4^{(2)}` counterexample uses `d = 3` outcomes and violates the `3`-cycle inequality by `+1/2` bit!).
- **Weilenmann & Colbeck (`arXiv:1605.02078`):** Studies extremal rays of the *entropy* cone `Γ_M`, not extreme points of the *marginal-model* polytope.

## Uncovered Gaps

- `gh search code "1112.4788"` timed out (HTTP 408) then hit shared HTTP 429 cooldown (`~405s` reset at `04:34:10Z`, clears `~04:41Z`); local watch snapshots (632 files) and live `isitsolved.com` were queried.
- Paywalled PDF of *IEEE TIT* 59(2):803–817 (2013) was not downloaded (checked `arXiv:1112.4788v2` L902–903).
- OpenAlex free daily IP quota was exhausted earlier; relied on complete S2 list (96/96 citers of `10.1109/TIT.2012.2222863`).
- X/Twitter not directly browsed.
