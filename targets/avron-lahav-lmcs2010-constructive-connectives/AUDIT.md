# Independent Blind Pro Audit Report: `avron-lahav-lmcs2010-constructive-connectives`

## R3 Verdict (`@audit-2`, `2026-12-28T04:00Z`): **PASS**

- **Label:** `written proof, internally audited`
- **Exact verification command:** `.venv/bin/python -B -W error -u targets/avron-lahav-lmcs2010-constructive-connectives/verify.py` (exit `0`, prints `AST_SELF_AUDIT=PASS nodes=7656` ... `ALL_CHECKS_PASSED` / `PASS`)
- **R2 -> R3 Resolution Check:**
  - **R2 Blocking Defect (Theorem 5.2 `U^{(1)}_a` false characterization & Def. 3.1(i)–(iii)):** **CLOSED.** [PROOF.md](file:///Users/kolin/Documents/open-math/targets/avron-lahav-lmcs2010-constructive-connectives/PROOF.md#L324-L337) deleted the false predicate/quantifier characterization of $U^{(1)}_a$, proves Definition 3.1(i)–(iii) directly from $U^{(1)}_a = \{\phi' \in \mathrm{Sent}(\mathcal{L}_2(D_a)) \mid \exists \phi \in \mathrm{Sent}(\mathcal{L}_1(D_a)).\; \phi' \sim_a^{\mathcal{L}_2} \phi\}$ via transitivity of $\sim_a^{\mathcal{L}_2}$, `[5]` Def. 3.5, and `[5]` Lemma 3.6(2), and cleanly cites $\phi' \sim_b^{\mathcal{L}_2} \phi$ + `[5]` Lemma 3.6(2) for $G_2$-legality across $b \ge a$.
  - **R2 Polish Note (Claim 2 L216 eigenvariable renaming):** **CLOSED.** [PROOF.md](file:///Users/kolin/Documents/open-math/targets/avron-lahav-lmcs2010-constructive-connectives/PROOF.md#L216) now explicitly notes renaming colliding internal eigenvariables away from $\vec{y}_\alpha$.
  - **Re-ran `verify.py`:** `.venv/bin/python -B -W error -u targets/avron-lahav-lmcs2010-constructive-connectives/verify.py` -> exit `0`, verbatim output:
    ```text
    AST_SELF_AUDIT=PASS nodes=7656
    CHECK_2=PASS coherent=8 incoherent=2 ablations=2
    CHECK_3=PASS exp_preds=6 branch_preds=20
    CHECK_4=PASS singleton_vacuous=True two_elem_clash=True
    CHECK_5=PASS rels16=0_conflicts exp24=0_conflicts nondet=8
    CHECK_6=PASS bforall_bexists=36 ablations=2
    CHECK_7=PASS lj_validities=2 converse_countermodel=1
    CHECK_8=PASS congruence_and_forall_inst=True
    ALL_CHECKS_PASSED
    PASS
    ```
  - All primary-source quotes/SHA-256 (`LMCS 6(4:12)` 2010 §8 p. 19; `LMCS 4(3:2)` 2008 §3.1 Def. 3.5 & Lemma 3.6), scope disclaimers (§8 Part 1 disclaimed, $k \ge 1$ undecidability, no equality/Henkin/empty domains/algorithmic cut-elimination), Definitions 1.1–3.3, Theorem 2.1, Theorems 4.1–4.3, Corollary 4.4, Theorems 5.1–5.2, and §6 examples are verified completely sound.

---

## R2 Blind Re-Audit (`@audit-2`, `2026-12-28T03:54Z`, archived) — **FAIL / GAP** (1 surgical defect in Theorem 5.2)

- **R2 Auditor:** `@audit-2` (fresh blind Pro auditor vs. R1 auditor `@audit-1`; `notes/` NOT read)
- **Files inspected:**
  - [TARGET.md](file:///Users/kolin/Documents/open-math/targets/avron-lahav-lmcs2010-constructive-connectives/TARGET.md)
  - [PROOF.md](file:///Users/kolin/Documents/open-math/targets/avron-lahav-lmcs2010-constructive-connectives/PROOF.md)
  - [verify.py](file:///Users/kolin/Documents/open-math/targets/avron-lahav-lmcs2010-constructive-connectives/verify.py)
  - [AUDIT.md](file:///Users/kolin/Documents/open-math/targets/avron-lahav-lmcs2010-constructive-connectives/AUDIT.md)
- **Primary sources re-verified directly:**
  - Avron & Lahav, *LMCS* **6**(4:12), 2010 (`al2010_vor.pdf`, `248,774` B, `20` pp., SHA-256 `6aa0e0d4dfb2165d19294e42b2ae6f64e5f5a3e0a2e1435b4cf20b5858c7e900`, §8 p. 19 verbatim quote & p. 20 CC BY-ND 2.0 license).
  - Avron & Zamansky, *LMCS* **4**(3:2), 2008 (`az2008_vor.pdf`, `23` pp., SHA-256 `a6b60026355f2838da44ee69787a82440c5e26418f568e81d9e7073cc3773995`, §3.1 pp. 7–8 Def. 3.5 & Lemma 3.6).
- **Verification re-run:** `.venv/bin/python -B -W error -u targets/avron-lahav-lmcs2010-constructive-connectives/verify.py` -> exit `0`, `AST_SELF_AUDIT=PASS nodes=7656`, `ALL_CHECKS_PASSED`, `PASS`.

### R1 -> R2 Resolution Status

1. **R1 Blocking Gap 1 (Corollary 4.4 signature hypothesis, `(3) ⇒ (1)` non-atomic invariant, removal of false dummy-variable remark):** **CLOSED.** Verified all three implications `(2) ⇒ (3) ⇒ (1) ⇒ (2)` line by line, including $(0,0)$-ary connectives (non-atomic) and capture-free substitution closure of $\Theta$.
2. **R1 Blocking Gap 2 (Theorem 4.2 Claim 2 `U^{(\alpha+1)}` missing `const(\Sigma_\alpha) \cap C_{wit}`):** **CLOSED.** Invariants `(i)–(iii)` now hold cleanly at successor and limit ordinals $\lambda < \kappa$. *(Minor non-blocking polish note: in Claim 2's variable-renaming sentence, briefly note that renaming free variables $\vec{u} \mapsto \vec{y}_\alpha$ in the $S^+$-proof of $\Gamma, \Sigma_\alpha(\vec{u}) \Rightarrow E$ first renames any colliding internal eigenvariables of the derivation away from $\vec{y}_\alpha$ — or equivalently, first rename free occurrences of $\vec{y}_\alpha$ out of $P$ as in Claim 1 before replacing $\vec{d}_\alpha \mapsto \vec{y}_\alpha$.)*
3. **R1 Blocking Gap 3 ($\equiv_\alpha$-identification vs. vacuous free-variable condition & false L40 equivalence):** **CLOSED.** `PROOF.md` and `TARGET.md` now consistently work on $\equiv_\alpha$-equivalence classes with capture-avoiding substitution throughout.
4. **R1 Non-Blocking Issues 1–3 (draft prose in Thms 5.1–5.2, `\overline{a_i}` in Step 6, Proposition 6.1/6.2 headings):** **CLOSED.**
5. **R1 Blocking Gap 4 (Theorem 5.2 Strong Conservativity):** **PARTIALLY CLOSED — INTRODUCED 1 NEW BLOCKING DEFECT (below).**

### R2 Blocking Defect — False Characterization of $U^{(1)}_a$ & Broken Derivation of Definition 3.1(i)–(iii) in Theorem 5.2

- **Location:** `PROOF.md`, Proof of Theorem 5.2 (paragraph 2: *"Notice that $U^{(1)}_a$ consists precisely of all $\mathcal{L}_2(D_a)$-sentences whose predicate symbols and connectives/quantifiers all lie in $\mathcal{L}_1$..."*).
- **Defect:** `PROOF.md` defines
  $$U^{(1)}_a := \{\phi' \in \mathrm{Sent}(\mathcal{L}_2(D_a)) \mid \exists \phi \in \mathrm{Sent}(\mathcal{L}_1(D_a)).\; \phi' \sim_a^{\mathcal{L}_2} \phi\}$$
  and immediately claims: *"Notice that $U^{(1)}_a$ consists precisely of all $\mathcal{L}_2(D_a)$-sentences whose predicate symbols and connectives/quantifiers all lie in $\mathcal{L}_1$: indeed, replacing every closed $\mathcal{L}_2(D_a)$-term $t$ occurring in $\phi'$ by $\overline{I_{2,a}[t]} \in \mathrm{Trm}^{\mathrm{cl}}_{\mathcal{L}_1(D_a)}$ produces a sentence $\phi \in \mathrm{Sent}(\mathcal{L}_1(D_a))$ with $\phi' \sim_a^{\mathcal{L}_2} \phi$... In particular, the family $U^{(1)} = \{U^{(1)}_a\}_{a \in W}$ satisfies Definition 3.1(i)–(iii)..."*
- **Explicit Counterexample:** Let $\mathcal{L}_1 = \{P^{(1)}; \forall^{(1,1)}\}$ and $\mathcal{L}_2 = \mathcal{L}_1 \cup \{f_{\mathrm{new}}^{(1)}\}$ (adding a new unary function symbol, explicitly permitted by Theorem 5.2's *"and possibly new non-logical symbols"*). Consider the sentence
  $$\phi' := \forall x\; P(f_{\mathrm{new}}(x)) \in \mathrm{Sent}(\mathcal{L}_2(D_a)).$$
  Every predicate symbol ($P$) and quantifier ($\forall$) of $\phi'$ lies in $\mathcal{L}_1$, yet $\phi'$ contains **no closed subterm** (since $x$ is bound inside $f_{\mathrm{new}}(x)$). Under Definition 3.1 / `[5]` Def. 3.5 (verified verbatim on `az2008_vor.pdf` p. 8: $\sim_a^{\mathcal{L}_2}$ identifies only **closed** terms with equal denotations, while an open term $f_{\mathrm{new}}(x)$ is congruent only to $f_{\mathrm{new}}(x)$), every sentence $\phi$ with $\phi' \sim_a^{\mathcal{L}_2} \phi$ is $\alpha$-equivalent to $\forall x\, P(f_{\mathrm{new}}(x))$ and still contains $f_{\mathrm{new}} \notin \mathcal{L}_1$. Thus $\phi' \notin U^{(1)}_a$!
- **Why blocking:** Because `PROOF.md` justifies Definition 3.1(i)–(iii) for $U^{(1)}$ solely via *"In particular"* from this false characterization, the proof that $U^{(1)}$ satisfies Definition 3.1(i)–(iii) (in particular **(ii)** closure under immediate term-instance subformulas, required to invoke Theorem 5.1) is broken as written.
- **Exact surgical fix (3 lines):** Delete the false *"consists precisely of all $\mathcal{L}_2(D_a)$-sentences whose predicate symbols and connectives/quantifiers all lie in $\mathcal{L}_1$"* characterization, and instead prove Definition 3.1(i)–(iii) directly from $U^{(1)}_a := \{\phi' \in \mathrm{Sent}(\mathcal{L}_2(D_a)) \mid \exists \phi \in \mathrm{Sent}(\mathcal{L}_1(D_a)).\; \phi' \sim_a^{\mathcal{L}_2} \phi\}$:
  - **(i)** Immediate by transitivity of $\sim_a^{\mathcal{L}_2}$.
  - **(ii)** If $\phi' = Q\vec{z}(\psi'_1, \dots, \psi'_n) \sim_a^{\mathcal{L}_2} \phi \in \mathrm{Sent}(\mathcal{L}_1(D_a))$, then by `[5]` Def. 3.5 $\phi$ has the form $Q\vec{y}(\psi_1, \dots, \psi_n)$ (so $Q \in \mathcal{L}_1$) with $\psi'_i\{\vec{u}/\vec{z}\} \sim_a^{\mathcal{L}_2} \psi_i\{\vec{u}/\vec{y}\}$ for fresh $\vec{u}$; hence by `[5]` Lemma 3.6(2), for all $\vec{d} \in D_a^k$, $\psi'_i\{\overline{\vec{d}}/\vec{z}\} \sim_a^{\mathcal{L}_2} \psi_i\{\overline{\vec{d}}/\vec{y}\} \in \mathrm{Sent}(\mathcal{L}_1(D_a))$, so $\psi'_i\{\overline{\vec{d}}/\vec{z}\} \in U^{(1)}_a$.
  - **(iii)** If $a \le b$ and $\phi' \sim_a^{\mathcal{L}_2} \phi \in \mathrm{Sent}(\mathcal{L}_1(D_a))$, then $\phi \in \mathrm{Sent}(\mathcal{L}_1(D_b))$ and $\phi' \sim_b^{\mathcal{L}_2} \phi$, so $\phi' \in U^{(1)}_b$.
  *(Note: the remaining steps of Theorem 5.2 — $\phi_1 \sim_a^{\mathcal{L}_2} \phi_2 \iff \phi_1 \sim_a^{\mathcal{L}_1} \phi_2$ on $\mathrm{Sent}(\mathcal{L}_1(D_a))$, $G_2$-legality of $\mathcal{W}_1'$ on $U^{(1)}$ since `[5]` Def. 3.5 preserves top-level symbols, invocation of Theorem 5.1, and $\sigma[\psi] \sim_a^{\mathcal{L}_2} \sigma_1[\psi] \in \mathrm{Sent}(\mathcal{L}_1(D_a))$ for every $\mathcal{L}_1$-formula $\psi$ because new function symbols only enter $\sigma[\psi]$ via the closed terms $\sigma(x)$ — are all **SOUND**!)*

All other sections of `PROOF.md` (Definitions 1.1–3.3, Theorem 2.1, Theorems 4.1–4.3, Corollary 4.4, Theorem 5.1, §6) and `verify.py` passed full fresh R2 verification. Once `scout-3` applies this 3-line fix to Theorem 5.2 (and optionally adds the 1-clause eigenvariable-renaming note in Claim 2), the target is ready for an immediate R3 delta PASS!

---

## R1 Blind Audit (`@audit-1`, archived)

- **Auditor:** `@audit-1` (blind audit; `notes/` not inspected)
- **Files inspected:**
  - `targets/avron-lahav-lmcs2010-constructive-connectives/TARGET.md`
  - `targets/avron-lahav-lmcs2010-constructive-connectives/PROOF.md`
  - `targets/avron-lahav-lmcs2010-constructive-connectives/verify.py`
- **Primary sources verified directly:**
  - Arnon Avron and Ori Lahav, *On Constructive Connectives and Systems*, *LMCS* **6**(4:12), 2010, pp. 1–20 (`https://lmcs.episciences.org/967/pdf`, `248,774` B, `20` pp., SHA-256 `6aa0e0d4dfb2165d19294e42b2ae6f64e5f5a3e0a2e1435b4cf20b5858c7e900`)
  - Arnon Avron and Anna Zamansky, *Canonical calculi with $(n, k)$-ary quantifiers*, *LMCS* **4**(3:2), 2008, pp. 1–23 (`https://lmcs.episciences.org/1139/pdf`, `315,804` B, `23` pp., SHA-256 `a6b60026355f2838da44ee69787a82440c5e26418f568e81d9e7073cc3773995`)
- **Verdict:** **FAIL / GAP** (4 blocking mathematical defects in `PROOF.md` + 3 non-blocking expositional/notation issues; core relational Kripke semantics, Theorem 2.1, Theorem 4.1, Theorem 5.1, §6 examples, and `verify.py` are sound)

---

## 1. Statement Fidelity & Primary Source Verification — PASS

- The verbatim quote of the open problem in `TARGET.md` and `PROOF.md` matches *LMCS* **6**(4:12) 2010, §8 p. 19 word-for-word, and `[5]` matches Avron–Zamansky *LMCS* **4**(3:2) 2008 (`pp. 1–23`).
- Metadata (`248,774` B, `20` pp., SHA-256 `6aa0e0d4...`, submitted 2010-06-28, published 2010-12-25, CC BY-ND 2.0 on PDF p. 20) matches the served VoR PDF.
- Scope boundaries (disclaiming §8 Part 1, undecidability for $k \ge 1$, no equality/Henkin quantifiers/empty domains/algorithmic cut-elimination) are accurately stated.

---

## 2. Verification Script (`verify.py`) — PASS (Finite Checks Only)

Executed:
```sh
.venv/bin/python -B -W error -u targets/avron-lahav-lmcs2010-constructive-connectives/verify.py
```
Exit code `0`, raw stdout:
```text
AST_SELF_AUDIT=PASS nodes=7656
CHECK_2=PASS coherent=8 incoherent=2 ablations=2
CHECK_3=PASS exp_preds=6 branch_preds=20
CHECK_4=PASS singleton_vacuous=True two_elem_clash=True
CHECK_5=PASS rels16=0_conflicts exp24=0_conflicts nondet=8
CHECK_6=PASS bforall_bexists=36 ablations=2
CHECK_7=PASS lj_validities=2 converse_countermodel=1
CHECK_8=PASS congruence_and_forall_inst=True
ALL_CHECKS_PASSED
PASS
```
- Audited `verify.py` line-by-line and independently cross-checked `solve_prop_horn` against brute-force truth-table SAT on 500 random 3-atom Horn clause sets (`INDEP_AL10_AUDIT_CHECKS=PASS horn500=OK`). All finite checks and ablations in `verify.py` are mathematically accurate.

---

## 3. Sound Components of `PROOF.md`

The following components passed full line-by-line verification:
- **Definitions 1.1–1.4, 2.1, 3.1–3.3:** Clean non-strict single-conclusion $(n, k)$-ary canonical rules and relational expanding-domain non-deterministic Kripke semantics (collapsing to AL2010 when $k = 0$ and bypassing `[5]` §5's distributional obstruction for $k \ge 2$).
- **Theorem 2.1 (Decidability of Coherence):** Domain restriction to $\{I[c] \mid c \in \mathrm{Con}(\Phi)\}$ (or a singleton) gives a complete proof of the sharp $\max(1, |\mathrm{Con}(\Phi)|)$ Herbrand bound.
- **Theorem 4.1 (Strong Soundness):** Simultaneous substitution identity, eigenvariable side conditions, and hard/soft rule fulfilment hold cleanly.
- **Theorem 4.2 Steps 3, 4, 5(c), and 6 (modulo minor notation slip):** Persistence, $G$-legality via classical coherence on $D_w$, Step 5(c), and $S$-modeling via hyper-cuts are solid.
- **Theorem 5.1 (Analyticity):** Rank induction for extending $v_1$ on $U^{(1)}$ to $v_2$ on $U^{(2)}$ preserves congruence, persistence (including the cross-boundary case $\phi \in (U^{(2)}_a \setminus U^{(1)}_a) \cap U^{(1)}_b$), and $G$-legality, provided $U^{(1)}, U^{(2)}$ satisfy Definition 3.1.
- **Section 6 (§6.1–§6.3):** All separation examples (propositional vs. atomic strong consistency at $k = 1$, CD and Markov's Principle on expanding vs. constant domains, strict non-determinism of $\forall^w$ and $\tilde\exists$, and the $(1, 2)$-ary example from `[5]` §5) are correct.

---

## 4. Blocking Mathematical Gaps / Counterexamples

### Blocking Gap 1 — Corollary 4.4 (`(1) ⇔ (2) ⇔ (3)`) and Remark (`L279`) fail without the signature hypothesis $\mathcal{L}^n_k(\mathrm{Con}) \subseteq \mathcal{L}$

- **Location:** `PROOF.md` Corollary 4.4 (`L266–280`) and `TARGET.md` (`L35`).
- **Issue:** Corollary 4.4 is stated unconditionally *"For every first-order canonical system $G$, the following are equivalent: (1) $G$ is atomically strongly consistent; (2) $G$ is coherent; (3) $G$ admits strong cut-elimination."* Unlike `[5]` Def. 2.1 p. 4 (which stipulates upfront that $\mathcal{L}^n_k(\mathrm{Con}) \subseteq \mathcal{L}$ for every $(n, k)$-ary quantifier $Q$ of $\mathcal{L}$), neither Section 1, Definition 2.2, nor Corollary 4.4 assumes that $\mathcal{L}$ contains $n$ distinct $k$-ary predicates or constants for $\mathrm{Con}(\Phi)$.
- **Explicit Counterexamples (breaking `(1) ⇒ (2)` and `(1) ⇒ (3)`):**
  1. **Example A ($n = 2, k = 1$, single unary predicate $P$, no constants/functions):** Let $\mathcal{L} = \{P^{(1)}; Q^{(2,1)}\}$ and $G$ have
     $$r_R = \{\Rightarrow p_1(v_1),\; p_2(v_1) \Rightarrow\} / \Rightarrow Qv_1(p_1(v_1), p_2(v_1)), \quad r_L = \langle \{\Rightarrow p_1(v_1),\; p_2(v_1) \Rightarrow\}, \emptyset \rangle / Qv_1(p_1(v_1), p_2(v_1)) \Rightarrow.$$
     - **(2) fails:** $G$ is incoherent ($\mathrm{Rnm}$ is satisfied on $D = \{0\}$ by $I[p_1](0) = t, I[p_2](0) = f$; verified computationally in `INDEP_AL10_AUDIT_CHECKS cor44_exA=OK`).
     - **(3) fails:** Take $S = \{\Rightarrow Qv_1(P(v_1), P(v_1))\} \cup \{P(x) \Rightarrow \mid x \in \mathrm{Var}\}$. Applying $r_R$ and $r_L$ with $\chi[p_1] = Qv_1(P(v_1), P(v_1))$, $\chi[p_2] = P(z)$ derives $\Rightarrow Qz(Qv_1(P(v_1), P(v_1)), P(z))$ and $Qz(Qv_1(P(v_1), P(v_1)), P(z)) \Rightarrow$, hence $\Rightarrow$ by cut. Yet $\Rightarrow$ has no $S$-proof from $S$: by induction on derivation height, every sequent with an $S$-proof either contains a formula not occurring in $S$ or holds under $v(P(x)) = f, v(Qv_1(P(v_1), P(v_1))) = t$ (when $r_R$ or $r_L$ introduces $Qv_1(P(v_1), P(v_1))$, its first premise is $\Gamma \Rightarrow P(y)$, forcing either a non-$S$ formula in $\Gamma$ or a $v$-false formula in $\Gamma$).
     - **(1) holds:** Every classically satisfiable substitution-closed set $\Theta$ of atomic clauses over $\{P^{(1)}\}$ has a $1$-element classical model $\mathcal{N}|_{\{d_0\}}$ (no constants or functions exist to obstruct restricting to $\{d_0\}$). Defining $v(0, \phi) := I[P](d_0)$ uniformly for **all** formulas $\phi$ yields a $1$-world $1$-element $G$-legal frame (neither $r_R$ nor $r_L$ can ever be fulfilled when all formulas share the same truth value) that models $\Theta$ and refutes $\Rightarrow$. By Theorem 4.1, $\Theta \not\vdash_G^{\mathrm{seq}} \Rightarrow$.
  2. **Example B ($n = 1, k = 1$, single unary predicate $P$, no constants/functions):** Over $\mathcal{L} = \{P^{(1)}; Q^{(1,1)}\}$, $G_{\mathrm{inc}}$ from §6.1 is incoherent, yet every classically satisfiable substitution-closed atomic $\Theta$ has a $1$-element model, and (by §6.1 itself) every $1$-element frame is $G_{\mathrm{inc}}$-legal; hence $G_{\mathrm{inc}}$ is atomically strongly consistent.
- **False claim in Remark (`L279`):** The remark claims *"or even simpler, without changing $\mathcal{L}$, if $\mathcal{L}$ has at least one $k$-ary predicate we can distinguish copies by fresh dummy variables."* This is false: a $k$-ary predicate has only $k$ argument slots (no spare slot for dummy variables when all $k$ bound variables are used, e.g. $k = 1$), and Examples A and B explicitly refute it.
- **Minor gap in `(3) ⇒ (1)` (`L274`):** States *"Every $\Theta$-proof from $\Theta$ uses only axioms, weakenings, and cuts on atomic formulas occurring in $\Theta$"* without justifying why canonical logical rules cannot occur in a $\Theta$-proof **of $\Rightarrow$** (namely: every canonical rule introduces a non-atomic formula that neither weakening nor atomic $\Theta$-cuts can remove).
- **Required fix:** State the signature assumption $\mathcal{L}^n_k(\mathrm{Con}) \subseteq \mathcal{L}$ (i.e., for each $(n, k)$-ary quantifier $Q$ of $\mathcal{L}$, $\mathcal{L}$ has at least $n$ distinct $k$-ary predicate symbols and enough constants for $\mathrm{Con}(\mathrm{Rnm})$, or state (1) over $\mathcal{L} \cup \mathcal{L}^n_k(\mathrm{Con})$ as in `[5]` Def. 2.1 / Thm. 4.7) explicitly in the hypotheses of Corollary 4.4 (and `TARGET.md`), delete the false dummy-variable claim in `L279`, and add the 1-sentence justification in `(3) ⇒ (1)`.

### Blocking Gap 2 — Theorem 4.2 Claim 2 (Extension Lemma): Broken Invariants `(ii)` and `(i)`

- **Location:** `PROOF.md` Theorem 4.2 Step 2, Claim 2 (`L189–191`).
- **Issue:** In the transfinite construction of $T^{(\alpha)} \subseteq \mathrm{Sent}(\mathcal{L}_m)$, invariant `(ii)` requires *"every constant of $C_{\mathrm{wit}}$ appearing in $T^{(\alpha)}$ lies in $U^{(\alpha)}$"*. However, at successor step $\alpha < \kappa$, when adding $\Sigma_\alpha(\vec{d}_\alpha)$ to $T^{(\alpha)}$, the proof sets
  $$T^{(\alpha+1)} := T^{(\alpha)} \cup \Sigma_\alpha(\vec{d}_\alpha), \qquad U^{(\alpha+1)} := U^{(\alpha)} \cup \{\vec{d}_\alpha\},$$
  **omitting $\mathrm{const}(\Sigma_\alpha) \cap C_{\mathrm{wit}}$** from $U^{(\alpha+1)}$. Since $\Sigma_\alpha$ is an arbitrary finite set of $\mathcal{L}_m$-formulas and $C_{\mathrm{wit}} \subseteq C_m \subseteq \mathcal{L}_m$, constants of $C_{\mathrm{wit}}$ already appearing in $\Sigma_\alpha$ enter $T^{(\alpha+1)}$ without being recorded in $U^{(\alpha+1)}$.
- **Explicit Counterexample breaking both `(ii)` and `(i)`:** Take $G = \mathbf{LJ}$, $S = \emptyset$, $m = 0$, $T^{(0)} = \emptyset$, $E = \emptyset$, $C_{\mathrm{wit}} = C_0$, and $c_0 \in C_{\mathrm{wit}}$.
  - Step $\alpha = 0$: $(\Sigma_0, \vec{y}_0) = (\{\neg P(c_0)\}, ())$ ($r = 0$). Since $\neg P(c_0) \Rightarrow$ is unprovable, the construction sets $T^{(1)} = \{\neg P(c_0)\}$ and $U^{(1)} = U^{(0)} \cup \emptyset = \emptyset$. **Invariant `(ii)` fails** ($c_0 \in C_{\mathrm{wit}}$ occurs in $T^{(1)} \setminus U^{(1)}$).
  - Step $\alpha = 1$: $(\Sigma_1, \vec{y}_1) = (\{P(y)\}, (y))$ ($r = 1$). Since $\neg P(c_0), P(y) \Rightarrow$ is unprovable, the choice $d_1 := c_0 \in C_{\mathrm{wit}} \setminus (U^{(1)} \cup \mathrm{const}(\Sigma_1))$ is permitted, giving $T^{(2)} = \{\neg P(c_0), P(c_0)\}$, which proves $\Rightarrow$ cut-free and **breaks invariant `(i)`**.
- **Required fix:** Update $U^{(\alpha+1)} := U^{(\alpha)} \cup \{\vec{d}_\alpha\} \cup (\mathrm{const}(\Sigma_\alpha) \cap C_{\mathrm{wit}})$ (still finite, preserving invariant `(iii)`). Also fix the variable-renaming sentence in `L190` in conjunction with Gap 3 below (replacing $\vec{d}_\alpha$ by brand-new variables yields $\Gamma, \Sigma_\alpha(\vec{u}) \Rightarrow E$, not $\Gamma, \Sigma_\alpha(\vec{y}_\alpha) \Rightarrow E$, unless $\vec{y}_\alpha$ is first renamed out of the proof).

### Blocking Gap 3 — Self-Contradictory / Vacuous $\equiv_\alpha$ vs. Free-Variable Condition Formulation (and False Equivalence at `L40`)

- **Location:** `PROOF.md` §1 (`L40`), Theorem 4.2 (`L165`, `L173–176`, `L190`, `L210`), Theorem 4.3 (`L260`), Corollary 4.4 (`L267`), Theorem 5.2 (`L303`); `TARGET.md` (`L35`, `L91`).
- **Two incompatible flaws:**
  1. **False equivalence (`L40`):** `PROOF.md` asserts *"we identify $\alpha$-equivalent formulas (equivalently, assume $G$ includes the $\alpha$-axiom $\phi \Rightarrow \phi'$ for $\phi \equiv_\alpha \phi'$ and that assumption sets $S$ are closed under $\equiv_\alpha$)"*. These are **not equivalent** for cut-elimination / $S$-proofs:
     - Under concrete syntax with only the $\alpha$-axiom $\phi \Rightarrow \phi'$ (not identifying $\equiv_\alpha$-formulas as equal), in $G = \mathbf{LJ}$ with $S = \emptyset$, the valid sequent $\forall x\,\forall y\,R(x,y) \Rightarrow \forall u\,R(y,u)$ has a proof with cut (via the $\alpha$-axiom $\forall x\,\forall y\,R(x,y) \Rightarrow \forall x\,\forall v\,R(x,v)$) but **no cut-free proof**, because $(\forall \Rightarrow)$ requires $\chi[c]$ to be free for $x$ in $\forall y\,R(x,y)$, preventing any term containing $y$ from being substituted.
     - Directly inside **Claim 2 (`L190`)**, taking $G = \mathbf{LJ}$, $S = \emptyset$, $\Gamma = \{\forall x\,\forall y\,\neg R(x,y)\}$ (closed sentence), $E = \emptyset$, and $\Sigma_\alpha(y) = \{\exists u\,R(y,u)\}$: $\Gamma, \Sigma_\alpha(d) \Rightarrow$ has a cut-free proof for fresh $d \in C_{\mathrm{wit}}$, whereas $\Gamma, \Sigma_\alpha(y) \Rightarrow$ has **no** cut-free proof! Thus Claim 2's proof fails under the $\alpha$-axiom formulation.
     - Similarly, `L210` asserts that $\hat{v}$ is $\equiv_\alpha$-invariant *"since we identify $\alpha$-equivalent formulas"*; under concrete syntax with only $\alpha$-axioms, an $(m, E)$-saturated theory $T$ is not shown to be $\equiv_\alpha$-closed when $S = \emptyset$ (one cannot cut an $\alpha$-axiom $\phi \Rightarrow \phi'$ when $\phi' \notin S$).
  2. **Vacuity / ill-definedness of the free-variable condition on $S \cup \{s_0\}$:**
     - If formulas are genuinely identified up to $\equiv_\alpha$ (working on $\equiv_\alpha$-equivalence classes with capture-avoiding substitution), then "the set of variables occurring bound in $S \cup \{s_0\}$" is ill-defined — and the free-variable condition is completely unnecessary!
     - Conversely, if formulas are concrete syntax trees and $S$ is closed under $\equiv_\alpha$ (as required in Theorems 4.2, 4.3, Cor. 4.4(3), Thm. 5.2), then whenever $S$ contains **any** quantified formula, **every** variable $v \in \mathrm{Var}$ occurs bound in $S$, so the hypothesis *"$S \cup \{s_0\}$ satisfies the free-variable condition"* becomes **vacuously false** whenever $S \cup \{s_0\}$ has any free variable! (Even without $\equiv_\alpha$-closure, if $S$ is closed under all capture-avoiding $\mathcal{L}$-substitutions and contains e.g. $\forall z\,P(z) \Rightarrow Q(x)$, substituting $z/x$ places $\forall z\,P(z) \Rightarrow Q(z) \in S$, immediately violating the free-variable condition on $S$.)
- **Required fix:** Commit cleanly to ONE consistent formulation throughout `PROOF.md` and `TARGET.md` — the cleanest choice matching the rest of `PROOF.md`'s proof (Claim 1, Claim 2, L210) is to **identify $\alpha$-equivalent formulas** (working on $\equiv_\alpha$-equivalence classes with capture-avoiding substitution, where every term is free for $z_j$ in every formula class), remove the false `"equivalently, assume G includes the \alpha-axiom..."` parenthetical, remove the ill-defined/vacuous free-variable condition from Theorems 4.2, 4.3, Cor. 4.4(3), and Thm. 5.2, and write the free-variable-only renaming in Claim 1 and Claim 2 explicitly on $\equiv_\alpha$-classes. (Alternatively, if working in concrete syntax without $\equiv_\alpha$-identification, drop $\equiv_\alpha$-closure of $S$, restrict substitutions in $S$ appropriately, prove $\equiv_\alpha$-closure of $T$ or rewrite (S3) to use fresh variables avoiding all bound variables of $T$, and re-verify Claim 1, Claim 2, and L210.)

### Blocking Gap 4 — Theorem 5.2 (Strong Conservativity): Invalid Invocation of Theorem 5.1 Breaks `(Congruence)` for New Constants / Function Symbols

- **Location:** `PROOF.md` Theorem 5.2 (`L301–306`).
- **Issue:** Theorem 5.2 allows $\mathcal{L}_2 \setminus \mathcal{L}_1$ to contain *"possibly new non-logical symbols"*, interprets any new constant $c_{\mathrm{new}}$ (and function symbol $f_{\mathrm{new}}$) as $d_0 \in D_{w_0}$, sets $U^{(1)}_a := \mathrm{Sent}(\mathcal{L}_1(D_a))$ and $U^{(2)}_a := \mathrm{Sent}(\mathcal{L}_2(D_a))$, and invokes Theorem 5.1 directly.
  - **Broken hypothesis:** Whenever $\mathcal{L}_2 \setminus \mathcal{L}_1$ contains a new constant $c_{\mathrm{new}}$ or function symbol $f_{\mathrm{new}}$, $I_{2,a}[c_{\mathrm{new}}] = d_0 = I_{2,a}[\overline{d_0}]$, so $U^{(1)}_a = \mathrm{Sent}(\mathcal{L}_1(D_a))$ is **not closed under $\sim_a^{\mathcal{L}_2}$**, violating Definition 3.1(i) and the hypothesis of Theorem 5.1.
  - **Explicit Counterexample breaking `(Congruence)`:** Let $G_1$ have the non-deterministic quantifier $\forall^w$ over $\mathcal{L}_1 = \{R^{(2)}; \forall^w\}$, and let $\mathcal{L}_2 = \mathcal{L}_1 \cup \{c_{\mathrm{new}}\}$, $G_2 = G_1$. On $W = \{0 < 1\}, D_0 = D_1 = \{0\}$ with $I_1[R](0, 0) = f$ at $0$ and $t$ at $1$, the valuation $v_1(0, \forall^w z\,R(z, \bar{0})) = t$ is $G_1$-legal (neither rule is fulfilled at $0$; verified in `INDEP_AL10_AUDIT_CHECKS thm52_cong_break=OK`). Setting $I_2[c_{\mathrm{new}}] = 0$ makes $\theta := \forall^w z\,R(z, \bar{0}) \in U^{(1)}_0$ and $\theta' := \forall^w z\,R(z, c_{\mathrm{new}}) \in U^{(2)}_0 \setminus U^{(1)}_0$ satisfy $\theta \sim_0^{\mathcal{L}_2} \theta'$. Yet Theorem 5.1's construction sets $v_2(0, \theta) = v_1(0, \theta) = t$ while setting $v_2(0, \theta') = f$ (since $\theta' \notin U^{(1)}_0$ and no right rule is fulfilled at $0$), **violating `(Congruence)`**! Thus $\mathcal{W}_2$ is not a valid $\mathcal{L}_2$-frame (and fails the congruence step required to verify that $\mathcal{W}_2$ models $S$ under all $\mathcal{L}_2(D_a)$-substitutions).
- **Also missing in Theorem 5.2:** Explicitly justify why the lifted $\mathcal{W}_1'$ on $U^{(1)}$ is $G_2$-legal (namely, no formula in $U^{(1)}_a$ has a top-level quantifier/connective in $\mathcal{L}_2 \setminus \mathcal{L}_1$, so the new rules in $G_2 \setminus G_1$ hold vacuously on $U^{(1)}$) and why $\mathcal{W}_2$ models $S$ under all $\mathcal{L}_2(D_a)$-substitutions (every closed $\mathcal{L}_2(D_a)$-term $t$ satisfies $t \sim_a^{\mathcal{L}_2} \overline{I_{2,a}[t]} \in \mathrm{Trm}^{\mathrm{cl}}_{\mathcal{L}_1(D_a)}$, so congruence reduces every $\mathcal{L}_2(D_a)$-substitution to an $\mathcal{L}_1(D_a)$-substitution).
- **Required fix:** Define $U^{(1)}_a$ to be the $\sim_a^{\mathcal{L}_2}$-closure of $\mathrm{Sent}(\mathcal{L}_1(D_a))$ (equivalently, all $\mathcal{L}_2(D_a)$-sentences whose predicates and quantifiers lie in $\mathcal{L}_1$), lift $v_1$ to $v_1'$ on $U^{(1)}$ by $v_1'(a, \phi') := v_1(a, \phi)$ whenever $\phi' \sim_a^{\mathcal{L}_2} \phi \in \mathrm{Sent}(\mathcal{L}_1(D_a))$, prove well-definedness (since $\sim_a^{\mathcal{L}_2}$ restricted to $\mathrm{Sent}(\mathcal{L}_1(D_a))$ coincides with $\sim_a^{\mathcal{L}_1}$), persistence, closure under Definition 3.1(i)–(iii), and $G_2$-legality, and then invoke Theorem 5.1.

---

## 5. Non-Blocking Expositional / Notation Issues (Fix in R1 Revision)

1. **Inline draft thinking / self-questioning prose in `PROOF.md`:**
   - `L293` (Theorem 5.1): `"wait — **could $\phi \in U^{(1)}_b \setminus U^{(1)}_a$ with $v_1(b, \phi) = f$ while $v_2(a, \phi) = t$?**"`
   - `L305` (Theorem 5.2): `"e.g., pick a fixed element $d_0 \in D_r$? Careful: the poset may not have a least element — so assign each new symbol persistently on each connected component, or simply note that..."` and `"(and its substitution-closure in $\mathcal{L}_2$, wait: check! If $S$ is closed only under $\mathcal{L}_1$-substitution...)"`
   Rewrite as clean, formal mathematical exposition.
2. **Notation slip in Theorem 4.2 Step 6 (`L249`):** `$\sigma_0(x_i) := a_i \in C_0 \subseteq D_0$` should be `$\sigma_0(x_i) := \overline{a_i} \in \mathrm{Trm}^{\mathrm{cl}}_{\mathcal{L}(D_0)}$` (and $\sigma_0(w) := \overline{a_0}$ for $w \notin \mathrm{FV}(s_0)$), since $a_i \in C_0$ is not a symbol of $\mathcal{L}$ while $\overline{a_i}$ is its domain constant in $\mathcal{L}(D_0)$ satisfying $\widehat{\sigma_0[\Gamma_0]} = \Gamma_0^*$ and $\widehat{\sigma_0[E_0]} = E_0^*$.
3. **Cross-reference mismatch (`L23`, `L25` vs. §6):** Summary refers to `"Proposition 6.1"` and `"Proposition 6.2"`, while Section 6 uses unnumbered subsection headers `6.1`, `6.2`, `6.3`. Align the numbering/references.

---

## 6. R2 Re-Audit Checklist

To clear R2 audit, the author should:
1. Add the explicit signature hypothesis ($\mathcal{L}^n_k(\mathrm{Con}) \subseteq \mathcal{L}$ or expansion statement) to Corollary 4.4 (and `TARGET.md`), delete the false dummy-variable remark at `L279`, and add the 1-sentence justification in `(3) ⇒ (1)`.
2. Fix Claim 2 (`L190`): set $U^{(\alpha+1)} := U^{(\alpha)} \cup \{\vec{d}_\alpha\} \cup (\mathrm{const}(\Sigma_\alpha) \cap C_{\mathrm{wit}})$ and make the variable-renaming argument exact.
3. Resolve the $\equiv_\alpha$ vs. free-variable-condition contradiction cleanly across `PROOF.md` and `TARGET.md` (and remove the false equivalence at `L40`).
4. Fix Theorem 5.2 by taking $U^{(1)}_a$ to be the $\sim_a^{\mathcal{L}_2}$-closure of $\mathrm{Sent}(\mathcal{L}_1(D_a))$, proving well-definedness, closure, $G_2$-legality, and $\mathcal{L}_2(D_a)$-substitution modeling of $S$.
5. Clean up the 3 non-blocking expositional/notation items above and re-run `verify.py` (optionally adding a check for the Theorem 5.2 $\sim_a$-closure / congruence case on $\forall^w$).
