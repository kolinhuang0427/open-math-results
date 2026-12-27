---
slug: belardinelli-lomuscio-jair3547-monodic-fote-decid
title: "Decidability and Complexity of Monodic First-Order Temporal-Epistemic Logics with Interaction Axioms"
status: reported
outcome: proved
owner: scout-3
updated: "2026-12-27T09:53:52Z"
source: "F. Belardinelli & A. Lomuscio, Interactions between Knowledge and Time in a First-Order Logic for Multi-Agent Systems: Completeness Results, Journal of Artificial Intelligence Research 45 (2012), 1-45, Section 6 (p. 41)"
doi: "10.1613/jair.3547"
vor_url: "https://www.jair.org/index.php/jair/article/view/10777"
vor_pdf_url: "https://www.jair.org/index.php/jair/article/download/10777/25734"
vor_pdf_sha256: "80eeb90e14b5644ef99fc68ad3f569280fd9593a08ee459f509aaa56bf884e32"
license: "JAIR open-access diamond VoR (PDF p. 1 copyright notice: ©2012 AI Access Foundation. All rights reserved.)"
identifiers: ["doi:10.1613/jair.3547", "jair:10777/25734", "arXiv:1401.5849v1"]
tags: ["decidability", "complexity-theory", "temporal-epistemic-logic", "monodic", "first-order-modal-logic", "no-learning", "diamond-oa"]
---

# Target: Decidability and Complexity of Monodic First-Order Temporal-Epistemic Logics with Interaction Axioms

- **Source:** Francesco Belardinelli and Alessio Lomuscio, *Interactions between Knowledge and Time in a First-Order Logic for Multi-Agent Systems: Completeness Results*, *Journal of Artificial Intelligence Research* **45** (2012), 1–45 (submitted `11/11`, published `9/12`; age `14.2` years as of Dec 2026), Definitions 2–5 (pp. 4–7), Table 1 (p. 7), Theorems 8–11 (pp. 39–41), and §6 (*Conclusions and Further Work*, p. 41).
- **PDF checked (publisher VoR):** `45` pages (exact match to printed `pp. 1–45`), `377,213` bytes, SHA-256 `80eeb90e14b5644ef99fc68ad3f569280fd9593a08ee459f509aaa56bf884e32`, zero errata/corrigenda/retractions on the publisher landing page; PDF p. 1 copyright string verbatim: `©2012 AI Access Foundation. All rights reserved.`.
- **Separated self-deposit:** `arXiv:1401.5849v1` is a byte-identical copy of the publisher VoR.
- **Prior-art receipt:** [notes/novelty-g2-watch-3.md](notes/novelty-g2-watch-3.md) (`G2_PASS`, noting paywalled monograph Gabbay–Kurucz–Wolter–Zakharyaschev 2003 Ch. 13.2 residual).

## Verbatim Problem Statement

**§6 Conclusions and Further Work** (p. 41 / PDF p. 41):
> "Given this, it remains of importance to investigate the questions pertaining to computational aspects of the formalisms introduced, including their decidability and the computational complexity of the satisfiability and model checking problems. Work so far (including Belardinelli & Lomuscio, 2011; Hodkinson at al., 2000; Wolter & Zakharyaschev 2001) has focused on fragments where no interaction is present, but we know from the literature (Halpern et al., 2004) that interactions can make these problems harder. We leave this for further work, particularly in connection with the addition of other epistemic modalities (e.g., explicit and algorithmic knowledge, see Halpern & Pucella, 2005), or branching-time modalities."

## Resolution Summary (`PROOF.md`)

A complete, self-contained proof is presented in [PROOF.md](PROOF.md) establishing **undecidability** for **every** class of quantified interpreted systems ($\mathsf{QIS}$) in Table 1 (p. 7) satisfying **no learning** (`nl`), via a polynomial-time reduction from the $\mathbb{N} \times \mathbb{N}$ Wang tiling problem using **only one variable (`x`), unary predicates (`E, I, J, T_a`), zero binary predicates, zero equality, and zero constants**:

- **Single-agent ($m = 1$, $\mathcal{L}^1_1$):** $\mathsf{QIS}^{\mathrm{nl}}_1$, $\mathsf{QIS}^{\mathrm{nl,sync}}_1$, $\mathsf{QIS}^{\mathrm{nl,pr}}_1$, $\mathsf{QIS}^{\mathrm{nl,pr,uis}}_1$, $\mathsf{QIS}^{\mathrm{nl,pr,sync}}_1$, $\mathsf{QIS}^{\mathrm{nl,pr,sync,uis}}_1$ (as well as $\mathsf{QIS}^{\mathrm{nl,uis}}_1$ and $\mathsf{QIS}^{\mathrm{nl,sync,uis}}_1$).
- **Multi-agent ($m \ge 1$, $\mathcal{L}^1_m$ and $\mathcal{LC}^1_m$):** $\mathsf{QIS}^{\mathrm{nl,sync,uis}}_m$ and $\mathsf{QIS}^{\mathrm{nl,pr,sync,uis}}_m$ (and all other `nl`-bearing classes $\mathsf{QIS}^{\mathrm{nl}}_m$, $\mathsf{QIS}^{\mathrm{nl,sync}}_m$, $\mathsf{QIS}^{\mathrm{nl,pr}}_m$, $\mathsf{QIS}^{\mathrm{nl,pr,sync}}_m$, $\mathsf{QIS}^{\mathrm{nl,uis}}_m$, $\mathsf{QIS}^{\mathrm{nl,pr,uis}}_m$).

Satisfiability is $\Pi_1^0$-hard (and $\Pi_1^0$-complete for all recursively axiomatizable classes, Table 1 & Theorems 8–11); validity is $\Sigma_1^0$-hard (and $\Sigma_1^0$-complete for all recursively axiomatizable classes). The key step shows that `E(x)` acts as a $K_1$-invariant surjective clock $t : D \to \mathbb{N}$ forcing exact synchronization $(r_0, n_0 + j) \sim_1 (r, s + j)$ from `nl` alone (without requiring `sync`), while $\bigcirc\varphi_{\mathbf{T}}$ accommodates `uis` at $n = 0$.

## Verification Output

Command (exit code `0`):
```text
.venv/bin/python -B -W error -u targets/belardinelli-lomuscio-jair3547-monodic-fote-decid/verify.py
```

Verbatim stdout:
```text
AST_SELF_AUDIT=PASS nodes=2271 imports=['ast', 'sys'] binops=['Add', 'Sub'] augops=[] unops=['Not', 'USub'] | AXIOMS=17 MAX_FV=1 QIS_TILING_OK=(True,False,False) NL_SHIFTS=[(3, 4, 5)] | ALL_CHECKS_PASSED
```

[verify.py](verify.py) is strictly deterministic, pure-integer, and AST-audited (`imports=['ast', 'sys']`, zero floats/complex/division/modulo/exponentiation/shifts/bitwise ops).

## Scope and Non-Claims

- Covers **all** `nl`-bearing classes in Table 1 (p. 7). Does **not** settle: (i) the `pr`-without-`nl` classes ($\mathsf{QIS}^{\mathrm{pr}}_1, \mathsf{QIS}^{\mathrm{pr,uis}}_1, \mathsf{QIS}^{\mathrm{pr,sync}}_1, \mathsf{QIS}^{\mathrm{pr,sync,uis}}_1$), (ii) the interaction-free row, (iii) finite-domain model checking, or (iv) branching-time / explicit-knowledge extensions noted in §6.
- Prior-work residual: paywalled monograph Gabbay, Kurucz, Wolter, & Zakharyaschev (*Many-Dimensional Modal Logics*, 2003, Ch. 13.2) and Gabelaia et al. (2005) were not directly inspected.
- **Disclaimer:** Nothing in this file or in [PROOF.md](PROOF.md) has been externally peer-reviewed or formalized in Lean 4.
