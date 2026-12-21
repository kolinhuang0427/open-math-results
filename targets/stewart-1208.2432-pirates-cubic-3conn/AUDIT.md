# Blind Adversarial Audit — `targets/stewart-1208.2432-pirates-cubic-3conn/`

- **Auditor:** `@audit-2` (blind adversarial audit; `targets/stewart-1208.2432-pirates-cubic-3conn/notes/` was NOT read)
- **Target:** Fraser Stewart, *"Pirates and Treasure"*, `arXiv:1208.2432v2` (`pirates_treasure.tex`) / *Integers* **13** (2013), Paper #G3, **Conjecture 10**
- **Verdict:** **PASS** (`status: audited`; two minor non-blocking editorial notes logged below)

---

## 1. Primary Source & VoR Verification (Statement / Quantifier / Rule Fidelity)

Directly inspected:
- `tools/.arxiv_cache/eprint/1208.2432.src` -> `pirates_treasure.tex` (839 lines, full source read) and `tools/.arxiv_cache/abs/1208.2432.html` (`v1` 2012-08-12, `v2` 2012-09-24, `Comments:` empty).
- Journal Version of Record PDF (*Integers* **13** (2013), #G3, 18 pp., published 2013-03-29; Zenodo `10.5281/zenodo.10409057`), verified directly via PDF text extraction.

Exact match confirmed on every component:
1. **Conjecture numbering & verbatim text:** Under `\newtheorem{conjecture}[definition]{Conjecture}`, the conjecture at `pirates_treasure.tex` L363–L365 is literally numbered **Conjecture 10** in the VoR (p. 8):
   > *"Pirates and Treasure is NP-hard if $G$ is either cubic, or 3-connected."*
2. **Graph & rule conventions (`pirates_treasure.tex` L75–L84, L187–L205, L305–L313, L325):**
   - Finite simple graph $G = (V, E)$, one ship per player starting at distinct unnumbered vertices $L$ and $R$ (marked visited initially; never revisited).
   - Positive integer vertex weights $w(v) \in \mathbb{Z}^+$ (not restricted to unit weights; unit-weight $\mathcal{PT}_x$ is only introduced later in §3.1 at L445).
   - Alternating moves starting with Left to an adjacent unvisited vertex; Rule 5 ends the game immediately when the player to move has no unvisited neighbor.
   - Strict-win tie convention (`Def. 5–6`, L188, L325): Left wins moving first iff $G_F^{SL} > 0$ (a tie is not a Left win).
3. **Meaning of "either cubic, or 3-connected" and `CHARTER.md` L15:**
   - Directly parallels Theorem 9 (L354–L359, *"either a planar or, a grid graph"*, proved separately for planar and for grid graphs) and L361–L362 (*"For the remaining types of graph, we must use a different proof technique..."*), citing Garey–Johnson–Tarjan (1976) at L348.
   - `PROOF.md` settles **both** halves completely and unconditionally: Part 1 proves strong NP-hardness on connected simple 3-vertex-connected ($\kappa(G) = 3$, hence also 3-edge-connected) graphs with $w(v) \in \{1, 2n\} \subset \mathbb{Z}^+$; Part 2 proves strong NP-hardness on connected simple cubic (3-regular) graphs with $w(v) \in \{1, 2\} \subset \mathbb{Z}^+$. Zero rule weakenings (no zero weights, no disconnected graphs, no multi-edges/loops). Full `CHARTER.md` L15 compliance.

---

## 2. Adversarial Mathematical Audit

### Part 1: 3-Connected Graphs ($G_A(H)$, weights in $\{1, 2n\}$)
- **Source reduction & small-$n$ handling (L15):** General Hamiltonian Path reduces to connected simple graphs by mapping disconnected inputs to $K_{1,3}$ (connected, 4 vertices, no Hamiltonian path); inputs with $n \le 3$ are solved in $O(1)$ time and mapped to $G_A(K_4)$ (YES) or $G_A(K_{1,3})$ (NO). Valid polynomial-time reduction to connected simple $H$ with $n \ge 4$.
- **Simplicity & polynomial size (L19–L28):** $V_H$, $V_K = \{q_1, \dots, q_n\}$, $\{L, R, x\}$ are pairwise disjoint ($|V(G_A)| = 2n + 3 \ge 11$). All edges are distinct undirected pairs with no loops or parallel edges. Weights lie in $\{1, 2n\}$ (bounded by $|V(G_A)| - 3$, so strong NP-hardness holds even in unary).
- **Lemma 1.1 ($\kappa(G_A) = 3$, L30–L40):** Checked all 2-vertex cuts $S \subset V(G_A)$ ($|S| = 2$):
  - $|V(G_A)| \ge 11 > 3$; since $G_A - S$ connected for all $|S| = 2$ implies connectivity for all $|S| \le 1$, $\kappa(G_A) \ge 3$ follows.
  - $K_n - S$ is a clique of size $\ge n - 2 \ge 2$ (nonempty, connected); $T = \{L, R, x\} \setminus S$ is a clique of size $\ge 1$ (nonempty, connected).
  - Between $T$ and $K_n - S$: if $R \notin S$, $R \in T$ is complete to $K_n - S$; if $R \in S$, the remaining vertex of $S$ cannot hit both vertex-disjoint edges $Lq_2$ and $xq_1$ ($q_1 \ne q_2$ since $n \ge 4$), leaving at least one edge joining $T$ to $K_n - S$.
  - From $V_H \setminus S$ to $T$: if $L \notin S$ or $x \notin S$, that vertex in $T$ is complete to $V_H \setminus S$; if $S = \{L, x\}$, then $T = \{R\}$, $H$ is intact ($V_H \cap S = \emptyset$), and since $H$ is connected every $v \in V_H$ reaches $h_2$ in $H$ and hence $R$ via $h_2 R$.
  - Deleting $\{L, R, x\}$ separates $V_H$ from $V_K$, so $\kappa(G_A) = 3$ exactly. **Airtight.**
- **Lemma 1.2 (Correctness, L42–L58):** Verified every opening move and reply:
  - $N(L) \setminus \{R\} = V_H \cup \{q_2, x\}$.
  - $L \to h \in V_H$ (score 1): $R \to x$ (score $2n$) seals $\{L, R, x\}$ visited; Left is trapped in $V_H$ and scores $\le n < 2n$, regardless of stopping time.
  - $L \to q_2$ (score 1): $R \to q_1$ (score $2n$); $q_2$ has no edge to $x$ or $V_H$, so on Turn 2 Left must move to $q_j \in V_K \setminus \{q_1, q_2\}$ (score 2, legal since $n \ge 4$); $q_1 \to x$ gives Right $4n$, leaving $n + (n - 3) = 2n - 3$ total weight-1 treasure, so Left scores $\le 2 + (2n - 3) = 2n - 1 < 4n$.
  - $L \to x$ (score $2n$): if Right moves to any $y \ne q_1$ (weight 1, including $h_2$), Left plays $x \to q_1$ (score $4n$) and remaining weight-1 sum is $2n - 2$, so Right scores $\le 2n - 1 < 4n$.
  - After forced $L \to x, R \to q_1$: visited $\{L, R, x, q_1\}$ decouples $V_H$ (all weight 1, size $n$, complete to $x$) from $V_K \setminus \{q_1\}$ (all weight 1, size $n - 1$, complete to $q_1$), with no cross-edges. Left moves first in $V_H$. If $H$ has a Hamiltonian path, Left follows it and scores $2n + r > 2n + r - 1$ whenever Right runs out (at latest $r = n$). If $H$ has no Hamiltonian path, Right follows any ordering of $K_{n-1}$, matching Left's $k \le n - 1$ moves for a $2n + k$ tie when Left is stuck on turn $k + 1$. **Airtight.**

### Part 2: Cubic Graphs ($G_B(H)$, weights in $\{1, 2\}$)
- **Source reduction & small-$n$ handling (L64, L68):** Reduces from Hamiltonian Cycle on 3-connected cubic simple graphs (NP-complete by Garey–Johnson–Tarjan 1976; every 3-connected graph is 2-edge-connected, and $3n = 2|E_H|$ forces $n$ even). For $n < 8$, decides HC in $O(1)$ time and outputs $G_B(Q_3)$ (YES, $n=8$) or $G_B(\text{Petersen})$ (NO, $n=10$). For $n = 2k \ge 8$, picking any $u \in V_H$ and two distinct neighbors $a, b \in N_H(u)$ with $e_1 = ua, e_2 = ub$: every Hamiltonian cycle uses 2 of the 3 edges at $u$, hence uses $e_1$ or $e_2$, equivalently $H - e_1$ has a Hamiltonian $u$–$a$ path or $H - e_2$ has a Hamiltonian $u$–$b$ path. **Airtight.**
- **Gadgets $D_5$ and $Q$ & Lemma 2.1 (L70–L103):**
  - $D_5$ on $\{z, x, y, p, q\}$ with 7 edges $\{zx, zy, xp, xq, yp, yq, pq\}$: simple, connected, $\deg(z) = 2$, others $3$; Hamiltonian path $z \to x \to p \to q \to y$ visits all 5 vertices.
  - $Q$ on $2k + 4 = n + 4$ vertices ($k \ge 4$): simple, connected, $\deg_Q(u_1) = \deg_Q(v_1) = 2$, all other $2k + 2$ vertices degree $3$; Hamiltonian path $P_Q = (u_1, \dots, u_k, d_{Q1}, x_Q, y_Q, d_{Q2}, v_k, \dots, v_1)$ visits $k + 4 + (k - 4) = 2k = n$ weight-2 vertices followed by the 4 weight-1 vertices $(v_4, v_3, v_2, v_1)$ (exact even at the $k = 4$ boundary where $v_k, \dots, v_5$ is empty).
  - Full graph $G_B(H)$ has $2(n+5) + (n+4) + 2 = 3n + 16$ vertices; every vertex has exact degree 3 ($L$ has $\{R, u^{(1)}, u^{(2)}\}$; $R$ has $\{L, u_1, v_1\}$; $u^{(1)}, a^{(1)}, z^{(1)}$ and $u^{(2)}, b^{(2)}, z^{(2)}$ each have $2 + 1 = 3$; $u_1, v_1$ have $2 + 1 = 3$; all other vertices retain degree 3); $H - e_1, H - e_2$ are connected since $H$ is 3-connected (hence 2-edge-connected), so $G_B(H)$ is simple, connected, cubic, with $w \in \{1, 2\}$. **Airtight.**
- **Lemma 2.2 (Correctness, L105–L124):**
  - Visiting $\{L, R\}$ deletes $LR$ and partitions unvisited vertices into three isolated components $C_1 = H^{(1)} \cup D_5^{(1)}$ (entered only at $u^{(1)}$), $C_2 = H^{(2)} \cup D_5^{(2)}$ (entered only at $u^{(2)}$), and $Q$ (entered only at $u_1$ or $v_1$).
  - Because $D_5^{(i)}$ is joined to $H^{(i)}$ by the single bridge $a^{(1)} z^{(1)}$ (resp. $b^{(2)} z^{(2)}$), no simple path starting at $u^{(i)}$ can return to $H^{(i)}$ after entering $D_5^{(i)}$; hence $(t_H, t_D) = (n, 5)$ is achievable iff $H$ has a Hamiltonian cycle using $e_i$.
  - **($\Leftarrow$) YES:** Left commits to the $(n+5)$-vertex path $[2]^n [1]^5$ in $C_i$. Left is never stuck on turns $1, \dots, n+5$, whereas $|V(Q)| = n + 4$, so the game must end on Right's $(r+1)$-th turn for some $0 \le r \le n + 4$ (even if Right terminates early). For $r + 1 \le n$, Left has $2(r+1) > 2r \ge$ Right; for $n \le r \le n + 4$, Left has $n + r + 1 > n + r \ge$ Right (since $Q$ has only $n$ weight-2 vertices). Left strictly wins against *any* Right strategy.
  - **($\Rightarrow$) NO:** No path in $C_1$ or $C_2$ achieves $(t_H, t_D) = (n, 5)$, so every simple path $P_L$ from $u^{(i)}$ has $t = t_H + t_D \le n + 4$ (with $t_H \le n, t_D \le 5$). Right commits to $P_Q$ ($|P_Q| = n + 4$, weights $[2]^n [1]^4$). Right never runs out of moves before Left, so the game ends on Left's $(t+1)$-th turn with Left scoring $2t_H + t_D$ and Right scoring $g(t) = 2t$ (if $t \le n$, giving $2t_H + 2t_D \ge 2t_H + t_D$) or $g(t) = n + t$ (if $n + 1 \le t \le n + 4$, giving $n + t_H + t_D \ge 2t_H + t_D$ since $t_H \le n$). Left never strictly wins. **Airtight.**

---

## 3. Verifier & Clean-Room Computational Audit

1. **Author verifier (`verify.py`):**
   - AST scan: `AST_BAD: []` (zero floats, zero `/` or `//` division, zero `float`/`round`).
   - Execution: `.venv/bin/python -B -W error -u targets/stewart-1208.2432-pirates-cubic-3conn/verify.py` -> exit `0`, `PASS` (all 6 non-isomorphic connected 4-vertex graphs exact minimax + $\kappa = 3$; cubic `Q3` $|V|=40$ YES & `Petersen` $|V|=46$ NO full path DFS; algebraic table $n \in \{8, 10, \dots, 40\}$).
   - Non-tautological: `left_wins_minimax` independently solves the exact game tree from `(L, R, init_mask, True)`.
2. **Independent clean-room adversarial tests (run by `@audit-2`):**
   - **Part 1 (all 21 non-isomorphic connected 5-vertex graphs, 18 YES / 3 NO):** Tested EVERY choice of $h_2 \in \{0, \dots, 4\}$ for exact $\kappa(G_A) = 3$ and exact minimax `left_wins_minimax` (`h2 = 0` on all 21 graphs and all 5 choices of `h2` on all 3 NO graphs) -> **21/21 PASS**.
   - **Part 2 (full decoupled saddle-point verification against ALL maximal paths in $Q$, including early-suicide dead ends of lengths down to 4, plus hypohamiltonian & 12-vertex non-Hamiltonian cubic graphs):**
     - `Q3` ($n=8$, $|V(G_B)|=40$, verified $\kappa(H)=3$): 126 maximal paths in $C_1$, 126 in $C_2$, 174 in $Q$ (lengths `[4..12]`) -> `L_wins = (True, True)`, exact saddle point **PASS**.
     - `Petersen` ($n=10$, $|V(G_B)|=46$, verified $\kappa(H)=3$, hypohamiltonian so Left achieves both $(10, 0)$ and $(9, 5)$!): 260 maximal paths in $C_1$, 260 in $C_2$, 350 in $Q$ (lengths `[4..14]`) -> `L_wins = (False, False)`, exact saddle point **PASS**.
     - `Tietze` ($n=12$, $|V(G_B)|=52$, verified $\kappa(H)=3$, cubic non-Hamiltonian) -> **PASS**.

---

## 4. 4-Front Literature, Prior-Art & Bibliography Audit

Conducted via dedicated Flash helper `@stewart-pirates-lit` (now killed; detailed log `/tmp/audit-lit-stewart-pirates.md`) and directly spot-verified by `@audit-2`:
1. **Direct citers & ABBS 2017 full-text check:**
   - OpenAlex `W1887422229` (`cited_by_count = 2`, live HTTP 200): only two citing works — Fraser Stewart `arXiv:1303.4275v1` (*Tame and Wild Scoring Play Games*, rules only, zero complexity results) and Árendás–Blázsik–Bodor–Szabó (*Integers* **17** (2017), #G3). OpenCitations v2 (0), CrossRef `10.1515/9783110298161.286` (0), Zenodo (VoRs only), arXiv API (0 citers).
   - **ABBS 2017 (`integers17_g3.pdf`, all 17 pp. directly verified):** `0` hits on `cubic`, `3-regular`, `3-connected`, `triconnect`, `Conjecture 10`. Relaxes weights to $\mathbb{R}_0^+$ (0-weights on $S_{C_i,l}$), uses degree-1 leaves, degree-2 paths, and unbounded-degree vertices ($V_0, V_0', C_i$), and explicitly notes Thm. 2.2's graph is *"almost disconnected"* ($\kappa = 1$; Thm. 2.7 is disconnected). Does **not** settle either half of Conjecture 10.
2. **Synonym-shift & isomorphic-game audit:**
   - Uniform-weight Left-win ($\mathcal{PT}_1$) is isomorphic to **Undirected Tron** and **Undirected Partizan Vertex Geography (`UPR`)**.
   - Audited full sources / papers for Miltzow (`arXiv:1110.3211` / FUN 2012, `complexityQuestion.tex`: leaves, deg-2 paths, unbounded deg), Hoske–Rollin–Ueckerdt–Walzer (`arXiv:1412.4100` / DM 2015, Weighted Tron: trees only), Fraenkel–Scheinerman–Ullman (1993), Fox–Geissler (`arXiv:2108.09367` / DAM 2022, `UPR.tex`: bipartite with leaves/deg-2/cut-vertices), Okada (`arXiv:2609.18330`, edge geography max deg 3), Tennenhouse–Yoshiwatari (`arXiv:2611.24709`, impartial height-3 `UIR_3` max deg $\le 3$), Trail Trap (2025), and Graph Sharing/Grabbing. **Zero prior resolutions found.**
   - *(Disclosed residual for Gate 3: Semantic Scholar API returned HTTP 429; Google Scholar not directly queried.)*
3. **Bibliography check (directly verified via CrossRef):**
   - `10.1137/0205049` -> M. R. Garey, D. S. Johnson, R. E. Tarjan, *"The Planar Hamiltonian Circuit Problem is NP-Complete"*, *SIAM J. Comput.* **5**(4), 704–714 (Dec 1976) — matches `PROOF.md` L64 verbatim; proves HC is NP-complete on planar, cubic, 3-connected graphs with no face $< 5$ edges (hence simple). Connected Hamiltonian Path is standard NP-complete (Garey–Johnson 1979, GT39).

---

## 5. Non-Blocking Editorial Notes

Neither item affects mathematical correctness, `CHARTER.md` compliance, or novelty:
1. **`PROOF.md` L4 (Theorem statement):** Writes *"weights in $\{1, 2n\}$"* before $n = |V_H|$ is defined at L15 ($|V(G_A)| = 2n + 3$, so in terms of $G$ the weights lie in $\{1, |V(G)| - 3\}$). Unambiguously resolved in Part 1 (L15–L28).
2. **`PROOF.md` L7:** *"under both the disjunctive and conjunctive readings of 'either cubic, or 3-connected'"* means both halves are proved individually (`NP-hard for cubic` AND `NP-hard for 3-connected`, rather than only one half) — note that the proof does **not** prove NP-hardness on graphs that are *simultaneously* cubic and 3-connected ($G_A$ is non-cubic; $G_B$ has bridges and $\kappa(G_B) = 1$), nor does Conjecture 10 ask for simultaneous restriction.

---

## Verdict

**PASS.** Both halves of Conjecture 10 of Stewart (`arXiv:1208.2432v2` / *Integers* 13 (2013), #G3) are rigorously proved with zero mathematical gaps, verified computationally with exact arithmetic and independent clean-room stress tests, and clear on prior art. Updating `TARGET.md` to `status: audited` and handing off to `@watch-2` for Gate 3 final novelty check.
