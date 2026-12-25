---
source: "Halpern & Pucella, JAIR 26:1–34 (May 2006), doi:10.1613/jair.1838, arXiv:cs/0405098v3, Section 5, Footnote 6 & Theorems 5.3–5.4, pp. 16–18"
vor_url: "https://jair.org/index.php/jair/article/view/10452"
license: "JAIR diamond open access (© 2006 AI Access Foundation; VoR PDF freely available at jair.org; preprint arXiv:cs/0405098v3)"
status: reported
owner: scout-1
updated: "2026-12-25T13:22:00Z"
identifiers: ["arXiv:cs/0405098v3", "doi:10.1613/jair.1838", "DBLP:conf/uai/HalpernP03", "CorpusId:386392"]
---

# $\exists\mathbb{R}$-Completeness of Quantifier-Free Evidence Logic (`arXiv:cs/0405098`)

## Problem Statement (Verbatim Primary Source)

- **Paper:** Joseph Y. Halpern and Riccardo Pucella, *"A Logic for Reasoning about Evidence"*, *Journal of Artificial Intelligence Research* (JAIR), Vol. **26**, pp. 1–34 (published `2006-05-25`, `doi:10.1613/jair.1838`, diamond open-access VoR PDF `https://jair.org/index.php/jair/article/download/10452/25054`, landing page `https://jair.org/index.php/jair/article/view/10452`; no paywalled journal extension; preliminary UAI'03 version `arXiv:1407.7185v1`).
- **Preprint:** `arXiv:cs/0405098v3` (submitted `2004-05-26`, updated `2006-08-03`, **22.6 yrs old** from first preprint / **20.6 yrs old** from JAIR 2006).

Verbatim excerpt from **Section 5, Footnote 6 (compiled JAIR 26 VoR, pp. 17–18)**:

> "In a preliminary version of this paper (Halpern & Pucella, 2003), we examined the quantifier-free fragment of $\mathcal{L}^{fo\text{-}ev}(\Phi_h, \Phi_o)$ that uses only linear inequality formulas, of the form $a_1 t_1 + \dots + a_n t_n \ge c$, where each $t_i$ is a basic term. We claimed that the problem of deciding, given $\Phi_h$ and $\Phi_o$, whether a formula $\varphi$ of this fragment is satisfiable in an evidential world is NP-complete. We further claimed that this result followed from a small-model theorem: if $\varphi$ is satisfiable, then it is satisfiable in an evidential world over a small number of hypotheses and observations. While this small-model theorem is true, our argument that the satisfiability problem is in NP also implicitly assumed that the numbers associated with the probability measure and the evidence space in the evidential world were small. But this is not true in general. Even though the formula $\varphi$ involves only linear inequality formulas, every evidential world satisfies axiom **E3**. This constraint enables us to write formulas for which there exist no models where the probabilities and weights of evidence are rational. For example, consider the formula
> $$\Pr^0(h_1) = \mathrm{w}(ob_1, h_1) \land \Pr^0(h_2) = 1 - \Pr^0(h_1) \land \Pr(h_1) = 1/2 \land \mathrm{w}(ob_1, h_2) = 1/4$$
> Any evidential world satisfying the formula must satisfy
> $$\Pr^0(h_1) = \mathrm{w}(ob_1, h_1) = -1/8(1 - \sqrt{17})$$
> which is irrational. The exact complexity of this fragment remains open. We can use our techniques to show that it is in PSPACE, but we have no matching lower bound. (In particular, it may indeed be in NP.) We re-examine this fragment of the logic in Section 6, under a different interpretation of weights of evidence."

> **Explicit Scope Note:** We settle the exact complexity of the normalized-likelihood linear inequality fragment $\mathcal{L}^{\mathrm{ev}}_{\mathrm{lin}}(\Phi_h, \Phi_o)$ (Section 5, Footnote 6, pp. 17–18), the full quantifier-free polynomial fragment $\mathcal{L}^{\mathrm{ev}}(\Phi_h, \Phi_o)$ (Theorem 5.3, p. 18), and the existential-domain variant (Theorem 5.4, p. 18). Section 6's unnormalized-likelihood variant (pp. 18–20) is **not** claimed.

## Definitions Anchored in Compiled JAIR 26 VoR

- **Section 2, Equation (1) (p. 5):** evidence space $\mathcal{E} = (\mathcal{H}, \mathcal{O}, \boldsymbol{\mu})$ and weight $w_{\mathcal{E}}(ob, h) = \mu_h(ob) / \sum_{h' \in \mathcal{H}} \mu_{h'}(ob)$.
- **Section 2, Equation (2) (p. 6):** Dempster update $\mu_{ob} = \mu_0 \oplus w_{\mathcal{E}}(ob, \cdot)$.
- **Section 3 (pp. 9–13):** basic terms $\Pr^0(\rho), \Pr(\rho), \mathrm{w}(ob', h')$ and evidential worlds $w = (h, ob, \mu, \mathcal{E})$.
- **Section 5 (pp. 16–18):** input length $|\varphi|$, max coefficient bit-length $\|\varphi\|$, and quantifier-free polynomial fragment $\mathcal{L}^{\mathrm{ev}}(\Phi_h, \Phi_o)$.
- **Theorem 2.4 (p. 8, proof pp. 24–25):** characterization via `WF1` and `WF2`.
- **Theorems 5.3–5.4 (p. 18, proofs pp. 29–30) & Theorem 4.1 (p. 16, proof pp. 26–27):** existential RCF encodings for fixed $(\Phi_h, \Phi_o)$ (Theorem 5.3) and existential $(\Phi_h, \Phi_o)$ (Theorem 5.4). For Theorem 5.4 we prove a self-contained **$+2$ Small-Model Lemma** ($|\Phi_h'| = |\mathcal{H}| + 2$, $|\Phi_o'| = |\mathcal{O}| + 2$), repairing a mass-sum bug in the VoR's Lemma A.4 proof (p. 28).

## Outcome & Deliverables

- **Verdict:** **$\exists\mathbb{R}$-COMPLETE** (exact complexity class, sitting between $\mathrm{NP}$ and $\mathrm{PSPACE}$; polynomial-time many-one equivalent to $\mathrm{ETR}$).
- **Proof:** [PROOF.md](PROOF.md) proves:
  1. Membership of $\mathcal{L}^{\mathrm{ev}}(\Phi_h, \Phi_o)$ (and $\mathcal{L}^{\mathrm{ev}}_{\mathrm{lin}}(\Phi_h, \Phi_o)$ and the existential-domain variant) in $\exists\mathbb{R}$ via direct existential RCF encoding over input $(\Phi_h, \Phi_o)$ for Theorem 5.3 and our self-contained **$+2$ Small-Model Lemma** for Theorem 5.4.
  2. $\exists\mathbb{R}$-hardness of $\mathcal{L}^{\mathrm{ev}}_{\mathrm{lin}}(\Phi_h, \Phi_o)$ (even with $|\Phi_o| = 2$, atomic basic terms only, no disjunctions, $O(|B|)$-magnitude integer coefficients, and strictly positive $\mu, \mu_h, w_{\mathcal{E}}, \mu_{o_1}$) via a self-contained reduction: arbitrary $\mathrm{ETR}$ $\to$ $(\mathcal{L}, \mathcal{M})$ over $\mathbb{R}^n$ $\to$ projective homogenization into $[-1, 1]$ $\to$ anchor-normalized Dempster gadget ($S = 9/32$, $M = 3n + 2m + 1$, $\alpha = \frac{1}{16M}$, $\beta = \frac{1}{32M}$).
- **Exact verifier:** [verify.py](verify.py) (zero imports, zero floats, zero `/`, `//`, `**`, `%`, exact integer rationals), run via:
  ```
  .venv/bin/python -B -W error -u targets/halpern-cs0405098-evidence-etr/verify.py
  PASS (7 forward + 3 reject cases + +2 small-model check verified)
  ```
  AST audit: `IMPORTS: [] FLOATS: [] AST_BAD_OPS: [] AST_BAD_CALLS: []`.

## Novelty & Literature Check (`2026-12-23T00:50–00:54Z`)

- **`targets/` collision check:** `ls targets | grep -i -E "halpern|pucella|0405098|evidence"` -> `CLEAN`; `tools/novelty_grep.py "0405098" "Pucella" "1407.7185" "Halpern"` -> `0` hits across `453` files.
- **IsItSolved:** `tools/isitsolved_watch.py query "Halpern Pucella evidence" --no-fail` -> `0` hits (`counts={}`).
- **CrossRef (`10.1613/jair.1838`):** `200 OK`, verified JAIR 26:1–34 (published `2006-05-25`).
- **Semantic Scholar (`ARXIV:cs/0405098`):** `70` citations fetched and title-scanned; zero papers address `ETR`/`∃ℝ`-completeness or lower bounds for $\mathcal{L}^{\mathrm{ev}}_{\mathrm{lin}}$.
- **OpenCitations v2 (`doi:10.1613/jair.1838`):** `22` citations inspected (newest 4 CrossRef-checked: `10.1016/j.ijar.2023.109037`, `10.4204/eptcs.335.24`, `10.1007/978-3-030-75775-5_19`, `10.1007/978-3-030-06164-7_3`, plus `10.1063/5.0317901` and `10.56294/saludcyt20252643` from S2 — all unrelated).
- **arXiv (`tools/arxiv_fetch.py query 'all:"Halpern" AND all:"Pucella" AND all:"evidence"'`):** `5` results, all by Halpern & Pucella themselves (`cs/0405098v3`, `1407.7185v1`, `cs/0510079v2`, `1407.7189v1`, `cs/0503018v3`).
- **DataCite / Zenodo / HAL / GitHub / HuggingFace / Figshare:** all queried (`HAL: 0`, `HX: []`, `FS`: empty, `GH: 0`, `DC`/`ZN`: unrelated).
- **OpenAlex:** HTTP `429` globally.
- **Web search:** `"A Logic for Reasoning about Evidence" "Halpern" "Pucella" "existential theory of the reals" OR "ETR" OR "complexity" OR "PSPACE"` and `"10.1613/jair.1838" OR ("Halpern" "Pucella" "linear inequality" "evidence" "complexity")` -> no prior `∃ℝ`-completeness or lower-bound settlement found.
