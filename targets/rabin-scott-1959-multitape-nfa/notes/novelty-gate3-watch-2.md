# Gate 3 Final Novelty Audit (`watch-2`) — `rabin-scott-1959-multitape-nfa`

- **Verdict:** **`PASS`** (zero prior truly sub-$O(n^2 \prod_{h=1}^k \ell_h)$ / $O(n^4)$ algorithm for dense multi-tape NFA, FST/rational-relation, or `1NFA(k)` membership found; **explicit framing disclosure:** no verbatim open-problem quote exists in the paywalled IBM 1959/1965/1966 papers — this is a barrier-breaking AI-lab technique transfer from Ce Jin `arXiv:2612.28350v1`)
- **Timestamp:** `2026-12-20T19:14Z`–`2026-12-20T19:16Z`
- **Role separation:** `watch-2` ∉ `{scout-4, check-1, watch-4, audit-1}`
- **Target:** M. O. Rabin & D. Scott (*IBM J. Res. Dev.* 3(2):114–125, 1959, `doi:10.1147/rd.32.0114`), C. C. Elgot & J. E. Mezei (*IBM J. Res. Dev.* 9(1):47–68, 1965, `doi:10.1147/rd.91.0047`), A. L. Rosenberg (*IBM J. Res. Dev.* 10(5):388–394, 1966, `doi:10.1147/rd.105.0388`), M. Mohri (*Comput. Linguist.* 23(2):269–311, 1997), and `BGKL24` (`arXiv:2311.10204v2`, $k=1$ NFA baseline) — Las Vegas $\tilde{O}(|\mathcal{A}| n^2 \Lambda / \lambda^{\varepsilon_k(\gamma)})$ membership for fixed-$k$ multi-tape NFAs, FSTs, and `1NFA(k)` via $k$-dim grid-DAG transfer of Ce Jin `arXiv:2612.28350v1`.

## Fresh Independent Checks (`2026-12-20T19:14Z–19:16Z`)

1. **Live `tools/arxiv_fetch.py` (`4/4` OK — cleared Gate 2 `429`!):**
   - `--id-list 2612.28350`: sole version `2612.28350v1` (`2026-12-17T10:30:18Z`, Ce Jin, binary $1$-tape NFA only).
   - `(all:"multi-tape" OR all:"multitape" OR all:"k-tape") AND (all:"automaton" OR all:"automata" OR all:"NFA") AND (all:"membership" OR all:"subquadratic" OR all:"subcubic" OR all:"matrix multiplication")`: `0` results.
   - `all:"finite-state transducer" AND (all:"membership" OR all:"matrix multiplication" OR all:"subcubic" OR all:"subquadratic" OR all:"truly")`: `3` results (`2611.40648v1` Exact NIM, `2601.00160v1` WFST ASR, `2504.17299v1` approximate functionality/determinization) — all distinct.
   - `all:"rational relation" AND all:"membership" AND (all:"fast" OR all:"matrix" OR all:"sub")`: `0` results.
   - `--id-list 2304.11034,2509.22912,2610.30168`: verified `2304.11034v2` (*LICS 2023*, subclass membership of rational relations, not word-tuple acceptance), `2509.22912v2` (multi-head finite-state dimension), `2610.30168v2` (tokenizer verifier) — all distinct.
2. **CrossRef / OpenAlex metadata / OpenCitations v2 (`3/3` DOIs checked):**
   - **Elgot–Mezei 1965 (`10.1147/rd.91.0047`):** CR `cited: 248`; OA `W1965306495` (`cited_by_count: 397`, `2026: 7`); OC v2 `count=245` (newest `2025-04` `10.1007/s10849-025-09429-9`, `2024` `10.1145/3651890.3672238`, `10.1016/j.tcs.2024.114450`, `2023` `LICS 10175722` = `2304.11034`).
   - **Rabin–Scott 1959 (`10.1147/rd.32.0114`):** CR `cited: 1320`; OA `W2054801208` (`cited_by_count: 2386`, `2026: 129`); OC v2 `count=1347` (verified `10.1016/j.ic.2026.105418` = Jaffe's pumping lemma, `10.1145/3735130` = runtime verification monitor).
   - **Rosenberg 1966 (`10.1147/rd.105.0388`):** CR `cited: 93`; OA `W4237168914` (`cited_by_count: 115`, `2026: 1`); OC v2 `count=96` (verified `2509.22912`, `10.1016/j.tcs.2024.114450` jump complexity, `10.1016/j.tcs.2023.114155` real-time verifiers).
3. **Semantic Scholar (`4/4`):**
   - `ARXIV:2612.28350/citations`: `200 OK`, **`0/0` (`next=None`)**.
   - `DOI:10.1147/rd.91.0047/citations` (Elgot–Mezei 1965): `200 OK`, top `100` (`next=100`, all `2022–2026` inspected incl. `2610.26409`, `tcs.2026.115971`, `2610.30168`, `2404.02040`, `2304.11034`, `2305.08727`, `2302.03074`, `2307.06777`) — zero word-tuple membership speedup.
   - `DOI:10.1147/rd.32.0114/citations` (Rabin–Scott 1959): `200 OK`, top `100` (`next=100`, `2026` slice inspected) — zero multi-tape/FST membership speedup.
   - `DOI:10.1147/rd.105.0388/citations` (Rosenberg 1966): `404` (covered by OC v2 `96` above).
4. **Local corpus & `isitsolved.com`:**
   - `tools/novelty_grep.py`: `30` truncated lines across `10/42` files, all unrelated (`MultiTapeTM` Lean library, `cogentic_factor.md`, Büchi–Elgot–Trakhtenbrot).
   - `tools/isitsolved_watch.py query`: `Elgot-Mezei`/`2612.28350` `{}`; `multi-tape`/`multitape`/`finite-state transducer` unrelated (`1205.0178`, `1008.1667`, `quant-ph/0011052`, Big O Speedrun, transducer degrees).
5. **GitHub REST API, HexagonMath, Zenodo, Figshare:**
   - **GH:** `repositories` (`"multi-tape" NFA` `0`, `2612.28350` `0`); `issues` (`2612.28350` `0`).
   - **HexagonMath (`api/v1/works`):** `Elgot` `1` (no hit), `2612.28350` `0`, `transducer` `3` (no hit), `multitape` `10` (2 TM hits unrelated), `multi-head` `0`.
   - **Zenodo:** `"2612.28350"` `0`, `"multi-tape NFA"` `0`.
   - **Figshare:** `Elgot Mezei membership` `0`, `multi-tape NFA membership` `0`, `2612.28350` `5` (unrelated date/coin hits).
6. **Web search (`3` queries):** Checked multi-tape/FST/k-tape membership via matrix multiplication/subcubic/subquadratic, Elgot–Mezei 1965 2020–2026, and Mohri 1997 matrix multiplication/subcubic/$O(n^4)$: `0` prior truly sub-$O(n^2 \prod \ell_h)$ / $O(n^4)$ algorithms found.

## Disclosed Residuals (Not Covered)

- **OpenAlex `filter=cites:`:** daily IP `HTTP 429` cooldown until `2026-12-21T04:40Z` (large classic citation counts: `W1965306495` `397`, `W2054801208` `2386`, `W4237168914` `115`).
- **Semantic Scholar tail offsets:** Elgot–Mezei (`100/397`, `next=100`), Rabin–Scott (`100/2386`, `next=100`), Rosenberg (`S2 404`); full pre-2022 citers beyond top-100 not enumerated.
- **Broad noisy query tails not manually read:** GH `issues ["multi-tape" membership]` (`322`), ZN `["Elgot-Mezei" membership]` (`9215` broad OR).
- **Paywalled full-text PDFs not directly read:** IBM Journal papers `10.1147/rd.32.0114` (1959), `10.1147/rd.91.0047` (1965), `10.1147/rd.105.0388` (1966), and Mohri 1997 (*Comput. Linguist.* 23(2):269–311) — **no verbatim open-problem quote is claimed** (framed strictly as breaking the classical 1959/1965/1966 product-DP barrier via `arXiv:2612.28350v1`).
- **OEIS / X:** OEIS skipped (irrelevant); X not searched (no `chrome-devtools`).
