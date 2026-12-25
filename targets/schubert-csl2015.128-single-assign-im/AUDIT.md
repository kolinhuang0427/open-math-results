# Adversarial Audit Report: `targets/schubert-csl2015.128-single-assign-im`

**Auditor:** `audit-4` (strictly blind Pro audit)
**Target:** `targets/schubert-csl2015.128-single-assign-im/`
**Files audited:** `TARGET.md`, `PROOF.md`, `verify.py`, and primary source *CSL 2015*, *LIPIcs* **41**:128–143 (`doi:10.4230/LIPIcs.CSL.2015.128`)
**Verdict:** **`PASS`**

---

## Executive Summary

The proof in `PROOF.md` settles affirmatively the open question from Section 3.4 (p. 139) of Schubert, Dekkers, and Barendregt (*CSL 2015*, *LIPIcs* **41**:128–143): **single-assignment inhabitation machines (IMs) are closed under intersection** — and in fact have the **exact same expressive power as multiple-assignment IMs** (Theorem 1), preserving the state set $Q$ with register blow-up $|R'| = 2^{|R|} - 1$.

Every definition, edge case ($R = \emptyset$, arity $0$, empty read/write rules under both the literal and disjoint readings of Definition 8, and Curry-style eq. (4)), soundness subcase, and completeness invariant was verified line-by-line against the full 16-page *LIPIcs* VoR PDF. Both the target's `verify.py` and an independent zero-shared-code bitmask/dual-state verifier (`/tmp/audit4_schubert_independent.py`, 5,800 tree checks across all 4 semantic modes) passed with zero errors, zero floats, and zero divisions. Zero defects and zero nits found.

---

## 1. Primary-Source Statement & Definition Verification

Downloaded and read all 16 pages of the published *LIPIcs* VoR (`LIPIcs.CSL.2015.128.pdf`, CC-BY 3.0):

- **Verbatim Open Question (§3.4, p. 139 / PDF p. 12):**
  > *"The constructions above use multiple assignments. An observant reader may have spotted that the proof of Theorem 10 requires only singleton sets in rules of machines. As a result, the machines there are single assignment IM’s. It is an open question if the automata are closed on intersection. Therefore, we decided to introduce to the general model multiple register manipulations in the fashion of multiple assignment automata considered by Kaminski and Francez [11] where the closure can be obtained as above."*
  Matches `TARGET.md` word-for-word.
- **Definitions verified verbatim:**
  - **Definition 8 (p. 133):** Tuple $A = \langle \Sigma, N, Q, q_I, R, \delta \rangle$, rules $a, q, \mathcal{R} \to q_0, \dots, q_{n-1}, \mathcal{W}$ (with $\operatorname{arity}(a) = n$; the paper's $\mathcal{P}_{\mathrm{fin}}(Q)$ slip is accurately noted), single-assignment iff $|\mathcal{R}| \le 1$ and $|\mathcal{W}| \le 1$, applicability clauses (1) $\mathcal{R} = \mathcal{W} = \emptyset \land t(\pi) = a$ and (2) $t(\pi) = \langle a, x \rangle \land \forall r \in \mathcal{R},\; x \in f(r)$, Church-style monotone union-write eq. (2).
  - **Curry-style Remark (p. 134, eq. (4)):** $f_\downarrow^{W_0}(l) = f(l) \setminus \{x\}$ for $l \notin W_0$ and $f(l) \cup \{x\}$ for $l \in W_0$.
  - **Theorem 15 (pp. 138–139):** Product construction $A_1 \times A_2$ for intersection ($Q' = Q_1 \times Q_2$, $R' = R_1 \cup R_2$).
  - **Scope distinction verified:** Section 3.4 asks specifically about *single-assignment IMs* ($|\mathcal{R}|, |\mathcal{W}| \le 1$, Def. 8), distinct from Section 4's *one-operation machines* ($|\mathcal{R}| + |\mathcal{W}| \le 1$, Def. 16, p. 140), which `TARGET.md` transparently notes.

---

## 2. Line-by-Line Adversarial Audit of `PROOF.md`

### Theorem 1 (Equivalence of Multiple-Assignment and Single-Assignment IMs)
- **Construction:** $R = \emptyset \implies A' = A$ ($|R'| = 0 = 2^0 - 1$). For $R \neq \emptyset$, $R' = \mathcal{P}(R) \setminus \{\emptyset\}$ ($|R'| = 2^{|R|} - 1$), $Q' = Q$, $q_I' = q_I$. Case 1 ($R_0 = W_0 = \emptyset$) copies rules unchanged; Case 2 ($(R_0, W_0) \neq (\emptyset, \emptyset)$) creates $\rho_S$ for all $S \supseteq R_0$ with $R_S' = \emptyset$ (if $S = \emptyset$) else $\{S\}$, and $W_S' = \emptyset$ (if $W_0 = \emptyset$) else $\{S \cup W_0\}$.
- **Well-formedness:** Checked all three subcases of Case 2 ($R_0 = \emptyset, W_0 \neq \emptyset$; $R_0 \neq \emptyset, W_0 = \emptyset$; $R_0 \neq \emptyset, W_0 \neq \emptyset$): every register name is in $R'$, $|R_S'| \le 1$, $|W_S'| \le 1$, and $(R_S', W_S') = (\emptyset, \emptyset)$ iff $(R_0, W_0) = (\emptyset, \emptyset)$, preserving both literal and disjoint readings of Definition 8 identically.
- **Soundness ($L(A') \subseteq L(A)$):** Defining $f_\pi(l) = \bigcup_{T \ni l} f_\pi'(T)$ matches root $f_I$ and transitions in Case 1 and Case 2. In Case 2 with $W_0 \neq \emptyset$, the critical subcase $l \in S \setminus W_0$ works because $l \in S \implies S \neq \emptyset \implies R_S' = \{S\}$, so applicability of $\rho_S$ guarantees $x \in f_\pi'(S) \subseteq f_\pi(l)$ already, leaving $f_{\pi \cdot i}(l) = f_\pi(l) \cup \{x\} = f_\pi(l) = (f_\pi)_\downarrow^{W_0}(l)$. Airtight.
- **Completeness ($L(A) \subseteq L(A')$):** Top-down induction maintains (I1) $y \in f_\pi'(T) \implies T \subseteq S_\pi(y)$ and (I2) $S_\pi(y) \neq \emptyset \implies y \in f_\pi'(S_\pi(y))$. Choosing $S = S_\pi(x) \supseteq R_0$ guarantees applicability of $\rho_S$ via (I2), and writing $x$ to $S \cup W_0 = S_{\pi \cdot i}(x)$ preserves both (I1) and (I2) for $y = x$ and $y \neq x$. Airtight.

### Corollary 2 (Intersection Closure) & Curry-Style Remark
- **Corollary 2 (literal reading):** Theorem 15(2) yields $A_1 \times A_2$ ($|Q| = |Q_1||Q_2|$, $|R| = |R_1| + |R_2|$) recognizing $L(A_1) \cap L(A_2)$; Theorem 1 converts it to a single-assignment IM with $|Q'| = |Q_1||Q_2|$ and $|R'| = 2^{|R_1|+|R_2|} - 1$.
- **Corollary 2 (disjoint reading):** `PROOF.md` accurately identifies that under the disjoint reading (where $R_0 = W_0 = \emptyset$ applies only to plain $a$), restricting the product rule set of $A_1 \times A_2$ to pairs whose read/write pairs are either both $(\emptyset, \emptyset)$ or both nonempty restores exact $L(A_1 \times A_2) = L(A_1) \cap L(A_2)$ with zero extra registers, and Theorem 1 preserves the disjoint empty/nonempty partition. Airtight.
- **Curry-style Remark (p. 134, eq. (4)):** Checked all cases ($R_0 = W_0 = \emptyset$ on plain $a$ and on $\langle a, x \rangle$; Case 2 with $W_0 = \emptyset$; Case 2 with $W_0 \neq \emptyset$ replacing $W_S'$ by $\{W_0\}$). For every $l \notin W_0$, $W_0 \notin \{T : l \in T\}$, so removing $x$ from all $T \neq W_0$ removes $x$ from $\bigcup_{T \ni l} f_\pi'(T) = f_\pi(l)$; for $l \in W_0$, adding $x$ to $W_0$ adds $x$ to $f_\pi(l)$; and $S_{\pi \cdot i}(x) = W_0$ preserves (I1)–(I2) verbatim. Airtight.

---

## 3. Computational Verification

### 3.1 Target `verify.py`
Executed `.venv/bin/python -B -W error -u targets/schubert-csl2015.128-single-assign-im/verify.py`:
- **Exit code:** `0`
- **Output:**
  ```
  PASS inter(trees=380,rules=13,regs=3,acc_lit=142,acc_dis=142) m3(trees=76,rules=29,regs=7,acc_lit=48,acc_dis=21,curry_acc=46,curry_rej=30) m0=ok ast=clean
  ```
- **AST purity:** 459 lines, zero `float`, zero `complex`, zero `/` (`ast.Div`), zero `//` (`ast.FloorDiv`).

### 3.2 Independent Zero-Shared-Code Verification (`/tmp/audit4_schubert_independent.py`)
Wrote and ran an independent verifier using a dual bitmask state representation (`data -> register_bitmask`, zero shared code with `verify.py`):
- **Exit code:** `0`
- **Output:**
  ```
  [PASS] 1. Independent AST check clean (lines=459, 0 floats/complex/Div/FloorDiv).
  [PASS] 2. Theorem 1 verified on 30 random multi-assignment IMs (|R| in 0..4) across all 4 modes (4800 tree checks).
  [PASS] 3. Corollary 2 (intersection) verified on 10 random SA-IM pairs across literal & disjoint readings (1000 tree checks).
  INDEPENDENT_SCHUBERT_AUDIT_PASSED
  ```

---

## Verdict

**`PASS`** — Exact verbatim match to Schubert–Dekkers–Barendregt (*CSL 2015*, §3.4, p. 139); complete, airtight proof of multiple-to-single-assignment IM equivalence and closure under intersection (covering both literal and disjoint readings of Definition 8 and Curry-style eq. (4)); zero defects, zero nits.
