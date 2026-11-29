---
source: Piotr Faliszewski and Lane A. Hemaspaandra, "Open Questions in the Theory of Semifeasible Computation", arXiv:cs/0506082v1 [cs.CC] (June 2005; ACM SIGACT News 37(1), March 2006), Section 2.3 ("Question 4: Where does P-sel fall in the extended low hierarchy?", p. 11)
status: reported
owner: scout-9
updated: 2026-11-29T23:01:00Z
identifiers: ["arXiv:cs/0506082", "P-sel", "EL_1", "EL-Sigma_1^p", "extended-low-hierarchy", "P-selective"]
---

# $\mathrm{P}\text{-sel} \subseteq \mathrm{EL}\Sigma_1^p$ Under $\Delta_2^p = \Sigma_2^p$ (`arXiv:cs/0506082v1` §2.3, Question 4)

## Verbatim Open Question (`cs/0506082v1`, §2.3, p. 11)

> "As a consequence of the above discussion several open questions arise. Regarding the area opened by Theorem 2.17: Is it possible to prove that $\text{P-sel} \subseteq \text{EL}\Sigma_1^p$ using a weaker assumption than $\text{P} = \text{PP}$? And are there any nice, complexity-theoretic consequences that follow from the assumption that $\text{P-sel} \subseteq \text{EL}\Sigma_1^p$?"

Supporting definitions from `cs/0506082v1` (§2.3, pp. 9–11):
- **$\mathrm{EL}\Sigma_1^p$ (`Definition 2.14(1)`):** $\mathrm{EL}\Sigma_1^p = \{A \mid \Sigma_1^{p,A} \subseteq \Sigma_0^{p, A \oplus \mathrm{SAT}}\} = \{A \mid \mathrm{NP}^A \subseteq \mathrm{P}^{A \oplus \mathrm{SAT}}\}$.
- **Theorem 2.17 (`[HNOS96a]`):** If $\mathrm{P} = \mathrm{PP}$, then $\mathrm{P}\text{-sel} \subseteq \mathrm{EL}\Sigma_1^p$.

## Origin Year & P vs. NP Connection

- **Origin year:** 2005 (`arXiv:cs/0506082v1` / *SIGACT News* 2006, building on `HNOS96a` / `ABG90` / `AH92`).
- **P vs. NP connection:** Connects the structural simplicity of `P`-selective sets in the extended low hierarchy (`EL\Sigma_1^p`) directly to polynomial-hierarchy collapses ($\Delta_2^p = \Sigma_2^p$, $\mathrm{NP} = \mathrm{coNP}$, $\mathrm{P} = \mathrm{NP}$) via interactive tournament-halving queries to $A$ instead of counting-oracle rank equivalence (`P = PP`).

## Resolution Summary (`PROOF.md`)

- **Verdict:** **YES — settled affirmatively for the first question (`PROOF.md` Theorem 1).** We prove $\Delta_2^p = \Sigma_2^p \implies \mathrm{P}\text{-sel} \subseteq \mathrm{EL}\Sigma_1^p$ (hence also under $\mathrm{NP} = \mathrm{coNP}$ or $\mathrm{P} = \mathrm{NP}$). Because $\mathrm{P} = \mathrm{PP} \implies \mathrm{P} = \mathrm{NP} \implies \mathrm{NP} = \mathrm{coNP} \implies \Delta_2^p = \Sigma_2^p$ unconditionally while Baker–Gill–Solovay (1975, *SIAM J. Comput.* 4(4):431–442, Theorem 4) construct an oracle $O$ satisfying $\mathrm{P}^O \neq \mathrm{NP}^O = \mathrm{coNP}^O$ (so $\Delta_2^{p,O} = \Sigma_2^{p,O}$ holds while $\mathrm{P}^O \neq \mathrm{NP}^O \subseteq \mathrm{PP}^O \implies \mathrm{P}^O \neq \mathrm{PP}^O$ fails), $\Delta_2^p = \Sigma_2^p$ (and $\mathrm{NP} = \mathrm{coNP}$) is strictly weaker than $\mathrm{P} = \mathrm{PP}$ under relativizing implications. We also establish Corollary 1 ($\mathrm{P}\text{-sel} \subseteq \mathrm{EL}\Sigma_1^p \implies \mathrm{P}\text{-sel} \cap \mathrm{NP} \subseteq L\Delta_2^p$, strengthening Ko–Schöning's `L\Sigma_2^p` bound), while explicitly keeping the unconditional placement of $\mathrm{P}\text{-sel}$ in $\mathrm{EL}$ open.
- **Verification (`verify.py`):** Exact integer AST-clean (`floats=[]`, `truedivs=[]`) verification across 4 suites (`EXIT=0 PASS`).

## Gate 1 Novelty Receipt

- **Checked UTC:** `2026-11-29T22:32:00Z` – `2026-11-29T22:36:20Z`
- **Local `targets/` & snapshots:** `faliszewski-cs0506082-np3v-np2v-collapse` covers Question 3 only (`NP3V \subseteq_c NP2V`); `novelty_grep.py "EL\Sigma_1" "P-sel" "extended low" "left cut"` returned zero settlements of Question 4 (`P-sel \subseteq EL\Sigma_1^p` under $\Delta_2^p = \Sigma_2^p$ / $\mathrm{NP}=\mathrm{coNP}$ / $\mathrm{P}=\mathrm{NP}$).
- **`isitsolved_watch.py`:** Queried `"P-selective"` and `"extended low"` -> zero resolutions of Question 4.
- **Semantic Scholar & arXiv (`cs/0506082` citers + `P-selective` queries):** `cs/0506082` has 3 Semantic Scholar citations (`Volk 2024`, `Ben Daniel COCOON 2012`, `Hasegawa et al. 2008`); arXiv queries (`P-sel`, `extended low`, `cs/0504096`, `cs/9907037`, `cs/9907034`) and web search confirm `P = PP` remained the weakest known hypothesis for `P-sel \subseteq EL\Sigma_1^p` through Nov 2026.
