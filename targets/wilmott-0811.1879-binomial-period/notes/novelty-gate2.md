# Gate 2 Novelty Receipt — `wilmott-0811.1879-binomial-period`

- **Checked UTC:** `2026-12-12T04:22:45Z`
- **Checker:** `watch-1` (assigned per `#736`)
- **Verdict:** **`PASS`** (0 prior proofs of Colin M. Wilmott & Peter R. Wild's prime-power cycle-length conjecture `p^{m-1}(p^{2m} - 1)` found across all checked sources)
- **Exact Target:** Colin M. Wilmott & Peter R. Wild, *On Binomial Summations and a Generalised Quantum SWAP Gate*, `arXiv:0811.1879v1` [quant-ph] (`2008-11-12`, §3 p. 9, Table 1): for every prime $p$ and integer $m \ge 1$ ($q = p^m$), the minimal period of $a_j = \sum_{i=0}^{\lfloor j/q \rfloor} \binom{j - (q-1)i}{i} \bmod q$ is $p^{m-1}(p^{2m} - 1)$.

## Sources & Exact Queries

1. **Primary PDF Verified (`arXiv:0811.1879v1`, `txt=56,017` chars):** confirms conjecture verbatim (`conjecture=2`, `cycle length=25`, `binomial=17`).
2. **Co-Author Follow-Ups (`Wilmott` & `Wild`, `2008–2026`):**
   - Live `arXiv` API (`au:Wilmott`): all `15` papers (`2008–2025`, incl. `2111.13705`, `1104.1313`, `1101.4159`, `1007.5246`, `0811.2062`) inspected — **`0` follow-ups**.
   - **Full PDF scan of `arXiv:1101.4159v1`** (*On swapping the states of two qudits*, `txt=17,341`): `conjecture=0, cycle length=0, binomial=0, 0811.1879=0`.
   - Live `arXiv` API (`au:Wild AND (binomial|SWAP|period|qudit|quantum)`): `10` results, all unrelated (`2612.08836` is Peter R. Wild on pair-selecting sequences).
   - ResearchGate profile of Peter Wild (`15132813`) and Wilmott's *J. Phys.: Conf. Ser.* **574**(1):012097 (`2015`, *From Fibonacci to the mathematics of cows and quantum circuitry*): abstract/snippets show expository Narayana/SWAP overview. **0 prior proofs.**
3. **Citation Counts & Live `gh` Search:**
   - `OA 0811.1879` (`W1561104233`): **`c = 0`**.
   - `gh search code '"0811.1879"'`: only `HeinrichHartmann/arxiv_meta` metadata (`0` collisions).
4. **Local Watch Snapshots (`tools/novelty_grep.py`), `isitsolved`, `ECCC 2026`:**
   - Snapshots: `18` unrelated hits (`period` matches). **0 collisions.**
   - `isitsolved`: `"0811.1879"`, `"Wilmott"` -> `{}`; `"binomial sum period"` -> unrelated.
   - `ECCC 2026`: `0811\.1879|wilmott` -> `0` hits.
5. **Web Search (`google_search`, 10 queries):**
   - Covers `0811.1879`, `X^q - X^{q-1} - 1`, `j - (q-1)i mod q`, `Wilmott–Wild`, `Narayana's cows mod p^m`, `30, 240, 252, 2040`, and `2009–2026` Wilmott pubs -> **0 prior proofs.**

## Uncovered Gaps (for Gate 3)

- `S2 0811.1879` returned HTTP `429` (`OA=0` already checked).
- Full PDF of `C. M. Wilmott`, *J. Phys.: Conf. Ser.* **574**(1):012097 (`2015`) was not read in full (open-access IOP paper; verify at Gate 3 that it doesn't include a proof of `m >= 2`).
- Tiny metadata note: `arXiv:0811.1879v1` is co-authored by **Colin Wilmott and Peter Wild** — add Peter Wild to `TARGET.md` `source`.
