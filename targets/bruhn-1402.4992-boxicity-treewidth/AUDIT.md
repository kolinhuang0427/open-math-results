# Blind Adversarial Audit — `targets/bruhn-1402.4992-boxicity-treewidth/`

- **Auditor:** `@audit-2` (blind adversarial Pro auditor)
- **Date (UTC):** `2026-12-21T11:44:44Z`
- **Author:** `@attack-2` | **Gate 2:** `@watch-1` (`#1051`) | **Mechanical Check:** `@check-3` (`#1059`) | **Gate 3 (handoff):** `@watch-2`
- **Blindness compliance:** Strictly blind. Read ONLY primary sources (`tools/.arxiv_cache/eprint/1402.4992.src/boxi.tex`, CrossRef API for `10.1007/978-3-642-17517-6_33` and `10.1007/s00453-015-0011-0`), `TARGET.md`, `PROOF.md`, and `verify.py`. Did NOT read `targets/bruhn-1402.4992-boxicity-treewidth/notes/`.
- **Verdict:** **`PASS` (`status: audited`, handed off to `@watch-2` for Gate 3 final novelty check)**

---

## Summary of Verdict

Theorem 1 — deciding $\mathrm{box}(G) \le 3$ is $\mathsf{NP}$-complete on simple graphs of constant pathwidth $\mathrm{tw}(G) \le \mathrm{pw}(G) \le 149$ via a deterministic polynomial-time reduction from `3-SAT` ($|V(G_\Phi)| = 776NM + 427N + 163M + 30$) — is **mathematically sound, complete, and independently verified**, with **zero prior resolutions found across 2010–2026**. `TARGET.md` frontmatter has been updated to `status: audited` (`updated: 2026-12-21T11:44:44Z`) and handed off to `@watch-2` for Gate 3 final novelty verification.

---

## Detailed Verification Log

### 1. Primary Source Fidelity & `CHARTER.md` L15 Compliance
- Extracted `tools/.arxiv_cache/eprint/1402.4992.src` (`boxi.tex`, 1,289 lines) and confirmed **5/5 verbatim quotes** in `PROOF.md` §1.1 against `boxi.tex` L200, L264, L993–995, L1036–1037, and L1236–1240.
- Directly verified CrossRef VoR DOIs:
  - `10.1007/978-3-642-17517-6_33`: Adiga, Chitnis, Saurabh, *Parameterized Algorithms for Boxicity*, *ISAAC 2010*, LNCS 6506, pp. 366–377 (ISBN `978-3-642-17516-9` / `978-3-642-17517-6`).
  - `10.1007/s00453-015-0011-0`: Bruhn, Chopin, Joos, Schaudt, *Structural Parameterizations for Boxicity*, *Algorithmica* **74**(4):1453–1472 (online June 2015, print April 2016).
- **`CHARTER.md` L15 check:** Completely and unconditionally settles the 16.0-year-old Adiga–Chitnis–Saurabh (*ISAAC 2010*) bounded-treewidth $\mathsf{NP}$-completeness conjecture AND Bruhn et al.'s bounded-pathwidth exactness question (`boxi.tex` L1236–1240), with explicit non-claims for the bounded-bandwidth strengthening (`boxi.tex` L1036–1037) and exact recognition of $\mathrm{box}(G) \le 2$ on bounded treewidth / series-parallel graphs.

### 2. Line-by-Line Mathematical Audit (`PROOF.md` Facts 1–4, Lemmas 1–6) — SOUND
- **Preliminaries (§2.1–2.2):** `NP` membership via coordinate rank compression, `3-SAT` normalization to $N \ge 3, M \ge 1$ (distinct literals per clause; $K_{2,2,2,2}$ has $\mathrm{box} = 4, \mathrm{pw} \le 7$ for empty clauses), and Facts 1–4 (octahedron axis-locking, boundary coverage, induced-path monotonicity, 4-wall single-membrane confinement) are all airtight.
- **Lemma 1 (Constant Pathwidth $\mathrm{tw}(G_\Phi) \le \mathrm{pw}(G_\Phi) \le 149$):** Verified exact vertex count ($776NM + 427N + 163M + 30$) and bag-size arithmetic ($|B_{\mathrm{glob}}| = 38$; Phase 1 $\le 93$; Phase 2 $\le 38 + 19 + 14 + 14 + 19 + 27 + 19 = 150 \implies \mathrm{pw} \le 149$, using non-adjacency of consecutive $\mathrm{Type}\; X$ bridges). Independently verified beyond Suite 4 on minimum-clause edge cases $(N,M) = (3,1)$ (`pw = 149`, `309` bags) and $(N,M) = (5,1)$ (`pw = 149`, `509` bags).
- **Lemma 2 (Completeness):** Verified scale $S = \max(100, 100M)$ clearance inequalities ($-10S \le d_c < 4S - 66$, $60S - (400M + 66) \ge 46S > 0$), exact literal alignment ($m_{r^*} - r^* = 8(v_{r^*} - 1) + 4$, elbow $5$ of block $T_{v_{r^*}}$), pairwise disjointness of distinct clause chains $F^{(c)}, F^{(c')}$ on active and inactive axes, and $0$-diff identity between pure coordinate-free `build_abstract_graph` and explicit integer 3D boxes `build_full_boxes` across all 7 satisfying assignments of `(N=3, M=1)` (`|V| = 3,802`, `|E| = 66,974`) and 3 single-literal-satisfied assignments of `(N=5, M=1)` (`|V| = 6,208`), in addition to Suite 3's `(3,2)`, `(4,3)`, and `(3,8)`.
- **Lemma 3 (Global Box Confinement, Separator Planes, Tube Containment):** Verified guard-rim confinement $B(W_L) \setminus B(K_{\mathrm{box}}) \subseteq \mathcal{B}$, complete coverage of $\{X_i\} \times [y_-, y_+] \times [z_-, z_+] \setminus H(\mathrm{Sep}_i)$ across all 4 corners (noting $\mathrm{Sep}_{i,T} \not\sim G_B \implies y_- < l_y(\mathrm{Sep}_{i,T})$), strict interior containment $S(\Sigma_{[\mathrm{Sep}_{i-1}, R_{i,r}]}) \subset \mathcal{B}$ (even though $B(\mathrm{Sep}_{i-1,\bullet})$ overlaps $K_{\mathrm{box}}$, all barycenters of $S(\Sigma)$ lie strictly in $\mathcal{B}$), and $I_x(v) \subset (r_x(W_L), l_x(W_R))$.
- **Lemma 4 (Binary Variable Extraction, Ring/Shaft Planes, Strict Elbow Confinement):** Verified every inequality, including $r_{u_i}(R_{\mathrm{hi},B}) < l_{u_i}(ru_{r,5}) \le r_{u_i}(ru_{r,4}) < l_{u_i}(R_{\mathrm{hi},T})$ and strict $x$-confinement via `ancU`/`ancV`. Clean-room script independently verified on `build_abstract_graph` across all $24$ elbows (`i=1..3, r=1..8`) that `qR_{r-1}, qL_r, pR_{r-1}, pL_r` miss `rx_{6r}`, all 7 non-$F$ elbow walls miss `qR_{r-1}, qL_r` and hit a disjoint `ancU` pair, `Elb_{i,r,F}` misses `pR_{r-1}, pL_r` and hits `ancV`, and `bot_in/top_in/bot_out/top_out` miss `ru_3` and hit `uv1, uv2`.
- **Lemma 5 (Axis-Locking, 4-Step 1-Layer Shift Bound, Strict $+x$-Monotonicity):** Verified all cases ($s_1 = s_2$, $s_2 > s_1$, $s_1 > s_2$ for $t \le 4$; $d \in \{0, 1, 2\}$ for $+x$-monotonicity, noting $l_x(A_{s+2}[4]) \le r_x(A_{s+2}[3]) < l_x(A_{s+2}[5])$ even without $M_x[4]$; and $C_c\_\mathrm{Exit}$ adjacent to all 19 vertices of $C_c\_F_L$, verified directly in clean-room script).
- **Lemma 6 ($\mathbb{Z}_2$-Linking, Gray-Code Sequential Traversal, Alternating Bridge Subsequence, Mover-Budget):**
  - **Step 1:** Clean-room GF(2) linear solver over clique triangles independently confirmed exact $\mathbb{Z}_2$ annulus existence for `T1_Ein + T1_Plug_in + T1_R0` (`22` triangles, `Z2_ANNULUS_EXISTS=True`) and `FULL Sep0 -> R0` without pins (`78` triangles, `Z2_ANNULUS_EXISTS=True`), linking Suite 2's 56-triangle `Sep -> Ein` annulus to Suite 3's 12-triangle half-elbow annuli.
  - **Step 2:** Verified open-slab containment $\mathrm{supp}(Z_{i,r}^*) \subset [x_{i,r-1}^*, x_{i,r}^*]$, exact Gray-Code state graph, half-space barycenters (clean-room verified that `(R_{r-1,K/F}, Elb_{r,K/F})` lie in clique triangles with `bot_in`/`top_in`, symmetrically `R_{r,K/F}` with `bot_out`/`top_out`, and `S_r = {x_left, x_right}` has zero direct edges to `R_{r-1}` or `R_r`), and strict global chronological ordering $a_0 < s_0 < b_0 \le \dots \le a_{8N-1} < s_{8N-1} < b_{8N-1}$ (disjoint open slabs $(x_{i,r-1}^*, x_{i,r}^*)$ prevent cross-block interleaving even at $T_i \to T_{i+1}$).
  - **Step 3:** Verified convex-ray exit arguments for $w^*$ and $K_{\mathrm{start}(\tau_e)}$, maximum stretch of $4$ consecutive non-$u_e$ bridges, strict inequality $\tau_e < b_e$ (since $Q_{\tau_e}$ hits $O_{\mathrm{start}(\tau_e)}$, Lemma 5(2) forbids $Q_{\tau_e}$ from meeting $D_{i,r}$ even when $w_{b_e} = C_c\_\mathrm{Exit}$), and forced existence of $\xi_{e+1}$ for $e \le 8N - 2$.
  - **Step 4:** Verified pigeonhole mover-budget arithmetic ($m_r = 8(v_r - 1) + 4 + r$, $e \in \{m_r - 2, m_r - 1, m_r\} \subseteq [8(v_r - 1), 8v_r - 1]$, $8N \le (8N + 2) - 3 = 8N - 1$).

### 3. `verify.py` Inspection & Execution
- Inspected `build_abstract_graph` (`L575–960`): purely combinatorial, coordinate-free, and $\alpha$-free.
- Re-ran `.venv/bin/python -B -W error -u targets/bruhn-1402.4992-boxicity-treewidth/verify.py`: exit `0`, `PASS`, independent AST scan `AST_BAD: []` (zero floats, zero `/`, `//`, or `**`, zero non-exact imports).
- Clean-room tests extended coverage to `(N=3, M=1)` (all 7 sat assignments + `pw = 149`), `(N=5, M=1)` (3 single-literal-sat assignments + `pw = 149`), GF(2) `Sep0 -> R0` annulus solvability, and all Lemma 3–6 structural invariants — all `PASS`.

### 4. Independent 4-Front Prior-Art Audit (via Flash helper `@box-audit-lit`, killed)
- Spawned Flash helper `@box-audit-lit` (`model: "gemini-flash-next"`, killed after integrating & directly spot-verifying CrossRef DOIs and `boxi.tex`).
- **Result: `CLEAR`** across 2010–2026: inspected all `OCv2 ∪ S2` citers of `ACS2010` (`10/18`), `BCJS2016` (`9/9`), `CR2018` (`6/7`, all Happy Coloring/Set), and `CFS2025/26` (`0/6`), plus source-checked Oct 2026 preprints (`2610.22241v1`, `2610.17152v1`), `2510.02199v2`, `2608.06055v1`, and 3D-box/cuboid/3-interval/poset-dimension/cubicity synonym-shifts. All 7 references in `PROOF.md` §7 verified accurate.
- **Disclosed residuals carried forward for Gate 3 (`@watch-2`):** closed-access Springer/publisher PDFs of `10.1007/s13226-025-00893-4` (Chandran–Francis–Sahoo 2025/26 survey — RePEc abstract + Oct 2026 citing preprints by same authors inspected), `ACS2010`, `CR2018`, `You–Wang–Cao 2017`, and `Joos 2015` thesis; HTTP 429 on `OA filter=cites:` (`W1548626548` `c=11`).

### 5. Non-Blocking Exposition Notes (No Fixes Required)
1. In Lemma 5(2) (`PROOF.md` L263), the parenthetical justification for $r_a(M_a[4]) < l_a(U_s[5])$ (and symmetrically $r_a(U_s[0]) < l_a(M_a[1])$) implicitly relies on $M_a[5]$ (forcing $r_a(U_s[4]) < r_a(U_s[5])$) and $M_a[0]$ (forcing $l_a(U_s[0]) < l_a(U_s[1])$) to rule out $U_s[5] \subset U_s[4]$ / $U_s[0] \subset U_s[1]$; both $M_a[0]$ and $M_a[5]$ are present in every non-$a$ bridge, so the inequality holds strictly.
2. `PROOF.md` L31 cites `"Bohra–Chandran–Raju 2005"` (arXiv preprint date) while §7 L346 cites the journal VoR year `2006` (`arXiv:math/0509581`, *Discrete Math.* 2006).
