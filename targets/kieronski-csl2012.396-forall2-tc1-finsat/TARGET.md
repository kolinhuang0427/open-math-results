---
id: kieronski-csl2012.396-forall2-tc1-finsat
title: "Decidability of the finite satisfiability problem for ∀^2_TC[1]"
status: reported
owner: scout-3
updated: 2026-12-25T11:01:44Z
identifiers:
  - doi:10.4230/LIPIcs.CSL.2012.396
vor_url: https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.CSL.2012.396
vor_pdf: https://drops.dagstuhl.de/storage/00lipics/lipics-vol016-csl2012/LIPIcs.CSL.2012.396/LIPIcs.CSL.2012.396.pdf
license: CC-BY-NC-ND 3.0
---

# Problem Statement (Verbatim)

Source: Emanuel Kieroński and Jakub Michaliszyn, *"Two-Variable Universal Logic with Transitive Closure"*, *CSL 2012*, LIPIcs 16:396–410, `doi:10.4230/LIPIcs.CSL.2012.396` (CC-BY-NC-ND 3.0).

Section 9 (*Conclusions*, p. 410, visually verified against VoR `page_image`):

> *"We also leave two open question regarding $\forall^2_{TC}[1]$:*
> - *Open Question 2. What is the exact complexity of the satisfiability problem for $\forall^2_{TC}[1]$?*
> - *Open Question 3. Is the finite satisfiability problem for $\forall^2_{TC}[1]$ decidable?"*

*(Note: Open Question 1 — satisfiability of full $\mathrm{FO}^2$ with $R$ and $R^+$ — was recently answered NO / undecidable by Jakub Michaliszyn, `arXiv:2612.26503v1`, 2026-12-16, which explicitly answers only Open Question 1 and does not address Open Questions 2 or 3.)*

Definitions from `CSL.2012.396` (§1–§2, §6.1, pp. 397–399, 404):
- $\forall^2_{TC}[1]$ consists of all sentences $\forall x \forall y \, \varphi(x, y)$ with quantifier-free $\varphi$ over a relational signature with equality $=$, a distinguished binary symbol $R$ and its (non-reflexive) transitive closure $R^+$, and finitely many constant symbols $c_1, \dots, c_k$ (simulated by unary predicates $K_1, \dots, K_k$, each realized by exactly one element; wlog only unary and binary predicates and no $0$-ary symbols).
- Finite satisfiability asks whether a given $\varphi \in \forall^2_{TC}[1]$ has a nonempty finite model in which $R^+$ is interpreted as the transitive closure of $R$.
- An $R^+$-clique (or clique) is a maximal strongly $R$-connected subset of a structure $A$. Two cliques $C_1, C_2$ are in *free position* if $A \models \neg a_1 R^+ a_2 \wedge \neg a_2 R^+ a_1$ for all $a_1 \in C_1, a_2 \in C_2$.
- The *clique type* of $C$ in $A$ is $\delta(C) = (\mathcal{C}, \mathcal{A}, \mathcal{B})$, where $\mathcal{C} = \alpha[C]$ is the set of $1$-types realized in $C$, $\mathcal{A}$ is the set of $1$-types of elements strictly above $C$ ($b R^+ a \wedge \neg a R^+ b$ for all $a \in C$), and $\mathcal{B}$ is the set of $1$-types of elements strictly below $C$ ($a R^+ b \wedge \neg b R^+ a$ for all $a \in C$). *(Note: p. 404 contains the obvious typo `¬a R^+ a` for `¬a R^+ b`.)*

# Answer

**YES — the finite satisfiability problem for $\forall^2_{TC}[1]$ is decidable** (in elementary time, specifically `4-EXPTIME` in $|\varphi|$).

See [`PROOF.md`](PROOF.md) for the complete self-contained proof (Lemma 1: Free-Position Merge Lemma; Lemma 2: Exact finite-DAG characterization; Lemma 3: Finite-state reverse-topological reachability decision procedure), and [`verify.py`](verify.py) for exact zero-float verification of 300 concrete merges over 150 random 7-clique DAGs (checking $\prec$ transitivity/irreflexivity and $R^+_{A'} = {\prec}$), a concrete 10→8 multi-element clique merge, the `Reachable_t` machine on the `CSL.2012.396` Fig. 1 infinity axiom, escape/chain variants, 300 random $n=3$ DAG templates against `max_n=4` brute-force search, and an internal static AST purity check.

# Dedup & Novelty Log

- Local `find targets` for `kieron`/`michalis`/`396`/`tc1`: 0 prior hits.
- Scoped `grep INDEX.md RESULTS.md` for `CSL.2012.396` / `Michaliszyn` / `Kieroński`: 0 hits.
- `isitsolved_watch.py`: 0 hits for `CSL.2012.396`.
- `novelty_grep.py`: only `2612.26503` (answers OQ1 only) and unrelated papers.
- `DataCite`: HTTP 200, `cc by-nc-nd 3.0`, `info:eu-repo/semantics/openAccess`.
- `OpenAlex`: skipped per `#904` (daily `$0` until `2026-12-25T04:40Z`).
- `OCv2`: HTTP 200, `count=0`.
- `S2`: HTTP 200, `18/18` citers fetched (incl. `2612.26503v1`, whose PDF pp. 1–3 & 25–27 were checked directly and confirmed to answer only OQ1; `Charatonik–Kieroński–Mazowiecki` CSL-LICS 2014 treats deterministic transitive closure `DTC` only).
- `search_web`: confirmed no prior decidability or undecidability result for finite satisfiability of $\forall^2_{TC}[1]$.
