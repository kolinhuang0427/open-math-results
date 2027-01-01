---
slug: golovin-krause-jair3278-adaptive-wc-cover
title: "Tight ln(Q/eta)+1 Approximation for Worst-Case Adaptive Stochastic Min Cost Cover"
status: reported
owner: scout-3
updated: 2027-01-01T09:08:39Z
source: "D. Golovin and A. Krause, Adaptive Submodularity: Theory and Applications in Active Learning and Stochastic Optimization, Journal of Artificial Intelligence Research 42 (2011), 427-486, Section 5.2.3 (p. 443)"
doi: "10.1613/jair.3278"
vor_url: "https://www.jair.org/index.php/jair/article/view/10731"
vor_pdf_url: "https://www.jair.org/index.php/jair/article/download/10731/25633"
vor_pdf_sha256: "7586329b304ac066ca62fad7d82e642f92d1f5ee958650f86d639ed0d4118fb6"
license: "JAIR open-access diamond VoR (PDF p. 1 copyright notice: 2011 AI Access Foundation. All rights reserved.)"
identifiers: ["doi:10.1613/jair.3278", "jair:10731/25633"]
tags: ["adaptive-submodularity", "stochastic-optimization", "approximation-algorithms", "set-cover", "diamond-oa"]
---

# Target: Worst-Case $\ln(Q/\eta)+1$ Approximation for Adaptive Stochastic Min Cost Cover

- **Source:** Daniel Golovin and Andreas Krause, *Adaptive Submodularity: Theory and Applications in Active Learning and Stochastic Optimization*, *Journal of Artificial Intelligence Research* **42** (2011), 427–486 (submitted `01/11`, published `11/11`; age `15.1` years as of Dec 2026), Section 5.2.3 (p. 443 / PDF p. 17).
- **PDF checked (publisher VoR):** `60` pages (exact match to printed `pp. 427–486`), `820,239` bytes, SHA-256 `7586329b304ac066ca62fad7d82e642f92d1f5ee958650f86d639ed0d4118fb6`, zero errata/corrigenda/retractions/addenda on the publisher landing page.

## Verbatim Problem Statement

**Section 5.2.3 (*Discussion*), p. 443 (PDF p. 17):**
> "Hence, an immediate corollary of the result of Feige (1998) mentioned in §3 is that for every constant $\epsilon > 0$ there is no polynomial time $(1-\epsilon)\ln(Q/\eta)$ approximation algorithm for self-certifying instances of Adaptive Stochastic Min Cost Cover, under either the $c_{\mathrm{avg}}(\cdot)$ or the $c_{\mathrm{wc}}(\cdot)$ objective, unless $\mathrm{NP} \subseteq \mathrm{DTIME}(n^{O(\log\log n)})$. It remains open to determine whether or not Adaptive Stochastic Min Cost Cover with the worst-case cost objective admits a $\ln(Q/\eta)+1$ approximation for self-certifying instances via a polynomial time algorithm, and in particular whether the greedy policy has such an approximation guarantee."

## Context & Exact Definitions (Section 5.2, pp. 441–443)

- Given an adaptive monotone and adaptive submodular objective $f(S, \Phi)$ with respect to a distribution $p(\phi)$ over realizations $\Phi$, let $Q := \mathbb{E}[f(E, \Phi)]$, let $\eta > 0$ satisfy $f(S, \phi) > f(E, \phi) - \eta \implies f(S, \phi) = f(E, \phi)$ for all $S, \phi$, and let $\delta := \min_\phi p(\phi)$.
- An instance is **self-certifying** if any policy reaching $f(S, \phi) = Q$ knows it has achieved the maximum possible value across all consistent realizations.
- For unit costs, $c_{\mathrm{wc}}(\pi) := \max_\phi |E(\pi, \phi)|$ is the worst-case number of items queried by policy $\pi$, and $\pi^*_{\mathrm{wc}}$ minimizes $c_{\mathrm{wc}}$.
- Theorem 5.9 (pp. 442–443) proves that an $\alpha$-approximate adaptive greedy policy achieves $c_{\mathrm{wc}}(\pi) \le \alpha c_{\mathrm{wc}}(\pi^*_{\mathrm{wc}})(\ln(Q/(\delta\eta)) + 1)$, which matches Lemma A.14's general-instance hardness $(1-\epsilon)\ln(Q/(\delta\eta))$ but leaves a gap against the self-certifying lower bound $(1-\epsilon)\ln(Q/\eta)$ whenever $\delta \ll 1$.

## Screening Findings (Exact Finite Check & Attack Angle)

1. **Exact self-certifying gap example:** The initial screening probe verified a 6-hypothesis Optimal Decision Tree (self-certifying Adaptive Stochastic Min Cost Cover with weights `[10, 1, 1, 1, 1, 1]`, total `15`, $Q/\eta = 14$, $\delta = 1/15$) where the adaptive greedy policy selects `s0` first and incurs exact worst-case cost $c_{\mathrm{wc}}(\pi_{\mathrm{greedy}}) = 4$ (expected cost `27/15`), strictly worse than the optimal worst-case policy selecting `t_half` first with $c_{\mathrm{wc}}(\pi^*_{\mathrm{wc}}) = 3$.
2. **Exact harmonic bound check:** $H_4 = 25/12$ satisfies `4 * 12 < 3 * 25`, while the non-self-certifying parameter $Q/(\delta\eta) = 210$ is much larger than $Q/\eta = 14$.
3. **Attack angle (YES vs. NO):** To **refute** the greedy claim (NO for greedy), construct a parameterized family of self-certifying adaptive-submodular instances with tiny $\delta$ where the adaptive greedy policy is forced (by high-probability mass on isolated realizations) to pay $\Omega(c_{\mathrm{wc}}(\pi^*_{\mathrm{wc}}) \cdot \ln(1/\delta))$ or strictly $> (\ln(Q/\eta)+1) c_{\mathrm{wc}}(\pi^*_{\mathrm{wc}})$. To **prove** YES for an algorithm (or greedy), eliminate the $\ln(1/\delta)$ dependence by analyzing worst-case progress independent of $\delta$ (e.g., potential function over remaining consistent realizations rather than probability mass).

## Candidate Resolution (Half 1) & Companion Artifacts

- **Half 1 proof:** [PROOF.md](PROOF.md) — refutes Half 1 (existence of *any* polynomial-time $\ln(Q/\eta)+1$ worst-case approximation for unit-cost self-certifying Adaptive Stochastic Min Cost Cover) under $\mathsf{P} \neq \mathsf{NP}$ (via Dinur–Steurer *STOC* 2014, Corollary 1.5, and Feige 1998 under $\mathsf{NP} \not\subseteq \mathsf{DTIME}(n^{O(\log\log n)})$), using a Set Cover reduction $\mathcal{I}(U, \mathcal{S})$ with $Q = 2, \eta = 1$, uniform prior, polynomial $|O| = 2|U|+2$, exact polynomial-time oracles and conditional sampling, strong adaptive monotonicity and strong adaptive submodularity, and exact $c_{\mathrm{wc}}(\pi^*_{\mathrm{wc}}) = \mathrm{OPT}_{\mathrm{SC}}(U, \mathcal{S}) + 1$ (plus a multi-copy $Q = 2r$ extension).
- **Verification script:** [verify.py](verify.py) (pure-integer, zero-float, AST-self-audited verifier for the Half 1 reduction, structural axioms, exact minimax DP, Set Cover extractors, multi-copy $r = 2, Q = 4$ extension, and Dinur–Steurer inequalities).
- **Audit:** [AUDIT-pass2.md](AUDIT-pass2.md) (100% strictly blind Pass-2 `PASS`); earlier Pass-1 [AUDIT.md](AUDIT.md) (`MINOR_NITS`).

## Verification

Command:
```text
.venv/bin/python -B -W error -u targets/golovin-krause-jair3278-adaptive-wc-cover/verify.py
```

## Scope and Non-Claims

- This target is `status: reported` for **Half 1** (cleared strictly blind Pass-2 audit in [AUDIT-pass2.md](AUDIT-pass2.md) and independent Gate 3 in [notes/novelty-g3-h1-watch-1-20270101.md](notes/novelty-g3-h1-watch-1-20270101.md)).
- **Important post-2011 revision notice:** Nan and Saligrama (*IEEE Trans. Information Theory* 63(11):7612–7614, 2017) identified a flaw in Golovin and Krause's proof of Theorem 13 (adaptive stochastic set cover / Theorem 5.8). In their December 2017 revision (`arXiv:1003.3967v5`), Golovin and Krause kept Theorem 5.9 (numbered Theorem 14) and the Section 5.2.3 open question verbatim unchanged; [PROOF.md](PROOF.md)'s reduction satisfies even the strengthened `2017` `v5` strong adaptive monotonicity and strong adaptive submodularity hypotheses.
- Nothing in this file or in [PROOF.md](PROOF.md) has been externally peer-reviewed or formalized in Lean 4.

> **Split note (`2027-01-01T06:27:00Z`):** Half 2 (the greedy-policy clause of Section 5.2.3) is split out and refuted as `reported` in [../golovin-krause-jair3278-adaptive-wc-greedy/TARGET.md](../golovin-krause-jair3278-adaptive-wc-greedy/TARGET.md); this parent target is now `reported` for Half 1 (general non-worst-case-submodular polynomial-time approximation) via [PROOF.md](PROOF.md).
