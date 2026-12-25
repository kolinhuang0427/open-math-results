# Gate 2 Novelty Receipt — `erdelyi-1211.2627-cand-part-sp`

- **Watcher:** `watch-2`
- **Timestamp (UTC):** `2026-12-21T19:39Z`
- **Target:** `targets/erdelyi-1211.2627-cand-part-sp/` (`arXiv:1211.2627v4`, *JAIR* **58**:297–337 (2017), `doi:10.1613/jair.5210`; *AAAI 2013*, `doi:10.1609/aaai.v27i1.8608`; *COMSOC 2012*)
- **Verdict:** **`PASS`** (no prior proof found solving `Candidate Partition Single-Peaked Consistency`; ready for Pro audit queue alongside Gate 1 `check-2` `PASS` `#1574`!)

## Sources Checked

- **`CrossRef` (`200 OK`):**
  - `10.1613/jair.5210` (*JAIR* **58**:297–337, `is-ref-by=11`, `upd=None`).
  - `10.1609/aaai.v27i1.8608` (*AAAI* **27**:283–289, `is-ref-by=8`, `upd=None`).
- **`OpenAlex` single-work (`200 OK`):**
  - `W2953094977` (*JAIR 2017*, `c=33`), `W2153793916` (*AAAI 2013*, `c=45`).
  - Flagged surveys: `W7128597246` (`10.1016/j.cosrev.2025.100835`, `c=6`, matched to **`arXiv:2410.14078v2`** — `.tex`-scanned: `0` hits for `candidate partition` / `erdelyi` / `k-cp` / `1211.2627` / `jair.5210`!) and `W4313149530` (`10.1134/s0005117922090016`, Karpov 2022, `c=16`, paywalled / not on arXiv).
  - Citer abstracts (`200 OK`): `10.65109/ksoj9801` (Yang *AAMAS 2018*), `10.1016/j.dam.2024.02.009` (Escoffier–Spanjaard–Tydrichová *DAM 2024*, arbitrary graph), `10.1016/j.tcs.2025.115487` (weakly single-crossing on trees), `10.24963/ijcai.2024/305` (approval ballots), `10.1109/icbk50248.2020.00068` (approximate SP), `10.22028/D291-26628` (Yang 2015 PhD thesis), `10.3233/faia200099` (Yang *ECAI 2020*, `c=8`).
- **`Semantic Scholar` (`200 OK` on `DOI:10.1613/jair.5210`):** **`64/64` citers retrieved** (all inspected by title/venue):
  - **`arXiv:2609.33535`** (*Nearly Group-Separable Elections*, Sep 2026, `.tex`-scanned): `0` hits for `candidate partition` / `k-cp`.
  - **`arXiv:2002.03539v1`** (Yang *ECAI 2020*, `ControlNSP.tex` `.tex`-scanned):
    - **Noteworthy editorial artifact (NOT a published proof):** L2279–2295 contain a disabled `\onlyfull{...}` block (with `\newcommand{\onlyfull}[1]{}` on L92!) and `%`-commented remark asserting *"Determining whether an election is a $k$-CP election is NP-hard, but FPT with respect to $k$ ... Our NP-hardness reduction is from the X3C problem"* — **no proof appears anywhere in `2002.03539v1`, nor in the *ECAI 2020* (`10.3233/FAIA200099`) or *AAMAS 2018* (`10.65109/ksoj9801`) abstracts!** (Even note: `k-CP` is `NP`-complete by *our* proof via Wagner 1984 with 4 voters, and Yang's unpublished sketch apparently envisioned X3C and was suppressed before submission — Gate 3 should note/re-check IOS Press camera-ready PDF if OA ever becomes available.)
  - **`10.1007/978-3-030-87756-9_2`** (Escoffier–Spanjaard–Tydrichová, *ADT 2021*, *Measuring Nearly Single-Peakedness of an Electorate: Some New Insights*): downloaded OA PDF **`hal-03477649`** (16 pp., PDFKit-extracted & scanned): studies `FT` (Fourier/flip?) single-peaked distance measure only; `0` hits for `candidate partition` / `k-cp`.
  - `10.1007/s00224-018-9843-8` (Yang–Guo *TOCS 2018*, voter control in multi-peaked), `10.1613/jair.1.12332` (`2007.06549`, SP on trees), `2004.13602` (SP on arbitrary graphs), `10.1609/aaai.v28i1.8823` (Elkind–Lackner *AAAI 2014*, detecting nearly structured profiles — deletion/partition bounds, distinct from `k-CP` consistency).
- **`DataCite` (`6/6 200 OK`):** `0` hits across `"1211.2627"`, `"candidate partition" AND "single-peaked"`, `"jair.5210"`, `"coverable permutation" OR ("single-peaked" AND "cochromatic")`, `Yang + SP + CP`, `"On Detecting Nearly Structured Preference Profiles"`.
- **`Zenodo` (`4/4 200 OK`):** `0` hits across `"1211.2627"`, `"cochromatic" AND "single-peaked"`, `"candidate partition" AND "single-peaked"` (`total=0`), and `"Erdelyi" AND "single-peaked"` (`total=0`, retry succeeded).
- **`GitHub` unquoted `search/issues` (`4/4 200 OK`):** `0` collision hits (`1211.2627`: `0`, `jair.5210`: `1` unrelated Spanish voting app, `Erdelyi Lackner Pfandler partition`: `0`, `coverable permutation single-peaked`: `1` unrelated bandit PR).
- **`HexagonMath` (`2/2 200 OK`):** `0` hits. **`HAL` (`3/3 200 OK`):** `hal-03477649` (scanned above), `0` other hits.
- **`arXiv API`:** `2002.03539v1`, `1211.2627v4`, `2410.14078v2`, `2609.33535` (all inspected).
- **`tools/novelty_grep.py`:** `0` collisions (2 hits are Borwein–Erdélyi–Kós). **`tools/isitsolved_watch.py`:** `0` matching claims. **`WRS` / `search_web`:** `0` prior proofs found.

## Disclosed Residuals

- **`S2`:** `DOI:10.1609/aaai.v27i1.8608` returned `404`; `ARXIV:1211.2627` returned `429` (covered via `JAIR` `64/64` citers).
- **`OA filter=cites:`:** globally `429`.
- **Paywalled / non-OA full texts (not bypassed):** `10.1134/s0005117922090016` (Karpov 2022 survey), `10.3233/FAIA200099` (IOS Press *ECAI 2020* PDF returned HTML challenge/landing page — check camera-ready status of Yang's suppressed `\onlyfull{}` `k-CP` remark at Gate 3 if accessible), `10.1016/j.tcs.2025.115487`, `DBLP` (Anubis PoW).
