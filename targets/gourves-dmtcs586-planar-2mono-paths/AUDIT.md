# Independent Blind Pass-1 Audit: `gourves-dmtcs586-planar-2mono-paths`

**Verdict:** **PASS**  
**Auditor:** `audit-3` (blind Pass-1; `notes/` completely unread)  
**Audit UTC:** `2026-12-26T20:36:21Z` – `2026-12-26T20:44:14Z`  
**Target files inspected:** `TARGET.md` (`7,788` B), `PROOF.md` (`32,344` B), `verify.py` (`1,133` lines), plus directly fetched canonical *DMTCS* VoR PDF and HAL API metadata.

---

## 1. VoR, HAL Guard, and Verbatim Fidelity

- **Canonical VoR PDF (`https://dmtcs.episciences.org/586/pdf`):**
  - HTTP `301` -> `https://dmtcs.episciences.org/articles/586/download` -> **HTTP `200`** (`content-type: application/pdf`).
  - Size: **`536,504` bytes**; page count: **`18` PDF pages**, matching printed **`pp. 57–74`** (`74 - 57 + 1 = 18`).
  - SHA-256: `f128032a0d7cc926147504a2521979883f31265e7c531ae9c85c506695ff21c5` — exact match with `TARGET.md:7` and `TARGET.md:16`.
  - Visual masthead check (PDF p. 1 / printed p. 57): *Discrete Mathematics and Theoretical Computer Science*, `DMTCS vol. 14:2, 2012, 57–74`, *On paths, trails and closed trails in edge-colored graphs*, Laurent Gourvès, Adria Lyra, Carlos A. Martinhon, Jérôme Monnot, `received 5th January 2012, accepted 19th July 2012`.
- **HAL version guard (`https://api.archives-ouvertes.fr/search/?q=halId_s:hal-00990589`):**
  - `numFound=1`, `halId_s="hal-00990589"`, **`version_i=1`** (no `v2+`), `doiId_s="10.46298/dmtcs.586"`, `volume_s="Vol. 14 no. 2"`, `page_s="57--74"`, `producedDate_s="2012-09-03"`.
- **Errata check (`https://dmtcs.episciences.org/586`):** `0` errata or corrigenda linked on Episciences.
- **Exact definitions and verbatim Problem 4 (visual check on PDF pp. 1–2 and 15–16 / printed pp. 57–58 and 71–72):**
  - §1 p. 57: $I_c = \{1, 2, \dots, c\}$ with $c \ge 2$; $G^c$ is a finite **simple** undirected graph with no parallel edges linking the same pair of vertices.
  - §1 p. 58: a monochromatic path has all its edges of the same color.
  - §5 p. 71 (Theorem 16) and p. 72 (degree-3 paragraph): finding two **vertex-disjoint** (internally vertex-disjoint) monochromatic $s$-$t$ paths with different colors is NP-complete for $\Delta = 4$ and in $\mathrm{P}$ for $\Delta \le 3$.
  - §5 p. 72 verbatim:
    > **Problem 4** Consider a planar $c$-edge-colored graph $G^c$ and 2 vertices $s, t \in V(G^c)$. Does the problem of finding 2 monochromatic $s$-$t$ paths with different colors NP-complete?
  - Matches `TARGET.md:24` verbatim (with `[sic]` after `Does`); both the intended internally vertex-disjoint reading (from Theorem 16 and the degree-3 paragraph immediately above) and the trivial linear-time non-disjoint / edge-disjoint variants are accurately documented (`TARGET.md:26`, `PROOF.md:5`).
- **Repository hygiene:**
  - `0` sibling targets; `CONTESTED.md` absent (`False`); `0` `__pycache__` / `.pyc` under target directory.
  - `parse_target_md` clean (`status='candidate'`, `contested=False`, `identifiers=['doi:10.46298/dmtcs.586', 'dmtcs:586', 'hal:hal-00990589']`).
  - Math delimiter balance: `TARGET.md` (`$$=0`, `$=228`, both even); `PROOF.md` (`$$=10`, `$=1652`, both even).
  - Body leak check: `0` leaks in `PROOF.md`; `TARGET.md` body clean (`scout-4` appears solely in YAML frontmatter `owner:`).
  - `## Scope and Non-Claims` present (`TARGET.md:50–58`) with required peer-review / Lean 4 disclaimer and clear scope boundaries.

---

## 2. Adversarial Mathematical Proof Audit (`PROOF.md`)

Every step of `PROOF.md` was checked adversarially for topological gaps, sign/orientation drift, non-biconnected/cut-vertex/bridge/digon edge cases, embedding dependence, and runtime leaks:

1. **Section 1 — Reduction (`PROOF.md:9–20`):**
   - Active color compression to $c' \le m$ makes runtime polynomial in the input bit-length even if $c$ is exponential in $n$.
   - Direct edge $st$ of color $i_0$: $(s, t)$ has no internal vertices, so any simple $s$-$t$ path of color $j \neq i_0$ gives a valid pair, and conversely if a disjoint pair of distinct colors exists then at least one color is $\neq i_0$. Sound and complete.
   - Color pairs $\{i, j\} \subseteq C_{st}$ and components $K_1, \dots, K_r$ of $G_{12} - \{s, t\}$: distinct-component shortcut is sound; otherwise any solution lies in a single shared component $H_K = G_{12}[V(K) \cup \{s, t\}]$ with $K$ connected and $\deg_{H_K}(s), \deg_{H_K}(t) \ge 2$. Existence of vertex-disjoint paths is graph-theoretic and independent of which planar embedding of $H_K$ is chosen (verified empirically across 2-cut embedding flips in §4).

2. **Lemma 1 — Leftmost Path Lemma (`PROOF.md:24–39`):**
   - Linear-time facial walk $W$ of $F_L$ minus $\lambda$ and first-to-last vertex shortcutting produce a simple $p$-$q$ path $Q \subseteq W \subseteq \overline{F_L} \subseteq \overline{L}(P)$ for every simple $p$-$q$ path $P$ in $H$, including when $H$ has cut vertices, bridges, dead-end trees attached to $p$ or $q$, or multiple corners of $p, q$ on $F$.
   - Jordan–Schoenflies implies $R(P) \subseteq R(Q)$ and $\overline{L}(Q) \subseteq \overline{L}(P)$.
   - Part (3) (strict inclusion of open faces of $M$ in $L(Q_1)$ vs $L(Q_2)$ for distinct $Q_1 \neq Q_2$) holds even if $M$ is disconnected, since any open face $f_L$ of $M$ on the left side of $e \in E(Q_2) \setminus E(Q_1)$ is a connected component of $\mathbb{D} \setminus M$, hence disjoint from both $Q_1$ and $Q_2$.
   - The collar-disk remark (`PROOF.md:38`) legitimately ensures $M \cap (\lambda \cup \rho) = \{p, q\}$ on the universal-cover strip window $S_W$.

3. **Lemma 2 — Same-Face Equivalence (`PROOF.md:41–49`):**
   - Compactifying the open-disk face $F = F_s = F_t$ of connected $K$ splits multiple facial-walk visits to cut vertices into distinct points of $\partial \overline{D}$. The non-crossing star of $s$ splits $D$ into open sectors $S_i$ each having $s$ on $\partial S_i \setminus \partial \overline{D}$ (including $d_s = 1$ slit disk); all spokes of $t$ lie inside the unique sector $S_i \ni t$ without touching $\partial S_i \setminus \partial \overline{D}$, so the unique sub-sector incident to that open arc is a face of $H_K$ incident to both $s$ and $t$. Airtight.

4. **Lemma 3 — Universal-Cover Strip Separation (`PROOF.md:51–62`):**
   - Given $u_0 < v_0 < u_0 + 1$ and $u'_1 < v'_1 < u'_1 + 1$, curve disjointness $P_1 \cap P_2 = \emptyset$ and $P_1 \cap T^{-1}(P_2) = \emptyset$ in $\mathcal{S} = \mathbb{R} \times [0, 1]$ is equivalent to the strictly nested chain $\overline{L}(T^j(P_1)) \subset L(T^j(P_2))$ and $\overline{L}(T^j(P_2)) \subset L(T^{j+1}(P_1))$ for all $j \in \mathbb{Z}$. This forces ALL translates $\{T^j(P_1), T^j(P_2)\}_{j \in \mathbb{Z}}$ to be pairwise disjoint, automatically guaranteeing **both** self-simplicity of the projected paths in $K$ (no $P_i$ meets $T^j(P_i)$ for $j \neq 0$) **and** mutual vertex-disjointness. Airtight.

5. **Section 3 — Case A (`PROOF.md:65–78`):**
   - Splitting the common face $F$ along $\gamma$ between one corner of $s$ and one corner of $t$ yields a disk $\mathbb{D}$; any disjoint pair $(P_1^*, P_2^*)$ has one path in the open right region of the other, so trying $(c_L, c_R) \in \{(1, 2), (2, 1)\}$ with Lemma 1(2) and BFS is sound, complete, and $O(|V(H_K)|)$.

6. **Section 4 & Theorem 1 — Case B (`PROOF.md:81–177`):**
   - **Annular map $M$ & dual cut $\gamma$ (`PROOF.md:85–99`):** $|V(M)| = |V(K)| + d_s + d_t \le 3(n_K - 2) = 3n_K - 6$ (note $n_K \ge 5$ in Case B). For $d_s = 2$ or $d_t = 2$, $C_s$ or $C_t$ is a $2$-cycle digon bounding $D_s$ or $D_t$; connectedness of $K$ guarantees the two boundary edges have distinct exterior faces, and $D_s, D_t$ are vertex-disjoint. A shortest dual path in $M^* - \{D_s, D_t\}$ avoids bridges/self-loops and edges of $C_s \cup C_t$.
   - **Orientation consistency (`PROOF.md:92–97`):** Checked explicitly against Euclidean $S_0 = [0, 1] \times [0, 1]$: $e_s = (a_s, b_s)$ with $D_s$ ($y < 0$) on its left points right-to-left, so walking left-to-right from $a_s$ steps clockwise around $D_s$; $e_t = (a_t, b_t)$ with $D_t$ ($y > 1$) on its left points left-to-right, so walking left-to-right from $b_t$ steps counterclockwise around $D_t$; $e_\ell = (x_\ell, y_\ell)$ with $f_{\ell-1}$ (below) on its left points right-to-left, so traversing $y_\ell \to x_\ell$ crosses $\gamma$ left-to-right and lifts to $((y_\ell, j), (x_\ell, j + 1))$. Zero sign errors.
   - **Window $W = \{-n_K, \dots, n_K + 1\}$ & boundary behavior (`PROOF.md:102–166`):** Any simple path $Q_i^*$ in $M$ (avoiding $C_s, C_t$) has at most $|V(K)| + 1 = n_K - 1$ edges, so $P_1^*$ stays in $[-(n_K - 1), n_K - 1] \subset W$ with $k \in \{-(n_K - 1), \dots, n_K - 1\}$, and $P_2^*$ (starting at $\delta_p \in \{0, 1\}$) stays in $[-(n_K - 1), n_K] \subset W$ ending at $(q_{v'}, k + \delta_q) \in W$. Even if an intermediate iterate $P_2^{(t)}$ touches sheet $-n_K$ (so $T^{-1}(P_2^{(t)})$ reaches sheet $-(n_K + 1) \notin W$), we still have $V(P_1^{(t+1)}) \cap V(T^{-1}(P_2^{(t)})) = V(P_1^{(t+1)}) \cap B_1 = \emptyset$, and because $E(G_1) \cap E(G_2) = \emptyset$ in the plane graph $\widetilde{M}$, vertex-disjointness implies curve disjointness in $\mathcal{S}$ — so soundness, completeness, and monotonicity all hold unconditionally. Since every boundary vertex $(p_i, j), (q_j, m)$ has degree $1$ in $\widetilde{G}_1 \cup \widetilde{G}_2$, simple paths meet $\mathbb{R} \times \{0, 1\}$ solely at their endpoints (and $u_0, u'_k \notin B_1$; $v_0, v'_k \notin V(P_1^{(t+1)})$). Length-2 shared-neighbor paths ($w_u = w'_{u'}$ or $w_v = w'_{v'}$) are properly permitted (`PROOF.md:104`).
   - **Termination & $O(n^9)$ runtime (`PROOF.md:155–177`):** Face-monotonicity via Lemma 1(3) strictly increases $\phi(P_1^{(t)}) + \phi(P_2^{(t)}) \le 2|F(\widetilde{M}_W)| = O(n^2)$. Because each unordered pair $\{u, v\} \subseteq N(s)$ with $c(su) \neq c(sv)$ uniquely fixes $\{i, j\}$ and the component $K \ni u$, the total number of 4-tuples $(p_u, p_v, q_{u'}, q_{v'})$ summed over **all** color pairs and shared components is at most $\binom{\deg(s)}{2}\deg(t)^2 = O(n^4)$, yielding $O(n^4 \cdot n \cdot n^2 \cdot n^2) = O(n^9)$ total time.

---

## 3. Audit of `verify.py`

- **Execution:** `.venv/bin/python -B -W error -u targets/gourves-dmtcs586-planar-2mono-paths/verify.py` exited `0`.
- **Verbatim stdout (exact match with `TARGET.md:43–48`):**
  ```text
  STRUCTURED_OK cases=14 spirals=2:-2/3,3:-3/4,4:-4/5
  BRUTE_FORCE_2COL_OK trials=300 yes=63 caseA=2 caseB=61 max_iters=2 max_abs_k=1
  BRUTE_FORCE_3COL_OK trials=50 yes=9
  ALL_CHECKS_PASSED
  ```
- **AST purity:** `imports=[]`, `floats=[]`, `ops=['Add', 'Mult', 'Not', 'Sub', 'USub']` (zero floats, division, modulo, pow, bitwise, or shift ops).
- **Non-vacuity:** Every embedding passes `check_euler_planar` ($V_{\text{noniso}} - E + F = 2\,\text{cc}_{\text{noniso}}$), every YES witness is checked directly against original edges/colors/simplicity/internal vertex-disjointness by `verify_witness`, and all 350 random 2- and 3-colored trials are cross-checked against exact DFS brute force.

---

## 4. Independent Zero-Shared-Code Clean-Room Stress Test

An independent clean-room implementation of `PROOF.md` using `networkx.PlanarEmbedding` (zero code shared with `verify.py`) was written in `/tmp/cleanroom_dmtcs586.py`, run against raw brute-force `nx.all_simple_paths`, and deleted afterward. It tested:
1. **450 random general planar graphs** (2-, 3-, and 4-colored triangulations with random edge deletions, attached dead-end trees/bridges, cut vertices, and isolated vertices).
2. **150 adversarial non-biconnected Case-B graphs** ($\deg(s), \deg(t) \in \{2, 3\}$ including digon boundary cycles, dangling trees inside $F_s$ and $F_t$, cut vertices, bridges, 2- and 3-colored).
3. **40 embedding-flip invariance trials** across a 2-cut `{2, 4}` where Embedding A places $(s, t)$ on a shared face (Case A) and Embedding B separates them (Case B), verifying identical answers matching raw brute force on both embeddings.
4. **4 explicit hand-crafted edge cases:** bridge separating two cycles containing $s$ and $t$ (Case B NO); Case B with $d_s = d_t = 2$ and length-2 shared neighbor $w_u = w'_{u'}$ (YES); Case A with dead-end trees on $s, t$ and internal cut vertices (YES); disconnected $G_{12}$ with isolated vertices and distinct components of $G_{12} - \{s, t\}$ (YES).
5. **6 positive and negative multi-turn spirals** (`dir = +1, -1`, `turns = 2, 3, 4`, with $d_s = d_t = 2$ and dangling trees).

**Verbatim clean-room stdout (`exit 0`, `0` mismatches across all 650 tests):**
```text
CLEANROOM_GENERAL_PLANAR_OK trials=450 yes=67 stats={'direct': 46, 'diff_comp': 0, 'caseA': 11, 'caseB': 10, 'max_iters': 2, 'max_abs_k': 0}
CLEANROOM_NONBICONNECTED_CASEB_OK trials=150 yes=11 stats={'direct': 0, 'diff_comp': 0, 'caseA': 3, 'caseB': 8, 'max_iters': 2, 'max_abs_k': 1}
CLEANROOM_EMBEDDING_FLIPS_OK trials=40 yes=9 embA_caseA=9 embB_caseB=9
CLEANROOM_EDGE_CASES_OK cases=4
CLEANROOM_SPIRALS_OK dir=+1,t=2:k=2,it=2 | dir=+1,t=3:k=3,it=3 | dir=+1,t=4:k=4,it=4 | dir=-1,t=2:k=1,it=3 | dir=-1,t=3:k=2,it=3 | dir=-1,t=4:k=3,it=4
ALL_CLEANROOM_TESTS_PASSED
```

---

## 5. Minor Non-Blocking Notes

1. `verify.py:6` and `verify.py:991` label structured Case 2 (`C_4` with `diff_comp`) as `"disconnected G_{12}"`, whereas $G_{12}$ itself is connected and $G_{12} - \{s, t\}$ is disconnected (genuinely disconnected $G_{12}$ with isolated vertices was verified in our clean-room test).
2. `PROOF.md:3,11,170` write the standard planar bound $m \le 3n - 6$ without separately noting the trivial $n = 2$ edge case ($m \le 1$, where no two distinct-color $s$-$t$ paths can exist in a simple graph).

Neither item affects mathematical correctness or verification integrity. **Verdict: PASS.**
