# Blind Audit: `targets/dm-1408.1390-smd-bipartite-diam3`

- **Auditor:** `audit-b-2` (Pro, blind)
- **Date (UTC):** 2026-12-13
- **Verdict:** **PASS** (written proof, internally audited; independently verified by exact zero-float computation)

## 1. Primary Source Verification (`arXiv:1408.1390v2`)

Checked directly against `paper.tex` (`arXiv:1408.1390v2`, Bhaskar DasGupta and Nasim Mobasheri, *"On optimal approximability results for computing the strong metric dimension"*, *Discrete Applied Mathematics* **221**:18–24, 2017):
- **Definitions (`paper.tex` L210–283):** Shortest paths, maximal shortest paths (mutually maximally distant pairs), strong resolution, strong resolving set, and $\mathrm{sdim}(G)$. Exact match with `PROOF.md` §1.
- **Theorem 1.1(b) (`paper.tex` L410–427):** UGC $(2 - \varepsilon)$-inapproximability for $\mathrm{diam}(G) \le 2$ (non-bipartite) and bipartite $\mathrm{diam}(G) \le 4$. Exact match with `PROOF.md` Corollary 2 & Remark 2.
- **Open Questions (`paper.tex` §Conclusion L1012 & L1015):** Verbatim match:
  - L1012: *"Does the $(2-\varepsilon)$-inapproximability result for computing $\mathrm{sdim}(G)$ hold even when $G$ is bipartite and $\mathrm{diam}(G)\leq 3$ ?"*
  - L1015: *"Are there interesting non-trivial classes of graphs for which $\mathrm{sdim}(G)$ can be computed in polynomial time ?"*
- **Scope exclusions:** Honestly excludes `L1018` (linear kernel for general `SMD`), non-bipartite graphs of diameter $3$, and graphs of diameter $\ge 4$.

## 2. Line-by-Line Proof Audit

- **Lemma 1 (Oellermann–Peters-Fransen equivalence $\mathrm{sdim}(G) = \tau(G_{\mathrm{SR}})$, L22–33):** Self-contained proof of both directions verified cleanly: ($\Rightarrow$) any $x \notin \{u, v\}$ resolving MMD $\{u, v\}$ yields a neighbor $z$ strictly increasing distance, contradiction; ($\Leftarrow$) greedy distance-increasing extension terminates at an MMD pair $(u', v')$ with $d_G(u', v') = d_G(u', u) + d_G(u, v) + d_G(v, v')$ (verified by induction via triangle inequality), so hitting $\{u', v'\}$ strongly resolves $\{u, v\}$. Airtight.
- **Lemma 2 (MMD characterization for connected bipartite $\mathrm{diam}(G) \le 3$, $n \ge 3$, L38–58):**
  - Bipartiteness + $\mathrm{diam}(G) \le 3$ forces same-part distinct distances $= 2$ and cross-part distances $\in \{1, 3\}$ ($1$ iff edge, $3$ iff non-edge).
  - *(1) Same part:* For $u, v \in A$, $z \in N_G(u) \subseteq B$ satisfies $d_G(z, v) \le 2 \iff z \in N_G(v)$, so MMD $\iff N_G(u) = N_G(v)$ (false twins).
  - *(2) Opposite parts:* Non-edges have $d_G(u, v) = 3 = \mathrm{diam}(G)$, hence MMD vacuously; edges have $d_G(u, v) = 1$, and connectedness + $n \ge 3$ gives a neighbor $z \neq v$ of (WLOG) $u$ with $d_G(z, v) = 2 > 1$, so not MMD.
  - No false-twin class crosses $A \sqcup B$ (all neighborhoods nonempty and contained in opposite part), so $\mathcal{C} = \mathcal{C}_A \sqcup \mathcal{C}_B$ and $H = (\mathcal{C}_A \sqcup \mathcal{C}_B, E_H)$ is well-defined and bipartite (also covering $\mathrm{diam} = 2$ complete bipartite graphs $K_{a, b}$ cleanly with $E_H = \emptyset$). Airtight.
- **Theorem 1 ($\mathrm{sdim}(G) = n - |\mathcal{C}| + \nu(H)$ in $O(n^{2.5})$ promised / $O(n^3)$ with validation, L64–86):**
  - Base cases $n = 1$ ($\mathrm{sdim} = 0$) and $n = 2$ ($\mathrm{sdim}(K_2) = 1$) exact.
  - For $n \ge 3$, $G_{\mathrm{SR}}$ is the clique/complete-bipartite blowup of $H$. Any vertex cover $S$ of $G_{\mathrm{SR}}$ leaves $\le 1$ vertex uncovered per clique $C$, giving $|S| = (n - |\mathcal{C}|) + |S_H|$ with $S_H = \{C : C \subseteq S\}$ a vertex cover of $H$; conversely dropping one vertex per $C \notin S_H$ lifts any minimum vertex cover $S_H$ of $H$ to a vertex cover of $G_{\mathrm{SR}}$ of size $n - |\mathcal{C}| + \tau(H)$.
  - König's theorem gives $\tau(H) = \nu(H)$; false-twin partitioning takes $O(n^2)$ (even $O(n+m)$ via partition refinement), building $H$ takes $O(n^2)$, Hopcroft–Karp takes $O(|E_H|\sqrt{|\mathcal{C}|}) = O(n^{2.5})$, König VC extraction takes $O(n^2)$; all-pairs BFS validation takes $O(n(n+m)) \le O(n^3)$. Airtight.
- **Corollary 2 (L91–98):** Decisively answers `L1012` in the negative (assuming $\mathsf{P} \neq \mathsf{NP}$) and establishes the sharp bipartite diameter dichotomy ($\mathrm{diam} \le 3 \in \mathsf{P}$ vs. $\mathrm{diam} \ge 4$ $\mathsf{NP}$-complete and UGC $(2 - \varepsilon)$-inapproximable). Airtight.

## 3. Independent Zero-Float Verification

Written and executed from scratch (pure stdlib `int`, zero floats, BEFORE inspecting `verify.py`):
1. **Exhaustive labeled check ($n = 1..7$):** Verified ALL `753` labeled connected bipartite graphs of $\mathrm{diam} \le 3$ (`1 + 1 + 1 + 6 + 14 + 127 + 603`) against **RAW brute-force shortest-path $\mathrm{sdim}(G)$** (without assuming Lemma 1), Lemma 2's exact MMD blowup, and exact König-lifted strong resolving sets.
2. **Named & random instances:** Verified $C_6$ (`sdim = 3`), $Q_3$ (`sdim = 4`), and `490` random connected bipartite $\mathrm{diam} \le 3$ graphs ($n = 8..14$, raw brute-force up to $n = 10$).
3. **Negative control ($P_5$, $\mathrm{diam} = 4$):** Confirmed `(0, 4)` in the same partite set is MMD without being false twins, showing $\mathrm{diam} \le 3$ is sharp for Lemma 2.
4. **Target `verify.py` (inspected post-audit):** Pure stdlib, AST zero-float / zero-`ast.Div` script; ran `.venv/bin/python -B -W error -u targets/dm-1408.1390-smd-bipartite-diam3/verify.py` -> `ALL CHECKS PASSED`.
