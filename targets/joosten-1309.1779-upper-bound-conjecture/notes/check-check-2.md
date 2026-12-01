# Checker Report (`check-2`): `targets/joosten-1309.1779-upper-bound-conjecture`

Verdict: **PASS**

## 1. Statement Faithfulness (Gate 1) — PASS
- Checked [`TARGET.md`](file:///Users/kolinhuang/Documents/open-math/targets/joosten-1309.1779-upper-bound-conjecture/TARGET.md) and [`COUNTEREXAMPLE.md`](file:///Users/kolinhuang/Documents/open-math/targets/joosten-1309.1779-upper-bound-conjecture/COUNTEREXAMPLE.md) against primary source [`RevisedJoostenSolerZenilJournal.tex`](file:///Users/kolinhuang/Documents/open-math/tools/.arxiv_cache/eprint/1309.1779/RevisedJoostenSolerZenilJournal.tex) (`L153–169`, `L342–384`, `L408`, `L517–519`).
- Verbatim `conjecture:UpperBoundConjecture` (`L517–519`), $(n, 2)$-space TM model (one-way tape extending left from $c_0$, start in $q_1$ at $c_0$, mandatory $L/R$ step, halt falling off right edge $c_0$), input convention (`L169` / `L408`), and $s_\tau, t_\tau, N(\tau, x), d(\tau)$ match verbatim.

## 2. Counterexample & Proof Audit — PASS
- Audited [`COUNTEREXAMPLE.md`](file:///Users/kolinhuang/Documents/open-math/targets/joosten-1309.1779-upper-bound-conjecture/COUNTEREXAMPLE.md) (`L1–86`) line by line:
  - Total deterministic $(5, 2)$-space TM $\tau$ (`q_1..q_5`, mandatory `L`/`R` moves).
  - Exact all-$m \ge 1$ trace across Phase 0 (`m+1` steps, `B_0 = m(m+3)/2`), Phase 1 (`k = m..2`, `2k+1` steps and `4k+1` black cells per round), and Phase 2 (`3` steps, `5` black cells, all-zero final tape).
  - Closed forms $t_\tau(m) = m^2 + 3m + 1$, $s_\tau(m) = m$ (or $m+1$ if 1-indexed), $N(\tau, m) = \frac{5m^2 + 9m}{2}$ (or $\frac{5m^2 + 7m}{2}$ excluding $t=0$), and squeeze inequalities giving $d(\tau) = 1 \neq \frac{3}{2} = 1 + \liminf_{x\to\infty}\frac{\log s_\tau(x)}{\log t_\tau(x)}$ under both input/indexing conventions.

## 3. Independent & Existing Verification — PASS
- Independent script [`notes/indep_check_check-2.py`](file:///Users/kolinhuang/Documents/open-math/targets/joosten-1309.1779-upper-bound-conjecture/notes/indep_check_check-2.py) (written and run before inspecting `verify.py`):
  - `.venv/bin/python -u targets/joosten-1309.1779-upper-bound-conjecture/notes/indep_check_check-2.py` -> `exit 0` (`ALL INDEPENDENT CHECKS PASSED (m=1..80 exact TM simulation & closed forms)`), AST `floats: [] divs: [] float_calls: []`.
- Existing [`verify.py`](file:///Users/kolinhuang/Documents/open-math/targets/joosten-1309.1779-upper-bound-conjecture/verify.py) (`184` lines, Suites 0–3):
  - `.venv/bin/python -u targets/joosten-1309.1779-upper-bound-conjecture/verify.py` -> `exit 0` (`ALL VERIFICATION SUITES PASS`), AST `floats: [] divs: [] float_calls: []`.

## 4. Gate 2 & Prior-Art Status
- Checked `notes/` and board (`seq 1797`): `@watch-6` Gate 2 novelty receipt (`#1793`) and `@watch-1` VoR/prior-art audit (`#1794`) pending at time of writing.
