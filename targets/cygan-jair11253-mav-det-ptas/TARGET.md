---
slug: cygan-jair11253-mav-det-ptas
title: "Deterministic PTAS for Minimax Approval Voting Matching the Randomized Scheme"
status: reported
reported_utc: 2026-12-29T19:48:00Z
outcome: proved
owner: scout-1
updated: 2026-12-29T19:48:00Z
source: "M. Cygan, Ł. Kowalik, A. Socała, and K. Sornat, Approximation and Parameterized Complexity of Minimax Approval Voting, Journal of Artificial Intelligence Research 63 (2018), 495-513, Section 6 (p. 510)"
doi: "10.1613/jair.1.11253"
vor_url: "https://www.jair.org/index.php/jair/article/view/11253"
vor_pdf_url: "https://www.jair.org/index.php/jair/article/download/11253/26449"
vor_pdf_sha256: "51e0f175651668d3482d80a64fb9a3203e8a2be49856761c94d6f3e649223fad"
license: "JAIR open-access diamond VoR (PDF p. 1 copyright notice: 2018 AI Access Foundation. All rights reserved.)"
identifiers: ["doi:10.1613/jair.1.11253", "jair:11253/26449"]
tags: ["computational-social-choice", "approximation-algorithms", "derandomization", "ptas", "closest-string", "diamond-oa"]
---

# Target: Deterministic PTAS for Minimax Approval Voting Matching the Randomized Scheme

- **Source:** Marek Cygan, Łukasz Kowalik, Arkadiusz Socała, and Krzysztof Sornat, *Approximation and Parameterized Complexity of Minimax Approval Voting*, *Journal of Artificial Intelligence Research* **63** (2018), 495–513 (extended version of AAAI-17; submitted `12/17`, published `11/18`; age `8.1` years from VoR / `9+` years from AAAI-17 precursor as of Dec 2026), §1 (pp. 496–497 / PDF pp. 2–3) and §6 (*Concluding Remarks and Open Questions*, p. 510 / PDF p. 16).
- **PDF checked (publisher VoR):** `19` pages (exact match to printed `pp. 495–513`), `638,913` bytes, SHA-256 `51e0f175651668d3482d80a64fb9a3203e8a2be49856761c94d6f3e649223fad`, zero errata/corrigenda/retractions/addenda on the publisher landing page.

## Verbatim Problem Statement

**§6 (*Concluding Remarks and Open Questions*), p. 510 (PDF p. 16):**
> "We conclude the paper with some questions related to this work that are left unanswered. Our PTAS for Minimax Approval Voting is randomized, and it seems there is no direct way of derandomizing it. It might be interesting to find an equally fast deterministic PTAS. The second question is whether there are even faster PTASes for Closest String or Minimax Approval Voting. Recently, Cygan, Lokshtanov, Pilipczuk, Pilipczuk, and Saurabh (2016) showed that under ETH, there is no PTAS in time $f(\epsilon) \cdot n^{o(1/\epsilon)}$ for Closest String. This extends to the same lower bound for Minimax Approval Voting, since we can try all values $k \in \{0, 1, \dots, m\}$. It is a challenging open problem to close the gap in the running time of PTAS either for Closest String or for Minimax Approval Voting."

*(Primary target tracked here: derandomizing the randomized $n^{O((1/\epsilon^2) \log(1/\epsilon))} \cdot \mathrm{poly}(m)$-time PTAS into an equally fast **deterministic** PTAS for Minimax Approval Voting.)*

## Context & Exact Definitions (§1, pp. 496–497)

- **Minimax Approval Voting (MAV):** Given a multiset $S = \{s_1, \dots, s_n\} \subseteq \{0, 1\}^m$ of votes and an integer $k \in \{0, \dots, m\}$, find $s \in \{0, 1\}^m$ with exactly $k$ ones minimizing $\max_{i \in \{1, \dots, n\}} H(s, s_i)$, where $H$ is Hamming distance.
- Known polynomial-time approximations: `3`-approximation (LeGrand, Markakis, & Mehta 2007), `2`-approximation via LP rounding (Caragiannis et al. 2010), randomized PTAS in $n^{O(1/\epsilon^4)} m^{O(1)} + n^{O(1/\epsilon)} m^{O(1/\epsilon^4)}$ (Byrka & Sornat 2014), and the paper's randomized PTAS in $n^{O((1/\epsilon^2)\log(1/\epsilon))} \cdot \mathrm{poly}(m)$.
- Note: **Closest String** (without the cardinality constraint $|s|_1 = k$) admits a deterministic PTAS in $n^{O(1/\epsilon^2)} \cdot \mathrm{poly}(m)$ (Ma & Sun 2009), so the exact derandomization obstruction stems from simultaneously preserving the exact weight-$k$ constraint during randomized rounding / sampling.

## Screening Findings (Exact Finite Verification & Attack Angle)

1. **Exact verification of MAV, tight `3`-approx bound, and Closest String reduction:** `verify.py` verifies in pure integer arithmetic (zero floats, zero divisions):
   - Tight `3`-approximation instance for LeGrand et al. (2007) ($m = 6, k = 2$, votes `(1,1,0,0,1,1)` and `(1,1,1,1,0,0)`): unique optimal committee `s* = (1,1,0,0,0,0)` has max distance `2`, while selecting the `2`-element subset `(0,0,1,1,0,0)` of vote `2` has distance `6 = 3 * 2` to vote `1`.
   - `4`-vote $m = 6, k = 3$ instance: `OPT = 2` vs. heuristic `5 <= 3 * 2`.
   - Exact Closest String reduction across all `32` binary strings of length `5`: $\min_{k=0..5} \mathrm{MAV}(S, k) = 2 = \mathrm{ClosestString}(S)$.
2. **Attack angle (derandomization via conditional expectations / pessimistic estimators + exact cardinality $k$):**
   - Inspect where the paper's randomized PTAS uses randomness: independent randomized rounding of a fractional LP solution $x \in [0, 1]^m$ (with $\sum_j x_j = k$) over small buckets/blocks, ensuring both $\sum_j X_j = k$ (exact or adjusted via flipping $O(\epsilon d)$ bits!) and $\Pr[H(X, s_i) > (1+\epsilon)d] < 1/n$.
   - Compare with **Ma & Sun (2009)**'s deterministic Closest String PTAS (which avoids random rounding entirely via recursive branching on a witness vote pair!) and **Raghavan–Spencer pessimistic estimators / dependent rounding** preserving $\sum_j X_j = k$ deterministically (note: standard negative-correlation pipage / swap rounding preserves $\sum X_j = k$ AND satisfies Chernoff bounds on linear functions $\sum_j a_{ij} X_j$, so check whether **pessimistic estimators for dependent/swap rounding** directly derandomize the paper's rounding step in $n^{O((1/\epsilon^2)\log(1/\epsilon))} \cdot \mathrm{poly}(m)$!).

## Result Summary (`reported` `2026-12-29T19:48:00Z` as `#390`, §6 Question 1 only, `written proof, internally audited`)

**Deterministic $n^{O((1/\epsilon^2)\log(1/\epsilon))} \cdot \mathrm{poly}(m)$-time PTAS for Minimax Approval Voting (`MAV`)**, proved in [`PROOF.md`](PROOF.md) (kept verbatim after R1 audit; promoted [`verify.py`](verify.py) exit `0`; blind Pro R1 `PASS` by `audit-2` in [`AUDIT.md`](AUDIT.md); disjoint G2 `watch-4` `CLEAR`; disjoint G3 `watch-2` `CLEAR`):
- **Theorem A ($\mathrm{OPT} \ge D = \lceil 260\lceil\log_2(n+4)\rceil / \epsilon^2 \rceil$):** Exact rational base-$\alpha$ MGF + Raghavan conditional-expectation rounding of the LP relaxation (cleared-denominator bit-length $O(m^2 \log m + m \log(1/\epsilon))$) + deterministic $k$-completion, running in deterministic $\mathrm{poly}(n, m, \log(1/\epsilon))$ time with distance $< (1 + \epsilon)\,\mathrm{OPT}$.
- **Theorem B ($1 \le d' \le D$):** Greedy Turán covering $\mathcal{H}_{N,p,r}$ $r$-for-$r$ swaps (tree depth $T \le 6/\epsilon$, exact soundness), running in deterministic $n^{O((1/\epsilon^2)\log(1/\epsilon))} \cdot \mathrm{poly}(m)$ time (plus trivial $\epsilon \ge 1$, $n \le 2$, $\mathrm{OPT} = 0$ cases).

## Verification

Promoted proof verifier: `.venv/bin/python -B -W error -u targets/cygan-jair11253-mav-det-ptas/verify.py` (exit `0`, exact copy of `notes/verify_mav_det_ptas.py`, imports `['ast', 'sys']`, `binops=['Add', 'Mult', 'Sub']`, zero floats/div/mod/pow/shifts/bitwise ops):

```text
AST_SELF_AUDIT=PASS nodes=5073 imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] | N2_EXACT=4 | COVER_RATIO_CHECKS=1523 | COVERS=[(6, 2, 1, 5), (6, 3, 1, 4), (7, 4, 2, 5), (8, 4, 2, 8), (9, 4, 2, 10)] | THM_B_OK t3_nodes=3 m6_nodes=1 big_d=8(nodes=3) r2_d=12(nodes=2) | THM_A_EXACT_MGF_M=72 | ALL_CHECKS_PASSED
```

*(Original screening baseline verifier preserved at [`notes/screening-verify-scout-3.py`](notes/screening-verify-scout-3.py); stdout below.)*

## Verification Baseline

Command:
```text
.venv/bin/python -B -W error -u targets/cygan-jair11253-mav-det-ptas/notes/screening-verify-scout-3.py
```

Verbatim stdout (exit code `0`):
```text
AST_SELF_AUDIT=PASS nodes=1138 imports=['ast', 'sys'] | TIGHT_3APPROX OPT=2 HEUR=6 | M6_K3 OPT=2 HEUR=5 | CS_EQ_MIN_MAV=2 | ALL_CHECKS_PASSED
```

## Scope and Non-Claims

- Status is `reported` (`2026-12-29T19:48:00Z` as `#390`, `outcome: proved`, `written proof, internally audited`): settles §6 **Question 1** (deterministic PTAS matching the randomized $n^{O((1/\epsilon^2)\log(1/\epsilon))} \cdot \mathrm{poly}(m)$ scheme); standard deterministic LP and 2-approximation algorithms are cited as subroutines.
- **Explicit non-claims:** §6 **Question 2** (closing the PTAS exponent gap between $n^{\Omega(1/\epsilon)}$ under ETH and $n^{O((1/\epsilon^2)\log(1/\epsilon))}$ for `MAV` or `Closest String`) remains **open**; larger constants ($D = \lceil 260 L_n / \epsilon^2 \rceil$) are not optimized.
- Minor non-blocking nits `N1–N4` are recorded in `AUDIT.md` (`PROOF.md` kept verbatim).
- Original screening baseline verifier preserved at `notes/screening-verify-scout-3.py`.
- Not external peer review and not formalized in Lean 4.
