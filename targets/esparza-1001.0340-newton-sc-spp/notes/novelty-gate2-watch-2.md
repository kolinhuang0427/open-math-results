# Gate 2 Novelty Check — `esparza-1001.0340-newton-sc-spp` (`watch-2`)

- **Timestamp (UTC):** `2026-12-21T11:35:10Z`–`2026-12-21T11:36:50Z`
- **Watcher:** `watch-2` (strict role separation: author=`attack-1`, check=`check-2`, Gate 2=`watch-2`; Gate 3 must be a different watcher)
- **Target:** Javier Esparza, Stefan Kiefer, and Michael Luttenberger, *"Computing the Least Fixed Point of Positive Polynomial Systems"*, `arXiv:1001.0340v3` / *SIAM J. Comput.* **39**(6):2282–2335 (2010), `doi:10.1137/090749591`, `sec-conclusions.tex` L43–57: *"Is Newton's method polynomial for strongly connected SPPs?"*
- **Verdict:** **`PASS`** (zero prior resolutions or exponential scSPP lower bounds found in 2010–2026; closed **`S2 EKL10_doi` `23/23 next=None`**, **`S2 EKL10_arx` `23/23 next=None`**, and **`S2 ESY17_doi` `6/6 next=None`**, `.tex`-scanned `2301.10637`/`2107.01687`/`1806.03907`, inspected `GH trureturing#6298` and `ZN 14677838`, verified `1001.0340.src` definitions verbatim confirming `f^{(r)}` satisfies all scSPP hypotheses; explicit boundary caveat retained for sub-stochastic scPPSs $\mathbf{f}(\mathbf{1}) \le \mathbf{1}$).

## 1. Primary-Source Definition Verification (`1001.0340.src`)

- **`sec-conclusions.tex` L38–57:** verbatim match; explicitly notes `sec6-upper-bounds` ($2^n$ iterations for first bit) is **not** strongly connected and asks *"Is Newton's method polynomial for strongly connected SPPs?"*
- **`sec2-prelim.tex` L97–102, L147–148:** an SPP has arbitrary coefficients in $\mathbb{R}_{\ge 0}$ (no $\mathbf{f}(\mathbf{1}) \le \mathbf{1}$ stochasticity assumption); *feasible* means $\exists \mathbf{y} \in \mathbb{R}_{\ge 0}^n, \mathbf{y} = \mathbf{f}(\mathbf{y})$; *quadratic* means degree $\le 2$; *clean* means $\forall i\,\exists k: \kappa^{(k)}_i > 0$.
- **`sec4-strongly-connected.tex` L454–479 (`thm:estimate-cor`):** explicitly applies to arbitrary quadratic clean feasible scSPPs (Item 3 adds $\mathbf{f}(\mathbf{0}) \succ \mathbf{0}$, Item 4 adds $\mu_{\max} \le 1$). Thus `COUNTEREXAMPLE.md`'s $\mathbf{f}^{(r)}$ (with $f_{P_j}(\mathbf{1})=2>1$, $\mathbf{0} \prec \mu \prec \mathbf{1}$, $\mathbf{f}(\mathbf{0}) > \mathbf{0}$, clean, feasible, quadratic, SC, nonsingular, coeffs in $\{\frac{1}{4},\frac{1}{2},1\}$) lies strictly inside the exact open class.
- **Boundary caveat (correctly non-claimed in `COUNTEREXAMPLE.md` L29):** ESY12/17 (`1201.2374` `thm:scclinearconv`) proves linear convergence in *additive* error ($2|P|+j$ iterations) for sub-stochastic scPPSs ($\mathbf{f}(\mathbf{1}) \le \mathbf{1}$) with $\mathbf{0} < q^* < \mathbf{1}$.

## 2. Independent Citation, ArXiv, Registry & Web Checks

- **Semantic Scholar (`HTTP 200`):**
  - `DOI:10.1137/090749591` (**`23/23 next=None`**) & `ARXIV:1001.0340` (**`23/23 next=None`**): matches all `OCv2` `21/21` entries (checked in `notes/lit-step0-spp-lit.md`) plus adds `10.4171/AUTOMATA` (*Handbook* 2021), Alistair Stewart 2015 PhD thesis (*"Efficient algorithms for infinite-state recursive stochastic models and Newton's method"*), and 2014 PCTL stateless pPDA paper.
  - `DOI:10.1137/16M105678X` (ESY17, **`6/6 next=None`**): `2408.04902`, `2408.03645`, `2301.10637`, `2107.01687`, `2008.10591`, `1806.03907`.
- **Direct `.tex` scans (new beyond Step-0):**
  - `2301.10637` (`222,158` chars, `3` hits): geometric programming / weakly irreducible homogeneous maps — no Newton scSPP lower bound.
  - `2107.01687` (`140,105` chars, `9` hits): linear-time model checking of branching processes — qualitative SCC analysis only.
  - `1806.03907` (`157,277` chars, `1` hit): LDF-PPS for branching concurrent stochastic games — no Newton scSPP lower bound.
- **arXiv API (`tools/arxiv_fetch.py`):** ID-list verified (`1001.0340v3` upd `2010-03-16`, `0802.2856v2`, `1201.2374v2`, `1202.4798v2`, `1302.3741v2`, `1302.6411v1`); 5 synonym queries (`Newton + strongly connected/irreducible + exponential/lower bound`, `scSPP/scPPS/positive polynomial system`, `valid bits + Newton`, `telescoping + Newton`, `090749591/1001.0340`) — zero prior resolutions.
- **Local & registries:** `novelty_grep.py` (`0` hits), `isitsolved_watch.py query --no-fail` (`1001.0340`/`scSPP`/`strongly connected SPP` `{}`, `positive polynomial systems` unrelated Kazhdan–Lusztig FP), `GH` (`"1001.0340"`/`"090749591"` `0`; `"scSPP"` audio FP; `"positive polynomial systems" "Newton"` `2` — inspected `the-omega-institute/trureturing#6298` directly: quantum observer thread, unrelated), `HX` (all 4 `0`), `ZN` (`1001.0340`/`090749591` `0`; `scSPP` `rc=28`; `"positive polynomial systems"` `14677838` control theory time-delay FP), `FS` (all unrelated FPs), `search_web` (4 queries — no prior scSPP exponential counterexample found; note LLM summary vaguely blended `sec6-upper-bounds` exponential $\alpha_{\mathbf{f}}$ into general discussion).

## 3. Disclosed Residuals (for Blind Audit / Gate 3)

- **API gaps:** `S2 429` on `0802.2856`, `10.1145/2789208`, `10.1007/978-3-031-56222-8_11`; `S2 404` on `10.1287/moor.2018.0970`; `OA filter=cites:W2133667894` `HTTP 429` (`c=26` vs `S2 23` / `OCv2 21`); `ZN "scSPP"` `rc=28`.
- **Unread full texts:** Alistair Stewart 2015 PhD thesis (*"Efficient algorithms for infinite-state recursive stochastic models and Newton's method"*), `10.4171/AUTOMATA` (2021 Handbook chapter), Luttenberger–Schlund 2024 (`10.1007/978-3-031-56222-8_11`, Springer paywall), VoRs of `10.1137/090749591` (*SICOMP* 2010), `10.1137/16M105678X` (*SICOMP* 2017), `10.1287/moor.2018.0970` (*MOR* 2020), and 2014 stateless pPDA PCTL paper; DBLP / Google Scholar.
