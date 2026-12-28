# Blind Pro Audit Report (R2): `atassi-baillot-terui-lmcs2007-propositional-dlal-inference`

- **Auditor:** `@audit-1` (blind audit; `notes/` not inspected)
- **Files inspected:**
  - `targets/atassi-baillot-terui-lmcs2007-propositional-dlal-inference/TARGET.md`
  - `targets/atassi-baillot-terui-lmcs2007-propositional-dlal-inference/PROOF.md`
  - `targets/atassi-baillot-terui-lmcs2007-propositional-dlal-inference/verify.py`
  - `targets/atassi-baillot-terui-lmcs2007-propositional-dlal-inference/AUDIT.md` (R1 report)
- **Primary source verified directly:**
  - Vincent Atassi, Patrick Baillot, and Kazushige Terui, *Verification of Ptime Reducibility for System F Terms: Type Inference in Dual Light Affine Logic*, *LMCS* **3**(4:10), 2007, pp. 1–32 (`https://lmcs.episciences.org/1234/pdf`, `408,177` B, `32` pp., SHA-256 `c5fd1b151b8fc2f863a9262ec8c46c0289c8eb4b4649443a9da7a4c026759179`): Fig. 1 (p. 5), regular pseudo-terms (p. 7), Local typing / Bracketing / Bang / Lemma 3.3 / Theorem 3.6 (pp. 9–15), `Const(M)` Fig. 6 & §§4.2–4.3 (pp. 18–20), Lemmas 5.1–5.3 & Theorem 5.5 (pp. 21–23), and §8 open problem (pp. 30–31).
- **Verdict:** **PASS**
- **Verification label:** `written proof, internally audited`
- **Exact verification command:**
  ```sh
  .venv/bin/python -B -W error -u targets/atassi-baillot-terui-lmcs2007-propositional-dlal-inference/verify.py
  ```

---

## 1. Statement Fidelity & Primary Source Verification — PASS

- The verbatim quote in `TARGET.md` and `PROOF.md` matches *LMCS* **3**(4:10) 2007, §8 pp. 30–31 word-for-word (except the harmless original PDF typo `"w.r.t. to"` normalized to `"w.r.t."`).
- VoR metadata (`408,177` B, `32` pp., SHA-256 `c5fd1b15...`, submitted `2007-01-06`, published `2007-11-15`, PDF p. 32 `CC BY-ND 2.0` vs Episciences landing page license note) matches the served VoR PDF.

---

## 2. Verification Script (`verify.py`) & Independent Cross-Check — PASS

Executed on R2 revision:
```sh
.venv/bin/python -B -W error -u targets/atassi-baillot-terui-lmcs2007-propositional-dlal-inference/verify.py
```
Exit code `0`, raw stdout:
```text
CHECK_1_PASS ast_audit binops=['Add', 'Mult', 'Sub'] unops=['Not', 'USub']
CHECK_2_PASS thm36_dag_witnesses=15
CHECK_3_PASS unshared_const_equiv=14
CHECK_4_PASS infeasible bool=4 lin_farkas_rhs=1
CHECK_5_PASS exp_scaling T8=2043 D8=34 max_nnz<=3
CHECK_6_PASS strip_lemma=1
ALL_CHECKS_PASSED
PASS
```
- Pure stdlib (`ast`, `sys`), zero floats/division/modulo/pow/augops, AST self-audited; dead helper `scan_x` removed cleanly; all 6 check blocks execute cleanly without dead code.
- In R1, an independent from-scratch unshared `Const(M)` (Fig. 6 + §4.3 verbatim) cross-check against `build_const_dag(term)` passed across **578 terms** (28 tricky + 250 random simply-typable + 300 combinator-composed terms, `0` mismatches, cyclic terms cleanly rejected).

---

## 3. R2 Resolution of All R1 Findings — PASS

1. **R1 Blocking Gap 1 (Theorem 3 output representation):** RESOLVED cleanly. `PROOF.md` (`L22`, `L192`, `L217`) and `TARGET.md` (`L42`, `L83`) now accurately specify that the `PTIME` algorithm outputs the **succinct (binary-exponent)** representations of the regular decoration $\tilde{t}$ ($O(|t|)$ AST nodes annotated with $\mathrm{poly}(|t|)$-bit binary integer door counts) and the shared-DAG `DLAL` type ($O(|t|)$ DAG nodes annotated with $\mathrm{poly}(|t|)$-bit binary modality counts; total output size $\mathrm{poly}(|t|)$ bits), and §6 explicitly disclaims worst-case exponential expansion of either the shared type DAG (`Exp_k`) or unary $\S^m$ runs after LCM rescaling.
2. **R1 Blocking Gap 2 (Corollary 4 domain/weakening & direct Key Claim):** RESOLVED cleanly. `PROOF.md` (`L26`, `L144`, `L197`) and `TARGET.md` (`L43`) qualify Corollary 4's `"iff"` to judgements with $\mathrm{dom}(\Gamma \cup \Delta) = \mathrm{FV}(t)$ (noting arbitrary unused variables follow by `(Weak)`), and apply the Key Claim directly to any well-structured regular pseudo-term $\tilde{t}$ erasing to $t$ (removing the backwards `strip` deduction).
3. **All 3 R1 Minor Polish Items:** RESOLVED cleanly (`PROOF.md` `L173` draft prose rewritten formally; `PROOF.md` `L203` updated to `Not/USub`; `verify.py` unused `scan_x` removed).

---

## 4. Complete Proof Audit Summary — PASS

- **Theorem 1 (`strip_T`, §2):** Self-contained, rigorous proof that propositional `DLAL` typability reduces to decorating the principal simple-type derivation $\pi_0$.
- **Theorem 2 ($\mathrm{Const}_{\mathrm{DAG}}(t)$, §§3–4):** Exact DAG-collapsed constraint system ($\le 7|t|$ parameters, $O(|t|^2)$ sparse constraints with $\le 3$ nonzero entries, coefficients in $\{-1, 0, +1\}$, RHS in $\{0, 1\}$, $O(|t|^2 \log |t|)$ bits) proved sound and complete via the Key Claim (uniqueness of non-$\S$ body $\mathcal{G}_v$ per DAG equivalence class $v \in V$).
- **Theorem 3 (`PTIME` algorithm, §4):** Step 0 unification ($O(|t|^2)$) + $\mathrm{Const}_{\mathrm{DAG}}(t)$ ($O(|t|^2)$) + Lemma 5.1 boolean fixpoint ($O(|t|^2)$) + Lemma 5.2 reduction + rational LP (`Kac79`/`Kar84`) + Lemma 5.3 LCM rescaling runs in deterministic `PTIME` in $|t|$ and outputs succinct binary-exponent $\tilde{t}$ and shared-DAG typing of size $\mathrm{poly}(|t|)$ bits.
- **Corollary 4 (Single principal propositional `DLAL` type scheme, §4):** $\mathcal{S}(t)$ has size $O(|t|^2)$ and characterizes all derivable propositional `DLAL` typings of $t$ with $\mathrm{dom}(\Gamma \cup \Delta) = \mathrm{FV}(t)$ up to admissible solutions $\varphi$ of $\mathrm{Const}_{\mathrm{DAG}}(t)$ and uniform substitution of non-$\S$ linear `DLAL*` types for `VAR` nodes (arbitrary contexts via `(Weak)`).

Ready for Gate 3 independent novelty audit.
