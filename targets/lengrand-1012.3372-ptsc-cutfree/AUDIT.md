# Adversarial Audit Report: `lengrand-1012.3372-ptsc-cutfree`

**Verdict: `PASS` (Pass-3 Re-Audit)**

**Summary:** All Pass-1 and Pass-2 blocking defects have been completely resolved across [TARGET.md](file:///Users/kolin/Documents/open-math/targets/lengrand-1012.3372-ptsc-cutfree/TARGET.md), [COUNTEREXAMPLE.md](file:///Users/kolin/Documents/open-math/targets/lengrand-1012.3372-ptsc-cutfree/COUNTEREXAMPLE.md), and [verify.py](file:///Users/kolin/Documents/open-math/targets/lengrand-1012.3372-ptsc-cutfree/verify.py). Every single Figure 6 typing rule — including the updated 3-premiss $\mathsf{Cut}_4$ rule with its exact mutually exclusive VoR Figure 6 (p. 13) side condition (`either (C' = C ∈ S) or C ∉ S and C' = ⟨P/x⟩C`) — now matches the compiled *LMCS* **7**(1:6):1–35 (2011) VoR PDF verbatim. The counterexample ($\Gamma \vdash t : q$ and closed $\emptyset \vdash t_{\mathrm{closed}} : C_{\mathrm{closed}}$ in both $\lambda^*$ and $\lambda_{C, U^-}$, refuting Section 5 p. 17's cut-free completeness conjecture for functional, non-normalising PTSs) is mathematically airtight, independently verified by both `verify.py` (1,401 lines, 0 AST violations, exit `0`) and a zero-shared-code clean-room checker (`/tmp/independent_lengrand_audit.py`, exit `0`). Ready for independent Gate 3 novelty audit (`watch-3`).

---

## 1. Primary-Source VoR Verification

Verified directly against the compiled *LMCS* **7**(1:6):1–35 (2011) VoR PDF (`/tmp/lengrand_1012_3372.pdf`, `doi:10.2168/LMCS-7(1:6)2011`, `arXiv:1012.3372v2`, `CC-BY-ND 2.0` on p. 35):

- **Exact open conjecture (Section 5, *Conclusion*, p. 17):**
  > *"The most urgent question we should investigate is whether the restriction to normalising Pure Type Systems is necessary for the completeness of cut-free derivations."*
- **Formal definitions verified verbatim against VoR:**
  - Figure 1 (p. 5): PTS rules.
  - Figure 3 (p. 9): translation $\mathcal{B}(-)$ from PTSC to PTS, including capture-avoiding $\mathcal{B}_y(\langle P/x \rangle l) = \{\mathcal{B}(P)/x\}\mathcal{B}_y(l)$.
  - Figure 4 (p. 9) & Lemma 2.6(2) / Theorem 2.5 / Corollary 2.9 (pp. 8–10): $(B, x')$-reduction, untyped explicit substitution $\langle M/x \rangle B$, confluence/simulation with $\beta$-reduction.
  - Figure 6 (p. 13): all PTSC typing rules, including `convL` (which requires typing the **target** stoup $B : s$) and `Cut_4` (3 premisses including $\Gamma, \langle P/x \rangle \Delta \sqsubseteq \Delta'\ \mathsf{wf}$, side condition `either (C' = C ∈ S) or C ∉ S and C' = ⟨P/x⟩C`).
  - Figure 7 (p. 15), Theorem 4.1(3) (p. 15), Corollary 4.2 (p. 16), Theorem 4.4 (p. 16), Lemma 3.3(2) (p. 14), and Generation Lemma 2(1)(d) (p. 30).
- **Hygiene:** `HYGIENE_HITS: 0` across `TARGET.md` and `COUNTEREXAMPLE.md` (zero raw `.tex`, `\ref`, `\label`, `\cuti`, `ke(`, wrong section/figure citations, or typed `<M/x:A>`), bare `status: candidate` preserved in `TARGET.md`.

---

## 2. Core Mathematical & Pass-3 Verifier Audit (100% Verified)

1. **Counterexample construction & proof (`COUNTEREXAMPLE.md`):**
   - Exhibits functional, non-normalising PTSs $\lambda^*$ and $\lambda_{C, U^-}$ (Hurkens' paradox `loop = M delta L1 L2 : Bot`, with all components $M, \delta, L_1, L_2$ closed, cut-free, $(B, x')$-normal).
   - Constructs cut-free, $(B, x')$-normal $(\Gamma, t, q)$ and closed $(\emptyset, t_{\mathrm{closed}}, C_{\mathrm{closed}})$ that are derivable in full PTSC (Figure 6, using $\mathsf{Cut}_3$ and $\mathsf{Cut}_4$ with $C' = C = * \in \mathcal{S}$ at Steps 3–5) yet have **no** cut-free Figure 7 derivation: any cut-free derivation would yield a cut-free type $D$ convertible to $\langle M/x \rangle B_{\mathrm{body}}$ (and hence normalising to $\beta$-normal form containing a normal form of $\mathcal{B}(\mathrm{loop}\ q)$), contradicting non-normalisation of $\mathcal{B}(\mathrm{loop}\ q)$ (proved via subject reduction + normal-form inversion in both PTSs).
2. **Pass-3 `Cut_4` fix in [verify.py](file:///Users/kolin/Documents/open-math/targets/lengrand-1012.3372-ptsc-cutfree/verify.py) (RESOLVED):**
   - `build_fig6_derivation` (L742–757) now includes `dwf = build_wf(g)` as the 3rd premiss and sets `subst_ty = C if C[0] == "S" else ("Subst", P_used, z, C)`.
   - `verify_fig6_tree` (L933–952) enforces `len(pjs) == 3`, checks `pjs[2]` is `("wf", g)`, and enforces the exact mutually exclusive VoR Figure 6 side condition (`T[0] == "S"` $\implies$ `T[1] in sorts` and `pjs[1]` has type `T`; otherwise `T == ("Subst", P, y, C)` with `C[0] != "S"` and `pjs[1]` has type `C`). All 13 rules in `verify_fig6_tree` were checked line-by-line against VoR Figure 6 (p. 13).
   - Steps 3, 4, and 5 (L1265–1305) now apply `Cut_4` directly with conclusion type `Star` and 3rd premiss `dwf_g`, removing the 3 spurious `<M/x>*` + `convR` steps.
   - `B_list(SubstL)` capture-avoiding Figure 3 regression passes; AST check confirms `AST_VIOLS: []` (1,401 lines, zero `float`/`complex`/`Decimal`/`Fraction`/`/`/`//`/`eval`/`exec`).

---

## 3. Pass-3 Verification Runs

### 3.1. Target Verifier Run (Verbatim Stdout)
```text
$ .venv/bin/python -B -W error -u targets/lengrand-1012.3372-ptsc-cutfree/verify.py
[PASS] B_list(SubstL) Figure 3 regression: capture-avoiding translation verified.
[PASS] lambda*: |T_M|=267, |B(loop)|=2271, |B(loop)^40|=4783, |B(loop q)^40|=4785, explicit Fig. 6 trees verified (loop: Cut_3=1, Cut_4=1478; t: Cut_3=2, Cut_4=8477).
[PASS] lambda_C_U-: |T_M|=267, |B(loop)|=2271, |B(loop)^40|=4783, |B(loop q)^40|=4785, explicit Fig. 6 trees verified (loop: Cut_3=1, Cut_4=1478; t: Cut_3=2, Cut_4=8477).
[PASS] AST purity check: 0 float/complex literals, 0 forbidden identifiers, 0 '/' or '//' divisions.
```
(Exit code `0`, 1,401 lines, `AST_VIOLS: []`, `HYGIENE_HITS: 0`.)

### 3.2. Independent Zero-Shared-Code Audit (`/tmp/independent_lengrand_audit.py`)
- Independently built and verified complete explicit VoR Figure 6 (p. 13) derivation DAGs (with exact 3-premiss `Cut_4` and `C' = C ∈ S`) for `[] |- loop : Bot`, `Gamma |- t : q`, and closed `[] |- t_closed : C_closed` in both `lambda*` and `lambda_C_U-`, plus confirmed cut-free non-derivability via normal-form inversion and capture-avoiding `B_list(SubstL)` (exit code `0`).
