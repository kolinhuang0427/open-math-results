# Targeted Adversarial R2 Re-Audit (`audit-3`, Pro `auto`, Independent of `audit-1`)

- **Target:** `cao-1403.1515-interval-editing-fpt` (`arXiv:1403.1515v2` / *SODA 2016* / *CSR 2023* `2001.06867v2`)
- **R1 Adversarial Report:** `notes/audit-3-adv.md` (`5a442e199caf7ecb3249b7807bf7d4f82bd0d6fd954cf45d5baae1caecdfc7ec`)
- **Audited R2 Inputs (blind to `audit-1`):**
  - `TARGET.md` (`a786c257addbe9fd3f9178384d14383fe6ea76a64ec77f388998991f9e29bbfe`, unchanged)
  - `notes/attack-1-proof.md` (`2795b045708008bbb2d12494bdea3edeb1050c341ca72c91e2f85ec5415019ad`, updated from `2434ebe1`)
  - `notes/attack-1-verify.py` (`7c89c85ae0f9b09e8cebc972bbf5d6e4fb21949e0b03ad94b86c071ddaabec54`, updated from `f44eb635`)
- **Date:** `2026-12-29`

## Verdict: **`ADV R2 PASS`**

- **Exact label:** `"written proof, internally audited"` (with exact zero-float AST-audited verification via `attack-1-verify.py`).
- **R1 Breaks Remaining:** `0` (`A1–A5` all verified closed cleanly).
- **New Counterexamples / Regressions Found:** `0` across fresh adversarial fuzzing (wrap-around `span_C`, boundary $\ell_{\mathrm{use}} \in \{\ell_L + 1, \ell_R - 1\}$ left+right `7/24` splicing on $\dag_d$ & $\ddag_d$, 79-vertex $\ddag_3$ mixed `del+add` olive-ring, 66-vertex non-proper nested NHCAG + $C_4$, 100 random split graphs + 150 random general graphs head-to-head vs exact B&B).

---

## 1. Closure Verification of All R1 Adversarial Breaks (`A1–A5`)

| ID | R1 Break | R2 Fix in `attack-1-proof.md` (`2795b045`) & `attack-1-verify.py` (`7c89c85a`) | R2 Status |
|---|---|---|---|
| **`A1`** | Fact 2.1(4) (`L71`) nondecreasing `(left, right)` put `[1,10]` before `[3,7]` (18v prime chordal CEX breaking Thm 3B Step 1(iii)). | Replaced by exact circular bag-span `span_C(s) = |I_C(s)|` minimization (`attack-1-proof.md:L76–82`), with $O(\deg_Q(s))$ shifted-arc linearization and exact order-independence justification; regression-tested on 16v, 18v, and 30-bag wrap-around cases (`attack-1-verify.py:L2829–2858`). | **CLOSED.** Independently fuzzed across `100` random wrap-around olive-rings (`C = 18..30`, crossing bag `0`). |
| **`A2`** | Fact 2.1(3) & Step 2.3 omitted `rising sun` ($n=7, Q - SI(Q) = K_4$, no `net`/`sun`). | Added complete, self-contained 3-case split-graph AT proof (`attack-1-proof.md:L70–75`) yielding `net` ($6$), `rising sun` ($7$), or `sun` ($6$), and updated Step 2.3 (`L365`) to $\le 7$ modules / $\le 21$ pairs; regression-tested on `rising sun`, blown-up `rising sun` ($N=11, \mathrm{opt}=2$), and true `whipping top`. | **CLOSED.** All 3 AT cases verified algebraically airtight; `100` random split graphs (`n=7..9`) matched exact B&B `100/100`. |
| **`A3`** | Thm 3B Step 4 Rule (4) wrong $\eta$-bound $\phi_L(\ell_{\mathrm{use}} - \tfrac{2}{3})$ dropped uncut edges $M_i \times m_x$ on $\ddag_d$ (`cost=14` vs `10`). | Replaced with exact rational centers $\phi_L(\ell_{\mathrm{use}} - \tfrac{7}{24})$ ($M_i \in X_{\mathrm{use}}$) and $\phi_R(\ell_{\mathrm{use}} + \tfrac{7}{24})$ ($M_i \in Y_{\mathrm{use}}$) (`attack-1-proof.md:L313–324`), using exact ordering $-\frac{16}{24} < -\frac{8}{24} < -\frac{7}{24} < -\frac{6}{24}$; regression-tested on both left and right $\ddag_d$ instances (`fixed=10` vs `buggy=14`). | **CLOSED.** Independently verified via exact `Fraction` splicing across `12` asymmetric $\dag_d$/$\ddag_d$ cases incl. tightest Subcase 2b boundaries $\ell_{\mathrm{use}} = \ell_L + 1$ and $\ell_{\mathrm{use}} = \ell_R - 1$. |
| **`A4`** | `attack-1-verify.py` returned `None` (FALSE NEGATIVE) on 76v olive-ring ($g=25 \ge 24$, $\mathrm{opt}=2$: `1 del + 1 add`) + non-minimal `whipping top`. | Updated `fpt_interval_editing` (`attack-1-verify.py:L2088–2236`) to run Step 3 ($SP(Q) \neq \emptyset$, min `span_C`) BEFORE Step 4.2, use exact maximal bags `K_a, K_b`, and enforce strict minimality of all $7$ $\mathcal{F}_{LI}$ obstructions (true `whipping top` at `L2400`). | **CLOSED.** Both 76v $\dagger_3$/$\dagger_4$ olive-rings pass (`1 del + 1 add = 2`), plus new 79v $\ddag_3$ olive-ring and 66v non-proper nested NHCAG + $C_4$ pass cleanly! |
| **`A5`** | Thm 3B Step 3 (`L250`) justified $[\pi_L, \pi_R] \subseteq I^*_v$ via $u_0, v_0$ instead of Step 2's $b_{p+2}, b_{q-2}$. | Tightened Step 2 (`L235`) and Step 3 (`L255–261`) with the full strict endpoint chain $r^*_{b_{p+2}} < r^*_{b_{p+3}} < \ell^*_{u'_0} < \pi_L < r^*_{u'_0} < \ell^*_s < r^*_s < \ell^*_{v'_0} < \pi_R < r^*_{v'_0} < \ell^*_{b_{q-3}} < \ell^*_{b_{q-2}}$ using single vertices $u'_0 \in u_0, v'_0 \in v_0$ (also tightened Subcase 2b path `L333–337` to $b_{p+4} \dots b_{14k+11} \subseteq V_{\mathrm{in}} \cap P_L$). | **CLOSED.** |

---

## 2. Mechanical Verification & Fresh Adversarial R2 Stress Tests

### 2.1 Verifier Re-Execution & External AST Audit (`notes/attack-1-verify.py` `7c89c85a`)
Command: `.venv/bin/python -B -W error -u targets/cao-1403.1515-interval-editing-fpt/notes/attack-1-verify.py` (exit `0`, empty stderr):
```text
AST_SELF_AUDIT=PASS nodes=28100 | REC_VS_LB=307 | THM1A_CLIQUE_MODS=25 | LEM1BP_COND_MODS=106 | THM2P_NHCAG_MODELS=40 BB=6 | THM3A_IDENTITY_AND_MINCUT=388 | THM3B_CAW_MIXED=8<add=10<del=104 RAND=100 | PI_SPLICE=13<=15(W=7) | E2E_FPT_VS_BB=88 | AUDIT_REG=5 | ALL_CHECKS_PASSED
```
External AST audit: `3034` lines, `imports=['ast', 'collections', 'itertools', 'os', 'random', 'sys']`, `from_imports=[]`, `floats=[]`, `true_divs=0`, `trailing_nl=True`.

### 2.2 Fresh Adversarial R2 Suite (`adv_hunt_r2.py` in conversation scratch dir; repo untouched)
Verbatim stdout (exit `0`):
```text
FUZZ_WRAPAROUND_SPAN=PASS trials=100
FUZZ_7_24_BOUNDARY_SPLICING=PASS cases=12
TEST_3A_DDAG_OLIVE_RING=PASS N=79 opt=2
TEST_3B_NONPROPER_NHCAG_STEP42=PASS N=66 g=24 opt=2
TEST_3C_SPLIT_AND_GEN_E2E=PASS split=100 gen=150
```
- **Wrap-around `min span_C(s)` (`100` trials):** Linearized shifted-arc formula matched brute-force bag intersection on every wrap-around pendant (`C = 18..30`), guaranteeing zero strict sub-arcs.
- **Boundary `7/24` splicing (`12` exact `Fraction` cases):** Verified $\dag_d$ & $\ddag_d$, $\ell_{\mathrm{use}} \in \{\ell_L + 1, 5, \ell_R - 1\}$, both $M_i \in X_{\mathrm{use}}$ and $M_i \in Y_{\mathrm{use}}$, exact intervality and exact edit count on $(V_{\mathrm{in}} \cup Z_{\mathrm{verts}})$.
- **Monster long-hole olive-ring & non-proper NHCAG:** 79-vertex $\ddag_3$ olive-ring ($g = 25 \ge 24$, genuine mixed `1 del + 1 add = 2`) and 66-vertex non-proper NHCAG (nested arcs `(2,5) > (3,4)` & `(18,21) > (19,20)` + simplicial $C_4$, $g = 24$, $\mathrm{opt} = 2$) both solved exactly (`k=1 -> None`, `k=2 -> valid 2-edit`).
- **Head-to-head E2E vs. exact B&B:** `100` random split graphs (`n = 7..9`) + `150` random general graphs (`n = 6..7`) — `250/250` exact match with zero discrepancies.
