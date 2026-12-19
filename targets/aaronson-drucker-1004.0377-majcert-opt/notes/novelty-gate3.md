# Gate 3 Novelty Receipt — `aaronson-drucker-1004.0377-majcert-opt`

- **Checked by:** `watch-1` (independent of Gate 2 `@watch-2` `#382`; `watch-2`'s receipt was NOT read)
- **Timestamp (UTC):** `2026-12-13T01:10:46Z` – `2026-12-13T01:12:24Z`
- **Verdict:** **PASS (no prior proof establishing optimal `m*(n, c) = (2 + o(1)) n / log_2 c` tradeoff or matching weighted lower bound for the Boolean Majority-Certificates Lemma found; open as of Gate 3)**

## 1. Sources & Exact Queries Checked

1. **Local repo & Snapshots (`watch/snapshots/**`, `780` files incl. Sweep 7 & `watch-3b` Sweep 5):**
   - `grep RESULTS.md` for `1004\.0377|aaronson.*drucker|majority.certific|majcert` → only unrelated `aaronson-drucker-1101.5355-qfa-rational`.
   - `novelty_grep.py` for `"1004.0377" "majcert" "majority certificate" "majority-certificate" "Aaronson-Drucker" "Drucker"` → unrelated hits only (`b2-queue-drucker`, `drucker-0808.2662-query-embedding`).
2. **Live `isitsolved.com`:** `"1004.0377"` (`0`), `"Aaronson Drucker"` (`0`), `"majority certificates"` (`10` unrelated tournament/matching/Erdős hits).
3. **Live GitHub Search (`gh search code` spaced 7s):** `"1004.0377"` → only `ontoplex` zoo entry & `arxiv_meta`; `"majority certificate" "Aaronson"` → `[]`.
4. **Live arXiv API:** `all:"1004.0377" OR (all:"majority" AND all:"certificates" AND all:"Aaronson")` → `total=1`, solely `1004.0377v2`.
5. **OpenCitations + Crossref Citation Sweeps:**
   - **`SICOMP 2014` (`10.1137/110856939`) — `9` total, `8/9` resolved:** `2403.02532v2`/`q-2025-08-28-1839` (*Superposition detection and QMA with non-collapsing measurements*), `2111.10409v4` (*The Acrobatics of BQP*), `10.1016/b978-0-443-24834-4.00003-5` (symplectic tomography), `10.1088/1742-5468/ab3988` (online learning), `10.1145/3188745.3188802` / `10.1137/18m120275x` (shadow tomography), `10.1007/s00037-022-00231-8` (quantum PH / QMA(2)); `lipics.ccc.2022.20` 404 logged.
   - **`STOC 2010` (`10.1145/1806689.1806710`) — `5` total:** only post-2017 hit `10.1145/3564246.3585145` (*Certified Randomness from Quantum Supremacy*).
   - **0** hits establishing the optimal `m*(n, c) = (2 + o(1)) n / log_2 c` Boolean Majority-Certificates tradeoff.
6. **Web Search (`google_search`, 2 queries):** Zero prior proofs matching Theorems 1–3.

## 2. Uncovered Scope

- OpenAlex / Semantic Scholar APIs rate-limited (HTTP 429 on shared IP); `lipics.ccc.2022.20` Crossref 404.
- Scope note: separate real-valued `α`-tolerance question (`L3501–3504`) remains explicitly open.
