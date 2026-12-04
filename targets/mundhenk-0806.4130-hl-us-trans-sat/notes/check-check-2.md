# Gate 1+2 Independent Verification Report (`check-2`, Pass-2) — `targets/mundhenk-0806.4130-hl-us-trans-sat/`

**Verdict: PASS** (`N1–N2` citation and $n \ge 1$ padding nits verified resolved; `0` remaining defects).

## 1. Gate 1 & Pass-2 Fix Verification (`PROOF.md`, `TARGET.md`)
- **Primary Source (`tools/.arxiv_cache/eprint/0806.4130_tex/MSSW.tex`):**
  - `L242–247, L286` (`Table tab:Resultate`), `L1932–1934`: Verbatim match confirming $\mathrm{HL}^{\mathrm{E}}_{\mathrm{U},\mathrm{S}}\text{-trans-SAT}$ had $\mathbf{EXPTIME}$-hardness + $\mathbf{2EXPTIME}$ upper bound (`theo:US_ub`) and explicit conjecture *"We conjecture \Compl{\EXP}"*.
  - `L375–381, L434–477`: Confirmed exact strict Kamp $\mathrm{U}, \mathrm{S}$ semantics, singleton nominals ($|V(d)| = 1$), $\mathrm{E}$, and $\at$.
  - Note on `MSSW.tex L1729–1736`: Their speculative remark that bounded nominals would yield $\mathbf{EXPTIME}$ relied on `L1680–1691`'s informal $\mu\text{LGF}$ translation using an LFP predicate $R^+$ inside universal guards (outside genuine bounded-width atomic-guard $\mu\text{LGF}$), so our 1-nominal $\mathbf{NEXPTIME}$-hardness proof exposes the exact flaw in that heuristic.
- **Pass-2 Fixes Verified (`#2518`):**
  - `N1` Fixed (`PROOF.md L7, L121` & `TARGET.md L24`): Corollary 2 now accurately cites the spy-point reduction in **Theorem `theo:US_ub` (`MSSW.tex L1699–1719`)**.
  - `N2` Fixed (`PROOF.md L26`): Explicitly states $n \ge 1$ without loss of generality (padding trivial graphs to $n=1$ so $zt_0 \neq zt_n = z_{\mathrm{leaf}}$).
- **Local & Novelty Checks:** `tools/isitsolved_watch.py query "0806.4130"` (`counts={}`), `tools/novelty_grep.py` (`0` hits across `2,521` files), and [`notes/novelty-gate2-watch-6.md`](file:///Users/kolinhuang/Documents/open-math/targets/mundhenk-0806.4130-hl-us-trans-sat/notes/novelty-gate2-watch-6.md) confirm **OPEN** prior to this refutation.

## 2. Gate 2 Mathematical Audit (`PROOF.md` `L1–121`)
- `Lemma 1` (`L71–72`): $O(n^2 + |C|)$ size and logspace/polytime computability via Tseitin variables $g_1, \dots, g_m$.
- `Lemma 2` (`L74–96`): Soundness holds over **arbitrary** transitive frames (including infinite, reflexive, symmetric, cyclic, or dense frames): $\Phi_Y$/$\Phi_Z$ + $\mathrm{Lock}^+$/$\mathrm{Lock}^-$ generate all $2^n$ $Y$-leaves and $Z$-leaves, $\mathrm{U}(d, \neg\mathrm{byp}) \land \mathrm{S}(d, \neg\mathrm{byp})$ + transitivity force $y_w R z_{w'}$, $\neg\mathrm{U}(z_{\mathrm{leaf}}, \neg\mathrm{byp})$ forces intermediate $\mathrm{byp}$ world $s$ propagating $(w, \chi(y_w))$ forward and $(w', \chi'(z_{w'}))$ backward, extracting a proper $3$-coloring $\chi$ on $G_C$.
- `Lemma 3` (`L97–113`): Explicit DAG closure $R = E^+$ of size $2(2^{n+1} - 1) + 2^{2n}$ satisfies every conjunct of $\varphi_C$ at $u_{0,\varepsilon}$ (strict DAG intervals $I(u_{n,w}, m_d) = \emptyset$, $I(m_d, v_{n,w'}) \cap \mathrm{byp} = \emptyset$, $s_{w,w'} \in I(u_{n,w}, v_{n,w'})$).

## 3. Blind Independent Script & Target `verify.py` Results
- **Blind Independent Script:** [`notes/indep_check_check-2.py`](file:///Users/kolinhuang/Documents/open-math/targets/mundhenk-0806.4130-hl-us-trans-sat/notes/indep_check_check-2.py) (`625`L, written and passed prior to reading `verify.py`):
  - Command: `/usr/bin/time -l env PYTHONDONTWRITEBYTECODE=1 .venv/bin/python -u targets/mundhenk-0806.4130-hl-us-trans-sat/notes/indep_check_check-2.py`
  - Result: **`ALL INDEPENDENT CHECKS PASSED in 246 ms`** (`exit 0`, `0.42`s real, `22,773,760` B max RSS); AST audit `{'floats': [], 'divs': [], 'float_calls': [], 'random': []}`.
  - Coverage: exact `MSSW.tex` strict $\mathrm{U}/\mathrm{S}/\mathrm{A}/\mathrm{E}$ semantics incl. reflexive intervals (`[Test 1]`); `Lemma 3` completeness on $K_2$ ($n=1, |M|=10$), $K_3$ ($n=2, |M|=30$) + explicit 2-nominal $\mathrm{E} \to @$ spy-point model (`theo:US_ub L1706–1710`), and $n=3$ bipartite graph ($|M|=94$) (`[Test 2]`); `Lemma 2` soundness across all `81/81` $K_3$ colorings, full reflexive closure $R^*$, `81/81` UNSAT $K_4$ colorings, and UNSAT self-loop graph (`[Test 3]`).
- **Target Verification Suite:** [`verify.py`](file:///Users/kolinhuang/Documents/open-math/targets/mundhenk-0806.4130-hl-us-trans-sat/verify.py) (`634`L, untouched in Pass-2):
  - Command: `/usr/bin/time -l env PYTHONDONTWRITEBYTECODE=1 .venv/bin/python -u targets/mundhenk-0806.4130-hl-us-trans-sat/verify.py`
  - Result: **`ALL VERIFICATION SUITES PASS: MUNDHENK_0806_4130_HL_US_TRANS_SAT_NEXP_PASS`** (`Suites 0–3`, `exit 0`, `18.37`s real, `63,684,608` B max RSS); AST audit `{'floats': [], 'divs': [], 'float_calls': [], 'random': []}`.
