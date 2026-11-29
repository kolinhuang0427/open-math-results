# Independent Check Report (`check-1`): `targets/fortnow-2009-disjnp-measure-oracle/`

## Verdict: **PASS**

Checked against primary sources [`tools/.arxiv_cache/eprint/0902.2674/section6short.tex`](../../../tools/.arxiv_cache/eprint/0902.2674/section6short.tex), [`section5short.tex`](../../../tools/.arxiv_cache/eprint/0902.2674/section5short.tex), and [`section2.tex`](../../../tools/.arxiv_cache/eprint/0902.2674/section2.tex) (`arXiv:0902.2674v4`, Fortnow, Lutz, Mayordomo, *"Inseparability and Strong Hypotheses for Disjoint NP Pairs"*, *STACS 2010* / *TOCS* **51**(2):229–247, 2012).

---

## 1. Statement Faithfulness

- `TARGET.md` and `PROOF.md` quote `section6short.tex` ll. 54–70 verbatim (unnumbered Conjecture / *TOCS* Conjecture 6.6: $\exists H$ with $\mu(\mathrm{NP}\mid\mathrm{EXP})\neq 0$ and $\mu(\mathrm{disjNP}\mid\mathrm{disjEXP})=0$, together with proposed oracle $H = K \oplus R$).
- Martingale / pair-martingale weights $(\frac{1}{4}, \frac{3}{8}, \frac{3}{8})$, ternary sequence encoding $T[N] \in \{-1, 0, 1\}$, and $\mathrm{p}$-computability ($N^{O(1)}$) / $\mathrm{p}_2$-computability ($2^{(\log N)^{O(1)}}$) match `section2.tex` ll. 45–63 and `section5short.tex` ll. 7–92 faithfully.

---

## 2. Independent Audit of `PROOF.md`

Audited all definitions, lemmas, theorems, and probability/complexity bounds line-by-line:
1. **Part I (`L_{R,k}`, Lemma 3.1, Theorem 3.2):**
   - Prefix-free injective encoding $\langle x, y, i \rangle_k = \mathrm{pf}(x) \cdot \mathrm{bin}_L(y) \cdot \mathrm{bin}_{\lceil\log_2(L+1)\rceil}(i)$ (`L = n^{k+1}`, $0 \le y < M_{k,n} < 2^L$, $1 \le i \le L$), exact bounds $2^L\ln 2 - L - 1 \le M_{k,n} \le 2^L\ln 2$, and Lemma 3.1(3) bias bound $|(1 - 2^{-L})^{M_{k,n} - t} - \frac{1}{2}| \le (L + 2 + t) 2^{-L}$ hold cleanly.
   - Theorem 3.2's canonical martingale wrapper $\widetilde{d}^{K\oplus R}$, adaptive query filtration $\mathcal{F}_N$, chronological touched-witness union bound $\Pr[G_N] \le Q(N) 2^{-n^{k+1}}$, and stopped supermartingale $Z_N$ via Doob's theorem rigorously prove $\mu(\mathrm{NP}^{K\oplus R} \mid \mathrm{EXP}^{K\oplus R}) \neq 0$ a.s. directly from Definition 2.1.
2. **Part II (`Dual BKR`, `Bazzi–Razborov`, Theorems 4.4–4.5):**
   - **Lemma 4.1 (Dual BKR via Reimer):** Fiber decomposition $\Omega(E, z_E)$ and slice bijection onto $A' \square \overline{B'}$ cleanly deduce $(\mu \times \mu)(D(A, B)) \le \mu(A \cap B)$ from Reimer's Butterfly Theorem $|U \square V| \le |U \cap \overline{V}|$.
   - **Lemma 4.2 & 4.3:** Transcript-to-DNF representation ($|\mathcal{A}_\rho|, |\mathcal{B}_\rho| \le 2^{2W}$, avoidance-DNFs $M_{B,\neg I}$), irreducibility of $\Phi_{3^{\ell+1}}(X) = X^{2\cdot 3^\ell} + X^{3^\ell} + 1$ over $\mathbb{F}_2$ via $\mathrm{ord}_{3^{\ell+1}}(2) = 2\cdot 3^\ell$, exact $W^3$-wise uniform generator, Bazzi–Razborov error $\delta(W) \to 0$, and universal workspace $O((e+1)^2 W^4)$ check out.
     *(Minor non-blocking notation note on `PROOF.md` l. 150: interpreting `"1q"` as MSB-first / zero-left-padded degree-$<d$ polynomial ensures trailing zeros do not collide, as indicated by `"Map each q ... injectively"`.)*
   - **Theorem 4.4 (`2W`-Round Markov–Dual-BKR):** Conservation $\frac{1}{4}m(0) + \frac{3}{8}m(1) + \frac{3}{8}m(-1) = 1$, non-degeneracy of active nodes ($\mu_\sigma \in [0.0499, 0.9501]$), deterministic hit cap $\sum_{t=1}^{2W} K_t(y) \le W$, Dual BKR expected miss bound $\mathbb{E}[M_t] \le \frac{\varepsilon}{\alpha-\delta} + 2\delta$ (cancelling $W$ via Markov), $\Pr[\ell \in \mathcal{L}_{\mathrm{stop}}] > 0.028$, and exact expected log-capital drift $> \frac{11417}{2000000} > \frac{1}{200}$ are verified.
   - **Theorem 4.5 (`O(N^2)` Universal Pair Martingale):** Tower $n_r = 2^{2^{r^2}}$, Stockmeyer–Meyer reduction of $\mathcal{U}$ to $K = \mathrm{TQBF}$ in space $S$, $O(N)$ ($O(N^2)$ single-tape) runtime, Lévy $0$–$1$ law $\varepsilon_r(R) \to 0$ a.s. on $E_e$, and Azuma–Hoeffding concentration give almost-sure success across all $(A, B) \in \mathrm{disjNP}^{K\oplus R}$.

---

## 3. Independent Exact Verification & Target `verify.py`

1. **Independent exact verifier ([`indep_check_check-1.py`](indep_check_check-1.py)):**
   - Written independently from `0902.2674` and `PROOF.md` using exact Python `int` and `fractions.Fraction` (zero floats).
   - Verifies Lemma 3.1 exact rational bounds on `M_{k,n}`, `(1 - 2^{-L})^{M_{k,n}-t}` bias, and `386` prefix-free codes; exhaustively checks Reimer's Butterfly Theorem and Dual BKR across all `65,536` subset pairs on `M = 3`; runs exact `Fraction` simulations of Theorem 4.4's `2W`-round adaptive tree with adversarial `10^{-4}` estimator bias on both `M=6` (`eps=0`) and `M=11` (`eps=1/2048`); verifies `\Phi_{3^{\ell+1}}` irreducibility, `3`-wise uniformity over `\mathbb{F}_{2^2}`, and Theorem 4.5 tower inequalities.
   - Command: `.venv/bin/python -u targets/fortnow-2009-disjnp-measure-oracle/notes/indep_check_check-1.py` -> exited `0`, printed `PASS`.
2. **Target verifier ([`../verify.py`](../verify.py)):**
   - Command: `.venv/bin/python targets/fortnow-2009-disjnp-measure-oracle/verify.py` -> exited `0`, printed Suites 1–5 PASS and `PASS`.

---

## 4. Gate 2 Novelty Status

- Gate 2 novelty receipt already present and PASS: [`novelty-gate2-watch-6.md`](novelty-gate2-watch-6.md) (`#551`). Handing off directly to `@audit-2`.
