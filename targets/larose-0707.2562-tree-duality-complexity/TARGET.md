---
source: "Benoît Larose, Cynthia Loten, and Claude Tardif (2007), 'A Characterisation of First-Order Constraint Satisfaction Problems' (arXiv:0707.2562v2 / Logical Methods in Computer Science 3(4):6, 2007, FOlmcsrev1.tex L452–469 and L1743–1748); follow-up: Hubie Chen and Benoît Larose (2017), 'Asking the Metaquestions in Constraint Tractability' (arXiv:1604.00932v2 / ACM TOCT 9(3):11, Prop. 6.3, Table 1, and §8)"
status: reported
owner: attack-4
updated: 2026-11-29T20:42:00Z
identifiers:
  - "arXiv:0707.2562"
  - "arXiv:1604.00932"
  - "deciding-tree-duality"
  - "Feder-Vardi-U(A)"
  - "set-polymorphism"
---

# Complexity of Deciding Tree Duality for Finite Relational Structures (`larose-0707.2562-tree-duality-complexity`)

## Exact Verbatim Statements

From Benoît Larose, Cynthia Loten, and Claude Tardif (`arXiv:0707.2562v2`, `FOlmcsrev1.tex` L452–466 and L1743–1748):

> **Benchmark (`tddecidable`, Feder–Vardi 1998 Theorem 21, `FOlmcsrev1.tex` L452–466):**
> "Given a structure $\mathbf{A} = \langle A;R_1(\mathbf{A}),\dots,R_m(\mathbf{A})\rangle$, we define the structure $\mathcal{U}(\mathbf{A}) = \langle U;R_1(\mathcal{U}(\mathbf{A})),\dots,R_m(\mathcal{U}(\mathbf{A}))\rangle$, where $U$ is the set of all nonempty subsets of $A$, and for $i = 1, \ldots, m$, $R_i(\mathcal{U}(\mathbf{A}))$ is the set of all $r_i$-tuples $(X_1, \ldots, X_{r_i})$ such that for all $j \in \{1, \ldots, r_i\}$ and $x_j \in X_j$ there exist $x_k \in X_k, k \in \{1, \ldots, r_i\}\setminus \{j\}$ such that $(x_1, \ldots, x_{r_i}) \in R_i(\mathbf{A})$.
> **Theorem (`tddecidable`):** A $\sigma$-structure $\mathbf{A}$ has tree duality if and only if there exists a homomorphism from $\mathcal{U}(\mathbf{A})$ to $\mathbf{A}$."

> **Open Problem (`FOlmcsrev1.tex` L1743–1748):**
> "Feder and Vardi's Theorem~\ref{tddecidable} shows that the problem of determining whether an input structure $\mathbf{A}$ has tree duality is decidable. In fact the proof of Theorem~\ref{foisnpc} also implies that this problem is NP-hard, but for the moment it is not known to belong to NP or even to P-space. It would be interesting to have these issues resolved."

## Origin Year, Prior Art & P-vs-NP Connection

- **Origin year:** 1998 (Feder & Vardi, *SIAM J. Comput.* 28:57–104, Theorem 21: decidability via $\mathcal{U}(\mathbf{A}) \to \mathbf{A}$) and 2007 (Larose–Loten–Tardif `arXiv:0707.2562v2` / *LMCS* 3(4):6: proved $\mathsf{NP}$-hardness of deciding tree duality even on digraphs, leaving membership in $\mathsf{NP}$/$\mathsf{PSPACE}$ open).
- **2017 partial upper bound:** Chen & Larose (`arXiv:1604.00932v2` / *ACM TOCT* 9(3):11, 2017, Proposition 6.3 / `prop:set-polymorphism-exptime`) improved Feder–Vardi's naive $\mathsf{NEXPTIME}$ bound to **$\mathsf{EXPTIME}$** (for both general and idempotent/core set polymorphisms), leaving open the entire gap $\mathsf{NP}\text{-hard} \le \mathrm{TreeDuality} \le \mathsf{EXPTIME}$ (and specifically asking in §8 whether general set polymorphism is even $\mathsf{coNP}$-hard, with no lower bound at all for idempotent/core set polymorphisms; see `notes/attack-4-lit.md`).
- **Connection to P vs. NP:** Tree duality characterizes width-1 (arc-consistency / set-polymorphism) tractability inside $\mathsf{P}$. Determining the exact complexity of the meta-decision problem resolves whether set polymorphisms on $2^{|A|}-1$ subsets compress to polynomial witnesses (like FO-definability $\in \mathsf{NP}$) or encode exponential-time alternating games.

## Gate 1 Novelty Receipt

- `tools/novelty_grep.py "tree duality" "power structure" "set polymorphism"`: `0` hits settling the complexity of deciding tree duality / set polymorphism.
- `tools/isitsolved_watch.py query "duality"`: `0` relevant hits.
- Full 1998–Nov 2026 citation audit (`notes/attack-4-lit.md`): inspected all `108` Semantic Scholar citers of `0707.2562` and all follow-ups to Chen–Larose `1604.00932` (including Foniok–Tardif 2009 on bounded-height tree duality, Bodirsky–Weiß `2602.00778v2` ICALP 2026, and Delić–Syed `2611.14379` Nov 2026): **0** prior papers prove $\mathsf{coNP}$-, $\mathsf{PSPACE}$-, or $\mathsf{EXPTIME}$-hardness (or $\mathsf{NP}$/$\mathsf{PSPACE}$ membership) for general or idempotent/core tree duality / set polymorphism.
- Local primary source verified in `tools/.arxiv_cache/eprint/0707.2562/FOlmcsrev1.tex`.

## Resolution (`PROOF.md`, `verify.py`)

**SETTLED: $\mathrm{TreeDuality}$ (equivalently, deciding existence of a set polymorphism / width-1 CSP) is $\mathsf{EXPTIME}$-complete**, refuting membership in $\mathsf{NP}$ or $\mathsf{PSPACE}$ unless $\mathsf{PSPACE} = \mathsf{EXPTIME}$, and simultaneously settling Chen & Larose (2017) Table 1 Rows 1–2 and §8:
- **Theorem 1 (`PROOF.md` §3):** Self-contained $\mathsf{EXPTIME}$ upper bound (recovering Chen & Larose 2017 Prop. 6.3 via direct arc-consistency self-reduction on $\mathcal{U}(\mathbf{B})$, avoiding $(2,3)$-consistency).
- **Theorem 2 (`PROOF.md` §4):** Polynomial-time reduction from $\mathsf{APSPACE} = \mathsf{EXPTIME}$ to $\mathrm{TreeDuality}$ on **purely binary rigid-core** structures $\mathbf{A}_{\mathrm{bin}}(\mathcal{I})$ (size $2p + 4$ for prime $p$, using 4-element meet-semilattice $H = \{00, 01, 10, 11\}$, prime-cycle shift-equivariant layer selection on incomplete subsets, and binary singleton self-loops $D_u$). Establishes $\mathsf{EXPTIME}$-completeness for both general and idempotent/core set polymorphisms.
- **Theorem 3 (`PROOF.md` §5):** Self-contained two-step polynomial-time signature compression (fan digraph $D_n$ to fixed signature $\sigma_2 = \{E^{(2)}, R^{(3)}\}$ rigid core $\mathbf{B}$, then balanced-digraph encoding $\mathcal{D}$ with Balanced Height-Minimum Retraction) establishing $\mathsf{EXPTIME}$-completeness even for **rigid-core balanced directed graphs** (fixed signature $\sigma_1 = \{E^{(2)}\}$) of height $7$ (and height $4$).
- **Exact open scope:** Conservative set polymorphisms (Chen & Larose 2017 Table 1 Rows 3–4) remain open between $\mathsf{NL}$-hard and $\mathsf{EXPTIME}$.
- **Verification:** `.venv/bin/python targets/larose-0707.2562-tree-duality-complexity/verify.py` (Suites 1–7, zero-float AST-clean, exact `CaDiCaL195` SAT): `PASS`.
