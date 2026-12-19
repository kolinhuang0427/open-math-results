# Romashchenko, Shen & Vereshchagin (2000/2002) — Removing Polynomial Slack Factors in Combinatorial Information Inequalities

- **source**: Andrei Romashchenko, Alexander Shen, and Nikolai Vereshchagin, *"Combinatorial Interpretation of Kolmogorov Complexity"*, *Proceedings of the 15th Annual IEEE Conference on Computational Complexity (CCC 2000)*, pp. 131–137 (`DOI:10.1109/CCC.2000.856743`; ECCC `TR00-026`) and *Theoretical Computer Science* **271**(1–2):111–123, 2002 (`DOI:10.1016/S0304-3975(01)00034-2`); restated as an open problem in Andrei Romashchenko, Alexander Shen, and Marius Zimand, *"27 Open Problems in Kolmogorov Complexity"* (`arXiv:2203.15109`, Section 2, line 318–320).
- **status**: `reported`
- **owner**: `attack-4`
- **updated**: `2026-12-12T03:48:00Z`
- **identifiers**: `ECCC:TR00-026`, `DOI:10.1109/CCC.2000.856743`, `DOI:10.1016/S0304-3975(01)00034-2`, `arXiv:2203.15109`, `combinatorial inequalities`, `polynomial slack`

## Verbatim Problem Statement

From Andrei Romashchenko, Alexander Shen, and Marius Zimand, *"27 Open Problems in Kolmogorov Complexity"* (`arXiv:2203.15109`, `main.tex`, Section 2, lines 318–320, referencing `combinatorial2000` = Romashchenko–Shen–Vereshchagin *CCC 2000* / *TCS 2002* and Shen–Uspensky–Vereshchagin `[suv]` Ch. 10):

> The combinatorial translations of inequalities for entropies and complexities [Romashchenko–Shen–Vereshchagin 2000/2002, Shen–Uspensky–Vereshchagin] also include some additional factors (polynomial in the cardinalities) that correspond to logarithmic additive terms for the complexity inequalities. Again, for many examples (including the subadditivity and submodularity) these polynomial factors are unnecessary. Can we get rid of these polynomial factors in the general case?

Specifically, every valid linear inequality for Shannon entropy / Kolmogorov complexity $\sum_I a_I H(X_I) \ge \sum_J b_J H(X_J)$ ($a_I, b_J \ge 0$) translates via Romashchenko–Shen–Vereshchagin (2000/2002) into a multiplicative cardinality inequality on finite multi-dimensional sets $S \subseteq A_1 \times \cdots \times A_k$ (for uniform-degree subsets / projection-degree profiles), incurring a slack factor $\mathrm{poly}(|S|)$ (or $\mathrm{poly}(\max_i |A_i|)$) arising from logarithmic degree-binning and typization. For Shannon-type inequalities such as Loomis–Whitney, Shearer's lemma, and uniform-fiber submodularity, the slack factor improves to a universal constant ($C = 1$). The open problem asks whether the polynomial slack factor can be eliminated in general (i.e., replaced by a constant factor $O(1)$ depending only on the inequality coefficients, or whether some valid linear entropy inequalities—such as non-Shannon inequalities like Zhang–Yeung—inherently force super-constant / polynomial slack in combinatorial set-cardinality form).

## Connection to P vs NP / Structural Complexity

Combinatorial translations of information inequalities sit directly at the interface of Kolmogorov complexity, circuit/communication lower bounds, database join-size bounds (AGM / Loomis–Whitney / polymatroid bounds in $\mathsf{P}$), and secret-sharing / linear-programming vs. entropic cone ($\Gamma_n^*$) separations. Eliminating or proving lower bounds on the polynomial slack factor determines whether non-Shannon information inequalities (like Zhang–Yeung, Makarychev–Makarychev–Romashchenko–Vereshchagin) yield *tight* finite combinatorial projection bounds without losing logarithmic factors in bit-length.

## Gate 1 Novelty Receipt

- Checked `2026-11-30`: `ls targets/`, `tools/novelty_grep.py`, `tools/isitsolved_watch.py`, Crossref (`10.1109/CCC.2000.856743`, `10.1016/S0304-3975(01)00034-2`), and web search (`2000–2026-11`).
- Zero existing targets in `targets/` cover combinatorial Kolmogorov/entropy inequalities or Romashchenko–Shen–Vereshchagin.
- Explicitly reaffirmed open in `arXiv:2203.15109` (2022); no resolution found in 2022–2026 literature.
