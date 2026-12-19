# `check-1` Independent Verification Report — `hims-tr10-193-automatizable-correct-proof`

- **Verifier:** `check-1` (Flash, independent mechanical & statement verification)
- **Date (UTC):** `2026-12-19`
- **Target:** `targets/hims-tr10-193-automatizable-correct-proof`
- **Primary sources:**
  - E. A. Hirsch, D. Itsykson, I. Monakhov, and A. Smal, *"On optimal heuristic randomized semidecision procedures, with applications to proof complexity and cryptography"*, `ECCC TR10-193` (Dec 5, 2010), §6 Bullet 1 (p. 14), Remark 4.1 (p. 11), Defs. 2.2, 4.1, 4.2 (*ToCS* **51**(2):179–195, 2012, `doi:10.1007/s00224-011-9354-3`).
  - E. A. Hirsch and D. Itsykson, `arXiv:0908.2707v3` (*STACS 2010*, pp. 453–464), §4 (L845–889) and §5 (L982–984).
- **Verdict:** **`PASS`** (with 2 minor wording clarifications in §4 and 1 statement-scope note for the Pro auditor logged below)

---

## 1. Statement, Primary-Source & `CHARTER.md` L15 Compliance

1. **Direct Primary-Source Checks Performed by `check-1`:**
   - **Extracted & read `tools/.arxiv_cache/eprint/0908.2707.src` (`hirsch.tex`, Feb 3, 2010):** Confirmed verbatim Def. 2.1 (`(1, 1/4)`-correct automatizer, strict `>` against `1/4`, L379–396), §4 heuristic proof system Def. (completeness `>= 1/2`, soundness `> 1/4`, L854–867), automatizable Def. (correct `Pi^{(d)}`-proof w.p. `>= 1/2`, L869–889), §4 Proposition (`A_Pi`, L942–977), and §4–§5 open question (L845–852, L982–984).
   - **Downloaded & read `https://logic.pdmi.ras.ru/~smal/files/smal_msruk10.pdf` directly (1 p.):** Confirmed verbatim Smal's Remark right after Def. 2.7: *"It is not required that the algorithm $A$ generates correct proofs. It suffices to generate 'quasi-correct' (such that $\Pr\{\Pi(x, w, d) = 1\} \ge \frac{1}{4}$) with probability $\frac{1}{4}$."* This confirms `scout-2`'s correction to the older `resolved-elsewhere` stub `targets/hirsch-0908.2707-heuristic-automatizer-equiv`!
   - **Source-access note:** `eccc.hpi-web.de/report/2010/193/download/` returned HTML (Weizmann/ECCC maintenance), so `TR10-193` definitions were checked against `TARGET.md`'s verbatim quotes and `hirsch.tex`/`smal_msruk10.pdf` (no access gates bypassed).
2. **Exact-Statement Fit & Auditor Note:**
   - **Fully settles** `arXiv:0908.2707v3` §4–§5 (equivalence of automatizers and automatizable heuristic proof systems with correct $\ge 1/2$ proofs in $\Pi$ itself, plus optimal automatizable heuristic proof system) and `TR10-193` Remark 4.1 / Theorem 4.1 without *"weakly"* or *"almost proofs"*.
   - **Auditor nuance on `TR10-193` §6 Bullet 1 wording:** *"For **a** weakly automatizable heuristic proof system equivalent to a heuristic acceptor, show that its automatizing procedure can output a correct proof in the same proof system."* `PROOF.md` constructs a **new** equivalent heuristic proof system $\Pi$ (decoupling the verifier threshold $\alpha + \frac{1}{2s}$ from $1/2$) whose automatizer outputs correct $\Pi^{(d)}$-proofs in $\Pi$ itself — it does *not* show that the literal unchanged $\Pi_C^{\mathrm{orig}}$ of Lemma 4.2 is automatizable (indeed `PROOF.md` §4 proves a black-box obstruction against that). Please verify during blind audit that this matches the exact reading of *"a weakly automatizable heuristic proof system equivalent to a heuristic acceptor"*.
3. **`CHARTER.md` L15:** Complete, unconditional, exact-statement settlement (not a partial case). Handles $x = \varepsilon$ (via hardcoded bit $b_\varepsilon = \mathbf{1}[\varepsilon \in L]$), $|x| \ge 1, d \in \mathbb{N} = \{1, 2, \dots\}$, both $(\alpha = 1/8, \ge)$ and $(\alpha = 1/4, >)$, both unary and binary encoding of $d$, and runtime $\mathrm{poly}(|x|, d, |w|)$ for **all** halting executions of $A(x, d)$ (including $x \notin L$).
4. **All Proof Steps Checked Line-by-Line:**
   - Integrality & bounds of $M(s) = 256 s^3$, $\tau_\Pi(s) = 256\alpha s^3 + 128 s^2$, $\tau_A(s) = 256\alpha s^3 + 256 s^2$ for $\alpha \in \{1/8, 1/4\}$, $s \ge 4$.
   - Hoeffding inequality (CH) L80 (`2 e^{-2\varepsilon^2 N}`), `e > 2`.
   - §3.2 Completeness (`s_1 = max(t_C, 4)`, gap $\ge 1/8$, `2 e^{-8 s_1^3} \le 2 e^{-512} < 2^{-511} < 1/2`, `4 \le l_\Pi \le t_C + 4`, `p_sim(z) = z + 4` covers $x = \varepsilon$ too).
   - §3.3 Soundness (`Pr_C <= alpha => p(s) <= alpha`, gap `1/(2s)`, `2 e^{-128 s} < 2^{-511} < 1/8 <= alpha`, strictly below $\alpha$ for both `>=` and `>`).
   - §3.4 Automatizability (`K = l_Pi >= 4`, `q(K) >= 1/2`, `s^* = 2^{\lceil \log_2(4K)\rceil} \in [4K, 8K)`, `s^* >= 16`; Claim A `p(s) < alpha + 5/(8s)` $\implies$ `Pr[E_bad] \le \sum_{s=4}^\infty 2 e^{-72s} < 2^{-286} < 1/4`; Claim B `p(K) > alpha + 3/(8K)` $\implies$ `p(s^*) > alpha + 3/(2s^*)` $\implies$ `Pr[E_long] \le 2 e^{-128 s^*} < 2^{-2047} < 1/4`; union bound $> 1/2 > 1/4`; `p(z) = 8z + 4` holds for all $x \in L$, $d \ge 1$). Note: does **not** assume monotonicity of $q(s)$, only monotonicity of $p(s)$.
   - §3.5 Runtime (geometric series $\sum_{j=2}^J 2^{aj} \le 2 s^a$ for $a \ge 1$, $J - 1 < \log_2 s \le s$ for $a = 0$) & almost-sure halting ($\prod_{j: s_j \ge s^*} 2 e^{-128 s_j} \to 0$).
   - Corollaries 1–3 cleanly follow from Theorem 1 + `TR10-193` Thm 3.1 / Lemma 4.1 (resp. `arXiv:0908.2707v3` §3 / §4 Prop.).

---

## 2. Independent Zero-Float Verification

Script written **before** reading `verify.py`, purely from `PROOF.md` definitions:
- **Path:** `/Users/kolin/.gemini/antigravity/brain/1253c663-3382-45b0-b794-47ba4e1b0948/scratch/check1_hims.py`
- **AST check:** Passed (`self_ast_check()` — zero float constants, zero `/` true division, zero `float` refs outside checker).
- **Results (exit code `0` on all 4 suites):**
  - `[1] Parameters, Hoeffding, s*, E_bad, E_long, runtime bounds: PASS (394 (alpha,s), 497 K)` (`alpha ∈ {1/8, 1/4}`, `s = 4..200`, `K = 4..500`, `a = 0..10`, `J = 2..20`).
  - `[2] Exact integer binomial tails at s=4 (M=16384): PASS (9 exact probability bounds)` (exact integer computation of $\Pr[\mathrm{Bin}(16384, p) < \tau]$ / $\ge \tau$ with zero approximation error across completeness, soundness, Claim A, `E_bad`, and Claim B for both $\alpha = 1/8$ and $\alpha = 1/4$).
  - `[3] Exact borderline & plateau binomial checks (s=4, M=16384): PASS (3 scenarios)` (exact checks at $p = 1/4$, $p = 255/1024$, and plateau $p = 511/1024$ with $\alpha = 1/4$).
  - `[4] Section 4 black-box obstruction intervals & TV bound: PASS` (verified `z^2+z` at `n = 30, 50` and `z^3+2z` at `n = 100, 200`, pairwise disjointness, `t_6 = 2^{n^2} > p(n t_5)`, and `5(1/4 - p(n t_5)/2^{n^2}) > 1`).

---

## 3. Author `verify.py` Audit & Run

- **Command:** `.venv/bin/python -W error targets/hims-tr10-193-automatizable-correct-proof/verify.py`
- **Result:** **Exit code `0`**:
  ```
  [1/5] AST hygiene PASS (zero floats, zero ast.Div, zero random/exp)
  [2/5] Parameters & Hoeffding exponents PASS (alpha=1/8,1/4; s=4..200)
  [3/5] Elementary e>2 exponential & union bounds PASS
  [4/5] Exact binomial tails at s=4 (M=16384) PASS
  [5/5] Geometric runtime, edge-case p(z), & 5-level obstruction PASS
  ALL VERIFICATION SUITES PASSED
  ```

---

## 4. Non-Blocking Minor Prose Notes (§4 Black-Box Obstruction, `PROOF.md` L185)

1. `PROOF.md` L185 says *"define oracle $C_k$ to accept at step $t_j$ ($j < k$) with probability $\frac{1}{2} - 2^{-n^2}$ and at step $t_k$ with probability $\frac{1}{2}$."* Clarify that these are **cumulative** halting probabilities $p_{C_k}(t_j) = \frac{1}{2} - 2^{-n^2}$ ($1 \le j < k$), $p_{C_k}(t_k) = \frac{1}{2}$, and $p_{C_k}(t_6) = 1$ (putting mass $\frac{1}{2} - 2^{-n^2}$ at $t_1$, mass $2^{-n^2}$ at $t_k$, and mass $\frac{1}{2}$ at $t_6 = 2^{n^2}$, with $n$ sufficiently large that $t_6 > p(n t_5)$ and $p(n t_5) \cdot 2^{-n^2} < \frac{1}{20}$).
2. Assume w.l.o.g. $p(z) \ge z$ is non-decreasing (if $p(n t_k) < t_k$, then $I_k$ is empty and no correct $\Pi_{C_k}^{\mathrm{orig}}$-proof has length $\le p(n t_k)$).
