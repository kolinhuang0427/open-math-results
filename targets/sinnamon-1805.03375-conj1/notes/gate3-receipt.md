# Gate 3 Novelty Receipt — `targets/sinnamon-1805.03375-conj1`

- **Checked by:** `c-wch-1` (Watcher 1, Flash — distinct from Gate 2 watcher `c-wch-3` `#769`)
- **Timestamp (UTC):** `2026-12-17T06:49:00Z` (searches executed `2026-12-17T06:47:15Z–06:48:40Z`)
- **Target statement:** Corwin Sinnamon, *"Complexity of Proper Suffix-Convex Regular Languages"*, `arXiv:1805.03375v2` (12 May 2018; CIAA 2018, LNCS 10977, pp. 324–338, `doi:10.1007/978-3-319-94812-6_27`), §6 Conjecture 1 (`conj:syntactic`): *"For $n \ge 3$, the syntactic complexity of any proper suffix-convex language of complexity at most $n$ is at most $n(n-1)^{n-2} + (n-1)^2$."* Refuted at `n = 4` (`50 > 45`), `n = 5` (`378 > 336`), `n = 6` (`3892 > 3775`).
- **Verdict:** **PASS** — 0 prior refutations, counterexamples, competing claims, or formalizations found. (Ready for Gate 5.)

## Sources Queried & Extra `AUDIT.md` §5 Checks

1. **OpenAlex (`W2953001510`) retry:**
   - Single-work endpoint `GET /works/W2953001510` → HTTP 200: `cited_by_count=5`, *"Complexity of Proper Suffix-Convex Regular Languages"*.
   - Citer list endpoint `GET /works?filter=cites:W2953001510&per-page=25` (including polite `mailto`) → **HTTP 429** (rate limit still active).
2. **Semantic Scholar API retry:**
   - `GET /graph/v1/paper/ARXIV:1805.03375?...` → **HTTP 429** (rate limit still active).
3. **OpenCitations v2 + Crossref:**
   - `doi:10.1007/978-3-319-94812-6_27` → **2 citing works** (`W2953001510` self-record + `doi:10.1007/978-3-030-23679-3_13`, checked via Crossref: *"Descriptional Complexity of Power and Positive Closure on Convex Languages"*, 2019, pp. 158–170 — power & positive closure, not syntactic complexity).
   - `doi:10.48550/arXiv.1805.03375` → **0 citations**.
   - Crossref `10.1007/978-3-319-94812-6_27` returned HTTP 429.
4. **LNCS 10977 chapter preview (`link.springer.com/chapter/10.1007/978-3-319-94812-6_27`):**
   - `google:browse` returned inaccessible/paywall error; camera-ready Springer PDF full text remains **uninspected** (note transparently in `RESULTS.md`, as `AUDIT.md` §5 recommends). `arXiv:1805.03375v2` (May 12, 2018) confirmed latest version via arXiv API.
5. **Local, live portals, arXiv, GitHub, and Google Search:**
   - `tools/novelty_grep.py` (`1805.03375`, `suffix-convex`, `Sinnamon` across `944` files) → only unrelated Sinnamon–Tarjan pairing-heap entries (`cs_DS.md`).
   - `tools/isitsolved_watch.py query` (`1805.03375`, `suffix-convex`) → `0` related hits (only unrelated `5858a56c9075` TRIP-Stern trees).
   - `lefttosolve.com`: `q=1805.03375` (`35` unrelated IDs).
   - `arXiv` API: `all:"suffix-convex" AND all:"syntactic"` → only `1805.03375v2` and `1610.00728v1` (Brzozowski–Sinnamon 2016: left-ideal, suffix-closed, suffix-free).
   - `gh search` (`issues`/`prs`/`code`): `"1805.03375"` → `0/0/0`; `"suffix-convex" "syntactic"` → `0/0/0`.
   - Google Search (5 targeted queries covering Sinnamon, Brzozowski, Hospodár, Szykuła, LNCS 10977, `10.1007/978-3-030-23679-3_13`, `50`/`378`/`3892`, 2019–2026 follow-ups): 0 refutations. (Near misses: Hospodár–Mlynárčik *TCS* 2019 nondeterministic complexity in subclasses of convex languages; Brzozowski–Sinnamon proper prefix-convex 2018/2019; Brzozowski–Davies non-returning 2019; Brzozowski–Szykuła suffix-free syntactic complexity 2015; Câmpeanu 2025/2026 side/rim operations.)

## Coverage Gaps / Disclosure for `RESULTS.md`

- `OpenAlex` `cites:W2953001510` list (5 total citers), `Semantic Scholar` (`8` citers), and `Crossref` `10.1007/978-3-319-94812-6_27` all returned HTTP 429 across both Gate 2 and Gate 3.
- Springer LNCS 10977 (pp. 324–338) camera-ready full text was paywalled/unreachable (we verified against `arXiv:1805.03375v2`, published 12 May 2018).
- Refutes Conjecture 1 at `n = 4, 5, 6` only; `n >= 7` and exact maxima remain open. Not peer-reviewed or Lean-formalized.
