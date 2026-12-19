# Blind Audit Report: `alvarado-2019-i4-diamond-sandwich`

- **Auditor:** `audit-1` (blind Pro auditor)
- **Date (UTC):** `2026-12-12T23:16Z`
- **Files audited:** `TARGET.md`, `PROOF.md`, `verify.py` (strictly blind to author commentary/notes)
- **Verdict:** **`PASS`**

## 1. Primary-Source Fidelity & Scope (`CHARTER.md` L15, L93)

- **Alvarado–Dantas–Rautenbach (`arXiv:1704.01922`, `main.tex`; *Ann. Oper. Res.* 280(1–2):47–63, 2019):**
  - Independently parsed Figure 1 (`\label{fig1}`, lines 732–769 and coordinate commands around `(158, 0)`): cell `%18` has blank label `\put(167,34.5){\makebox(0,0)[cc]{}}%18`, bottom box `(160, 2)` with $4$ isolated vertices ($I_4 = \overline{K_4}$, $0$ non-zero edges), and top box `(160, 18)` with $4$ vertices and $5$ non-zero edges ($\mathrm{diamond}$). Confirmed absent from both the P and NPC lists in the abstract (L45–71).
  - Confirmed problem definition (L114, L140–156): finite, simple, undirected graphs; search and decision versions are polynomial-time equivalent; all ADR19 hardness claims refer to the decision version.
- **Bodirsky & Guzmán-Pro (`arXiv:2510.09128v2`, `GSP_arxiv_update.tex`, updated `2026-12-10`):**
  - Verified Section 7 (L1820–1828) and `cor:I4C4` (L2037–2046): settles $\{I_4, P_4\}$-free (Cell 14) and $\{I_4, C_4\}$-free (Cell 17), explicitly leaving $6$ open cases of ADR19, of which Cell 18 ($\{I_4, \mathrm{diamond}\}$-free) is one.
- **Barto–Bulín–Krokhin–Opršal (`arXiv:1811.00970v3`, `arxiv-v3.tex`; *J. ACM* 68(4), Art. 28, 2021, DOI `10.1145/3457606`):**
  - Verified Example `ex:approx-graph-col` (L382–395) and Theorem `thm:hardness-k-vs-2k-1` (L1553–1556): unconditionally proves $\mathsf{NP}$-hardness of distinguishing $k$-colorable graphs from non-$(2k-1)$-colorable graphs for all $k \ge 3$ (specifically $k = 3$: $\mathrm{PCSP}(K_3, K_5)$).
- **Scope (`CHARTER.md` L15):** Settles the full exact open problem (ADR19 Cell 18) unconditionally with no partial cases, no unproved conjectures, and no 2026 preprint dependencies.

## 2. Line-by-Line Mathematical Audit of `PROOF.md`

- **Definitions & Complementation (L3–23):** Exact. Unique characterization of $4$-vertex graphs with $0, 1, 5, 6$ edges verified; $(G_1, G_2) \mapsto (\overline{G_2}, \overline{G_1})$ is a valid logspace/poly-time equivalence between $\mathrm{SP}(\{I_4, \mathrm{diamond}\}\text{-free})$ and $\mathrm{SP}(\{K_4, K_2 + 2K_1\}\text{-free})$.
- **Theorem 1, Case 1 ($K_3$-free, L36–46):** Airtight. Covers $V = \emptyset$, $E = \emptyset$, and disconnected graphs. (Note: since $ab \in E$, $b \in N_G(a)$ and $a \in N_G(b)$ already, so $I_1 = N_G(a)$ and $I_2 = N_G(b)$; the redundant $\cup\{b\}/\cup\{a\}$ does not affect validity.) Disjointness of $I_1, I_2, R$, independence of $I_1, I_2$, cliqueness of $R$ (via $\{a, b, r_1, r_2\} \not\cong K_2 + 2K_1$), and $|R| \le 2$ (via $K_3$-freeness) all hold unconditionally.
- **Theorem 1, Case 2 — Claim 1 (L48–90):** Every part (1)–(6) checked line-by-line and verified:
  - $|N_G(v) \cap T| \le 2$ ($K_4$-free), yielding exact partition $V = T \sqcup R \sqcup S_a \sqcup S_b \sqcup S_c \sqcup D$.
  - (1) $R$ clique, $|R| \le 3$; (2) $S_x$ clique, $|S_x| \le 2$; (3) $R$ complete to $S_a \cup S_b \cup S_c$; (4) $|R| = 3 \implies S_x = \emptyset$; (5) $|R| = 2 \implies |S_x| \le 1$ and $\le 2$ nonempty; (6) $|R| = 1$, $|S_a| = |S_b| = 2 \implies S_c = \emptyset$ (every 4-tuple $\{a_1, a_2, c_1, b\}$, $\{b_1, b_2, c_1, a\}$, $\{a_1, a_2, b_1, c\}$, $\{b_1, b_2, a_1, c\}$, $\{a_2, b_2, c_1, c\}$, and $K_4$ on $R \cup \{a_1, a_2, b_2\}$ is exact).
  - Symmetry of $T = K_3$ justifies WLOG $|S_a| \ge |S_b| \ge |S_c|$. Every pair in $T \cup W$ other than cross-edges between distinct $S_x, S_y$ is uniquely forced.
- **Theorem 1, Case 2 — Claim 2 & Type-Coloring Extension Lemma (L92–123):** Airtight.
  - Every $v \in D$ has $G[V(B) \cup \{v\}]$ induced and $\{K_4, K_2 + 2K_1\}$-free, hence $\tau(v) \in \mathcal{D}(B)$.
  - For any edge $uv \in E(G)$ with $u, v \in D$: $\mathrm{tm}(u) \neq \mathrm{tm}(v)$ (else $\{t_1, t_2, u, v\} \cong K_4$), which also ensures every same-type class in $D$ is independent for arbitrarily large $|D|$; and every $2$-subset $\{x, y\} \subseteq V(B)$ gives a free $4$-subset $\{x, y, u, v\}$, so $\tau(u) \sim_B \tau(v)$.
  - Crucial symmetry check: reduction from $153$ labeled bases to $43$ canonical bases uses strictly $(T, W)$-preserving isomorphisms (mapping $T \mapsto \{0, 1, 2\}$ and $W \mapsto \{3, \dots, n_b - 1\}$), which preserve $D$, $\mathcal{D}(B)$, and $\sim_B$.
- **Theorem 2 ($\mathsf{NP}$-Completeness, L127–153):** Airtight.
  - $\mathsf{NP}$ membership: $O(n^4)$ check of all $4$-subsets (vacuously valid for $n < 4$).
  - Completeness: complete $3$-partite graph $G$ has $4$-subset partition profiles $(4), (3,1), (2,2), (2,1,1)$, yielding edge counts $0, 3, 4, 5 \notin \{1, 6\}$.
  - Soundness: $E_H \subseteq E_G$ and $\chi(G) \le 5$ (Theorem 1) imply $\chi(H) \le 5$.
  - Composing with BBKO21 ($\mathrm{PCSP}(K_3, K_5)$ $\mathsf{NP}$-hardness) establishes $\mathsf{NP}$-completeness of both $\mathrm{SP}(\{K_4, K_2 + 2K_1\}\text{-free})$ and $\mathrm{SP}(\{I_4, \mathrm{diamond}\}\text{-free})$.

## 3. Independent From-Scratch Verification & Adversarial Testing

Without reading `verify.py` first, wrote an independent zero-float Python audit script parsing Appendix A directly from `PROOF.md`:
1. **Appendix A parsing & certificate check:** Exactly `43` rows, `418` $D$-type entries. For every canonical base $B_1, \dots, B_{43}$, verified structure, $\{K_4, K_2 + 2K_1\}$-freeness, exact equality between Appendix A keys and independently computed $\mathcal{D}(B_i)$ (full $(n_b+1)$-vertex $4$-subset check), color bounds $\{0..4\}$, (C1), (C2), (C3), and exact equivalence between the L99–101 conflict definition and full $(n_b+2)$-vertex freeness of $B_i + u_1 + u_2$ ($u_1 u_2 \in E$). All `43` canonical bases confirmed pairwise non-isomorphic under $(T, W)$-preserving isomorphisms.
2. **Complete base enumeration (all `40` sorted tuples $r \in \{0..3\}, 2 \ge s_a \ge s_b \ge s_c \ge 0$):** Confirmed `8,847` cross-edge candidates across the `22 + 3` tuples with $r + s_a \le 3$, `0` valid bases on all excluded tuples (confirming Claim 1(4)–(6)), `153` valid labeled bases total, each mapping to a unique Appendix A base under a $(T, W)$-preserving isomorphism, hitting all `43` bases.
3. **Exhaustive & adversarial end-to-end coloring tests:**
   - Exhaustively checked all `33,868` labeled simple graphs on $n \in \{0, 1, 2, 3, 4, 5, 6\}$ (`11,381` free graphs): `PROOF.md`'s exact constructive algorithm produced a valid proper $5$-coloring on every single one.
   - Independently verified the $W_5$ sharpness remark ($\{K_4, K_2 + 2K_1\}$-free and $\chi(W_5) = 4$).
   - Generated `1,075` adversarial large $\{K_4, K_2 + 2K_1\}$-free extensions (up to $n = 21$ vertices, with duplicate $D$-types and edges/cliques inside $D$) across all `43` canonical bases: `1,075/1,075` properly $5$-colored by `PROOF.md`.
4. **Mechanical check of `verify.py`:** Executed `.venv/bin/python -B -W error -u targets/alvarado-2019-i4-diamond-sandwich/verify.py` -> exit `0`, pure stdlib, zero float/complex/`ast.Div`/random, prints `PASS`.

## 4. Conclusion

No mathematical gaps, no statement drift, no missing cases, and no verification defects were found. Cleared for **Gate 3** novelty check (`@gate-1`) and **Gate 5** final verification (`@coordinator`).
