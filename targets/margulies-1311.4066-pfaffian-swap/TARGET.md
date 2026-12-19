---
source: Susan Margulies and Jason Morton, "Polynomial-time Solvable #CSP Problems via Algebraic Models and Pfaffian Circuits", arXiv:1311.4066v1 (2013), Section 4 (Example 4.7 / sec_swap), Section 5 (Definition 5.1 / def_decomp_gcg), and Section 6 (Conclusion, Open Question 3)
status: reported
owner: coordinator
updated: 2026-12-18T04:55:00Z
identifiers: arXiv:1311.4066v1, Pfaffian SWAP, Pfaffian circuits, decomposable gate, heterogeneous change of basis
---

# Target: Non-Existence of a Planar Pfaffian Tensor Contraction Network Fragment Simulating `SWAP`

## Verbatim Statements (`arXiv:1311.4066v1`, `tcn_jsc.tex`)

From Section 4 (`\label{sec_swap}` / Conclusion after `thm_cnot12_br` and `ex_const`, `tcn_jsc.tex` L2296–2320, L2410–2415):

> "We observe that the construction outlined in Theorem \ref{thm_cnot12_br} is a model of \textsc{swap} *only* if the dangling edges from cogates $\cgtop$ and $\cgbot$ can be fixed to $\langle 1|$ and $\langle 0 |$, respectively. However, this partial result reduces the question of modeling \textsc{swap} **from** the more complicated question of mimicking a wire crossing as a bipartite, Pfaffian tensor contraction network fragment **to** the simplified question of assigning a constant state to a given wire... However, the primary question is whether there exists a construction that fixes edge 7 in state $|1\rangle$ such that all gates/cogates are simultaneously Pfaffian."
>
> "To conclude, we consider the problem of modeling \textsc{swap} as a Pfaffian tensor contraction network fragment under a heterogeneous change of basis to be one of the most interesting open problems in this area. Not only does overcoming the barrier of planarity for a certain class of problems have wide-spread appeal, but constructing a Pfaffian \textsc{swap} would also provide an answer to another, equally interesting mathematical question: given an arbitrary tensor that is *not* Pfaffian, is it possible to design an equivalent tensor with gates/cogates that are simultaneously Pfaffian under some heterogeneous change of basis?"

From Section 5 (`\label{sec_decomp}`, `def_decomp_gcg`, `tcn_jsc.tex` L2421–2428) and Section 6 (`Conclusion`, Open Question 3, `tcn_jsc.tex` L2734):

> "3. If a given gate/cogate is *not* Pfaffian (such as \textsc{swap}), does there exist a decomposition that is Pfaffian?"

## Formal Problem Setup

- A **planar, bipartite, Pfaffian tensor contraction network fragment** $\Gamma = (G, C, E_{\mathrm{int}} \sqcup E_{\mathrm{ext}})$ with $4$ external dangling edges $E_{\mathrm{ext}} = \{e_1, e_2, e_3, e_4\}$ ordered clockwise around the outer face (matching the planar crossing order of $\mathrm{SWAP} = |0000\rangle + |0101\rangle + |1010\rangle + |1111\rangle \in (\mathbb{C}^2)^{\otimes 4}$) consists of:
  - A finite planar bipartite graph with gates $G = \{G_1, \dots, G_a\}$ and cogates $C = \{C_1, \dots, C_b\}$, where each vertex $v$ is equipped with the planar cyclic edge ordering induced by the embedding (up to cyclic shift or orientation reversal).
  - Invertible local basis changes $A_e \in \mathrm{GL}(2,\mathbb{C})$ on each internal edge $e \in E_{\mathrm{int}}$ (applying $A_e$ to the gate endpoint and $A_e^{-1}$ in the contragradient convention of Definition 2.4 / Theorem 3.1 to the cogate endpoint) and invertible external basis changes $B_1, B_2, B_3, B_4 \in \mathrm{GL}(2,\mathbb{C})$ on $e_1, e_2, e_3, e_4$ such that every gate $G_i$ is $\alpha_i \mathrm{sPf}(\Xi_i)$ and every cogate $C_j$ is $\beta_j \mathrm{sPf}^*(\Theta_j)$ in its transformed basis.
- **Question:** Can any such planar, bipartite, Pfaffian tensor contraction network fragment $\Gamma$ contract to $(B_1 \otimes B_2 \otimes B_3 \otimes B_4)\,\mathrm{SWAP}$ (or fix the dangling wires of `CNOT12_br` in Theorem 4.4 / Example 4.5 to $\langle 1|$ and $\langle 0|$)?

## Resolution Summary (`PROOF.md`)

**Answer: NO.** No finite planar bipartite Pfaffian tensor contraction network fragment under heterogeneous invertible basis changes can simulate $\mathrm{SWAP}$ (nor fix the dangling wires of `CNOT12_br` in Theorem 4.4 / Example 4.5).

1. **Planar Pfaffian Closure Lemma (connected case):** Converting any external cogate legs to gate legs via $(B_r^{-T} \otimes B_r)(|00\rangle+|11\rangle) = \mathrm{sPf}(J_2)$ and reducing odd internal-edge counts $m_{\mathrm{int}}$ to even via an explicit 3-edge planar Pfaffian bit-flip gadget applying $X = \begin{pmatrix}0&1\\1&0\end{pmatrix}$ to leg $1$, Morton's Planar Spanning Tree Edge Order Theorem (`thm_pfaff_eval`) paired with a $4$-arity test cogate $C_{\mathrm{test}}(\Theta) = \mathrm{sPf}^*(\Theta)$ and an $\varepsilon$-regularized Pfaffian Schur complement $\Xi_{\mathrm{eff}}(\varepsilon) = \Xi_{BB} + \Xi_{BI}(D_{\mathrm{int}}+\varepsilon J_0)^{-1}\Xi_{BI}^T$ shows that the transformed boundary tensor $T_{\mathrm{contr}}$ lies in $\overline{\mathcal{P}_4} \cup (X \otimes I_2^{\otimes 3})\overline{\mathcal{P}_4}$. (For disconnected $\Gamma$, planarity on the cyclic boundary $(1,2,3,4)$ forces a non-crossing separation other than $\{\{1,3\},\{2,4\}\}$, giving matricization rank $\le 1$ across $\{1,2\}|\{3,4\}$, $\{1,4\}|\{2,3\}$, or $\{i\}|[4]\setminus\{i\}$, whereas $\mathrm{SWAP}$ has ranks $4, 4, 2$ respectively.)
2. **Explicit Degree-6 $\mathrm{GL}(2,\mathbb{C})^4$-Covariant Obstruction:** Using the classical 4-qubit invariants $H$ (deg 2), $L$ (deg 4), and $D_6$ (deg 6), the homogeneous degree-6 polynomial $F(v) = D_6(v) + 2 H(v) L(v)$ satisfies $F((B_1 \otimes B_2 \otimes B_3 \otimes B_4)v) = (\prod_{r=1}^4 \det B_r)^3 F(v)$, vanishes identically on $\overline{\mathcal{P}_4} \cup (X \otimes I_2^{\otimes 3})\overline{\mathcal{P}_4}$, and satisfies $F(\mathrm{SWAP}) = 4 \neq 0$.
3. **Dangling-Wire Corollary (Theorem 4.4 / Example 4.5):** Any 1-arity planar bipartite Pfaffian fragment contracts in its external transformed basis to $\mathbb{C}|0\rangle \cup \mathbb{C}|1\rangle$, whereas $E|1\rangle = (2i, -1/4)^T$ and $F|0\rangle = ((-1+i)/2, 1-i)^T$ both have two nonzero coordinates.

## Gate 1 Novelty Receipt (`2026-12-17T18:02:00Z`)

- **`targets/` & `RESULTS.md`:** `ls targets/ | grep -iE "margulies|pfaffian|1311\.4066|swap"` -> `0` hits; `tools/novelty_grep.py "Margulies" "1311.4066" "Pfaffian"` -> `0` hits across `targets/` and `RESULTS.md`.
- **`tools/isitsolved_watch.py query "1311.4066" "Pfaffian"`:** `0` relevant hits (`Pfaffian` returned only Cooperstein conjecture, Jacobi symbol, Schur Q-positivity, Smale's 4th, and 4D spacecraft).
- **`tools/arxiv_fetch.py query 'all:"Pfaffian circuits" OR (all:"Margulies" AND all:"Morton")'`:** Returned `2612.04427v1` (unrelated Exact Matching), `1510.01541v2` (Gesmundo–Landsberg–Morton 2015, *Tensors Masquerading as Matchgates: Relaxing Planarity Restrictions on Pfaffian Circuits*, which only proved `SWAP` is not in the orbit closure of a *single* Pfaffian gate/cogate and studied orthogonal-complement replacement of one cogate, without resolving multi-gate/multi-cogate planar Pfaffian fragments/decompositions), `1311.4066v1` (source), `1302.1932v3` (determinantal circuits), and `1101.0129v1` (Morton 2011).
- **`gh search code '"Pfaffian" "SWAP" "Margulies"'` & `gh search repos '"Pfaffian circuit" OR "Pfaffian circuits"'`:** `0` hits.
- **Web search (`google_search`, `2026-12-17T17:55Z`):** Checked `"Margulies" "Morton" "Pfaffian" "SWAP"`, `"Pfaffian" "tensor contraction network" "SWAP"`, and `"Holographic algorithms without matchgates" "SWAP"`; no prior proof settling `1311.4066` §4 / §6 Q3 for multi-vertex planar Pfaffian fragments under heterogeneous $\mathrm{GL}(2,\mathbb{C})$ basis changes was found. (Note: Cai–Lu–Xia 2010 / Cai–Fu–Guo–Williams characterize tractable *planar #CSP* constraint languages in complexity theory, which does not directly rule out heterogeneous-basis planar tensor-network decompositions of `SWAP` as formalized in `1311.4066` §4–5.)
- **Uncovered scope:** Paywalled articles or unpublished theses not indexed by Google Search, arXiv, or GitHub as of `2026-12-17T18:02Z`.
