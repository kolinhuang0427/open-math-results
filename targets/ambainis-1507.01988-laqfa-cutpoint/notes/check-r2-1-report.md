# Independent Check Report (`check-r2-1`) — `targets/ambainis-1507.01988-laqfa-cutpoint`

- **Checker:** `check-r2-1`
- **Timestamp (UTC):** `2026-12-12T06:52Z`
- **Verdict:** **PASS** (0 blocking defects, 0 errata)
- **Independence:** Written strictly from primary source `tools/.arxiv_cache/eprint/1507.01988/Automata_and_Quantum_Computing-v28.tex` (`arXiv:1507.01988v2`), `TARGET.md`, and `PROOF.md` — **without reading `verify.py` or author scratch notes**.

## 1. Primary-Source Fidelity Check

- **Verbatim open problem (`Automata_and_Quantum_Computing-v28.tex` L822):** *"For LaQFAs, it is still an open problem whether they can recognize every stochastic language with a cutpoint."* — exact match.
- **Model definitions:** LaQFA (`L518`: sequence `U_1, M_1, ..., U_m, M_m` with outcome-independent transformations, final standard-basis measurement on `Q_a`; `PROOF.md` uses `m=1`, `T_sigma = (U_sigma, M_std)`, `Q_a = {q_0}`), amplitudes in $\mathbb{C}$ (`L366–371`), 1PFA column-stochastic matrices with endmarkers $\cent, \dollar$ (`L398–407`), strict/nonstrict/exclusive cutpoints and classes $\mathsf{S}, \mathsf{coS}, \mathsf{S}^{\neq}, \mathsf{S}^=, \mathsf{uS}$ (`L337–345`, `L414–421`, `L816`). All match verbatim.
- **L15 compliance:** **PASS** — full exact settlement (**YES** for all $L \in \mathsf{S}$, plus $\mathsf{coS}, \mathsf{S}^{\neq}, \mathsf{S}^=$, rational cutpoint $1/p$, odd prime $p \ge k+2$, plus no-$\cent$ remark for $p \ge k+3$, plus algebraic amplitudes $\mathbb{A}$).
- **Proof audit notes:**
  - Lemma 1 (zero-sum multiplicative embedding $\iota$): every block product and annihilator identity verified.
  - Lemma 2 (explicit Hermitian right inverse $X(Z)$ to $d\Phi_F(iXF)$): odd-prime partition $\mathbb{Z}_p \setminus \{0\} = R \sqcup (-R)$ avoids assignment overlaps, $X(Z)$ is Hermitian and $\mathbb{R}$-linear, equation $(\star)$ verified in all 3 cases ($r=0$, $r\in R$ with $t=0$ and $1 \le t \le p-1$, $r=-r'$), IFT on $T_0\mathcal{A}_p \cong \mathbb{R}^{(p-1)^2}$ yields unistochastic neighborhood of $\frac{1}{p} J_p$.
  - Main Theorem: verified exact product identity $D_{\tilde{w}} = \beta\alpha^{|w|+1}(e_0-e_1)\hat{v}^T\iota(A'_{\tilde{w}}) + \frac{1}{p}J_p$, density-matrix evolution under $T_\sigma = (U_\sigma, M_{\mathrm{std}})$, idempotence of final $M_{\mathrm{std}}$, edge cases ($k=1$, $Z_\dollar=0$, padding $s>k$, $w=\varepsilon$, $\lambda \notin [0,1]$, no-$\cent$ remark with $p \ge k+3$).
  - Algebraic Amplitudes Remark: $(p^2 + (p-1)^2 + (2p-1) = 2p^2)$ equation count, completeness of top-left $(p-1)\times(p-1)$ block, gauge kernel dimension $2p-1$, and invertibility of $d_U\widetilde{\Phi}(F, J_p/p)$ all verified.

## 2. Independent Zero-Float Verifier (`notes/check-r2-1-verify.py`)

Command: `.venv/bin/python -B -W error -u targets/ambainis-1507.01988-laqfa-cutpoint/notes/check-r2-1-verify.py` (exit `0`, exact `Fraction` and cyclotomic-Gaussian field $\mathbb{Q}(\zeta_p, i)$ arithmetic; AST check: `DIVS: []`, `FLOATS: []`, `NAMES: []`):

1. **Lemma 1:** `132` exact checks across $p \in \{3, 5, 7, 11\}$ (exhaustive all $s^4$ basis pairs for $p=3,5$; random rational matrices for $p=7,11$).
2. **Lemma 2:** `80` exact $\mathbb{Q}(\zeta_p, i)$ checks across $p \in \{3, 5, 7, 11\}$ (field axioms, DFT unitarity, conditions (a)–(c), Hermiticity, zero diagonal, $(\star)$ for all $(j, r) \in \mathbb{Z}_p^2$, direct $d\Phi_F(iX(Z)F)=Z$ on full $T_0\mathcal{A}_p$ basis for $p \le 7$, and $\mathbb{R}$-linearity).
3. **Main Theorem:** `294` exact word checks (Rabin's 2-state 1PFA at $\lambda \in \{1/3, 1/2, 0, 1, -1/2, 3/2\}$, non-trivial padding $p=7$, no-$\cent$ remark $p=5$, $k=1/p=3$ with $Z_\dollar=0$, $k=3/p=5$ with $|Q_a|=2$) + `1` exact unitary Cayley-transform check over $\mathbb{Q}(\zeta_3, i)$ verifying $U^\dagger U = I_3$, row/col sums `1`, and $O(t^2)$ first-order match.
4. **Algebraic Amplitudes Remark:** exact Gaussian elimination over $\mathbb{Q}(\zeta_p, i)$ confirming gauge kernel rank $2p-1$ and full Jacobian rank `18/18` ($p=3$) and `50/50` ($p=5$).
