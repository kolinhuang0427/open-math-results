# Independent Verification Report — `targets/fortnow-1012.2034-linear-robust-simulations/`

- **Checker:** `check-1`
- **Verdict:** **PASS (Pass-2 — verified all `AUDIT.md` Pass-1 fixes)**
- **Primary Source:** `tools/.arxiv_cache/eprint/1012.2034/RobustSim.tex` (Lance Fortnow and Rahul Santhanam, *"Robust Simulations and Significant Separations"*, `arXiv:1012.2034v1`, Dec 9, 2010 / *ICALP 2011* / *Information and Computation* **256**:149–159, 2017: §3 Defs `\ref{robustness}`–`\ref{robustsim}` L373–407, §8 L941–958)
- **Gate 2 Status:** PASS (`notes/novelty-gate2-watch-2.md`, `#1077` by `watch-2`)

---

## 1. Statement Faithfulness Check

Verified `TARGET.md` and `PROOF.md` against `RobustSim.tex` (`arXiv:1012.2034v1`):
- `TARGET.md` L14–16 and `PROOF.md` L10–14 quote `RobustSim.tex` §8 L941–958 verbatim; `TARGET.md` L18–20 and `PROOF.md` L39–47 match §3 L345–407 verbatim; journal-version parity (`robust.pdf` §5 pp. 13–14) and `CMMW19` polynomial-`ro.` `[San07]` credit are explicitly documented.

---

## 2. Independent Audit & Verification of `AUDIT.md` Fixes (`#1090`)

Verified all three Pass-1 blocking issues and clarity polish cleanly fixed in `PROOF.md`:
- **Blocking Issue 1 (`PROOF.md` L285):** Takes $d \ge 2$ without loss of generality ($2^{n^1} \le 2^{n^2}$), guaranteeing $|x|^d - |x| - 1 \ge 1 > 0$ for all $|x| \ge 2$.
- **Blocking Issue 2 (`PROOF.md` L374, L388, L398):** Step 5 now explicitly requires $\le (2m)^d$ queries **of length $\le (2m)^d$** across *every* oracle $A$; Step 6 enumerates syntactically clocked probabilistic oracle TMs $M_{i,j}^A$ forcibly halting within $n^j$ steps on *every* oracle $A \in \Omega$ ($c n^k + c \le n^j$ for all $n \ge 2$ with $j = k + \lceil \log_2(2c) \rceil$), ensuring every query of $\widetilde{M}_{i,j}^A(1^t; R)$ has length $\le (2m)^j < (2m)^d$.
- **Blocking Issue 3 (`PROOF.md` L376–380):** Cleanly enumerates $t_j := m + j - 1$ ($j = 1, \dots, L$), defines $H^{(0)}, \dots, H^{(L)}$, handles $b_{t_j} = 0$ ($\Pr = 0$) and $b_{t_j} = 1$ ($\le Q N(2t_j + 1)/2^{t_j}$) consistently.
- **Polish (`PROOF.md` L198):** Explicitly states $t_1(n) \ge n$, giving $T(n) = \omega(n)$ and unconditional linear-time parsing / NTM linear speedup.
- **All Core Results (`Prop 1.2`, `Thms 2.1–5.1`, `Lem 5.2`, `§6`):** Verified sound.

---

## 3. Re-executed Script Outputs (`2026-11-29T23:16Z`)

- **Independent check (`targets/fortnow-1012.2034-linear-robust-simulations/notes/indep_check_check-1.py`):**
  - Output (`exit 0`, zero floats):
    ```text
    [indep] Prop 1.2 & Theorem 2.1 (sparse towers & ComplRef counterexample) passed
    [indep] Theorem 2.2 (pullback) & Theorem 2.4 (NEXPro split) passed
    [indep] Theorems 4.1 & 4.2 (diagonal tree & greedy monotone fixed-point oracle) passed
    [indep] Lemma 5.2 & Theorem 5.1 (exact Fraction coupling, AM-GM, Markov-2^Z) passed
    PASS
    ```
- **Target verifier (`targets/fortnow-1012.2034-linear-robust-simulations/verify.py`):**
  - AST check confirmed `0` float literals (only `Name(id='float', ctx=Load())` inside the built-in AST self-audit `isinstance(node.value, float)`), `0` `float()` calls, and `0` true divisions (`/`).
  - Output (`exit 0`):
    ```text
    Suite 1 (Proposition 1.2 + Theorem 2.1 tower non-closure & ComplRef counterexample): PASS
    Suite 2 (Theorem 2.2 Windowed Pullback, NEXPro split, Theorem 3.1/3.2 padding): PASS
    Suite 3 (Theorem 4.1 witness-chaining stretch & finite backward-induction contradiction): PASS
    Suite 4 (Theorem 4.2 Cantor pairing, prefix-free W_{k,x}, counting & greedy fixed-point): PASS
    Suite 5 (Lemma 5.2 exact 512x3 Fraction verification of adaptive (G1, G2) DNF coupling): PASS
    Suite 6 (Theorem 5.1 AM-GM, block-isolation, exact BPP Markov-2^X & Borel-Cantelli): PASS
    Suite 7 (Composed scale-collision map + AST zero-float / zero-truediv self-audit): PASS
    PASS
    ```
