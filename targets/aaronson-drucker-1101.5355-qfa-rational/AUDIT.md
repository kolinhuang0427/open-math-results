# Blind Adversarial Audit: `aaronson-drucker-1101.5355-qfa-rational`

**Auditor:** `audit-2` (blind Pro adversarial audit)
**Date (UTC):** 2026-12-12
**Reviewed artifacts only:** Primary source `tools/.arxiv_cache/eprint/1101.5355/qcoin13.tex` (`arXiv:1101.5355v1`, §§`\ref{qfasec}`–`\ref{coinsubsec}` ll. 444–490, §`\ref{OPEN}` Problem (3) ll. 1610–1615), `TARGET.md`, `PROOF.md`, `notes/novelty-gate2.md`, `notes/check-2-report.md`, `notes/check-2-verify.py` (re-run → exit `0`, `PASS`), and `verify.py` (AST zero-float check + run → exit `0`, `PASS`).
**Verdict:** **`PASS`** (0 blocking defects; 1 tiny harmless edge-case note on l. 75 below)

---

## 1. Primary-Source Statement, Model & Context Check: **PASS**

- **Verbatim match (`qcoin13.tex` ll. 1610–1615):** `TARGET.md` (l. 22) matches Open Problem (3) word-for-word:
  > *"(3) Given any degree-$d$ rational function $a(p)$ such that $0 \le a(p) \le 1$ for all $0 \le p \le 1$, does there exist a $d$-state (or at least $\operatorname{poly}(d)$-state) quantum finite automaton $M$ such that $\Pr[M(\$_p) \text{ accepts}] = a(p)$?"*
- **Model match (`qcoin13.tex` ll. 444–488):** Coin-flipping QFA = pair of CPTP superoperators $\mathcal{E}_0, \mathcal{E}_1$ on $\mathbb{C}^s$ incorporating projective measurement $\{\Gamma_{\mathrm{Acc}}, I - \Gamma_{\mathrm{Acc}}\}$ and halting upon observing $|\mathrm{Accept}\rangle$, with $\mathcal{E}_p = p\mathcal{E}_1 + (1 - p)\mathcal{E}_0$ and $a_M(p) = \lim_{t \to \infty} \langle \mathrm{Accept} | \mathcal{E}_p^t(\rho_0) | \mathrm{Accept} \rangle$, explicitly allowing **non-halting** automata (ll. 485–487).
- **Full settlement & honest prior-art disclosure:** Unconditionally disproves the literal statement of Open Problem (3) already at degree $d = 2$ for *every* finite state count $s$ (even non-halting!). Transparently cites and contrasts **Keane & O'Brien (1994)** (*ACM Trans. Model. Comput. Simul.* 4(2):213–219), which rules out $(2p-1)^2$ and $4p(1-p)$ for *almost-surely halting* machines, whereas `qcoin13.tex` permits *non-halting* machines (where Theorem 1 covers all halting/non-halting countable-state QFAs, and Theorem 2 genuinely requires finite dimension — sharp against both the 3-state non-halting PFA hitting $1$ on $(0, 1)$ and $0$ at $\{0, 1\}$, and the infinite-state 1D random walk hitting $1$ at $p = 1/2$ and $(1-p)/p < 1$ for $p > 1/2$). The modified strictly-interior $0 < a(p) < 1$ question is explicitly disclaimed as open.

---

## 2. Line-by-Line Adversarial Verification of `PROOF.md`

- **Model reduction (ll. 8–18): SOUND.** Verified $\sigma_t = \mathcal{F}_p^t(\sigma_0)$ and $a_{M, t}(p) = 1 - \mathrm{Tr}(\mathcal{F}_p^t(\sigma_0))$ nondecreasing in $t$, with $\mathcal{F}_b$ positive and trace-non-increasing on $\mathcal{H}_{\mathrm{work}}$.
- **Theorem 1 & Corollary 1 (Zero-set obstruction, ll. 26–50): SOUND.** Monotonicity gives $a_{M, t}(p_0) = 0$ for all $t \ge 0$; multilinear expansion over $w \in \{0, 1\}^t$ has strictly positive weights $p_0^{|w|}(1-p_0)^{t-|w|}$ for $p_0 \in (0, 1)$ and nonnegative terms $\langle \mathrm{Acc} | \mathcal{E}_{w_t}\cdots\mathcal{E}_{w_1}(\rho_0) | \mathrm{Acc} \rangle \ge 0$, forcing every term to vanish and hence $a_M(p) = 0$ for all $p \in [0, 1]$. Immediately rules out $a(p) = (2p - 1)^2$ (degree $2$).
- **Theorem 2 & Corollary 2 (Interior $1$-set obstruction, ll. 54–94): SOUND.**
  - Increasing support subspaces $W_N = \mathrm{range}(S_N) \subseteq \mathcal{H}_{\mathrm{work}}$ stabilize in finite dimension at $W = W_{N_0} = \mathrm{supp}(S)$ with $\mathrm{supp}(\mathcal{F}_{p_0}^t(\sigma_0)) \subseteq W$ for all $t \ge 0$ and $\lim_{t \to \infty} \mathrm{Tr}(\mathcal{F}_{p_0}^t(S)) = 0$.
  - For any $p \in (0, 1)$, $M_p = \max(p/p_0, (1-p)/(1-p_0)) \ge 1$ gives $0 \preceq \mathcal{F}_p(\tau) \preceq M_p \mathcal{F}_{p_0}(\tau)$ for all $\tau \succeq 0$, proving $\mathrm{supp}(\mathcal{F}_p^t(\sigma_0)) \subseteq W$ for all $t \ge 0$ by induction.
  - Assuming $r = 1 - a_M(p) > 0$, Cesàro averages $\bar{\sigma}_T$ in the compact cone $\{\rho \succeq 0 : \mathrm{supp}(\rho) \subseteq W,\; \mathrm{Tr}(\rho) \le 1\}$ have a subsequence converging to a fixed point $\mathcal{F}_p(\sigma^*) = \sigma^*$ supported in $W$ with $\mathrm{Tr}(\sigma^*) = r > 0$.
  - Trace equality forces $\mathrm{Tr}(\mathcal{F}_b(\sigma^*)) = r$ and $\mathrm{supp}(\mathcal{F}_b(\sigma^*)) \subseteq V := \mathrm{supp}(\sigma^*)$ for both $b \in \{0, 1\}$. Using the positive dual loss operator $H_b = I_{\mathcal{H}_{\mathrm{work}}} - \mathcal{F}_b^*(I_{\mathcal{H}_{\mathrm{work}}}) \succeq 0$, every $\tau \succeq 0$ supported in $V$ satisfies $\mathrm{supp}(\mathcal{F}_b(\tau)) \subseteq V$ and $\mathrm{Tr}(\mathcal{F}_b(\tau)) = \mathrm{Tr}(\tau)$, hence $\mathrm{Tr}(\mathcal{F}_{p_0}^t(\sigma^*)) = r$ for all $t \ge 0$. Since $\sigma^* \preceq c S$, $0 < r \le c\,\mathrm{Tr}(\mathcal{F}_{p_0}^t(S)) \to 0$, contradiction.
  - Rules out $a(p) = 4p(1 - p)$ (degree $2$), with verified 3-state non-halting PFA boundary sharpness.
- **Mechanical check:** Independently re-ran both `notes/check-2-verify.py` and `verify.py` (AST `FLOATS: []`) under `.venv/bin/python -B -W error -u` → both exit `0`, `PASS`.

---

## 3. Non-Blocking Precision Note & Scope Caveats

1. **Line 75 trivial zero case:** When $\tau = 0$ (or $S = 0$, where $\sigma_0 = 0$ and $a_M \equiv 1$ trivially), $\mathrm{Tr}(\tau)/\lambda_{\min}^+(S)$ is $0$ (or undefined); trivially $\mathrm{supp}(0) = \{0\} \subseteq W$ without needing $c > 0$.
2. **Scope caveats (*What is not established*):**
   - **Keane & O'Brien (1994)** already ruled out interior zeros/ones for *almost-surely halting* classical-input machines; the genuinely new finite-state non-halting obstruction is Theorem 2 (together with Theorem 1 covering non-halting QFAs in Aaronson–Drucker's literal model).
   - The strengthened/modified question restricting to strictly interior rational functions $0 < a(p) < 1$ on $[0, 1]$ (or $(0, 1)$) remains open.
   - Written proof, internally audited and symbolically verified on small instances; not peer-reviewed.

---

## 4. Lean 4 Formalization Fidelity Audit (`lean/OpenMath/AaronsonDrucker2011QfaRational.lean`): **PASS** (`audit-2`, `2026-12-12`)

- **Build & hygiene:** `lake build OpenMath.AaronsonDrucker2011QfaRational` exits `0` (1,623 lines; 0 errors; only standard Lean v4.36.0 `mathlib` module-system import advisories and 2 harmless unused-`try` linter notices on ll. 1394 & 1404 inside `sharpnessQFA`). `rg` confirms **0** occurrences of `sorry`, `admit`, `axiom`, `native_decide`, `implemented_by`, or `extern`. Imported cleanly in `lean/OpenMath.lean` (l. 2).
- **Axiom check:** Independently ran `#print axioms` via `lake env lean --stdin` on all 6 main theorems (`isCompact_psd_trace_le_one`, `CoinQFA.qfa_zero_set_obstruction`, `CoinQFA.no_qfa_for_two_p_sub_one_sq`, `CoinQFA.qfa_one_set_obstruction`, `CoinQFA.no_qfa_for_four_p_one_sub_p`, `CoinQFA.sharpness_three_state_qfa`): **every theorem depends exclusively on standard axioms $\subseteq \{\mathrm{propext}, \mathrm{Classical.choice}, \mathrm{Quot.sound}\}$**.
- **Primary-source fidelity (`qcoin13.tex` §§2–3 & Open Problem (3); `PROOF.md`):** Exact, non-vacuous, self-contained formalization of arbitrary finite-dimensional `CoinQFA w` on `Option (Fin w)` (`none = |Acc⟩`, `Fin w = ℋ_work`, positive trace-preserving superoperators — strictly subsuming all CPTP superoperators — halting at `|Acc⟩⟨Acc|` and respecting projective measurement `{Γ_Acc, I - Γ_Acc}`), monotone acceptance probability `acceptProb` proved equal to `lim_{t → ∞} acceptProbStep p t`, Theorem 1 (`qfa_zero_set_obstruction`) & Corollary 1 (`no_qfa_for_two_p_sub_one_sq`), Theorem 2 (`qfa_one_set_obstruction` via spectral dominance, Cesàro averages, Tychonoff compactness `isCompact_psd_trace_le_one`, and fixed-point kernel invariance) & Corollary 2 (`no_qfa_for_four_p_one_sub_p`), and sharpness (`sharpnessQFA` & `sharpness_three_state_qfa`: 3-state non-halting QFA with `a_M(0) = a_M(1) = 0` and `a_M(p) = 1` on `(0, 1)`). **PASS.**

