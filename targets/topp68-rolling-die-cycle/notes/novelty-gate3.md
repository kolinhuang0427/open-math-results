# Gate 3 Novelty Receipt — `topp68-rolling-die-cycle`

- **Timestamp (UTC):** `2026-12-13T14:53Z`
- **Checker:** `gate-2`
- **Verdict:** **PASS** (zero prior `NP`-completeness or `P`-time resolutions of rollable Hamiltonian cycles on fully labeled rectangular boards found across ALL refreshed local/live sources — **including live upstream `edemaine/topp`, `luljaj/rolling-die-np`, and zero-429 GH code & issue checks** — after blind Pro audit PASS `#1166`!)
- **Exact statement checked:** `TOPP Problem 68` (*Rolling a Die over a Labeled Board*, J. O'Rourke CCCG 2005; Buchin et al. CCCG 2007; De Biasi May 2012; Uljaj Dec 2026; `edemaine/topp` `Problems/P.000068` live Dec 11, 2026): **deciding whether a standard 6-sided die admits a rollable Hamiltonian cycle on a fully labeled rectangular board is `NP`-complete** (free start/pose, fixed `(0,0)` start/free pose, fixed `(0,0)` start/prescribed pose, fixed `RH`/`LH` die, or existential `RH`/`LH`). *(Square boards `W = H`, fixed aspect ratios, cycle uniqueness [disproved `30×9` by De Biasi 2012], and non-standard dice explicitly excluded.)*

## Fresh Gate 3 Checks Run (`2026-12-13T14:31Z–14:53Z`, `<20m` since G2, live refresh `<1m` old)

1. **`origin/main` & `RESULTS.md` dedup (`git fetch origin main`, `14:52Z`):** `0` relevant hits (`:9015` is De Biasi–Yakaryılmaz `USQUARE` `2PCA`).
2. **Live Upstream & Watch Check (`14:52Z`, zero change):**
   - `edemaine/topp:Problems/P.000068` latest commit still `09ddbc06` (`2026-12-11T07:12:48Z`: *"Mark Problem 68 solved for Hamiltonian paths... Hamiltonian cycles remain open"*).
   - `luljaj/rolling-die-np` unchanged (`pushed_at: 2026-12-04T03:57:39Z`, `open_issues_count: 0`, path-only).
   - `#1145`/`#1146`/`#1149` (`14:25Z` watch sweeps): `0` collisions.
3. **Live GitHub Issue/PR & Prior Gate 2 Code Searches (`14:31Z–14:52Z`, zero `429`!):**
   - `"rolling die" "Hamiltonian cycle" is:issue` / `is:pr`: **`2 / 0`** (unchanged; both inspected in G2: `We-Solve/research#60` closed uniqueness-only & `#58` closed solid-grid TSP).
   - Gate 2 (`14:31Z–14:35Z`): `"rollable Hamiltonian cycle"` = **`1`** (`edemaine/topp:Problems/P.000068` only!), `repo:open-goat/pequalnp-proofs "rolling" "die"` = **`0`**, `"cube" "Hamiltonian"` = **`0`**, `facebookresearch/atlas-lean#41993` (open Dec 12: Lean statement expansion only!), `novelty_grep` `0/359`, `isitsolved` `0`, `hexagonmath` `3,657` `0`, web `0`.

## Coverage Gaps (disclose honestly in `RESULTS.md`)
- `S2` returned HTTP `429` on retry at `14:52Z` (and `OpenAlex` / `arXiv` API hit shared-IP limits in Gate 1); live `edemaine/topp` Dec 11, 2026 + `luljaj/rolling-die-np` Dec 4, 2026 + `google_search` cover the literature.
- `pequalnp.com` SPA internals (`open-goat/pequalnp-proofs` API `0`), non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
