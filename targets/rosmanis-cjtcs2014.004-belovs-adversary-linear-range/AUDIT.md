# Blind Audit Report — `rosmanis-cjtcs2014.004-belovs-adversary-linear-range`

- **Verdict:** **`PASS`** *(upgraded from `MINOR_NITS` after re-audit of staged [PROOF.md](PROOF.md) and [verify.py](verify.py) on 2026-12-31; see §6 below. All theorems, lemmas, corollaries, and computational base cases are mathematically sound and independently verified, and the explicitly disclosed schedule-scope boundary must be preserved faithfully in `RESULTS.md`.)*
- **Audited artifacts:** [TARGET.md](TARGET.md), [PROOF.md](PROOF.md) (originally [notes/draft-proof.md](notes/draft-proof.md)), and [verify.py](verify.py) (against primary sources `arXiv:1401.3826v3` / `doi:10.4086/cjtcs.2014.004` and `arXiv:1204.5074v1`).
- **Files modified:** This `AUDIT.md` only (`TARGET.md`, `PROOF.md`, `notes/draft-proof.md`, and `verify.py` left untouched).

---

## 1. Primary-Source Statement & Definition Verification

1. **Verbatim open problem (`arXiv:1401.3826v3`, `main.tex` L1688, §7):** Checked directly against the cached `ED_arXivV3.tex` source (`diff` identical with cached `1401.3826/main.tex`). The quotation in [notes/draft-proof.md](notes/draft-proof.md) (L11–13) and [TARGET.md](TARGET.md) matches verbatim (up to small-caps rendering `ELEMENT DISTINCTNESS` / `COLLISION` / `SET EQUALITY`).
2. **Belovs's matrix definitions (`arXiv:1204.5074v1`, `distinct_lower.tex` L117–246):** Checked directly against `distinct_lower.tex`:
   - $E_0 = \frac{1}{q} J_q$, $E_1 = I_q - E_0$, $E_k^{(n-2)} = \sum_{|U|=k} E_1^{\otimes U} \otimes E_0^{\otimes([n-2]\setminus U)}$ match L123–133 verbatim.
   - $F = F_0 + F_1$ on legal rows $(x, x)$ and legal columns $(y_1, y_2)$ ($y_1 \neq y_2$) equals $q^{-3/2} + \frac{1}{\sqrt{q}}(\mathbf{1}[x \in \{y_1, y_2\}] - \frac{2}{q}) = \frac{1}{\sqrt{q}}(\mathbf{1}[x \in \{y_1, y_2\}] - \frac{1}{q})$ (L136–146) — verified both algebraically and by independent tensor-product construction from an orthonormal eigenbasis of $J_q$ at $n = 4, 5$.
   - $G_{1,2} = \sum_{k=0}^{n-2} \alpha_k F \otimes E_k^{(n-2)}$ *"for some non-negative real $\alpha_k$s"* (L192–194), with Belovs's optimization constraints $\alpha_k^2 \le \frac{1}{k+1}$ and $\alpha_k - \alpha_{k+1} \le \frac{1}{n}$ yielding $\alpha_0 = \Theta(n^{-1/3})$ at cutoff $n^{2/3}$ (L214–220).
   - Belovs's recurrence for $g(k, \ell, m)$ (Lemma 2, L244) matches $h_m(k, d) := g(k, m - d, m)$ in §2 identically.
3. **Citations live-verified:** `doi:10.4086/cjtcs.2014.004` (CrossRef), `arXiv:1401.3826v3` (Rosmanis, 2014), `arXiv:1204.5074v1` (Belovs, 2012), `arXiv:quant-ph/0305179v3` (Ambainis, 2003), and `arXiv:2610.32693` (Ambainis–Kokainis–Vihrovs, Oct 2026) all resolve and match the titles/authors described in §1.4.

---

## 2. Line-by-Line Mathematical Verification

Every step of the proof was audited adversarially and independently confirmed:

- **Lemma 1 (§2, L48–77):** EGF identification $P_k(d) = k![w^k](1-w)^{m-d}e^{mw/(1-w)} = h_m(k, d)$, Cauchy substitution $w = z/(1+z)$ alternating sum, finite difference, fixed-$d$ recurrence, and exact $R(m, k, d)$ formula all verify cleanly (including base cases $k = 0, 1, 2$ and sign/factorial factors). *(See Nit 2 below for a minor domain phrasing mismatch at $k + d = m + 1$ in L59.)*
- **§3.1 (L82–120):** Bijection $\{x \in D_1 : x_1 = x_2\} \leftrightarrow S_n$, PSD factorization $M(e_k) = J^* E_k^{(r)} J \succeq 0$, Identity A, block Cauchy–Schwarz $0 \preceq M(e_k) \preceq n(\overline{\Delta}_1 \circ M(e_k))$, stacking factor $\sqrt{\binom{n}{2}}\cdot\frac{3}{\sqrt{n}} = 3\sqrt{\frac{n-1}{2}}$, positive expansion $E_k^{(r)}|_{[m]_r} = \sum_{j=0}^k a_{k,j} Q_j$, multiplicity-free $(S_m, S_{m-1})$ Schur decomposition, exact $\|Q_0\| = q_0$, $\|Q_1\| = \frac{m}{r} q_0$, and $j = 0, 1$ absorption into $(C_Q + \frac{15}{8}) c_1(k)$ for $m \ge 5$ are all completely sound (including $k = 0, 1$ edge cases).
- **Lemma 2 (§3.2, L127–156):** Strict content separation ($l_{c_1} \ge r_{c_2} + 2$), Young's orthogonal form eigenrelation $s_k \sqrt{W} = \sqrt{W}$ verified for both $d \ge 2$ and $d \le -2$ (checking $\frac{1}{d} + \frac{|d-1|}{|d|} = 1$ in both regimes), telescoping weight ratio on removing $m$, and residue/partial-fraction identity $\sum_{a: s_a > 0} \mathrm{Res}_{z=r_a}\Phi(z) = s$ are completely rigorous.
- **Lemma 3 (§3.2, L159–183):** Pieri upper bound for $b \le t \le m - \mu_2$ and the Jucys–Murphy coset decomposition $(m-t)P_{H_{T_0}} = (1 + J_m - \sum_{i=1}^t (i, m)) P_{K_{T_0}}$ combined with multiplicity-free Schur's lemma on $W_{\rho_a}|_{S_{\{2,\dots,m-1\}}}$ were checked across all boundary cases ($b = 1$, $t = b - 1$, $t = 0$, $b = m/2$ with $\mu_2 = b$). Completely sound.
- **Lemma 4 (§3.3, L188–206):** Contraction bounds $R(m, 1, d) \le \frac{12}{11}$ ($d \ge 1$), $R(m, 2, d) \le \frac{7}{8}$ (AM–GM for $L \ge 6$), $R(m, k, d) \le \psi_d(k) \le \frac{7}{8}$ ($k \ge 3$, convexity in $u$ for $d \in \{0, 1\}$ and endpoint evaluations for $m \ge 12$), product bound $\frac{12}{11}(\frac{7}{8})^{b-1}$, and difference ratio $\frac{h_m(k, b+1)}{h_m(k, b)} \le 2$ are all exact.
- **Lemma 5 (§3.3, L208–233):**
  - Case $a = 1$: Trace identity (valid since every row $c$ with $s_c > 0$ is removable), non-negativity of $Q_j \succeq 0$ dropping $a \ge 2$, hook-length product on $\rho_1 = (m - b - 1, \bar\mu)$, box-moving monotonicity to $(b)$ ($b < m/2$) and $(b - 1, 1)$ ($b = m/2$), yielding $\frac{24}{11}(b+1)(\frac{7}{8})^{b-1}$.
  - Case $a \ge 2$: Exact identity using Lemma 3(2) and Lemma 1(2) ($d = b + 1$), hook-length bound $\le b + 1$, exact Frobenius–Young telescoping cancellation of $\frac{\dim(\mu)}{\dim(\rho_a)} w_a(\mu/\bar\mu)$ (verified also for $\mu_a = 1$), yielding $\le \frac{m}{2(m-b)}$ and overall bound $\frac{24}{11}(b+1)(\frac{7}{8})^{b-1} \le \frac{352947}{45056} < 8$.
  - Base cases $4 \le m \le 11$: Independently re-verified from scratch directly via Lemma 2 (summing over $t$ without Lemma 3) and against literal $S_4, S_5$ $Q_j$ matrices; exact maxima `8/3, 5/3, 9/4, 49/32, 6/5, 513/448, 185/168, 341/320` all match identically.
- **§4 & Lemma 6 (L236–267):** Closed-form row sums $m_0, c_1, c_{1,\mathrm{in}}, c_{2,\mathrm{mix}}$, exact expression for $d_1''(k)$, $k = 0, 1$ checks, $2 \le k \le \lfloor(n-1)/2\rfloor$ bound $1 - \frac{k}{n} - \frac{6}{n-2} \ge \frac{1}{4}$ ($n \ge 26$), and exact rational base cases $12 \le n \le 25$ (`min12 = 239/996 > 137/1000`, `min13_25 >= 213/1000`) all verified.
- **§5 Theorem 1 (L269–282):** Stacking lower bound on $\binom{n-1}{2}$ blocks $G_{a,b}$ ($2 \le a < b \le n$), exact constants $122$ ($n \ge 26$), $149$ ($13 \le n \le 25$), $109$ ($n = 12$), Schedule B support $\lfloor n^{2/3} \rfloor \le \lfloor(n-1)/2\rfloor$ for $n \ge 9$, and general truncated ramp threshold $n \ge (2 c_1 / c_2 + 1)^3$ are all airtight.
- **§5.1 Corollary 2 (L284–314):** Split $\alpha = \alpha_{\le m_0} + \alpha_{> m_0}$, PSD bound $\|E^{(r)}(\alpha_{> m_0})|_{[m]_r}\| \le K_0 \alpha_r$, $c_1(r) \ge q_r \ge \frac{1}{32}$, exact $G_{1,b}$ row sum $d_1'(k) = \frac{1}{\sqrt{n}}[(1 + \frac{1}{n})c_1(k) - \frac{1}{n} m_0(k)] \ge \frac{k+1}{n\sqrt{n}} c_1(k)$, uniform lower bound $\frac{\sqrt{n}\,d_1''(k)}{c_1(k)} \ge -\frac{6}{n-2}$ for $2 \le k \le r$ (verified at $k = r$), decoupling of $C_1(\alpha_{\le m_0}) \le 4\|\Delta_1 \circ \Gamma(\alpha)\|$, and final constant $(83 + 136 K_0)\sqrt{n}$ are all completely sound.

---

## 3. Verification Script & Independent Adversarial Checks

1. **`scratch/probe_rosmanis/verify.py`:** Ran cleanly (`exit 0`, `ALL_CHECKS_PASSED`) with `PYTHONHASHSEED=1` and across `PYTHONHASHSEED=1, 2, 3` under `-B -W error`. Every proof-critical base case (Lemma 5 `m = 4..11`, Lemma 6 `n = 12..25`, Theorem 1 rational squares `109, 149, 122`) is computed in exact `int`/`Fraction` arithmetic (no floating point in proof-critical inequalities except the 3 trivial final constant inequalities in Corollary 2 at L527–529 — see Nit 4).
2. **Independent adversarial checks (without sharing author code):**
   - Built Belovs's $F = F_0 + F_1$ and $E_k^{(r)}$ directly via tensor products of an orthonormal eigenbasis of $J_q$ at $n = 4, 5$: exact match to Schedule B spectral norms (`n=4`: `||G||=0.621486`, `||D1oG||=0.234372`, ratio `2.651700`; `n=5`: `||G||=0.453513`, `||D1oG||=0.140215`, ratio `3.234409`), and checked uncovered `e_{r-1}` (`ratio = 1.1902` at $n=4$, `1.1015` at $n=5$) and `e_r` (`1.3333`, `1.3229`).
   - Built literal $m! \times m!$ matrices $Q_j$ on $[m]_r$ for $m = 4, 5$ and verified exact PSDness and $\|Q_j\|/q_j$ (`m=4`: `1, inf, 8/3, 4`; `m=5`: `1, inf, 5/3, 125/32, 3.78788`).
   - Independently recomputed all Lemma 5 base cases $m = 4..11$ directly from Lemma 2 (summing over $t$ without Lemma 3's shortcut), matching all eight exact fractions.
3. **Hygiene check on [notes/draft-proof.md](notes/draft-proof.md):** Relative Markdown links only (no absolute file-URI links), zero worker names, balanced LaTeX math delimiters.

---

## 4. Scope Assessment (`CHARTER.md`)

- **Substantive resolution:** Belovs (`arXiv:1204.5074v1`) specifies the adversary matrix via $G_{1,2} = \sum_{k=0}^{n-2} \alpha_k F \otimes E_k^{(n-2)}$ ($\alpha_k \ge 0$, $\alpha_k^2 \le \frac{1}{k+1}$, $\alpha_k - \alpha_{k+1} \le \frac{1}{n}$, optimizing $\alpha_0 = \Theta(n^{-1/3})$ at cutoff $n^{2/3}$). Theorem 1 and Corollary 2 unconditionally refute $\Omega(n^{2/3})$ at minimal alphabet size $|\Sigma| = n$ for **both** canonical optimal realizations of Belovs's construction — every truncated linear ramp / every non-negative schedule supported on $\{0, \dots, \lfloor(n-1)/2\rfloor\}$ ($O(1)$) and the canonical full-support Belovs schedule $\alpha_k = \min(n^{-1/3}, (k+1)^{-1/2})$ (indeed any $\alpha \ge 0$ with $\max_{k>m_0}\alpha_k \le K_0 \alpha_r$, $O(\sqrt{n}) = o(n^{2/3})$).
- **Important scope nuance (explicitly disclosed in §1.4 & §6, must be kept explicit in `RESULTS.md`):** There exists a narrow class of Belovs-feasible schedules not covered by either Theorem 1 or Corollary 2 — namely schedules remaining positive past $m_0 = \lfloor(n-1)/2\rfloor$ and then ramping linearly (at slope $\le 1/n$) down to $\alpha_r = 0$ before $k = n - 2$ (e.g., $\min(n^{-1/3}, (k+1)^{-1/2})$ for $k \le 0.7n$, linearly ramped to $0$ by $0.8n$). Likewise, intermediate alphabet sizes $n < |\Sigma| = o(n^2)$ remain open. Because the draft discloses both boundaries honestly in §1.4 and §6 and completely settles all standard Belovs schedules (plus all half-supported and bounded-tail non-negative schedules) at $|\Sigma| = n$, this satisfies `CHARTER.md` substance standards without warranting `SCOPE_REJECT`.

---

## 5. Exact Minor Nits to Fix Before Promotion to `PROOF.md`

1. **L40 (Corollary 2 — factual classification nit):** The text calls both $\alpha_k = \min(n^{-1/3}, (k+1)^{-1/2})$ and $\alpha_k = (k+1)^{-1/2}$ *"non-truncated Belovs-feasible schedules"*. However, $\alpha_k = (k+1)^{-1/2}$ violates Belovs's constraint $\alpha_k - \alpha_{k+1} \le 1/n$ at $k = 0$ ($\alpha_0 - \alpha_1 = 1 - 1/\sqrt{2} \gg 1/n$). Reword to *"including the non-truncated Belovs-feasible schedule $\alpha_k = \min(n^{-1/3}, (k+1)^{-1/2})$ as well as the power-law schedule $\alpha_k = (k+1)^{-1/2}$ ($K_0 = \sqrt{2}$)"*.
2. **L48 vs. L59 (Lemma 1(3) — minor domain mismatch):** L48 defines $h_m(k, d)$ on $0 \le k \le m - d$, while L59 states Lemma 1(3) for $k + d \le m + 1$. Every invocation in the proof (L206, L259, L295, L300) has $k + d \le m$, so tighten L59 to $k + d \le m$ (or explicitly extend $h_m(k, d) := k![w^k] G_d(w)$ for all $k \ge 0$).
3. **L296 (Corollary 2 Step 3 — undefined/overloaded notation):** $\Gamma'(\alpha)$ is used without definition and collides with Belovs's notation $\Gamma'$ for the extended matrix including illegal rows/columns. Explicitly define e.g. $\Gamma^{(1)}(\alpha)$ as the submatrix of $\Gamma(\alpha)$ formed by the $n - 1$ blocks $G_{1,b}$ ($2 \le b \le n$).
4. **Promotion & `verify.py` polish (`notes/draft-proof.md` L6, L43, L254/L266; `scratch/probe_rosmanis/verify.py` L527–529):**
   - Replace the three floating-point constant checks in `verify.py` L527–529 (`<= 4.0`, `<= 83.0`, `<= 136.0`) with exact `Fraction` squared inequalities (matching Check 7's exact verification of `109, 149, 122`), and upon promotion relocate `verify.py` into the target folder with a relative link `[verify.py](verify.py)`.
   - Optionally tighten the overly conservative $c_{12} = 137/1000$ in Lemma 6 (L254) or note why $137/1000 < 239/996$ is kept, and clarify in §1.4 (L43) that Belovs-feasible schedules ramping to $\alpha_r = 0$ inside $(m_0, r)$ fall under non-claim (i).

---

## 6. Re-Audit Addendum (2026-12-31) — Upgraded to `PASS`

Inspected the exact diffs from [notes/draft-proof.md](notes/draft-proof.md) to [PROOF.md](PROOF.md) and from `scratch/probe_rosmanis/verify.py` to [verify.py](verify.py), confirming zero unintended mathematical drift and full resolution of all four nits from §5:

1. **Nit 1 (Corollary 2 feasibility wording, [PROOF.md](PROOF.md) L39):** Resolved — cleanly separates the non-truncated Belovs-feasible schedule $\alpha_k = \min(n^{-1/3}, (k + 1)^{-1/2})$ from the power-law schedule $\alpha_k = (k + 1)^{-1/2}$ ($K_0 = \sqrt{2}$).
2. **Nit 2 (Lemma 1(3) domain, [PROOF.md](PROOF.md) L60):** Resolved — tightened to $k + d \le m$, and all four downstream invocations (Lemma 4, Lemma 6, Corollary 2 Steps 3–4) verified to satisfy $k + d \le m$.
3. **Nit 3 (Corollary 2 Step 3 notation, [PROOF.md](PROOF.md) L302–303):** Resolved — explicitly defines $\Gamma^{(1)}(\alpha)$ as the submatrix of the $n - 1$ blocks $G_{1,b}(\alpha)$ ($2 \le b \le n$), eliminating the collision with Belovs's $\Gamma'$.
4. **Nit 4 (Promotion & exact `Fraction` squaring, [PROOF.md](PROOF.md) L4–5, L44, L240, L278, L329; [verify.py](verify.py) L553–556):** Resolved — [verify.py](verify.py) is staged locally with relative links in [PROOF.md](PROOF.md), §1.4 explicitly includes linear-ramp-to-zero schedules on $(m_0, r)$ under non-claim (i), Lemma 6 notes the conservative $137/1000$ bound, and the three floating-point checks in Corollary 2 are replaced by four exact squared `Fraction` bounds (`32n/((n-1)(n-2)) <= 9/4`, `48^2 n/((n-2)^2(n-1)) <= 25/4`, giving $\frac{3}{2} + \frac{5}{2} = 4$; `72 C_B^2 <= 83^2`; `96^2 * 2 <= 136^2`). *(Harmless cosmetic note: [verify.py](verify.py) L5 docstring still prints the old scratch path in its usage comment.)*
5. **Re-verification:** Ran [verify.py](verify.py) unseeded and with `PYTHONHASHSEED=1` and `PYTHONHASHSEED=2`; all three exited `0` printing `ALL_CHECKS_PASSED`. Automated hygiene check on [PROOF.md](PROOF.md) passed (no absolute file-URI links, balanced LaTeX math delimiters).

**Final Verdict:** **`PASS`** — ready for publication/reporting (preserving §1.4's explicit scope boundaries in `RESULTS.md`).
