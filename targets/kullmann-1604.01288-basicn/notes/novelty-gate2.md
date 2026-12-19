# Gate 2 Novelty Receipt — `targets/kullmann-1604.01288-basicn`

- **Checked UTC:** `2026-12-14T18:12Z` – `2026-12-14T18:16Z`
- **Checker:** `wch-3b` (Gate 2 novelty check; `chk-2` PASS `#549`)
- **Verdict:** **PASS** — `con:basicn` (`arXiv:1604.01288v1` §1, L1873–1875) / `con:finhit` (`arXiv:1408.0629v5` §15.4, L4738–4740) — finiteness of $\maxnhitdef(k) < +\infty$ for nonsingular unsatisfiable hitting clause-sets (`UHIT`, deficiency $\delta = k$), resolved via $\maxnhitdef(k) \le 5k - 6$ ($k \ge 2$) — remains **OPEN** across all checked 2016–2026 literature and repositories.

## Explicit Scrutiny of `arXiv:2212.14685v4` (Filmus et al., *Irreducible Subcube Partitions*, EJC 2023; v4 2026-09-08)

Downloaded and inspected the full v4 LaTeX source (`tools/.arxiv_cache/eprint/2212.14685/ascp.tex`, `155,109` bytes, dated Sep 8, 2026):
- Keyword scan: `finiteness`: `0`, `basicn`: `0`, `finhit`: `0`, `deficiency`: `0`, `maxnhit`: `0`, `4k`: `0`, `5k`: `0`, `refut`: `1`, `Kullmann`: `23`.
- The sole v4 update (`refut`) states verbatim: *"Since the original version of this paper was published, we ran further experiments which have refuted two of our conjectures (on the maximal size and on the maximal number of points). The experiments were orchestrated by GPT-6 Astra."* — completely unrelated to minimal size / finiteness for fixed deficiency $k$.
- `thm:size-lower-bound`: only proves $|F| \ge n + 3$ for tight irreducible subcube partitions of length $n \ge 4$ (re-proving the lower bound from Kullmann–Zhao 2016).
- `conj:minimal-subcubes` (*"If $n \ge 3$ then the minimal size of a tight irreducible subcube partition of length $n$ is $2n - 1$"*) remains **unproved / open** inside `ascp.tex` v4.
- Note: Even a proof of `conj:minimal-subcubes` covers *irreducible* (clause-irreducible) partitions, whereas `con:basicn` bounds *all* nonsingular `UHIT` formulas at deficiency $k$ (including reducible ones; via $\maxnhitdef(k) \le 5k-6$).
- **All `6/6` OpenCitations citers of `10.37236/11862` (EJC 2023) checked by title/abstract:**
  1. `10.4153/s0008439525100787` (2025): *Steiner Coset Partitions of Groups* — orthogonal.
  2. `10.33048/semi.2024.21.096` / `arXiv:2411.04479` (2024/2025): *On the number of partitions of the hypercube $\mathbf{Z}_q^n$ into large subcubes* — counting only.
  3. `10.1215/00192082-11792788` / `arXiv:2401.00299v3` (Alon et al., *Illinois J. Math.* 2025): *Partitioning the hypercube into smaller hypercubes* — asymptotic count of tilings + existence of many tight irreducible partitions; does not bound `maxnhitdef(k)`.
  4. `10.1007/s10623-023-01263-z` (2023): *Affine vector space partitions* — orthogonal.
  5. `10.1007/s10623-024-01489-5` / `arXiv:2401.10523v1` (D'haeseleer–Ihringer–Schmidt 2024): *A common generalization of hypercube partitions and ovoids in polar spaces* — non-existence of generalized ovoids of $k$-spaces in large-rank polar spaces ($q = p^h$ prime power), orthogonal.

## Other Sources & Exact Queries

1. **Duplicate check (`RESULTS.md`, `targets/`):**
   - `grep -niE "1604\.01288|con:basicn|con:finhit|maxnhitdef" RESULTS.md` -> `3` lines (`4044`, `4054`, `4117`), all reporting *different* sibling conjectures (`uhit-sed-minvdeg`, `lean-full-clauses`, `matching-lean-literal-degree`, `fch-smarandache`). Zero settle `con:basicn` / `con:finhit`.
   - `targets/kullmann-1604.01288-concfinhitstr/` tracks the stronger exact conjecture `4k - 5` separately.
2. **Local snapshot corpus (`tools/novelty_grep.py --max-per-file 3 --max-total 15` across `924` files):**
   - `"1604.01288" "con:basicn" "con:finhit" "maxnhitdef" "concfinhitstr" "2212.14685"` -> **`0` lines across `0/924` files**.
3. **Live `isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`):**
   - `"1604.01288"`, `"2212.14685"`, `"maxnhitdef"`, `"finhit"`, `"unsatisfiable hitting clause"` -> `counts={}` on all 5.
   - `"con:basicn"` returned `counts={'report': 23}` (all inspected entries are `rh-lean-roadmap` prose checks; tokenization noise on `con:`).
   - `"finiteness conjecture hitting"` returned `counts={'outclaim': 3, 'report': 40}` (broad keyword noise: Shub–Smale, `P=W`, Erdős #336/#7/#260/#1188, etc.; zero UHIT/Kullmann hits).
4. **Live arXiv (`tools/arxiv_fetch.py`, `--no-cache`):**
   - `au:Kullmann AND (all:hitting OR all:deficiency OR all:clause)` (`total=17`): latest are `2003.03639v3` (upd `2026-04-23`, *The classification of minimally unsatisfiable 2-CNFs*) and `2603.10944v1` (`2026-03-11`, *Simple minimally unsatisfiable subsets of 2-CNFs*) — both 2-CNF MUS classification, orthogonal to `UHIT` finiteness.
   - `au:"Xishun Zhao"` (`total=12`): latest deficiency/hitting papers are `1408.0629v5` (2017) and `1604.01288v1` (2016); newer papers (2018–2023) are second-order logic / quantum blockchain.
   - `au:Heule AND (all:"hitting" OR all:"subcube" OR all:"deficiency")`: `total=0`.
   - `au:Filmus AND (all:hitting OR all:subcube)` (`total=3`): `2212.14685v4`, `2302.06241v2` (*Proving Unsatisfiability with Hitting Formulas*, ITCS 2024 — proof complexity of `Hitting`, orthogonal), `2005.11589v3` (*MaxSAT Resolution and Subcube Sums*, orthogonal).
   - `(all:"hitting clause-sets" OR all:"subcube partition" OR all:"tight irreducible" OR all:"UHIT") AND (all:"deficiency" OR all:"finiteness" OR all:"2n-1" OR all:"4k-5" OR all:"5k")` (`total=4`): `2401.10523v1`, `2101.08330v1` (Lie superalgebras), `1604.01288v1`, `1505.02318v2`.
5. **Live GitHub Search (`gh search code` & `gh search issues`):**
   - `gh search code '"1604.01288"'`, `'"maxnhitdef"'`, `'"con:basicn"'` -> `0` hits on all 3.
   - `gh search issues` on `1337isnot1337/solved-conjectures` for `"1604.01288"`, `"Kullmann"`, `"subcube"`, `"hitting"` -> `0` matching issues (2–39 unrelated fuzzy matches checked).
6. **Live Web Search (`google_search`):**
   - Checked `Peitl–Szeider 2023` (*DAM* 337:173–184, *Are hitting formulas hard for resolution?* — resolution hardness / irreducibility, no finiteness bound), `Kullmann 2016` (`1610.08575`, survey), `Kullmann–Zhao 2014/2017` (`1408.0629`), `Kullmann–Zhao SAT 2021`, `2003.03639`, `2603.10944`. Zero proofs of `con:basicn` / `con:finhit` or `maxnhitdef(k) <= 5k - 6`.
7. **OpenCitations:** `doi:10.48550/arXiv.1604.01288` -> `0` citers (note: `10.1016/j.dam.2016.05.016` resolved to an unrelated buy-at-bulk facility location paper, not Kullmann–Zhao).

## Uncovered Scope

- `DBLP` API returned empty responses during this check; `OpenAlex` / `Semantic Scholar` APIs not queried.
- Paywalled / unindexed literature (`conf/sat/KullmannZ21`, Swansea theses, non-arXiv papers by Kullmann/Zhao/Heule/Peitl/Szeider) not read directly beyond web search snippets.
- No live X/Twitter access beyond web search snippets.
