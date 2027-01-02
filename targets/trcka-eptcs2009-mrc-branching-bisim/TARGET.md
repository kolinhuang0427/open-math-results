---
title: "Does branching bisimulation imply weak bisimulation (and a commuting lumping diagram) for Markov reward chains?"
source: "Nikola Trčka, Strong, Weak and Branching Bisimulation for Transition Systems and Markov Reward Chains: A Unifying Matrix Approach, QFM'09, EPTCS 13, pp. 55-65, 2009; arXiv:0912.1902, Section 4 (Markov Reward Chains), Definition 4.4, p. 64"
status: reported
owner: scout-2
updated: "2027-01-02T04:20:06Z"
identifiers: ["doi:10.4204/EPTCS.13.5", "arXiv:0912.1902"]
doi: "10.4204/EPTCS.13.5"
vor_url: "https://doi.org/10.4204/EPTCS.13.5"
vor_pdf_url: "https://arxiv.org/pdf/0912.1902"
vor_pdf_sha256: "b35786b39baf40e762c93d184c69134660ede1c98210a92dfceb1479f408f4df"
arxiv_src_sha256: "cec28bfa3a6256c60c2eef989ae3780f155e6a6313b56bd7239cd3906c36b5eb"
license: "EPTCS Open Access (no CC badge printed on PDF p. 1)"
published: "2009-12-10"
area: "Quantitative verification / Markov reward chains / bisimulation / matrix algebra"
problem_type: "Exact implication and commuting-diagram question (finite counterexample or proof)"
---

# Branching vs. Weak Bisimulation for Markov Reward Chains

## Exact Statement (Verbatim)

Source: Nikola Trčka, Strong, Weak and Branching Bisimulation for Transition Systems and Markov Reward Chains: A Unifying Matrix Approach, QFM'09, EPTCS 13, pp. 55-65, 2009; arXiv:0912.1902, Section 4 (Markov Reward Chains), Definition 4.4, p. 64 (`doi:10.4204/EPTCS.13.5`; S. Andova et al. (Eds.): Workshop on Quantitative Formal Methods: Theory and Applications (QFM'09). EPTCS 13, 2009, pp. 55-65; published `2009-12-10`; VoR PDF SHA-256 `b35786b39baf40e762c93d184c69134660ede1c98210a92dfceb1479f408f4df`; arXiv eprint SHA-256 `cec28bfa3a6256c60c2eef989ae3780f155e6a6313b56bd7239cd3906c36b5eb`).

Context: Trčka unifies strong, weak, and branching bisimulation for labeled transition systems (boolean matrices) and Markov reward chains (real matrices) via collector matrices $V \in \{0,1\}^{n \times N}$ and distributor matrices $U$. Strong and weak bisimulation on Markov reward chains recover ordinary and $\tau$-lumpability, respectively. Writing $Q = Q_s + \tau Q_f$ for slow and fast generator matrices $Q_s, Q_f$, Definition 4.4 (Branching bisimulation-MRC) defines a branching bisimulation on a Markov reward chain $(\sigma, Q_s, Q_f, \rho)$ using the diagonal-adapted intra-block generator $Q_f^{(V)}$ (obtained from $Q_f \sqcap V V^\top$) and its ergodic projection $\Pi^{(V)}$.

Verbatim excerpt:

> Definition 4.4 (Branching bisimulation-MRC) A collector matrix $V \in \{0,1\}^{n \times N}$ is called a *branching bisimulation* on the Markov reward chain $(\sigma, Q_s, Q_f, \rho)$ if
> $$V U \Pi^{(V)} Q_f V = \Pi_V Q_f V, \quad V U \Pi^{(V)} Q_s V = \Pi^{(V)} Q_s V, \quad \text{and} \quad V U \Pi^{(V)} \rho = \Pi^{(V)} \rho,$$
> where $\Pi^{(V)}$ is the ergodic projection of $Q_f^{(V)}$, and $U$ is some distributor for $V$. [In the compiled VoR PDF, the first RHS prints $\Pi_V$ for $\Pi^{(V)}$.]
>
> Note that there is actually no branching structure to be preserved in Markov reward chains as (almost) every $\tau$, being instantaneous in the limit, would have priority over any regular (exponential) transition. This makes the usefulness of branching bisimulation in this setting questionable. Moreover, in contrast to transition systems theory, we have not been able to prove that the above definition ensures that every branching bisimulation is also a weak bisimulation, nor whether there exists a commuting diagram similar to the one for strong and weak lumping.

*Note: Extracted verbatim from Section 4 (Markov Reward Chains), Definition 4.4, EPTCS 13 VoR PDF, p. 64.*

## Initial Tractability Note

- Self-contained finite-dimensional linear-algebraic YES/NO question: because $Q_f, Q_s$ are small generator matrices and $V$ partitions $n$ states into $N$ blocks, test small $n = 3, 4, 5$ Markov reward chains symbolically (exact rationals) to hunt for a counterexample where $V$ satisfies Definition 4.4 (Branching bisimulation-MRC) for some distributor $U$ yet fails the weak-bisimulation ($\tau$-lumpability) equations—or uncover the algebraic obstacle/proof!

## Resolution Status

- **Outcome:** **FALSE** (3-state and 4-state Markov reward chain counterexamples; no commuting lumping diagram onto the quotient induced by $V$). See [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md) and companion pure-integer [verify.py](verify.py) (SHA-256 prefix `b110a83a`, `496` lines, `17438` B, `5179` AST nodes, `2` exact `//` ops at line `126`, `RC=0`, `DET=True`).
