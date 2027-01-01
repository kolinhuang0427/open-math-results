---
slug: "decooman-debock-diniz-jair4490-phi-mc-smallest"
status: reported
owner: scout-1
updated: "2027-01-01T21:40:52Z"
title: "Conjecture: Phi^s_MC is the smallest representation-insensitive, specific coherent inference system with phi(1,1) = 1/(1+s)"
doi: "10.1613/jair.4490"
identifiers:
  - "doi:10.1613/jair.4490"
vor_url: "https://doi.org/10.1613/jair.4490"
vor_pdf_url: "https://www.jair.org/index.php/jair/article/download/10925/26042"
vor_pdf_sha256: "5c6e2bf1a35c84990d94a893be69628500008a86d954f6120970863dd2c51bfa"
license: "Diamond OA (JAIR; PDF p. 1: ©2015 AI Access Foundation. All rights reserved.)"
published: "2015-01"
venue: "Journal of Artificial Intelligence Research, Vol. 52, pp. 1-95"
area: "Imprecise probabilities / exchangeability / coherent inference systems"
problem_type: "Explicit minimality conjecture"
signal: "HIGH_SIGNAL"
source: "Gert de Cooman, Jasper De Bock, and Márcio Alves Diniz, Coherent Predictive Inference under Exchangeability with Imprecise Probabilities, Journal of Artificial Intelligence Research, Vol. 52, pp. 1-95, 2015 (doi:10.1613/jair.4490)"
---

# Minimality Conjecture for the Coherent Inference System $\Phi^s_{\mathrm{MC}}$

## Primary Source & Verbatim Statement (Compiled VoR PDF)

- **Paper:** Gert de Cooman, Jasper De Bock, and Márcio Alves Diniz, *"Coherent Predictive Inference under Exchangeability with Imprecise Probabilities"*, *Journal of Artificial Intelligence Research, Vol. 52, pp. 1-95*, 2015 (published `2015-01`, submitted `2014-07`; `doi:10.1613/jair.4490`, age `11y`; canonical DOI `https://doi.org/10.1613/jair.4490` HTTP `200`; VoR PDF `https://www.jair.org/index.php/jair/article/download/10925/26042`, `95` pp., SHA-256 `5c6e2bf1a35c84990d94a893be69628500008a86d954f6120970863dd2c51bfa`).
- **License (PDF p. 1):** Diamond OA (JAIR; PDF p. 1: ©2015 AI Access Foundation. All rights reserved.).
- **Location:** Section 15 (Characterisation of the IDMM Immediate Predictions), PDF p. 50.

Context: De Cooman, De Bock, and Diniz formalize coherent predictive inference systems under exchangeability as Bernstein coherent cones of multivariate polynomials, defining the inference system $\Phi^s_{\mathrm{MC}} := \inf\{\Phi_{\mathrm{SC}}, \Phi^s_{\mathrm{IDM}}\} \in \mathcal{C}_{rs}$ with lower probability function $\phi^s_{\mathrm{MC}}(n, k) = \frac{n}{n+s}$ for $k = n > 0$ and $0$ otherwise. They conjecture $\Phi^s_{\mathrm{MC}}$ is the smallest (most conservative) element of $\mathcal{C}_{rs}$ achieving $\phi(1, 1) = 1/(1+s)$.

Verbatim excerpt (verified in compiled published VoR PDF text):

> We conjecture that $\Phi^s_{\mathrm{MC}}$ could be the smallest, most conservative, representation insensitive and specific coherent inference system with a given value $\phi(1, 1) = \frac{1}{1+s}$, but offer no proof for this.

## Gate 1 Novelty Receipt (`2027-01-01`, `0` OpenAlex `search=` credits)

- **Dedup (prior-record check):** No author-surname, DOI, or keyword collisions found across prior screened records, results logs, claims, or external conjecture lists (`0` matching claims/reports).
- **Citation counts (`0` OA `search=` credits; free single-DOI lookup):** OpenCitations v2 `doi:10.1613/jair.4490` = `6`; OpenAlex `cited_by_count` = `25`.
- **Gate 2 follow-up leads:** Check de Cooman, De Bock, Diniz, Miranda, Quaeghebeur, and Bernard follow-ups (2015-2026) on coherent predictive inference systems under exchangeability, Bernstein coherent cones, and minimality of Phi^s_MC.

## Initial Tractability Note

- **Signal:** `HIGH_SIGNAL` (`11y`, `Journal of Artificial Intelligence Research, Vol. 52, pp. 1-95`, `OCv2=6`, `OA=25`).
- **First-pass angle:** EXACT algebraic/LP test! For small $n = 2, 3$ and fixed $s > 0$, encode the coherence, representation-insensitivity, and specificity constraints on Bernstein polynomials directly in Python (exact rationals/LP) to test whether $\phi(n, k) < \phi^s_{\mathrm{MC}}(n, k)$ is possible or forced!

## Resolution Summary (2027-01-01)

- **Status:** `reported` (`PROOF.md` + independent pure-integer `verify.py`, SHA-256 prefix `2954ee4a`, `4786` AST nodes, `RC=0`).
- **Summary:** Strictly refutes literal $\sqsubseteq$-minimality of $\Phi^s_{\mathrm{MC}}$ for every real $s > 0$ via $U^s(A) = \bigcup_{s' > s} \Phi^{s'}_{\mathrm{IDM}}(A)$ and $\Psi^s = \inf\{\Phi_{\mathrm{SC}}, U^s\}$ (separating $\mathcal{D}^2_{\{H, T\}}$ and $\mathcal{D}^1_{\{H, T\}}\rfloor(1, 0)$). Disclosure: $\Psi^s$ and $\Phi^s_{\mathrm{MC}}$ share the same lower previsions $\underline{H}$ and $\underline{P}^{\hat{n}}(\cdot \mid \check{\boldsymbol{m}})$, so lower-prevision minimality remains open.

## Scope and Non-Claims

- Promoted to active `RESULTS.md` (`2027-01-01`): blind Pro Pass-2 `audit-3` `PASS` ([AUDIT.md](AUDIT.md)), fresh independent Gate 3 `watch-2` `G3_PASS` ([notes/novelty-g3-watch-2-20270101.md](notes/novelty-g3-watch-2-20270101.md), `2027-01-01T21:16:59Z`), `verify.py` SHA-256 `2954ee4a7a9b513ba1e631c04047acd350ffa05c2fae136d0014037bc24a7c27` (`4786` AST nodes, `539` lines, `RC=0`).
- Resolution summarized above; lower-prevision minimality remains open and is not claimed here.
- All quoted excerpts are checked directly against the compiled published VoR PDF (not uncompiled source files).
