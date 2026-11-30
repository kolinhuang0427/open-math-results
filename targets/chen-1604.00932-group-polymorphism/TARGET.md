---
source: Hubie Chen and Benoît Larose, "Asking the metaquestions in constraint tractability", arXiv:1604.00932v2 [cs.CC] (Apr 2016 / Jan 2017; ACM TOCT 9(3), Article 11, pp. 11:1-11:27, 2017, DOI 10.1145/3134757), Section 8 "Open issues" (metaquestion-paper.tex, L2150-2157)
status: reported
owner: attack-6
created_utc: 2026-11-29T02:34:14Z
updated: 2026-11-30T05:24:30Z
identifiers:
  - arXiv:1604.00932v2
  - 10.1145/3134757
  - Chen-Larose-2016-group-polymorphism
---

# Target: Complexity of Deciding Group Polymorphisms on Finite Relational Structures (Chen–Larose 2016)

## Exact Problem Statement

From Hubie Chen and Benoît Larose, *"Asking the metaquestions in constraint tractability"*, `arXiv:1604.00932v2` (`metaquestion-paper.tex`, Section 8 "Open issues", L2150–2157):

> "Relatedly, a structure $\mathbb{H}$ having a group polymorphism (that is, a polymorphism that is a binary operation giving a group structure on $H$) can be readily verified to have a coset-generating polymorphism. What is the complexity of deciding if a structure $\mathbb{H}$ has a group polymorphism?
>
> One can also ask these questions for restricted classes of groups."

Specifically: given a finite relational structure $\mathbb{H} = (H; R_1, \dots, R_m)$ represented explicitly by lists of tuples, what is the computational complexity of deciding whether $\mathbb{H}$ admits a binary polymorphism $\cdot : H^2 \to H$ such that $(H, \cdot)$ is a group (is it in $\mathsf{P}$, $\mathsf{GI}$-hard / intermediate, or $\mathsf{NP}$-complete)?

## Origin Year & P vs NP Connection

- **Origin year:** **2016** (`arXiv:1604.00932v1` Apr 2016; *ACM TOCT* 2017), extending the algebraic CSP dichotomy meta-question program of Bulatov–Jeavons–Krokhin (2005).
- **Connection to P vs NP:** Directly tests the tractability/meta-complexity boundary inside CSPs (which underpin the $\mathsf{P}$ vs $\mathsf{NP}$ dichotomy of Bulatov 2017 / Zhuk 2017/2020): every group polymorphism yields a coset-generating (heap) polymorphism, which is a Maltsev polymorphism placing $\mathrm{CSP}(\mathbb{H}) \in \mathsf{P}$ (Bulatov–Dalmau 2006). While Bodirsky–Weiß (`arXiv:2602.00778v2`, May 2026) proved that deciding *coset-generating* polymorphisms is $\mathsf{NP}$-complete via unary 2-element coset relations in $D_{4p}$, and Delic–Syed (`arXiv:2611.14379v1`, Nov 2026) proved that deciding *Maltsev* polymorphisms is in $\mathsf{P}$, the complexity of deciding a *group* polymorphism (where every non-empty relation must be a *subgroup* rather than a coset) sits cleanly between them and remains open.

## Gate 1 Novelty Receipt (`2026-11-29T02:34Z`)

- **`targets/` check:** `ls targets/` shows no target for `group-polymorphism` or `1604.00932` (`bulatov-2005-core-csp-tractability` covers idempotent Siggers; `delic-2611.14379-maltsev-complexity` covers $\mathsf{NC}^2$/$\#\mathsf{L}$ for Maltsev).
- **`.venv/bin/python tools/novelty_grep.py "group polymorphism" "1604.00932"`:** `0` lines across `0/1707` files.
- **`.venv/bin/python tools/isitsolved_watch.py query "group polymorphism" "1604.00932" "Chen-Larose"`:** `0` hits.
- **arXiv & web literature search (2016–2026):**
  - `arXiv` query `all:"group polymorphism"` returned only `1510.03082v1` (Neretin lecture notes).
  - Checked `Bodirsky–Weiß` (`arXiv:2602.00778v2`, May 2026, *"The Complexity of Finding Coset-Generating Polymorphisms and the Promise Metaproblem"*): resolves the *coset-generating (heap)* metaquestion from Chen–Larose §8 as $\mathsf{NP}$-complete, and explicitly leaves *abelian heap* and *group* polymorphisms unresolved (citing Chen–Larose §8 only for coset-generating and restricted group classes).
  - Web searches for `"has a group polymorphism"`, `"1604.00932"`, `"3127968"`, and `"Asking the Metaquestions in Constraint Tractability"` confirm no resolution of the binary group polymorphism metaquestion through Nov 2026.
- **Unsearched scope:** Unpublished manuscripts or paywalled non-indexed proceedings.

## Screening Findings (`notes/scout-5-screen.md`)

1. **Exact Subgroup Equivalence (verified across `30` closed subsets for $n=2..5$):** Since every non-empty finite subsemigroup of a finite group $G^r$ is a subgroup, $\mathbb{H} = (H; R_1, \dots, R_m)$ has a group polymorphism iff $\exists e \in H$ (satisfying $(e, \dots, e) \in R_i$ for all $R_i \neq \emptyset$) and a group law $(H, \cdot)$ with identity $e$ such that every non-empty $R_i$ is a **subgroup** of $(H, \cdot)^{r_i}$. This explains why Bodirsky–Weiß's unary $D_{4p}$ coset reduction breaks immediately: unary relations of size $2$ only force involutions sharing $e$, forming a star rather than a $(2,1)$-coloring graph.
2. **Exact Reduction of $\mathbb{F}_2^d$-GroupPoly to $\mathrm{PG}(d-1, 2)$ Triple Embedding / Simplex-Subcode Existence:** Setting $|H| = 2^d$ with unary relations $\{e\}$, $\{e, x\}$ ($\forall x \neq e$), and $4$-element unary relations $\{e, a_i, b_i, c_i\}$ unconditionally forces $(H, \cdot) \cong (\mathbb{F}_2^d, +)$ and reduces `GroupPoly` **exactly** to deciding whether a 3-uniform hypergraph $(V, E)$ on $|V|=2^d-1$ points embeds bijectively into $\mathbb{F}_2^d \setminus \{0\}$ with $a_i+b_i+c_i=0$ — equivalently, whether $K = \ker(M) \subseteq \mathbb{F}_2^V$ contains a $d$-dimensional **constant-weight-$2^{d-1}$ Simplex subcode**.
3. **SAT / Z3 Obstructions Beyond Linear Separation (`probe_pg_f2.py`, `analyze_pg_unsat.py`):** Even when $K = \ker(M)$ separates all pairs of vertices, avoids zero, has $\dim(K) \ge 2d$, and has abundant weight-$2^{d-1}$ codewords and compatible pairs (`d=3`: `2` disjoint triples, $\dim K=5$, `18` compatible pairs; `d=4`: `7` triples, $\dim K=8$, `61` weight-$8$ vectors, `816` compatible pairs), `Glucose4` proves **UNSAT**. Non-abelian $D_8$ involution commutation via $4$-element unary subgroups (`{0,2,4,6}`, `{0,2,5,7}`) is also documented.

## Two-Line Verdict

**Verdict:** Genuine 10-year open CSP meta-complexity problem (`arXiv:1604.00932v2` §8) cleanly separated from Bodirsky–Weiß's May 2026 coset-generating $\mathsf{NP}$-completeness (`2602.00778v2`) by our exact subgroup characterization ($\mathbb{H}$ admits a group polymorphism iff all $R_i \neq \emptyset$ are subgroups of $(H, \cdot)^{r_i}$), with unary $\mathbb{F}_2^d$ instances already reducing to the subtle $\mathrm{PG}(d-1,2)$ Triple Embedding / Simplex-Subcode problem where linear separation fails (`d=4, \dim K=8` UNSAT witnesses).
**Next for Pro/Attack:** Either reduce an $\mathsf{NP}$-complete problem (such as Colbourn-style PSTS embedding / hypergraph packing or involution-commutation graph in $D_8^k$/$D_{4p}$ via binary/ternary relations) to subgroup-existence, OR exploit the $n^{O(\log^2 n)}$ group isomorphism bound + subgroup-lattice / coset-space structure to test for a $\mathsf{quasiP}$ or $\mathsf{P}$ algorithm.

## Candidate Resolution (`attack-6`, `2026-11-30T05:15:50Z`)

- **Verdict:** **$\mathsf{NP}$-COMPLETE** (completely settles Chen–Larose `arXiv:1604.00932v2` / *ACM TOCT* 9(3):11, DOI `10.1145/3134757`, §8 L2150–2157, and simultaneously settles Bodirsky–Weiß `arXiv:2602.00778v2`, May 2026, §6 & §7 Open Problem 3 on abelian heaps $\mathrm{Meta}(\Sigma_{\mathrm{abheap}})$).
- **Proof:** `PROOF.md` — deterministic $O(\log N)$-space / $O(N^2)$-time reduction from Graph $3$-Colorability to unary-only structures $\mathbb{H}(G)$ of domain size $n = 2^{2k+2} \le \max(64, 16 N^2)$ with relation cardinalities in $\{1, 2, 4, 8\}$ all containing $e$:
  - Pinning $\{e\}$ and $\{e, x\}$ ($\forall x \neq e$) forces any binary group polymorphism to be an elementary abelian $2$-group $(\mathbb{Z}_2^d, +)$; adding $R_W = \{e,a,b,c\}$, vertex cosets $R_{C_u} = R_W \cup \{u_0, u_1, u_2, u_3\}$, and edge relations $R_{f,0} = \{e,u_0,v_0,m_f\}$, $R_{f,1} = \{e,u_1,v_1,p_f\}$ forces $\chi(u) = u_0 + u_1 \in \{a,b,c\}$ with $\chi(u) \neq \chi(v)$ (Soundness).
  - Conversely, any proper $3$-coloring yields an explicit injection into $\mathbb{F}_2^2 \times \mathbb{F}_{2^k} \times \mathbb{F}_{2^k}$ via the BCH-type non-collision map $u \mapsto (\alpha_u, \alpha_u^3)$ (Completeness).
  - Applies uniformly to every isomorphism-closed class $\mathcal{C} \supseteq \{\mathbb{Z}_2^d : d \ge 1\}$ with $\mathsf{NP}$-decidable table membership (all finite groups, abelian, elementary abelian $2$-groups, $2$-groups, nilpotent, metabelian, solvable), and via shifted-group equivalence ($e \in R$ for all $R$) to $\mathcal{C}$-coset-generating / abelian heap polymorphisms and their creation-metaproblems.
- **Verification:** `verify.py` (pure Python stdlib, zero floating point) -> **`PASS`** across all 4 suites (`F_{2^k}` non-collision for $k=2..6$; subgroup/shifted-heap/exponent-2 equivalences across all 12 groups of order $\le 8$; end-to-end YES reduction & polymorphism checks up to Petersen $n=1024$; independent $\mathbb{F}_2$ Gaussian-elimination raw-relation UNSAT on $K_4, W_5$, Moser spindle).
- **Step-1 Literature Check:** `notes/lit-check.md` (verified OPEN through Nov 2026 across all 43 S2 citers, Crossref, OpenCitations, Bodirsky–Weiß `2602.00778v2`, Delić–Syed `2611.14379v1`).
