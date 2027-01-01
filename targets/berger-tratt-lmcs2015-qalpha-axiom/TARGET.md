---
title: "Necessity of the (q_alpha) axiom for deriving rule App^t in Berger-Tratt's meta-programming program logic"
source: "Martin Berger and Laurence Tratt, Program Logics for Homogeneous Generative Run-Time Meta-Programming, Logical Methods in Computer Science 11(1:5), 2015 (arXiv:1411.4256v2), Section 5 (VoR p. 32; main.tex lines 2425-2428) and Figure 3 (VoR p. 13; figure_logic_axioms.tex lines 49-51)"
status: reported
owner: scout-2
updated: "2027-01-01T22:30:38Z"
identifiers: ["doi:10.2168/LMCS-11(1:5)2015", "arXiv:1411.4256v2", "lmcs:929"]
doi: "10.2168/LMCS-11(1:5)2015"
vor_url: "https://lmcs.episciences.org/929"
vor_pdf_url: "https://lmcs.episciences.org/929/pdf"
vor_pdf_sha256: "13f72e96bf5f6092d97525634a1e22da35a7fcfef1a843c61d8bce0451f88a01"
license: "CC BY-ND 2.0 (https://creativecommons.org/licenses/by-nd/2.0/; VoR PDF p. 50; arXiv preprint: https://arxiv.org/licenses/nonexclusive-distrib/1.0)"
published: "2015-03-06"
area: "Program logics / meta-programming / axiomatic independence"
problem_type: "YES/NO open problem (is axiom (q_alpha) independent of the remaining axioms / strictly needed for App^t?)"
---

# Necessity of the $(q_\alpha)$ Axiom for Rule $\mathrm{App}^t$ in Berger–Tratt's Meta-Programming Logic

## Exact Statement (Verbatim)

Source: Martin Berger and Laurence Tratt, *Program Logics for Homogeneous Generative Run-Time Meta-Programming*, *Logical Methods in Computer Science* **11**(1:5), 2015 (`doi:10.2168/LMCS-11(1:5)2015`, `lmcs:929`, `arXiv:1411.4256v2`, published `2015-03-06`; VoR PDF `483,061` B, SHA-256 `13f72e96bf5f6092d97525634a1e22da35a7fcfef1a843c61d8bce0451f88a01`).

Axiom $(q_\alpha)$ (Figure 3, VoR p. 13; `figure_logic_axioms.tex` lines 49–51):
$$(q_\alpha):\quad x = \langle m \rangle\{A\} \;\equiv\; x = \langle n \rangle\{x = \langle m \rangle\{A \land m = n\}\} \qquad (n \neq x,\; n \in \mathsf{fv}(A) \implies n = m).$$

Verbatim open problem (proof of Proposition 5.5, case $\mathrm{App}^t$, VoR p. 32; `main.tex`, lines 2425–2428):

> "App$^t$: The proof for this rule is the sole place in this paper where the $(q_{\alpha})$ axiom is used. It is an open question as to whether this axiom is strictly needed, but we have not yet managed without it."

## Prior-Work & Novelty Receipt (`2027-01-01T10:37Z`, `0` OpenAlex credits)

- **Local dedup:** No duplicate entries or matching prior records found for `1411.4256` across prior screened records, index/results logs, or external watchlists.
- **CrossRef / OpenCitations v2 (`doi:10.2168/LMCS-11(1:5)2015`):** `CR=4`, `OCv2=5`.
- **Web search:** Checked `"Berger" "Tratt" "Program Logics for Homogeneous Generative Run-Time Meta-Programming" "q_alpha" OR "axiom"`; only `1411.4256` / LMCS 2015 itself surfaced — zero follow-up derivations or independence proofs found. (Audit all 5 OCv2 citers in follow-up review.)

## Resolution Draft

- **Status:** `reported` — refutation (**NO** — $(q_\alpha)$ is not strictly needed; `App^t` invokes $(e4)$ and $(e_\alpha)$ rather than $(q4)$ and $(q_\alpha)$, and $(q_\alpha)$ itself is derivable from $(q1)$–$(q5)$, sound pointwise-weakening $(q6^{\mathrm{sound}})$, $(\mathrm{term}_q)$, bound-anchor $\alpha$-equivalence, and first-order logic with equality; $(q6^{\mathrm{res}})$ caveat disclosed).
- **Proof:** [PROOF.md](PROOF.md)
- **Verifier:** [verify.py](verify.py) (SHA-256 `bd5d25b17bf086b3b97dc6415174b3fdd506b6d5f17f7f162aa18eba56646e7e`, `7644` AST nodes, `880` lines, `RC=0`).
- **Promotion receipt (`2027-01-01`):** blind Pro Pass-2 `audit-5` `PASS` ([AUDIT.md](AUDIT.md), 0 blockers / 1 informational nit), fresh independent Gate 3 `watch-1` `G3_PASS` ([notes/novelty-gate3-watch-1.md](notes/novelty-gate3-watch-1.md), `2027-01-01T22:24:29Z`; note latest arXiv is `v3`).
