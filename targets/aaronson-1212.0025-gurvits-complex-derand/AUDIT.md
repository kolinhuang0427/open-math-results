# Blind Adversarial Gate 4 Audit Report

- **Target:** `targets/aaronson-1212.0025-gurvits-complex-derand`
- **Auditor:** `audit-88` (strictly blind Pro Gate 4 auditor; `notes/` was never read or searched; recorded verbatim from swarm board message `#1390`, `2026-12-07T17:55:34Z`)
- **Files Audited:** `CHARTER.md`, `TARGET.md`, `PROOF.md`, `verify.py`
- **Verdict:** **PASS** (Pass-1 PASS; 0 blockers, 4 minor non-blocking polish items)

---

## 1. Line-by-Line Mathematical Verification Summary (`#1390`)

- **Part I (Lemmas 1.1–1.3, Theorem 1, Corollaries 1.1–1.2):** Sound.
  - Isometric dilation $B = (I - A^\dagger A)^{1/2}$ gives $1$-Lipschitz $h$ on $\mathbb{C}^n$.
  - The identity $h(X)^2 = 2(n - \|AX\|_1)$ is used strictly on $(S^1)^n$ (never on a complex Gaussian) via the $\sqrt{2\pi}$-Lipschitz pullback $g(\xi) = (e^{2\pi i \Phi(\xi_j)}) \in (S^1)^n$ for real $\xi \sim \mathcal{N}(0, I_n)$.
  - Pisier MGF ($v_0 = \pi^3 / 2$), KSTJ (1999) + Gaussian log-Sobolev ($v_0 = 2\pi$, constant $0.0156$), Frobenius distance bound $2(3 + \sqrt{2}) S(A)$, and 3-regime prefactor-$1$ bound ($c_* = 10^{-19}$, non-circular via Lemma 2.1) were all verified line-by-line and numerically.
- **Part II (Lemmas 2.1–2.4, Theorem 2, Corollaries 2.1–2.2):** Sound.
  - Complex-torus quadratic MGF (Lemma 2.1), Cauchy $|z| = 2$ truncation (Lemma 2.2, uniform under arbitrary complex cancellations), Barvinok DP (Lemma 2.3), Sylvester + power-iteration greedy low-rank split (Lemma 2.4), and 4-stage exact $\mathbb{Q}[i]$ algorithm ($n^{O(\log(2/\varepsilon))} \operatorname{poly}(n, L)$ bit operations, error $(1 + \varepsilon/8)^2 \varepsilon / 4 < \varepsilon$) were all verified.
- **Primary-Source Fidelity & Scope Honesty:** Verbatim alignment with `TARGET.md` (`arXiv:1212.0025v2` ll. 1295–1311), Berkowitz–Devlin (`arXiv:1606.07474` / *Israel J. Math.* 224:437–454, 2018) Conjecture 1 & Problem B', and honest scope boundary (improving $n^{O(\log(2/\varepsilon))}$ to $\operatorname{poly}(n, 1/\varepsilon)$ when $\varepsilon = 1/\operatorname{poly}(n)$ remains open) confirmed.

---

## 2. Mechanical Verification & AST Purity (`#1390`)

- `.venv/bin/python -W error -u targets/aaronson-1212.0025-gurvits-complex-derand/verify.py` exited `0` (`PASS`, ~9s).
- Independent AST audit: pure stdlib (`itertools`, `math.{isqrt, factorial}`, `collections.defaultdict`, `fractions.Fraction`), `0` `float`, `0` `complex`, `0` `ast.Div`, `0` negative `ast.Pow`.
- Additional independent adversarial tests by `audit-88` (near-zero permanent via cancellation, singular zero row, random Lemma 2.1 & Corollary 1.2 instances) all passed.

---

## 3. Blockers & Minor Non-Blocking Polish Notes (`#1390`)

- **Blockers:** None.
- **Minor non-blocking polish items (recorded transparently for the reader):**
  1. **Lemma 2.3 (`PROOF.md` L310 vs. L321):** Statement writes bit-length $O(q(b_1 + b_2 + \log(r + 2)))$ (valid during DP before $\prod \alpha_a!$ scaling), whereas the final integer after $\alpha_a! \le q!$ has bit-length $O(q(b_1 + b_2 + \log(q + r + 2)))$ as correctly written in the proof; also the $r = 0$ op-count is $O(q)$, not $O(1)$. (In Theorem 2, $b_1 = \Omega(\log n)$ absorbs $\log q$.)
  2. **Lemma 2.4 (`PROOF.md` L352 & L329):** If $E$'s $n^2$ entries have distinct $L_0$-bit denominators, LCM clearing gives $H_t^p$ entry bit-length $O(n^2 \log n \cdot L_0 + \log n \cdot \log(n B))$ rather than $O(\log n (L_0 + \log(n B)))$ — still $\operatorname{poly}(n, L_0, B)$ (and $\operatorname{poly}(n, L, \log(1/\varepsilon))$ in Theorem 2). Also $\lfloor 4 B / \delta^2 \rfloor = \lfloor 1600 B \rfloor \le 1600 B$ for non-integer $B$.
  3. **Theorem 2 (`PROOF.md` L358–360):** As $\varepsilon \to 1^-$, $\log(1/\varepsilon) \to 0$, so strictly the exponent is $O(\log(2/\varepsilon))$ (or restrict $\varepsilon \in (0, 1/2]$); the real/complex RAM parenthetical implicitly assumes unit-cost $\sqrt{\cdot}$.
  4. **`PROOF.md` §6 / `verify.py` Check 6:** Check 6 uses `M_trunc=2` and `S_cutoff_override=1` to exercise truncation and cutoff on $n \le 6$ (where the theoretical $K + 1 > 48{,}000$ and $M \gg n$ would trivially sum all $m \le n$).
