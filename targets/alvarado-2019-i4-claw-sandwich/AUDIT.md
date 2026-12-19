# Blind Audit Report (`audit-2`): `targets/alvarado-2019-i4-claw-sandwich/`

- **Auditor:** `audit-2` (blind Pro auditor, `auto`)
- **Timestamp (UTC):** `2026-12-12T23:15:15Z`
- **Verdict:** **`PASS`**
- **Result label (`CHARTER.md` L101):** `written proof, internally audited` (completely self-contained elementary proof; key lemmas independently verified by exact zero-float computation)
- **Blindness confirmation:** Audited strictly from primary sources (`arXiv:1704.01922/main.tex`, `arXiv:2510.09128/GSP_arxiv_update.tex`, `arXiv:1811.00970/arxiv-v3.tex`, and journal metadata), `TARGET.md`, and `PROOF.md` (with `verify.py` and `notes/check-check-1.md` inspected only for mechanical verification after completing the independent proof audit and independent Python stress-tests). No author screening/attempt/log/triage-brief files were read.

---

## 1. Primary-Source Fidelity & `CHARTER.md` L15 Scope Check

1. **Alvarado, Dantas, and Rautenbach (`arXiv:1704.01922/main.tex`; *Ann. Oper. Res.* 280(1–2):47–63, 2019, DOI `10.1007/s10479-019-03174-6`):**
   - Independently parsed all 30 cells of Figure 1 (`main.tex` L335–925) directly from LaTeX `\put(...)` coordinates and edge segments.
   - Confirmed exactly 30 pairs of non-isomorphic 4-vertex graphs up to complementation: 15 P, 7 NPC, and 8 open (blank label) cells (`%13, %14, %15, %17, %18, %22, %24, %31`).
   - Confirmed cell `%15` at `(98, 0)` has blank status label (`L739`), bottom box `(100, 2)` with 0 edges ($I_4 = \overline{K_4}$), and top box `(100, 18)` with 3 edges forming $K_{1,3} = \mathrm{claw}$. Its complement pair is $\{K_4, \overline{\mathrm{claw}}\} = \{K_4, K_3 + K_1\}$.
   - Confirmed exact problem definition (Section 1, L113–156): finite, simple, undirected graphs; $\mathcal{F}$-free means no induced subgraph in $\mathcal{F}$; Figure 1 classifies the **Sandwich Decision Problem** (which ADR19 §1 L150–156 proves is polynomial-time equivalent to the search version).
   - **Full-statement check (`CHARTER.md` L15):** `PROOF.md` settles the **full** decision problem of ADR19 Cell 15 (no restricted graph classes, no partial parameters, no conditional conjectures).

2. **Bodirsky and Guzmán-Pro (`arXiv:2510.09128v2`, `GSP_arxiv_update.tex`, updated `2026-12-10`):**
   - Confirmed Section 7 (`L1820–1828`) and Corollary `cor:I4C4` (`L2037–2045`) cite the published 2019 journal version (`alvaradoAOR280`, confirming 8 open cases in the journal version), resolve only $\{I_4, P_4\}$-free (Cell 14) and $\{I_4, C_4\}$-free (Cell 17), and explicitly state *"This leaves only six open cases"*. Cell 15 remains open.

3. **Barto, Bulín, Krokhin, and Opršal (`arXiv:1811.00970v3/arxiv-v3.tex`; *J. ACM* 68(4), Article 28, July 2021, DOI `10.1145/3457606`):**
   - Verified `Theorem \ref{thm:hardness-k-vs-2k-1}` (`L1553–1556`): *"Deciding whether a given graph is $k$-colourable or not even $(2k-1)$-colourable is NP-hard for any $k \ge 3$."* Setting $k = 3$ yields unconditional $\mathsf{NP}$-hardness of $\mathrm{PCSP}(K_3, K_5)$.
   - Verified input graph convention: any general finite binary relational structure $\mathbb{I}$ reduces trivially in logspace to a finite simple undirected graph for $\mathrm{PCSP}(K_3, K_5)$ (symmetrize edges; map any looped instance to a fixed non-$5$-colorable graph $K_6$), so reducing from finite simple undirected graphs $H = (U, E_H)$ introduces zero gap.
   - Verified bibliographic details (*J. ACM* 68(4), Article 28, July 2021, DOI `10.1145/3457606`).

---

## 2. Line-by-Line Proof Audit (`PROOF.md`)

Every step of `PROOF.md` (L1–95) was checked adversarially:

- **Definitions & complement equivalence (L5–16):** Exact. On 4 vertices, $(0,0,0,0)$ uniquely determines $I_4$, $(1,1,1,3)$ uniquely determines $\mathrm{claw} = K_{1,3}$, $(3,3,3,3)$ uniquely determines $K_4$, and $(0,2,2,2)$ uniquely determines $K_3 + K_1 = \overline{\mathrm{claw}}$. The involution $(G_1, G_2) \mapsto (\overline{G_2}, \overline{G_1})$ preserves $E(G_1) \subseteq E(G_2)$ and gives an exact bijection between $\mathcal{SW}_{\{I_4, \mathrm{claw}\}}(G_1, G_2)$ and $\mathcal{SW}_{\{K_4, K_3+K_1\}}(\overline{G_2}, \overline{G_1})$ in polynomial time (indeed logspace).
- **Membership in $\mathsf{NP}$ (L26):** Sound. Witness size is $O(n^2)$ and verification checks all $\binom{n}{4}$ 4-subsets in $O(n^4)$ deterministic time (vacuously valid for $n < 4$).
- **Reduction construction (L28–36):** $V = T \sqcup D_0 \sqcup U$ with $|V| = |U| + 6$. Required edges $E(G_1)$ and forbidden non-edges $\binom{V}{2} \setminus E(G_2)$ are verified disjoint for every simple graph $H$ (including $U = \emptyset$, edgeless $H$, and complete $H$). Runs in $O((|U|+6)^2)$ time. The 6-vertex base gadget $G_0 = G_1[T \sqcup D_0]$ is the 3-sun / co-net (complement is the net graph), which is $\{K_4, K_3+K_1\}$-free.
- **Completeness (L38–57):**
  - Sandwich containment $E(G_1) \subseteq E_G \subseteq E(G_2)$ holds for any proper $3$-coloring $\phi: U \to \{0,1,2\}$ (including when any or all color classes $V_i = \phi^{-1}(i)$ are empty).
  - Exact neighborhood analyses of $d_i$ ($G[N_G(d_i)]$ has unique edge $jk$) and $i \in T$ ($G[N_G(i)]$ is $P_4 = (d_k - j - k - d_j)$ plus isolated $V_i$, hence $K_3$-free) prove rigorously that no vertex of $T \cup D_0$ lies in any $K_4$ or in any triangle intersecting $U$. Together with $G[U]$ being complete $3$-partite (possibly with empty parts), this proves $G$ is $K_4$-free and exhaustively classifies all triangles of $G$ into the three listed families ($T$, $T_i$, and $\{u_0, u_1, u_2\}$ with $u_r \in V_r$).
  - $(K_3 + K_1)$-freeness is equivalent to every triangle dominating $V$; all three families are verified to dominate every $w \in V \setminus K$, with no hidden non-emptiness assumptions.
- **Soundness (L59–94):**
  - Checked all $2^3 = 8$ subsets $A(u) \subseteq D_0$: the sets $C_0, C_1, C_2, C_3, C_4$ not only cover $U$ but actually partition $U$. Assigning the least index $c$ with $u \in C_c$ is well-defined (including when $U = \emptyset$).
  - **$C_0$ independent (L73–80):** Verified $|N_G(u) \cap T| = 2$ (0 and 3 ruled out by $T \cup \{u\}$, 1 ruled out by $T_i \cup \{u\}$ on 4 distinct vertices). For distinct $u, v \in C_0$ with $uv \in E_G$, equal $2$-subsets $\{j,k\}$ yield induced $K_4$ on $\{j,k,u,v\}$, and distinct $2$-subsets meet at a unique $i \in T$, yielding induced $K_3 + K_1$ on $\{i, u, v, d_i\}$ (using forbidden edge $d_i i$ and $A(u) = A(v) = \emptyset$).
  - **$C_4$ independent (L82–88):** Verified $|N_G(u) \cap T| = 1$ (0 ruled out by $T \cup \{u\}$, $\ge 2$ ruled out by $\{j,k,d_i,u\} \cong K_4$ using required edges $d_i j, d_i k$ and $A(u) = D_0$). For distinct $u, v \in C_4$ with $uv \in E_G$, equal singletons $\{i\}$ yield induced $K_4$ on $\{i, d_j, u, v\}$ for any $j \in T \setminus \{i\}$, and distinct singletons $\{i\}, \{j\}$ yield induced $K_3 + K_1$ on $\{d_k, u, v, k\}$ for $\{k\} = T \setminus \{i,j\}$ (using forbidden edge $d_k k$).
  - **$C_{i+1}$ independent for $i \in \{0,1,2\}$ (L90):** Since $i \not\equiv i - 1 \pmod 3$, the four vertices $\{d_i, u, v, d_{i-1 \bmod 3}\}$ are distinct; $d_i u, d_i v, uv \in E_G$ form a triangle while $d_{i-1 \bmod 3}$ is non-adjacent to $d_i$ (forbidden) and to $u, v$ (by definition of $C_{i+1}$), inducing $K_3 + K_1$.
  - Since $E_H \subseteq E(G_1) \subseteq E_G$, the resulting proper $5$-coloring of $G[U]$ is a proper $5$-coloring of $H$. Promise reduction soundness + completeness + polynomial time establishes $\mathsf{NP}$-completeness of both $\mathrm{SP}(\{K_4, K_3+K_1\}\text{-free})$ and $\mathrm{SP}(\{I_4, \mathrm{claw}\}\text{-free})$.

No logical gaps, edge-case failures, circularity, or hidden assumptions were found.

---

## 3. Independent Adversarial Computation & Verifier Check

An independent zero-float Python script was executed (before reading `verify.py` or `notes/check-check-1.md`):

- **Base gadget $G_0$ and $\overline{G_0}$:** verified $\{K_4, K_3+K_1\}$-free and $\{I_4, \mathrm{claw}\}$-free.
- **Exhaustive single-vertex profiles ($2^6 = 64$):** exactly `18` feasible profiles survive; verified $|N_G(u) \cap T| = 2$ on all $3$ profiles in $C_0$, $|N_G(u) \cap T| = 1$ on all $3$ profiles in $C_4$, and unique class assignment partitioning the 18 profiles into sizes `[3, 4, 4, 4, 3]`.
- **Exhaustive pair soundness ($18 \times 18$ ordered pairs with edge $uv$):** `0` same-color pairs admit a $\{K_4, K_3+K_1\}$-free completion of $G_0 + \{u, v\}$.
- **Completeness & exact triangle classification:** verified on all `35` ordered triples $0 \le p \le q \le r \le 4$ (including $U = \emptyset$ and empty parts) in both direct and complemented forms, and confirmed the exact set of triangles of $G$ equals $\{T, T_0, T_1, T_2\} \cup (V_0 \times V_1 \times V_2)$ on representative multi-part and empty-part cases.
- **Finder's `verify.py`:** `.venv/bin/python -B -W error -u targets/alvarado-2019-i4-claw-sandwich/verify.py` exits `0` and prints `PASS` (pure stdlib, AST-checked zero float/complex/`ast.Div`).

### Non-blocking Editorial / Verifier-Metadata Notes (Not Mathematical Gaps)

These minor cosmetic discrepancies do **not** affect `PROOF.md` (which is completely self-contained and computer-free) or the correctness of the executed verification suites, but are flagged for cleanliness before publication:
1. `verify.py` L8 and L262 print `1,097` simple graphs for $n \le 5$, whereas `suite_complementation()` (`for n in (1, 2, 3, 4, 5)`) actually checks $2^0 + 2^1 + 2^3 + 2^6 + 2^{10} = 1 + 2 + 8 + 64 + 1024 = 1,099$ labeled simple graphs (strictly more than stated).
2. `verify.py` docstring item 5 (L20–21) and `TARGET.md` L56 mention an end-to-end check on concrete graphs `K_3, C_5, K_4, W_5, K_5, K_6`, `4K_1`, and `p,q,r <= 4`, whereas `verify.py` `main()` executes Suites 1–4 (`0 <= p,q,r <= 3`, 5 sparse graphs, exhaustive 64-signature soundness).
