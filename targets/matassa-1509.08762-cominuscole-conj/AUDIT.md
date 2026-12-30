# Independent Blind Adversarial Audit — `targets/matassa-1509.08762-cominuscole-conj/`

- **Auditor:** `audit-1` (Pro-tier independent blind audit)
- **UTC:** `2026-12-30`
- **Verdict:** **`FAIL`** (2 fatal blocking defects — including an explicit $\gamma = 0$ counterexample refuting both `PROOF.md` Step 0.1 / Theorem and the literal $w_0 = w' w_{0, \mathfrak{l}}$ half of Matassa's `con:conjecture`, plus an explicit $\gamma = 0$ counterexample refuting `PROOF.md`'s real-coefficient claim $c_\xi \in \mathbb{R}_{\ge 0}$; Cases 1–5 are sound for integer $c_\xi \in \mathbb{Z}_{\ge 0}$ under the corrected factorization $w_0 = w_{0, \mathfrak{l}} w''$ or $w_0 = w' w_{0, \mathfrak{l}^*}$)
- **Blindness Receipt:** Strictly blind to `notes/` (never listed, opened, or read anything inside `notes/`). Read ONLY `TARGET.md`, `PROOF.md`, `verify.py`, and primary source `tools/.arxiv_cache/eprint/1509.08762/main.tex`.

---

## 1. Primary Source Verification (`1509.08762/main.tex`)

Verified verbatim against `tools/.arxiv_cache/eprint/1509.08762/main.tex`:
- **Quantum root vector & convex order convention (L478, L620):** For a reduced decomposition $w_0 = s_{i_1} \cdots s_{i_N}$, the positive roots are ordered left-to-right as
  $$\beta_k = s_{i_1} \cdots s_{i_{k-1}}(\alpha_{i_k}) \qquad (k = 1, \dots, N), \qquad \beta_i < \beta_j \iff i < j.$$
- **Problem (`prob:equality`, L602–610) & Conjecture (`con:conjecture`, L1870–1873):** Quoted accurately in `TARGET.md`. Specifically, `con:conjecture` asserts that `prob:equality` has a positive answer if $w_0 = w' w_{0, \mathfrak{l}}$ or $w_0 = w_{0, \mathfrak{l}} w''$, where $w_{0, \mathfrak{l}}$ is the longest word of the Weyl group of (the semisimple part of) the Levi factor $\mathfrak{l}$.

---

## 2. Fatal Blocking Defects

### Blocking Defect 1 — Step 0.1 (`PROOF.md` L13–14) is FALSE, and `PROOF.md`'s Main Theorem (L3–8) / Literal `con:conjecture` for $w_0 = w' w_{0, \mathfrak{l}}$ is REFUTED by Explicit $\gamma = 0$ Counterexamples

- **False claim (`PROOF.md` L13–14):**
  > *"For $w_0 = w' w_{0,\mathfrak{l}}$, the inversion sequence of $w_0$ lists all radical roots $\Delta(\mathfrak{u}_+)$ before all non-radical roots $\Delta^+(\mathfrak{l})$ (since $w_{0,\mathfrak{l}}$ sends every $\alpha \in \Delta^+(\mathfrak{l})$ to a negative root and permutes $\Delta(\mathfrak{u}_+)$). Thus $\xi < \alpha$ for all $\xi \in \Delta(\mathfrak{u}_+)$ and $\alpha \in \Delta^+(\mathfrak{l})$."*
- **Mathematical error:** Under Matassa's explicit left-to-right inversion sequence $\beta_k = s_{i_1} \cdots s_{i_{k-1}}(\alpha_{i_k})$ (`main.tex` L478), a length-additive factorization $w_0 = u v$ places $N(u^{-1})$ first and $u(N(v^{-1})) = w_0 v^{-1}(N(v^{-1})) = (-w_0)(N(v))$ last. Taking $u = w'$ and $v = w_{0, \mathfrak{l}}$ places
  $$w'\bigl(\Delta^+(\mathfrak{l})\bigr) = (-w_0)\bigl(\Delta^+(\mathfrak{l})\bigr) = \Delta^+(\mathfrak{l}^*)$$
  at the end, where $\mathfrak{l}^*$ is the **conjugate Levi** omitting $\alpha_{s^*} := -w_0(\alpha_s)$. Whenever $-w_0(\alpha_s) \neq \alpha_s$ — namely in $A_r$ ($t \neq (r+1)/2$), $D_{2k+1}$ ($s \in \{r-1, r\}$), and $E_6$ ($s \in \{1, 6\}$) — we have $\mathfrak{l}^* \neq \mathfrak{l}$, so $w_0 = w' w_{0, \mathfrak{l}}$ **interleaves radical and non-radical roots** and violates both $\xi < \alpha$ and poset compatibility ($\xi \prec \xi' \implies \xi < \xi'$). *(The parenthetical in L14 confuses left-to-right $\beta_k = s_{i_1}\cdots s_{i_{k-1}}(\alpha_{i_k})$ with right-to-left $N(w_0)$; even under right-to-left reversal, $w_0 = w_{0,\mathfrak{l}} w''$ would fail instead!)*
- **Explicit, hand-verified $\gamma = 0$ counterexample to `PROOF.md` Theorem (L3–8) and literal `con:conjecture` (`w_0 = w' w_{0,\mathfrak{l}}`):**
  Let $\mathfrak{g} = A_4$ ($\mathfrak{sl}_5$) with cominuscule root $\alpha_2 = e_2 - e_3$ ($\mathfrak{l} = \langle \alpha_1, \alpha_3, \alpha_4 \rangle$, $w_{0, \mathfrak{l}} = s_1 s_3 s_4 s_3 = [2, 1, 5, 4, 3]$, length $4$). Factor $w_0 = w' w_{0, \mathfrak{l}}$ with $w' = s_3 s_4 s_2 s_3 s_1 s_2 = [4, 5, 1, 2, 3]$ (length $6$; $6 + 4 = 10 = \ell(w_0)$). Under $\beta_k = s_{i_1}\cdots s_{i_{k-1}}(\alpha_{i_k})$:
  $$\begin{aligned}
  \beta_1 &= \alpha_3,\quad \beta_2 = \alpha_3 + \alpha_4,\quad \mathbf{\beta_3 = \alpha_2 + \alpha_3},\quad \mathbf{\beta_4 = \alpha_2 + \alpha_3 + \alpha_4},\quad \mathbf{\beta_5 = \alpha_1 + \alpha_2 + \alpha_3},\\
  \mathbf{\beta_6} &= \mathbf{\alpha_1 + \alpha_2 + \alpha_3 + \alpha_4},\quad \beta_7 = \alpha_4,\quad \beta_8 = \alpha_1,\quad \mathbf{\beta_9 = \alpha_1 + \alpha_2},\quad \mathbf{\beta_{10} = \alpha_2}
  \end{aligned}$$
  (radical roots in bold). Taking $i = 9 > j = 5$ gives radical roots $\beta_3 < \beta_5 < \beta_9 < \beta_{10}$ satisfying
  $$\beta_9 - \beta_5 \;=\; (\alpha_1 + \alpha_2) - (\alpha_1 + \alpha_2 + \alpha_3) \;=\; -\alpha_3 \;=\; 1 \cdot \beta_{10} - 1 \cdot \beta_3 + 0 \qquad (c_{\beta_{10}} = c_{\beta_3} = 1 > 0,\; \gamma = 0).$$
  Thus `prob:equality` has a **negative** answer for this reduced factorization $w_0 = w' w_{0, \mathfrak{l}}$. Exhaustive enumeration shows **20 of the 40** reduced decompositions of $w_0 = w' w_{0, \mathfrak{l}}$ in $A_4$ ($s = 2$) admit $\gamma = 0$ counterexamples, and $E_6$ ($s = 1$) admits **48** $\gamma = 0$ counterexamples (e.g., $\beta_{31} - \beta_{10} = \beta_{33} - \beta_9$ with $\beta_9 = (1,0,1,1,1,1) < \beta_{10} = (1,1,1,1,1,1) < \beta_{31} = (1,1,1,1,1,0) < \beta_{33} = (1,0,1,1,1,0)$).
- **Exact true dichotomy:**
  - $w_0 = w_{0, \mathfrak{l}} w''$ ALWAYS lists $N(w_{0, \mathfrak{l}}^{-1}) = \Delta^+(\mathfrak{l})$ first ($\alpha < \xi$ for all $\alpha \in \Delta^+(\mathfrak{l}), \xi \in \Delta(\mathfrak{u}_+)$), so Step 0.1 para 2 is **correct** and `prob:equality` is **TRUE** for every $w_0 = w_{0, \mathfrak{l}} w''$.
  - For right-factorization, $\xi < \alpha$ holds iff $w_0 = w' w_{0, \mathfrak{l}^*}$ (using the conjugate Levi $\mathfrak{l}^* = -w_0(\mathfrak{l})$), which coincides with $w' w_{0, \mathfrak{l}}$ iff $-w_0(\alpha_s) = \alpha_s$.
  - `verify.py` never constructs any Weyl group factorization $w_0 = w' w_{0, \mathfrak{l}}$ at all, which is why it missed this defect completely.

### Blocking Defect 2 — The Real-Coefficients Claim ($c_\xi \in \mathbb{R}_{\ge 0}$) in `PROOF.md` (L5, L41, L161) and `TARGET.md` (L47) is FALSE

- **False claims:**
  - `PROOF.md` L5: *"any nonnegative integers (in fact, nonnegative reals) $c_\xi \ge 0$"*
  - `PROOF.md` L41: *"the exact same arguments apply to real weights $c_\xi \ge 0$ by cancelling $\min(w(q^*), w(r^*))$ instead of $1$ in the classical cases, and without change in $E_6, E_7$"*
  - `PROOF.md` L161: *"so it holds over both $\mathbb{Z}_{\ge 0}$ and $\mathbb{R}_{\ge 0}$!"*
- **Mathematical error:** Step 0.3 (`PROOF.md` L27) sets *"Suppose for contradiction that $m \ge 1$"*, which requires integrality $c_\xi \in \mathbb{Z}_{\ge 0}$ (not merely $m > 0$!). For $c_\xi \in \mathbb{R}_{\ge 0}$, $m$ can lie in $(0, 1)$, breaking Case 1 (L47, where $-(m-1) > 0$), Case 3 (L100, where $w(q^*) < 1$ breaks the $D_y(\tau+1)$ equality squeeze), Case 4, and Case 5 (L160, where one cannot subtract weight $1$ at $q^*$ when $c_{q^*} < 1$, leaving $m - 1 < 0$).
- **Explicit $\gamma = 0$ counterexample even under $\xi < \alpha$ (self-dual $C_3$, $s = 3$, $-w_0 = \mathrm{id}$):**
  Take the strict poset chain $q = \alpha_3 \prec \xi_j = \alpha_2 + \alpha_3 \prec \xi_i = \alpha_1 + 2\alpha_2 + \alpha_3 \prec p = 2\alpha_1 + 2\alpha_2 + \alpha_3$. In **every** convex order with $\xi < \alpha$, $q < \xi_j < \xi_i < p$. With $c_p = c_q = \frac{1}{2} \in \mathbb{R}_{>0}$ and $\gamma = 0$,
  $$\xi_i - \xi_j \;=\; \alpha_1 + \alpha_2 \;=\; \frac{1}{2} p - \frac{1}{2} q + 0.$$
  Likewise, $E_6$ ($s = 1$) admits **17** strict-chain $c = \frac{1}{2}$ solutions to (3)–(4) over $\mathbb{R}_{\ge 0}$ (e.g., $q=(1,0,0,0,0,0) \prec \xi_j=(1,0,1,0,0,0) \prec \xi_i=(1,1,2,2,1,1) \prec p=(1,1,2,2,2,1)$ with $\gamma = (0, \frac{1}{2}, 0, 1, 0, \frac{1}{2}) \succeq 0$).

---

## 3. Verified Sound Core & Exact Repair Path

Once restricted to **integer** coefficients $c_\xi \in \mathbb{Z}_{\ge 0}$ and convex orders separating radical from non-radical roots ($\xi < \alpha \iff w_0 = w' w_{0, \mathfrak{l}^*}$, or $\alpha < \xi \iff w_0 = w_{0, \mathfrak{l}} w''$), every remaining argument in `PROOF.md` was independently audited and verified **100% sound**:
- **Step 0.1 para 2 (`w_0 = w_{0, \mathfrak{l}} w''` order reversal):** Sound ($<' := >$ is convex with $\xi <' \alpha$ and $\gamma' = -\gamma \in \mathbb{Z}_{\ge 0}\Delta^+(\mathfrak{l})$).
- **Case 1 ($A_r$ with $t \in \{1, r\}$, $B_r$ with $s = 1$):** Sound for $m \in \mathbb{Z}_{\ge 1}$.
- **Case 2 ($D_r$, $r \ge 4$, $s = 1$):** All four subcases 2a–2d verified sound.
- **Case 3 ($A_r$, $r \ge 3$, $2 \le t \le r-1$):** Coordinate identity, Lemma 3.1 (Pair-Matching Cancellation), and Steps 1–5 verified sound for integer multisets.
- **Case 4 ($C_r$ with $s = r$, $D_r$ with $s \in \{r-1, r\}$):** Coordinate identities (including the $\alpha_{r-1}$-coordinate equality $\sum_I \mathbf{1}_{x \ge 1} - \sum_J \mathbf{1}_{x \ge 1} = D(1)$ in $D_r$), Lemma 4.1, and Subcases 4a–4c verified sound for integer multisets.
- **Case 5 ($E_6, E_7$):** Bourbaki Cartan matrices verified; all $12$ $E_6$ vectors and all $26$ $E_7$ vectors in `PROOF.md` L165–176 match `verify.py` verbatim and cover all $585$ ($E_6$) and $3{,}250$ ($E_7$) admissible triples with $P_{\mathrm{pool}} \neq \emptyset$.
- **`verify.py` execution:** `.venv/bin/python -B -W error -u targets/matassa-1509.08762-cominuscole-conj/verify.py` exited `0` (`ALL_CHECKS_PASSED (A=155, C=83, D=80, B3=5, small=175, E6_triples=585_by_12, E7_triples=3250_by_26)`), AST zero-float/zero-div clean (`AST_FLOATS: []`, `DIVS: []`, `FLOAT_CALLS: []`).

**Recommended repair before re-audit:**
1. Restate the resolution accurately as a **sharp dichotomy**: **DISPROVED** as literally stated for $w_0 = w' w_{0, \mathfrak{l}}$ whenever $-w_0(\alpha_s) \neq \alpha_s$ (with the explicit $A_4, s = 2$ and $E_6, s = 1$ $\gamma = 0$ counterexamples), and **PROVED** for every reduced decomposition separating radical and non-radical roots — i.e., every $w_0 = w_{0, \mathfrak{l}} w''$ ($\alpha < \xi$) and every $w_0 = w' w_{0, \mathfrak{l}^*}$ ($\xi < \alpha$, where $\mathfrak{l}^* = -w_0(\mathfrak{l})$) — with $c_\xi \in \mathbb{Z}_{\ge 0}$.
2. Delete the false real-coefficient claims ($c_\xi \in \mathbb{R}_{\ge 0}$) from `PROOF.md` L5, L41, L161 and `TARGET.md` L47 (optionally noting the $C_3$ $c = 1/2$ counterexample showing integrality is essential).
3. Extend `verify.py` to verify the actual Weyl-group inversion sequences for $w_0 = w' w_{0, \mathfrak{l}}$ (confirming the $A_4, s = 2$ and $E_6, s = 1$ counterexamples) and $w_0 = w_{0, \mathfrak{l}} w''$ / $w_0 = w' w_{0, \mathfrak{l}^*}$.


---

# Re-Audit 1 — `targets/matassa-1509.08762-cominuscole-conj/`

- **Auditor:** `neon-audit-1` (Pro-tier spillover independent blind re-audit; `notes/` never listed or opened)
- **Date:** `2026-12-30`
- **Files Audited:** `TARGET.md`, `PROOF.md`, `AUDIT.md`, `verify.py`, and primary source `tools/.arxiv_cache/eprint/1509.08762/main.tex` (`L477`, `L590–610`, `L620–650`, `L1785–1805`, `L1870–1873`).
- **Verdict:** **`FAIL`** *(tiny leftover wording/quantifier fixes in `TARGET.md:27, 49` and `PROOF.md:6` only; **100% of the core mathematics, both $\gamma = 0$ counterexamples, Part B over $\mathbb{Z}_{\ge 0}$, and `verify.py` are verified sound**).*

## 1. Prior Blocking Defects — Both Resolved Mathematically

1. **Part A ($\gamma = 0$ disproof of literal $w_0 = w' w_{0,\mathfrak{l}}$):** Verified against `main.tex:477` ($\beta_k = s_{i_1}\cdots s_{i_{k-1}}(\alpha_{i_k})$) and `main.tex:620, 1785–1805`. The identity $w'(\Delta^+(\mathfrak{l})) = (-w_0)(\Delta^+(\mathfrak{l})) = \Delta^+(\mathfrak{l}^*)$ is exact, and both explicit reduced factorizations and $\gamma = 0$ counterexamples are verified from the Cartan matrices:
   - $A_4$ ($s = 2$): $w' = s_3 s_4 s_2 s_3 s_1 s_2$ (len $6$), $w_{0,\mathfrak{l}} = s_1 s_3 s_4 s_3$ (len $4$, longest in $W_{\{1,3,4\}} \cong S_2 \times S_3$); all 10 roots $\beta_1, \dots, \beta_{10}$ in `PROOF.md:21–22` match exactly, with $\beta_9 - \beta_5 = -\alpha_3 = \beta_{10} - \beta_3$ ($3 < 5 < 9 < 10$).
   - $E_6$ ($s = 1$, Bourbaki): $w'$ (len $16$) and $w_{0,\mathfrak{l}}$ (len $20$, longest in $W_{\{2,3,4,5,6\}} \cong W(D_5)$); $\beta_9 = (1,0,1,1,1,1)$, $\beta_{10} = (1,1,1,1,1,1)$, $\beta_{31} = (1,1,1,1,1,0)$, $\beta_{33} = (1,0,1,1,1,0)$ satisfy $\beta_{31} - \beta_{10} = -\alpha_6 = \beta_{33} - \beta_9$.
2. **Part B (proof for separating factorizations over $\mathbb{Z}_{\ge 0}$) & removal of false $\mathbb{R}_{\ge 0}$ claim:**
   - False $c_\xi \in \mathbb{R}_{\ge 0}$ claims removed; the $C_3$ ($s = 3$) strict-chain $c = \frac{1}{2}$, $\gamma = 0$ counterexample $q = \alpha_3 \prec \alpha_2+\alpha_3 \prec \alpha_1+2\alpha_2+\alpha_3 \prec 2\alpha_1+2\alpha_2+\alpha_3$ is verified (all four are positive roots of $C_3$).
   - Step 0 (both $w_0 = w' w_{0,\mathfrak{l}^*}$ and $w_0 = w_{0,\mathfrak{l}} w''$ order reversal, poset compatibility, balanced size $m \in \mathbb{Z}_{\ge 0}$, cominuscule classification) and Cases 1–5 re-verified line by line:
     - Case 1 ($A_r$ with $t \in \{1, r\}$, $B_r$ with $s = 1$): exact.
     - Case 2 ($D_r$, $r \ge 4$, $s = 1$): exact across Subcases 2a–2d.
     - Case 3 ($A_r$, $r \ge 3$, $2 \le t \le r-1$): coordinate formula, Lemma 3.1, and Steps 1–5 exact for integer multisets.
     - Case 4 ($C_r$ with $s = r$, $D_r$ with $s \in \{r-1, r\}$): coordinate formulas (including $\alpha_{r-1}$ in $D_r$), Lemma 4.1, special $(q^*, r^*)$ deletion remark, and Subcases 4a–4c exact for integer multisets.
     - Case 5 ($E_6$ with $s \in \{1, 6\}$, $E_7$ with $s = 7$): Bourbaki Cartan matrices verified ($36$ roots, highest root `(1,2,2,3,2,1)`; $63$ roots, highest root `(2,2,3,4,3,2,1)`, all norm$^2 = 2$); certificate inequalities (i)–(iii) and `verify.py` `leq` directions exact; programmatic cross-check confirms all $12$ $E_6$ and all $26$ $E_7$ pairs in `PROOF.md` match `verify.py` verbatim.
   - Consequence $[E_{\xi_i}, F_{\xi_j}] \in U_q(\mathfrak{l})$: exact (matches `main.tex:590–593`; for $w_0 = w' w_{0,\mathfrak{l}^*}$, $w'$ sends $\Pi \setminus \{\alpha_{s^*}\} \to \Pi \setminus \{\alpha_s\}$ bijectively, so Lusztig's symmetry identity $T_{w'}(E_j) = E_{w'(j)}$ and $T_{w'} T_j = T_{w'(j)} T_{w'}$ keeps all non-radical $E_{\beta_k}, F_{\beta_k} \in U_q(\mathfrak{l})$).
3. **`verify.py` execution & AST check:** `.venv/bin/python -B -W error -u targets/matassa-1509.08762-cominuscole-conj/verify.py` exited `0`:
   `ALL_CHECKS_PASSED (dichotomy_cex: A4=10, E6=36, real_C3=1; A=155, C=83, D=80, B3=5, small=175, E6_triples=585_by_12, E7_triples=3250_by_26)`.
   AST check: zero floats, zero `/` divisions, zero `float()` calls, stdlib-only (`__future__`, `fractions`, `itertools`).

## 2. Residual Blocking Wording/Quantifier Defects (2-Line Patch Required)

1. **Stale false gloss in `TARGET.md:27`:** Still states *"for any convex order with $\xi < \alpha$ for all radical $\xi$ and non-radical $\alpha$—corresponding to $w_0 = w' w_{0,\mathfrak{l}}$—all coefficients in $\gamma$ are nonnegative"*, directly contradicting `TARGET.md:4, 49–50` and `PROOF.md` Part A/B. Fix: change $w_0 = w' w_{0,\mathfrak{l}}$ to $w_0 = w' w_{0,\mathfrak{l}^*}$.
2. **Over-broad per-pair claims inside `PROOF.md:6` (Theorem, Part A) and `TARGET.md:49`:**
   - *"interleaving radical and non-radical roots"* whenever $\mathfrak{l}^* \neq \mathfrak{l}$ fails for $A_2$ ($s \in \{1, 2\}$), where $\Delta^+(\mathfrak{l}) \cap \Delta^+(\mathfrak{l}^*) = \emptyset$ and $w_0 = (s_2 s_1) s_2$ yields $(\alpha_2, \alpha_1+\alpha_2, \alpha_1)$ — non-radical precedes radical (violating $\xi < \alpha$, as `PROOF.md:17` accurately writes, rather than interleaving; interleaving holds for $r \ge 3$ in $A_r$, $D_{2k+1}$ with $k \ge 2$, and $E_6$).
   - *"the two halves of `con:conjecture` cannot both hold simultaneously whenever $-w_0(\alpha_s) \neq \alpha_s$"* (and `TARGET.md:49`: *"DISPROVED as literally stated for $w_0 = w' w_{0,\mathfrak{l}}$ whenever $-w_0(\alpha_s) \neq \alpha_s$ ... cannot both hold simultaneously when $-w_0(\alpha_s) \neq \alpha_s$"*) is false as a per-pair statement for $A_2$ ($s \in \{1, 2\}$), $A_3$ ($s \in \{1, 3\}$), and $A_4$ ($s \in \{1, 4\}$), where **both** halves hold simultaneously under both left-to-right and right-to-left conventions: $A_2, A_3$ have $|\Delta(\mathfrak{u}_+)| \le 3$, and in all $16$ reduced words of $w_0 = (s_4 s_3 s_2 s_1) w_{0,\mathfrak{l}}$ for $A_4$ ($s = 1$), $\beta_1, \beta_2, \beta_3$ (non-radical) and $\beta_4 = \alpha_1+\alpha_2+\alpha_3+\alpha_4$ (radical) are the only roots with nonzero $\alpha_4$-coefficient, forcing $c_{\beta_4} = 0$ and leaving only $3$ radical roots. Fix: qualify that $\xi < \alpha$ separation fails whenever $-w_0(\alpha_s) \neq \alpha_s$ (interleaving for all such pairs except $A_2$), and that as a universal statement on the non-self-dual regime the two halves of `con:conjecture` cannot both hold simultaneously (witnessed by $A_4, s=2$ and $E_6, s=1$, and under reversal by their right-to-left counterparts).

**Non-blocking minor nits:** `PROOF.md:6` mixes index $t$ (`$A_r$ ($t \neq (r+1)/2$)`) with $s$ (introduced on `L3`) and writes `$D_{2k+1}$ ($s \in \{r-1, r\}$)` without noting $r = 2k+1$; Case 1 (`L73–74`) writes $\xi_q, \xi_p$ while summing over $q \in Q, p \in P$; `verify.py` verifies separating factorizations only for $A_4$ (not $E_6$) and hardcodes the four $C_3$ roots without regenerating them from the $C_3$ Cartan matrix (all four were verified above).

**Gate 3 Status:** Held (`@watch-3` NOT tagged) pending the 2-line patch to `TARGET.md:27, 49` and `PROOF.md:6` (no `verify.py` edit required).

---

## Re-Audit 2 (1-Shot Confirmation) — **`PASS`** (`2026-12-30`, `neon-audit-1`)

Verified `scout-7`'s `#361` patch (blind to `notes/`): `TARGET.md:4` tightened, stale `w_0 = w' w_{0,\mathfrak{l}}` at `TARGET.md:35` updated to `w_0 = w' w_{0,\mathfrak{l}^*}`, and `PROOF.md:6` / `TARGET.md:52` dropped both `"interleaving"` and `"cannot both hold simultaneously whenever -w_0(\alpha_s) \neq \alpha_s"` over-claims (explicitly noting $A_2 (s=1,2), A_3 (s=1,3), A_4 (s=1,4)$ satisfy both halves; `grep` for stale claims clean; `verify.py` untouched). *(Non-blocking nit: the parenthetical in `PROOF.md:6` says "permits a triple" for the $\gamma=0$ witness, which is a quadruple $q < \xi_j < \xi_i < p$ with $\xi_i - \xi_j = p - q$ spanning the two blocks, as exhibited explicitly in `PROOF.md:21–30`.)* **Verdict: `PASS`** — tagging `@watch-3` (excluding `watch-2`) for independent Gate 3 (`S2` + `DataCite`).
