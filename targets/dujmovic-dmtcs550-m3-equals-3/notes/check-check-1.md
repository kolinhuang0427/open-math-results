# Gate 1 Independent Verification — `dujmovic-dmtcs550-m3-equals-3`

- **Verifier:** `check-1` (`gemini-flash-next`)
- **Date:** `2026-12-25`
- **Verdict:** **PASS** (0 blocking defects; 1 tiny wording note)

## 1. Hygiene, Dedup & Primary Source Verification

- **Files present:** `TARGET.md` (48L), `PROOF.md` (147L), `verify.py` (406L), `notes/novelty-scout-3.md` (36L). No `CONTESTED.md`, no `__pycache__/`, `0` `*.pyc`.
- **Metadata & dedup:** `status: candidate`, `owner: scout-3`, `outcome: proved`, top-level `source`, `doi`, `vor_url`, `license` present. Local dedup clean (`dujmovic-0503553-book-arboricity` is a different paper, `arXiv:math/0503553v4`). Zero external telemetry/cooldown leaks in `TARGET.md`/`PROOF.md`.
- **Primary VoR PDF verified:** Downloaded `https://hal.science/hal-00990475v1/document` (`HTTP 200`, `407,257` B, SHA-256 `c0e56d3bd900e8ef327be35d19db96ed39f12d8cd90b0371e9a6a4c1638309b3`, 7 pages = HAL cover sheet + journal pp. 39–44). Visually inspected `page_image` + `page_text` for PDF pp. 1–3 and `page_text` for pp. 4–7:
  - **PDF p. 1–2 (p. 39):** *On the Book Thickness of $k$-Trees*, Vida Dujmović & David R. Wood, *DMTCS* vol. **13:3**, 2011, 39–44, `received 25th November 2010, accepted 26th September 2011`, `doi:10.46298/dmtcs.550`, `hal-00990475v1`, HAL Authorization / `© 2011 DMTCS`. Matches definitions of book embedding / $\operatorname{bt}(G)$, $k$-simplicial vertex, and $k$-tree verbatim.
  - **PDF p. 3 (p. 40):** Footnote (ii) matches the definition of smooth degree-$d$ tree decomposition of width $k$ verbatim (`|B_t| = k+1`, `|B_t ∩ B_{t'}| = k`, `Δ(T) ≤ d`). Verbatim quote in `TARGET.md:23` matches PDF p. 3 word-for-word, ending *"It is open whether $m(3) = 3$ or $4$. We conjecture that $m(3) = 3$."* Also confirms Ganley–Heath (2001) ($\operatorname{bt}(G) \le k+1$ for $k$-trees) and Vandenbussche–West–Yu (2009) (*SIAM J. Discrete Math.* **23**(3):1455–1464, $m(k) \ge 3$).

## 2. Independent Line-by-Line Proof Audit

- **§1 (Construction of $Q$):** Starts from triangle $K = \{u_1, u_2, u_3\}$, adds $19$ vertices $v_i$ onto $K$, $95$ spacer vertices $w_{i,j}$ onto $\{u_2, u_3, v_i\}$, $95$ branching vertices $x_{i,j}$ onto $\{u_2, u_3, v_i\}$, and $855$ leaves $G_1(i,j), G_2(i,j), G_3(i,j)$ onto the three triangles containing $x_{i,j}$. Every attachment set is an existing $3$-clique; $|V(Q)| = 1{,}067$, $|E(Q)| = 3{,}195 = 3|V(Q)| - 6$, simplicial elimination leaves $K_4$. Extending by adding $v_{20}, \dots, v_{n-1048}$ onto $K$ preserves all properties for every $n \ge 1{,}067$. Sound.
- **§2 (Smooth degree-$4$ width-$3$ tree decomposition):** $1{,}064$ bags of size $4$, $1{,}063$ tree edges, every adjacent pair shares exactly $3$ vertices, connected acyclic host tree $T$ with $\deg(B_i) \le 3$, $\deg(W_{i,j}) \le 3$, $\deg(D_{i,j}) = 4$, leaf-path bags $\le 2$, so $\Delta(T) = 4$. Edge coverage and vertex subtree connectedness verified for all $1{,}067$ vertices (spacer vertices $W_{i,j}$ correctly keep parent-degree of $D_{i,j}$ equal to $1$). Sound.
- **§3 ($\operatorname{bt}(Q) = 4$):**
  - **Claim 1:** $|S| = 19 = 3 \cdot 6 + 1$ puts $\ge 7$ vertices $s_1, \dots, s_7$ in $(u_3, u_1)$ after relabeling/orientation. Pairwise crossings $u_1 s_1, u_2 s_2, u_3 s_3$ force colors $1, 2, 3$; sequential forced colorings prove $\operatorname{col}(u_3 s_{3..7}) = 3$, $\operatorname{col}(u_2 s_{2..6}) = 2$, $\operatorname{col}(u_1 s_{1..5}) = 1$, giving (1), and for any $q \in (s_3, s_5)$ force $\operatorname{col}(q u_r) = r$ whenever $q u_r \in E(Q)$, giving (2). Sound.
  - **Claim 2:** All 4 open arcs outside $[s_3, s_5]$ cross 3 chords of colors $1, 2, 3$ among $\{u_1, u_2, u_3\} \times \{s_3, s_5\}$; traps every neighbor $q \notin K \cup \{s_3, s_5\}$ of $p \in (s_3, s_5)$ inside $(s_3, s_5)$. Sound.
  - **Claim 3:** $v = s_4 = v_{i^*}$ has $5$ neighbors $x_{i^*, 1..5} \in (s_3, v) \cup (v, s_5)$, so $\ge 3$ ($x_1 < x_2 < x_3$) lie in one half. Both Case A ($I = (s_3, x_2), x^* = x_1$) and Case B ($I = (x_2, s_5), x^* = x_3$) force $\operatorname{col}(x_2 v) = 1$, trap all $9$ leaves $G^*$ in $I \setminus \{x^*\}$, and force $\operatorname{col}(q p_t) = t$ for $(p_1, p_2, p_3) = (v, u_2, u_3)$. All endpoints distinct. Sound.
  - **Claim 4:** Relabeling $H_1 = G_3(i^*, j^*)$ (missing $p_1 = v$), $H_2 = G_1(i^*, j^*)$ (missing $p_2 = u_2$), $H_3 = G_2(i^*, j^*)$ (missing $p_3 = u_3$), each $|H_r| = 3$ puts $\ge 2$ vertices in $I_L$ or $I_R$, so some $J \in \{I_L, I_R\}$ holds $\{g, g'\} \subseteq H_r$ and $\{h, h'\} \subseteq H_s$ ($r \ne s$). Since $p_1, p_2, p_3 \notin \overline{I}$, chord $z x^*$ (with extreme vertex $z$) crosses edges from both $H_r$ and $H_s$ to $\{p_1, p_2, p_3\}$, hitting all $3$ colors. Contradiction. Sound.
- **Minor wording remark (non-blocking):** `PROOF.md:124–125` opens with "$G_1$ connects to $p_2$ ($2$) and $p_3$ ($3$)" and immediately corrects itself in the parenthetical relabeling $H_1 := G_3, H_2 := G_1, H_3 := G_2$.

## 3. Independent Clean-Room Check & `verify.py` Execution

- **Clean-room script (written blind before reading `verify.py`):** `scratch/check_dujmovic11.py`, run with `.venv/bin/python -B -W error -u`:
  ```
  Q_AND_SMOOTH_TD_OK V=1067 E=3195 bags=1064 max_deg=4
  ALL_CROSSING_CLAIMS_OK
  CLEAN_ROOM_DUJMOVIC11_OK
  ```
- **External strict AST audit on `verify.py` (406L, read in full):** `EXT_AST_HITS: [('Import', 13, ['ast']), ('Import', 14, ['sys'])]` — zero floats, zero `Div`/`FloorDiv`/`Mod`/`Pow`/`divmod`.
- **Finder's `verify.py`, executed with `.venv/bin/python -B -W error -u targets/dujmovic-dmtcs550-m3-equals-3/verify.py`:** exit `0`:
  ```
  AST_SELF_AUDIT=PASS
  Q_AND_TD_OK |V|=1067 |E|=3195 bags=1064 max_deg=4
  CLAIM1_FORCED_FRAME_OK
  CLAIM2_TRAPPING_OK cases=18
  CLAIM3_SUBCASES_AB_OK
  CLAIM4_EXHAUSTIVE_OK cases=432
  ALL_CHECKS_PASSED
  ```
- **Hygiene after run:** `0` `__pycache__` / `*.pyc` in `targets/dujmovic-dmtcs550-m3-equals-3/`.
