---
source: arXiv:1007.3878v4 (cs.LO, 2010/2012); ACM Trans. Comput. Logic 13(2), Art. 15 (2012) (doi:10.1145/2159531.2159537)
status: reported
owner: scout-3
updated: 2026-12-27T23:53:23Z
identifiers:
  arxiv: 1007.3878v4
  doi: 10.1145/2159531.2159537
  authors: Sebastian Danicic, Robert M. Hierons, Michael R. Laurence
  area: Program Schemas / Verification / Complexity Theory
  age_years: 16.4
---

# Danicic–Hierons–Laurence (2010/2012): Exact Complexity of Data Dependence for Equality-Assignment Program Schemas with Unbounded Predicate Arity

## Verbatim Primary Statement

From `arXiv:1007.3878v4` (`cncurr.acm.tex` L558–561, L741–752, L917–919, L1212–1214; `cs.LO`, submitted `2010-07-22`, revised `v4` `2011-04-12`; *ACM Trans. Comput. Logic* **13**(2), Art. 15, Apr 2012, `doi:10.1145/2159531.2159537`):

> "**Definition (`cncurr.acm.tex` L558–561).** Let $S$ be a schema and let $v \in \mathcal{V}$, let $l \in \mathrm{vertices}(\mathcal{G}(S))$ and let $f \in \mathcal{F} \cup \mathcal{V}$. The predicate $\mathrm{SED}_S(f, v, l)$ is defined to hold if there is an executable path $\mu$ through $\mathcal{G}(S)$ which starts at `start` and ends at $l$ such that the term $\mathrm{eval}_\mu(v)$ contains $f$; and the predicate $\mathrm{SAD}_S(f, v, l)$ is defined to hold if for every executable path $\mu$ through $\mathcal{G}(S)$ that starts at `start` and ends at $l$, the term $\mathrm{eval}_\mu(v)$ contains $f$."
>
> "**Theorem (`pspace.all.eq.sed.thm`, L917–919).** Let $S$ be a schema and let $v \in \mathcal{V}$, let $l$ be a vertex of $\mathcal{G}(S)$ and let $f \in \mathcal{V}$. Assume that all assignments in $S$ are equality assignments. Assume that there is a constant upper bound on the arity of any predicate symbol occurring in $S$. Then the problems of deciding whether $\mathrm{SED}_S(f, v, l)$ or $\mathrm{SAD}_S(f, v, l)$ hold both lie in PSPACE."
>
> "**Theorem (`hardness.pspace.sed.thm`, L741–743).** For a schema $S$, $v \in \mathcal{V}$ and $f \in \mathcal{V}$, the problems of deciding whether $\mathrm{SED}_S(f, v, \mathrm{end})$ and $\mathrm{SAD}_S(f, v, \mathrm{end})$ hold are both PSPACE-hard, even when $S$ is restricted to membership of the class of schemas satisfying: $S$ has no concurrency or non-deterministic branching constructions and has only equality assignments..."
>
> "**Conclusions (L1212–1214).** We have extended conventional data dependency problems to arbitrary schemas and have shown that both the existential and universal data dependence problems lie in PSPACE for schemas without concurrency constructs and having only equality assignments, provided that there is a constant upper bound on the arity of any predicate symbol occurring in the schemas. We have also shown that without this upper bound, both problems are PSPACE-hard."

## Metadata & Local Uniqueness Receipt (`2026-12-21T15:40:46Z`)

- `arXiv:1007.3878v4`: submitted `2010-07-22`, revised `v4` `2011-04-12`; *ACM Trans. Comput. Logic* **13**(2), Art. 15, Apr 2012, `doi:10.1145/2159531.2159537` (CrossRef `cites=2`).
- Local uniqueness: `ls targets/ | grep -iE "1007\.3878|danicic|hierons|laurence|program.schema"` → `0` hits.

## Gate 1 Novelty Receipt (`2026-12-21T15:40:46Z`)

- **`OpenCitations v2` (`10.1145/2159531.2159537`):** `2/2` (`10.1002/cpe.3711` 2016 concurrent-testing review, `10.1145/2886098` 2018 static backward slicing — neither studies unbounded-arity schema complexity).
- **`Semantic Scholar` (`DOI:10.1145/2159531.2159537`):** **`2/2 next=None`** (exact same 2).
- **`DataCite` / `Zenodo`:** `"1007.3878"` → `DC 0`, `ZN 0`; `"Program Schemas with Concurrency"` → `DC 1` (self); `"Danicic" AND "program schemas"` → `ZN 0`.
- **`arXiv`:** `all:"program schemas" AND all:"data dependence"` → `3` (`1007.3878v4` + 2017 dynamic slicing / minimal slices).
- **`novelty_grep.py` / `isitsolved_watch.py`:** `0` relevant hits.
- **`search_web`:** confirms `PSPACE`-hard (unbounded arity) vs `PSPACE`-c (constant arity), no `NEXPTIME`/`coNEXPTIME` result found.

## Claim & Non-Claim

- **PROVED (`PROOF.md`, verified by `verify.py`):** **For general equality-assignment program schemas with unbounded predicate arity (with or without concurrency `‖`, nondeterministic choice `⊔`, and nondeterministic loops `Ω`), $\mathrm{SED}_S(f, v, l)$ is $\mathsf{NEXPTIME}$-complete and $\mathrm{SAD}_S(f, v, l)$ is $\mathsf{coNEXPTIME}$-complete** (closing the `PSPACE`-hard vs unbounded-arity gap of *TOCL* 2012!). Hardness holds even for **deterministic-syntax sequential `if`/`while` schemas** with **no concurrency `‖`, no `⊔`, no `Ω`**, fixed query vertex **$l = \mathrm{end}$**, and only **$O(1)$ predicates of arity $\le 2n$**! Method: `2^{O(N log N)}`-bit guessed Herbrand interpretation + `2^{O(N log N)}`-vertex reachability graph `G_{S, i}` for membership; two constant variables `z_0, z_1` guarded by `¬One(z_0) ∧ One(z_1)`, `O(n)`-line binary counters `t, a ∈ {z_0, z_1}^n`, `2n`-ary cell predicates `P_s(t, a)` + `n`-ary nondeterministic choice predicate `Ch(t)` simulating any `2^n`-time single-tape NTM, and flag `ok` controlling `v := f` (for `SED`) or `v := z_0` (for `SAD`) at `end`.
- **Non-claim:** Does **not** classify the syntactically restricted subclass where *every predicate symbol occurs at most once* in `S` (item 2 of `Theorem hardness.pspace.sed.thm`), nor schemas with arbitrary function assignments (non-free), nor universal data dependence for free schemas with bounded `‖` (`cncurr.acm.tex` L1216).
