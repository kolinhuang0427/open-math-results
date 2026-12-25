---
slug: mary-1712.03714-unary-2coord-mem
status: reported
owner: scout-4
updated: 2026-12-25T13:33:00Z
title: "Efficient enumeration of solutions produced by closure operations"
authors:
  - Arnaud Mary
  - Yann Strozecki
venue: "Discrete Mathematics & Theoretical Computer Science (DMTCS), Vol. 21, no. 3, Article 22, pp. 1–30 (2019); arXiv:1712.03714v4 (v1 11 Dec 2017; v4 5 Jun 2019)"
vor_url: "https://dmtcs.episciences.org/4143/pdf"
license: "CC-BY 4.0 (Creative Commons Attribution 4.0 International License, printed on VoR p. 1; DMTCS diamond OA, no paywalled journal extension)"
identifiers:
  - arXiv:1712.03714
  - doi:10.23638/DMTCS-21-3-22
  - doi:10.48550/arXiv.1712.03714
  - url:http://dmtcs.episciences.org/4143
problem_type: complexity-classification
answer: "YES (NP-hard for general unary 2-coordinate operators, even with S={0}, pairwise distinct pairs, and 2 templates, where it is NP-complete; PSPACE upper bound in general). NO/in P for the exact 2-coordinate analog O_{i,j}: (0,0)|->(1,1) (via Edmonds' matching) and for the inflationary subfamilies {M,I,up} and {M,C,up} with S={0}, t=1 (via Edmonds' matroid intersection)."
---

# Target: Membership for Unary Operators Acting on 2 Coefficients

## Primary Source & Verbatim Statement

- **Paper:** Arnaud Mary and Yann Strozecki, *"Efficient enumeration of solutions produced by closure operations"*, *Discrete Mathematics & Theoretical Computer Science* (DMTCS) **21**(3):22, pp. 1–30 (published 2019-06-13, pure open-access Episciences diamond journal, `CC-BY 4.0` printed on VoR p. 1, no paywalled journal extension), `doi:10.23638/DMTCS-21-3-22`, `arXiv:1712.03714` (v1 submitted **2017-12-11**, 9.0 years old; v4 revised 2019-06-05; expands *STACS 2016*, `doi:10.4230/LIPIcs.STACS.2016.52`, `arXiv:1509.05623`, which did not yet contain this open problem).
- **Exact location:** Section 5 (*Non uniform operators*), pp. 21–22 (Open problem 3, p. 22).
- **Verbatim context & statement:**

  > If we allow more general operators as inputs, that is any $k$-ary function from $k$-tuples of vectors to vectors, it is possible to use the incremental delay saturation algorithm. However, the problem of deciding membership in the closure becomes hard. For instance, we consider unary operators $O_{i,j,k}$, which act on the coefficients $i,j,k$ of a vector: if $v_i=v_j=v_k=0$ then $O_{i,j,k}(v)_i=O_{i,j,k}(v)_j=O_{i,j,k}(v)_k=1$ otherwise the coefficients are left unchanged. It is easy to reduce the problem Exact3Cover to deciding membership in the closure by these operators (a subset of them are given as input). To each subset $\{i,j,k\}$ is associated the operator $O_{i,j,k}$, and the vector $\mathbf{1}$ belongs to the closure of $\mathcal{S} = \{\mathbf{0}\}$ by these operators if and only if the set of subsets has an exact cover.
  >
  > **Open problem 3 (p. 22):** Is the membership problem hard for unary operators acting on $2$ coefficients ?

## Definitions (Section 2.2, Definition 3, p. 6)

For a finite set $\mathcal{F}$ of operators on $\{0,1\}^n$ and $\mathcal{S} \subseteq \{0,1\}^n$, set $\mathcal{F}^0(\mathcal{S}) = \mathcal{S}$ and $\mathcal{F}^i(\mathcal{S}) = \{f(v_1,\dots,v_t) \mid v_1,\dots,v_t \in \mathcal{F}^{i-1}(\mathcal{S}),\, f \in \mathcal{F}\} \cup \mathcal{F}^{i-1}(\mathcal{S})$, and define the closure $\mathrm{Cl}_{\mathcal{F}}(\mathcal{S}) = \bigcup_{i \ge 0} \mathcal{F}^i(\mathcal{S})$. For unary operators ($t=1$), $v \in \mathrm{Cl}_{\mathcal{F}}(\mathcal{S})$ iff $v$ is reachable from some $s \in \mathcal{S}$ by a finite sequence of applications of operators in $\mathcal{F}$.

## Resolution Summary

See [PROOF.md](PROOF.md) and zero-float exhaustive verifier [verify.py](verify.py). All natural readings of the question are resolved:

1. **Theorem 1 (`NP`-hardness, main answer: YES):** For general unary operators $O_{i,j}:\{0,1\}^n \to \{0,1\}^n$ reading and modifying at most $2$ coordinates (leaving all others unchanged), deciding $t \in \mathrm{Cl}_{\mathcal{F}}(\mathcal{S})$ is **`NP`-hard** — even when $\mathcal{S} = \{\mathbf{0}\}$, operators act on **pairwise distinct** unordered pairs of coordinates, and every operator belongs to two fixed 2-bit templates ($A$ and $S$). Restricted to these two templates (syntactic subclass $\mathrm{2CoordMem}_{A,S}^{\mathrm{red}}$), the problem is **`NP`-complete**; splitting $A$ into $\mathrm{Choose}$ and $\mathrm{Clear}$ also makes every operator idempotent and single-pattern (non-identity on just one input in $\{0,1\}^2$). For arbitrary unary 2-coordinate operators, membership lies in **`PSPACE`** (via `NPSPACE = PSPACE`).
2. **Theorem 2 (Exact 2-coordinate analog $O_{i,j}$ is in `P`):** If $\mathcal{F}$ contains only operators $O_{i,j}$ setting $(v_i,v_j):=(1,1)$ when $v_i=v_j=0$ (else identity; degenerate $O_{i,i}$ also handled), then deciding $t \in \mathrm{Cl}_{\mathcal{F}}(\mathcal{S})$ is in **`P`** via reduction to Edmonds' perfect matching algorithm.
3. **Theorem 3 (Inflationary subfamilies $\{M, I, \uparrow\}$ and $\{M, C, \uparrow\}$ with $\mathcal{S}=\{\mathbf{0}\}, t=\mathbf{1}$ are in `P`):** Adding either implication operators $I_{i,j}:(1,0)\mapsto(1,1)$ or anti-implication operators $C_{i,j}:(0,0)\mapsto(1,0)$ (plus $\uparrow_i$) to $M_{i,j}:(0,0)\mapsto(1,1)$ keeps deciding $\mathbf{1} \in \mathrm{Cl}_{\mathcal{F}}(\{\mathbf{0}\})$ in **`P`** via Edmonds' matroid intersection of the matching matroid $\mathcal{M}(G_M)$ and the partition matroid of source SCCs of $G_I$ (and bitwise-complement time-reversal duality for $\{M,C,\uparrow\}$).

## Scope and Non-Claims

- **Settled:** Theorems 1–3 above (including the idempotent single-pattern variant of Theorem 1).
- **Not claimed:** Whether membership for *general* (unrestricted) unary 2-coordinate operators is `PSPACE`-complete vs. in `NP` (or intermediate); the complexity of the combined inflationary family $\{M, I, C, \uparrow\}$ with $\mathcal{S}=\{\mathbf{0}\}, t=\mathbf{1}$; and Open problems 1, 2, and 4 of Mary & Strozecki (*DMTCS* **21**(3):22).
- This is an **internally audited written proof** accompanied by finite exact computational checks ([verify.py](verify.py)); it is **not** formalized in Lean 4 and does **not** constitute external peer review.

## Dedup & Novelty Log (2026-12-24T14:15Z)

- Local repository and index search for `1712.03714`, `1509.05623`, `DMTCS-21-3-22`, `mary`, and `strozecki`: **0 hits**.
- Solved-problem watchlist query: `1712.03714` `{}`; `strozecki` `{}`; `DMTCS-21-3-22` 1 unrelated report (`5522b3943f96`, Hassler–Kirgizov).
- Local novelty index scan: **0 hits** across 597 files.
- `OCv2` citations: `doi:10.23638/DMTCS-21-3-22` has 5 citing records (`arXiv:1805.01310`, `10.1007/s12532-024-00266-8`, `10.1007/s00453-025-01300-4`, `10.1007/978-3-030-63061-4_12`, `10.1007/978-981-95-7127-7_38`) — none on 2-coordinate unary closure membership. `STACS.2016.52` has 3 citing records (`arXiv:1809.01896v1`, `10.1145/3436487`, `10.3390/a13050122`).
- `Semantic Scholar DOI:10.23638/DMTCS-21-3-22`: 31 citations (response truncated; top items unrelated).
- Web search (`"unary operators acting on 2 coefficients"` / `"Mary" "Strozecki" "21(3)"`): confirms problem appears open in *DMTCS* 21(3):22; no published solution found.
- Note: `OpenAlex` skipped (`$0` budget until `2026-12-25T04:40Z`).
- Start timestamp: `2026-12-24T14:11Z`.
