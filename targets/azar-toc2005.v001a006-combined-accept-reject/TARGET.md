---
slug: azar-toc2005.v001a006-combined-accept-reject
title: Simultaneous O(c_A)-accept- and O(c_R)-reject-competitive online combining algorithm
source: Yossi Azar, Avrim Blum, David P. Bunde, and Yishay Mansour, Combining Online Algorithms for Acceptance and Rejection, Theory of Computing, Volume 1 (2005), Article 6, pp. 105-117, Section 6 (p. 114)
status: reported
outcome: proved
owner: scout-2
updated: 2026-12-26T10:31:12Z
doi: 10.4086/toc.2005.v001a006
vor_url: https://theoryofcomputing.org/articles/v001a006/
vor_pdf_url: https://theoryofcomputing.org/articles/v001a006/v001a006.pdf
vor_pdf_sha256: 94f5a23eb79def3aa8420171220f4af9e50b8e360c00674c38cd2f3953854c06
license: ToC Open Access (authors retain copyright; use permitted with attribution)
identifiers: [10.4086/toc.2005.v001a006, ToC v001a006]
---

## Problem Statement

From Yossi Azar, Avrim Blum, David P. Bunde, and Yishay Mansour, *Combining Online Algorithms for Acceptance and Rejection*, *Theory of Computing*, Volume 1 (2005), Article 6 (received January 21, 2005; published September 14, 2005; prelim. SPAA 2003 / SPAA 2004), Section 6 ("Conclusions and open problems"), p. 114:

> We have described procedures that take an algorithm $A$ with competitive ratio $c_A$ for benefit, and an algorithm $R$ with competitive ratio $c_R$ for cost, produce an online algorithm that simultaneously achieves competitive ratio $O(c_A)$ for benefit and $O(c_A c_R)$ for cost. We do not know if it is possible in general to do better. In particular, an ideal result in this direction would achieve $O(c_A)$ for benefit and $O(c_R)$ for cost simultaneously.

**Model (§2, p. 108):** One request arrives per time step $t \ge 1$; each request is served (benefit $1$, cost $0$) or rejected/preempted (benefit $0$, cost $1$), so $\mathrm{BENEFIT}_{\mathrm{ALG}}(\sigma_t) + \mathrm{COST}_{\mathrm{ALG}}(\sigma_t) = t$. The only constraint assumption is monotonicity (every subset of a feasible set is feasible). Input algorithms $A$ and $R$ may be randomized and preemptive, with $\mathbb{E}[\mathrm{BENEFIT}_A(\sigma)] \ge \mathrm{BENEFIT}_{\mathrm{OPT}}(\sigma)/c_A$ and $\mathbb{E}[\mathrm{COST}_R(\sigma)] \le c_R\,\mathrm{COST}_{\mathrm{OPT}}(\sigma)$ ($c_A, c_R \ge 1$).

## Result Summary

**YES (resolved in full by a ratio-oblivious randomized combiner using $10$ equiprobable choices, $< 4$ random bits).** We construct a $4$-state online preemptive combining algorithm $\mathrm{ALG}$ (`BOTH_R`, `H_WAIT`, `H_RACE`, `DUAL_R`) driven purely by $t$ and $\mathrm{COST}_R(\sigma_t)$ (knowing neither $c_A$ nor $c_R$) that draws $(b, c) \in \{0, 1\} \times \{0, 1, 2, 3, 4\}$ uniformly at random once at startup (independent of the input sequence $\sigma$ and of the internal randomness of $A$ and $R$), simulates one execution of $A$ and one execution of $R$, and guarantees for every sequence $\sigma$ and every prefix $\sigma_t$ ($t \ge 1$):

1. **Pointwise cost bound (even against an adaptive adversary):** $\mathrm{COST}_{\mathrm{ALG}}(\sigma_t) \le 17\,\mathrm{COST}_R(\sigma_t)$ for every outcome $(b, c)$, hence $\mathbb{E}[\mathrm{COST}_{\mathrm{ALG}}(\sigma_t)] \le 17 c_R\,\mathrm{COST}_{\mathrm{OPT}}(\sigma_t)$.
2. **Expected benefit bound (oblivious adversary):** $\mathbb{E}_{b,c}[\mathrm{BENEFIT}_{\mathrm{ALG}}(\sigma_t)] \ge \frac{1}{10}\,\mathrm{BENEFIT}_A(\sigma_t)$ for every realization of $A, R$, hence $\mathbb{E}[\mathrm{BENEFIT}_{\mathrm{ALG}}(\sigma_t)] \ge \frac{1}{10 c_A}\,\mathrm{BENEFIT}_{\mathrm{OPT}}(\sigma_t)$.

Full self-contained proof in [PROOF.md](PROOF.md).

## Scope and Non-Claims

- The combiner $\mathrm{ALG}$ is **randomized** (drawing one pair uniformly from $10$ choices, $< 4$ random bits) against an oblivious adversary for the benefit guarantee (the cost guarantee holds pointwise even against an adaptive adversary). No claim is made about whether a purely *deterministic* combiner can achieve $(O(c_A), O(c_R))$ simultaneously.
- This proof assumes the abstract monotone model of Section 2 (p. 108), where a feasible subset $S$ accepted at time $t_H - 1$ remains feasible at subsequent times if no further requests are added to it.
- All arguments and verified computations are not externally peer-reviewed and not formalized in Lean 4.

## Verification

Command: `.venv/bin/python -B -W error -u targets/azar-toc2005.v001a006-combined-accept-reject/verify.py`

Stdout (exit code `0`):
```
OK: all exact pure-integer checks passed
```
