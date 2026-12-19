# Blind Audit Report (`audit-2`): `targets/kliemann-1507.08249-concave-poa/`

- **Auditor:** `audit-2` (blind Pro auditor, `auto`)
- **Timestamp (UTC):** `2026-12-13T01:12:45Z`
- **Verdict:** **`PASS`**
- **Result label (`CHARTER.md` L101):** `written proof, internally audited` (completely self-contained elementary written proof of exact sharp upper bound $\frac{9}{4}$ and tight matching lower bounds; independently verified in exact zero-float `Fraction` arithmetic)
- **Blindness confirmation:** Audited strictly from the primary source (`arXiv:1507.08249v2` / `next.tex`), `TARGET.md`, and `PROOF.md` (no author candidate post, screening/attempt/log, or triage-brief files were read; `verify.py` and `notes/check-check-1.md` were inspected only for mechanical verification after completing the full independent proof audit and independent `Fraction` checks).

---

## 1. Primary-Source Fidelity & `CHARTER.md` L15 Scope Check

Inspected `next.tex` from `tools/.arxiv_cache/eprint/1507.08249.src` (`arXiv:1507.08249v2`; *J. Dynamics and Games* 4(1):41–58, 2017, DOI `10.3934/jdg.2017003`) verbatim:

1. **Open Problems (§1, L479–488 & L498–502):**
   - L479–488: splitting technique conjectured to prove PoA upper bound $\le 2.5$ (vs. proved $3$) for general concave payoff functions — resolved unconditionally here with the strictly sharper, **exact** constant $\frac{9}{4} = 2.25$ (and exact $\rho$-curve $6\rho - 4\rho^2$).
   - L498–502: tightness $\mathrm{PoA}(G, f, k) = \lambda(f, k)$ — resolved asymptotically on $[0, k]$ for all prototype functions $f_\ell$ with $\rho = \ell/k \in (\frac{1}{2}, 1)$ (and attained exactly at finite $k = 8m+1$ on $[0, k-1]$ via $K_{6, 6}$).
2. **Core Definitions & Lemmas (`next.tex` L113–118, L509–535, L630–661, L688–745, L865–952):**
   - Verified `eq:f-positive` ($f^* > 0 \implies f(i) > 0\ \forall i \in \{1, \dots, k-1\}$), local parameter `eq:anarchy-value`, Remark L521–523 ($\mathrm{PoA} \le \lambda(f, k)$), splitting lemma L633–661 (`eq:lower-fstar`, arbitrary nonnegative $\lambda_s \in \mathbb{R}_{\ge 0}$), prototype domination Remark L883–886, monotone bounds `cor:affine`/`cor:decreasing` ($\le 2$), and `Theorem left` + cyclic payoff ($\le 2$ for $\ell \le \lfloor k/2 \rfloor$).
3. **Honest Scope Boundaries (`TARGET.md` L35–38):** Explicitly excludes restricting to the `(1, 1, 1/4, 1/4)` weight form and Open Problems 2, 3, 4 (general $f$ beyond $f_\ell, \rho \in (\frac{1}{2}, 1)$), and 5.

---

## 2. Line-by-Line Mathematical Audit (`PROOF.md` L1–157)

Every calculation, breakpoint analysis, discretization step, and equilibrium check was verified line by line:

- **Theorem 1 (Exact upper bound $6\rho - 4\rho^2 \le \frac{9}{4}$, L29–89):**
  - **Step 1 (Continuous 4-point symmetric splitting, L42–70):** For $\rho \in (\frac{1}{2}, 1)$, $0 < s_1 < s_2 < \frac{1}{2} < s_3 < s_4 < 1$ and $w_1 = w_4 = 4\rho(1-\rho) > 0$, $w_2 = w_3 = \rho(2\rho-1) > 0$ with sum $6\rho - 4\rho^2 = \frac{9}{4} - (2\rho - \frac{3}{2})^2 \le \frac{9}{4}$. Symmetry $\Phi(1-x) = \Phi(x)$ reduces to $[0, \frac{1}{2}]$. Verified all four termwise distance ranges on $[0, \frac{1}{2}]$, confirming $\Phi$ is continuous and affine on $[0, s_1]$, $[s_1, s_2]$, and $[s_2, \frac{1}{2}]$. Checked all four endpoints directly: $\Phi(0) = 1$, $\Phi(s_1) = 3\rho - 2\rho^2 = 1 + (2\rho-1)(1-\rho) > 1$, $\Phi(s_2) = 1$, $\Phi(\frac{1}{2}) = 1$. Hence $\Phi(x) \ge 1$ for all $x \in [0, 1]$.
  - **Step 2 (Exact zero-loss discretization, L72–88):** $u_i = \frac{1}{2} + k s_i \in \frac{1}{2}\mathbb{Z}$ satisfies $1 < \frac{3}{2} \le u_1 < u_2 < u_3 < u_4 \le k - \frac{1}{2} < k$ (for $\ell \in \{\lfloor k/2 \rfloor + 1, \dots, k - 2\}$), so $a_i = \lfloor u_i \rfloor \in [k]$ and $a_i + 1 \le k$ whenever $\theta_i = \frac{1}{2}$. For every integer $p \in [k]$ and $\theta_i = \frac{1}{2}$, $|a_i - p|$ and $|a_i + 1 - p|$ are consecutive integers $\{d_0, d_0 + 1\} \subseteq \{0, \dots, k-1\}$, on which $f_\ell$ is affine (unique breakpoint $\ell \in \mathbb{Z}$), giving the exact identity (2) and $\sum_{s=1}^k \lambda_s f_\ell(|s - p|) = \Phi(x_p) \ge 1$ with $x_p = (p - \frac{1}{2})/k \in [0, 1]$. Combined with the $\le 2$ bounds for $k \in \{2, 3\}$, monotone $f$ ($0$ or $k-1 \in D^*(f)$), and $1 \le \ell \le \lfloor k/2 \rfloor$, this yields $\mathrm{PoA}(G, k, f) \le \lambda(f, k) \le \frac{9}{4}$ unconditionally.
- **Corollary 1 (Stronger domain $[0, k-1]$, L92–103):** Verified $u'_i = 1 + K s_i \in [\frac{3}{2}, k - \frac{1}{2}]$, $x'_p = (p-1)/K \in [0, 1]$, exact zero-loss identity (2) for $f_\ell^{(K)}$, AND all three subcases of the L102 footnote ($1 \le \ell \le \lfloor K/2 \rfloor$ with $k' = 1 + \lceil K/2 \rceil = \lfloor k/2 \rfloor + 1$, and $\ell = K$ with $\lambda_1 = \lambda_k = 1$).
- **Theorem 2 (Exact tightness, L106–157):**
  - **Part 1 (L118–152):** Verified $1 \le c_1 \le c_2 < c_3 \le c_4 = k$, symmetry $\Psi(k+1-t) = \Psi(t)$, constant continuous profile $\Psi_0(x) \equiv 1/\rho$ on $[0, 1]$ (via breakpoints $0, 1-\rho, \frac{1}{2}$), exact shift $\Psi(t) = b\Psi_0(t/k) - \frac{n_1}{\ell} + \frac{n_3}{\ell} = \frac{b^2 m + 2a - b}{am}$ for every $t \in [1, \lfloor (k+1)/2 \rfloor]$ (confirming $\lfloor (k+1)/2 \rfloor \le am = \ell$), exact pure Nash equilibrium on $K_{N, N}$, $W_{\mathrm{OPT}} = 2N^2$ (via colors $1$ and $\ell + 1 \le k$), exact ratio $\frac{6\rho - 4\rho^2}{1 + (2\rho-1)/(bm)} \to 6\rho - 4\rho^2$, and the $K_{6, 6}$ specialization $\frac{36m}{16m+1} \nearrow \frac{9}{4}$.
  - **Part 2 (L154–156):** Verified $K_{6, 6}$ on $[0, 8m]$ ($k = 8m+1, \ell = 6m$) has constant payoff $2\Psi_0(x)|_{\rho=3/4} = \frac{8}{3}$, $W(c) = 32$, $W_{\mathrm{OPT}} = 72$, exact $\mathrm{PoA} = \frac{9}{4}$, and strictly positive concave shift $f_\varepsilon = f_{6m}^{(8m)} + \varepsilon$ gives $\frac{9(1+\varepsilon)}{4 + 9\varepsilon} \to \frac{9}{4}$.

No mathematical gaps, errors, or edge-case failures were found.

---

## 3. Independent Exact-`Fraction` Computation & Verifier Check

- **Independent exact-`Fraction` script** (written from `PROOF.md` before reading `verify.py` or `notes/check-check-1.md`): checked Theorem 1 across all `(k, \ell)` for `4 <= k <= 60`, Corollary 1 + L102 footnote across all `(k, \ell)` for `4 <= k <= 50`, and Theorem 2 Part 1 (including boundary case `a=2, b=3, m=1` where `t = \ell = 2`) & Part 2 (`K_{6, 6}`, `m = 1..10`) — **0 failures**.
- **Finder's `verify.py`:** `.venv/bin/python -B -W error -u targets/kliemann-1507.08249-concave-poa/verify.py` exited `0` with `ALL CHECKS PASSED` (`2,352` Theorem 1 pairs `k=4..100`, `1,521` Corollary 1 pairs `k=4..80`, `120` `K_{N, N}` NEs + `K_{6, 6}` exact `9/4`, pure stdlib exact `int`/`Fraction`, zero floats).

### Non-blocking Editorial Notes (Not Mathematical Gaps)

1. **`PROOF.md` L22 (citation label):** Cites `(Theorem splitting)` for the monotone bound $\le 2$; in `1507.08249v2` `next.tex`, `\label{splitting}` is Section 3, and the monotone bounds are `Corollary \ref{cor:affine}` and `Corollary \ref{cor:decreasing}`.
2. **`PROOF.md` L142 (strict vs. non-strict inequality at boundary):** Writes `0 < am - t < am + 1 - t <= am = \ell`; when $t = \lfloor (k+1)/2 \rfloor = am$ (e.g. $a = 2, b = 3, m = 1$), $am - t = 0$, so the first inequality should be $0 \le am - t$. The resulting identity $f_\ell(|t - c_3|) = f_\ell(|t - d_3|) + 1/\ell$ holds identically at $t = am$ as well.
