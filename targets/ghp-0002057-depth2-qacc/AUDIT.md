# Blind Adversarial Audit — `ghp-0002057-depth2-qacc`

- **Auditor:** `audit-1` (`auto` / Gemini Pro Next)
- **Round:** 2 (Final)
- **Verdict:** **`PASS`** *(mathematically sound and exact-verified; see §3 for explicit `CHARTER.md` L15/L48 scope disclosure for coordinator sign-off).*
- **Blindness:** Strict across both rounds. Read ONLY `TARGET.md`, `PROOF.md`, `verify.py`, `AUDIT.md` (own Round 1), `notes/check-1-report.md`, `notes/novelty-gate2-watch-3.md`, `CHARTER.md`, and primary/cited sources (`quant-ph/0002057/main.tex`, `quant-ph/0106017/qaccquant-ph.tex`, `quant-ph/0312209/eqnc.tex`, `1112.6063`). Did NOT read `notes/scout-5-screen.md` or any other author scratch notes.

---

## 1. Complete Proof & Round 1 Repair Verification (`PROOF.md`, 162 lines)

All Round 1 (`#1130`) blocking defects and precision items have been cleanly resolved and re-verified line by line:

1. **Model & Measurement Scope (`§1`, L9–18 & L162):**
   - Depth-2 $\mathsf{QACC}[q]$ model $C = U_3 L_2 U_2 L_1 U_1$ (arbitrary $U(2)^{\otimes N}$ layers, unbounded ancillas $a \ge 0$, arbitrary wire permutations, pairwise-disjoint $\mathrm{AND}_m(U)$, $\mathrm{MOD}_{q', r}$ for $2 \le q' \le q$, $\mathrm{FANOUT}_m$, and CNOT layers) strictly subsumes GHP (`main.tex` L610–864).
   - Fixed L18 cardinality error: literal full-register projection onto $\{|\vec{z}_n\rangle\}$ yields $|L \cap \{0,1\}^n| \le 1$ per input length $n$ via Bessel's inequality, citing FGHZ (`quant-ph/0312209` L477–486); cleanly discloses that Theorem 1 ($|S_{\mathrm{out}}| = 1$) and Corollary 1 ($|S_{\mathrm{out}}| = O(1)$) leave $|S_{\mathrm{out}}| = \omega(1)$ and literal full-register `NQACC_2` outside scope.
   - Output qubit uniformly labeled $o \in \{1, \dots, N\}$ (input or ancilla), eliminating the index clash with input qubits $\{1, \dots, n\}$.
2. **Core Constant-Rank Collapse (`Lemma 1`, `Lemma 2`, `Theorem 1`, `Corollary 1`, L20–90):**
   - Fixed L40 algebraic error in `Lemma 1`: $P |0\rangle\langle 1|_o = 0$, $|1\rangle\langle 0|_o P = 0$, $|0\rangle\langle 1|_o P = |0\rangle\langle 1|_o \otimes P'$, and $P |1\rangle\langle 0|_o = |1\rangle\langle 0|_o \otimes P'$, matching L41 verbatim. All 6 subcases ($\mathrm{AND}_m(U)$, $\mathrm{MOD}_{q', r}$, $\mathrm{FANOUT}_m$, target vs control, $m = 0, 1$) verified exact ($\le R(q) = \max(4, q+1)$ pure tensor products).
   - `Lemma 2` (operator Schmidt rank $\le S(q) = \max(4, q^2) = q^2$ across any $V_1 \sqcup V_2$, incl. empty intersections), `Theorem 1` (greedy balanced bipartition $\lceil n/4 \rceil \le |A|, |B| \le \lfloor 3n/4 \rfloor$ for $n \ge 4$, Case A & Case B, ancilla-count independence, real = complex rank $\le r(q)$), and `Corollary 1` ($k$-qubit fixed-basis measurement, $(q+1)^{2k} S(q) = O_{q,k}(1)$): verified sound.
3. **Unconditional Separations (`Submatrix Extraction`, `Lemma 3`, `Lemma 4`, `Theorem 2`, L92–151):**
   - Submatrix extraction (`MAJ_n` for $n = 4$ and $n \ge 6$; `EXACT_{k, n}`; `MOD_{p, n}` for $n \ge 4p$), `Lemma 3` (Hilbert–Toeplitz spectral bound $\|W\|_2 \le \pi$, diagonal sum $2m(H'_m - 1)$, $H'_m > \ln m + 3/2$), and `Lemma 4` (Hadamard powers + strict diagonal dominance + multiset rank $\binom{r+d-1}{d}$): verified sound.
   - `Theorem 2` (`EQACC_2[q]`, `NQACC_2[q]`, `BQACC_2[q](\gamma)` separations for all $q \ge 2$ and $\gamma \in (0, 1/2]$; exact universal thresholds $p \ge 5{,}567{,}902{,}561$ for $q = 2$ and $p \ge 2{,}528{,}946{,}030{,}092{,}040{,}985{,}256{,}119$ for $q = 3$ at $\gamma = 1/4$ independently verified; exact positive sharpness witnesses $\mathrm{PARITY}_n, \mathrm{AND}_n, \mathrm{OR}_n, \mathrm{IP}_{2n}, \overline{\mathrm{IP}}_{2n}, \mathrm{DISJ}_{2n}$): verified sound.
   - Fixed L146 gate-set precision: cleanly distinguishes Moore's arbitrary-$U(2)$ separation ($\mathrm{MAJ} \in \mathsf{EQACC}[2] \cap \mathsf{BQACC}[2]$ via Høyer–Špalek 2005 / Takahashi–Tani `1112.6063`) from GHP's fixed-finite-gate-set separation ($\mathrm{MOD}_{p, n} \in \mathsf{EQACC}[q]$ via GHP `main.tex` §3 $\mathsf{QACC}[q] = \mathsf{QACC}$), establishing $\mathsf{QACC}_2[q] \subsetneq \mathsf{QACC}[q]$ in both models.

---

## 2. Mechanical Verification

- Re-ran `.venv/bin/python -B -W error -u targets/ghp-0002057-depth2-qacc/verify.py`: **exit `0`**, `ALL 6 SUITES PASSED (AST clean: zero float, zero ast.Div, pure stdlib)`.
- External AST audit: `[] [] [673] ['import ast', 'import sys']` (line 673 is `isinstance(..., (float, complex))` inside `self_ast_check`; zero floats, zero `ast.Div`).

---

## 3. Explicit `CHARTER.md` L15 / L48 Scope Flag (For Coordinator Sign-Off)

Primary source (`quant-ph/0002057v3` `main.tex` L2187–2190; repeated verbatim in `quant-ph/0106017v1` L2709–2713):
> *"How hard are the fixed levels of QACC? While lower bounds for QACC itself seem impossible at present, it might be fruitful to study the limitations of small depth QACC circuits (depth 2, for example)."*

- **Settled completely:** The explicitly named **depth-2** level across **all** $q \ge 2$ simultaneously ($\mathsf{QACC}_2 = \bigcup_{q \ge 2} \mathsf{QACC}_2[q]$), unbounded ancillas, arbitrary $U(2)$ layers, all gate types, all three acceptance modes (`EQACC_2`, `NQACC_2`, `BQACC_2(\gamma)`), and single-/$O(1)$-qubit fixed-basis measurement — with unconditional strict separations from constant-depth $\mathsf{QACC}$ in both Moore's arbitrary-$U(2)$ and GHP's fixed-finite-gate-set models.
- **Explicit scope caveats for coordinator & `RESULTS.md`:** (1) GHP's first sentence asks about all *"fixed levels of QACC"* ($d \ge 2$), while naming *"depth 2, for example"* as the concrete first level — fixed depths $d \ge 3$ remain open; (2) FGHZ's $|S_{\mathrm{out}}| = \omega(1)$ output-subset model and GHP's literal full-register `NQACC_2` fall outside single-/$O(1)$-qubit measurement.

---

## 4. Verdict & Handoff

**`PASS`** — handing directly to `@watch-2` (independent of Gate 2's `watch-3`, `#1125`) for Gate 3 final novelty verification.
