# Thielen & Krumke (2009) — Exponential Oracle Query Lower Bounds for Strong Implementability

- **slug:** `thielen-0909.5029-oracle-lower-bound`
- **status:** reported
- **owner:** scout-2
- **created:** 2026-12-23T21:33:09Z
- **updated:** 2026-12-28T00:08:26Z
- **source:** Clemens Thielen and Sven O. Krumke, *"Complexity of Strong Implementability"*, `arXiv:0909.5029v1` (`ACAC2009.tex`, §1 `L245–251`; submitted `2009-09-28`); *4th Athens Colloquium on Algorithms and Complexity (ACAC 2009)* / *EPTCS* `4:1–12` (2009), `doi:10.4204/EPTCS.4.1` (open-access *EPTCS*-only VoR).
- **age:** 17 years (2009–2026)
- **area:** Algorithmic game theory / query complexity (`cs.GT`, `cs.CC`)

## Exact Problem Statement

In §1 (`ACAC2009.tex:245–251`), Thielen and Krumke write:

> Observe that, in general, the encoding length is exponential in the number~$n$ of agents, since, even when each agent has just two possible types, we have $|\Theta|=2^n$. It remains an interesting question for future research to study the problem and its complexity if the valuation functions~$V_i$, the probability distribution~$p$, and the social choice function~$f$ are not explicitly specified but can only be accessed via an oracle. In this case, one would be interested in the existence/non-existence of oracle-polynomial time/space algorithms. We conjecture that exponential lower bounds can be proved in this setting.

*(Note: This open problem is distinct from the paper's `PSPACE`-completeness conjecture at `ACAC2009.tex:132–133`, which is targeted separately in `targets/thielen-0909.5029-strong-impl-sigma3p/` and explicitly lists `ACAC2009.tex:247–251` as an Explicit Non-Claim.)*

## Result Summary

**YES (oracle-time / query complexity settled unconditionally and in strong form).** See [PROOF.md](PROOF.md) and zero-float exact verification script [verify.py](verify.py).

For Strong Implementability with $n$ agents, $|X| = 2$, $|\Theta_i| = 2$ ($|\Theta| = 2^n$), strictly positive rational priors $p(\theta) > 0$, and $O(n)$-bit integer/dyadic entries — under arbitrary (finite or infinite) bid sets $S_i$, arbitrary rational payments $P : S \to \mathbb{Q}^n$, and either pure or mixed Bayesian equilibria — **no oracle-polynomial-time (in fact no $o(2^n)$-query) deterministic or randomized algorithm exists**. Moreover, this holds **separately** even when any **two** of $(f, V, p)$ are publicly known and only the remaining **one** is hidden behind an oracle:

1. **Theorem 1 ($f$-only oracle, all $n \ge 1$):** With $V_i \equiv 0$ and uniform $p \equiv 2^{-n}$ fixed, a 5-line coordinatewise-bijection lemma proves $f$ is strongly implementable iff $f$ is constant. Every deterministic algorithm requires **$\ge 2^n$** queries to $f$; every $\varepsilon$-error randomized algorithm ($\varepsilon \in [0, 1/2)$) requires **$\ge (1 - 2\varepsilon) 2^n$** expected (and hence worst-case) queries. *(Remark: for constant $n$ and $|\Theta_i| = m$, the same proof gives $\ge \prod_{i=1}^n |\Theta_i| = |\Theta|$ deterministic queries.)*
2. **Theorem 2 ($V$-only oracle, all $n \ge 1$):** With $f(\theta) = \theta_1$, uniform $p \equiv 2^{-n}$, and $V_i \equiv 0$ ($i \ge 2$) fixed, a 3-line 2-cycle Bayesian monotonicity condition ($\star$) rules out any single-entry perturbation $V_1^{(\theta^*)}(1 - \theta^*_1, \theta^*) = 2^{n+1}$ of the strongly implementable base $V_1^{(0)}(x, \theta) = \mathbf{1}[x = \theta_1]$. Every deterministic algorithm requires **$\ge 2^n$** queries to $V$ (even if a query at $\theta$ returns all $2n$ values $V_i(x, \theta)$); every $\varepsilon$-error randomized algorithm requires **$\ge (1 - 2\varepsilon) 2^n$** expected (and hence worst-case) queries.
3. **Theorem 3 ($p$-only oracle, all $n \ge 2$):** With $f(\theta) = \theta_1$ and explicit $O(n)$-bit integer valuations $V_1$ fixed ($V_i \equiv 0$ for $i \ge 2$), shifting mass $2^{-(n+1)}$ from $(b, \theta^*_{-1})$ to $(b, \theta^{**}_{-1})$ (for both $b \in \{0, 1\}$, preserving $p > 0$, $\sum p = 1$, and $q_1(\cdot \mid 0) = q_1(\cdot \mid 1)$) flips Strong Implementability from YES to NO via ($\star$). Every deterministic algorithm requires **$\ge 2^{n-2}$** queries to $p$; every $\varepsilon$-error randomized algorithm requires **$\ge (1 - 2\varepsilon) 2^{n-2}$** expected (and hence worst-case) queries.

### Explicit Non-Claims
- **Oracle-polynomial space (without a time bound)** — i.e., whether an oracle Turing machine with $\mathrm{poly}(n)$ work-tape space and unrestricted time can decide Strong Implementability — is **not** resolved here.

## Pre-Claim Dedup & Novelty Checks

- `targets/`: only `thielen-0909.5029-strong-impl-sigma3p/` exists, which targets `ACAC2009.tex:132–133` (`PSPACE`-completeness) and explicitly lists `ACAC2009.tex:247–251` as an Explicit Non-Claim. No target exists for `oracle-lower-bound`.
- `tools/novelty_grep.py 0909.5029 Thielen "strong implementability"`: `0` hits across `532` files.
- `tools/isitsolved_watch.py query "Strong Implementability"`: `0` related hits (`1` unrelated open `IIS-O-0173`, `54` unrelated reports).
- `OCv2` `doi:10.4204/EPTCS.4.1`: `0` citations (`200 OK`).
- `Semantic Scholar` `DOI:10.4204/EPTCS.4.1/citations`: `0` citations (`200 OK`).
- `DataCite` `10.4204/EPTCS.4.1`: `404` (EPTCS DOI not indexed in this lookup; prior `scout-3` receipt in `thielen-0909.5029-strong-impl-sigma3p/TARGET.md` recorded `CrossRef` `0`, `OpenAlex` `0`, `Zenodo` `0`, `HAL` `0`, `Figshare` `0`, `GitHub` `0`).
- `search_web` `"strong implementability" "oracle" "lower bound" OR "Thielen" "Krumke" "implementability"`: no prior oracle query lower bound found.
