# Check-2 Verification Report: `anderson-1409.8320-transversal-hierarchy`

- **Checker:** `check-2` (`gemini-flash-next`)
- **Timestamp:** `2026-12-19T19:31Z`
- **Overall Verdict:** **PASS** (exact primary-source & `CHARTER.md` L15 match; complete independent exact-integer + SNF verification including all `2,097,152` `CCZ^{\otimes 35}` triples passes; author `verify.py` passes with `-W error`; 2 minor non-blocking base-case slips in Lemma 3 prose noted below for audit).

---

## 1. Primary-Source & `CHARTER.md` L15 Verification

Extracted `tools/.arxiv_cache/eprint/1409.8320.src` (`main.tex` + `Qcircuit.tex`) and verified verbatim against `TARGET.md` and `PROOF.md` (without reading `verify.py`):

1. **`main.tex` L1082 (§6 Conclusion):** Verbatim match — *"In fact, in both the single and two-qubit case, the logical gates that can be implemented by transversal diagonal gate application must belong to the Clifford hierarchy, and moreover, both the single and two-qubit gates that can be implemented for a given code must reside at the same level of the hierarchy. **We conjecture that this is true for all multi-qubit gates.**"*
2. **`main.tex` L866–884 (Theorem `thm:multiq`, §5):** Matches `TARGET.md` L26 and `PROOF.md` L16–17 ($Z_L(1/2^k)$ via $Z(1/2^k)^{\otimes n}$, failing $Z_L(1/2^{k+1}) \implies \theta_{01}=a/2^k, \theta_{10}=b/2^k, \theta_{11}=a/2^k+b/2^k+c/2^{k-1}$, and $U_L \in \mathcal{C}_2^{(k+1)}$). For $m = 3$ ($k = 1$), $\mathcal{Q}_3$ satisfies all hypotheses: nontrivial error-detecting ($d = 3$, strictly non-degenerate) $[[35, 1, 3]]$ CSS qubit stabilizer code, $S^{\otimes 35} = S_L^\dagger$ (and $Z(-1/2)^{\otimes 35} = S_L$), $T^{\otimes 35}$ fails, identical codeblocks $\mathcal{Q}_3^{\otimes 3}$, and strongly transversal $\mathrm{CCZ}^{\otimes 35} = \mathrm{CCZ}_L \in \mathcal{C}_3^{(3)} \setminus \mathcal{C}_3^{(2)}$.
3. **Note on `main.tex` L1076 & Appendix A (`app:rational`):** `1409.8320` extends its 1- and 2-qubit restrictions to non-identical physical diagonal gates (via decompression). `PROOF.md` Part 4 settles this stronger interpretation on $\mathcal{Q}_3$ as well (arbitrary real non-identical 1q $Z$-diagonal, 2q $Z$-diagonal, and 1q $X$-diagonal physical gates are forced into the Clifford group $\mathcal{C}^{(2)}$).
4. **`CHARTER.md` L15:** **PASS.** Complete exact refutation of the universal conjecture via an explicit strictly non-degenerate `[[35, 1, 3]]` CSS counterexample (even for non-identical real angles) plus an infinite family `[[2^{2m-1}+2^{m-1}-1, 1, 3]]` ($m \ge 3$) exhibiting unbounded Clifford-hierarchy gap $m - 2 \to \infty$.

---

## 2. Independent Zero-Float Verification

Script written purely from `PROOF.md` (without reading `verify.py`):
`/Users/kolin/.gemini/antigravity/brain/ee5b971c-dce2-45ce-b284-81c6dd79bd07/scratch/check2_anderson.py`
Arithmetic: exact Python `int` + `sympy` exact `ZZ` Smith Normal Form (zero floats, zero complex numbers).

Command: `.venv/bin/python -B -W error -u /Users/kolin/.gemini/antigravity/brain/ee5b971c-dce2-45ce-b284-81c6dd79bd07/scratch/check2_anderson.py` → exit `0`, `ALL CHECKS PASS`:

- **`Q_3, Q_4, Q_5` (`Lemma 1` & `Lemma 2`):**
  - `Q_3 = [[35, 1, 3]]`: $\dim C_X = 6$, exact spectrum $\{0:1, 16:35, 20:28\}$, $C_X \subseteq C_X^\perp$, $\mathbf{1} \in C_X^\perp \setminus C_X$, $d_X = 15$, exhaustive check of all weights $1, 2$ confirming no weight-$1$ or $2$ word in $C_X^\perp$, explicit weight-$3$ odd word $(e_0, e_2, e_0+e_2) \in C_X^\perp \setminus C_Z$ ($d_Z = 3$, strict non-degeneracy since all nonzero words in $C_X, C_Z$ have even weight $\ge 4$); 1q/2q max strongly transversal level $= 2$; all $1..3$-fold generator multiset overlaps even.
  - `Q_4 = [[135, 1, 3]]`: exact spectrum $\{0:1, 64:135, 72:120\}$, $d_X = 63$, $d_Z = 3$, strictly non-degenerate, 1q/2q max strongly transversal level $= 3$, all $1..5$-fold generator multiset overlaps even.
  - `Q_5 = [[527, 1, 3]]`: exact spectrum $\{0:1, 256:527, 272:496\}$ directly counted over $\mathbb{F}_2^{10}$.
- **`Q_3` exhaustive gate checks:**
  - $S^{\otimes 35} = S_L^\dagger$, $Z(-1/2)^{\otimes 35} = S_L$, $T^{\otimes 35}$ fails;
  - $\mathrm{CZ}^{\otimes 35} = \mathrm{CZ}_L$, $\mathrm{CS}^{\otimes 35}$ fails;
  - $\mathrm{CCZ}^{\otimes 35} = \mathrm{CCZ}_L$ verified exhaustively on **all $8 \times 64^3 = 2{,}097{,}152$ computational-basis triples** in the codespace of $\mathcal{Q}_3^{\otimes 3}$.
- **Independent exact-`ZZ` Smith Normal Form certificates (non-identical arbitrary real angles on `Q_3`):**
  - `M_all,1` (`63 x 35`, all nonzero words of $C_X(3)$): SNF diagonal `{1: 6, 2: 14, 4: 15}` $\implies$ exact lattice exponent $d_1 = 4 \implies \theta_j \in \frac{1}{2}\mathbb{Z}$ for all $j \in [35]$.
  - `M_sub,2` (`138 x 35` subset of the `2016` unique nonzero pairwise ANDs $c_1 \wedge c_2$ with $c_1, c_2 \in C_X(3)$): SNF diagonal `{1: 20, 2: 15}` $\implies$ exact lattice exponent $d_2 = 2 \implies \delta_j \in \mathbb{Z}$ for all $j \in [35]$.
  - `M_X` (`120 x 35` subset of the `840` weight-$4$ words of $C_Z(3)$): SNF diagonal `{1: 28, 2: 6, 4: 1}` $\implies$ exact lattice exponent $d_X = 4 \implies \theta_j \in \frac{1}{2}\mathbb{Z}$ for all $j \in [35]$ ($X$-diagonal basis).
  - (In each case, $U M V = S = \mathrm{diag}(d_1,\dots,d_n,0\dots)$ with $U \in \mathrm{GL}_r(\mathbb{Z}), V \in \mathrm{GL}_n(\mathbb{Z})$ gives integer matrix $W = V (d_n S^+) U$ with $W M = d_n I_n$, so $M\theta \in 2\mathbb{Z}^r \implies d_n \theta \in 2\mathbb{Z}^n$ for arbitrary $\theta \in \mathbb{R}^n$.)
- **`Lemma 3` exact mod-2 phase-vector checks:** Verified $(\mathrm{C}^{t-1} Z) X_j (\mathrm{C}^{t-1} Z)^\dagger = X_j \cdot \mathrm{C}^{t-2} Z_{[t]\setminus\{j\}}$ for $t = 1..5$ and $Z(1/2^k) X Z(-1/2^k) = e^{-i\pi/2^k} Z(1/2^{k-1}) X$ for $k = 1..6$.

## 3. Author `verify.py` Re-Run

Command: `.venv/bin/python -B -W error -u targets/anderson-1409.8320-transversal-hierarchy/verify.py`
Exit code: `0` — printed `[1]`–`[4]` `PASS` and `ALL CHECKS PASSED (ZERO FLOATS)`.

---

## 4. Minor Non-Blocking Prose Notes (Lemma 3 Base Case, for Auditor)

1. **`PROOF.md` L78 (Lemma 3 induction base case):** States *"for any $r \ge 0$, the diagonal gates $\mathcal{D}_t^{(r)} := \mathcal{C}_t^{(r)} \cap \mathrm{Diag}(2^t)$ form a group and $\mathcal{C}_t^{(r)}$ is closed under multiplication by $\mathcal{P}_t$. Indeed, this is immediate for $r = 0, 1$."* Literally, $\mathcal{C}_t^{(0)} = \{e^{i\phi} I\}$ is *normalized* by $\mathcal{P}_t$, **not** closed under left multiplication by $\mathcal{P}_t$; left-closure holds for all $r \ge 1$ (base $r = 1$: $\mathcal{C}_t^{(1)} = \mathcal{P}_t$), which suffices for the $r \ge 2$ induction.
2. **`PROOF.md` L84 (Lemma 3 converse at $t = 2$):** Writes *"if $\mathrm{C}^{t-1} Z \in \mathcal{C}_t^{(t-1)}$, then $X_1 \cdot \mathrm{C}^{t-2} Z_{[t]\setminus\{1\}} \in \mathcal{C}_t^{(t-2)}$, so multiplying on the left by $X_1 \in \mathcal{P}_t$ yields $\mathrm{C}^{t-2} Z_{[t]\setminus\{1\}} \in \mathcal{C}_t^{(t-2)}$."* For $t = 2$, $\mathcal{C}_2^{(0)} = \{e^{i\phi} I\}$ is not closed under left multiplication by $X_1$; instead, $X_1 Z_2 \in \{e^{i\phi} I\}$ is already a direct contradiction (non-scalar), while for $t \ge 3$ left-multiplication by $X_1$ is valid.
