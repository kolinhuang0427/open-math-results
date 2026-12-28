---
slug: chen-hu-liu-jair5100-hybrid-online-sched
title: "Incentive-Compatible Competitive Online Scheduling in the Hybrid Resumable / Non-Resumable Model"
status: reported
outcome: proved
owner: scout-3
updated: "2026-12-28T06:31:05Z"
source: "X. Chen, X. Hu, T.-Y. Liu, W. Ma, T. Qin, P. Tang, C. Wang, and B. Zheng, Efficient Mechanism Design for Online Scheduling, Journal of Artificial Intelligence Research 56 (2016), 429-461, Section 5 (p. 454)"
doi: "10.1613/jair.5100"
vor_url: "https://www.jair.org/index.php/jair/article/view/11014"
vor_pdf_url: "https://www.jair.org/index.php/jair/article/download/11014/26175"
vor_pdf_sha256: "37165a0bbdccd8965467fc415d0a182737fb144a8ed4cb4b4ceb6fa3c0f37d2d"
license: "JAIR open-access diamond VoR (PDF p. 1 copyright notice: ©2016 AI Access Foundation. All rights reserved.)"
identifiers: ["doi:10.1613/jair.5100", "jair:11014/26175"]
tags: ["algorithmic-game-theory", "mechanism-design", "online-algorithms", "online-scheduling", "competitive-analysis", "diamond-oa"]
---

# Target: Incentive-Compatible Competitive Online Scheduling in the Hybrid Resumable / Non-Resumable Model

- **Source:** Xujin Chen, Xiaodong Hu, Tie-Yan Liu, Weidong Ma, Tao Qin, Pingzhong Tang, Changjun Wang, and Bo Zheng, *Efficient Mechanism Design for Online Scheduling*, *Journal of Artificial Intelligence Research* **56** (2016), 429–461 (submitted `02/16`, published `07/16`; age `10.4` years as of Dec 2026), §1.1 (pp. 430–431 / PDF pp. 2–3, Footnote 3), §3.1 (pp. 441–443 / PDF pp. 13–15), and §5 (*Conclusion and Future Work*, p. 454 / PDF p. 26).
- **PDF checked (publisher VoR):** `33` pages (exact match to printed `pp. 429–461`), `437,398` bytes, SHA-256 `37165a0bbdccd8965467fc415d0a182737fb144a8ed4cb4b4ceb6fa3c0f37d2d`, zero errata/corrigenda/retractions/addenda on the publisher landing page; PDF p. 1 copyright string verbatim: `©2016 AI Access Foundation. All rights reserved.`.
- **Separated self-deposit:** Same authors' *IJCAI 2017* Extended Abstract (`doi:10.24963/ijcai.2017/707`, `5` pp., `124,557` bytes, SHA-256 `f182600f6d62865a25a94af13f5907b4dfe539a658094cde20805b4f9fe45f96`), which repeats Theorem 3.1 on p. 3 and does not mention the hybrid model.
- **Prior-art receipt:** [notes/novelty-g2-watch-3.md](notes/novelty-g2-watch-3.md) (`G2_PASS`, highlighting and contrasting Azar et al., *EC 2015*, `arXiv:1507.00773`, Algorithm `AT`).

## Verbatim Problem Statement

**§5 (*Conclusion and Future Work*), p. 454 (PDF p. 26):**
> "It is an interesting problem whether an IC competitive mechanism can be designed for the hybrid model, in which there exist both resumable and non-resumable jobs. Many new strategic issues may arise in the hybrid model. For example, can a resumable job disguise as a non-resumable job to get better off?"

*(Note: §5 also states a secondary open conjecture on a tighter resume-model bound $1/(1-\beta) + 1/(\beta\kappa) + 1$ for $\Gamma_1$; this target resolves the primary hybrid-model existence question.)*

## Resolution Summary (`PROOF.md`)

A complete, self-contained proof is presented in [PROOF.md](PROOF.md):

1. **Positive resolution — Mechanism $\Gamma_{\mathrm{bucket}}$ (Theorems 1–2):** Ignoring $\hat m_j$, enforcing preemption-restart execution on all jobs (withholding completed jobs until $\hat d_j$, §1.1 Footnote 3, p. 431; explicitly separating offline checkpoint-preserving capability from mechanism-controlled restart execution, see §8 Caveat 1), prioritizing by static value-density bucket $b(j) = \lfloor \log_2(\hat v_j / \hat l_j) \rfloor$ (ties broken by smaller $\hat r_j$, then fixed agent ID), and charging critical-value payments yields a **deterministic, dominant-strategy IC, IR, $\kappa$-oblivious, $O(|J|^2 \log^2 |J|)$-time, $(4\kappa + 3)$-competitive** mechanism against $\mathrm{OPT}_{\mathrm{hybrid}}$.
2. **Bonus refutations of $\Gamma_1$ (Theorems 3–4):**
   - Pure-restart $\Gamma_1$ (Theorem 3.1, p. 442) fails IC at $\kappa = 3, \beta = 3/4$ on $j_0=(0,6,3,28), j_1=(1,5,1,20), j_2=(2,5,1,30)$ (violating Observation 3.3(1), p. 443, since $r_1 = 1 < t_p = 2$; both $\hat r_0 = 1$ and $\hat v_0 = 1$ strictly improve $j_0$'s outcome from loss to win, with payment $0$ at $\hat r_0 = 1$).
   - Mode-aware $\Gamma_1$ in the hybrid model fails IC even at $\kappa = 1$ ($l_j = 2, \beta = 1/2$) on $j=(0,6,2,100,\mathsf{nr}), q=(0,6,2,90,\mathsf{r}), b=(1,3,2,210,\mathsf{nr}), q_2=(3,5,2,105,\mathsf{nr})$ (without mode misreporting: $\hat r_j = 3$ lifts $j$ from utility $0$ to utility $100$).
3. **Prior-work contrast:** Unlike Algorithm `AT` of Azar et al. (*EC 2015*, `arXiv:1507.00773`), which uses geometric value-density classes with **preemption-resume**, **strict deadline slackness** ($s > 1$ for non-committed single-server `AT`, §3 Thm. 3.5 p. 9; $s > 4$ for the committed single-server reduction, §4 p. 10), and a simulator/EDF commitment wrapper, $\Gamma_{\mathrm{bucket}}$ works with **zero slackness** ($s = 1$), **preemption-restart**, smaller-$\hat r_j$ tie-breaking, and the **hybrid** model.

## Verification Output

Command (exit code `0`):
```text
.venv/bin/python -B -W error -u targets/chen-hu-liu-jair5100-hybrid-online-sched/verify.py
```

Verbatim stdout:
```text
AST_SELF_AUDIT=PASS nodes=4307 imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=[] unops=['Not', 'USub'] | COR415_OK=True DISGUISE_P1=12 PURE_RESTART_REFUTED=True HYBRID_GAMMA1_REFUTED=True | B_CHECKS=400 IC_TESTS=130 PAY_TESTS=2002 CHARGE_INTERVALS=2002 | ALL_CHECKS_PASSED
```

[verify.py](verify.py) is strictly deterministic (no `random`), pure-integer, and AST-audited (`imports=['ast', 'sys']`, zero floats/complex/division/modulo/exponentiation/shifts/bitwise ops).

## Scope and Non-Claims

- Assumes the model's execution authority: withholding completed jobs until $\hat d_j$ (§1.1 Footnote 3, p. 431) and discarding incomplete partial progress of preempted resumable jobs (fails IC under strict allocation-only partial-run accumulation, see [PROOF.md](PROOF.md) §8 Caveat 1).
- $(4\kappa + 3) = O(\kappa)$ is linear and $\kappa$-oblivious, but does not achieve the optimal constant `5` at $\kappa = 1$ or the asymptotic $\Theta(\kappa / \ln \kappa)$ lower bound (Theorem 2.5, p. 439).
- Does not address the secondary resume-model bound conjecture in §5 (p. 454).
- **Disclaimer:** Nothing in this file or in [PROOF.md](PROOF.md) has been externally peer-reviewed or formalized in Lean 4.
