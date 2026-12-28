# Gate 1 Independent Check — `dang-cs0110063-uniform-boundedness`

- **Checker:** `check-2`
- **Timestamp:** `2026-12-22T23:00:58Z`
- **Verdict:** **`PASS`**

---

## 1. Primary-Source & Scope Check (`PASS`)

- **arXiv e-print:** Extracted `tools/.arxiv_cache/eprint/cs_0110063.src` (`mixedio.tex`, `2879` lines, `v2`, Sep 11 2002).
  - `mixedio.tex` `L1989–2000` (question `(**)`) matches `TARGET.md` L17–21 **verbatim**.
  - Definitions & citations verified: `L425–477` (mixed/dense/discrete/mod constraints & QE), `L497–547` (integer–fractional separation & `Theorem~\ref{Weis}`), `L1546–1614` (counter systems & infinite executions), `L1915–1978` (`l_i`, `(*)`, `Theorem~\ref{bound}`), and the 3 minor omissions noted in `PROOF.md` Remark 3 (`L1010` non-strict `<=`/`>=`, `L1422` missing `|V'_r(y)|`, `L1459` `l4` inequalities-only).
- **CrossRef (`10.1142/s0129054102001539`):** *International Journal of Foundations of Computer Science* `13(06):911-936`, `2002-12`, authors `['DANG', 'IBARRA']`, title *The Existence of ω-Chains for Transitive Mixed Linear Relations and Its Applications* — exact match.
- **`isitsolved_watch.py query --no-fail`:** `cs/0110063` (`0`), `0110063` (`0`), `Dang` (`9` unrelated), `Ibarra` (`1` unrelated `IIS-C-5479`), `uniform boundedness` (`21` unrelated), `Presburger` (`2` unrelated), `mixed` (unrelated).
- **CHARTER L15/L48 scope:** Complete affirmative decidability proof (**YES**) of `(**)` for all mixed linear counter systems $M = \langle S, \vec{X}, \vec{Y}, t\rangle$ (incl. degenerate $m=0$ or $n=0$, both $t^*$/$t^+$ conventions, and both $\mathbb{R}$/$\mathbb{Z}$ bounds $B_i$), all mixed-formula definable $I$, and all finite sets $l_1, \dots, l_p$ ($p \ge 1$). `2311.04031v1` (*POPL 2024*) properly disclosed as related work.

---

## 2. Independent Mathematical Audit (`PASS`)

- **Step 0 (`PROOF.md` L10–29):** Elementary carry separation (`e = floor(F) in {A_-, ..., A_+}`) for `=` and `>` verified exact (incl. `a_r = 0`, `A_- = 0`, `A_+ = 0`), and quantifier separation $\exists x \equiv \exists x^{\mathbf{Int}} \exists x^{\mathbf{Frac}} \in [0, 1)$ exact.
- **Step 1 / Lemma 1 (`L33–56`):** $\mathcal{T}^+ = t^+$ holds unconditionally under both $\mathcal{T} = t^*$ and $\mathcal{T} = t^+$; $R_\beta(\gamma, \gamma') = \mathcal{T}^+(\beta, \gamma) \land \mathcal{T}^+(\gamma, \gamma')$ is transitive in $(\gamma, \gamma')$ for every fixed $\beta$; $\mathrm{OnInfExec}_I(\beta) \iff \mathrm{Reach}_I(\beta) \land (\mathrm{Cycle}(\beta) \lor \exists\text{ strong }\omega\text{-chain of }R_\beta)$ verified exact.
- **Step 2 / Lemma 2 (`L60–93`):** Negation push-in (`L63–65`, over $\mathbb{R}$ and $\mathbb{Z}$), DNF separation, $D_i = \operatorname{lcm}\{d_{i,t}\}$ residue substitution $\gamma_{\mathbb{Z}} = D_i\tilde\gamma + \vec{r}$ (keeping state guards in $T_{i,\vec{r}}$), infinite Ramsey + pigeonhole + monotone subsequence extraction, and independent pairing of $(W^k)$ and $(\tilde\gamma^k)$ all verified airtight.
- **Step 3 / Lemma 3 (`eq10` tightened, `L97–155`):** Strict `<`/`>` in $H$, all 9 mode pairs (incl. $(\nearrow, \searrow) \in J_>$ via $k_1=0, k_2\to\infty$ and $(\searrow, \nearrow) = J_{\searrow,\nearrow}$ via $(P_j^2(W^k)-P_j^2(U))/L(Q_j^2)$), boundary $U \in [0,1]^m$ vs $U', U'' \in [0,1)^m$, $\delta_0 > 0$ (skipping $L=0$), $\delta'=1$ extraction of (b), $\varepsilon_{k+1} > 0$, and monotonicity/strong-chain induction all verified airtight. Formula $\Phi^{\mathrm{dense}}_{\mathcal{M}}(\beta_{\mathrm{frac}})$ is pure $\mathrm{FO}(\mathbb{R}, +, <, 0, 1)$.
- **Step 4 / Lemma 4 (`eq4354` tightened, `L159–191`):** All 5 allowed vs 4 excluded mode pairs verified, equality constraints explicitly included, $|V'_{r,u}|$ included in $k_{r+1}$, monotonicity ($f(V_a) < f(V'_a) \le |f(V'_a)| \le k_{a+1} \le k_b < f(V_b)$ and symmetric $\searrow$), equations, and strict inequalities verified airtight. Formula $\Phi^{\mathrm{disc}}_{\mathcal{M}}(\beta_{\mathbb{Z}})$ is pure Presburger.
- **Step 5 / Claim `(\ddagger)` (`L195–218`):** Domain guards $0 \le \beta_{\mathrm{frac},r} < 1$ and $0 \le \beta_s \le |S|-1$ retained via $\mathrm{Reach}_I(\beta)$ in every disjunct $A_u \land B_u$; quantifier swap over $i=1,\dots,p$; uniform fractional bound $|l_i^{\mathrm{frac}}(\beta_{\mathrm{frac}})| \le K_i$; equivalence with $\bigwedge_{i,u} ((\neg\exists A_u) \lor (\exists B\in\mathbb{Z}\,\forall \beta_{\mathbb{Z}} : B_u \implies l_i^{\mathrm{int}} \le B))$ (incl. $A_u$ sat / $B_u$ unsat and all $A_u$ unsat) verified airtight; decidable via Fourier–Motzkin + Presburger QE.

*(Optional tiny non-blocking nit: `PROOF.md` L224 mentions `"Systems A–D"` while `verify.py` has Systems A–G.)*

---

## 3. Clean-Room & Author `verify.py` Verification (`PASS`)

- **Clean-room script (written BEFORE reading `verify.py`):** `/Users/kolin/.gemini/antigravity/brain/05674461-2aa7-4d4d-941b-26ea1654c5c3/scratch/cleanroom_dang_0110.py` (`CLEANROOM_AST: CLEAN` — zero `float`, `complex`, `/`, `//`, `**`, `%`).
  ```
  CLEANROOM_DANG_0110_PASS
  ```
  (Verified carry separation on rational grid, `eq10` $J_{\searrow,\nearrow}$ $\varepsilon_{k+1}$ construction + non-strict `L1010` bug witness, `eq4354` `|V'_r|` construction + `L1422` omission bug witness, and Claim `(\ddagger)`.)
- **Author `verify.py`:** External AST check: `IMPORTS: []`, `BAD: []` (zero imports, zero float/complex/`Div`/`Pow`/`Mod`/`FloorDiv`/`eval`/`exec`/`open`). Run `.venv/bin/python -B -W error -u targets/dang-cs0110063-uniform-boundedness/verify.py` → `exit 0`:
  ```
  PASS: test_strict_reachability OK
  PASS: test_carry_separation OK
  PASS: test_mod_elimination OK
  PASS: test_eq10_construction OK
  PASS: test_eq4354_construction OK
  PASS: test_concrete_systems OK
  PASS
  ```
- Directory clean (`PROOF.md`, `TARGET.md`, `verify.py`, `notes/`; no `__pycache__/`).
