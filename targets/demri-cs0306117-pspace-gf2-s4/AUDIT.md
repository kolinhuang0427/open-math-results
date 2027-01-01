# Blind Audit Report — `demri-cs0306117-pspace-gf2-s4`

- **Verdict:** **`PASS`** *(upgraded from `FAIL` after surgical re-audit of the repaired [notes/draft-proof.md](notes/draft-proof.md) and `scratch/probe_demri/verify.py` on 2026-12-31; see §5 below. Both blocking gaps in Theorem 2 and all four minor nits are cleanly resolved, and the revised Sub-phase A/B call-depth proof and root-to-$v$ cap-inheritance proof survived adversarial verification.)*
- **Audited artifacts:** [TARGET.md](TARGET.md), [notes/draft-proof.md](notes/draft-proof.md), and `scratch/probe_demri/verify.py` (checked against primary source `arXiv:cs/0306117v2`, `demri-nivelle-submission2-tocl.tex`, and CrossRef `doi:10.1007/s10849-005-5788-9`).
- **Files modified:** This `AUDIT.md` only (`TARGET.md`, `notes/draft-proof.md`, and `verify.py` left untouched).

---

## 1. Primary-Source Statement & Definition Verification

1. **Verbatim Problem 2 (`arXiv:cs/0306117v2`, `demri-nivelle-submission2-tocl.tex` L3120–3124):** Checked directly against the extracted source file `demri-nivelle-submission2-tocl.tex` (Section 6, *Concluding Remarks*, item 2). The quotation in [notes/draft-proof.md](notes/draft-proof.md) (L7) matches verbatim.
2. **Comparison with Definition 3.2 (`demri-nivelle-submission2-tocl.tex` L1604–1640):** Demri & de Nivelle's automaton-based translation into $\mathsf{GF}^2$ uses exactly root predicate/formula with one free variable, binary-guarded persistence Horn clauses $\forall\alpha\beta\,[t_a(\alpha,\beta) \to \mathbf{q}(\alpha) \to \mathbf{r}(\beta)]$, and unary-guarded local trigger rules $\forall\alpha\,[\mathbf{q}(\alpha) \to \psi(\alpha)]$. Thus $\mathsf{GF}^2_{\mathrm{mon}\text{-}\mathrm{strat}}$ directly generalizes their syntactic profile over unrestricted first-order structures.
3. **DOI live-verification:** CrossRef confirms `doi:10.1007/s10849-005-5788-9` = *Journal of Logic, Language and Information* **14**(3):289–329 (2005), *Deciding Regular Grammar Logics with Converse Through First-Order Logic*.
4. **Scope (`CHARTER.md`):** $\mathsf{GF}^2_{\mathrm{mon}\text{-}\mathrm{strat}}$ is a clean, linear-time-recognizable, non-disjoint syntactic fragment of $\mathsf{GF}^2$ that naturally embeds all four target logics ($\mathrm{S4}$, $\mathrm{S4}_t$, $\mathrm{Grz}$, $\mathrm{G}$) in linear time without Turing-machine encodings, and Section 4 honestly labels the `EXPTIME`-hardness sharpness discussion as a sketch. Scope and substance satisfy `CHARTER.md` once the two proof gaps in Theorem 2 are fixed.

---

## 2. Verification of What Holds (Lemma 1, Theorem 1, Soundness, Key Cap Claim)

- **Lemma 1 (§1, L37–39):** Syntactic membership in $\mathsf{GF}^2$ and $O(|\Phi|)$ recognition hold. *(See Minor Nit 3 below regarding equality-free unary guards.)*
- **Theorem 1 (§2, L43–80 — linear-time embeddings of $\mathrm{S4}, \mathrm{S4}_t, \mathrm{G}, \mathrm{Grz}$):**
  - Soundness and completeness for $\mathrm{S4}$ and $\mathrm{S4}_t$ over unrestricted FO models via reflexive-transitive closure $R^*$ are airtight.
  - The Dual-Exclusion Sublemma for $\mathrm{G}$ and $\mathrm{Grz}$ (L67–69) is airtight.
  - Soundness and completeness for $\mathrm{G}$ (via Segerberg's finite strict tree model property + finite-branch unraveling using `strict_fwd` + Dual-Exclusion) and $\mathrm{Grz}$ (via finite posets + strict-part `<` + `r_{\mathrm{nnf}(\neg\psi)}` `strict_fwd`-only maximal witnesses + unraveling to finite poset $(T, E^*)$) are airtight. *(See Minor Nit 1 below on defining $\mathrm{size}(\psi)$ as NNF literal-unit size so $\mathrm{size}(\mathrm{nnf}(\neg\psi)) = \mathrm{size}(\psi)$.)*
- **Theorem 2 — Soundness (§3, L121–133):** Verified completely. Redirecting plateau-blocked calls to ancestor $w_a \in \mathrm{stack}$ preserves all four edge invariants ($S^+$ persistence, $S^-$ persistence, `strict_fwd` via $S^+(p_b) \subseteq t^+(w_b) = t^+(w_a)$, `strict_bwd` via $S^-(w_a) = S^-(w_b) \subseteq t^-(p_b)$), and satisfaction of finite-quantifier-depth existential demands $\alpha \in \mathcal{E}(\mathcal{P}, \mathcal{Q})$ on the resulting cyclic graph $H$ follows non-circularly by induction on quantifier depth.
- **Theorem 2 — Key Cap Claim (§3, L147–166):** Every case of the transfinite ordinal induction for the monotone least-fixed-point operator $F$ on $(T_{\mathrm{lfp}}, Q^+_{\mathrm{lfp}}, Q^-_{\mathrm{lfp}})$ was checked adversarially, including all three rule types (`local`, `strict_fwd`, `strict_bwd`), separation between $T_u$ and $\widehat{T}_u \setminus T_u$, and boundary cases $A_u \in \{-1, 0\}$. The Key Cap Claim itself is completely sound.
- **Verifier & independent adversarial checks:** `scratch/probe_demri/verify.py` passed (`RC=0`, `ALL_CHECKS_PASSED`) under `PYTHONHASHSEED=1` and `2`, and passed 17 additional independent adversarial tests (stratum-0 triggers, mutual `strict_fwd`/`strict_bwd` on the same edge, strong $\mathrm{Grz}$, $\mathrm{G}$-maximality, $\mathrm{S4}_t$ converse/validity formulas, and the explicit L174 counterexample formulas below).

---

## 3. Blocking Proof Gaps in Theorem 2 (Reasons for `FAIL`)

### Gap 1 (Major — False Statement in the `PSPACE` Call-Depth Proof, `notes/draft-proof.md` L171–176)

In the second bullet of the Polynomial Space Bound proof (`notes/draft-proof.md` L174), the draft claims:

> *"Once $\min(m^+, m^-) \le M - 1$ (say $m^+ = M, m^- \le M - 1$): ... On **any** switch $+ \to -$ (whether subformula-triggered or rule-triggered), $\mathrm{qstr}(\gamma_b) \le M - 1$ (since $(M, M)$ has already been exited by a rule body of stratum $\le M - 1$, and subformulas never raise $\mathrm{qstr}$) and $\max\mathrm{str}(S^-_2) - 1 \le m^- - 1 \le M - 2$, so $m^+_2 \le M - 1$, strictly dropping $M = \max(m^+, m^-)$ to at most $M - 1$."*

**This assertion is literally false.** An epoch with $M = \max(m^+, m^-)$ need not pass through $(M, M)$ at all, and a subformula-triggered switch $+ \to -$ inside $(m^+ = M, m^- \le M - 1)$ can preserve $\mathrm{qstr}(\gamma_b) = M$ and fail to decrease $M$.

**Explicit counterexample trace (valid in $\mathsf{GF}^2_{\mathrm{mon}\text{-}\mathrm{strat}}$ and legal in $\mathrm{Solve}$):**
Take $\mathcal{P} = \{p_0\}$, $\mathcal{Q}^+ = \{q_2, q_3\}$, $\mathcal{Q}^- = \emptyset$, strata $\mathrm{str}(p_0) = 0, \mathrm{str}(q_2) = 2, \mathrm{str}(q_3) = 3$, rules:
- `local` $q_3(x) \to \exists y\,(R(y,x) \land \exists z\,(R(y,z) \land \exists w\,(R(w,z) \land q_2(w))))$,
- `local` $q_2(x) \to P_{p_0}(x)$,

and root $\varphi_0 = \exists y\,(R(x,y) \land P_{p_0}(y) \land \exists z\,(R(y,z) \land P_{p_0}(z)))$. Trace a legal call sequence of $\mathrm{Solve}$:
1. **Call 0 (root):** $(m^+, m^-) = (3, 3)$, $S^+ = \emptyset$. Step (3) forward on $\gamma_f = P_{p_0} \land \exists z\,(R(y,z) \land P_{p_0}(z))$ ($\mathrm{qstr} = -1$) with $S^+_2 = \emptyset$ sets $m^-_2 = \min(3, \max(-1, -2)) = -1$.
2. **Call 1 ($d = +$):** $(m^+, m^-) = (3, -1)$, $S^+ = \emptyset$. Step (3) forward on $\gamma_f = P_{p_0}$ guesses $S^+_2 = \{q_3\}$ (legal since $\max\mathrm{str}(\{q_3\}) = 3 \le m^+ = 3$), keeping $(m^+, m^-) = (3, -1)$.
3. **Call 2 ($d = +$):** $(m^+, m^-) = (3, -1)$, $S^+ = \{q_3\}$. The `local` rule for $q_3$ fires, spawning backward step (4) with $\gamma_b = \exists z\,(R(y,z) \land \exists w\,(R(w,z) \land q_2(w)))$ ($\mathrm{qstr}(\gamma_b) = 2$) and $S^-_2 = \emptyset$: $m^+_2 = \min(3, \max(2, -2)) = 2$.
4. **Call 3 ($d = -$):** $(m^+, m^-) = (2, -1)$, so **$M = 2$ is entered directly at $(2, -1)$ without ever visiting $(2, 2)$**, with $\mathrm{qstr}(\gamma) = 2 = M$. Step (3) forward spawns $\gamma_f = \exists w\,(R(w,z) \land q_2(w))$ ($\mathrm{qstr} = 2$), giving Call 4 with $d = +$, $(m^+, m^-) = (2, -1)$, $\mathrm{qstr}(\gamma) = 2$.
5. **Call 4 ($d = +$) $\to$ Call 5 ($d = -$):** Step (4) executes a **$+ \to -$ switch** on $\gamma_b = q_2(w)$ ($\mathrm{qstr}(\gamma_b) = 2$) with $S^-_2 = \emptyset$: $m^+_2 = \min(2, \max(2, -2)) = 2$, so **$(m^+_2, m^-) = (2, -1)$ and $M = 2$ fails to drop on the $+ \to -$ switch**.

*(Also note on L172: $M \in \{-1, 0, \dots, m\}$ takes $m + 2$ values, not $m + 1$; at $M = -1$, $S^+ = S^- = \emptyset$ so no rules fire and depth is at most $|\Phi|$.)*

**Why the theorem is still true (required repair):** Partition each fixed-$M$ epoch by **$\mathrm{qstr}(\gamma)$** instead of $(m^+, m^-) = (M, M)$:
- *Sub-phase A ($\mathrm{qstr}(\gamma) \ge M$):* Every step keeping $\mathrm{qstr}(\gamma_{\mathrm{child}}) \ge M$ must spawn a strict subformula of $\gamma$ (because every trigger in $S^+ \cup S^-$ has stratum $\le M$, so every rule body has $\mathrm{qstr}(\rho) \le M - 1$), strictly decreasing $|\gamma|$ (at most $|\Phi|$ steps total across all directions; once $\mathrm{qstr}(\gamma) \le M - 1$, it can never rise back to $\ge M$ while $\max(m^+, m^-) = M$).
- *Sub-phase B ($\mathrm{qstr}(\gamma) \le M - 1$):* If $(m^+, m^-) = (M, M)$, the very next step drops $\min(m^+, m^-) \le M - 1$. Once $\min(m^+, m^-) \le M - 1$ (say $m^+ = M, m^- \le M - 1$), any backward step immediately yields $m^+_2 \le M - 1$ (strictly dropping $M$), while consecutive forward steps can run at most $1 + (2|\mathcal{Q}| + 1)|\Phi|$ steps before plateau loop-blocking forces termination or a backward step. (Symmetric when $m^- = M, m^+ \le M - 1$.)

### Gap 2 (Substantive Completeness Omission in Theorem 2, `notes/draft-proof.md` L167–169)

The parenthetical remark at L167 justifies the inductive $(m^+, m^-)$ cap along a forward step $p \to u$ by writing:

> *"since $p \to u$ is forward, $Q^-_{\mathrm{lfp}}(u) \subseteq Q^-_{\mathrm{lfp}}(p)$, so $\max\mathrm{str}(Q^-_{\mathrm{lfp}}(u)) \le \max\mathrm{str}(Q^-_{\mathrm{lfp}}(p)) \le m^-$ inductively."*

This only shows $\max\mathrm{str}(Q^-_{\mathrm{lfp}}(u)) \le m^-_u$ at $u$ itself, and does **not** justify why a **backward** child $v \to u$ below $u$ (where $Q^-_{\mathrm{lfp}}(u) \subseteq Q^-_{\mathrm{lfp}}(v)$ can grow!) still satisfies $\max\mathrm{str}(Q^-_{\mathrm{lfp}}(v)) \le m^-_u$ as required by step (4) (L114: *"Guess $S^-_2 \supseteq S^-$ with $\max\mathrm{str}(S^-_2) \le m^-$"*).

**Required repair:** Note explicitly that along any root-to-$v$ path in $T_{\mathrm{lfp}}$, $m^-_v = \min\bigl(\{m\} \cup \{B_{u_i} : u_i \text{ is a forward ancestor of } v\}\bigr)$ (and symmetrically $m^+_v = \min\bigl(\{m\} \cup \{B^-_{w_j} : w_j \text{ is a backward ancestor of } v\}\bigr)$). Because $v \in \widehat{T}_{u_i}$ for every forward ancestor $u_i$ of $v$ (regardless of direction switches below $u_i$), applying the Key Cap Claim at every forward ancestor $u_i$ directly yields $\max\mathrm{str}(Q^-_{\mathrm{lfp}}(v)) \le B_{u_i}$ for all $i$, hence $\max\mathrm{str}(Q^-_{\mathrm{lfp}}(v)) \le m^-_v$ (and symmetrically $\max\mathrm{str}(Q^+_{\mathrm{lfp}}(v)) \le m^+_v$).

---

## 4. Minor Nits to Clean Up Alongside the Repair

1. **L59–60 (Theorem 1 stratification size):** Define $\mathrm{size}(\psi)$ explicitly as NNF tree size where literals $p, \neg p, \top, \bot$ all have size $1$ (if $\neg$ added $+1$, then $\mathrm{size}(\neg p) = 2 = \mathrm{size}(\Diamond p)$ would break strict decrease on $\Box\Diamond p$).
2. **L137 (Witness tree fixed choices):** Add *"or $\gamma(u)$"* alongside *"whenever a rule body $\rho$ ... or $\varphi_0$ holds at $\pi(u)$"* so nested existential subformulas $\gamma(u)$ explicitly have fixed disjunct choices as used in L140.
3. **L39 (Lemma 1 equality-free unary guards):** L15 restricts $\mathsf{GF}^2$ to equality-free formulas, yet L39 invokes $x = x$ (or $\top$) as a guard for $\forall x$. Point out instead that every local trigger rule $\forall x\,(q_i(x) \to \alpha_i(x))$ is already natively guarded by the unary atom $q_i(x)$ (matching Definition 3.2 of `cs/0306117v2`, with zero equality needed), and the root formula $\varphi_0(x_0)$ is an open guarded formula (equivalently guarded by a fresh unary root predicate $r_0(x_0)$ if a closed sentence is desired).
4. **L5, L198, L204 (Promotion hygiene):** Remove the draft meta-note on L204, remove scratch-script links (`../../../scratch/probe_demri/...`) and external `Z3` references upon promotion to `PROOF.md` + target-local `verify.py`, and optionally add `t`/`f` (`\top`/`\bot`) handling to `to_nnf` and `translate` in `verify.py` to match L48.

---

## 5. Re-Audit Addendum (2026-12-31) — Upgraded to `PASS`

Inspected the exact diff of [notes/draft-proof.md](notes/draft-proof.md) and the full `scratch/probe_demri/verify.py`, and ran adversarial verification targeting both repaired proofs and all four minor nits:

1. **Gap 1 repair (Theorem 2 `PSPACE` call-depth proof, [notes/draft-proof.md](notes/draft-proof.md) L172–184):** **Verified airtight.**
   - Correctly accounts for all $m + 2$ values $M = \max(m^+, m^-) \in \{-1, 0, \dots, m\}$, handling $M = -1$ explicitly ($S^\pm = t^\pm = \emptyset$, no rules fire, depth $\le |\Phi|$).
   - For each fixed epoch $M \in \{0, \dots, m\}$, partitioning into **Sub-phase A** ($\mathrm{qstr}(\gamma) \ge M$) and **Sub-phase B** ($\mathrm{qstr}(\gamma) \le M - 1$) eliminates the false switch-drop claim completely:
     - In Sub-phase A, every fired rule body has $\mathrm{qstr}(\rho) \le M - 1$ (since all triggers in $S^+ \cup S^-$ satisfy $\mathrm{str}(q) \le M$, including `strict_fwd`/`strict_bwd` via $t^\pm \subseteq S^\pm$), so staying at $\mathrm{qstr}(\gamma) \ge M$ strictly decreases $|\gamma|$ across all directions ($\le |\Phi|$ calls), and exiting to $\mathrm{qstr}(\gamma) \le M - 1$ is irreversible within epoch $M$.
     - In Sub-phase B, $(M, M)$ lasts at most $1$ call; once $\min(m^+, m^-) \le M - 1$ (checked for both symmetric cases $m^+ = M, m^- \le M - 1$ and $m^- = M, m^+ \le M - 1$, including boundary $M = 0, m^- = -1$), any opposite-direction step immediately drops $M \le M - 1$, while consecutive same-direction steps (after at most $1$ entry step from $d = \mathrm{root}$ or opposite direction) maintain monotonicity $t^+ \subseteq S^+ \subseteq t^+_2 \subseteq S^+_2$ and $t^-_2 \subseteq S^-_2 \subseteq t^- \subseteq S^-$ (at most $2|\mathcal{Q}| + 1$ plateaus, each having at most $|\Phi|$ unblocked calls before step (1) blocks).
     - Verified the exact non-leaf call count per epoch: at most $|\Phi| + 1 + 1 + (2|\mathcal{Q}| + 1)|\Phi| = (2|\mathcal{Q}| + 2)|\Phi| + 2$, giving total depth $\le (m + 2)\bigl((2|\mathcal{Q}| + 2)|\Phi| + 2\bigr) = O(|\Phi|^3)$ with no off-by-one defects.
2. **Gap 2 repair (Theorem 2 completeness cap inheritance, [notes/draft-proof.md](notes/draft-proof.md) L163–171):** **Verified airtight.**
   - Explicitly expresses $m^-_v = \min(\{m\} \cup \{B_{u_i} : u_i \text{ forward ancestor of } v\})$ and symmetrically $m^+_v = \min(\{m\} \cup \{B^-_{w_j} : w_j \text{ backward ancestor of } v\})$ along the root-to-$v$ path (reflexive ancestors, including $v$ itself).
   - Because $v \in \widehat{T}_{u_i}$ for every forward ancestor $u_i$ of $v$ (including backward children $v \in \widehat{T}_{u_i} \setminus T_{u_i}$ below $u_i$), the Key Cap Claim yields $\max\mathrm{str}(Q^-_{\mathrm{lfp}}(v)) \le B_{u_i}$ for all $i$, hence $\max\mathrm{str}(Q^-_{\mathrm{lfp}}(v)) \le m^-_v$ (and symmetrically $\max\mathrm{str}(Q^+_{\mathrm{lfp}}(v)) \le m^+_v$), justifying every cap constraint and trigger inclusion in steps (3)–(4).
3. **All four minor nits resolved:**
   - Nit 1 (L59): $\mathrm{size}(\psi)$ explicitly defined as NNF tree size with literals $p, \neg p, \top, \bot$ having size $1$, ensuring $\mathrm{size}(\mathrm{nnf}(\neg\psi)) = \mathrm{size}(\psi)$ and strict stratum decrease on all rules.
   - Nit 2 (L129): Witness tree fixed choices explicitly include nested existential subformulas $\gamma(u)$.
   - Nit 3 (L35): Lemma 1 uses strictly equality-free unary guards $q_i(x)$ (matching Definition 3.2 of `cs/0306117v2`) and open/unary-guarded root formula $\varphi_0(x_0)$.
   - Nit 4: Draft meta-note and all `Z3`/external scratch script references removed; `t`/`f` (`\top`/`\bot`) handling added to `to_nnf` and `translate` and tested across `32` cases in Suite 6 alongside the 5-step `(2,-1)` switch regression. *(Promotion note: upon staging [notes/draft-proof.md](notes/draft-proof.md) to `PROOF.md` and relocating `verify.py` into this target folder, update the relative `../../../scratch/probe_demri/verify.py` links to `[verify.py](verify.py)` and optionally update the header docstring in `verify.py` L5 from `5` to `6` suites.)*
4. **Re-verification & independent adversarial stress tests:**
   - Ran `scratch/probe_demri/verify.py` unseeded and with `PYTHONHASHSEED=1` and `PYTHONHASHSEED=2`; all three exited `0` printing `ALL_CHECKS_PASSED` (6 suites, including `32` `t`/`f` checks and the Gap 1 5-step trace).
   - Independently instrumented `npspace_decide` to verify every Sub-phase A/B transition invariant, `M = -1` invariant, symmetric `mp = M` / `mm = M` switch-drop property, plateau monotonicity, and exact epoch depth bound across `106,898` recursive calls spanning both symmetric Gap 1 counterexample formulas, deep mixed `ef`/`eb` formulas, and `60` randomized stratified formulas: **0 violations**.
   - Automated hygiene check on [notes/draft-proof.md](notes/draft-proof.md) passed (no absolute file-URI links, balanced LaTeX math delimiters).

**Final Verdict:** **`PASS`** — ready for staging to `PROOF.md` + target-local `verify.py` and reporting.
