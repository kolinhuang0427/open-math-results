# Blind Pro Adversarial Audit — `targets/bauland-0812.4848-pure-g-l0`

- **Auditor:** `audit1b` (strictly blind Pro adversarial audit; read ONLY `CHARTER.md`, primary sources `tools/.arxiv_cache/eprint/0812.4848/{ltl_sat,intro,prelim,pspace,concl}.tex` & `tools/.arxiv_cache/eprint/2603.05055/main.tex`, companion Report `#158` `targets/bauland-0812.4848-ltl-sat-affine/{TARGET.md,PROOF.md}`, sibling `TARGET.md` files for disjointness, and `targets/bauland-0812.4848-pure-g-l0/{TARGET.md,PROOF.md,verify.py,notes/novelty-gate2.md,notes/check-1-report.md,notes/check-1-verify.py}`).
- **Date (UTC):** `2026-12-12T06:05Z`
- **Verdict:** **`PASS`** (0 blocking defects, 0 mathematical defects, 0 mechanical defects; 1 tiny non-blocking editorial remark on `60/60` framing).

---

## 1. Primary-Source Verbatim, Sequel Audit (`#897`), & `CHARTER.md` L15 Scope Verification

- **Primary source verified verbatim (`tools/.arxiv_cache/eprint/0812.4848/`):**
  - `ltl_sat.tex`: published *LMCS* **5**(1:1):1–21 (Jan. 26, 2009) VoR (`\def\doi{5 (1:1) 2009}`, pages `1--21`), sections `title`, `intro`, `prelim`, `results` (`pspace`, `np`, `p`), `concl` — zero appendices.
  - `prelim.tex` (ll. 14–86, 220–221): exact LTL semantics on $S = (s, V, \xi)$ with $s = (s_i)_{i \in \mathbb{N}}$, $(S, s_i) \models \mathsf{G}\alpha \iff \forall k \ge i,\, (S, s_k) \models \alpha$, $\varphi \in \mathrm{SAT}(M, B) \iff \exists S, \exists s_i : (S, s_i) \models \varphi$ (equivalent to initial satisfiability at $s_0$ for past-free $M$, ll. 80–85), $\mathcal{L}_0 = [\{\oplus\}]$, $\mathcal{L} = [\{\oplus, 1\}]$. Matches `TARGET.md` and `PROOF.md` verbatim.
  - `intro.tex` Table 1 (l. 243) & `concl.tex` Table 3 (l. 25): both cells $\{\mathsf{G}\}$ and $\{\mathsf{G}, \mathsf{X}\}$ over $\mathcal{L}_0$ are explicitly marked `?` (open).
  - `tools/.arxiv_cache/eprint/2603.05055/main.tex` (Bezhanishvili–ten Cate–Ganguly–Meier, *Modal Fragments*, Mar 5, 2026, ll. 2231–2239 & 2316–2320): explicitly confirms `{\oplus} \preceq O \preceq {\oplus, \bot}` for LTL (`[Bauland2008:LTL]`) remained unknown/open as of March 2026.
- **Disjointness across all `60/60` affine LTL cells:**
  - Verified against `bauland-0812.4848-{ltl-sat-affine,ltl-gu-l0,pure-s-l0,ltl-u-l0}/TARGET.md`: all other `58` open cells either lie in the $\mathcal{L}$-row (`30` cells: `#158` + `#233`) or contain at least one of $\mathsf{F}, \mathsf{U}, \mathsf{S}$ in the $\mathcal{L}_0$-row (`28` cells: `4` in `#158`, `8` in `#234`, `12` in `pure-s-l0`, `4` in `ltl-u-l0`). The `2` cells $M \in \{\{\mathsf{G}\}, \{\mathsf{G}, \mathsf{X}\}\}$ over $\mathcal{L}_0$ are **100% disjoint** from all other cells.
- **`CHARTER.md` L15 compliance:** **FULL PASS.** Completely settles both exact open cells $\mathrm{SAT}(\{\mathsf{G}\}, B)$ and $\mathrm{SAT}(\{\mathsf{G}, \mathsf{X}\}, B)$ as $\mathsf{NP}$-complete for **every** finite basis $B$ with $[B] = \mathcal{L}_0$, with zero quantifier drift or unstated restrictions.

---

## 2. Line-by-Line Mathematical Soundness Audit (`PROOF.md`)

1. **Upper bounds (`PROOF.md` l. 15) — SOUND:**
   - $\mathrm{SAT}(\{\mathsf{G}\}, B) \in \mathsf{NP}$: verified verbatim against `0812.4848/pspace.tex` Lemma 3.1(2) (ll. 20–27, logspace Tseitin reduction to $\mathrm{SAT}(\{\mathsf{F}\}, \{\wedge, \vee, \neg\}) \in \mathsf{NP}$).
   - $\mathrm{SAT}(\{\mathsf{G}, \mathsf{X}\}, B) \subseteq \mathrm{SAT}(\{\mathsf{F}, \mathsf{G}, \mathsf{X}\}, \mathcal{L}) \in \mathsf{NP}$: verified verbatim against committed & audited Report `#158` (`targets/bauland-0812.4848-ltl-sat-affine/PROOF.md` Theorem 1.1, ll. 19–34).

2. **Monotonicity & Lemma 1 (Monotone Absorption, `PROOF.md` ll. 19–29) — SOUND:**
   - For any (not necessarily ultimately periodic) sequence $\beta : \mathbb{N} \to \{0, 1\}$, $\mathsf{G}\beta$ is monotone non-decreasing ($0^\omega$ or $0^a 1^\omega$), and $\mathsf{G}\alpha = \alpha$ for monotone non-decreasing $\alpha$.
   - Checked all 4 cases of $C \oplus \mathsf{G}(Q \oplus C)$, including the overlap $Q = C = 0^\omega$ (both branches yield $0^\omega$): when $Q = 0^a 1^\omega$ and $C = 0^b 1^\omega$, $(Q \oplus C)(t) = 0$ for all $t \ge \max(a, b)$, forcing $\mathsf{G}(Q \oplus C) \equiv 0^\omega$ and $C \oplus \mathsf{G}(Q \oplus C) = C$. Exact and valid on all infinite $\mathbb{N}$-traces.

3. **Lemma 2 (Linear $O(m)$ Pure-$\{\mathsf{G}, \oplus\}$ Conjunction, `PROOF.md` ll. 31–40) — SOUND:**
   - *Soundness:* If any $C_j \equiv 0^\omega$, then $Q_j = \mathsf{G}(Q_{j-1})$ is unconditionally monotone non-decreasing (even for completely arbitrary non-monotone, non-periodic $Q_{j-1}$!). Induction via Lemma 1 makes $Q_m$ monotone non-decreasing, so $\mathrm{Top} = Q_m \oplus \mathsf{G}(Q_m) \equiv 0^\omega$, contradicting $(S, s_0) \models \mathrm{Top}$.
   - *Completeness:* With all $C_j \equiv 1^\omega$ and $z_0 = 1\,0^\omega$, induction gives $Q_j = 1\,0^\omega$ for all $j \in \{-1, 0, \dots, m\}$, hence $\mathrm{Top} = 1\,0^\omega$ and $\mathrm{Top}(0) = 1$ (works for $m = 0$ as well).
   - *Linear literal tree size:* $\mathrm{size}(Q_{-1}) = 4$, $\mathrm{size}(Q_j) = \mathrm{size}(Q_{j-1}) + 2\,\mathrm{size}(C_j) + 3$, $\mathrm{size}(\mathrm{Top}) = 2\,\mathrm{size}(Q_m) + 2 \le (4c + 6)(m + 1) + 10$. Verified exact (previous `+9` typo on l. 35 confirmed fixed by `scout6b` `#966`).

4. **Reduction `3-SAT` $\le_m^p \mathrm{SAT}(\{\mathsf{G}\}, \{\oplus\})$ (`PROOF.md` ll. 42–61) — SOUND:**
   - *Size:* Each literal has size $\le 5$, each summand $\le 11$, inner sum $\le 35$, $C_j \le 36$, giving literal tree size $\le 150(m + 1) + 10 = O(m)$ (logspace/polytime computable; $m = 0$ outputs $x_1$; empty clause if present in generalized CNF maps to $\mathsf{G}(u \oplus u)$).
   - *Soundness ($\Leftarrow$):* Past-free shift invariance reduces $(S, s_q) \models \Phi_\psi$ to $(S', s_0) \models \Phi_\psi$. Lemma 2(1) yields $C_0 = \mathsf{G}(u) \not\equiv 0^\omega$ (so $\mathsf{G}(u) = 1$ on $[T_u, \infty)$) and $C_j \not\equiv 0^\omega$ for all $j \ge 1$. Because $\mathsf{G}(x_i)$ is monotone non-decreasing, every variable (even oscillating $x_i$) stabilizes to a well-defined $v_i \in \{0, 1\}$ on $[T_0, \infty)$ with $L(x_i) = v_i$ and $L(\neg x_i) = 1 - v_i$ on $[T_0, \infty)$. Any clause falsified by $v$ makes $L(\ell_{j, r}) \oplus a_{j, r}$ coincide with $a_{j, r}$ on $[T_0, \infty)$, so $\mathsf{G}(L(\ell_{j, r}) \oplus a_{j, r})$ coincides with $\mathsf{G}(a_{j, r})$ on $[T_0, \infty)$ (valid even with repeated literals in a clause, since each slot $r$ has its own $a_{j, r}$), cancelling $\sigma_j \equiv 0$ on $[T_0, \infty)$ and forcing $C_j = \mathsf{G}(\sigma_j) \equiv 0^\omega$ everywhere — contradiction.
   - *Completeness ($\Rightarrow$):* For $\alpha \models \psi$, setting $u \equiv 1^\omega$, $x_i \equiv \alpha(x_i)^\omega$, $a_{j, r^*} \equiv 1^\omega$ for one true literal $r^*$, $a_{j, r} \equiv 0^\omega$ (if false) or $(01)^\omega$ (if true) for $r \ne r^*$, and $z_0 = 1\,0^\omega$ yields a 3-state lasso ($p = 1, l = 2$) with $C_0 = \dots = C_m \equiv 1^\omega$ and $(S, s_0) \models \Phi_\psi$.

5. **Read-Once `XOR` Lemma for Arbitrary Finite $[B] = \mathcal{L}_0$ (`PROOF.md` l. 63) — SOUND:**
   - Every $f \in B \subseteq \mathcal{L}_0$ has the form $\bigoplus_{i \in S_f} y_i$ ($c_f = 0$). Since $[B] = \mathcal{L}_0 \not\subseteq \mathcal{I}_0$, some $h \in B$ has $|S_h| \ge 2$.
   - *Even $|S_h| \ge 2$:* $Z := h(v, \dots, v) \equiv 0^\omega$ for one shared dummy variable $v$; plugging $x, y$ into two distinct $p, q \in S_h$ and $Z$ into all remaining coordinates yields $g(x, y) \equiv x \oplus y$ strictly read-once in $x$ and $y$.
   - *All $|S_h| \ge 2$ odd:* Since $[B] = \mathcal{L}_0 \not\subseteq \mathcal{L}_0 \cap \mathcal{R}_1$, $B$ must contain a constant-$0$ function $c$ of some arity $k \ge 0$; setting $Z := c(v, \dots, v) \equiv 0^\omega$ (0-ary $c$ when $k = 0$) and plugging $x, y, Z$ into $h$ again yields strictly read-once $g(x, y) \equiv x \oplus y$.
   - Replacing every $\oplus$ in $\Phi_\psi$ by $g(\cdot, \cdot)$ multiplies literal tree size by at most a constant $C_B$, yielding $O_B(m)$ size.

---

## 3. Independent Mechanical Re-Verification

1. **Author verifier:** `.venv/bin/python -B -W error -u targets/bauland-0812.4848-pure-g-l0/verify.py` → exit `0`, **`ALL CHECKS PASSED (ZERO FLOATS)!`**, AST `floats: []`, `divs: []`.
2. **Independent checker verifier:** `.venv/bin/python -B -W error -u targets/bauland-0812.4848-pure-g-l0/notes/check-1-verify.py` → exit `0`, **`PASS`**, AST `floats: []`, `divs: []`.
3. **Auditor independent uninterpreted-function Z3 check:** Verified clause soundness over arbitrary (non-periodic!) uninterpreted functions $u, x_1, x_2, x_3, a_1, a_2, a_3 : \mathbb{Z} \to \mathrm{Bool}$ in Z3 (`G(u)` eventually true, `v = (0, 1, 0)` falsifying `(x_1 \lor \neg x_2 \lor x_3)` on $[T_0, \infty)$) → **`unsat`** (exit `0`).
4. **Polish verification (`#962` / `#966`):** Confirmed all 4 minor editorial notes from `check1b` were cleanly applied to `PROOF.md` and `TARGET.md`.

---

## 4. Minor Non-Blocking Editorial Remark

- **Status of sibling `ltl-u-l0` in `60/60` summary (`PROOF.md` l. 9, `TARGET.md` ll. 29–31):** `PROOF.md` l. 9 and `TARGET.md` ll. 29–31 note completion of `60/60 = 100%` together with sibling `bauland-0812.4848-ltl-u-l0`, which is currently `candidate` (not yet audited/reported). This is purely parenthetical context and does **not** affect Theorem 1, which independently claims and proves only the `2` disjoint cells $\{\mathsf{G}\}$ and $\{\mathsf{G}, \mathsf{X}\}$ over $\mathcal{L}_0$ (with the other `58` cells explicitly disclaimed in `TARGET.md` l. 48).

---

## 5. Gate 3 Handoff

- **Verdict:** **`PASS`** (0 blocking defects, 0 mathematical defects).
- Ready for independent Gate 3 novelty verification by `@watch3b` (independent of Gate 2 `watch2b` `#963`; carried gaps from `notes/novelty-gate2.md`: `6` OA-only `W237532749` citers, paywalled *FoSSaCS 2007* VoR, X/Twitter).

---

## 6. Lean 4 Statement-Fidelity & Trust-Hole Audit (`Lean #10`, `audit2b`)

- **Auditor:** `audit2b` (Pro Lean fidelity audit)
- **Date (UTC):** `2026-12-12T06:48:00Z`
- **File Audited:** `lean/OpenMath/Bauland2009PureGL0.lean` (`759` lines; imported in `lean/OpenMath.lean` line 7) + `notes/check-1-lean-report.md` (`#1062`).
- **Verdict:** **`PASS` (`Lean-checked`)** — 0 trust holes, 0 statement-fidelity gaps, strictly standard axioms.
- **Statement-Fidelity Audit (against `0812.4848v3/prelim.tex` L69–86 & `PROOF.md`):**
  - `GXorFormula V` (`var`, `xor`, `G`) contains strictly `G` and `⊕` (zero `F, X, U, S, 0, 1`), and `GXorFormula.IsSat` (`∃ ξ : ℕ → V → Bool, ∃ q : ℕ, holds ξ φ q`) matches `0812.4848v3` arbitrary infinite-trace semantics verbatim (no ultimate-periodicity assumption).
  - `monotone_absorption` (Lemma 1), `conjTop_sound` / `conjTop_complete` / `conjTop_treeSize_le` (Lemma 2), `encodeCNF3_sat_iff` (`ψ.IsSat ↔ (encodeCNF3 ψ).IsSat` for all `n : ℕ, ψ : CNF3 n`, Theorem 1 hardness), and `encodeCNF3_treeSize_le` (`≤ 150 * (ψ.length + 1) + 10`) match `PROOF.md` verbatim.
  - `readOnce_xor_of_clone_L0` proves existence of a strictly read-once `B`-term `g(x, y; v)` computing `Bool.xor x y` under the exact Post's-lattice generating conditions for `[B] = L_0` (`B ⊆ L_0`, `∃ h ∈ B, 2 ≤ |mask(h)|` [$B \not\subseteq \mathcal{I}_0$], and `∃ f ∈ B, Even |mask(f)|` [$B \not\subseteq \mathcal{L}_0 \cap \mathcal{R}_1$]). Together with `encodeCNF3_sat_iff` and `encodeCNF3_treeSize_le`, this formalizes the full mathematical hardness proof of Report `#237` end-to-end (note: the cited `NP` upper bound from Report `#158` / `0812.4848v3` Lemma 3.1(2) is not formalized in this file, and line 29 of the header doc-comment has a harmless stale reference to `encodeCNF3_arbitrary_L0_base` — zero impact on the proved theorems).
- **Independent Build, Trust-Hole Scan & `#print axioms`:**
  - `rg` scan for `\b(sorry|admit|axiom|native_decide|unsafe|implemented_by|extern|partial|opaque|bv_decide|sorryAx|set_option|macro|notation|elab|instance)\b`: **`0` matches**.
  - `lake --dir=lean build OpenMath.Bauland2009PureGL0`: **exit `0`** (`6371` jobs; zero errors, zero style lint warnings beyond standard Mathlib `module` notices).
  - `#print axioms` (`lake --dir=lean env lean --stdin`): strictly **`[propext, Classical.choice, Quot.sound]`** on `monotone_absorption`, `conjTop_sound`, `conjTop_treeSize_le`, `encodeCNF3_sat_iff`, `encodeCNF3_treeSize_le`, `readOnce_xor_of_clone_L0`, and **`[propext, Quot.sound]`** on `conjTop_complete`.

