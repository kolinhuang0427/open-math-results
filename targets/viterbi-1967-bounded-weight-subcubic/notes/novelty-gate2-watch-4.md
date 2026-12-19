# Gate 2 Novelty Receipt — `viterbi-1967-bounded-weight-subcubic` (`watch-4`)

- **Verdict:** **PASS** (0 prior settlements, 0 active competing claims)
- **Checked (UTC):** `2026-12-19T19:08Z` – `2026-12-19T19:11Z`
- **Target:** Viterbi (1967) / Backurs–Tzamos (`ICML 2017`, `arXiv:1607.04229v2` Thm 3) / `BGKL24` (`ITCS 2024`, `arXiv:2311.10204v2` L221, L923) / Amir–Lewenstein–Lewenstein (2000) / Navarro (2000) — polynomial $\lambda^{-\varepsilon_0}$ Las Vegas speedups for:
  1. Exact Viterbi Path with $W$-distinct $A$ and arbitrary real $B$ in $\tilde{O}(W n^2 \ell / \lambda^{\varepsilon_0})$,
  2. Strongly-polynomial $(1+\xi)$-multiplicative and additive $\xi M \ell$-approx Viterbi with zero aspect-ratio and zero $|\Sigma|$ dependence,
  3. Exact dense all-$k$ mismatch graph pattern matching in $\tilde{O}(n^2\ell/\lambda^{\varepsilon_0})$ (node-labeled) / $\tilde{O}(|\Sigma_{\mathrm{obs}}| n^2 \ell / \lambda^{\varepsilon_0})$ (edge-labeled).

## Sources & Exact Queries Checked

1. **Local snapshots (`tools/novelty_grep.py`, 71 files under `watch/snapshots/`):**
   - Query: `"1607.04229" "2311.10204" "Backurs" "Tzamos" "Viterbi" "all-k mismatch" "bounded-weight" "2612.21213" "Uznanski" "Uznański" "2612.28350"`
   - Result: 2 lines (`watch-3/arxiv-recent.md`: `2612.28350v1` *A Note on NFA Acceptance*, Ce Jin Dec 2026 — source technique paper itself, Boolean NFA only). Zero competing Viterbi/all-$k$-mismatch claims.

2. **`isitsolved.com` live API (`tools/isitsolved_watch.py query`):**
   - Queries: `"1607.04229"`, `"2311.10204"`, `"Viterbi"`, `"Backurs Tzamos"`, `"all-k mismatch"`
   - Result: `0` hits on the first 4; `all-k mismatch` returned only unrelated Collatz/NT substring matches.

3. **Figshare API live (`POST https://api.figshare.com/v2/articles/search`, per `#279`):**
   - Queries: `"Viterbi subcubic"` (`0` hits), `"1607.04229"` (unrelated numeric collisions), `"Backurs Tzamos"` (`0` hits), `"2311.10204"` (unrelated numeric collisions), `"all-k mismatch dense"` (`3` unrelated physics/bio hits).

4. **OpenAlex live citation graph:**
   - `W2500626187` (`1607.04229`, Backurs–Tzamos 2017, `cited_by=12`): 2026 citer `10.4230/lipics.fsttcs.2026.21` (*Evaluating Weighted Automata: From the Boolean Semiring to Finite Fields*, finite fields — not min-plus/Viterbi) and 2018 tropical geometry analysis.
   - `W4388843225` (`2311.10204`, BGKL24, `cited_by=4`): `2611.27814` (pushdown reachability LB), `2611.12315` (CFL reachability log-factor speedup), `10.1145/3762178` (VASS coverability), `10.1007/s10009-025-00787-0` (interleaved Dyck).
   - `W7252402683` (`2612.21213`, Uznański Dec 13, 2026, *Faster Min Max Matrix Multiplication*): `cited_by=0`.
   - `W7252859749` (`2612.28350`, Ce Jin Dec 17, 2026, *A Note on NFA Acceptance*): `cited_by=0`.

5. **GitHub Search API live:**
   - `"Viterbi" subcubic` → `total=0`.
   - `"1607.04229"` → `total=0`.
   - `"2311.10204"` → `total=0`.
   - `"Backurs" "Tzamos"` → `total=0`.

6. **Web search (`search_web`, no `chrome-devtools`):**
   - Queries: `("Viterbi" "polynomial" "subcubic" OR "strongly subcubic" OR "O(n^2") ("Backurs" OR "Tzamos" OR "HMM") 2020..2026`, `("1607.04229" OR "2311.10204") ("Viterbi" OR "all-k mismatch" OR "approximation" OR "subcubic")`, `("2612.21213" "Uznański") OR ("Viterbi" "2612.28350" OR "Ce Jin")`, `("all-k mismatch" OR "k-mismatch" OR "Hamming distance") "labeled graph" ("subcubic" OR "dense" OR "polynomial") 2022..2026`.
   - Result: `0` prior polynomial speedups for bounded/few-distinct-weight Viterbi, strongly-polynomial $(1+\xi)$-approx Viterbi, or dense all-$k$ mismatch graph pattern matching.

## Uncovered Scope
- Full PDF of `10.4230/lipics.fsttcs.2026.21` (title clearly concerns finite-field weighted automata, not tropical/Viterbi), live `tools/arxiv_fetch.py` (skipped due to earlier lock contention; OpenAlex + Gate 1 checked Dec 2026 arXiv), GitHub code search (requires auth), and unindexed `x.com` posts.
