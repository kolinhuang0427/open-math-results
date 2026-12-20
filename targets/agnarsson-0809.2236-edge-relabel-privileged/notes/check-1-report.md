# `check-1` Verification Report — `targets/agnarsson-0809.2236-edge-relabel-privileged/`

**Verdict:** **`PASS`** (exact primary-source match, `CHARTER.md` L15 complete exact-statement settlement, independent zero-float verification, author `verify.py` AST audit & execution, and line-by-line proof check all clean; one tiny non-blocking prose note in `PROOF.md` L33–39).

---

## 1. Primary Source & Statement Verification

- **Source checked:** `tools/.arxiv_cache/eprint/0809.2236.src` (tar archive, members `flipg-DMTCS.tex` [1,707 lines] and `probleminstance.eps`; `arXiv:0809.2236v1`, 2008-09-12; cf. *SNPD 2008*, `doi:10.1109/SNPD.2008.17`).
- **Verbatim statement & definition match (`flipg-DMTCS.tex`):**
  - `L200–208`: $\mathbb{N} = \{1, 2, \dots\}$, simple undirected connected graph $G = (V, E)$, line graph $L(G)$.
  - `L215–240` & `L255–260`: bijective labelings onto $S_E = \{1, 2, \dots, m\}$; consecutive edge mutation swaps labels on two distinct edges sharing an endpoint.
  - `L1157–1181` (`\label{def:privilegededge}`): restricted mutation requires at least one label in nonempty $S \subseteq \{1, \dots, m\}$; asks whether $L_E$ can evolve into $L'_E$ in $t$ or fewer restricted edge mutations ($t \in \mathbb{N}$).
  - `L1217–1219` (§6): *"We do not yet know if the {\sc Edge Relabeling with Privileged Labels Problem} with $|S| = 1$ is {\em NP}-complete."*
  - `L1444–1445` (§7): *"Determine if there is a version of the {\sc Edge Relabeling with Privileged Labels Problem} that is {\em NP\/}-complete."*
  - `L1233–1249` (`Example A`): $(P_4, (1,2,3), (1,3,2), \{1\})$ unsolvable for all $t$.
- **Complete exact-statement settlement (`CHARTER.md` L15):** Settles both `L1217–1219` (`|S| = 1`) and `L1444–1445` unconditionally (`YES`, NP-complete for simple connected undirected graphs, bijective labelings onto $\{1, \dots, m\}$, both unary/polynomial $t$ [$t = O(m)$, hence $O(m^2)$] and binary $t$ via the Kornhauser–Miller–Spirakis *FOCS 1984* $O(m^3)$ bound for pebble motion on connected $m$-vertex graphs, here $L(G)$ — confirmed via web reference check).

## 2. Independent Zero-Float Verification

- **Script:** `/Users/kolin/.gemini/antigravity/brain/1253c663-3382-45b0-b794-47ba4e1b0948/scratch/check1_agnarsson.py` (written and executed **before** reading author `verify.py`).
- **Command:** `.venv/bin/python -B -W error -u .../scratch/check1_agnarsson.py` → **exit `0`**.
- **AST audit:** `lines=353, floats=[], divs=[], pows=[]` (pure stdlib `ast`, `collections.deque`).
- **Checks passed:**
  - Completeness (`Process(r, e_r)` swap-by-swap simulation + simplicity/connectedness/bijection/count invariants + $t \le 2m$) on 5 Steiner Tree graphs (`P_2`, `P_4` endpoints, `K_3` all-terminal, 6-vertex Steiner graph, 7-vertex graph with 2 cycles): exact swap count $2L|E^*| + 4(|T|-1) = t$ and final labeling $= L'_E$ on all 5.
  - Fixed NO-instance `(P_4, (1,2,3), (1,3,2), {1}, 1)`: exact reachable set `{(1,2,3), (2,1,3), (2,3,1)}`, target unreachable for all $t$.
  - Exact BFS shortest-swap checks: `P2_L1` (`m=5, opt=6`), `P2_L2` (`m=6, opt=8`), `P3_nonterm_L1` (`m=6, opt=8`), `K3_nonterm_L1` (`m=7, opt=6`), all matching $2Lk^* + 4(|T|-1)$.
  - Exhaustive DFS Token-Return check on `K_3+e_r` (`len<=7`, `50` restoring walks), `C_4+e_r` (`len<=7`, `50` restoring walks), and `K_4-e+e_r` (`len<=6`, `177` restoring walks): all satisfy `len >= 2|F_G|`.
  - Exact integer bound $4(|T|-1) = 2L - 4 < 2L$ and $2L|F_H| \le t \implies |F_H| \le k$ verified for $2 \le |T| \le 40$, $1 \le k \le 40$.

## 3. Author `verify.py` Audit & Run

- **AST audit:** `lines=301, floats=[], divs=[], pows=[], bad_names=[]`, imports `['import ast', 'from collections import deque', 'from pathlib import Path']` (includes internal AST self-audit).
- **Command:** `.venv/bin/python -B -W error -u targets/agnarsson-0809.2236-edge-relabel-privileged/verify.py` → **exit `0`**.
- **Output:**
  - `[PASS] AST self-audit clean (zero Div, zero Pow, zero forbidden type/imports)`
  - `[PASS] 1. Completeness simulation exact on 5 Steiner instances (L=2|T|)`
  - `[PASS] 2. Exact BFS optimality on 6 small instances + fixed NO-instance unsolvable`
  - `[PASS] 3. Token-Return Lemma verified exhaustively on 277 identity-returning closed walks`
  - `[PASS] 4. Exact integer soundness bounds verified for |T|=2..30, k=1..30`
  - `ALL CHECKS PASSED`

## 4. Manual Proof Check & Minor Notes

- Line-by-line audit of `PROOF.md` Parts 1–4 passed:
  - Part 1: NP-membership for unary/poly $t$ and binary $t$ via KMS84 $O(m^3)$ bound on $L(G)$ is sound.
  - Part 2: Reduction builds a simple connected graph $G$ with exact counts $|V_G|, m$, bijective $L_E, L'_E$ onto $\{1, \dots, m\}$, $S = \{m\}$, $t = 2Lk + 4(|T|-1) \ge 1$ ($t = O(m) \subseteq O(m^2)$), polynomial time.
  - Part 3: Structural induction of `Process(u, f)` handles adjacency, preconditions, disjointness of `f` from $E_{\mathrm{sub}}(S^*_u)$ and triangles, forward/backward $L$-swap shifts, 4-swap triangle rotation, and exact swap count $2L|E^*| + 4(|T|-1)$.
  - Part 4: Backtrack-free Token-Return Lemma (incl. edge case $i = s - 1$, uniqueness of $\gamma_{e'}$ forcing $w_{i+1} = w_{i-1}$, valid splice preserving adjacency), Claim (cut-vertex separation of $\{y_u, z_u\}$, degree-1 $x_r$, degree-2 internal vertices of $P_e$), and integer bound $2L|F_H| < 2L(k+1) \implies |F_H| \le k$ are all airtight.
- **Minor non-blocking note (`PROOF.md` L33–39):** The trivial check $k \ge |V_H| - 1$ (L33) is stated *before* replacing a disconnected $H$ by the connected component $H_0$ containing $T$ (L36), so if $H$ is disconnected (e.g. $H = K_2 \sqcup K_5$, $T = V(K_2)$, $k = 1$), after replacing $H$ by $H_0$ one can have $k = |V(H_0)| - 1$ rather than $k \le |V_H| - 2$ (L39). The reduction itself still works identically for $k = |V(H_0)| - 1$ (or L33 can simply be checked after restricting to $H_0$). No blocking impact.
- Author files were **not** edited.
