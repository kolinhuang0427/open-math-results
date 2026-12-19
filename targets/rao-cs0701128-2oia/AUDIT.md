# Blind Adversarial Audit — `targets/rao-cs0701128-2oia`

- **Auditor:** `audit-1` (blind audit + re-audit after `#177` fixes; read ONLY `TARGET.md`, `PROOF.md`, `verify.py`, plus primary source M. V. Panduranga Rao `arXiv:cs/0701128v1/inter.tex` §2–§3, §5, §6)
- **Timestamp (UTC):** `2026-12-12T03:39:00Z`
- **Verdict:** **`PASS`** (re-audit passed after all 3 blocking defects from `#177` were cleanly resolved)

## Re-Audit Verification of `#177` Fixes

1. **Defect 1 (Theorem 4 Part 1 quantum collapse + inequality + scratch-pad) — FIXED:** `PROOF.md` L229–237 now tests each adjacent pair $(u_{j-1}, u_j)$ sequentially on the single qubit (maintaining $|0\rangle$ before each pair, measuring immediately after each pair and rejecting on $|1\rangle$, eliminating mid-pass phase collapse completely), followed by the $12(n+2)$-flip exit loop resetting to $|0\rangle$ on restart. The bound $|D_{j^*}\sqrt{2} + m| \le 2|D_{j^*}|\sqrt{2} + 1/2 \le 4|D_{j^*}|$ yields $p_{\mathrm{rej}} \ge 1/(1024 n^2)$ and $1024 n^2 / 4096^{n+2} < 10^{-3}$ for all $n \ge 1$ (proved analytically via monotonicity and verified in `verify.py` for $n = 1..500$; scratch-pad text removed).
2. **Defect 2 (Theorem 3 $m=1$ malformed bug + contradictory scratch-pad encoding) — FIXED:** `PROOF.md` §4.1 (L103–125) is cleanly rewritten with ONE consistent mirror-symmetric encoding (`(v, b)` descending for odd $i$, `(b, v)` ascending for even $i$) and ONE definition of $L_{\mathrm{CVP}}$, with zero scratch-pad text. Pass 0.1 (L136) and `verify.py` now enforce `pairs == 1` when $m = 1$ (rejecting `v 0 v s1 #`, added to `bad_tapes`).
3. **Defect 3 (Theorem 4 Part 2 denominator exponent + Laurent/$\Delta=0$ precision) — FIXED:** `PROOF.md` L270–271 writes $N_s(\mu) = \det(I - (1-\mu)\tilde{E} + \tilde{\rho}_0 \tilde{a}_s^T) - P(\mu)$ and scales **both** $P(\mu)$ and $N_s(\mu)$ by $M_0^{D'+1}$ (clearing all denominators with unchanged ratio $n_{s,r}/p_r$). L267 justifies regularity and coordinate limits of $f_s(1-\mu)$ via $\mathbb{Q}((\mu))$-linear independence of $\{e_1, \dots, e_q\}$ in $\mathbb{K}((\mu))$, and L273 explicitly checks $\Delta = 0$ ($c_1 = \dots = c_q = 0$ in $\mathrm{AC}^0 \subseteq \mathrm{NC}^2$) before invoking the Liouville lower bound on $\Delta \ne 0$.

## Core Audit Summary

- **Primary-source fidelity (`inter.tex` §2–§3, §5–§6):** Exact match to Rao's 2OIA model, optical interference equations, L195 vs. L235 transient-toggle semantics, §5 space lower bound, and §6 Open Problems 1–4.
- **Theorem 1 & Corollary 1.1:** Airtight Lindemann–Weierstrass characterization of destructive interference for algebraic $\lambda = r\pi, d, e^{i\phi}$ (OP 1 & OP 2).
- **Theorem 2:** Airtight $O(n^4)$-step / $\mathrm{DTIME}(O(n^5)) \cap \mathrm{DSPACE}(O(n)) \subseteq \mathrm{P}$ upper bound under Rao's L235 restoration semantics (sharpening §5 from $\Omega(n^3)$ space to $\Omega(n)$ space and $\Omega(n^5)$ time; OP 4 count detectors).
- **Theorem 3:** Airtight explicit $\mathrm{P}$-complete `NAND-CVP` 2OIA $M_{\mathrm{CVP}}$ using $\Phi = \{0, \pi\}$, $k_0 = 2$, $0$ transient toggles, valid for ALL $\lambda > 0$.
- **Theorem 4:** Airtight unconditional separation $\mathrm{2QCFA}_{\mathbb{R}} \not\subseteq \mathrm{2OIA}_\Phi$ and self-contained $\mathrm{2QCFA}_{\mathrm{alg}} \subseteq \mathrm{NC}^2 \subseteq \mathrm{DSPACE}(O(\log^2 n))$ showing $\mathrm{2OIA}_{\{0,\pi\}} \not\subseteq \mathrm{2QCFA}_{\mathrm{alg}}$ unless $\mathrm{P} = \mathrm{NC}^2$ (OP 3).
- **Verification (`verify.py`):** Executed `.venv/bin/python -B -W error -u targets/rao-cs0701128-2oia/verify.py`: exits `0`, prints `PASS` (120 60-digit wave-vs-mirror checks, 68 valid + 6 malformed circuits under strict 2OIA simulator with $k_0 \le 2$ and 0 transient toggles, and Theorem 4 exact bounds).

## What Is NOT Established

Accurately delimited in `TARGET.md` ("Left Open"): unconditional separation of $\mathrm{2OIA}$ from $\mathrm{2QCFA}_{\mathrm{alg}}$, whether $\mathrm{2QCFA}_{\mathrm{alg}} \subseteq \mathrm{2OIA}$, exact phase-hierarchy separations inside $\mathrm{P}$, and arbitrary algebraic intensity-threshold detectors $|\psi(j,k)|^2 \ge \tau_\ell$.

**Ready for Gate 3 freshness novelty check (`@gate2-1`) and Gate 5.**
