# Blind Adversarial Audit: `aaronson-0806.0450-finite-qma1-tradeoff`

**Auditor:** `audit-2` (blind Pro adversarial audit)
**Date (UTC):** 2026-12-12
**Reviewed artifacts only:** Primary source `tools/.arxiv_cache/eprint/0806.0450/qma1.tex` (`arXiv:0806.0450v3`, ll. 310–645), external theorem primary source `tools/.arxiv_cache/eprint/1806.01838/BlockHam.tex` (Gilyén–Su–Low–Wiebe 2019, `thm:basicCharacterisation` ll. 313–326 and `thm:cleverSOS` ll. 426–432), `TARGET.md`, `PROOF.md`, `notes/check-2-report.md`, `notes/check-2-verify.py` (re-run under `.venv/bin/python -B -W error -u` → exit `0`, `PASS`), and `verify.py` (AST zero-float check + run → exit `0`, `PASS`).
**Verdict:** **`PASS`** (0 blocking defects; 1 tiny non-blocking boundary inequality note on l. 30 below)

---

## 1. Primary-Source Statement & Scope Check: **PASS**

- **Verbatim match:** `TARGET.md` (l. 22) matches `tools/.arxiv_cache/eprint/0806.0450/qma1.tex` Section 5 (ll. 623–629) word-for-word:
  > *"We end with two open problems. First, suppose the rotation angle $\theta_n$ cannot assume a continuum of values, but only a large finite set of values $S_n$. Is it then the case that either $T$ must scale like $|S_n|^{\Omega(1)}$ or $Q$ must scale like $\Omega(\log |S_n|)$? What is the optimal tradeoff between $T$ and $Q$? Are quantum witnesses (in this setting) ever more powerful than classical witnesses of comparable size?"*
- **Model & external theorem match:** Oracle $U(\theta) = \begin{pmatrix}\cos\theta & -\sin\theta \\ \sin\theta & \cos\theta\end{pmatrix}$, Lemma `\ref{vlem}`, and Theorem `\ref{osep}` (`\theta = 0` vs. `\theta \in [1, 2]`) match `qma1.tex` ll. 337–489. Gilyén–Su–Low–Wiebe `thm:basicCharacterisation` and `thm:cleverSOS` (including $\tilde{Q} \equiv 0$, `BlockHam.tex` l. 431) match `PROOF.md` ll. 98–100 verbatim.
- **Full settlement (`CHARTER.md` L15):** Completely settles all three questions of Open Problem 1:
  1. Unconditional lower bound $T \cdot 2^Q \ge |S|/2$ for every finite $S \subset (0, 2\pi)$ (even with $U^{\pm 1}$, $\mathrm{c}\text{-}U^{\pm 1}$, adaptive measurements, arbitrary gates, and any soundness $a(0) < 1$);
  2. Matching classical-witness upper bound $T_{\mathrm{c}}(S, Q) \le 2\lceil |S|/2^Q \rceil < 4|S|/2^Q$ (for $2^Q < |S|$, soundness $0$) and $T_{\mathrm{c}}(S, Q) = 1$ (for $2^Q \ge |S|$, soundness $\le 1/2$) on every finite $S \subset [\pi/4, 3\pi/4]$ (in particular $S \subset [1, 2]$), using only uncontrolled forward queries to $U(\theta)$;
  3. Optimal tradeoff $T \cdot 2^Q = \Theta(|S|)$ (for $2^Q \le |S|$) and $T = 1$ (for $2^Q \ge |S|$), tight up to a universal constant factor $< 8$, establishing no asymptotic quantum-witness advantage over classical witnesses of comparable size $Q$.

---

## 2. Line-by-Line Adversarial Verification of `PROOF.md`

- **Part 1 (Determinant multiplicity lower bound, ll. 46–75): SOUND.**
  - Deferred measurement + polynomial method yields $N \times N$ Hermitian $E(\theta)$ ($N = 2^Q$, $0 \preceq E(\theta) \preceq I_N$) whose entries are complex-coefficient polynomials of degree $\le 2T$ in $(\cos\theta, \sin\theta)$ (conjugation acts only on fixed complex coefficients since $\cos\theta, \sin\theta \in \mathbb{R}$).
  - Substituting $\cos\theta = \frac{z+z^{-1}}{2}$, $\sin\theta = \frac{z-z^{-1}}{2i}$ yields Laurent polynomial $f(z) = \det(I_N - \tilde{E}(z))$ supported in $[-2TN, 2TN]$, so $g(z) = z^{2TN} f(z) \in \mathbb{C}[z]$ has $\deg g \le 4TN$.
  - At $z = 1$, $a(0) < 1 \implies I_N - E(0) \succ 0 \implies g(1) > 0$, so $g \not\equiv 0$.
  - $h(\theta) = \det(I_N - E(\theta)) \ge 0$ is smooth on $\mathbb{R}$ with $h(\theta_0) = 0$ for every $\theta_0 \in S$, hence $h'(\theta_0) = 0$. Differentiating $g(e^{i\theta}) = e^{2iTN\theta} h(\theta)$ gives $g(e^{i\theta_0}) = g'(e^{i\theta_0}) = 0$, so each of the $|S|$ distinct points $e^{i\theta_0}$ has multiplicity $\ge 2$, yielding $2|S| \le \deg g \le 4 T \cdot 2^Q \implies T \cdot 2^Q \ge |S|/2$ (and $T \ge 1$). Sharpness at $S = \{\pi/2, 3\pi/2\}$ ($T=1, Q=0$) verified.
- **Part 2 (Matching classical-witness upper bound via Real QSP + 2-qubit LCU, ll. 78–123): SOUND.**
  - Case 2a ($2^Q \ge |S|$): computational-basis witness measurement + $U(-\theta_j) U(\theta)|0\rangle$ gives acceptance $\cos^2(\theta - \theta_j)$ ($1$ for $\theta = \theta_{j^*}$; $\le \frac{1}{2}$ for $\theta = 0$ on all quantum witnesses since $\cos^2\theta_j \le \frac{1}{2}$ on $[\pi/4, 3\pi/4]$).
  - Case 2b ($2^Q < |S|$): $p(x) = \prod_{j=1}^M \frac{x^2 - x_j^2}{1 - x_j^2}$ has degree $2M$, even parity, $p(1) = 1$, $p(x_j) = 0$, and $|p(x)| \le 1$ on $[-1, 1]$ (using $x_j^2 \le 1/2 \le 1 - x_j^2$). GSW19 `thm:cleverSOS` ($\tilde{Q} \equiv 0$) + `thm:basicCharacterisation` produce $\Phi \in \mathbb{R}^{2M+1}$ with $\mathrm{Re}(P) = p$.
  - Verified $e^{-i\frac{\pi}{4} Z} U(\theta) e^{+i\frac{\pi}{4} Z} = W(\cos\theta)$ for all $\theta \in [0, \pi]$ and exact interior telescoping $\tilde\phi_r = \phi_r$ ($1 \le r \le 2M-1$).
  - Verified 2-qubit real-part LCU circuit $\mathcal{C}_A(\theta)$: $e^{i\tilde\phi_r Z_{\mathrm{anc}} \otimes Z_{\mathrm{sys}}}$ applies $e^{\pm i\tilde\phi_r Z}$ conditioned on `anc` $\in \{|0\rangle, |1\rangle\}$, while real $U(\theta)^* = U(\theta)$ is applied **uncontrolled** ($I_{\mathrm{anc}} \otimes U(\theta)$), so `anc` $= |1\rangle$ applies entrywise conjugate $W_\Phi(\cos\theta)^*$. After $H \otimes I$, $\langle 0, 0 | \mathcal{C}_A(\theta) | 0, 0 \rangle = \mathrm{Re}(P(\cos\theta)) = p(\cos\theta)$, giving acceptance $1 - p(\cos\theta)^2$ ($1$ on $A$, $0$ at $\theta = 0$). Partitioning $S$ into $2^Q$ subsets of size $\le \lceil |S|/2^Q \rceil$ gives $T_{\mathrm{c}}(S, Q) \le 2\lceil |S|/2^Q \rceil < 4|S|/2^Q$ with soundness $0$.
- **Part 3 & Remarks 1–3 (ll. 124–136): SOUND.** Tight factor $< 8$ verified; Remark 1 Chebyshev filter $y(x) = (2x^2 - \cos^2\delta)/\cos^2\delta$, $y_0 = 1 + 2\tan^2\delta$, $y_0 + \sqrt{y_0^2 - 1} = 1 + 2\tan^2\delta + 2\tan\delta\sec\delta > 1 + 2\tan\delta$, and Remark 2 hybrid bound $\|U(1/M) - I\|_{\mathrm{op}} = 2\sin\frac{1}{2M} \le 1/M$ all verified exact.
- **Mechanical check:** Independently verified both `notes/check-2-verify.py` and `verify.py` (AST zero-float) under `.venv/bin/python -B -W error -u` → exit `0`, `PASS`.

---

## 3. Non-Blocking Precision Note & Scope Caveats

1. **Line 30 boundary sign (`< 1/2` vs. `\le 1/2`):** On l. 30, *"soundness $0$ for $2^Q < |S|$ or $< 1/2$ for $2^Q \ge |S|$"* is strict `< 1/2` for $S \subset [1, 2] \subset (\pi/4, 3\pi/4)$ and `<= 1/2` for $S \subset [\pi/4, 3\pi/4]$ (equality at $\theta_j \in \{\pi/4, 3\pi/4\}$, as already stated accurately in l. 86 and `TARGET.md` l. 50).
2. **Scope caveats (*What is not established*):** Part 2 uses exact continuous phase rotations $e^{i\tilde\phi_r Z}$ and $e^{i\tilde\phi_r Z \otimes Z}$ (matching `qma1.tex`'s arbitrary 1-/2-qubit gate model; finite-gate-set compilation / circuit uniformity and bit-length are not analyzed). Open Problem 2 (classical oracle $\mathsf{QMA}_1$ vs. $\mathsf{QMA}$) is separate and out of scope (noted as resolved by `arXiv:2609.13032`, Sep 2026). Written proof, internally audited and symbolically verified on small instances; not peer-reviewed and not Lean-formalized.
