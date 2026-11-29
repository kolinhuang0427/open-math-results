# Independent Verification Report — `targets/yamakami-2004-ph-immune-simple-oracle/`

- **Checker:** `check-1` (independent corroboration alongside `check-2`)
- **Verdict:** **PASS**
- **Primary Source:** `tools/.arxiv_cache/eprint/cs_0407015/main.tex` (`arXiv:cs/0407015v1`, Section 7 Item 5, line 1793; definitions in §2–§3, lines 544–547, 600–613)
- **Gate 2 Receipt:** `targets/yamakami-2004-ph-immune-simple-oracle/notes/novelty-gate2-watch-4.md` (**PASS**, verified by `watch-4`)

---

## 1. Statement Faithfulness Check

Verified `TARGET.md` and `PROOF.md` against `tools/.arxiv_cache/eprint/cs_0407015/main.tex`:

- Line 1793 of `main.tex` asks for a relativized world where a $(\Sigma_k^p \cap \Pi_k^p)$-immune $\Sigma_k^p$-simple set exists for every $k \ge 2$.
- Definitions of $\Sigma_k^{\mathrm{P}}(A)$, $\Pi_k^{\mathrm{P}}(A)$, $\mathcal{C}$-immunity, and $\mathcal{C}$-simplicity in `PROOF.md` match `main.tex` lines 544–547 and 600–613 verbatim.
- `PROOF.md` Theorem 1 produces a single oracle $A \subseteq \{0, 1\}^*$ (with $\mu$-measure $1$) yielding $S_k^A \in \Sigma_k^{\mathrm{P}}(A)$ simultaneously $\Sigma_k^{\mathrm{P}}(A)$-simple and $\Pi_k^{\mathrm{P}}(A)$-immune (hence $(\Sigma_k^{\mathrm{P}}(A) \cap \Pi_k^{\mathrm{P}}(A))$-immune) for all $k \ge 1$.
- **No statement drift or missing hypotheses** detected.

---

## 2. Independent Mathematical Audit of `PROOF.md`

- **Lemma 2.1 (Block Switching Lemma):** Strengthened induction on $(m, s)$ with $\mathrm{Forced}(D, \rho)$-conditioning, block projection $\pi(\rho)$, Case A / Case B split on $Y(\rho)$, $Y_1 / Y_2$ partition, injective map $\Phi_{\vec{S}}$ into $F \land \neg\mathrm{Forced}(C_1)$, and exact Radon–Nikodym ratios $(q/(1-q))^{|S_i|+1}$ / $(q/(1-q))^{|S_i|}$ verify completely. Symmetry negation + input flip swaps $t$-CNF/$t$-DNF and $R_{q,\mathcal{B}}^+$/$R_{q,\mathcal{B}}^-$ preserving $\mathrm{DT}(G|_{\pi(\rho)})$.
- **Lemma 2.2 (Weight-$\{0,1\}$ Distribution):** One-sided correlation bounds for $t$-DNFs ($\Pr[C=1 \land \mathrm{OR}=0] \le 2\Pr[C=1 \land \mathrm{OR}=1]$) and collections of $t$-CNFs ($\Pr[A=1 \land \mathrm{OR}=1] \le \Pr[A=1 \land \mathrm{OR}=0] + |\mathcal{X}| t / (2m)$) hold for $1 \le t \le m/2$.
- **Lemma 2.3 (Purely Rational Product Supermartingale):** $Y_M$ is a valid nonnegative supermartingale ($\mathbb{E}[Y_{m+1} \mid \mathcal{G}_{m-1}] \le Y_m$ a.s. when $E_m \cap H_m = \emptyset$), $\prod (1 + \varepsilon_m/2) \le 2$ for $\sum \varepsilon_m \le 1$, and Markov's inequality yields $\Pr[\mathcal{B}_\infty] = 0$.
- **Section 4 (`Fact 4.1`, `D_{k,j}`, `Lemma 2.4`, `Theorem 1`):**
  - Alternating tree collapse preserves $F_k^{(j)}(Z) = \mathrm{OR}_{m_1'}(u)$ on $\mathcal{E}_{\mathrm{good}}$.
  - All switching, Chernoff, union, and `Exact Locality Fact` ($D = \lceil \log_2(c+1) \rceil + 1$) bounds verify; residue-class filtration $R_r$ and Fubini measurability on finite cylinder events are rigorous.
  - **Minor remark (non-fatal):** In `Fact 4.1(2)` (`PROOF.md` line 191), the upper bound $|z| = k + j + 2 + k t_j^3 \le (k+3) t_j^3$ requires $k + j + 2 \le 3 t_j^3$ (which fails for $j = 0, k \ge 23$, e.g., $23 + 0 + 2 + 23 \cdot 8 = 209 > 26 \cdot 8 = 208$, whereas it holds for every band $t_j \ge n_0(k, c)$ used in Lemma 2.4 and Theorem 1, and `Fact 4.1(3)` only uses $O_k(|x|^3)$ while `Exact Locality Fact` only uses $|z| > t_{j'}^3$).

---

## 3. Independent Exact Verification & Target Verifier Output

1. **Independent check (`targets/yamakami-2004-ph-immune-simple-oracle/notes/indep_check_check-1.py`):**
   - Exact `Fraction` brute-force checks of Lemma 2.1 (`R^+` and `R^-`, `DT(G|_pi(rho))`, Factor-1 bijection $\Phi_{\vec{S}}$), Lemma 2.2, Lemma 2.3 (adaptive supermartingale), Section 4.2 tree collapse propagation, and integer inequality checks across $(k, c) \in \{1..12\}^2$.
   - Output (`exit 0`):
     ```text
     [indep] Lemma 2.1 (Block Switching Lemma, R^+ and R^-, Phi_S bijection) passed
     [indep] Lemma 2.2 (weight-{0,1} one-sided t-DNF and t-CNF bounds) passed
     [indep] Lemma 2.3 (purely rational product supermartingale) passed
     [indep] Section 4.2 tree collapse & backward propagation passed
     [indep] Lemma 2.4, Exact Locality, and Proposition 5.1 arithmetic bounds passed
     PASS
     ```

2. **Target verifier (`targets/yamakami-2004-ph-immune-simple-oracle/verify.py`):**
   - Output (`exit 0`):
     ```text
     Suite 1 PASS: Lemma 2.1 Factor-1 bijection Phi_S & (B3) verified on all 7 nonempty Y, plus 36 exact full-space DT(G|_pi(rho)) switching checks.
     Suite 2 PASS: Lemma 2.2 verified on 54 t-DNF and 72 t-CNF family tests (including tight equality cases).
     Suite 3 PASS: Lemma 2.3 rational denominator bound, exact adaptive supermartingale E[Y_{m+1}|G_{m-1}]<=Y_m (81-leaf tree), and Markov bounds 2*(2/3)^T verified.
     Suite 4 PASS: Fact 4.1 encoding, 60 locality checks, rational Chernoff (5/2)^4 > 32, and 160 exact Lemma 2.4 threshold checks across k=1..10, c=1..8.
     Suite 5 PASS: Proposition 5.1 exact M_kill / N_kill summability-vs-divergence brackets verified for n=2^4..2^20.
     PASS
     ```
