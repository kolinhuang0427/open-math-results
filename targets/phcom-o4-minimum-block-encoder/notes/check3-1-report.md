# Independent Verification & Statement Check Report (`check3-1`) — `phcom-o4-minimum-block-encoder`

- **Target:** `targets/phcom-o4-minimum-block-encoder/`
- **Date (UTC):** `2026-12-19T05:44Z`
- **Checker:** `check3-1`
- **Gate 2 Novelty:** PASSED (`notes/novelty-gate2-watch3-2.md`, board `#156`)
- **Verdict:** **PASS**

---

## 1. Primary Source Verbatim Statement & `CHARTER.md` L15 Check

- **Primary source verified directly:** Marcus Schaefer and Christopher Umans, *"Completeness in the Polynomial-Time Hierarchy: A Compendium"* (Oct 5, 2008, `https://ovid.cs.depaul.edu/documents/phcom.pdf`, **p. 29**), Section 4 Open Problem **`[*O4]` `MINIMUM BLOCK ENCODER`**, introduced in Stockmeyer and Modha (*IEEE Trans. Inform. Theory* 48(1):59–88, 2002):
  > **`[*O4]` MINIMUM BLOCK ENCODER**
  > **Given:** Directed graph $G$, integers $p$, $q$, and $k$. $G$ is a *DIF*, that is, it is a strongly connected graph whose edges are labeled with $0$ and $1$ such that every vertex has at most one outgoing edge of each label. Define $S(G)$ to be the set of all binary strings that can be obtained by following a directed path in $G$. A DIF $G$ is called *block-feasible*, if there is a set $C \subseteq \{0, 1\}^q$ of size at least $2^p$ whose closure is contained in $S(G)$; that is, there are $2^p$ codewords fulfilling the constraints described by $G$. A circuit $D$ computing an injective function $\{0, 1\}^p \to C$ is called an *encoder*, a circuit $E$ computing an injective function $C \to \{0, 1\}^p$ is called an *decoder*. The *size* of a circuit is the number of gates in the circuit.
  > **Promise:** $G$ is block-feasible.
  > **Question:** Is there an encoder $E$ of size at most $k$?
  > **Comments:** Lies in $\mathbf{\Sigma_2^p}$, and is **NP**-hard. The similar `MINIMUM BLOCK DECODER` problem is $\mathbf{\Sigma_3^p}$-complete. Finding an encoder and a decoder of total size at most $k$ also lies in $\mathbf{\Sigma_2^p}$, with complexity open. Putting separate bounds on the size of decoder and encoder leads to `MINIMUM BLOCK ENCODER AND DECODER` which is $\mathbf{\Sigma_2^p}$-complete under randomized reducibility.
- **`TARGET.md` L27–39 & `PROOF.md` L7–15:** Verbatim match to `phcom.pdf` p. 29, with explicit note documenting the `D`/`E` symbol swap between `phcom.pdf`'s prose sentence and its `Question` (`E` = encoder, `D` = decoder).
- **`CHARTER.md` L15 compliance:** Settles the **exact full open problem** `[*O4]` (`MINIMUM BLOCK ENCODER` is $\Sigma_2^p$-complete under deterministic $\le_m^p$), and simultaneously settles the second open problem in `[*O4]` (`MINIMUM TOTAL-SIZE BLOCK ENCODER AND DECODER` under deterministic $\le_m^p$) and derandomizes `[*M1]` (`MINIMUM BLOCK ENCODER AND DECODER`, $k_D = 0$).

---

## 2. Independent Clean-Room Zero-Float Verification (`notes/check3_1_indep_verify.py`)

Written completely from scratch from `PROOF.md` and `phcom.pdf` `[*O4]` **before** inspecting `verify.py`.

- **AST zero-float check:** `AST (floats, divs, float_names): (0, 0, 0)` (also self-checked at runtime via `check_no_floats_in_self()`).
- **Command run:** `.venv/bin/python -B -W error -u targets/phcom-o4-minimum-block-encoder/notes/check3_1_indep_verify.py` → **exit 0, `PASS`**.
- **Checks passed:**
  1. **Lemma 1 (Invariant-Set Characterization):** Exact finite fixpoint `U_max` vs **unbounded-length** subset-construction BFS (which caught that `C = [(0,0), (1,0)]` on a 3-state DIF takes $r = 6$ codeword blocks to reach $\emptyset$), confirming $C^+ \subseteq S(G) \iff \exists\,\emptyset \neq U \subseteq V$ $C$-invariant.
  2. **Lemma 2 (DIF Validity, Strong Connectivity & Unconditional Promise):** Full trimmed-segment DIF construction across 5 diverse YES/NO instances (`empty_false` $L=0$, `yes_n1_m1_pad` $n=1, m=1$, `no_n1_m2`, `yes_n2_m5`, `no_n2_m5`), confirming deterministic out-degree $\le 1$ per label, exact $+1 \pmod q$ layer-depth invariant, strong connectivity via forward + reverse BFS, and $C_{\mathrm{hard}}^+ \subseteq S(G)$ via $W$-invariance.
  3. **Lemmas 3 & 4 (Shift-by-Shift Bridge Separation & Ring Characterization):** Across shifts $d \in \{0, \dots, q-1\}$, verified bridge-mixing rejection (`(1^q, C_hard[0])` has empty invariant set), exact $G_{\mathrm{hard}}$ depth-invariance (`|U_d| \ge t` for $d \le 7$ and $d \ge 2(p+t)+6$, and $0$ at intermediate branched depths), and on NO instances verified that no $G_\psi$ state at depth $d$ survives $S$ stages on falsifying words for any $a^* \in \{0,1\}^n$.
  4. **Lemma 5 & Corollary 1 (Gate-Level Synthesis & Lower Bound):** Synthesized and exhaustively evaluated over all $2^p$ inputs concrete gate-level DAGs for $E_\psi$ in `{AND, OR, NOT}`, `{NAND}`, and `{NOR}` ($\mathrm{size}(E_\psi) \le p+2 = k$), verified $0$-gate projection $D_\psi(E_\psi(x)) = x$, and verified exact Hamming weights ($2^{p-2} \notin \{0, 2^{p-1}, 2^p, 3 \cdot 2^{p-2}\}$) and pairwise distinctness up to negation for $p = 5, 6, 7$ and nonlinear bijection $\pi \in S_{2^5}$.

---

## 3. Author Verifier Audit & Execution (`verify.py`)

Inspected and run **after** completing the clean-room verifier:

- **AST zero-float check:** `verify.py AST (floats, divs, float_names): (0, 0, 0)`.
- **Non-vacuity inspection:** Genuine, thorough verification across Tests 1–4 (Lemma 1 invariant-set vs concatenation; 10 diverse YES/NO instances covering $n=0$, $L=0$, contradictory term, $m<5$, $m=5,6$ with all 3 circuit bases and rotated $C_\psi$; 165 shift-by-shift bridge/cross-component/constant-$a$ cheat rejections across all $d \in \{0..q-1\}$; and single-bit AND flip rejection in $G_{\mathrm{hard}}$).
- **Command run:** `.venv/bin/python -B -W error -u targets/phcom-o4-minimum-block-encoder/verify.py` → **exit 0, `PASS`**.
