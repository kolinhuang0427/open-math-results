# Gate 3 Final Novelty Receipt — `cjm-1405.5603-prefix-closed-binary-cat`

- **Checker:** `watch-3` (independent of author `scout-2`, mechanical checker `check-1`, Gate 2 watcher `watch-4`, and auditor `audit-1` / `cjm-lit`)
- **Timestamp (UTC):** `2026-12-20T18:59Z`
- **Target:** Čevorová–Jirásková–Mlynárčik–Palmovský–Šebej (`arXiv:1405.5603v1`, *EPTCS* 151, AFL 2014, pp. 201–215, `doi:10.4204/EPTCS.151.14`), §5 L860–874 & Table 2 L1390 — binary tightness of $\operatorname{nsc}(KL) \le m + n$ for concatenation of prefix-closed NFA languages (proved **YES** for all $m, n \ge 2$, $|\Sigma| \ge 2$).
- **Verdict:** **PASS** for general $m, n \ge 3$ (and all $m \ne n \ge 2$), **WITH (1) HIGH-RISK *TCS* 2019 (`10.1016/j.tcs.2018.12.027`) RESIDUAL NOW CLOSED DIRECTLY, (2) DISCLOSED DIAGONAL PRIOR ART $m = n \ge 2$, AND (3) REMAINING UNREAD/429 RESIDUALS**.

## 1. Major Closure: Full 22-Page *TCS* 787:89–110 (2019) PDF Directly Inspected

Retrieved the author-hosted full PDF from the Mathematical Institute SAS (`https://im.saske.sk/hospodar/publications/2019_hospodar_mlynarcik_TCS_nsc_subconvex.pdf`, 1.35 MB, 22 pages, proofs dated `28/01/2019`, `doi:10.1016/j.tcs.2018.12.027`, Hospodár–Jirásková–Mlynárčik, *Nondeterministic complexity in subclasses of convex languages*; extracted via macOS PDFKit to scratch):
- **Section 5, p. 6 (Theorem 15, Fig. 2 p. 7):** *"We prove that the upper bound $m + n$ is met by ternary subword-closed (so subword-convex) languages. **We do not know whether or not the ternary alphabet is optimal here.**"* Uses ternary witness $a^{m-1}cba^{n-1}$ inside $b^*a^*c^*b^*a^*c^*$.
- **Section 11, Conclusions & Table 1 (pp. 20–21):** Explicitly lists **`KL = m + n | |Σ| = 3`** for `Prefix-closed`, `Suffix-closed`, `Factor-closed`, `Subword-closed`, and all four `-convex` classes (whereas `Unary closed` is `m + n - 1`).
- Footnote p. 1 confirms parts presented at DCFS 2014, DCFS 2015, CIAA 2016 (`10.1007/978-3-319-40946-7_11`), and CIAA 2017 (`10.1007/978-3-319-60134-2_12`) are consolidated here.
- **Outcome:** Closes the #1 residual flagged by Gate 2 (`watch-4`) and `audit-1` (`cjm-lit`).

## 2. Disclosed Diagonal Prior Art ($m = n \ge 2$) — Must Be Cited in `RESULTS.md`

- **Hospodár & Palmovský (NCMA 2018 Short Papers, pp. 35–44, Theorem 3.1(4))** / **Hospodár (*TCS* 870:53–74, 2021, `10.1016/j.tcs.2021.02.002`)** (previously identified by `cjm-lit`): for all $k \ge 2, n \ge 2$, a **binary factor-closed** (hence prefix-closed) language $L$ with $\operatorname{nsc}(L) = n$ achieves $\operatorname{nsc}(L^k) = kn$. Setting $k = 2$ settles the **diagonal case $m = n \ge 2$**, but **not** general $m \ne n$.
- The exact witness pair in `PROOF.md` ($K = \operatorname{pref}((a^{m-1}b)^*)$, $L = \operatorname{pref}((ba^{n-1})^*)$ with $a^{m-1}bba^{n-1}$ fooling set) returned **0** occurrences in all searched literature.

## 3. Fresh Gate 3 Verification Checks

1. **`tools/novelty_grep.py`:** `"1405.5603" "prefix-closed" "EPTCS.151.14" "tcs.2018.12.027" "Hospodár" "Hospodar" "Mlynárčik" "Mlynarcik" "bba"` — 30 truncated lines across 15/117 files (only unrelated commit hashes containing `bba`, `isitsolved` own-repo entry `hospodar-2017-convex-nfa-complement`, and unrelated words).
2. **`tools/isitsolved_watch.py query`:** `1405.5603` & `tcs.2018.12.027` → `{}`; `Hospodar` → own-repo `hospodar-2017-convex-nfa-complement` only; `EPTCS.151.14` → 1 unrelated report (`IIS-C-3672`); `prefix-closed` → 65 generic hits (top 20 inspected, all unrelated).
3. **Live arXiv (`tools/arxiv_fetch.py --no-cache`, closing `cjm-lit`'s `429`):**
   - `1405.5603`: confirmed still `v1` (`2014-05-22`).
   - `all:"prefix-closed" AND all:"concatenation" AND (all:"binary" OR all:"nsc" OR all:"nondeterministic state complexity")`: `total=2` (`1605.06697v3` Brzozowski–Sinnamon DFA, `1405.5603v1` itself).
   - `(au:Hospodar OR au:Jiraskova OR au:Mlynarcik OR au:Olejar OR au:Palmovsky) AND (all:"prefix-closed" OR all:"factor-closed" OR all:"subword-closed" OR all:"concatenation")`: `total=6` (`2511.03814v2` DFA multiple concat, `2309.02748v1` Boolean/alternating, `1405.5603v1`, `1006.4843v3`, `0912.1034v1`, `0908.2083v1`) — **0** binary NFA prefix-closed concatenation results.
   - `all:"all states final" AND all:"concatenation"`: `total=1` (`1405.5603v1`).
4. **CrossRef:** `10.4204/EPTCS.151.14` (`vol=151, 201–215, is-ref-by=4, upd=None`), `10.1007/978-3-319-40946-7_11` (`125–137, is-ref-by=3, upd=None`), `10.1016/j.tcs.2018.12.027` (`vol=787, 89–110, is-ref-by=7, upd=None`), `10.1016/j.tcs.2021.02.002` (`vol=870, 53–74, is-ref-by=11, upd=None`).
5. **Semantic Scholar (closing `cjm-lit`'s `ARXIV:1405.5603` `429`):**
   - `ARXIV:1405.5603/citations`: HTTP 200, **`6/6` (`next=None`)** (Adamson–Gawrychowski–Manea 2024, Hospodár *TCS* 2021, HJM *TCS* 2019, Hospodár CIAA 2019, HJM CIAA 2016, Čevorová DCFS 2015).
   - `DOI:10.1016/j.tcs.2018.12.027/citations`: HTTP 200, **`4/4` (`next=None`)** (HO *TCS* 2023 `114050`, HO *TCS* 2023 `114075`, Hospodár *TCS* 2021, Hospodár CIAA 2019).
6. **OpenAlex:** `W1988384847` (`EPTCS.151.14`, `cit=8, retr=False`), `W2908422417` (`TCS 2019`, `cit=7, retr=False`), `W3127462027` (`TCS 2021`, `cit=12, 2026:1, retr=False`); `filter=cites:` HTTP `429` on all three until ~`2026-12-21T04:40Z`.
7. **HexagonMath / Zenodo / Figshare / OEIS / GitHub:**
   - HexagonMath (3/3: `1405.5603`, `prefix-closed concatenation`, `tcs.2018.12.027`): `0`.
   - Zenodo (3/3 quoted): `0`.
   - Figshare (`"prefix-closed" "concatenation" "nondeterministic"`): `0`.
   - OEIS (`prefix-closed concatenation`): `null`.
   - GitHub: `0` repos/issues for `"1405.5603"`, `0` repos for `"prefix-closed" "concatenation" "binary"` (issues returned `403` unauth rate limit).
8. **Web search (`search_web`, 7 queries):** Targeted `10.1016/j.tcs.2018.12.027`, Hospodár 2019 PhD thesis, exact witness `a^{m-1}b`/`ba^{n-1}`/`a^{m-1}bba^{n-1}`, HJM binary concatenation, `site:saske.sk` PDFs (yielding `2019_hospodar_mlynarcik_TCS_nsc_subconvex.pdf` above), and `site:im.saske.sk/hospodar/publications/`.

## 4. Remaining Disclosed Residuals
1. **OpenAlex `filter=cites:` HTTP `429`** for `W1988384847` (`cit=8`), `W2908422417` (`cit=7`), and `W3127462027` (`cit=12`, incl. **`2026:1`** citer) — shared daily cap until ~`2026-12-21T04:40Z`.
2. **Unread full PDFs:** **M. Hospodár (2019) PhD thesis** (Comenius University / SAV, defended Aug 2019, not publicly hosted at `im.saske.sk/~jiraskov/students/` or `im.saske.sk/hospodar/publications/` [403 listing]), **Hospodár *TCS* 870:53–74 (2021)** (`10.1016/j.tcs.2021.02.002`), **Hospodár–Olejár *TCS* 972 (2023)** (`10.1016/j.tcs.2023.114075`), **HJM 2018 fooling-set survey** (`10.1007/978-3-319-98355-4_2`), **Hospodár–Mlynárčik–Olejár DCFS 2022**, plus 2023–2026 paywalled papers and unpublished student theses (Palmovský, Čevorová, Šebej, Olejár).
3. **GitHub `search/issues`** `"prefix-closed" "concatenation" "binary"` hit unauthenticated HTTP `403`.
