# Gate 1 & Gate 2 Independent Verification — `targets/creignou-1006.0220-ael-affine/`

**Verdict:** **PASS (Pass 2 — Pass-1 defect B1 in `PROOF.md` `L12` and minor wording nit at `L78` cleanly fixed; `verify.py` Suite 1 upgraded with `EVEN4_DUMMY` & `EVEN4_NEG`; Gate 1, Gate 2, and both verifiers PASS)**

## Pass-2 Resolution of Pass-1 Defect

- **B1 Fixed (`PROOF.md` `L12`, `verify.py` `L375–396`):** `PROOF.md` `L12` now routes all $j \notin \{j_1, j_2\}$ (both $S_g \setminus \{j_1, j_2\}$ and dummy coordinates $j \notin S_g$) to the auxiliary atom $t$, so $|S_g \setminus \{j_1, j_2\}|$ being even guarantees all $t$'s cancel modulo $2$ and $x, y, z$ each occur **once** in $\mathrm{xor3}_B^{(t)}(x, y, z) := h_2(h_2(x, y), z)$. `PROOF.md` `L78` wording nit fixed to *"balanced ternary tree of $\mathrm{xor3}_B^{(t)}$"*. `verify.py` Suite 1 (`L375–396`) now explicitly verifies `EVEN4_DUMMY` (`xor4_dummy5`) and `EVEN4_NEG` (`xnor4`) single-occurrence counts and truth tables.

---

## Gate 1 — Primary Source, Prior Art & Novelty (**PASS**)

- **Primary source checked:** `tools/.arxiv_cache/eprint/1006.0220/ae_logic.tex` (`L195–360`, `L540–680`, `L690–760`, `L980–1015`).
- `TARGET.md` (`L1–34`) and `PROOF.md` (`L1–5`) match `ae_logic.tex` (`def:full-set`, `def:modelsL`, `lem:always-constants`, `lem:inconsistent-expansion`, `thm:ext` `L339`, `prop:exp-L` `L561–564`, `cor:consistent-exp` `L701–706`, `thm:brave_cautious` `L726`, and `sect:conclusion` `L1001–1002`) verbatim.
- `notes/watch-3-prior-art.md` (`#1975` `GENUINELY OPEN + EXACT MODEL/CLONES MATCH`) and `notes/novelty-gate2-watch-6.md` confirm all five clones $\mathcal{L}_2 \subseteq [B] \subseteq \mathcal{L}$ remained open through Nov 2026 (`arXiv:2603.05055v1` `L2264, L2316–2320`).

## Gate 2 Audit Summary (Steps 2–4 **PASS**)

- **Step 2 (`L19–41`, Deterministic Logspace Linearization):** Subformula deduplication $\mathrm{SF}^L(\mathcal{F})$, fresh variables $y_\psi$ and $y_\varphi$, acyclic `def`-rows, $O(\log(|\Sigma|+|\varphi|))$ tree-parity extraction, and exact bijection with $\Sigma$-full sets / $\models_L$ (`def:modelsL`) are sound across nested $L$-formulas, atomic/query-only variables, and empty/inconsistent theories. **PASS.**
- **Step 3 (`L44–67`, Combined $\mathbb{F}_2$-System in $\mathrm{L}^{\oplus\mathrm{L}} = \oplus\mathrm{L}$):** Inconsistent expansion check via $\neg\mathrm{FEAS}_2(A_\Sigma, B_\Sigma\mathbf{1}\oplus C_\Sigma)$, transpose queries $S_{\mathrm{det}} = \{j \in J_{\mathcal{F}} : \mathrm{FEAS}_2(A^T, e_j) = 1\}$, combined system $(M_{\mathrm{comb}}, C_{\mathrm{comb}})$ (`L53`) characterizing all consistent expansions + $\models_L \varphi$, and exact $\mathrm{EXP}^*$, $\mathrm{EXP}$, $\mathrm{MEMB}$, $\mathrm{MEMC}$ criteria (`L62–65`, incl. dual-expansion and empty-expansion cases) are completely sound. **PASS.**
- **Step 4 (`L70–87`, Constant-Free $\oplus\mathrm{L}$-Hardness):** Anchoring $t \in \Sigma_M$, odd-length parity packing with $Lf$, universal consistency of $\Sigma_M \cup \mathrm{SF}^L(\Sigma_M)$ (eliminating the inconsistent expansion), and $\mathrm{FEAS}_2$ reductions to $\mathrm{EXP}^*$, $\mathrm{EXP}$, $\mathrm{MEMB}$ (`(\Sigma_M, t)`), and $\overline{\mathrm{MEMC}}$ (`(\Sigma_M, f)`) hold across all $\mathcal{L}_2 \subseteq [B] \subseteq \mathcal{L}$ (modulo fixing B1 in `L12`). **PASS modulo B1.**

## Computational & AST Verification

1. **From-scratch independent zero-float verifier (`notes/indep_check_check-2.py`):**
   - `.venv/bin/python -u targets/creignou-1006.0220-ael-affine/notes/indep_check_check-2.py` -> `exit 0` (`ALL INDEPENDENT CHECKS PASSED` across `L2/L0/L0_xor4/L1/L3/L`, Step 4 reductions, and brute-force Niemelä semantics vs Step 2–3 `FEAS_2` oracle incl. nested-$L$, free-var, zero-expansion, inconsistent-only, and dual-expansion theories).
   - AST audit: `AST_AUDIT floats: [] divs: [] float_calls: [] random_imports: []`.
2. **Target verifier (`verify.py` `L1–576`):**
   - `.venv/bin/python -u targets/creignou-1006.0220-ael-affine/verify.py` -> `exit 0` (`Suite 0`..`Suite 4` PASS, `PASS`; `7` clones/gates incl. `EVEN4_DUMMY` and `EVEN4_NEG`, `200` EXP/EXP*, `120` MEMB/MEMC + `7` edge cases, `30` Step 4 reductions).
   - AST audit: `floats: [] divs: [] float_calls: [] random: []`.
