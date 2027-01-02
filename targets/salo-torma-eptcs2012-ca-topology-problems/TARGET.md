---
slug: "salo-torma-eptcs2012-ca-topology-problems"
title: "Entropy continuity on reversible CA and closure of transitive CA in uniform Bernoulli space"
status: reported
owner: scout-1
updated: "2027-01-02T03:37:58Z"
source: "Ville Salo and Ilkka Törmä, Topology Inspired Problems for Cellular Automata, and a Counterexample in Topology, AUTOMATA & JAC 2012, EPTCS 90, pp. 53-68, 2012; arXiv:1208.2783, end of Section 4 (compiled EPTCS p. 63, PDF p. 11)"
identifiers: ["doi:10.4204/EPTCS.90.5", "arXiv:1208.2783"]
doi: "10.4204/EPTCS.90.5"
arxiv: "1208.2783"
venue: "AUTOMATA & JAC 2012, EPTCS 90"
year: 2012
age_years: 14
vor_url: "https://doi.org/10.4204/EPTCS.90.5"
vor_pdf_url: "https://arxiv.org/pdf/1208.2783"
vor_pdf_sha256: "6fd7f6eb62555b8ef3cb6a6747b277f9a737a96541d86f4ac8cdc944caea34d0"
arxiv_src_sha256: "969bc23dde5fc6f9515076dd3363dab24f36a07c02591628537692ef0a8ede77"
license: "CC-BY (Creative Commons Attribution License, verified PDF p. 1)"
published: "2012-08-13"
area: "Cellular automata / symbolic dynamics / topology"
problem_type: "YES/NO topological question + explicit conjecture"
---

# Entropy Continuity on $\mathrm{REV}$ and Closure of Transitive Cellular Automata

## Exact Statement (Verbatim)

Source: Ville Salo and Ilkka Törmä, *Topology Inspired Problems for Cellular Automata, and a Counterexample in Topology*, AUTOMATA & JAC 2012, EPTCS 90, pp. 53-68, 2012; `arXiv:1208.2783`, end of Section 4 (compiled EPTCS p. 63, PDF p. 11; `doi:10.4204/EPTCS.90.5`; published `2012-08-13`; VoR/arXiv PDF SHA-256 `6fd7f6eb62555b8ef3cb6a6747b277f9a737a96541d86f4ac8cdc944caea34d0`; arXiv eprint SHA-256 `969bc23dde5fc6f9515076dd3363dab24f36a07c02591628537692ef0a8ede77`).

Context: Salo and Törmä study two topologies on cellular automata over a fixed alphabet (the pointwise topology and the uniform Bernoulli metric topology) and show full topological entropy $h$ is discontinuous even on reversible cellular automata $\mathrm{REV}$. They leave two explicit open problems at the end of Section 4 ("Topologizing the CA by measuring preimages: the combinatorial approach", compiled EPTCS p. 63, PDF p. 11; where $h_+ : (\mathrm{REV}, \circ) \to (\mathbb{Q}_{>0}, \cdot)$ denotes Kari's right-stairs / information-flow homomorphism of Definition 3, pp. 62–63).

Verbatim excerpt:

> Question 1. Is $h_+ : \mathrm{REV} \to \mathbb{Q}$ continuous when $\mathrm{REV}$ has the pointwise topology?
>
> Conjecture 1. Transitive CA are not closed in the uniform Bernoulli space.

*Note: Extracted verbatim from the compiled EPTCS 90 VoR PDF (numbered `Question 1.` and `Conjecture 1.` on p. 63).*

## Initial Tractability Note

- Constructive target (AUTOMATA & JAC 2012, EPTCS 90): either construct a sequence of transitive CA converging in uniform Bernoulli metric to a non-transitive CA (disproving closedness) or prove closedness; similarly test $h_+$ discontinuity via rotating-marker reversible CA.

## Candidate Result (Conjecture 1 Only)

- **Summary:** Conjecture 1 ONLY (`YES` on $\Sigma = \{0, 1\}^2$, $|\Sigma| = 4$): the explicit $2$-to-$1$ surjective cellular automata $c_i(a, b)_j = (a_j \oplus a_{j+1},\, b_j \oplus \mathbf{1}[a_{[j, j+i-1]} = 1^i])$ ($i \ge 2$) are topologically mixing (hence transitive) and converge to the non-transitive surjective CA $c(a, b)_j = (a_j \oplus a_{j+1}, b_j)$ at exact uniform Bernoulli distance $\delta(c_i, c) = 2^{-i} \to 0$. Question 1 ($h_+ : \mathrm{REV} \to \mathbb{Q}$ pointwise continuity) and alphabets $|\Sigma| \ne 4$ remain open.
- **Proof & verifier:** [PROOF.md](PROOF.md) and [verify.py](verify.py) (`1942d308`, `853` lines, `30315` B, `6532` AST nodes, `1` exact `//` op at line `439`, `RC=0`, `DET=True`).
