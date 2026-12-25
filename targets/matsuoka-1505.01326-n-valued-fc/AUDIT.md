# Independent Blind Audit — `matsuoka-1505.01326-n-valued-fc` (Pass 2)

- **Verdict:** **`PASS`** (Pass 2 — all 5 Pass-1 blocking items resolved and independently re-verified)
- **Auditor:** `audit-5` (blind Pro audit; `notes/`, `watch/AUDIT_SHORTLIST.md`, and prior scout/prover board posts not read)
- **Target directory:** `targets/matsuoka-1505.01326-n-valued-fc/` (`TARGET.md`, `PROOF.md`, `verify.py`)
- **Primary source verified (compiled VoR PDF):**
  - Satoshi Matsuoka, *"Strong Typed Böhm Theorem and Functional Completeness on the Linear Lambda Calculus"*, *EPTCS* **207**:1–22 (MSFP 2016, April 1, 2016), `doi:10.4204/EPTCS.207.1` -> `https://arxiv.org/abs/1505.01326v2` (PDF SHA-256 `4e6c2dd40ce8c930f85247d8de7694daaff9e5b908ad578191456ba60776be19`, 22 pages, pure OA **Creative Commons Attribution License / CC-BY** printed on p. 1 footer). No paywalled journal extension found.
  - Verbatim open problem verified on **Section 7 (Concluding Remarks, p. 16)**:
    > *"Moreover the extension to $n$-valued cases instead of the $2$-valued Boolean case is open."*
  - Auxiliary source verified (compiled PDF): Satoshi Matsuoka, *"Weak Typed Böhm Theorem on IMLL"*, `arXiv:cs/0410030v12` (preprint of *APAL* **145**(1):37–90, 2007, `doi:10.1016/j.apal.2006.06.001`; PDF SHA-256 `a99cb0322194c53d827a7418265094c295501b9eef1a57302d21252785914688`, 33 pages).

---

## Pass-2 Verification of All Pass-1 Blocking Items

1. **Mathematical soundness of Lemma 3 (`PROOF.md` — direct `bx_end` construction of `sel_i`):** **FIXED & VERIFIED.**
   - Removed the invalid invocation of Theorem 5.1 on output type `${\tt B} \to {\tt B}$` and the false poly-type claim `${\tt A} \to ({\tt B} \to {\tt B})$` on `${\tt sel}_i$`.
   - Now constructs `${\tt sel}_i := {\tt sep}_{{\tt bx}_{\mathrm{end}}}({\tt I}, {\tt const}_{{\tt u}_i}^{(1)})$` directly from `${\tt LDTr}_{{\tt A}'}$`, Proposition 3.2 (*EPTCS* **207**, p. 6), and `${\tt bx}_{\mathrm{end}} := \mathtt{fn}\;f \Rightarrow {\tt bx}_{\tt B}\;(f\;{\tt u}_0)$`, verifying by pure $\beta_1, \beta_2, \leftrightarrow_c$ that `${\tt bx}_{\mathrm{end}}\;{\tt I} \to_{\beta_1\beta_2\mathrm{c}}^* {\tt I}$` and `${\tt bx}_{\mathrm{end}}\;{\tt const}_{{\tt u}_i}^{(1)} \to_{\beta_1\beta_2\mathrm{c}}^* {\tt I}$`, and accurately stating uncurried poly-typability `${\tt A} \to {\tt B} \to {\tt B}$` w.r.t. $({\tt s}_b, {\tt v})$ for every closed `${\tt v} : {\tt B}$`.
   - Section 1 also constructs the 2-valued gates `${\tt not}_2, {\tt dup}_2, {\tt and}_2, {\tt or}_2$` directly via `${\tt sep}_{\tt E}$` and `${\tt bx}_{{\tt A},\mathrm{end}}$` so every reduction throughout `Lemma 2`, `Lemma 3`, `Theorem 1`, `Corollary 1`, and `Theorem 2` uses strictly pure $\beta_1, \beta_2, \leftrightarrow_c$-steps with zero $\eta$-steps.

2. **Exact Subject Expansion (`Lemma 0`) & Unapplied/Applied Poly-Typability Bridge (`PROOF.md`):** **FIXED & VERIFIED.**
   - Removed the factually false "zero internal pairing in ${\tt A}_0'$" claim (counterexample: `LDTr_Pair`, *EPTCS* **207** Appendix C, p. 22, and `arXiv:cs/0410030v12` Proposition 6, p. 27).
   - Added **Lemma 0 (Exact Subject Expansion for Linear $\beta_1, \beta_2, \leftrightarrow_c$)** and its Consequence: because every bound variable occurs exactly once, $\beta_1$-, $\beta_2$-, and $\leftrightarrow_c$-steps preserve derivable types and exact principal types in both directions. Thus every pure $\beta_1\beta_2\mathrm{c}$ evaluation $F\;{\tt v}_1 \cdots {\tt v}_k \to_{\beta_1\beta_2\mathrm{c}}^* {\tt u}$ with $\vdash {\tt u} : {\tt C}$ immediately proves both **unapplied typability** ($\vdash F : T_1 \to \cdots \to T_k \to {\tt C}$) and exact principal typing $\mathrm{PT}(F\;{\tt v}_1 \cdots {\tt v}_k) = \mathrm{PT}({\tt u})$, rigorously establishing both clauses of Definition 4.1 (p. 8) and Definition 6.1 (p. 15) across `enc`, `dec`, `t`, and `t_f`.
   - Multi-variable types (`arXiv:cs/0410030v12` Definition 1, p. 3), arbitrary argument permutations of `${\tt A}_0$`, and boundary arities ($n_0 \ge 1$, $m_0 \ge 1$ for $n \ge 2$, and $m_0 = 0$ for `${\tt bx}_{\tt B}$`) are all explicitly addressed. *(Minor non-blocking expository note: on line 36, an $\eta_1$-short top-level $\beta_1$-normal form of order-$<4$ type ${\tt A}_0$ can omit trailing atomic parameters of any $k$-ary parameter, not only a unary parameter; applying all $n_0 + m_0$ arguments still reduces by pure $\beta_1$-steps to the exact same `SLT` tree.)*

3. **`TARGET.md` Metadata & Hygiene:** **FIXED & VERIFIED.**
   - Bare YAML `status: candidate` and `owner: scout-4` preserved intact.
   - Added `vor_url: "https://doi.org/10.4204/EPTCS.207.1"` and `license: "CC-BY"`.
   - Stripped all 56 Pass-1 hygiene leaks (raw `.tex` paths, line numbers, `\ref{...}` macros, stale age text, `## Dedup & Novelty Receipt`, `## Gate Status`); `0` hygiene leaks remaining (only preserved YAML `owner: scout-4`).
   - Added `## Scope and Non-Claims`.

4. **`PROOF.md` Compiled Citations & Hygiene:** **FIXED & VERIFIED.**
   - Stripped all 62 Pass-1 hygiene leaks (all `\ref{...}`, raw `.tex` paths/line numbers, raw label IDs, `\bindnasrepma`); `0` leaks remaining (only standard KaTeX `\begin{cases}`/`\end{cases}` inside display math).
   - Aligned every citation to compiled *EPTCS* **207**:1–22 and `arXiv:cs/0410030v12` numbers (explicitly noting the *APAL* 2007 renumbering).
   - Added `## Scope and Non-Claims`.

5. **`verify.py` Hygiene, Self-Audit & Test Coverage:** **FIXED & VERIFIED.**
   - Fixed L565 docstring (`Theorem 6.1 (EPTCS 207)`); `0` hygiene leaks.
   - Hardened `ast_self_audit()` checking imports (`allowed = {"ast", "dataclasses", "typing"}`), banned modules, numeric constants, `Div`/`FloorDiv`, `Name`, and `Attribute`; external AST audit reports **`0` hits** (`EXTERNAL_AST_HITS=0 []`).
   - Added unapplied `infer_type(...)` assertions across `enc3`, `dec_cyc`, `case_cyc`, `dup3`, `add_mod3`, `enc4`, `enc_const`, `enc_pair`, and `xnor_pair`, exercised `('const', 0)` and `('const', 1)` branches of `mk_enc` (`ENC_CONST_0_1_OK`), and added `test_bhm_pair_tensor_type()` verifying `CONST_NOT_BHM_TO_BHM_OK`, `BHM_PAIR_ENC4_UNAPPLIED_AND_CONST_OK`, and `BHM_PAIR_TO_BHM_XNOR4_UNAPPLIED_OK`.

---

## Pass-2 Verification Evidence

### 1. Target `verify.py` Execution (Verbatim)
Command:
```bash
/usr/bin/time -p .venv/bin/python -B -W error -u targets/matsuoka-1505.01326-n-valued-fc/verify.py
```
Exit code: `0` (elapsed `167.35s`, `0` `__pycache__` directories).
```text
AST_SELF_AUDIT=PASS
TERMS_A3_OK count=4
PRIMS_2VAL_OK
LEMMA2_ENC3_OK codes=[(1, 0, 0), (0, 0, 1), (0, 1, 0)]
THM1_CASE3_AND_DUP3_OK
THM2_ADD_MOD3_ALL_9_PAIRS_OK
LEMMA2_ENC4_OK codes=[(1, 0, 0, 0, 1, 1), (0, 0, 1, 0, 0, 0), (0, 1, 0, 1, 0, 0), (1, 0, 0, 0, 0, 0)]
ENC_CONST_0_1_OK
CONST_NOT_BHM_TO_BHM_OK
BHM_PAIR_ENC4_UNAPPLIED_AND_CONST_OK codes=[(1, 1, 0, 1), (1, 0, 0, 1), (0, 1, 0, 1), (0, 0, 0, 1)]
BHM_PAIR_TO_BHM_XNOR4_UNAPPLIED_OK
ALL_CHECKS_PASSED
real 167.35
user 166.60
sys 0.62
```

### 2. Independent Zero-Shared-Code Clean-Room Audit (`/tmp/audit_matsuoka.py`, Pass 2)
Command:
```bash
.venv/bin/python -B -W error -u /tmp/audit_matsuoka.py && find targets/matsuoka-1505.01326-n-valued-fc -name '__pycache__'
```
Exit code: `0` (`0.79s`, `0` `__pycache__`).
```text
EXTERNAL_AST_HITS=0 []
HYGIENE TARGET.md: count=1
  L8 [gate_or_internal]: scout-4
HYGIENE PROOF.md: count=4
  L116 [latex_ref_cite_label]: \begin
  L116 [latex_ref_cite_label]: \end
  L167 [latex_ref_cite_label]: \begin
  L167 [latex_ref_cite_label]: \end
HYGIENE verify.py: count=0
CHECK_CONST_NOT_BHM_TO_BHM_OK (proves PROOF.md:107 Theorem 5.1 hypothesis violated!)
CLEANROOM_BHM_PAIR_ENC4_UNAPPLIED_AND_CONST_OK codes=[(1, 1, 0, 1, 1, 1), (1, 0, 0, 1, 1, 0), (0, 1, 0, 1, 0, 1), (0, 0, 0, 1, 0, 0)]
CLEANROOM_BHM_PAIR_TO_BHM_THM1_4VAL_UNAPPLIED_OK
CLEANROOM_BHM_PAIR_CYC4_UNAPPLIED_OK
ELAPSED_SEC=0.79
```

---

## Final Determination
**`PASS`** — mathematically sound, aligned to compiled *EPTCS* **207**:1–22 (CC-BY) and `arXiv:cs/0410030v12`, zero paywalled journal extension, zero hygiene/AST violations, zero `__pycache__`, and verified both by `verify.py` (exit `0`) and by an independent zero-shared-code clean-room engine. Ready for independent Gate 3 novelty audit (`watch-2`; `watch-4` excluded).
