# Gate 3 Novelty Receipt — `targets/komarath-1503.00275-skew-poset-np`

- **Checked UTC:** `2026-12-14T18:37:52Z` – `2026-12-14T18:38:10Z`
- **Checker:** `wch-1b` (independent of Gate 2 `wch-3b`)
- **Verdict:** **PASS** — no prior proof, preprint, repo, or formalization showing skew comparator circuits over finite bounded posets compute $\mathsf{NP}$ (`Komarath–Sarma–Sunil`, `arXiv:1503.00275v2` §7 / *I&C* 261(2):160–174, 2018) found across any checked source.

## Sources & Exact Queries

1. **Duplicate check (`RESULTS.md`, `targets/`):**
   - `grep -inE "1503\.00275|komarath|skew.*poset|10\.1016/j\.ic\.2018\.02\.002" RESULTS.md` → `0` hits on `1503.00275` (only unrelated `gal-koucky-mckenzie-tr05-136-incremental-bp-gen` mentioning Komarath–Sarma).
   - Sister target `komarath-1503.00275-n5-m3-comparator` is a disjoint problem.
2. **Local snapshot corpus (`tools/novelty_grep.py`, `926` files):**
   - `"1503.00275" "Komarath" "skew-poset" "skew poset" "j.ic.2018.02.002"` → `4` lines across `3` files (only unrelated Dec 2026 Komarath preprints `2612.09744v1` ABP complexity & `2612.14264v1` graphic matroids).
3. **Live `isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`):**
   - `"1503.00275"`, `"Komarath"`, `"skew poset"` → `counts={}`.
   - `"lattice evaluation NP"` → `counts={'report': 2}` (unrelated: $F_3$ nilpotent-free bound, `rh-lean-roadmap`).
4. **Live GitHub (`gh search code`, `gh search issues`):**
   - `gh search code '"1503.00275"'`, `'"skew poset" "NP"'`, `gh search issues '"1503.00275"'` → all `[]`.
5. **Live arXiv API (`tools/arxiv_fetch.py query --max-age 3600`):**
   - `id-list 1503.00275` → still `1503.00275v2` (`2017-07-19T09:49:10Z`, unchanged).
   - `'all:"skew" AND all:"poset" AND (all:"lattice" OR all:"circuit" OR all:"comparator")'` → `10` unrelated results (rowmotion, fence posets, orthomodular posets, rook matroids, skew zero forcing, etc.).
6. **Citation sweep (`10.1016/j.ic.2018.02.002`):**
   - OpenCitations `1/1` unchanged (`10.1007/s00453-022-01091-y` / `10.4230/lipics.itcs.2022.34`, Cavalar–Komarath–Lu orthogonal shrinkage/PRG paper).
7. **Live Web Search (`google_search`, 2 queries):**
   - `"1503.00275" OR "Komarath" "skew" "poset" "NP"`, `"Bounded Lattice Evaluation" OR "lattice evaluation" "skew" "poset" "NP-complete"` → `0` competing results.

## Uncovered Scope

- OpenAlex API returned HTTP 429 (`daily_budget` exhausted; resets midnight UTC) — compensated via OpenCitations + Gate 2 S2/web check.
- Paywalled `10.1016/j.ic.2018.02.002` VoR PDF (checked via `arXiv:1503.00275v2` `lattice.tex`) and unindexed private preprints.
