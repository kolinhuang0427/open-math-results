# Audit Report: `harary-1984-geodesic-interval-game`

## Verdict: **VERIFIED**

The proof in [`PROOF.md`](PROOF.md) is **mathematically complete, self-contained, and correct**. It proves Theorem 1: both the normal-play Geodesic Convexity Interval Game ($\mathrm{CIG}_{\mathfrak{g}}$, the Closed Geodetic Game) and the normal-play $\ell_2$-Convexity Interval Game ($\mathrm{CIG}_{\ell_2}$) are $\mathsf{PSPACE}$-complete, even when restricted to simple undirected graphs of diameter $2$.

No mathematical gaps, missing hypotheses, flawed case analyses, or edge-case failures were found. Only minor, non-blocking bibliographic/editorial notes were identified (listed in Section 5).

---

## 1. Primary Source & Problem-Statement Verification

Checked against the primary source `arXiv:2609.30302` (E. Costa, L. Almeida, R. Sampaio, *Hull Games of Induced Path Convexities in Graphs*, downloaded directly from arXiv for both `v1` and `v5`) and related literature:

- **Exact definitions match**: In `arXiv:2609.30302v5` (`CHG-Lk-v9.tex`, L76–84) and `v1` (`CHG-Lk-v2.tex`, L77–85), the geodesic convexity $\mathfrak{g}$ uses shortest paths, the $\ell_2$-convexity uses induced paths of at most $2$ edges, and normal-play $\mathrm{CIG}_{\mathcal{C}}(G)$ alternates selecting a vertex $v \in V(G) \setminus I_{\mathcal{C}}(S)$ until $I_{\mathcal{C}}(S) = V(G)$, with the first player unable to move losing (equivalently, for $|V(G)| \ge 1$, the last player to move wins). This matches `PROOF.md` §1 word-for-word.
- **Open status confirmed**: `arXiv:2609.30302v5` (revised Nov. 16, 2026, L73, L89, L1450) explicitly states that the $\mathsf{PSPACE}$-hardness of normal-play $\mathrm{CIG}_{\mathfrak{g}}$ and $\mathrm{CIG}_{\ell_2}$ remains open. Cross-checked against Araújo–Benevides–Martins–Nisse–Sampaio (`hal-05522109`, FUN 2026), which proved $\mathsf{PSPACE}$-completeness only for the *optimization* variant of $\mathrm{CIG}_{\mathfrak{g}}$ (on diameter-$4$ graphs) while leaving the normal-play and misère variants open.

---

## 2. Line-by-Line Mathematical Audit

### Section 1 (Definitions & Preliminaries)
- **$I_{\mathfrak{g}}(S)$ and $I_{\ell_2}(S)$**: Properly defined for arbitrary finite simple undirected graphs, including disconnected pairs ($\{u, w\}$ when $\operatorname{dist}_G(u, w) = \infty$ or $> 2$). Note that for adjacent $u, w \in V(G)$, a length-$2$ path $u - v - w$ has chord $uw$ and is not induced, so $I_{\ell_2}(u, w) = \{u, w\}$ whenever $uw \in E(G)$.
- **Node Kayles**: Standard normal-play definition (alternately picking $v \in V_0 \setminus N_{H_0}[S]$ so $S$ stays an independent set; first player unable to move loses), known to be $\mathsf{PSPACE}$-complete by Schaefer (1978).

### Section 2 (Construction & Claim 1)
- **Claim 1 (Step 1 padding invariance)**: Replacing $H_0$ with $H_0' = H_0 \sqcup K_2 \sqcup K_2$ when $|E_0| \le 1$ preserves the winner of Node Kayles. Verified for both $X = \text{Alice}$ and $X = \text{Bob}$, including the edge cases $V_0 = \emptyset$ (Bob wins both $\emptyset$ and $2K_2$), $K_1$, $\overline{K_2}$, and $K_2$: the winning player $X$ follows $\sigma_X$ in $H_0$ and mirrors any move in $e_1^*$ with a move in $e_2^*$ (blocking both components in pairs). Equivalently, by Sprague–Grundy, $\operatorname{nim}(H_0 \sqcup K_2 \sqcup K_2) = \operatorname{nim}(H_0) \oplus 1 \oplus 1 = \operatorname{nim}(H_0)$.
- **Step 2 (Auxiliary $H$ and $G = \overline{H}$)**:
  - $|V(G)| = |V_0'| + 4|E_0'| = O(|V_0|^2 + 1)$; polynomial-time constructible.
  - Open neighborhoods in $H$ (L63) are exact: $N_H(a_e) = \{x, y, b_e, c_e\}$, $N_H(b_e) = \{a_e, c_e, d_e\}$, $N_H(c_e) = \{a_e, b_e, d_e\}$, $N_H(d_e) = \{b_e, c_e\}$, and $N_H(x) = \{a_{e'} : e' \in E_0', x \in e'\}$.
  - Isolated vertices $x \in V_0'$ (with $N_H(x) = \emptyset$, universal in $G$) were checked explicitly: they do not interfere with $\operatorname{diam}(G) = 2$, Lemma 1, or Lemma 2.
  - **Equation $(\star)$**: Since $H_0'$ is simple and $N_H(x) \subseteq \{a_{e'} : e' \in E_0'\}$, $a_{e'} \in N_H(x) \cap N_H(y) \iff \{x, y\} = e' \iff e' = e$. Exact.

### Section 3 (Lemma 1: Diameter, Interval Coincidence, and Playability)
- **Lemma 1(1)**: Because $|E_0'| \ge 2$, $E(H) \neq \emptyset$ so $\operatorname{diam}(G) \ge 2$. Every edge $uw \in E(H)$ has $\{u, w\} \subseteq Z_e \cup e$ for a unique $e \in E_0'$; picking $e' \in E_0' \setminus \{e\}$, the vertex $d_{e'}$ has $N_H[d_{e'}] \subseteq Z_{e'}$ disjoint from $Z_e \cup V_0'$, giving a length-$2$ path $u - d_{e'} - w$ in $G = \overline{H}$. Thus $G$ is connected with $\operatorname{diam}(G) = 2$. On any diameter-$2$ graph, every distinct non-adjacent pair has distance $2$ and its shortest paths are precisely its induced length-$2$ paths, while adjacent pairs have unique shortest / induced path of length $1$; hence $I_{\mathfrak{g}}(S) = I_{\ell_2}(S)$ for all $S \subseteq V(G)$.
- **Lemma 1(2)**: For distinct $u, w \in S$, $I_{\mathfrak{g}}(u, w) = \{u, w\}$ if $uw \notin E(H)$; if $uw \in E(H)$, then $\operatorname{dist}_G(u, w) = 2$ and for $v \notin \{u, w\}$, $v \in I_{\mathfrak{g}}(u, w) \iff uv, wv \in E(G) \iff v \notin N_H(u) \cup N_H(w)$. Taking complements yields
  $$P(S) = (V(H) \setminus S) \cap \bigcap_{uw \in E(H[S])} (N_H(u) \cup N_H(w)),$$
  including the vacuous case $E(H[S]) = \emptyset \implies P(S) = V(H) \setminus S$.
- **Independence Invariant & Non-Interference**: Since $V_0'$ is independent in $H$ and $N_H(Z_e) \cap V_0' = \{x, y\}$, any $S_0 \subseteq V_0' \setminus \{x, y\}$ has no edges in $H$ within $S_0$ or to $Z_e \cup \{x, y\}$, so $E(H[S_0 \cup R]) = E(H[R])$ for every $R \subseteq Z_e \cup \{x, y\}$. Checked even when a Case-1 move $y \in V_0' \setminus S$ has multiple neighbors in $S$ in $H_0'$ (those neighbors remain non-adjacent to $y$ in $H$).

### Section 4 (Lemma 2: Local Endgame Trap)
- **Exhaustiveness of Cases 1–3**: For any independent set $S \subseteq V_0'$ of $H_0'$, $P(S) = V(H) \setminus S = (V_0' \setminus S) \sqcup \bigsqcup_{e \in E_0'} Z_e$. Any $v \in P(S)$ that is not a legal Node Kayles move is either in $V_0' \cap N_{H_0'}(S)$ (Case 1) or in $Z_e$ for a unique $e = \{x, y\} \in E_0'$, where independence of $S$ in $H_0'$ forces $|S \cap \{x, y\}| \in \{0, 1\}$ (Case 2 if $1$, Case 3 if $0$).
- **All subcases verified by hand**:
  - **Case 1** ($v = y \in V_0' \cap N_{H_0'}(S)$, pick $x \in S \cap N_{H_0'}(y)$, $e = \{x, y\}$): $X$ plays $a_e$. By $(\star)$, $(N_H(x) \cup N_H(a_e)) \cap (N_H(y) \cup N_H(a_e)) = \{x, y, a_e, b_e, c_e\}$, so $P = \{b_e, c_e\}$. $Y$ plays one (w.l.o.g. $b_e$ by the automorphism $b_e \leftrightarrow c_e$ of $H$), new edge $a_e b_e$ keeps $c_e$, $X$ plays $c_e$ and wins ($3$ plies).
  - **Subcase 2a** ($x \in S, y \notin S$, $v = a_e$): $y \in N_H(a_e)$ so $y \in P$; $X$ plays $y$, reaching the exact state of Case 1 after Step 1 ($3$ plies).
  - **Subcase 2b** ($x \in S, y \notin S$, $v = d_e$): $X$ plays $b_e$; unique edge $b_e d_e$ has $N_H(b_e) \cup N_H(d_e) = Z_e$, giving $P = \{a_e, c_e\}$. If $Y$ plays $c_e$, new edges $b_e c_e, c_e d_e$ keep $a_e$; if $Y$ plays $a_e$, new edges $x a_e, a_e b_e$ keep $c_e$. $X$ takes the unique remaining vertex and wins ($3$ plies).
  - **Subcase 2c** ($x \in S, y \notin S$, $v = b_e$, sym. $c_e$): $X$ plays $d_e$, reaching the exact state of Subcase 2b after Step 1 ($3$ plies).
  - **Subcase 3a** ($S \cap \{x, y\} = \emptyset$, $v \in \{b_e, c_e, d_e\}$): $X$ completes $\{b_e, d_e\}$ (or $\{c_e, d_e\}$), giving $P = \{a_e, c_e\}$ (or $\{a_e, b_e\}$), and wins on the next turn as in Subcase 2b ($3$ plies).
  - **Subcase 3b** ($S \cap \{x, y\} = \emptyset$, $v = a_e$): $X$ plays $b_e$; unique edge $a_e b_e$ has $N_H(a_e) \cup N_H(b_e) = Z_e \cup \{x, y\}$, giving $P = \{x, y, c_e, d_e\}$. All four replies of $Y$:
    - $Y: d_e \implies$ edge $b_e d_e$ gives $P = \{c_e\} \implies X: c_e$ wins;
    - $Y: c_e \implies$ edges $a_e c_e, b_e c_e$ give $P = \{d_e\} \implies X: d_e$ wins;
    - $Y: x$ (sym. $y$) $\implies$ edge $x a_e$ intersects $\{y, c_e, d_e\}$ with $N_H(x) \cup N_H(a_e)$ (which excludes $d_e$, while other $a_{e'} \in N_H(x)$ were already excluded by $a_e b_e$), giving $P = \{y, c_e\} \implies X: c_e$ adds edge $b_e c_e$ with $N_H(b_e) \cup N_H(c_e) = Z_e \not\ni y$, giving $P = \emptyset$ and winning immediately ($3$ plies).

### Section 5 (Theorem 1) & Section 6 (Remarks)
- **$\mathsf{PSPACE}$ membership**: Bounded length ($\le |V(G)|$ plies), polynomial-time evaluation of $I_{\mathfrak{g}}(S)$ and $I_{\ell_2}(S)$ at each node, standard depth-first minimax recursion uses polynomial space.
- **$\mathsf{PSPACE}$-hardness**: Both directions of the equivalence follow cleanly by applying the strategy to the winner $X \in \{\text{Alice}, \text{Bob}\}$ of Node Kayles$(H_0')$. While $Y$ plays legal Node Kayles moves, $X$ always has a legal move $\sigma_X(S) \in V_0' \setminus N_{H_0'}[S] \subseteq P(S)$. By finiteness, $Y$ must eventually face a turn where $S \subseteq V_0'$ is independent in $H_0'$, $P(S) \supseteq \bigsqcup_{e} Z_e \neq \emptyset$, and $Y$ plays a non-Node-Kayles move $v \in P(S)$; Lemma 2 then gives $X$ a forced win in $\mathrm{CIG}_{\mathfrak{g}}(G) = \mathrm{CIG}_{\ell_2}(G)$.
- **Section 6 remark**: Independently verified that $a_e - d_e - x - b_e$ is indeed an induced $P_4$ in $G = \overline{H}$, causing $I_{\ell_3}(a_e, b_e) \neq I_{\mathfrak{g}}(a_e, b_e)$ (and even altering the game outcome of $\mathrm{CIG}_{\ell_3}(G)$ vs $\mathrm{CIG}_{\mathfrak{g}}(G)$ on $H_0 = P_3$).

---

## 3. Independent Computational Verification

Before inspecting the author's `verify.py`, an independent pure-integer stdlib-only verifier (`audit_verify.py`, AST-verified to contain zero floats, zero complex numbers, zero `ast.Div` operations, and zero numerical libraries; run with `python3 -B -W error -u`) was written and executed directly from the BFS geodesic and induced-path-length-$\le 2$ definitions:

1. **Claim 1**: Verified Node Kayles invariance under $+2K_2$ on all 10 cases with $|E_0| \le 1$, $0 \le n_0 \le 5$ (including the empty graph $n_0 = 0$).
2. **Lemma 1 (exhaustive over all $2^{|V(G)|}$ subsets)**: Verified $\operatorname{diam}(G) = 2$, $I_{\mathfrak{g}}(S) = I_{\ell_2}(S)$, equation $(\star)$, and Lemma 1(2) against raw BFS intervals across all $34{,}816$ subsets on 5 graphs up to $|V(G)| = 14$.
3. **Lemma 2 explicit strategy (exhaustive)**: Verified all 6 subcases (`1`, `2a`, `2b`, `2c`, `3a`, `3b`) of $X$'s explicit strategy against raw BFS intervals over every independent set $S \subseteq V_0$ and every deviation move $v \in P(S)$ (including every witnessing $x \in S \cap N_{H_0}(v)$ in Case 1) across 86 graphs (all labeled simple graphs on $n_0 \le 4$ with padding, plus 10 structured graphs on $n_0 \in \{5, 6\}$ including $C_5, P_5, K_{1,4}, K_3+K_2$, house, $K_{2,3}, C_6, K_{3,3}, 3K_2, P_4+K_1$), totaling **24,232 subcase instances** — 0 failures, every single branch matching the exact claimed $P(S)$ sets and winning in 3 plies.
4. **Full exact minimax equivalence (no Lemma 1 shortcuts)**: Verified $\mathrm{NK}(H_0) = \mathrm{CIG}_{\mathfrak{g}}(G) = \mathrm{CIG}_{\ell_2}(G)$ via exact minimax directly from BFS/$\ell_2$ pair tables on 23 graphs up to $|V(G)| = 21$ (15 Alice-wins, 8 Bob-wins, including $n_0 = 0$, isolated vertices, $P_4$, $C_4$, paw, $P_5$, $K_3+K_2$, $K_{1,4}$, $3K_2$) — 23/23 exact matches.
5. **Section 6 remark**: Confirmed $a_e - d_e - x - b_e$ is an induced $P_4$ in $G$ and that on $H_0 = P_3$, $\mathrm{NK}(P_3) = \mathrm{CIG}_{\mathfrak{g}}(G) = \text{Alice}$ whereas $\mathrm{CIG}_{\ell_3}(G) = \text{Bob}$.

---

## 4. Audit of Author's `verify.py`

After the independent check passed, [`verify.py`](verify.py) was audited and executed under `python3 -B -W error -u`:

- **AST & purity audit**: Clean (`VERIFY_AST_BAD: []` — pure integer bitmask arithmetic, stdlib-only, zero floats/complex/division, zero warnings under `-W error`).
- **Execution**: Exited with code 0, passing all 4 check suites:
  - Check 1: 18/18 non-isomorphic graphs ($n_0 = 1..4$) invariant under $+2K_2$.
  - Check 2: $\operatorname{diam}(G) = 2$, $I_{\mathfrak{g}} = I_{\ell_2}$ across 3,562 vertex pairs, and Lemma 1(2) = BFS across 440 subsets.
  - Check 3: 18/18 non-isomorphic graphs ($n_0 = 1..4$, including 11 pure BFS minimax), 34/34 non-isomorphic graphs ($n_0 = 5$), $K_3 + P_3$, and 4 Schaefer TQBF-to-Node-Kayles instances up to $|V(G)| = 98$ — 0 mismatches.
  - Check 4: 1,131 adversarial endgame branches of the exact written strategy $\Sigma_X$ across 17 graphs — 0 losses, 0 illegal moves.

---

## 5. Minor Non-Blocking Notes (Bibliographic / Editorial)

None of the following affect the correctness or completeness of the proof:

1. **arXiv version tag (`PROOF.md` L3, `TARGET.md` L4/L21/L25)**: Both files cite `arXiv:2609.30302v1` (Sept. 21, 2026) together with `CHG-Lk-v9.tex` lines `L73, L89, L1450`. In fact, `arXiv:2609.30302v1` contains `CHG-Lk-v2.tex` (1080 lines; equivalent open-problem statements at L74 and L1060, without the FUN 2026 sentence), whereas `CHG-Lk-v9.tex` with the exact quoted lines `L73, L82–84, L89, L1450` is **`arXiv:2609.30302v5`** (revised Nov. 16, 2026). Both versions pose the same open problem.
2. **Unverified theorem label in Schaefer (1978) (`PROOF.md` L24, L174, L188)**: While Schaefer (*J. Comput. Syst. Sci.* 16(2):185–225, 1978) indisputably proves $\mathsf{PSPACE}$-completeness of Node Kayles, the specific internal label "Theorem 4.1" could not be confirmed from open sources due to the JCSS paywall; citing `[4]` without pinning an unverified theorem number is safer.
3. **Ply count phrasing (`PROOF.md` L104, L163)**: Lemma 2 states that $X$ forces a win in "at most four additional plies"; in every subcase $X$ in fact wins in **three** additional plies after $Y$'s deviation $v$ ($3 \le 4$, so the stated bound is valid).
4. **Buckley–Harary [2] vs [3] (`PROOF.md` L17)**: Buckley–Harary [3] (*Congr. Numer.* 47:131–138, 1985) introduced the *Closed* Geodetic Game ($\mathrm{CIG}_{\mathfrak{g}}$), whereas [2] (*Quaest. Math.* 8(4):321–334, 1985) studied the non-closed Geodetic Game (allowing selection of vertices already in $I_{\mathfrak{g}}(S)$). Citing `[2, 3]` mirrors `arXiv:2609.30302`, though [3] is the exact origin of the closed variant.
