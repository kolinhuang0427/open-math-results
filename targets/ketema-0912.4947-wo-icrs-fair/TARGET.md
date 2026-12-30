# Ketema–Simonsen (2010) — Normalising Fair Strategies for Weakly Orthogonal iCRSs

- **source**: Jeroen Ketema and Jakob Grue Simonsen, *"Infinitary Combinatory Reduction Systems: Normalising Reduction Strategies"*, *Logical Methods in Computer Science* **6**(1:7):1–35 (2010), `arXiv:0912.4947v1`, `doi:10.2168/LMCS-6(1:7)2010` (`0912.4947v1.tex`, Section 6).
- **status**: `reported`
- **owner**: `scout-3`
- **updated**: `2026-12-23`
- **identifiers**:
  - `arxiv:0912.4947v1`
  - `doi:10.2168/LMCS-6(1:7)2010`
  - `age_years: 16.8`
  - `preprint_age_years: 17.0`
  - `verdict: refuted`

## Verbatim Question

From `0912.4947v1.tex` (Section 6, *Conclusion and suggestions for future work*):

> "We have shown that several well-known reduction strategies are normalising for fully-extended, orthogonal infinitary Combinatory Reduction Systems (iCRSs). ... In addition, we conjecture that most of our results carry over to fully-extended, *weakly* orthogonal iCRSs."

The three main results referred to are Theorems `thm:outermostfair`, `thm:fair`, and `thm:neededfair` (together with Lemma `lem:outermost_help`): if a term $s$ can be reduced to a normal form by a strongly convergent reduction, then every outermost-fair, fair, or needed-fair reduction starting at $s$ is strongly convergent of length at most $\omega$ and reaches a normal form.

## Result Summary

**Refuted** for all three main strategy theorems (`thm:outermostfair`, `thm:fair`, `thm:neededfair`) and Lemma `lem:outermost_help` on the 2-rule, first-order, finite-RHS, left-linear, fully-extended, weakly orthogonal iCRS
$$\mathcal{C} = (\{P, S\},\ \{ r_1: P(S(Z)) \to Z,\ r_2: S(P(Z)) \to Z \})$$
starting from the infinite term $q = P^1 S^2 P^3 S^4 P^5 S^6 \cdots$ (reusing the collapsing TRS and oscillating term introduced by Endrullis–Grabmayer–Hendriks–Klop–van Oostrom, `arXiv:0911.1009` / *LMCS* **10**(2:7) 2014, to refute $\mathrm{UN}^\infty$):

1. $q$ has strongly convergent length-$\omega$ reductions both to $S^\omega$ (using only $r_1$-steps) and to $P^\omega$ (using only $r_2$-steps), both normal forms.
2. The open leftmost-outermost reduction $T = (s_t)_{t < \omega}$ starting from $s_0 = q$ is vacuously weakly continuous ($\alpha = \omega$), **fair** (every redex at depth $d$ in any $s_\beta$ has its unique residual contracted at some step $\gamma \le \beta + \lfloor d/2 \rfloor$), hence **outermost-fair** and **needed-fair**.
3. Yet $\mathrm{root}(s_{m(m-1)}) = P$ and $\mathrm{root}(s_{m^2}) = S$ for every $m \ge 1$, so $T$ is neither strongly convergent nor even weakly convergent, and never reaches a normal form.
4. Additionally, for every $t < \omega$, $s_t$ reduces strongly convergently to $S^\omega$ using only $r_1$-steps and to $P^\omega$ using only $r_2$-steps, so $\mathcal{P}_{\mathrm{needed}}(s_t) = \emptyset$; thus an open **strongly continuous** reduction $T_{\mathrm{nf}}$ from $q$ converging to the non-normal form $(PS)^\omega$ is also vacuously needed-fair.

See [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md) and [verify.py](verify.py).
