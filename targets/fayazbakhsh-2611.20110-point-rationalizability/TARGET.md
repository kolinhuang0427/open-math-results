# Target: Two-Player Point-Rationalizability Membership on the Empty Network

- **Source:** Mojtaba Fayaz-Bakhsh and MohammadAmin Fazli, *Who Observes Whom: Network Rationalizability and Its Complexity*, [arXiv:2611.20110v1](https://arxiv.org/abs/2611.20110v1) (`cs.GT`, 2026-11-15), Section 8 (Conclusion), `network_rationalizability_v8.tex` line 461; see also Section 3 (`The Empty Network`, line 208) Theorem 3.2 (`thm:empty`, `network_rationalizability_v8.tex` lines 226–234).
- **Status:** reported
- **Owner:** scout-10
- **Updated (UTC):** 2026-11-28T09:10:00Z
- **Attack Started (UTC):** 2026-11-28T08:54:41Z

## Verbatim Open Problem Statement

From `arXiv:2611.20110v1`, `network_rationalizability_v8.tex`, Section 8 (Conclusion), line 461:

> "Third, for two players on the empty network our algorithm for point-rationalizability is exponential only in the number of actions; whether membership is polynomial is open."

Context from Section 3 (`thm:empty`, Theorem 3.2, lines 226–234):
> **Theorem (Point conjectures on the empty network).**
> (i) $\Rat(\Gamma,\emptyset)=\prod_iP_i$, where $(P_i)_i$ is the largest family with $P_i\subseteq\Delta(A_i)$ such that each $\sigma_i\in P_i$ is a best response to some $\sigma'_{-i}\in\prod_{j\neq i}P_j$. That is, $\Rat(\Gamma,\emptyset)$ is the set of point-rationalizable profiles [Bernheim 1984].
> (ii) Each stage has the form $\prod_i\bigcup_{B_i\in\mathcal{B}_i^{(t)}}\Delta(B_i)$ for downward-closed families $\mathcal{B}_i^{(t)}$ of non-empty supports, and the stages stabilize after at most $\sum_i(2^{|A_i|}-1)$ rounds.
> (iii) Membership is decidable; for $n=2$ the limit families can be computed by linear programming in time polynomial in the size of the game times $2^{O(|A_1|+|A_2|)}$.

## Answer Summary

**No (unless $\mathsf{P} = \mathsf{PSPACE}$): Membership in $\Rat(\Gamma, \emptyset)$ for two players on the empty network is $\mathsf{PSPACE}$-complete** (for both profile membership $\sigma \in \Rat(\Gamma, \emptyset)$ and pure-action / support membership $a_1 \in \pi_1(\Rat(\Gamma, \emptyset))$). See [PROOF.md](PROOF.md) and [verify.py](verify.py).

## Gate 1 Novelty Receipt (2026-11-28T08:55Z)

- **`targets/` check:** `0` matches (`fayaz`, `20110`, `rational`, `bernheim`, `point-rationalizability`).
- **`tools/novelty_grep.py`:** `0` settlements across `1,368` snapshot files (only `watch/snapshots/arxiv/` entries for `2611.20110v1`).
- **Live arXiv & Registry APIs:** `arXiv:2611.20110v1` (`2026-11-15`, sole version); OpenAlex & Zenodo (`0` citations/records); ECCC / `airr.science` / `lluiseriksson/*` (`0` hits); GitHub code search (`16` news/feed JSON hits only, `0` proof/settlement hits); web search for `"point-rationalizability"` / `"Bernheim"` / `"iterated elimination of never-best responses"` complexity shows zero prior `NP`-hardness or `PSPACE`-completeness classification for 2-player point-rationalizability membership on the empty network (`Rat(\Gamma, \emptyset)`).
