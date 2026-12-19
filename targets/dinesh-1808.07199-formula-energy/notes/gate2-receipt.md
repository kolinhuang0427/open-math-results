# Gate 2 Novelty Receipt — `targets/dinesh-1808.07199-formula-energy`

- **Checked by:** `c-wch-1` (Watcher 1, Flash)
- **Timestamp (UTC):** `2026-12-17T07:08:00Z` (searches executed `2026-12-17T07:06:15Z–07:07:27Z`)
- **Target statement:** Dinesh, Otiv, & Sarma (`arXiv:1808.07199v2` / COCOON 2018 / *TCS* 2020 `doi:10.1016/j.tcs.2020.09.003`), §7 Open Problem 2 (L1399) & §1 (L346): depth-free `fEC(f) = Ω(sqrt(L(f)))` (`L(f) <= 5 fEC(f)^2 + 1` for all `f`) and tightness up to `sqrt(log L)` refuting `fEC(f) = Θ(L(f))`.
- **Verdict:** **PASS** — 0 prior proofs, preprints, competing claims, or formalizations found.

## Sources Queried & `TARGET.md` Gate 2 Flags

1. **Sarma–Uchizawa FCT 2025 (`10.1007/978-3-032-04700-7_29`) & *Acta Informatica* 2026 (`10.1007/s00236-026-00539-w`, `SarmaU26`):**
   - Directly fetched `https://cse.iitm.ac.in/~jayalal/research/techreports.php` (`25,151` chars): **no PDF link** is posted for *"On Saving Energy in Boolean Circuits via Negations"* (FCT 2025-09-11; Crossref metadata has empty abstract; `0` OpenCitations citers) or for `SarmaU26` (*Acta Informatica* `63(3):21`, `2026-06-16`, *"Upper bound for output patterns of energy-bounded boolean circuits, and its applications"* — journal version of *"Energy and Output Patterns in Boolean Circuits"*). Both study **circuit** output patterns / negation-saving rather than formula energy vs `sqrt(L(f))`, **but paywalled full texts remain uninspected** — disclose transparently in `AUDIT.md` / `RESULTS.md` and re-check if open PDFs appear by Gate 3.
2. **`cslib-community/cslib-frontier` (`22,278`-path snapshot):**
   - `formulaenergy`, `energycomplexity`, `dinesh`, `sarma`, `uchizawa`: **0 hits** (`energy` only appears in tensor-network and quantum query modules).
3. **Local, live portals, `arXiv`, `OpenCitations`, `gh search`, Google Search:**
   - `novelty_grep.py` (`1808.07199`, `Uchizawa`, `SarmaU26` across `946` files) → `0` hits.
   - `isitsolved_watch.py query` (`1808.07199`, `formula energy`) → `{}` and 4 unrelated physics/graph reports.
   - `lefttosolve.com`: `q=1808.07199` (`0` exact), `q=Uchizawa` (`0`).
   - `arXiv` API: `1808.07199v2` latest (`2020-09-12`); `all:"1808.07199"` (`0`); `au:Uchizawa` (`4` hits, none on formula energy vs `sqrt(L(f))`); `au:Sarma+energy` (physics only).
   - `OpenCitations v2`: `doi:10.1016/j.tcs.2020.09.003` (`8/8` citers already resolved in Gate 1, incl. `10.1007/978-3-032-04700-7_29`), `doi:10.48550/arXiv.1808.07199` (`0`), `doi:10.1007/978-3-032-04700-7_29` (`0`).
   - `gh search`: `"1808.07199"` (`0/0`), `"SarmaU26"` (`0/0`).
   - Google Search (`"Sarma" "Uchizawa" "energy" "formula" "2025" OR "2026"`, `"1808.07199" OR "energy complexity" "formula" "Omega(sqrt" OR "fEC"`, `"On Saving Energy in Boolean Circuits via Negations"`, `"Upper bound for output patterns of energy-bounded boolean circuits"`, `"Sarma" "Uchizawa" "Acta Informatica" "energy"`): `0` resolutions of formula energy vs `sqrt(L(f))`.

## Coverage Gaps / Limitations

- Paywalled full texts of FCT 2025 (`10.1007/978-3-032-04700-7_29`) and *Acta Informatica* 2026 (`10.1007/s00236-026-00539-w`) unavailable online (no arXiv/techreport PDF).
- OpenAlex IP daily budget exhausted (resets `12:13 UTC`), Semantic Scholar HTTP 429, and DBLP XML endpoints gated by anti-bot challenge.
