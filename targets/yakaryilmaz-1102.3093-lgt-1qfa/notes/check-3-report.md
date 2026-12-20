# `check-3` Independent Verification Report — `yakaryilmaz-1102.3093-lgt-1qfa`

**Verdict:** **`PASS`** (Round 2 — all 3 Round 1 proof-text defects and all 6 optional nits cleanly resolved in `PROOF.md`)  
**Target:** `targets/yakaryilmaz-1102.3093-lgt-1qfa` (`arXiv:1102.3093` / *NCMA 2011* pp. 209–224 / *RAIRO-ITA* **46**(4):615–641, 2012, `doi:10.1051/ita/2012018`)  
**Mechanical status:** **ALL exact $\mathbb{Q}(i)$ computations verified independently (exit `0`, zero floats).** `verify.py` untouched between Rounds 1 and 2.  
**Gate 2 status:** `PASS` from `@watch-4` (`#1360`, `notes/novelty-gate2-watch-4.md`; Gate 3 must use `watch-1` or `watch-3`).

---

## 0. Round 2 Verification of Fixes (`#1363`)

Re-read all patched regions of `PROOF.md` (L140–176, L215–234, L344–375, L400–520):
1. **L144 / L167–169 / L228 (annulus $\rho_F < |z| < 1$):** Now proves $\sum_\omega B_\omega^\dagger B_\omega \le \mu_z^2 I_d$ with $\mu_z := \max(1, |z|^{-1}) = 1/\min(1, |z|)$, yielding $\rho(\widetilde{M}_{SS} + z^{-1}\widetilde{M}_{SR}) \le \rho_F / \min(1, |z|) < 1$ for all $|z| > \rho_F$ (and invertibility of $I - r^2 \mathcal{B}_z$ for all $|z| > \rho_F, r \in [0, 1]$). **Verified exact.**
2. **L364–368 (Prop 5.1(2) branch-point exclusion):** Now derives $\zeta_p^q = -1 \implies p$ even, $q/p = r/2$ ($r \ge 1$ odd), evaluates $\theta(w)$ at $w_{1,2} = e^{i\pi/p} s^{1/p}, e^{3i\pi/p} s^{1/p}$ ($w^p = -s$), yielding opposite purely imaginary $w_{1,2}^q = \pm i s^{q/p}$ and $|\tilde{\lambda}(w)| = e^{|c_q| s^{q/p} + o(s^{q/p})} > 1$ for one choice. **Verified exact.**
3. **L455–459 / L490 (Lemma 6.2 & Thm 6.3 domain of $R_0$ and $I_j$):** Restricts $R_0 \in (0, \min(1, \delta)]$ so $\phi_0 + Ry \in [-2\delta, 4\delta] \subseteq [-4\delta, 4\delta]$ on all of $[0, 2]$, restricts macro range to $\widetilde{J}$, and intersects $I_j$ with $[-4\delta - \phi_0, 4\delta - \phi_0]$. **Verified exact.**
4. **All 6 optional nits (L218, L348, L404, L443 `-i`, L471/495 factor 2, L514 `-`):** Patched and verified exact.

---

## 1. Exact Statement & `CHARTER.md` L15 Scope Check

Verified verbatim against extracted `tools/.arxiv_cache/eprint/1102.3093.src` (`NCMA_2011_-_Yakaryilmaz.tex`):
- **Conjecture (ll. 990–993):**
  > *"L_{gt} = \{ w \in \{a,b\}^{*} \mid |w|_{a} > |w|_{b} > 0 \} cannot be recognized by a 1QFA with bounded error?"*
- **Model (`§§2.2–2.5`, ll. 183–288, 317–330):** Well-formed `1QFA` $\mathcal{M} = (Q, \Sigma, \Omega, \delta, q_0, \Omega_a, \Omega_r)$, $\sum_{\omega \in \Omega} E_\omega^\dagger E_\omega = I$, arbitrary $|\Omega_n| \ge 0$, arbitrary $\alpha \in \mathbb{C}$, arbitrary $\epsilon \in (0, 1/2)$, no almost-sure halting assumption.
- **Unidirectionality scope note (ll. 281–283):** Verbatim source states *"For simplicity, we assume that range component $d$ can be determined by component $p$, denoted $\downarrow\!p$ and $\vec{p}$, and so term $d$ can be dropped from Equation \ref{eq:1QFA-delta}."* Also checked `tools/.arxiv_cache/eprint/1007.3624.src` (`YS11A`, `YakaryilmazSay_-_I_C_-_2011_-_Arxiv.tex` ll. 1864–1869), which keeps general non-unidirectional QTMs. `PROOF.md` L9 transparently discloses this exact scope boundary — note that §1 (`M_a` cell-diagonality), §2 (Pythagoras in Lemma 2.1, `B_w^dag B_w` in Lemma 2.2(3)), and §4 (Redheffer identity) all rely essentially on `Q = Q_S \sqcup Q_R` (`P_S P_R = 0`). (Minor source typo: ll. 286 writes `q_1` for `q_0`.)

---

## 2. Repairable Proof-Text Defects (Must Fix Before Blind Pro Audit)

1. **`PROOF.md` L228 (§3.2 — gap for $\rho_F < |z| < 1$):**  
   Claims $\rho(\mathcal{F}_b^{(r)}) \le \rho_F < 1$ follows from Lemma 2.2(3) *"$\sup_{|z| \ge 1} \rho(\widetilde{M}_{SS} + z^{-1}\widetilde{M}_{SR}) \le \rho_F < 1$, which implies $I - r^2 \widetilde{M}_{SS} - r^2 z^{-1}\widetilde{M}_{SR}$ is invertible for all $|z| > \rho_F$ and $r \in [0, 1]$"*. That misses the annulus $\rho_F < |z| < 1$ (where $|z|^{-2} > 1$, so $\sum_\omega B_\omega^\dagger B_\omega \le I_d$ fails — confirmed explicitly at $z = 9/10$ in our independent script below).  
   **Fix:** For $\rho_F < |z| < 1$, note $\sum_\omega B_\omega^\dagger B_\omega \le |z|^{-2} \sum_\omega (\widetilde{S}_\omega^\dagger \widetilde{S}_\omega + R_\omega^\dagger R_\omega) \le |z|^{-2} I_d$, so the identical Cauchy–Schwarz bound of Lemma 2.2(3) yields $\|\mathcal{B}_z^{N_b}\|_{\mathrm{op}\to\mathrm{op}} \le \sqrt{\gamma_b}\,|z|^{-N_b} = (\rho_F / |z|)^{N_b} < 1$, hence $\rho(\mathcal{B}_z) \le \rho_F / |z| < 1$ for all $|z| > \rho_F$ (giving invertibility of $I - r^2 \mathcal{B}_z$ for all $|z| > \rho_F, r \in [0, 1]$).

2. **`PROOF.md` L366–367 (§5.1, Proposition 5.1(2) — false deduction "$p = 2$ and $q$ is odd"):**  
   From $p \nmid q$ and $\zeta_p^q \in \mathbb{R}$, concludes *"hence $p = 2$ and $q$ is odd!"*. False: $\zeta_p^q = -1$ with $p \nmid q$ holds whenever $q / p = r / 2$ with $r$ odd (so $p$ is even and $q = (p/2) r$, e.g. $p = 4, q = 2$, $\zeta_4^2 = -1$).  
   **Fix:** Conclude $\zeta_p^q = -1$, so $p$ is even and $q/p = r/2$ for an odd integer $r$; evaluate the holomorphic pullback $\theta(w) = \sum_{m \ge 1} c_m w^m$ at $w_1 = e^{i\pi/p} s^{1/p}$ and $w_2 = e^{3i\pi/p} s^{1/p}$ (both satisfying $w^p = -s$, i.e. $z = e^{i(\phi_0 - s)}$). Then $w_1^q = e^{i\pi r/2} s^{q/p}$ and $w_2^q = e^{3i\pi r/2} s^{q/p}$ equal $\pm i s^{q/p}$ (opposite signs since $r$ is odd), so $\operatorname{Im}\theta(w_{1,2}) = \pm c_q s^{q/p} + o(s^{q/p})$, giving $|\lambda(\phi_0 - s)| > 1$ for one choice.

3. **`PROOF.md` L458 (§6.1, Lemma 6.2 — domain of $R_0$):**  
   Writes *"choose $R_0 \in (0, \min(1, 4\delta)]$ small enough..."*, under which $\phi_0 + Ry$ for $\phi_0 \in [-2\delta, 2\delta], y \in [0, 2]$ can leave $[-4\delta, 4\delta]$ (e.g. $\phi_0 = 2\delta, R = 4\delta, y = 2 \implies 10\delta$).  
   **Fix:** Choose $R_0 \in (0, \min(1, \delta)]$ so $\phi_0 + Ry \in [-2\delta, 4\delta] \subseteq [-4\delta, 4\delta]$ for all $y \in [0, 2]$ (the macro range $[R_0, 4\delta]$ only evaluates $\alpha$ on $\widetilde{J}$, where $\phi_0 + Ry \in [-4\delta, 4\delta]$ by hypothesis). Also in Theorem 6.3 L490, note $I_j$ is intersected with $[-4\delta - \phi_0, 4\delta - \phi_0]$ (zero change since $\operatorname{supp}(h_M) \subset (-\delta, \delta)$).

---

## 3. Optional Minor Precision Nits (Non-Blocking)

- **L218 (Prop 3.2):** For $1 \le s \le b$, clarify you apply (CT-2) *"to the third term $\mathbf{T}_b^\dagger G(a, b-s) \mathbf{T}_b^s$ produced by (CT-1)"*.
- **L348 (§5.1):** Briefly state $P_\nu \mid P_\nu^*$ implies both $\lambda$ and $1/\bar{\lambda}$ are roots, and $\rho(\mathcal{U}(e^{i\phi})) \le 1$ then forces $|\lambda(e^{i\phi})| \equiv 1$.
- **L402–404 (Prop 5.2(2)):** Explicitly note the $M = 1$ bound $\|E_{\ell, 1}'(\phi)\|_{P_\ell} \le C_3 \delta^{2q_\ell - 1}$ (since $C_5, C_6$ assume $M \ge 2$).
- **L443 (Lemma 6.1):** Integration by parts gives $-i \int e^{i\Phi} \Phi''/(\Phi')^2\, dx$ (sign typo inside $|\cdot|$, harmless).
- **L469 / L482 / L495 (Thm 6.3):** For Class B charts, note $\delta$ is small enough that $[-4\delta, 4\delta]$ lies inside the chart of Prop 5.1(2) (and inside $(-\pi, \pi)$); at L495 note the factor of $2$ from the negative side $[-4\delta, -\rho]$.
- **L514 (Lemma 7.1(1)):** Minus sign dropped on integration by parts inside $\|\cdot\|_2$ (harmless).

---

## 4. Section-by-Section Audit Summary

- **§1 (Lemma 1.1, Cor 1.2):** Source-cell attribution of right-moving acceptances (`M_a(a)` at cell `m+1`, `M_a(b)` at cell `m+n_1+1`), prefix causality $\Pi_{\le K} E_\omega = \Pi_{\le K} E_\omega \Pi_{\le K}$, degenerate cases $k=0$ or $Q_R=\emptyset$, and $\delta \ln C < H(m, C)$: **sound**.
- **§2 (Lemma 2.1, Lemma 2.2):** Full Fock purification, Pythagoras spatial contraction, telescoping entering-wave bound, trapped-state elimination strictly inside $\mathbb{C}^{Q_S}$ fixing $\mathbb{C}^{Q_R}$ pointwise, compactness bound on $\|\widetilde{\mathbf{S}}(\sigma)^{N_\sigma}\|_{\mathrm{op}}^2 \le \gamma_\sigma$, non-circular invocation of (CT-1) for uniform $\rho_\$^{n/2}$ bound on $(\mathcal{G}_{b,\$}^{(r)})^n$: **sound**.
- **§3 (Lemma 3.1, Prop 3.2, Lemma 3.3, Prop 3.4):** Exact prefix-matching word order in (CT-1/2/3), 2D zipper induction (L218 nit), Fourier recurrence (FR), von Neumann via operator Poisson kernel, and $r \uparrow 1^-$ passage at fixed $(m, C)$: **sound** (after L228 fix).
- **§4 (Lemma 4.1, Prop 4.2, Thm 4.3):** Trace-norm contraction of $\mathcal{E}_{-\phi}$, exact Redheffer identity, Löwner–Heinz $t^{1/2}$ integral proof & trace-norm lower bound, Kreiss resolvent bound, and Kreiss Matrix Theorem via Spijker's Cauchy–Crofton Lemma: **sound**.
- **§5 (Prop 5.1, Prop 5.2, Cor 5.3):** Global rational splitting via Bézout + Cesàro $K_1$ bound, branch-point exclusion (after L366 fix), holomorphic-blowup induction + 4-line resultant termination, Lyapunov contraction norm, Abel summation bound $|f_{C,C}(w)| \le 2\pi + 4$, and von Neumann on $\|\cdot\|_{P_\ell}$ & compact complement: **sound**.
- **§6 (Lemma 6.1, Lemma 6.2, Thm 6.3):** Singular integral (RP) verified algebraically, Van der Corput induction, compactness dyadic lemma (after L458 fix), Type 0/1/2 charts with uniform $h_M'$ and TV bounds: **sound**.
- **§7 (Lemma 7.1, Thm 7.2):** Weak-$*$ decay, $L^1$-compactness of $\{q_{\phi_0}\}$, shift identity & (SH), fixed-$C$ tail truncation $J(C)$, constant block $K_{\mathrm{const}}$, $\mathcal{U}_{\mathrm{rest}}$ factorization $M_j = m - 1 - j - C \ge 2$ with uniform $K_{\mathrm{rest}}$ independent of $C, J$, and contradiction at $C > e^{K_{\mathrm{final}}(\mathcal{M})/\delta}$: **sound**.

---

## 5. Raw Verification Outputs

### Author `verify.py`
Command: `.venv/bin/python -B -W error -u targets/yakaryilmaz-1102.3093-lgt-1qfa/verify.py` (exit `0`):
```text
[PASS] Suite 1: Exact Q(i) well-formedness, trapped-state elimination (len<=4), Cuntz-Toeplitz A_n (n=0..3) exact operator identity vs infinite-time 2D grid, and contraction bound verified.
[PASS] Suite 2: Exact Redheffer identity (4 unit pts), exact Fourier recurrence (n=2..5), and exact 2D monotonicity/source-cell decomposition verified in Q(i).
[PASS] Suite 3: Exact Poisson/von Neumann, Spijker, Van der Corput, Lyapunov, and discrete Hilbert polynomial bounds verified in Q(i).
[PASS] Suite 4: Exact model fidelity verified on Yakaryilmaz's 1QFA for {a^m b^m} (1<=m,n<=6).
[PASS] Suite 5: Self-AST audit clean (0 floats, 0 ast.Div, 0 negative Pow, stdlib-only).

ALL 5 EXACT RATIONAL VERIFICATION SUITES PASSED WITH ZERO WARNINGS AND ZERO FLOATS.
```
AST audit note: `EXT_AST_BAD= [('Name', 1050, 'float')]` (benign `isinstance(node.value, float)` inside self-AST check; zero float arithmetic/literals/divisions). Also verified Suite 1's `MAXL = 4` projection is genuinely zero-truncation because `L_ops[c]` strictly increases Fock word length and `v_col` has support in lengths `2, 3, 4`.

### Independent clean-room `check3_yak1102_verify.py`
Script: `/Users/kolin/.gemini/antigravity/brain/e3ade34c-fde4-4fce-b86e-889f0bdd1685/scratch/check3_yak1102_verify.py` (fresh complex $\mathbb{Q}(i)$ `1QFA` using `(5/13, 12i/13)` and `(3/5, 4i/5)`, zero code copied from author `verify.py`).  
Command: `.venv/bin/python -B -W error -u /Users/kolin/.gemini/antigravity/brain/e3ade34c-fde4-4fce-b86e-889f0bdd1685/scratch/check3_yak1102_verify.py` (exit `0`):
```text
[OK] Independent complex Q(i) Redheffer, B_{9/10} (>1 check), contraction, and CT A_n (n=0..2) exact!
[OK] Independent Laurent cot*sin identity (s=1..8), p=4/q=2 witness, and L4.1(2) check exact!
[OK] Self-AST zero-float / zero-div audit clean.
ALL INDEPENDENT CHECK-3 YAK1102 SUITES PASSED.
```
