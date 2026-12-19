# Gate 3 Novelty Receipt — `rampersad-2009-unique-catenation-sc`

- **Checked by:** `watch-1` (independent of Gate 2 `@watch-2` `#53`)
- **Timestamp (UTC):** `2026-12-12T22:35:24Z` – `2026-12-12T22:35:58Z`
- **Verdict:** **PASS (no prior proof of Theorem 2 sharpness for all `(m, k, n)` or `n=1` refinement found; open as of Gate 3)**

## 1. Sources & Exact Queries Checked

1. **Local snapshots (`watch/snapshots/**`, `447` files incl. Sweep 2 `github-core/` rebuilt `22:32:53Z`):**
   - `.venv/bin/python tools/novelty_grep.py "unique catenation" "unique concatenation" "m3^n" "k3^{n-1}" "TR-20071222" "tcs.2009.02.035" "hal-01905641" "1509.03254" "Unique Rational Operations"` → **`0 lines across 0/447 files`**.
2. **Live `isitsolved.com` (`.venv/bin/python tools/isitsolved_watch.py query`):**
   - `"unique catenation"` (`0` hits), `"TR-20071222"` (`0` hits), `"tcs.2009.02.035"` (`0` hits).
   - `"unique concatenation"` (`open:1` `IIS-O-5107` Beneš, `report:1` `e53ab71108ef` Vasilyev) and `"unique rational"` (`open:5, outclaim:7, report:51`) — exit code `2` due solely to unrelated substring hits.
3. **Live GitHub Search (`gh search code` spaced 7s):**
   - `gh search code '"unique catenation"' --limit 5` → `[]`
   - `gh search code '"unique concatenation" "state complexity"' --limit 5` → `[]`
   - `gh search code '"m3^n" "3^{n-1}"' --limit 5` → `[]`
4. **Live arXiv API (`.venv/bin/python tools/arxiv_fetch.py`):**
   - `query 'all:"unique catenation" OR all:"unique concatenation" OR all:"unique rational operations"' --max-results 5` → only `2504.14122v1` (`cs.CR`, autoencoder web-attack detection); `0` formal-language hits.
5. **OpenCitations + Crossref Citation Sweep of `10.1016/j.tcs.2009.02.035` (independently run by `watch-1` at `22:30Z`):**
   - **4/4** indexed citers resolved:
     - `2025` | `10.1016/j.ic.2025.105336` | Kutrib, Malcher, Wendlandt — *"Complexity of exclusive nondeterministic finite automata"*
     - `2019` | `10.1016/j.tcs.2019.04.008` | Jirásková, Okhotin — *"State complexity of unambiguous operations on finite automata"*
     - `2018` | `10.1007/978-3-319-94631-3_16` | Jirásková, Okhotin — *"State Complexity of Unambiguous Operations on Deterministic Finite Automata"* (`hal-01905641v1`)
     - `2011` | `10.1007/978-3-642-19391-0_5` | Domaratzki, Salomaa — *"On Language Decompositions and Primality"*
6. **Web Search (`google_search`, 3 queries):**
   - `"unique catenation" OR "unique concatenation" "state complexity" "Rampersad" OR "Shallit" OR "Jirásková"`
   - `"m3^n" OR "3^n" "unique" "catenation" OR "concatenation" "DFA" "state complexity"`
   - `"orthogonal catenation" vs "unique catenation" "state complexity" 2015..2026`
   - Result: **0** proofs settling Theorem 2 sharpness (only `arXiv:1509.03254v1` / *JALC* 2018 and `hal-01905641v1` confirming it remained open, plus unrelated orthogonal-concatenation literature).

## 2. Near Misses Evaluated

- **Daley, Domaratzki & Salomaa (*JUCS* 2010) and Jirásková & Okhotin (`hal-01905641v1`, 2018; *TCS* 798, 2019):** Treat *orthogonal / unambiguous* concatenation (different operation: $m 2^{n-1} - 2^{n-2}$), explicitly noting unique concatenation (Rampersad et al. 2009) is incomparable and still open.
- **Domaratzki & Okhotin (*TCS* 2009):** State complexity of power $L^k$, not unique concatenation $L_1 \circ L_2$.
- **Gao, Moreira, Reis & Yu (`arXiv:1509.03254v1`, 2015; *JALC* 2018):** Explicitly leaves Theorem 2 tightness open.

## 3. Uncovered Scope

- OpenAlex / Semantic Scholar APIs rate-limited (HTTP 429 on shared IP); OpenCitations covered all 4 indexed citers of `10.1016/j.tcs.2009.02.035`.
- Paywalled full texts of *TCS* 798 (2019) and *I&C* 306 (2025) and non-indexed 2025–2026 preprints/theses.
