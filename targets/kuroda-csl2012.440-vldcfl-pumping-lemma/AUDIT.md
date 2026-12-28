# Independent Pro Audit — `kuroda-csl2012.440-vldcfl-pumping-lemma` (R2)

**Target:** `targets/kuroda-csl2012.440-vldcfl-pumping-lemma/`
**Audited files:** `TARGET.md`, `PROOF.md`, `verify.py`, `AUDIT.md` (blind audit; `notes/` was not read)
**Primary source verified:** Satoru Kuroda, *"Axiomatizing proof tree concepts in Bounded Arithmetic"*, *CSL 2012*, *LIPIcs* Vol. **16**, pp. 440–454 (`doi:10.4230/LIPIcs.CSL.2012.440`). Independently downloaded VoR PDF (`399,947` bytes, `15` pages, SHA-256 `92ac5c7cc605db7020c6ba7677bffc853698eb1b5f397e7cb7fa13ad94d919ee`, exact match) and visually verified pp. 1–8 (pp. 440–447: $\mathbf{V}^0$, Definitions 11–12 `MSCDeg` / `MSCDeg-COMP_p`, Lemma 15, Theorem 17) and pp. 12–15 (pp. 451–454: CNF coding, `Parse` axioms, Theorem 30, Definition 31 `PL(n, s, P)`, Theorem 32, Section 7 open problem).

**Verdict:** **PASS**
**Label:** `written proof, internally audited`
**Exact verification command:** `.venv/bin/python -B -W error -u targets/kuroda-csl2012.440-vldcfl-pumping-lemma/verify.py`

---

## R2 Verification of All R1 Fixes

Every single gap identified in R1 has been cleanly and rigorously resolved in `PROOF.md` and `verify.py`:

1. **R1 Gap 1 ($s = 0$ and $n = 0$ vacuity, `PROOF.md` L33):** Explicitly justified in $\mathbf{V}^0$ ($s = 0 \implies N = \emptyset$ contradicts Parse axiom 1; $n = 0, s \ge 1 \implies T = \emptyset$ contradicts Parse axiom 5 since $|X| \ge 2$). Verified.
2. **R1 Gap 2 (Claim 2.2 clamped `PHP_s` circuit & induction scope, `PROOF.md` L129–134):** Step function is now clamped to $f^{(r)}_{j+1}(m) = \min(m + 1, s + 1)$ (preserving $\{0, \dots, U - 1\}$ for all $m < U = s + 2$), and $\Sigma_0^B$-$\mathsf{IND}$ proves $F(u, r) \le u$ for **all** $0 \le r \le s$ before the inner induction on $u$, rigorously establishing that the clamp is strictly inactive along $F(\cdot, r)$ for all $u < s$. Directly verified inside `verify.py` (`verify_claim22_php_mscdeg`, $s = 1 \dots 6$ and product-state single circuit $s = 1 \dots 3$). Verified.
3. **R1 Gap 3 (Lemma 1 gate addressing, parameter-indexed aggregation, `MSCDeg` threshold note, Step 3 size bound, `PROOF.md` L55–66, L75, L82, L167):**
   - Explicit $\Sigma_0^B$-definable gate base address $B_{k, t} := U + (k \cdot R + (t - 1))(U + 1)$ with $g_{k, t-1} < B_{k, t}$ proved for $t = 1$ and $t \ge 2$.
   - Kuroda pp. 444–445 `MSCDeg` disjunction/threshold note documented explicitly, with $\deg \le 2R + 1 < 4M + 9 = p(M) - 1$.
   - **Corollary 1.1** cleanly establishes single-circuit product-state aggregation ($U' = P \cdot U$, $F_t(q \cdot U + m) = q \cdot U + f^{(q)}_t(m)$) and notes equivalence to Kuroda's Lemma 15 (p. 445), used cleanly in Steps 1.1, 1.2, Claim 2.2, and Step 3 (with corrected $O(\Delta^2 \cdot l^3 W^2)$ / single-start $O(\Delta \cdot l^2 W)$ size and $\Sigma_0^B$-$\mathsf{IND}$ proof that the Step 3 clamp never fires). Verified.
4. **R1 Gap 4 (Unsigned $c_0$, 3-case $W_L$ difference, Step 4 explicit closed-form $\Sigma_0^B$ `par_col` + seam parents + $\Delta = 1$ note, `PROOF.md` L169–175, L201–220):**
   - Unsigned piecewise $c_0(r, t)$ ($0$ if $r < l$, else $\min(t, \lfloor (r - l)/\Delta \rfloor + 1)$) and exact 3-case check for $W_L(r, t + 1) - W_L(r, t) = |C_L(\min(r - t\Delta, l))|$ ($r \ge q, r - t\Delta \ge q$). Verified.
   - All 6 block cases of `par_col` written explicitly in stateless closed-form $\Sigma_0^B$ arithmetic (L201–215), explicitly handling the newly spawned seam blocks $C_L(q)$ and $C_R(q)$ (tag $t - 1$) pointing into $C(q - 1)$ at row $r - 1$, plus the $\Delta = 1$ seam realization of $C(p + 1)$ across $C_L(q), \{m^{**}\}, C_R(q)$ (L220). Verified both mathematically and against the stateless $\Sigma_0^B$ builder in `verify.py`.
5. **R1 Gap 5 (`PROOF.md` L239 & `verify.py` coverage):** `ambm5` parameters corrected to `p=5, q=7, \Delta=2`; `verify.py` now checks clamped `PHP_s` via `MSCDeg` ($s = 1 \dots 6$), stateless closed-form $\Sigma_0^B$ construction ($i = 0 \dots 5$), `p0_d2_qlm1`, and `x2_only` ($X_4 = \emptyset$). Verified.

---

## Independent Verification Receipt (R2)

1. **Target `verify.py` (exact pure-integer, AST-audited):**
   - Command: `.venv/bin/python -B -W error -u targets/kuroda-csl2012.440-vldcfl-pumping-lemma/verify.py`
   - Exit code: `0`
   - Raw stdout:
     ```text
     AST_SELF_AUDIT=PASS nodes=10127 | PHP_MSCDEG_S1_TO_6=PASS | MSCDeg_CASES=[('ambm5', 10, 5, 7, 21, (3, 1, 3, 1, 2)), ('asym_all5', 9, 2, 4, 15, (1, 1, 3, 1, 3)), ('min_s1', 2, 0, 1, 5, (0, 0, 1, 1, 0)), ('seam_d1', 9, 1, 2, 13, (2, 0, 4, 3, 0)), ('p0_d2_qlm1', 3, 0, 2, 7, (0, 1, 1, 1, 0)), ('x2_only', 6, 3, 4, 13, (3, 1, 2, 0, 0))] | STATELESS_SIGMA0B_I_0_TO_5=PASS | ALL_CHECKS_PASSED
     ```
2. **Independent adversarial checks (R1 + R2):**
   - Verified stateless pure-$\Sigma_0^B$ builder and brute-force $W_L/W_R$ cross-check for $i = 0 \dots 7$ including growing-$|C_R(v)|$ staggered-depth trees (`growing_p0_q2_d2`, $|C_R|=[0,1,2,4,4]$), `x2_only_p1_q4_d3` ($p=1, q=4, \Delta=3, X_4=\emptyset$), and single-circuit product-state `anc` (`single_circuit_anc_deg=9`).

---

## Scope & Caveats Confirmed Accurate

- Resolves Kuroda *CSL 2012* Section 7 (p. 454) positively: $\mathbf{V}_{\mathrm{LDCFL}}$ (and hence $\mathbf{V}_{\mathrm{LDCFL}} + \mathrm{PATH}$, and already $\mathbf{V}_L \subseteq \mathbf{V}_{\mathrm{LDCFL}}$ by Theorem 17) proves $(\forall n)(\forall s)(\forall P)\,PL(n, s, P)$ under the intended coding $|N| = s$ (and verbatim with $s \mapsto s + 1$ for $|N| = s + 1$), for both Kuroda's bounded $(\forall i < |X|m)$ and the full unbounded $(\forall i)$.
- Non-claims accurately disclosed: does not claim $\mathbf{V}_{\mathrm{LDCFL}}$ defines nondeterministic CFLs or implies $\mathrm{LOGDCFL} = \mathrm{LOGCFL}$ or $\mathrm{NL} = \mathrm{LOGCFL}$; does not claim $\mathbf{V}^0$ or $\mathbf{VTC}^0$ proves $PL$; minor source-text typos on pp. 444–445 and pp. 451–452 transparently noted; not externally peer-reviewed; not formalized in Lean 4.
