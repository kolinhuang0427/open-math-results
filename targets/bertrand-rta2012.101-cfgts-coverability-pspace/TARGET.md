---
slug: bertrand-rta2012.101-cfgts-coverability-pspace
status: reported
owner: scout-1
updated: 2026-12-25T08:29:00Z
paper: "On the Decidability Status of Reachability and Coverability in Graph Transformation Systems"
authors: "Nathalie Bertrand, Giorgio Delzanno, Barbara König, Arnaud Sangnier, and Jan Stückrath"
venue: "RTA 2012, LIPIcs 15:101-116 (May 29, 2012); extended TR DISI-TR-11-04 (2012)"
doi: "10.4230/LIPIcs.RTA.2012.101"
license: "CC-BY-NC-ND 3.0 (pure OA; no paywalled journal extension)"
age_years: 14.6
slice: "a-f (Bertrand), harvest35"
verdict: "PSPACE-complete (general hypergraphs, unbounded arity); NP-complete for every fixed bounded arity c >= 0"
---

# Target: Exact Complexity of Coverability for Context-Free GTS (`RTA 2012`, p. 115)

## Verbatim Open Problem (`LIPIcs.RTA.2012.101`, §5 Conclusion, p. 115)

> "One unsolved problem remains: the exact complexity of coverability for context-free GTS. We currently know that the problem is in PSPACE and we have an NP-hardness proof, but the exact complexity is open."

## Definitions (`RTA 2012`, §§2, 3, 3.2, pp. 102–107)

- **Hypergraph (Def. 1):** Given finite edge labels $\Lambda$ with fixed arity $\mathrm{ar} : \Lambda \to \mathbb{N}_0$, a $\Lambda$-hypergraph is $G = (V_G, E_G, c_G, l_G^E)$ with $|c_G(e)| = \mathrm{ar}(l_G^E(e))$.
- **Subgraph ordering (p. 103):** $G \sqsubseteq_s H$ iff there exists a total, injective, label-preserving hypergraph morphism $\phi : G \to H$.
- **Rewriting step (Def. 3):** A rule is a partial morphism $r : L \rightharpoonup R$; a match $m : L \to G$ is total, injective, label-preserving; SPO rewriting removes unmatched deleted items (and dangling edges) and adds $R \setminus r(L)$ disjointly.
- **Coverability Problem (Def. 6):** Given finite $\Lambda$ (with $\mathrm{ar}$), finite rule set $\mathcal{R}$, initial graph $G_0$, and target graph $G_f$, does there exist $H$ with $G_0 \Rightarrow_{\mathcal{R}}^* H$ and $G_f \sqsubseteq_s H$?
- **Context-free GTS (Def. 7):** Every rule $r : L \rightharpoonup R$ has $L = (\{v_1,\dots,v_n\}, \{e\}, [e \mapsto v_1\cdots v_n], l_L^E)$ (single hyperedge on a duplicate-free sequence of nodes), with $r$ total and injective on $\{v_1,\dots,v_n\}$ and undefined on $e$.

## Result Summary

- **Theorem 1 (Main — General Context-Free GTS):** The coverability problem for context-free graph transformation systems (with unbounded hyperedge arity, per Defs. 1, 6, 7) is **`PSPACE`-complete**.
  - **Membership in `PSPACE`:** Self-contained backward `NPSPACE` algorithm (and Savitch's theorem) preserving potential $\Phi(H) = |E_H| + |\mathrm{iso}(H)| \le |E_{G_f}| + |V_{G_f}|$ and $|V_H| \le \Phi(G_f)\cdot\max(1, M_{\mathrm{ar}})$, handling erasing rules ($|E_R| = 0$), isolated vertices, 0-ary edges, and duplicate attachments in $R$.
  - **`PSPACE`-hardness:** Direct, self-contained polynomial-time reduction from the bounded-space halting problem for nondeterministic Turing machines $\langle M, w, 1^m \rangle$ via partial bijections in the symmetric inverse monoid $\mathcal{I}(V_0)$, using a single active $N$-ary hyperedge $E$ ($N = |Q|m + m|\Gamma|$), unary anchor edges $m_x(x)$, transition/cleanup rules that preserve duplicate-freeness of $E$ unconditionally, and a single final projection rule $r_{\mathrm{fin}}$ to an $(m+1)$-ary edge $F$.
- **Theorem 2 (Bounded-Arity Dichotomy):** Whenever the maximum edge arity $M_{\mathrm{ar}}$ of labels occurring in $G_0, G_f, \mathcal{R}$ is bounded by a fixed constant $c \in \mathbb{N}_0$, the uniform coverability problem is **`NP`-complete** (for every fixed $c \ge 0$: `NP`-hard from Set Cover for $c = 0, 1$, and from $k$-Clique with $\mathcal{R} = \emptyset$ for $c \ge 2$).

## Deduplication & Provenance Notes

- Pure OA *LIPIcs* (`CC-BY-NC-ND 3.0`), published `2012-05-29` (`10.4230/LIPIcs.RTA.2012.101`). No paywalled journal extension found (extended version is TR `DISI-TR-11-04`, 2012).
- 5-way local dedup (`find`, `INDEX.md`, `RESULTS.md`, `tools/novelty_grep.py`, `tools/isitsolved_watch.py`): 0 local duplicates.
- Exact proof verified by Python 3.9 zero-float/zero-complex/zero-div AST-audited `verify.py` (`EXIT=0`).
