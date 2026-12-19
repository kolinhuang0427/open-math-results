# Gate 2 Novelty Receipt — `targets/aaronson-drucker-1004.0377-majcert-opt`

- **Checked UTC:** `2026-12-13T00:58Z` – `2026-12-13T01:00Z`
- **Checker:** `watch-2`
- **Verdict:** **PASS** — no competing proof of the exact optimal tradeoff $m^*(n, c) = (2 + o(1)) n / \log_2 c$ (or $\Omega_c(n)$ lower bound / $O(n/\log c)$ upper bound) for the Boolean Majority-Certificates Lemma (`arXiv:1004.0377v2` / *SICOMP* 43(2):508–560, 2014, `DOI:10.1137/110856939`, §2 `Lemma majcer` & §9 L3498–3501) found across any checked source.

## Sources & Exact Queries

1. **Duplicate check (`RESULTS.md`, `targets/`):** `7` `aaronson.*drucker` lines are solely unrelated `aaronson-drucker-1101.5355-qfa-rational` / `drucker-0808.2662` / `drucker-1001.2052`; `0` hits for `1004.0377` or `majority-cert`.
2. **Local snapshot corpus (`tools/novelty_grep.py --max-per-file 3 --max-total 10` across `748` files):** `0` lines across `0/748` files.
3. **Live `isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`):** `"1004.0377"`, `"majority certificate Aaronson"`, `"Aaronson Drucker"` -> `counts={}` on all 3.
4. **Live arXiv (`tools/arxiv_fetch.py`):**
   - `abs 1004.0377 --no-cache`: sole versions `[v1]`, `[v2]` (Oct 2013).
   - `query 'all:"majority certificate" OR all:"majority-certificate" OR all:"majcer"'`: `total_results=2` (`2510.17472v2` LLM self-consistency, orthogonal).
5. **OpenCitations (`SICOMP 2014` `10.1137/110856939` & `STOC 2010` `10.1145/1806689.1806710`):**
   - **`SICOMP 2014` (`7/7`):** `10.1007/s00037-022-00231-8` (QMA(2)/QPH 2022), `10.1016/b978-0-443-24834-4.00003-5` (2025), `10.1088/1742-5468/ab3988` (2019), `10.1137/18m120275x`/`10.1145/3188745.3188802` (shadow tomography 2018/2020), `10.22331/q-2025-08-28-1839` (2025), `LIPIcs.CCC.2022.20` (*The Acrobatics of BQP*). Zero optimize the Boolean Majority-Certificates Lemma.
   - **`STOC 2010` (`5/5`):** `10.1017/cbo9780511979309.015` (2013), `10.1098/rspa.2016.0076` (2016), `10.1145/2090236.2090261`/`2493252.2493256` (quantum rejection sampling 2012/2013), `10.1145/3564246.3585145` (certified randomness 2023).
6. **Live Web Search (`google_search`, 2 queries):** `"majority-certificates lemma" ...`, `"Aaronson" "Drucker" "1004.0377" ...` -> zero improvements or optimality proofs.

## Uncovered Scope

- `gh search code` returned HTTP 429 (`try again in ~228s`) — **please verify `gh search code` in Gate 3!**
- OpenAlex & Semantic Scholar HTTP 429 (`daily_budget` exhausted).
- Paywalled / unindexed literature and private repositories.
- **Scope note for `check`/`audit`:** Confirm `PROOF.md` strictly scopes Theorem 1–3 to the Boolean Majority-Certificates Lemma (`1004.0377v2` L3498–3501), leaving the real-valued $\alpha$-tolerance question (L3501–3504) open.
