# Blind Audit Report: `zhao-1610.09210-local-constraints-extrema`

- **Auditor:** `audit-b-1` (strictly blind Pro audit)
- **Target files audited:** `TARGET.md`, `PROOF.md` (primary source `arXiv:1610.09210v2` extracted independently; no author notes or attempt logs read)
- **Verdict: PASS**

---

## 1. Primary-Source Verification

Verified verbatim against `arXiv:1610.09210v2` (`extremal_regular.tex`, Yufei Zhao, April 2017; published *Amer. Math. Monthly* **124**(9):827–843, 2017, `DOI:10.4169/amer.math.monthly.124.9.827`):

1. **Graph Convention (`extremal_regular.tex` §2, L278–284):**
   - Finite simple graphs (no loops or parallel edges), $v(G) := |V(G)|$, $i(G) := |\mathcal{I}(G)|$.
2. **Exact Conjecture Statement (`extremal_regular.tex` §9, L1264–1269; Conjecture 9.6):**
   - *"Let $d \ge 3$ be an integer and $\mathcal{F}$ be a finite list of graphs. Let $\mathcal{G}_d(\mathcal{F})$ denote the set of finite $d$-regular graphs that do not contain any element of $\mathcal{F}$ as an induced subgraph. Then there exist $G_{\min}, G_{\max} \in \mathcal{G}_d(\mathcal{F})$ such that for all $G \in \mathcal{G}_d(\mathcal{F})$, $i(G_{\min})^{1/v(G_{\min})} \le i(G)^{1/v(G)} \le i(G_{\max})^{1/v(G_{\max})}$."*
3. **External Citation Check:**
   - Verified Jeandel–Rao (*Adv. Comb.* 2021, `arXiv:1506.06492`, $11 \le 16$ aperiodic Wang tiles) and Culik (*Discrete Math.* 160, 1996, $13 \le 16$ tiles) — both establish finite aperiodic Wang tile sets $\mathcal{T}$ with $|\mathcal{T}| \le 16$ admitting a full-plane tiling $\tau^* : \mathbb{Z}^2 \to \mathcal{T}$ and no periodic (in particular, no doubly periodic) tiling.
4. **Exact Settlement:**
   - `PROOF.md` unconditionally refutes Conjecture 9.6 at $d = 3$ by constructing an explicit finite list $\mathcal{F}$ of simple graphs such that $\mathcal{G}_3(\mathcal{F})$ is infinite and $\beta := \inf_{G \in \mathcal{G}_3(\mathcal{F})} i(G)^{1/v(G)}$ is never attained ($i(G)^{1/v(G)} > \beta$ strictly for every $G \in \mathcal{G}_3(\mathcal{F})$ while $i(G_N)^{1/v(G_N)} \to \beta$).

---

## 2. Line-by-Line Mathematical Audit

| Section / Lines | Claim | Audit Status & Verification |
|---|---|---|
| §1 (`L1–20`) | Problem statement, Main Theorem, overview | **PASS.** Exact match to Zhao's Conjecture 9.6 (`L1264–1269`). |
| §2 Primitives (`L23–73`) | $Q$ (5v), $U$ (8v), $K_{3,3}^-$ (6v), $E_{\text{cap}}$ (7v): degrees, 2-edge-connectivity, short cycles ($\le 5$), distances, unique triangle / asymmetry of $U$, transfer matrices | **PASS.** All degrees, Hamiltonian cycles, covering cycles of length $\le 5$, distances, unique triangle $\{4,6,7\}$ of $U$ (adjacent to $p_{\text{in}}=0$, disjoint from $N_U(p_{\text{out}})=\{3,5\}$), and exact independent-set vectors/matrices ($z(Q,0)=(6,3)^T$, $T(U)=\begin{pmatrix}16&8\\8&3\end{pmatrix}=T(U)^T$, $T(K_{3,3}^-)=\begin{pmatrix}7&4\\4&1\end{pmatrix}$, $z(E_{\text{cap}},0)=(16,7)^T$) verified by hand and brute force. |
| §2 Lemma 1 (`L74–91`) | Neutrality and pairwise non-isomorphism of rooted tags $(M_\sigma, r_\sigma)$ | **PASS.** $8k+5$ vertices, depth $4k+2$ from $r_\sigma$ ($4k+3$ from host), every vertex on a cycle $\le 5$. Since $T(U) = T(U)^T$, both orientations multiply by $T(U)W = \begin{pmatrix}24&16\\11&8\end{pmatrix}$, giving exact $z$-vectors $(6048,2832)^T$ ($k=2$, $i=8880$) and $(5998080,2808576)^T$ ($k=4$, $i=8806656$). Because $U$ and $Q$ are $2$-edge-connected, the cut-edge block path uniquely recovers each block in order and the unique-triangle adjacency recovers every $\sigma_j$. |
| §3 Construction (`L94–136`) | $B(t)$ ($244$v), $E_{\text{br}}$ ($6$v, $M \succ 0$), cap $A$ ($37$v, depth $23$), model family $\mathcal{M}$, finite $\mathcal{F}$ ($R=50$) | **PASS.** Vertex counts ($v_B=244, v_{\text{br}}=6, v_{\text{cell}}=256, v_A=37, 2v_A-v_{\text{br}}=68$), $3$-regularity, simplicity, bridge matrix $M = \begin{pmatrix}15&9\\9&9\end{pmatrix} \succ 0$ ($\mathrm{tr}=24, \det=54$), cap counts ($i(A-r_A)=9{,}594{,}855$, $i(A)=14{,}219{,}388$), and infiniteness of $\mathcal{G}_3(\mathcal{F})$ via full-plane tiling $\tau^*$ are completely exact. |
| §4 Lemmas 2–3 (`L139–162`) | Degree-saturation ball isomorphism (`Lemma 2`); core–pendant dichotomy & induced $C_8$'s in $\mathcal{M}$ (`Lemma 3`) | **PASS.** Induction on radius $r = 0 \dots R$ using $3$-regularity of $G$ and $M$ is airtight. In $\mathcal{M}$, all pendant attachment/block-join edges are cut-edges, so every cycle lies inside a single primitive block (each vertex on a cycle $\le 5$, no induced $C_8$ since $Q, K_{3,3}^-, E_{\text{cap}}$ have $<8$v and $U$ has $11 \neq 8$ edges) or inside $M_{\text{core}}$, where any non-base cycle traverses $\ge 4$ bridges and $\ge 4$ $C_8$-arcs of length $\ge 2$ (bipartite simple grid walk without backtracking), giving length $\ge 24$. |
| §4 Theorem 4 (`L164–206`) | Classification of connected $G \in \mathcal{G}_3(\mathcal{F})$ into $P_W \times P_H$, $C_p \times P_H$, $P_W \times C_q$ (no tori, twisted or untwisted) | **PASS.** All distance bounds verified tight and safely $\le R - 4 = 46$: Step 1 ($\le 28$), Step 2 tile+caps/bridges ($\le 28$) & adjacent tile ($\le 31$), Step 3 `(L4)` $2\times 2$ block + caps ($\le 38$). Degree-saturation ensures pendants pull back as full components of $G[V_{\text{pend}}(G)]$; Lemma 2 at ports and midpoints cleanly rules out port/midpoint collisions; $D_N, D_E, D_S, D_W$ globally orient $N, E, S, W$ (preventing Möbius-band flips in Case 3); Case 4 rules out ALL cap-free tori (including arbitrary twists!) because commuting bijections $E, N$ on finite $X$ have finite orders $r_E, r_N$, inducing a doubly periodic tiling $\tilde{\tau}(a, b) = \tau(E^a N^b(x_0))$ contradicting aperiodicity of $\mathcal{T}$. |
| §5 Lemma 5–Cor. 7 (`L210–252`) | Tag neutrality, $D_4$ symmetry, $R_p \succeq 0$, $K_p \succeq 0$, Schatten-$q$ monotonicity, $a(p,q) \downarrow \beta$ | **PASS.** Summing out pendants yields exact $D_4$-symmetric skeleton weights independent of $\tau$, so $Z(p,q) = Z(q,p)$ for all $p, q \ge 1$ ($T_{p,q}$ simple even at $p=1$ or $q=1$). Midline partition $(\Sigma, V_{\text{top}}, V_{\text{bot}})$ has zero edges between $V_{\text{top}}$ and $V_{\text{bot}}$ and exact reflection symmetry $\rho$, giving $R_p = \sum_\sigma W_\Sigma(\sigma) v_\sigma v_\sigma^T \succeq 0$ and $Z(p,q) = \mathrm{Tr}((R_p M^{\otimes p})^q) = \mathrm{Tr}(K_p^q)$ with $K_p \succeq 0$. Lemma 6 and Corollary 7 are elementary and exact. |
| §6 Lemma 8 & Main Theorem (`L255–290`) | Exact $Z(1,1)$, $\Gamma > 1$, strict $i(G) > \beta^{v(G)}$ for all finite $G \in \mathcal{G}_3(\mathcal{F})$, $i(G_N)^{1/v(G_N)} \to \beta$ | **PASS.** Exact $Z(1,1) = 779{,}378{,}967{,}443{,}569{,}649{,}436{,}295{,}561{,}219{,}409{,}073{,}150{,}955{,}094{,}016$ and strict integer inequality $9{,}594{,}855^{512} > 15^{256} \cdot Z(1,1)^{68}$ ($11{,}876$ vs $11{,}819$ bits, $+57$ bits) verified independently. Bridge-deletion/cap-attachment lower bounds for Shapes 1–3, closure under connected components for disconnected $G$, and upper-bound squeeze $a(N,N) \cdot i(A)^{4/(N v_{\text{cell}})} \to \beta$ are completely rigorous. *(Tiny non-blocking phrasing slip at `L257`: "12-vertex weighted skeleton of $T_{1,1}$" — including the $2$ bridge midpoints $m^h, m^v$ the skeleton of $T_{1,1}$ has **14** vertices, or 12 tile-skeleton vertices after contracting bridges into $M$; the computed $Z(1,1)$ value is 100% exact.)* |

---

## 3. Independent Exact Zero-Float Verification (Pre-`verify.py`)

Before inspecting `verify.py`, we wrote and executed `scratch/independent_check_zhao1610.py` under `.venv/bin/python -B -W error -u` (AST-verified strictly zero float constants and zero `ast.Div` nodes, pure `int`/`Fraction`):

- **Exit code:** `0` (`ALL INDEPENDENT ZERO-FLOAT CHECKS PASSED.`).
- **Primitives:** Brute-force independent sets/transfer matrices, $2$-edge-connectivity, short cycles ($\le 5$), unique triangle $(4,6,7)$ of $U$, and full $8! = 40{,}320$-permutation automorphism check ($|\mathrm{Aut}(U)| = 2$, $0$ port swaps).
- **Tags & Cap $A$:** Built all $4$ $k=2$ tags ($21$v), all $16$ $k=4$ tags ($37$v), and cap $A$ ($37$v) from raw edge lists; verified neutrality via independent raw cut-edge block-tree DP and pairwise non-isomorphism via unlabeled bridge-tree + unique-triangle orientation decoding.
- **$T_{1,1}$, Reflection Positivity, & Master Inequality:** Brute-forced all $2^{14} = 16{,}384$ subsets of the $14$-vertex $T_{1,1}$ weighted skeleton to confirm $Z(1,1) = 779378967443569649436295561219409073150955094016$; verified full $D_4$ symmetry of $Z_B$, exact Gram equality for $R_1$, exact rational $LDL^T$ SPD for $M, R_1, R_2$, $Z(1,2) = Z(2,1)$, $Z(1,1)^2 > Z(1,2)$, $Z(1,2)^2 > Z(2,2)$, and exact master inequality ($11{,}876$ vs $11{,}819$ bits, $+57$-bit margin).
- **Explicit $1{,}296$-vertex $M_{2 \times 2}$:** Verified simplicity, $3$-regularity, connectivity, core–pendant short-cycle dichotomy across all $1{,}296$ vertices, midpoint girth $= 24$, Step-1 distance $\le 28$, and `(L4)` distance from $u_E(0,0) = 38 \le 46$.

---

## 4. Mechanical `verify.py` Run

After completing the blind audit and independent check, we inspected and ran:
```
.venv/bin/python -B -W error -u targets/zhao-1610.09210-local-constraints-extrema/verify.py
```
- **Result:** Exit code `0`, `PASS` (pure stdlib `int`/`Fraction`, zero floats).

---

## 5. Verdict

**Verdict: PASS.** The disproof of Yufei Zhao's Conjecture 9.6 (*"Local constraints imply bounded extrema"*, `arXiv:1610.09210v2` L1264–1269) at $d = 3$ is complete, self-contained (modulo standard finite aperiodic Wang tile sets $|\mathcal{T}| \le 16$, e.g., Jeandel–Rao 2021 / Culik 1996), and completely rigorous. *(Single tiny non-blocking wording slip: `L257` "12-vertex weighted skeleton of $T_{1,1}$" → 14-vertex including the 2 bridge midpoints.)*
