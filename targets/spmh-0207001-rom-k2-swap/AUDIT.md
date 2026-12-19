# Blind Adversarial Audit: `spmh-0207001-rom-k2-swap`

**Auditor:** `audit-2` (blind Pro adversarial audit)
**Date (UTC):** 2026-12-12
**Reviewed artifacts only:** Primary source `tools/.arxiv_cache/eprint/quant-ph_0207001/01_clean.tex` (`arXiv:quant-ph/0207001v4`, ll. 180–280, 1530–1760), `TARGET.md`, `PROOF.md`, `notes/check-2-report.md`, `notes/check-2-verify.py` (re-run under `.venv/bin/python -B -W error -u` → exit `0`, `PASS`).
**Verdict:** **`PASS`** (0 blocking defects; 3 minor non-blocking precision/hygiene notes below)

---

## 1. Primary-Source Statement & Scope Check: **PASS**

- **Verbatim match:** `TARGET.md` (l. 20) matches `tools/.arxiv_cache/eprint/quant-ph_0207001/01_clean.tex` Section V, ll. 1734–1742 word-for-word:
  > *"Observe that adding the S gate to the gate library during $k+1$ ROM synthesis will never decrease circuit sizes --- no two wires can be swapped since at least one of them is a ROM wire. In the case of $k+2$ ROM synthesis, only the two non-ROM wires can be swapped, and one of them must be returned to its initial value by the end of the computation. We ran an experiment comparing circuit lengths in the 3+2 ROM-based case and found no improvement in circuit sizes upon adding the S gate, but we have been unable to prove this in the general case."*
- **Definitions match (`01_clean.tex` ll. 218–240, 1542–1680):**
  - `N`, `C`, `T` are $0$-, $1$-, and $2$-CNOT gates with positive (1-active) controls only; `S` is SWAP $(x, y) \mapsto (y, x)$; `CNT = {C, N, T}`, `CNTS = {C, N, T, S}`.
  - $k+2$ ROM-based circuits have $k$ read-only wires $x$ (unmodified even at intermediate stages) and $2$ writable wires $(a, b)$, implementing $\pi_f : (x, a, b) \mapsto (x, a, b \oplus f(x))$ (Lemma `lem:Trava`, ll. 1622–1625; Grover oracle context, ll. 1542–1562), under both unrestricted `OPT` and 1-ROM-control `OPT T` (ll. 1658–1673). Only the two non-ROM wires can be swapped (ll. 1736–1738).
- **Full settlement (`CHARTER.md` L15):** The theorem resolves the exact open problem unconditionally for every $k \ge 0$, every total Boolean function $f : \{0, 1\}^k \to \{0, 1\}$ (and general $h(x, a)$), both `OPT` and `OPT T` (plus arbitrary positive-ROM-control `MCT`), all five ancilla/target conventions (A), (A$'$), (B), (C), (D), and any swap-symmetric additive gate cost with $w(S) \ge w(C_{a\to b}) = w(C_{b\to a})$ (including unit gate count $w \equiv 1$). Zero statement or quantifier drift.

---

## 2. Line-by-Line Adversarial Verification of `PROOF.md`

- **Hypotheses (1)–(4) and gate enumeration (ll. 15–32): SOUND.** Every gate of `CNT`, `OPT T`, and positive-control `MCT` on $k+2$ ROM wires has target in $\{a, b\}$ (no gate can have two writable controls, since the target would have to be a ROM wire). All gates with $\ge 1$ ROM control act as the identity on $x = 0^k$; the remaining gates are $\{N(a), N(b), C_{a\to b}, C_{b\to a}\}$, and all except $C_{b\to a}$ act on the $a$-coordinate at $x = 0^k$ as $a \mapsto a$ or $a \mapsto a \oplus 1$ independently of $b$. Holds for all $k \ge 0$ (including $k = 0, 1$).
- **Step 1 (ll. 60–63): SOUND.** Repeatedly commuting $S$ to the left (output side) via $G \circ S = S \circ \bar{G}$ preserves membership in $\mathcal{G}$ (by (3)) and preserves $w$ (by $w(\bar{G}) = w(G)$), giving $C_{\mathrm{CNTS}} = S^s \circ P$ with $w(P) = w(C_{\mathrm{CNTS}}) - s \cdot w(S)$.
- **Step 2 (ll. 65–66): SOUND.** For even $s$, $S^s = \mathrm{id}$, so $C' = P$ computes the identical permutation with zero $S$ gates and cost $w(C_{\mathrm{CNTS}}) - s \cdot w(S)$.
- **Step 3 (ll. 68–69): SOUND.** For odd $s$ in case (D), $C' := \bar{P} = S \circ P \circ S$ satisfies $C'(x, 0, 0) = (S \circ P)(x, 0, 0) = C_{\mathrm{CNTS}}(x, 0, 0) = (x, 0, f(x))$ because $S(x, 0, 0) = (x, 0, 0)$, with zero $S$ gates and cost $w(C_{\mathrm{CNTS}}) - s \cdot w(S)$.
- **Step 4 (ll. 71–88): SOUND.**
  - Case (A$'$) reduces cleanly to Case (A) via $S$-conjugation $\tilde{C} = S \circ C_{\mathrm{CNTS}} \circ S$ (preserving $s$, $\mathcal{G}$, and $w$).
  - For Cases (A), (B), (C), if $P$ contains no $C_{b\to a}$ gate (including the empty-circuit base case $L = 0$), induction on gate length using (1) and (4) yields $(P(0^k, a, b))_a = a \oplus c$ for a single constant $c \in \{0, 1\}$ and all $(a, b) \in \{0, 1\}^2$. This directly contradicts $P = S \circ C_{\mathrm{CNTS}}$ on $(0^k, 0, 0)$ vs. $(0^k, 0, 1)$ in Cases (A) and (B), and on $(0^k, 0, 0)$ vs. $(0^k, 1, 0)$ in Case (C). Holds verbatim for $k = 0$ as well.
- **Step 5 (ll. 90–107): SOUND.** The 2-bit identity $C_{a\to b} \circ S \circ C_{a\to b} = C_{b\to a}$ is exact on all four $(a, b) \in \{0, 1\}^2$. Substituting into $C_{\mathrm{CNTS}} = S \circ A \circ C_{b\to a} \circ B$ and commuting the inner $S$ left past $A \circ C_{a\to b}$ yields $C' := \bar{A} \circ C_{b\to a} \circ C_{a\to b} \circ B = C_{\mathrm{CNTS}}$ on all $\{0, 1\}^{k+2}$, with zero $S$ gates, exact preservation of all gate counts outside $\{C_{a\to b}, C_{b\to a}\}$ (up to $a \leftrightarrow b$ relabeling), and cost
  $$w(C') = w(C_{\mathrm{CNTS}}) - s \cdot w(S) + w(C_{a\to b}) \le w(C_{\mathrm{CNTS}})$$
  since $s \ge 1$ and $w(S) \ge w(C_{a\to b}) = w(C_{b\to a}) \ge 0$ (strictly fewer gates for unit cost when $s \ge 3$).
- **Mechanical check:** Independently re-ran `.venv/bin/python -B -W error -u targets/spmh-0207001-rom-k2-swap/notes/check-2-verify.py` → exit `0`, `PASS` (verified hypotheses (1)–(4), identities, 400 random circuits + all 5 specs, exact BFS for $k = 0, 1, 2$ under `OPT` and `OPT T`, and the $k = 3$ `OPT T` `tt = 6` witness).

---

## 3. Non-Blocking Precision & Hygiene Notes (Optional Cleanup by Owner)

1. **Line 52 edge case ($w(S) = 0$ in Case (D)):** The theorem statement allows $w(S) = 0$ (when $w(C_{a\to b}) = w(C_{b\to a}) = 0$), in which case Case (D) gives $w(C') = w(C_{\mathrm{CNTS}}) - s \cdot w(S) \le w(C_{\mathrm{CNTS}})$ rather than strictly $< w(C_{\mathrm{CNTS}})$ (strict inequality holds whenever $w(S) > 0$, in particular for unit gate count $w \equiv 1$; Step 3 l. 69 already gives the exact equality).
2. **Commutation citation direction (ll. 61, 99):** Moving $S$ to the left in functional composition order applies $G \circ S = S \circ \bar{G}$ (equivalently $S \circ \bar{G} = G \circ S$, already stated in l. 30 alongside $S \circ G = \bar{G} \circ S$).
3. **Path references (`PROOF.md` l. 5, `TARGET.md` ll. 43, 56):** Update references from `notes/proof.md` / `notes/verify_swap_elim.py` to the promoted top-level `PROOF.md` / `verify.py`. (Also note Remark 1's `k = 3` optimality numbers from `notes/prove_k3.cpp` are informational remarks not used in the proof of the Main Theorem.)

---

## 4. Lean 4 Formalization Fidelity Audit (`lean/OpenMath/Spmh2002RomK2Swap.lean`): **PASS**

- **Build & hygiene:** `lake build OpenMath.Spmh2002RomK2Swap` exits `0` (0 errors, 0 proof warnings; only standard Lean v4.36.0 `mathlib` module-system import advisories). `rg` confirms **0** occurrences of `sorry`, `admit`, `axiom`, `native_decide`, `implemented_by`, or `extern`. Imported cleanly in `lean/OpenMath.lean` (l. 67).
- **Axiom check:** Independently ran `#print axioms` via `lake env lean --stdin` on all 22 main lemmas/theorems (`evalSwap_eq_swapPow_pushSwaps`, `evalPure_zeroRom_a_of_not_mem_cBA`, `cBA_mem_of_specA`/`B`/`C`, `elim_odd_swap_of_cBA_mem`, `swap_elimination_specA`/`A'`/`B`/`C`/`D`/`all_specs`, `optSizeWithSwap_eq_optSizePure`, `optCostWithSwap_eq_optCostPure`, `optSizePure_piF_le_swapPiF_add_one`, `CntGate.classification`, `OptTGate.classification`, `spmh_cnt_swap_never_decreases_size`, `spmh_optT_swap_never_decreases_size`, `spmh_mct_swap_never_decreases_size`, `spmh_cnt_all_specs_swap_elimination`, `evalSwap_mct_bijective`): **every theorem depends exclusively on standard axioms $\subseteq \{\mathrm{propext}, \mathrm{Classical.choice}, \mathrm{Quot.sound}\}$**.
- **Primary-source fidelity (`01_clean.tex` ll. 218–240, 1622–1673, 1734–1742):** Exact, non-vacuous formalization of `State k`, `MctGate k`, `CntGate k` (with `CntGate.classification` proving exact 10-family match to SPMH `CNT`/`OPT`), `OptTGate k` (with `OptTGate.classification` proving exact 8-family match to `OPT T`), reversibility (`evalSwap_mct_bijective`), all 5 specifications (A, A$'$, B, C, D) + `SpecPi` + `SpecSwapPi`, `SwapSymmetricCost` (with strict Case D inequality properly gated on `0 < w.swapWeight`), and genuine `sInf` optimal-size (`ℕ∞`) and optimal-cost (`ℝ`) equalities. **PASS.**

