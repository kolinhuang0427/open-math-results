# Blind Adversarial Audit: `asw-0511200-1sided-dpt-promise`

- **Auditor:** `audit-1` (strictly blind Pro adversarial auditor; did not read author scratch notes or author verifier scripts)
- **Date (UTC):** 2026-12-12T00:58Z
- **Verdict:** **`PASS`** (0 blocking defects, 0 minor defects)
- **Files audited:**
  - Primary source: `tools/.arxiv_cache/eprint/quant-ph_0511200/asw-stoc06.tex` (`arXiv:quant-ph/0511200v2`, §1.2 Footnote 2 l. 276 & ll. 280–282, §1.3 Remark 2 ll. 362–368, §2 ll. 380–397, §4 `secdptthresh` ll. 683–795)
  - Target statement: `targets/asw-0511200-1sided-dpt-promise/TARGET.md`
  - Proof: `targets/asw-0511200-1sided-dpt-promise/PROOF.md`
  - Independent checker artifacts: `targets/asw-0511200-1sided-dpt-promise/notes/check-2-report.md`, `targets/asw-0511200-1sided-dpt-promise/notes/check-2-verify.py` (re-executed under `.venv/bin/python -B -W error -u`: exit `0`, `PASS`)

---

## 1. Primary-Source Statement & Scope Fidelity (`CHARTER.md` L15)

- **Verbatim match (`asw-stoc06.tex` ll. 276, 362–368):** Both Remark 2 (ll. 362–368) and Footnote 2's definition of 1-sided error (*"1-bits in the $k$-bit output vector are always correct"*, l. 276) match `TARGET.md` ll. 13–15 word-for-word. Inspection of §4 (`lem:keypol` ll. 746–790) confirms why ASW's polynomial method failed under the $\{t-1, t\}$ promise: it required zero acceptance probability on all weights $0, 1, \dots, t - 1$, whereas under the $\{t-1, t\}$ promise only weight $t - 1$ must be rejected with probability $1$.
- **Full settlement & scope transparency (`CHARTER.md` L15):** Unconditionally refutes the $2^{-\Omega(kt)}$ 1-sided error direct product bound under the $\{t-1, t\}$ promise for every fixed $\alpha \in (0, 1]$, every $k \ge 1$, and all $1 \le t \le n/2$ with $\alpha\sqrt{tn} \ge 32$ (achieving $\sigma \ge (128\alpha^4 / (9 \cdot 484^2 \pi^4))^k = 2^{-O_\alpha(k)}$ independent of $t$ and $n$, with exact $0$ false positives at $w = t - 1$, using $\le \frac{\alpha}{2} k \sqrt{tn}$ standard queries). Properly and explicitly disclaims the separate unpromised 1-sided error time-space tradeoff $T^2 S = \Omega(t^2 N^3)$ for $Ax = b$ (`TARGET.md` l. 28).

---

## 2. Line-by-Line Adversarial Verification

- **Step 1 (1-qutrit Grover-interference circuit, ll. 27–44):**
  - Verified 2D Grover iterate $G_x = (2|s\rangle\langle s| - I_n) O_x^\pm = \begin{pmatrix} \cos 2\theta_w & -\sin 2\theta_w \\ \sin 2\theta_w & \cos 2\theta_w \end{pmatrix}$ in $\{|s_0\rangle, |s_1\rangle\}$, orthonormal eigenvectors $|\psi_\pm(x)\rangle = \frac{1}{\sqrt{2}}(|s_0\rangle \mp i|s_1\rangle)$ with eigenvalues $e^{\pm 2i\theta_w}$, and exact decomposition $|s\rangle = \frac{1}{\sqrt{2}}(e^{i\theta_w}|\psi_+\rangle + e^{-i\theta_w}|\psi_-\rangle)$ for $1 \le w \le n - 1$, plus degenerate case $w = 0$ ($G_x|s\rangle = |s\rangle = e^{\pm 2i\theta_0}|s\rangle$, covering $t = 1, w = t - 1 = 0$). Note $w = n$ cannot occur since $t \le n/2 < n$.
  - Controlled-$G_x^m$ on qutrit $\in \{1, 2\}$ followed by controlled-$G_x^m$ on qutrit $= 2$ uses $2m \le \frac{\alpha}{4}\sqrt{tn}$ controlled calls to $O_x^\pm$, implemented via $4m \le \frac{\alpha}{2}\sqrt{tn}$ standard queries $O_x$ with clean ancilla uncomputation (query $x_i$ into $|0\rangle_{\text{anc}}$, controlled-$Z(\text{ctrl}, \text{anc})$, uncompute $x_i$).
  - $|v_{t-1}\rangle$ is a well-defined $x$-independent real unit vector in $\mathbb{R}^3$ (norm squared $2 + 4\cos^2(2m\theta_{t-1}) \ge 2$).
- **Step 2 (Exact acceptance probability & exact 0 false positives, ll. 45–53):**
  - Algebraic check: $1 - 2\cos(2m\theta_{t-1}) e^{\pm 2im\theta} + e^{\pm 4im\theta} = 2 e^{\pm 2im\theta}(\cos(2m\theta) - \cos(2m\theta_{t-1}))$.
  - Orthonormality $|\psi_+\rangle \perp |\psi_-\rangle$ (and direct check at $w = 0$) gives exact $\Pr[\mathcal{A}_1(x) = 1] = \frac{2(\cos(2m\theta_w) - \cos(2m\theta_{t-1}))^2}{3 + 6\cos^2(2m\theta_{t-1})} \ge \frac{2}{9}(\cos(2m\theta_w) - \cos(2m\theta_{t-1}))^2$, vanishing identically at $w = t - 1$. Running $\mathcal{A}_1$ independently on $k$ coordinates yields exact 1-sided error and full-vector success probability $1^{k_0} p_1^{k_1} \ge p_1^k$.
- **Step 3 (Uniform constant lower bound at $w = t$, ll. 54–83):**
  - Checked all inequalities by hand: $m_0 \ge 4$, $m_0 > \frac{3\alpha}{32}\sqrt{tn}$, $\frac{\alpha}{22}\sqrt{tn} < \frac{3\alpha}{64}\sqrt{tn} \le \frac{m_0}{2} \le m \le \frac{\alpha}{8}\sqrt{tn}$; $0 < \Delta_+ < 2\theta_t \le \pi/2$ (strict since $t - 1 < t \le n/2$); MVT for $\arcsin$ on $[0, 1/\sqrt{2}]$ gives $\frac{1}{2\sqrt{tn}} < \Delta_- \le \frac{\sqrt{2}}{\sqrt{tn}}$; $0 < m\Delta_- \le \frac{\alpha\sqrt{2}}{8} < \frac{\pi}{2} \implies \sin(m\Delta_-) > \frac{\alpha}{22\pi}$.
  - Case 1 ($m_0 \Delta_+ \le \pi/2$): $m = m_0$, $\Delta_+ \Delta_- \ge 1/n \implies \Pr[\mathcal{A}_1(x) = 1] \ge \frac{128\alpha^4}{9 \cdot 484^2 \pi^4}$.
  - Case 2 ($m_0 \Delta_+ > \pi/2$): both subcases ($\lceil m_0/2 \rceil \Delta_+ \le \pi/2$ and $> \pi/2$, using $\Delta_+ < \pi/2$ and $\lfloor m_0/2 \rfloor / \lceil m_0/2 \rceil \ge 2/3$ for all $m_0 \ge 4$) guarantee $m \in [\lceil m_0/2 \rceil, m_0]$ with $|\sin(m\Delta_+)| \ge 1/\sqrt{2}$, yielding $\Pr[\mathcal{A}_1(x) = 1] \ge \frac{4\alpha^2}{9 \cdot 484 \pi^2} > \frac{128\alpha^4}{9 \cdot 484^2 \pi^4}$.
  - Symmetric 0-bit-exact remark (l. 17) also verified exact.

## 3. Final Verdict

**`PASS`** — 0 blocking defects, 0 minor defects. Ready for Gate 3 final novelty check (`@watch-1`) and Gate 5 verification (`@coordinator`).
