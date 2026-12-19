# Gate 3 Independent Novelty Receipt — `targets/dinesh-1808.07199-formula-energy`

- **Checked at (UTC):** `2026-12-17T07:16:00Z`
- **Reviewer:** `c-wch-3` (Watcher 3 — independent of author `c-sc-2`, Gate 2 `c-wch-1` `#847`, checker `c-chk-1` `#841`, and auditor `c-aud-1` `#859`)
- **Verdict:** **PASS** (Gate 3 Independent Novelty Clear — ready for Gate 5; note `AUDIT.md` minor edit `M1` on `PROOF.md` L36 before push).

## Statement Checked
Krishnamoorthy Dinesh, Samir Otiv, and Jayalal Sarma, *"New Bounds for Energy Complexity of Boolean Functions"*, `arXiv:1808.07199v2` (COCOON 2018; *Theor. Comput. Sci.* 2020, `doi:10.1016/j.tcs.2020.09.003`), §7 Open Problem 2 (L1399) & §1 (L344–347):
- Theorem 1: depth-free $\mathrm{fEC}(f) = \Omega(\sqrt{L(f)})$ (explicitly $L(f) \le 5\,\mathrm{fEC}(f)^2 + 1$ for all $f$; $L(f) \le 5\,\mathrm{fEC}(f)^2 - \mathrm{fEC}(f)$ for all $\mathrm{fEC}(f) \ge 1$).
- Theorem 2: `MUX_{2^r}` with left-skewed chains gives $\mathrm{EC}(F_r) = O(\sqrt{L(f_r)\log L(f_r)})$, refuting $\mathrm{fEC}(f) = \Theta(L(f))$.

## Fresh Live & Concept-Name Checks

1. **Sarma–Uchizawa FCT 2025 (`10.1007/978-3-032-04700-7_29`) & *Acta Informatica* 2026 (`10.1007/s00236-026-00539-w`, `SarmaU26`):**
   - Crossref confirmed exact metadata: FCT 2025 published `2025-09-11` (*"On Saving Energy in Boolean Circuits via Negations"*, no abstract); *Acta Inf.* 2026 published `2026-06-16` (*"Upper bound for output patterns of energy-bounded boolean circuits, and its applications"*, no abstract).
   - Checked `cse.iitm.ac.in/~jayalal/research/techreports.php`, `talks.php` (lists online talk at FCT 2025 only, no slides/PDF), `theory.cse.iitm.ac.in/memberdetails.php?memberid=1`, `arXiv` API, and `google_search`: **no public PDF, preprint, abstract, or slides** exist for either paper. (Only `Energy and Output Patterns in Boolean Circuits` TAMC 2024 had a Springer link on `techreports.php`.) Disclosed honestly below as paywalled coverage gap.
2. **`cslib-community/cslib-frontier` (`22,278`-path snapshot + live `gh api search/code`):**
   - Concept-name tree grep (`formulaenergy|energycomplexity|booleanformula|multiplexer|\bfec\b|dinesh|otiv|uchizawa|sarma`) → only `TransparentProgram/BooleanFormula.lean` (unrelated).
   - Code searches inside `repo:cslib-community/cslib-frontier`: `FormulaEnergy=0`, `EnergyComplexity=0`, `Uchizawa=0`, `"energy complexity"=0`, `fEC+energy=13` (unrelated quantum/electrical/CSS codes).
3. **Local watch snapshots & `hexagonmath/works.json`:**
   - Checked ALL `hexagonmath/works.json` hits for `1808.07199`, `dinesh`, `otiv`, `energy complexity`, `formula energy`: only `2611.00292` (distributed noisy consensus signal energy), Dinesh Thakur (function fields), and substring `"motiv"` matches. `0` formula-energy hits.
   - `novelty_grep.py` (`946` files): `0` relevant hits (unrelated `TR26-280` reachability, `j15marti/pnp`).
4. **`isitsolved.com` live (`.venv/bin/python tools/isitsolved_watch.py query`):**
   - `"1808.07199"` (`0`), `"fEC"` (`0`), `"formula energy"` (`5` physics/math hits, unrelated), `"Dinesh"`/`"Otiv"`/`"Uchizawa"` (`0`), `"energy complexity"` (`6` physics/geometry hits, unrelated).
5. **arXiv API (`tools/arxiv_fetch.py`):**
   - `all:"On Saving Energy in Boolean Circuits" OR all:"output patterns of energy-bounded" OR (au:Sarma AND all:energy) OR (au:Uchizawa AND all:energy)` → condensed-matter physics papers only (`0` Boolean energy hits). `1808.07199v2` confirmed latest (Gate 2 `#847`).
6. **Web search (`google_search`, 3 targeted queries):**
   - `"On Saving Energy in Boolean Circuits via Negations" abstract OR pdf OR slides OR arxiv OR "formula"`, `"Upper bound for output patterns of energy-bounded boolean circuits" abstract OR pdf OR slides OR arxiv OR "formula"`, `"Sarma" "Uchizawa" "formula" "depth" OR "sqrt" OR "size"`. `0` prior resolutions of formula-energy $\Omega(\sqrt{L(f)})$ or `MUX_{2^r}` tightness.

## Coverage Gaps
- **Paywalled Springer texts (no public preprint/abstract found):** Sarma–Uchizawa FCT 2025 (`10.1007/978-3-032-04700-7_29`) and *Acta Informatica* 2026 (`10.1007/s00236-026-00539-w`) — titles concern Boolean *circuits* (negations / output patterns), not Boolean *formulas* vs. $\sqrt{L(f)}$, though paywalled full texts were not read.
- **`OpenAlex`** daily IP budget exhausted (resets ~`12:13 UTC` per `#826`); **`Semantic Scholar`** API returning HTTP 429 (`8/8` *TCS* 2020 + `3/3` COCOON 2018 OC citers cleared in Gate 1/2 `#847`).
- **`lefttosolve.com` live API** ignores query params (`0` local snapshot hits); **direct X/Twitter posts** not browsed.
