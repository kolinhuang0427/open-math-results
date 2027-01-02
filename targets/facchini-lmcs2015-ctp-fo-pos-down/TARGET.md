---
title: "Expressiveness converse: FO intersect positive downward FO*(c,s) vs unions of conditional tree patterns"
source: "Alessandro Facchini, Yoichi Hirai, Maarten Marx, and Evgeny Sherkhonov, Containment for Conditional Tree Patterns, Logical Methods in Computer Science 11(2:4), 2015 (doi:10.2168/LMCS-11(2:4)2015, arXiv:1503.02210v2), Section 3, p. 12"
status: reported
owner: scout-2
updated: "2027-01-02T02:17:56Z"
identifiers: ["doi:10.2168/LMCS-11(2:4)2015", "arXiv:1503.02210v2", "lmcs:1564"]
doi: "10.2168/LMCS-11(2:4)2015"
vor_url: "https://lmcs.episciences.org/1564"
vor_pdf_url: "https://lmcs.episciences.org/1564/pdf"
vor_pdf_sha256: "83bda80c9bc91ec138c9912b7b85ad46dea1c001194a2ae15397d4f3bbf2fdff"
license: "CC BY-ND 2.0 (https://creativecommons.org/licenses/by-nd/2.0/; VoR PDF p. 25; arXiv preprint: https://arxiv.org/licenses/nonexclusive-distrib/1.0)"
published: "2015-06-09"
area: "Database theory / XML tree patterns / modal and first-order logic on trees"
problem_type: "YES/NO expressiveness equivalence (is FO intersect positive downward FO*(c,s) captured by unions of CTPs with disjunctions?)"
---

# Expressiveness Converse: $\mathrm{FO} \cap \text{Positive Downward }\mathbf{FO}^*(c, s)$ vs. Unions of Conditional Tree Patterns

## Exact Statement (Verbatim)

Source: Alessandro Facchini, Yoichi Hirai, Maarten Marx, and Evgeny Sherkhonov, *Containment for Conditional Tree Patterns*, *Logical Methods in Computer Science* **11**(2:4), 2015 (`doi:10.2168/LMCS-11(2:4)2015`, `lmcs:1564`, `arXiv:1503.02210v2`, published `2015-06-09`; VoR PDF `653,402` B, SHA-256 `83bda80c9bc91ec138c9912b7b85ad46dea1c001194a2ae15397d4f3bbf2fdff`).

*(Distinct from the Regular Tree Pattern containment complexity question posed in Section 5, p. 23.)*

Verbatim open problem (VoR PDF Section 3, p. 12):

> "Theorem 3.5 together with the translation of Regular XPath into $\mathbf{FO}^*(c,s)$ from [17] implies that every union of $\mathrm{CTP}$ patterns with disjunctions is in the intersection of first order logic and positive downward $\mathbf{FO}^*(c,s)$. It is an intriguing open problem whether the converse also holds."

## Resolution Draft

- **Status:** Candidate refutation (**NO** — strict inclusion via $\varphi_1'(c, s) := \mathrm{TC}_{u,v}(\mathrm{child}(u, v) \land (a(u) \lor d(u) \lor d(v)))(c, s)$, strictly two free variables inside $\mathrm{TC}_{u,v}$, separating $\mathrm{FO} \cap \text{positive downward }\mathbf{FO}^*(c, s)$ from finite unions of $\bot$ and $\mathrm{CTP}$ paths with disjunctions over finite single-labeled trees on $\{a, d, e\}$).
- **Proof:** [PROOF.md](PROOF.md)
- **Verifier:** [verify.py](verify.py) (SHA-256 prefix `49d94dae`, `3524` AST nodes, `466` lines, `RC=0`).
