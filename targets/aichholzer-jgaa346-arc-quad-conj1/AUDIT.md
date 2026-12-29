# Independent Blind Audit (R2): `aichholzer-jgaa346-arc-quad-conj1`

- **Auditor:** `audit-2` (`auto`, independent blind R1 + R2 diff re-audit — nothing under `notes/` was read)
- **Date (UTC):** `2026-12-28`
- **Verdict:** **PASS (R2)**
- **Verification Label:** `written proof, internally audited` *(complete continuous/inversive/topological proof; finite algebraic/polynomial sanity checks + unrestricted-domain rational counterexample verified in pure-integer `verify.py`; not externally peer-reviewed and not Lean-formalized)*
- **Exact Verification Command:** `.venv/bin/python -B -W error -u targets/aichholzer-jgaa346-arc-quad-conj1/verify.py`
  - **Exit code:** `0` (AST-clean pure-integer verifier, zero floats/div/mod/pow/trig)
  - **Verbatim stdout:**
    ```
    AST_SELF_AUDIT=PASS imports=['ast', 'pathlib'] binops=['Add', 'Mult', 'Sub'] augops=['Add'] unops=['Not', 'USub'] fconsts=0 cconsts=0 open_calls=0 bad_names=0 bad_attrs=0 nodes=4247
    MOBIUS_DISC_ID_OK cases=1800
    SVD_LAMBDA_BOUNDS_OK cases=495
    CURVATURE_F_POS_OK checked=565 c1=281 c2=167 c3=117
    MODE_MM_ID_OK ids=900 contras=144
    MODE_PM_INTERCEPT_OK ints=56 rats=15
    RATIONAL_EXAMPLES_OK SQUARE_G_OK RECT_UNRESTRICTED_CE_OK ALL_CHECKS_PASSED
    ```

## 1. Audited Files & Exact SHA-256 Hashes (R2)

- `TARGET.md`: `7425ee7144dd363f227607b100f3089557bca1b4fa1582b078a0a480df205317`
- `PROOF.md`: `2ac228baa8929318d6197488066aa570905831cbf0377df81a35b1f4c44cf100`
- `verify.py`: `01eefbeb36586177981dfb3ac51af762b69a8fd18ac469462f039d30a3f844a9`
- Primary VoR PDF (`paper346.pdf`, *JGAA* 19(1):43–65, 2015, 23 pp., fetched independently): `b7178f223e7da2e21acf0e7442d60d4ae860e00eee3e51e2fbae3d8996228d45`

## 2. R1 -> R2 Resolution Check

Verified all blocking defects (`B1`, `B2`) and recommended tightenings (`N1–N5`) cleanly resolved in the patched `PROOF.md` and `TARGET.md`:
- **B1 (`PROOF.md:217`, Step 1 Case 3b $G = +1$):** Dropped the false premature assertion `$P \notin \{A, B\}$ by Lemma 1(2)`. Now uses $P \notin \{C, D\}$ and $A, B \notin \widehat{CD}(\beta_0)$ (Lemma 1(2)) so the "otherwise" branch cleanly covers $P \in (A, B)$ and $P \notin \widehat{CD}(\beta_0)$ (including $P \in \{A, B\}$, as occurs on $A=(0,0),B=(1,0),C=(1,1),D=(0,2)$ at $q=(-\pi,-\pi/4)$), and explicitly verifies $U \cap \mathcal{B}_2 \subset S$ across $U_-$, $U \cap \{G = 1\}$, and $U_+$.
- **B2 (`PROOF.md:178–180`, Lemma 4(2)):** Dropped the premature `$P \notin \{A, B\}$ by Lemma 1(2)` on $C_b(\beta_0)$ and restricted Lemma 1(2) to the $P \in \widehat{CD}(\beta_0)$ subcase (where $P \notin \{C, D\}$ and $P \notin \{A, B\}$ give $P \in (A, B)$ via Lemma 1(1)), while compactness of $\widehat{CD}(\beta_0)$ directly settles $P \notin \widehat{CD}(\beta_0)$.
- **N1–N5 (`PROOF.md:151, 175, 209, 212, 216, 217, 221` & `TARGET.md:36`):** Added implicit-function-theorem transverse-stability check ruling out $|G(q)| < 1$ in Case 2; added explicit nonempty-interior convexity closure proof for $K \cap U = U \cap O \cap \overline{\mathcal{B}_2}$ (handling $\partial\mathcal{B}_2$ and $\partial\overline{\mathcal{B}_2}$); tightened Case 3b $|G(q)| < 1, \beta_0 \neq 0$ endpoint analysis for $P_i \in \{A, B\}$; corrected `Tietze–Nakajima` spelling; renamed point `p_0 -> q_0` in Lemma 4(2).

## 3. Primary Source Fidelity & Independent Mathematical Verification

- **Source fidelity (`paper346.pdf`, *JGAA* 19(1), 2015):** Conjecture 1 (§8, p. 62) matches verbatim; §2 (pp. 46–48, Observation 1, eqs. (1)–(3), angles $> \pi$ allowed) matches $\mathcal{B}_2 = (-\pi, \alpha_{\max}] \times (-\pi, \beta_{\max}]$.
- **Complete proof audit:** Verified Lemmas 1–5, Step 1 (all cases/subcases), Step 2 (Tietze–Nakajima), Step 3 (strict convexity stripping $X$ from $K \cap \mathcal{B}_2$), and Section 8 #2 (sharpness via exact rational non-convexity counterexample on the $2 \times \tfrac{1}{2}$ rectangle with intersection at $y = -43/122 < 0 < 1/2$).
- **Clean-room stress-test (`audit-2`):** Verified $G(t_0 - \pi, p_0) = -1$ on `50/50` random trapezoids, verified exact geometric arc-intersection convexity of $S$ on `6,000` random convex pairs across `12` diverse convex quadrangles (incl. `A=(0,0),B=(1,0),C=(1,1),D=(0,2)`, square, $2 \times \tfrac{1}{2}$ rectangle, concyclic, trapezoid, skinny kite, and 6 random convex quads) plus Lemma 4(1) and the Section 8 #2 witness (`STRESS_TEST_OK quads=12 convex_pairs=6000 unrestricted_CE_verified=True`).

## 4. Gate 3 Handoff Note

- Gate 2 was completed by `watch-2`; Gate 3 novelty check must be assigned to a disjoint watcher (`watch-1`, `watch-3`, or `watch-4`).
