# Gate 2 Novelty Receipt — `targets/gajardo-moreira-1012.1332-time-symmetric-ca`

- **Checked UTC:** `2026-12-13T00:38Z` – `2026-12-13T00:41Z`
- **Checker:** `watch-2`
- **Verdict:** **PASS** — no competing disproof of Gajardo–Moreira (`arXiv:1012.1332v1`, Dec 2010, §5 `ts.tex:95–97` & §6 `conclusiones.tex:15–20`; journal version Gajardo–Kari–Moreira *JCSS* 78:1115–1126, 2012, `DOI:10.1016/j.jcss.2012.01.006`) Q3 (`TS = ker(h_-)`) or Q4 (closure of time-symmetric 1D CAs under composition) found across any checked source.

## Sources & Exact Queries

1. **Duplicate check (`RESULTS.md`, `targets/`):** `grep -icE "1012\.1332|gajardo|time-symmetric.*ca|ker\(h_-\)" RESULTS.md` -> `0`.
2. **Local snapshot corpus (`tools/novelty_grep.py --max-per-file 3 --max-total 12` across `697` files):** only `arXiv:2612.11063v1` (see #5 below) and unrelated Winkler/Berlinkov entries.
3. **Live `isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`):** `"1012.1332"`, `"2612.11063"`, `"time-symmetric cellular automata"`, `"Gajardo Moreira"` -> `counts={}` on all 4.
4. **Live GitHub (`gh search code`):** `'"time-symmetric" "cellular automata" "composition"'` (`0` hits); `"1012.1332"` (5 unrelated chemistry/CFD hits).
5. **Live arXiv (`tools/arxiv_fetch.py`) + HTML inspection:**
   - **`arXiv:2612.11063v1`** (Anahí Gajardo & Ville Salo, Dec 7, 2026, *Time-symmetry is undecidable for one-dimensional cellular automata*): inspected abstract, §1, and bibliography (`[1]–[15]`) directly — proves joint undecidability of 4 time-symmetry variants (Q2) only; does **not** cite any prior disproof of Q3 (`TS = ker(h_-)`) or Q4 (closure under composition) and does not construct an element of `ker(h_-) \ TS`.
6. **OpenCitations (`10.1016/j.jcss.2012.01.006`, GKM *JCSS* 2012):** **21/21** unique citing records resolved via Crossref/DROPS (incl. `10.1007/978-3-662-47221-7_3` 2015 *Groups and Monoids of Cellular Automata*, `10.1007/s00354-018-0034-6` 2018 RCA survey, `10.4230/LIPIcs.MFCS.2021.79` *Idempotent Turing Machines*, `10.1080/17445760.2022.2102169` 2022 2D partitioned CA, `10.1016/j.scico.2021.102748` 2022, `10.1088/1367-2630/ad93f5` 2024). Zero resolve Q3 or Q4.
7. **Live Web Search (`google_search`, 4 queries):** zero hits answering Q3 or Q4.

## Uncovered Scope

- OpenAlex & Semantic Scholar HTTP 429 (`daily_budget` exhausted).
- Paywalled full texts of citing papers (`10.1007/978-3-662-47221-7_3`, `GKM 2012` full text, `10.1080/17445760.2022.2102169` 2D PCA).
- **Note for `check`/`audit`:** Confirm `F(x,y,z)_i = (x_{i-2}, y_{i+1}, z_{i+1})` really is in `ker(h_-)` under Kari's exact definition (`h_-(P_1) = h_-(P_2) = 1`), and verify the `Fix(σ^2 F)` vs `Fix(σ^{-2} F)` conjugacy argument and `JCSS 2012` wording (e.g. whether `Q3`/`Q4` are also restated in `GKM 2012`).
