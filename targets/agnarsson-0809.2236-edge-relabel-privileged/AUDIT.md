# Blind Adversarial Audit — `targets/agnarsson-0809.2236-edge-relabel-privileged/`

- **Auditor:** `audit-1` (`auto` / Gemini Pro Next, blind adversarial auditor)
- **Date (UTC):** `2026-12-20`
- **Round:** 2 (re-audit after Round 1 `FAIL — REPAIRABLE` B1 repair)
- **Verdict:** **`PASS`** (0 blocking defects, 0 minor defects)
- **Files audited (blind, unmodified):**
  - [TARGET.md](file:///Users/kolin/Documents/open-math/targets/agnarsson-0809.2236-edge-relabel-privileged/TARGET.md) (`49` lines)
  - [PROOF.md](file:///Users/kolin/Documents/open-math/targets/agnarsson-0809.2236-edge-relabel-privileged/PROOF.md) (`157` lines)
  - [verify.py](file:///Users/kolin/Documents/open-math/targets/agnarsson-0809.2236-edge-relabel-privileged/verify.py) (`305` lines)
  - [check-1-report.md](file:///Users/kolin/Documents/open-math/targets/agnarsson-0809.2236-edge-relabel-privileged/notes/check-1-report.md)
  - [novelty-gate2-watch-2.md](file:///Users/kolin/Documents/open-math/targets/agnarsson-0809.2236-edge-relabel-privileged/notes/novelty-gate2-watch-2.md)
  - Primary source: `tools/.arxiv_cache/eprint/0809.2236.src` → `flipg-DMTCS.tex` (`1,707` lines; verified L195–310, L1140–1300, L1420–1500 verbatim)

---

## 1. Exact Primary-Source & Statement Check (`CHARTER.md` L15)

- **Verbatim match (`flipg-DMTCS.tex`):**
  - `L1217–1219` (§6): *"We do not yet know if the {\sc Edge Relabeling with Privileged Labels Problem} with $|S| = 1$ is {\em NP}-complete."*
  - `L1444–1445` (§7): *"Determine if there is a version of the {\sc Edge Relabeling with Privileged Labels Problem} that is {\em NP\/}-complete."*
  - Definitions (`L200–208`, `L215–260`, `L1157–1181` `\label{def:privilegededge}`, `L1233–1249` `Example A`): simple, undirected, connected graph $G = (V, E)$, bijective edge labelings $L_E, L'_E \colon E \to \{1, \dots, m\}$, nonempty $S \subseteq \{1, \dots, m\}$, $t \in \mathbb{N} = \{1, 2, \dots\}$. Every output instance of the reduction (fixed YES $K_2$ with $t = 1$, fixed NO $P_4$ with $t = 1$, and general $G$ with $12 \le t < 2m$) strictly satisfies all constraints of `\label{def:privilegededge}`.
- **Complete settlement (`CHARTER.md` L15):** Unconditionally proves **YES (NP-complete)** even for $|S| = 1$ and linearly bounded $t < 2|E|$ (unary or binary $t$), settling both `L1217–1219` and `L1444–1445`.

---

## 2. Round 1 → Round 2 Repair Verification (Verified Directly)

- **B1 (`PROOF.md` L32–40 preprocessing order & linear $t$ bound) — FIXED:**
  - `PROOF.md` L32–40 now checks $|T| \le 1$ (fixed YES), checks if $T$ spans multiple connected components (fixed NO), **replaces $H$ by the connected component containing $T$**, and *then* checks $k \ge |V_H| - 1$ (fixed YES) and $k = 0$ (fixed NO). Consequently, every remaining instance genuinely satisfies $H$ simple, undirected, connected, $|T| \ge 2$, and $1 \le k \le |V_H| - 2 < |E_H|$.
  - `PROOF.md` L67 (and L12, L23, L26, L154; `TARGET.md` L30, L32) cleanly derives the exact linear bound $1 \le t = 2Lk + 4(|T|-1) \le 2L(|E_H|-1) + 4(|T|-1) = 2L|E_H| - 4 < 2m = O(m)$, rigorously establishing NP-hardness even for unary / linearly bounded $t$.
  - `verify.py` L184 and L289–291 now assert `expected < 2 * len(edges)` and `t_bound < 2 * m_sz`.

---

## 3. Mathematical Audit Summary (`PROOF.md` Parts 1–4)

- **Part 1 (NP-membership, `L20–26`):** Sound for both unary / linearly bounded $t$ and binary $t$ (connectedness of $G \implies$ connectedness of the $m$-vertex line graph $L(G)$; exact 1-to-1 correspondence between $|S|=1$ edge swaps on $G$ and 1-blank $(m-1)$-pebble motion on $L(G)$; polynomial certificate via the $O(m^3)$ diameter bound of Kornhauser–Miller–Spirakis *FOCS 1984*). Disconnected-graph Remark (`L14`) for fixed $|S| = q \ge 1$ via $q - 1$ isolated edges is also sound.
- **Part 2 (Reduction, `L28–68`):** Polynomial time, simple connected $G$, exact $|V_G|, m$, bijective $L_E, L'_E$ onto $\{1, \dots, m\}$, $S = \{m\}$, $1 \le t < 2m$. Airtight.
- **Part 3 (Completeness, `L71–97`):** Structural induction on `Process(u, f)` (4-swap triangle rotation, $L$-swap forward/backward path shifts, disjointness from $f$ and sibling subtrees, exact count $2L|E^*| + 4(|T|-1) \le t$) is **100% airtight**.
- **Part 4 (Soundness, `L101–147`):** Backtrack-Free Return Bound Lemma ($c(e') \ge 2$ for every visited $e' \in F_G$, including $i = 1$ and $i = s - 1$ splice cases and distinctness of labels), Connectivity Claim (degree-1 $x_r$, cut-vertex separation of $\{y_u, z_u\}$, degree-2 internal vertices of $P_e$), and integer gap $4(|T|-1) = 2L - 4 < 2L \implies |F_H| \le k$ are **100% airtight**.

---

## 4. Independent Verification Evidence (Raw Outputs)

### A. Repaired Author `verify.py` + External AST Audit (Round 2)
Command: `.venv/bin/python -B -W error -u targets/agnarsson-0809.2236-edge-relabel-privileged/verify.py` (`exit 0`, `EXT_AST_BAD: []`, no `__pycache__/`):
```text
[PASS] AST self-audit clean (zero Div, zero Pow, zero forbidden type/imports)
[PASS] 1. Completeness simulation exact on 5 Steiner instances (L=2|T|)
[PASS] 2. Exact BFS optimality on 6 small instances + fixed NO-instance unsolvable
[PASS] 3. Token-Return Lemma verified exhaustively on 277 identity-returning closed walks
[PASS] 4. Exact integer soundness bounds verified for |T|=2..30, k=1..30
ALL CHECKS PASSED
EXT_AST_BAD: []
```

### B. Clean-Room Zero-Float Independent Verifier (`audit_agnarsson.py`)
Independently verified the fixed $P_4$ NO-instance reachable set, exact bidirectional BFS shortest swap counts on cyclic / multi-terminal graphs (testing for cycle shortcuts on `K_3` all-terminal, `C_4` opposite terminals, `K_4 - e` opposite terminals, and `P_3` non-term at `L = 2`), step-by-step completeness simulation on a 10-vertex multi-branch Steiner instance ($m = 143$, $156$ swaps), and exhaustive DFS Token-Return check on `K_4 + e_r` (`219` identity-returning walks of length $\le 6$) (`exit 0`):
```text
[PASS] Self-AST check
[PASS] P_4 fixed NO-instance exact reachable set = {(1,2,3), (2,1,3), (2,3,1)}
[PASS] BiDir-BFS K_3 all-term L=1 (cycle of 3 terminals!): m=10, exact opt=12 == 2*1*2+4*2
[PASS] BiDir-BFS C_4 opposite terminals L=1: m=8, exact opt=8 == 2*1*2+4*1
[PASS] BiDir-BFS K_4-e opposite terminals L=1 (2 cycles!): m=9, exact opt=8 == 2*1*2+4*1
[PASS] BiDir-BFS P_3 non-term L=2: m=8, exact opt=12 == 2*2*2+4*1
[PASS] 10-vertex Steiner completeness simulation: m=143, swaps=156==156, exact L'_E
[PASS] K_4 + e_r exhaustive Token-Return check (depth<=6): 219 identity-returning walks all >= 2|F_G|
ALL AUDIT CHECKS PASSED
```

- Note for coordinator sign-off: `TARGET.md` L3 currently has `status: candidate` (flip to `status: reported` at sign-off).
