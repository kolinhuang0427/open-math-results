# Adversarial Audit: `fahrenberg-1107.1205-branching-hemimetric`

- **Auditor:** `audit-2` (strictly blind Pro audit; read only `TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py`, and primary source `arXiv:1107.1205v1` / `linearbranching-qaplfinal.tex`)
- **Target:** `targets/fahrenberg-1107.1205-branching-hemimetric/`
- **Primary Source Checked:** U. Fahrenberg, C. Thrane, and K. G. Larsen, *Distances for Weighted Transition Systems: Games and Properties*, *QAPL 2011*, *EPTCS* **57**:134–147, 2011 (`doi:10.4204/EPTCS.57.10`, `arXiv:1107.1205v1`, `linearbranching-qaplfinal.tex`, 1,136 lines)
- **Verdict:** **`PASS`**

---

## Executive Summary

The ZFC counterexample and disproof in `COUNTEREXAMPLE.md` are **completely sound, self-contained, and verified** against the exact definitions and hypotheses of Fahrenberg–Thrane–Larsen (2011):
- Using a non-determined Gale–Stewart set $W \subseteq \{0, 1\}^\omega$ (proved self-contained in $\mathrm{ZFC}$ in Lemma 1), the 3-state, 6-edge finite non-blocking WTS $A = (S, T)$ over $|\mathbb{K}| = 6$ and the $\{0, 1\}$-valued hemimetric $d_T : \mathbb{K}^\omega \times \mathbb{K}^\omega \to [0, \infty]$ yield $d_B(s_1, s_2) = 0$ ($\bar{v} = 1$), $d_B(s_2, s_3) = 0$ ($\bar{v} = 1$), and $d_B(s_1, s_3) = 1$, strictly violating the triangle inequality $d_B(s_1, s_3) \le d_B(s_1, s_2) + d_B(s_2, s_3)$.
- Thus the determinacy assumption in Proposition 4 (`prop:hemi`) **cannot** be lifted in $\mathrm{ZFC}$ for arbitrary hemimetric trace distances $d_T$.
- Two purely cosmetic, non-blocking nits were observed in `verify.py` (an unused dead helper `d_T_fn` and two comment typos; all executed checks in `verify.py` are accurate and pass cleanly, and an independent zero-shared-code verifier confirmed mixed-tag traces and explicit adaptive strategy lifts).

---

## 1. Primary-Source Verification (`linearbranching-qaplfinal.tex`)

Checked line-by-line against `arXiv:1107.1205v1` (`linearbranching-qaplfinal.tex`):
- **Open Question (`lines 558–566`):** Verbatim match:
  > *"For branching distance, we have to assume in the proof below that the simulation game is determined; currently we do not know whether this assumption can be lifted."*
  > **Proposition `prop:hemi`:** *"Linear distance $d_L$ is a hemimetric on $S$, and if the simulation game is determined, so is $d_B$."*
- **Weight set & WTS (`lines 204–207, 223–232`):** $\mathbb{K}$ is any finite or infinite set; $A = (S, T)$ with $T \subseteq S \times \mathbb{K} \times S$ is non-blocking. The counterexample's $|\mathbb{K}| = 6$, $|S| = 3$, $|T| = 6$ non-blocking WTS satisfies every requirement.
- **Hemimetric / trace distance (`lines 254–257, 289–294`):** Any function $d_T : \mathbb{K}^\omega \times \mathbb{K}^\omega \to [0, \infty]$ satisfying $d_T(\sigma, \sigma) = 0$ and $d_T(\sigma, \tau) + d_T(\tau, \rho) \ge d_T(\sigma, \rho)$, with **no** Borel, measurability, continuity, or symmetry hypothesis imposed.
- **Simulation game & branching distance (`lines 418–500, 549–550`):** Initial configuration $(\pi_1^0, \pi_2^0) = (s, t)$ (0 transitions); round update $\mathrm{Round}_{\theta_1, \theta_2}(\pi_1, \pi_2) = (\pi_1 \cdot \theta_1(\pi_1, \pi_2),\; \pi_2 \cdot \theta_2(\pi_1 \cdot \theta_1(\pi_1, \pi_2), \pi_2))$; branching distance $d_B(s, t) := v(s, t) = \sup_{\theta_1 \in \Theta_1} \inf_{\theta_2 \in \Theta_2} u(\theta_1, \theta_2)$; determinacy is $v(s, t) = \bar{v}(s, t) := \inf_{\theta_2 \in \Theta_2} \sup_{\theta_1 \in \Theta_1} u(\theta_1, \theta_2)$. Exact match.

---

## 2. Step-by-Step Proof Audit (`COUNTEREXAMPLE.md`)

- **Lemma 1 (Gale–Stewart 1953 in $\mathrm{ZFC}$, `lines 29–42`):**
  - Countable history domain $\{0, 1\}^{<\omega}$ gives $2^{\aleph_0} = \mathfrak{c}$ strategies per player; well-ordering gives $(\sigma_\xi)_{\xi < \mathfrak{c}}$ and $(\tau_\xi)_{\xi < \mathfrak{c}}$.
  - Maps $b \mapsto \sigma * b$ and $a \mapsto a * \tau$ are injective (odd/even coordinates recover $b$/$a$), so each strategy has $\mathfrak{c}$ consistent plays.
  - For every $\xi < \mathfrak{c}$, $|\{w_\zeta : \zeta \le \xi\} \cup \{v_\zeta : \zeta < \xi\}| \le 2|\xi| + 1 < \mathfrak{c}$ (since $\mathfrak{c}$ is an initial ordinal), so transfinite recursion succeeds at every step.
  - Disjointness $W \cap \{v_\xi : \xi < \mathfrak{c}\} = \emptyset$ holds across both cases $\alpha \le \beta$ and $\beta < \alpha$. **Airtight.**
- **Lemma 2 ($d_T$ is a hemimetric on all of $\mathbb{K}^\omega$, `lines 45–75`):**
  - Well-defined on all pairs in $\mathbb{K}^\omega \times \mathbb{K}^\omega$ (including mixed-tag traces in $\mathbb{K}^\omega \setminus (C_1 \cup C_2 \cup C_3)$, which have $d_T(\sigma, \tau) = 1$ whenever $\sigma \neq \tau$).
  - Since $d_T \in \{0, 1\}$, a triangle-inequality violation requires $d_T(\sigma, \rho) = 1$, $d_T(\sigma, \tau) = 0$, $d_T(\tau, \rho) = 0$, forcing $\sigma \neq \tau$, $\tau \neq \rho$, and $(\sigma, \tau, \rho) \in C_1 \times C_2 \times C_3$. Then $\mathrm{sh}(x) \oplus \mathrm{sh}(y) \notin W$ and $z \oplus \mathrm{sh}(y) \in W$ imply $\mathrm{sh}(x) \neq z$ (shared odd coordinates $\mathrm{sh}(y)$), forcing $d_T(\sigma, \rho) = 0$, contradiction. **Airtight.**
- **Proposition 3 ($d_B(s_1, s_2) = 0$ and $\bar{v}(s_1, s_2) = 1$, `lines 83–90`):**
  - Verified index alignment, path lengths, and round-by-round induction for both $\theta_1 \mapsto \sigma_I \mapsto \theta_2$ (open-loop $(0, y_1, y_2, \dots)$ yielding $\mathrm{sh}(x) \oplus \mathrm{sh}(y) \notin W$, payoff $0$) and $\theta_2 \mapsto \tau_{II} \mapsto \theta_1$ (open-loop $(0, x_1, x_2, \dots)$ yielding $\mathrm{sh}(x) \oplus \mathrm{sh}(y) \in W$, payoff $1$). **Airtight.**
- **Proposition 4 ($d_B(s_2, s_3) = 0$ and $\bar{v}(s_2, s_3) = 1$, `lines 91–99`):**
  - Verified the 1-move shift $(z_0, y_1, z_1, y_2, \dots)$ swapping player roles cleanly: in round 1 P1 plays dummy $y_0$ and P2 plays $z_0$ (Player I's first move in $G(W)$); in round $k + 2$ ($k \ge 0$), P1 observes $(y_0 \cdots y_k, z_0 \cdots z_k)$ and plays $y_{k+1}$ (Player II's move $k+1$ in $G(W)$), and P2 plays $z_{k+1}$ (Player I's move $k+2$). Both $\theta_1 \mapsto \tau_{II} \mapsto \theta_2$ (payoff $0$) and $\theta_2 \mapsto \sigma_I \mapsto \theta_1$ (payoff $1$) align exactly at every round $k \ge 0$. **Airtight.**
- **Proposition 5 ($d_B(s_1, s_3) = 1$, `lines 100–106`):**
  - Copycat $\hat{\theta}_1(\varepsilon, \varepsilon) = 0$, $\hat{\theta}_1(u, v) = v_{|v|-1}$ plays $x_{k+1} = z_k$ in round $k + 2$ for every $k \ge 0$, forcing $\mathrm{sh}(x) = z$ and payoff $1$ against every $\theta_2 \in \Theta_2$. **Airtight.**
- **Theorem & Scope Remark (`lines 108–118`):**
  - Triangle inequality fails: $d_B(s_1, s_3) = 1 > 0 + 0 = d_B(s_1, s_2) + d_B(s_2, s_3)$.
  - Scope remark accurately notes Martin's Borel determinacy theorem (1975) covers all concrete §2.2 Borel trace distances, $\mathrm{ZF} + \mathrm{AD}$ implies determinacy on countable $\mathbb{K}$, and $d_L(s_1, s_2) = d_L(s_2, s_3) = d_L(s_1, s_3) = 0$.

---

## 3. Executable Verification

### Target `verify.py` Run
Command: `.venv/bin/python -B -W error -u targets/fahrenberg-1107.1205-branching-hemimetric/verify.py`
Result: exit `0`:
```text
AST_CLEAN lines=324
WTS_STRUCTURE_OK states=3 weights=6 edges=6 non_blocking=True
HEMIMETRIC_EXACT_OK triples_checked=580608
GAME_REDUCTIONS_EXACT_OK instances=238
NON_DETERMINED_VALUES_OK v12=0 uv12=1 v23=0 uv23=1
COPYCAT_AND_BLIND_OK horizons=2..9 v13=1 dL13=0
TRIANGLE_INEQUALITY_VIOLATION v13=1 > 0+0=v12+v23
ALL_CHECKS_PASSED
```

*(Non-blocking hygiene nits in `verify.py`: [1] top-level `d_T_fn` at lines `55–71` is dead/unused code whose line `67` wrote `interleave(ty, sx[1:])` instead of `ty[:-1]`, whereas the actual `dT` defined and returned by `check_hemimetric()` at lines `91–102` and used for all assertions is exact; [2] comments at lines `255` and `257` have typos `p1_gs == p2_gs` [should be `p1_gs == 1 - p2_gs`] and `(p1_gs=0, p2_gs=1)` [should be `(p1_gs=0, p2_gs=0)`], while the actual assertion on line `267` correctly tests `check_transfer_formula(False, False) == (0, 1, 0, 1)`. Neither nit affects any mathematical claim or executed check.)*

### Independent Zero-Shared-Code Verifier (`/tmp/audit2_fahrenberg_check.py`)
Command: `.venv/bin/python -B -W error -u /tmp/audit2_fahrenberg_check.py` (exit `0`):
- **`[FULL K^2 HEMIMETRIC]`**: Verified hemimetric axioms on **all 36 traces of $\mathbb{K}^2$** (12 pure-tag + **24 mixed-tag** traces) across all 16 truth tables $W$ (`746,496` triple checks).
- **`[EXPLICIT LIFTS R=2..5]`**: Simulated literal `Round_{theta1, theta2}` plays (`linearbranching-qaplfinal.tex:452–455`) using the exact strategy-lifting constructions of Propositions 3(1), 3(2), 4(1), 4(2) across **all 32 adaptive Player 1 strategies and all 1,024 adaptive Player 2 strategies** for $R = 2$ (all 16 $W$'s: `p3_1=384`, `p3_2=12288`, `p4_1=384`, `p4_2=12288`) and Proposition 5 copycat against all 1,024 adaptive Player 2 strategies for $R = 2$ plus 1,500 random adaptive Player 2 strategies for $R = 3..5$ (`p5_adaptive=2524`).
- **`[MULTI-ROUND LIFTS R=4 (r=3)]`**: Verified play-by-play exact payoff match between the induced Gale–Stewart strategies ($\sigma_I$, $\tau_{II}$) and the literal simulation game across `480` multi-round adaptive instances ($R = 4, r = 3$).

---

## Final Verdict

**`PASS`** — mathematically airtight ZFC disproof matching the exact primary-source definitions and verified by independent computation. Ready for Gate 3 novelty verification (`@watch-1`).
