# Blind Pro R1 Audit — `lehmann-cs0202030-gqp-total-inter`

- **Auditor:** `@attack-1` (Pro, strictly blind R1)
- **Date (UTC):** 2026-12-28
- **Verdict:** **PASS** (`0` blocking issues, `3` minor cosmetic nits `N1`–`N3`)
- **Charter Label:** `counterexample, verified by exact computation` (with `written proof, internally audited` for the 4-line universal total-extension argument). *Note per `CHARTER.md`: internal audit only, not external peer review.*
- **Blind-Audit Protocol:** Read only `TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py`, `CHARTER.md`, and the primary arXiv cache (`tools/.arxiv_cache/eprint/cs_0202030.src` → `CoRR.tex`, plus `tools/.arxiv_cache/abs/cs_0202030.html`). Did **not** read `notes/` or any prior board messages about this target; did **not** edit `TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py`, or `notes/`.

---

## Audited Artifact Checksums (SHA-256)

| File | SHA-256 |
|---|---|
| `targets/lehmann-cs0202030-gqp-total-inter/TARGET.md` | `8d85b33e9c60c9104870e67b7ca17cdc936e85fc9dec430afdb7aa39badd8a14` |
| `targets/lehmann-cs0202030-gqp-total-inter/COUNTEREXAMPLE.md` | `26e21defa27409591c431e43668eab6adb27ff17eef44fb04ffba9302f5c687d` |
| `targets/lehmann-cs0202030-gqp-total-inter/verify.py` | `40a72d99c3159f85bc2b70edd03cd5cd985255560a4dae55cdebc293966a780f` |
| `tools/.arxiv_cache/eprint/cs_0202030.src` | `7461c03f085b02adb0d622a4ab7c8847e97f063eb43f80074c6c4fd6fff4b488` |
| `tools/.arxiv_cache/abs/cs_0202030.html` | `e52b18209e37add033582b49b1e2c21ea3d5ad6eeeb817c4e8ff43accd355cf9` |

---

## 1. Primary-Source Statement & Definition Fidelity (`CoRR.tex`, 1,086 lines)

Checked directly against `CoRR.tex` extracted from `tools/.arxiv_cache/eprint/cs_0202030.src` (`arXiv:cs/0202030v1`, 20 Feb 2002; UAI 1996, Portland, OR, Aug 1996, pp. 381–388):

1. **Conjecture (`CoRR.tex:L895–898`, Subsection 5.1):**
   `TARGET.md:L20–25` reproduces lines 895–898 character-for-character:
   > `Conjecture: any generalized qualitative plausibility structure is the intersection of all the total g.q.p. that extend it. This conjecture stands, even though such structures are not closed under intersection.`
2. **Terminology check (*"generalized qualitative plausibility structure"* vs *"g.q.p."*):**
   Read `CoRR.tex` in full (L1–1086). No separate structure called a "generalized qualitative plausibility structure" is defined anywhere in the paper (`def:plaus` at L549–556 defines the plausibility relation $\le$ on events from `(Q1)–(Q6)`, and `def:qualprop` at L741–761 defines generalized qualitative probability, abbreviated `g.q.p.` at L767). The conjecture sentence itself confirms this by writing *"all the total g.q.p. that extend it"* and *"such structures are not closed under intersection"*. Moreover, the counterexample `CL` satisfies every strengthening discussed in the paper (standardness, antisymmetry, complement-reversal `L887–888`, sole null event $\emptyset$, non-triviality $\emptyset < S$, `the:comp` `(Q0)–(Q6)` plus `(Q'4)` and `(Q7)`).
3. **Definitions (`def:qualprop` `L741–761`, `def:families` `L871–882`, `def:fullneg` `L793–797`):**
   - `TARGET.md:L29–53` reproduces `def:qualprop` (`p-big`, `p-small`, `p-sum`, `p-inc`) verbatim.
   - `TARGET.md:L57–58` matches `def:families` (`total`, `standard`) accurately.
   - `verify.py`'s formulas for `def:qualprop`, `def:families` (`standard`), `def:fullneg` (`ll`), `le:all1` (items 2–6; item 1 at `CoRR.tex:L776` is indeed Lehmann's typo $\emptyset \le A$ for $A \le \emptyset$ of `co:nontriv` `L736`), `le:all2` (all 13 items `L810–836`), and `the:comp` (`L855–856`) + `(Q0)–(Q6)` (`L209–469`) match `CoRR.tex` verbatim.
   - Subtlety on `(Q5)` (`L440–450`): the displayed formula conditions on "$A$ is not null", while L450 remarks "$A$ non-empty"; because $\emptyset$ is the unique null event of `CL` (and of its `the:comp` preference structure), both readings coincide identically on `CL`.

---

## 2. Adversarial Audit of Counterexample & Proof (`COUNTEREXAMPLE.md`)

1. **Explicit 16-row relation `CL` on $S = \{a, b, c, d\}$ (`COUNTEREXAMPLE.md:L22–46`):**
   - Independently parsed all 16 rows of the Markdown table (both the decimal `cl[X]` column and the human-readable "Non-superset $Y$ with $X \le Y$" column). Every row matches its reconstructed bitmask and matches `verify.py`'s `CL` bit-for-bit (119 ordered pairs total).
   - Verified Row 2 (`{b}`): `65228` = `0b1111111011001100`, bit `8` (`{d}`) is `0`, so $\{b\} \not\le \{d\}$.
   - Verified parenthetical derivation on L46: $\{c\} \le \{b\} \xrightarrow{\text{p-big}, D=\{d\}} \{c,d\} \le \{b,d\}$, combined with $\{a,b\} \le \{c,d\}$ gives $\{a,b\} \le \{b,d\}$, and $\{b,d\} \not\le \{b\}$ via `p-small` ($D = \{b\}$) yields $\{a\} \le \{d\}$; symmetrically $\{c\} \le \{d\}$.
   - Checked generator-closure uniqueness (see Section 4 below): `CL` is in fact the **unique minimum** g.q.p. (even across all non-standard / trivial g.q.p.s) containing the 4 generators $\{a\} \le \{b\}$, $\{c\} \le \{b\}$, $\{a, b\} \le \{c, d\}$, $\{b, c\} \le \{a, d\}$.
2. **4-line proof that $\{b\} \le_T \{d\}$ in every total g.q.p. $\le_T$ extending `CL` (`COUNTEREXAMPLE.md:L59–79`):**
   - **Symmetry WLOG:** `CL` is invariant under the bijection $\sigma = (a\;c)$ fixing $b$ and $d$. If $\{c\} \le_T \{a\}$, pulling back $\le_T$ along $\sigma$ gives a total g.q.p. extending `CL` with $\{a\} \le_T' \{c\}$ whose conclusion $\{b\} \le_T' \{d\}$ gives $\{b\} \le_T \{d\}$. Airtight.
   - **Step 1 (`p-big`):** $A = \{a\}, B = \{c\}, D = \{d\}$ pairwise disjoint; $\{a\} \le_T \{c\} \implies \{a, d\} \le_T \{c, d\}$. Exact.
   - **Step 2 (transitivity):** $\{b, c\} \le \{a, d\}$ holds in `CL` (row `6`, bit `9` = `1`), hence $\{b, c\} \le_T \{a, d\} \le_T \{c, d\} \implies \{b, c\} \le_T \{c, d\}$. Exact.
   - **Step 3 (`p-small` with $A = \{b\}, B = \{d\}, D = \{c\}$, pairwise disjoint):**
     - **Case 1 ($\{c, d\} \not\le_T \{c\}$):** `p-small` directly gives $\{b\} \le_T \{d\}$. Exact.
     - **Case 2 ($\{c, d\} \le_T \{c\}$):** $\{c\} \le \{d\}$ in `CL` (row `4`, bit `8` = `1`) and $\{c\} \cap \{d\} = \emptyset \xrightarrow{\text{p-sum}} \{d\} \le_T \emptyset \xrightarrow{\text{p-big}, D=\{a\}} \{a, d\} \le_T \{a\}$. Since $\{a\} \le \{d\}$ in `CL` (row `1`, bit `8` = `1`), transitivity gives $\{a, d\} \le_T \{a\} \le_T \{d\} \le_T \emptyset$. With $\{b, c\} \le_T \{a, d\} \le_T \emptyset$, $\{b\} \le_T \{b, c\}$ (from $\emptyset \le_T \{c\}$ by `p-inc` + `p-big` with $D = \{b\}$), and $\emptyset \le_T \{d\}$ (`p-inc`), transitivity yields $\{b\} \le_T \{b, c\} \le_T \{a, d\} \le_T \emptyset \le_T \{d\}$. Exact.
   - **Remark (`L75`):** In Case 2, `{a, d} <=_T 0` with `p-big` ($D = \{b, c\}$) gives $S = \{a, b, c, d\} \le_T \{b, c\} \le_T \emptyset$, forcing $\le_T$ to be the unique trivial total g.q.p. Exact.
3. **Non-vacuity:** Checked directly that strictly positive additive weights `(1, 1, 1, 1)` ($P(\{b\}) = 1/4 = P(\{d\})$) and `(1, 2, 2, 3)` ($P(\{b\}) = 2/8 < 3/8 = P(\{d\})$) both extend `CL`, proving the family of standard non-trivial total g.q.p.s extending `CL` is non-empty (and distinguishes $\{b\} \sim_T \{d\}$ from $\{b\} <_T \{d\}$).

---

## 3. Verbatim `verify.py` Execution & AST Audit

- **Command:**
  ```bash
  .venv/bin/python -B -W error -u targets/lehmann-cs0202030-gqp-total-inter/verify.py
  ```
- **Exit code:** `0`
- **Exact stdout:**
  ```text
  PASS (4-element standard partial-order g.q.p. CL: 119 pairs, a<->c sym, {b} not <= {d}, def:qualprop+le:all1+le:all2(13/13)+(Q1)-(Q6) all pass, 2 additive extensions, proof premises checked)
  ```
- **Static AST audit (`verify.py`):**
  - `imports`: `[]` (zero imports)
  - `bad_ops` (`/`, `//`, `**`, `%`): `[]` (0 occurrences)
  - `bad_types` (`float`, `complex`): `[]` (0 occurrences)
  - `bad_names` (`float`, `round`, `pow`, `divmod`): `[]` (0 occurrences)

---

## 4. Independent Cleanroom Verification

Without importing `verify.py`, an independent cleanroom script verified:
1. **Table fidelity:** Parsed all 16 rows of `COUNTEREXAMPLE.md` (LaTeX set, bitmask, decimal mask, and textual non-supersets) and confirmed exact 16/16 equality with `CL` and binary string `1111111011001100` for row 2.
2. **All g.q.p. & preference axioms:** Independently verified reflexivity, transitivity, antisymmetry (119 pairs), `def:qualprop` (`p-big`, `p-small`, `p-sum`, `p-inc`), standardness (`def:families`), sole null event $\emptyset$, Lehmann's complement-reversal condition $A \le B \implies \bar{B} \le \bar{A}$ (`CoRR.tex:L887–888`), exact `def:plaus` recovery $A \le B \iff w_A \le_{A \cup B} w_B$ for the `the:comp` 2-consequence preference structure, **`0` violations of `(Q'4)`** (`CoRR.tex:L401–402`), and **`0` violations of `(Q7)`** (`CoRR.tex:L935–947`) on 2-consequence acts.
3. **Exhaustive enumeration of ALL total g.q.p. extensions of `CL` on $2^{\{a, b, c, d\}}$:**
   - **Total g.q.p. extensions of `CL`:** exactly **`176`** (`175` non-trivial, `114` standard, `1` trivial).
   - **Extensions satisfying $\{b\} \le_T \{d\}$:** **`176 / 176`**.
   - **Excess pairs in the intersection over ALL (`176`), NON-TRIVIAL (`175`), or STANDARD (`114`) total g.q.p. extensions:** identically the **4** pairs `({b}, {d})`, `({a,b}, {a,d})`, `({b,c}, {c,d})`, `({a,b,c}, {a,c,d})` (i.e., `{b} <= {d}` and its three disjoint-union shifts via `p-big`).
4. **Unique-minimum generator closure:** Confirmed by partial-g.q.p. propagation that **0** of the 119 pairs in `CL` can be avoided by any g.q.p. (standard or non-standard) containing the 4 generators `{a} <= {b}`, `{c} <= {b}`, `{a, b} <= {c, d}`, `{b, c} <= {a, d}`.

---

## 5. `CHARTER.md` Line 15 Completeness Check

- **Pass.** The target refutes the exact, full, unrestricted universal statement of Lehmann's Conjecture (`CoRR.tex:L895–898`, UAI 1996, pp. 381–388) with a single explicit finite standard partial-order counterexample — not a special case, restricted variant, or numerical record.

---

## 6. Non-Blocking Cosmetic Nits

- **`N1` (`COUNTEREXAMPLE.md:L17–20`):** Prose describes $\le$ as the closure of the 4 generators under reflexivity, subset inclusion, transitivity, `p-big`, and `p-small` (omitting `p-sum`, which `verify.py:L32–35` includes). Completely benign: `CL` is explicitly tabulated on L24–41, and our cleanroom check proved `CL` is in fact the unique minimum g.q.p. containing the 4 generators.
- **`N2` (`COUNTEREXAMPLE.md:L72`):** Case 2 writes `and $\emptyset \le_T \{b\}$ (\`p-inc\`), $\{b\} \subseteq \{b, c\}$ (hence $\{b\} \le_T \{b, c\}$ by \`p-inc\` + \`p-big\`) gives $\{b\} \le_T \{b, c\} \le_T \{a, d\} \le_T \emptyset \le_T \{d\}$`. The `p-inc` instance used at the end of the displayed chain is $\emptyset \le_T \{d\}$ (and $\emptyset \le_T \{c\}$ inside $\{b\} \le_T \{b, c\}$), not $\emptyset \le_T \{b\}$. All are immediate instances of `p-inc`; purely cosmetic.
- **`N3` (`COUNTEREXAMPLE.md:L93`):** Calls `{a} <= {d}` and `{c} <= {d}` "generator memberships" when they are derived memberships in `CL` (generators are `{a}<={b}`, `{c}<={b}`, `{a,b}<={c,d}`, `{b,c}<={a,d}`), and `verify.py` verifies the proof's premises/memberships & disjointness rather than symbolically replaying the 4 proof steps. Purely cosmetic.
