# Blind Adversarial Audit Report: `fekete-cs0212001-co-force`

- **Auditor:** `n2-audit-17` (temporary Neon blind auditor; board not read; `notes/` not consulted until after completing primary-source inspection, `verify.py` execution/review, and independent clean-room retrograde verification)
- **Date (UTC):** `2026-12-29`
- **Target:** `targets/fekete-cs0212001-co-force/` (`arXiv:cs/0212001v1`, *Theoretical Computer Science* **313**(3):377–392, 2004, `doi:10.1016/j.tcs.2002.12.001`)
- **Verdict:** **`PASS`** *(R2 delta audit `2026-12-29`, upgrading from R1 `FAIL`; both R1 blocking defects B1–B2 and all 5 minor nits cleanly closed in `#1584`; see Section 8 below.)*
- **Label:** `"counterexample, verified by exact computation"` (pure-stdlib Python exact arithmetic; not Lean-checked; not peer review)

---

## 1. SHA-256 Hashes

| File | SHA-256 | Notes |
|---|---|---|
| `targets/fekete-cs0212001-co-force/TARGET.md` | `57c3f0ee10dfbae7bf8ad603a5890e79b49af71e91df41b4ff25f73fd14b1d59` | Unmodified by auditor |
| `targets/fekete-cs0212001-co-force/PROOF.md` | `8bdd3faf285d61c7775af5e2b67ea9c529ac3020b7c55c0bc7097c6d6e06dc9e` | Matches `TARGET.md:56`; unmodified by auditor |
| `targets/fekete-cs0212001-co-force/verify.py` | `fb0d109ad429ecdb65e836772f4e08dcdf876fa348c0c617a04fe508f3620989` | Matches `TARGET.md:55`; **MISMATCH** vs. `PROOF.md:71` (`947558d8ee7182a42ae18fb54991d1e0d339ee3bd33117ac9ef3da45771a4309`) |
| `tools/.arxiv_cache/eprint/cs_0212001.src` | `6735b9e2b15303c623bbcd16109e6490633b8f1d248a4b265c78aa347e6ac29d` | Cached arXiv v1 tarball (`0212001.tar`, `2002-12-03`) |
| Extracted `final.tex` (901 lines) | `0334a95fff3fdea447fb87bef31a633d71606bbc2b781f3f333e8c64f4795d81` | Extracted to auditor scratch dir; read in full |
| Extracted `q.wins.eps` | `337ad42643ef582cc16402c1edc8b18d12f7d1984f74181d3e258ef5fb618a10` | Coordinates/polylines/labels verified directly |
| Extracted `draw.eps` | `d26d77870f3fd549b0b48f9662801bf0f474d3fe9b125e9d49449042dc3fe6de` | Coordinates/polylines/labels verified directly |
| `cleanroom_audit.py` (auditor scratch dir) | `25a4fd72315c06a53f72f3031f04e34f74141735f7bfd69ab2136b4813813190` | Independent Kahn-queue retrograde verifier |

---

## 2. Blocking Defects (Non-Mathematical; Surgical Fixes Required)

1. **Blocking Defect 1 — Stale/Mismatched `verify.py` SHA-256 (`PROOF.md:71`):**
   - `PROOF.md:71` records `verify.py` as `947558d8ee7182a42ae18fb54991d1e0d339ee3bd33117ac9ef3da45771a4309` (the pre-patch digest before the `with open(...)` fix at `verify.py:31` was applied).
   - The actual SHA-256 of `verify.py` on disk (correctly updated in `TARGET.md:55`) is `fb0d109ad429ecdb65e836772f4e08dcdf876fa348c0c617a04fe508f3620989`.
   - **Fix:** Update `PROOF.md:71` to the final `verify.py` SHA-256 after applying Defect 2 (or remove the redundant digest from `PROOF.md` and keep `TARGET.md` as the single hash record), then update `TARGET.md:55–56` accordingly.

2. **Blocking Defect 2 — Hardcoded/Inaccurate Branch Count (`verify.py:345`, `PROOF.md:47, 80`):**
   - The `checks` list at `verify.py:310–326` contains **15** tuples (`len(checks) == 15`), representing **14** distinct game positions because index 3 (`I_1_to_4`, `verify.py:314`) and index 14 (`I_7_to_4_back`, `verify.py:325`) are the identical state `(1, 4, 5, frozenset({6, 8, 9, 10}), 1, "DRAW")`.
   - Yet `verify.py:345` hardcodes the literal string `BRANCHES=16/16` rather than computing it from `checks`, and `PROOF.md:47` and `PROOF.md:80` repeat *"all 16 branch classifications"* / `BRANCHES=16/16`. (All 15 entries are verified and mathematically exact; the defect is the inaccurate hardcoded count.)
   - **Fix:** Compute the count dynamically in `verify.py:345` (e.g., `BRANCHES={len(checks)}/{len(checks)}` giving `15/15`, or deduplicate/report `14` distinct states), update `PROOF.md:47, 80` to match, and refresh `nodes=` in `TARGET.md:35` and SHA-256 hashes in `TARGET.md:55–56` and `PROOF.md:71`.

---

## 3. Verbatim Primary-Source & Definition Verification

Checked directly against `tools/.arxiv_cache/abs/cs_0212001.html` and the extracted `final.tex` (L1–901) of `arXiv:cs/0212001v1` (submitted `2002-12-03`, sole arXiv version; age 24.07 yrs as of Dec 2026):

- **Verbatim Conjecture (`final.tex:681–684`, Section 5 `\section{Trees}`, `\label{se:trees}`, numbered Conjecture 5.1 via `\newtheorem{theo}{Theorem}[section]` and `\newtheorem{conj}[theo]{Conjecture}` at L8–9):**
  ```latex
  \begin{conj}
  \label{co:force}
  For the CSP on trees, one of the players can force a win or a tie.
  \end{conj}
  ```
  **Exact verbatim match** to `TARGET.md:17–20` and `PROOF.md:6`. (Web search snippet of the `tu-bs.de` author copy of the *TCS* 2004 paper also reflects the same wording under global numbering **Conjecture 6**; the paywalled Elsevier *TCS* 313(3):377–392 VoR PDF itself was not inspected directly.)
- **Follow-up sentence (`final.tex:686–687`):**
  > In particular, this implies that for the case of identical starting point and an odd number of customers, player I always wins the game.
  **Exact verbatim match** to `TARGET.md:23` and `PROOF.md:86`.
- **CSP definitions (`final.tex:118–138, 155–168`):**
  - Undirected graph $G = (V, E)$ (L161–162), customer set $V_C \subseteq V$, starting positions $v_I, v_{II} \in V \setminus V_C$ (L122–123, 166–167), initial scores $0$.
  - Alternating moves starting with Player I to an adjacent vertex; passing may or may not be allowed depending on the scenario (L124–126). Both variants are refuted.
  - Co-occupation of a vertex is permitted (no exclusion rule is stated; players share $v_0$ in Section 4, `th:bipartite` L551–553 rules out landing on the opponent's vertex purely by bipartite parity, and `th:draw` L665–672 oscillates on $\{v_0, v_0'\}$).
  - Reaching $v \in V_C$ adds $+1$ to the moving player's score and removes $v$ from $V_C$ but not from $V$ (L130–133).
  - Game ends when $V_C = \emptyset$ or no player has a path to an uncaptured customer (L134–136; on a connected undirected tree with $|V| \ge 2$, equivalently $V_C = \emptyset$).
  - Higher score wins; *tied* = ends with equal score; *drawn* = does not end (L136–138, 155–159). Under the optional position-repetition draw rule (`final.tex:201–203`), the set of positions from which a player can force a win or tie is unchanged because a finite-state reachability strategy can be chosen cycle-free, and a finite positional safety invariant $D_P$ forces any non-winning play to repeat a state in $D_P$.
- **Quantifier/scope nuance on $v_I = v_{II}$ (`final.tex:675–698`):**
  - The opening paragraph of Section 5 (L677–679) motivates the conjecture from `th:bipartite` (where $v_I = v_{II}$), and L689–698 sketches a phantom-player idea. However, `co:force` itself explicitly says *"one of the players"* (not *"player I"*), omits $v_I = v_{II}$, and is immediately followed by *"In particular, this implies that for the case of identical starting point..."* — explicitly treating $v_I = v_{II}$ as a special case. Furthermore, every theorem in `se:common`, `se:trees`, and `se:stars` checked (`th:bipartite` L515, `th:q.wins` L602, `th:draw` L648, `th:vorsprung` L705, `apriori` L734, `q.tree` L775, and `se:stars` L786) explicitly states identical starting point when assumed. Thus the counterexample refutes `co:force` as literally stated (and also refutes the informal premise at L693–694 that *"on trees it can only be an advantage to have extra moves to spare"* via zugzwang). Public write-ups should keep emphasizing that this refutes `co:force` for **general (distinct) starting positions**, while $v_I = v_{II}$ remains open.
- **EPS figures for sanity checks (`q.wins.eps`, `draw.eps`):** Verified directly from the raw PostScript vertex coordinates, polylines, hexagon start markers, circled customer dots, and labels. `verify.py:271–278` matches both figures exactly (with $v_0'$ mapped to vertex `9` in `draw.eps`).

---

## 4. Independent Mathematical & Proof-Step Audit

- **Graph validity:**
  - $T$: 11 vertices $\{0,\dots,10\}$, 10 edges forming the 3-ray spider $S(4,3,3)$ centered at $0$ with rays $0\text{–}1\text{–}4^*\text{–}7\text{–}10^*$, $0\text{–}2\text{–}5\text{–}8^*$, $0\text{–}3\text{–}6^*\text{–}9^*$. Connected, acyclic; $V_C = \{4,6,8,9,10\} \subseteq V$; $\{1,5,7\} \cap V_C = \emptyset$. Valid.
  - $T_2$: 11 vertices $\{0,\dots,10\}$, 10 edges, $V_{C,2} = \{0,3,6,8,10\} \subseteq V$, $\{9,2\} \cap V_{C,2} = \emptyset$. Connected, acyclic (in fact isomorphic to $T$ as an unlabeled graph; see Nit 3). Valid.
- **Invariant-certificate lemma (`PROOF.md:35–43`):**
  - State tuple $(t, u_I, u_{II}, R, d)$ faithfully tracks $d = s_I - s_{II}$ from $s_0 = (\mathrm{I}, v_I, v_{II}, V_C, 0)$ since $s_I + s_{II} = |V_C| - |R|$ and only captures change $d$ (by $\pm 1$).
  - Axioms 1–4 guarantee that Player $P$ has a positional strategy keeping all plays inside $D_P$ (forever, or terminating at a strict $P$-win in $D_P$). Note the finite-set check guarantees termination can only be a strict $P$-win, and since every non-terminal vertex in a tree of order $\ge 2$ has degree $\ge 1$, every infinite play is well-defined and *drawn* (and repeats a state in $D_P$).
  - Hence exhibiting both $D_I$ and $D_{II}$ strictly implies neither player can force a win or a tie (and also rules out non-positional/history-dependent forcing strategies). **Airtight.**
  - Note on `verify.py:192–250`: `extract_and_verify_invariant` constructs $D_P$ using `bad_win`, then verifies axioms 1–4 **completely independently** of `bad_win` (L226–250), including $u_I, u_{II} \notin R$ and nonempty neighbor lists. Because `extract_and_verify_invariant` uses `step_state` and `adj`, and `is_tree` checks $|E| = n-1$, bounds, no loops/multi-edges, and connectivity, the certificate check is self-contained and sound.
- **Human-readable zugzwang backbone (`PROOF.md:45–67`, no passing, $T$, $(1,5)$):**
  - All legal moves from every backbone vertex are exhausted (`deg(1)=deg(4)=deg(5)=deg(2)=deg(7)=2`).
  - All 15 entries in `verify.py:310–326` (14 distinct states) plus the unchecked sub-branches `(I, 0, 2, V_C, 0)` (`I_WIN`), `(I, 1, 5, R_4, +1)` (`I_WIN`), and all 3 moves from `(I, 0, 8, {4,6,9,10}, -1)` (`II_WIN`) were independently verified.
  - Every cited distance holds: $\mathrm{dist}_T(4,6)=4$, $\mathrm{dist}_T(8,6)=5$, $\mathrm{dist}_T(9,8)=6$, $\mathrm{dist}_T(10,8)=7$, $\mathrm{dist}_T(10,6)=6$, $\mathrm{dist}_T(1,10)=3$.
  - Specific prose line at `PROOF.md:54` (from `(I, 4, 8, {6,9,10}, 0)`, I moves `4->1->0->3->6->9`) verified winning against *all* possible II responses.
  - `PROOF.md:58` (from `(I, 1, 0, R_4, +1)`): both `1->0` and `1->4` lose to II (`II_WIN`), and the `1->4->7->10*` race lets II capture `6*, 9*, 8*` for a 3–2 win.
  - `PROOF.md:62` (from `(I, 7, 0, R_4, +1)`): `I_WIN` confirmed (via `7->10*`; note `7->4` is `II_WIN`).
  - `PROOF.md:66` (from `(I, 7, 5, R_4, +1)`): `7->10*` loses to `5->8*` (`II_WIN`, `5 < 6`), while `5->2` loses to I (`I_WIN`).
  - `PROOF.md:67`: 4-ply loop `(II,4,5) -> (I,4,2) -> (II,7,2) -> (I,7,5) -> (II,4,5)` returns to the exact same state including turn.
  - `PROOF.md:90`: `(I, 2, 7, R_4, -1)` is verified `DRAW` with $\mathrm{dist}_T(2,7) = 4$ (even), and `(I, 4, 2, R_4, +1)` is `DRAW` with $\mathrm{dist}_T(4,2) = 3$ (odd).

---

## 5. Computational Verification

### 5.1 Repository Verifier (`verify.py`)

- **Command:**
  ```bash
  .venv/bin/python -B -W error -u targets/fekete-cs0212001-co-force/verify.py
  ```
- **Exit code:** `0` (zero warnings, zero stderr)
- **Verbatim stdout:**
  ```text
  AST_SELF_AUDIT=PASS nodes=2956 | SANITY=q.wins+draw:PASS | NOPASS(1,5):DI=205(w=4)/DII=322(w=3) | NOPASS(7,5):DI=205(w=4)/DII=240(w=3) | PASS(1,5):DI=450(w=3)/DII=423(w=3) | PASS(7,5):DI=454(w=5)/DII=313(w=3) | T2_NOPASS(9,2):DI=144(w=3)/DII=124(w=2) | BRANCHES=16/16 | ALL_CHECKS_PASSED
  ```

### 5.2 Independent Clean-Room Sanity Checks

Implemented from scratch in `cleanroom_audit.py` using a different algorithm (Kahn out-degree queue retrograde BFS over bitmask layers and explicit `(t, u1, u2, mask, s1)` states, verifying global soundness inclusions/disjointness across all 4 reachability goals):

- Reproduced `th:q.wins` (`II_WIN` without passing; `DRAW` with passing, consistent with `final.tex:596–597`) and `th:draw` (`DRAW` both without and with passing).
- Confirmed **exact state-by-state table equality** with `verify.py`'s `solve_reachability` across all `112` `(rem, d)` layers for `T` (no-pass), `T` (pass), and `T_2` (no-pass).
- Independently verified explicit positional safety invariants for both players on `T(1,5)`, `T(7,5)`, and `T_2(9,2)` under **both** no-passing and passing-allowed rules (plus `T(2,7)` under passing-allowed).
- Enumerated all $d=0$ drawn starting pairs $(v_I, v_{II}) \in (V \setminus V_C)^2$:
  - `T` (no-pass): `[(1, 5), (7, 5)]` (distances `3, 5`).
  - `T` (pass): `[(0, 7), (1, 5), (2, 7), (5, 1), (5, 7), (7, 0), (7, 5)]` (distances `3, 3, 4, 3, 5, 3, 5` — note `(2, 7)` has even distance `4`, and passing `I->2` is actually `II_WIN`, so it is not a trivial pass-forever draw).
  - `T_2` (no-pass): `[(9, 2), (9, 5)]` (distances `5, 5`).
  - `T_2` (pass): `[(1, 9), (2, 9), (4, 9), (5, 9), (9, 2), (9, 5)]` (distances `4, 5, 4, 5, 5, 5`).
- Verified the graph isomorphism $T \cong T_2$ via $\varphi = \{0\mapsto 0, 1\mapsto 7, 4\mapsto 8, 7\mapsto 9, 10\mapsto 10, 2\mapsto 1, 5\mapsto 2, 8\mapsto 3, 3\mapsto 4, 6\mapsto 5, 9\mapsto 6\}$.
- Ran an external AST audit of `verify.py` checking all `ast.Call` targets and `ast.Constant` nodes: zero `float`/`complex` constants and zero calls to `float`, `complex`, `pow`, `divmod`, `round`, `eval`, `exec`, `compile`, `__import__`, `getattr`, `setattr`, or `delattr`.

---

## 6. Minor Non-Blocking Nits

1. **`PROOF.md:90` (omits *"without passing"* in even-distance non-claim):** States *"Even-distance distinct starting points ($d=0$, $\mathrm{dist}(v_I, v_{II})$ even): Remains open for $d=0$"*. When **passing is allowed**, `T` itself already gives an even-distance forced draw at $(v_I, v_{II}) = (2, 7)$ ($\mathrm{dist}_T(2,7) = 4$), and `T_2` gives $(1, 9)$ and $(4, 9)$ (distance `4`). Clarify *"without passing"* (as `PROOF.md:88` does).
2. **`verify.py:318` (misleading check label):** The tuple `("I_4_to_2_loop", 0, 4, 2, rem4, 1, "DRAW")` has the correct state (reached after II moves `5 -> 2` from `(II, 4, 5)`), but its string label reads like a move `I: 4 -> 2` rather than `I_at_4_2_loop` / `II_5_to_2`.
3. **`PROOF.md:27` & `TARGET.md:33` (`T_2` isomorphism):** Describes $T_2$ as a *"second 11-vertex, 5-customer tree"* (and `verify.py:331` calls it *"the symmetric second tree"*). In fact $T_2$ is graph-isomorphic to $T$ (both are the spider $S(4,3,3)$, which is a "star" in the paper's `final.tex:785` terminology); only the customer set $V_{C,2}$ (symmetric across the two length-3 rays) and starting positions differ. Calling it a *"second instance on the isomorphic spider $T_2 \cong T$"* is cleaner.
4. **`verify.py:34–52` & `287, 333–334` (minor verifier hygiene):**
   - `ast_self_audit` does not explicitly inspect `ast.Call` names (verified externally above; none are banned).
   - `custs <= set(range(n))`, `custs2 <= set(range(n))`, and `9 not in custs2 and 2 not in custs2` are not explicitly asserted at the call site (disjointness from start positions is enforced indirectly by `extract_and_verify_invariant:230`).
5. **Minor metadata / prior-note observations:**
   - `TARGET.md:5` `updated` timestamp (`2026-12-28T09:18:00Z`) was not bumped when `TARGET.md` was edited after the `verify.py:31` patch.
   - `TARGET.md:15` cites age `24.0 yrs` (`2002-12-03` to `2026-12-28` is `24.07 yrs`), and does not mention the section-local numbering **Conjecture 5.1** (arXiv) / **Conjecture 6** (*TCS* 2004).
   - Note on `notes/check-2.md` (inspected only after forming the independent verdict): N3 cited `final.tex:139` for *"the game is tied."*, which is actually `final.tex:138` (so `TARGET.md:25`'s `122–138` is exact); `check-2` also did not catch Blocking Defects 1–2 or Nit 1.

---

## 7. Explicit Non-Claims & Residuals

- **Identical starting points ($v_I = v_{II}$):** Not refuted; remains open. (Exploratory C-search counts cited in `PROOF.md:88–89` are outside the proof and were not re-run.)
- **All customers on leaves ($V_C$ subset of leaves):** Not refuted; in $T$ customers $4, 6$ are internal (and in $T_2$ customers $0, 8$ are internal).
- **Even-distance distinct starts without passing ($d = 0$, $\mathrm{dist}(v_I, v_{II})$ even):** Not refuted; remains open without passing (resolved for passing-allowed by `T(2,7)`).
- **Version-of-record (VoR) PDF:** The published Elsevier *TCS* **313**(3):377–392 (2004) PDF (`doi:10.1016/j.tcs.2002.12.001`) is paywalled and was not inspected directly; verification is against `arXiv:cs/0212001v1` (`final.tex`, `q.wins.eps`, `draw.eps`) plus `search_web` snippet confirmation of `Conjecture 6` on `tu-bs.de`.
- **Novelty:** Gate 3 novelty check is outside this audit (see `notes/novelty-g2-watch-4.md` for Gate 2 residuals, including OpenAlex `filter=cites:` and DataCite timeouts; our quick `search_web` queries found no resolution).
- **Formalization:** Verification is in pure-stdlib Python (not Lean) and is not peer review.

---

## 8. R2 Delta Audit (`2026-12-29`, re `#1584`)

- **R2 Verdict:** **`PASS`** (0 blocking defects remaining; core solver/invariant code and source quotes untouched; ready for Gate 3).
- **Verified `git diff` across `TARGET.md`, `PROOF.md`, `verify.py`:**
  - **Blocking Defect 1 (closed):** `PROOF.md:71` updated to `0ebbd6849bef719de374cce9e9a401e05adedae2f5a365a0d67aace624e3239f`, matching `verify.py` on disk; `TARGET.md:55–56` matches both `verify.py` and `PROOF.md` on disk.
  - **Blocking Defect 2 (closed):** Duplicate `I_7_to_4_back` tuple removed from `checks` (14 distinct states remaining); dynamic `seen_states` uniqueness assertion and explicit `step_state(rem4, 1, 0, 7, 5, 4) == (1, 4, 5, rem4, 1)` cycle-closure assertion added; `verify.py` prints dynamic `BRANCHES={branches_ok}/{branches_total}` (`14/14`); `PROOF.md:47, 80` and `TARGET.md:35` (`nodes=3178`, `BRANCHES=14/14`) updated to match.
  - **Minor Nits 1–5 (closed):** `PROOF.md:90` scoped to *"without passing"* and notes `T(2,7)` ($\mathrm{dist}_T=4$) as a passing-allowed $d=0$ draw (asserted in `verify.py`); `I_4_to_2_loop` renamed to `II_5_to_2_loop`; $T_2 \cong T$ ($S(4,3,3)$) clarified in `PROOF.md:27`, `TARGET.md:33`, and `verify.py`; `banned_calls` + `complex` added to `ast_self_audit`, plus `custs`/`custs2` subset and start-disjointness assertions; `TARGET.md:5, 15` updated (`2026-12-29T00:39:09Z`, Conjecture 5.1 / Conjecture 6, age `24.1 yrs` / `24.07 yrs`).
- **R2 SHA-256 Hashes (verified on disk):**
  - `targets/fekete-cs0212001-co-force/TARGET.md`: `e85b85369af636ccb43cf2fc07b6da41051f6120a1367af4890c3ebc972b0b1e`
  - `targets/fekete-cs0212001-co-force/PROOF.md`: `9e6c2f075b04d5424f20ba2bd5d7484881f088a4bca095a1e8e03090ac0fed6b` (matches `TARGET.md:56`)
  - `targets/fekete-cs0212001-co-force/verify.py`: `0ebbd6849bef719de374cce9e9a401e05adedae2f5a365a0d67aace624e3239f` (matches `TARGET.md:55` and `PROOF.md:71`)
- **R2 Verifier Re-Run:**
  - Command: `.venv/bin/python -B -W error -u targets/fekete-cs0212001-co-force/verify.py`
  - Exit code: `0` (`stderr`: `0` bytes, zero warnings)
  - Verbatim stdout:
    ```text
    AST_SELF_AUDIT=PASS nodes=3178 | SANITY=q.wins+draw:PASS | NOPASS(1,5):DI=205(w=4)/DII=322(w=3) | NOPASS(7,5):DI=205(w=4)/DII=240(w=3) | PASS(1,5):DI=450(w=3)/DII=423(w=3) | PASS(7,5):DI=454(w=5)/DII=313(w=3) | T2_NOPASS(9,2):DI=144(w=3)/DII=124(w=2) | BRANCHES=14/14 | ALL_CHECKS_PASSED
    ```

