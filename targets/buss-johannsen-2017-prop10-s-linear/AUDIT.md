# Blind Adversarial Audit (`audit-2`) — `buss-johannsen-2017-prop10-s-linear`

- **Auditor:** `audit-2` (Pro), strictly blind.
- **Files inspected:** `/home/antigravity/.gemini/jetski/brain/23919347bff721cf6388db9ffdd4e66e/scratch/linres.pdf` (Buss–Johannsen *JSAT* 10(1):23–35, 2016/2017, Def. 2, Def. 9, Prop. 10, Def. 11, Thm. 12, pp. 3–7 extracted directly via `pdftotext`), `TARGET.md`, `PROOF.md`, `notes/check-2-report.md`. Author scratch notes and author's `verify.py` were **not** read.
- **Independent verification rerun (`audit-2`):**
  `.venv/bin/python -B -W error -u targets/buss-johannsen-2017-prop10-s-linear/notes/check-2-verify.py`
  Exit code `0`, `PASS` (worked example, non-regular double-pivot + `Y ≠ ∅` Subcase 2B, 60 random refutations + 80 random non-empty derivations [51 w/ `Y ≠ ∅`], 30 equisatisfiability checks; all strict s-linear backarcs within exact cubic bounds).
- **Verdict:** **PASS** (0 blocking defects; 0 minor defects; complete, self-contained, Lean-4-ready affirmative resolution of Buss & Johannsen's 10-year-old Proposition 10 open problem matching the exact $O(n^3)$ exponent for strict s-linear resolution).

---

## 1. Statement & Primary Source Fidelity

- `TARGET.md` L19–25 matches `linres.pdf` pp. 6–7 (Definition 9, Proposition 10, and the following open-problem sentence) word-for-word: *"It is open whether Proposition 10 can be improved to give a polynomial size s-linear resolution refutation."*
- `PROOF.md` Definition of s-linear resolution (L16–20) matches Buss–Johannsen Definition 2 (p. 3) verbatim, and Theorem 1 satisfies the even stronger strict deletion condition $Q_{i+1} = Q_i \setminus \{p\} \subsetneq Q_i$ on every backarc.
- Scope is completely transparent (§6 L245–246): settles effective p-simulation on $\Gamma^{*y}$ (and its restriction-closure characterization in Corollary 1), while leaving open whether *plain* s-linear resolution (without $\Gamma^{*y}$) p-simulates linear or general resolution.

---

## 2. Mathematical Soundness Audit

- **Lemma 1 (Pruning & Modulo-$Y$ Unit-Subsumption Cleanup, `PROOF.md` L62–91):** **PASS.**
  - Verified complement availability ($\ell \in \mathrm{Lit}(\Gamma_0) \setminus Y_0 \implies \bar{\ell} \in \mathrm{Lit}(\Gamma_0)$), non-tautology of $E_k \cup Y_0$, preservation of invariants (i)–(ii) in Step 3, strict decrease of $n_0 + |\Gamma_0| \le 2n + 1$ on every non-terminating pass (termination in $\le 2n + 2$ passes), connected-binary-DAG leaf bound $|\Gamma_{P'}| \le n' + 1$ (from $2n' \ge \ell + n' - 1$), and width bound $|E \setminus Y| \le |X'| \le n'$.
- **Lemma 2 (Backward-Pruning Subsumed Chain, `PROOF.md` L94–122):** **PASS.**
  - Verified all four loop invariants (I1)–(I4) across Cases 1–3 (Choices A & B), explicitly checking Choice A when $C_a$ is a leaf: if $q \in C_a \cap U_{\mathrm{in}}$, Lemma 1(4) forces $C_a = D_q$ with $C_a \setminus Y = \{q\}$, which triggers Choice B; hence $q \notin U_{\mathrm{in}}$ in Choice A. Confirmed $C_{u_0} \cap U_{\mathrm{in}} = \emptyset \implies |C_{u_0} \setminus Y| \ge 2$, $p_t \notin Y$, $f_t < k$, and exact strict subsumption $M^{(t)}_{\mathrm{to}} = M^{(t)}_{\mathrm{from}} \setminus \{p_t\}$.
- **Lemma 3 (Self-Blocking-Free Peeling Lemma, `PROOF.md` L125–142):** **PASS.**
  - Verified the 6-line topological induction $C_v \cap T \neq \emptyset \implies C_v \cap \bar{T} \neq \emptyset$ (using $T \cap \bar{T} = \emptyset$ from non-tautology of $M_0$) and backward peeling + reversal yielding $(b_1, D_1), \dots, (b_s, D_s)$ with $D_t \cap \overline{\{b_1, \dots, b_t\} \cup Y} = \emptyset$.
- **Lemma 4 (Pure-Input Dual-Literal Pivot Pump, `PROOF.md` L145–192):** **PASS.**
  - Verified Phase 1 initialization/clearing, Phase 2 loop invariant $Q_{\mathrm{cur}} = ((B_t \cup Y_{\mathrm{act}}) \setminus \{a_{\mathrm{drop}}\}) \cup \{y\}$, skip rule, non-tautology of $R = S_{\mathrm{prev}} \cup D_t$, Subcase 2A ($E_t \subseteq D_t \setminus Y$, cleanly handling $a_{\mathrm{drop}} \in D_t$ when $C_{\mathrm{base}} \neq \bot$), Subcase 2B ($|D_t \setminus Y| \ge 2$ via Lemma 1(4) + Lemma 2(1), exact 3-step Dual-Literal Pivot Pump restoring $a_{\mathrm{drop}}, c_{\mathrm{keep}}$, and $+y$), Phase 3 finalization via $C_{\mathrm{final}} \in \{C_{\mathrm{base}}, C_{u_0}\}$, and exact step counts (including $n' = 1$ where $\max(n' + 1, 4) = 4 = n' + 3$).
- **Theorem 1 & Corollaries 1–2 (`PROOF.md` L195–232):** **PASS.**
  - Verified topological replay of the $r \le n'$ backarcs (both leaf input steps and derived strictly subsumed backarcs with $Y_{f_t} \subseteq Y_{\mathrm{cur}}$), total bounds $n^3 + 5n^2 + n + 1$ (refutations) and $2n^3 + 9n^2 + 4n + 1$ (arbitrary $C$), Corollary 1 via $\rho = \{y \mapsto \mathrm{True}\}$ ($\Gamma^{*y}\!\upharpoonright_\rho = \Gamma$), and Corollary 2 (equisatisfiable parameter-free strict effective p-simulation + separation from tree-like/regular resolution + non-weak-automatability via Pitassi–Santhanam 2010 & Atserias–Müller 2020).

---

## 3. Exact Scope — What Is and Is Not Established

- **Label:** `written proof, internally audited` (not peer-reviewed; verified by independent zero-float/zero-`Div` compiler + strict s-linear verifier across worked, non-regular, `Y ≠ ∅` Subcase 2B, and 140 random instances).
- **Established:** Complete affirmative settlement of Buss & Johannsen (*JSAT* 2016/2017, §2 p. 7 after Proposition 10): every $n$-inference general resolution derivation (including arbitrarily non-regular proofs) of $C$ from $\Gamma$ compiles in polynomial time into a strict s-linear resolution derivation of a subclause $C' \subseteq C$ from $\Gamma^{*y}$ with $O(n^3)$ inferences ($\le n^3 + 5n^2 + n + 1$ for refutations, $\le 2n^3 + 9n^2 + 4n + 1$ for arbitrary $C$), proving s-linear resolution strictly effectively p-simulates general resolution and establishing the exact s-linear analogue of Theorem 12 (restriction closure $\iff$ p-simulating general resolution).
- **Not established:**
  1. **Plain s-linear vs. linear / general resolution (without $\Gamma^{*y}$):** Equivalently (by Corollary 1), whether s-linear resolution is closed under restrictions remains open.
  2. **Sub-cubic inference count on $\Gamma^{*y}$:** Whether the $O(n^3)$ upper bound can be improved to $o(n^3)$ (e.g., $O(n^2)$) is not settled here.
