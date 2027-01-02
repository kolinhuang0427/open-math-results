---
title: "Non-extensional stream models of untyped lambda-mu calculus: deriving or refuting Phi_0 o Psi_0 = id"
source: "Koji Nakazawa and Shin-ya Katsumata, Extensional Models of Untyped Lambda-mu Calculus, CL&C'12, EPTCS 97, pp. 35-47, 2012; arXiv:1210.3116, Section 6.2 Further Study, p. 46"
status: reported
owner: scout-2
updated: "2027-01-02T04:11:40Z"
identifiers: ["doi:10.4204/EPTCS.97.3", "arXiv:1210.3116"]
doi: "10.4204/EPTCS.97.3"
vor_url: "https://doi.org/10.4204/EPTCS.97.3"
vor_pdf_url: "https://arxiv.org/pdf/1210.3116"
vor_pdf_sha256: "b9a1ef2df32bc048ac1f10e6fa649978c9dd0eaa0e8814f31b7a5f197013ce16"
arxiv_src_sha256: "7bd10a7509a012e4144578fd7bc16056a077576b1e28478b6a8cccd7436d2918"
license: "CC-BY (Creative Commons Attribution License, verified PDF p. 1)"
published: "2012-10-09"
area: "Lambda calculus / classical logic / denotational semantics"
problem_type: "Exact retraction-identity / model-existence question"
---

# Non-Extensional Stream Models and $\Phi_0 \circ \Psi_0 = \mathrm{id}$ for Untyped $\Lambda\mu$-Calculus

## Exact Statement (Verbatim)

Source: Koji Nakazawa and Shin-ya Katsumata, Extensional Models of Untyped Lambda-mu Calculus, CL&C'12, EPTCS 97, pp. 35-47, 2012; arXiv:1210.3116, Section 6.2 Further Study, p. 46 (`doi:10.4204/EPTCS.97.3`; H. Geuvers, U. de'Liguoro (Eds.): CL&C'12. EPTCS 97, 2012, pp. 35-47; published `2012-10-09`; VoR PDF SHA-256 `b9a1ef2df32bc048ac1f10e6fa649978c9dd0eaa0e8814f31b7a5f197013ce16`; arXiv eprint SHA-256 `7bd10a7509a012e4144578fd7bc16056a077576b1e28478b6a8cccd7436d2918`).

Context: Nakazawa and Katsumata introduce extensional stream models for Saurin's untyped $\Lambda\mu$-calculus, built from a domain isomorphism $[S \to D] \simeq D$ (with $S \simeq D \times S$ streams over $D$, retraction pair $\Phi, \Psi$), defining $\Phi_0(d) := \overline{\lambda} d' \in D.\, \Psi(\overline{\lambda} s \in S.\, d \star (d' :: s))$ and $\Psi_0(f) := \Psi(\overline{\lambda} d :: s \in S.\, (f(d)) \star s)$ (Theorem 3.4). Nakazawa and Katsumata assert that weakening to a retraction $[S \to D] \lhd D$ unexpectedly forces $\Psi_0 \circ \Phi_0 = \mathrm{id}$ (making $\eta_T$ sound), while $\Phi_0 \circ \Psi_0 = \mathrm{id}$ remains unresolved.

Verbatim excerpt:

> We have considered only extensional theories and models in this paper. We can naïvely define non-extensional stream models by weakening the condition $[S \to D] \simeq D$ to $[S \to D] \lhd D$, and then the functions $\Phi_0$ and $\Psi_0$ in Theorem 3.4 are still well-defined. However, under such a structure, we always have $\Psi_0 \circ \Phi_0 = \mathrm{id}$, so the extensionality axiom $\eta_T$ is unexpectedly sound, for example $[\![\lambda xy.xy]\!] = [\![\lambda x.x]\!]$ always holds. Furthermore, we do not know how to derive that $\Phi_0 \circ \Psi_0 = \mathrm{id}$, which is essential for modeling the $\beta$-equality of the term application. It is future work to study how we can define appropriate notion of the models of the non-extensional $\Lambda\mu$-calculus.
>
> Moreover, syntactic correspondence between non-extensional theories of the $\Lambda\mu$-calculus and $\mathsf{SCL}$ is still unclear and it is future work to study on it.

*Note: Extracted verbatim from Section 6.2 (Further Study), EPTCS 97 VoR PDF, p. 46.*

## Resolution Status

- **Outcome:** **FALSE** (exact characterization and counterexamples under both orientations of $\lhd$, including failure of the claim $\Psi_0 \circ \Phi_0 = \mathrm{id}$ on $D \cong (D^{\mathbb{N}} \Rightarrow D)_\bot$). See [PROOF.md](PROOF.md) and companion pure-integer [verify.py](verify.py) (SHA-256 prefix `76f0b916`, `569` lines, `21760` B, `5072` AST nodes, `0` `//` ops, `RC=0`, `DET=True`).
