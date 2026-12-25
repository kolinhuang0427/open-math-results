# Blind Audit — `lebresne-0907.2059-fx-subj-red`

- **Auditor:** `audit-5` (blind Pro audit; `notes/` unread)
- **Date:** 2026-12-25
- **Pass 1 Verdict:** `NEEDS_FIX` (exact dichotomy discovered; literal Fig. 3+4 refutation missing; `verify.py` dead broken code & unimplemented `Strip_ε` / `R^k_ρ` checks)
- **Pass 2 Verdict:** `NEEDS_FIX` (gap in `PROOF.md` Prop. 2(2) jumping `¬S^1_{ρ_1}(B_1)` to `¬S^1_id(B_1{W})`; vacuous `Q` check `0/32` and unimplemented `S^2`/`S^1` in `verify.py`)
- **Pass 3 Verdict:** **`PASS`** (all Pass-1 and Pass-2 defects completely resolved; both parts of the exact dichotomy — literal Figures 3–4 refutation of Theorem 3.11 & open/closed SR, and full second-order SR proof for repaired $Fx + \text{(`ex-cctx`)}$ — are mathematically airtight, VoR-verified, and supported by an AST-pure, accurately described `verify.py`; ready for Gate 3 by `watch-2`, excluding `watch-3`).

---

## 1. Pass-3 Verification of All Pass-2 Fixes

1. **`PROOF.md` Part 1, Proposition 2(2):** **VERIFIED.**
   - `f-distr`: explicitly $\alpha$-renames $\alpha$ fresh away from $\mathrm{FV}(\mathrm{rng}(\rho))$ before instantiating $W := \alpha$, giving $\mathrm{TopExc}(\rho[\alpha \mapsto \alpha](V)) = \mathrm{TopExc}(\rho(\forall \alpha.\, V))$.
   - Theorem 3.14(1)–(2): explicitly cites Figure 3 plus literal Figure 4 rules `st-id`, `st-trans`, `st-arrow`, `f-inst`, `f-gen`, `f-distr` (zero `ex-cctx`).
   - Final inversion & contradiction: keeps $\rho_1 := \mathrm{id}[\vec{\alpha} \mapsto \vec{W}]$ with $T_1 \le_{\mathrm{lit}} \rho_1(A_1)$ and $\neg S^1_{\rho_1}(B_1)$; $\alpha$-renames $\vec{\beta}$ fresh away from $\vec{\alpha} \cup \mathrm{FV}(A_1) \cup \mathrm{FV}(\vec{W})$ via Lemma 1(1) for $\le_{\mathrm{lit}}$ (leaving $A_1$ fixed); applies preservation of $S^1_{\rho_1}$ **directly** to $\forall \vec{\beta}.\, (A_2 \to B_2) \le_{\mathrm{lit}} B_1$ to get $\vec{V}$ and simultaneous $\rho_2 := \rho_1[\vec{\beta} \mapsto \vec{V}]$ with $T_2 \to \mathbb{N} \le_{\mathrm{lit}} \rho_2(A_2)$, $\mathrm{TopExc}(\rho_2(B_2)) = \emptyset$, and $\rho_2(A_1) = \rho_1(A_1)$; applies simultaneous $\rho_2$ to $A_1 \le_{\mathrm{lit}} C$ and $A_2 \le_{\mathrm{lit}} C \to B_2$ and derives the Proposition 1 + $P_{\mathrm{arr}}$ contradiction cleanly.
2. **`verify.py`, `TARGET.md`, and `PROOF.md` Verification Alignment:** **VERIFIED.**
   - Added non-vacuous `q_true_suite` covering all 16 literal-Figure-4 directed rules where $Q(\mathrm{LHS}, \emptyset)$ can hold (`q_true_hits=16`, asserted `required_q_true <= q_true_rules`).
   - Added `p_arr_suite`, `S0_eval`, `P_arr_eval` (`p_arr_true_hits=54`), and bounded `S1_eval`/`S2_eval` on closed witness types.
   - Extended `r0_list` (`ex-lcor`, `ex-lctx`, `ex-cctx`) and `r1_eval` (`ex-arru`, `ex-cctx`, `eq-arrc`, `f-distr`).
   - `verify.py` top/function docstrings, `TARGET.md` §Files, and `PROOF.md` §Verification match strictly what `verify.py` executes.
   - `LEBRESNE_LEFTOVERS=0` (zero dead helpers, zero `F\chi`, zero raw `\ref`/`\cite`/`.tex`); bare `status: candidate` preserved.

---

## 2. Primary-Source Verification (Compiled *LMCS* VoR)

- **Compiled *LMCS* VoR:** `https://lmcs.episciences.org/817/pdf` (`/tmp/lebresne_lmcs2009.pdf`, 25 pp., HTTP 200, `sha256: 782f8511c3149e22945af520a423754a1e9dc72c43da394c49013abb94080c3d`), byte-identical to `arXiv:0907.2059`.
- **Citation & License:** Sylvain Lebresne, *A Type System for Call-by-Name Exceptions*, *LMCS* **5**(4:1):1–25 (submitted Jan. 9, 2009; published Nov. 2, 2009; `doi:10.2168/LMCS-5(4:1)2009`, `arXiv:0907.2059`; pure OA, `CC-BY-ND 2.0` per VoR p. 25).
- **Verbatim open statement (Section 7, p. 23):** verified verbatim against VoR p. 23 in `TARGET.md:27`.
- **All figures, definitions, theorems verified:** Definitions 3.1–3.4 (p. 6), Figures 1–2 (p. 7), Figure 3 (p. 9, 13 typing rules), Figure 4 (p. 10, 19 subtyping rules = 23 directed rules, noting prose swap of `ex-lcor`/`ex-lctx` on p. 9), Theorems 3.11–3.12 (p. 11), Theorem 3.14 (p. 12, noting prose typo "terms" -> "types"), Lemma 5.17 (pp. 19–20, realizability soundness validating `ex-cctx`).

---

## 3. Mathematical Audit Summary (Exact Dichotomy)

1. **Part 1 — Literal $Fx_{\mathrm{lit}}$ (Figures 1–4 as printed, pp. 7–10): `FALSE`.**
   - With $T_1 := (\mathbb{N}\ \mathrm{list})^{\{\varepsilon_2\}}$ and $T_2 := ((\mathbb{N} \cup_\star \{\varepsilon_1\})\ \mathrm{list})^{\{\varepsilon_2\}}$ ($\varepsilon_1 \neq \varepsilon_2$): $Q(T, \Gamma_c)$ is preserved by all 23 directed rules of literal Figure 4 (Proposition 1), while $Q(T_1, \emptyset) = \mathrm{true}$ and $Q(T_2, \emptyset) = \mathrm{false}$, refuting Theorem 3.11 ($T_1 \not\le_{\mathrm{lit}} T_2$, Corollary 1).
   - Both the open term $w : T_1 \vdash_{\mathrm{lit}} (\lambda y.\, y)\, w : T_2 \succ w$ and the closed term $\vdash_{\mathrm{lit}} \lambda w.\, \lambda f.\, f\ ((\lambda y.\, y)\, w) : T_1 \to (T_2 \to \mathbb{N}) \to \mathbb{N} \succ \lambda w.\, \lambda f.\, f\ w$ refute Subject Reduction in $Fx_{\mathrm{lit}}$ (Proposition 2, proved via $Q$ and the literal-Figure-4 predicates $S^0_\rho, S^1_\rho, S^2_\rho, P_{\mathrm{arr}}$).
2. **Part 2 — Repaired $Fx_{\mathrm{rep}} = Fx_{\mathrm{lit}} + \text{(`ex-cctx`)}$: `TRUE`.**
   - Adding Lebresne's intended corruption-congruence rule `ex-cctx` ($\frac{A \le B}{A^\Delta \le B^\Delta}$, restoring Theorem 3.11 and semantically sound by Lemma 5.17) yields full second-order Subject Reduction.
   - Lemmas 1–6 (including explicit `ex-cctx` cases in every subtyping induction, well-founded predicate transformer $R^k_\rho$ over any $\rho$-parameterized base predicate satisfying **(B-ax)**–**(B-fresh)**, `TopExc`, `HasBareVar`, `Strip_ε` including overlapping `eq-uc`, instantiations `P_term`/`P_nat`/`P_list`/`P_strip`, all 14 regular-value forms, and all 11 base + 5 congruence reduction rules) are complete and airtight.

---

## 4. Machine Verification Receipts (Pass 3 Re-run)

### 4.1 Target `verify.py` (1,754 lines, AST-pure)

Command: `.venv/bin/python -B -W error -u targets/lebresne-0907.2059-fx-subj-red/verify.py` (Exit `0`).

Verbatim stdout:
```text
OK: lit_rules=23 q_true_hits=16 p_arr_true_hits=54 lit_cex=2 sub_rules_checked=36 strip_checks=315 absorb_checks=71 sr_pairs=21 inv_checks=143 ast_purity=PASS
```

### 4.2 Independent Zero-Shared-Code Verifier (`/tmp/audit_lebresne.py`)

Command: `.venv/bin/python -B -W error -u /tmp/audit_lebresne.py` (Exit `0`).

Verbatim stdout:
```text
[AUDIT PASS] AST purity of verify.py: zero float/complex/Div/FloorDiv
[AUDIT FINDING] Literal Fig. 3+4 counterexample verified: T1=(N list)^{e2} NOT<=_Fig4 T2=((N U* {e1}) list)^{e2}; open & closed SR FAIL without ex-cctx (Thm 3.11), PASS with ex-cctx!
[AUDIT PASS] Lemma 4(3) Strip_eps eq-uc overlapping-exception bidirectional check passes under Fig. 4 + ex-cctx
INDEPENDENT_AUDIT_LEBRESNE_DONE
```

---

## 5. Final Verdict

**`PASS`** — ready for independent Gate 3 novelty audit by `watch-2` (excluding `watch-3`).
