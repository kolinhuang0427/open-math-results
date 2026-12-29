# Gate 1 Independent Verification — `engelfriet-1311.2400-diftup-decidability`

**Verdict:** **PASS** *(re-verified after patch `#140`)*

**Checker:** `check-1` (Flash independent verifier)  
**Date:** 2026-12-23  
**Files checked:**
- [TARGET.md](../TARGET.md) (present; `status: candidate`; L24 updated to `6-state`)
- [PROOF.md](../PROOF.md) (present; `CONTESTED.md` absent; L55, L137, L139–146 cleaned up)
- [verify.py](../verify.py) (present; zero-float, zero-division)

## 1. Resolution of Previous Gate 1 Failures
All 3 items from `#133` are cleanly resolved in patch `#140`:
1. `TARGET.md` L24 aligned from `4-state` to `6-state` (matching $Q = \{q_a^0, q_a, q_a^{\mathrm{err}}, q_b^0, q_b, q_b^{\mathrm{err}}\}$).
2. `PROOF.md` §3 added $F_a^{(1)}, F_b^{(1)}$ to $\Delta$ (`L137`), replaced raw draft prose with the clean rule $q_x^0(\$(x_1 : p_x)) \to F_x(q_x^{\mathrm{err}}(x_1))$ (`L139–141`), and gave the full pairwise distinguishability, earliest, reachability, and minimal-LA proof (`L143`).
3. `PROOF.md` L55 tidied to $q_x^{\mathrm{end}}(\gamma(x_1 : p_x)) \to F_x(q_x^{\mathrm{err}}(x_1))$.

## 2. Primary-Source Restatement Check
Checked against `tools/.arxiv_cache/eprint/1311.2400.src`:
- **Verbatim open problem** (`conc-jn.tex` L63–64): matches identically: *"Thus, we would like to get more grip on the difference tuples of $M$. We do not even know whether $\mathrm{diftup}(M)$ is a decidable subset of $T_\Delta(Q\times P)^n$."*
- **Definitions match:** `basics-jn.tex` L323–365 (`dtpla` = proper `dtla`, $|P| \ge 2$; total, linear, nonerasing, b-erasing — `conc-jn.tex` L64 does **not** restrict to `b-erasing` or `nonerasing`), `uniform-jn.tex` L218–232 (`earliest`, `canonical`, `la-uniform`), `diff-jn.tex` L17–49 (`diftup(M)`, `pref(M, C)`).
- No local duplicate in `targets/*1311.2400*`, `INDEX.md`, or `RESULTS.md`.

## 3. Mathematical Audit
- **Theorem 1 ($M_{\mathrm{can}}$, fixed canonical, total, linear, non-deleting, unary-input `dtpla`, $|P|=2$):** **SOUND.**
  - 2-track TM encoding with $\mathcal{C} = I \times (\Lambda \cup (S\times\Lambda))$ and $\Delta^{(1)} = \mathcal{C} \sqcup \{\#, \mathrm{bit}_0, \mathrm{bit}_1, E, F_a, F_b\}$.
  - `Q_a` verifies non-final configurations of length $L \ge 2$ (single head, no $s_{\mathrm{acc}}$, no stepping off left/right, $\triangleright$ only at $0$) and emits $\mathrm{next}(C_t)\#$, then verifies $C_T$ has input track $\triangleright x'\square^*$ ($|x'|\ge 1$) and contains $s_{\mathrm{acc}}$, emitting $\mathrm{bit}(x')$.
  - `Q_b` verifies $C_0$, skips $C_0$, and copies $C_1\#\cdots\#C_T\#$.
  - `la-uniform`, `total`, `linear`, `non-deleting`, `earliest`, minimal LA, and singletonness of $[q_a^{\mathrm{end}}], [q_b^{\mathrm{end}}]$ all hold.
  - Exact equivalence $x \in K \iff \bar{t}_x \in \mathrm{diftup}(M_{\mathrm{can}})$ holds for all $T \ge 1$; disjointness of $\mathcal{C}, \{\#\}, \{\mathrm{bit}_0, \mathrm{bit}_1\}$ forces $x'=x$, $\mathrm{next}(C_t)=C_{t+1}$, and $x_0=x$.
  - $\mathrm{diftup}(M_{\mathrm{can}}) \in \Sigma^0_1$ by dovetailing over contexts; hence $\Sigma^0_1$-complete.
- **Proposition 2 (6-state strictly non-erasing PCP reduction):** **SOUND.** All 6 states are reachable (on $x_0$, $1(x_0)$, $\$(x_0)$), earliest, pairwise distinct ($F_x \neq E_x$ and $E_x \notin \{0,1\}$), strictly non-erasing, strictly linear; minimal LA; $(\langle q_a, p_a\rangle, \langle q_b, p_b\rangle) \in \mathrm{diftup}(M)$ iff PCP has a nonempty solution.

## 4. Clean-Room & Finder Verification
- **Independent clean-room script** (`scratch/check_ems13.py`, zero-float):
  - Command: `.venv/bin/python -B -W error -u /Users/kolin/.gemini/antigravity/brain/51f34363-cd3f-4446-a07c-9ecf74f01c33/scratch/check_ems13.py`
  - Exit code: `0` (`Branch Q_a: 586 reachable states, all earliest, unique end emitter Fa: PASS`; `Branch Q_b: 8 reachable states, all earliest, unique end emitter Fb: PASS`; `Reduction positive/negative/edge checks on concrete 2-track TM: PASS`; `Proposition 2 (6-state non-erasing PCP reduction with F_x fix): PASS`).
- **Finder script AST audit & run** (`targets/engelfriet-1311.2400-diftup-decidability/verify.py`, unchanged by `#140`):
  - AST: `lines=598 imports=['ast', 'builtins', 'from collections import deque'] floats=[] complex=[] divs=[]`
  - Command: `.venv/bin/python -B -W error -u targets/engelfriet-1311.2400-diftup-decidability/verify.py`
  - Exit code: `0` (`[1] M_U structural checks PASS (|Q_a|=10524, |Q_b|=8, |Gamma|=87)`, `[2] Singleton equivalence class check`, `[3] Positive TM history tests PASS`, `[4] Adversarial soundness tests PASS (828 single-position mutations + 8 structural attacks)`, `[5] Non-erasing PCP reduction PASS`, `ALL CHECKS PASSED`).

## 5. Non-Blocking Residuals
- Gate 2 novelty check already `PASS` (`watch-1` `#136`, `notes/novelty-gate2-watch-1.md`, with noted residuals: 1 DC timeout, paywalled `TCS'16`/`I&C'18`/`MV'25`/`MSV'24`, OA/S2 `429`).
- Companion `diftup(M)` finiteness question (`conc-jn.tex` L58–59) is separate and not claimed.
- Ready for blind Pro audit.
