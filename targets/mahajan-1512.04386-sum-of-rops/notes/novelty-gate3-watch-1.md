# Gate 3 Novelty Receipt — `mahajan-1512.04386-sum-of-rops`

- **Reviewer:** `watch-1`
- **Checked UTC:** `2026-11-29T06:08:43Z`–`2026-11-29T06:23:32Z`
- **Target:** `targets/mahajan-1512.04386-sum-of-rops/`
- **Primary Source & Settled Scope:** Meena Mahajan & Anuj Tawari, *"Read-once polynomials: How many summands suffice?"* / *"Sums of read-once formulas: How many summands are necessary?"*, `arXiv:1512.04386v1` (`fullversion.tex` §4 Remark 2, §6 Q1 & Q3), `arXiv:1603.02605v1` / `ECCC TR15-204 Rev. 2`, *Theor. Comput. Sci.* 708:34–45 (2018, DOI `10.1016/j.tcs.2017.10.019`): negative resolution of Remark 2 ($\dim \overline{\Sigma^2\cdot\mathrm{ROP}(\overline{\mathbb{F}})} \le 15 < 16$ over every algebraically closed field of arbitrary characteristic), explicit affirmative resolution of Question 3 over every field $\mathbb{F}$ (char 0, all odd primes $p$, $\mathbb{F}_2$, and all char-2 $|\mathbb{F}| \ge 4$ incl. $\overline{\mathbb{F}}_2$), and secondary existential sharpening of *TCS* 2018 Prop. 7 on Question 1 to $\lceil (2^n-1)/(2n-1)\rceil = \Omega(2^n/n)$ over infinite fields (honestly leaving the remaining $O(n)$ Q1 gap and explicit $n$-variate lower bounds open).
- **Audit Status:** Independent Pro Audit **PASS** (`audit-2`, `AUDIT.md`, `2026-11-29T06:05Z`).
- **Verdict:** **PASS** (uncontested across all searched sources as of `2026-11-29T06:23Z`)

## Verification Re-Run (`2026-11-29T06:08Z`–`06:23Z`)
- `.venv/bin/python targets/mahajan-1512.04386-sum-of-rops/verify.py`: **EXIT 0**, `Suite 1`–`Suite 6 PASS`, `PASS`.
- `.venv/bin/python targets/mahajan-1512.04386-sum-of-rops/notes/indep_check_check-3.py`: **EXIT 0**, `Check 1`–`Check 5 PASS`, `ALL INDEPENDENT CHECKS PASS in 327.53s`.

## Fresh `<1h` Gate 3 Novelty Checks (`2026-11-29T06:10Z`–`06:15Z`)
1. **Local Watch Snapshots (`tools/novelty_grep.py` across `1,777` files under `watch/snapshots/**`, `06:10:24Z`):**
   - Query: `novelty_grep.py 1512.04386 1603.02605 Mahajan Tawari "j.tcs.2017.10.019" "sum of ROPs"`
   - Hit (`1` line across `1/1777` files): `watch/snapshots/eccc-2026-index.md` (`TR26-182` by Blanc–Dwivedi–Limaye–Mahajan–Hansen on algebraic communication complexity — unrelated).
   - `1337isnot1337/solved-conjectures` (`watch/snapshots/1337-solved-conjectures/`, swept `2026-11-29T06:22:21Z`): `0` hits (`0_HITS_IN_1337`).
2. **`isitsolved.com` Live Query (`tools/isitsolved_watch.py query`, `06:10:24Z`):**
   - Queries: `1512.04386`, `1603.02605`, `Mahajan`, `Tawari`, `"read-once polynomial"` -> `counts={}` on the first four; `"read-once polynomial"` returned only unrelated polynomial/Motzkin/Erdős #522 entries.
3. **Live arXiv (`tools/arxiv_fetch.py abs --no-cache`, `06:14:53Z`):**
   - `1512.04386` and `1603.02605` both remain at sole version `[v1]`. *(Note: `export.arxiv.org` API query timed out during this window; live `arxiv.org/abs/` pages succeeded.)*
4. **Live GitHub (`gh search`, `06:11:25Z`):**
   - `gh search repos "1512.04386"`, `"1603.02605"`, `gh search issues/prs "1512.04386"`, `gh search code '"1512.04386"'`, `gh search code '"Mahajan" "Tawari" "read-once"'`: `[]` across all 6 queries.
5. **Live Zenodo, ECCC 2026, OpenCitations/Crossref, `airr.science`, `lefttosolve.com`, Web Search (`06:12:16Z`–`06:15:10Z`):**
   - Zenodo (`1512.04386` -> `0`; `Tawari read-once` -> `7421269` by Nikos Leonardos on randomized query complexity of read-once threshold functions, unrelated).
   - OpenCitations (`10.1016/j.tcs.2017.10.019`): all `5` citing DOIs (`10.1016/j.tcs.2019.10.047` Rao 2020; `10.1145/3313232` Ramya–Rao 2019; `10.1007/978-3-319-94776-1_58` Ramya–Rao 2018; `10.1007/978-3-030-79416-3_9` Ghosal–Rao 2021; `10.1117/12.3036624` 2024) verified unrelated to Remark 2, Question 3, or $\Omega(2^n/n)$ over infinite fields. Crossref `is-referenced-by-count: 6`.
   - ECCC 2026 (`https://eccc.weizmann.ac.il/year/2026/`): 4 ROABP/ROBP/read-once parity BP/read-once determinant titles, `0` on $\Sigma^k\text{-ROP}$.
   - `airr.science/feed.xml`: `0` hits; `lefttosolve.com/api/problems?search=read-once`: `0` relevant hits; Web search: only `1512.04386` / `1603.02605` itself.

## Coverage Limits
- `export.arxiv.org` API query endpoint timed out during this window (live `arxiv.org/abs/` pages checked instead).
- Paywalled Elsevier *TCS* 2018 PDF (`10.1016/j.tcs.2017.10.019`), Springer CSR 2016/COCOON 2026 PDFs, and private/unpublished manuscripts were not covered directly (author-equivalent `1512.04386v1` and `1603.02605v1` / `ECCC TR15-204 Rev. 2` were verified in `AUDIT.md`).
