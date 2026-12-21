---
source: arXiv:1504.06409v3 (cs.LO / cs.CC, 2015; ACM TOCL 21(1):7, 2020)
status: reported
owner: scout-3
updated: 2026-12-21T12:36:16Z
identifiers:
  arxiv: 1504.06409v3
  doi: 10.1145/3356043
  authors: Lauri Hella, Antti Kuusisto, Arne Meier, Heribert Vollmer
  area: Modal Logic / Team Semantics / Complexity Theory
  age_years: 11.6
---

# Hella–Kuusisto–Meier–Vollmer (2015/2020): Complexity of Satisfiability of Modal Inclusion Logic with Lax Semantics on Binary Trees

## Verbatim Primary Statement

From `arXiv:1504.06409v3` (`minc.tex` L1612–1616, L1810–1812, L1817–1822; published *ACM TOCL* **21**(1), Article 7, 2020, DOI `10.1145/3356043`):

> "We say a Kripke model $M=(W,R,V)$ is a \emph{binary tree model} if $(W,R)$ is a (possibly infinite) directed tree where every node has out-degree two or zero.
> ... More precisely, let $\BinTreeMincstrictSAT$ ($\FinBinTreeMincstrictSAT$) be the following problem: given a formula $\varphi\in\Minc$, does there exist a (finite) binary tree model $M$ such that $M, \{r\}\models\varphi$, where $r$ is the root of $M$."
>
> "**Corollary.** $\BinTreeMincstrictSAT$ and $\FinBinTreeMincstrictSAT$ are both $\NEXPTIME$-complete under $\leqpm$-reductions."
>
> "**Conclusion.** We have compared the strict and lax variants of team semantics from the perspective of satisfiability problems for modal inclusion logic \Minc. Interestingly, the problems do not differ in their complexities. Both lead to completeness for the class \EXPTIME under strong $\leqpm$-reductions. We have seen how the restrictions of the structures to binary trees allows for an increase in complexity, that is, for strict semantics the problem becomes $\NEXPTIME$-complete. For further research it is left open to classify the complexity of the lax version under these specific type of structures."

## Metadata & Local Uniqueness Receipt (`2026-12-21T10:55:00Z`)

- arXiv API: `1504.06409v3`, published `2015-04-24`, updated `2017-10-14`, `comment: "Correction of MFCS 2015 paper"`. Journal VoR: *ACM TOCL* **21**(1):7 (2020), DOI `10.1145/3356043`.
- Local uniqueness: `ls targets/ | grep -iE "1504\.06409|hella|minc|inclusion"` → `0` hits for `1504.06409` / `minc`.

## Gate 1 Novelty Receipt (`2026-12-21T10:55:00Z`)

- **`OCv2` `doi:10.1145/3356043`:** `6/6` citers checked directly:
  - `arXiv:2508.07509v1` (sequent calculus for propositional team logic);
  - `arXiv:2510.08122v2` (propositional nonemptiness atom `NE`);
  - `10.1007/s00153-024-00957-y` (Anttila 2025, *Axiomatizing modal inclusion logic and its variants*);
  - `10.1017/s0960129524000033` (Kontinen 2024, *Parameterized complexity of weighted team definability*);
  - `10.1016/j.apal.2022.103102` (Yang 2022, *Propositional union closed team logics*);
  - `10.1016/j.ic.2021.104759` (Hannula 2022, *Complexity thresholds in inclusion logic* — inspect body at Gate 2!).
- **arXiv queries:** `all:"modal inclusion" AND (all:"lax" OR all:"binary tree" OR all:"NEXPTIME")` → `2` hits (`1504.06409v3`, `1609.06951v2` model checking & validity); `all:"BinTreeMinc" OR (all:"modal inclusion" AND all:"tree")` → `0` hits.
- **`isitsolved_watch.py query "modal inclusion"`:** `0` hits. `novelty_grep.py "modal inclusion logic" "binary tree"`: `0` relevant hits.
- **`search_web`:** no closure of `BinTreeMincLaxSAT` / `FinBinTreeMincLaxSAT` surfaced.
- **Step-0 `watch-2` `lit-batch-15` (`#1043`, `/tmp/lit-batch-15.md`):** **`CLEAR`** (`OCv2 TOCL20 6/6` + `Hannula22 3/3` + `1609.06951v2` `.tex`).
- **Residual (Gate 2):** Check *ACM TOCL* `10.1145/3356043` VoR conclusion (verify problem stayed open from `v3` to VoR), `10.1016/j.ic.2021.104759` (Hannula 2022 body), and `OA`/`S2` citers (`429`).

## Claim & Non-Claim

- **PROVED (`PROOF.md`, verified by `verify.py`):** Both `BinTreeMincLaxSAT` and `FinBinTreeMincLaxSAT` (`arXiv:1504.06409v3`, `minc.tex` L1612–1616, L1817–1822; *ACM TOCL* **21**(1):7, 2020) are **`NEXPTIME`-complete** (even with a single inclusion atom of width $n+1$, strictly in the NNF grammar without $\top,\bot,\to$, and under out-degree $\in \{0,2\}$, $\in \{0,1,2\}$, or infinite complete binary trees) via a direct $O(n^2+s)$-size `SUCCINCT-3SAT` reduction exploiting the fact that a binary tree forces a unique leaf valuation $\alpha(\mathbf{j})$ for each $\mathbf{j} \in \{0,1\}^n$.
- **Non-claim:** Does not alter `EXPTIME`-completeness on general Kripke models or re-prove strict-semantics results (`BinTreeMincstrictSAT`).
