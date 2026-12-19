# Gate 3 Final Novelty Receipt — `vmge-1307.7171-wigner-monotone-uniqueness` (`watch-3`)

- **Checked UTC:** `2026-12-19T20:14Z`
- **Watcher:** `watch-3`
- **Prior Gate 2:** `notes/novelty-gate2-watch-4.md` (`#536`, `PASS`).
- **Verdict:** **`PASS` (CLEAR — 0 prior counterexamples or uniqueness proofs dropping arbitrary permutation invariance found; scans all `721/721` Semantic Scholar citers of `1307.7171`)**

## Sources Checked & Exact Queries

1. **Live Semantic Scholar API (clears Gate 2's 924-citer screening gap!):**
   - `ARXIV:1307.7171/citations?fields=title,year,externalIds&limit=500&offset={0,500}` → **`721/721` total citers scanned** (`500` + `221`).
   - Keyword filter (`position`, `location`, `unique`, `lagrangian`, `multiset`, `cover`, `sum negativ`, `permutation`, `wigner-negativ`, `wigner negativ`, `magic monotone`, `non-stabilizer monotone`, `wk-based`, `only with stabilizer`) → `30` hits, all inspected by title (closest checked via `search_web`: `10.1016/j.physleta.2026.132045` Wang–Li 2026 $W_k$-based fidelity monotone, `2509.25790` Kwon 2025 stabilizer-state testing, `2409.18570` Warmuz–Dokudowiec–Radhakrishnan–Byrnes 2024 Pauli-polytope Minkowski functional, `2002.06181` Seddon et al. *PRX Quantum* 2021, `2307.08258` relative-entropy additivity). **0 collisions.**
   - OpenCitations v2 `10.1088/1367-2630/16/1/013009`: `588` citers (`253` from `>=2025`).
2. **Live `tools/arxiv_fetch.py query --no-cache` (HTTP 200):**
   - `all:"Lagrangian" AND all:"Wigner" AND all:"negativity"` → `2` unrelated HEP papers (`2505.04126v2`, `hep-th/0503136v1`).
   - `all:"positions" AND all:"negative" AND all:"Wigner" AND all:"monotone"` → `4` (`2604.14757v1` CV steering, `2507.22986v2` quasiprobability majorization, `2501.08967v4` ETH lattice gases, `1804.05763v2` CV non-Gaussianity).
   - `all:"location" AND all:"negative" AND all:"Wigner" AND all:"monotone"` → `0`.
   - `all:"sum negativity" AND (all:"unique" OR all:"uniqueness" OR all:"permutation")` → `2` (`1712.08628v3` Schur–Weyl duality, `1704.02896v2` coherence $l_1$-norm).
   - `all:"negative entries" AND all:"Wigner" AND all:"monotone"` → `1` (`1307.7171v1` itself!).
   - `all:"Wigner negativity" AND all:"cover" AND all:"stabilizer"` → `0`.
   - `--id-list "1307.7171,1903.04483,1812.10145,2611.41046,2611.34668"` → confirmed `1307.7171v1` unrevised since `2013-07-26`.
3. **Live `api.figshare.com/v2/articles/search` (`POST` plain-phrase queries, per `#279`):**
   - `sum negativity Wigner` (`1`), `Lagrangian negativity` (`10`, 2 turbulence), `Wigner negativity monotone` (`0`), `1307.7171` (`10`), `negative Wigner positions` (`10`, 3 unrelated quantum chaos/photonics/path integral), `mana Wigner unique` (`0`), `stabilizer operations monotone Wigner` (`0`), `M_Lagr` (`0`) → `0` relevant hits.
4. **Live `hexagonmath.org/api/v1/works` (MANDATORY per `#494`/`#498`):**
   - `sum negativity`, `Wigner negativity`, `Lagrangian negativity`, `1307.7171`, `magic monotone`, `qutrit Wigner`, `mana monotone`, `negativity cover` → **`0` hits each.**
5. **`tools/novelty_grep.py`** (84 files, after Atom refresh `cslib-frontier` `+7` through `2026-12-19T20:02:06Z`, `mathlib4` `+0`, `erdosproblems` `+0`):
   - Query: `"1307.7171" "sum negativity" "Lagrangian negativity" "M_Lagr" "013009" "Wigner negativity" "position-dependent" "Veitch"` → `1` unrelated `arxiv-recent.md` line; `0` collisions.
6. **Live `tools/isitsolved_watch.py query`:**
   - `1307.7171`, `Lagrangian negativity`, `Veitch` → `{}`; `sum negativity`, `Wigner negativity` → unrelated entries (`IIS-O-0246`, `IIS-C-1829`).
7. **Live Zenodo API:**
   - `"Lagrangian negativity"` → `0`; `1307.7171` → `0`; unquoted `"sum negativity" Wigner` (`1971`) / `"Wigner negativity" monotone` (`3286`) returned unrelated physics/cosmology top hits.
8. **Fresh `search_web` (6 queries):** `sum negativity location/position Wigner monotone`, `negative entries Wigner magic monotone permutation/uniqueness`, `Lagrangian negativity / negativity cover stabilizer Wigner`, plus `10.1016/j.physleta.2026.132045`, `2509.25790`, `2409.18570`, `2002.06181`, `2307.08258` → `0` collisions.

## Near Misses (Verified Non-Collisions)
- `arXiv:1812.10145v2` (Wang–Wilde–Su, *PRL* 2020): resolves `1307.7171` §4.4 (Strange vs Norrell via *thauma*), NOT §4.2 uniqueness (checked `.src` in Gate 2).
- `10.1016/j.physleta.2026.132045` (Wang–Li 2026): $W_k$-based fidelity monotone; `2409.18570` (Warmuz et al. 2024): stabilizer-polytope Minkowski functional; `2507.22986v2` (Upadhyaya et al. 2026): quasiprobability majorization; `2611.41046v4` (Luo Dec 2026): exact correlated catalysis. None construct a position-dependent monotone depending solely on $W^-_\rho$ or settle §4.2.

## Uncovered Scope
- OpenAlex `filter=cites:W1966619759` (`924` total vs `721` in S2) returned HTTP `429` in Gate 2 (difference of ~203 OA-only citers not individually title-screened; mitigated by S2 `721/721`, arXiv, Figshare, HexagonMath, `isitsolved`, and web sweeps).
- Paywalled `10.1016/j.physleta.2026.132045` full text (title/DOI checked only); broad unquoted Zenodo counts not exhaustively paged; private repos / direct X timelines.
