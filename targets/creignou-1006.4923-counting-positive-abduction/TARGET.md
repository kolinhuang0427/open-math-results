---
source: "Nadia Creignou, Johannes Schmidt, and Michael Thomas, 'Complexity Classifications for Propositional Abduction in Post's Framework', J. Logic and Computation 22(5):1145-1170 (2012, doi:10.1093/logcom/exr012) / arXiv:1006.4923v1 (abduction.tex, Theorem 14 / L1558-1570); quoted in arXiv:1009.1990v1 (L1134-1146) and listed still open in arXiv:2603.05055v1 (L2316-2320)"
status: reported
owner: scout-11
updated: 2026-12-01
identifiers: ["doi:10.1093/logcom/exr012", "arXiv:1006.4923", "arXiv:1009.1990", "arXiv:2603.05055"]
---

# Counting Positive Propositional Abduction for Affine Clones ($\mathrm{L}_2 \subseteq [B] \subseteq \mathrm{L}$)

## Primary-Source Statement

In Creignou, Schmidt, and Thomas (`arXiv:1006.4923v1` / *J. Logic and Computation* **22**(5):1145–1170, 2012), the counting problems of positive propositional abduction with a positive literal manifestation ($\#\mathrm{ABD}[+P](B, +\mathcal{Q})$ and subset-minimal $\#\text{-}\mathord{\subseteq}\text{-}\mathrm{ABD}[+P](B, +\mathcal{Q})$) are completely classified across Post's lattice **except** for the affine clones $\mathrm{L}_2 \subseteq [B] \subseteq \mathrm{L}$.

Verbatim statement from `tools/.arxiv_cache/eprint/1006.4923/abduction.tex` (lines 1558–1570):

> Turning to positive abduction the $\#\mathrm{P}$-complete cases vanish, while for the $\mathrm{L}$-clones the exact complexity remains open.
>
> **Theorem 14** (`thm:counting-p-abd`): Let $B$ be a finite set of Boolean functions. Then both counting problems of positive abduction for propositional $B$-formulae with a positive literal manifestation, $\#\mathrm{ABD}[+P](B, +\mathcal{Q})$, $\#\text{-}\mathord{\subseteq}\text{-}\mathrm{ABD}[+P](B, +\mathcal{Q})$ are
> 1. $\#\mathrm{coNP}$-complete if $\mathrm{S}_{02} \subseteq [B]$ or $\mathrm{S}_{12} \subseteq [B]$ or $\mathrm{D}_1 \subseteq [B]$,
> 2. **in $\#\mathrm{P}$ if $\mathrm{L}_2 \subseteq [B] \subseteq \mathrm{L}$**,
> 3. in $\mathrm{FP}$ in all other cases.

Also restated in `tools/.arxiv_cache/eprint/1009.1990/nml_survey.tex` (lines 1143–1146):
> "If explanations are restricted to contain positive literals only, then the problem is contained in $\mathrm{FP}$ for $\mathrm{V}_2 \subseteq [B] \subseteq \mathrm{V}$ and only known to be in $\#\mathrm{P}$ for $\mathrm{L}_2 \subseteq [B] \subseteq \mathrm{L}$. The open case in Theorem [thm:abduction-counting-creigou] is equivalent to the case where $\Gamma$ is restricted to a set of affine relations. This case was already left open in [hermann-pichler:07]."

And explicitly confirmed still open in March 2026 (`tools/.arxiv_cache/eprint/2603.05055/main.tex`, lines 2316–2320):
> "**The 'affine' mystery and recurring classification gaps.** ... Interestingly, the gaps in question are typically situated at the affine clones, i.e., the cases where $\{\oplus_3\} \preceq O \preceq \{\oplus, \top, \bot\}$. There is a list of publications that have open cases for such clones, e.g., [..., `DBLP:journals/logcom/CreignouST12`, ...]."

## Target Resolution Summary

We resolve **both** counting problems in Theorem 14 in full (`status: reported`, **written proof, internally audited** — internal blind audit and exact computation only, not peer review, not yet Lean-checked): for every finite Boolean basis $B$ with $\mathrm{L}_2 \subseteq [B] \subseteq \mathrm{L}$ ($[B] \in \{\mathrm{L}_2, \mathrm{L}_0, \mathrm{L}_1, \mathrm{L}_3, \mathrm{L}\}$),
1. $\#\text{-}\mathord{\subseteq}\text{-}\mathrm{ABD}[+P](B, +\mathcal{Q})$ is **$\#\mathrm{P}$-complete** (via a parsimonious polynomial-time/logspace reduction from $\#\text{-}s\text{-}t\text{ Simple Paths}$ through simple odd cycles), and
2. $\#\mathrm{ABD}[+P](B, +\mathcal{Q})$ is **$\#\mathrm{P}$-complete** (via a polynomial-time Turing reduction from $\#\mathrm{VertexCovers}$ / $\#\mathrm{MONOTONE}\text{-}2\mathrm{SAT}$ using exact polynomial interpolation over parallel-edge multiplicities $w = 1, \dots, M+1$).

See [`PROOF.md`](PROOF.md) and [`verify.py`](verify.py).

- **Internal Audit & Literature Receipts:** Gate 1+2 (`check-2`, [`notes/check-check-2.md`](notes/check-check-2.md), `#1882`), 2010–Nov 2026 prior-art (`watch-2`, [`notes/watch-2-prior-art.md`](notes/watch-2-prior-art.md), `#1876`), Gate 2 novelty (`watch-6`, [`notes/novelty-gate2-watch-6.md`](notes/novelty-gate2-watch-6.md)), blind Pro Gate 3 Pass-2 `PASS` (`audit-2`, [`notes/audit-audit-2.md`](notes/audit-audit-2.md), `#1924`), and direct clerk verification (`.venv/bin/python -u verify.py` + `notes/indep_check_check-2.py`, exit `0`).

## Gate 1 Novelty Receipt

- `ls targets/` checked: distinct from `targets/creignou-1006.4923-positive-affine-abduction` (which resolves the *decision* problem $\mathrm{P}\text{-}\mathrm{ABD}(B, \mathcal{F}) \in \mathrm{P}$ for $\mathrm{L}_0, \mathrm{L}_3 \subseteq [B] \subseteq \mathrm{L}$, whereas this target resolves the *counting* open problems in Theorem 14 for $\mathrm{L}_2 \subseteq [B] \subseteq \mathrm{L}$).
- `.venv/bin/python tools/novelty_grep.py "Hermann" "Pichler" "#ABD" "positive abduction"`: 0 relevant hits across 2,246 snapshot files.
- `.venv/bin/python tools/isitsolved_watch.py query "abduction"`: clear (`counts={}`).
- OpenAlex citers of `doi:10.1093/logcom/exr012` (`cited_by_count=13`) and `doi:10.1016/j.jcss.2009.12.001` (`cited_by_count=23`), plus March 2026 survey `arXiv:2603.05055v1` (`L2316-2320`), confirm the Theorem 14 affine counting gap remained open through March 2026; see [`notes/lit-check.md`](notes/lit-check.md).
