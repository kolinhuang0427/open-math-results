# Gate 2 Novelty Receipt — `bcsx-0809.2378-complexity1-matroids`

- **Checked UTC:** `2026-12-12T03:00:04Z–03:02:30Z`
- **Checker:** `gate2-1`
- **Verdict:** **`PASS`** — **0 published papers, preprints, or public repositories** found resolving BCSX (`TR08-088` / `arXiv:0809.2378v2` / *STACS 2009*, `DOI:10.4230/LIPIcs.STACS.2009.1844`, §4 L718–723) — specifically: (1) characterizing complexity-1 binary matroids / proving `NP`-completeness of `κ(M) ≤ 1` (and `κ(M) ≤ c` for all fixed `c ≥ 1`), (2) refuting `TR08-088` Claim B.1 / its `K_{3,3}` remark (`κ(M*(G)) ≤ 1 ⇔ M*(G)` simple), or (3) proving **every finite simple regular matroid has `κ(M) ≤ 1`** (Theorem 4 + Lemma 4.1 + Corollary 4.2, per `#115`).

## Sources & Exact Queries

1. **Local Watch Snapshots (`tools/novelty_grep.py`, 632 files):**
   - Terms: `"0809.2378"`, `"TR08-088"`, `"1008.4401"`, `"1010.5016"`, `"regular matroid"`, `"complexity 1"`, `"complexity one"`.
   - Result: 0 relevant hits (`2612.14866` is Fu–Ma–Wang, *Integral Rigidity of Tensor Products of Regular Matroids*, unrelated; Seymour-decomposition Lean repo unrelated; zonotope Fourier transform unrelated).
2. **`isitsolved.com` Live Query (`tools/isitsolved_watch.py query --no-fail`):**
   - Terms: `"0809.2378"`, `"TR08-088"`, `"1008.4401"`, `"1010.5016"`, `"complexity-1"`, `"regular matroid"`.
   - Result: 0 relevant hits (`IIS-C-2445`, `IIS-C-3069`, Rota's flat-count unimodality unrelated).
3. **arXiv (`tools/arxiv_fetch.py`):**
   - `all:"regular matroids" AND all:"complexity 1"` -> 0 results.
   - Metadata fetched for `1008.4401v2` (BGNS 2010, *Separations of Matroid Freeness Properties*) and `1010.5016v1` (BGS 2010, *A Unified Framework for Testing Linear-Invariant Properties*).
   - *(Note: `arxiv_fetch.py eprint` returned HTTP 403 for `1008.4401` and `1010.5016`, so targeted `site:arxiv.org/pdf/...` and title web searches were used instead.)*
4. **Citation Tracking:**
   - Gate 1 (`TARGET.md`) already screened all 38 Semantic Scholar citers of `ARXIV:0809.2378` (incl. Heo–Kim–Siggers 2023, BFHHL 2013, BFL 2012, BGS 2010/2015, `1008.4401`, `1911.06793`, Yoshida 2014, BIWX 2011, Bhattacharyya 2011 thesis).
   - Retried S2/Crossref for `DOI:10.4230/LIPIcs.STACS.2009.1844` -> Crossref returned `Resource not found` and S2 returned empty.
5. **Web Search (`google_search`, 11 queries across 3 batches):**
   - Covered `0809.2378` / `TR08-088`, `"simple regular matroid" "complexity 1"`, `"every simple regular matroid"`, `"Claim B.1"` / `K_{3,3}` + `Bhattacharyya`, `1008.4401` / `1010.5016` full-PDF indexed snippets (`site:arxiv.org/pdf/1008.4401`, `site:arxiv.org/pdf/1010.5016`), *Separations of Matroid Freeness Properties*, *A Unified Framework for Testing Linear-Invariant Properties* (and its *SICOMP* follow-up `10.1137/21M1397246`), *Higher cosystoles of matroids* (`2605.20409`), and Heo–Kim–Siggers (`eljc` 2023).

## Near Misses Reviewed

- **Bhattacharyya, Grigorescu & Shapira (`arXiv:1010.5016v1`, *RSA* 2015):** Proves every matrix of rank `≤ 2` has complexity `1`, and conjectures testability characterizations for linear-invariant properties. Does NOT characterize complexity-1 binary matroids, prove `NP`-completeness, refute Claim B.1, or prove every simple regular matroid has `κ(M) ≤ 1`.
- **Bhattacharyya, Grigorescu, Nordström & Xie (`arXiv:1008.4401v2`, 2010):** Studies matroid homomorphisms and separations among matroid freeness properties — orthogonal to complexity-1 characterization, Claim B.1, and regular matroids.
- **Heo, Kim & Siggers (*Electron. J. Combin.* 30(2) #P2.27, 2023):** Studies complexity of the matroid homomorphism problem `RetM(N)` — orthogonal to `κ(M) ≤ 1`.
- **Fu, Ma & Wang (`arXiv:2612.14866`, Dec 9, 2026) & `arXiv:2605.20409` (May 2026):** Tensor rigidity / higher cosystoles of regular matroids (using Seymour's decomposition, unrelated to `TR08-088` complexity `κ(M)`).
- **`Toolbloxindex/solved-problems`:** `research/` contains only `amarilli-paperman-constrained-shuffle-finite-star` and `vinzant-valuated-delta-matroids` (0 match).

## Uncovered Gaps

- `arxiv_fetch.py eprint` returned HTTP 403 on `1008.4401` and `1010.5016`, so full LaTeX bodies were NOT grepped directly (screened via `site:arxiv.org/pdf/...` and title web queries; `1010.5016` `bgs.pdf` and `21M1397246` snippets checked).
- `gh search code` was in shared HTTP 429 cooldown; Gate 1 ran GitHub code search with 0 hits, and `Toolbloxindex/solved-problems` was checked directly via `gh api`.
- OpenAlex free daily IP budget was exhausted earlier; relied on Gate 1's 38 S2 citers of `0809.2378`.
- X/Twitter not directly browsed.
