# Independent Pro Audit (R1) — `le-1612.08057-ecc-c4-free`

- **Auditor:** `@audit-2` (strictly blind; `notes/` unread)
- **Date:** 2026-12-29
- **Verdict:** **PASS (R1)** — **0 blocking defects, 4 non-blocking nits (`N1`–`N4`)**.
- **Verification Label:** `"written proof, internally audited"`
- **Exact Verification Command:** `.venv/bin/python -B -W error -u targets/le-1612.08057-ecc-c4-free/verify.py` (exit `0`, empty stderr, `ALL SUITES PASS`)
- **Audited Artifacts & SHA-256 Digests:**
  - `targets/le-1612.08057-ecc-c4-free/TARGET.md`: `18439d2c5b14bbf00fd3a7f085ab44cb7f5e6a6acdc73de93d02f04a315cd95d` (`18439d2c`, 64 lines, 5,659 bytes, trailing NL)
  - `targets/le-1612.08057-ecc-c4-free/PROOF.md`: `10751aaf879f529865d1187a54c1962c14df532320749833fa4d312c5325eee1` (`10751aaf`, 149 lines, 22,855 bytes, trailing NL)
  - `targets/le-1612.08057-ecc-c4-free/verify.py`: `ff90e3f6f8a1863a49ae7b2f05180f83857e5486c55520e22613afdb06a9b22c` (`ff90e3f6`, 544 lines, 19,831 bytes, trailing NL)
  - Primary source `tools/.arxiv_cache/eprint/1612.08057.src`: `dc98fbf2f6c3fb000845575e7b396ab736c9622261e82866ed1df8f8a517abe0` (`dc98fbf2`)
  - Unpacked primary TeX `tools/.arxiv_cache/eprint/1612.08057/revised-joco.tex`: `f181b14e19e0e4c52d6cbe52b584b2e8b37642696c55399b1691f1512e759cd1` (`f181b14e`)

---

## 1. Primary-Source Statement Fidelity

Verified verbatim against `tools/.arxiv_cache/eprint/1612.08057/revised-joco.tex`:
- **Definitions (`revised-joco.tex:L110–123, L142–147, L154–157`):** Matches `TARGET.md` verbatim for `edge clique cover`, $\theta_{\mathrm{e}}(G)$, `complete width`, $\mathrm{cow}(G)$, $H$-freeness (forbidden induced subgraphs), and `Proposition~\ref{prop:cow-ecc}` ($\mathrm{cow}(G) = \theta_{\mathrm{e}}(\overline{G})$).
- **Open question (`Section~\ref{sec:conclusion}`, `revised-joco.tex:L953`):** Matches `TARGET.md` and `PROOF.md` verbatim: *"What is the computational complexity of \textsc{complete width} on $2K_2$-free graphs? Equivalently, what is the computational complexity of \textsc{edge clique cover} on $C_4$-free graphs?"*
- **Non-claim scope:** Properly excludes the separate question on \textsc{complete width} for trees (`revised-joco.tex:L955`).

---

## 2. Section-by-Section Mathematical Verification

- **Theorem & `NP` Membership (`PROOF.md:L12–21`):** **PASS** (with tiny nit `N1` on capping $k$ at $|E(H)|$). Complement duality $(K_4, C_4)$-free $\iff$ $(4K_1, 2K_2)$-free in $\overline{H}$ and `Proposition~\ref{prop:cow-ecc}` ($\mathrm{cow}(\overline{H}) = \theta_{\mathrm{e}}(H)$) are exact.
- **Step 1 — `VERTEX COVER` on Simple Cubic Graphs of Girth $\ge 5$ (`PROOF.md:L25–67`):** **PASS.**
  - Base problem: `VERTEX COVER` on simple cubic graphs is `NP`-complete (Garey–Johnson–Stockmeyer 1976, *Theoret. Comput. Sci.* 1(3):237–267).
  - **Lemma 1:** Verified $\alpha(\mathrm{Pet}) = 4$, $\mathrm{vc}(\mathrm{Pet}) = 6$, explicit covers $C_0 = \{1,3,4,5,6,7\}$ and $C_1 = \{0,2,3,5,6,9\}$ via verified Petersen automorphism $(0\;1)(2\;4)(5\;6)(7\;9)(3)(8)$, $\mathrm{dist}_{\mathrm{Pet}^-}(0,1) = 4$, $\mathrm{Pet} - (N[0] \cup N[1]) = \mathrm{Pet}[\{3,7,8,9\}]$ having matching $(3,8),(7,9) \implies \mathrm{vc}(\mathrm{Pet}^-) = 6$, and exact gadget costs $f(0,0) = 8$, $f(0,1) = f(1,0) = f(1,1) = 7$.
  - **Construction of $G$:** Verified $|V(G)| = 19|V_0|$, $|E(G)| = 19|E_0| = \frac{57}{2}|V_0|$, simplicity, $3$-regularity, $\mathrm{girth}(G) \ge 5$ (all 3 cycle classes: inside $\mathrm{Pet}^-_e \ge 5$, crossing $\mathrm{Pet}^-_e \ge 6$ [in fact $\ge 7$], avoiding all $\mathrm{Pet}^-_e \ge 9$), and exact shift $\mathrm{vc}(G) = \mathrm{vc}(G_0) + 7|E_0|$ (uncovered-edge elimination strictly reduces uncovered edges without increasing cover size).
- **Step 2 — Construction of $H$ & Lemma 2 (`PROOF.md:L71–114`):** **PASS** (with tiny nits `N2`, `N3`).
  - Verified $|V(H)| = 9n - 2m = 6n$, $|E(H)| = 16n - m = \frac{29}{2}n$, simplicity (every rim-vertex equivalence class has size exactly $2$, since the three odd rim edges partition the $6$ rim vertices of $W_u$ and $G$ is simple), $V(W_u) \cap V(W_v) = \{p, q\}$ ($pq \in E_{\mathrm{shared}}$) iff $uv \in E$, and each rim induces $C_6$ in $H$.
  - **Triangles & $K_4$-freeness:** Exhaustive case analysis (tip, center, 3 rim vertices with $1, 2, 3$ wheels, using $\mathrm{girth}(G) \ge 5$) proves the triangles of $H$ are precisely the $8n$ gadget triangles $\{T_{u,r}, R_{u,1}, R_{u,3}\}$, each containing a degree-$2$ tip or a center whose neighborhood induces the triangle-free $C_6$; hence $H$ is $K_4$-free.
  - **$C_4$-freeness:** Exhaustive case analysis (tip, center $z_u$ with common neighbor $c$, 4 rim vertices with $|U| \in \{1, 2, 3, 4\}$) using $\mathrm{girth}(G) \ge 5$ is airtight (every edge of $H$ in the $|U|=2$ case has $C \subseteq E(W_u) \cup E(W_v)$ where $\{p, q\}$ is a clique cutset). (Note also $\Delta(H) \in \{6, 7\}$, consistent with Hoover's polynomial algorithm for $\Delta \le 5$.)
- **Lemma 3 & Final Reduction (`PROOF.md:L116–143`):** **PASS.**
  - Local gadget cost $h(\emptyset) = 5$ (via $\{R_{u,1}, R_{u,3}, T_{u,1}, T_{u,3}, T_{u,5}\}$) and $h(S) = 6$ for every nonempty $S \subseteq \{e_{u,0}, e_{u,2}, e_{u,4}\}$ (via $\{R_{u,1}, R_{u,3}, T_{u,0}, T_{u,2}, T_{u,4}, e_{u,5}\}$, with lower bound forced by $R_{u,1}, R_{u,3} \in \mathcal{C}_u$ and the unique two spoke-disjoint 3-triangle partitions on $C_6$ — where leaving $e_{u,5}$ without a tip forces the $+1$ gap).
  - Global equivalence $\theta_{\mathrm{e}}(H) = 5n + \mathrm{vc}(G)$: ($\le$) gives $5n + |U|$; ($\ge$) cleanly eliminates $\mathcal{C}_{\mathrm{shared}}$ because every $\mathcal{C}_u$ already covers all $13$ non-shared edges of $W_u$ (so $|\mathcal{C}_u| \ge 5$), replacing $\mathcal{C}_u$ by the size-$6$ full cover increases $|\mathcal{C}_u|$ by at most $1$ while deleting $e \in \mathcal{C}_{\mathrm{shared}}$ saves $1$; then $U := \{u : S_u \neq \emptyset\}$ is a vertex cover of $G$ giving $|\mathcal{C}| \ge |\mathcal{C}'| \ge 5n + |U| \ge 5n + \mathrm{vc}(G)$.
  - Combined polynomial reduction on $114|V_0|$ vertices gives $\theta_{\mathrm{e}}(H) = \mathrm{cow}(\overline{H}) \le 5(19|V_0|) + 7|E_0| + k \iff \mathrm{vc}(G_0) \le k$.

---

## 3. Non-Blocking Nits (`N1`–`N4`)

- **`N1` (`PROOF.md:L19`) — Binary-encoded $k$ in `NP` membership:** When $k \ge |E(H)|$, $\theta_{\mathrm{e}}(H) \le |E(H)| \le k$ holds trivially (one $K_2$ per edge), so the certificate only ever needs $\min(k, |E(H)|) \le \binom{|V|}{2}$ cliques (guaranteeing polynomial size/time even for binary-encoded $k$).
- **`N2` (`PROOF.md:L77, L118`, `TARGET.md:L61`) — Parity label convention:** Calls $e_{u,0}, e_{u,2}, e_{u,4}$ "odd" rim edges and $e_{u,1}, e_{u,3}, e_{u,5}$ "even" rim edges (matching 1-based ordinal rather than 0-based index parity); completely unambiguous because explicit indices are given every time.
- **`N3` (`PROOF.md:L110, L135`) — Minor expository compressions:** In Lemma 2 (`L110`, $|U| = 2$), putting $p, q$ with one vertex each from $W_u \setminus W_v$ and $W_v \setminus W_u$ makes $pq$ a chord when $p, q$ are opposite on $C$ and forces an impossible crossing edge of $C$ when $p, q$ are adjacent on $C$ (concisely: $\{p, q\}$ is a clique cutset of $(V(W_u) \cup V(W_v), E(W_u) \cup E(W_v))$). In Lemma 3 (`L135`), discarding any $K_1$ cliques from $\mathcal{C}$ is implicit.
- **`N4` (`TARGET.md:L55`) — Stale pre-audit status header:** `TARGET.md:L55` still reads `(status: candidate, pure-Flash — NOT Pro-audited)`.

---

## 4. Computational & Clean-Room Verification

1. **Author's `verify.py` execution:**
   - Command: `.venv/bin/python -B -W error -u targets/le-1612.08057-ecc-c4-free/verify.py`
   - Output: exit `0`, empty stderr, `ALL SUITES PASS` (`Suite 1`: Petersen/$\mathrm{Pet}^-$/$J$ exact $f=(8,7,7,7)$ over all $4{,}096$ subsets + Step 1 on $K_4$ giving $76$ vertices, $114$ edges, girth $5$, $3$-regular; `Suite 2`: $H(\mathrm{Pet})[60,145]$, $H(\mathrm{Step1}(K_4))[456,1102]$, $H(K_{3,3})[36,87]$ + explicit complement $(4K_1, 2K_2)$-free check, exact $8n$ triangles; `Suite 3`: exhaustive $h(S) = 5 + \mathbf{1}_{S \neq \emptyset}$ over all $8 \times 256$ cases; `Suite 4`: explicit verified $56$-clique cover of $H(\mathrm{Pet})$ and $425$-clique cover of $H(\mathrm{Step1}(K_4))$).
   - External AST check: `nodes=6027`, stdlib-only imports `['ast', 'collections', 'pathlib']`, `floats=0`, `ast.Div=0`, `ast.FloorDiv=0`, `ast.Pow=0`, `ast.Mod=12`, `asserts=39`, trailing NL verified.
2. **Independent clean-room verification (exit `0`):**
   - Verified Petersen automorphism $\pi = (0\;1)(2\;4)(5\;6)(7\;9)(3)(8)$ and $\mathrm{Pet} - (N[0] \cup N[1]) = \{3,7,8,9\}$ with matching $(3,8),(7,9)$.
   - Built an independent Step 2 generator and verified $(K_4, C_4)$-freeness and exact triangle partition ($8n$ pairwise disjoint wheel triangles) on the **Heawood graph** ($n=14$, girth $6$, $H[84,203]$, $112$ triangles), **Petersen graph** ($H[60,145]$, $80$ triangles), and $K_{3,3}$ ($H[36,87]$, $48$ triangles).
   - Computed the **exact global optimum** $\theta_{\mathrm{e}}(H(K_{3,3}))$ over all $3^9 = 19{,}683$ assignments of shared edges to $\{W_u, W_v, \mathcal{C}_{\mathrm{shared}}\}$: confirmed exact global $\theta_{\mathrm{e}}(H(K_{3,3})) = 33 = 5 \cdot 6 + 3 = 5n + \mathrm{vc}(K_{3,3})$.

---

## 5. High-Priority Gate 3 Novelty Caveats (For Gate 3 Watcher)

Because `EDGE CLIQUE COVER` (= **intersection number** $\mathrm{in}(G) = \theta_{\mathrm{e}}(G)$) on $C_4$-free / $(K_4, C_4)$-free graphs is a classical topic across several communities, Gate 3 should perform a comprehensive synonym & literature sweep:
1. **Published JOCO VoR check:** Verify whether the final published VoR *J. Comb. Optim.* **36**(2):532–548 (`doi:10.1007/s10878-016-0106-9`, 2018) kept the Section 6 open question (`revised-joco.tex:L953`) unchanged from `arXiv:1612.08057v1`.
2. **Synonym & 1978–2026 literature sweep:** Search under **both** `"edge clique cover"` / `"clique cover number"` / `"intersection number"` + `"C_4-free"` / `"square-free"` / `"4-cycle-free"` / `"(K_4, C_4)-free"` / `"triangle-free"` / `"diamond-free"` AND `"complete width"` / `"probe complete"` + `"2K_2-free"` (including works by Kou–Stockmeyer–Wong, Orlin, Holyer, Hoover, Chlebík–Chlebíková, Gramm–Guo–Hüffner–Niedermeier, Cygan et al., Blanchette–Kim–Vetta, Chandran–Issac–Karrenbauer, Le–Peng, Munaro, Milanič, Hoàng, Bonomo, and 2018–2026 `JOCO`/`DAM`/`TCS`/`WG`/`ISAAC`/`MFCS` papers).
