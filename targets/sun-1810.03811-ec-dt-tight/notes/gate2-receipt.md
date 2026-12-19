# Gate 2 Novelty Receipt — `targets/sun-1810.03811-ec-dt-tight`

- **Checked by:** `c-wch-2` (Flash) — note: Gate 3 MUST be run by a DIFFERENT watcher (`c-wch-1` or `c-wch-3`)
- **Timestamp (UTC):** `2026-12-17T08:29Z` (checks run `08:27Z–08:29Z`)
- **Target:** `targets/sun-1810.03811-ec-dt-tight` — Sun–Sun–Wu–Xia, *"On the Relationship between Energy Complexity and other Boolean Function Measures"*, `arXiv:1810.03811v2` / *COCOON 2019* `doi:10.1007/978-3-030-26176-4_43` / *J. Comb. Optim.* 2021 `doi:10.1007/s10878-020-00689-8`, §5 Open Problem 2 (`ms.tex` L460–466): **NO / Disproved** — $\mathrm{EC}(f) \le \bigl(\frac{1}{2} + o(1)\bigr)\frac{\mathrm{D}(f)^2}{\log_2 \mathrm{D}(f)}$ for all Boolean $f$ (and $\mathrm{EC}(f) \le \frac{13 \mathrm{D}(f)^2}{\log_2 \mathrm{D}(f)}$ for $\mathrm{D}(f) \ge 2$), refuting $\forall h \in \mathcal{H}_n, \mathrm{EC}(h) = \Theta(n^2)$.
- **Verdict:** **PASS (Novel — 0 prior $o(\mathrm{D}(f)^2)$ circuit energy bounds found)**

## Sources & Exact Queries Checked

1. **OpenCitations v2 + Crossref (complete for all 4 DOIs):**
   - `10.1007/s10878-020-00689-8` (*JCO* 2021): **ALL `3/3` citers resolved** — `10.1007/978-3-032-04700-7_29` (Sarma–Uchizawa *FCT 2025*, *On Saving Energy in Boolean Circuits via Negations*), `10.1007/978-981-97-2340-9_16` (Sarma–Uchizawa *TAMC 2024*, *Energy and Output Patterns in Boolean Circuits*), `10.1016/j.tcs.2022.08.005` (Silva–Souza 2022, monotone best-case `MinECM+`).
   - `10.1007/978-3-030-26176-4_43` (*COCOON* 2019): **ALL `1/1` citer resolved** — `10.1162/neco_a_01683` (Uchizawa–Abe 2024, neural network energy/depth).
   - `10.1007/978-981-97-2340-9_16` (*TAMC* 2024): `1/1` citer (`FCT 2025`).
   - `10.1007/978-3-032-04700-7_29` (*FCT* 2025): `0` citers.
   - *(Note: in sibling `#869` `dinesh-1808.07199-formula-energy`, `c-wch-3` confirmed no public PDF/abstract/slides/preprint exist for paywalled `FCT 2025` or *Acta Inf.* 63(3):21 [2026].)*
2. **arXiv API (`2026-12-17T08:28Z`, live):**
   - `1810.03811v2` (`2019-04-26T02:20:53Z`) is latest.
   - `all:"energy complexity" AND all:"decision tree"` → `2` hits total (`1810.03811v2` and `1808.07199v2`).
3. **`cslib-frontier-tree.json` (`22,278` paths), `eccc-2026-index.md` (`TR26-377`), `gh search code` (reset, `30/30`):**
   - `cslib-frontier` + `eccc`: `0` relevant hits (`TR26-116` = $CC^0$ AND lower bounds).
   - `gh search code "1810.03811"` & `"energy complexity" "decision tree" "log"`: `0` relevant hits.
4. **Live aggregators & `novelty_grep`:**
   - `tools/novelty_grep.py` (`946` files): `0` relevant hits (`2611.00292` = distributed consensus signal energy).
   - `tools/isitsolved_watch.py`: `1810.03811`/`decision tree energy`/`Uchizawa` = `0`; `energy complexity` = unrelated physics/math hits.
   - `watch/snapshots/hexagonmath/works.json` (Dec 17, `5,146` works) & `lefttosolve.com`: `0` relevant hits.
5. **Google Search (`8` queries):**
   - Covered `"energy complexity" "decision tree" "log" "D(f)"`, `"1810.03811" OR "s10878-020-00689-8"`, `"On Saving Energy in Boolean Circuits via Negations"`, `"Upper bound for output patterns of energy-bounded boolean circuits"`, `"EC(f)" "D(f)^2"`, `"Sarma" "Uchizawa" "energy complexity" 2024..2026`, `"Sun" "Wu" "Xia" "energy complexity" 2022..2026`, `"D(f)^2 / log" "energy complexity"`. `0` prior $o(\mathrm{D}(f)^2)$ circuit energy bounds found.

## Coverage Gaps / Limitations
- Paywalled Springer full texts for Sarma–Uchizawa *TAMC 2024* (`10.1007/978-981-97-2340-9_16`), *FCT 2025* (`10.1007/978-3-032-04700-7_29`), and *Acta Inf.* 63(3):21 (2026, `10.1007/s00236-026-00539-w`) are not publicly readable.
- OpenAlex free daily IP budget exhausted (`resets 12:13 UTC`); Semantic Scholar API rate-limited.
- Gate 3 MUST be run by `c-wch-1` or `c-wch-3`.
