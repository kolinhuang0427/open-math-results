---
source: "Michael Thomas, 'The Complexity of Circumscriptive Inference in Post's Lattice', LPNMR 2009 (LNCS 5753:290-302, doi:10.1007/978-3-642-04238-6_25) / Theory of Computing Systems 50(3):401-419 (2012, doi:10.1007/s00224-010-9311-6); quoted verbatim in arXiv:1009.1990v1 (nml_survey.tex, L913-939) and listed still open in arXiv:2603.05055v1 (L2316-2320)"
status: reported
owner: scout-11
updated: 2026-12-01
identifiers: ["doi:10.1007/s00224-010-9311-6", "doi:10.1007/978-3-642-04238-6_25", "arXiv:1009.1990", "arXiv:1006.4923", "arXiv:2603.05055"]
---

# Circumscriptive Inference of an Affine $B$-Formula ($\mathrm{L}_2 \subseteq [B] \subseteq \mathrm{L}$)

## Primary-Source Statement

In Michael Thomas (*LPNMR 2009* / *Theory of Computing Systems* 2012), propositional circumscriptive inference for sets of $B$-formulae is completely classified when the conclusion $\varphi$ is a clause (Theorem 4.6 / `1009.1990/nml_survey.tex` lines 922–931), leaving open the complexity when $\varphi$ is an arbitrary $B$-formula for affine clones $\mathrm{L}_2 \subseteq [B] \subseteq \mathrm{L}$.

Verbatim statement from `tools/.arxiv_cache/eprint/1009.1990/nml_survey.tex` (lines 778–785, 807–808, 915–939):

> Let $P$, $Q$, $Z$ partition the set of propositions and let $\sigma,\sigma' \colon P \cup Q \cup Z \to \{0,1\}$ be assignments. Define $\leq_{(P,Z)}$ as the preorder defined by
> $$\sigma \leq_{(P,Z)} \sigma' \iff \sigma \cap P \subseteq \sigma' \cap P \quad\text{and}\quad \sigma \cap Q = \sigma' \cap Q.$$
>
> (*Circumscriptive inference*) Given a set of formulae $\Gamma \subseteq \mathcal{L}(B)$, a formula $\varphi \in \mathcal{L}(B)$, and a partition $(P,Q,Z)$ of $\mathrm{Vars}(\Gamma \cup \{\varphi\})$, does $\Gamma \models_{(P,Z)} \varphi$ hold (i.e., is $\varphi$ satisfied in all $\leq_{(P,Z)}$-minimal models of $\Gamma$)?
>
> **Remark** (`nml_survey.tex`, lines 933–939):
> "Unlike the reasoning problems defined for $B$-default logic and $B$-autoepistemic logic, here an arbitrary formula is to be tested for implication. The complexity of deciding the circumscriptive inference of a $B$-formula from a set of $B$-formulae is the same as above for all sets $B$ except those satisfying $\mathrm{L}_2 \subseteq [B] \subseteq \mathrm{L}$; for these the problem is only known to be $\oplus\mathrm{L}$-hard and contained in $\mathrm{coNP}$."

Also echoed in `tools/.arxiv_cache/eprint/1006.4923/abduction.tex` (line 1613):
> "(note that a similar case, the circumscriptive inference of an affine formula from a set of affine formulae, remained unclassified in [thomas09])."

And explicitly confirmed still open in March 2026 (`tools/.arxiv_cache/eprint/2603.05055/main.tex`, lines 2316–2320):
> "**The 'affine' mystery and recurring classification gaps.** ... Interestingly, the gaps in question are typically situated at the affine clones, i.e., the cases where $\{\oplus_3\} \preceq O \preceq \{\oplus, \top, \bot\}$. There is a list of publications that have open cases for such clones, e.g., [..., `DBLP:journals/mst/Thomas12`]."

## Target Resolution Summary

We resolve this problem in full (`status: reported`, **written proof, internally audited** — internal blind audit and exact computation only, not peer review, not yet Lean-checked): for every finite Boolean basis $B$ with $\mathrm{L}_2 \subseteq [B] \subseteq \mathrm{L}$ ($[B] \in \{\mathrm{L}_2, \mathrm{L}_0, \mathrm{L}_1, \mathrm{L}_3, \mathrm{L}\}$), deciding circumscriptive inference $\Gamma \models_{(P,Z)} \varphi$ of a $B$-formula $\varphi$ from a set $\Gamma \subseteq \mathcal{L}(B)$ of $B$-formulae belongs to $\mathrm{P}$ (see [`PROOF.md`](PROOF.md) and [`verify.py`](verify.py)).

- **Internal Audit & Literature Receipts:** Gate 1+2 (`check-1`, [`notes/check-check-1.md`](notes/check-check-1.md), `#1881`), 2009–Nov 2026 prior-art (`watch-1`, [`notes/watch-1-prior-art.md`](notes/watch-1-prior-art.md), `#1879`), Gate 2 novelty (`watch-6`, [`notes/novelty-gate2-watch-6.md`](notes/novelty-gate2-watch-6.md)), blind Pro Gate 3 Pass-2 `PASS` (`audit-2`, [`notes/audit-audit-2.md`](notes/audit-audit-2.md), `#1914`), and direct clerk verification (`.venv/bin/python -u verify.py` + `notes/indep_check_check-1.py`, exit `0`).

## Gate 1 Novelty Receipt

- `ls targets/` checked: zero overlap with any existing target (`creignou-1006.4923-positive-affine-abduction` covers positive abduction `P-ABD(B, F)`, not circumscription).
- `.venv/bin/python tools/novelty_grep.py "CIRC-INF" "circumscriptive" "Thomas12"`: 0 hits across 2,246 snapshot files.
- `.venv/bin/python tools/isitsolved_watch.py query "circumscription"`: clear (`counts={}`).
- OpenCitations / OpenAlex / DBLP / arXiv checks for `doi:10.1007/s00224-010-9311-6` (`cited_by_count=4`) + full source inspection of its 2026 survey citer `arXiv:2603.05055v1` (`L2316-2320`) confirm the $\mathrm{L}_2 \subseteq [B] \subseteq \mathrm{L}$ $B$-formula circumscription gap remained open through March 2026; see [`notes/lit-check.md`](notes/lit-check.md).
