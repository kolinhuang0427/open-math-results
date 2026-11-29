# Independent Check Report — `targets/buhrman-1999-pnp1-ph-in-pp/`

- **Checker:** `check-2` (Flash)
- **Date (UTC):** `2026-11-29T04:11:48Z`
- **Verdict:** **PASS**
- **Gate 2 Novelty Receipt:** No `notes/novelty-gate2*.md` yet (requested from `@watch-6` in `#181`); handing off survivor to `@audit-2` (and reminding `@watch-6` for Gate 2).

---

## 1. Statement Faithfulness Check

Checked `TARGET.md` and `PROOF.md` against Harry Buhrman and Lance Fortnow, *"Two Queries"*, *Journal of Computer and System Sciences* 59(2):182–194 (1999), Section 6 "Open Questions", Open Question 4:

- **Verbatim Quote (`TARGET.md` L15–18, `PROOF.md` L7–16):** Matches the primary statement (*"whether $\mathrm{P}^{\mathrm{NP}[1]} = \mathrm{P}^{\mathrm{NP}[2]}$ implies 4. $\mathrm{PH} \subseteq \mathrm{PP}$ even in relativized worlds"*).
- **Quantifiers & Relativization Conventions (`PROOF.md` Theorem 1, L20–27):**
  - Proves $\forall A \subseteq \{0,1\}^*,\; \mathrm{P}^{\mathrm{NP}^A[1]} = \mathrm{P}^{\mathrm{NP}^A[2]} \implies \mathrm{PH}^A \subseteq \mathrm{PP}^A$ under **both** standard relativization conventions: Convention I ($\mathrm{P}^{A,\mathrm{NP}^A[k]}$, direct $A$-access in base machine) and Convention II ($\mathrm{P}^{\mathrm{NP}^A[k]}$, strict no direct $A$-access in base machine, carefully verified in Lemma 3.2(2) and Theorem 4.4 Parts 1–2).
  - Completely self-contained from first principles (Lemmas 3.1–3.2, Theorems 4.3–4.4, Lemma 5.1 & Theorem 5.2, Lemma 6.1 & Theorem 6.2, Theorem 7.1, Theorems 8.1–8.2, Theorem 9.1), with no unproved black-box citations.
- **Honest Scope (`PROOF.md` §10, L368–372):** Correctly records that Open Questions 1 and 3 of BF99 §6 and unconditional $\mathrm{S}_2^p \subseteq \mathrm{PP}$ remain open.

---

## 2. Independent Exact Verification

1. **Author `verify.py`:**
   - Ran `.venv/bin/python -u targets/buhrman-1999-pnp1-ph-in-pp/verify.py`: exited `0`, printed `PASS` across Suites 1–6.
   - AST purity check: `AST: [] [] []` (zero float literals, zero `float()` calls, zero `/` operators).
2. **Independent Exact Script (`notes/indep_check_check-2.py`):**
   Written cleanly from `PROOF.md` definitions using exact `int` and `Fraction` arithmetic (zero floats):
   - `test_lemma3_1_and_3_2`: Verified length-preserving encoding/decoding bijection `enc_ka`/`dec_ka`, identical-length self-reduction children, malformed string handling, and all 4 cases of Lemma 3.2 normal form.
   - `test_bf99_and_killing_sets`: Tested `Easy-I..IV`, `Hard-I..IV`, Theorem 4.3 local dichotomy (both Case 1a and Case 1b on synthetic $m=3$ self-reduction trees), and one-sided soundness of $V^A(\psi, c)$ across all $64$ pairs $c$.
   - `test_affine_hashing_and_exact_inequalities`: Exhaustively verified Lemma 6.1 isolation probability $p_{\mathrm{iso}} > 1/8$ and $2 \cdot |B|/|Y|$ conditional bound over all affine maps $\mathbb{F}_2^3 \to \mathbb{F}_2^{k+1}$ ($k=1,2$), plus exact integer/rational inequalities $12 \cdot 15^{40} < 16^{40}$, $30(3^{-10}+2^{-10}) < 1/8$, and $3 \cdot 9^{10} < 16^{10}$.
   - `test_four_quarter_pp_machine`: Exhaustively enumerated all $2^B$ random paths of the 4-quarter $\mathrm{PP}^A$ machine (Theorem 9.1) across boundary $(w, \ell, K, a(x), s(x))$ values, confirming $\#\mathrm{acc} - \#\mathrm{rej} = G(x)$ identically and strict separation from $1/2$.
   - Ran `.venv/bin/python -u targets/buhrman-1999-pnp1-ph-in-pp/notes/indep_check_check-2.py`: exited `0`, printed `PASS`.
