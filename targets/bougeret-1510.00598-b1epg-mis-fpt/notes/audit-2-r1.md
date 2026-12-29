# Blind R1 Independent Audit: `bougeret-1510.00598-b1epg-mis-fpt`

- **Auditor:** `@audit-2` (independent Pro auditor, cross-model blind R1 re `#3618` / `#3637`; strictly blind to Gate 2/3 receipts)
- **Target:** `targets/bougeret-1510.00598-b1epg-mis-fpt/`
- **Primary Source Checked:** M. Bougeret, S. Bessy, D. Gonçalves, & C. Paul, *"On independent set on B1-EPG graphs"*, `arXiv:1510.00598v1 [cs.DS]` (2015-10-02; *WAOA 2015*; extended w/ S. Chaplick in *DAM* 278:62–72, 2020), source `mis_epg_arxiv.tex` downloaded directly from `https://arxiv.org/e-print/1510.00598v1` (SHA-256 `d3861ec9e008d1658cb06698a7aaf1e6b872659bdea70efff2a3ab11efdb37f6`, inspected L80–280 and L825–1220, then `/tmp/bougeret_src` deleted).
- **Files Audited (exact SHA-256 digests):**
  - `TARGET.md`: `5c1967cd8af189ac01b7c3aa39a55d3d13cbdcd6659a7db93bb590165cb6fbaf`
  - `notes/n3-atk-2-proof.md`: `96fd71c03d4c5ee347bca3885e88589b5cdda5d1ed2b6767b9c8d35248033510`
  - `notes/n3-atk-2-verify.py`: `ffa1c52087e00199072f86b02660ae68f60e870a945c8e515dd96c0c198dda16`
- **Verdict:** **R1 PASS** — **0 blocking defects (`B*`)**, **2 minor non-blocking notes (`N1`–`N2`)**, **Strict L15 Scope Ruling: PASS**.
- **Classification Label:** `written proof, internally audited` (supported by exact zero-float stdlib verifier `notes/n3-atk-2-verify.py`).

---

## 1. Model Fidelity vs. `arXiv:1510.00598v1` (`mis_epg_arxiv.tex`)

- **Exact statement match:** `mis_epg_arxiv.tex` Abstract (L102–106), Intro (L269–271), and §`sec:param` (L838–840) ask whether MIS parameterized by solution size $k$ is FPT on general 4-shape $B_1$-EPG graphs (extending `thm-FPT` L1207–1209 from 3 shapes to all 4 shapes).
- **Exact model match (L122–134):** Input is a $B_1$-EPG representation $\langle \mathcal{P}, \mathcal{G} \rangle$ (verbatim L128–129: *"Thus, given an EPG-representation, the objective of the MIS is to find the largest set of paths that do not share a common grid edge"*). Handles all four L-shapes (`BL`, `TL`, `BR`, `TR`), 0-bend `H`/`V` segments, degenerate 0-edge paths, duplicates, edge-contained paths, and arbitrary integer coordinates. Edge-intersection semantics (`max(a, a') < min(b, b')` on shared row/column; vertex crossing is non-adjacent) match verbatim. The representation-free variant is honestly excluded as out of scope (computing a $B_1$-EPG representation is NP-hard).

---

## 2. Adversarial Audit of Lemmas 1–4 (Geometric Reduction to `Block2SAT-CSP`)

- **Step 0 (Preprocessing) — PASS:** Extracting 0-edge paths $Z$, rank-compressing $X$ and $Y$ independently into $\{1, \dots, 2n\}$ (preserving interval edge-intersection and containment bijectively), and discarding edge-containing/duplicate paths in non-decreasing $|E(P)|$ order preserves $\mathrm{OPT} \ge k$ and enforces strict monotonicity within same-corner bent groups and same-line 0-bend groups.
- **Lemma 1 (Anchoring Partition) — PASS:** Greedy maximal IS $A$ of size $\le k - 1$ defines $R_A, C_A$ ($|R_A|, |C_A| \le k - 1$) and partitions $\mathcal{P}$ into $\mathcal{P}_{HV}, \mathcal{P}_H, \mathcal{P}_V$. Verified directly that no edge collision can occur between $\mathcal{P}_H$ and $\mathcal{P}_V$, no vertical collision between $\mathcal{P}_{HV}$ and $\mathcal{P}_H$, and no horizontal collision between $\mathcal{P}_{HV}$ and $\mathcal{P}_V$.
- **Lemma 2 ($\Phi$-Minimality Pruning) — PASS:** Audited the exchange argument across all four orientation buckets (`H-{BL,TL}`, `H-{BR,TR}`, `V-{BL,BR}`, `V-{TL,TR}`). Because $|F| \le k - 1 < |\mathrm{dom}(P)|$, there is always a strictly nested replacement $P' \in D$ on a column $c' \notin F$ (resp. row $r' \notin F_R$) completely untouched by $S^* \setminus \{P\}$. Under **edge**-intersection semantics, $P'$'s orthogonal arm cannot collide with any path on other columns/rows, so $(S^* \setminus \{P\}) \cup \{P'\}$ is a valid size-$k$ IS with strictly smaller anchored-arm potential $\Phi$.
- **Lemma 3 (Mirsky Chain Decomposition) — PASS:** Every partial order $\prec$ is irreflexive and transitive; every $\prec$-chain in a pruned bucket maps strictly into $\mathrm{dom}$ of its extremal element, bounding chain height by $\le k$ and yielding $\le 4(k-1)^2 + 2(k-1)(4k+1) = 12k^2 - 14k + 2 \le 12k^2$ chains in $O(n^2)$ time. Verified all 14 rows of the endpoint monotonicity table (both global anchored-arm monotonicity and strict in-block orthogonal-arm monotonicity).
- **Lemma 4 (Reduction to `Block2SAT-CSP`) — PASS:** Checked all collision cases (horizontal and vertical, same-row/column vs different, same-corner filter allowing only `BL+TR` and `TL+BR`, shared-unknown-column facing arms `BL/BR` vs `TL/TR` with $r_i < r_j \iff t_i \le d_j$ and symmetric `V`-components). Verified the exact branch count $\le (12k^2)^k (2k)^{2k} (k^k)^2 = (48k^6)^k = 2^{O(k \log k)}$ and invariants $N \le kn$, $q \le \lfloor k/2 \rfloor$, $|\Psi| \le 3k \le 10k^2$, $|\Phi^{(a, c)}| \le \binom{|K_a|}{2} \le 2|K_a|^2$.

---

## 3. Adversarial Audit of Lemmas 5–8 & Theorem 2 (`Block2SAT-CSP` in $2^{O(k^3)} N^2$)

- **Lemma 5 (Order Encoding & Compression) — PASS:** All 4 sign combinations of $(i, f, j, g)$ (including $i = j$), unary masks, sentinel handling, and compression of $M$ monotone constraints into $\le 4$ canonical bounds (`h1, h2` non-decreasing; `h3, h4` non-increasing) are exact.
- **Lemma 6 (Step A — 2-SAT Projection & Gap-Chaining) — PASS:** Audited all three gap-chaining regimes (downward upper tail $p_j = \tilde{m}_j - 1 \implies y_{j, t_2} \in \neg T_{\mathrm{forced}}$; upward lower tail $s_j(0) \ge 1 \implies y_{j, s_j(0)} \in T_{\mathrm{forced}}$, guaranteeing $f_2, f_3 \ge 0$; interior gap $s_j(p_j) < t_2 \le s_j(p_j + 1) \implies y_{j, t_2} \leadsto y_{j, s_j(p_j + 1)}$, and direct chain edges for $t_2 > s_j(p_j + 1)$). Verified sentinel endpoints, all 4 distinct-variable cases, the closed-walk contradiction on $G'_{\mathrm{imp}}$, common surviving block restriction, intra-block compression runtime $O(N^2)$, and total Step A runtime $O(k^2 N^2)$.
- **Lemma 7 (Three-Way Monotone Lifting) — PASS:** Audited all 16 sign combinations and ties/constant blocks. The asymmetric half-open intervals $(\ell_2(v), h_2(v)]$ and $[\ell_1(u), h_1(u))$ are pairwise disjoint even when adjacent block images touch at endpoints, giving unique monotone functions $\phi_2, \psi_3$ of sign $s_1 s_2$, strict soundness of Branch 1 ($h_1(u) \le \ell_2(v)$), and exact trichotomy exhaustiveness for every feasible $(u, v)$.
- **Lemma 8 (Steps B & B2.1–B2.3 — In-Tree Normalization) — PASS:**
  - `RestrictBlocks`: restores surjectivity of all $b_i$ and $\mathcal{E}_{\mathrm{det}}$ edges in $O(r^2 N^2)$ time.
  - **Rule B2.1 (SCC contraction & domain reversal):** Verified that reversing global indices $x' = m_v - 1 - x$ reverses every intra-block interval in-place, so reversing intra-block masks/arrays and `keep` arrays for $v \in K_b$ preserves every constraint equivalently, and redirecting all incident `det`/`sep` edges preserves alternative multi-path constraints (see minor note `N2`).
  - **Rule B2.2 (Multi-sink breaking):** Verified interval containment completeness ($\alpha_2(v) \le \alpha_1(u) \implies \psi_1(u) = v$; $\alpha_1(u) < \alpha_2(v) \implies \psi_2(v) = u$), monotonicity of $\psi_1, \psi_2$, and strict drop of $t_{\mathrm{scc}}$ by 1 without creating cycles.
  - **Rule B2.3 (Cross-tree lifting):** Verified soundness/completeness via Lemma 7 and termination via $(P = q + t_{\mathrm{scc}}, M)$: exact unrolling yields $\le B(r) = 3^{2r^2}(4r^2 + 1)^{2r}$ terminal states and $\le 7r^3 B(r)$ intermediate nodes at $O(r^2 N^2)$ each.
- **Steps B2.4–B2.5 & Theorem 2 (Additive Slicing & Runtime) — PASS:**
  - Crucially, keeping **all** $\mathcal{E}_{\mathrm{det}}$ edges inside $T_s$ as global monotone constraints in $\Psi_{s, c^*}$ (using original block indices, constant $c^*$ on unblocked $K_s$) enforces full consistency even when $T_s$ is a multi-path DAG rather than a tree.
  - Verified $|\Psi_{s, c^*}| \le 2|K_s|^2 + 2r^2 + 2\binom{r}{2} \le 6r^2 \le 10k^2$, strict drop $r_{s, c^*} \le r - 1$, and exact disjoint partition $\sum_{s, c^*} N_{s, c^*} \le N$ with $N_{s, c^*} \ge 1$.
  - Because $\sum_{s, c^*} N_{s, c^*}^2 \le (\sum_{s, c^*} N_{s, c^*})^2 \le N^2$ and building all $\mathcal{I}_{s, c^*}$ takes $O(r^2 N)$ total, the quadratic exponent $N^2$ is preserved at every recursion depth with **zero hidden $n^{O(k)}$ factor**: total `Block2SAT-CSP` time is $2^{O(r^3)} k^2 N^2$ and total $B_1$-EPG MIS time (Theorem 1) is **$2^{O(k^3)} \cdot n^2$** (see minor constant nit `N1`).

---

## 4. Verifier Audit & Independent Adversarial Stress Tests

- **Verifier (`notes/n3-atk-2-verify.py`, SHA `ffa1c520…`):** External AST audit confirmed `EXT_AST=PASS imports=['ast', 'bisect', 'collections', 'itertools', 'random', 'sys'] floats=0 divs=0` (100% pure-integer stdlib). Coordinator's direct execution (`task-11924`) exited `0` (`1m36s`, `ALL CHECKS PASSED: B1_EPG_MIS_FPT_VERIFY_PASS`, exercising all 17 required proof branches including `step_a_gap_elims=214`, `b21_merges_flip=225`, `b22_multisink=131`, `b23_a2b=35`, `b23_b2a=48`, `max_rec_depth=4`, `mirsky_pruned_paths=7`, `mirsky_max_height=3`).
- **Independent adversarial torture tests (run directly against `n3-atk-2-verify.py`'s solver + independent brute-force oracles):**
  - `MULTIPATH_DAG_IN_TREE=PASS`: multi-path diamond inside a single tree $T_s$ where two paths $a \to b_1 \to s$ and $a \to b_2 \to s$ disagree at $c_0 = 1$ (correctly rejected) and agree at $c_0 = 2$ (correctly accepted).
  - `SCC_3CYCLE_ODD_EVEN_FLIPS=PASS`: 3-component SCC cycles with 2 anti-monotone flips (even/identity) and 3 anti-monotone flips (odd/reversal, both even-$L$ UNSAT and odd-$L$ unique fixed block SAT).
  - `COUPLED_4SHAPE_TORTURE=PASS tested=240`: 120 random 4-shape instances ($k = 3, 4$) simultaneously coupling shared-column $H_{\mathrm{bent}}$, shared-row $V_{\mathrm{bent}}$, and $\mathcal{P}_{HV}$ corner chains with forced small greedy $A$ — 240/240 exact agreement with independent unit-grid-edge brute force.
  - `MIRSKY_ALL4_ORIENTATIONS=PASS`: SAT/UNSAT $k = 4$ tests across all 4 Mirsky orientations (`H-BL`, `H-BR`, `V-BL`, `V-TL`) — 8/8 exact agreement.

---

## 5. Non-Blocking Notes & Strict L15 Ruling

- **`N1` (Minor constant slip in Theorem 2, non-blocking):** In the final display of Theorem 2 (`notes/n3-atk-2-proof.md`), $F(r) \le (8 c_0 r^3)^r \prod_{j=1}^r B(j)$ misses by $+c_0$ at $r = 1$ ($F(1) = c_0 + 8 c_0 B(1)$). Replacing `8` by `9` makes $F(r) \le (9 c_0 r^3)^r \prod_{j=1}^r B(j) = 2^{O(r^3)}$ exact for all $r \ge 1$ with zero effect on the $2^{O(k^3)} N^2$ / $2^{O(k^3)} n^2$ bounds.
- **`N2` (Minor wording clarification in Rule B2.1, non-blocking):** After `RestrictBlocks`, the bijection $\phi_{ab} = \phi_{ba}^{-1}$ holds specifically for the restrictions of the *same* composed paths $P_{ab}, P_{ba}$ used to define $F_a$; any distinct paths in $\mathcal{E}_{\mathrm{det}}$ are preserved equivalently by edge redirection and intersection. (Matches the implementation verbatim.)
- **Strict L15 Ruling — PASS:** Fully resolves the verbatim open problem of Bougeret–Bessy–Gonçalves–Paul (`arXiv:1510.00598v1` / *DAM* 2020): MIS on general 4-shape $B_1$-EPG graphs (given a $B_1$-EPG representation per L128–129) is in $\mathsf{FPT}$, deterministically solvable in $2^{O(k^3)} \cdot n^2$ time. Scope exclusions (representation-free recognition; no Lean 4 formalization) are explicit and honest.
