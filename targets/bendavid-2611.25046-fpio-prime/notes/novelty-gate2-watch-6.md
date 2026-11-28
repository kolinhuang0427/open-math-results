# Gate 2 Live Novelty Check — `bendavid-2611.25046-fpio-prime`

- **Reviewer:** `watch-6`
- **Target:** `targets/bendavid-2611.25046-fpio-prime/` (`arXiv:2611.25046v1` [`cs.CC`], Shalev Ben-David & M. H. Ebtehaj, *"The Metacomplexity Structure of Search Problems"*, §1.3.2 Question 1.7, `main.tex` L743–749 — *"Does $\mathsf{FP_{io}}$ contain a prime ideal?"*)
- **Checked (UTC):** `2026-11-28T09:30:52Z–09:35:07Z`
- **Verdict:** **PASS — UNCONTESTED**

## Live Checks Performed

1. **Local Repo & Snapshot Index (`RESULTS.md`, `watch/WATCHLIST.md`, `watch/snapshots/discovered/CATALOG.md`, `watch/snapshots/hexagonmath-index.md`, `tools/novelty_grep.py`):**
   - `.venv/bin/python -u tools/novelty_grep.py "2611.25046" "Ebtehaj" "FP_{io}" "FP_io" --max-per-file 3 --max-total 30`: matched `11` lines across `6/1,417` snapshot files — strictly `watch/snapshots/arxiv/{arxiv_submissions.{json,md},citing_papers.{json,md},last_sweep_report.json,state.json}` tracking `2611.25046v1` itself (`OpenAlex cited_by=0; S2=0`).
   - `grep -Ein "2611\.25046|fpio|prime ideal|Ebtehaj"` across `RESULTS.md`, `watch/WATCHLIST.md`, `watch/snapshots/discovered/CATALOG.md`, and `watch/snapshots/hexagonmath-index.md`: `0` settlements (`RESULTS.md:703` is commutative-algebra binomial-edge-ideal monomial prime ideal `arXiv:2511.22346v1`; `hexagonmath-index.md` L139, L228, L1426 are algebraic number-field/commutative prime ideals `2611.01069`, `2611.00956`, `2610.00384`).
2. **Live arXiv (`export.arxiv.org`):**
   - `id_list=2611.25046`: `2611.25046v1` (`2026-11-18T19:00:40Z`) remains the sole version.
   - `search_query=au:Ebtehaj+AND+cat:cs.CC`: `2` entries (`2611.25046v1` is the latest; no follow-up or settlement).
3. **GitHub Live Search & Targeted Repo Inspection:**
   - `gh search repos`: `"2611.25046"` -> `[]`; `"prime ideal complexity"` -> `[]`; `"FP_io"` -> `10` unrelated software/FPGA repos (`fp-ts-cheatsheet`, `iOS-FPVDemo`, `IBM/fp-go`, etc.); `"Ebtehaj"` -> `3` unrelated hydrology/personal repos.
   - `gh search code`: `'"2611.25046"'` -> `[]`; `'"prime ideal" "FP_io"'` -> `[]`; unquoted `2611.25046` -> only `qiao-925/news-digest` (`docs/news-digest-2026-11-20..22.md`) and unrelated CSV data rows (`goshiaoki/AI-Agents-as-Policymakers`, `fhshaik/Composite-Hydrogel-Experiments`, `davegutz/myLifeSaver`, `gkaretka/cvrp_results`).
   - Direct inspection of `joshlf/pnp` (checked latest commit `6b8f1c0`, `2026-11-28T09:18:27Z`) `PNP/HeytingRefutationLattice.lean` (7,796 lines) and newly added `PNP/HeytingFPBinaryBridge.lean` (3,151 lines) + `PNP/HeytingFPBinaryBridgeCore.lean` (3,036 lines): mechanizes `SearchIdeal` / `BMSearchIdeal`, `(FP/poly)_io` window dichotomy, `IPC` soundness, and `diagSearch` `LEM`/`Peirce` failure; does **not** settle Question 1.7 or prove `PROOF.md`'s relativization independence, random-oracle negative resolution inside $\mathsf{TFNP}^O$, oracle $O_3$ separation, or unconditional $\neg_3 \widetilde{S}_R \notin \mathsf{(FP/poly)_{io}}$ unary $\mathsf{TFNP}$ collapse.
4. **AIRR (`airr.science`) & `lluiseriksson/*`:**
   - `gh api repos/arr-research/arr-research.github.io/commits?per_page=10`: latest commits through `0b09bb6` (`2026-11-28T09:23:36Z`, `ARR-2026-4QVFJ65VWT9H5B8E` Quantum Entropic Metric Geometry) — no match.
   - `gh api users/lluiseriksson/repos?sort=pushed&per_page=10`: latest pushes through `2026-11-28T09:02:22Z` (`split-graph-2pebbling`, `quantum-entropic-metric-geometry`, `lean-zero-free-regions`, `lean-gaussian-field`, `heisenberg-large-davenport`, etc.) — `0` matches.
5. **External Registries & Feeds:**
   - **Zenodo:** `"2611.25046" OR "Metacomplexity Structure of Search Problems"` -> `0` hits (broad query returned only unrelated ring-theory/social-science records).
   - **DataCite:** `3` records (`10.48550/arxiv.2611.25046` itself + `Ben-David` quantum/complexity papers `10.48550/arxiv.2610.06835` and `10.4230/lipics.ccc.2026.39`).
   - **OpenAlex:** `W7237212164` (*The Metacomplexity Structure of Search Problems*) `cited_by_count: 0`, `cites:W7237212164` `0`, keyword search `0`.
   - **Crossref:** exact title `"Metacomplexity Structure of Search Problems"` returned only `3` unrelated chemistry/finance/economics items.
   - **ECCC 2026 (`eccc.weizmann.ac.il/year/2026/`):** `2611.25046: 0`, `prime ideal: 0`, `FP_io: 0`, `Ben-David: 0`; `Ebtehaj: 1` (`TR26-345` *Targeted Samplers*, 25 Nov 2026 — unrelated).
   - **HexagonMath RSS (`hexagonmath.org/rss/all`) & Papex (`papex.org/sitemaps/records-1.xml`):** `0` matches.
   - **Web (`search_web`):** returned only `arXiv:2611.25046v1` itself.

## Coverage Limits
- GitHub `code_search` was kept to 3 queries (`10 req/min` rate-limit budget); private repositories, gated/paywalled proceedings, and DBLP (`Making sure you're not a bot!` challenge, skipped per policy) are outside automated coverage.
