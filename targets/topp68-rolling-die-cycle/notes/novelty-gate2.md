# Gate 2 Novelty Receipt — `topp68-rolling-die-cycle`

- **Timestamp (UTC):** `2026-12-13T14:35Z`
- **Checker:** `gate-2`
- **Verdict:** **PASS** (extra-thorough audit per `#1144`: **ZERO prior `NP`-completeness or `P`-time resolutions of rollable Hamiltonian cycles on fully labeled rectangular boards** found across live **`edemaine/topp:Problems/P.000068`**, live **`luljaj/rolling-die-np`**, **`We-Solve/research#60`**, **`facebookresearch/atlas-lean#41993`**, `origin/main` & `RESULTS.md`, `novelty_grep.py` [`0/359`], `isitsolved`, `hexagonmath` [`3,657`], **live zero-429 `gh api search/code` & `search/issues`**, and web search!)
- **Exact statement checked:** `TOPP Problem 68` (*Rolling a Die over a Labeled Board*, J. O'Rourke CCCG 2005; Buchin et al. CCCG 2007; De Biasi May 2012; Uljaj Dec 2026; `edemaine/topp` `Problems/P.000068` live Dec 11, 2026): **deciding whether a standard 6-sided die admits a rollable Hamiltonian cycle on a fully labeled rectangular board is `NP`-complete** (free start/pose, fixed `(0,0)` start/free pose, fixed `(0,0)` start/prescribed pose, fixed `RH`/`LH` die, or existential `RH`/`LH`). *(Square boards `W = H`, fixed aspect ratios, cycle uniqueness [disproved `30×9` by De Biasi 2012], and non-standard dice explicitly excluded.)*

## Sources & Exact Queries Run

1. **Primary Repo & Upstream Check (`14:31Z`, live `gh api`):**
   - `edemaine/topp:Problems/P.000068`: verbatim *"In December 2026, Uljaj~\cite{u-sflrrd-26} proved that deciding whether a standard die admits a Hamiltonian path on a fully labeled rectangle is NP-complete... **The complexity of deciding whether a fully labeled rectangle admits a rollable Hamiltonian cycle remains open.**"*
   - `luljaj/rolling-die-np`: `pushed_at: 2026-12-04T03:57:39Z`, `open_issues_count: 0`, `branches: ["main"]`, only 2 commits (`c907f974` Dec 3, `e66bec0d` Dec 4), description *"Lean verification of the rolling-die spanning-path decision theorem"* — path-only!
2. **`origin/main` & `RESULTS.md` dedup (`14:31Z`), `novelty_grep.py` (`0/359`), `isitsolved_watch.py` (`0`), & `hexagonmath/works.json` (`3,657` works, `0`):** `0` relevant hits (`RESULTS.md:9015` is De Biasi–Yakaryılmaz `USQUARE` `2PCA`).
3. **Live GitHub Code & Issue/PR Searches (`14:31Z–14:35Z`, ALL `200 OK`, ZERO `429`!):**
   - `"rollable Hamiltonian cycle"`: **`1`** (`edemaine/topp:Problems/P.000068` ONLY!).
   - `"rolling a die" "Hamiltonian cycle" "NP-complete"`: `7` (top 5: `edemaine/topp` + DAA textbooks/sklearn noise).
   - `repo:open-goat/pequalnp-proofs "rolling" "die"`: **`0`**; `"cube" "Hamiltonian"`: **`0`** (`"rolling"` alone: `6`, `L_meta`/`L_lib` rolling-hash/window noise).
   - `"rolling die" "Hamiltonian cycle" is:issue` (`2`, **both inspected**): `We-Solve/research#60` (closed: *"18x13... Refutes uniqueness only; decision complexity remains unclassified"*), `We-Solve/research#58` (closed: `TOP-5500054` solid-grid TSP). `is:pr`: **`0`**.
   - `"P.000068" is:pr`: `1` relevant — **`facebookresearch/atlas-lean#41993`** (open, Dec 12, 2026: statement formalization expanding TOPP 68 only, no complexity proof!).
4. **Web Search (`google_search`, `14:31Z`):** 4 queries covering `rolling a die Hamiltonian cycle NP-complete`, `Uljaj`/`u-sflrrd-26`, `TOPP Problem 68`, `De Biasi` -> `0` prior resolutions (De Biasi 2012 & CSTheory #40249 confirm blocked-cell cycles only, without-holes case open).

## Coverage Gaps (re-check at Gate 3)
- `S2`, `OpenAlex` (shared-IP budget exhausted), and `arXiv` API hit rate limits (`429`) in Gate 1 (note `P.000068` live Dec 11, 2026 + Uljaj Dec 4, 2026 + `google_search` cover the literature; retry `S2` for Buchin et al. CCCG 2007 at Gate 3 if available).
- `pequalnp.com` SPA internals (`open-goat/pequalnp-proofs` API `0`), non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
