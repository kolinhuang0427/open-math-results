---
slug: golovin-krause-jair3278-adaptive-wc-greedy
title: "Refutation of Worst-Case ln(Q/eta)+1 Guarantee for the Adaptive Greedy Policy (Golovin–Krause Section 5.2.3, Half 2)"
status: reported
owner: check-2
updated: 2027-01-01T06:27:00Z
source: "D. Golovin and A. Krause, Adaptive Submodularity: Theory and Applications in Active Learning and Stochastic Optimization, Journal of Artificial Intelligence Research 42 (2011), 427-486, Section 5.2.3 (p. 443); revised arXiv:1003.3967v5 (Dec 2017), greedyAlgorithm.tex L659-663"
doi: "10.1613/jair.3278"
vor_url: "https://www.jair.org/index.php/jair/article/view/10731"
vor_pdf_url: "https://www.jair.org/index.php/jair/article/download/10731/25633"
vor_pdf_sha256: "7586329b304ac066ca62fad7d82e642f92d1f5ee958650f86d639ed0d4118fb6"
license: "JAIR open-access diamond VoR (PDF p. 1 copyright notice: 2011 AI Access Foundation. All rights reserved.)"
identifiers: ["doi:10.1613/jair.3278", "jair:10731/25633", "arXiv:1003.3967v5"]
tags: ["adaptive-submodularity", "stochastic-optimization", "approximation-algorithms", "set-cover", "greedy-policy", "counterexample", "split-target"]
---

# Target: Worst-Case $\ln(Q/\eta)+1$ Guarantee for the Adaptive Greedy Policy (Half 2 of Section 5.2.3)

- **Source:** Daniel Golovin and Andreas Krause, *Adaptive Submodularity: Theory and Applications in Active Learning and Stochastic Optimization*, *Journal of Artificial Intelligence Research* **42** (2011), 427–486 (`doi:10.1613/jair.3278`), Section 5.2.3 (p. 443 / PDF p. 17); verbatim identical in `arXiv:1003.3967v5` (December 2017), `greedyAlgorithm.tex`, L659–663.
- **Split origin:** Split from [../golovin-krause-jair3278-adaptive-wc-cover/TARGET.md](../golovin-krause-jair3278-adaptive-wc-cover/TARGET.md), which remains open for **Half 1** (whether *some* polynomial-time algorithm achieves a $\ln(Q/\eta)+1$ worst-case approximation on general self-certifying adaptive-submodular instances beyond the worst-case-submodular subclass).
- **Artifacts:** [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md) (analytic proof for all $k \ge 1$), [verify.py](verify.py) (AST-audited exact integer / `Fraction` verifier), [AUDIT.md](AUDIT.md) (blind Pro Pass-2 `PASS`), [notes/novelty-g2-watch-3-20270101.md](notes/novelty-g2-watch-3-20270101.md) (copied Gate 2 receipt), and [notes/novelty-g3-watch-1-20270101.md](notes/novelty-g3-watch-1-20270101.md) (independent Gate 3 `G3_PASS`, `2027-01-01T06:26Z`).

## Verbatim Problem Statement (Half 2 Scope)

**Section 5.2.3 (*Discussion*), p. 443 (`arXiv:1003.3967v5`, `greedyAlgorithm.tex`, L659–663):**
> "It remains open to determine whether or not Adaptive Stochastic Min Cost Cover with the worst-case cost objective admits a $\ln(Q/\eta)+1$ approximation for self-certifying instances via a polynomial time algorithm, and in particular whether the greedy policy has such an approximation guarantee."

This split target tracks **strictly Half 2**: *"and in particular whether the greedy policy has such an approximation guarantee"* — where "the greedy policy" denotes Golovin and Krause's conditional-expected-marginal-gain adaptive greedy policy $\pi_{\mathrm{greedy}}$ (`greedyAlgorithm.tex`, L4–27), **not** the later worst-case-marginal-gain policy $\Delta_{\mathrm{wc}}$-greedy (Yuan & Tang, *AAMAS* 2023, `arXiv:2210.13694v3`).

## Result & Verification Summary

- **Resolution:** Refuted for all $k \ge 2$ (and shown tight at $\Omega(\ln(1/\delta))$ for Theorem 5.9 of the 2011 *JAIR* VoR, i.e., Theorem 14 of `arXiv:1003.3967v5`) by the uniform-prior $5^k$ family $\mathcal{I}_k$ in [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md).
- **Exact command:**
```text
PYTHONHASHSEED=1 .venv/bin/python -u -B -W error targets/golovin-krause-jair3278-adaptive-wc-greedy/verify.py
```
- **Verbatim stdout (exit code `0`, identical across `PYTHONHASHSEED=1, 2, 3`, zero warnings, no `__pycache__`):**
```text
AST_SELF_AUDIT=PASS imports=['ast', 'fractions', 'itertools', 'signal', 'sys'] nodes=3202
UNIFORM_5K k=1 n_rlz=5 n_psi=24 n_ext=44 n_pairs=99 orders=2 AM=True AS=True SAM=True SAS=True CERT=True WC_SUBMOD=True MARGIN=1/5 GREEDY_WC=3 OPT_WC=2 WC_GREEDY_YT23=2 GREEDY_AVG=9/5
UNIFORM_5K k=2 n_rlz=25 n_psi=144 n_ext=384 n_pairs=1089 orders=4 AM=True AS=True SAM=True SAS=True CERT=True WC_SUBMOD=True MARGIN=1/5 GREEDY_WC=4 OPT_WC=2 WC_GREEDY_YT23=2 GREEDY_AVG=43/25
UNIFORM_5K k=3 n_rlz=125 n_psi=864 n_ext=3024 n_pairs=0 orders=12 AM=True AS=True SAM=True SAS=True CERT=True WC_SUBMOD=True MARGIN=1/5 GREEDY_WC=5 OPT_WC=2 WC_GREEDY_YT23=2 GREEDY_AVG=211/125
UNIFORM_5K_SIM k=4 n_rlz=625 GREEDY_WC=6 OPT_WC=2 GREEDY_AVG=1047/625
BOUNDS_CHECK e_lb=5/2>2 e_ub=3<5 RATIO_GT_LN2P1_FROM_K=2 AVG_LT_2_ALL_K=True THM59_CONSISTENT=True
ALL_GOLOVIN_HALF2_CHECKS_PASSED
```

## Scope and Non-Claims

- Resolves **Half 2** (expected-marginal-gain adaptive greedy policy under $c_{\mathrm{wc}}$) only; **Half 1** remains open in [../golovin-krause-jair3278-adaptive-wc-cover/TARGET.md](../golovin-krause-jair3278-adaptive-wc-cover/TARGET.md) on general non-worst-case-submodular adaptive-submodular self-certifying instances.
- Post-2011 revision note: Nan and Saligrama (*IEEE Trans. Information Theory* **63**(11):7612–7614, 2017) flagged a flaw in Theorem 5.8 (expected-cost adaptive stochastic set cover / Theorem 13 in `arXiv:1003.3967`), addressed in `arXiv:1003.3967v5` via strong adaptive submodularity (and subsequently refined for $c_{\mathrm{avg}}$ by Hellerstein–Kletenik–Parthasarathy, *JAIR* **71**:347–370, 2021).
- Nothing in this target or its companion files has been externally peer-reviewed or formalized in Lean 4.
