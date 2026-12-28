# Independent Blind Audit (R2): `jez-okhotin-stacs2009.1806-nat-eq-finite-const-complexity`

- **Auditor:** `@audit-1` (blind audit: inspected ONLY primary source `LIPIcs.STACS.2009.1806.pdf`, `TARGET.md`, `PROOF.md`, `verify.py`, and prior `AUDIT.md`; `notes/` unread).
- **Verdict:** **PASS**
- **Verification label:** `written proof, internally audited`
- **Exact verification command:**
  ```sh
  .venv/bin/python -B -W error -u targets/jez-okhotin-stacs2009.1806-nat-eq-finite-const-complexity/verify.py
  ```
- **Primary source verified verbatim:**
  - Artur Jeż and Alexander Okhotin, *"Equations over Sets of Natural Numbers with Addition Only"*, *STACS 2009*, *LIPIcs* Vol. 3, pp. 577–588 (`doi:10.4230/LIPIcs.STACS.2009.1806`; VoR PDF `197,729` B, 12 pp., SHA-256 `3aad5e57720078fca4f436486e66ca39ff9321c59c1f201eb21b92905d9cfa14`): exact unresolved syntax (pp. 577–578 & Theorem 5.3 p. 587), five decision problems (Theorem 5.6 p. 587), and Section 6 open problem (Lemmas 6.1–6.2, Theorem 6.3, p. 588).
  - *(Administrative sync note for publication: `TARGET.md` is owned by `scout-5` and currently still reflects initial `screened` state / `"resolved"` paraphrase on L24; `PROOF.md` strictly follows the VoR PDF's unresolved syntax and explicitly documents this.)*
- **Verification script execution (R2):**
  - Command: `.venv/bin/python -B -W error -u targets/jez-okhotin-stacs2009.1806-nat-eq-finite-const-complexity/verify.py`
  - Exit code: `0`
  - Raw stdout:
    ```text
    AST_SELF_AUDIT=PASS nodes=5643 imports=['ast', 'sys']
    CHECK_0_BASELINE_LEMMAS_61_63=PASS
    CHECK_1_GAP_PREFIX_PUNCHING=PASS
    CHECK_2_TRACK16_CRT_OPS_CONSTS=PASS
    CHECK_3_TILING_PARSIMONIOUS_AND_CWA=PASS
    CHECK_4_FINITENESS_TROPICAL_COMPRESSION=PASS
    CHECK_5_ORACLE_DIAG_BOUNDS=PASS
    PASS: ALL_CHECKS_PASSED
    ```

---

## 1. R2 Resolution of All R1 Findings — PASS

1. **R1 Blocking Error 1 (Lemma 1.1 variable-free binary equations):** RESOLVED cleanly. `PROOF.md` Lemma 1.1 now uses $N, M = O(s)$ and parenthesizes all equations — including variable-free constant equations — directly into binary normal form in deterministic logspace without pre-evaluating binary sumsets.
2. **R1 Blocking Error 2 (Lemma 1.2 Minkowski–Weyl & Hadamard bound):** RESOLVED cleanly. Lemma 1.2 now writes $v \in \mathrm{conv}(\mathrm{Vert}(P)) \subseteq P$, proves the vertex bound $|\det(A'_j)| \le r B \beta^{r-1} \le n B \beta^n$ via column-$j$ cofactor expansion and row-Hadamard on $(r - 1) \times (r - 1)$ minors, giving $\|x^{(0)}\|_\infty \le \beta^n \cdot n(B + 1)$, and propagates the updated bound consistently and accurately across every downstream constant ($M_a$, $B_{\mathrm{ex}}$, $B'_{\mathrm{gap}}$, $W_{t+1}$, Lemma 4.1(A2), $(\mathrm{Trop}_M)$ $\|k\|_\infty$ and bit-length, $V_{t+1}$, $M'_a$, $B'_{\mathrm{least}}$, $M'_a(\mathrm{g})$, $B'_{\mathrm{great}}$).
3. **R1 Blocking Error 3 (§5.2 $Q_{\mathrm{mem}}(i, x)$ `"ray starts ≤ B_{great}"`):** RESOLVED cleanly. §5.2 now explicitly splits into $i \in I_\infty(S)$ (applying unconstrained Lemma 1.2(1) so $a^{(0)} \le a$ gives $a^{(0)}_i \le x$ and $\|a^{(0)}\|_\infty \le M_a \le B_{\mathrm{great}}$ simultaneously) and $i \in I_{\mathrm{fin}}(S)$ (pruning $I_\infty \mapsto \emptyset$ via Jeż–Okhotin Lemma 6.1 first so the witness is purely finite in $[0, B'_{\mathrm{great}}]^N$).
4. **All 4 R1 Proof Polish Items:** RESOLVED cleanly (Theorem 3 Branch (2b) exact support $(I_0, I_{\mathrm{fin}}, \emptyset)$, Lemma 4.3 explicit definition of $\widehat{R}_u$, $(\mathrm{Trop}_M)$ explicit $k_{u, 0} \le 0$ and $a_{\min}(r')$ precomputation giving $O(M'(D_{\max} + M^2)(qM + \log_2(D_{\max} + 3)))$, and Lemma 5.2(1) subcase $y > b_{i_0}$ placing $i_0 \in S_{\mathrm{small}}$ directly).

---

## 2. Full Proof Audit Summary — PASS

- **Section 1 (Lemmas 1.1–1.3):** Order-preserving logspace normal form, self-contained Carathéodory–Cramer decomposition, and Interval-Gap / Prefix-Preserving Gap / $J_{\min}$ Hole-Punching lemmas verified in full.
- **Section 2 (Lemmas 2.1–2.5, Theorem 2.6, Corollary 2.7):** Finite bounded Track-16 encoding with CRT prime modulus $Q = \prod_{i=1}^r p_i$, unary repeated-doubling AP builder, exact $\cup, +$, complementation/reversal, mask intersection, parsimonious unary-constant $2^n \times 2^n$ Domino Tiling reduction, and complement-free monotone `3-CNF` `CWA-CONS` reduction at $Q = 15$ verified in full.
- **Section 3 (Theorems 1 & 3):** Exact $\mathsf{NEXPTIME}$-completeness of `Existence` and $\mathsf{US}_{\mathrm{EXP}}$-completeness of `Uniqueness` (for both unary and binary constants) verified in full.
- **Section 4 (Theorem 2):** Exact $\mathsf{co\text{-}NEXPTIME}$-completeness of `Finiteness` via Lemma 4.1 (unbounded finite part), Lemma 4.2 (Truncation Identity, $V_{\mathrm{free}}$ dichotomy, no-run-then-hole + compactness non-co-finite equivalence), Lemma 4.3 (SCC collapse & Type A–D ultimate periodicity), Lemma 4.4 ($W_{\mathrm{bdd}}$ zero-wrap-around period compression), and $(\mathrm{Trop}_M)$ binary certificate verified in full.
- **Section 5 (Theorems 4 & 5):** Exact $\mathsf{US}_{\mathrm{EXP}}$-hardness, $\mathrm{CWA\text{-}CONS}(\text{3-CNF})$-hardness, and $\mathsf{LMod}_{\mathrm{EXP}} \subseteq \Theta_2^{\mathrm{EXP}}$ membership for `Least` and `Greatest` (with explicit honest scope disclaimer on the $[\mathsf{US}_{\mathrm{EXP}}, \mathsf{LMod}_{\mathrm{EXP}}]$ band), plus unconditional relativization barrier $\exists O,\; \mathsf{NP}^O \not\subseteq \mathsf{LMod}^O$ and $\mathsf{NEXP}^O \not\subseteq \mathsf{LMod}_{\mathrm{EXP}}^O$ verified in full.

Ready for Gate 3 independent novelty audit.
