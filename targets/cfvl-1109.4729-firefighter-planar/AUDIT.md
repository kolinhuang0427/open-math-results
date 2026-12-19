# Blind Audit: `targets/cfvl-1109.4729-firefighter-planar`

- **Auditor:** `audit-b-2` (Pro, blind)
- **Date (UTC):** 2026-12-13
- **Verdict:** **PASS** (written proof, internally audited; primary source & external decomposition theorems verified directly from arXiv TeX sources; independently verified by exact zero-float computation)

## 1. Primary Source & External Theorem Verification

- **Primary source (`arXiv:1109.4729v1`, Marek Cygan, Fedor V. Fomin, and Erik Jan van Leeuwen, Sep. 2011; *IPEC 2011* / *JCSS* 80(7):1285–1297, 2014):**
  - `conclusion.tex` L4–6 verified verbatim: *"While `Maximum k-Vertex Protection` is also in FPT parameterized by $k$ and the treewidth, we do not know if the problem is in FPT on planar graphs, and leave it as an open problem."*
  - `saving-treewidth.tex` L19–37 verified verbatim: round-by-round `MAXPROTECT` semantics with $\ell \le k$ protected vertices ($\mathrm{Protect}_k(S) := \bigvee_{1 \le \ell \le k} \mathrm{Protect}(S, \ell)$) match `PROOF.md` §1 exactly.
  - Scope exclusions honestly exclude Open Problems 2 and 3 of `1109.4729`, non-minor-closed bounded local treewidth classes (e.g., bounded degree), single-exponential $2^{O(k)}$ runtime, and kernelization.
- **External unbreakable decomposition theorem (`arXiv:1810.06864v3`, Cygan et al., *ACM TALG* 17(1):Article 6, 2021):**
  - Checked directly against `intro.tex` L97–104 (`Theorem 1.1`) and `compactification-proof.tex` (`Lemma 2.3`): deterministic $2^{O(k \log k)} n^{O(1)}$ time, adhesions $\le k$, every bag $(i, i)$-unbreakable in $G$ for all $1 \le i \le k$ (in particular $(k, k)$-unbreakable in $G$), and compactification preserves root membership $s \in \beta(r_0)$, $|E(T)| \le n$, $\sum_t |\beta(t)| \le (k + 1)n$, and connected $G[\alpha(t)]$ with $N_G(\alpha(t)) = \sigma(t)$ for every non-root node $t$. Exact match with `PROOF.md` Lemma 3.

## 2. Line-by-Line Proof Audit

- **Lemma 1 (Exact Local Characterization `(L1)–(L4)` on $\Sigma_k$ of size $2k + 2$, L34–65):**
  - Completeness: exact partition into $\mathtt{P}(i)$, $\mathtt{B}(0..k-1)$, $\mathtt{B}(\ge k)$, and $\mathtt{U}$ satisfies `(L1)–(L4)` with $|S_\lambda| = |S|$.
  - Soundness & strategy extraction: padded schedule induction on $i = 0..k-1$ proves $\widetilde{B}_i = \bigcup_{j=0}^i L_j$ and $P_{i+1} \cap \widetilde{B}_i = \emptyset$; `(L4)` isolates $S_\lambda$ from $\widetilde{B}_{k-1}$ in $G - P$; shifting skipped rounds $(r_1 < \dots < r_\ell)$ to $(1, \dots, \ell)$ satisfies $P_t \subseteq P'_t \implies B'_t \subseteq \widetilde{B}_t \subseteq \widetilde{B}_{r_{t+1}-1} \not\ni v_{t+1}$ and $B'_\ell \subseteq R(G - P, \widetilde{B}_{k-1}) \subseteq V \setminus S_\lambda$. Airtight.
- **Lemma 2 (Self-Contained Planar Spanning-Tree Treewidth Bound $\mathrm{tw}(C) \le 3R$, L73–87):**
  - Triangulation $C^+ \supseteq C$ keeping $T_C$ intact; dual spanning tree $T^*$ on $2|V(C)| - 4$ triangular faces; bags $\beta^*(f) = \bigcup_{v \in f} V(P_{T_C}(v_0, v))$ of size $\le 3R + 1$. Running intersection proved cleanly via fundamental cycle Jordan curve $Q = P_{T_C}(a, b) + e$ forcing any subtree $T_u$ crossing $Q$ to contain $a$ or $b$. Airtight.
- **Lemma 3 & Lemma 4 (Compact $(k, k)$-unbreakable TD & Planar Contracted Bag-Minors $\widetilde{G}_t$, L97–117):**
  - Contracting disjoint connected child components $G[\alpha(c)]$ to independent set $Z_t$ yields a connected minor $\widetilde{G}_t$ of $G$ (planar if $G$ is planar; in $\mathcal{C}$ if $G \in \mathcal{C}$ minor-closed). Airtight.
- **Lemma 5 (Double-Layer Baker Shifting & Slab Treewidth $\le 15k^2 + 6k$, L131–146):**
  - *(1) Distance preservation:* Any early-burning vertex $v \in X$ with $\lambda(v) = \mathtt{B}(i)$ ($0 \le i \le k - 1$) traces back via `(L3)` inside $\alpha(t)$ (never invoking `(L3)` on $\sigma(t)$) to $R_0(t)$ in $\le k - 1$ steps in $G_t$, shortcutting child excursions through $z_c$ without increasing length; hence $\mathrm{dist}_{\widetilde{G}_t}(R_0(t), v) \le k - 1$. Thus $X_r^{\mathrm{del}} \subseteq L_{\ge k+1}$ and all its $G[X]$-neighbors lie in $L_{\ge k}$ (zero early-burning vertices).
  - *(2) Complete slab disconnection:* $D = 4k + 2$ yields $2k + 1$ pairwise disjoint double-layers $\mathcal{D}_0, \dots, \mathcal{D}_{2k} \subseteq L_{\ge k+1}$. Since $Z_t$ is an independent set, deleting $X_r^{\mathrm{del}} = X \cap \mathcal{D}_r$ (keeping all $Z_t$) breaks every edge between $L_m$ and $L_{m+1}$, completely separating slabs $I_q$ and restricting surviving neighbors of any $z_c \in Z_t \cap \mathcal{D}_r$ to a single slab.
  - *(3) Explicit treewidth bound:* Slab $q = 0$: $\le k$ BFS trees of depth $\le 5k + 1 \implies \mathrm{diam} \le 10k^2 + 3k - 1 \implies R \le 5k^2 + 2k \implies \mathrm{tw} \le 15k^2 + 6k$. Slab $q \ge 1$: contracting connected components of $L_{\le a_q - 2}$ yields $c \le |R_0(t)| \le k$ roots at distance $\le 4k + 2 \implies \mathrm{diam} \le 8k^2 + 5k - 1 \implies R \le 4k^2 + 3k \implies \mathrm{tw} \le 12k^2 + 9k \le 15k^2 + 6k$ ($\forall k \ge 1$). Pinning $\sigma(t)$ adds $\le k \implies \mathrm{width} \le 15k^2 + 7k$. Airtight.
- **Section 5 & Lemma 6 (Bottom-Up Adhesion DP, Soundness, Completeness, Runtime, L150–225):**
  - Clean edge ownership $E_{\mathrm{own}}(t) = E(G[\beta(t)]) \setminus E(G[\sigma(t)])$; $X_r^{\mathrm{del}} \cap \sigma(t) = \emptyset$ always (since $L_0 = R_0(t)$ while $\mathcal{D}_r \subseteq L_{\ge k+1}$).
  - Nice-TD DP (`LEAF`/`INTRO`/`FORGET`/`JOIN`) verified carefully for all corner cases: protection-round uniqueness enforced across alive $Y_X$, alive $Y_Z$ (caught unconditionally at `FORGET(v)` and `FORGET(z_c)`), and pinned $\sigma(t)$; `(L3)` witness bit $\omega$ initialized to $0$ at `LEAF = \sigma(t)` (valid since $E(G[\sigma(t)]) \cap E(G_t) = \emptyset$), updated at every lowest edge/child introduction, OR-combined at `JOIN`, enforced at `FORGET(v)`, and projected downward ($\mu \le \omega$) at $Y_{\mathrm{top}} = \sigma(t)$; isolated $z_c \in Z_t$ still retained and forgotten once; zero double-counting of saved vertices or child DP values.
  - Global completeness along optimal $\lambda^*$: $((C_s \setminus S^*) \cup P^*, S^*)$ is a separation of $G[C_s]$ of order $|P^*| \le k$; $(k, k)$-unbreakability of $\beta(t)$ bounds the minority set $E^*$ (including $\sigma(t)$ and $P^* \cap X$) by $\le 2k$; pigeonhole picks $r^* \in \{0, \dots, 2k\}$ with $E^* \cap \mathcal{D}_{r^*} = \emptyset$, forcing $\lambda^*|_{X_{r^*}^{\mathrm{del}}} \equiv f_{\mathrm{del}}$.
  - Runtime: $|\mathrm{Prof}_k| \le 2^k(3k + 1)^k$, width $\le 15k^2 + 7k \implies 2^{O(k^3 \log k)} |V(\widetilde{G}_t)|$ per bag, summing to $2^{O(k^3 \log k)} \cdot n$ (plus $2^{O(k \log k)} n^{O(1)}$ for Lemma 3).
- **Theorem 2 (Apex-minor-free / minor-closed bounded local treewidth, Part 2 L3–5):** Directly replaces Lemma 2 with Eppstein (2000) bounded local treewidth + Bodlaender (1996) / Korhonen (2021) on minor-closed $\mathcal{C}$ ($\widetilde{G}_t, \widehat{H}_q \in \mathcal{C}$). Airtight.

## 3. Independent Zero-Float Verification

Written and executed from scratch (BEFORE inspecting `verify.py`):
1. **Lemma 1:** Exact `(L1)–(L4)` CP-SAT optimization == literal round-by-round brute-force `MAXPROTECT` == literal simulation of extracted strategy across 10 diverse planar graphs (grids, wheels, 5-prism, disconnected, $k \in \{0, 1, 2, 3\}$) — `0` mismatches.
2. **Lemma 2:** Independent planar triangulation + dual spanning tree $T^*$ + bag construction $\beta^*(f)$ on `grid_3x4`, `grid_4x4`, `octahedron`, `prism_6` — verified Euler $V - E + F = 2$, $\mathrm{width} \le 3R$, and all 3 tree-decomposition axioms.
3. **Lemma 5(2):** Verified complete slab disconnection and $Z_t \cap \mathcal{D}_r$ isolation across all $2k + 1 = 5$ residues on a 34-vertex planar bag-minor with $Z_t$ vertices inside deleted double-layers.
4. **Target `verify.py` (inspected post-audit):** Pure stdlib, AST-verified `0` float constants / `0` `float()` / `0` `ast.Div`; ran `.venv/bin/python -B -W error -u targets/cfvl-1109.4729-firefighter-planar/verify.py` -> exit `0`, **`ALL CHECKS PASSED`** (30 Lemma 1 graphs, 4 Lemma 2 graphs, and 11 full end-to-end Theorem 1 nice-TD + Baker-shifting + unbreakability runs).
