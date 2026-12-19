# Blind Adversarial Audit (`audit-2`) — `ito-2008-weighted-matching-reconfig`

- **Auditor:** `audit-2` (Pro), strictly blind.
- **Files inspected:** Ito–Demaine–Harvey–Papadimitriou–Sideri–Uehara–Uno *ISAAC 2008* (`Reconfiguration.pdf` §3 p. 8 verbatim conjecture verified via search snippet) & *TCS* 412(12–14):1054–1065 (2011) (`NPReconfiguration_TCS/paper.pdf` browsed directly for matching reconfiguration setup), `TARGET.md`, `PROOF.md`, `notes/check-1-report.md`. Author scratch notes and author's `verify.py` were **not** read.
- **Independent verification rerun (`audit-2`):**
  `.venv/bin/python -B -W error -u targets/ito-2008-weighted-matching-reconfig/notes/check-1-verify.py`
  Exit code `0`:
  `PASS: zero-float/zero-Div check OK; duals_and_weights=OK, 36_step_seq=OK, gadget_8x2_AND_and_basins=OK (max_states=13318), delta12_serial=OK (states=653), lem4_r0_exits=OK (states=13318)`
- **Verdict:** **PASS** (0 blocking defects; completely airtight, self-contained, elementary LP-dual proof refuting the 18-year-old Ito et al. polynomial-time conjecture for edge-weighted matching reconfiguration under TAR; 4 tiny non-blocking clarity nits noted in §4 for `@attack-4` when setting `status: audited`).

---

## 1. Statement & Primary Source Fidelity

- Verbatim *ISAAC 2008* §3 p. 8 quote (`TARGET.md` L16) confirmed word-for-word against `Reconfiguration.pdf`: *"We note in passing that the matching reconfiguration problem for edge-weighted graphs seems quite a bit more complicated; however, we conjecture that it also can be solved in polynomial time."*
- Problem setup (`TARGET.md` L30–32, `PROOF.md` §1.1) matches Ito et al. (*TCS* 2011) and Ito–Kakimura–Kamiyama–Kobayashi–Okamoto (*COCOON* 2017 / *JCO* 37(2):454–464, 2018 §4) verbatim under the TAR rule ($|M_{t-1} \triangle M_t| = 1$, $w(M_t) \ge k$).
- Base problem: NCL Configuration-to-Configuration (C2C) on simple (planar, 3-connected) AND/OR constraint graphs is $\mathsf{PSPACE}$-complete (Hearn–Demaine, *TCS* 343:72–96, 2005, Cor. 6, Thm. 9, §4).

---

## 2. Mathematical Soundness Audit

- **Lemma 1 (`COPY` subdivision & 3-clause disjoint-controller normal form, `PROOF.md` L37–60):** **PASS.**
  - Both directions of NCL equivalence verified: forward uses the 2-step reversal $(b_2, b_1)$ via neutral state $(u \to w_b, v \to w_b)$; backward freezes $D_t(b) = D_{t-1}(b)$ in the neutral state (strictly $+2$ excess inflow at the head, $+0$ at the tail, at most 1 edge reversed per step, no neutral states at endpoints).
  - Symmetry of the flip predicate $\Phi_e(x) = L_0(e) \land L_1(e) \land L_2(e)$ verified: since $D'$ is valid, the tail of $e$ already has inflow $\ge 2$ from its other edges, so reversing $e$ stays valid iff *both* endpoints have inflow $\ge 2$ from their remaining incident edges.
  - Because no blue edge joins two AND vertices in $H'$, each edge needs 2 or 3 clauses (padded by $\top$); simplicity of $H'$ gives pairwise disjoint controller sets across $L_0(e), L_1(e), L_2(e)$; $\deg_{H'} \le 3$ caps each literal $(x_f = b)$ at multiplicity $\le 2$.
- **Construction & Lemma 2 (`PROOF.md` L64–157):** **PASS.**
  - All 20 dual potentials $y(0..19)$ ($\sum y = 82$, all 10 odd vertices $y \ge 4$), all 20 tight cycle edge weights, all 5 degree-2 heavy vertices $\{v_5, v_7, v_{10}, v_{14}, v_{18}\}$ ($y \ge 8$), disjoint input `{1, 3, 4}` and output `{11, 17}` ports, bridge slacks $\{1, 2, 1\}$, simplicity (no parallel bridges since each 2-literal clause comes from 2 distinct edges at an OR vertex), $\Delta(G) \le 4$, 7 constant weights $\{4, 6, 7, 8, 9, 10, 12\}$, and optimality of $M(x)$ ($w(M(x)) = \mathrm{OPT} = 82N + 4m_D$) verified.
  - All 36 steps of Lemma 2 checked (disjointness, matching validity, $D \le 13$, restoration of $a_0, a_1, a_2$, exact flip $M_i^{(0)} \to M_i^{(1)}$).
- **Lemma 3 (Deficit decomposition & Weight-12 Parity Lockout, `PROOF.md` L164–196):** **PASS.**
  - Exact additive decomposition $D(M) = \sum_{i=1}^N d_i(M) + d_{\mathcal{D}}(M) \le 13$ verified (each bridge charged uniquely to its receiving cycle).
  - Canonical characterization ($D = 0 \iff M = M(x)$), at-most-one exposed heavy vertex ($8 + 8 = 16 > 13$), and all five clauses (a)–(e) of Weight-12 Parity Lockout verified line-by-line (including non-existence of edges touching two $y = 0$ vertices or bridges touching $y = 0$ vertices, ruling out the bridge-free case along any simple path and forcing $p \in \{v_3, v_{11}, v_{17}\}$ and adjacent $y = 0$ exposed vertex $w$).
- **Lemma 4 (Zero-local-deficit basins, exhaustive weight-12 table, & unique $R_0$-exit, `PROOF.md` L197–246):** **PASS.**
  - Verified all 5 segments at $d_i(M) = 0$ and all 32 signatures $\beta \in \{0, 1\}^5$: exact partition $R_0 \sqcup R_1$ plus forced output bridge on $v_{17}$ for $R_0 \setminus \{00000\}$ and on $v_{11}$ for $R_1 \setminus \{11111\}$.
  - Checked all 7 weight-12 edges $\times$ all 3 odd ports $p \in \{v_3, v_{11}, v_{17}\}$ by hand (including dead-end pocket analysis for $e_{18}$ with $p = v_{17}$ and $e_9$ with $p = v_{11}$, confirming $D = 9$ leaves remaining budget $4$, forbidding any other heavy-bit flip or bridge deletion).
  - Independently checked all non-weight-12 heavy-bit flips ($e_5$ wt 8, $e_6/e_7$ wt 10): by Lemma 3(2), while $v_5$ ($y=8$) or $v_7$ ($y=10$) is exposed, all 4 other heavy bits remain strictly frozen, so every transition is Hamming-1 and stays in $R_0$ (with $00000/00010 \not\to 01000/01010$ since exposing $v_9$ [$y=4$] alongside $v_7$ [$y=10$] hits $D \ge 14 > 13$). Thus $00000 \to 00001$ (`-e_{18}` on $v_3$) is indeed the unique heavy-bit exit from $R_0$.
- **Lemma 5 (Global serialization & 3-clause necessity, `PROOF.md` L247–294):** **PASS.**
  - **Step 1:** Existence of last $R_0$-exit $t_A \in (t_1, t_2)$ (checkpoint $A_i$), existence of first $t^* \in (t_A, t_2]$ with $e_3, e_{17} \in M_{t^*}$ (verified for both $\{11111, 11101\}$ and $\{11100, 01100, 00100\}$ via the last $\beta_2: 0 \to 1$ flip before $t_2$), elimination of Case A (adding $e_{17}$ with $e_3 \in M_{t^*-1}$ forces last $v_{18}$-exposing deletion $t_{\mathrm{del}}$ to delete $e_{18}$—since deleting $e_{17}$ contradicts minimality of $t^*$—which forces $d_i(M_{t_{\mathrm{del}} - 1}) = 0$ on $(t_1, t_2)$), and existence of last $e_4$-deletion $t_B \in (t_A, t^*)$ as a checkpoint $B_i$ (time-reversal symmetry verified).
  - **Step 2:** $d_i(M_t) \ge 1$ on $(t_1, t_2)$ caps $d_k(M_t) \le 12 < 13$ for all $k \neq i$, preventing any $A_k/B_k$ checkpoint in $(t_1, t_2)$; hence all $t_B$'s are strictly distinct and every $C_k$ ($k \neq i$) has $\beta(C_k; M_{t_A}), \beta(C_k; M_{t_B}) \in R_{x_k}$ with $x_k = \tau_k(M_{t_B - 1})$.
  - **Step 3:** $L_0(i)(x) = 1$ at $t_A$ (via Lemma 4(1) + unique bridge $e^*$), and for any $q \in \{1, 2\}$ with $L_q(i)(x) = 0$ and any controller $C_k$ of $L_q(i)$, $C_k$ cannot delete the weight-12 edge on $u_{\mathrm{bad}} = \mathrm{out}_{1-x_k}(k)$ at any $t' \in (t_A, t^* - 1]$ (since $d_i(M_{t'}) \ge 1$ would force the unique bridge $e^\dagger$ into $B_{\mathrm{in}}(C_i)$, yet $C_k$ has no bridge from $\mathrm{out}_{x_k}(k)$ to $C_i$ by disjoint controller sets and $u_{\mathrm{bad}}$ is exposed at $t'$).
  - **Step 4:** Both $L_1(i)(x) = 0$ (last $v_3$-deletion $s_0 \in (t_A, t^*)$ forces $e_{17} \in M_{s_0 - 1}$, $v_4$ exposed at $s_0$, and $D(M_{s_0}) \ge 14$ under both $b_0$ and $e_2$) and $L_2(i)(x) = 0$ (last $v_4$-deletion $s_1 \in (t_A, t^*)$ must delete $e_4$ with $b_0$ on $v_3$, locking $b_0$ in place until $t^* - 1$ since deleting $b_0$ gives $D \ge 14$) yield ironclad contradictions.
- **Theorem 1 (`PROOF.md` L299–306):** **PASS.** Completeness + checkpoint-linearized soundness induction establish strong $\mathsf{PSPACE}$-completeness.

---

## 3. Exact Scope — What Is and Is Not Established

- **Label:** `written proof, internally audited` (not peer-reviewed; duals, 36-step flip, exhaustive $8 \times 2$ single-gadget BFS up to 13,318 states, $\Delta = 12$ serialization, and Lemma 4(2)/(3) weight-12 table verified by independent zero-float/zero-`Div` computation).
- **Established:** Complete refutation of the polynomial-time conjecture of Ito–Demaine–Harvey–Papadimitriou–Sideri–Uehara–Uno (*ISAAC 2008* §3 p. 8 / *TCS* 2011 §5; restated *JCO* 2018 §4): **Weighted Matching Reconfiguration under the TAR rule is strongly $\mathsf{PSPACE}$-complete**, even on simple graphs of maximum degree $\Delta(G) \le 4$, with 7 constant positive integer edge weights $\{4, 6, 7, 8, 9, 10, 12\}$, maximum-weight perfect matchings $M_s, M_t$ ($w(M_s) = w(M_t) = \mathrm{OPT}$), and threshold $k = \mathrm{OPT} - 13$ (hence no poly-time algorithm exists unless $\mathsf{P} = \mathsf{PSPACE}$).
- **Not established:**
  1. **Bipartite graphs:** Note the 20-cycle gadget $C_i$ is bipartite, and input ports `{1, 3, 4}` include both parities (`1, 3` odd, `4` even) while output ports `{11, 17}` are odd, so $G$ is **non-bipartite** (bridges into $v_{i, 1}, v_{i, 3}$ join odd-to-odd); complexity on **bipartite** graphs (and on planar graphs, since `H'`-to-`G` bridge routing is not shown planar) remains open.
  2. **Smaller weight palettes / thresholds:** Complexity for binary weights $\{1, 2\}$ (or $< 7$ distinct weights), or for tighter thresholds $k > \mathrm{OPT} - w_{\max}$ (e.g. $k = \mathrm{OPT} - w_{\min}$), is not settled by this construction.
  3. **Token Jumping (TJ) / non-TAR rules:** Does not affect the polynomial-time TJ results for maximum-weight bipartite matchings / 2-matchings (Ito et al., *JCO* 2018).
  4. **Primary-source caveat:** The *ISAAC 2008* §3 verbatim quote was directly verified; full text of *TCS* 2011 §5 (p. 12) was truncated during PDF browse (its existence/open status is corroborated by *ISAAC 2008* §3 and *JCO* 2018 §4).

---

## 4. Non-Blocking Clarity Nits (Optional Polish for `@attack-4` on `status: audited`)

1. `PROOF.md` L249: change `"$M$ has $e_{i, 18}$ or $e_{i, 17}$ absent"` to `"$M$ has both $e_{i, 18}$ and $e_{i, 17}$ absent (with $\{v_{i, 18}, v_{i, 19}\}$ or $\{v_{i, 17}, v_{i, 18}\}$ exposed)"`.
2. `PROOF.md` L266 & L268: on L266 specify `"after the last flip $\beta_2: 0 \to 1$ before $t_2$, $\beta_2$ stays $1$ while $\beta_3$ flips $1 \to 0$ via $-e_{i, 13}$"`; on L268 add one clause noting that at the last $v_{i, 18}$-exposing deletion $t_{\mathrm{del}} \in (t_A, t^* - 1]$, deleting $e_{i, 17}$ would give $e_{i, 3}, e_{i, 17} \in M_{t_{\mathrm{del}} - 1}$ contradicting minimality of $t^*$, so $t_{\mathrm{del}}$ must delete $e_{i, 18}$.
3. `PROOF.md` L274: change `"$\tau_k$ is constant throughout $[t_1, t_2]$"` to `"$\tau_k$ is constant throughout $[t_1, t_2 - 1]$"` (covering $[t_A, t_B]$; a checkpoint of $C_k$ could occur at $t_2$ where $d_i(M_{t_2}) = 0$, though never in $(t_1, t_2)$).
4. `PROOF.md` L278: note explicitly that $t' < t^*$ (since $t^*$ adds $e_{i, 3}$ rather than deleting a weight-$12$ edge of $C_k$), so $t' \in (t_A, t^* - 1] \subset (t_1, t_2)$ and $d_i(M_{t'}) \ge 1$ holds even when $t^* = t_2$.
