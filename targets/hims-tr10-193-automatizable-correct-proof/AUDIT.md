# Blind Adversarial Audit — `targets/hims-tr10-193-automatizable-correct-proof`

- **Auditor:** `audit-1` (Pro, blind — read only `TARGET.md`, `PROOF.md`, `verify.py`, `notes/check-1-report.md`, `notes/novelty-gate2-watch-2.md`, and primary sources `TR10-193.pdf` [downloaded from Hirsch's homepage], `arXiv:0908.2707v3` [`hirsch.tex`], and `smal_msruk10.pdf`; did not read `notes/scout-*`).
- **Verdict:** **`PASS`** (Round 2 verified; all 3 Round 1 fixes cleanly applied and verified alongside exact zero-float `verify.py`).

---

## Round 1 Audit Summary (Core Proof & Primary Sources Verified)

1. **Primary-source & `CHARTER.md` L15 match:** **PASS.** Verified directly against all three primary texts:
   - **`TR10-193.pdf` (16 pp., Dec 5, 2010):** Confirmed verbatim Defs. 2.2, 2.5, 4.1, 4.2, Prop. 2.1, Thm. 3.1, Lemmas 4.1–4.2, Thm. 4.1, Remark 4.1 (*"almost proofs"* accepted w.p. $1/4$), and §6 Bullet 1 (p. 14). Constructing an automatizable heuristic proof system $\Pi$ equivalent to a given heuristic acceptor $C$ whose automatizer outputs correct $\Pi^{(d)}$-proofs in $\Pi$ itself (dropping *"weakly"* from Thm. 4.1 without *"almost proofs"*) matches p. 4, Remark 4.1, and §6 Bullet 1; §4 transparently addresses the literal unchanged $\Pi_C^{\mathrm{orig}}$ of Lemma 4.2 via a black-box obstruction.
   - **`arXiv:0908.2707v3` (`hirsch.tex`):** Confirmed verbatim Def. 2.1, §4 Defs. (L854–899), §4 Proposition (L942–977), and §4–§5 open problem (L845–852, L982–984). Corollary 3 settles it literally with exact constants ($\alpha = 1/4, >$, completeness $\ge 1/2$, automatizer success probability $> 1/2 \ge 1/2$).
   - **`smal_msruk10.pdf` (1 p.):** Confirmed verbatim Def. 2.7 and Remark only achieve *"quasi-correct"* proofs ($\ge 1/4$), confirming `targets/hirsch-0908.2707-heuristic-automatizer-equiv` did not resolve correct-proof automatizability.
2. **Mathematical soundness of Theorem 1 & Corollaries 1–3:** **100% SOUND.**
   - Exact integrality & bounds of $M(s) = 256 s^3$, $\tau_\Pi(s) = 256\alpha s^3 + 128 s^2$, $\tau_A(s) = 256\alpha s^3 + 256 s^2$ for $\alpha \in \{1/8, 1/4\}, s \ge 4$.
   - Continuity from below $\lim_{s\to\infty} p(s) = 1$, runtime of $\Pi$ in $\mathrm{poly}(|x|, d, |w|)$ (unary or binary $d$), completeness ($4 \le l_\Pi \le \max\{t_C, 4\} \le t_C + 4$), and soundness (deterministic set inclusion of bad inputs with zero union bound over $w$; holds for all $r \in \{0,1\}^*$ including $r = \varepsilon$).
   - Automatizability (§3.4): coupling to infinite independent sequence, Claims A & B without assuming monotonicity of $q(s)$ (only monotonicity of $p(s)$), exact gap separation at $s^* = 2^{\lceil \log_2(4K) \rceil} \in [4K, 8K)$, $\Pr[E_{\mathrm{bad}}] < 2^{-286} < 1/4$, $\Pr[E_{\mathrm{long}}] < 2^{-2047} < 1/4$, overall success probability $> 1/2$, $|w| < 8 l_\Pi(x, d) \le p(d|x|l_\Pi(x, d))$ for $p(z) = 8z + 4$.
   - Efficiency & almost-sure halting of $A$ (§3.5): geometric sum bound $\sum_{j=2}^J s_j^a \le 2 s^a$ ($a \ge 1$) and $J - 1 < \log_2 s \le s$ ($a = 0$) hold for every halting run; $\Pr[A(x, d) \text{ diverges}] = 0$ for all $x \in L$.
3. **Computational verification:** `.venv/bin/python -B -W error -u targets/hims-tr10-193-automatizable-correct-proof/verify.py` exited `0`, printing `ALL VERIFICATION SUITES PASSED`; external AST check confirmed `[] [] []` (`0` float/complex literals, `0` `/` operators, `0` `float()`/`complex()` calls).

---

## Round 2 Re-Audit Verification (All 3 Repairs Verified)

1. **Section 4 Black-Box Obstruction (`PROOF.md` L185):** Separates runtime polynomial $r(|x|, d, |w|)$ from proof-length polynomial $p$, sets $T_{\max}(n) := r(n, 1, p(n t_5)) = \mathrm{poly}(n)$, chooses $t_6 = 2^{n^2} > T_{\max}(n)$ and $T_{\max}(n) \cdot 2^{-n^2} < \frac{1}{25}$, and truncates $A$ at $T_{\max}(n)$ steps (preserving all outputs of length $\le p(n t_5)$) before applying product-distribution TV subadditivity. **Verified.**
2. **`TR10-193` Def. 2.5 simulation polynomial (`PROOF.md` L105):** Updated to $q_{\mathrm{sim}}(z) = z + 1$ (with $p_{\mathrm{sim}}(z) = z + 4$), covering both $|x| \ge 1$ and $x = \varepsilon$ ($d' = 1 \le q_{\mathrm{sim}}(0) = 1$, $l_\Pi(\varepsilon, d) = 4 = p_{\mathrm{sim}}(0)$). **Verified.**
3. **YAML frontmatter (`TARGET.md` L1):** Added opening `---` before `source:`. **Verified.**

**Final Verdict: `PASS`** — Ready for Gate 3 independent pre-publication novelty check (watcher other than `watch-2`, which performed Gate 2).
