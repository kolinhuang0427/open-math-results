# Adversarial Audit: `targets/goller-2611.03615-occ-log/`

- **Auditor:** `audit-1` (Pro, adversarial, blind to `notes/` and author commentary)
- **Initial Audit UTC:** `2026-11-28T20:54:43Z` (**FAIL** — 3 repairable text/statement defects)
- **Re-Audit UTC:** `2026-11-28T21:00:33Z` (**PASS**)
- **Primary Source Checked:** Stefan Göller and Amaldev Manuel, *"A Circuit Complexity Trichotomy For Regular Languages"*, `arXiv:2611.03615v1` (`tools/.arxiv_cache/eprint/2611.03615/{main.tex,0-macros.tex,1.tex,2.tex,3.tex,6.tex,8.tex}`).
- **Files Audited:** `targets/goller-2611.03615-occ-log/TARGET.md`, `targets/goller-2611.03615-occ-log/PROOF.md`, `targets/goller-2611.03615-occ-log/verify.py`
- **Verdict:** **PASS**

---

## Re-Audit Verification of Patched Defects

All three defects and both minor items from the initial audit (`2026-11-28T20:54:43Z`) were verified line-by-line against the patched `PROOF.md`:

1. **Defect 1 (Resolved — `PROOF.md` L27, L342):**
   - L27 now states $t = 1$ separately (*"size $O(\log n)$ and depth $1$"*) and restricts the exponent formula $O_{t,r}((\log n)^{1 + \frac{t-1}{r+t-2}})$ to $t \ge 2, r \ge 1$ (eliminating $0/0$ at $t = 1, r = 1$).
   - L342 now gives the direct depth-$1$ `D Circuit` construction for $t = 1$ using $\ell$ distinct $\vee$-gates $g_h$ ($h \in [0, \ell-1]$, with empty index sets wired to $(0, \emptyset)$), matching Definition `D Circuit` with $|G_1| = \ell$ and depth $1$ without needing the Lemma 2.1 buffer layer.
2. **Defect 2 (Resolved — `PROOF.md` L7, L26, L375):**
   - L7 and L375 now accurately cite **Proposition 6.3** (`6.tex` L46–78; shared `[theorem]` counter within Section 6).
   - L26 clarifies `(asterisk footnote, 1.tex L55–57)`.
3. **Defect 3 & Minor Note (Resolved — `PROOF.md` L222, L308):**
   - L308 now defines both $N_{\emptyset, 1} = G_{\emptyset, 1} = 1$ and $N_{\emptyset, v} = G_{\emptyset, v} = 0$ for $v \ge 2$, matching L310's $H_v = \bigvee_{S \in \mathcal{S}} G_{S, v}$.
   - L222 now writes $|J_m| = O_m(\max(1, \log |U|)) = O_t(M)$, covering $|U| = 1$.

---

## Full Audit Summary

1. **Primary-source fidelity:** Verbatim quotes of `8.tex` L42–64, `6.tex` `Pro Occ` (L115–128), `2.tex` `D Circuit` (L215–265) & `SIZEDEPTH` (L349–360), `1.tex` L151 (`+\omega` fixed-offset predicates `+j`), and `3.tex` `T log main` (L1161–1182, L1473–1558, L1703–1715) verified. Scope transparency (L30) accurately distinguishes what is settled (affirmative settlement of the `8.tex` L59–60 $O(\log\log n)$-depth question at size $O(\log n \log\log n)$, plus constant-depth $O((\log n)^{1+\varepsilon})$ improvement over `thm:occ-log2n`) from what remains open (constant depth at size $O(\log n \log\log n)$, and removing the $\log\log n$ size factor).
2. **Mathematical soundness:**
   - **Lemma 2.1:** Verified dual-rail De Morgan compilation into Definition `D Circuit` (deduplicated wires, fresh output buffers ensuring bijection `out : [0, m-1] -> G_out`, $|C| \le 2S + m$, $\depth(C) \le D + 1$).
   - **Section 3 (Lemmas 3.1–3.4 & Theorem 1):** Verified all probabilistic inequalities (`(3/4)^9 < 1/10`, `2(31/40)^4 < 3/4`, `81/256 < 1/3`, `b! >= (b/3)^b`), odd support $|S_r| \in \{1,3,5,7,9\}$, depth-4 40-gate dual-rail transition $\Psi_i$, $\mathcal{A}_i$ consistency filter, dyadic tree invariants (including $i=0$, $n < t$, $n = 1$), exact size recurrence, and depth $\le 10 \lceil \log\lceil\log(n+1)\rceil \rceil + 3 = O(\log\log n)$.
   - **Section 4 (Lemmas 4.2–4.3, Theorem 4.4 & Theorem 2):** Verified Friedman-scheme base case $r = 1$ (including $|U| < m$ and collisions in $\Phi(p)$), block code $E_b$ and $R_m = (t+1)mb + 1$ joint-probe soundness, exponent balancing $\alpha_r = 1 + \frac{t-1}{r+t-2}$, $\gamma_r = \frac{1}{r+t-2}$, greedy separating subset $|S^*| \le t-1$ (including $K \le t-1$ and $S^* = \emptyset$), reconstruction via $\rho, A, B, v_d$, and strict total order $P_{d_1, d_2}$ for `L sort`.
   - **Section 5 (Lemma 5.1 & Corollaries 1–2):** Verified `<`, `=`, and overflow-free `+j` circuits, empty-set clause in `def:bounded-q` (`3.tex` L768), characteristic input gates $(p, \Gamma_{i, j(p)}) \in G_0$, and transfer to all regular languages $L \in \mathrm{SIZE}(o(n))$.
3. **Mechanical verification (`verify.py`):** Unchanged since initial audit; AST scan confirmed strict zero-float arithmetic (`floats=[], float_calls=[], divs=[]`, nonnegative integer `**` exponents), and fresh execution exited `0` in `8220 ms` (`PASS` across all 6 suites).

---

## Verdict

**PASS.** Ready for Gate 3 novelty verification.
