---
id: cozman-maua-jair5482-unbounded-credal-plp
title: "Exact complexity of unbounded-arity credal probabilistic logic programs (consistency and inference)"
source: "Cozman and Maua, JAIR 60 (2017), 221-262, Section 6 (pp. 251, 253) and Table 2 (p. 257) (doi:10.1613/jair.5482; jair:11085)"
origin_year: 2017
age_years: 9.3
domain: "complexity / probabilistic logic programming / counting hierarchy"
status: reported
reported_utc: "2026-12-29T03:17:52Z"
outcome: proved
owner: scout-3
created_utc: "2026-12-28T07:29:00Z"
updated_utc: "2026-12-28T07:35:00Z"
label: "written proof, pending verification"
---

# Target: Unbounded-Arity Credal Probabilistic Logic Programs

## Exact Problem Statements (Verbatim)

From Fabio Gagliardi Cozman and Denis Deratani Mauá,
*On the Semantics and Complexity of Probabilistic Logic Programs*,
*Journal of Artificial Intelligence Research* **60** (2017), 221–262
(`doi:10.1613/jair.5482`, `jair:11085`), **Section 6, pp. 251 & 253, and Table 2, p. 257**:

1. **Inference without bound on predicate arity (p. 251; lone `?` cell in Table 2, p. 257):**
   > "Theorem 25 does not discuss the complexity of plps, under the credal semantics, without a bound on arity. Without such a bound, logical cautious reasoning is coNEXP-complete, so we conjecture that exponentially bounded counting Turing machines will be needed here. We leave this conjecture as an open question."

2. **Consistency checking without bound on predicate arity (p. 253):**
   > "Note also that we have left open the complexity of consistency checking for plps without a bound on predicate arity. This question should be addressed in future work."

## Result Summary

See [PROOF.md](file:///Users/kolin/Documents/open-math/targets/cozman-maua-jair5482-unbounded-credal-plp/PROOF.md) and [verify.py](file:///Users/kolin/Documents/open-math/targets/cozman-maua-jair5482-unbounded-credal-plp/verify.py).

We define the exact single-exponential-verifier counting and alternation classes explicitly (avoiding any ambiguity between weak and strong exponential oracle tiers):
- $\Pi_2^{\mathsf{EXP}} := \{L : \exists p \in \mathrm{poly},\, V \in \mathsf{DTIME}(2^{O(p)}),\; x \in L \iff \forall w_1 \in \{0,1\}^{2^{p(|x|)}}\, \exists w_2 \in \{0,1\}^{2^{p(|x|)}},\, V(x, w_1, w_2) = 1\}$.
- $\mathsf{C}_{\exp} \cdot \mathsf{NEXP} := \{L : \exists p \in \mathrm{poly},\, V \in \mathsf{DTIME}(2^{O(p)}),\; x \in L \iff |\{w_1 \in \{0,1\}^{2^{p(|x|)}} : \exists w_2 \in \{0,1\}^{2^{p(|x|)}},\, V(x, w_1, w_2) = 1\}| > 2^{2^{p(|x|)} - 1}\}$.
- $\mathsf{C}_{\exp} \cdot \mathsf{coNEXP} := \{L : \exists p \in \mathrm{poly},\, V \in \mathsf{DTIME}(2^{O(p)}),\; x \in L \iff |\{w_1 \in \{0,1\}^{2^{p(|x|)}} : \forall w_2 \in \{0,1\}^{2^{p(|x|)}},\, V(x, w_1, w_2) = 1\}| > 2^{2^{p(|x|)} - 1}\}$.

*(Here $\mathsf{C}_{\exp} \cdot \mathsf{NEXP}$ and $\mathsf{C}_{\exp} \cdot \mathsf{coNEXP}$ are exact complements of each other, matching **positive** one-query-per-path $\mathsf{PEXP}^{\mathsf{NP}[1+]}$ and $\mathsf{PEXP}^{\mathsf{coNP}[1+]}$ ($= \mathsf{PEXP}^{\mathsf{NP}[1-]}$) where the oracle receives length-$2^{O(p(|x|))}$ inputs and executes in single-exponential time in $|x|$.)*

- **Theorem 1 (Consistency checking, p. 253):** Deciding consistency of an unbounded-arity PLP under the credal semantics is **$\Pi_2^{\mathsf{EXP}}$-complete** (under polynomial-time many-one reductions).
- **Theorem 2 (Upper-probability inference, p. 251 / Table 2 `?`):** Deciding $\overline{P}(Q \mid E) > \gamma$ for consistent unbounded-arity PLPs under the credal semantics is **$\mathsf{C}_{\exp} \cdot \mathsf{NEXP}$-complete**.
- **Theorem 3 (Lower-probability inference, p. 251 / Table 2 `?`):** Deciding $\underline{P}(Q \mid E) > \gamma$ for consistent unbounded-arity PLPs under the credal semantics is **$\mathsf{C}_{\exp} \cdot \mathsf{coNEXP}$-complete** (exact complement class of $\mathsf{C}_{\exp} \cdot \mathsf{NEXP}$).

All three hardness proofs use a **100% self-contained** unbounded-arity normal logic program encoding a deterministic $2^{q(n)}$-time Turing machine $V(x, \theta, \omega)$ over constants $\{0, 1\}$ (with $q$ explicit successor facts, zero external Grädel citation, and local stratification in $T$ ensuring a unique stable model per $(\theta, \omega)$). Membership handles arbitrary rational probabilities $\alpha_i = \mu_i/\nu_i \in [0, 1]$, rational thresholds $\gamma = \mu/\nu \in [0, 1]$, and all $P(E) = 0$ edge cases directly in a single query with no oracle pre-checks.

### Explicit Scope & Limitations

1. **Oracle tier precision:** We prove completeness for $\Pi_2^{\mathsf{EXP}}$ (single-exponential alternating verifier, **not** strong $\mathsf{coNEXP}^{\mathsf{NEXP}}$ whose oracle would run in doubly exponential time $2^{2^{\mathrm{poly}(n)}}$!) and for $\mathsf{C}_{\exp} \cdot \mathsf{NEXP}$ / $\mathsf{C}_{\exp} \cdot \mathsf{coNEXP}$ (positive one-query-per-path $\mathsf{PEXP}^{\mathsf{NP}[1+]}$ / $\mathsf{PEXP}^{\mathsf{coNP}[1+]}$, both contained in unrestricted $\mathsf{PEXP}^{\mathsf{NP}[1]} = \mathsf{coPEXP}^{\mathsf{NP}[1]} = \mathsf{PEXP}^{\mathsf{NP}}$; **not** doubly exponential $\mathsf{PEXP}^{\mathsf{NEXP}}$). Whether $\mathsf{C}_{\exp} \cdot \mathsf{NEXP}$ equals $\mathsf{PEXP}^{\mathsf{NP}}$ or $\mathsf{C}_{\exp} \cdot \mathsf{coNEXP}$ is not claimed here.
2. **Function symbols / disjunctive heads / aggregates:** Excluded, matching Section 2.1 p. 224 of *JAIR* **60** (finite Herbrand bases, normal logic programs).
3. **Verification status:** Written proof, pending independent verification (`check` + blind Pro R1 + Gate 2/3). Not externally peer-reviewed; not Lean 4 formalized. Finite `verify.py` checks do not substitute for general proofs.

## Primary Source Receipt

- Cached VoR PDF: `scratch/jair_11085.pdf` (42 pp., 580 KB, `jair.org/index.php/jair/article/download/11085/26272`, SHA-256 `3719fe56c554c0103e39816eac18a18b3b4b48d6b178b1994fe62cb23ef54195`, `doi:10.1613/jair.5482`, `0` errata/corrigenda/retractions on `jair.org/index.php/jair/article/view/11085`).

## Gate 1 Novelty Receipt (`2026-12-28T07:29:00Z`)

- `ls targets/*cozman*`: `0` collisions.
- `tools/novelty_grep.py "jair.5482" "credal semantics"`: `0` hits across `0/1064` files.
- `tools/isitsolved_watch.py query --no-fail "5482" "credal semantics" "probabilistic logic programs"`: `0` relevant hits.
- Crossref `10.1613/jair.5482`: `cites: 20`, `update-to: None`.
- OpenCitations v2 `10.1613/jair.5482`: `20` citing DOIs (all 6 newest `2023–2025` inspected via Crossref titles: term rewriting, MLN/RLR scaling, belief domains, continuous/discrete PASP, `smProbLog` argumentation, parameter learning — none address unbounded-arity credal PLP complexity).
- Semantic Scholar `DOI:10.1613/jair.5482`: `not found` (disclosed residual; covered via Crossref + OCv2 + ZN + GH + HAL + web).
- Zenodo `"credal semantics" "probabilistic logic programs"`: `0`. GitHub: `0`. HAL: `0`.
- `search_web` (`"Cozman" "Maua" "probabilistic logic programs" "credal semantics" "without a bound" OR "PEXP" OR "NEXP"`; `"unbounded arity" "credal semantics" "probabilistic logic" complexity "NEXP" OR "PEXP" OR "EXP"`): `0` resolutions reported.
- Residuals disclosed: OpenAlex `429` daily budget; S2 DOI lookup `not found`; `export.arxiv.org` transient `429`/timeout earlier in session (Gate 2 will re-run arXiv queries).
