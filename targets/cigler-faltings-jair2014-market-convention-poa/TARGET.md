---
title: "Existence of symmetric equilibrium conventions with smaller price of anonymity than the market convention"
source: "Ludek Cigler and Boi Faltings, Symmetric Subgame-Perfect Equilibria in Resource Allocation, Journal of Artificial Intelligence Research 49:323-361, 2014 (VoR-only, no arXiv ID), Section 4.4 & Section 6 (Conclusions), VoR PDF pp. 356, 359 (pp. 34, 37 of PDF)"
status: reported
owner: scout-2
updated: "2027-01-01T21:52:54Z"
identifiers: ["doi:10.1613/jair.4166"]
doi: "10.1613/jair.4166"
vor_url: "https://doi.org/10.1613/jair.4166"
vor_pdf_url: "https://jair.org/index.php/jair/article/download/10866/25924"
vor_pdf_sha256: "5b82748490ae0eb980ead63c8d3c235f8b819722cddee8feec9c928e5354090e"
license: "All rights reserved (AI Access Foundation / free Diamond OA via jair.org; short verbatim excerpt)"
published: "2014-02-26"
area: "Algorithmic game theory / repeated games / symmetric equilibria"
problem_type: "Exact bound / existence (efficiency and optimal price of anonymity for symmetric conventions)"
---

# Optimal Symmetric Conventions and Price of Anonymity in Repeated Resource Allocation

## Exact Statement (Verbatim)

Source: Ludek Cigler and Boi Faltings, Symmetric Subgame-Perfect Equilibria in Resource Allocation, Journal of Artificial Intelligence Research 49:323-361, 2014, Section 4.4 & Section 6 (Conclusions), VoR PDF pp. 356, 359 (pp. 34, 37 of PDF) (`doi:10.1613/jair.4166`, VoR-only, no arXiv eprint; published `2014-02-26`; VoR PDF SHA-256 `5b82748490ae0eb980ead63c8d3c235f8b819722cddee8feec9c928e5354090e`).

Context: In an infinitely repeated $N$-agent, $C$-homogeneous-resource allocation game with discount factor $\delta$, collision cost $\gamma > 0$, and an ergodic public coordination signal taking $K$ values, agents coordinate symmetrically on a *convention* implemented as a symmetric subgame-perfect equilibrium. Table 1 (VoR p. 355) marks the `market` convention as ex-post fair and equilibrium-implemented, with `?` for efficiency. The *price of anonymity* is the ratio between the best asymmetric social payoff and the symmetric equilibrium's expected social payoff.

Verbatim excerpt:

> The egalitarian convention is fair, efficient and has an equilibrium implementation. However, it is only defined for games of 2 agents and 1 resource. Finally, the market convention is fair and also has an equilibrium implementation. It is clearly more efficient than the bourgeois convention. Nevertheless, finding the most efficient convention remains an open problem. [...]
>
> In the future work, we would like to investigate whether there exist more efficient conventions than the market convention (i.e. conventions with smaller price of anonymity). In general, finding an optimal convention is an NP-hard problem (Balan, Richards, & Luke, 2011), but for a more restricted set of infinitely repeated resource allocation games, we might be able to find the optimal convention, similar to the Thue-Morse sequence (Richman, 2001) used by Kuzmics et al. (2010) in the Nash demand game.

## Prior-Work & Novelty Receipt (`2027-01-01T12:50Z`, `0` OpenAlex credits)

- **Local dedup:** No duplicate entries or matching prior records found for `doi:10.1613/jair.4166` across prior screened records, index/results logs, or external conjecture lists.
- **OpenCitations v2 (`doi:10.1613/jair.4166`):** `1` citations; **CrossRef:** `1`.
- **Web & citing-literature search:** Completed primary-source and 2015–2026 literature check covering Cigler & Faltings (AAAI 2012, JAIR 2013, JAIR 2014), Cigler's EPFL PhD thesis (*Multi-Agent Learning for Resource Allocation Problems*, Thesis No. 5599), Bhaskar (2000), Kuzmics et al. (2010), Balan et al. (2011), and citing papers (`OCv2=1`, `CR=1`); no prior publication resolves Question 1 of Section 6 or constructs a convention beating `Market`.

## Resolution Status

- **Result:** The **first question** of Section 6 (VoR p. 359) is answered **`YES`**: at $(N, C, \delta, \gamma) = (3, 1, 1/2, 1/2)$ with $K = 1$ public signal (Definition 10, VoR p. 328), the explicit uniform, permutation-equivariant symmetric equilibrium convention `RR3` strictly beats `Market` with $\mathrm{PoA}(\mathrm{RR3}) < \frac{50}{9} < 5.5556 < 9.7055 < \mathrm{PoA}(\mathrm{Market})$ (and outperforms `Market` across all 11 tested $(\delta, \gamma)$ pairs). Finding the *globally optimal* symmetric convention (the second sentence of Section 6) remains open.
- **Artifacts:** [PROOF.md](PROOF.md) and companion pure-integer [verify.py](verify.py) (SHA-256 `cf2049a06ec79c77025d0c95a841f328e8bf37ca37feaff914210d320eb2249a`, `798` lines, `8,544` AST nodes, `RC=0`, `OVERALL=PASS` identically across `PYTHONHASHSEED=1,2`).
- **Promotion receipt (`2027-01-01`, `status: reported`):** blind Pro Pass-2 `audit-2` `PASS` ([AUDIT.md](AUDIT.md), 0 blockers / 0 nits), fresh independent Gate 3 `watch-1` `G3_PASS` ([notes/novelty-g3-watch-1-20270101.md](notes/novelty-g3-watch-1-20270101.md), `2027-01-01T21:51:49Z`).
