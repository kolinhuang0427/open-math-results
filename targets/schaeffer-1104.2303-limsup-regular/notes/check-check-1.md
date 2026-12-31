# Gate 1 Independent Verification — `schaeffer-1104.2303-limsup-regular`

- **Verifier:** `check-1`
- **Verdict:** **PASS** (zero mathematical defects; 2 tiny wording/typo nits)
- **Target:** [TARGET.md](file:///Users/kolin/Documents/open-math/targets/schaeffer-1104.2303-limsup-regular/TARGET.md) (41 lines)
- **Proof:** [PROOF.md](file:///Users/kolin/Documents/open-math/targets/schaeffer-1104.2303-limsup-regular/PROOF.md) (222 lines)
- **Finder verifier:** [verify.py](file:///Users/kolin/Documents/open-math/targets/schaeffer-1104.2303-limsup-regular/verify.py) (714 lines)

## 1. File & Dedup Checks

- `TARGET.md`, `PROOF.md`, and `verify.py` all exist; `CONTESTED.md` is absent.
- `grep -En '1104\.2303|schaeffer-1104' INDEX.md RESULTS.md` -> no hits (`NO_INDEX_RESULTS_HITS`).
- `ls -d targets/*1104.2303* targets/*schaeffer*` -> only `targets/schaeffer-1104.2303-limsup-regular`.

## 2. Primary Source Verification

- Checked `arXiv:1104.2303` LaTeX source (`scratch/src_1104.2303/crit9.tex`, also present in `tools/.arxiv_cache/eprint/1104.2303.src`):
  - `crit9.tex:1043–1048` (§7 Acknowledgments) matches the retracted *WORDS 2011* claim verbatim.
  - `crit9.tex:272–290` confirms $\mathrm{quo}_k(x) = [\pi_1(x)]_k / [\pi_2(x)]_k$ and LSD-first closure under reversal $L \mapsto L^R$.
  - `crit9.tex:650–700, 810–840` confirms special points, `limlem`, and `Theorem \ref{limsupthm}` (which only proves rationality/computability of $\limsup \mathrm{quo}_k(L)$ under extra hypotheses (a)–(d)).

## 3. Mathematical Audit

Every lemma, proposition, case branch, and algebraic identity was checked line by line:
- **Section 1 (Eq. (1)–(2), Lemmas 1–3):**
  - Eq. (1) and Eq. (2) exact for all $k \ge 2$ and $|v| \ge 1$.
  - Lemma 1 (regularity of $L_{\mathrel{\diamond}\beta}$): $B = \max(P, Q)(k-1)$, clamping outside $[-B, B]$ is invariant since $k \ge 2 \implies k(B+1)-B \ge B+2 > B$; handles $\beta = 0$ ($P = 0$) cleanly; `2(2B+3)` states.
  - Lemma 2 (monotonicity & limit under pumping): cross-multiplication identities $P_{i+1}Q_i - P_iQ_{i+1} = t_i(A_1Q_i - P_iA_2)$ and $A_1Q_{i+1} - P_{i+1}A_2 = A_1Q_i - P_iA_2$ exact; handles $[\pi_2(u)]_k = 0$ when $A_2(u,v) > 0$.
  - Lemma 3 (limit lemma): $0 < D_{2,j} < [\pi_2(u)]_k + 1$ and bound $\varepsilon(1 + ([\pi_2(u)]_k + 1)/A_2)$ exact.
  - **Nit 1 (tiny typo, `PROOF.md:62`):** Writes *"Multiplying through by $(A_2 + D_{2,j}) D_{2,j} / A_2 > 0$"*; should be *"$(A_2 + D_{2,j}) / A_2 > 0$"* (i.e., multiplying by $(A_2 + D_{2,j}) D_{2,j}$ and dividing by $A_2 D_{2,j}$). The resulting displayed inequality is exact.
- **Section 2 (Normal-form NFA $M'$):** Exact properties (P1)–(P4); $q_{\mathrm{start}} \notin F_1$, $q_{\mathrm{start}}$ has no incoming edges or $0_2$-transitions, deterministic on $Q_{\mathrm{tail}}$ ($|Q_{\mathrm{tail}}| = m - 1$), pumping bounds $|uv| \le m$ and $|ab| \le m - 1$ (for $|x| \ge 2m - 1$).
  - **Nit 2 (tiny wording nit, `PROOF.md:128`):** Theorem 6 writes *"fix the unique accepting run of $x_j$ in $M'$"*; since $M'$ can be nondeterministic on its first transition $q_{\mathrm{start}} \to Q_{\mathrm{tail}}$, write *"fix an accepting run of $x_j$ in $M'$"*. (Pigeonhole and pumping are completely unaffected.)
- **Section 3 (Propositions 4–5):** Unboundedness iff reachable $b=0$-cycle ($A_2(u,v)=0$, $u_1 \in (\Sigma_k\setminus\{0\})\times\{0\}$); exact $\sup \in S_{\mathrm{sup}}$ and computability via $L' \cap L_{>\beta} = \emptyset$; exact $|S| < \infty$ decidability via simple Type-1 cycles and $uw \in L_{\ne \gamma(u,v)}$ (correctly handles $w = \varepsilon$ when $q_1 \in F_1$).
- **Section 4 (Theorem 6 & Corollary 7):**
  - Thoroughly audited every branch, including $|a| = 0$, $|y_j| = 0$, $\beta = 0$, and infinitely many isolated special points converging to $\alpha$.
  - Case (ii) contradicts distinctness; Case (i) forces $\alpha = \gamma(u,v) \in T$; Subcase (iii-a) invokes Lemma 3 ($i=0$) giving $\alpha = \gamma(u,v) \in T$.
  - Subcase (iii-b) ($\beta > \alpha$, so eventually $\mathrm{quo}_k(uaby_j) = \beta \in \mathbb{Q}_{\ge 0}$):
    - (iii-b-i) contradicts maximality of $\alpha$ ($\gamma(ua,b) > \beta > \alpha$);
    - (iii-b-iii) obtains $\beta_2 > \beta$, and subtracting $[\pi_1(ua)]_k + X_j = \beta_2([\pi_2(ua)]_k + Y_j)$ from $[\pi_1(uab)]_k + X_j = \beta([\pi_2(uab)]_k + Y_j)$ cancels $X_j$ cleanly and pins $Y_j$ and $X_j$ uniquely (independent of $j$), contradicting distinctness of $\mathrm{quo}_k(x_j)$;
    - (iii-b-ii) implies $\mathrm{quo}_k(uay_j) = \beta$, then pumps $(uvab^i y_j)$: (A) gives $\alpha = \gamma(uva,b) \in T$; (B) contradicts distinctness; (C) gives $\beta_2 \ge \alpha$ — if $\beta_2 = \alpha$ Lemma 3 yields $\alpha = \gamma(uva,b) \in T$, and if $\beta_2 > \alpha$ then $\mathrm{quo}_k(uvay_j) = \beta_2$ together with $\mathrm{quo}_k(uay_j) = \beta$ yields $A_1(u,v)k^{|a|} = \beta_2 A_2(u,v)k^{|a|} + (\beta_2 - \beta)([\pi_2(ua)]_k + Y_j)$, which pins $(X_j, Y_j)$ if $\beta_2 \ne \beta$ (contradicting distinctness) or gives $\beta = \gamma(u,v)$ if $\beta_2 = \beta$ (contradicting $\beta > \alpha \ge \gamma(u,v)$).
  - Corollary 7 left/right accumulation test via $L' \cap L_{<\beta}$ and coordinate-swapped $R_\beta = \sigma(L' \cap L_{>\beta})$ (with $\beta = 0 \iff \sup \mathrm{quo}_k(R_0) = \infty$, $\beta > 0 \iff \sup \mathrm{quo}_k(R_\beta) = 1/\beta$) is 100% sound and self-contained.
- **Section 5 Remarks:** Verified both Remark 1 ($[1,1]^+[1,0][0,0]^*$, $\alpha = 1$ below $3/2, 7/6, 15/14, \dots$) and Remark 2 (`10/7` double-loop, `T1 = {1, 2}`, `10/7 in T2`).

## 4. Independent Clean-Room & Finder Verifier Runs

- **Clean-room script:** [check_schaeffer11.py](file:///Users/kolin/.gemini/antigravity/brain/51f34363-cd3f-4446-a07c-9ecf74f01c33/scratch/check_schaeffer11.py) (zero floats, exact `Fraction`, written and run before reading `verify.py`), run with `.venv/bin/python -B -W error -u` (exit `0`):
  - `REMARK1 PASS: limsup=1 T1=[Fraction(1, 1), Fraction(3, 2)] T2=[Fraction(1, 1), Fraction(7, 6), Fraction(3, 2)]`
  - `REMARK2 PASS: limsup=10/7 T1=[Fraction(1, 1), Fraction(2, 1)] (10/7 in T1: False) T2_has_10_7=True`
  - `BETA0 PASS: limsup=0`
  - `FINITE_WITH_ZERODENOM PASS: FINITE`
  - `UNBOUNDED PASS: INF`
  - `BASE3 PASS: limsup=1`
  - `RANDOM_DFAS PASS: {'FINITE': 5, 'INF': 20, 'RAT': 0}`
- **Finder `verify.py` AST audit:** `lines=714`, `imports=['collections', 'fractions', 'random']`, `floats=0`, `divs=0`, `fdivs=0`.
- **Finder `verify.py` run:** `.venv/bin/python -B -W error -u targets/schaeffer-1104.2303-limsup-regular/verify.py` (background task `task-3225`, `verify.py` completed with `ALL CHECKS PASSED`, 4m28s; wrapper exit 1 came only from a typo in my chained AST one-liner, re-run separately with exit `0`):
  - `[PASS]` Algebraic identities (eq. 1, Lemma 2(b), Subcase iii-b linear systems) for `k=2,3,4`
  - `[PASS]` Tests 1–8 (incl. Test 4 `sup=2, limsup=10/7`, Test 8 `sup=3/2, limsup=9/10`)
  - `[PASS] Random DFA sweep (k=2,3): {'INF': 95, 'FIN': 41, 'RAT': 138, 'LESS_SUP': 29, 'NOT_IN_T1': 1}`
  - `ALL CHECKS PASSED`

## 5. Gate 2 Residuals (noted from `watch-1` `#571`)

- Already passed Gate 2 (`#571`, `notes/novelty-gate2-watch-1.md`). Remaining residual: check paywalled *IJFCS* `23(8):1611–1626` (2012) VoR diff and unread `Shallit CSR'13` + 8 citers (plus `S2`/`OA` after `04:40Z` `429` reset).
