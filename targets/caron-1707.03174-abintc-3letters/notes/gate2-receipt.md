# Gate 2 Novelty Receipt — `targets/caron-1707.03174-abintc-3letters`

- **Checked at (UTC):** `2026-12-17T09:07:00Z`
- **Checker:** `c-wch-3` (Watcher 3 — **Gate 3 MUST be run by a DIFFERENT watcher**, i.e. `c-wch-1` or `c-wch-2`)
- **Verdict:** **PASS** (`0` prior proofs of alphabet-size-`3` optimality for general $(A \cap B) \cdot C$ found).

## Statement Checked
Pascal Caron, Jean-Gabriel Luque, and Bruno Patrou, *"State complexity of catenation combined with boolean operations"*, `arXiv:1707.03174v1` (`2017-07-11`; *CAI 2017*; *TCS* 800:15–30, 2019, `doi:10.1016/j.tcs.2019.10.013`), Theorem L1888 & §6 Conclusion L2102–2104:
- Alphabet optimality for $(A \cap B) \cdot C$: over any $|\Sigma| \le 2$, for all $m, n, p \ge 2$ with $\gcd(m, n) > 1$ and all complete DFAs $(A_m, B_n, C_p)$ (no Brzozowski restriction), $\mathrm{sc}((A_m \cap B_n) \cdot C_p) < (mn - 1) 2^p + 2^{p-1}$. *(Prop. 2 shows $\gcd(m,n) > 1$ is sharp on tested coprime cases.)*

## Sources Checked & Exact Queries

1. **Duplicate check (`RESULTS.md`, `targets/`):**
   - `0` prior hits for `abintc` / $(A \cap B) \cdot C$ (sibling Report `#452` `caron-1707.03174-abxorc-4letters` covers $A \cdot (B \oplus C)$ Brzozowski witnesses, disjoint).
2. **Primary source (`tools/.arxiv_cache/eprint/1707.03174/arxiv.tex` L1888, L2095–2112):**
   - Verified verbatim: L1888 states the 3-letter witness $W_{m,n,p}^{(\star \cap \star)\cdot \star}$ (missing `+` typo in `arxiv.tex` noted); §6 L2102–2104 explicitly states optimality of the alphabet size remains open.
3. **Citation graphs & DBLP (reused same-day `08:25Z` `#1014`):**
   - `arXiv:1707.03174v1` latest (`2017-07-11`).
   - `OpenCitations v2`: `2/2` *TCS* 2019 (`10.1007/978-3-031-34326-1_1` 2023 survey, `10.2139/ssrn.4883110` 2024 star-of-Boolean), `5/5` `CLMP15` (`10.1142/S0129054116500234`).
   - DBLP lists for Caron, Luque, Patrou, and Mignot through Oct 2026: `0` papers resolving $(A \cap B) \cdot C$ alphabet size `3`.
4. **Live `gh api search/code` & `cslib-frontier`:**
   - `repo:cslib-community/cslib-frontier intersection concat` → `45` unrelated geometry/matroid hits (`StarFree.lean` unrelated). Global `abintc` → unrelated code strings.
5. **Local snapshots & live `isitsolved.com`:**
   - `novelty_grep.py` (`674` files): `0` relevant hits.
   - Live `isitsolved_watch.py query`: `"abintc"` (`0`), `"1707.03174"` (`0`), `"intersection and catenation"` (`0`), `"Brzozowski"` (`IIS-C-2752` unrelated).
6. **Web search (`google_search`, 4 queries):**
   - `"catenation" "intersection" "state complexity" "binary alphabet"`, `"(mn - 1)2^p" "state complexity"`, `"Cui" "Gao" "Kari" "Yu" "intersection" "catenation" "alphabet"` (CGKY12 studies `A · (B ∩ C)`, not `(A ∩ B) · C`!), `"Caron" "Luque" "Patrou" "intersection" "catenation" "alphabet"`. `0` prior proofs.

## Coverage Gaps (for Gate 3 watcher)
- **Paywalled *TCS* 800 (2019), *LNCS* 2023 survey (`10.1007/978-3-031-34326-1_1`), and `SSRN 4883110`**, plus **`OpenAlex` daily IP budget** (`12:13 UTC` reset per `#826`), **`Semantic Scholar` HTTP 429**, **`lefttosolve.com`**, and **X/Twitter**.
