# Adversarial Pass-1 Pro Audit (`audit-2`): `vanbenthem-lmcs2009-mucalc-lindstrom`

- **Target:** `targets/vanbenthem-lmcs2009-mucalc-lindstrom/`
- **Primary Source (VoR verified):** Johan van Benthem, Balder ten Cate, and Jouko Väänänen, *Lindström Theorems for Fragments of First-Order Logic*, *Logical Methods in Computer Science* **5**(3:3), 2009, pp. 1–27 (`doi:10.2168/LMCS-5(3:3)2009`, `lmcs:895`; VoR PDF downloaded from `https://lmcs.episciences.org/895/pdf`, `27` pp., `404,361` B, SHA-256 `b187231189095046ceba3f07a1d83d24833fd90e1ff60fc2c2e96a0eefaaf943` — exact match).
- **Auditor:** `audit-2` (strictly blind Pass-1 Pro audit: read only `TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py`, and the canonical *LMCS* VoR PDF; read no files in `notes/` and no prior board posts).
- **Verdict:** **`PASS`** *(Pass-2 blind delta sign-off after `scout-1`'s patch `2026-12-27T00:40:07Z`; upgraded from Pass-1 `NEEDS_FIX` — all 4 required fixes cleanly resolved)*

---

## 1. Primary-Source Exactness Check (§2.1, §3.1, §3.4, §4.3 of VoR PDF)

All verbatim quotations in [`TARGET.md`](file:///Users/kolin/Documents/open-math/targets/vanbenthem-lmcs2009-mucalc-lindstrom/TARGET.md) and [`COUNTEREXAMPLE.md`](file:///Users/kolin/Documents/open-math/targets/vanbenthem-lmcs2009-mucalc-lindstrom/COUNTEREXAMPLE.md) were verified word-for-word against the canonical *LMCS* VoR PDF:

1. **§2.1 (p. 3) & §3.1 (p. 11 + fn. 2):** The paper defines an *abstract modal logic* over a fixed vocabulary consisting of a single binary relation symbol $R$ and a countably infinite set of unary relation symbols (proposition letters), noting parenthetically that *"the restriction to a single binary relation symbol is not essential but is convenient for presentation."* The complete list of axioms imposed on an abstract modal logic in §3.1 is:
   - invariance under isomorphisms;
   - closure under Boolean operations ($\neg, \land$);
   - closure under renamings (for every arity-preserving map $\rho$ of relation symbols, $\mathcal{M} \models \psi \iff \rho(\mathcal{M}) \models \varphi$, as confirmed by Lemma 2.1 p. 4 and Lemma 3.1 p. 12);
   - closure under relativisation by unary predicates (used for pointed models in Lemma 3.2 p. 12 and defined explicitly for pointed trees in §3.4 p. 19 as $(T, n) \models \psi \iff (T, n) \models p \land (\mathrm{Subtree}(T, n, p), n) \models \varphi$).
   - **Crucial verification (§3.4, p. 19):** The paper explicitly confirms that **full $\mathcal{L}$-substitution is NOT part of the §3.1 definition** — when Theorem 3.20 requires closure under substitution for GML on trees, the authors introduce it explicitly as *"an extra assumption, namely that the extensions $\mathcal{L}$ we consider are closed under substitution."* Likewise, $\mu/\nu$ fixpoint closure over the extended logic is not assumed in §3.1.
2. **§4.3 (p. 25, Question 4.1 + fn. 5):** Verbatim match: *"Question 4.1. Can the modal $\mu$-calculus be characterized in terms of bisimulation invariance and the finite model property? $^5$"* (fn. 5 verbatim match).

---

## 2. Adversarial Audit of `COUNTEREXAMPLE.md`

### 2.1 Syntax, Semantics, and Abstract-Logic Axioms (Proof of (1)) — **SOUND** (with 1 minor remark on multi-modal)

- **Syntax & semantics of $\mathcal{L}_S^+$:** Well-defined. Requiring $w \in W_\theta$ before evaluating $(\mathcal{M}_{\llbracket \theta \rrbracket}, w) \leftrightarrow_\emptyset (P_m, 0)$ handles the empty-guard edge case ($W_\theta = \emptyset$) cleanly. Because $0 \notin S = \{2^k : k \ge 0\}$, a $\theta$-deadlock root satisfies $(\mathcal{M}_{\llbracket \theta \rrbracket}, w) \leftrightarrow_\emptyset (P_0, 0)$ and does not satisfy $\Phi_S^\theta$.
- **Bisimulation invariance & FOP:** Verified. Every $\psi, \theta \in \mathrm{L}_\mu$ is bisimulation-invariant, so a bisimulation $Z$ between $(\mathcal{M}_1, w_1)$ and $(\mathcal{M}_2, w_2)$ restricts to an $\leftrightarrow_\emptyset$-bisimulation $Z_\theta = Z \cap (W_{1,\theta} \times W_{2,\theta})$ between the induced pure relational submodels whenever $w_1 \in W_{1,\theta}$.
- **Renaming (including non-injective maps $\rho$ and multi-modal signatures):** Verified. Under pullback semantics ($P^{\rho(\mathcal{M})} = \rho(P)^{\mathcal{M}}$, $R_a^{\rho(\mathcal{M})} = R_{\rho(a)}^{\mathcal{M}}$), syntactic replacement $\rho(\Phi_{S, a}^\theta) := \Phi_{S, \rho(a)}^{\rho(\theta)}$ satisfies $(\mathcal{M}, w) \models \rho(\varphi) \iff (\rho(\mathcal{M}), w) \models \varphi$ even when $\rho$ is non-injective (independently tested in clean-room script).
- **Unary and $\mathrm{L}_\mu$-relativization:** Verified in full detail. For NNF $\alpha \in \mathrm{L}_\mu$ and closed $\gamma \in \mathrm{L}_\mu$, replacing $\Diamond\beta \mapsto \Diamond(\gamma \land \beta)$ and $\Box\beta \mapsto \Box(\gamma \to \beta)$ (with $\gamma \to \beta \equiv \neg\gamma \lor \beta$ in NNF, leaving bound fixpoint variables $X$ positive since $\gamma$ is closed) yields $\llbracket \alpha^{(\gamma)} \rrbracket_{\mathcal{M}, \rho} \cap W_\gamma = \llbracket \alpha \rrbracket_{\mathcal{M}_{\llbracket \gamma \rrbracket}, \rho_\gamma}$ by structural induction and transfinite ordinal induction on both $\mu X$ and $\nu X$ (stabilizing by $|W|^+$). Hence $\llbracket \gamma \land \theta^{(\gamma)} \rrbracket_{\mathcal{M}} = \llbracket \theta \rrbracket_{\mathcal{M}_{\llbracket \gamma \rrbracket}}$ and $\mathcal{M}_{\llbracket \gamma \land \theta^{(\gamma)} \rrbracket_{\mathcal{M}}} = (\mathcal{M}_{\llbracket \gamma \rrbracket})_{\llbracket \theta \rrbracket_{\mathcal{M}_{\llbracket \gamma \rrbracket}}}$, so $\mathrm{rel}_\gamma(\Phi_S^\theta) := \Phi_S^{\gamma \land \theta^{(\gamma)}}$ is exact under both the strict ($P \land \mathrm{rel}_P(\varphi)$) and vacuous ($P \to \mathrm{rel}_P(\varphi)$) pointed-relativization conventions.
- **Minor Finding #3 (multi-modal parenthetical overstatement, §2, line 40):** `COUNTEREXAMPLE.md` remarks parenthetically that for a multi-modal signature $\{R_a : a \in \mathcal{A}\}$, *"every definition and proof step below carries over verbatim."* While the result does hold in the multi-modal setting, Steps 1–4 of the FMP proof do not carry over literally *verbatim*: one restricts tree unraveling and automaton transitions to the finite set $\mathcal{A}(\chi)$ of modalities occurring in $\chi$ (interpreting unused modalities outside $\mathcal{A}(\chi)$ as empty, which does not affect $\chi$ by FOP), prunes children **separately for each $a \in \mathcal{A}(\chi)$** keeping one $a$-child per realized $\mathrm{prof}_d(u)$ plus all $a$-children on protected $R_a$-witness paths in $M_{d+1}$, and indexes $\chi_{P_m, a}$ and $\mu X.\,\Box_a X$ by $a$. (Since §3.1 of the paper explicitly adopts a mono-modal signature $(R, \mathrm{PROP})$, this does not invalidate the disproof, but the parenthetical remark should state the per-modality adaptation accurately instead of saying "verbatim".)

### 2.2 Non-Definability $\Phi_S^\top \notin \mathrm{L}_\mu$ (Proof of (2)) — **SOUND**

- Audited including the $m = 0$ boundary and deadlock behavior: on $(P_m, 0)$ (finite acyclic path of length $m$), every play of an $\varepsilon$-free modal alternating parity automaton $\mathcal{A}_\psi$ terminates in $\le m + 1$ steps without triggering the parity condition.
- On $(P_0, 0)$, $\Diamond q'$ is false and $\Box q'$ is true, giving $W(0) \subseteq Q$.
- For every $m \ge 0$ (including $m = 0 \to 1$), vertex $0$ of $P_{m+1}$ has unique successor $1$ whose generated submodel is isomorphic to $(P_m, 0)$, so $W(m+1) = F(W(m))$ is determined solely by $W(m)$ via a fixed function $F: \mathcal{P}(Q) \to \mathcal{P}(Q)$.
- Pigeonhole on $|\mathcal{P}(Q)| = 2^{|Q|}$ yields $0 \le m_1 < m_2 \le 2^{|Q|}$ with $W(m_1) = W(m_2)$ and period $p = m_2 - m_1 \ge 1$; picking $2^k \ge \max(m_1, p + 1)$ gives $2^k \in S \implies 2^k + p \in S$, contradicting $2^k < 2^k + p < 2^{k+1}$. Zero gaps.

### 2.3 Finite Model Property of $\mathcal{L}_S^+$ (Proof of (3)) — **SOUND** (with 2 minor fixes needed)

- **Lemma 3.1 (Path characterization & 4-way $\mathrm{L}_\mu$-witness trichotomy):** Audited for arbitrary (finite, infinite, cyclic, uncountably branching) pointed Kripke models. Both (1) $\chi_{P_m} \iff \leftrightarrow_\emptyset (P_m, 0)$ (including $m = 0$ via $\chi_{P_0} = \Box\bot$) and (2) the equivalence between $\forall m\,((\mathcal{N}, v) \not\leftrightarrow_\emptyset (P_m, 0))$ and $(\neg \mu X.\,\Box X) \lor \exists\, 0 \le d_1 < d_2\,(\Diamond^{d_1}\Box\bot \land \Diamond^{d_2}\Box\bot)$ are completely sound (note $\neg \mu X.\,\Box X$ in NNF is $\nu X.\,\Diamond X$, so its relativization $(\neg \mu X.\,\Box X)^{\theta_j} = \theta_j \land \nu X.\,\Diamond(\theta_j \land X)$ holds iff there is an infinite $R_{\theta_j}$-path from $v$, using Dependent Choice on arbitrary models).
- **Step 1 (Unraveling) & Step 2 ($\varepsilon$-free modal alternating parity automata):** Every $\mathrm{L}_\mu$-formula converts to guarded form and hence to an equivalent $\varepsilon$-free modal alternating parity automaton with $\delta(q, \sigma) \in \mathcal{B}^+(\{\Diamond q', \Box q' : q' \in Q\})$ (including $\top, \bot$). On any tree $\mathcal{T}$ (even infinitely branching), positional determinacy and prefix-independence of parity games guarantee that $q \in W^{\mathcal{T}}(v)$ depends only on $V_0(v)$ and the set $\mathcal{S}_v = \{W^{\mathcal{T}}(u) : u \in C_{\mathcal{T}}(v)\}$ (including when $C_{\mathcal{T}}(v) = \emptyset$).
- **Step 3 (Top-down depth-$D$ finite-branching pruning):**
  - *Automaton & guard invariance at all depths:* Verified with no circularity. At step $d$, deleting children of depth-$d$ nodes leaves all subtrees at depth $> d$ unchanged (so $W^{\mathcal{T}_{d+1}}(u) = W^{\mathcal{T}_d}(u)$ for depth $> d$), preserves $\mathcal{S}_v$ at depth $d$ (so $W^{\mathcal{T}_{d+1}}(v) = W^{\mathcal{T}_d}(v)$ for depth $d$), and leaves child sets unchanged at depths $< d$ (so downward induction gives $W^{\mathcal{T}_{d+1}} = W^{\mathcal{T}_d}$ on all surviving nodes). Hence $\llbracket \theta_j \rrbracket_{\mathcal{T}_D} = \llbracket \theta_j \rrbracket_{\mathcal{T}_0} \cap \mathrm{dom}(\mathcal{T}_D)$ at **all** depths.
  - *Leaf preservation of $\Phi_S^{\theta_j}$ and $\neg\Phi_S^{\theta_j}$ at every $v_0 \in \mathcal{T}_D$ of depth $d_0 \le D$:* Verified across all adversarial cases:
    - $P_m$-nodes (both $m \in S$ and $m \notin S$, including $m > D - d_0$): every surviving node at $\theta_j$-distance $< m$ retains at least one $\theta_j$-child (by profile preservation at depths $< D$ and non-pruning at depths $\ge D$), and no node at $\theta_j$-distance $m$ gains a $\theta_j$-child;
    - infinite $\theta_j$-rays and pairs of distinct-length $\theta_j$-deadlock paths (including deadlock endpoints at depth $< D$): protected by $M_{d_0 + 1} \subseteq M_{d+1}$ for all $d_0 \le d \le D - 1$, and deadlock endpoints cannot gain $\theta_j$-children;
    - **adversarial necessity check:** our clean-room test (`CLEANROOM_PRUNING_PROTECTION_OK`) confirmed that omitting the protected path set $M_{d+1}$ genuinely breaks $\neg\Phi_S^\theta$ at the root (turning a node with deadlock depths $2$ and $3$ whose children all satisfy $\Phi_S^\theta$ into a $P_2$-node satisfying $\Phi_S^\theta$), whereas Step 3's $M_{d+1}$ protection preserves it.
  - **Minor Finding #2 (index-boundary phrasing glitch at $d_0 = D$, Step 3, line 150):** Line 150 discusses every $v_0 \in \mathcal{T}_D$ of depth $d_0 \le D$ and states: *"the chosen witness path(s) lie in $M_{d_0 + 1} \subseteq M_{d+1}$ for all $d \ge d_0$."* However, the loop only runs for $d = 0, \dots, D - 1$, so $M_{D+1}$ is not defined when $d_0 = D$! For $d_0 = D$, the entire rooted subtree of $\mathcal{T}_D$ at $v_0$ is identical to that in $\mathcal{T}_0$ (no pruning occurs at depths $\ge D$), so preservation at $d_0 = D$ is immediate without $M_{D+1}$. This sentence should explicitly split $d_0 = D$ (subtree untouched) vs $d_0 \le D - 1$ (protected by $M_{d_0 + 1} \subseteq M_{d+1}$ for $d_0 \le d \le D - 1$).
  - *Preservation of $\chi$ at $r_0$:* Verified by structural induction on $\alpha \in \mathrm{Sub}_{\mathrm{out}}(\chi)$ for nodes of depth $d \le D - \mathrm{depth}_{\mathrm{out}}(\alpha)$ (note: stating structural induction on $\alpha$ — rather than solely outer modal depth $h$ — cleanly covers Boolean combinations $\beta_1 \land \beta_2$ of unequal modal depths).
- **Step 4 (Collapse to $\chi^* \in \mathrm{L}_\mu$ and FMP of $\mathrm{L}_\mu$):**
  - Both $M_{\mathrm{pos}}(j)$ and $\Theta_{\mathrm{neg}}(j)$ have size $\le |V_{\le D}| < \infty$ (even for $D = 0$, where $V_{\le 0} = \{r_0\}$). Empty disjunctions evaluate to $\bot$, preserving both $(\mathcal{T}_D, r_0) \models \chi^*$ and $\chi^* \models \chi$ by monotonicity of outer NNF connectives $\land, \lor, \Diamond, \Box$.
  - On any finite model $(\mathcal{F}, w)$ of $\chi^*$ (including models with cycles): $(\chi_{P_m})^{\theta_j}$ forces all $\theta_j$-paths to terminate at exact depth $m$ (forbidding reachable $\theta_j$-cycles), while $(\neg\mu X.\,\Box X)^{\theta_j} = \theta_j \land \nu X.\,\Diamond(\theta_j \land X)$ holds on a finite $\theta_j$-lasso/cycle, which indeed has an infinite $\theta_j$-path and thus cannot be $\leftrightarrow_\emptyset$-bisimilar to any $(P_m, 0)$ (so $\neg\Phi_S^{\theta_j}$ holds in $\mathcal{F}$).
  - **Minor Finding #1 (Factual historical citation error, Step 4, line 156):** Line 156 cites *"the Finite Model Property of $\mathrm{L}_\mu$ (Kozen 1983; Streett & Emerson 1989)."* This is historically inaccurate: **Kozen (1983)** (*"Results on the Propositional $\mu$-Calculus"*, *TCS* **27**:333–354) established FMP only for the **aconjunctive** fragment of $\mathrm{L}_\mu$. The FMP for **full** $\mathrm{L}_\mu$ is due to **Streett & Emerson (1989)** (*Inf. Comput.* **81**(3):249–264; ICALP 1984) and **Kozen (1988)** (*"A Finite Model Theorem for the Propositional $\mu$-Calculus"*, *Studia Logica* **47**(3):233–241). Replace `Kozen 1983` with `Kozen 1988`.

---

## 3. Integrity / Loophole Assessment

**Assessment: Substantive, genuine counterexample to Question 4.1 under the paper's exact §3.1 framework — not a degenerate loophole — with accurately disclosed scope boundaries.**

1. $\mathcal{L}_S^+$ satisfies **every** abstract-modal-logic axiom of §3.1 (p. 11), plus bisimulation invariance, FMP, FOP, polynomial-time computable syntax, arbitrary finite $\Diamond/\Box$-nesting, arbitrary $\mathrm{L}_\mu$-relativization, and uniform $\mathrm{L}_\mu$-substitution.
2. Its construction aligns directly with the paper's own methodology in §3.2 ($\mathrm{ML}^\bullet$) and §3.4 (p. 19), where the authors explicitly distinguish §3.1's axioms from the stronger axiom of full $\mathcal{L}$-substitution.
3. The FMP argument is mathematically nontrivial (requiring parity-automaton profile pruning with protected witness rays/deadlock-pairs and the 4-way $\mathrm{L}_\mu$-witness collapse).
4. Both `TARGET.md` and `COUNTEREXAMPLE.md` transparently state in their Scope and Non-Claims that $\mathcal{L}_S^+$ is **not** closed under full $\mathcal{L}_S^+$-substitution or nesting $\Phi_S^\theta$ inside $\mu/\nu$ fixpoint operators, and do not claim to preclude a positive Lindström theorem under strictly stronger closure axioms.

---

## 4. Verification of `verify.py` and Clean-Room Adversarial Audit

### 4.1 Execution of Target `verify.py`

Command:
```sh
.venv/bin/python -B -W error -u targets/vanbenthem-lmcs2009-mucalc-lindstrom/verify.py
```
Exit code `0`, verbatim stdout:
```text
AST_SELF_AUDIT=PASS nodes=2452 | CHI_PM_EXACT_OK frames=530 checks=6280 | FOUR_WAY_TRICHOTOMY_OK pointed=12420 counts=[251, 6210, 4200, 6, 1753] | BISIM_NESTED_OK=True | NON_PERIODIC_OK pairs=1056 | ALL_CHECKS_PASSED
```

- **Minor Finding #4 (Docstring mismatch in `verify.py`, line 23):** The module docstring of [`verify.py`](file:///Users/kolin/Documents/open-math/targets/vanbenthem-lmcs2009-mucalc-lindstrom/verify.py#L22-L24) states *"plus exact witness-replacement FMP check on a nested depth-2 formula of L_S"*, whereas `check_bisim_invariance_and_nested_witness()` tests a **depth-1** formula (`Phi_S^P & neg Phi_S^top & Box(Phi_S^P) & Diamond(Phi_S^top)`) without explicitly constructing $\chi^*$. (`TARGET.md` and `COUNTEREXAMPLE.md` already accurately describe it as depth-1; fix the docstring in `verify.py` to match.)

### 4.2 Independent Zero-Shared-Code Clean-Room Script (`/tmp/lmcs_audit/cleanroom_audit.py`)

We wrote and ran an independent, zero-shared-code script checking:
1. Independent AST and `__pycache__`/`.pyc` hygiene audit of `verify.py`;
2. Multi-modal, **non-injective** renaming $(\rho(\mathcal{M}), w) \models \varphi \iff (\mathcal{M}, w) \models \rho(\varphi)$ (`5` nested $\mathrm{L}_S^+$ formulas with $\mu/\nu$ guards) and unary + $\mathrm{L}_\mu$-relativization $(\mathcal{M}, w) \models \mathrm{rel}_\gamma(\varphi) \iff (\mathcal{M}_{\llbracket \gamma \rrbracket}, w) \models \varphi$ (`25` checks across unary, empty `bot`, $\mu$-, and $\nu$-guards);
3. Independent 4-way $\mathrm{L}_\mu$-witness trichotomy and soundness of the Step-4 $\chi^*$ collapse on `7` larger adversarial models ($n = 3..8$) featuring branching $P_4$-DAGs with external cycles, internal cycles/lassos, two distinct deadlock lengths $(1, 3)$, $P_3$, $P_0$, non-guard root, and a depth-1 nested formula with two guards ($u, \top$) and cyclic finite witness;
4. Explicit simulation of Step-3 pruning on an $11$-state branching tree proving that **naive** profile pruning without $M_1$ breaks $\neg\Phi_S^u$ at the root, while Step-3 pruning **with** protected deadlock-pair $M_1$ preserves it;
5. Explicit periodicity check of $\mathrm{L}_\mu$ formulas (`even_path`, `mod3_path`) on $P_0, \dots, P_{20}$.

Exact verbatim stdout (exit code `0`; temporary `/tmp/lmcs_audit/` deleted after audit):
```text
CLEANROOM_AST_HYGIENE=PASS imports=['ast', 'sys'] bad_ops=0 pycache=0
CLEANROOM_RENAME_REL_OK rename_formulas=5 rel_checks=25
CLEANROOM_TRICKY_COLLAPSE_OK models=7 all_cases_and_nested_collapse_verified=True
CLEANROOM_PRUNING_PROTECTION_OK naive_fails=True protected_M1_preserves=True
CLEANROOM_PM_PERIODICITY_OK checked_P0_to_P20=True
CLEANROOM_ALL_PASSED
```

---

## 5. Required Fixes Before Promotion (`NEEDS_FIX`)

1. **`COUNTEREXAMPLE.md` §3 Step 4 (line 156):** Replace `(Kozen 1983; Streett & Emerson 1989)` with `(Kozen 1988; Streett & Emerson 1989)` (Kozen 1983 proved FMP only for the aconjunctive fragment; Kozen 1988, *Studia Logica* 47(3):233–241, and Streett & Emerson 1989 proved FMP for full $\mathrm{L}_\mu$).
2. **`COUNTEREXAMPLE.md` §3 Step 3 (line 150):** Fix the $d_0 = D$ boundary phrasing where $M_{D+1}$ is undefined: note explicitly that for $d_0 = D$ the entire subtree rooted at $v_0$ is untouched, while for $d_0 \le D - 1$ the chosen witness path(s) lie in $M_{d_0 + 1} \subseteq M_{d+1}$ for all $d_0 \le d \le D - 1$. (Optionally also phrase the preservation induction on line 151 as structural induction on $\alpha \in \mathrm{Sub}_{\mathrm{out}}(\chi)$ for nodes of depth $d \le D - \mathrm{depth}_{\mathrm{out}}(\alpha)$.)
3. **`COUNTEREXAMPLE.md` §2 (line 40):** Soften *"every definition and proof step below carries over verbatim"* for multi-modal signatures to note the standard per-modality adaptation over the finite set $\mathcal{A}(\chi)$ of occurring modalities (unraveling/pruning separately per $a \in \mathcal{A}(\chi)$ and indexing $\chi_{P_m, a}, \mu X.\,\Box_a X$ by $a$).
4. **`verify.py` (line 23):** Update the module docstring from *"exact witness-replacement FMP check on a nested depth-2 formula of L_S"* to match the actual depth-1 check implemented in `check_bisim_invariance_and_nested_witness()` (or add an explicit $\chi^*$ depth-2 check if desired).

---

## 6. Pass-2 Blind Delta Re-Check & Sign-Off (`PASS`)

- **Date / Target revision:** `2026-12-27T00:40:07Z` (`TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py` re-read strictly blind to `notes/`).
- **Delta verification (all 4 required fixes + exposition polish verified):**
  1. `COUNTEREXAMPLE.md` §3 Step 4 (line 156): updated to `(Kozen 1988; Streett & Emerson 1989)` — **verified**.
  2. `COUNTEREXAMPLE.md` §3 Step 3 (lines 150–151): explicitly splits $d_0 = D$ (entire rooted subtree untouched, no $M_{D+1}$) vs $d_0 \le D - 1$ ($M_{d_0 + 1} \subseteq M_{d+1}$ for $d_0 \le d \le D - 1$), and states preservation as structural induction on $\alpha \in \mathrm{Sub}_{\mathrm{out}}(\chi)$ for depth $d \le D - \mathrm{depth}_{\mathrm{out}}(\alpha)$ — **verified**.
  3. `COUNTEREXAMPLE.md` §2 (line 40): multi-modal parenthetical remark accurately specifies per-modality unraveling/pruning over the finite set $\mathcal{A}(\chi)$ of occurring modalities and indexing $\chi_{P_m, a}, \mu X.\,\Box_a X$ by $a$ — **verified**.
  4. `verify.py` (lines 22–24): module docstring updated to match the actual depth-1 nested check (`Phi_S^P & neg Phi_S^top & Box(Phi_S^P) & Diamond(Phi_S^top)`) — **verified**.
  5. `COUNTEREXAMPLE.md` §3 Proof of (1)(4) (line 70): clarifies *"Fix any closed formula $\gamma \in \mathrm{L}_\mu$"* — **verified**.
- **Re-run verification & hygiene:**
  - `.venv/bin/python -B -W error -u targets/vanbenthem-lmcs2009-mucalc-lindstrom/verify.py` exited `0`:
    `AST_SELF_AUDIT=PASS nodes=2452 | CHI_PM_EXACT_OK frames=530 checks=6280 | FOUR_WAY_TRICHOTOMY_OK pointed=12420 counts=[251, 6210, 4200, 6, 1753] | BISIM_NESTED_OK=True | NON_PERIODIC_OK pairs=1056 | ALL_CHECKS_PASSED`
  - `0` `__pycache__`/`.pyc` files under `targets/vanbenthem-lmcs2009-mucalc-lindstrom/`.
  - Markdown/LaTeX delimiter balance verified on both raw and code-stripped text: `TARGET.md` (`68` lines, `7,122` B, `raw=(2,134,bt=52)`, `strip=(2,134,bt=0)`), `COUNTEREXAMPLE.md` (`169` lines, `34,381` B, `raw=(16,1184,bt=46)`, `strip=(16,1184,bt=0)`).
- **Pass-2 Verdict:** **`PASS`**.
