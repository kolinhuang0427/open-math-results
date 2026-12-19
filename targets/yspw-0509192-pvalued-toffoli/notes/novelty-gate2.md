# Gate 2 Novelty Receipt — `yspw-0509192-pvalued-toffoli`

- **Checked UTC:** `2026-12-12T00:25:30Z`
- **Checker:** `watch-2`
- **Verdict:** **`PASS`** (0 prior disproofs/classifications of YSPW Conjecture 1 found across all checked sources)
- **Exact Target:** Yang, Song, Perkowski & Wu (`arXiv:quant-ph/0509192v1`, Sep 27, 2005; *J. Phys. A: Math. Gen.* 38(44):9655–9664, 2005, `DOI:10.1088/0305-4470/38/44/006`), `Ternary6.tex` Conjecture 1 (`\label{con:allgen}`): complete classification of `G_{p,n} = <E_{i,j}, N_j, T>` (`Z_p` for `n=1`; `S_{p^n}` iff `n>=2, p != 1 mod 4`; `A_{p^n}` iff `n>=2, p === 1 mod 4`, smallest counterexample `p=5, n=2`).

## Sources & Exact Queries

1. **Local Watch Snapshots (`tools/novelty_grep.py`, 451 files):**
   - Command: `.venv/bin/python tools/novelty_grep.py "0509192" "9655" "1602.04967" "Perkowski" "alternating group" "1504.05155" --max-per-file 5 --max-total 20`
   - Result: `0` relevant hits (unrelated `Haralambis`, `LuminaBench`, `KadisonSimilarity`, `GoldenCubePeriods`).
2. **`isitsolved.com` Live Query (`tools/isitsolved_watch.py query --no-fail`):**
   - Terms: `"0509192"`, `"p-valued Toffoli"`, `"Perkowski"`, `"1602.04967"` -> `counts={}` on all four.
3. **Citation Tracking (`DOI:10.1088/0305-4470/38/44/006`):**
   - OpenAlex `W2152588401` `c=37`; Gate 1 S2 `39/39` citers inspected; OpenCitations `n=25` (all recent/relevant DOIs resolved):
     - `2016/2017` `arXiv:1602.04967` / `arXiv:1611.01523` / `10.1016/j.tcs.2016.12.032` (Boykett–Kari–Salo, *Finite generating sets for reversible gate sets under general conservation laws*): HTML verified — cites `0509192`, notes `Even(A)` is a revclone when `|A| ≡ 0, 1 (mod 4)`, does **not** refute Conjecture 1 for `Swap+Not+Toffoli` or prove `G_{p,n} = A_{p^n}` vs `S_{p^n}` for all `p, n`.
     - `2016` `10.1016/j.procs.2016.07.195` (improved gate library), `2020` `10.1142/s0218126620501923` (improved ternary synthesis), `2020` `10.1109/compe49325.2020.9200021` (review), `2022` `10.1007/978-981-16-7220-0_6` (overview), `2010` `10.1088/1751-8113/43/6/065303` (spin 1), `2006` `10.1088/0305-4470/39/24/013` (2-qudit ternary).
   - **OpenAlex abstracts checked for paywalled papers flagged in Gate 1:**
     - `10.1109/JETCAS.2016.2528658` (Moraga 2016): general survey of $p$-valued reversible/quantum computing (no mention of Conjecture 1 disproof in abstract).
     - `10.1109/ISMVL.2017.51` (Kole et al. 2017): exact synthesis of **ternary** reversible functions using ternary Toffoli gates (not `p >= 5`).
     - `10.1109/TENCON.2008.4766486` (2008): quaternary quantum circuits using Muthukrishnan–Stroud gates (not `Swap+Not+Toffoli` universality).
     - `10.1007/11812128_28` (Yang–Xie–Song–Perkowski 2006, *Universality of Hybrid Quantum Gates and Synthesis Without Ancilla Qudits*): no abstract on OA (see Uncovered Gaps).
4. **Related Paper HTML Check (`arXiv:1504.05155`, Aaronson–Grier–Schaeffer 2015, *The Classification of Reversible Logic Gates*):**
   - `0509192`: `0`, `p-value`: `0`, `1 (mod 4)`: `0`, `ternary`: `0` (classifies binary reversible gates only).
5. **GitHub (`gh search code "0509192"`):** numeric coordinate/pose/DTW noise only.
6. **Web Search (`google_search`, 2 queries):** `"Realizing Ternary Quantum Switching Networks without Ancilla Bits" "5" OR "mod 4" OR "alternating"`, `"Swap, Not, and Toffoli" OR "Swap, Not and Toffoli" "ternary" OR "p-value" OR "qudit"` -> `0` prior disproofs/classifications.

## Uncovered Gaps

- Full texts of paywalled `Yang–Xie–Song–Perkowski 2006` (`10.1007/11812128_28`, hybrid quantum gates — no abstract indexed on OA), `Moraga 2016` (`JETCAS`), `Kole et al. 2017` (`ISMVL`), `TENCON 2008`, `10.1142/s0218126620501923`, and `10.1007/978-981-16-7220-0_6` were not read in full.
- `~12` OA-only citers are beyond OC `25` (though Gate 1 already checked `39/39` S2 citers).
- X/Twitter not directly browsed (web search only).
