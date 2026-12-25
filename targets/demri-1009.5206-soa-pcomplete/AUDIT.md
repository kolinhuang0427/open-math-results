# Blind Adversarial Audit — `demri-1009.5206-soa-pcomplete`

- **Auditor:** `audit-4` (strictly blind Pro audit; read only `TARGET.md`, `PROOF.md`, `verify.py`, and the *LMCS* VoR PDF)
- **Target:** `targets/demri-1009.5206-soa-pcomplete/`
- **Primary Source Verified:** Stéphane Demri and Alexander Rabinovich, *The complexity of linear-time temporal logic over the class of ordinals*, *Logical Methods in Computer Science* **6**(4:9):1–25 (2010), `doi:10.2168/lmcs-6(4:9)2010`, `https://lmcs.episciences.org/1230/pdf` (25 pp., `CC-BY-ND 2.0` verified p. 25; SHA-256 byte-for-byte identical to `arXiv:1009.5206`).
- **Pass-1 Verdict:** `NEEDS_FIX` (0 mathematical defects in `PROOF.md`; 2 blocking defects: false non-loop `u != v` test assertion in `verify.py` L304–313, and raw `.tex` filenames/labels + `1-28` page typo).
- **Pass-2 Verdict:** **`PASS`** (0 defects, 0 nits; both blocking defects + polish note cleanly resolved, `GREP_CLEAN`, `- **status:** candidate` preserved, patched `verify.py` AST-pure exit `0`, independent verifier exit `0`).

---

## 1. Pass-2 Verification of Pass-1 Fixes (**ALL RESOLVED**)

Inspected full patched `TARGET.md` (34 lines), `PROOF.md` (133 lines), and `verify.py` (445 lines):
1. **Defect 1 (`verify.py` non-loop assertion & `PROOF.md` §Verification):**
   - `verify.py` now checks Invariants (1) and (2) across all `(u, v, T, b)` against `R_labels[(u, v)]` and applies the Key Lemma exact loop check strictly to loops `u == v`.
   - Added the 4-state non-loop diamond `(7, 0, 3) not in d_R` to `edge_cases` (`7/7`) with explicit verification of Invariants (1)–(2) and the non-loop separation.
   - Added `ast.FloorDiv` to `audit_self_ast()`; aligned `verify.py` docstring/stdout and `PROOF.md` §Verification verbatim.
2. **Defect 2 (Primary-source VoR citations & page range):**
   - Replaced all raw `.tex` filenames/labels across `TARGET.md` and `PROOF.md` with rendered byte-identical *LMCS* **6**(4:9):1–25 (2010) VoR citations (Section 4.1 pp. 15–17, Lemma 4.3 p. 17, Section 4.2 Theorem 4.4 pp. 17–18, verbatim `card(B)` quote p. 18, `CC-BY-ND 2.0` p. 25, `https://lmcs.episciences.org/1230/pdf`); fixed `verify.py` L6 `1-28` -> `1-25`; `GREP_CLEAN` confirmed 0 leftovers.
3. **Polish:** Added the clarifying remark at `PROOF.md` L32 noting that the `q_0 = q` disjunct in Mode (B) is redundant since `(q_0, A', q_0) in R_infty` already witnesses `(q_0, A, q_0) in R_infty` with `A = A'`.

---

## 2. Mathematical Audit Summary (**PASS — 0 defects, 0 nits**)

- **Part 1 (Membership in $\mathbf{P}$):** Invariants (1)–(2) for $E[T]^+$ and $M[T, b] = E[T]^* \cdot E_{\mathrm{miss}}[T, b] \cdot E[T]^*$, Key Lemma exact loop test $(q'', S, q'') \in R'_i$ via concatenation of closed walks $W_b$ ($b \in \mathcal{B} \setminus S$, incl. $S = \mathcal{B}$ and $|\mathcal{B}| = 0$), monotone Rule (2) updates, and polynomial round/time bound ($\le |\mathcal{S}|(|\mathcal{B}| + 1)|Q|^2 + 1$ rounds) are completely airtight.
- **Part 2 ($\mathbf{P}$-Hardness from $\mathrm{mCVP}$):** Prefix-complement basis $|\mathcal{B}| = 3m + 1$, distinctness of all $m \le |Q| \le 2m$ states (plus $f_{\mathrm{acc}} = \emptyset$ in Mode A), $\mathrm{AC}^0 \subseteq \mathbf{L}$ computability, structural-induction Facts (1)–(3) ($\mathrm{DS}(d) \subseteq Q_{\le g}$, strict drop $h < g$, missing-bit witnesses, closed derivations entering every direct state with $\delta_{\mathrm{next}}$ sources in $Q_{\le g}$), strong induction over all four gate types (`0`, `1`, $\mathrm{OR}$, $\mathrm{AND}$ incl. $i = j$), and both acceptance modes (A) and (B) are completely airtight.
- **Scope note:** Accurately distinguishes explicit-input SOAs (answered here: $\mathbf{P}$-complete, matching VoR p. 18's $\log(\mathrm{card}(Q)) + \log(\mathrm{card}(\delta_{\mathrm{lim}})) + \log(\mathrm{card}(\delta_{\mathrm{next}}))$ / $\mathrm{NLOGSPACE}$ question) from succinct circuit-encoded SOAs ($\mathrm{PSPACE}$ per Demri–Rabinovich).

---

## 3. Verification Runs

- **Target verifier (Pass 2):** `.venv/bin/python -B -W error -u targets/demri-1009.5206-soa-pcomplete/verify.py` -> exit `0` (verbatim stdout):
  ```
  AST_AUDIT: PASS (zero floats, zero complex, zero ast.Div/FloorDiv)
  EDGE_CASES: 7/7 exact match (incl. 4-state non-loop diamond) -> PASS
  DIFF_TEST_POLY: 500/500 random SOAs (Invariants 1-2 all u,v,T,b + Key Lemma loops u==v + acceptance) -> 0 MISMATCHES
  MCVP_REDUCTION: 5 adversarial + 500 random 6-gate circuits (all gates, modes A & B) -> 0 FAILURES
  ALL CHECKS PASSED
  ```
- **Independent zero-shared-code check (`/tmp/audit4_demri_independent.py`):** exit `0` (`INDEPENDENT_DEMRI_AUDIT_PASSED`):
  - Independent AST audit of patched `verify.py` confirmed 445 lines, 0 floats, 0 complex, 0 `ast.Div`, 0 `ast.FloorDiv`.
  - Separate `frozenset`-based engine (zero bitmasks) verified deep $\omega^4 + 1$ nested limit tower, empty-$Q$ / empty-$\mathcal{B}$ edge cases, 4-state $u \neq v$ diamond, 200 random SOAs (Invariants (1)–(2) on all `(u, v, T, b)`, Key Lemma on all loops `u == v`, Modes A/B with and without `q_0 = q`), exhaustive 1..3-gate circuits (90 circuits), and 3 deep 8..10-gate adversarial circuits on exact gate-by-gate IH and Modes (A)/(B).
