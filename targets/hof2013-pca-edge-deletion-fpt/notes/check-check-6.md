# Independent Verification Report (`check-6`): `targets/hof2013-pca-edge-deletion-fpt/`

- **Target:** van 't Hof & Villanger (*Algorithmica* **65**(4):845–867, 2013, `doi:10.1007/s00453-012-9661-3`) / Crespelle–Drange–Fomin–Golovach (*CSR* **48**:100556, 2023, `doi:10.1016/j.cosrev.2023.100556`, `arXiv:2001.06867v2` L623–625) — `Proper Circular-Arc Edge Deletion ∈ FPT(k)` in $2^{O(k\log k)} n^7$.
- **Verifier:** `check-6` (Flash, independent).
- **Verdict:** **PASS** (zero mathematical bugs, zero code bugs, zero mismatches across every check; 2 tiny non-blocking editorial nits noted below for camera-ready polish / blind Pro audit!).

## 1. Protocol & Purity Verification
- `targets/hof2013-pca-edge-deletion-fpt/notes/check-check-6.py` was written from scratch and passed **before** reading `verify.py`.
- AST purity checks:
  - `notes/check-check-6.py`: `0` float, `0` complex, `0` `ast.Div`.
  - `verify.py`: `0` float, `0` complex, `0` `ast.Div`.
- Execution:
  - `.venv/bin/python -B -W error -u targets/hof2013-pca-edge-deletion-fpt/notes/check-check-6.py` -> **exit `0`**.
  - `.venv/bin/python -B -W error -u targets/hof2013-pca-edge-deletion-fpt/verify.py` -> **exit `0`**.

## 2. Independent Structural & Mathematical Checks (`notes/check-check-6.py` + `PROOF.md` Audit)
- **`[F_small & Prop 1.3(4)] PASS`:**
  - All `10/10` graphs in $\mathcal{F}_{\text{small}} = \{C_3^*, \overline{C_4^*}, C_5^*, C_6, S_3, \overline{S_3^*}, F_1, F_2, F_3, F_4\}$ match the exact `(v, e, non-e)` counts in `PROOF.md` L22–31, are **not** `co-PCA` by direct Tucker (1974) check, and are **minimal** (every proper induced subgraph $H - v$ **is** `co-PCA`).
  - Empirically verified `Prop 1.3(4)` (`cor:reduced-non-bipartite`, confirmed twin-free-not-required in `2202.00854.src` L751–755 & L980–982 by `gate-3` `#1900` and `triage-3` `#1903`) on **`850/850`** random non-bipartite connected co-connected $\mathcal{F}_{\text{small}}$-free graphs ($n = 7..10$, **`twins_hit = 441`**, `0` violations) + **`300/300`** adversarial $C_{13} + C_7$ attachments (`0` violations).
- **`[Lemma 2.1 even-hole bound] PASS`:** Line-by-line proof audit airtight (both bipartite $\mathbb{F}_2$ cycle-space span and non-bipartite shortest odd cycle $O$ cases); `600/600` random trials ($k \in \{1, 2, 3\}, 2\ell \in \{6, 8, 10, 12, 14\}$) + sharpness ($C_6 + 1$ chord `co-PCA`, $C_8 + 1$ chord never `co-PCA`).
- **`[Lemma 2.2 P4-BFS even-hole finder]`:** Line-by-line proof & `verify.py` L441–476 exact.
- **`[Lemma 2.3 & Cor. 2.4 Universal-Vertex Killer]`:** Line-by-line proof airtight ($I_u = S^1$ forces clique; proper $I_u = [\ell_u, r_u]$ covers $H$ with 2 cliques $K_1, K_2$; disjoint $\{w u : u \in N_w\}$ forces $|D| \le k$ and $N_w \cap V(O) \ne \emptyset$).
- **`[Lemma 2.5 layer partition & dist <= 2 banding] PASS`:** Line-by-line proof airtight (all 3 cases $B_0B_j$, $A_0B_j$, $A_0A_j$ incl. $j=3$ induced $C_6$); `25/25` random $\mathcal{F}_{\text{small}}$-free non-bipartite $C_1$ graphs ($L \in \{7, 9, 11, 13\}$) satisfied $|N_O(x)| \in \{1, 2\}$ and $\mathrm{dist}_L \le 2$.
- **`[Lemma 2.6 constants, cluster DP & gap bounds] PASS`:** Exact arithmetic for $k = 1..10$ ($\Delta = 4k + 22$, $W_{\max} = 8k^2 + 40k - 22$, $L_{\max} = 8k^2 + 40k + 30$, $|\bigcup P_a| \le 8k^2 + 40k - 1$, $\ge 32$ untouched layers outside $\bigcup P_a$, `prev_r = max(0, p - 22)` leaves $21$ untouched interior layers and $20$ untouched wrap-around layers across cut `0` — both needing $\lceil 21/2 \rceil = 11 > 4$ hops!). Checked `Lemma 2.6(4)` (`if` & `only if`, incl. co-connectedness via untouched $v_5, v_{L-5}$ and radius-4 containment inside $W_a$ for $\{C_3, C_5, C_6, F_1, F_2, F_3\}$; $C_3$ catches $\overline{C_4^*}, S_3, \overline{S_3^*}, F_4$).
- **Code audit of `verify.py` (L1–1251):** Verified `find_C3`, `find_C3_star`, `find_co_C4_star`, `find_C5`, `find_C5_star`, `find_C6`, `find_S3`, `find_net`, `find_co_S3_star`, `find_F1`, `find_F2`, `find_F3_or_F4` (incl. symmetry guards `v1 > v3`, `v1 > v4`), `find_even_hole_ge6`, `find_claw`, `find_shortest_hole_ge4`, `proper_interval_edge_deletion`, `find_shortest_odd_cycle`, `solve_local_window` (radius-4 ball, buffer exclusion, `D`-pair exclusion, triangle prune), `solve_subcase_4b` (`w_max`, `max_cut`, `win_cache` key `(smask, (p + cut) % L, q - p)`, `prev_r = max(0, p - 22)`), and `solve_connected` (`Rule 1`, `Case 2`, `Case 3`, `Subcase 4a`, `Subcase 4b`). All exact!

## 3. Verification Runs & Independent Stress Tests (`0` mismatches)
- **Author `verify.py` (exit `0`):**
  - `Test 1`: All `10` $\mathcal{F}_{\text{small}}$ fast bitmask detectors match brute-force isomorphism (`10` self + `40x10` random).
  - `Test 2`: `140` random graphs vs brute force (`84` YES with verified witnesses, `56` NO, `0` mismatches).
  - `Test 3`: `21` adversarial cases (all branches, non-Helly `PCA`, $C_8, C_{10}$, blown-up $C_7$, half-graph, $2K_1, K_2$, disconnected).
  - `Test 4`: Subcase 4b Circular Cluster DP on $L = 35$ ($N = 71$) and $L = 45$ ($N = 93$) with half-graph & 2 distant clusters (`A1`, `A2_k3`, `B_k4`).
- **Additional independent adversarial stress tests (`check-6`, `0` mismatches):**
  - **Independent Tucker-1974 brute-force oracle fuzz (bypassing `verify.is_pca`!):** `160/160` graphs ($n \in \{6..9\}, k \in \{1..3\}$, incl. near-$\overline{C_7^*}$ and near-$\overline{C_8}$ perturbations): `YES=123, NO=37, mismatches=0`, every witness certified directly by `is_pca_by_tucker_exact`.
  - **Real end-to-end Subcase 4b (`L = 79, k = 1`, NO `l_max_override`!):** `solve_connected(g79, 1)` returned valid witness `[(29, 79)]` (`4.17s`), certified `PCA`.
  - **Wrap-around `cut = 0` cluster (`L = 35`, layers `34` & `0` size `1`, $D = K_2, k = 2$):** `[(67, 68), (0, 69)]`, certified `PCA`.
  - **Rotation invariance of `solve_subcase_4b` (`L = 35`, shifted by `10`):** both returned valid `k = 2` witnesses (`[(10, 37), (10, 38)]`, `[(20, 37), (20, 38)]`), certified `PCA`.
  - **Random $L = 35$ non-uniform $C_1 + D = 2$ Subcase 4b stress (`150` trials, $k = 3$):** every witness certified connected, co-connected, non-bipartite, $\mathcal{F}_{\text{small}}$-free, and $C_{\text{odd}}^*$-free.
  - **Targeted `solve_local_window` `C_6`-kill & `D = 3K_1`:** `k = 3` returned `[(20, 68), (21, 69), (22, 69)]` (certified `PCA`), `k = 2` returned `None`, `D = 3K_1` (`k = 3`) returned `[(20, 68), (20, 69), (20, 70)]` (certified `PCA`), simple `C_{35} + K_2` `[10, 13]` (`k = 3`) returned `[(10, 35), (11, 36)]` (certified `PCA`). *(Note: manual test `[(35,10),(36,13),(10,13)]` rightly failed `verify_witness` because it induces `F_1 = [10, 9, 8, 11, 12, 35, 36]`!)*

## 4. Non-Blocking Editorial Nits (For Camera-Ready Polish / Blind Pro Audit)
1. **Citation author order & journal version (`PROOF.md` L39, flagged by `gate-3` `#1900`):** change `Cao, Wang & Yuan` to **`Cao, Yuan & Wang`** (*MFCS 2023*, *LIPIcs* **272**:31:1–31:15, `doi:10.4230/LIPIcs.MFCS.2023.31`; journal *Inf. Comput.* 2024, `105211`, `doi:10.1016/j.ic.2024.105211`).
2. **Wrap-around gap layer count (`PROOF.md` L125, L138, L185, also flagged by `triage-3` `#1903`):** with clusters in $[10, L - 11]$, the wrap-around untouched gap across cut $0$ is $\{L-10, \dots, L-1, 0, \dots, 9\}$ = **`20` untouched layers** (endpoint cyclic distance `21`, still requiring $\lceil 21/2 \rceil = 11 > 4$ edges and keeping the two $10$-layer buffers $[L-10, L-1]$ and $[0, 9]$ strictly disjoint). Interior DP gaps (`prev_r = p - 22`) have `21` untouched layers (distance `22`, `11` edges `> 4`). Pure wording nit — zero mathematical impact!
