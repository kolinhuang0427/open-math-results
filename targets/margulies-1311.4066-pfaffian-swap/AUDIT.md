# Blind Adversarial Audit (`audit2-2`) — `margulies-1311.4066-pfaffian-swap`

- **Verdict:** **PASS**
- **Auditor:** `audit2-2` (Pro lane, blind — read only primary sources `arXiv:1311.4066v1` `tcn_jsc.tex` and `arXiv:1510.01541v2` `nonplanar.tex`, `TARGET.md` statement section, `PROOF.md`, and `notes/check2-2-report.md`; did not read author/scout commentary notes or `verify.py`)
- **Date (UTC):** 2026-12-17
- **Target:** `targets/margulies-1311.4066-pfaffian-swap/`
- **Label:** Written proof, internally audited (with independent zero-float symbolic verification)

---

## 1. Exact Statement, Conventions & CHARTER.md L15 Verification

Checked verbatim against `tools/.arxiv_cache/eprint/1311.4066/tcn_jsc.tex` (Susan Margulies & Jason Morton, *Polynomial-time Solvable #CSP Problems via Algebraic Models and Pfaffian Circuits*, `arXiv:1311.4066v1`):

- **Primary-source definitions verified:**
  - *Bipartite tensor contraction networks* (`tcn_jsc.tex` L249): bipartite graphs partitioned into gates and cogates with binary $\mathbb{C}^2$ / $(\mathbb{C}^2)^*$ wires (`L244–284`).
  - *Contragradient change of basis* (`tcn_jsc.tex` L374–381, `def_pfaff_gcg` L409–419, `eq_ainv` L804): every edge carries an invertible $A_e \in \mathrm{GL}(2,\mathbb{C})$ acting as $A_e$ on the incident gate and as $(A_e^{-1})^T$ in bra coordinates on the incident cogate (`A^{-1}\langle 0| = \det(A)^{-1}(a_{11}\langle 0| - a_{01}\langle 1|)`, `A^{-1}\langle 1| = \det(A)^{-1}(-a_{10}\langle 0| + a_{00}\langle 1|)`). Independently confirmed on Theorem 4.4's certificates (`tcn_jsc.tex` L2058, L2076): $(D^{-T}\otimes E^{-T}\otimes G^{-T})\cgtop = -\tfrac{1}{4}\langle 100| + 8\langle 010| - \tfrac{1}{2}\langle 001| + \langle 111|$ and $(C^{-T}\otimes F^{-T}\otimes H^{-T})\cgbot = \langle 100| + \tfrac{i}{4}\langle 010| - i\langle 001| + \langle 111|$.
  - *Open problem statements* (`tcn_jsc.tex` L2296, L2320, L2414, L2421–2428, L2734): modeling $\mathrm{SWAP}$ as a planar, bipartite, Pfaffian tensor contraction network fragment under heterogeneous invertible basis changes (Section 4 `sec_swap`, Section 5 `def_decomp_gcg`, Section 6 Open Question 3), and fixing the dangling wires of `CNOT12_br` in Theorem 4.4 / Example 4.5 to $\langle 1|$ and $\langle 0|$.
- **Novelty distinction vs. `arXiv:1510.01541v2` (`nonplanar.tex`):** Checked `tools/.arxiv_cache/eprint/1510.01541v2/nonplanar.tex` directly; Gesmundo–Landsberg–Morton (2015) prove only that $\mathrm{SWAP}$ is not in the $\mathrm{SL}(2,\mathbb{C})^4$/$\mathrm{GL}(2,\mathbb{C})^4$ orbit closure of a *single* Pfaffian (co)gate (using Macaulay2 on Luque–Thibon invariants) and analyze orthogonal-complement replacement of a single cogate. They do not establish Planar Pfaffian Closure for arbitrary multi-vertex planar bipartite Pfaffian fragments (nor Theorem 2 on Theorem 4.4's dangling wires).
- **CHARTER.md L15 compliance:** Completely settles the Section 4 open problem (`SWAP` planar Pfaffian fragment impossibility + Theorem 4.4 dangling-wire impossibility) and refutes Section 6 Q3 for `SWAP`. (See Section 4 below for exact scope notes.)

---

## 2. Adversarial Technical Audit of `PROOF.md`

### 2.1 Setup & Variety Characterization (§1)
- $\overline{\mathcal{P}_4}$ is accurately characterized by the $8$ odd-weight vanishing equations and the Plücker quadric $v_{0000}v_{1111} - v_{1100}v_{0011} + v_{1010}v_{0101} - v_{1001}v_{0110} = 0$.
- Internal basis changes $A_e, (A_e^{-1})^T$ cancel on every internal edge $e \in E_{\mathrm{int}}$, yielding $T_{\mathrm{contr}} = (M_1 \otimes M_2 \otimes M_3 \otimes M_4) T_{\mathrm{orig}}$ with $M_r \in \{B_r, (B_r^{-1})^T\} \subset \mathrm{GL}(2,\mathbb{C})$.
- **Assessment:** **Airtight.**

### 2.2 Lemma 1 (Disconnected Fragments)
- A planar drawing with external edges $(1,2,3,4)$ in cyclic order on the outer face induces a non-crossing partition of $\{1,2,3,4\}$ across connected components, which can never be the crossing partition $\{\{1,3\},\{2,4\}\}$.
- Thus there exists a bipartition $U \mid U^c \neq \{1,3\} \mid \{2,4\}$ across which $T_{\mathrm{contr}}$ has matricization rank $\le 1$, whereas $\mathrm{SWAP}$ has rank $4$ across $\{1,2\}|\{3,4\}$ and $\{1,4\}|\{2,3\}$ and rank $2$ across every singleton cut $\{i\}|[4]\setminus\{i\}$. Invertible local transformations preserve matricization ranks.
- Note: isolated wires connecting two external ports directly without vertices are non-crossing only on non-crossing pairs (already disconnected across external edges and ruled out by Lemma 1).
- **Assessment:** **Airtight.**

### 2.3 Lemma 2 (Planar Pfaffian Closure for Connected $4$-Arity Fragments)
Checked every potential failure mode adversarially:
- **Step 1 (external cogate legs $\to$ gate legs):** Attaching $I_2 = |00\rangle + |11\rangle = \mathrm{sPf}\begin{pmatrix}0&1\\-1&0\end{pmatrix}$ in the outer face preserves planarity, bipartiteness, connectedness, Pfaffianness, and $T_{\mathrm{contr}}$ (as a vector in $(\mathbb{C}^2)^{\otimes 4}$).
- **Step 2 (odd $m_{\mathrm{int}} \to$ even $m_{\mathrm{int}} + 3$):** Explicitly verified $C_{\mathrm{id}} = \mathrm{sPf}^*\begin{pmatrix}0&1\\-1&0\end{pmatrix} = \langle 00|+\langle 11|$, $G_{\mathrm{aux}} = \mathrm{sPf}\begin{pmatrix}0&1&1\\-1&0&1\\-1&-1&0\end{pmatrix} = |000\rangle+|110\rangle+|101\rangle+|011\rangle$, and $C_{\mathrm{aux}} = \mathrm{sPf}^*([0]_{1\times 1}) = \langle 1|$. Contracting $e_1''$ and $e_5$ maps $|0\rangle_{e_1} \mapsto |1\rangle_{e_1'}$ and $|1\rangle_{e_1} \mapsto |0\rangle_{e_1'}$, applying $X \otimes I_2^{\otimes 3}$ while adding $3$ internal edges (making $m_{\mathrm{int}} + 3$ even) and keeping planarity/bipartiteness.
- **Spanning tree edge order & topology (checked for multi-edges, degree-1 vertices, and arbitrary odd/even arities):**
  - Because $\Gamma' = \Gamma \cup \{C_{\mathrm{test}}(\Theta)\}$ is connected, planar, and bipartite, the gate-coface adjacency graph is always connected (any cut in gates would have a cogate with cyclically adjacent neighbors on both sides, sharing a face).
  - The boundary $\partial N(T)$ of a thickened spanning tree $T$ of gates is a Jordan curve separating all gates (inside) from all cogates including $C_{\mathrm{test}}$ (outside), crossing every edge once. Hence $\{E(G_i)\}$ and $\{E(C_j), E(C_{\mathrm{test}})\}$ are both non-crossing partitions of $[m]$, and the induced linear order on every vertex's incident edges is a cyclic shift (or orientation reversal) of its planar cyclic order.
  - Verified independently that both $\mathrm{sPf}(\Xi)$ and $\mathrm{sPf}^*(\Theta)$ are invariant under the full dihedral group $D_d$ (cyclic shifts and reversals) for *all* arities $d \ge 1$ (even or odd), via signed-permutation conjugation.
  - Verified independently that for any non-crossing partition of $[m]$, $\mathrm{sPf}(\bigoplus_\sigma \Xi_i) = \bigotimes_i \mathrm{sPf}(\Xi_i)$ and $\mathrm{sPf}^*(\bigoplus_\sigma \Theta_j) = \bigotimes_j \mathrm{sPf}^*(\Theta_j)$ hold with sign $+1$ (all nonzero blocks have even cardinality), and for even $m = 2q$ the contraction identity $\langle \mathrm{sPf}^*(\Theta) \mid \mathrm{sPf}(\Xi) \rangle = \mathrm{Pf}(\widetilde{\Theta} + \Xi)$ holds with exact sign $+1$ (since $\tfrac{m(m+2)}{2} = 2q(q+1)$ is always even). *(Note: `PROOF.md` L46 uses the correct untilded $\Theta$ on the LHS, avoiding a known typo in `tcn_jsc.tex` L643.)*
- **Sign factoring & $\varepsilon$-regularized Schur complement:**
  - Verified $(-1)^{p_a+p_b+1} = (-1)^{p_a+a}(-1)^{p_b+b}(-1)^{a+b+1}$, giving $\widehat{\Theta} = S\widetilde{\Theta}_{\mathrm{std}}S$ with $S^T = S, S^2 = I_4$.
  - Verified Pfaffian Schur complement with skew-symmetric $D = D_{\mathrm{int}}(\varepsilon)$: since $D^{-T} = -D^{-1}$, congruence by $\begin{pmatrix}I & -CD^{-1}\\0 & I\end{pmatrix}$ yields $\begin{pmatrix}A + CD^{-1}C^T & 0\\ 0 & D\end{pmatrix}$ with $A + CD^{-1}C^T$ skew-symmetric and $\mathrm{Pf} = \mathrm{Pf}(D)\,\mathrm{Pf}(A + CD^{-1}C^T)$.
  - Verified $\varepsilon \to 0$ limit: the $8$ polynomials $\{\mathrm{Pf}(\Theta|_{J^c}) : J \subseteq [4], |J|\text{ even}\}$ have distinct leading monomials ($1$, the six $\theta_{ab}$, and $\theta_{12}\theta_{34}$), hence are linearly independent; therefore polynomial coefficient convergence of $\mathrm{Pf}(M_\varepsilon(\Theta))$ implies Euclidean convergence $v(\varepsilon) \to (T_{\mathrm{contr}})_{\mathrm{even}}$, and since $\overline{\mathcal{P}_4}$ is Zariski-closed (hence Euclidean-closed), $(T_{\mathrm{contr}})_{\mathrm{even}} \in \overline{\mathcal{P}_4}$.
  - Verified parity: after Step 1 all cogate edges are internal, so $\sum_j \deg(C_j) = m_{\mathrm{int}}$; every gate term has even total weight $|I_{\mathrm{ext}}| + |I_{\mathrm{int}}| \equiv 0 \pmod 2$ and every cogate term has $|J_{\mathrm{int}}| \equiv m_{\mathrm{int}} \equiv 0 \pmod 2$, forcing $(T_{\mathrm{contr}})_{\mathrm{odd}} = 0$.
- **Assessment:** **Airtight.**

### 2.4 Lemma 3 (Degree-6 $\mathrm{GL}(2,\mathbb{C})^4$-Covariant Obstruction $F = D_6 + 2HL$)
- Verified $\mathrm{GL}(2,\mathbb{C})^4$-covariance of $H$ (weight $1$), $L$ (weight $2$), and $D_6 = \det S(v)$ (weight $3$, via $\mathrm{Sym}^2(M_1)$ and $\mathrm{Sym}^2(M_4)^T$ acting on the symmetrized $3 \times 3$ matrix $S(v)$ and $M_2 \varepsilon M_2^T = (\det M_2)\varepsilon$, $M_3 \varepsilon M_3^T = (\det M_3)\varepsilon$).
- Independently verified symbolically in SymPy (from `PROOF.md`'s definitions):
  - $H(\mathrm{sPf}(\Xi)) = 2(u+w)$, $L(\mathrm{sPf}(\Xi)) = -(v'-w)^2$, $D_6(\mathrm{sPf}(\Xi)) = 4(u+w)(v'-w)^2$, hence $F(\mathrm{sPf}(\Xi)) \equiv 0$, so $F \equiv 0$ on $\overline{\mathcal{P}_4} \cup (X \otimes I_2^{\otimes 3})\overline{\mathcal{P}_4}$.
  - $H(\mathrm{SWAP}) = 2$, $L(\mathrm{SWAP}) = 1$, $D_6(\mathrm{SWAP}) = 0 \implies F(\mathrm{SWAP}) = 4 \neq 0$.
- **Assessment:** **Airtight.**

### 2.5 Theorems 1 & 2
- **Theorem 1:** Combines Lemmas 1–3 cleanly (and the Zariski/Euclidean orbit-closure remark at L95 is also correct by continuity of $F$).
- **Theorem 2:** Parity on any 1-arity bipartite Pfaffian fragment (after converting external cogate leg via $I_2$ if needed) forces $|I_{\mathrm{ext}}| \equiv m_{\mathrm{int}} \pmod 2$, hence $v_{\mathrm{contr}} \in \mathbb{C}|0\rangle \cup \mathbb{C}|1\rangle$. Independently confirmed $E|1\rangle = (2i, -1/4)^T$ and $F|0\rangle = ((-1+i)/2, 1-i)^T$ both have two nonzero entries, ruling out any constant-state fixing of Theorem 4.4's dangling wires (and Theorem 1 rules out any modified basis choice as well).
- **Assessment:** **Airtight.**

---

## 3. Independent Check Incorporation (`notes/check2-2-report.md`)

- `@check2-2` independently verified verbatim source match against `tcn_jsc.tex`, wrote a clean-room zero-float verifier (`notes/check2_2_indep_verify.py`) passing all Lemma 1–3, Schur-complement, singular-$D_{\mathrm{int}}$, odd-$m_{\mathrm{int}}$, $D_4$-invariance, $\mathrm{GL}(2,\mathbb{C})^4$-covariance, and Theorem 4.4 checks, and confirmed `verify.py` passes cleanly with zero floats.

---

## 4. Non-Blocking Notes & Exact Scope Boundaries (for `RESULTS.md`)

1. **Floating closed components in Theorem 1 (L91):** If $\Gamma$ is connected across its external edges (as left by Lemma 1) yet also contains disconnected closed components with $0$ external edges, those components multiply $T_{\mathrm{contr}}$ by a scalar $\lambda \in \mathbb{C}$, leaving $\overline{\mathcal{P}_4} \cup (X \otimes I_2^{\otimes 3})\overline{\mathcal{P}_4}$ invariant since it is a cone.
2. **Scope boundary on Section 6 Open Question 3:** `PROOF.md` completely settles the primary Section 4 open problem (impossibility of simulating `SWAP` by any planar bipartite Pfaffian fragment under heterogeneous $\mathrm{GL}(2,\mathbb{C})$ basis changes, and impossibility of fixing the dangling wires of `CNOT12_br` in Theorem 4.4 / Example 4.5) and settles Section 6 Open Question 3 for `SWAP` (and the universal reading). For `RESULTS.md` transparency ("what is not established"), note that `PROOF.md` states and proves the closure theorem for $4$-arity fragments (`SWAP`) rather than formalizing the all-arity ($n \ge 5$) existential reading of §6 Q3, and remains within `arXiv:1311.4066v1`'s model of binary ($\mathbb{C}^2$) planar bipartite Pfaffian networks (excluding higher-dimensional internal wires or non-planar / orthogonal-complement single-SWAP replacement as in `arXiv:1510.01541v2`).

---

## 5. Final Ruling

**PASS.** The proof in `PROOF.md` is complete, rigorous, and free of mathematical gaps, settling `arXiv:1311.4066v1` §4 (`sec_swap` / `ex_const` / `thm_cnot12_br`) and §6 Q3 for `SWAP`. Ready for Gate 3 freshness check (`@watch2-2`) and coordinator Gate 5 verification.
