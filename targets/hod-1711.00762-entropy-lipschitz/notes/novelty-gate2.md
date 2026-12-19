# Gate 2 Novelty Receipt — `hod-1711.00762-entropy-lipschitz`

- **Checked UTC:** `2026-12-12T02:56:59Z–02:59:30Z`
- **Checker:** `gate2-1`
- **Verdict:** **`PASS`** — **0 published papers, preprints, or public repositories** found resolving Open Problem 3 of Rani Hod (`arXiv:1711.00762v1`, Nov 2, 2017, `FEI_lb.tex` L1421–1425), i.e., improving the spectral-entropy Lipschitz constant from `O(n/√N)` to `Θ(1/√N)` (or `≤ 16/(e ln 2 · √N) + 1/N < 9/√N`).

## Sources & Exact Queries

1. **Local Watch Snapshots (`tools/novelty_grep.py`, 632 files):**
   - Terms: `"1711.00762"`, `"entropy-distance"`, `"spectral entropy"`, `"Fourier entropy"`, `"Lipschitz"`, `"Rani Hod"`.
   - Result: 0 relevant hits (only unrelated Kovalev / TFNPlib / Lipschitz-free space / statistical Lipschitz repos).
2. **`isitsolved.com` Live Query (`tools/isitsolved_watch.py query --no-fail`):**
   - Terms: `"1711.00762"`, `"spectral entropy"`, `"Fourier entropy"`, `"Rani Hod"`.
   - Result: 0 relevant hits (only open FEI conjecture entries `IIS-O-1360`, `IIS-O-7261`, Shub entropy, 2D area law, Mrs. Gerber's lemma).
3. **arXiv (`tools/arxiv_fetch.py`):**
   - `all:"spectral entropy" AND all:"Lipschitz" AND all:"Boolean"` -> 1 result (`1711.00762v1` only).
   - `2611.06451`, `2212.07713`, `1809.09819` metadata fetched.
   - **`2611.06451` eprint extracted and grepped:** full `.tex` + `.bib` grep for `lipschitz|hod|1711\.00762|niho|single entry|hamming` -> cites `hod:constantfei` only for the FEIC lower-bound constant (`C > 6.454784`); 0 mentions of Lipschitz / `lem:entropy-distance` / Niho.
4. **Citation Tracking (`DOI:10.48550/arXiv.1711.00762`):**
   - **Semantic Scholar: ALL 10/10 citing works fetched and screened:**
     - `2026 | Fourier Entropy Bounds via Approximations` (`2611.06451`, Paraashar–Saurabh) — checked full eprint source above; unrelated.
     - `2022 | A Lower Bound on the Constant in the Fourier Min-Entropy/Influence Conjecture` (`2212.07713`, Biswas–Sarkar) — 30-variable min-entropy/influence ratio `128/45`; unrelated.
     - `2018 | Improved Bounds on Fourier Entropy and Min-entropy` (`1809.09819`, ACKSdW / *ToCT* 2021) — FMEI & `aUC^⊕` bounds; unrelated.
     - Remaining 7/10 entries are UvA-DARE repository duplicates of `1809.09819` (Ronald de Wolf's repo).
5. **Web Search (`google_search`, 4 queries):**
   - Covered `"1711.00762" "Lipschitz" OR "entropy-distance" OR "Niho"`, `"spectral entropy" "Lipschitz" "Boolean"`, `"Fourier entropy" "Lipschitz" OR "Hamming distance 1"`, and `"Rani Hod" "entropy" "Lipschitz" OR "FEI"`.

## Near Misses Reviewed

- **Paraashar & Saurabh (`arXiv:2611.06451v1`, Nov 4, 2026):** Bounds `H(f̂²)` by `O(log(1 + ‖f̂‖_{1,1/3}))` and conical junta degree — unrelated to single-bit-flip Lipschitz continuity of `H[f]`.
- **Biswas & Sarkar (`arXiv:2212.07713v2`, Jan 2024):** Improves the FMEI lower-bound constant to `128/45` — unrelated.
- **Arunachalam, Chakraborty, Koucký, Saurabh & de Wolf (`arXiv:1809.09819v2`, *ToCT* 2021):** Bounds Fourier entropy / min-entropy via parity certificates and approximate spectral norm — unrelated.

## Uncovered Gaps

- `gh search code` was in shared HTTP 429 cooldown during this window; local `watch/snapshots/` (632 files) and live `isitsolved.com` were queried.
- OpenAlex free daily IP budget was exhausted earlier; relied on S2 (10/10 citers, all distinct papers inspected).
- Full text of `1809.09819` and `2212.07713` not downloaded (abstracts/snippets screened).
