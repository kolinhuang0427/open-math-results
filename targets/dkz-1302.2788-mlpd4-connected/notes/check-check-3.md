# Independent Zero-Float & Raw CP-SAT Verification (`check-3`)

**Target:** `targets/dkz-1302.2788-mlpd4-connected/`  
**Verdict:** **PASS** (zero gaps, zero flaws, zero typos!)  
**Date (UTC):** 2026-12-13  

## 1. Primary-Source Verbatim & Dedup Check

- **`origin/main:RESULTS.md`:** `0` collisions (`1302.2788`, `dereniowski`, `kubiak`, `zwols`, `mlpd`, `minimum length path decomposition`).
- **`tools/.arxiv_cache/eprint/1302.2788/PATH.tex` L267:** Exact verbatim match (*"The most immediate open question is the complexity status of the minimum-length path decomposition of width $k=4$ for connected graphs."*).
- **Scope exclusions (`TARGET.md` L41–44, `PROOF.md` L20):** Honestly excludes `PATH.tex` L267–269 (`k <= 3` low-degree algorithms, approximations / width–length trade-offs, and `2`-connected subclasses).
- **Coverage note:** Verified locally against `arXiv:1302.2788v1` (`PATH.tex`); *JCSS* **81**(8) (2015) PDF not inspected here.

## 2. Independent Zero-Float & Raw CP-SAT Verification (`notes/check-check-3.py`)

Written strictly from `1302.2788v1` and `PROOF.md` definitions **before** reading or running `verify.py`. Pure Python stdlib `int` + `ortools` CP-SAT (AST-verified: `floats: []`, `div_ops: 0`, `float/Decimal: []`).

Command:
`.venv/bin/python -B -W error -u targets/dkz-1302.2788-mlpd4-connected/notes/check-check-3.py` -> **exit 0, `CHECK-3 ALL CHECKS PASSED`**
- **Zero-assumption raw-graph CP-SAT (`a[v] <= b[v]` interval encoding, `max(a[u], a[v]) <= min(b[u], b[v])`, `sum_v x[v,t] <= 5`, lossless path-reversal break `a[K5_0[1]] <= a[K5_end[1]]` only — NO Lemma 2/3/4 assumptions!):**
  - `YES_m1_b3_111` (`|V|=25, ell=7`): `YES`, `ell-1=6 UNSAT`.
  - `YES_m1_b4_211` (`|V|=29, ell=9`): `YES`, `ell-1=8 UNSAT`.
  - `YES_m2_b2_1111` (`|V|=31, ell=9`): `YES`, `ell-1=8 UNSAT`.
  - `YES_m2_b2_22` (`|V|=33, ell=11`): `YES`, `ell-1=10 UNSAT`.
  - `NO__m2_b2_31` (`|V|=33, ell=11`): `NO`, `ell+1=12 SAT`.
  - `NO__m2_b3_222` (`|V|=40, ell=14`): `NO`, `ell+1=15 SAT`.
- **Completeness witnesses on strict `3-Partition` instances (`b/4 < w_i < b/2`, raw PD axioms verified):** `m2_b10` (`|V|=93, ell=39`), `m3_b10` (`|V|=133, ell=57`), `m4_b15` (`|V|=253, ell=115`).

## 3. Line-by-Line Audit of `PROOF.md`

- **L28–35 (Facts 1–2, Prop. 1 `NP`-membership):** Sound (non-redundant PD has `r' <= 2|V| + 1`).
- **L41–67 (Construction & Observation 1):** Sound (`|V| = 4mb + 13`, `|K| = 3 - 2m + 2mb = ell`, connected, simple, `s`-free bookends `K_5^0, K_5^{m+2}`).
- **L73–97 (Lemma 1 completeness):** Sound (exact bag size `5`, contiguous intervals for `s, a_1, b_j, a_{j+1}, b_{m+1}, p_{j,t}, u_{i,q}, v_{i,q}, z_{i,q}`).
- **L103–112 (Lemma 2 monotonic backbone & hub trapping):** Sound (non-monotonic case contradicts Fact 1 via `Q_{\alpha,\beta}` / `Q_{\beta,\gamma}` disjoint from `s` and the intervening `K_5`; `s` trapped strictly inside `(c_0, c_{m+2})`).
- **L114–129 (Lemma 3 exact 1-clique-per-bag bijection):** Sound (`s` + `v_{back}` + `|K^\circ \cup (K')^\circ| >= 4` gives `|X_t| >= 6 > 5`; `|K| = ell` forces `ell' = ell` and exact bijection).
- **L131–145 (Lemma 4 soundness):** Sound (each `H_i^\circ` sits in one open interval `(c_{j(i)}, c_{j(i)+1})`; each edge of `P_b^j` shares a bag with a unique `C_3^{i,q}` strictly inside `(c_j, c_{j+1})`, yielding `\sum_{i in S_j} w_i = b`).

## 4. Finder's `verify.py`

Run after independent check:
`.venv/bin/python -B -W error -u targets/dkz-1302.2788-mlpd4-connected/verify.py` -> **exit 0, `ALL CHECKS PASSED`** (`11/11` raw `Cadical195` SAT/UNSAT incl. sharp `L-1`/`L+1`, `8/8` strict `3-Partition` completeness witnesses up to `m=5, b=25, |V|=513, ell=243`).  
AST check on `verify.py`: `floats: []`, `div_ops: 0`, `float/Decimal: [242]` (line 242 is `isinstance(node.value, float)` inside `verify_ast_zero_float()` itself).
