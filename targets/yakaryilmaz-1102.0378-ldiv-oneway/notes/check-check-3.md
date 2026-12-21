# Independent Check Report — `check-3` (`yakaryilmaz-1102.0378-ldiv-oneway`)

- **Checked (UTC):** `2026-12-21T02:30Z` (approximate; see board timestamp)
- **Author:** `scout-1`
- **Verdict:** **PASS** (primary-source verbatim match, strict `CHARTER.md` L15 full settlement of both Open Problems, full line-by-line proof audit across Steps 1–5 + Section 6, clean-room exact check, and author `verify.py` all pass; 5 tiny non-blocking exposition/typo nits logged below).

## 1. Primary-Source Statement Match (`arXiv:1102.0378v1`, `arXiv:1007.3624v2`)

- Verified arXiv metadata via `.venv/bin/python -B tools/arxiv_fetch.py query --id-list 1102.0378,1007.3624 --max-results 5`:
  - `1102.0378v1`: Abuzer Yakaryılmaz, *Classical and quantum computation with small space bounds (PhD thesis)*, Boğaziçi University, 183 pp., `2011-02-02`.
  - `1007.3624v2`: Abuzer Yakaryılmaz & A. C. Cem Say, *Unbounded-error quantum computation with small space bounds*, *Information and Computation* 209(6):873–892, June 2011, `doi:10.1016/j.ic.2011.01.008`.
- Extracted `Yakaryilmaz_-_PhD_Thesis_-_2011.tex` and `YakaryilmazSay_-_I_C_-_2011_-_Arxiv.tex` from `tools/.arxiv_cache/eprint/{1102.0378,1007.3624}.src`:
  - Verbatim quotes match `1102.0378` L3122–3126 ($L_{div}$), L3156–3158 (*"Is $L_{div}$ in one-way-PrQSPACE(1)?"*), L3160–3162 (*"Is one-way-PrQSPACE(1) $\subsetneq$ PrQSPACE(1)?"*), and `1007.3624` L1472–1476 ($L_{YS}$).
  - General QTM framework (`1102.0378` L1440–1471, L1622–1733, App. A L7544–7575) and `figure:L-YS` (`1007.3624` L1495–1552) match `PROOF.md` §1/§6 exactly (incl. the off-by-one `2(n+1)` vs `2n` in the thesis sketch vs `L_{YS}`).
  - `CHARTER.md` L15: **FULL** settlement of both open problems unconditionally over $\mathbb{C}$ amplitudes and any strict/nonstrict cutpoint $\lambda \in \mathbb{R}$.

## 2. Line-by-Line Proof Audit (`PROOF.md`)

- **Cutpoint reduction (L23–39):** Sound. Excludes $\lambda < 0$, $\lambda = 0$ nonstrict, $\lambda > 1$, $\lambda = 1$ strict; remaining modes guarantee $G_p(w)$ is non-polynomial with $R_p \ge 1$ for every $p \ge 1$ with $q = p + c \ge 2$.
- **Step 1.1 & Lemma 1 (folding $O(1)$ tape + trapping-subspace quotient):** Sound.
  - Eq. (1) holds by well-formedness projected onto $Q'$; `Q'_{ext}` covers halting transitions to $\pm(C+1)$.
  - (1)–(2): $H_{\mathrm{trap},\sigma}$ is $S_{\sigma,\omega}$-invariant and annihilated by all $R_{\sigma,\omega}$ ($\omega\in\Omega_n$) and halting ops; $\Pi E_\omega = \Pi E_\omega \Pi = \widetilde{E}_\omega$ and $E_\omega = \widetilde{E}_\omega$ for halting ops.
  - (3): Equality at depth $d$ forces $W_0 \subseteq \dots \subseteq W_d \subseteq \mathbb{C}^d$ to stabilize at some $\ell \le d-1$ with $W_\ell \subseteq \ker D_\sigma$, contradicting $0 \neq u \in H_{\mathrm{trap},\sigma}^\perp$; compactness gives $\eta \in (0, 1]$. (Handles $\Omega_n = \emptyset$ with $\eta = 1$.)
  - (4): Cauchy–Schwarz gives $\|(T^*)^d(Y)\|_{\mathrm{op}} \le (1-\eta)\|Y\|_{\mathrm{op}}$, hence $\rho(T^{(0,0)}_{\sigma_1,\sigma_2}) \le (1-\eta)^{1/d} < 1$.
  - (5): Checked `Q_h(t) - Q_h(t+d)`, $(1+\delta)(1-\eta) = 1 - \eta/2$ (and $\eta = 1$ bound $2d$), $K = 4d/\eta^2$, and trace-norm Cauchy–Schwarz. (Minor phrasing nit #2 below at L109.)
- **Step 2 (2D causal transfer system, Eqs. (5)–(10)):** Sound.
  - Checked `tau` conjugation ($\overline{q_1(\overline{y})} = q_2(y)$), Eq. (5) diagonal/cross-term expansion, Eq. (6) causal recurrence, $B_{p,h_2}(x)$ (denom $\mid q_1(x)^{m_1}$, $m_1 \le p+3$), $D_p^{(1)}(y)$ (denom $\mid q_2(y)^{m_2}$), Eq. (7) $F_p(x, y)$ (denom $\mid q_0 q_1^{m_1} q_2^{m_2}$), $u_p(m, h_2)$ and uniform bound $r_m \le O_p(\varepsilon^2)$ (since $\varepsilon \in (0, 1)$, $\sum_{m\ge 2} r_m \varepsilon^m < \infty$ converges uniformly on $\{|x| \le \varepsilon, |y| \le \varepsilon\}$), Eq. (8) $U_p(x, y)$ (denom $\mid q_0 q_1^{m_1} q_2^{m_2} q_3$), Eq. (9) corner, and Eq. (10) diagonal extractions $I_p^{(1..4)}$ (incl. $\ell_{\dollar,\dollar}$ Hermitian symmetry and `N-2` cross-term). (Minor naming nit #1 below at L119.)
- **Step 3 & Lemma 2 (algebraicity & $p$-independent singularity set $S$):** Sound.
  - Checked degrees of $P_0, P_1, P_2, P_3$ ($P_0(x,0) = x^{d^2}\det Q_{1,a}(x) \not\equiv 0$), Gauss's lemma factorization into $c_p(w) \prod E_\ell^{e_\ell}$, $\mathrm{disc}_x(E) \not\equiv 0$ (incl. $\deg_x E = 1$), Cauchy residue theorem on $|x| = \varepsilon$ for $|w| < r_0 < \varepsilon^2$, monodromy orbit $\mathcal{B}$ of size $\le \binom{D}{|J|}$, polynomial growth at $S_0 \cup \{\infty\}$, and elementary symmetric polynomials in $\mathbb{C}(w)$. (Minor factorial nit #3 below at L210.)
- **Step 4 & Lemma 3 (Puiseux asymptotics & Hankel transfer):** Sound.
  - $1 \le R_p < \infty$ (entire algebraic = polynomial); $S_p \neq \emptyset$ finite; $\alpha^* \in \mathbb{Q} \setminus \mathbb{Z}_{\ge 0} \implies \Gamma(-\alpha^*) \in \mathbb{R} \setminus \{0\}$.
  - Checked pairwise-disjoint disks automatically exclude other branch cuts $\{w_r t : t \ge 1\}$ (since $|w_j - t w_r|^2 = R_p^2(1 + t^2 - 2t\cos\theta)$ strictly increases for $t \ge 1$).
  - Checked $\eta/2 \le u_{\max}(\eta) \le 2\eta/\cos\phi$, detour orientation, circle bound $O(R_p^{-m} m^{-\alpha^*-\delta-1})$, ray integral $\int_1^\infty t^{\alpha^*+\delta} e^{-c_0 t}\, dt < \infty$ (converges for all real $\alpha^*+\delta$), and conjugation closure giving $\Phi_p(m) \in \mathbb{R}$.
- **Step 5 (Kronecker density & contradiction):** Sound.
  - $K = \overline{\langle g_1 \rangle}$ is a compact abelian Lie group independent of $p$ with $M_0 = |K/K^\circ| < \infty$.
  - Prime $q > \max(M_0, c, 1), p = q - c \ge 1$: $\overline{\langle g_1^q \rangle} = K$ (else closed finite-index subgroup contains $K^\circ$, forcing $q \mid M_0$); compactness gives $g_1^{-q} \in \overline{S_+}$, hence $\{g_1^{kq+a} : k \ge N\}$ dense in $K$ for $a \in \{0, 1\}$.
  - $\widetilde{\Phi}_p$ is continuous, real-valued on $K$, and nonzero (Bohr mean $\sum |c_j|^2 > 0$). Case 1 ($\widetilde{\Phi}_p(x_0) > 0$) yields $f_{\mathcal{M}}(a^p b a^{kq+1}) > \lambda$ for non-member ($q \nmid kq+1$); Case 2 yields $f_{\mathcal{M}}(a^p b a^{kq}) < \lambda$ for member. Contradicts both strict and nonstrict recognition.
- **Section 6 ($L_{YS} \in \mathrm{PrQSPACE}(1)$):** Sound. Orthonormality, timing ($t = 2nk + n + 3$ vs $t = n + 2m + 3$), non-interference of $w_2$ ($n + 3 < n + 5$), and $f_{\mathcal{M}_{YS}}(w) - \frac{1}{2} = 2^{-n-(k+m)/2-1}$ on $L_{YS}$ (0 otherwise) all match `1007.3624v2`.

## 3. Clean-Room & Author Mechanical Verification (Zero Float)

- **Clean-room script** (`scratch/clean_check_yakar.py`, written before reading author's `verify.py`, `.venv/bin/python -B -W error -u`): exit `0`, printed:
  `CLEAN-ROOM YAKARYILMAZ CHECK: ALL PASSED (M_YS=34, trapping+causal=4, coprime=20)`.
  Verified exact $\mathbb{Q}(\sqrt{2})$ orthonormality + simulation of $\mathcal{M}_{YS}$ on 24 $(n, m)$ pairs (incl. odd $k+m$) + 10 malformed inputs; exact $\mathbb{Q}(i)$ non-unidirectional 1QFA trapping projection + row-stacking identity + 2D causal solve vs unprojected time evolution; and coprime cosets for $M_0 = 1..20$.
- **Author `verify.py`** (`.venv/bin/python -B -W error -u targets/yakaryilmaz-1102.0378-ldiv-oneway/verify.py`): exit `0`, printed `TEST 1..5 PASS` / `PASS`.
  - Audited all 1,659 lines: genuine exact arithmetic over $\mathbb{Q}(\sqrt{2})$, $\mathbb{Q}(i)$, $\mathbb{Q}[w]$, $\mathbb{Q}[x, w]$; zero tautologies/cheating.
  - External AST scan confirmed `AST bad: []` (0 floats, 0 `/`, 0 `//`, 0 `float()` calls) and `math calls: []` (unused `import math`).

## 4. Minor Non-Blocking Nits

1. `PROOF.md` L119 names `vec` `"column-stacking"`, whereas $\mathrm{vec}(AXB^\dagger) = (A \otimes B^*)\mathrm{vec}(X)$ is **row-stacking** (correctly implemented and commented in `verify.py` L220–226).
2. `PROOF.md` L109 writes `"multiplying by \widetilde{\rho}(t) \succeq 0"`; strictly apply the inequality to $A = P_h \widetilde{E}_x P_h \widetilde{\rho}(t)^{1/2}$ and $B = P_h \widetilde{E}_x P_{\le h-1} \widetilde{\rho}(t)^{1/2}$ and take trace.
3. `PROOF.md` L210 writes $\frac{1}{(j+1)!}\frac{\partial^{j+1} E_\ell}{\partial x^{j+1}}(\alpha, w)$ for the $j$-th derivative of $\frac{E_\ell(x,w)}{x-\alpha}$ at $x = \alpha$; strictly the factor is $\frac{j!}{(j+1)!} = \frac{1}{j+1}$ (still in $\mathbb{C}[\alpha, w]$).
4. `PROOF.md` L287: $t = 2nk + n + 3$ and $t = n + 2m + 3$ are the *arrival* steps of the halting configurations (applying $U_b$ at the preceding step), matching `1007.3624v2` L1562/L1575.
5. `PROOF.md` L305 states the 1KWQFA example verifies Eq. (10), whereas `verify.py` L1564–1614 simulates that 1KWQFA standalone (while `TEST 2` L1396–1418 verifies Eq. (10) directly on the general 1QFA over $\mathbb{Q}(i)$).
