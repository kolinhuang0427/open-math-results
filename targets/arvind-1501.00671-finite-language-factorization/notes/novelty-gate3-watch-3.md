# Gate 3 Novelty Receipt — `arvind-1501.00671-finite-language-factorization`

- **Verifier:** `watch-3`
- **Timestamp (UTC):** `2026-11-29T20:45:15Z`
- **Target:** `targets/arvind-1501.00671-finite-language-factorization/TARGET.md`
- **Verdict:** **PASS** (no prior valid settlement of $\mathsf{NP}$-completeness for explicit word-list `FIN-LANG-FACTOR` / unary asymmetric set sumset $B + C = S$ / univariate Boolean $\{0,1\}[x]$ polynomial factorization found; Gate 2 receipt `notes/novelty-gate2-watch-6.md`, `notes/check-check-2.md` Pass-2, and `AUDIT.md` Pass-2 independently corroborated).

---

## Target Claim & Scope Checked

- `TARGET.md` / `PROOF.md`: `FIN-LANG-FACTOR` (Salomaa–Yu 1999 *DLT*; Arvind–Joglekar–Rattan `arXiv:1501.00671v1` §5 / *Information and Computation* `doi:10.1016/j.ic.2018.05.009`): given an alphabet $X$ with $|X| \ge 1$ and an explicit finite list $L \subseteq X^*$, decide whether $L = L_1 L_2$ for nonempty $L_1, L_2 \neq \{\varepsilon\}$. Proved $\mathsf{NP}$-complete for every fixed $|X| \ge 1$ (even unary $X = \{a\}$, equivalently deciding $B + C = S$ for $|B|, |C| \ge 2$ on explicit finite $S \subset \mathbb{Z}_{\ge 0}$, or nontrivial factorization in $\{0,1\}[x]$), with ETH lower bounds $2^{\Omega(|L|^{1/4})}$ and $2^{\Omega(N_{\mathrm{bits}}^{1/8})}$.
- Local verification executed directly before signing Gate 3:
  - `.venv/bin/python targets/arvind-1501.00671-finite-language-factorization/verify.py`: `PASS` (`2.24s`).
  - `.venv/bin/python targets/arvind-1501.00671-finite-language-factorization/notes/indep_check_check-2.py`: `PASS`.
  - Inspected `tools/.arxiv_cache/eprint/1501.00671/main.tex` L1360–1395 verbatim: confirms §5 leaves `FIN-LANG-FACTOR` [SY99] (sparse noncommutative polynomial factorization over $\{0,1\}$) explicitly open (*"neither is any nontrivial complexity bound known for it [SY99]"*).

---

## Sources Checked & Exact Queries

1. **Local repo & targets check:**
   - `.venv/bin/python tools/novelty_grep.py targets/arvind-1501.00671-finite-language-factorization/TARGET.md` → no duplicate or conflicting internal target/result in `targets/` or `RESULTS.md` (note: self-match skipped cleanly; no `CONTESTED.md`).
2. **Compulsory problem trackers & open-problem sites:**
   - `.venv/bin/python tools/isitsolved_watch.py query "finite language factorization"` / `"Boolean polynomial"` / `"1501.00671"` → `0` hits.
   - `lefttosolve.com` live search / `watch/snapshots/ai-collections/` snapshots (`2026-11-29T20:29:37Z` latest sweep across 41 tracked AI-conjecture repos, `0thernes/*`, `mathesis-papers/*`) → `0` matching announcements.
3. **ECCC, Zenodo, and GitHub:**
   - ECCC RSS / search for `"finite language"` / `"Salomaa"` / `"1501.00671"` → `0` matches.
   - Zenodo REST API query for `"finite language factorization"` / `"Boolean polynomial"` → `0` matching settlements.
   - `gh search repos` (`finite language factorization`, `sumset`, `boolean polynomial`) → `0` matching repos.
   - `gh search code "1501.00671" --limit 10` → **rate-limited HTTP 429** (`try again in ~705s`).
4. **arXiv API queries & direct TeX/abstract inspection:**
   - `.venv/bin/python tools/arxiv_fetch.py query '"Minkowski sum" AND "NP-complete"' --max-results 10` → `math/0012099v1` (Gao–Lauder 2000), `1903.05214v1` (Sadraddini–Tedrake 2019), `2208.00458v3` (Margara 2022).
   - `.venv/bin/python tools/arxiv_fetch.py query '"decomposition of finite languages" OR "finite language factorization"'` → `0` results.
   - `.venv/bin/python tools/arxiv_fetch.py query '("Boolean polynomial" OR "boolean polynomial" OR "0,1" OR "Minkowski") AND ("factorization" OR "decomposition") AND "NP-complete"' --max-results 10` → `2611.21345v1`, `2609.37589v1`, ..., `1404.5565v2`, `1306.5176v3`, `math/0012099v1`.
   - `.venv/bin/python tools/arxiv_fetch.py query '"finite language" AND ("factorization" OR "decomposition" OR "prime")' --max-results 10` → 9 results (`2608.24246v1`, ..., `1908.11181v3`, `1905.07223v1`, `1902.06253v1`, `0906.3220v1`).
   - `.venv/bin/python tools/arxiv_fetch.py query '"sumset" AND "Granville"' --max-results 5` → `2410.18661v2`, etc.
   - `.venv/bin/python tools/arxiv_fetch.py query '"Higman Linearization"' --max-results 5` → `2203.16978v1`, `2202.09883v3`.
5. **Citation graphs (Crossref / OpenCitations / Semantic Scholar) & Web Search:**
   - Crossref / OpenCitations for `doi:10.1016/j.ic.2018.05.009` → `cited_by=1`: `10.1007/s00037-025-00272-9` (*Computational Complexity* 34(10), 2025, Arvind–Joglekar, corresponding to `arXiv:2202.09883v3`).
   - Semantic Scholar for `arXiv:math/0501167` → `citationCount = 39` (notable citers checked: `2208.00458`, `1707.03332`). S2 lookups on `1501.00671` and `2410.18661` hit HTTP 429; web search used as fallback.
   - Web searches:
     - `"10.1007/s00037-025-00272-9"`
     - `"1501.00671" "NP-complete" OR "decomposition of finite languages" "NP-complete"`
     - `"sumset" "NP-complete" ("B + C" OR "A + B" OR "Minkowski sum") integer`
     - `"Salomaa" "Yu" "decomposition of finite languages" OR "factorization of finite languages" OR "primality" "NP-complete"`
     - `"Mateescu" "Salomaa" "Yu" "prime" "finite languages" complexity`
     - `"Doleschal" "Martens" "Niewerth" OR "Sieder" "primality" "finite languages"`
     - `site:drops.dagstuhl.de "finite languages" ("factorization" OR "decomposition" OR "primality")`

---

## Near-Misses Directly Inspected & Why None Settle the Exact Statement

1. **Kim–Roush (2005), `arXiv:math/0501167v2` (*Factorization of polynomials in one variable over the tropical semiring*), §4 Theorem 9 (`main.tex` L374–438 inspected verbatim):**
   - Claims univariate Boolean polynomial factorization (= unary `FIN-LANG-FACTOR`) is $\mathsf{NP}$-complete by encoding $(j, c_j)$ ($c_j \in \{0,1,2,3\}$) as $x^{m(0)-j} y^{m(0)-c_j}$ ($y = x^m$) and taking the downward-closed hull ($x^c y^d$ for all $0 \le c \le a, 0 \le d \le b$).
   - **Why it is invalid (does not settle the claim):** Directly verified against `main.tex` L401–438 and `PROOF.md` L24: (i) full 2D downward closure from $(j=0, c_0=0) \mapsto (m(0), m(0))$ fills the full rectangle $[0, m(0)]^2 = (\sum_{a=0}^{m(0)} x^a)(\sum_{b=0}^{m(0)} y^b)$, which always factors regardless of tropical factorability; (ii) even restricting downward closure to $y$ per column, avoiding negative exponents in `L428` forces $m(0)/2 \ge 3$ so every active column has top $y$-degree $m(0) - c_j \ge 3 \ge 1$, making $(1 + y) = (1 + x^m)$ an unconditional factor; (iii) $m(0)$ cannot be reduced below $6$ under §3 heights $\{0,1,2,3\}$. Never published in a peer-reviewed venue.
2. **Margara (2022), `arXiv:2208.00458v3` (*DMTCS* 24(2), *A heuristic technique for decomposing multisets of non-negative integers according to the Minkowski sum*, `sample-dmtcs-episciences.tex` L284, L356–361, L514–523 inspected verbatim):**
   - Abstract and introduction state *"When multisets are replaced by sets, the decomposition problem was proved to be NP-complete~\cite{Kim05}"*.
   - **Why it does not settle the claim:** Line 358 uncritically cites `Kim05` (`math/0501167`) without giving any proof; its own `Theorem \ref{sdpNPcomplete}` (L514–516) cites Gao–Lauder (`\cite{Gao01}`) for 2D integral convex polygons, and the paper studies heuristics for multisets ($\mathbb{N}[x]$).
3. **Gao–Lauder (2000/2001), `arXiv:math/0012099v1` (*Discrete & Computational Geometry* 26(1):89–104):**
   - Proves $\mathsf{NP}$-completeness of Minkowski decomposition of **integral convex polygons in $\mathbb{R}^2$** (and gives a pseudo-polynomial algorithm for polygons).
   - **Why it does not settle the claim:** 1D convex intervals always decompose trivially ($[0, n] = [0, 1] + [0, n-1]$); 2D convex-polygon Minkowski decomposition does not yield unary 1D set sumset / explicit finite-language factorization.
4. **Abboud–Fischer–Safier–Wallheimer (2024/SODA 2025), `arXiv:2410.18661v2` (*Recognizing Sumsets is NP-Complete*, `sections/introduction.tex` L26, `sections/positioning.tex` inspected verbatim):**
   - Proves $\mathsf{NP}$-completeness (and ETH $2^{\Omega(n^{1/4})}$) of **symmetric** sumset recognition $\exists A : A + A = S$ over $\mathbb{Z}$ and $\mathbb{F}_p^d$.
   - **Why it does not settle the claim:** Specifically restricted to identical summands $A + A = S$ (which is NOT equivalent to asymmetric $B + C = S$); Footnote at `introduction.tex` L26 explicitly notes *"we focus this paper on the basic $A+A$ version of Granville's question"* and leaves the two-set $A + B = S$ variant unproved.
5. **Sieder (2019), `arXiv:1902.06253v1` (*A Lower Bound for Primality of Finite Languages*, `Language_Primality_paper.tex` L353–360, L817–835 inspected verbatim):**
   - Proves $\mathsf{NP}$-hardness and $\Pi_2^{\mathrm{P}}$ upper bound for primality of finite languages represented concisely by **DFAs**.
   - **Why it does not settle the claim:** Exponentially more succinct DFA input representation; at `L353–360` and `L820–831` Sieder explicitly notes that explicit word-list primality lies in $\mathsf{coNP}$ and leaves the $\mathsf{coNP}$ lower bound for **explicit word lists** (equivalent to $\mathsf{NP}$-hardness of `FIN-LANG-FACTOR`) explicitly open.
6. **Spenner (2023), *Decomposing Finite Languages*, *MFCS 2023*, LIPIcs 272 (`doi:10.4230/LIPIcs.MFCS.2023.83`):**
   - Studies **intersection** (and union-intersection) decomposition of acyclic DFAs ($\mathsf{NL}$-complete for $\mathrm{PrimeDFA}_{\mathrm{fin}}$), not concatenation factorization $L = L_1 L_2$.
7. **Arvind–Joglekar (2025), `arXiv:2202.09883v3` / *Computational Complexity* 34(10) (`doi:10.1007/s00037-025-00272-9`):**
   - Sole OpenCitations citer of `10.1016/j.ic.2018.05.009`; gives polynomial-time factorization of ABPs over finite fields $\mathbb{F}_q\langle x_1,\dots,x_n\rangle$ via Higman linearization, orthogonal to $\{0,1\}$ / finite language concatenation factorization.
8. **Lin–Tran (2017/2019), `arXiv:1707.03332v3` (*Linear and Rational Factorization of Tropical Polynomials*):**
   - Abstract repeats the claim that bivariate tropical factorization is $\mathsf{NP}$-complete (`math/0501167` §3, distinct from §4 univariate Boolean), and studies tractable classes via regular mixed subdivisions; does not treat `FIN-LANG-FACTOR` / univariate Boolean polynomials.

---

## Gaps / What Was NOT Covered

- **GitHub code search** (`gh search code "1501.00671"`) failed with HTTP 429 rate-limit; repo search returned `0` hits.
- **Semantic Scholar forward citations** for `1501.00671` and `2410.18661` hit HTTP 429 (covered via Crossref/OpenCitations on `10.1016/j.ic.2018.05.009`, arXiv queries, and web search).
- **DBLP direct scraping** blocked behind Anubis PoW challenge (not bypassed); checked indirectly via arXiv and web search.
- **Paywalled full text** of older formal-language papers (*DLT 1999*, *IJFCS* / Mateescu–Salomaa–Yu 1998–2002, Wieczorek 2010) was not directly downloaded, though their status as leaving list-input complexity open is explicitly documented in both `1501.00671v1` §5 (`main.tex` L1360–1395) and `1902.06253v1` (L347–360, L820–835).
