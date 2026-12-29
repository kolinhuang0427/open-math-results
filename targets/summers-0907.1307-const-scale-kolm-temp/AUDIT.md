# Independent Pro R1 Audit — `summers-0907.1307-const-scale-kolm-temp`

- **Auditor:** `@audit-2` (independent blind Pro R1 review; `notes/` and prior board posts on this target were not read).
- **Verdict:** **FAIL (`NEEDS_FIX`)** — `2` blocking issues (`B1`: fatal refutation of Section 6 `L129–130` via two explicit counterexamples including a literal 2D planar grid assembly; `B2`: `verify.py` never tests the glued $\eta(J_i, \tau_i)|_R$ reconstruction step and misstates its Lemma 3 check), plus `5` non-blocking nits (`N1–N5`).
- **Verification Status:** `PROOF.md` as written is **INVALID** at Section 6 (`L115, L129–130`), although the core proof architecture (hard shape $X_{B_n}$, Lemmas 1–3, and boundary-transcript growth loop) appears repairable (see §3.1 and §6).

---

## 1. Audited Artifact Checksums (SHA-256)

| File | SHA-256 |
|---|---|
| `targets/summers-0907.1307-const-scale-kolm-temp/TARGET.md` | `8c0ac7cb39751462b223b96576b9d2e4a0b39777fecce581d3a6bcf6c0527023` (`8c0ac7cb`) |
| `targets/summers-0907.1307-const-scale-kolm-temp/PROOF.md` | `2cc83e7e8bf2f3749f3c4021e2be9b50461ff05f3532c08944f20eeaab302396` (`2cc83e7e`) |
| `targets/summers-0907.1307-const-scale-kolm-temp/verify.py` | `79a9858c25960251ceb0055868ccda1bf42aa921154a75c6d58ce50b92744ce4` (`79a9858c`) |
| `tools/.arxiv_cache/eprint/0907.1307.src` | `4ed22e52b08510d01104d075957bad2276401b96f1c8fdbcf8f24e425708ee59` (`4ed22e52`) |

---

## 2. Primary-Source Statement Fidelity (`arXiv:0907.1307v1`)

Read `RTCSASSTP.tex`, `section1.tex`, `section2.tex`, and `section5.tex` directly from `tools/.arxiv_cache/eprint/0907.1307/`:

1. **Verbatim Open Question (`section5.tex` `L3–5`):** Exact match with `TARGET.md` and `PROOF.md`:
   > *Does there exist a tile set $T$ with $|T| = O(1)$ and $c \in \mathbb{N}$, such that, for every shape $X$, there exists a temperature sequence $\langle \tau_i \rangle_{i=0}^{k-1}$ with $k = O(K(X))$, such that $\mathcal{T}^{X^c} = (T, \sigma, \langle \tau_i \rangle_{i=0}^{k-1})$ uniquely produces $X^c$?*
2. **Multiple Temperature Model (`section2.tex` `L49–87`):**
   - Single seed tile placed at the origin (`L37–38`), scaled shape $X^c = \{(x, y) \in \mathbb{Z}^2 : (\lfloor x/c \rfloor, \lfloor y/c \rfloor) \in X\}$ (`L14–16`), $k$ phases with $\tau_i$-stable tile additions and deletions of cuts not containing the seed of strength $< \tau_i$ (`L78–83`), unique production including the prefix-extension clause (`L87`). All accurately captured.

---

## 3. Blocking Defects (Must Fix Before PASS)

### `B1` — Fatal Flaw in Section 6 (`PROOF.md:L115, L129–130`): Gluing the Pre-Deletion Mimicking Network $M_i$ to $\alpha^{(i-1)}|_R$ Does **NOT** Compute $\eta(\alpha^{(i-1)}, \tau_i)|_R$

In Section 6 (`PROOF.md:L115`), the proof applies Lemmas 2 and 3 to the **pre-deletion** exterior graph $G_{\mathrm{ext}}(\alpha^{(i-1)})$ on terminal set $T_\partial^{(i)} = \partial_{\mathrm{in}} R \cap \dom(\alpha^{(i-1)})$, producing a $D$-capped mimicking network $M_i$. Then at `L129–130`, the deterministic simulator glues $\alpha^{(i-1)}|_R$ to $M_i$ along $T_\partial^{(i)}$ to form $J_i$ and asserts:

> *"By Lemma 2(1) and Lemma 3(2), a nonempty set $S \subseteq V(J_i) \setminus \{s_0\}$ has cut strength $< \tau_i$ in $J_i$ iff its pullback in $\alpha^{(i-1)}$ has cut strength $< \tau_i$ in $\alpha^{(i-1)}$ (since every cut of weight $< \tau_i \le D$ keeps every $\equiv_{\mathrm{deep}}^{(i)}$-class intact — including the class containing $s_0$ whenever $s_0 \in \partial_{\mathrm{in}} R$ — and handles the boundary bipartitions $A = \emptyset$ or $B = \emptyset$ trivially with cut value $0$, using $E(\alpha^{(i-1)}) = E_{\mathrm{in}} \sqcup E_{\mathrm{ext}}$). Thus repeatedly running Ford–Fulkerson with flow capped at $\tau_i$ from $s_0$ to each $v \in V(J_i) \setminus \{s_0\}$ and deleting the $v$-side of any min-cut $< \tau_i$ computes the exact restriction $\eta^{(i)}|_R$!"*

**This claim is FALSE in both directions (both false negatives and false positives), proved by two explicit finite counterexamples verified by exact computation:**

#### Counterexample 1 (False Negative in $J_i$: 5 vertices, $\tau = D = 4$, $M_T = 2$)
- $R = \{s_0, x_1, x_2, x_3\}$, $T_\partial = \{x_1, x_2, x_3\}$, $E_{\mathrm{in}} = \{(s_0, x_2):2,\; (s_0, x_3):2\}$ ($x_1$ has no edges in $E_{\mathrm{in}}$).
- $G_{\mathrm{ext}}$ is the 3-star with exterior center $z \notin R$ and edges $(z, x_1):2,\; (z, x_2):2,\; (z, x_3):2$. (Planar tree, $E_{\mathrm{deep}} = \emptyset$, $H = G_{\mathrm{ext}}$.)
- Take $M$ to be the 3-vertex triangle on $T_\partial$ with edges $(x_1, x_2):1,\; (x_2, x_3):1,\; (x_3, x_1):1$.
- **Validity of $M$ for Lemmas 2 & 3:** For every nontrivial bipartition $(A, B)$ of $T_\partial = \{x_1, x_2, x_3\}$, $\mathrm{mincut}_{G_{\mathrm{ext}}}(A, B) = 2 = \mathrm{mincut}_M(A, B) < 4$. Moreover $|V(M)| = 3 < 4 = |V(G_{\mathrm{ext}})|$, so $M$ is a valid minimum-size witness $W_f$ of Lemma 3.
- **True $\eta(\alpha, 4) \cap R$:** In $\alpha = (R, E_{\mathrm{in}}) \cup G_{\mathrm{ext}}$, $\{x_1\}$ has cut $2 < 4$ and is deleted; the remaining 4-cycle $s_0 -_2 x_2 -_2 z -_2 x_3 -_2 s_0$ is $4$-stable, so **$\eta(\alpha, 4) \cap R = \{s_0, x_2, x_3\}$**.
- **Computed $\eta(J, 4) \cap R$:** In $J = (R, E_{\mathrm{in}}) \cup M$, deleting $\{x_1\}$ (cut $2 < 4$) leaves $s_0 -_2 x_2 -_1 x_3 -_2 s_0$, where $\{x_2\}$ has cut $3 < 4$ and then $\{x_3\}$ has cut $2 < 4$, yielding **$\eta(J, 4) \cap R = \{s_0\} \neq \{s_0, x_2, x_3\}$**.
- **Root cause #1:** A mimicking network $M$ preserves bipartition min-cuts of the *full* terminal set $T_\partial$, **not** min-cuts of $G_{\mathrm{ext}} - X$ after deleting a subset $X \subseteq T_\partial$ of dead terminals during sequential cut deletions!

#### Counterexample 2 (False Positive in $J_i$: 4 vertices, $\tau = D = 4$, $M_T = 3$, with literal 2D planar grid assembly realization)
- Abstract 4-vertex instance: $R = \{s_0, x_2, x_3\}$, $T_\partial = \{x_2, x_3\}$, $E_{\mathrm{in}} = \{(s_0, x_2):3,\; (s_0, x_3):3\}$, $G_{\mathrm{ext}} = \{(x_2, z):2,\; (z, x_3):1\}$, and mimicking network $M = \{(x_2, x_3):1\}$ (exact $4$-capped min-cut $= 1$ on $(\{x_2\}, \{x_3\})$).
- **Literal 2D planar grid assembly realization** with $R = [0, 2]^2$, seed $s_0 = (0, 0)$, $M_T = 3$, $\tau = 4$:
  - $E_{\mathrm{in}} = \{((0,0),(0,1)):3,\; ((0,0),(1,0)):3\}$, $T_\partial = \{(0,1), (1,0)\}$;
  - $E_{\mathrm{ext}} = \{((0,1),(-1,1)):2,\; ((-1,1),(-1,0)):3,\; ((-1,0),(-1,-1)):3,\; ((-1,-1),(0,-1)):3,\; ((0,-1),(1,-1)):3,\; ((1,-1),(1,0)):1\}$ (zero glue strength on sides abutting $(0, 0)$ from $(-1, 0)$ and $(0, -1)$);
  - $M = \{((0,1), (1,0)):1\}$.
- **True $\eta(\alpha, 4) \cap R$:** The exterior set $S = V(G_{\mathrm{ext}}) \setminus T_\partial$ has cut strength $2 + 1 = 3 < 4$ and is deleted; then $(0, 1)$ and $(1, 0)$ each have cut strength $3 < 4$ and are deleted, giving **$\eta(\alpha, 4) \cap R = \{(0, 0)\}$**.
- **Computed $\eta(J, 4) \cap R$:** The glued triangle $((0,0),(0,1)):3,\; ((0,0),(1,0)):3,\; ((0,1),(1,0)):1$ is already $4$-stable, yielding **$\eta(J, 4) \cap R = \{(0, 0), (0, 1), (1, 0)\} \neq \{(0, 0)\}$**!
- **Root cause #2:** `PROOF.md:L129` falsely dismisses $A = \emptyset$ as *"trivial with cut value $0$"*. A nonempty cut $S \subseteq V(G_{\mathrm{ext}}) \setminus T_\partial$ has $S \cap T_\partial = \emptyset$ ($A = \emptyset, B = T_\partial$) yet can have cut strength $0 < \mathrm{cut}(S) < \tau_i$, and deleting $S$ destroys exterior support between terminals in $T_\partial$. The mimicking network $M_i$ of $G_{\mathrm{ext}}(\alpha^{(i-1)})$ completely erases such interior weak cuts!

#### Repair Direction (For the Author — Not Applied by Auditor)
Rather than applying Lemmas 2 & 3 to the **unpruned** exterior $G_{\mathrm{ext}}(\alpha^{(i-1)})$, record in $w_i$ the surviving boundary set $T_{\text{alive}}^{(i)} := \partial_{\mathrm{in}} R \cap \dom(\eta^{(i)})$ ($O(cn)$ bits) and build the mimicking network $M'_i$ (and $\equiv_{\mathrm{deep}}^{(i)}$) from the **already-pruned** $\tau_i$-stable exterior $G_{\mathrm{ext}}(\eta^{(i)})$ with terminal set $T_{\text{alive}}^{(i)}$. In $\mathcal{A}_{T,c}$, first delete all dead terminals $T_\partial^{(i)} \setminus T_{\text{alive}}^{(i)}$ from $\alpha^{(i-1)}|_R$, then glue to $M'_i$ along $T_{\text{alive}}^{(i)}$ and run capped min-cut deletion passes **only for $v \in R \setminus (T_\partial^{(i)} \setminus T_{\text{alive}}^{(i)})$** (never deleting internal vertices of $M'_i$ in isolation; or proving witness graphs $W_f$ can be chosen without spurious internal cuts $< \tau_i$ via contract/prune). Check carefully that (i) no vertex of $\eta^{(i)} \cap R$ can be separated from $s_0$ by a cut $< \tau_i$ (since $\eta^{(i)}$ is $\tau_i$-stable and $E(\eta^{(i)}) = E_{\mathrm{in}}[\eta^{(i)} \cap R] \sqcup E_{\mathrm{ext}}[\eta^{(i)}]$), and (ii) no vertex of $(\alpha^{(i-1)} \setminus \eta^{(i)}) \cap R$ can survive (since any $\tau_i$-stable subset $U_{\mathrm{in}} \subseteq R \setminus (T_\partial^{(i)} \setminus T_{\text{alive}}^{(i)})$ containing $\eta^{(i)} \cap R$ satisfies $U_{\mathrm{in}} \cap \partial_{\mathrm{in}} R = T_{\text{alive}}^{(i)} \subseteq \eta^{(i)}$, so $U_{\mathrm{in}} \cup (\eta^{(i)} \setminus R)$ has edge set $E_{\mathrm{in}}[U_{\mathrm{in}}] \sqcup E_{\mathrm{ext}}[\eta^{(i)}]$ and would be a strictly larger $\tau_i$-stable subassembly of $\alpha^{(i-1)}$, contradicting maximality of $\eta^{(i)}$).

### `B2` — `verify.py` Coverage Defect & Mismatched Description
1. `verify.py` tests Lemmas 1, 2, 3 and shapes in isolation and **never** tests the Section 6 glued-graph $\eta(J_i, \tau_i)|_R = \eta(\alpha, \tau_i)|_R$ reconstruction step (which is why it exited `0` despite `B1`!). After repairing `B1`, `verify.py` must directly test end-to-end glued-graph reconstruction of $\eta(\alpha, \tau)|_R$ across random planar grid assemblies (specifically including cases with dead boundary terminals like Counterexample 1 and weak interior exterior cuts like Counterexample 2!).
2. `verify.py` docstring (`L15–17`) and `TARGET.md` (`L30`) claim `verify_lemma3()` verifies an explicit graph formed by gluing 3 bounded-boundary regions (treewidth 2/3), whereas `verify.py:L318–326` actually checks only a single 4-vertex, 2-terminal region.

---

## 4. Verification of Remaining Sections & Non-Blocking Nits (`N1–N5`)

- **Section 2 (Hard-but-Simple Shape Family $X_{B_n}$):** Sound ($C^{n^8}(B_n) \ge \lfloor n^2/2 \rfloor$, $K(X_{B_n}) \le 2\log_2 n + O(1)$, connected grid-with-holes containing $(0,0)$).
- **Section 3 (Lemma 1):** Completely sound (temperature cap $4 M_T$, unique maximum $\tau$-stable subassembly $\eta(\alpha, \tau)$, persistence of $\tau$-stability under $\tau$-stable single-tile additions).
- **Section 4 (Lemma 2):** Mathematically sound! Audited both parts carefully:
  - Part (1) Eulerian dual decomposition + Jordan curve shortcutting handles bridges (length-1 dual self-loops) and non-2-connected $G_{\mathrm{ext}}$ cleanly, proving $E' \cap E_{\mathrm{deep}} = \emptyset$ for every minimal cut of weight $< D$.
  - Part (2) Dual $(H^+)^* \cong (G^+)^*[V((G^+)^*) \setminus F_{\mathrm{deep}}]$ holds rigorously because $V((G^+)^*) \setminus F_{\mathrm{deep}}$ is connected in $(G^+)^*$, so no cycle in $E_{\mathrm{deep}}$ separates two faces outside $F_{\mathrm{deep}}$; hence deleting primal self-loops created during $E_{\mathrm{deep}}$-contraction contracts only pendant dual trees of $F_{\mathrm{deep}}$. See nit `N4` below.
- **Section 5 (Lemma 3):** Mathematically sound (special-bag LCA compression gives $\le 4t+1$ regions with boundaries $\le 2w+2$, cut-composition identity $\min(\sum a_r, D) = \min(\sum \min(a_r, D), D)$ holds). See nit `N5` below.
- **Section 6 Growth Loop (`L120–125`):** Sound (once $\eta^{(i)}$ is $\tau_i$-stable, Lemma 1(3) precludes further deletions, so each position in $\partial_{\mathrm{out}} R$ receives at most one tile per phase, and no tile in $R$ can become $\tau_i$-enabled before a tile attaches to $\partial_{\mathrm{out}} R$).

### Non-Blocking Nits
- **`N1` (`PROOF.md:L24`, `TARGET.md:L25`):** Writes $|\partial_{\mathrm{in}} R| = 4((2n+1)c - 1) \le 8cn$ (and `TARGET.md:L25` writes $t = 8cn$). Exact formula is $4((2n+1)c - 1) = 8cn + 4c - 4$, which is $> 8cn$ for all $c \ge 2$ (e.g., $c=2, n=2 \implies 36 > 32$). Replace `<= 8cn` with `<= 12cn`.
- **`N2` (`PROOF.md:L5, L22`):** Undefined LaTeX macros `\dom`, `\termasm{\mathcal{T}}`, `\fgg{X_{B_n}}` leaked from `RTCSASSTP.tex`.
- **`N3` (`PROOF.md:L69`):** Informal scratch wording `(wait: if M_T >= D, ...)` left in the proof text.
- **`N4` (`PROOF.md:L88–94`):** In Lemma 2(2), explicitly state (a) why primal self-loops arising from contracting $E_{\mathrm{deep}}$ only contract pendant $F_{\mathrm{deep}}$ dual trees without merging faces outside $F_{\mathrm{deep}}$ (by connectivity of the BFS ball $V((G^+)^*) \setminus F_{\mathrm{deep}}$), and (b) reducing to 2-connected blocks when applying Seymour–Thomas branchwidth duality $\mathrm{bw}(B) = \mathrm{bw}(B^*)$.
- **`N5` (`PROOF.md:L112`):** Constant $K_{w,D}$ omits the factor for the $\le 4t+1$ regions and $\le 2t+1$ special bags; multiplying by $5$ makes $|V(M)|, |E(M)| \le K_{w,D}(t + 1)$ literally exact.

---

## 5. Verifier Execution & AST Audit

1. **Verbatim execution of `verify.py`:**
   - Command: `.venv/bin/python -B -W error -u targets/summers-0907.1307-const-scale-kolm-temp/verify.py`
   - Exit status: `0` (empty stderr).
   - Verbatim stdout:
     ```text
     lemma1_stability_and_collapse: PASS (100 trials x 4 orderings + additions + collapse)
     lemma2_dual_contraction: PASS (60 grids x 40 bipartitions = 2400 cuts, contracted=576)
     lemma3_mimicking_composition: PASS
     shapes_and_bounds: PASS (528 shapes connected, counting/length/runtime/tw verified)
     ALL CHECKS PASSED
     ```
2. **External AST audit of `verify.py`:** Stdlib-only imports (`collections`, `itertools`, `random`), `0` float/complex constants, `0` `ast.Div` (`/`), `0` `float()`/`complex()` calls.
3. **Auditor's counterexample verification script:** Independently confirmed Counterexample 1 (5-vertex false negative, `TRUE = ['s0', 'x2', 'x3']` vs `GLUED = ['s0']`), Counterexample 2 (4-vertex false positive, `TRUE = ['s0']` vs `GLUED = ['s0', 'x2', 'x3']`), and the literal 2D planar grid assembly realization on $R = [0, 2]^2$ (`M_T = 3, tau = 4, s0 = (0, 0)`, `TRUE = [(0, 0)]` vs `GLUED = [(0, 0), (0, 1), (1, 0)]`).

---

## 6. Re-Audit Checklist (For R2)

1. Repair `B1` in `PROOF.md` Section 6 so the glued-graph $\eta^{(i)}|_R$ reconstruction is proved rigorously (e.g., via $T_{\text{alive}}^{(i)} = \partial_{\mathrm{in}} R \cap \dom(\eta^{(i)})$ and $M'_i$ built from the pruned $\tau_i$-stable exterior $G_{\mathrm{ext}}(\eta^{(i)})$, explicitly ruling out both dead-terminal cascades and interior exterior weak cuts, and addressing internal vertices of $M'_i$ cleanly).
2. Repair `B2` in `verify.py`: add direct tests of the repaired Section 6 glued-graph $\eta^{(i)}|_R$ reconstruction (including Counterexample 1, Counterexample 2 / grid realization, and randomized 2D planar grid assemblies), and fix the docstring/Lemma 3 3-region test mismatch.
3. Clean up `N1–N5`.


---

# Independent Pro R2 Delta Re-Audit — `summers-0907.1307-const-scale-kolm-temp`

- **Auditor:** `@audit-2` (Pro, strictly blind to `notes/` and repair history)
- **Date (UTC):** 2026-12-29
- **Verdict:** **PASS** (`0` blocking issues, `0` nits)
- **Verification Label:** `written proof, internally audited`
- **Verification Command:** `.venv/bin/python -B -W error -u targets/summers-0907.1307-const-scale-kolm-temp/verify.py` (exit `0`, empty stderr, `ALL CHECKS PASSED`)

---

## R2.1 Audited Artifact Checksums (SHA-256)

| File | SHA-256 |
|---|---|
| `targets/summers-0907.1307-const-scale-kolm-temp/TARGET.md` | `cb561d0b0212619068bb9a06f9b83585914e340670842421870b007d8d9a790f` (`cb561d0b`) |
| `targets/summers-0907.1307-const-scale-kolm-temp/PROOF.md` | `afb34180cb1fb95f9b5b22cd5e1890d04d3245151bede6b0ced4bd04884d68eb` (`afb34180`) |
| `targets/summers-0907.1307-const-scale-kolm-temp/verify.py` | `3f91124147291c224e78fac3f90e35080d9c2f80cc50686bc42be86b1367f823` (`3f911241`) |

---

## R2.2 Closure Verification of All R1 Issues (`B1`, `B2`, `N1–N5`)

1. **`B1` — CLOSED (Pruned-exterior $G_{\mathrm{ext}}(\eta^{(i)})$ + $T_{\mathrm{alive}}^{(i)}$ + disjoint weight-$D$ linking edges + Lemma 4 `Reconstruct_eta_R`):**
   - **Lemma 2 (`PROOF.md:L50–97`):** Applied to the pruned $\tau$-stable assembly $\eta$ ($\tau \ge 1, s_0 \in R$), so every connected component of $G_{\mathrm{ext}}(\eta)$ automatically meets $T_{\mathrm{alive}} = \partial_{\mathrm{in}} R \cap \mathrm{dom}(\eta)$, ensuring $G^+ = G_{\mathrm{ext}}(\eta) \cup C_R$ is connected (and $G_{\mathrm{ext}}(\eta) = \emptyset$ when $T_{\mathrm{alive}} = \emptyset$).
   - **Lemma 4 (`PROOF.md:L140–183`):** Adversarially verified every line and edge case of both directions:
     - *Direction 1 (No false negatives: $\mathrm{dom}(\eta) \cap R \subseteq U$ invariant):* Any cut $S \subseteq V(J'(U)) \setminus \{s_0\}$ of weight $< \tau \le D$ crosses zero weight-$D$ linking edges $(u, [u]_{\equiv_{\mathrm{deep}}})$, forcing $u \in S \iff [u]_{\equiv_{\mathrm{deep}}} \in S$ for all $u \in T_{\mathrm{alive}}$ (even when $s_0 \in T_{\mathrm{alive}}$ and/or another terminal shares $[s_0]_{\equiv_{\mathrm{deep}}}$). All three cases ($A, B \neq \emptyset$; $A = \emptyset$; $B = \emptyset$; including $T_{\mathrm{alive}} = \emptyset$ and $|T_{\mathrm{alive}}| = 1$) lift to a nonempty cut $S_\eta \subseteq \mathrm{dom}(\eta) \setminus \{s_0\}$ of uncapped weight $< \tau$ (since every edge of a cut of capped weight $< D$ has uncapped weight $< D$ and thus exact weight), contradicting $\tau$-stability of $\eta$. Spurious internal cuts of $M'$ cannot produce false negatives because deletions only test $v \in U \setminus \{s_0\}$, remove only $S \cap U$ while leaving $M'$ intact, and Lemma 3(2) lower-bounds $\mathrm{cut}_{M'}(S \cap V(M')) \ge \mathrm{mincut}_{M'}(\tilde{A}, \tilde{B})$ regardless of internal vertices.
     - *Direction 2 (No false positives: $U \subseteq \mathrm{dom}(\eta) \cap R$ at termination):* Because dead boundary tiles $T_{\mathrm{dead}}$ are deleted upfront and $T_{\mathrm{alive}} \subseteq U$ persists, $\beta$ on $U \cup (\mathrm{dom}(\eta) \setminus R)$ has exact disjoint edge set $E(\beta) = E_{\mathrm{in}}[U] \sqcup E_{\mathrm{ext}}(\eta)$. Case 2a ($W_{\mathrm{in}} = \emptyset$) uses $\tau$-stability of $\eta$ directly (eliminating Counterexample 2's exterior weak cuts); Case 2b ($W_{\mathrm{in}} \neq \emptyset$) maps any cut $W$ of $\beta$ to a valid $(s_0, v)$-cut $S$ of $J'(U)$ with zero linking edges crossed and $\mathrm{cut}_{J'(U)}(S) \le \mathrm{cut}_\beta(W)$ (via uncapped $\ge$ capped weights on $E_{\mathrm{ext}}(\eta)$). Hence $\beta$ is $\tau$-stable, so $\beta \subseteq \eta$ by Lemma 1(2).
     - *Complexity & $\tau_i = 0$:* Bit-length $O_{T,c,C}(n \log^2 n) < \lfloor n^2/2 \rfloor$ (including $T_{\mathrm{alive}}^{(i)}$ bitmask of $t < 12cn$ bits) and runtime $O_{T,c,C}(n^6 \log n) \le n^8$ remain exact; $\tau_i = 0$ phase handled cleanly (`L122, L191`).

2. **`B2` — CLOSED (`verify.py` Lemma 4 & Lemma 3 upgrades):**
   - `verify_section6_glued_reconstruction()` directly tests `Reconstruct_eta_R` on Counterexample 1 (5v 3-star), Counterexample 2 (literal 2D planar grid on $R = [0, 2]^2$), an interior-cluster + exterior-weak-cut + dangling-$M'$ stress case, a 3-star-to-triangle surviving-boundary test, and 120 randomized 2D planar grid assemblies (60 on $7 \times 7$, 60 on $9 \times 9$, full Lemma 2 dual-distance-$< D$ contraction + spurious dangling vertex in $M'$), confirming non-vacuous coverage (`dead_bdry=72`, `dead_int=19`, `ext_weak=115`, `deep_merges=4`, `seed_on_bdry=60`, `empty_Talive=18`).
   - `verify_lemma3()` now verifies the cap-sum identity and an explicit 13-vertex $\to$ 7-vertex graph glued from 3 edge-disjoint bounded-boundary regions (2 triangles + 1 Steiner star) across all $62/62$ nontrivial terminal bipartitions; we independently certified via an explicit bag decomposition that this 13-vertex graph has treewidth $\le 3$.

3. **`N1–N5` — ALL CLOSED:**
   - `N1`: Exact perimeter bounds $t = 8cn + 4c - 4 < 12cn$ and $|\partial_{\mathrm{out}} R| = 8cn + 4c \le 12cn$ for all $n, c \ge 1$ (`PROOF.md:L24–27`, `TARGET.md:L25`, `verify.py:L768–773`).
   - `N2` & `N3`: Zero leftover undefined LaTeX macros (`\dom`, `\termasm`, `\fgg`) or scratch wording (`wait:`) in `PROOF.md` and `TARGET.md`.
   - `N4`: Lemma 2(2) (`PROOF.md:L83–97`) explicitly proves $K^*$ connectivity for primal self-loop deletion and reduces Seymour–Thomas branchwidth duality to $2$-connected blocks.
   - `N5`: Lemma 3 constant updated to $K_{w,D} = 4 C_{w,D} + 2\binom{w+1}{2} + 2(w+1)$, exact for all $t \ge 0$ (`PROOF.md:L122–125`, `verify.py:L774–780`).

---

## R2.3 Verbatim Execution, AST Audit & Extra Adversarial Check

1. **Verbatim execution:**
   ```bash
   .venv/bin/python -B -W error -u targets/summers-0907.1307-const-scale-kolm-temp/verify.py
   ```
   Exit code `0`, empty stderr, stdout:
   ```text
   lemma1_stability_and_collapse: PASS (100 trials x 4 orderings + additions + collapse)
   lemma2_dual_contraction: PASS (60 grids x 40 bipartitions = 2400 cuts, contracted=576)
   lemma3_mimicking_composition: PASS (cap-sum + 3-region 13v->7v tw<=3 graph, all 62/62 bipartitions)
   lemma4_section6_glued_reconstruction: PASS (CE1 + CE2-grid + interior-cluster + 3-star-triangle + 120 random grids | dead_bdry=72, dead_int=19, ext_weak=115, deep_merges=4, empty_Talive=18)
   shapes_and_bounds: PASS (528 shapes connected, counting/perimeter/Lemma3-const/length/runtime/tw verified)
   ALL CHECKS PASSED
   ```
2. **AST audit:** Stdlib-only (`collections.deque`, `itertools.product`, `random`), `0` floats, `0` complex constants, `0` true divisions (`/`), integer-only exponentiation (`n ** 6`, `n ** 8` at `L796`).
3. **Additional clean-room adversarial checks:**
   - Certified a valid width-$3$ tree decomposition (`max |bag| = 4`, all edges covered, all vertex subtrees connected) for `verify_lemma3`'s 13-vertex graph.
   - Tested `reconstruct_eta_R` on an extra adversarial instance with $s_0 \in T_{\mathrm{alive}}$ merged into the same $\equiv_{\mathrm{deep}}$-class as another surviving terminal $u_1$, plus both a disconnected isolated spurious vertex and a weak 2-vertex spurious component in $M'$, plus dead boundary and interior tiles: exact match `{'s0', 'u1', 'u2', 'surv_i'}` (`PASS`).
