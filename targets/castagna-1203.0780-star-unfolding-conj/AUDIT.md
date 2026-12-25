# Adversarial Audit Report: `castagna-1203.0780-star-unfolding-conj` (Pass 2)

**Auditor:** `audit-3` (blind Pro audit, Pass-2 re-check after `#1853`/`#1867`)  
**Target:** `targets/castagna-1203.0780-star-unfolding-conj/`  
**Primary Source Checked:** G. Castagna, M. Dezani-Ciancaglini, and L. Padovani, *"On Global Types and Multi-Party Sessions"*, *Logical Methods in Computer Science* **8**(1:24):1–45, 2012 (`doi:10.2168/LMCS-8(1:24)2012`, `arXiv:1203.0780` — all 45 pages of the published PDF and arXiv `.tex` sources `sal.tex` and `appendix.tex` read directly).

## Verdict: `PASS`

All Pass-1 blocking and minor findings (`#1853`) have been completely and cleanly resolved. The upgraded 3-role counterexample family $\mathcal{G}_{K+1} = (\mathcal{H}^* \wedge \mathcal{G}'_{K+1}); \mathcal{G}_{\mathrm{env}}$ (specifically $\mathcal{G}_3$ for $K = 2$, alongside $\mathcal{G}_0 := \mathcal{G}_1$) **rigorously and unconditionally disproves BOTH readings** of the Section 5.3 conjecture (p. 20) — the main bounded-unfolding finite-disjunction reading (Sentence 1, for 0/1/2 unfoldings and indeed every fixed finite bound $K \ge 0$) AND the separate-conjuncts sufficiency reading (Sentences 2–3) — even when every global type is well-formed (Definition 4.2), even when $\mathcal{H}^*$ itself is algorithmically projectable, and even for semantic projectability (existence of any live session $\Delta \le \mathcal{G}_{K+1}$). The separate Appendix C $\wedge$-elimination conjecture (p. 43) is explicitly marked as a non-claim.

---

## 1. Resolution of All Pass-1 Audit Findings (`PASS`)

1. **Blocking Fix — Bounded-Unfolding Disjunction Gap (`RESOLVED`):**
   - Pass-1 identified that $\mathcal{G}_0$ alone failed to refute Sentence 1 (*"considering only zero, one, and two unfoldings of starred global types"*) under the combined finite-disjunction unfolding $\mathcal{G}^* \mapsto \mathsf{skip} \vee \mathcal{G} \vee \mathcal{G};\mathcal{G}$, because $\mathcal{G}_0^{\le 1}$ and $\mathcal{G}_0^{\le 2}$ were already unprojectable.
   - Pass-2 introduces the 3-role family ($K \ge 0$):
     $$\mathcal{G}'_{K+1} := \bigl(\mathcal{H}^K; (\mathtt{a}\!\to\!\mathtt{b}\!:\!1)\bigr) \vee (\mathtt{a}\!\to\!\mathtt{c}\!:\!2; \mathtt{c}\!\to\!\mathtt{a}\!:\!3), \qquad \mathcal{G}_{K+1} := (\mathcal{H}^* \wedge \mathcal{G}'_{K+1}); \mathcal{G}_{\mathrm{env}},$$
     with combined $K$-unfolding $\mathcal{G}_{K+1}^{\le K} := ((\bigvee_{h=0}^K \mathcal{H}^h) \wedge \mathcal{G}'_{K+1}); \mathcal{G}_{\mathrm{env}}$.
   - **Well-formedness (§3, Definition 4.2):** Verified analytically for all $K \ge 0$ (the $(4K+12)$-state trim NFA $M_{K+1}$ satisfies the exact diamond property) and computationally for $K = 0$ (12-state trim NFA and 12-state determinized trim DFA) and $K = 2$ (20-state trim NFA and 32-state determinized trim DFA).
   - **Projectability of $\mathcal{G}_{K+1}^{\le K}$ and all separate pieces (§4, Claims 1–2):** Verified line-by-line against Table 4 and Definitions 5.1–5.2. For every $K \ge 0$, the finite well-formed witness $\mathcal{S}_K^{\le K} = (\ell_K; \mathcal{U}_K) \vee (r_0; \mathcal{U}_K)$ satisfies $\mathcal{S}_K^{\le K}; \mathcal{G}_{\mathrm{env}} \le \mathcal{G}_{K+1}^{\le K}$ (soundness + permutation completeness) and is algorithmically projectable from $\Delta_{\mathrm{env}}$ (role $\mathtt{b}$ merges $(\mathtt{a}?1.\mathtt{a}!2)^K.\mathtt{a}?1.R_K$ with $R_K$ along the common $K$-round prefix and cleanly separates $\mathtt{a}?1.R_K$ from $\mathtt{a}?z.\mathtt{c}!z.\mathsf{end}$ at depth $K$ since $1 \ne z$; role $\mathtt{c}$ merges $\{\mathtt{a},\mathtt{b}\}?z.\mathsf{end}$ with $\mathtt{a}?2.\mathtt{a}!3.\{\mathtt{a},\mathtt{b}\}?z.\mathsf{end}$ via Definition 5.1 picking $\mathtt{a} \in \{\mathtt{a},\mathtt{b}\}$ since $z \ne 2$). Independently confirmed for $K = 2$ ($\mathcal{G}_3^{\le 2}$) by exact Section 3.2 operational-semantics BFS simulation in `/tmp/independent_castagna_pass2.py` (`55` reachable configurations, 100% live, `|tr| = 6`, `|G_3^{<=2}| = 46`, exact $\le$ containment and Parikh completeness). For $\mathcal{G}_3$, $\mathcal{H}^*$, $\mathcal{G}'_3$, $\mathcal{H};\mathcal{H}$, $\mathcal{H}\wedge\mathcal{G}'_3$, $\mathcal{H};(\mathcal{H}\wedge\mathcal{G}'_3)$, and $\mathcal{G}_3^{\le 2}$ are all well-formed and projectable.
   - **Impossibility Proof for $\mathcal{G}_{K+1}$ (§5, all $K \ge 0$):** Completely airtight. Checked step-by-step:
     - Any permutation $w_0 \in \mathsf{tr}(\mathcal{G}_{K+1})$ of $t_0$ must take the left branch $\ell_K$ and 0 copies of $\mathcal{H}^*$ (so $w_0 = t_0$ uniquely, projecting onto $\{\mathtt{a}\!\to\!\mathtt{b}\!:\!1, \mathtt{b}\!\to\!\mathtt{a}\!:\!2\}$ as $(\mathtt{a}\!\to\!\mathtt{b}\!:\!1, \mathtt{b}\!\to\!\mathtt{a}\!:\!2)^K \cdot (\mathtt{a}\!\to\!\mathtt{b}\!:\!1)$, strictly before $\mathtt{a}\!\to\!\mathtt{b}\!:\!z$, with no $\mathtt{c}\!\to\!\mathtt{a}$ message).
     - Any permutation $w_{K+1} \in \mathsf{tr}(\mathcal{G}_{K+1})$ of $t_{K+1}$ must take the right branch $r_0$ and $K+1$ copies of $\mathcal{H}^*$ (projecting as $(\mathtt{a}\!\to\!\mathtt{b}\!:\!1, \mathtt{b}\!\to\!\mathtt{a}\!:\!2)^{K+1}$, strictly before $\mathtt{a}\!\to\!\mathtt{b}\!:\!z$, with no $\mathtt{c}\!\to\!\mathtt{b}$ message; $\binom{2K+4}{2} = 28$ permutations for $K = 2$).
     - Causal bounds $k_r \ge r$ ($1 \le r \le K$) on $\mathtt{a}$'s $e_0$-run $\pi_{\mathtt{a}}$ and $m_r \le r$ ($1 \le r \le K+1$) on $\mathtt{b}$'s $e_{K+1}$-prefix $\pi_{\mathtt{b}}$ follow directly from FIFO buffer causality and the alternating projections; FIFO ordering on $(\mathtt{a},\mathtt{b})$ ensures $\mathtt{a}\!\to\!\mathtt{b}\!:\!z$ never precedes any of the $K+1$ copies of $1$.
     - The $2K+2$-phase interleaved replay executes every step enabled (at phase $2r-1$, for $r \ge 2$, $(\mathtt{b},\mathtt{a})$ holds 1 unread copy of $2$; at phase $2r$, $(\mathtt{a},\mathtt{b})$ holds $k_r - m_{r-1} \ge m_r - m_{r-1}$ unread copies of $1$; at phase $2K+1$, $\mathtt{a}$ consumes the $K$-th $2$, enqueues the remaining $1$s and $z$, and enters $\mathsf{end}$; at phase $2K+2$, $\mathtt{b}$ reads up to $m_{K+1} \le K+1$ copies of $1$ and enqueues the $(K+1)$-th $(\mathtt{b}\!\to\!\mathtt{a}\!:\!2)$), leaving $(\mathtt{b}\!\to\!\mathtt{a}\!:\!2)$ permanently orphaned at $\mathtt{a}:\mathsf{end}$ — contradicting Definition 3.3 (liveness).
     - Independently verified exhaustively across all 670 valid causal schedules $(k_1,\dots,k_K; m_1,\dots,m_{K+1})$ for $K = 0, 1, 2, 3$ in `/tmp/independent_castagna_pass2.py`.
   - **Appendix C non-claim:** Explicitly disclosed in `TARGET.md`, `COUNTEREXAMPLE.md`, and `verify.py`.
2. **Minor Fix 1 — NFA vs. DFA (`RESOLVED`):** `trans_g0` and `trans_g3` are correctly identified as trim NFAs, and `verify.py` determinizes and checks both the trim NFAs and determinized trim DFAs.
3. **Minor Fix 2 — Appendix C star-rule tests (`RESOLVED`):** `verify.py` L688–693 now explicitly tests both Appendix C star rules `O(S(P(H, Gp), ST(H)), Gp)`, `O(S(ST(H), P(H, Gp)), Gp)`, `O(S(S0, ST(H)), Gp)`, and `O(S(ST(H), S0), Gp)`.
4. **Minor Fix 3 — `depth <= 3` comment (`RESOLVED`):** `verify.py` L558 matches `gen_b_types(3)`.
5. **Minor Fix 4 — Published *LMCS* numbering & notation (`RESOLVED`):** `TARGET.md` and `COUNTEREXAMPLE.md` use published *LMCS* **8**(1:24):1–45 (2012) numbering and document notation correspondence clearly.

---

## 2. Computational Verification Summary

1. **Target script:**
   `.venv/bin/python -B -W error -u targets/castagna-1203.0780-star-unfolding-conj/verify.py` -> **exit `0`**:
   - `AST_CLEAN lines=820`
   - `WF_OK G_0=(H*^G'_1);G_env [NFA] states=12`, `[DFA] states=12`
   - `WF_OK G_3=(H*^G'_3);G_env [NFA] states=20`, `[DFA] states=32`
   - `BOUNDED_DISJ_PROJECTABLE_OK K=0 (2/2), K=1 (4/12), K=2 (6/46)`
   - `G3_SEPARATE_CONDITIONS_OK`, `PROJECTA_ALL_FINITE_AND_HSTAR_OK n=0..5`, `PROJECTA_DIRECT_REWRITES_FAIL_OK`
   - `OPERATIONAL_WITNESS_G0_OK |p0|=1 |p1|=6`, `OPERATIONAL_WITNESS_G3_OK |p0|=1 |p3|=28`
   - `EXHAUSTIVE_B_DEPTH3_NO_LIVE_TYPE checked=32767`, `ALL_CHECKS_PASSED`.
2. **Independent zero-shared-code Pass-2 audit (`/tmp/independent_castagna_pass2.py`):**
   `.venv/bin/python -B -W error -u /tmp/independent_castagna_pass2.py` -> **exit `0`**:
   - `G3_AUTOMATON_WF_OK nfa_states=20 dfa_states=32`
   - `G3_SESSION_AND_WITNESS_OK S2_le2_live_states=55 |tr|=6 |G3_le2|=46 |p0|=1 |p3|=28`
   - `CAUSAL_REPLAY_EXHAUSTIVE_OK K=0..3 schedules_verified=670`
   - `PASS2_INDEPENDENT_AUDIT_COMPLETE`.

---

## 3. Non-Blocking Cosmetic Note

- `COUNTEREXAMPLE.md` L57 & L132 and `verify.py` L13 state `"20-state determinized trim DFA"` for $\mathcal{G}_3$, whereas the actual powerset determinization of the 20-state NFA `trans_g3` has **32** states (as printed by `verify.py` itself: `WF_OK G_3=(H*^G'_3);G_env [DFA] states=32`, and independently confirmed in `/tmp/independent_castagna_pass2.py`). Purely cosmetic — both the 20-state trim NFA and 32-state trim DFA satisfy the exact Definition 4.2 diamond property.
