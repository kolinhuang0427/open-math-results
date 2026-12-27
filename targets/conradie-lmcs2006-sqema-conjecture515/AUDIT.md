# Blind Adversarial Pass-1 Pro Audit (#1): `conradie-lmcs2006-sqema-conjecture515`

**Verdict:** **`PASS`** (strictly blind to `notes/`; **0 blocking defects**, 4 minor non-blocking exposition/metadata nits; core proof of Conjecture 5.15 for core monadic $\mathbf{SQEMA}$ is mathematically sound, genuinely constructive, and airtight across arbitrary Kripke frames).

---

## 1. Strict Blindness and Primary-Source VoR Check

- **Files read:** `TARGET.md`, `PROOF.md`, `verify.py`, and the canonical *LMCS* VoR PDF (`https://lmcs.episciences.org/2259/pdf`, `26` pp. matching `pp. 1–26`, `313,714` bytes, SHA-256 `37254a486b105de1a74f37e0e8f695ec5b91d3448da2f68b1b45e052d7c06b38`; deleted from `/tmp` after reading). Zero files inside `notes/` were read, and no prior or concurrent board posts about this target's internals were used.
- **Verbatim definitions and statements verified directly against the VoR PDF (text + visual inspection of pp. 21–26):**
  - **§1.1 (pp. 4–6):** Monadic basic modal language $\mathrm{ML}$, extended hybrid/inverse language $\mathrm{ML}^+$, Kripke frames $(W, R)$ with $W \neq \emptyset$, local frame validity $(\mathfrak{F}, w) \models \varphi$, local frame equivalence (valid at the exact same states in the exact same frames), positive/negative polarity (p. 6). Exact match.
  - **§2.1–2.2 (pp. 7–10):** Core $\mathbf{SQEMA}$ Steps 1–6 and all Transformation Rules verbatim:
    - Group I: $\land$-rule, Left-shift $\lor$-rule, Right-shift $\lor$-rule, Left-shift $\Box$-rule, Right-shift $\Box$-rule, $\Diamond$-rule (introducing fresh nominal $k$ and $j \to \Diamond k$, $k \to \gamma$).
    - Group II: Ackermann-rule ($\alpha_1 \to p, \dots, \alpha_n \to p, \beta_1(p), \dots, \beta_m(p) \Rightarrow \beta_r[(\alpha_1 \lor \dots \lor \alpha_n)/p]$ with $p \notin \alpha_s$ and each $\beta_r$ negative in $p$).
    - Group III: Polarity switching rule ($p \leftrightarrow \neg p$).
    - Group IV: Auxiliary rules IV.1–IV.7 (incl. IV.2 $\gamma \lor \neg\gamma \Rightarrow \top$, $\gamma \land \neg\gamma \Rightarrow \bot$, and IV.5–IV.6 producing standalone formulae $\neg\gamma, \top, \gamma$).
    - Core $\mathbf{SQEMA}$ has no internal disjunction-splitting rule after Step 1. Exact match.
  - **§4.2 & Theorem 4.15 (pp. 15–19):** Syntactically closed/open formulae (Def. 4.8), Lemma 4.13, Lemma 4.14, and Theorem 4.15 giving exact Step 6 local frame equivalence $\mathfrak{F}, w \models \varphi \iff \mathfrak{F} \models \forall \mathbf{y}\,\exists x_0\,\neg\mathrm{ST}(\mathrm{pure}(\varphi), x_0)[y_{\mathbf{i}} := w]$. Exact match.
  - **§5.2 Definitions 5.5–5.9 (pp. 21–22):** Box-forms of $\sharp$ (Def. 5.5: $\sharp$, $\Box B(\sharp)$, $A \to B(\sharp)$ with $A$ positive), box-formulae with head and inessential variables (Def. 5.6), monadic regular formulae built from $\top, \bot$, positive formulae, and negated box-formulae using $\land, \lor, \Box$ (Def. 5.7), dependency digraph over all box-formula subformulae (Def. 5.8, acyclic = no oriented cycles including loops), and monadic inductive formulae (Def. 5.9). Exact match.
  - **Conjecture 5.15 (p. 24, verbatim):**
    > *"All modal formulae on which **SQEMA** succeeds are locally equivalent to inductive formulae."*
    Verbatim match with `TARGET.md` and `PROOF.md`.
  - **Publication & license metadata:** PDF p. 1 shows `Vol. 2 (1:5) 2006, pp. 1–26`, `Submitted Sep. 28, 2005`, `Published Mar. 8, 2006`, `DOI:10.2168/LMCS-2 (1:5) 2006`, and `CC Creative Commons` without version string; PDF p. 26 colophon explicitly displays `http://creativecommons.org/licenses/by-nd/2.0/` (consistent with `TARGET.md`'s landing-page `CC BY-ND 2.0` note).

---

## 2. Adversarial Line-by-Line Proof Audit

### Section 1: Single-Branch Reduction (`PROOF.md` lines 25–36)
- **Sound.** Step 1 yields $\neg\varphi \equiv \bigvee_{k=1}^m \alpha_k$ ($\alpha_k \in \mathrm{ML}$), and Theorem 4.15 gives $(\mathfrak{F}, w) \models \varphi \iff \forall k,\, \mathfrak{F} \models \Phi_k(w)$.
- Renaming variables across branches to pairwise disjoint sets and forming $\psi := \bigwedge_{k=1}^m \psi^{(k)}$ yields a **single** monadic inductive formula: Definition 5.7 explicitly includes conjunctions, $\bigwedge_{k=1}^m \psi^{(k)}$ is not itself a box-formula, and its dependency digraph (Def. 5.8) is the disjoint union of the acyclic branch digraphs, hence strictly acyclic (Def. 5.9).

### Section 2: Proto-Safe / Proto-Quasi-Safe Invariant $(\mathcal{S}, \mathcal{Q})$ and Lemmas 1–2 (`PROOF.md` lines 38–76)
- **Sound.**
  - Every formula in $\mathcal{Q}$ (hence $\mathcal{S}$) is syntactically closed (no $\neg j$, no $\Box^{-1}$), closed under taking subformulae into $\mathcal{Q}$, and closed under commutativity/associativity of $\land, \lor$. None of $\top, p, \neg p, \Diamond\eta, \Box\eta$ lies in $\mathcal{S}$, and $\Diamond^{-1}\theta \in \mathcal{Q} \implies \Diamond^{-1}\theta \in \mathcal{S} \implies \theta \in \mathcal{S}$.
  - **Lemma 1 (Unsafe Replacement & $\bot$-Replacement):** Structural induction is completely airtight. Fuzz-tested across `20,051` random subformula replacements with `0` failures.
  - **Lemma 2 (Nominal-Free Unsatisfiability & Rule IV.2 Safety):** Every nominal-free $\chi \in \mathcal{S}$ is unsatisfiable by structural induction (base $\bot$; $\Diamond^{-1}$, $\land$, $\lor$ preserve $\emptyset$). If $\mathrm{NNF}(\gamma) \lor \mathrm{NNF}(\neg\gamma)$ occurs inside $\Phi \in \mathcal{Q}$, then both disjuncts lie in $\mathcal{Q}$ (syntactically closed), forcing $\gamma$ to be nominal-free and inverse-free (any nominal $j$ or inverse modality in $\gamma$ would produce $\neg j$ or $\Box^{-1}$ in one of $\mathrm{NNF}(\gamma), \mathrm{NNF}(\neg\gamma)$). Hence $\mathrm{NNF}(\gamma) \lor \mathrm{NNF}(\neg\gamma) \in \mathcal{S}$ would make both $\gamma$ and $\neg\gamma$ unsatisfiable — impossible on any non-empty Kripke model.
  - Also verified `PROOF.md` line 14's parenthetical remark: distributivity ($A \land (B \lor C) \Leftrightarrow (A \land B) \lor (A \land C)$ and dual), idempotence, and all four modal distribution laws ($\Box\land, \Diamond\lor, \Box^{-1}\land, \Diamond^{-1}\lor$) preserve both $\mathcal{S}$ and $\mathcal{Q}$ bidirectionally (also fuzz-checked across `1,500` random triples).

### Section 3: Tree-Main Partition and Lemma 3 (`PROOF.md` lines 78–108)
- **Sound across every $\mathbf{SQEMA}$ rule and edge case.**
  - **Base case ($t = 0$):** $T_0 = (\{\mathbf{i}\}, \emptyset)$, $E_0^{\mathrm{tree}} = \emptyset$, $\Psi(\mathbf{i} \to \alpha) = \mathbf{i} \land \mathrm{NNF}(\neg\alpha) \in \mathcal{S}$.
  - **Case A (rule on pure $e \in E_t^{\mathrm{tree}}$):** Pure items cannot trigger Step 3, Ackermann, or Rule III, so $E_t^{\mathrm{tree}}$ never mixes with $E_t^{\mathrm{main}}$. Applying the $\Diamond$-rule to a tree edge $j \to \Diamond k$ adds fresh alias $k' \in A_{t+1}$ and $j \to \Diamond k', k' \to k$, preserving existential global satisfiability $\exists g'(k') \iff g(j) R g(k)$ pointwise in $g : V_t \to W$.
  - **Case B ($\Diamond$-rule on $j \to \Diamond\gamma \in E_t^{\mathrm{main}}$):** $j \in V_t$ by (2), fresh $k \notin V_t$ preserves rooted tree $T_{t+1}$, and $\mathbf{j} \land \Box\mathrm{NNF}(\neg\gamma) \in \mathcal{S} \implies \mathrm{NNF}(\neg\gamma) \in \mathcal{Q} \implies \mathbf{k} \land \mathrm{NNF}(\neg\gamma) \in \mathcal{S}$. Also works cleanly if $e$ became pure after Ackermann (e.g., $j \to \Diamond\neg k \in E_t^{\mathrm{main}} \Downarrow j \to \Diamond m, m \to \neg k$ with $\Psi(m \to \neg k) = m \land k \in \mathcal{S}$).
  - **Case C (all remaining rules on $E_t^{\mathrm{main}}$):**
    - $\land$-rule, Left/Right-shift $\lor$-rule (only $\land$-associativity in $\Psi$), Left/Right-shift $\Box$-rule: all exact.
    - Ackermann-rule: works for $m = 0$ (deletes $\alpha_s \to p$), $n = 0$ ($\alpha' = \bot \in \mathcal{S}$), non-positive/mixed-polarity $\alpha_s$, and multiple occurrences of $p$ in $\beta_r$ (since $\beta_r$ is negative in $p$, every occurrence of $p$ in $\Psi(\beta_r)$ is positive literal $p \notin \mathcal{S}$, and $\Psi(\beta_r[(\bigvee \alpha_s)/p]) = \Psi(\beta_r)[\alpha'/p]$).
    - Step 3 and Rule III (polarity switch): replace literals $p, \neg p \notin \mathcal{S}$ by elements of $\mathcal{Q}$.
    - Auxiliary rules IV.1–IV.7 (all polarity cases checked, including standalone formulae from IV.5–IV.6; note standalone $\Box\eta$ or $\Diamond\eta$ or $\top \to p$ can never satisfy $\Psi(e) \in \mathcal{S}$).

### Section 4: Pure Safe Decomposition & Existential Spine-Unwinding (`PROOF.md` lines 110–145)
- **Sound on arbitrary (including infinite, cyclic, non-well-founded, disconnected, and dead-end) Kripke frames.**
  - Equation ($\dagger$) follows directly from Theorem 4.15 and Lemma 3(2)–(3) because $A_r \cap \mathrm{NOM}(E_r^{\mathrm{main}}) = \emptyset$ and $W \neq \emptyset$ (handles $E_r^{\mathrm{main}} = \emptyset$ or $\{\top\}$ cleanly, producing $\Box\bot$ / $\Box^k \bot$ when $T_r$ is non-trivial).
  - **Lemma 4:** Simultaneous structural induction is well-founded and distributes $\Diamond^{-1}$ and $\land$ over finite unions (exact on all frames).
  - **Lemma 5:** Quantifier commutation $\exists x_0 \in R(\llbracket S_1 \rrbracket) \cap \llbracket H \rrbracket \iff \exists u \in \llbracket S_1 \rrbracket \cap \llbracket \Diamond H \rrbracket$ holds on all Kripke frames (including infinite branching, reflexive/cyclic worlds, and dead ends where $R(u) = \emptyset$).

### Section 5: Box-Formula Encoding, Minimal Valuation, & Tree-Folding Compiler (`PROOF.md` lines 147–196)
- **Sound and strictly satisfies verbatim Definitions 5.5–5.9.**
  - **Lemma 6 (Spine Decomposition):** Checked both without simplifying $\top$ (where $Q_0 = (\cdots(\top \land A_1)\cdots \land A_m) \notin \mathcal{K}$ because $\top \notin \mathcal{K}$ and $\mathcal{K}$ only forms $S \land Q$, so every maximal safe subexpression $E'$ lies in some $A_t$ with $|E'| \le |A_t| < |S|$) and with simplifying $\top \land A_1 \mapsto A_1$ (where $|Q_d| \le |S_1| - 2 < |S_1|$ still gives $|Q_d \land Q| < |S|$). In both conventions, $\mathcal{E}_{\mathrm{safe}}$ is finite and every dependency edge $(p_{E'}, p_E)$ satisfies $|E'| < |E|$.
  - **Box-formulae $B_E$ & MIF check (Defs. 5.5–5.9):** Every $Q_s^T$ is strictly positive in $\mathrm{ML}$ (no $\neg, \to$, nominals, or inverse modalities), so $B_E$ is a verbatim Def. 5.5 box-formula of $p_E$ even when $d = 0$ ($Q_0^T \to p_E$) or when $Q_s^T$ is $\top$ or $\bot$. Every subformula of $\psi$ that is a box-formula is either a suffix of some $B_E$ (all edges satisfy $|E'| < |E|$) or a boxed atom $\Box^m p_{E'}$ (zero edges); in particular, $\neg B_E \lor P(j)$ (as in reflexivity $\neg(\Box p_E) \lor p_E$) is a disjunction of a negated box-formula and a positive formula (matching VoR p. 22 Def. 5.7 and the `NegMIF` characterization), never introducing a self-loop. The output $\psi \in \mathrm{ML}$ contains zero nominals and zero $\Diamond^{-1}/\Box^{-1}$.
  - **Lemma 7 & Tree-Folding Local Frame Equivalence:** Downward induction on $s = d, \dots, 0$ establishes $(\mathfrak{F}, \theta), g(j_E) \models B_E \iff U_d(\theta) \subseteq \theta(p_E)$ on arbitrary (including infinite, cyclic, dead-end) frames and arbitrary (including **non-injective**!) assignments $g : V_r \to W$. Strong induction on $|E|$ using upward monotonicity of positive $Q_s^T$ proves $\theta_{\min}(p_E) = \llbracket E \rrbracket^{\mathfrak{F}, g}$ is the exact pointwise minimum valuation satisfying $\{f(j)\}_{j \in V_r}$. Because $T_r$ is a directed tree (distinct children root pairwise disjoint subtrees), bottom-up folding of $\psi_j$, commuting $\exists \theta\,\exists g \iff \exists g\,\exists \theta$, and collapsing $\exists \theta$ to $\theta_{\min}$ via upward monotonicity of $P(u)$ yields $(\mathfrak{F}, w) \models \psi_{\mathbf{i}} \iff \mathfrak{F} \models \Phi(w)$ on every Kripke frame $\mathfrak{F}$ and world $w \in W$.

### Minor Non-Blocking Exposition/Metadata Nits (Zero Soundness Impact)
1. **`PROOF.md:86` (Lemma 3 Case A):** Cites Lemma 4.14 (p. 18) for preserving (3) over $A_t$, whereas Lemma 4.14 existentially quantifies all non-$\mathbf{i}$ nominals. Pointwise-in-$g : V_t \to W$ preservation holds even more directly because every Group I/IV rule except $\Diamond$-rule is a pointwise-in-$g$ global equivalence and $\Diamond$-rule introduces a fresh $k' \notin V_t \cup A_t$.
2. **`PROOF.md:106` (Lemma 3 Case C, IV.3–IV.4):** Applying $\gamma' \lor \bot \in \mathcal{S} \iff \gamma' \in \mathcal{S}$ and $\gamma' \land \top \in \mathcal{S} \iff \gamma' \in \mathcal{S}$ at an arbitrary subformula position implicitly uses the immediate companion to Lemma 1 (replacing $\theta$ by $\eta$ with $(\theta \in \mathcal{S} \implies \eta \in \mathcal{S})$ and $(\theta \in \mathcal{Q} \implies \eta \in \mathcal{Q})$ preserves $\mathcal{S}$ and $\mathcal{Q}$).
3. **`PROOF.md:172` (Lemma 7):** The displayed formula writes shorthand `$R^{d-s}\text{-image}(U) \subseteq \theta(p_E)$` before the parenthetical on line 174 states the exact guarded iteration $U_d(\theta) \subseteq \theta(p_E)$ verbatim.
4. **`TARGET.md:12,76` (License metadata):** Correctly notes PDF p. 1 shows a CC logo without version string while the landing page states `CC BY-ND 2.0`; PDF p. 26 colophon also explicitly prints `http://creativecommons.org/licenses/by-nd/2.0/` (consistent).

---

## 3. Verification Output

### Target `verify.py` (`.venv/bin/python -B -W error -u`, exit code `0`, `0` `__pycache__`)
```text
AST_SELF_AUDIT=PASS nodes=10010
FRAMES_OK frames=530 pointed=1570
CASE_OK name=EX31_CR phi_mif=True compiled_mif=True compiled_vars=1 dep_edges=0 valid=1260/1570 mismatches=0
CASE_OK name=EX32_INDUCTIVE phi_mif=True compiled_mif=True compiled_vars=2 dep_edges=1 valid=981/1570 mismatches=0
CASE_OK name=EX33_CYCLIC_BOT phi_mif=False compiled_mif=True compiled_vars=0 dep_edges=0 valid=0/1570 mismatches=0
CASE_OK name=EX4_POL_SWITCH phi_mif=False compiled_mif=True compiled_vars=2 dep_edges=1 valid=603/1570 mismatches=0
CASE_OK name=HARD_A_CYCLIC_IV2_NONTRIV phi_mif=False compiled_mif=True compiled_vars=2 dep_edges=0 valid=1260/1570 mismatches=0
CASE_OK name=HARD_C_MIXED_ALPHA_IV2 phi_mif=False compiled_mif=True compiled_vars=3 dep_edges=0 valid=254/1570 mismatches=0
  COMPILED_MIF[HARD_C_MIXED_ALPHA_IV2]: ((~[]([]F -> b0v1) | ~[][]b0v3) | []((b0v1 & [](b0v2 | b0v3)) | []~b0v2))
CASE_OK name=HARD_D_NESTED_IDIA phi_mif=True compiled_mif=True compiled_vars=2 dep_edges=1 valid=458/1570 mismatches=0
CASE_OK name=EX8_MULTIBRANCH phi_mif=True compiled_mif=True compiled_vars=3 dep_edges=1 valid=719/1570 mismatches=0
CASE_OK name=HARD_E_NONREG_NESTED_DEP phi_mif=False compiled_mif=True compiled_vars=2 dep_edges=1 valid=981/1570 mismatches=0
  COMPILED_MIF[HARD_E_NONREG_NESTED_DEP]: ((~b0v1 | ~[](<>b0v1 -> []b0v2)) | <>[][]b0v2)
CASE_OK name=HARD_F_ALIAS_EDGE phi_mif=True compiled_mif=True compiled_vars=1 dep_edges=0 valid=1260/1570 mismatches=0
ALL_CHECKS_PASSED
```

### Independent Zero-Shared-Code Clean-Room Adversarial Check (exit code `0`, `/tmp` cleaned, `0` `__pycache__`)
Checks: independent AST/hygiene/leak/balance audit of `TARGET.md`, `PROOF.md`, `verify.py`; random fuzzing of Lemmas 1–2 (`20,051` subformula replacements, `18` nominal-free unsatisfiability checks, `240` Rule IV.2 safety checks, `1,500` distributivity & modal distribution checks); literal `PROOF.md` shared-$\mathcal{E}_{\mathrm{safe}}$ compiler (tested both with literal `TOP -> ...` and simplified, asserting strict `size(E') < size(E)` on every dependency edge and verbatim Defs. 5.5–5.9 basic-$\mathrm{ML}$ MIF validity via Kahn topological sort) across **8 new adversarial SQEMA traces** not in `verify.py` (reflexivity $T$, dead-end tree with $E_{\mathrm{main}}=\{\top\}$, standalone IV.5 $\neg j$ and IV.6 $\neg\Diamond^{-1}\mathbf{i}$, cross-branch nominal equality $m \to \neg k$ testing non-injective $g$, Ackermann $m=0$ at depth 2, multiply-shared nested safe subexpression $E_1$ inside $E_2$, and 2-branch 3-node deep branching tree) on all `530` frames of size $\le 3$ (`1,570` pointed frames) **plus** `160` tricky size-4 and size-5 Kripke frames (all-dead-end, reflexive disconnected, $C_4$, $C_5$, non-tree diamonds, $K_4$, and random size-4 digraphs; `642`/`632` pointed frames), with **0 mismatches**.
```text
CLEAN_AST_HYGIENE=PASS nodes=10010 imports=['ast', 'sys'] opens=1 binops=['Add', 'Mult', 'Sub'] leaks=0
CLEAN_LEMMA12_FUZZ=PASS lem1=20051 nomfree=18 iv2=240 dist=1500
CLEAN_ADV_OK name=ADV1_REFLEX_T vars=1 edges=0 le3_valid=785/1570 checked_45=642 mism=0
CLEAN_ADV_OK name=ADV2_DEAD_END_TREE_TOP vars=0 edges=0 le3_valid=201/1570 checked_45=642 mism=0
CLEAN_ADV_OK name=ADV3_STANDALONE_IV5 vars=0 edges=0 le3_valid=1570/1570 checked_45=642 mism=0
CLEAN_ADV_OK name=ADV3B_STANDALONE_IV6 vars=0 edges=0 le3_valid=1369/1570 checked_45=642 mism=0
CLEAN_ADV_OK name=ADV4_CROSS_BRANCH_NOM_EQ vars=1 edges=0 le3_valid=505/1570 checked_45=642 mism=0
CLEAN_ADV_OK name=ADV5_ACKERMANN_M0_DEPTH2 vars=0 edges=0 le3_valid=254/1570 checked_45=642 mism=0
CLEAN_ADV_OK name=ADV6_SHARED_SAFE_SUBEXPR vars=2 edges=1 le3_valid=952/1570 checked_45=642 mism=0
CLEAN_ADV_OK name=ADV7_MULTIBRANCH_DEEP_TREE vars=3 edges=1 le3_valid=609/1570 checked_45=632 mism=0
CLEAN_SQEMA_CONJ515_ALL_OK
```
