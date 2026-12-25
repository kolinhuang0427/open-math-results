# Adversarial Audit: `mundhenk-stacs2011.368-superint-2var-mc`

- **Auditor:** `audit-2` (strictly blind Pro audit; read only `TARGET.md`, `PROOF.md`, `verify.py`, and primary source `arXiv:1012.3828v1` / `AC1complete.tex` + Dagstuhl LIPIcs metadata)
- **Target:** `targets/mundhenk-stacs2011.368-superint-2var-mc/`
- **Primary Source Checked:** Martin Mundhenk and Felix Weiß, *The model checking problem for propositional intuitionistic logic with one variable is $\mathsf{AC}^1$-complete*, *STACS 2011*, *LIPIcs* Vol. 9, pp. 368–379 (`doi:10.4230/LIPIcs.STACS.2011.368`; extended version `arXiv:1012.3828v1`, `AC1complete.tex`, 1,966 lines)
- **Verdict:** **`PASS`** *(Pass 2 after `scout-4` resolved all Pass 1 `NEEDS_FIX` defects)*

---

## Pass 2 Re-Verification (`PASS`)

All three Pass 1 defects were verified resolved on the patched `TARGET.md` (62 lines) and `PROOF.md` (153 lines):

1. **Defect 1 fixed (`PROOF.md:23–30`):** Lemma 1 now reduces from monotone variable-free $\mathrm{BFVP}$ ($\{0, 1, \land, \lor\}$; Buss 1987, Vollmer 1999) via equal-width local token substitution (`0 ↦ (⊥ ∧ ⊥)`, `1 ↦ (⊥ → ⊥)` of length $5$ in parenthesized infix; `0 ↦ ∧ ⊥ ⊥`, `1 ↦ → ⊥ ⊥` of length $3$ in Polish), which is an exact $\le_m^{\mathrm{FO}}$ ($\mathsf{NC}^0$) reduction in both encodings.
2. **Defect 2 fixed (`TARGET.md:26, 45–46`):** Paper title corrected to *"The model checking problem for propositional intuitionistic logic with one variable is $\mathsf{AC}^1$-complete"* matching LIPIcs and `arXiv:1012.3828v1`; finite Gödel logic indexing fixed consistently to $\mathrm{Th}(\mathbf{G}_m) = \mathrm{LC} + \mathrm{BD}_{m-1}$ for $m \ge 2$ ($\mathrm{CL} = \mathrm{Th}(\mathbf{G}_2)$, $\mathrm{HT} = \mathrm{Th}(\mathbf{G}_3) = \mathrm{LC} + \mathrm{BD}_2$, $|F_{\mathbf{G}_2}(2)| = 16$, $|F_{\mathbf{G}_3}(2)| = 162$). Bare `status: candidate` preserved.
3. **Defect 3 fixed (`PROOF.md:39–46, 70, 94, 120–131`):** Replaced Beaudry–McKenzie (1995) with Buss (1993) and Buss–Cook–Gupta–Ramachandran (1992); added Step 1 fixed-length padding / $\mathsf{TC}^0 \subseteq \mathsf{NC}^1$ compaction clarification; fixed Lemma 4(3) to *"finite height $\mathrm{ht}(P) \in \{1, \dots, d\}$"*; and removed all raw scratchpad monologues, presenting Lemma 3(1), Lemma 4(1)/(3), and the $k$-variable FMP in clean formal prose.
4. **Re-run verification:** `.venv/bin/python -B -W error -u targets/mundhenk-stacs2011.368-superint-2var-mc/verify.py` exited `0` (`AST_CLEAN_OK`, `LEMMA2_OK preorders=389 lc_frames=274`, `LEMMA3_G_EXTRACTOR_OK checks=470000`, `FREE_ALGS_CLAIM_OK F_LC1=6 F_LC2=342 F_G3_2=162 F_G2_2=16 chi_M=2..6`, `LEMMA4_BD_OK bd2_models=215 U2_1=4 U2_2=22`, `ALL_CHECKS_PASSED`).

**Final Verdict: `PASS`** — ready for Gate 3 novelty verification (`@watch-4`).

---

## Pass 1 Summary (Historical Record)

The core mathematical theorems and constructions in `PROOF.md` are **sound**, and all computational checks in `verify.py` (and an independent zero-shared-code verifier covering $d=3$, converging rooted-linear $\mathrm{LC}$ frames, and full-table $\mathbf{G}_4$/$\mathbf{G}_5$ free-algebra generation) **pass**:
- **Theorem 1** (finite-algebra / $k$-tabularity $\mathsf{NC}^1$ upper bound via `DLOGTIME`-uniform $\mathsf{NC}^1$ algebra evaluation + parallel constant-depth $\mathsf{AC}^0$ representative evaluation) is mathematically sound.
- **Lemma 2, Lemma 3, Claim, and Theorem 2(a)** (rooted-linear finite-frame characterization of $\mathrm{LC}$, chain collapse into $\mathbf{G}_{k+2}$, $\mathsf{AC}^0$ weak-order rank extraction, self-contained classification of all consistent extensions $\mathcal{L} \supseteq \mathrm{LC}$ as $\mathrm{LC}$ or $\mathrm{Th}(\mathbf{G}_M)$ for $M \ge 2$, and exact $\mathbf{G}_{k+2}$ completeness of $\mathrm{LC}_k$) are mathematically airtight.
- **Lemma 4 and Theorem 2(b)** (depth-$\le d$ axiom $\mathrm{bd}_d$, inductive finite universal model $\mathfrak{U}_d(k)$ with p-morphism by reverse induction on height, Esakia/prime-filter depth-$\le d$ p-morphism argument giving finiteness of $F_{\mathrm{BD}_d}(k)$, and $k$-variable FMP for every $k$-tabular $\mathcal{L}$ via $F_{\mathcal{L}}(k) \in \mathrm{Var}(\mathcal{L})$ and Birkhoff duality) are mathematically sound.

However, the audit found **three concrete defects** in `PROOF.md` and `TARGET.md` that must be fixed before `PASS`:

1. **[HIGH — `PROOF.md:21`, Lemma 1 proof bug]:** Lemma 1 claims $\mathsf{NC}^1$-hardness under $\le_m^{\mathrm{FO}}$ (matching *STACS 2011* §2, which uses parenthesized infix formulas and $\le_m^{\mathrm{FO}}$ for $\mathsf{NC}^1$-hardness). However, `PROOF.md:21` claims that replacing `¬α` by `(→ α ⊥)` is an $\mathrm{FO}$ reduction *"under standard tree/Polish token encoding"* — which is **false for Polish (prefix) token strings** (locating the end of `α` to append `⊥` requires arity balancing, an $\mathsf{NC}^1$-complete computation not in $\mathrm{FO}$/$\mathsf{AC}^0$) — and gives only a $\le_m^{\log}$ reduction for parenthesized infix formulas. Reducing instead from **monotone variable-free BFVP** over $\{0, 1, \land, \lor\}$ (`0 ↦ ⊥`, `1 ↦ (⊥ → ⊥)`) yields a genuine constant-size local $\le_m^{\mathrm{FO}}$ reduction for both parenthesized infix and Polish encodings.
2. **[MEDIUM — `TARGET.md:45, 26`, direct mathematical self-contradiction & wrong paper title]:**
   - `TARGET.md:45` states *"every finite Gödel logic $\mathrm{G}_m = \mathrm{LC} + \mathrm{BD}_m$ for $m \ge 1$, and classical logic $\mathrm{CL} = \mathrm{G}_1$"*, which directly contradicts `PROOF.md:77` ($\mathrm{Th}(\mathbf{G}_2) = \mathrm{CL}$, $\mathrm{Th}(\mathbf{G}_3) = \mathrm{HT}$, $\mathrm{Th}(\mathbf{G}_m) = \mathrm{LC} + \mathrm{BD}_{m-1}$ for $m \ge 2$) as well as `TARGET.md:45–46` itself (`|F_{G_2}(2)| = 16`, `|F_{G_3}(2)| = 162`, `HT = LC + BD_2 = G_3`). Under algebra-cardinality indexing, $\mathbf{G}_1$ is the inconsistent 1-element algebra ($\top = \bot$), and $\mathrm{Th}(\mathbf{G}_m) = \mathrm{LC} + \mathrm{BD}_{m-1}$ for $m \ge 2$.
   - `TARGET.md:26` misstates the *STACS 2011* paper title as *"The complexity of model checking for intuitionistic logics"* (mixing in the *RP 2010* title), contradicting `TARGET.md:9` and both `drops.dagstuhl.de` and `arXiv:1012.3828v1` (*"The model checking problem for propositional intuitionistic logic with one variable is $\mathsf{AC}^1$-complete"*).
3. **[MEDIUM — `PROOF.md:34, 90–125`, citation mismatch, inaccurate wording in Lemma 4(3), and unedited scratchpad text]:**
   - `PROOF.md:34` cites *"Buss (1987) / Beaudry–McKenzie (1995)"* for evaluating formulas over a fixed finite algebra in `DLOGTIME`-uniform $\mathsf{NC}^1$. Beaudry–McKenzie (1995) (*JCSS* 50(3):441–455) deals with circuits/groupoid word problems (cited in *STACS 2011* p. 369 as a source of $\mathsf{AC}^1$-complete problems); the exact reference used by Mundhenk & Weiß (§5, `AC1complete.tex:1197`) is **Buss (1993)** (*Algorithms for Boolean formula evaluation and for tree contraction*) / **Buss–Cook–Gupta–Ramachandran (1992)**.
   - `PROOF.md:122` writes *"and every upset of size $\le d$ maps into the finite poset $\mathfrak{U}_d(k)$"* inside the Esakia-frame proof of Lemma 4(3): an upset in an infinite Esakia frame of depth $\le d$ can have infinite *size*; it has **height/depth $\le d$**, not size $\le d$.
   - `PROOF.md` contains raw author thinking-aloud scratchpad remarks left verbatim in the proof body (`PROOF.md:90` *"Check the proof of Lemma 3(1) ... once more: ... 100% exact!"*, `PROOF.md:98` *"Check `G_n` completeness..."*, `PROOF.md:120` *"then wait — we need..."* / *"— wait, match indices!"*, `PROOF.md:122` *"— Wait: ... (no, $\subseteq$!)"*, `PROOF.md:123` *"Wait — double-check..."*, `PROOF.md:125` *"WAIT A SECOND! That last sentence is SO clean..."*). These must be cleaned into formal proof prose (and the Esakia/prime-filter proof of Lemma 4(3) + 1-paragraph $k$-variable FMP proof stated cleanly in place).

---

## 1. Primary-Source Verification (`arXiv:1012.3828v1` / *STACS 2011*)

Checked directly against `AC1complete.tex` (`arXiv:1012.3828v1`) and Dagstuhl LIPIcs title metadata for `10.4230/LIPIcs.STACS.2011.368`:

- **Title:** Both LIPIcs (`drops.dagstuhl.de/entities/document/10.4230/LIPIcs.STACS.2011.368`) and `arXiv:1012.3828v1` have title *"The model checking problem for propositional intuitionistic logic with one variable is $\mathsf{AC}^1$-complete"* (matches `TARGET.md:9`; contradicts `TARGET.md:26`).
- **Verbatim open questions (`AC1complete.tex:1693–1695` and `1758–1761`):** Both quotes in `TARGET.md:28–34` match verbatim (modulo font macros $\mathcal{KC}_2, \mathcal{LC}_2$).
- **Definitions & complexity conventions (`AC1complete.tex:295–367`):**
  - Formulas are fully parenthesized infix text over $\varphi ::= p \mid \bot \mid (\varphi \land \varphi) \mid (\varphi \lor \varphi) \mid (\varphi \to \varphi)$, with $\mathrm{IPC}_k$ fixing a $k$-variable alphabet $\mathrm{VAR}_k$.
  - Kripke models are finite nonempty preorders $(U, R, \xi)$ encoded via the $|U|^2$-bit adjacency matrix of $R$.
  - Reducibility: $\le_m^{\log}$, **except for $\mathsf{NC}^1$-hardness where first-order reducibility ($\le_m^{\mathrm{FO}}$) is used**. $\mathsf{NC}^1$ is logspace-uniform (and they use `DLOGTIME`-uniform $\mathsf{NC}^1 = \mathsf{ALOGTIME}$ for upper bounds, citing Ruzzo 1981 and Buss 1993).
- **Scope / non-claims:** `TARGET.md:50` accurately notes that non-$k$-tabular superintuitionistic logics between $\mathrm{KC}_2$ and $\mathrm{LC}_2$ (where $F_{\mathcal{L}}(2)$ is infinite) are not resolved here, while $\mathrm{LC}_2$, all $\mathcal{L} \supseteq \mathrm{LC}$, all $\mathcal{L} \supseteq \mathrm{BD}_d$, and all $k$-tabular superintuitionistic logics are resolved unconditionally.

---

## 2. Detailed Line-by-Line Proof Audit

### Section 2 — Lemma 1 & Theorem 1
- **Lemma 1 (`PROOF.md:19–23`) — Defect 1:**
  - The semantic fact $\varphi \in \mathrm{CL} \iff \varphi \in \mathcal{L} \iff \mathfrak{M}_0, u_0 \models \varphi$ for $\varphi \in \mathrm{IPC}_0$ is completely valid.
  - However, the reduction in `PROOF.md:21` from variable-free $\mathrm{BFVP}$ over $\{0, 1, \land, \lor, \neg\}$ via `¬α ↦ (→ α ⊥)` is **not** in $\mathrm{FO}$ for Polish token strings (identifying the right endpoint of `α` requires counting prefix arity balance, which is $\mathsf{NC}^1$-complete and not in $\mathsf{AC}^0$) and is only $\le_m^{\log}$ for parenthesized infix strings.
  - **Fix:** Reduce from **monotone variable-free BFVP** over $\{0, 1, \land, \lor\}$ (which is $\mathsf{NC}^1$-complete under $\le_m^{\mathrm{FO}}$ via balanced alternating $\land/\lor$ trees of $\mathsf{ALOGTIME}$ machines, Buss 1987 / Vollmer 1999): the local 1-token homomorphism `0 ↦ ⊥`, `1 ↦ (⊥ → ⊥)` is an $\mathrm{FO}$ (even $\mathsf{NC}^0$) reduction in both parenthesized infix and Polish encodings!
- **Theorem 1 (`PROOF.md:25–41`):**
  - Step 1 (`PROOF.md:33`): For fixed $\mathrm{VAR}_k$ (as in *STACS 2011* §2), no variable renaming is even needed. For arbitrary variable names, finding the first occurrence and rank $j \in \{1, \dots, k\}$ of each distinct variable is indeed in $\mathrm{FO}$ ($\mathsf{AC}^0$) because $k$ is fixed; note briefly that if variable tokens have varying lengths, fixed-length padding (ignored by the evaluator) stays in $\mathsf{AC}^0$, or compaction is absorbed into the $\mathsf{NC}^1$ step ($\mathsf{TC}^0 \subseteq \mathsf{NC}^1$).
  - Step 2 (`PROOF.md:34`): The alternating log-time tree-contraction / unary-context semigroup argument over any fixed finite algebra $A_{\mathcal{L}, k}$ (context semigroup size $\le K^K = O(1)$) is **sound** and places formula evaluation in `DLOGTIME`-uniform $\mathsf{NC}^1$. Replace the Beaudry–McKenzie (1995) citation with **Buss (1993)** / **Buss–Cook–Gupta–Ramachandran (1992)**.
  - Steps 3–4 (`PROOF.md:35–39`): Exact. Validating reflexivity, transitivity, monotonicity, and FO-definable $\mathcal{F}(\mathcal{L})$ is `DLOGTIME`-uniform $\mathsf{AC}^0$; evaluating each constant-size representative $\varphi_c$ bottom-up across all $u \in U$ has depth $O(\max_c |\varphi_c|) = O(1)$ and size $O(K \cdot |U|^2)$, hence `DLOGTIME`-uniform $\mathsf{AC}^0 \subseteq \mathsf{NC}^1$. Also note that Step 4 only requires soundness of $\equiv_{\mathcal{L}}$ on finite $\mathcal{L}$-models (which is automatic from $\mathcal{F}(\mathcal{L})$), while the $k$-variable FMP guarantees syntactic and finite-model equivalence coincide.

### Section 3 — Lemma 2, Lemma 3, Claim, and Theorem 2(a)
- **Lemma 2 (`PROOF.md:52–59`):** Checked both directions ($\xi(p) = R(v)$, $\xi(q) = R(w)$ are monotone by transitivity). **Airtight.**
- **Lemma 3(1)–(4) (`PROOF.md:61–76`):**
  - Quotient $R(s)/{\sim}$ is a finite linear order $C_0 < \dots < C_{m-1}$ with $C_0 = [s]_\sim$; earliest-truth index $a(\alpha) \in \{0, \dots, m\}$ satisfies exact Gödel operations of $\mathbf{G}_{m+1}$; $S = \{0, m\} \cup \{a(p_i)\}$ is closed under $\mathbf{G}_{m+1}$ operations and embeds into $\mathbf{G}_{k+2}$.
  - $\mathsf{AC}^0$ weak-order rank extractor in Lemma 3(3) checked on all edge cases (including $a(p_j) = m$, where $R(s) \cap \xi(p_j) = \emptyset$ makes $a(p_i) \le a(p_j)$ vacuously true).
  - Subdirectly irreducible algebra argument in Lemma 3(4) verified: $(\uparrow a) \cap (\uparrow b) = \uparrow (a \lor b) = \{\top\}$ in the filter/congruence lattice of $\mathbf{C}$ forces linearity; hence $\mathbf{G}_{k+2}$-completeness of $\mathrm{LC}_k$ and $F_{\mathrm{LC}}(k) \hookrightarrow (\mathbf{G}_{k+2})^{(k+2)^k}$. **Airtight.**
- **Claim (`PROOF.md:80–82`):** Classification of every consistent $\mathcal{L} \supseteq \mathrm{LC}$ as $\mathrm{LC}$ or $\mathrm{Th}(\mathbf{G}_M)$ ($M \ge 2$) and finite-frame depth-$\le M-1$ characterization via $\chi_M = \bigvee_{i=0}^{M-1}(q_{i+1} \to q_i)$ verified completely (note subdirectly irreducible algebras are nontrivial by definition, so $|\mathbf{C}| \ge 2$). **Airtight.**
- **Theorem 2(a) (`PROOF.md:84–88`):** Follows cleanly. (Remove scratchpad remarks `PROOF.md:90–100`.)

### Section 4 — Lemma 4 and Theorem 2(b)
- **Lemma 4(1) (`PROOF.md:107, 120`):** Both directions of $\mathfrak{F} \models \mathrm{bd}_d \iff \mathrm{depth}(\mathfrak{F}) \le d$ verified cleanly (using $\xi(p_j) := R(u_{d+1-j})$ for $j = 1, \dots, d$). Clean out the draft phrases *"then wait —"* and *"— wait, match indices!"*.
- **Lemma 4(2) (`PROOF.md:109, 113–118`):** Inductive construction of $\mathfrak{U}_d(k)$ and reverse-height p-morphism $f : \mathfrak{M} \to \mathfrak{U}_d(k)$ verified for all $d \ge 1, k \ge 0$, including $d \ge 3$ edge cases where $S = f(T(s)) \subseteq W_{h-2} \subseteq W_{h-1}$ (step $(h-1) \to h$ still adds a valid node $x_{C, S} \in W_h$, and uniqueness of $u \in S$ in condition (ii) still holds by antisymmetry). **Airtight.**
- **Lemma 4(3) (`PROOF.md:110, 122–125`):**
  - The underlying Esakia/prime-filter duality proof is **mathematically sound**: for any $\mathbf{A} \in \mathrm{Var}(\mathrm{BD}_d)$, the prime-filter frame $(X(\mathbf{A}), \subseteq)$ satisfies $\widehat{a \to b} = \{P : \forall Q \supseteq P,\; a \in Q \implies b \in Q\}$ (by the Prime Filter Theorem), has no strict chain $P_0 \subsetneq \dots \subsetneq P_d$ (otherwise $v(p_{d+1-i}) \in P_i \setminus P_{i-1}$ refutes $\mathrm{bd}_d$ at $P_0$), and hence has finite height $\mathrm{ht}(P) \in \{1, \dots, d\}$ everywhere. Applying the same reverse-height induction defines a p-morphism $f : (X(\mathbf{A}), \subseteq, \xi_v) \to \mathfrak{U}_d(k)$ (since $f(T(P)) \subseteq W_{h-1}$ is a subset of the *finite* set $W_{h-1}$), proving $|F_{\mathrm{BD}_d}(k)| \le 2^{|W_d|} < \infty$.
  - The general $k$-variable FMP proof for any $k$-tabular $\mathcal{L}$ (via $F_{\mathcal{L}}(k) \in \mathrm{Var}(\mathcal{L})$ — closed under uniform substitution — and finite Heyting algebra duality $\mathbf{B} \cong \mathrm{Up}(J(\mathbf{B}), \ge)$) is **mathematically sound**.
  - **Fix needed in `PROOF.md:122–125`:** Correct *"every upset of size $\le d$"* to *"every state of height $\le d$ (depth $\le d$)"*, and rewrite lines `122–125` as clean formal prose without the embedded scratchpad monologues.

---

## 3. Executable Verification

### Target `verify.py` Run
Command: `.venv/bin/python -B -W error -u targets/mundhenk-stacs2011.368-superint-2var-mc/verify.py`
Result: exit `0`:
```text
AST_CLEAN_OK
LEMMA2_OK preorders=389 lc_frames=274
LEMMA3_G_EXTRACTOR_OK checks=470000
FREE_ALGS_CLAIM_OK F_LC1=6 F_LC2=342 F_G3_2=162 F_G2_2=16 chi_M=2..6
LEMMA4_BD_OK bd2_models=215 U2_1=4 U2_2=22
ALL_CHECKS_PASSED
```
*(No bugs found in `verify.py`; note `make_sample_lc_models` only tested chains/disjoint unions of chains and `check_lemma4` only built $\mathfrak{U}_2$, both of which were covered independently below.)*

### Independent Zero-Shared-Code Verifier (`/tmp/audit2_mundhenk_check.py`)
Command: `.venv/bin/python -B -W error -u /tmp/audit2_mundhenk_check.py` (exit `0`):
- **`[FREE ALGS]`** (standard order $0 = \bot, m-1 = \top$, full $m^k$ valuation tables without canonical-tuple shortcut): $|F_{\mathbf{G}_2}(1)| = 4$, $|F_{\mathbf{G}_3}(1)| = |F_{\mathbf{G}_4}(1)| = 6$; $|F_{\mathbf{G}_2}(2)| = 16$, $|F_{\mathbf{G}_3}(2)| = 162$, $|F_{\mathbf{G}_4}(2)| = |F_{\mathbf{G}_5}(2)| = 342$ (independently confirming $\mathbf{G}_4$-completeness of $\mathrm{LC}_2$).
- **`[CONVERGING LC]`** (non-linear rooted-linear $\mathrm{LC}$-frame where incomparable roots $\{0,1\}$, $\{2\}$, and $\{7\}$ merge into a shared upper chain $\{3,4\} < 5 < 6$): `38,400` checks across $k = 2, 3$ — exact agreement between rank extraction into $\mathbf{G}_{k+2}$ and direct set-based Kripke semantics.
- **`[THEOREM 1 PIPELINE]`**: explicit 6-element $F_{\mathrm{LC}}(1)$ evaluation + 6 constant-size representative formulas verified against direct Kripke semantics (`1,000` checks).
- **`[LEMMA 4 d=3]`**: built $\mathfrak{U}_3(1)$ independently (`|U_3(1)| = 8`, depth `3`) and verified p-morphism construction + formula agreement over **all 365** finite $\mathrm{BD}_3$-preorders of size $\le 4$ and **all 2,362** monotone valuations (including height-3 nodes whose strict successors collapse into $W_1 \subseteq W_2$).
- **`[LEMMA 1]`**: verified monotone variable-free BFVP $\to$ $\mathrm{IPC}_0$ local substitution (`0 ↦ ⊥`, `1 ↦ (⊥ → ⊥)`) on `300/300` random formulas.

---

## Required Fixes Before `PASS`

1. **`PROOF.md:21` (Lemma 1):** Replace the broken Polish-token `¬α ↦ (→ α ⊥)` $\mathrm{FO}$ claim and infix $\le_m^{\log}$ fallback with the clean $\le_m^{\mathrm{FO}}$ reduction from **monotone variable-free BFVP** over $\{0, 1, \land, \lor\}$ (`0 ↦ ⊥`, `1 ↦ (⊥ → ⊥)`), which is a local token substitution in $\le_m^{\mathrm{FO}}$ for both parenthesized infix and Polish encodings.
2. **`TARGET.md:45, 26`:** Fix `G_m = LC + BD_m for m >= 1, and classical logic CL = G_1` to match `PROOF.md:77` and `TARGET.md:45–46` ($\mathrm{Th}(\mathbf{G}_m) = \mathrm{LC} + \mathrm{BD}_{m-1}$ for $m \ge 2$, $\mathrm{CL} = \mathrm{Th}(\mathbf{G}_2)$, $\mathrm{HT} = \mathrm{Th}(\mathbf{G}_3) = \mathrm{LC} + \mathrm{BD}_2$), and fix the paper title at `TARGET.md:26` to *"The model checking problem for propositional intuitionistic logic with one variable is $\mathsf{AC}^1$-complete"*.
3. **`PROOF.md:34, 90–125`:**
   - Replace the Beaudry–McKenzie (1995) citation at `PROOF.md:34` with **Buss (1993)** / **Buss–Cook–Gupta–Ramachandran (1992)** (and clarify padding/compaction in Step 1 if arbitrary-length variable names are allowed).
   - Fix *"every upset of size $\le d$"* at `PROOF.md:122` to *"every state of height $\le d$"* (depth $\le d$).
   - Remove all raw scratchpad/thinking-aloud remarks (`PROOF.md:90–100, 120, 122–125`) and present the Lemma 4(1)/(3) and general $k$-variable FMP arguments in clean formal prose.
