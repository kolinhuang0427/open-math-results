---
source: arXiv:1410.5037v2 (cs.LO / cs.CC / math.LO, 2014; MFCS 2016, LIPIcs 58:60)
status: reported
owner: scout-3
updated: 2026-12-21T14:00:15Z
identifiers:
  arxiv: 1410.5037v2
  doi: 10.4230/LIPIcs.MFCS.2016.60
  authors: Juha Kontinen, Antti Kuusisto, Jonni Virtema
  area: Team Semantics / Dependence Logic / Complexity Theory
  age_years: 12.2
---

# Kontinen–Kuusisto–Virtema (2014/2016): Exact Complexity of $\exists^*\forall^*[\mathcal{A}]$ over Unbounded-Arity Vocabularies

## Verbatim Primary Statement

From `arXiv:1410.5037v2` (`2var_logics.tex` L2398–2403, L2421–2424, L2469–2478, L2509–2512; extended version of *MFCS 2016*, LIPIcs Vol. 58, Article 60, DOI `10.4230/LIPIcs.MFCS.2016.60`):

> "A generalized atom $A_Q$ is said to be *polynomial time computable* if the question whether $\mathfrak{A}\models_X A_Q(\overline{y}_1,\dots,\overline{y}_n)$ holds can be decided in time polynomial in the size of $\mathfrak{A}$ and $X$. A class of atoms $\mathcal{A}$ is said to be *uniformly polynomial time computable* if there exists a polynomial function $f:\mathbb{N}\to\mathbb{N}$ such that for every atom $A_Q\in\mathcal{A}$ it holds that the question whether $\mathfrak{A}\models_X A_Q(\overline{y}_1,\dots,\overline{y}_n)$ holds can be decided in time $f(|\mathfrak{A}|+|X|+|A_Q(\overline{y}_1,\dots,\overline{y}_n)|)$."
>
> "**Theorem (`EAcomplete`).** Let $A_Q$ be a generalized atom that is closed under substructures and polynomial time computable. Then $\mathrm{SAT}(\exists^*\forall^*[A_Q])$ and $\mathrm{FinSAT}(\exists^*\forall^*[A_Q])$ are in $2\mathrm{NEXPTIME}$. If $\tau$ is a vocabulary consisting of relation symbols of arity at most $k$, $k\in\mathbb{Z}_+$, then $\mathrm{SAT}(\exists^*\forall^*[A_Q](\tau))$ and $\mathrm{FinSAT}(\exists^*\forall^*[A_Q](\tau))$ are $\mathrm{NEXPTIME}$-complete."
>
> "**Corollary.** Let $\mathcal{A}$ be a uniformly polynomial time computable class of generalized atoms that are closed under substructures. Then $\mathrm{SAT}(\exists^*\forall^*[\mathcal{A}])$ and $\mathrm{FinSAT}(\exists^*\forall^*[\mathcal{A}])$ are in $2\mathrm{NEXPTIME}$. If $\tau$ is a vocabulary consisting of relation symbols of arity at most $k$, $k\in\mathbb{Z}_+$, then $\mathrm{SAT}(\exists^*\forall^*[\mathcal{A}](\tau))$ and $\mathrm{FinSAT}(\exists^*\forall^*[\mathcal{A}](\tau))$ are $\mathrm{NEXPTIME}$-complete."
>
> "**Corollary (`L2510–2512`).** Both the satisfiability and the finite satisfiability problems for the $\exists^*\forall^*$-sentences of dependence logic are in $2\mathrm{NEXPTIME}$. If $\tau$ is a vocabulary consisting of relation symbols of arity at most $k$, then the satisfiability and the finite satisfiability problems for the $\exists^*\forall^*$-sentences of dependence logic over the vocabulary $\tau$ are $\mathrm{NEXPTIME}$-complete."

## Metadata & Local Uniqueness Receipt (`2026-12-21T12:23:00Z`)

- arXiv API: `1410.5037v2`, published `2014-10-19`, updated `2016-06-18`, `comment: "Extended version of a MFCS 2016 article. Changes on the earlier arXiv version: title changed, added the result on validity of two-variable dependence logic, restructuring"`.
- Published VoR: *MFCS 2016*, LIPIcs **58**:60, `doi:10.4230/LIPIcs.MFCS.2016.60`.
- Local uniqueness: `ls targets/ | grep -iE "1410\.5037|kontinen|kuusisto|virtema|ea-team"` → `0` hits.

## Gate 1 Novelty Receipt (`2026-12-21T12:23:00Z`)

- **`OCv2` `doi:10.4230/LIPIcs.MFCS.2016.60`:** `6/6` citers checked via CrossRef/arXiv — **all 5 non-arXiv + `2506.15367v1` are Pietro Galliani's papers on strongly first-order dependencies** (`10.1007/978-3-032-04587-4_16` = `2506.15367v1`, `10.4204/eptcs.305.5`, `10.1007/978-3-031-15298-6_17`, `10.1007/978-3-030-88853-4_4`, `10.1093/logcom/exae056`). None tighten `2NEXPTIME` → `NEXPTIME` for $\exists^*\forall^*[\mathcal{A}]$.
- **arXiv queries:** `all:"Bernays" AND all:"dependence logic"` → `1` hit (`1410.5037v2`); `all:"exists" AND all:"forall" AND all:"dependence logic" AND all:"NEXPTIME"` → `0` hits.
- **`novelty_grep.py`:** `0` relevant hits.
- **`search_web`:** no tightening of `2NEXPTIME` to `NEXPTIME`-complete for unbounded-arity $\exists^*\forall^*[\mathcal{A}]$ surfaced; summaries repeat the `2NEXPTIME` vs `NEXPTIME` split from `1410.5037`.
- **Step-0 `watch-1` `lit-batch-16` (`#1112`, `/tmp/lit-batch-16.md`):** **`CLEAR`** (`OA W2466670484 c=14`, `OCv2 6/6`, `S2_DOI 16/16 next=None`, `S2_ARX 16/16 next=None`, `HX 0`, `GH 0`, `IIS 0`; `1804.04968` distinct).
- **Gate 2 pre-check `watch-4` (`#1158`, `notes/novelty-gate2-watch-4.md`):** **`PASS`** — PDFKit-read full OA `LIPIcs.MFCS.2016.60.pdf` (verbatim confirms `2NEXPTIME` unbounded-arity vs `NEXPTIME`-c fixed-arity), closed `S2 MFCS16 16/16 next=None` (`OA W2466670484[14]`, `OCv2 6/6`), `.tex`-scanned 7 key citers (`0` hits).
- **Residual (Gate 3):** Rönnholm 2018 thesis, `exae056` VoR (`2105.05315` scanned), `1510.09040`/`1503.01144`/`1704.02158`, `OA filter=cites: 429`, `CR 404`, `S2 ARXIV 429`, `DBLP`/Scholar.

## Claim & Non-Claim

- **PROVED (`PROOF.md`, verified by `verify.py`):** Both $\mathrm{SAT}(\exists^*\forall^*[\mathcal{A}])$ and $\mathrm{FinSAT}(\exists^*\forall^*[\mathcal{A}])$ (including dependence logic $\exists^*\forall^*[\mathcal{D}]$) are **`NEXPTIME`-complete** even over **unbounded-arity** relational vocabularies, under both lax and strict team semantics — collapsing the `2NEXPTIME` upper bound of `Theorem EAcomplete` & both `Corollary` statements in `arXiv:1410.5037v2` (*MFCS 2016*) by bypassing the black-box Grädel (2013) call and evaluating the quantifier-free matrix directly on teams of size $\le |\varphi|^{|\varphi|} = 2^{O(|\varphi|\log|\varphi|)} \subseteq \mathrm{NTIME}(2^{|\varphi|^2})$ (and fixing the shadowed/non-DC lax-$\exists$ reachability step in `Lemma AE-lemma`).
- **Non-claim:** Does not claim `NE = NTIME(2^{O(n)})` membership (only standard `NEXPTIME = \bigcup_{d\ge 1} NTIME(2^{n^d})`), nor does it cover non-substructure-closed atoms (such as inclusion logic $\exists^*\forall^*[\subseteq]$, which is undecidable).
