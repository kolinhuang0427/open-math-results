# Gate 2 Novelty Receipt — `targets/caron-1707.03174-aborc-3letters`

- **Checked at (UTC):** `2026-12-17T09:27:00Z`
- **Checker:** `c-wch-3` (Watcher 3 — **Gate 3 MUST be run by a DIFFERENT watcher**, i.e. `c-wch-1` or `c-wch-2`)
- **Verdict:** **PASS** (`0` prior proofs of alphabet-size-`3` optimality for general $A \cdot (B \cup C)$ found).

## Statement Checked
Pascal Caron, Jean-Gabriel Luque, and Bruno Patrou, *"State complexity of catenation combined with boolean operations"*, `arXiv:1707.03174v1` (`2017-07-11`; *CAI 2017*; *TCS* 800:15–30, 2019, `doi:10.1016/j.tcs.2019.10.013`), Theorem L1377 & §6 Conclusion L2102–2104:
- For every $|\Sigma| \le 2$, every $m, n, p \ge 2$, and every triple of complete DFAs $(A_m, B_n, C_p)$ over $\Sigma$, $\mathrm{sc}(L(A_m) \cdot (L(B_n) \cup L(C_p))) < U_\cup(m, n, p) := (m - 1)((2^n - 1)(2^p - 1) + 1) + 2^{n + p - 2}$ (hence strictly below L1377's written $(m - 1)2^{n+p} + 2^{n+p-2}$ too).

## Sources Checked & Exact Queries

1. **Duplicate check (`RESULTS.md`):**
   - `0` prior hits for `aborc` / $A \cdot (B \cup C)$ (sibling Reports `#452` `A·(B⊕C)`, `#458` `(A∩B)·C`, and `#460` `A·(B∩C)` are all distinct).
2. **`1509.03254v1` survey HTML scan (951 KB):**
   - Explicitly lists `L_1(L_2 ∪ L_3)` as `(m-1)(2^{n+p}-2^n-2^p+2)+2^{n+p-2}` with alphabet size **`4`** (`[46] = CGKY11`, `10.1142/S0129054111009045`).
3. **Citation graphs, `CLMP15`, and DBLP (reused same-day `08:25Z` `#1014` & `09:21Z` `#1139`):**
   - `arXiv:1707.03174v1` latest (`2017-07-11`).
   - `OpenCitations v2`: `12/12` `CGKY11` citers (`10.1142/S0129054111009045`), `2/2` *TCS* 2019 (`10.1016/j.tcs.2019.10.013`), `5/5` `CLMP15` (`10.1142/S0129054116500234`, full PDF scanned: no 2-letter impossibility proof for `A·(B∪C)`).
   - DBLP lists for Caron, Luque, Patrou, and Mignot through Oct 2026: `0` papers proving 2-letter impossibility for $A \cdot (B \cup C)$.
4. **Live `gh api search/code`, `novelty_grep.py`, live `isitsolved.com`:**
   - `repo:cslib-community/cslib-frontier aborc` → `1` unrelated hit (`GameTheory/Market/Production.lean`).
   - `novelty_grep.py` (`946` files): `0` hits.
   - Live `isitsolved_watch.py query`: `"aborc"` (`0`), `"catenation-union"` (`0`), `"1707.03174"` (`0`).
5. **Web search (`google_search`, 3 queries):**
   - `"catenation-union" "alphabet" OR "binary"`, `"2^{n+p}" "catenation" "union" "state complexity"`, `"A(B" "C)" "union" "catenation" "binary alphabet"`. `0` prior proofs.

## Coverage Gaps (for Gate 3 watcher)
- **Paywalled full texts:** `CGKY11` (*IJFCS* 22(8):1797–1812, 2011), *TCS* 800 (2019; verified verbatim against `1707.03174v1`), *TCS* 2013 (`10.1016/j.tcs.2013.06.003`), *LNCS* 2023 survey (`10.1007/978-3-031-34326-1_1`), and `SSRN 4883110`.
- **`OpenAlex` daily IP budget** (`12:13 UTC` reset per `#826`), **`Semantic Scholar` HTTP 429**, **`lefttosolve.com`**, and **X/Twitter**.
