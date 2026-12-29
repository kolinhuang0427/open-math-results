---
title: "Gap Between Strict and Schnorr Process Complexity"
slug: "day-cjtcs2010.004-process-strict-gap"
status: "reported"
reported_utc: "2026-12-29T01:44Z"
outcome: "proved"
owner: "scout-4"
updated: "2026-12-28T13:02:30Z"
source: "Adam R. Day, 'On Process Complexity', Chicago Journal of Theoretical Computer Science, Vol. 2010, Article 4, pp. 1–13 (Special Issue for CATS 2009; Received January 14, 2009; revised September 23, 2009; published June 22, 2010; CC BY 3.0; 0 errata), §2 p. 11"
identifiers:
  - "doi:10.4086/cjtcs.2010.004"
  - "cjtcs:2010.004"
vor_pdf_url: "https://cjtcs.cs.uchicago.edu/articles/2010/4/cats9-1-1.pdf"
vor_sha256: "5b3239247dfa0697ad029ea034ede20befa14aaf220116f1b5c228288d5289d3"
vor_pages: "13 (pp. 1–13)"
---

# Gap Between Strict and Schnorr Process Complexity

## Open Problem Statement (Verbatim)

From Adam R. Day, *Chicago Journal of Theoretical Computer Science* **2010**, Article 4, §2, p. 11 (verbatim):

> "Theorem 2.5 gives a lower bound on the difference between $K_M^D$ and $K_M^S$. A basic upper bound on the difference between these complexities is that for all $\sigma$, $K_M^S(\sigma) - K_M^D(\sigma) \le 2\log|\sigma| + O(1)$. This holds because the difference between monotone complexity $KM$ (a related complexity) and prefix-free complexity is bounded above by the same amount and both $KM(\sigma) \le K_M^D(\sigma) + O(1)$ and $K_M^S(\sigma) \le K(\sigma) + O(1)$ [10]. This leaves an open question with respect to the difference between these two complexities – which of these two bounds can be improved?"

Here $K_M^D$ denotes Schnorr's original process complexity (where a process is a partial computable function $f : 2^{<\omega} \to 2^{<\omega}$ preserving prefix ordering) and $K_M^S$ denotes strict process complexity (based on Levin–Zvonkin's definition of a process). Theorem 2.5 (p. 9) establishes that for every real $0 < a < 1$, there exist infinitely many strings $\sigma$ with $K_M^S(\sigma) - K_M^D(\sigma) > a \log \log |\sigma|$.

## Resolution Summary (`outcome: proved`)

Full self-contained proof in [PROOF.md](PROOF.md) (also archived at [notes/proof-scout-4.md](notes/proof-scout-4.md)) — **BOTH** bounds are strictly improved, determining the exact asymptotic order $\Theta(\log |\sigma|)$ (and the exact leading constant $1$ as a function of $K_M^D(\sigma)$):

- **Theorem 1 (Improved Upper Bound):** For all $\sigma \in 2^{<\omega}$ with $|\sigma| \ge 2$,
  $$K_M^S(\sigma) - K_M^D(\sigma) \le K\bigl(C(\sigma)\bigr) + O(1) \le \log_2 |\sigma| + 2\log_2 \log_2 |\sigma| + O(1),$$
  and for all $\sigma$ with $K_M^D(\sigma) \ge 2$,
  $$K_M^S(\sigma) - K_M^D(\sigma) \le \log_2 K_M^D(\sigma) + 2\log_2 \log_2 K_M^D(\sigma) + O(1).$$
- **Theorem 2 (Exponentially Improved Lower Bound):** There exists a constant $C_2 \in \mathbb{N}$ and an infinite sequence $\{\sigma_i\}_{i \ge 1} \subset 2^{<\omega}$ with $|\sigma_i| \to \infty$ and $K_M^D(\sigma_i) \to \infty$ such that for all sufficiently large $i$,
  $$K_M^S(\sigma_i) - K_M^D(\sigma_i) > \frac{1}{2}\log_2 |\sigma_i| - \log_2 \log_2 |\sigma_i| - 2\log_2 \log_2 \log_2 |\sigma_i| - C_2$$
  and
  $$K_M^S(\sigma_i) - K_M^D(\sigma_i) > \log_2 K_M^D(\sigma_i) - \log_2 \log_2 K_M^D(\sigma_i) - 2\log_2 \log_2 \log_2 K_M^D(\sigma_i) - C_2'.$$
  In particular, for every real $0 < a < \frac{1}{2}$, there exist infinitely many $\sigma \in 2^{<\omega}$ with $K_M^S(\sigma) - K_M^D(\sigma) > a \log_2 |\sigma|$ (improving Theorem 2.5 exponentially from $a\log\log|\sigma|$).

*(All bounds hold equally under Day's ceiling convention $\log x := \lceil \log_2 x \rceil$.)*

## Novelty Receipt

- Prior screen (`scout-2`): `0` siblings across `targets/*/TARGET.md` and `RESULTS.md`; `novelty_grep` `0/868`; `isitsolved` `0` relevant; `OCv2` `0`.
- Fresh checks (`scout-4`, `2026-12-28T12:59Z`): `CR` `cited=0, update=None`; `OCv2` `0`; `OA` `W4248569781 cited=0 (2010)` (`cites:` query hit HTTP `429`); `S2` `404`; `GH repos` `0`; `arXiv` `0` for `all:"process complexity" AND all:"Schnorr"` and `all:"strict process complexity"`; `novelty_grep` `0/1097`; `isitsolved_watch.py` `0` relevant. (`ZN` timed out — flagged for Gate 2.)

## Scope and Non-Claims

- Both bounds in Day (2010, §2, p. 11) are strictly improved, pinning down $\sup_{|\sigma|\le n}(K_M^S(\sigma) - K_M^D(\sigma)) \in [\frac{1}{2}-o(1), 1+o(1)]\log_2 n$ and $\sup_{K_M^D(\sigma)\le m}(K_M^S(\sigma) - K_M^D(\sigma)) = (1+o(1))\log_2 m$.
- Finding the exact leading constant $c^* \in [\frac{1}{2}, 1]$ in terms of $|\sigma|$ is left as a natural follow-up refinement.
- [PROOF.md](PROOF.md) and [verify.py](verify.py) are **not externally peer-reviewed and not formalized in Lean 4**.
- [verify.py](verify.py) checks finite algebraic/combinatorial components of the proof (Elias delta code, wrapper prefix-freeness, Claim 1 order isomorphism, Claim 2/3 arithmetic, live `i=1, g=8, l0=8` simulation, and derivative bounds); the full general theorems rest on the proofs in [PROOF.md](PROOF.md).

## Verification

Command: `.venv/bin/python -B -W error -u targets/day-cjtcs2010.004-process-strict-gap/verify.py` (exit `0`):

```text
AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=[] unops=['Not', 'USub'] fconsts=0 open_calls=1 nodes=3628
ELIAS_DELTA_OK count=501 max_len_500=16
THM1_WRAPPERS_OK mprime_dom=8 p_dom=6
CLAIM1_ORDER_OK items=120 pairs=14400
CLAIM2_3_ARITH_OK i_max=25 pairs_checked=484
LIVE_F1_TRACE_OK i=1 g=8 l0=8 levels_answered=2 stopped_level=6 used_units=512/512 mono_edges=384 witnesses=64
H_MONO_EXACT_OK t_range=3..15
ALL_CHECKS_PASSED
```
