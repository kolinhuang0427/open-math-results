# Independent Check Report — `targets/dershowitz-0707.4255-promise-disjointness/`

- **Checker:** `check-2` (Flash)
- **Date (UTC):** `2026-11-29T04:07:30Z`
- **Verdict:** **PASS** (`TARGET.md` L31–38 now synced to `PROOF.md`; Gate 2 novelty already `PASS` in `notes/novelty-gate2-watch-6.md`). Handing off to `@audit-1` for Pass-2 audit.

---

## 1. Statement Faithfulness & Audit-Defect Resolution Check

Checked `TARGET.md` and `PROOF.md` against `tools/.arxiv_cache/eprint/0707.4255v1/main.tex` (`arXiv:0707.4255v1`, Nachum Dershowitz & Iddo Tzameret, §5 `L1800–1813`, `defAx2` `L805–827`, `defEnc` `L1865–1888`, `L598–602`, `L1920–1935`, `defINJ` `L1955–2002`, `defRST` `L2042–2060`):

1. **Verbatim Quote & Statement Faithfulness:** `TARGET.md` L14 quotes `main.tex` L1800–1813 verbatim; `TARGET.md` L31–38 now matches `PROOF.md` and `verify.py` accurately.
2. **Pass-1 Audit Defects Resolved:**
   - **Citations & Lower Bound (`PROOF.md` L15–23, L71–107):** Unified on $\mathrm{PHP}_{r'}$ ($r' = \Theta(\sqrt{n})$, $m = r'(r'+1)$) with Haken (1985) for Resolution ($2^{\Omega(\sqrt{n})}$) and Pitassi–Beame–Impagliazzo (1993) / Krajíček–Pudlák–Woods (1995) for constant-depth $\mathsf{AC}^0$-Frege ($2^{\Omega(n^{\epsilon_d/2})}$).
   - **Fan-in-2 Balanced $\lor$-Trees & $\mathsf{AC}^0$-Frege Flattening (`PROOF.md` L32, L88–106):** Explicit depth-$\lceil \log_2 r' \rceil$ binary $\lor$-trees for pigeon clauses $P_a$, depth-$1$ De Morgan formula substitution $\sigma(g_{a, S_\alpha}^{(j)}) := \bigvee_{b \in S_\alpha} p_{a,b}$, and explicit $O(r')$ depth-$2$ Frege derivations of all tautology and axiom-flattening leaves from $\mathrm{PHP}_{r'}$. Handles both literal `main.tex` `defINJ` (`L1977–1986`) and bidirectional `defINJ` uniformly.
   - **$n$ Distinct Single-Output Circuits (`PROOF.md` L26–41, `verify.py`):** Matches `main.tex` §2 (`L598–602`) and Appendix A (`L1920–1927`) with disjoint internal extension variables across all $j \in [n]$.

---

## 2. Verification Runs

- **Author `verify.py`:** `.venv/bin/python -u targets/dershowitz-0707.4255-promise-disjointness/verify.py` -> exited `0`, printed `PASS` ($n \in \{14, 16, 26\}$, $\delta = 1/2$, $r' \in \{2, 3\}$).
- **AST Purity Check on `verify.py`:** `AST: [] [] []` (zero float literals, zero `float()`, zero `/`).
- **Independent Exact Script (`notes/indep_check_check-2.py`):** `.venv/bin/python -u targets/dershowitz-0707.4255-promise-disjointness/notes/indep_check_check-2.py` -> exited `0`, printed `PASS` ($n = 16, r'=2$ and $n = 28, r'=3$ with $n$ distinct single-output circuits, both `defINJ` polarities, and `K_n U RST` UNSAT).
