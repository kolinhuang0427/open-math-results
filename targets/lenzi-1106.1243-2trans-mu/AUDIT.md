# Adversarial Blind Audit — `lenzi-1106.1243-2trans-mu` (Pass 2: `PASS`)

- **Auditor:** `audit-4` (strictly blind Pro audit; read only `TARGET.md`, `PROOF.md`, `verify.py`, and the primary-source paper)
- **Target:** `targets/lenzi-1106.1243-2trans-mu/`
- **Primary Source:** G. Lenzi, *"On $P$-transitive graphs and applications"*, *GandALF 2011*, *EPTCS* **54**, pp. 222–236 (`arXiv:1106.1243`, `doi:10.4204/EPTCS.54.16`)
- **Claimed Verdict:** `settled` (both open questions for $2$-transitive graphs resolved, plus Bonus Theorem 3)
- **Pass-1 Verdict:** `NEEDS_FIX` (caught blocking priority-$0$ $\nu$-fixpoint clobbering by $(d, 1)$-hub spine in Theorem 2 Claim D via counterexample $\phi = \nu X.\ \langle\ \rangle(\neg P \wedge \langle\ \rangle X)$)
- **Pass-2 Verdict:** **`PASS`** (all Pass-1 items cleanly fixed and verified; Theorems 1, 2, and Bonus Theorem 3 are completely sound)

---

## 1. Primary-Source Verification

Checked against the published *EPTCS* 54 / `arXiv:1106.1243` PDF (15 pages, pp. 222–236):

- **Bibliographic metadata:** Exact match (Giacomo Lenzi, *GandALF 2011*, *EPTCS* 54, pp. 222–236, `doi:10.4204/EPTCS.54.16`, CC-BY).
- **Verbatim open questions (p. 223 §1, and p. 225 §3.3):**
  > *"First, the analogue of de Jongh-Sambin Theorem is false for wellfounded $P$-transitive graphs: on these graphs, the $\mu$-calculus does not collapse to modal logic. Hence the same happens for $3$-transitive graphs, in contrast with wellfounded transitive graphs (the case of $2$-transitive graphs is open). Second, we show the infinity of the fixpoint hierarchy over $P$-transitive graphs, hence over $3$-transitive graphs: this is again in contrast with transitive graphs, where the hierarchy collapses to alternation $2$ (and again we do not know what happens for $2$-transitive graphs)."*
  Matches `TARGET.md` word-for-word.
- **Definitions (§2–§3, pp. 224–225):** $k$-transitivity ($R^{k+1} \subseteq \bigcup_{i \le k} R^i$), wellfoundedness (no infinite forward path), modal depth $md(\alpha)$, and Niwiński alternation hierarchy $\Sigma_n, \Pi_n, \Delta_n$ all match Lenzi (2011).

---

## 2. Pass-2 Verification of All Fixes

All three Pass-1 requirements from Section 5 of the Pass-1 audit were inspected line-by-line across `PROOF.md`, `TARGET.md`, and `verify.py`:

1. **Theorem 2 Claim C / Claim D `+2` priority shift (`PROOF.md` lines 71–162, `TARGET.md` line 23) — VERIFIED AIRTIGHT:**
   - Bound variable priorities for any closed $\phi \in \mathcal{C}_k$ ($k \ge 2$, where $\mathcal{C}_r = \Sigma_r$ for even $r$ and $\Pi_r$ for odd $r$) satisfy $\mathrm{prio}(X) \in \{0, \dots, k - 1\}$ (proven by induction on $\Sigma_r, \Pi_r$ including capture-avoiding composition), so the $+2$-shifted priorities satisfy
     $$\mathrm{prio}'(X) := \mathrm{prio}(X) + 2 \in \{2, 3, \dots, k + 1\} \subseteq \{0, 1, \dots, k + 1\},$$
     preserving parity ($\mathrm{prio}'(X)$ even iff $\sigma_X = \nu$, odd iff $\sigma_X = \mu$).
   - Every non-fixpoint node in $G_\phi(T) \in M_{k+2}$ — including $(c, 0)$-nodes/spines/sinks and $(d, 1)$-hub spines/sinks — carries priority $\in \{0, 1\} < 2 \le \mathrm{prio}'(X)$.
   - The 4-case equivalence proof (`(i)` literal sinks, `(ii)` padding sinks, `(iii)` unexited hub spines, `(iv)` plays avoiding all sinks and exiting every hub spine) is complete and airtight: any play in case `(iv)` must unfold a variable-to-fixpoint edge infinitely often (all other rules strictly decrease subformula size), and by the Remark its maximum priority seen infinitely often is **exactly** $\mathrm{prio}'(X) \ge 2$ for the unique outermost infinitely-visited binder $X$.
   - The contraction induction $I(T, w, \psi) =_m I(T', w, \psi)$ for $m \le K - |w| + 1$ (with $|h| = 0$ and $n(v) = b(v) + 1 \ge |v| + 2$) and the depth-$0$ guard $\phi_0 = \phi \wedge (P \vee \neg P)$ establish $d(G_\phi(T), G_\phi(T')) \le \frac{1}{2} d(T, T')$ on the complete metric space $M_{k+2}$.
   - Banach fixpoint $T_0 = G_\phi(T_0) \in M_{k+2}$ yields $T_0', \varepsilon \models \neg W_{k+2}^P \leftrightarrow W_{k+2}^P$, contradiction. Thus for every $k \ge 2$, $\neg W_{k+2}^P \in \overline{\mathcal{C}}_{k+2}$ is not equivalent over $2$-transitive graphs to any formula in $\mathcal{C}_k$. For every finite level $m \ge 0$, taking $k = \max(2, m + 1)$ gives $\Sigma_m \cup \Pi_m \subseteq \mathcal{C}_k$, proving non-collapse to every finite level (infinite fixpoint hierarchy over $2$-transitive graphs). Both `PROOF.md` and `TARGET.md` transparently note that this $+2$-shift proves non-collapse to all finite levels via $\overline{\mathcal{C}}_{k+2} \setminus \mathcal{C}_k \neq \emptyset$ without separately claiming single-level $\Sigma_k \neq \Pi_k$.
2. **Theorem 1 and Bonus Theorem 3 — VERIFIED AIRTIGHT:**
   - Theorem 1's $(3d+1)$-vertex acyclic $2$-transitive model $M_d$ ($d \ge 2$) cleanly separates $\phi = \mu X.\ (Q \vee (P \wedge \langle\ \rangle X))$ at $u_d$ vs. $v_d$ with $M_d, u_k \leftrightarroweq_{k-1} M_d, v_k$.
   - Bonus Theorem 3 now states the inductive invariant cleanly for $\rho : \mathrm{Var} \to 2^{V \cup \{h\}}$ with $\rho|_V(X) := \rho(X) \cap V$.
3. **Patched `verify.py` parity-game regression tests — VERIFIED:**
   - `verify_parity_semantics()` checks directly on `build_contraction_trunc` that for $\phi_1 = \nu X.\ \langle\ \rangle(\neg P \wedge \langle\ \rangle X)$, `nu X` sits at `'0'` with `('c', 0)` (`shift=0`) vs `('c', 2)` (`shift=2`) while $z_1$ sits at `'001011'` with `('d', 1)`.
   - Exact Zielonka parity-game solver confirms `shift=0` fails on $\phi_1$ and `shift=2` agrees with exact $\mu$-calculus evaluation across all 5 test formulas ($\phi_1 \dots \phi_5$, including duals and a $\Pi_2$ formula forced through the hub spine).

---

## 3. Verification Runs (Pass 2)

1. **Target verifier:**
   - Command: `.venv/bin/python -B -W error -u targets/lenzi-1106.1243-2trans-mu/verify.py`
   - Result: **`EXIT=0`**, output:
     ```text
     OK: lenzi-1106.1243-2trans-mu verified (zero floats, zero divisions)
       Theorem 1: M_d checked for d=2..12 (acyclic, 2-transitive, sat={u0..ud}, u_k ~_{k-1} v_k)
       Theorem 3: hub G' checked on 8 diverse graphs x 5 mu-formulas (Sigma_1..Sigma_3)
       Theorem 2: prio(X)/prio'(X)=prio(X)+2 on 7 cases, n(v) on 511 nodes, contraction j=0..4, Zielonka parity semantics (5 formulas, shift=0 bug caught & shift=2 fixed)
     ```
2. **Independent AST purity check** on patched `verify.py`: zero `float`, `complex`, `ast.Div`, or `ast.FloorDiv` nodes (`AST_CLEAN_LENZI`).
3. **Independent zero-shared-code checks** (Pass-1 `/tmp/audit4_lenzi_independent.py`): independently verified Theorem 1 ($d = 2..10$), Claim D's `shift=0` failure and `shift=2` fix via independent Zielonka parity-game solver.

---

## 4. Final Verdict

**`PASS`** — Ready for Gate 3 novelty check (`watch-3`).
