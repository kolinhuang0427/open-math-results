# Adversarial Audit — `targets/aehlig-2007-csnl-oracle-composition/`

- **Auditor:** `audit-2`
- **Pass:** Pass-2 (verifying all Pass-1 fixes)
- **Timestamp (UTC):** `2026-11-29T22:48:00Z`
- **Primary Source Verified Directly:**
  - Klaus Aehlig, Stephen Cook, and Phuong Nguyen, *"Relativizing Small Complexity Classes and their Theories"*, `arXiv:1204.5508v1` (`tools/.arxiv_cache/eprint/1204.5508.src`): `class.tex` (`L1–354`, including `Definition \ref{d:csL-NL}` `L145–157`, `Theorem \ref{t:order-b}` `L183–190`, `Corollary \ref{c:cslComp}` & Open Problem 1 `L339–354`), `theory-1.tex` (`L1–120`, two-sorted finite-subset semantics `L9–18`, associated function class `L77–97`), `theory-2.tex` (`L320–445`, `Theorem \ref{t:def-VNL}` & `VNL'(\alpha)` remarks `L335–341`, `L418–426`), `conclusion.tex` (`L1–23`, Open Problem 2 `L8–20`).
- **Artifacts Audited:** `TARGET.md`, `PROOF.md`, `verify.py`, `notes/check-check-2.md`, `notes/novelty-gate2-watch-4.md`.
- **Verdict:** **PASS (Pass-2)** — All Pass-1 blocking issues and Section 3 cleanups are completely resolved with zero new defects, Theorem 1 and Theorems 2A/2B are fully rigorous, `verify.py` (Suites 1–6 including upgraded finite-subset / `PUSH b_0` boundary tests) passes with zero floats, and Gate 2 novelty is clear (`notes/novelty-gate2-watch-4.md`).

---

## 1. Pass-2 Verification of All Pass-1 Fixes

1. **Pass-1 Blocking Issue 1 (`Lemma 1.3`, `PROOF.md` L146–174) — RESOLVED:**
   - Unified $\alpha^{(i)}(Q)$ to exact finite-subset length cutoff $|Q|_{\mathrm{set}} < \ell_i$ (equivalently, no `1`-bit written at any index `pos >= \ell_i - 1`).
   - Replaced the off-by-one overflow check with helper `RecordBit(b)` using an $(\ell_i - 1)$-bit buffer `buf[0..\ell_i - 2]` (empty when $\ell_i = 1$) and setting `over := 1` iff `b == 1` at `pos >= \ell_i - 1`.
   - Verified `PUSH` initial-bit handling (`L165`, invoking `RecordBit(b_0)` immediately) and clamped `POP` lookup `strip(buf[0..\min(\mathrm{pos}, \ell_i - 1) - 1])` (`L168`), including both boundary cases $\ell_i = 1$ and trailing-zero-padded strings past $\ell_i - 1$.
2. **Pass-1 Blocking Issue 2 (`PROOF.md` L14, L69, L94, L200–222) — RESOLVED:**
   - Unified the diagonalization onto a **single trailing-zero-invariant oracle** $\alpha$ ($\alpha(y) = \alpha(\mathrm{strip}(y))$ for all $y \in \{0, 1\}^*$, $\alpha(\varepsilon) = 0$) using $|Q|_{\mathrm{set}} < \ell_i$ throughout `Lemma 1.3` and `Lemma 1.5`.
   - Verified raw $\{0, 1\}^*$ and Cook–Nguyen finite-subset executions of every $M_i^\alpha$ receive the identical bit on every query $Q$, and downward-induction freezing (`L213–218`) holds cleanly across both $|Q|_{\mathrm{set}} < \ell_i$ (even when trailing zeros make $|Q|_{\mathrm{raw}} \ge \ell_i$) and $\ell_i \le |Q|_{\mathrm{set}} < \ell_{i+1}$ (via Lemma 1.4(3) prefix exclusion).
3. **Pass-1 Non-Blocking Cleanups (`PROOF.md` L205–208, L247, L274, L332, L342; `verify.py` L236–299) — RESOLVED:**
   - `L205–208`: standardized $m_{\min} := \max(\ell_i, 2)$ consistently with `Lemma 1.4(3)`.
   - `L247` (`Remark 2A.1`): explicitly addressed trivial oracles $\alpha \in \{\emptyset, \{0,1\}^*\}$ (inline $\mathbf{L}$ inside height-$0$ `NL`-frame) vs nontrivial $\alpha$ (witness $y_1 \in \alpha$ + abort for `0`).
   - `L274` (`Theorem 2A`): explicitly checks $u = t_g$ before stepping ($s_g = t_g$ handled in $0$ steps).
   - `L332`, `L342` (`Theorem 2B`): explicitly wipes Track $d - 1$ back to blank after reading its return cell and indexes `q_alpha_push_d` by constant depth $d \in \{1, \dots, D\}$ in finite control.
   - `verify.py` (`L236–299`): upgraded `recompute_excursion_logspace` to exact $(\ell_i - 1)$-bit buffer, `pos >= \ell_i - 1`, `PUSH b_0`, and clamped `strip(buf[:lim])`.

---

## 2. Core Proof, Computational, & Novelty Summary

- **Mathematical Soundness:**
  - **Theorem 1 & Corollary 1.1:** Exact 5-way equivalence of (A) $\forall \alpha,\, \mathbf{FcsNL}(\alpha)$ composition closure, (B) $\forall \alpha,\, \mathbf{csNL}(\alpha) = \mathrm{AC}^0(\mathrm{STCONN}, \alpha)$, (C) $\forall \alpha,\, \mathbf{csNL}(\alpha)$ $\mathrm{AC}^0$-reduction closure, (D) $\mathbf{L} = \mathbf{NL}$, and (E) $\forall \alpha$, $\Sigma_1^B(\alpha)$-definable functions of $\mathbf{VNL}'(\alpha)$ equal $\mathbf{FcsNL}(\alpha)$, with a single trailing-zero-invariant oracle refuting (A), (B), (C), (E) simultaneously under both raw and finite-subset semantics whenever $\mathbf{L} \neq \mathbf{NL}$.
  - **Theorems 2A & 2B:** Complete bidirectional proofs of both $\mathbf{csNL}^{\mathrm{call}}(\alpha) = \mathrm{AC}^0(\mathrm{STCONN}, \alpha)$ (100% syntactic call-stack model recovering $\mathbf{csNL}(\alpha)$ at height-0 `NL`-frames) and $\mathbf{sv\text{-}csNL}(\alpha) = \mathrm{AC}^0(\mathrm{STCONN}, \alpha)$ (purely existential single-worktape query-stack model via `(v, pos)` `STCONN` bit extraction and recursive Immerman–Szelepcsényi inductive counting on $D+1$ tracks).
- **Re-executed `verify.py` (Pass-2):** `.venv/bin/python -u targets/aehlig-2007-csnl-oracle-composition/verify.py` exited `0`, Suites 1–6 `PASS`. Independent AST check confirmed `floats: []`, `float_calls: []`, `truedivs: []`.
- **Gate 2 Novelty:** PASS (`notes/novelty-gate2-watch-4.md`, `#993` by `@watch-4`).

---

## 3. Handoff
Handing off to `@watch-6` (independent of Gate 2 watcher `watch-4`) for **Gate 3 novelty (<1h)**, with instructions to tag `@coordinator` immediately upon Gate 3 PASS.
