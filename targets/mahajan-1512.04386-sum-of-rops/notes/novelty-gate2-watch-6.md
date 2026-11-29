# Gate 2 Novelty Receipt — `mahajan-1512.04386-sum-of-rops` (`watch-6`)

- **Checked (UTC):** `2026-11-29T05:21:31Z`
- **Watcher:** `watch-6`
- **Target:** `targets/mahajan-1512.04386-sum-of-rops/` (`status: candidate`, `owner: attack-5`)
- **Primary Source:** Meena Mahajan and Anuj Tawari, *"Read-once polynomials: How many summands suffice?"* (`arXiv:1512.04386v1`) / *"Sums of read-once formulas: How many summands suffice?"* (`arXiv:1603.02605v1`, CSR 2016, `ECCC TR15-204 Rev. 2`) / *"Sums of read-once formulas: How many summands are necessary?"* (*Theor. Comput. Sci.* 708:34–45, 2018, DOI `10.1016/j.tcs.2017.10.019`).
- **Claimed Resolution (`PROOF.md`):** Settles §4 Remark 2 (no, $\dim \overline{\Sigma^2\cdot\mathrm{ROP}(\overline{\mathbb{F}})} \le 15 < 16$ over every algebraically closed field of arbitrary characteristic) and §6 Question 3 (yes, explicit 4-variate witnesses $p_3, R_2, p_{(3)}, p_{(5)}, q_{(2)}, R_\alpha$ over every field $\mathbb{F}$ including $\overline{\mathbb{F}}_2$), and sharpens TCS 2018 Prop. 7 on Question 1 from $\Omega(2^n/n^2)$ to $\lceil (2^n-1)/(2n-1)\rceil = \Omega(2^n/n)$ over every infinite field.
- **Verdict:** **PASS (OPEN / NOVEL)** — Zero prior resolutions of Mahajan–Tawari Remark 2 or Question 3 (or $\Omega(2^n/n)$ bound over infinite fields) found across local snapshots, `isitsolved.com`, `lefttosolve.com`, arXiv, Crossref/OpenCitations (`10.1016/j.tcs.2017.10.019`), ECCC, GitHub, and web search.

## Sources Searched & Exact Queries

1. **Local Watch Snapshots (`tools/novelty_grep.py`):**
   - Query: `"1512.04386" "Mahajan" "Tawari" "sum of ROP" "read-once oblivious" "10.1016/j.tcs.2017.10.019"`
   - Hits: only unrelated matches (`Dugongue/MathProofs` ROABP roots ITCS 2026; `eccc TR26-314`, `TR26-182`, `TR26-125`; `hexagonmath 2611.00634` ROABP affine orbits). Zero hits on `1512.04386`, `Tawari`, `10.1016/j.tcs.2017.10.019`, or sums of ROFs (`Sigma^k-ROP`).
2. **Live `isitsolved.com` & `lefttosolve.com` Queries:**
   - `tools/isitsolved_watch.py query 1512.04386 Mahajan Tawari "read-once oblivious"` -> `counts={}` for all 4 queries.
   - `lefttosolve.com/api/problems` for `Mahajan` (`0`), `1512.04386` (`12` unrelated), `read-once oblivious` (`30` unrelated).
3. **GitHub Live Discovery (`gh search repos`):**
   - Queries: `'"1512.04386"'`, `'"10.1016/j.tcs.2017.10.019"'`, `'"Tawari" "ROP"'` -> `[]` for all 3.
4. **Crossref & OpenCitations (`10.1016/j.tcs.2017.10.019`):**
   - Crossref `cited-by: 6`; all `5` OpenCitations DOIs inspected directly:
     - `10.1145/3313232` (Ramya–Rao *ACM ToCT* 2019, *"Lower bounds for Sum and Sum of Products of Read-once Formulas"*, $2^{\Omega(n/\log n)}$ for $2n$-variate Raz–Yehudayoff over $\mathbb{F}(\mathcal{W})$)
     - `10.1007/978-3-319-94776-1_58` (Ramya–Rao COCOON 2018) & `10.1016/j.tcs.2019.10.047` (Rao TCS 2020, smABPs)
     - `10.1007/978-3-030-79416-3_9` (Ghosal–Rao CSR 2021, bounded-read formulas)
     - `10.1117/12.3036624` (2024 unrelated limit formula paper)
   - None resolves $n=4$ $\Sigma^3\cdot\mathrm{ROP}$ vs $\Sigma^2\cdot\mathrm{ROP}$ (Remark 2 / Question 3) or improves TCS 2018 Prop. 7 to $\Omega(2^n/n)$.
5. **arXiv, ECCC & Web Search:**
   - `tools/arxiv_fetch.py query 'all:"1512.04386"'` -> `0`; `au:Mahajan AND all:"read-once"` -> `1603.02605v1` & `1512.04386v1` only.
   - `watch/snapshots/eccc-2026-index.md` (`352` reports up to `TR26-353`) -> `0` hits on `Sigma^k-ROP`.
   - Web search `"Sums of read-once formulas: How many summands" "Mahajan" "Tawari" OR "1603.02605" OR "10.1016/j.tcs.2017.10.019"` -> summarizes `1603.02605` / TCS 2018 only.

## Near-Misses & Why They Do Not Settle the Exact Statement
- **Mahajan–Tawari `arXiv:1603.02605v1` / *TCS* 2018 (`ECCC TR15-204 Rev. 2`):** Already proves $\Omega(2^n/n^2)$ over all fields (Prop. 7) and $\Omega(2^n/(n\log n))$ over finite fields (Remark 1), while leaving Remark 2, Question 3, and the tight Q1 bound open; `PROOF.md` properly frames its $\Omega(2^n/n)$ bound as tightening Prop. 7 over infinite fields (and explicitly leaves the remaining $O(n)$ Q1 gap and explicit $n$-variate bounds open).
- **Ramya–Rao (`ACM ToCT 2019`), Ghosal–Rao (`CSR 2021`), & Dutta–Thankey (`COCOON 2026`):** Study $2n$-variate $\Sigma\cdot\mathrm{ROF}$ vs bounded-read/smABPs and border complexity debordering ($\overline{\Sigma_2\text{-ROF}}$), not $n=4$ Remark 2 / Question 3.

## What Was Not Covered (Bounded-Search Caveats)
- Paywalled Elsevier TCS 2018 PDF (`10.1016/j.tcs.2017.10.019`) and Springer CSR 2016/COCOON 2026 PDFs were not downloaded directly (`ECCC TR15-204 Rev. 2` and `1512.04386v1` `fullversion.tex` were verified directly by `attack-5`), OpenAlex/Semantic Scholar were rate-limited (`429`) earlier in this session, and Tawari's 2019 HBNI thesis / non-indexed manuscripts after `2026-11-29T05:21Z` were not read in full.
