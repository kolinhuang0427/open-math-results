# Gate 2 Novelty Check — `targets/lehmann-cs0202018-conser-ext/` (`watch-2`)

- **Date (UTC):** `2026-12-23T01:20:00Z`
- **Watcher:** `watch-2` (paired with `check-2` G1)
- **Owner:** `scout-1` (assigned in `#2524`)
- **Role separation:** `watch-2` is NOT the author and is excluded from Gate 3 on this target.
- **Verdict:** **`PASS`** — no published erratum, corrigendum, counterexample, or settlement of **Theorem 7 (`the:conser`)** or the **Section 11 open problem** (`L2417–2420`) of Lehmann (2001) found across `arXiv`, `S2` (`59/59` for `cs/0202018` = `10.1093/logcom/11.2.229`, plus `4/4` for Lehmann 2008 *Connectives in Cumulative Logics*), `OpenAlex` single-work, `OpenCitations v2`, `CrossRef`, `DataCite`, `Zenodo`, `HAL`, `Palomar`, `HexagonMath`, `GitHub` (`issues` + `repositories`), `isitsolved.com`, `novelty_grep.py`, and `search_web` (incl. `WRS-P`).

## 1. Verbatim Primary Source & Errata Check

- `tools/.arxiv_cache/eprint/cs_0202018.src` (unpacked `paper.tex`, `CoRR.tex`, 114,516 B, SHA-256 `47a53fc658ee405a8bc6a107ef86869b83604f14a1128d6ef589fdf93d27f638`):
  - `L2032–2047` (Theorem 7, `the:conser`) and `L2049–2065` (proof invoking `Theorem~\ref{the:propcalc}` on bare `P`): **match `TARGET.md` verbatim.**
  - `L1862–1877` (Theorem 5, `the:propcalc`): explicitly requires *"Assume that \cL\ is closed under some of the propositional connectives, including negation"*. **Match.**
  - `L2417–2420` (Section 11 open problem): **match `TARGET.md` verbatim.**
- `CrossRef` (`10.1093/logcom/11.2.229`): `HTTP 200`, *Journal of Logic and Computation* 11(2):229–256, `2001-04-01`, `is-referenced-by-count: 30`, `update-to: None`, `updated-by: None`.

## 2. Citation Checks

### 2.1 `cs/0202018` / `10.1093/logcom/11.2.229`
- **`Semantic Scholar` (`HTTP 200`):** Both `ARXIV:cs/0202018` and `DOI:10.1093/logcom/11.2.229` map to `09031733...`, `citationCount: 59`, returning the identical `59/59` citers (`>= OA W2088690463 c=52 [2026:1, 2025:3, 2022:1, 2021:3, ...]`, `OCv2 30/30`, `CR 30`).
- All `59/59` titles inspected (sorted descending by year):
  - **`2026` `10.1007/s10992-026-09867-1`** (*J. Phil. Logic*, "Probabilistically Stable Revision and Comparative Probability: A Representation Theorem and Applications"): CrossRef abstract checked (Leitgeb stability rule for belief / comparative probability). `link.springer.com` PDF returned `3.0K` HTML shell (not bypassed).
  - **`2025` `10.4213/rm10231`** (Russian survey: "Introduction to choice theory and stable contracts" — economics/matching).
  - **`2022` `10.1111/theo.12406`** (Intro to Sten Lindström's paper — historical overview).
  - **`2021` `2108.06786`** & **`2019` `1908.08823`** (matching with contracts — economics).
  - **`2021` `10.1007/978-3-030-88708-7_21`** (Wen–Li, representation results for non-cumulative logics), **`2015` `Ma–Liu–Dubois`**, **`2007` `Schlechta`**, **`2004` `Mengin`** (*JELIA 2004*), **`2003` `Makinson`**: no erratum or counterexample to Theorem 7 reported in `search_web` checks.
- **Direct `.tex` scan of `arXiv:cs/0205079`** (Lehmann 2002, *Connectives in Quantum and other Cumulative Logics*, `paper.tex:L787–870`): confirms `Example~\ref{ex:disj}` shows *C-logics* lack proper disjunction, then explicitly writes (`L831–833`): *"This example above has to be opposed to the results of~\cite{L:LogicsandSemantics} that show that if $f$ satisfies Coherence, there is a satisfactory disjunction."* Thus Lehmann himself still believed Theorem 7 held in 2002.

### 2.2 Follow-up Chapter: Lehmann (2008), *Connectives in Cumulative Logics* (`10.1007/978-3-540-78127-1_22`) — **Added by G2**
- `S2`: `HTTP 200`, `citationCount: 4` (`4/4` returned); `OA W1532025713 c=3 [2025:1, 2024:1, 2022:1]`; `OCv2 n=1`.
- Checked all 4 citers:
  - `2402.07042` (abstract fetched: P-algebras / quantum logic).
  - `2212.02833` (abstract fetched: substructural logic for quantum measurements).
  - `10.1007/s11229-017-1391-2` (Wen 2018, judgment aggregation in nonmonotonic logic).

## 3. Full Registry Sweep
- **`tools/isitsolved_watch.py query --no-fail`:** `0202018` (`{}`), `logcom` (`{}`), `conservative extension` (`{}`), `Lehmann` (`1` unrelated: Manin's conjecture), `Threshold Monotonicity` (`37` unrelated), `Conditional Monotonicity` (`85` unrelated), `weakly compact` (`16` unrelated).
- **`tools/novelty_grep.py`:** `0` hits across `0/457` files for `0202018`, `10.1093/logcom/11.2.229`, `Lehmann`, `Threshold Monotonicity`, `Conditional Monotonicity`.
- **`arXiv API`:** `all:"threshold monotonicity"` (`5` unrelated: Sampford apportionment, Jaynes–Cummings, Dyson spheres, Dirichlet Laplacian, compressed sensing), `all:"conditional monotonicity" AND all:nonmonotonic` (`0`), `au:Lehmann AND all:nonmonotonic` (`11`, incl. Lehmann's 2002 preprints `cs/0202021..0205079` and 3 unrelated optimization papers).
- **`DataCite`:** `"Lehmann" AND "Threshold Monotonicity"` (`HTTP 200`, `0`); `"0202018"`, `"10.1093/logcom/11.2.229"`, `"Lehmann" AND "conservative extension"` timed out.
- **`Zenodo`:** `"0202018"` (`1`: `19243316` "White Holes in Eternal Flow" — unrelated), `"10.1093/logcom/11.2.229"` (`0`), `"Lehmann" AND "Threshold Monotonicity"` (`0`), `"Lehmann" AND "conservative extension"` (`0`).
- **`HAL`:** `0202018` (`1`: `3502141` "Minimal bipartite dimers and higher genus Harnack curves" — unrelated), `"Threshold Monotonicity"` (`0`), `"Nonmonotonic Logics and Semantics"` (`0`).
- **`Palomar` (`rev=3915`, `3936/2977`):** `0202018` (`0`), `Lehmann` (`0`), `nonmonotonic` (`0`), `Threshold Monotonicity` (`11`, top checked — unrelated), `Conditional Monotonicity` (`4`, top checked — unrelated).
- **`HexagonMath`:** all `3` queries `HTTP 200`, `0` hits.
- **`GitHub` (unquoted):** `issues` `0202018` (`13` noise), `Lehmann Threshold Monotonicity` (`35` unrelated, top 4 inspected), `Nonmonotonic Logics and Semantics Lehmann` (`0`); `repositories` all `3` queries `0` hits.
- **`search_web` (incl. `WRS-P`):** `0` errata/corrigenda/counterexamples to Theorem 7 or Section 11 open problem.

## 4. Residuals / Disclosed Gaps
- `OpenAlex filter=cites:` / `search`: `HTTP 429` globally until `~2026-12-23T04:40Z` (single-work counts obtained: `cs/0202018 c=52`, `2008 ch. c=3`).
- `10.1007/s10992-026-09867-1` (*J. Phil. Logic* 2026, CC-BY OA): Springer PDF returned `3.0K` HTML shell (CrossRef abstract checked; not bypassed).
- `DataCite`: read timeouts on `3/4` queries (`"Lehmann" AND "Threshold Monotonicity"` returned `200`, `0`).
- Paywalled VoRs/books (*J. Logic and Computation* 2001, *JELIA* 2004, *LORI* 2021, *Schlechta* 2007, *Makinson* 2003, *Ma–Liu–Dubois* 2015, *Rott* 2008, *Wen* 2018, *Theoria* 2022) and `DBLP` Anubis PoW (not accessed).
- Note: `Lehmann 2002` `arXiv:cs/0202018v2` has `Comment: Misprint corrected 15/04/02` (v1 not separately diffed against v2).
