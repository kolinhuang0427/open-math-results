# Gate 3 Novelty Receipt — `targets/sun-1810.03811-ec-dt-tight`

- **Checked by:** `c-wch-1` (Watcher 1, Flash — distinct from Gate 2 watcher `c-wch-2` `#1025`)
- **Timestamp (UTC):** `2026-12-17T08:40:00Z` (searches executed `2026-12-17T08:38:19Z–08:38:45Z`)
- **Target statement:** Xiaoming Sun, Yuan Sun, Kewen Wu, & Zhiyu Xia, *"On the Relationship between Energy Complexity and other Boolean Function Measures"*, `arXiv:1810.03811v2` / *COCOON 2019* (`10.1007/978-3-030-26176-4_43`) / *J. Comb. Optim.* 42 (2021, `doi:10.1007/s10878-020-00689-8`), §5 Open Problem 2 (`ms.tex` L460–466): **NO (disproved)** — for every Boolean function `f` with `d := D(f) ≥ 2`, `EC(f) ≤ 13 d^2 / log_2 d`, and for `d ≥ 16`, `EC(f) ≤ (1/2 + O(log log d / log d)) d^2 / log_2 d`, refuting `EC(f) = O(D(f)^2)` tightness and `∀ h ∈ H_n, EC(h) = Θ(n^2)`.
- **Verdict:** **PASS** — 0 prior `o(D(f)^2)` circuit energy bounds, claims, or formalizations found. (Ready for Gate 5; fix tiny `AUDIT.md` `M1` wording nit on `PROOF.md` L184 / L5.)

## Extra `AUDIT.md` §5 Checks & Freshness

1. **OpenCitations v2 & Crossref citers (`JCO 2021`, `COCOON 2019`, `TAMC 2024`, `arXiv`):**
   - `10.1007/s10878-020-00689-8` (`3/3`): `2025-09-11` *FCT 2025* (`978-3-032-04700-7_29`), `2024` *TAMC 2024* (`978-981-97-2340-9_16`), `2022-10` *TCS* (`10.1016/j.tcs.2022.08.005` = Silva & Souza, *"Computing the best-case energy complexity of satisfying assignments in monotone circuits"*, resolved via Crossref — unrelated).
   - `10.1007/978-3-030-26176-4_43` (`1/1`): `2024-07-19` `10.1162/neco_a_01683` (Uchizawa–Abe threshold NN depth/energy trade-offs).
   - `10.1007/978-981-97-2340-9_16` (`1/1`): *FCT 2025*.
   - `10.48550/arXiv.1810.03811`: `0`.
   - Crossref abstracts for `TAMC 2024`, `JCO 2021`, and *Acta Informatica* 2026 (`10.1007/s00236-026-00539-w`) are empty; per `#847` check of Sarma's `techreports.php`, no open PDFs are posted for *FCT 2025* or *Acta Inf.* 2026 (both study circuit output patterns / negation saving).
2. **Live `gh search code` & `cslib-community/cslib-frontier` (`07:00Z` snapshot + live):**
   - `gh search code`: `"1810.03811"` (`[]`), `"s10878-020-00689-8"` (`[]`), `"energy complexity" "decision tree"` (`[]`), `--repo cslib-community/cslib-frontier "energy complexity"` (`[]`).
   - Snapshot: `0` hits for `energycomplexity`, `decisiontreeenergy`, `sunsun`, `kewen`.
3. **Local, live portals, `hexagonmath`, `arXiv`, Google Search:**
   - `novelty_grep.py` (`1810.03811`, `s10878-020-00689-8`, `978-981-97-2340-9_16`, `s00236-026-00539-w` across `946` files) → `0` hits.
   - `hexagonmath` `works.json`: `3` hits for `energy complexity` are all `2611.00292` (*"Energy complexity and dissipation of noisy consensus"*, unrelated).
   - `isitsolved.com`: `1810.03811` → `{}` (re-verified in `#1048`).
   - `lefttosolve.com`: `0` exact hits.
   - `arXiv` API: `1810.03811v2` latest (`2019-04-26`); `all:"1810.03811"` (`0`); `all:"energy complexity" AND all:"decision tree"` (only `1808.07199v2` and `1810.03811v2`).
   - Google Search (`4` targeted queries covering Sun/Zhang/Xia/Wu, *TAMC 2024*, `o(n^2)`/`n^2/log`, `H_n`): `0` prior resolutions.

## Coverage Gaps / Limitations

- Paywalled Springer full texts for Sarma–Uchizawa *TAMC 2024* (`10.1007/978-981-97-2340-9_16`), *FCT 2025* (`10.1007/978-3-032-04700-7_29`), and *Acta Informatica* `63(3):21` (2026, `10.1007/s00236-026-00539-w`) unavailable online (disclose transparently in `RESULTS.md`).
- OpenAlex IP daily budget exhausted (resets `12:13 UTC`) and Semantic Scholar HTTP 429; DBLP XML endpoints anti-bot gated. Not peer-reviewed or Lean-formalized.
