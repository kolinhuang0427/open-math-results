---
source: arXiv:cs/0503012v1 (stqlGHK.tex, L2389-2391, L2843-2849, L2884-2894; ACM TOCL 9(2):1-51, Mar 2008)
status: reported
reported_utc: 2026-12-29T07:54:04Z
owner: scout-1
updated: 2026-12-22T23:06:00Z
identifiers:
  arxiv: cs/0503012v1
  doi_journal: 10.1145/1342991.1342997
  s2: ARXIV:cs/0503012
---

# Impossibility of Point-Based Complete Languages for Piecewise-Constant Spatio-Temporal Genericity $\mathcal{F}_{st}^f$

## Primary Source & Exact Open Problem

- **Paper:** Floris Geerts, Sofie Haesevoets, and Bart Kuijpers, *First-order Complete and Computationally Complete Query Languages for Spatio-Temporal Databases*, `arXiv:cs/0503012v1` (cached source: `stqlGHK.tex`), *ACM Transactions on Computational Logic* 9(2):1–51, March 2008 (`doi:10.1145/1342991.1342997`). **21.8 years** since arXiv posting (`2005-03`); **18.8 years** since journal publication (`2008-03`).
- **Verbatim Open Problem Statements (`stqlGHK.tex`):**
  - `L2389–2391`:
    > "For the groups ${\cal F}_{st}^f$ the problem of identifying sound and complete languages is open, we will discuss the problems concerning this at the end of this section."
  - `L2843–2849`:
    > "The reason that the problem of identifying sound and complete languages for the groups ${\cal F}_{st}^f$ is still open, is that for those groups, there is no first-order logic formula expressing their graph. Indeed, it is not possible to express that there should exist a finite number of time moments for which there is a different affinity, when describing the groups ${\cal F}_{st}^f$. Hence, we cannot use the above proof technique."
  - `L2884–2894`:
    > "For what concerns computationally complete languages these techniques seem to be insufficient to deal with the genericity notions that are expressed by the groups $({\cal A}_{st}^{f }, {\cal A}_t)$, $({\cal A}_{st}^{f }, {\cal I}_t)$, $({\cal A}_{st}^{ f}, {\it Id}_t)$, $({\cal S}_{st}^{f }, {\cal F}_t)$, $({\cal I}_{st}^{ f}, {\cal F}_t)$, and $({\cal T}_{st}^{f }, {\cal F}_t)$ with ${\cal F}_t\in\{{\cal A}_t,{\cal T}_t,{\it Id}_t\}$. The problem in adapting the proof technique of Theorem~\ref{main-compl} to these groups is that it is not clear how we can express in the respective point-based logics that two spatio-temporal databases can be mapped to each other by some piece-wise constant affinity. Indeed, since the number of pieces is not defined \emph{a priori}, this might not be expressible. This would imply that yet another new proof technique would be required to deal with the remaining cases."
  *(Note: `L2887` contains the typo `({\cal A}_{st}^f, {\cal I}_t)` meaning `({\cal A}_{st}^f, {\cal T}_t)`, as in `L2084` and `L2856`.)*

## Exact Definitions & Conventions from the Paper

- **Spatio-temporal databases & computable queries** (`L383–395`, `L452–460`): a spatio-temporal database $\mathcal{ST}$ over schema $\sigma = \{R_1, \dots, R_m\}$ with spatial dimension $n \ge 1$ assigns to each $R_i$ (arity $r_i$) a semi-algebraic subset $R_i^{\mathcal{ST}} \subseteq (\mathbb{R}^n \times \mathbb{R})^{r_i}$, finitely represented by a quantifier-free formula in $\mathrm{FO}(+, \times, <, 0, 1)$. A $k$-ary query is a partial Turing-computable mapping (w.r.t. the formula representation) to $k$-ary semi-algebraic spatio-temporal relations.
- **Genericity** (`L629–644`): $Q$ is $\mathcal{F}$-generic if for every $f \in \mathcal{F}$ and every pair of databases $\mathcal{ST}_1, \mathcal{ST}_2$, $\mathcal{ST}_2 = f(\mathcal{ST}_1)$ implies $f(Q(\mathcal{ST}_1)) = Q(\mathcal{ST}_2)$, where $f$ acts componentwise on tuples.
- **Piecewise-constant transformation groups** (`L774–808`):
  - $(\mathcal{F}_{st}^f, \mathcal{F}_t)$ for $\mathcal{F}_{st}^f \in \{\mathcal{A}_{st}^f, \mathcal{S}_{st}^f, \mathcal{I}_{st}^f, \mathcal{T}_{st}^f\}$ and $\mathcal{F}_t \in \{\mathcal{A}_t, \mathcal{T}_t, \mathit{Id}_t\}$.
  - Each $f = (f_{st}, f_t)$ maps $(\mathbf{x}, t) \mapsto (A(t)\mathbf{x} + \mathbf{b}(t), f_t(t))$, where $f_t \in \mathcal{F}_t$ is a strictly increasing affine (resp. translation, identity) bijection of $\mathbb{R}$, and $(A(t), \mathbf{b}(t))$ belongs to the corresponding spatial group (invertible affine / similarity / orientation-preserving isometry / translation) and takes only **finitely many values** as $t$ varies over $\mathbb{R}$ (our proof holds identically under both the arbitrary finite-partition reading of `L780–784` and the finite union of intervals/points reading of `L1503–1505`).
- **Point-based query languages** (`L2211–2244`): $\mathrm{FO}(\Pi, \sigma) + \mathrm{While}$ is the sole query-language family defined in Section 5, where $\Pi$ is a set of finitary point predicates over $\mathbb{R}^n \times \mathbb{R}$, and programs execute first-order assignments and `while` loops evaluated semantically over the relational structure $(\mathbb{R}^n \times \mathbb{R}, \Pi, \sigma')$.

## Resolution Summary

**ANSWER: NO (for all point-based languages $\mathrm{FO}(\Pi, \sigma) + \mathrm{While}$ — and indeed any automorphism-invariant logic over finitary invariant point predicates, including $\mathrm{SO}(\Pi, \sigma)$ and $\mathcal{L}_{\infty,\omega}(\Pi, \sigma)$).**

For **every** one of the 12 groups $(\mathcal{F}_{st}^f, \mathcal{F}_t)$ with $\mathcal{F}_{st}^f \in \{\mathcal{A}_{st}^f, \mathcal{S}_{st}^f, \mathcal{I}_{st}^f, \mathcal{T}_{st}^f\}$ and $\mathcal{F}_t \in \{\mathcal{A}_t, \mathcal{T}_t, \mathit{Id}_t\}$, **every** spatial dimension $n \ge 1$, **every** schema $\sigma$ containing at least one relation symbol $R$ of arity $r \ge 1$, and **every** set $\Pi$ (finite or infinite!) of finitary point predicates over $\mathbb{R}^n \times \mathbb{R}$ that are invariant under $(\mathcal{F}_{st}^f, \mathcal{F}_t)$, the language $\mathrm{FO}(\Pi, \sigma) + \mathrm{While}$ is **NOT** complete for the $(\mathcal{F}_{st}^f, \mathcal{F}_t)$-generic computable spatio-temporal queries.

*Proof in 3 steps:*
1. **Automorphism collapse:** Define $\Phi : \mathbb{R}^n \times \mathbb{R} \to \mathbb{R}^n \times \mathbb{R}$ by $\Phi(\mathbf{x}, t) := (\mathbf{x} - t\mathbf{e}_1, t)$. On any finite tuple of points $(\vec{p}_1, \dots, \vec{p}_k)$, $\Phi$ agrees identically with a transformation $f \in (\mathcal{T}_{st}^f, \mathit{Id}_t) \subseteq (\mathcal{F}_{st}^f, \mathcal{F}_t)$ taking at most $k + 1$ values. Therefore **every** $(\mathcal{F}_{st}^f, \mathcal{F}_t)$-invariant finitary point predicate $P \in \Pi$ is automatically $\Phi$-invariant! By induction on formula structure and `while`-loop steps, every program in $\mathrm{FO}(\Pi, \sigma) + \mathrm{While}$ commutes with $\Phi$ (and in particular returns the exact same output $(\mathbb{R}^n \times \mathbb{R})^k$ vs. $\emptyset$ on any two databases $D_1, D_2$ with $\Phi(D_1) = D_2$).
2. **Separating pair:** Take $D_1 := \{((t\mathbf{e}_1, t), \dots, (t\mathbf{e}_1, t)) : t \in [0, 1]\}$ and $D_2 := \{((\mathbf{0}, t), \dots, (\mathbf{0}, t)) : t \in [0, 1]\}$ in $R$ (all other relations in $\sigma$ empty). Clearly $\Phi(D_1) = D_2$. Yet $D_1$ and $D_2$ are **not** $(\mathcal{A}_{st}^f, \mathcal{A}_t)$-isomorphic (hence not $(\mathcal{F}_{st}^f, \mathcal{F}_t)$-isomorphic): if $A(t)(t\mathbf{e}_1) + \mathbf{b}(t) = \mathbf{0}$ for all $t \in [0, 1]$ with $(A(t), \mathbf{b}(t))$ taking finitely many values, pigeonhole yields $t_1 \neq t_2 \in [0, 1]$ sharing $(A_0, \mathbf{b}_0)$, so $(t_1 - t_2) A_0 \mathbf{e}_1 = \mathbf{0}$, contradicting invertibility of $A_0$.
3. **Computable generic witness query:** Define $Q(D) := (\mathbb{R}^n \times \mathbb{R})^k$ if $D$ is $(\mathcal{F}_{st}^f, \mathcal{F}_t)$-isomorphic to $D_2$, and $\emptyset$ otherwise. Then $Q$ is trivially $(\mathcal{F}_{st}^f, \mathcal{F}_t)$-generic, satisfies $Q(D_2) = (\mathbb{R}^n \times \mathbb{R})^k \neq \emptyset = Q(D_1)$, and is **total Turing computable** via Tarski quantifier elimination over $(\mathbb{R}, +, \times, <, 0, 1)$, because $D \cong_{(\mathcal{F}_{st}^f, \mathcal{F}_t)} D_2$ is equivalent to a single closed first-order sentence over $\mathbb{R}$ (using o-minimality: a semi-algebraic subset of $\mathbb{R}^n$ is finite iff none of its $n$ coordinate projections contains an open interval $(a, b)$ with $a < b$).

*(Honest scope note: this completely settles the question for **every** point-based language $\mathrm{FO}(\Pi, \sigma) + \mathrm{While}$ — and any automorphism-invariant logic over finitary invariant point predicates — which is the sole language family defined in Section 5 of `cs/0503012` and directly confirms the impossibility conjectured in `L2890–2894`. Whether a **non-point-based** syntactic language with relation-level operators can be sound and complete for $(\mathcal{F}_{st}^f, \mathcal{F}_t)$-generic computable queries is disclosed explicitly in [PROOF.md](PROOF.md) as a separate question.)*

See [PROOF.md](PROOF.md) for the complete proof and [verify.py](verify.py) for the exact-arithmetic, zero-import, zero-float verification suite.

## Gate 1 Novelty Receipt (`2026-12-22T23:05Z`)

- `targets/`: unique (`targets/geerts-cs0503012-fstf-complete/` created via `mkdir` at `2026-12-22T23:00:27Z`).
- `CrossRef` (`10.1145/1342991.1342997`): verified *ACM Transactions on Computational Logic*, Vol. 9, No. 2, pp. 1–51, March 2008.
- `Semantic Scholar` (`ARXIV:cs/0503012`, `6` citers, all inspected):
  1. 2025 *ProGQL: A Provenance Graph Query System for Cyber Attack Investigation* (unrelated).
  2. 2011 *Modeling and querying spatio-temporal clinical databases with multiple granularities* (unrelated).
  3. 2010 *Trajectory databases: Data models, uncertainty and complete query languages* (`10.1016/j.jcss.2009.10.002`, Kuijpers–Othman, *JCSS* 76(7):538–560; studies speed/bead uncertainty models, not $\mathcal{F}_{st}^f$ completeness per `search_web`).
  4. 2009 *Uncertainty management in trajectory databases* (unrelated).
  5. 2008 *A triangle-based logic for affine-invariant querying of spatial and spatio-temporal data* (unrelated).
  6. 2007 *A Complete Bibliography of ACM Transactions on Computational Logic* (bibliography).
- `OpenCitations v2` (`2` citers, both inspected via CrossRef): `10.1016/j.jcss.2009.10.002` (above) and `10.1214/20-aos2028` (*Annals of Statistics* 2021, *Boosted nonparametric hazards with time-dependent covariates*, unrelated).
- `DataCite`: `5` unrelated hits; `Zenodo` (`"cs/0503012"`): `0`; `HAL`: `0`; `arXiv` (`all:"piecewise constant" AND all:"spatio-temporal" AND all:"generic"`): `0`; `GitHub Issues` (`"A_{st}^f" "While"`): `5` unrelated hits.
- `tools/novelty_grep.py` (`"0503012"`): `0`; `tools/isitsolved_watch.py query --no-fail` (`cs/0503012`, `Geerts`, `Haesevoets`, `Kuijpers`): clear (only unrelated `IIS-C-2858`).
- `search_web` (`"Geerts" "Haesevoets" "Kuijpers" "piece-wise constant" OR "A_st^f" OR "spatio-temporal" "complete query languages"`): only the original paper; no later resolution found.
