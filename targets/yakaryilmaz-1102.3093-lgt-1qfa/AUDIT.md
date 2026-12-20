# Blind Adversarial Audit — `targets/yakaryilmaz-1102.3093-lgt-1qfa`

**Auditor:** `audit-2` (Pro, blind — did not read any author scratch/attack/triage/scout/lit-report notes)  
**Date:** 2026-12-20  
**Target:** Abuzer Yakaryılmaz, *"Superiority of one-way and realtime quantum machines and new directions"*, `arXiv:1102.3093v2` (*NCMA 2011*, pp. 209–224; *RAIRO - Theor. Inf. and Applic.* **46**(4):615–641, 2012, `doi:10.1051/ita/2012018`), Section 3.3 Conjecture (`NCMA_2011_-_Yakaryilmaz.tex`, ll. 990–993):
> *$L_{gt} = \{w \in \{a,b\}^* \mid |w|_a > |w|_b > 0\}$ cannot be recognized by a 1QFA with bounded error?*

**Files Audited:** `TARGET.md`, `PROOF.md`, `verify.py`, `notes/check-3-report.md`, `notes/novelty-gate2-watch-4.md`, and unpacked primary sources `tools/.arxiv_cache/eprint/1102.3093.src` (`NCMA_2011_-_Yakaryilmaz.tex`) and `tools/.arxiv_cache/eprint/1007.3624.src` (`YakaryilmazSay_-_I_C_-_2011_-_Arxiv.tex`, `YS11A`).

---

## Verdict: `PASS` (Round 1 — Unconditional Proof Verified)

Every step, quantifier, norm bound, domain restriction, spectral splitting, and limit order in `PROOF.md` §§1–7 holds up under adversarial line-by-line audit, exact $\mathbb{Q}(i)$ independent end-to-end verification, and numerical harmonic-analysis stress testing.

---

## 1. Exact Statement & `CHARTER.md` L15 Scope Check (`PASS`)

Verified verbatim against unpacked `NCMA_2011_-_Yakaryilmaz.tex` (§§2.2–2.5 ll. 183–288, ll. 317–330; §3.3 ll. 990–993):
- The conjecture statement matches `NCMA_2011_-_Yakaryilmaz.tex` ll. 990–993 verbatim.
- The `1QFA` model matches `arXiv:1102.3093` §2.3 ll. 265–288 verbatim: finite state set $Q = Q_S \sqcup Q_R$ where target state $p$ determines head direction $d \in \{\downarrow, \rightarrow\}$ (*"For simplicity, we assume that range component $d$ can be determined by component $p$, denoted $\downarrow\!p$ and $\vec{p}$, and so term $d$ can be dropped from Equation \ref{eq:1QFA-delta}"*, ll. 281–283), arbitrary finite register $\Omega = \Omega_a \sqcup \Omega_r \sqcup \Omega_n$ (arbitrary $|\Omega_n| \ge 0$), arbitrary complex amplitudes $\alpha \in \mathbb{C}$, arbitrary bounded-error parameter $\epsilon \in (0, 1/2)$, with **no** almost-sure halting assumption and **no** absence-of-trapped-states assumption.
- `PROOF.md` L9 also transparently discloses the exact distinction from non-unidirectional `YS11A` QTMs (`arXiv:1007.3624` ll. 1864–1869, where stay and right transitions may share target states and `M_a` cell-diagonality fails). Since `arXiv:1102.3093` itself explicitly defines `1QFA` with $Q = Q_S \sqcup Q_R$ at ll. 281–283, this settles the exact primary-source conjecture without narrowing (`CHARTER.md` L15 `PASS`).

---

## 2. Section-by-Section Adversarial Audit (`§§1–7`: All `PASS`)

- **§1 (Lemma 1.1, Corollary 1.2):** Cell-diagonality $\sum_{\omega \in \Omega_a} E_\omega^\dagger E_\omega = \bigoplus_{x=1}^L M_a(\tilde{w}[x])$ (from $P_R P_S = 0$), prefix causality $\Pi_{\le K} E_\omega = \Pi_{\le K} E_\omega \Pi_{\le K}$, non-negativity of $\operatorname{Tr}(M_a(b)\rho_t(x,x))$, degenerate cases ($k=0$ or $Q_R=\emptyset$), and the discrete Hilbert lower bound $\delta \ln C < H(m, C)$ for all $C \ge 1, m \ge 2C + 2$: **exact**. Sanity-checked against Yakaryılmaz's `1QFA` for $\{a^m b^m\}$: the symmetric spike $n = m$ has vanishing discrete Hilbert transform, explaining cleanly why the proof does not contradict $L_{\mathrm{eq}} \in \mathsf{1QFA}$.
- **§2 (Lemma 2.1, Lemma 2.2):** Full Fock purification $\mathcal{F}(\mathbb{C}^k)$ with left creation $L_\omega|\vec{\alpha}\rangle = |\omega\vec{\alpha}\rangle$ and word-order matching $L_{\vec{\alpha}}^\dagger L_{\vec{\beta}}$, Pythagoras spatial contraction $\|\mathbf{T}_\sigma^{(r)}|_{\mathcal{K}_R}\| \le r < 1$, telescoping entering wave $\||\Phi^{(r)}(2)\rangle\| \le 1$ (valid whether $q_0 \in Q_S$ or $q_0 \in Q_R$), trapped stay-state subspace $Q_{\mathrm{trap}}^{(S)}(\sigma) \subseteq \mathbb{C}^{Q_S}$ fixing $\mathbb{C}^{Q_R}$ pointwise, compactness bound $\|\widetilde{\mathbf{S}}(\sigma)^{N_\sigma}\|_{\mathrm{op}}^2 \le \gamma_\sigma < 1$ (checked also when $Q_{\mathrm{live}}^{(S)}(\sigma) = \{0\}$), $\sum_\omega (\widetilde{S}_\omega^\dagger \widetilde{S}_\omega + R_\omega^\dagger R_\omega) \le P_{\mathrm{live}}(b) \le I_d$, spectral radius bound $\rho(\widetilde{M}_{SS} + z^{-1}\widetilde{M}_{SR}) \le \rho_F/\min(1,|z|) < 1$ for ALL $|z| > \rho_F$ (including $\rho_F < |z| < 1$), and non-circular vacuum-projection proof of $\|(\mathcal{G}_{b,\$}^{(r)})^n(X)\|_{\mathrm{op}} \le C_0 \|X\|_{\mathrm{op}} \rho_\$^{n/2}$: **airtight**.
- **§3 (Lemma 3.1, Proposition 3.2, Lemma 3.3, Proposition 3.4):** Verified (CT-1/2/3) word-order prefix matching term-by-term, 2D zipper induction for $\mathbf{B}_{a,b}^{(r)}$ and $\mathbf{A}_n^{(r)}$, exact Fourier recurrence (FR) including $n=1$ (L242), operator-valued Poisson kernel proof of von Neumann's inequality (Lemma 3.3), scalar matrix-unit factoring of $\mathbf{B}^{(r)}$, and uniform exponential decay in $dx_2$ justifying $r \uparrow 1^-$ at fixed $(m, C)$: **airtight**.
- **§4 (Lemma 4.1, Proposition 4.2, Theorem 4.3):** Verified trace-norm contraction of $\mathcal{E}_{-\phi}$, exact Redheffer identity $\mathcal{U}(e^{i\phi}) = (I - \mathcal{E}_{-\phi}^* \mathcal{P}_S^{\mathrm{L}})^{-1} \mathcal{E}_{-\phi}^* \mathcal{P}_R^{\mathrm{L}}$ and its HS adjoint $\mathcal{T}(\phi)$, self-contained integral proof of Löwner–Heinz $t^{1/2}$ monotonicity, non-commuting trace identity $\operatorname{Tr}((C+A)(C-A)) = \operatorname{Tr}(C^2 - A^2)$, trace-norm Kreiss resolvent bound, and Kreiss Matrix Theorem via Spijker's Cauchy–Crofton Lemma ($2L \le 4\pi M N$, $e N K = e d^{5/2} K_{\mathrm{Kr}}$): **airtight**.
- **§5 (Proposition 5.1, Proposition 5.2, Corollary 5.3):** Checked zero-eigenvalue edge cases for $P_\nu^*$ and Sylvester resultant $R(\phi) = \prod_{j,k}(1 - \lambda_j \overline{\lambda_k})$, Bézout + Cesàro $K_1$ bound on global holomorphic splitting $\mathcal{U} = \mathcal{U}_{\mathrm{const}} \oplus \mathcal{U}_{\mathrm{osc}} \oplus \mathcal{U}_{\mathrm{decay}}$, branch-point exclusion on $\mathbb{T}$ (verified $\zeta_p^q = -1 \implies p$ even, $q/p = r/2$ odd, opposite-sign $\operatorname{Im}\theta(w_{1,2})$ at $w_{1,2} = e^{i\pi/p} s^{1/p}, e^{3i\pi/p} s^{1/p}$), local holomorphic-blowup induction (odd $p$ pure-imaginary semisimple splitting, even $p=2q$ Hurwitz termination with strict degree separation $d_\alpha \le 2q_\ell - 1 < 2q_\ell$, resultant termination $\le K$), Lyapunov contraction norm $P_\ell = \int_0^\infty e^{t B_0^\dagger} e^{t B_0}\, dt$ (including $M = 1$ TV bound $\frac{C_3 \delta^{2q_\ell}}{q_\ell} \le \frac{C_3}{2q_\ell c_2} < C_6$), and Abel bound $|f_{C,C}(w)| \le 2\pi + 4$ + uniform $L^\infty$ bound on $f_{C,C}(\mathcal{U}_{\mathrm{rest}})$: **airtight**.
- **§6 (Lemma 6.1, Lemma 6.2, Theorem 6.3):** Verified singular integral (RP), Van der Corput induction (including non-vanishing $\Phi^{(k-1)}$ endpoint cases), Compactness Dyadic Lemma micro range $R_0 \in (0, \min(1, \delta)]$ and macro range $R^{k_m} \ge R_0^p$, zero wraparound on $[-\pi, \pi]$ (since $3\delta < 3\pi/4 < \pi$), Type 0/1/2 bounds including inner Taylor bound $M|t|^{p+1} \le c_0^{-1}\delta (|t|/\rho)$ and dyadic IBP on both $[\rho, 4\delta]$ and $[-4\delta, -\rho]$: **airtight**.
- **§7 (Lemma 7.1, Theorem 7.2):** Verified weak-$*$ decay, $L^1$-compactness of $\{q_{\phi_0}\}$, uniform commutator vanishing on $\mathcal{U}_{\mathrm{rest}}$, shift identity & (SH) (using $|\cot(t/2)| \le 2/|t|$ on $(0, \pi]$), exact index bookkeeping for $m > J(C) + 2C + 2$ ($M_j = m - 1 - j - C \ge 3 \ge 2$), distribution of $\limsup_{m \to \infty}$ over finite $j = 0, \dots, J(C)$ to kill all $o_{C,j}(1)$ commutator errors while preserving $C, J$-independence of $K_{\mathrm{const}}, K_{\mathrm{rest}}, K_{\mathrm{diag}}$, yielding $\delta \ln C \le K_{\mathrm{final}}(\mathcal{M})$ and contradiction for $C > e^{K_{\mathrm{final}}(\mathcal{M})/\delta}$: **airtight**.

---

## 3. Mechanical & Independent Blind Verification (`PASS`)

1. **Author's verifier (`.venv/bin/python -B -W error -u targets/yakaryilmaz-1102.3093-lgt-1qfa/verify.py`):**
   - Exited `0`: all 5 exact $\mathbb{Q}(i)$ suites passed with zero warnings and zero floats.
   - External AST scan (`1,074` lines): imports strictly `ast`, `fractions`, `math` (0 `math.*` attribute calls), `pathlib`, `sys`; `0` float/complex constants, `0` `ast.Div`, `0` negative `Pow`, `0` `float`/`complex`/`pow` calls (only nonnegative integer `Fraction ** n` on L915 and `isinstance(node.value, float)` inside Suite 5).
2. **Independent blind zero-float end-to-end verifier (`scratch/audit_yak1102.py`, pure `fractions.Fraction`, no `math`):**
   - Constructed a completely fresh, maximally adversarial 4-state `1QFA` with $Q_S = \{0,1,2\}$ (state `2` trapped on $b$ and $\dollar$ **with nonzero live-to-trapped leakage** $P_{\mathrm{trap}} S_\omega P_{\mathrm{live}} \neq 0$), $Q_R = \{3\}$, initial state $q_0 = 0 \in Q_S$, $k = |\Omega_n| = 2$ multi-Kraus continuing symbols, complex $\mathbb{Q}(i)$ amplitudes, and right-moving accepting transitions on $a$ and $b$.
   - Exited `0`: verified exact well-formedness, Lemma 1.1 source-cell decomposition and strict monotonicity via raw configuration-space block-triangular superoperator inversion (no Fock space, no trapped elimination), exact Lemma 2.2 trapped-state elimination invariance, exact §4.1 Redheffer identity & adjoint at 3 rational unit-circle points, invertibility of $I - \widetilde{M}_{SS} - z^{-1}\widetilde{M}_{SR}$ at $|z|=1$ and $|z|=9/10$, exact (FR) Laurent recurrence ($n=1..4, b=1..6$), and **zero-truncation infinite-time end-to-end exact $\mathbb{Q}(i)$ equality** between raw configuration-space $p_{\mathrm{acc}, \$}^{(r^2)}(b^n \dollar)$ and trapped-eliminated $G^{(r)}(n, n)_{3, 3}$ (500-digit rational match for $n = 1, 2, 3$)!
3. **Independent numerical harmonic-analysis stress test (Theorem 6.3 & Lemma 7.1(2)):**
   - Tested a periodic $2 \times 2$ Hurwitz Jordan-block touching point with cubic critical phase ($d_\alpha = 3, 2q = 4$) plus a Class B cubic critical point across $M = 20, 100, 400, 1600$ ($N_{\mathrm{FFT}} = 16384$): $\|P_+(A^M)\|_\infty$ remained bounded (`~1.19` diag, `~0.74` off-diag Jordan, `~1.19` Class B) while uniform commutators decayed monotonically (`0.625 -> 0.160`, `0.435 -> 0.109`).

---

## 4. Non-Blocking Minor Exposition Notes

1. **`PROOF.md` L42:** Notes *"no continuing transition moves right from $\dollar$: $R_\omega(\dollar) = 0$ for all $\omega \in \Omega_n$"*; under `arXiv:1102.3093` §2.3 (configurations $Q \times \{1, \dots, |\tilde{w}|\}$ and $Q = Q_S \sqcup Q_R$), in fact $R_\omega(\dollar) = 0$ for all $\omega \in \Omega$ (halting transitions on $\dollar$ also map into $Q_S$, guaranteeing $R_\omega(b)^\dagger E_\omega(\dollar) = 0$ automatically on L62–63).
2. **`PROOF.md` L475 & L482:** Shorthand $g_M(\phi) = \psi(\phi) E_M(\phi)$ absorbs the local holomorphic basis change on one side; strictly, conjugation acts two-sidedly as $\mu_0^M e^{iM\alpha_\ell(\phi)} \chi_r(\phi) V_\ell(\phi) E_{\ell, M}(\phi) W_\ell(\phi)$ (with $|\mu_0^M| = 1$), which satisfies the identical $L^\infty$, derivative $\le C\rho^{-1}$, and $L^1$-TV bounds in $\|\cdot\|_2$ (or entrywise via scalar bumps $\psi_{ab}(\phi) [E_{\ell, M}]_{ab}$).

---

## Gate 3 Handoff

Ready for independent **Gate 3** final novelty audit by idle `watch-3` (strictly distinct from Step-0 Gate 1 `watch-2` and Gate 2 `watch-4`).
