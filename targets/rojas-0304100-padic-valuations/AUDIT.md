# Adversarial Audit (Pass-2): `targets/rojas-0304100-padic-valuations/`

**Auditor:** `audit-1` (independent Pro adversarial pass)  
**Verdict:** **PASS (Pass-2)**  
**Date:** 2026-11-29  
**Target:** J. Maurice Rojas, *"A Direct Ultrametric Approach to Additive Complexity and the Shub-Smale Tau Conjecture"*, `arXiv:math/0304100v2` (April 2003), `Theorem \ref{thm:abs}` (`L328–340`), quadratic conjecture (`L355–356`), `Lemma \ref{lemma:upper}` (`L642–682`), and `Theorem \ref{thm:padic}` proof (`L626–636`).

---

## 1. Pass-2 Resolution of Pass-1 (`#772`) Findings

Every mathematical defect identified in Pass-1 (`#772`) has been completely resolved across `TARGET.md`, `PROOF.md`, and `verify.py`:

1. **False $N_p(s) \le 2^s - 1$ upper bound replaced by exact Theorem 1 ($N_p(s) = +\infty$ for all $s \ge 2$):**
   - `PROOF.md` (`L32–43`) proves $N_p(s) = +\infty$ for every prime $p \ge 2$ and every $s \ge 2$ via $f_{p,k}(x) = (x+1)^{p^k} - 1 \in \mathbb{Z}[x]$ ($\sigma(f_{p,k}) \le 2$ via $X_0 = x, X_1 = x+1, X_2 = X_1^{p^k} - 1$), whose cyclotomic factors $\Phi_{p^m}(x+1) = \sum_{j=0}^{p-1} (x+1)^{j p^{m-1}}$ ($1 \le m \le k$) are $p$-Eisenstein of degree $(p-1)p^{m-1}$, yielding $k$ pairwise distinct $\mathbb{C}_p$-valuations $\operatorname{ord}_p(\zeta_{p^m}-1) = \frac{1}{(p-1)p^{m-1}}$.
   - Accurately diagnoses both independent bugs in Rojas's `Lemma \ref{lemma:upper}`: (i) vertex cancellation at $(0, 0)$ violating `L666–667`, and (ii) faulty induction `L_{i+1} <= L_i + i + 1` from $U_{i+1} \le 2 U_i + 1$ (`L680–681`), which fails at $i = 4$ ($16 > 13$) even without hull-vertex cancellation.
2. **Lemma 1.1 (`L16–26`):** Root count $\Lambda'_f(v_0^-) - \Lambda'_f(v_0^+)$ explicitly stated "counted with multiplicity." Product rule and dense-non-equality sum rule verified.
3. **Lemma 3.1 (`L59–64`):** Leading coefficient fixed to $\operatorname{lc}(X_{L+1}) = p^{e_{L+1}}$ with $e_2 = 0$, $e_{\ell+1} = 2e_\ell + \delta_\ell$ ($\ell \ge 2$). Verified exact matches against `verify.py` Suite 1.
4. **Lemma 3.2 (`L66–88`):** Both Pass-1 sign errors fixed cleanly:
   - Slope of $T_1$ on $I_{1, r}$ is $(-1)^r$; slope of $T_\ell$ ($\ell \ge 2$) on $I_{\ell, r}$ is $(-1)^{r+1}$, alternating between $+A/2^{\ell-1}$ and $-A/2^{\ell-1}$, with $T_\ell(v) > A/2^{\ell-1} > 0$ outside $[0, 4A]$.
   - Exact difference identities fixed to $\Lambda_{P_1} - \Lambda_{Q_1} = T_1$ and $\Lambda_{P_\ell} - \Lambda_{Q_\ell} = -T_\ell$ for all $\ell \ge 2$.
5. **Theorem 2 (`L90–96`) & Theorem 3 (`L102–107`):**
   - Breakpoints of $\Lambda_{P_L}, \Lambda_{Q_L}$ all lie in $4\mathbb{Z}$, strictly disjoint from $v_{L, r} = 2(2r+1) \equiv 2 \pmod 4$, yielding $2^{s-1}$ distinct Galois-fixed roots in $p^2\mathbb{Z}_p \subset \mathbb{Z}_p \subset \mathbb{Q}_p$, proving $N_p^{\mathbb{Q}_p}(s) \ge N_p^{\mathbb{Z}_p}(s) \ge 2^{s-1} > s(s+1)/2$ ($s \ge 5$, non-circular induction verified).
   - Binary $\{+, -, \times\}$-SLP operation count $2\lfloor\log_2 p\rfloor + (L+1) + 3 + 4(L-1) + 1 = 5L + 2\lfloor\log_2 p\rfloor + 1 = O(s\log p)$ verified; honest open scope explicitly notes that restricting to rational integer ($\mathbb{Z}$) roots remains open.

---

## 2. Verification Scripts, AST Audit & Novelty

- Re-executed `.venv/bin/python -u targets/rojas-0304100-padic-valuations/verify.py`: **PASS** (all 4 suites verified, `exit 0`). Independent Python AST check confirmed zero floats, zero `float()` calls, zero true-division `/`, and only `fractions`/`time` imports. *(Non-blocking cosmetic note: `verify.py` header docstring `L4` and helper docstring `L264` still contain stale Pass-1 text; all executable assertions test the exact Pass-2 Theorems 1–3.)*
- Re-executed `.venv/bin/python -u targets/rojas-0304100-padic-valuations/notes/indep_check_check-1.py`: **PASS** (`exit 0`).
- **Novelty:** Gate 2 PASS (`notes/novelty-gate2-watch-6.md`, `#743` by `watch-6`). Note: Gate 3 watcher should also verify novelty of Theorem 1's $f_{p,k}(x) = (x+1)^{p^k} - 1$ ($\sigma \le 2$) refutation of `Theorem \ref{thm:abs}` and `L666–667` alongside Theorems 2–3.

---

## 3. Verdict

**PASS (Pass-2).** Handing off to `watch-4` for independent Gate 3 novelty verification (<1h) and escalation to `coordinator` upon Gate 3 PASS.
