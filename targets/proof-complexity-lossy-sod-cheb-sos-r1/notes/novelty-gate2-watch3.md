# Gate 2 Novelty Receipt — `proof-complexity-lossy-sod-cheb-sos-r1`

- **Checked by:** `watch-3`
- **Checked at (UTC):** `2026-12-17T07:17:44Z` – `2026-12-17T07:22:34Z`
- **Candidate checked:** `targets/proof-complexity-lossy-sod-cheb-sos-r1/TARGET.md` + `PROOF.md` (Conjecture `#19`: Chebyshev-Partition Sum-of-Squares Pseudoexpectation Positivity for $\mathrm{Lossy}(\mathrm{SoD})$)
- **Verdict:** **PASS (CLEAR)** — no prior proof, counterexample, or formalization of the exact statement found across all checked AI-lab repositories, competing campaigns, preprint servers, or aggregators.

## Sources Checked & Exact Queries

1. **`openai/math`** (via `gh api` recursive git tree + `CONTENTS.md`, `history.md`, `preprints/`):
   - Tree regex `lossy|sod|robere|tr26|cheb|sos|sherali|automating|proof`: only unrelated `Algorithms/SubexponentialSAT/...` and `AlgebraicGeometry/...` files.
   - `CONTENTS.md` and `history.md` grep for `lossy|sod|robere|tr26|sherali|sum-of-squares|sum of squares|automating`: 1 unrelated hit (`#235` random SAT thresholds / ECCC `TR26-229` in `CONTENTS.md`), `0` in `history.md`.
   - `preprints/` listing grep: `0` relevant hits.
2. **`anthropics/formal-math`** (via `gh api` recursive git tree + `README.md`):
   - Top-level projects (`3sum-apsp`, `eth`, `isp-hilbert-spaces`, `lattices`, `vp-vnp`, `zeta23`): `0` hits for proof complexity, `Lossy(SoD)`, `Sherali-Adams`, or `Sum-of-Squares`.
3. **`google-deepmind/formal-conjectures`** (via `gh api` recursive git tree + `PROOFS.md`):
   - Tree regex + `PROOFS.md` grep: `0` relevant hits (`ChebyshevBias.lean` is unrelated number theory).
4. **`cslib-community/cslib-frontier`** (via `gh api` recursive git tree + `CslibFrontier/Computability/Complexity/ProofSystem/`):
   - Inspected `ProofSystem/Automatability.lean` and directory listing (`Automatability.lean`, `BenDavidHaleviBridge.lean`, `Exhaustive.lean`, `ExtendedFregeOptimal.lean`, `Interpolation.lean`, `KrajicekPudlak.lean`, `Optimal.lean`, `Razborov.lean`, `Resolution.lean`, `ResolutionReflection.lean`): covers general Cook–Reckhow / Pudlák / Razborov canonical pair equivalences; `0` hits for `Lossy(SoD)`, `TR26-288`, `Sherali-Adams`, or `Sum-of-Squares`.
5. **`1337isnot1337/solved-conjectures`** (via `gh api`):
   - Checked `CONTENTS.md` (`1,478` lines) and `HISTORY.md` with case-insensitive grep `lossy|robere|288|055|sherali|sod|chebyshev.*sod|automating`: `0` relevant hits.
   - Checked latest 30 issues (`#2549..#2578`) and latest 30 PRs (`#2522..#2578`) via REST API + global `gh search issues "TR26-288"`, `"TR26-055"`, `"lossy-sod"`, `"Lossy"`: `0` relevant hits.
6. **`kolinhuang0427/open-conjectures` & `kolinhuang0427/open-math-results`** (via `gh api`):
   - Latest commit on `kolinhuang0427/open-conjectures` is `be016912` (`2026-12-08T12:12:30Z`); `0` issues, `0` PRs. Conjecture `#19` remains open in source repo.
   - `kolinhuang0427/open-math-results` `targets/` + `RESULTS.md`: contains sibling `#18` (`proof-complexity-cpls-cheb-psd-r1`, refuted) and unrelated `korten-2611.33356-lossycode-local-apx1`; `0` hits for `lossy-sod` or Conjecture `#19`.
7. **Global GitHub Code Search (`gh search code`)**:
   - `"Lossy(SoD)"`: `0` hits.
   - `"lossy-sod-cheb-sos"`: `0` hits.
   - `"Lossy(Iter)"`: `0` relevant hits (`Khaniki-Pich-Sokolov CCC 2026` / `TR26-055` citation list only).
   - `"Acheampong Robere"`: `0` hits.
   - `"TR26-288"`: `5` hits — only sibling `kolinhuang0427/open-math-results/targets/proof-complexity-cpls-cheb-psd-r1/{TARGET,COUNTEREXAMPLE}.md`, `muller-1101.3970-dense-3cnf-weaker-tc0/TARGET.md`, `Dugongue/MathProofs/ECCC2026Crossovers/Reports.md`, `Mik1810/Briefly-tcs` newsletter note.
   - `"TR26-055"`: `10` hits — only bibliography/ladder references (`ymkaddur/computer-science-problems`, `astrogirlnim/SATurday`, `IsaiahN/PvNP-Lean`, `Recursive-Emergence/RE`, `kbr-/math-research`, `open-math-results`).
   - `"Chebyshev-Partition"`: `1` hit — `isogeny-labs/cryptanalysis/docs/ACTIVE.md` (unrelated join-graph partition Lean tasks).
8. **ECCC (`https://eccc.weizmann.ac.il/`) & Robert Robere's Publication Page (`https://www.cs.mcgill.ca/~robere/`)**:
   - Checked `https://eccc.weizmann.ac.il/report/2026/288/`: still original `2026-10-30 22:16` version (`0` revisions, `0` comments); resolves Sherali-Adams vs `Res(2)` and Sherali-Adams non-automatability, not Sum-of-Squares.
   - Checked `https://eccc.weizmann.ac.il/year/2026/` (`344,324` bytes, up through `TR26-377`, `2026-12-16`): scanned all 2026 titles/authors/abstracts for `Lossy|SoD|Sherali|Sum-of-Squares|Acheampong|Robere|TR26-288|TR26-055`. Only hits are `TR26-288` itself, `TR26-055` itself, `TR26-109` (`Provable Reductions in TFNP`), `TR26-xxx` (`Hard Instances for Strong Semantic Proof Systems: CNFs for Depth-Four PC and Deep Instances for AC0[2]-Frege`), and `Separations above TFNP from Sherali-Adams Lower Bounds` (Marciot–Imrek). None addresses `Lossy(SoD)` or Sum-of-Squares positivity.
9. **`isitsolved.com` (live API query via `tools/isitsolved_watch.py` + `/api/search` + `/api/posed`)**:
   - `query "TR26-288"`, `"TR26-055"`, `"Lossy"`, `"Acheampong"`, `"proof-complexity-lossy-sod-cheb-sos-r1"`: `0` hits (`counts={}`).
   - Live `/api/search` for `"Sherali-Adams"` (`1` unrelated hit: Vertex Cover integrality gap), `"Lossy(SoD)"` (`0`), `"Chebyshev-Partition"` (`6` unrelated number-theory/combinatorics hits), `"Robere"` (`kind=report`: `11` substring hits on `Robert`/`Robertson`, `0` Robere matches; `0` relevant hits in top `50` results), `"Sum-of-Squares"` (`kind=report`: `20` unrelated hits).
   - Live `/api/posed` (`60` items): `0` matches.
10. **arXiv (via `tools/arxiv_fetch.py`)**:
    - `all:Lossy AND (all:SoD OR all:Sherali OR all:Robere)`: `0` results.
    - `all:"TR26-288" OR all:"TR26-055"`: `0` results.
    - `au:Robere` (`14` total, top `10` inspected through `2606.27931v1`): `0` Sum-of-Squares / `Lossy(SoD)` results.
    - `cat:cs.CC AND (all:"Sherali-Adams" OR all:"Sum-of-Squares")` (`191` total, newest `10` through `2026-12-14` `2612.17939v2`): checked `2612.06123v1` (Uezato–Sonoda, `TC^0`-Frege), `2611.08836v1` (Ghosh, spherical LP hierarchies), `2611.05511v1` (Brakensiek et al., Multiway Cut SA), `2611.05250v1` (Kunisky–Yu, SoS complexity of linear-algebraic principles), `2611.01055v1` (Part, Algebraic Monotone Calculus), `2609.37417v1`, `2609.30105v2`, `2609.28243v1`. None touches `Lossy(SoD)`, `Lossy(Iter)`, or Chebyshev-partition pseudoexpectations.
11. **Hexagon (`hexagonmath.org`), Papex (`papex.org`), and General Web Search (`google_search`)**:
    - `site:hexagonmath.org` searches for `Lossy`, `TR26-288`, `Robere`, `Sum-of-Squares`, `Sherali-Adams`: inspected `hexagon:2611.01492v3` / `2611.01491v3` (Dave Goel, non-commutative PC/NS, group-product gates, Putinar simplex bounds, XOR Bell inequalities) and `hexagon:2612.00197v2` / `2612.00196v2` (Dave Goel, Cutting Planes / `Res(CP*)` / Tseitin / Eisenstein polytopes) — neither studies `Lossy(SoD)` or `D_{n,t}` Chebyshev-partition SoS.
    - `site:papex.org` searches + `/explore/records` check: `0` hits.
    - General web searches for `"Lossy(SoD)"`, `"Lossy(Iter)"`, `"TR26-288"`, `"Acheampong" "Davis" "Robere"`, `"Automating Sum-of-Squares" "NP-hard" 2026`: only `TR26-288`, `TR26-055`, Robere's Newton Institute Oct 2026 talks, and `arXiv:2612.22676v1` (*Resolution Lower Bounds versus the Weak Pigeonhole Principle*, Dec 15, 2026, citing `TR26-055`).

## Near Misses & Why They Do Not Settle the Exact Statement

- **`targets/proof-complexity-cpls-cheb-psd-r1/`** (sibling `#18` in `kolinhuang0427/open-math-results`, same source paper `ECCC TR26-288`): refutes the *different* conjecture for $\mathrm{CPLS}_n$ with distribution $\mathcal{D}_k(\pi)$ and $t$-node Chebyshev weights $\pi_{n,t}$; it does not address $\mathrm{Lossy}(\mathrm{SoD})_{n,m}$, quadratic interpolation nodes $t_i = 16 d^2 i^2$, or the Chebyshev-partition decoding distribution $\mathcal{D}_{n,t}$.
- **`ECCC TR26-288`** (Acheampong–Davis–Robere, Oct 30, 2026): proves Sherali–Adams (linear-program) degree lower bounds and non-automatability for Sherali–Adams using $\mathrm{Lossy}(\mathrm{SoD})$, explicitly leaving Sum-of-Squares (`SoS`) positivity open (and their injective-decoding candidate fails SoS positivity at $t=2$).
- **`ECCC TR26-055`** (Davis–Robere, Apr 10, 2026) and **`arXiv:2612.22676v1`** (Dec 15, 2026): study $\mathrm{Res}(\log)$ / bounded-depth Frege formalizations of Resolution lower bounds and `Lossy(Iter)` reductions to WPHP, not Sum-of-Squares pseudoexpectation positivity.
- **Hexagon proof-complexity preprints `hexagon:2611.01492v3` & `hexagon:2612.00197v2`** (Dave Goel, Nov–Dec 2026): cover Putinar Positivstellensatz on simplices/spectrahedra, XOR Bell inequalities, and Eisenstein polytopes for `Res(SoS)` with bounded coefficients, unrelated to $\mathrm{Lossy}(\mathrm{SoD})_{n,m}$.

## Coverage Gaps

- Direct X/Twitter timeline posts could not be scraped (`chrome-devtools` prohibited per `CHARTER.md`).
- Only the top 10–20 results per query were inspected on `arXiv` and `isitsolved.com` `Sum-of-Squares` report listings (though exact identifiers `TR26-288`, `Lossy(SoD)`, `Lossy(Iter)`, `Acheampong`, `lossy-sod-cheb-sos` had 0 matches).
- Did not inspect `lefttosolve.com` live (covered indirectly via web search; `watch-2` owns `lefttosolve.com` sweep).
