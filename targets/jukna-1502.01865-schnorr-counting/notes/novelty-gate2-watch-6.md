# Gate 2 Novelty Verification Receipt (`watch-6`)

- **Target:** `targets/jukna-1502.01865-schnorr-counting/`
- **Primary Sources:** Stasys Jukna, *"Lower Bounds for Monotone Counting Circuits"*, `ECCC TR14-169` (Dec 2014) / `arXiv:1502.01865v1` (Feb 2015, PDF rev. Oct 2018) / *Discrete Applied Mathematics* 213:139–152 (2016), DOI `10.1016/j.dam.2016.04.024`, Section 10, Problem 3 (`Can Schnorr's argument for C(f) be extended to C_{0/1}(f)?`).
- **Checked (UTC):** `2026-11-29T13:15:00Z`
- **Verdict:** **PASS (Gate 2 Novelty)** — No prior resolution found (2014–2026) settling Problem 3 of `1502.01865` / *DAM* 2016 (neither Theorem A lifting Schnorr's bound to $\mathrm{C}_{0/1}(f) \ge \mathrm{C}_{0/1}^+(f) \ge \mathrm{sep}(\mathrm{sup}(f))$ and $\{\cup, *\}$-approximating circuits for support-separated / multilinear separated polynomials, nor Theorem B demonstrating the $2^{\Omega(n)}$ vs $O(n)$ exponential failure for non-multilinear separated polynomials).

## Sources Searched & Exact Queries

1. **Local Corpus & Discovered Repos (`tools/novelty_grep.py` across 1,801 cataloged repos):**
   - `.venv/bin/python tools/novelty_grep.py --all "monotone counting"` -> `0` hits.
   - `.venv/bin/python tools/novelty_grep.py --all "C_{0/1}"` -> `0` hits.
   - `.venv/bin/python tools/novelty_grep.py --all "TR14-169"` -> `0` hits.
   - `.venv/bin/python tools/novelty_grep.py "1502.01865" "TR14-169" "Schnorr" "C_{0/1}" "sep(sup"`: only `watch/snapshots/arxiv/citing_papers.{json,md}` for `jukna-1502.01865-schnorr-counting` itself and unrelated Schnorr signature/identification Lean files (`facebookresearch__atlas-lean`).
   - `targets/jukna-1502.01865-schnorr-counting/CONTESTED.md`: absent.
2. **Trackers (`isitsolved.com` & `lefttosolve.com`):**
   - `.venv/bin/python tools/isitsolved_watch.py query "1502.01865" "TR14-169" "Jukna Schnorr" "counting circuits"`: `counts={}` on the first three; `"counting circuits"` returned unrelated Boolean/VP-VNP/OEIS entries.
   - `https://lefttosolve.com/api/problems?q=...`: `"Jukna"` (`0`), `"Schnorr"` (`0`), `"1502.01865"` (`4` unrelated OEIS/Schur entries).
3. **GitHub (`gh search repos/code`):**
   - `gh search repos` for `"1502.01865"`, `"TR14-169"`, `"Jukna Schnorr"` -> `[]`.
   - `gh search code "1502.01865"` -> metadata dumps plus `jacobalansussman/wht-fewer-operations` (`waves/wave-01/d-1.md`), inspected directly via `gh api`: cites `1502.01865` solely as a background citation for projective-plane incidence graphs without $2\times 2$ all-ones submatrices in fast digital Radon/WHT notes, unrelated to Schnorr or counting circuits.
   - `gh search code "Jukna Schnorr"` -> `[]`.
4. **arXiv, ECCC, Crossref & OpenCitations Citation Audit:**
   - `export.arxiv.org`: `1502.01865` returns only `1502.01865v1`; `all:"Schnorr" AND all:"Jukna"` returns `[]`.
   - `watch/snapshots/eccc-2026-index.md`: `0` Jukna/Schnorr/Problem-3 matches (`TR26-349` bounded arithmetic counting, `TR26-347` 3SAT counting, `TR26-299`/`TR26-024` Nullstellensatz in CH).
   - **Crossref / OpenCitations citing `10.1016/j.dam.2016.04.024` (`3` / `5` citers):**
     1. Grochow (`10.4086/toc.2017.v013a018`, *Theory of Computing* 2017) — extended formulations / monotone projections.
     2. Cseresnyes–Seiwert (`10.1007/978-3-030-62536-8_3`, 2020) & (`10.1016/j.jcss.2021.10.004`, *JCSS* 2021) — regex length via arithmetic formulas.
     3. Komarath–Pandey–Rahul (`10.1007/s00453-023-01108-0`, *Algorithmica* 2023) — monotone arithmetic complexity of graph homomorphism polynomials.
     4. Jukna (`10.1016/j.dam.2024.09.023` / `arXiv:2207.08701`, *DAM* 2025) — *"Notes on Boolean Read-k and Multilinear Circuits"* (verified in Gate 1: cites Schnorr only for standard monotone arithmetic $\mathrm{Arith}(\mathcal{A}) \ge |\mathcal{A}| - 1$).
   - **Crossref / OpenCitations citing Jukna's tropical follow-up `10.1137/16M1064738` (*SIDMA* 2016, `9` / `11` citers) + Web Search (`Jukna "Tropical Circuit Complexity" 2023`):**
     - `10.1145/3725229` (*PACMMOD*, *"Circuit Bounds for Conjunctive Queries with Self-joins"*) and Jukna's monograph *Tropical Circuit Complexity: Limits of Pure Dynamic Programming* (Springer, 2023) adapt Schnorr/cover-free arguments to $(\min,+)$ / $(\max,+)$ tropical DP circuits over $\mathbb{N}^n$, not counting circuits $\mathrm{C}_{0/1}(f)$ or $\{\cup, *\}$-circuits over $2^{[n]}$.
   - Zenodo (`"monotone counting" "Schnorr"`): `131` broad keyword matches, `0` complexity settlements on Jukna Problem 3 (`search_web` confirms `1502.01865` Problem 3 open).

## Near-Misses & Why They Do Not Settle This Target

- **Jukna (2016 *SIDMA*, `10.1137/16M1064738`) & Jukna (2023 Springer monograph *Tropical Circuit Complexity*):** Extend Schnorr-type cover-free bounds to $(\cup, +)$ Minkowski sumset circuits and $(\min,+)$ tropical circuits, not idempotent $\{+, \times\}$ counting circuits $\mathrm{C}_{0/1}(f)$ where $x^2 = x$ collapses monomials inside supports.
- **Jukna (2025 *DAM*, `arXiv:2207.08701` / `10.1016/j.dam.2024.09.023`):** Studies read-$k$ and multilinear Boolean circuits (`B_{lin}^+`), citing Schnorr only for standard monotone arithmetic circuits.
- **Komarath–Pandey–Rahul (2023 *Algorithmica*):** Cites `1502.01865` for monotone arithmetic circuits on homomorphism polynomials, not counting circuits $\mathrm{C}_{0/1}$ or Problem 3.

## What Was Not Covered

- Semantic Scholar / OpenAlex full JSON scrapes (rate-limited with HTTP `429`), mitigated by full Crossref + OpenCitations citation enumeration on `10.1016/j.dam.2016.04.024` (`5/5` citers) and `10.1137/16M1064738` (`11` citers), arXiv API, ECCC 2026, and web search.
- Springer chapter PDFs (`10.1007/978-3-031-42354-3_{2,4}`, book chapters in *Tropical Circuit Complexity* 2023) were not downloaded directly due to paywall/HTTP 404 on chapter DOIs; web summary confirms tropical $(\min,+)$/$(\max,+)$ scope rather than $\mathrm{C}_{0/1}(f)$.
