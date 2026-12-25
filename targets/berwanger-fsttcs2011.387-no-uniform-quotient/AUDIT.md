# Adversarial Audit Report: `berwanger-fsttcs2011.387-no-uniform-quotient` (Pass 2: `PASS`)

**Verdict: `PASS`**

**Target:** `targets/berwanger-fsttcs2011.387-no-uniform-quotient/`  
**Primary Source:** Dietmar Berwanger, Łukasz Kaiser, and Bernd Puchala, *"A Perfect-Information Construction for Coordination in Games"*, *FSTTCS 2011*, *LIPIcs* **13**:387–398 (`doi:10.4230/LIPIcs.FSTTCS.2011.387`), Sections 2–6 (Definition 6, p. 394; Section 6 "Outlook", p. 398).  
**Auditor:** `audit-4` (strictly blind Pro audit; read only `TARGET.md`, `PROOF.md`, `verify.py`, and the downloaded primary-source PDF).  
**Pass-1 Verdict:** `NEEDS_FIX` (caught three blocking defects: over-claim dropping $\sim_1$-preservation of $\phi_{K'}$ refuted by 8-position $q_{\text{split}}$; unstated finiteness of companion models $q(K)$; Theorem 2 omitted $G \times A_W$ transition definition and failed under standard pre-update product $G \times_{\mathrm{pre}} A_W$).  
**Pass-2 Verdict:** **`PASS`** (all three blocking fixes and all three minor slips cleanly resolved and verified).

---

## 1. Primary-Source Verification

Checked directly against the downloaded *LIPIcs* VoR (`LIPIcs.FSTTCS.2011.387.pdf`, 12 pages):

- **Verbatim Open Problem (Section 6 "Outlook", p. 398):**
  > *"Does there exists a uniform quotienting function $q$ such that $\mathrm{Tr}^q(G)$ preserves winning strategies for all (even non-observable) winning conditions and is finite for hierarchical games? If not, does such a quotient $q_W$ exists for each regular (non-observable) winning condition $W$ separately?"*
  Matches `TARGET.md` word-for-word; `TARGET.md` and `PROOF.md` honestly report Q1 = **NO** (Theorem 1), rule out the minimal 2-state DBA product core for $W = GF(g)$ (Theorem 2), and leave Q2 open.
- **Definitions (§2–§4, pp. 389–395):** Distributed games, hierarchy ($\sim_0 \subseteq \dots \subseteq \sim_{n-1}$), epistemic models, homomorphisms preserving both $P_v$ and $\sim_i$, cores (Lemma 2), `Update`/`Next`, and Definition 6 ($\mathrm{Tr}_q(G)$) match the primary source faithfully.

---

## 2. Pass-2 Verification of All Fixes

All items from the Pass-1 checklist were inspected line-by-line across `TARGET.md`, `PROOF.md`, and `verify.py`:

1. **Theorem 1 $\sim_1$-preservation of $\phi_{K'}$ (`PROOF.md` lines 25, 63; `TARGET.md` line 20) — VERIFIED AIRTIGHT:**
   - Restored $\sim_1$-preservation of $\phi_{K'} : K' \to q(K')$ (forward homomorphism for $P_v$ and $\sim_1$, without requiring any reverse homomorphism $q(K') \to K'$), matching Claim 1.3 line 70 and transparently noting why $\sim_1$-preservation is essential when $q$ may inspect history strings.
2. **Theorem 1 finiteness of companion models $q(K)$ (`PROOF.md` lines 20–22, 63, 81; `TARGET.md` line 20) — VERIFIED AIRTIGHT:**
   - Explicitly requires $q$ to map finite epistemic models to **finite** nonempty companion models $q(K)$ (and $\mathrm{Tr}_q(G)$ to have finite reachable positions and move set $\Delta^q$), rigorously justifying $M := \max_{t \ge 1} |K_t^q| < \infty$.
   - *(Minor non-blocking prose nit: the parenthetical remark in `PROOF.md` line 22 noting that finiteness of $\Delta^q$ alone forces $|K_t^q| < \infty$ technically depends on the number of compatible tuples $|A_0|^{|K_t^q / \sim_0|}$, i.e., finiteness of $\sim_0$-classes rather than $|K_t^q|$ if a hypothetical $q$ merged infinitely many worlds into one $\sim_0$-class; this does not affect the proof because lines 20, 25, 63, and 81 explicitly hypothesize finite $q(K)$.)*
3. **Theorem 2 explicit product transitions & 8-vertex delayed game $G'$ (`PROOF.md` lines 105–142; `TARGET.md` line 22; `verify.py` lines 697–830) — VERIFIED AIRTIGHT:**
   - Explicitly defines both **post-update (Moore)** $G' \times_{\mathrm{post}} A_W$ ($(v, q) \xrightarrow{a} (v', \delta(q, v'))$) and **pre-update (automata-theoretic)** $G' \times_{\mathrm{pre}} A_W$ ($(v, q) \xrightarrow{a} (v', \delta(q, v))$) with initial state $(v_0, q_1)$ and Büchi objective $GF(V' \times \{q_0\})$ (equivalent to $GF(g)$ on vertex projections under both conventions).
   - Upgrades the game to the 8-vertex delayed hierarchical game $G'$ ($a \to a' \to x$, $g \to g' \to \{x, t\}$, $\sim_0 = \mathrm{id}_{V'} \cup \{(x, t), (t, x)\} \subseteq V' \times V' = \sim_1$).
   - Winning strategy $\sigma_0(\pi) = L$ iff $\pi$ ends in $a' u$ ($u \in \{x, t\}$) respects $\sim_0^*$ on all of $(V')^*$ and visits $g$ at least once every 6 steps (max 5 non-$g$ steps).
   - Under **both** conventions ($(s_2, s_3) = (q_0, q_1)$ for $\times_{\mathrm{post}}$ and $(q_1, q_0)$ for $\times_{\mathrm{pre}}$), since $g' \neq g$ gives $\delta(s_3, g') = q_1$, we get $K_0 \to K_1 \xrightarrow{R} K_2 \to K_3 \to U_4$ with $\mathrm{core}(U_4) \cong K_1$. Every strategy avoiding $L$ produces the losing world-sequence $v_0 (x a a')^\omega$; any strategy playing $L$ at the $m$-th visit to $K_1$ ($m \ge 1$) yields the losing world-sequence $v_0 (t g g')^{m-1} t\, \mathrm{dead}^\omega$ (with $(\mathrm{dead}, q_1)$ persisting in every subsequent core because $\sim_1'$ is total and retractions preserve $P_{(\mathrm{dead}, q_1)}$).
4. **All 3 minor slips fixed:**
   - Claim 1.1 (`PROOF.md` lines 53–55): distinguishes the $(2^{d+1}+4)$-state valid-play safety DFA from the $(2^{d+1}+6)$-state $V^\omega$ safety DFA (`need_any`, `acc0`, `acc1`), both verified in `verify.py`.
   - Theorem 2 (`PROOF.md` line 133): covers the general $m$-th visit $L$-branch $v_0 (t g g')^{m-1} t\, \mathrm{dead}^\omega$.
   - Claim 1.3 (`PROOF.md` lines 89–90): includes explicit $\lambda_{k+2}, \lambda_{l+1}$ isomorphisms for $F_{k+2}^q, F_{l+1}^q$.

---

## 3. Verification Runs (Pass 2)

1. **Patched target verifier:**
   - Command: `.venv/bin/python -B -W error -u targets/berwanger-fsttcs2011.387-no-uniform-quotient/verify.py`
   - Result: **`EXIT=0`**, output:
     ```text
     THM2_GPRIME_POST_OK cores=9 mh=16 wins=False
     THM2_GPRIME_PRE_OK cores=9 mh=19 wins=False
     THM2_G6_REGRESSION_OK post_wins=False(cores=6,mh=11) pre_wins=True(cores=8,mh=22)
     ALL_CHECKS_PASSED
     ```
2. **Independent AST purity check** on patched `verify.py`: zero `float`, `complex`, `ast.Div`, or `ast.FloorDiv` nodes (`AST_CLEAN_BERWANGER`).
3. **Independent zero-shared-code verifier (`/tmp/audit4_berwanger_independent.py`):**
   - Independently solved full reachable $\mathrm{Tr}_{\mathrm{core}}(\mathcal{A}, W_d)$ (5 core models; backward attractor confirms coalition loses for $d = 1, 2, 3$), tested non-core $M = 3$ $\sim_1$-preserving quotient `q3`, and independently built full reachable Miyano–Hayashi universal-Büchi graphs for $G'$ confirming `cores=9, wins=False` under both post-update and pre-update conventions (and matching the 6-vertex `G` regression: `post` loses, `pre` wins).

---

## 4. Final Verdict

**`PASS`** — Ready for Gate 3 novelty check (`watch-1`).
