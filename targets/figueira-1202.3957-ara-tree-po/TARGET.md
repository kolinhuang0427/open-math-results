---
source: "Diego Figueira, Alternating register automata on finite data words and trees, Logical Methods in Computer Science 8(1:22):1-43 (2012), arXiv:1202.3957v2"
status: reported
owner: scout-3
updated: 2026-12-25T14:37:00Z
vor_url: "https://lmcs.episciences.org/907/pdf"
license: "CC-BY-ND 2.0"
identifiers:
  doi: 10.2168/lmcs-8(1:22)2012
  arxiv: arXiv:1202.3957v2
  url: https://lmcs.episciences.org/907
  venue: Logical Methods in Computer Science, Vol. 8 (1:22), pp. 1-43
  year: 2012
---

# Alternating Register Automata over Tree-Like Partial Orders (LMCS 2012, Open Question 3.24)

## Primary Source & Verbatim Open Question

Diego Figueira, *"Alternating register automata on finite data words and trees"*, *Logical Methods in Computer Science* (**LMCS**), Vol. **8**(1:22), pp. 1–43, 2012 (submitted Nov. 5, 2010; published Mar. 10, 2012; `doi:10.2168/lmcs-8(1:22)2012`; preprint `arXiv:1202.3957v2`, submitted Feb. 17, 2012, revised Mar. 7, 2012; pure diamond open access, `CC-BY-ND 2.0` on VoR p. 43).

In §3.3 (pp. 17–19), Figueira proves Theorem 3.12: the emptiness problem for $\mathrm{ARA}(\mathrm{guess}, \mathrm{spread}, <)$ over a linearly ordered data domain $(D, <)$ is decidable. Immediately after Remark 3.23 (p. 19), he poses **Open question 3.24** (p. 19):

> "It is perhaps possible that these results can be extended to prove decidability when $(D,<)$ is a tree-like partial order, this time making use of Kruskal's tree theorem [25] instead of Higman's Lemma. We leave this issue as an open question."

*(Here [25] is J. B. Kruskal, "Well-quasi-ordering, the tree theorem, and Vazsonyi's conjecture", Trans. Amer. Math. Soc. **95**(2):210–225, 1960.)*

## Result Summary

In [PROOF.md](PROOF.md), we answer Open question 3.24 **affirmatively (`YES`)** by proving:

- **Theorem 1 (Decidability over $(b, c)$-tree-like domains):** For every branching capacity $b \in \{2, 3, \dots\} \cup \{\omega\}$ and component count $c \in \{1, 2, \dots\} \cup \{\omega\}$, and every $(b, c)$-tree-like partial order $(D, <)$ — in particular the infinite $b$-ary tree $(\{0, \dots, b-1\}^*, \prec)$, the infinite $\omega$-branching tree $(\mathbb{N}^*, \prec)$, the universal dense $\omega$-branching tree $\mathcal{T}_{\mathbb{Q}, \omega}$, and $c$-component or $\omega$-component forests thereof — the emptiness problem for $\mathrm{ARA}(\mathrm{guess}, \mathrm{spread}, <)$ (even augmented with explicit incomparability tests $\mathrm{test}(\perp)$) over finite data words in $\mathrm{Words}(A \times D)$ is **decidable**.
- **Corollary 1 (Domain Blindness):** An automaton $A \in \mathrm{ARA}(\mathrm{guess}, \mathrm{spread}, <, \perp)$ has a non-empty language over a $(b, c)$-tree-like domain $(D, <)$ if and only if its finite-forest abstraction reaches an accepting state in the canonical $(b, c)$-forest transition system — hence emptiness depends only on $(b, c)$, generalizing Remark 3.23 (p. 19) from linear orders to tree-like partial orders.

The proof works directly in Figueira's WSTS framework (Proposition 2.7 and Lemma 2.8, p. 8), replacing linear-order words and Higman's Lemma with LCA-closed $\mathcal{P}(Q \cup \{\star\})$-labeled finite forests in $\mathcal{F}_{b,c}$ and Kruskal's Tree Theorem (1960), proving exact reflexive downward compatibility via a 2-step deletion + 4-case extension lemma (handling `guess`, $\triangleleft$, `store`, `spread`, and all poset tests $<, >, =, \neq, \perp$), and proving exact soundness/completeness between abstract runs and concrete $(D, <)$-runs via a global colimit forest construction in $\mathcal{F}_{b,c}$.

## Scope and Non-Claims

- **Settled:** Open question 3.24 (*LMCS* **8**(1:22), 2012, p. 19) for all $(b, c)$-tree-like partial orders (lower semilinear meet-posets with exact branching capacity $b \in \{2, 3, \dots\} \cup \{\omega\}$ and component count $c \in \{1, 2, \dots\} \cup \{\omega\}$; the $b = 1, c = 1$ linear-order case is already Theorem 3.12).
- **Not claimed:**
  - Non-meet lower-semilinear posets (where two elements with a common lower bound may lack a greatest lower bound, e.g., $\mathbb{R} \cup \{a, b\}$ with $a, b$ both minimal above $(-\infty, 0)$).
  - Arbitrary irregular or finite-height tree-like posets whose embedded finite-forest class lacks uniformity or closure under our 4-case extension and colimit moves.
  - Elementary or primitive-recursive complexity upper bounds (as in Theorem 3.12, the WSTS reachability procedure is non-primitive-recursive).
  - Extensions with fixed domain constants (analogous to Remark 3.25) or alternating *tree* automata ($\mathrm{ATRA}$) over tree-like data domains (only the word model $\mathrm{ARA}(\mathrm{guess}, \mathrm{spread}, <, \perp)$ of §3.3 is proved here).

## Literature & Novelty Check

- No prior resolution of Open question 3.24 of `doi:10.2168/lmcs-8(1:22)2012` (`arXiv:1202.3957v2`) was found across OpenAlex (`W2108987498`, `54/54` citing works checked; none targets tree-like partial orders for `ARA(guess, spread, <)` with Kruskal's tree theorem), DataCite (`0` hits for `lmcs-8(1:22)2012`), public registries, and web search.
- Pure diamond-OA journal VoR (`LMCS`), so no paywalled journal extension exists.

## Verification

Exact zero-float, zero-division, AST-self-audited script [verify.py](verify.py) passed under `.venv/bin/python -B -W error -u`:
- Verifies Kruskal inf-preserving embedding DP against brute-force search, all 4 cases (7 named subcases: `1`, `2a`, `2b`, `3a`, `3b`, `4a`, `4b`, incl. strict subembeddings $F_1 \subsetneq F_2$) of the Extension Lemma and colimit forest preservation in $\mathcal{F}_{b,c}$ (incl. empty $F_0 = \emptyset$ at $c = 1$), the explicit global stretching embedding $g'(b_1 \cdots b_k) = (0, 0, b_1, 0, \dots, b_k, 0)$ (see [PROOF.md](PROOF.md), Remark after Lemma 5), exact `rdc` compatibility (incl. `spread` edge cases $e'' = e, q_2 \neq q$ and $q_2 = q$), and end-to-end WSTS emptiness solving on concrete $\mathrm{ARA}(\mathrm{guess}, \mathrm{spread}, <, \perp)$ automata over $(1, 1)$, $(2, 1)$, $(3, 1)$, and $(\omega, 1)$ domains.
