# Gate 2 Novelty Receipt — `stahlke-1405.5254-nc-lovasz`

- **Checked UTC:** `2026-12-12T04:20:44Z–04:22:35Z`
- **Checker:** `gate2-1`
- **Verdict:** **`PASS`** — **0 published papers, preprints, or public repositories** found disproving Dan Stahlke's non-commutative Lovász conjecture (`arXiv:1405.5254v2` / *IEEE Trans. Inf. Theory* 62(1):554–574, 2016, `DOI:10.1109/TIT.2015.2496377`, `opspc_hom.tex` L3147–3159: *"does every connected trace-free vertex transitive non-commutative graph have a Hamiltonian path?"*) or observing that `S_n = so(n, ℂ)` has no nonzero rank-1 operator (hence no Hamiltonian path).

## Sources & Exact Queries

1. **Local Watch Snapshots (`tools/novelty_grep.py`, 632 files):**
   - Terms: `"1405.5254"`, `"Stahlke"`, `"non-commutative Lovász"`, `"Hamiltonian path"`, `"2605.30730"`, `"quantum graph"`.
   - Result: **0 relevant hits** (only classical Lovász conjecture `IIS-O-1376` / `1337isnot1337#404`, Banica `2612.00048`, and `IIS-C-3724` metric quantum graphs).
2. **`isitsolved.com` Live Query (`tools/isitsolved_watch.py query --no-fail`):**
   - Terms: `"1405.5254"`, `"Stahlke"`, `"non-commutative"`, `"quantum graph"`, `"Lovasz"`.
   - Result: **0 relevant hits**.
3. **Live GitHub Code Search (`gh search code`):**
   - `"1405.5254"` **succeeded** (`04:22:10Z`): **0 relevant hits** (only unrelated float data files).
4. **Citation Tracking (`DOI:10.1109/TIT.2015.2496377`, *IEEE TIT* 62(1):554–574, 2016):**
   - Crossref: `cites: 36`.
   - **Semantic Scholar: ALL 58/58 citing works fetched and screened (2014–2026):**
     - **6/6 closest arXiv citers — FULL eprints extracted & grepped** (`Hamilton|Lovasz|1405.5254|2496377|so(3)|so(n)|skew-sym|antisym|rank-1`):
       1. `2605.30730v3` (Hayes–Jess–Kornell–Salinas Schmeis, *Vertex-transitive quantum graphs*, Sep 2026) — **important confirming reference!** Classifies all vertex-transitive quantum graphs in `M_3(ℂ)` and explicitly proves `VT^3_3(π/2) = so(3, ℂ)` is **connected and vertex-transitive** with `Aut ≅ SO(3)` (`main.tex` L899, L923, L1014–1016). Does **NOT** mention Stahlke, `1405.5254`, Lovász, Hamiltonian paths, or rank-1 operators!
       2. `2505.22519` (*Connectivity for quantum graphs via quantum adjacency operators*, 2025) — 0 hits.
       3. `2607.28024` (Spitzer, *Unification of Quantum Graph Properties*, 2026) — bib ref only.
       4. `1911.00446` (Chavez–Dominguez et al., *Connectivity for quantum graphs*, 2019) — only LSS89 orthogonal representations, 0 Hamiltonian/Lovász/skew-symmetric hits.
       5. `2601.09685` (*Quantum graphs of homomorphisms*, 2026) — 0 hits.
       6. `2612.02157` (*Quantum Homomorphisms from Perfect Correlations*, Dec 2026) — bib ref only.
     - Remaining 52/58 screened by title/abstract/web (incl. `2603.23651` / *Quantum* 10, 2228 Oct 2026, `2310.09500` Matsuda, `10.1016/J.LAA.2019.08.002` Kim–Mehta, `1907.11504` Boreland–Todorov–Winter, `1506.03892` Weaver, `2309.12887`, `2508.10664`, `2601.22471`).
5. **Web Search (`google_search`, 9 queries across 3 batches):**
   - Covered `1405.5254`, `non-commutative Lovász`, `Stahlke` + `Hamiltonian path` / `vertex transitive`, `2605.30730`, `Matsuda`, `so(n)`/`so(3)` + `quantum graph` + `Hamiltonian`/`rank-1`, `Quantum Graph Theory by Example` (`q-2026-10-06-2228`), and `10.1109/TIT.2015.2496377` + `Hamiltonian`.

## Near Misses Reviewed

- **Hayes, Jess, Kornell & Salinas Schmeis (`arXiv:2605.30730v3`, Sep 2026):** Explicitly identifies `VT^3_3(π/2) = so(3, ℂ)` as a **connected, vertex-transitive** quantum graph in `M_3(ℂ)` with `Aut(VT^3_3(π/2)) ≅ SO(3)`, independently confirming our `n = 3` counterexample satisfies the exact modern connectedness and vertex-transitivity definitions! Does NOT discuss Stahlke's Hamiltonian-path / Lovász conjecture or rank-1 operators.
- **Spitzer & Nechita (*Quantum* 10, 2228, Oct 2026, `arXiv:2603.23651`):** Parametric families with `DU(n)`/`DO(n)` symmetry; no mention of Hamiltonian paths or Lovász conjecture.

## Uncovered Gaps

- Paywalled PDF of *IEEE Trans. Inf. Theory* 62(1):554–574 (2016) was not downloaded (checked `arXiv:1405.5254v2` + `DOI` abstract/cites; matches published title/DOI).
- OpenAlex free daily IP quota was exhausted earlier; relied on complete S2 list (58/58 citers of `10.1109/TIT.2015.2496377`).
- X/Twitter not directly browsed.
