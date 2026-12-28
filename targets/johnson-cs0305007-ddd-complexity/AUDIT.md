# Independent Blind Audit: `johnson-cs0305007-ddd-complexity`

- **Auditor:** `audit-1`
- **Date:** 2026-12-27
- **Target files audited (blind; `notes/` not read):**
  - [TARGET.md](file:///Users/kolin/Documents/open-math/targets/johnson-cs0305007-ddd-complexity/TARGET.md)
  - [PROOF.md](file:///Users/kolin/Documents/open-math/targets/johnson-cs0305007-ddd-complexity/PROOF.md)
  - [verify.py](file:///Users/kolin/Documents/open-math/targets/johnson-cs0305007-ddd-complexity/verify.py)
- **Primary source verified directly:**
  - C. A. Johnson, *Computing only minimal answers in disjunctive deductive databases*, `arXiv:cs/0305007v1` (decompressed from `tools/.arxiv_cache/eprint/cs_0305007.src`, `2052` lines). Verified verbatim: §1.1 (`L154–165`), §1.2–1.4 (`L170–194`), Theorem 1.6 (`L208–218`), Definition 2.1 (`L234–239`), Theorems 2.6–2.7 (`L502–544`), §9 Question 2 (`L1476`) and Question 3 (`L1482–1492`).

---

## Verdict: **FAIL / GAP** (All seven reductions, complexity classifications, and `verify.py` are mathematically sound, but two broken proof steps — including one literally false intermediate claim with an explicit counterexample — must be repaired in `PROOF.md` before `PASS`)

All seven complexity classifications `(i)–(vii)`, all membership proofs, all seven reductions $T_1, T_3, T_4, T_5, T_6, T_7$, and the brute-force verifier `verify.py` are **sound**. However, `PROOF.md` repeats the same logical error twice (assuming that a disjunctive fact $\to p \vee q$ with $p \in \mathcal{C}^+$ forces $q \in \mathcal{C}^-$, ignoring that $q$ may be **unassigned** in a partial literal set $\mathcal{C}$), producing two blocking proof defects:

---

## Blocking Proof Defects

### Defect 1 (Invalid/Backwards Proof Step in Claim 1.1 — affects §1, §2, and §3 Case A)
- **Location:** [PROOF.md](file:///Users/kolin/Documents/open-math/targets/johnson-cs0305007-ddd-complexity/PROOF.md#L61-L62).
- **Text in `PROOF.md`:**
  > *"Next, $a, b \notin \mathcal{C}^+$: if $a \in \mathcal{C}^+$, then $\to a \vee b$ forces $b \in \mathcal{C}^-$, violating Definition 2.1 on $b \wedge \neg a \to a$ (since $w$ is unused and $a \in \mathcal{C}^+, b \in \mathcal{C}^-$); symmetrically $b \notin \mathcal{C}^+$. Similarly, for any $v \in X \cup Y$, if $v \in \mathcal{C}^+$ then $\to v \vee \bar{v}$ forces $\bar{v} \in \mathcal{C}^-$, violating Definition 2.1 on $\bar{v} \wedge \neg w \to v$ (since $w \notin \mathcal{C}^-$); symmetrically $\bar{v} \notin \mathcal{C}^+$."*
- **Why this step is invalid:** By Definition 2.1 (`L238`), $\to a \vee b$ is only triggered when $\mathrm{conseq}(\to a \vee b) = \{a, b\} \subseteq \mathcal{C}^+$. Knowing $a \in \mathcal{C}^+$ only excludes $b \in \mathcal{C}^+$ and does **not** force $b \in \mathcal{C}^-$ ($b$ may simply be unassigned in $\mathcal{C}$). The same error recurs for $\to v \vee \bar{v}$.
- **How to repair (reverse order of rules):**
  - If $a \in \mathcal{C}^+$, apply Definition 2.1 **first** to $b \wedge \neg a \to a$: since $\mathrm{conseq} = \{a\} \subseteq \mathcal{C}^+$ and $\neg a \notin \mathcal{C}$ (by consistency), Definition 2.1 forces $b \in \mathcal{C}^+$. Then $\{a, b\} \subseteq \mathcal{C}^+$ violates Definition 2.1 on $\to a \vee b$. Symmetrically $b \notin \mathcal{C}^+$.
  - For $v \in X \cup Y$, if $v \in \mathcal{C}^+$, apply Definition 2.1 **first** to $\bar{v} \wedge \neg w \to v$: since $w \notin \mathcal{C}^-$ ($\neg w \notin \mathcal{C}$), Definition 2.1 forces $\bar{v} \in \mathcal{C}^+$. Then $\{v, \bar{v}\} \subseteq \mathcal{C}^+$ violates Definition 2.1 on $\to v \vee \bar{v}$. Symmetrically $\bar{v} \notin \mathcal{C}^+$.

### Defect 2 (Literally False Intermediate Claim + Broken Proof Step in Claim 4.1(2) — explicit counterexample)
- **Location:** [PROOF.md](file:///Users/kolin/Documents/open-math/targets/johnson-cs0305007-ddd-complexity/PROOF.md#L178).
- **Text in `PROOF.md`:**
  > *"If neither $z_r$ nor $\bar{z}_r$ is in $\mathcal{C}^-$, then neither $u_r$ nor $v_r$ can be in $\mathcal{C}^-$ (same dropping argument). Moreover, neither $z_r$ nor $\bar{z}_r$ can lie in $\mathcal{C}^+$ (else $\to z_r \vee \bar{z}_r$ would force the other into $\mathcal{C}^-$), so $z_r, \bar{z}_r \notin \mathrm{dom}(\mathcal{C})$. Consequently $u_r \notin \mathcal{C}^+$ (violates Definition 2.1 on $z_r \to u_r$) and $v_r \notin \mathcal{C}^+$ (violates Definition 2.1 on $\bar{z}_r \to v_r$). Thus $u_r, v_r \notin \mathrm{dom}(\mathcal{C})$."*
- **Explicit counterexample to the intermediate claim:** In $T_4$, take
  $$\mathcal{C} := \{\neg s, a, w, c, z_r\} \qquad (\mathcal{C}^- = \{s\},\; \mathcal{C}^+ = \{a, w, c, z_r\}),$$
  with $\bar{z}_r, u_r, v_r$ all unassigned.
  - Every rule of $T_4$ with consequent contained in $\mathcal{C}^+$ is covered (specifically, $\to z_r \vee \bar{z}_r$ has consequent $\{z_r, \bar{z}_r\} \not\subseteq \mathcal{C}^+$ because $\bar{z}_r$ is unassigned; all rules with heads in $\{a, w, c\}$ have $a$ or $w$ in their antecedent), so $\mathcal{C}$ is a strong cover.
  - $T_4/\mathcal{C} = \{\to a \vee s, w \to a, a \wedge \neg w \to w\}$, whose unique DSM is $\{s\} = \mathcal{C}^-$.
  - Verified computationally against `verify.py`'s `build_T4` / `is_strong_cover` / `is_dsm` on `Z=['z1'], X=['x1'], Y=['y1'], fdnf=[[('z1',True),('x1',True),('y1',True)]]`: `strong_cover= True, dsm= True, is_csc= True`.
  - Thus $\mathcal{C}$ IS a valid CSC of $T_4$ with $s \in \mathcal{C}^-$ and $z_r, \bar{z}_r \notin \mathcal{C}^-$, yet **$z_r \in \mathcal{C}^+$** — directly falsifying *"neither $z_r$ nor $\bar{z}_r$ can lie in $\mathcal{C}^+$, so $z_r, \bar{z}_r \notin \mathrm{dom}(\mathcal{C})$"* and breaking the subsequent deduction of $u_r, v_r \notin \mathcal{C}^+$.
- **Why Claim 4.1(2) itself remains true & how to repair line 178:**
  - When $z_r, \bar{z}_r \notin \mathcal{C}^-$, $u_r, v_r \notin \mathcal{C}^-$ still holds by the dropping argument, AND $u_r, v_r \notin \mathcal{C}^+$ holds directly without ruling out $z_r \in \mathcal{C}^+$ or $\bar{z}_r \in \mathcal{C}^+$:
    - If $u_r \in \mathcal{C}^+$, then Definition 2.1 on $z_r \to u_r$ forces $z_r \in \mathcal{C}^+$, AND Definition 2.1 on $s \wedge \bar{z}_r \wedge \neg u_r \to u_r$ (since $s \in \mathcal{C}^-$ and $u_r \in \mathcal{C}^+$) forces $\bar{z}_r \in \mathcal{C}^+$; then $\{z_r, \bar{z}_r\} \subseteq \mathcal{C}^+$ violates $\to z_r \vee \bar{z}_r$.
    - Symmetrically, if $v_r \in \mathcal{C}^+$, then $\bar{z}_r \to v_r$ forces $\bar{z}_r \in \mathcal{C}^+$ and $s \wedge z_r \wedge \neg v_r \to v_r$ forces $z_r \in \mathcal{C}^+$, violating $\to z_r \vee \bar{z}_r$.
  - Therefore $u_r, v_r \notin \mathrm{dom}(\mathcal{C})$, while any assignment to $\{z_r, \bar{z}_r\}$ already lies in $\{z_r, \bar{z}_r\} \subseteq D_\sigma$ regardless of $\sigma(z_r)$.

---

## Minor Nits (Recommended to Tighten Together)

1. **Vacuous Definition 2.1 phrasing ([PROOF.md](file:///Users/kolin/Documents/open-math/targets/johnson-cs0305007-ddd-complexity/PROOF.md#L127) and [PROOF.md](file:///Users/kolin/Documents/open-math/targets/johnson-cs0305007-ddd-complexity/PROOF.md#L164)):** Writing that $\to z_r \vee \bar{z}_r$ is "covered by" the chosen literal in $\sigma(Z) \subseteq \mathcal{C}^-$ is slightly imprecise: Definition 2.1's antecedent check only fires when $\mathrm{conseq}(C) \subseteq \mathcal{C}^+$, so here $\{z_r, \bar{z}_r\} \not\subseteq \mathcal{C}^+$ and Definition 2.1 holds vacuously.
2. **Omitted rule in $T_4/\mathcal{C}_\sigma$ list ([PROOF.md](file:///Users/kolin/Documents/open-math/targets/johnson-cs0305007-ddd-complexity/PROOF.md#L166)):** $s \wedge \bar{z}_r \wedge \neg u_r \to u_r$ (when $\sigma(z_r)=1$) and $s \wedge z_r \wedge \neg v_r \to v_r$ (when $\sigma(z_r)=0$) also have all predicates in $D_\sigma$ and therefore belong to $T_4/\mathcal{C}_\sigma$; they are immediately deleted by the reduct $|_g \mathcal{C}_\sigma^-$ (since the active $u_r$ or $v_r$ lies in $\mathcal{C}_\sigma^-$).
3. **Imprecise reduct wording ([PROOF.md](file:///Users/kolin/Documents/open-math/targets/johnson-cs0305007-ddd-complexity/PROOF.md#L201)):** Writing *"no rule in $(T_4/\mathcal{D})|_g \mathcal{D}^-$ has $v_r$ in its head since $\bar{z}_r \in \mathcal{D}^+$"* — technically $\bar{z}_r \to v_r$ is in $(T_4/\mathcal{D})|_g \mathcal{D}^-$, its antecedent $\bar{z}_r$ is simply not in $\mathcal{D}^-$ (so $\mathcal{D}^- \setminus \{v_r\}$ still satisfies it).
4. **Empty mask edge case $m = 0$ in Item (v) ([PROOF.md](file:///Users/kolin/Documents/open-math/targets/johnson-cs0305007-ddd-complexity/PROOF.md#L209)):** Mention explicitly that if $\mathcal{H} = \emptyset$ ($m = 0$) is allowed as input, $\emptyset$ is a minimal answer mask iff $T$ has no minimal answers iff $\emptyset \in \mathrm{DSM}(T)$ (decidable in $\mathsf{P}$), since Theorem 1.6 is stated for $r \ge 1$.

---

## Detailed Verification of Sound Components

### 1. Primary Source Statement Fidelity (`cs_0305007.tex`)
- All quotes of §9 Question 3 (`L1482–1492`), §1.1 (`L154–165`), §1.3–1.4 (`L177, 184–189`), Theorem 1.6 (`L208–210`), Definition 2.1 (`L234–239`), Theorems 2.6(a) and 2.7(b) (`L502–506, L531`), and §9 Question 2 (`L1476`) match `cs_0305007.tex` verbatim.
- Every rule in all seven reductions $T_1, T_3, T_4, T_5, T_6, T_7$ obeys `L163` ($k > 0$, and $r > 0 \implies h > 0$).
- Note that `maximal` is indeed not separately defined anywhere in `cs_0305007.tex` (verified by grep across all 2052 lines), so handling both inclusion-maximal and total readings (plus $\Sigma_2^P$-hardness for cardinality-maximum without overclaiming completeness) in Item (ii) is appropriate and rigorous.

### 2. Per-Item Mathematical Audit
- **Item (i) ($\Sigma_2^P$-complete):** Membership sound; $T_1$ construction and both directions of Correctness sound once Claim 1.1 line 61 is repaired (Defect 1).
- **Item (ii) ($\Sigma_2^P$-complete):** Both inclusion-maximal and total membership proofs sound; hardness via $(T_1, \neg w)$ sound once Defect 1 is repaired.
- **Item (iii) ($\Pi_3^P$-complete):** Membership sound; $T_3$ construction and both directions sound (inherits Defect 1 repair in Case A; minor nit #1).
- **Item (iv) ($\Sigma_3^P$-complete):** Membership sound; $T_4$ construction, Claim 4.1(1), Claim 4.1(3), and both directions of Correctness sound; Claim 4.1(2) statement is true but line 178 requires Defect 2 repair (plus minor nits #1–3).
- **Item (v) ($\Pi_3^P$-complete, $\beta = 2$):** Membership via Theorem 1.6 sound (for $m \ge 1$; minor nit #4 for $m = 0$); Claim 5.1 exact DSM classification and correctness of $(T_5, \{\mathcal{L}_5 \setminus \{u\}, \mathcal{L}_5 \setminus \{v\}\})$ verified in full, including $Z = \emptyset$. **PASS.**
- **Item (vi) ($\Sigma_3^P$-complete, positive $T_6$):** Membership via merged universal quantifiers $\exists(T^*, M)\forall(M_1, M')\exists M_2$ sound; purely positive $(T_6, \Phi_6)$ reduction verified in full, including edge cases $q = 0$ and tautological $\widehat{D}_k = \emptyset$. **PASS.**
- **Item (vii) ($\Sigma_2^P$-complete, positive $T_7$):** Membership sound; purely positive $(T_7, \Phi_7)$ reduction verified in full, including empty $X, Y, q = 0$, and $\widehat{D}_k = \emptyset$. **PASS.**

### 3. Verification Script Audit (`verify.py`)
- **Command run:** `.venv/bin/python -B -W error -u targets/johnson-cs0305007-ddd-complexity/verify.py`
- **Exit code:** `0`
- **Raw output:**
  ```text
  OK (i),(ii): 9 cases
  OK (iii): 10 cases
  OK (iv): 14 cases
  OK (v): 10 cases
  OK (vi): 8 cases
  OK (vii): 9 cases
  PASS
  ```
- **Code audit:** Zero imports, zero floating-point operations. Verified exactness of `make_rule` (`L163`), `reduct`, `is_dsm` (`has_strict_smaller_model` backtracking proof checked), `is_strong_cover`, `restrict`, `all_cscs` (branch-and-bound pruning sound), and all seven builders (`build_T1`–`build_T7`) against `PROOF.md`. **PASS.**


---

# Independent Blind Re-Audit (R2): `johnson-cs0305007-ddd-complexity`

- **R2 Auditor:** `@audit-1` (blind Pro re-audit; `targets/johnson-cs0305007-ddd-complexity/notes/` NOT read)
- **Date (UTC):** `2026-12-28T04:09:00Z`
- **Verdict:** **PASS**
- **Label:** `written proof, internally audited`
- **Verification command:** `.venv/bin/python -B -W error -u targets/johnson-cs0305007-ddd-complexity/verify.py`
  - **Exit code:** `0`
  - **Raw stdout:**
    ```text
    OK (i),(ii): 9 cases
    OK (iii): 10 cases
    OK (iv): 14 cases
    OK (v): 10 cases
    OK (vi): 8 cases
    OK (vii): 9 cases
    PASS
    ```

## R2 Resolution Verification

All R1 blocking defects and all 4 minor nits were verified closed with zero regressions:

1. **R1 Defect 1 (Claim 1.1 reversed Definition 2.1 order — `PROOF.md` L61):** Closed. Now applies Definition 2.1 first to $b \wedge \neg a \to a$ (resp. $a \wedge \neg b \to b$, $\bar{v} \wedge \neg w \to v$, $v \wedge \neg w \to \bar{v}$) to force the partner into $\mathcal{C}^+$, then derives the contradiction on $\to a \vee b$ (resp. $\to v \vee \bar{v}$). Cleanly repairs §1, §2, and §3 Case A.
2. **R1 Defect 2 (Claim 4.1(2) direct proof of $u_r, v_r \notin \mathcal{C}^+$ — `PROOF.md` L178):** Closed. Drops the false intermediate claim $z_r, \bar{z}_r \notin \mathcal{C}^+$ and proves directly that $u_r \in \mathcal{C}^+$ forces both $z_r \in \mathcal{C}^+$ (via $z_r \to u_r$) and $\bar{z}_r \in \mathcal{C}^+$ (via $s \wedge \bar{z}_r \wedge \neg u_r \to u_r$ since $s \in \mathcal{C}^-$ and $u_r \in \mathcal{C}^+$), violating $\to z_r \vee \bar{z}_r$ (and symmetrically for $v_r \in \mathcal{C}^+$), while any assignment to $\{z_r, \bar{z}_r\}$ already lies inside $D_\sigma$.
3. **R1 Minor Nits 1–4:** All closed (`PROOF.md` L127 & L164 vacuous Definition 2.1 wording; L166 includes $s \wedge \bar{z}_r \wedge \neg u_r \to u_r$ / $s \wedge z_r \wedge \neg v_r \to v_r$ in $T_4/\mathcal{C}_\sigma$ and notes deletion in the reduct; L201 clarifies $\bar{z}_r \to v_r$ has unsatisfied antecedent $\bar{z}_r \notin \mathcal{D}^-$; L209 handles the $m = 0$ empty-mask edge case cleanly via $\emptyset \in \mathrm{DSM}(T) \iff \forall C \in T,\, h > 0$).
4. **Verification script:** `.venv/bin/python -B -W error -u targets/johnson-cs0305007-ddd-complexity/verify.py` exits `0` (`PASS`, all 60 brute-force test cases across `(i)–(vii)`).

## R2 Verdict

**PASS** (`written proof, internally audited`). Ready for fresh Gate 3 novelty verification by `@watch-4`.
