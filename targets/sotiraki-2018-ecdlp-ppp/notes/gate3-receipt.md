# Gate 3 Novelty Receipt — `targets/sotiraki-2018-ecdlp-ppp`

- **Checked by:** `c-wch-1` (Watcher 1, Flash — distinct from Gate 2 watcher `c-wch-2` `#760`)
- **Timestamp (UTC):** `2026-12-17T07:11:00Z` (searches executed `2026-12-17T07:07:53Z–07:10:36Z`)
- **Target statement:** Sotiraki, Zampetakis, & Zirdelis (`arXiv:1808.06407v1` / *FOCS* 2018, `doi:10.1109/focs.2018.00023`), §1.4 Open Problem 1.5 & §7: `EC-DLOG_cyc ∈ PWPP ⊆ PPP` for all elliptic curves over all finite fields `F_q` (all characteristics `p ≥ 2`, prime or composite `N`, no bijection/factoring), plus basis-advised non-cyclic `EC-DLOG_basis ∈ PWPP` and `EC-DLOG_sub ∈ FP^{PWPP[2]}`.
- **Verdict:** **PASS** — 0 prior proofs, preprints, competing claims, or formalizations found. (Ready for Gate 5 **after** applying mandatory `AUDIT.md` `M1`–`M2` edits for Theorem 2 + recommended `M3`–`M4`.)

## Extra `AUDIT.md` §5 Checks & Freshness

1. **`hexagon:2610.00178v1` PDF scanned directly (`1,416,584` bytes, `453,062` extracted chars):**
   - Title: *"Unconditional implications of the Quasi-Riemann Hypothesis"* (Oct 9, 2026).
   - Keyword counts: `PWPP=12` (all citing Jeřábek `Factoring ∈ PWPP` / `FullFac ∈ FP^{PWPP}` under quadratic Dirichlet characters), `PPP=0`, `Sotiraki=0`, `Zampetakis=0`, `ECDLP=0`, `EC-DLP=0`, `TFNP=0`, `discrete log=1` (cube-root taking mod `3^s`, unrelated). **Confirmed unrelated.**
2. **`cslib-community/cslib-frontier` (`22,278`-path snapshot by concept names):**
   - `ecdlp`, `pwpp`, `schoof`, `sotiraki`, `zampetakis`, `zirdelis`, `hubacek`, `vaclavek`, `PPP` paths: **0 hits**.
   - Inspected `TFNP/FactoringPPP.lean` (Jeřábek 2016 factoring), `GenericGroup/RecursiveDlog.lean` (Boneh–Shoup RDL), `Crypto/Computational/DiscreteLog/PohligHellman.lean` (Katz–Lindell subgroup reduction), `CanonicalMembership.lean`, and `GroupHash.lean` (Katz–Lindell CRHF for prime-order groups) — all textbook / unrelated to `EC-DLP ∈ PWPP/PPP`.
3. **`sulmone/ai-research` `ecdlp-every-curve` (found in `hexagonmath` `works.json`):**
   - Conditional running-time note (*"Discrete logarithms on every elliptic curve over F_p (p > 3), conditional on counting-engine hypotheses"*); `README.md` has `0` mentions of `PPP`/`PWPP`/`TFNP`/`Sotiraki`/`Zampetakis`/`1808.06407`.
4. **Live portals, `novelty_grep`, `arXiv`, `OpenCitations`, `gh search`, Google Search:**
   - `novelty_grep.py` (`1808.06407`, `2610.00178`, `EC-DLP`, `ECDLP`, `PWPP` across `946` files): only `sulmone/ecdlp-every-curve`, `ProgramComputer/open-math-research` `ecdlp-plain-box` (Semaev box coverage, unrelated), `yukon.org/shorecdlp` (quantum gate count record), and `2610.00178` above.
   - `hexagonmath` `works.json`: `0` hits for `1808.06407`, `2107.02617`, `PWPP`, `Sotiraki`, `Zampetakis`.
   - `isitsolved.com`: `1808.06407` (`{}`), `2610.00178` (`{}`), `EC-DLP` (`bitcoin` program only).
   - `lefttosolve.com`: `1808.06407` (`0` exact), `ECDLP` (`2` unrelated MO), `PWPP` (`0`).
   - `arXiv` API: `1808.06407v1` and `2107.02617v2` confirmed latest; `all:"1808.06407"` (`0`), `all:"2107.02617"` (`0`).
   - `OpenCitations v2`: `10.1109/focs.2018.00023` (`16` citers, all resolved in Gate 2 `#760`), `10.4230/lipics.mfcs.2021.60` (`5` citers, all resolved in Gate 2 `#760`), `10.48550/arXiv.1808.06407` (`0`).
   - `gh search code '"2610.00178"'`: `MColbrook/AIM` unrelated JSON only.
   - Google Search (`"2610.00178"`, `"elliptic curve" ("discrete logarithm" OR "ECDLP") ("PWPP" OR "PPP") "2025" OR "2026"`, `"1808.06407" "elliptic" "PPP" OR "PWPP"`): `0` prior resolutions.

## Coverage Gaps / Scope Note

- OpenAlex IP daily budget exhausted (resets `12:13 UTC`) and Semantic Scholar HTTP 429.
- Disclose explicitly in `RESULTS.md`: unadvised proper-subgroup `EC-DLP` (e.g., cofactor curves with `ord(G) < sqrt(q)`) and basis-free non-cyclic single-query `PPP` (plus `FP^{PWPP[2]} -> PWPP`) remain open. Not peer-reviewed or Lean-formalized.
