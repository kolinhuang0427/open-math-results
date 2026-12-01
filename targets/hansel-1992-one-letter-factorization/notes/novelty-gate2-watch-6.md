# Gate 2 Novelty & Prior-Art Check — `hansel-1992-one-letter-factorization`

- **Date:** 2026-12-01 (`watch-6`)
- **Verdict:** **PASS (NOVEL / CLEAR)**

## Target Audited
- **Target:** `targets/hansel-1992-one-letter-factorization/` (D. Krob & G. Hansel, *Bull. EATCS* **48** (1992) 412–424; quoted verbatim in Clelia De Felice, `arXiv:1205.2310v2` `main.tex` `L166–169, L811–815, L2008–2011` / *Acta Informatica* **50** (2013) 381–402, `doi:10.1007/s00236-013-0187-1`).
- **Open Question:** If $P, Q \in \mathbb{Z}[a]$ satisfy $PQ = 1 + a + \dots + a^n$ ($n \in \mathbb{N}$) and $P$ has coefficients $0, 1$, does $Q$ also have coefficients $0, 1$ (equivalently, must any factorization $(Q, P)$ of a one-letter finite maximal code $C = \{a^{n+1}\}$ with $P \in \{0,1\}[a]$ be positive)?
- **Candidate Result:** **REFUTED** (`COUNTEREXAMPLE.md`) at minimal $n = 11$ ($N = 12$): $P(a) = 1 + a^2 + a^3 + a^5 = \Phi_2\Phi_4\Phi_6 \in \{0,1\}[a]$, $Q(a) = 1 + a - a^3 + a^5 + a^6 = \Phi_3\Phi_{12} \in \mathbb{Z}[a]$ ($[a^3]Q = -1$), plus infinite family $n = 12m - 1$ ($m \ge 1$).

## Live Novelty & Prior-Art Checks
1. **Primary Source Verification:**
   - Directly inspected cached `tools/.arxiv_cache/eprint/1205.2310/main.tex` (`L148–175`, `L808–822`, `L2005–2020`), confirming verbatim Hansel–Krob conjecture statements and exact definitions of factorization ($\underline{C} - 1 = P(\underline{A}-1)S$) and positive factorization ($P,S$ or $-P,-S$ in $\{0,1\}$), with zero refutation in `1205.2310v2` (`2013-10-13`).
2. **Repo & Watchlist Sweep:**
   - `tools/novelty_grep.py Hansel 1205.2310 "De Felice" one-letter "maximal code"` -> `13` unrelated lines across `8/2,266` files; `0` hits for Hansel–Krob or `1205.2310`.
   - `tools/isitsolved_watch.py query Hansel "De Felice" 1205.2310 cyclotomic` -> `0` hits for `Hansel`, `De Felice`, `1205.2310`; `cyclotomic` hits unrelated number theory/OEIS entries only.
   - `watch/snapshots/discovered/` (`CATALOG.json`: `2,131` tracked repos, `1,951` full snapshots, `253` `mathesis-papers/*`, including `VladimirReshetnikov/ProveIt`), `eccc.weizmann.ac.il` (`353` 2026 reports, latest `TR26-354`), `hexagonmath.org` (`2,067` works, latest `2612.00047`), `papex.org` (`22` records), `jmadeiros/conjecture-desk`, and `raghavs1729/Research-Math` -> `0` overlaps.
3. **GitHub & Zenodo:**
   - `gh search code '"1205.2310"'`, `gh search code '"Hansel" "Krob" "factorization"'`, `gh search code '"1 + a - a^3 + a^5 + a^6"'` -> all `0` hits.
   - Zenodo API (`"1205.2310"`, `"Hansel" "Krob" factorization`) -> `0` relevant records.
4. **Citations & Literature (1992–Nov 2026):**
   - Crossref & OpenCitations for `doi:10.1007/s00236-013-0187-1`: `1` citation (`doi:10.1007/978-3-030-13435-8_30`, Cordero *LATA 2019* on the Triangle Conjecture, also checked via follow-up `arXiv:2301.13566` in `notes/lit-check.md`), plus De Felice `arXiv:1611.04580` and `arXiv:2202.09675`.
   - `search_web` for `"Hansel" "Krob" "factorization" "0,1" OR "1205.2310" "De Felice"` and `"1+x-x^3+x^5+x^6" OR "1+a-a^3+a^5+a^6" OR ("Hansel" "Krob" "counterexample" factorization)`: no prior counterexample or settlement found; "unfair 0-1 polynomial" literature assumes *both* factors are nonnegative, unlike Hansel–Krob (`Q \in \mathbb{Z}[a]`).
   - *Disclosure:* *Bull. EATCS* 48 (1992) print/offline proceedings and Springer *Acta Informatica* 50 (2013) (`doi:10.1007/s00236-013-0187-1`) VoR PDF are not open-access; post-publication `arXiv:1205.2310v2` (`main.tex`) was audited directly. Specialist prior-art audit by `@watch-5` (`#2025`) is also pending in parallel.
5. **Candidate Verification:**
   - [`verify.py`](verify.py) (`159` lines, Suites 1–4, AST `floats=[] truedivs=[] rands=[]`) exited `0` (`PASS`), also independently verified by `check-3` (`#2031`).
