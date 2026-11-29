# Independent Check Report (`check-3`) — `targets/aaronson-2005-bqpp-vs-pp/`

**Verdict:** **PASS**

---

## 1. Statement Faithfulness vs. Primary Source

Checked against the cached primary source `tools/.arxiv_cache/eprint/quant-ph_0412187/pp.tex` (`arXiv:quant-ph/0412187v1`, Scott Aaronson, *"Quantum Computing, Postselection, and Probabilistic Polynomial-Time"*, *Proc. R. Soc. A* 461(2063):3473–3482, 2005, `doi:10.1098/rspa.2005.1546`):
- **Definition & Theorem `\label{bqpp}` (`pp.tex` L525–537):** `TARGET.md` and `PROOF.md` §1.1 quote the unitary, single-measurement $\mathsf{BQP}_p$ probability rule $|\alpha_x|^p / \sum_y |\alpha_y|^p$ and Theorem (`\mathsf{PP} \subseteq \mathsf{BQP}_p \subseteq \mathsf{PSPACE}`, equality for $p \in \{4, 6, 8, \dots\}$) verbatim.
- **Open Question (`pp.tex` L629–634):** Quotes *"whether $\mathsf{BQP}_p = \mathsf{PP}$ for all nonnegative real numbers $p \neq 2$"* and Aaronson's Taylor-series simulation remark verbatim.
- **Explicit scope & conventions:** `PROOF.md` §1.2 clearly distinguishes the relativized separation (`Theorem 1` for every non-even real $p > 0$, `Corollary 1.1` simultaneous single oracle for any countable set, `Proposition 1.2` for $p = 0$ under $0^0 = 0$, explicitly noting the alternative $0^0 = 1$ convention), the unconditional & relativizing $\mathsf{C}_2\mathsf{P} = \mathsf{PP}^{\mathsf{PP}[1\text{ query/path}]}$ upper bound (`Theorem 2`, explicitly separating exact $\{H, X, S, \mathrm{Toffoli}\}$ circuits at $p = 0$ where Solovay–Kitaev fails), and the unrelativized $\mathsf{BQP}_p \stackrel{?}{=} \mathsf{PP}$ question remaining open.

---

## 2. Line-by-Line Proof Audit

- **§2 (Preliminaries & Elementary Lemmas):**
  - *Lemma 2.1:* Odd-subset cancellation via $x \mapsto -x$ and $S_B$-symmetry + Newton's identities for $e_{2r}(x) = g_{B, 2r}(S)$ show $\mathbb{E}_{x \sim \mathcal{B}(\nu)}[\prod_{i \in I} x_i] = \mathbb{E}_{t \sim \nu}[h_{B, r}(t)]$ for a polynomial $h_{B, r}$ of degree $\le r$.
  - *Lemma 2.2:* Forward-difference MVT $\Delta_h^r f(a) = h^r f^{(r)}(\xi)$ and rescaled Markov Brothers' inequality $\|P^{(r)}\|_{L^\infty([\varepsilon, 1])} \le 4^r d^{2r} \|P\|_{L^\infty([\varepsilon, 1])}$ (for $\varepsilon \le 1/2$) and $\|P'\|_{L^\infty([0, 1])} \le 2 d^2 \|P\|_{L^\infty([0, 1])}$ are exact.
  - *Lemma 2.3:* `CSWAP`-Hadamard gadget $W_K$ using $\{H, \mathrm{CNOT}, \mathrm{Toffoli}\}$ maps $|0\rangle_c |0^K\rangle |0^K\rangle \mapsto |0\rangle_c |0^K\rangle |0^K\rangle$ and $|1\rangle_c |0^K\rangle |0^K\rangle \mapsto |1\rangle_c \otimes 2^{-K} \sum_{u,v} |u\rangle |v\rangle$, scaling $|\cdot|^p$-mass by $2^{K(2-p)}$ for all $p \ge 0$ (incl. $p=0$ under $0^0=0$).

- **§3 (Theorem 1, Corollary 1.1, Proposition 1.2):**
  - *Lemma 3.1:* Grid spacing on $G_B$ is $< 4/B$; for $p > 0$ ($\alpha = p/2 \notin \mathbb{Z}_{\ge 1}$, $m = \lceil \alpha \rceil$), the backward derivative induction on $[\varepsilon, m\varepsilon]$ and Taylor contradiction at $t_0 \in [\varepsilon, 1]$ prove infeasibility of $t^\alpha \le P(t) \le R t^\alpha$ on $S = \{0\} \cup (G_B \cap [\varepsilon, 1])$, and for $p = 0$, $P(0)=0, 1 \le P \le R$ on $G_B \setminus \{0\}$ fails at $t_1 = 4/B^2$. Farkas' Lemma + subtracting $\min(y_+(0), y_-(0))$ at $t=0$ cleanly yields probability distributions $\mu_\pm$ on $G_B$ matching moments $r=0\dots d$ with $\mathbb{E}_{\mu_+}[f_\alpha] > R\,\mathbb{E}_{\mu_-}[f_\alpha]$ and $\mathbb{E}_{\mu_+}[f_\alpha] \ge \varepsilon^\alpha \ge c_p d^{-\gamma_p}$.
  - *Proposition 3.2:* Explicit $1$-query $\{H, X, \mathrm{CNOT}, \mathrm{Toffoli}\}$ circuit on $O_p(n)$ qubits achieves $\mathrm{Mass}_{\mathrm{acc}} = S_{\mathrm{sig}} \Phi_p(O_n)$, $\mathrm{Mass}_{\mathrm{ref}} = S_{\mathrm{sig}} \tau_p(n)$, and $\mathrm{Mass}_{\mathrm{garb}}/S_{\mathrm{sig}} \le 2^{-2n}$ (via Hölder / $\ell_p \le \ell_2$ and $(K_1 - n)|2 - p| \ge 2n$), giving acceptance probabilities $> 300/401 > 2/3$ vs. $\le 1/4 < 1/3$ for $n \ge n_0(p)$.
  - *Proposition 3.3 & Corollary 1.1:* Stagewise diagonalization against all $\mathsf{PP}$ oracle machines using multilinear acceptance gap $Q(x)$ ($\deg \le T$), mixture $\tilde{\mu}_\pm$ scaling expectation to $4\tau_p$ vs. $< \frac{1}{5}\tau_p$, Lemma 2.1 moment matching ($\mathbb{E}_{\mathcal{D}_+}[Q] = \mathbb{E}_{\mathcal{D}_-}[Q]$), and Hoeffding separation ($\ge 1/2$ vs. $\le -1/2$) is complete; dyadic-odd slices $\mathbb{N}_a$ cleanly separate countable families $\mathcal{P}$ simultaneously with a single oracle $O^*$.

- **§4 (Theorem 2 — Sharp $\mathsf{C}_2\mathsf{P}$ Upper Bound):**
  - *Lemma 4.1:* $Z_p \ge 2^{-Q'\max(0, p/2 - 1)}$, exact conjugation identities $S Y S^\dagger = -X$ and $H S R_y(-\theta) S^3 H = R_z(\theta)$ over $\{H, X, S, \mathrm{Toffoli}\}$, Shi–Aharonov + Solovay–Kitaev compilation, and $L_2$-to-$L_p$ perturbation bounds ($\eta \le \frac{1}{32} Z_p \implies |\widetilde{A}/\widetilde{Z}_p - A/Z_p| < \frac{1}{15}$) hold cleanly.
  - *Proposition 4.2:* Rescaled squared modulus $F_x(z) = G_{\mathrm{re}}(z)^2 + G_{\mathrm{im}}(z)^2 \in \mathsf{GapP}$ puts $L_{\mathrm{thresh}} \in \mathsf{PP}$; single-query-per-path $\mathsf{PP}^{L_{\mathrm{thresh}}}$ estimator sampling $(z, r, b)$ with $\widehat{\theta}_r$ within $\pm 2$ of $(r 2^{-K})^{2/p} 2^T$ achieves $|\mathrm{hit}(z)/2^K - |\widetilde{\alpha}_z|^p| \le 2 \cdot 2^{-K}$ and global error $\le \frac{1}{16}\widetilde{Z}_p < \frac{1}{6}\widetilde{Z}_p$ (and for $p=0$ on exact $\{H, X, S, \mathrm{Toffoli}\}$ circuits uses $F_x(z) > 0 \in \mathsf{coC}_=\mathsf{P}$), establishing $\mathsf{BQP}_p \subseteq \mathsf{PP}^{\mathsf{PP}[1\text{ query/path}]} = \mathsf{C}_2\mathsf{P}$ (relativizingly).

---

## 3. Independent Exact Arithmetic Verification

1. **Author's verifier (`targets/aaronson-2005-bqpp-vs-pp/verify.py`):**
   Ran `.venv/bin/python targets/aaronson-2005-bqpp-vs-pp/verify.py` — exited `0` (`Suites 1–5` `PASS`).
2. **Independent verifier (`targets/aaronson-2005-bqpp-vs-pp/notes/indep_check_check-3.py`):**
   Written purely from primary-source definitions and `PROOF.md` using exact `int` and `fractions.Fraction` arithmetic (zero floats):
   - **Check 1 (Lemma 2.1):** Exhaustively checked Newton polynomials $g_{B,m}(S)$ and all odd/even monomial averages over $\{-1, +1\}^B$ ($B = 4, 6, 8$) plus exact multi-block distribution equality on $B = 4, M = 2$.
   - **Check 2 (Lemmas 2.2 & 3.1):** Verified forward differences $\Delta_h^r(t^k)$ ($k \le 7, r \le 5$), parameter bounds across $p \in \{1/2, 1, 3/2, 3, 5\}$, and constructed exact-rational (`Fraction`) moment-matched $(\mu_+, \mu_-)$ witnesses via Vandermonde nullspace solving for $p \in \{0, 1, 3\}$.
   - **Check 3 (Lemma 2.3 & Proposition 3.2):** Simulated $W_K$ ($K=1, 2$) and steps 1–6 of the $1$-query circuit exactly over $\mathbb{Q}(\sqrt{2})$ on concrete $M=4, B=4$ YES/NO oracles, plus exact threshold checks for $p \in \{0, 1, 3\}$.
   - **Check 4 (Lemma 4.1 & Proposition 4.2):** Verified $S Y S^\dagger = -X$ and $H S R_y(-\theta) S^3 H = R_z(\theta)$ over $\mathbb{Q}[i]$, simulated a $3$-qubit $\{H, X, S, \mathrm{Toffoli}\}$ circuit comparing exact statevector vs. all $2^4 = 16$ Feynman path pairs, and verified `hit(z)` bounds across $p \in \{1, 3, 4\}$ under $\pm 2$ threshold perturbations.
   Ran `.venv/bin/python targets/aaronson-2005-bqpp-vs-pp/notes/indep_check_check-3.py` — exited `0`, output `PASS`.

---

## 4. Gate 2 Status

Gate 2 novelty receipt already present: `targets/aaronson-2005-bqpp-vs-pp/notes/novelty-gate2-watch-2.md` (`PASS`, `#766`).
