---
source: Jakub Kováč, "On the complexity of rearrangement problems under the breakpoint distance", J. Comput. Biol. 21(1):1–15 (Jan. 2014; Epub Nov. 7, 2013), doi:10.1089/cmb.2013.0004 (PMID: 24200391, PMCID: PMC3887456); arXiv:1112.2172v2 (10 Jan 2013; v1 Dec. 9, 2011), §5 (`phylo.tex` L154–157)
status: reported
owner: scout-b-5
updated: 2026-12-13T18:00:00Z
identifiers: ["arXiv:1112.2172", "doi:10.1089/cmb.2013.0004", "PMID:24200391", "PMCID:PMC3887456", "breakpoint distance", "correct quartet", "quartet phylogeny", "small phylogeny", "multichromosomal"]
---

# `kovac-1112.2172-correct-quartet`

## Problem Statement

Given four multichromosomal signed genomes $\pi_1, \pi_2, \pi_3, \pi_4$ over a common set $\mathcal{G}$ of $g$ oriented genes, the **Correct Quartet** problem asks which of the three unrooted binary quartet tree topologies
$$T_1 = ((\pi_1, \pi_2), (\pi_3, \pi_4)), \qquad T_2 = ((\pi_1, \pi_3), (\pi_2, \pi_4)), \qquad T_3 = ((\pi_1, \pi_4), (\pi_2, \pi_3))$$
is most parsimonious under the breakpoint distance $d(\pi, \sigma) = g - \mathrm{sim}(\pi, \sigma)$, i.e., maximizes the total similarity score
$$S(T) = \max_{\alpha_1, \alpha_2} \bigl(\mathrm{sim}(x_1, \alpha_1) + \mathrm{sim}(x_2, \alpha_1) + \mathrm{sim}(\alpha_1, \alpha_2) + \mathrm{sim}(\alpha_2, x_3) + \mathrm{sim}(\alpha_2, x_4)\bigr)$$
over all pairs of valid ancestral genomes $\alpha_1, \alpha_2$ (without reconstructing $\alpha_1, \alpha_2$ or outputting $S(T)$).

Verbatim (`arXiv:1112.2172v2`, `phylo.tex` L154–157, **14.0–15.0 yrs open**):
> *"The alternative quartets $((\pi_1,\pi_3), (\pi_2,\pi_4))$ and $((\pi_1,\pi_4), (\pi_2,\pi_3))$ yield score $\le 20m$, so this result also implies the NP- and APX-hardness of the LARGE PHYLOGENY problem. It remains an open problem whether computing the correct quartet (without reconstructing the ancestors) is hard."*

## Resolution Summary

**Unconditionally proved (`PROOF.md`, Theorem 1):** Computing the **Correct Quartet** is **$\mathsf{NP}$-hard** (in the Turing/Cook sense — even as a promise problem where the unique strictly optimal quartet is guaranteed to be either $T_1$ or $T_2$, with zero ties!) in **both** the **general (mixed linear + circular)** breakpoint model AND the **purely circular** multichromosomal breakpoint model.

- **Self-contained reduction from `Cubic-Max-Cut`:** Replaces every edge $e = \{u, v\}$ of $G' = 4G$ ($m' = 4m$ edges, $\mathrm{MaxCut}(G') = 4\,\mathrm{MaxCut}(G)$) by a bipartite $2$-edge subdivision $u - w_e - v$ where $u \in L$ is a $12$-cycle ($3$ ports), $w_e \in R$ is an $8$-cycle ($2$ ports), $(u, w_e)$ carries a twisted Kováč edge gadget (cut-rewarding), and $(v, w_e)$ carries an untwisted Kováč edge gadget (equality-rewarding), plus $B = 2m + 2K - 1$ disjoint $2$-gene ($4$-extremity) `PAD4` gadgets ($\pi_1 = \pi_3 = \{ab, cd\}$, $\pi_2 = \pi_4 = \{ac, bd\}$).
- **Exact topology scores (zero external black boxes):**
  - **Topology $T_1$:** $S_{\mathrm{circ}}(T_1) = 41m' + \mathrm{MaxCut}(G') + 6B$ (self-contained Normal Form Lemma, Propositions 1–6) and $S_{\mathrm{circ}}(T_1) \le S_{\mathrm{mixed}}(T_1) \le S_{\mathrm{circ}}(T_1) + \frac{1}{2}$ (one-line telomere/cross-edge decoupling lemma).
  - **Topology $T_2$:** $S_{\mathrm{circ}}(T_2) = S_{\mathrm{mixed}}(T_2) = 40m' + 8B$ identically (explicit closed-form perfect matchings + pure-integer $\{0, 1, 2\}$ LP-dual certificate!).
  - **Topology $T_3$:** $S_{\mathrm{circ}}(T_3) \le S_{\mathrm{mixed}}(T_3) \le 40m' + 6B < S(T_1)$ always (pure-integer $\{0, 1, 2\}$ LP-dual certificate!).
- **Strict gap (zero ties!):** $S(T_1) - S(T_2) \ge +2$ if $\mathrm{MaxCut}(G) \ge K$, and $S(T_1) - S(T_2) \le -\frac{3}{2}$ if $\mathrm{MaxCut}(G) \le K - 1$ (and $\ge +2$ vs. $\le -2$ in the circular model)!
- **Scope exclusions:** Does NOT cover the *unichromosomal* or *multilinear* breakpoint models (where even the 3-species median is already $\mathsf{NP}$-hard), nor the decision complexity of *unique* optimal quartet when arbitrary ties between $T_1, T_2, T_3$ are allowed on non-promise inputs (though the promise version already proves no polynomial-time algorithm can output an optimal quartet topology unless $\mathsf{P} = \mathsf{NP}$).

## Dedup & Verifier Status

- **Gate 1–2 (`16:49Z`, `17:22Z`):** Standalone untruncated `origin/main:RESULTS.md` **`0` hits**, local `targets/` **`0` hits**, ALL **`16/16`** citers of real `doi:10.1089/cmb.2013.0004` / `arXiv:1112.2172` inspected (`0` resolutions), live GH `0/0` (`notes/novelty-gate2.md` PASS).
- **Exact verifier:** `.venv/bin/python -B -W error -u targets/kovac-1112.2172-correct-quartet/verify.py` (AST pure-`int`, zero floats/complex/`ast.Div`).
