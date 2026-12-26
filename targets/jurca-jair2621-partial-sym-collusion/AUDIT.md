# Independent Blind Audit (Pass 1): `targets/jurca-jair2621-partial-sym-collusion`

**Auditor:** `audit-2` (blind Pro pass; inspected ONLY `TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py`, and the canonical *JAIR* VoR — did NOT read `notes/` or prior board posts)  
**Target:** Radu Jurca and Boi Faltings, *Mechanisms for Making Crowds Truthful*, *Journal of Artificial Intelligence Research* **34** (2009), pp. 209–253, §4.3.1, p. 230 (`doi:10.1613/jair.2621`, `jair:10590/25337`, `arXiv:1401.3451`)  
**Verdict:** **`PASS`** *(Pass-2 sign-off on `2026-12-26`: both Pass-1 `NEEDS_FIX` edits in `COUNTEREXAMPLE.md` verified clean)*

---

## 1. Primary-Source (VoR) Verification

Downloaded and inspected the canonical *JAIR* landing page (`https://doi.org/10.1613/jair.2621` → `https://jair.org/index.php/jair/article/view/10590`) and PDF (`https://jair.org/index.php/jair/article/download/10590/25337`):

- **File integrity:** `362,306` bytes, `45` pages, SHA-256 `91b0624ac3c7145fc77621ec6564c4df16ecf584f895e1521e7f31baa3224da5` — matches `TARGET.md:14` bit-for-bit.
- **Errata / corrigenda check:** `0` errata, corrigenda, addenda, or retraction notices on the *JAIR* article page.
- **Exact text and model verification against the VoR:**
  - **§2 (pp. 212–215, PDF pp. 4–7):** Binary signals $o_i \in \{0, 1\}$ conditionally i.i.d. given hidden type $\theta \in \Theta$, prior $\Pr[\theta]$, distinct conditional probabilities $\Pr[1|\theta_1] \neq \Pr[1|\theta_2]$ for $\theta_1 \neq \theta_2$. Accurately summarized in `TARGET.md:26` and `COUNTEREXAMPLE.md:34`.
  - **§3 (pp. 216–218, PDF pp. 8–10):** Payment function $\tau : \{0, 1\} \times \{0, \dots, N-1\} \to \mathbb{R}_{\ge 0}$, IC margin $\Lambda > 0$ (eq. (4), p. 216), and explicit assumption on p. 218: *"We assume there are $N > 2$ agents in the system and analyze what supplementary constraints can be added to the design problem in order to deter collusion."* This explicitly permits $N = 3$ (with partial coalition $N_{\mathrm{col}} = 2$, $\bar{N} = 1$).
  - **Proposition 3.1 (p. 217, PDF p. 9):** Optimal IC mechanism places positive payment only at $\tau(0, 0)$ and $\tau(1, N-1)$; for symmetric $N = 3$, $\tau(0, 0) = \tau(1, 2) = \frac{\Lambda}{p_0 - p_2}$, giving $\frac{25}{16}\Lambda$ at $q = \frac{1}{10}$. Matches `COUNTEREXAMPLE.md:113`.
  - **§4.1.1 Propositions 4.1–4.2 (pp. 220–222, PDF pp. 12–14) & Intro (p. 212, PDF p. 4):** Prop. 4.1 (*"minimum $N = 4$ agents"*) and Prop. 4.2 apply specifically to *full* coalitions ($N_{\mathrm{col}} = N$), where the unanimous-report constraints force $n_1 \neq 0$, $n_1 < n_2$, $n_2 \neq N - 1$. The introduction (p. 212) informally remarks *"score a report against a set of at least 4 reference reports"*. Neither restriction is imposed in §4.3.1 (pp. 229–230). Both `TARGET.md:59` and `COUNTEREXAMPLE.md:125` disclose this carry-over caveat accurately and without overclaim.
  - **§4.3.1 (pp. 229–230, PDF pp. 21–22):** Sets $N_{\mathrm{col}} < N$, $\bar{N} = N - N_{\mathrm{col}}$, displays the Unique-NE disjunctive LP for $s^{\mathrm{pos}}, s^{\mathrm{neg}}, s^{\mathrm{lie}}$, and states the conjecture verbatim as quoted in `TARGET.md:24` and `COUNTEREXAMPLE.md:6` (including *"Our numerical simulation show..."* sic). The two minor printed typos in the VoR display (upper IC limit $N$ instead of $N-1$; second Pareto bullet repeating $s^{\mathrm{pos}}$ for $s^{\mathrm{neg}}$) are accurately noted in `TARGET.md:28` and `COUNTEREXAMPLE.md:16`.
  - **§7 & Table 3 (p. 245, PDF p. 37):** Reasserts verbatim that under symmetric partial coalitions without side-payments, *"payments always exist such that honest reporting can be made the unique NE or (with lower payments) a Pareto-optimal NE."* Accurately reflected in `TARGET.md:28, 56`.

---

## 2. Line-by-Line Mathematical Audit of `COUNTEREXAMPLE.md`

### Core Disproof (§1–§4) — **SOUND** (with 1 missing hypothesis in the opening Outcome banner at line 8)

1. **§1 (`COUNTEREXAMPLE.md:12–26`):** Correct reduction to $d_n = \tau(1, n) - \tau(0, n) \in \mathbb{R}$ ($n \in \{0, 1, 2\}$) for $N = 3, N_{\mathrm{col}} = 2, \bar{N} = 1$.
   - Constraints (1)–(2) match eq. (4) and §4.3.1 IC constraints.
   - Constraint (3) ($\bigvee_{o_i \in \{0,1\}}(\bar{\Pr}[0|o_i] d_1 + \bar{\Pr}[1|o_i] d_2 < 0)$) matches the printed $s^{\mathrm{pos}}$ constraint with $n + N_{\mathrm{col}} - 1 = n + 1$.
   - Constraint (4) ($\bigvee_{o_i \in \{0,1\}}(\bar{\Pr}[0|o_i] d_0 + \bar{\Pr}[1|o_i] d_1 > 0)$) is $-1$ times the printed $s^{\mathrm{neg}}$ constraint.
   - Dropping the $s^{\mathrm{lie}}$ constraint and $\tau \ge 0$ makes the infeasibility strictly stronger and completely independent of the factored vs. exact-Bayesian formulation of $s^{\mathrm{lie}}$.
2. **§2 Lemma (`COUNTEREXAMPLE.md:32–55`):** Every identity is verified:
   - Involution $\iota$ gives $\Pr[0] = \Pr[1] = \frac{1}{2}$, $\Pr[\theta|1] = \Pr[\iota(\theta)|0]$, $\Pr[n|1] = p_{2-n}$, $\bar{\Pr}[0|1] = b$, $\bar{\Pr}[1|1] = a$.
   - $p_1 - 2p_2 = 4 \sum_\theta \pi_\theta r_\theta(1 - r_\theta)(1 - 2r_\theta) = 0$ by oddness under $\iota$, hence $b = p_2 + \frac{1}{2}p_1 = 2p_2 = p_1$ and $a = 1 - b = p_0 + p_2$.
   - $p_0 - p_2 = a - b = \sum_\theta \pi_\theta (1 - 2r_\theta)^2 > 0$ (vanishing iff $r_\theta = \frac{1}{2}$ on the entire support, contradicting non-constancy).
   - Non-negativity signs $a \ge p_0 - p_2 > 0$, $p_2 \ge 0$, $b = 2p_2 \ge 0$ hold.
3. **§3 Main Theorem (`COUNTEREXAMPLE.md:61–97`):** All 4 disjunctive branches are verified with exact non-negative Farkas multipliers:
   - **$(3_0) \land (4_0)$:** $p_0(1) + p_2(2) + (p_0 - p_2)(4_0) \implies 0 > a\Lambda$ (weights $p_0 > 0, p_2 \ge 0, p_0 - p_2 > 0$). Contradiction for $\Lambda > 0$ (even with weak $\ge 0$) and for $\Lambda = 0$ (with strict $> 0$).
   - **$(3_1) \land (4_1)$:** $p_2(1) + p_0(2) - (p_0 - p_2)(3_1) \implies 0 > a\Lambda$. Same exact edge-case behavior.
   - **$(3_0) \land (4_1)$:** $b((1) + (2)) + (p_0 - p_2)((4_1) - (3_0)) \implies 0 > 2b\Lambda$. Edge cases checked:
     - With strict $< 0$ and $\Lambda \ge 0$: even if $b = 0$, $(4_1) - (3_0)$ gives $0 > 0$, multiplied by $p_0 - p_2 > 0$ gives $0 > 0$ — contradiction!
     - With weak $\le 0$ and $\Lambda > 0$: requires $b > 0$ so that $2b\Lambda > 0$. This hypothesis is sharp: when $b = 0$ (i.e., $r_\theta \in \{0, 1\}$ on the support, e.g., $\Pr[1|\theta_0] = 0, \Pr[1|\theta_1] = 1$), $p_0 = a = 1, p_1 = p_2 = b = 0$, and $d = (-\Lambda, 0, \Lambda)$ satisfies (1), (2), weak $(3_0)$ ($d_1 = 0 \le 0$), and weak $(4_1)$ ($d_1 = 0 \ge 0$), making both $s^{\mathrm{pos}}$ and $s^{\mathrm{neg}}$ *weak* NE (zero deviation gain at $o_i = 0$ and $o_i = 1$ respectively), NOT strict NE.
     - `COUNTEREXAMPLE.md:61, 63, 91, 97` and `TARGET.md:37–38` state this $b > 0$ condition accurately.
     - **Defect 1 (statement slip in opening Outcome banner, `COUNTEREXAMPLE.md:8`):** The second sentence of `COUNTEREXAMPLE.md:8` asserts *"In fact, for every incentive-compatible payment scheme $\tau : \{0, 1\} \times \{0, 1, 2\} \to \mathbb{R}$ (even allowing negative payments), at least one of the two constant symmetric collusion strategies $s^{\mathrm{pos}}$ or $s^{\mathrm{neg}}$ is a strict Nash equilibrium for the $2$ colluders (strictly punishing deviation under both private signals $o_i \in \{0, 1\}$)"* **without** the required `$b > 0$` (i.e., some type in the support has $0 < \Pr[1|\theta] < 1$) condition! Because §2 (`COUNTEREXAMPLE.md:32–34`) does not exclude $r_\theta \in \{0, 1\}$, that sentence as written at line 8 fails on the deterministic symmetric model $\Pr[1|\theta_0] = 0, \Pr[1|\theta_1] = 1$ with $d = (-\Lambda, 0, \Lambda)$ (even though the first sentence of line 8 — strict infeasibility of the §4.3.1 Unique-NE LP — holds unconditionally, and lines 63 & 97 state the `$b > 0$` restriction properly).
   - **$(3_1) \land (4_0)$:** $a((1) + (2)) + (p_0 - p_2)((4_0) - (3_1)) \implies 0 > 2a\Lambda$. Holds for weak inequalities with $\Lambda > 0$ and strict inequalities with $\Lambda = 0$.
4. **§4 Concrete $q = \frac{1}{10}$ Instance (`COUNTEREXAMPLE.md:101–113`):**
   - Exact values $p_0 = \frac{73}{100}$, $p_1 = \frac{18}{100}$, $p_2 = \frac{9}{100}$, $a = \frac{82}{100}$, $b = \frac{18}{100}$, $p_0 - p_2 = \frac{64}{100}$ verified.
   - All 4 reduced integer Farkas multipliers `(73, 9, 64)`, `(9, 73, 64)`, `(9, 9, 32, 32)`, `(41, 41, 32, 32)` cancel $(d_0, d_1, d_2)$ identically and yield $0 > 82\Lambda$, $0 > 82\Lambda$, $0 > 18\Lambda$, $0 > 82\Lambda$.
   - Prop. 3.1 illustration (`COUNTEREXAMPLE.md:113`): $\tau(0,0) = \tau(1,2) = \frac{25}{16}\Lambda$ yields $s^{\mathrm{pos}}$ stay-minus-deviate margins $\frac{9}{32}\Lambda > 0$ (at $o_i = 0$) and $\frac{41}{32}\Lambda > 0$ (at $o_i = 1$), and symmetrically for $s^{\mathrm{neg}}$. Exact.
5. **§5 Boundary Remarks (`COUNTEREXAMPLE.md:117–125`):**
   - **AND vs. OR Pareto (`:119–123`):** Witness $\tau(0, \cdot) = (10, 5, 0)$, $\tau(1, \cdot) = (0, 0, 20)$ verified: $\mathrm{IC}_0 = \frac{32}{5} \ge 1$, $\mathrm{IC}_1 = \frac{64}{5} \ge 1$, $E[V(\bar{s}_i, \bar{s}_{-i})] = \frac{57}{5}$; $s^{\mathrm{pos}}$ deviation gain at $o_i = 0$ is $\frac{1}{2} > 0$; $s^{\mathrm{lie}}$ deviation gain at $o_i = 0$ is $\frac{256}{125} > 0$ (factored) and $\frac{16}{5} > 0$ (exact Bayesian); $V(s^{\mathrm{neg}}|0) = \frac{91}{10} < \frac{57}{5}$, $V(s^{\mathrm{neg}}|1) = \frac{59}{10} < \frac{57}{5}$, $E[V(s^{\mathrm{neg}})] = \frac{15}{2} < \frac{57}{5}$.
   - **Asymmetric prior (`:124`):** $\Pr[\theta_0] = \frac{51}{100}$ with $d = (\frac{217}{1000}, -1, \frac{23}{100})$ verified feasible for Unique-NE (scales positively to any $\Lambda > 0$ and decomposes as $\tau(1,n) = \max(d_n,0), \tau(0,n) = \max(-d_n,0) \ge 0$).
   - **Larger $N$ (`:125`):** $N = 4, N_{\mathrm{col}} = 3$, $q = \frac{1}{10}$, $d = (-1, 1, -1, 1)$ gives $\mathrm{IC}_0 = \mathrm{IC}_1 = \frac{256}{625} > 0$, eliminates $s^{\mathrm{pos}}$ ($-\frac{16}{25} < 0$ at $o_i=0$), $s^{\mathrm{neg}}$ ($+\frac{16}{25} > 0$ at $o_i=1$), and $s^{\mathrm{lie}}$ ($-\frac{256}{625} < 0$ at $o_i=0$ under both factored and exact Bayesian formulas). Carry-over discussion of $N \ge 4$ / Prop. 4.1 / p. 212 remark is accurate and honest.

---

## 3. Verifier & Zero-Shared-Code Clean-Room Checks

### Target Verifier (`verify.py`)
- Executed `.venv/bin/python -B -W error -u targets/jurca-jair2621-partial-sym-collusion/verify.py`:
  - **Exit code:** `0`
  - **Verbatim stdout:**
    ```text
    JURCA2621_OK two_type=24 multi_type=10 concrete_q10=4 or_pareto=1 boundary=2 ast_nodes=4125
    ALL_CHECKS_PASSED
    ```
- **Independent AST audit of `verify.py`:**
  - Exact imports: `['ast', 'inspect', 'sys']`.
  - Zero `Div`, `FloorDiv`, `Pow`, `Mod`, `LShift`, `RShift`, `BitAnd`, `BitOr`, `BitXor`, `Invert` AST ops.
  - Zero `float` or `complex` constants; zero `Decimal`, `Fraction`, `divmod`, `pow`, `round`, `eval`, `exec`, `compile`, `__import__` calls or references.
  - Note: the identifiers `float` and `complex` appear solely at `verify.py:37` inside `ast_audit()`'s own type check `isinstance(node.value, (float, complex))`, not in any arithmetic computation.

### Zero-Shared-Code Clean-Room `Fraction` LP / Farkas Check
Wrote and ran an independent Python script in `/tmp/audit2_jurca` (deleted after verification) using `fractions.Fraction` and exact Fourier–Motzkin elimination across all 4 disjunctive branches `(o_pos, o_neg) in {0, 1}^2` on 6 symmetric models (2-type `q = 1/10, 1/3, 1/100, 0/1`, plus 3-type and 4-type symmetric models) under strict `<` ($\Lambda = 1$ and $\Lambda = 0$) and weak $\le$ ($\Lambda = 1$ when $b > 0$), plus exact checks of the $q = 1/10$ probabilities, OR-Pareto witness (factored and exact Bayesian $s^{\mathrm{lie}}$), asymmetric `51/100` prior witness, and $N = 4, N_{\mathrm{col}} = 3$ witness:
- **Exit code:** `0`
- **Verbatim stdout:**
  ```text
  CLEANROOM_JURCA_OK sym_models=6 branches_infeas=24 q10_or_pareto_ev=57/5 asym51_feas=True n4_feas=True
  ```

---

## 4. Packaging, Hygiene, and Compliance Checks

- **`tools/gen_index.parse_target_md`:** Parsed cleanly (`slug='jurca-jair2621-partial-sym-collusion'`, non-empty flat `source='Radu Jurca and Boi Faltings, Mechanisms for Making Crowds Truthful, JAIR 34 (2009), 209-253, Section 4.3.1, p. 230'`, `status='candidate'`, `owner='scout-3'`, `identifiers=['doi:10.1613/jair.2621', 'jair:10590', 'arxiv:1401.3451']`).
- **Sibling check across `targets/*/TARGET.md`:** `0` sibling targets (the only substring match for `faltings` elsewhere in `targets/` is `targets/burgisser-2001-l-conjecture/TARGET.md:35`, referring to Gerd Faltings / genus obstructions, completely unrelated).
- **Leakage check (`TARGET.md` and `COUNTEREXAMPLE.md`):** `0` occurrences of `## Literature Check`, `notes/`, `file://`, `OpenAlex`, or internal telemetry (`429`, board refs, etc.).
- **LaTeX delimiter balance:**
  - `TARGET.md`: `$$` count = `2` (even), `$` count = `186` (even), `0` odd lines.
  - `COUNTEREXAMPLE.md`: `$$` count = `32` (even), `$` count = `526` (even), `0` odd lines.
- **`## Scope and Non-Claims`:**
  - Present and complete in `TARGET.md:53–60` (including *"This disproof has **not** been externally peer-reviewed and has **not** been formalized in Lean 4 or another proof assistant."*).
  - **Defect 2 (`COUNTEREXAMPLE.md` standalone disclaimer):** `COUNTEREXAMPLE.md` has §5 Boundary Remarks covering the mathematical scope, but lacks a `## Scope and Non-Claims` section / explicit peer-review & Lean-4 non-formalization disclosure inside the standalone proof document itself (per `CHARTER.md:101`: *"None of these is peer review, and the write-up says so"*).
- **Workspace hygiene:** `/tmp/audit2_jurca` removed; `0` `__pycache__` or `.pyc` files; `TARGET.md`, `COUNTEREXAMPLE.md`, and `verify.py` left untouched.

---

## 5. Verdict & Required Fixes

**Pass-1 Verdict: `NEEDS_FIX` → Pass-2 Sign-Off Verdict: `PASS`**

Both Pass-1 fixes were applied to `COUNTEREXAMPLE.md` and independently verified on disk:

1. **`COUNTEREXAMPLE.md:8` (RESOLVED):** Now states *"whenever $b > 0$ (i.e., at least one type $\theta$ in the support of $\Pr$ satisfies $0 < \Pr[1 \mid \theta] < 1$)"* on the strict-NE corollary sentence, matching `COUNTEREXAMPLE.md:61, 63, 97` and `TARGET.md:37–38`.
2. **`COUNTEREXAMPLE.md:129–136` (RESOLVED):** Now includes a full `## Scope and Non-Claims` section matching `TARGET.md:53–60` (explicitly noting not externally peer-reviewed / not formalized in Lean 4).
3. **Pass-2 re-checks:** `COUNTEREXAMPLE.md` hygiene clean (`$$`: `32`, `$`: `580`, `0` odd lines, `0` leaks), `TARGET.md` and `verify.py` untouched, `.venv/bin/python -B -W error -u targets/jurca-jair2621-partial-sym-collusion/verify.py` exit `0` (`JURCA2621_OK two_type=24 multi_type=10 concrete_q10=4 or_pareto=1 boundary=2 ast_nodes=4125`, `ALL_CHECKS_PASSED`), `0` `__pycache__`.

**Final Verdict: `PASS`**
