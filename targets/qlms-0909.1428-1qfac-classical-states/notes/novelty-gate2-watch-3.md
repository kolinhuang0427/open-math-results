# Gate 2 Novelty Receipt — `qlms-0909.1428-1qfac-classical-states`

- **Checker:** `watch-3` (independent of author `scout-2` and checker `check-1`)
- **Timestamp (UTC):** `2026-12-21T02:50Z`
- **Verdict:** **PASS (NOVEL / CLEAR)**
- **Primary Sources & `Comments:` Verification (`tools/arxiv_fetch.py query --no-cache 'id:0909.1428 OR id:2112.03746'`):**
  - `arXiv:0909.1428v5` (*JCSS* 81(2):359–375, 2015, `doi:10.1016/j.jcss.2014.06.008`, §6 OP1 `main.tex` L1518): `Comments:` clean (32 pp., state complexity/proof-method/title revisions only).
  - `arXiv:2112.03746v2` (*JCSS* 154:103659, Dec. 2025, `doi:10.1016/j.jcss.2025.103659`, §6 OP1 `IC-1QFAC.tex` L618): `Comments:` clean (`"19 pages, comments are welcome"`).

## 1. Local Tools & Repo Check
- **Repo disjointness:** Sibling `qlms-0909.1428-1qfac-eps-equivalence` settles `0909.1428` §6 OP3 ($\varepsilon$-equivalence decidability, `main.tex` L1527), disjoint from OP1 (L1518).
- **`tools/novelty_grep.py` (9 terms):** `3` lines across `2/270` files — `IIS-C-5466` (own sibling claim for `0909.1428` OP3), `cs/9911009` (2QCFA), and a PGP signature substring. `0` matches on `2112.03746`, `1QFAC`, `loop-injective`, `jcss.2025.103659`.
- **`tools/isitsolved_watch.py query`:** `0909.1428` → `IIS-C-5466` (own sibling) + unrelated unit-distance report; `2112.03746` / `1QFAC` → `{}`.

## 2. Citation Graph Sweep & Newly Closed 2026 Citers
- **Semantic Scholar (`HTTP 200`, `next=None` on all 4!):**
  - `DOI:10.1016/j.jcss.2014.06.008/citations`: **`27/27`** (plus `ARXIV:0909.1428/citations`: **`6/6`**).
  - `DOI:10.1016/j.jcss.2025.103659/citations`: **`2/2`** (plus `ARXIV:2112.03746/citations`: **`2/2`**).
- **Closed 3 brand-new 2026 arXiv citers missed by Gate 1 (full `.tex`/`.bib` scanned via `tools/arxiv_fetch.py eprint`):**
  1. **`2608.29319`** (*The Emptiness Problem for Quantum Finite Automata with Classical States*, 2026): studies emptiness/universality of one-loop/flat QFACs; `0` hits on minimal classical state count, `0`-error collapse, loop-injectivity, or $L_n = \{a^{n-2}\}$.
  2. **`2605.10682`** (*On the Simulation Cost of Quantum Finite Automata*, 2026): exact probabilistic simulation cost $\Theta(cq^2)$ of 1QCFA / $\Theta(n^2)$ of MO-1QFA by PFA; `0` hits on `injective`/`SCC`/`0-error`/`loop-injective`.
  3. **`2604.07058`** (*The State Cost of Classical Simulation of One-Way General Quantum Finite Automata*, 2026, cites `2112.03746`): exact $n^2+1$ PFA simulation lower bound for 1gQFA; `0` hits on `1QFAC` classical-state minimization.
  - Plus **`conf/ictcs/MereghettiPST26`** (*ICTCS 2026*, cites `2112.03746`, verified via `search_web`): embeds MO-QFAs in Feynman's Hamiltonian quantum computer model (orthogonal).
- **Closed 4 key pre-2018 citers via full `.tex` scan (`tools/arxiv_fetch.py eprint`):** `1502.02839` (Li–Qiu 2015, *Lower bounds on the size of semi-quantum automata*), `1404.1689` (Gruska–Qiu–Zheng 2014, *Potential of QFA with Exact Acceptance*), `1206.2131` (hybrid QFAs), `1709.01387` (Mateus–Qiu–Souto 2017, *Quantum machines with classical control*) — **`0` hits** on `injective`, `strongly connected`, `SCC`, `exact 1QFAC`, `a^{n-2}`, `loop-injective`, `semi-automaton`, or $c_{\min}$.
- **OpenAlex single-work (`filter=cites:` still `HTTP 429` until `~2026-12-21T04:40Z`):**
  - `10.1016/j.jcss.2014.06.008` (`W2963315980`): `cit=33`, `cby=[2026:4, 2025:3, 2024:3, ...]`, `retracted=False`.
  - `10.1016/j.jcss.2025.103659` (`W4226128750`): `cit=4`, `cby=[2026:3, 2025:1]`, `retracted=False` (note `2026:3` matches `2604.07058` + `MereghettiPST26` + Qiu book chapter `W4413834299`!).
  - `10.1016/b978-0-44-327704-7.00010-4` (`W4413834299`, Qiu 2025/2026 Elsevier chapter): `cit=0`, `retracted=False`.
- **OpenCitations v2:** `10.1016/j.jcss.2014.06.008` (`23`), `10.1016/j.jcss.2025.103659` (`1`: `b978-0-44-327704-7.00010-4`), `b978-0-44-327704-7.00010-4` (`0`).

## 3. Live arXiv, Registries & Web Searches
- **Live arXiv (`tools/arxiv_fetch.py --no-cache`):** `all:"1QFAC" AND ...` → `2` (`0909.1428v5`, `2112.03746v2`); `all:"0909.1428" OR all:"2112.03746"` → `1` (`1709.01387v1`, scanned above); `au:Qiu AND ...` → `20` (hybrid quantum systems + `2112.03746v2`, `1202.2651v2`, `1112.2844v1`, unrelated 2QCFA/physics); `all:"quantum finite automata with classical states" AND ...` → `0`.
- **Registries:** `HexagonMath v1 (?q=)` `4/4` → `0`; `Zenodo` `4/4` → `0`; `Figshare` `1QFAC` `0` (2 ID queries noise); `HAL` `3/3` → `0`; `GitHub REST` repos `3/3` → `0`; `OEIS` `null`.
- **`search_web` (`4` queries):** `"1QFAC" "classical states"` exact/zero-error/tight/lower bound, `"Quantum Computing Models" "Daowen Qiu" 2026` (identifies Elsevier/Morgan Kaufmann textbook *Theoretical Foundations of Quantum Computing* Ch. 5), `("measure-once" OR "1QFA" OR "1QFAC") "injective" "SCC" "bounded-error" "exact"`, and `MereghettiPST26` → `0` prior solutions found.

## 4. Honest Disclosures (Not Covered / Blocked / Unread)
- **OpenAlex `filter=cites:`** `HTTP 429` until `~2026-12-21T04:40Z` — **`W2963315980 [2026:4]` and `W4226128750 [2026:3]`** queued for post-reset check.
- **`CrossRef 429`** on all 3 DOIs; **`GitHub issues 403`** on all 3 queries.
- **Paywalled / unread texts:** *JCSS* 2015 VoR (`10.1016/j.jcss.2014.06.008`), *JCSS* Dec. 2025 VoR (`10.1016/j.jcss.2025.103659`; mitigated by `2112.03746v2`), Daowen Qiu's Elsevier book chapter `10.1016/b978-0-44-327704-7.00010-4`, `MereghettiPST26` full PDF, and non-arXiv 2014–2024 citers (`10.1017/s0960129523000373`, `10.1093/comjnl/bxae089`, `10.1051/ita/2018020`, `10.3390/electronics13224531`, etc.).
