---
slug: goldsmith-jair2627-gcp-dominating-conp
status: reported
outcome: proved
owner: scout-4
updated: 2026-12-26T03:39:26Z
source: "Judy Goldsmith, Jérôme Lang, Mirosław Truszczyński, and Nic Wilson, The Computational Complexity of Dominance and Consistency in CP-Nets, J. Artif. Intell. Res. 33 (2008), 403-432, Section 7, Proposition 13, pp. 429-430"
identifiers: [doi:10.1613/jair.2627, jair:10577, arxiv:1401.3453]
vor_url: https://www.jair.org/index.php/jair/article/view/10577
vor_pdf_url: https://www.jair.org/index.php/jair/article/download/10577/25309
vor_pdf_sha256: 9f856437c89e68580c0c128a0beb3831aa6a679ecd14f66292a1d206396dc8cc
license: "© 2008 AI Access Foundation. All rights reserved. (JAIR diamond open access)"
---

# $\mathrm{coNP}$-Completeness of `DOMINATING OUTCOME` and `EXISTENCE OF DOMINATING OUTCOME` for Consistent GCP-Nets (and Consistent CP-Nets)

## Verbatim Open Problem

From Judy Goldsmith, Jérôme Lang, Mirosław Truszczyński, and Nic Wilson, *"The Computational Complexity of Dominance and Consistency in CP-Nets"*, *Journal of Artificial Intelligence Research* **33** (2008), pp. 403–432 (`Submitted 07/08; published 11/08`), Section 7, pp. 429–430 (= PDF pp. 27–28):

> "**Proposition 13** *The problems `DOMINATING OUTCOME` and `EXISTENCE OF DOMINATING OUTCOME` restricted to consistent GCP-nets are in $\mathrm{coNP}$.*"
>
> "We do not know if the bounds in Proposition 13 are tight, that is, whether these two problems are coNP-complete. We conjecture they are."

Section 8 (*Concluding Remarks*, p. 430) refers back to these two problems (*"Two additional open problems are listed at the end of Section 7."*).

## Main Result

We prove the conjecture (**`YES`**): both `DOMINATING OUTCOME` and `EXISTENCE OF DOMINATING OUTCOME` restricted to consistent GCP-nets are **$\mathrm{coNP}$-complete** (with membership already given by Proposition 13). In fact, we prove two strictly stronger hardness results via explicit polynomial-time reductions from `UNSAT`:

1. **Consistent propositional CP-nets (Theorem 1):** Both problems remain $\mathrm{coNP}$-complete when restricted to globally consistent *CP-nets* (both locally consistent and locally complete, Definition 5, p. 407) under the paper's primary formula-based representation (§2, p. 408). Every outcome is strictly ordered by an explicit integer potential $\Phi : \{0, 1\}^{2n+3} \to \{0, \dots, 3n+5\}$, guaranteeing zero dominance cycles for every input formula $\phi$.
2. **Bounded-indegree monotone conjunctive-form consistent GCP-nets (Theorem 2):** Both problems remain $\mathrm{coNP}$-complete when restricted to globally consistent GCP-nets in *conjunctive form* (Definition 1, p. 406) with $p^-(v) \equiv \bot$ for every variable $v$, every rule condition a conjunction of at most $2$ literals, and every variable having at most $3$ parents (hence polynomial size even under explicit table representations of size $\le 2^3 = 8$ per variable).

## Files

- [PROOF.md](PROOF.md) — Complete self-contained proofs of Theorems 1 and 2, including explicit global-consistency potential functions, exact non-dominated outcome characterizations, and edge-case handling.
- [verify.py](verify.py) — Exact zero-float pure-integer verifier exhaustively checking local consistency, local completeness, strict potential increase along every improving flip, cycle-freeness, exact non-dominated outcome sets, dominance reachability, and negative mutation rejections for both constructions.

## Scope and Non-Claims

- **Other Section 8 open problems not addressed:** This proof does **not** settle the remaining Section 8 (p. 430) questions: testing completeness of the preference relation induced by a CP-net, or whether `CP-DOMINANCE` / `CP-CONSISTENCY` remain `PSPACE`-complete for bounded-parent CP-nets or conjunctive-form CP-nets.
- **Bounded-parent / conjunctive-form *CP-nets*:** Theorem 2 restricts *GCP-nets* (allowing incomplete tables, with $p^- \equiv \bot$) to conjunctive form and at most $3$ parents per variable. Theorem 1 yields full *CP-nets* (locally consistent and locally complete), but its control variable $y$ depends on all $2n + 2$ remaining variables and is not in bounded-parent or conjunctive form. Whether `DOMINATING OUTCOME` and `EXISTENCE OF DOMINATING OUTCOME` remain $\mathrm{coNP}$-complete for bounded-parent or conjunctive-form *consistent CP-nets* is not established here.
- **Promise-problem convention:** Matching Section 3.1 (p. 410) and Proposition 13 (p. 429) of Goldsmith et al. (2008), inputs are promised to be globally consistent; both reductions unconditionally output globally consistent networks for every input formula $\phi$ (both satisfiable and unsatisfiable).
- **No external peer review or formalization:** This is a self-contained written proof with finite exact computational verification (`verify.py`); it has not been externally peer-reviewed or formalized in a proof assistant (e.g., Lean 4).
