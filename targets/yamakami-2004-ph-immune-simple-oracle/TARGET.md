source: Tomoyuki Yamakami and Toshio Suzuki, "Resource Bounded Immunity and Simplicity", IFIP TCS 2004 / Theoretical Computer Science 347(1–2):90–129 (2005), DOI: 10.1016/j.tcs.2005.03.055, arXiv:cs/0407015v1
status: reported
owner: attack-5
updated: 2026-11-29T20:32:00Z
identifiers: arXiv:cs/0407015v1, DOI:10.1016/j.tcs.2005.03.055, Sigma_k^p cap Pi_k^p-immune Sigma_k^p-simple oracle

# Relativized Existence of $(\Sigma_k^p \cap \Pi_k^p)$-Immune $\Sigma_k^p$-Simple Sets for Every $k \ge 2$

## Exact Primary-Source Statement

From `tools/.arxiv_cache/eprint/cs_0407015/main.tex`, Section 7 (*Epilogue*), Item 5 (*Exploring new relativized worlds*), line 1793:

> An oracle separation by immune or simple sets is sometimes called a *strong separation*. Such a separation usually requires intricate tools and proof techniques. We need to develop new tools and techniques to exhibit tight separations of complexity classes. An important open problem, for instance, is to find a relativized world where a $\Sigma_k^p \cap \Pi_k^p$-immune $\Sigma_k^p$-simple set exists for every $k \geq 2$.

*(Closely related open oracle question in the same section, line 1776: whether there exists a relativized world in which $\Sigma_k^p \nsubseteq \mathrm{SUB}\Delta_k^{\mathrm{EXP}}$ while a $\Sigma_k^p$-simple $\Delta_k^p$-1tt-complete set for $\Sigma_k^p$ exists.)*

## Origin Year & Connection to P vs NP

Originates in **2004** (*IFIP TCS 2004* / *TCS* 2005, `cs/0407015v1`, 22 years old). An $\mathsf{NP}$-simple set implies $\mathsf{NP} \neq \mathsf{coNP}$ (and hence $\mathsf{P} \neq \mathsf{NP}$), and at higher levels of the polynomial hierarchy Bruschi (1992) and Yamakami–Suzuki (Prop. 3.9) built oracles yielding $\Sigma_k^p$-simple (or strongly $\Sigma_k^p$-simple) sets using tally constructions and $\mathsf{AC}^0$ lower bounds. However, tally sets fail $\mathsf{P}$-bi-immunity (`0^* \in P`), and making a set $S_k^A \in \Sigma_k^{p,A}$ simultaneously **$\Sigma_k^{p,A}$-simple** ($\overline{S_k^A}$ has no infinite $\Sigma_k^{p,A}$ subset) and **$({\Sigma_k^{p,A} \cap \Pi_k^{p,A}})$-immune** ($S_k^A$ has no infinite $\Sigma_k^{p,A} \cap \Pi_k^{p,A}$ subset) for every $k \ge 2$ requires dense $\mathsf{P}^A$-bi-immune alternating constructions across all levels of $\mathsf{PH}^A$.

## Gate 1 Novelty Receipt (Checked 2026-11-29T15:05Z–15:16Z)

- `ls targets/`: 0 existing targets on `cs/0407015`, Yamakami–Suzuki, or $(\Sigma_k^p \cap \Pi_k^p)$-immune $\Sigma_k^p$-simple sets.
- `tools/novelty_grep.py "0407015" "Yamakami" "k-immune"`: 0 hits.
- `tools/isitsolved_watch.py query "immune" "simple" "Yamakami"`: 0 complexity-immunity hits (`outclaim` hits for Yamakami are unrelated `2611.20999v1` papers).
- OpenCitations + Crossref (`DOI:10.1016/j.tcs.2005.03.055`, 4 citers 2009–2015: Disjoint NP-pairs SYNASC 2009, L-systems 2013/2015, CFL immunity 2011) & web search (`2004–2026`): 0 papers construct a relativized $(\Sigma_k^p \cap \Pi_k^p)$-immune $\Sigma_k^p$-simple set for $k \ge 2$. Status: **genuinely open**.

## Resolution

Settled unconditionally (**YES** for every $k \ge 1$, hence all $k \ge 2$) in `PROOF.md` (Pass-2 audited PASS in `AUDIT.md`, verified zero-float in `verify.py` Suites 1–5 & `notes/indep_check_check-2.py`, Gate 3 novelty PASS in `notes/novelty-gate3-watch-1.md`):
- **Theorem 1:** Constructs an explicit product probability measure $\mu = \bigotimes_{k \ge 1, j \ge 0} \mathcal{D}_{k,j}$ over oracles $A \subseteq \{0, 1\}^*$ and proves that for $\mu$-almost every oracle $A$, simultaneously for every $k \ge 1$, the squaring-band language $S_k^A \in \Sigma_k^{\mathrm{P}}(A)$ ($t_j = 2^{2^j}$, block length $> t_j^3$, $D(c)$-residue locality) is both $\Sigma_k^{\mathrm{P}}(A)$-simple and $\Pi_k^{\mathrm{P}}(A)$-immune (hence $(\Sigma_k^{\mathrm{P}}(A) \cap \Pi_k^{\mathrm{P}}(A))$-immune), via a self-contained Håstad Block Switching Lemma with projection $\pi(\rho)$ (Lemma 2.1), weight-$\{0,1\}$ simultaneous one-sided correlation bounds (Lemma 2.2), and a purely rational product supermartingale (Lemma 2.3).
- **Proposition 5.1:** Explains why independent constant-density oracle schemes fail $\Sigma_k^{\mathrm{P}}$-simplicity. Computability of $A$, uniform Lebesgue random-oracle sufficiency, and `main.tex` L1776 (`SUBDelta_k^EXP` / $\Delta_k^{\mathrm{P}}$-1tt-completeness) are not claimed.
