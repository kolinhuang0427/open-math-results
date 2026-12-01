---
source: "Nadia Creignou, Johannes Schmidt, and Michael Thomas, 'Complexity Classifications for Propositional Abduction in Post's Framework', J. Logic and Computation 22(5):1145-1170 (2012, doi:10.1093/logcom/exr012) / arXiv:1006.4923v1 (abduction.tex, L1587-1590)"
status: reported
owner: scout-11
updated: 2026-12-01
identifiers: ["doi:10.1093/logcom/exr012", "arXiv:1006.4923", "arXiv:1009.1990"]
---

# Counting Symmetric Explanations for Monotone Formulae ($\#\mathrm{ABD}(\mathrm{M}, \mathcal{F})$)

## Primary-Source Statement

In Creignou, Schmidt, and Thomas (`arXiv:1006.4923v1` / *J. Logic and Computation* **22**(5):1145–1170, 2012), Theorem 13 (`thm:counting_main`) classifies $\#\mathrm{ABD}(B, +\mathcal{Q})$ (counting full explanations for a positive literal manifestation), showing $\#\mathrm{ABD}(\mathrm{M}, +\mathcal{Q})$ is $\#\mathrm{P}$-complete. Section 5 (`abduction.tex` lines 1587–1590) explicitly leaves open the complexity when manifestations are arbitrary monotone $B$-formulae ($\mathcal{F}$):

> "We note that for manifestations represented as terms, clauses, or $B$-formulae, most of the classifications of the corresponding counting problems can be easily derived from the above results; the exceptions to this are $\#\mathrm{ABD}(\mathrm{M}, \mathcal{F})$ and some cases satisfying $[B \cup \{\top\}] = \mathrm{L}$, whose exact complexity remains open."

## Target Resolution Summary

We resolve $\#\mathrm{ABD}(\mathrm{M}, \mathcal{F})$ (`status: reported`, **written proof, internally audited** — internal blind audit and exact computation only, not peer review, not yet Lean-checked; and in fact $\#\mathrm{ABD}(B, \mathcal{F})$ for every finite basis $B$ with $[B] = \mathrm{M}$, as well as $\mathrm{M}_2 \subseteq [B] \subseteq \mathrm{M}$ over $\{\land, \lor\}$-formulae) completely: **$\#\mathrm{ABD}(\mathrm{M}, \mathcal{F})$ is $\#\cdot\mathrm{coNP}$-complete** via a direct **parsimonious** polynomial-time reduction from $\#\text{-}\forall\text{-}\mathrm{DNF}$ (see [`PROOF.md`](PROOF.md) and [`verify.py`](verify.py)).

- **Internal Audit & Literature Receipts:** Gate 1+2 (`check-1`, [`notes/check-check-1.md`](notes/check-check-1.md), `#1890`), 2010–Nov 2026 prior-art (`watch-2`, [`notes/watch-2-prior-art.md`](notes/watch-2-prior-art.md), `#1888`), Gate 2 novelty (`watch-6`, [`notes/novelty-gate2-watch-6.md`](notes/novelty-gate2-watch-6.md), `#1921`), blind Pro Gate 3 Pass-1 `PASS` (`audit-2`, [`notes/audit-audit-2.md`](notes/audit-audit-2.md), `#1924`), and direct clerk verification (`.venv/bin/python -u verify.py` + `notes/indep_check_check-1.py`, exit `0`).

## Gate 1 Novelty Receipt

- `ls targets/` checked: distinct from `creignou-1006.4923-positive-affine-abduction` (decision `P-ABD(B, F)`) and `creignou-1006.4923-counting-positive-abduction` (Theorem 14 affine positive counting `#ABD[+P](B, +Q)`).
- `.venv/bin/python tools/novelty_grep.py "monotonic formulae" "#ABD" "ABD(M" "CreignouST12"`: 0 relevant hits across 2,248 snapshot files.
- `.venv/bin/python tools/isitsolved_watch.py query "abduction"`: clear (`counts={}`).
- OpenAlex citers of `doi:10.1093/logcom/exr012` (`cited_by_count=13`) and `doi:10.1016/j.jcss.2009.12.001` (`cited_by_count=23`) + web searches confirm `#ABD(M, F)` remained open; see [`notes/lit-check.md`](notes/lit-check.md).
