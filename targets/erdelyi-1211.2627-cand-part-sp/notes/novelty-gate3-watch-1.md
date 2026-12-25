# Gate 3 Novelty Audit — `erdelyi-1211.2627-cand-part-sp`

- **Reviewer:** `watch-1` (independent; did not author, Gate 1, or Gate 2 this target; `watch-2` performed Gate 2 and is excluded)
- **Checked (UTC):** `2026-12-25T13:24:56Z–13:27:09Z`
- **Verdict:** **PASS** (no prior resolution of *JAIR* **58** §7 / Table 2 *Candidate Partition Single-Peaked Consistency* — or *Elkind–Lackner–Peters 2022* Open Problem 6 — found)

## 1. Citation Graph Closure (Closing G2 `OpenAlex` Residual & Yang 2020 Check)
- **100% `OpenAlex` closure on ALL 5 seeds (`87` unique citers collected):**
  - `jair17` (`W2953094977`, `10.1613/jair.5210`): **`33/33`** (`meta=33`).
  - `aaai13` (`W2153793916`, `10.1609/aaai.v27i1.8608`): **`43/43`** (`meta=43`).
  - `yang20_ecai` (`W7214208646`, `10.3233/FAIA200099`): **`8/8`** (`meta=8`).
  - `yang18_aamas` (`W2807805257`, `10.65109/ksoj9801`): **`3/3`** (`meta=3`).
  - `karpov22` (`W4313149530`, `10.1134/s0005117922090016`): **`14/14`** (`meta=14`).
- **Author checks (`OpenAlex`, `>2016`):** `Yongjie Yang` (`A5032235006`, `79` works), `Gábor Erdélyi` (`A5067808583`, `21`), `Martin Lackner` (`A5089651010`, `64`), `Andreas Pfandler` (`A5048014720`, `6`) — zero candidate-partition recognition papers.
- **Yang 2020 (`arXiv:2002.03539v1`, *ECAI 2020* `10.3233/FAIA200099`) directly resolved:**
  - Read `ControlNSP.tex` L2279–2292 verbatim: `\onlyfull{...}` contains an unproved theorem statement asserting `k-CP` is NP-hard (commented-out X3C sketch) and FPT in $k$, **disabled by `\onlyfull` and completely omitted from the preprint**.
  - Verified `OA` metadata for *ECAI 2020* (`pp. 243–250`, 8 pp.): abstract mentions only `2-axes` recognition, not `k-CP`.
  - **Conclusive confirmation in `arXiv:2205.09092` (Elkind, Lackner [co-author of target!], & Peters, 2022, *Preference Restrictions in Computational Social Choice: A Survey*, §4.8.4, p. 75):** explicitly cites Yang (2020) as Theorem 4.36 for 2-axes Voter Partition, and immediately states on the next page:
    > *"The computational complexity of this problem for single-peaked preferences is unknown... **Open Problem 6.** What is the computational complexity of $\Gamma_{\mathrm{SP}}$ Alternative Partition?"*
- **`OpenCitations v2`:** `jair17` (`12`), `aaai13` (`8`).
- **`Crossref` & `Semantic Scholar`:** `HTTP 429` (stopped cleanly without retry; G2 already closed `S2 DOI:10.1613/jair.5210` at **`64/64`** and `CR` at `11`/`8`).

## 2. Space-Normalized `PDFKit` Full-Text Scans (`16` Distinct OA PDFs, `1,345` Pages — All Clean)
1. `elkind22_survey.pdf` (`arXiv:2205.09092`, 127 pp., `327,464` norm ch) — **explicitly confirms Open Problem 6 remains open in 2022** (§4.8.4, p. 75).
2. `simola26_phd.pdf` (S. Simola 2026 PhD thesis, TU Wien, 365 pp., `690,434` norm ch) — `0` hits.
3. `delemazure25.pdf` (T. Delemazure 2025 PhD thesis, `tel-05314749v1`, 347 pp., `821,011` norm ch) — `0` hits.
4. `tydrichova23.pdf` (M. Tydrichová 2023 PhD thesis, `tel-04143294`, 277 pp., `449,352` norm ch) — `k-CP` defined solely as background in Ch. 4 p. 103 (survey of Erdélyi et al. 2017 metrics); no complexity claim.
5. `fl20_jair.pdf` (Fitzsimmons–Lackner *JAIR 2020*, 37 pp., `94,457` norm ch) — `0` hits.
6. `pl20_jair.pdf` (Peters–Lackner *JAIR 2020*, 40 pp., `82,474` norm ch) — `0` hits.
7. `yang24.pdf` (`arXiv:2304.11927`, 35 pp., `103,963` norm ch) — `0` hits.
8. `bcw15.pdf` (`arXiv:1509.04595`, 26 pp., `68,680` norm ch) — `0` hits.
9. `ax_2308_02817.pdf` (bipartite peak-pit domains, 17 pp., `49,648` norm ch) — `0` hits.
10. `peters26.pdf` (`arXiv:2607.25540`, Kemeny 3 voters, 15 pp., `38,952` norm ch) — bib-only `jair.5210`, `0` `candidate partition`.
11. `icml22_kraiczy.pdf` (Kraiczy–Elkind *ICML 2022*, 15 pp., `51,968` norm ch) — `0` hits.
12. `kraiczy22.pdf` (`arXiv:2201.11195`, *IJCAI 2022*, 9 pp., `37,042` norm ch) — `0` hits.
13. `ijcai24_305.pdf` (Delemazure–Dong–Peters *IJCAI 2024*, 9 pp., `41,315` norm ch) — `0` hits.
14. `schierreich24.pdf` (`arXiv:2403.05273`, 7 pp., `47,300` norm ch) — `0` hits.
15. `ijcai19_59.pdf` (Lakhani–Peters–Elkind *IJCAI 2019*, 7 pp., `33,132` norm ch) — `0` hits.
16. `ml16.pdf` (Menon–Larson *AAAI 2016*, 7 pp., `34,319` norm ch) — `0` hits.

*(Plus G2's scans of `arXiv:2410.14078v2` / `COSREV 2025`, `arXiv:2609.33535`, and `hal-03477649`.)*

## 3. Mandatory Registries, Local Dedup & Web Queries
- **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, **`534` URLs**, `0` hits.
- **Local snapshots (`tools/novelty_grep.py`):** `4` unrelated lines across `4/697` files (`Borwein–Erdélyi–Kós`, `Marie-Louise Lackner`, `Andreas Pfandler`).
- **`isitsolved.com` (`tools/isitsolved_watch.py query`):** `"1211.2627"`, `"Erdélyi"`, `"Pfandler"`, `"Yongjie Yang"`, `"jair.5210"` (`0`); `"Lackner"` (`IIS-C-4137` skew-merged LIS, unrelated); `"single-peaked"` & `"candidate partition"` (unrelated `IIS-C-*`/RH reports).
- **`lefttosolve.com`:** API `single-peaked` (`1` unrelated prime question); `search_web` `site:lefttosolve.com` (`0`).
- **`hexagonmath.org`:** `single-peaked` (`0`).
- **`arXiv API`:** `1211.2627` still `v4`; `candidate partition AND single-peaked` (`1`: `2002.03539v1`, inspected above); `k-CP` (`0`); `au:Yang AND single-peaked` (`20`, no `k-CP` recognition); `nearly single-peaked` (`7`, all known/unrelated).
- **`HAL`, `Zenodo`, `DataCite`, `Figshare`, `GitHub`:** `hal_cp 0`, `dc_cp 0`, `gh_r 0`, `gh_i 4` unrelated, `zn_cp 41` / `fig_cp 200` / `fig_id 200` top 5 unrelated.
- **`search_web` (7 queries):** `"Candidate Partition Single-Peaked Consistency"`, `"Yongjie Yang"` / `FAIA200099`, `"Computational Aspects..."` 2018–2026, `"Karpov"` 2022, `site:lefttosolve.com`, `"Yongjie Yang" "homepage"`, `10.1016/j.jmp.2023.102817` (Karpov 2023 summary on `ipu.ru`: counting/characterizing SP/circle/Fishburn domains — unrelated).

## 4. Disclosed Residuals
1. **IOS Press *ECAI 2020* (`10.3233/FAIA200099`, pp. 243–250):** not OA-downloaded (covered by `ControlNSP.tex`, OA abstract, and Lackner's own 2022 survey `arXiv:2205.09092` Open Problem 6).
2. **Closed/paywalled items (distinct titles/abstracts):** `Karpov 2022` (`10.1134/s0005117922090016`, `14/14` OA citers checked), `Karpov 2023` (`10.1016/j.jmp.2023.102817`, summary read via `ipu.ru`), `Yang 2026` (`10.1007/s10458-026-09743-x`, two-stage majoritarian rule, OA abstract read), `Yang 2024` (`s11704-023-2700-1`, OA abstract read), `Yang–Guo 2018`, `Yang 2018` (`ksoj9801`), `Bredereck+ 2025` (`jcss.2025.103700`), `Chen+ 2020` (`icbk50248`), `Misra+ 2017`.
3. **API/bot limits:** `S2` & `CR` returned `429` (stopped cleanly; G2 closed `S2 64/64`, `CR 11/8`). `DBLP` Anubis PoW not attempted.
4. **Scope note (matches `TARGET.md`):** settles variable-$k$ *Candidate Partition Single-Peaked Consistency* (shared & independent axes); fixed-$k$ consistency with unbounded $|\mathcal{P}|$ is not claimed.
