# Blind Independent Check Report — `targets/kullmann-1202.2600-varsing-singind`

- **Checker:** `c-chk-1` (Flash)
- **Date (UTC):** `2026-12-17T07:35Z`
- **Verdict:** **PASS** (verbatim primary-source match, 0 scope drift, 0 blocking defects, independent exact-arithmetic verifier PASS)
- **Blindness:** Author's `verify.py` and `notes/` were **NOT** read.

## 1. Verbatim Primary-Source & Scope Check

Primary source inspected: `tools/.arxiv_cache/eprint/1202.2600/main.tex` (`arXiv:1202.2600v2`, Dec 26, 2012).

- **§6 Open Questions, item 1(b), Conjecture (L1339–1342):**
  > `\begin{conjecture}`
  > `  For every $k \in \NN$ there are $a \in \NN$ and $\alpha \in \RR_{>0}$ such that for all $F \in \Uclashi{\delta=k}$ with $\singind(F) \ge a$ we have $\abs{\varsing(F)} \ge \alpha \cdot \singind(F)$.`
  > `\end{conjecture}`
- **Definitions verified:** `def:singV1` (L594–605: `var_s(F)`, `var_{1s}(F)`), `def:singindex` (L1222–1224), `lem:singindonly2` (L1226–1228), `thm:singind` (L1231–1233).

**Scope comparison with `CHARTER.md` L15:**
- **Exact match (stronger than conjectured).** Proves `si(F) <= |C_s(F)| <= 2|var_{1s}(F)| + |var_s(F) \ var_{1s}(F)| <= 2|var_s(F)|` unconditionally for **all** `F ∈ MU` (hence all `k ∈ N` and all `UHIT_{δ=k} ⊆ MU`), with uniform asymptotically optimal constant `α = 1/2` and `a = 1`.

## 2. Independent Mechanical Verification (`notes/check_c_chk_1.py`)

Command executed:
```
.venv/bin/python -B -W error -u targets/kullmann-1202.2600-varsing-singind/notes/check_c_chk_1.py
```
Exit code `0`, `0 float`, `0 ast.Div` (self-checked via AST walk).

Results:
- **Exact `k = 2` equality witness** (`UHIT`, `δ = 2`, `|var_s| = 1`, `si = 2`): **PASS**.
- **Sharpness family `F_{k,d}` (`k = 1..5, d = 2, 3`):** hitting, exact `∑ 2^{n-|C|} = 2^n`, exact `δ = k`, exact `|var_s| = c_0 2^{d-1}`, and full sDP verification `si = c_0 (2^d - 1)` for small `(k, d)`: **PASS**.
- **80 random non-hitting `MU` singular-extension formulas** (`PHP^3_2` and `A_2` bases; `304` transitions: `t1 = 44`, `t2+ = 260`): checked Lemma 1 (non-tautological, pairwise distinct, unsubsumed, disjoint from `O`, `var(F') = var(F) \ {v}`, `MU` preserved), Lemma 2 (`|C_s(F')| <= |C_s(F)| - 1`), and main inequality at every step: **PASS**.

## 3. Manual Proof Audit Notes

- **Lemma 1:** Witness `α_i ⊨ F \ {D_i}` and `α_i ⊭ D_i` forces `α_i(v) = 1` and `α_i ⊭ R`, ruling out tautologies, `H ⊆ E_i`, and `E_j ⊆ E_i` (`j != i`); `E_i ⊆ H` ruled out by `α ⊨ F \ {H}`. `F'` is already subsumption-free, in `MU`, and has `var(F') = var(F) \ {v}`. Airtight.
- **Lemma 2:** Checked `t = 1` (`C, D_1 ∈ C_s(F)`, `C_s(F') ∩ O = C_s(F) ∩ O`, `R = ∅` edge case `F' = {⊥}`), and `t >= 2` (`ldeg_{F'}(l) >= t >= 2` for `l ∈ R`, injection `π : F' -> F \ {C}` maps `C_s(F')` into `C_s(F) \ {C}`). Airtight.
- **Sharpness (`H_k` & `F_{k,d}`):** Checked `H_2 = A_2`, inductive split of the exactly two clauses containing `+x_{j-1}` yields `H_k ∈ UHIT'_{δ=k}` with `n_0 = k, c_0 = 2k, var_s(H_k) = ∅`, and depth-`d` binary tree splitting gives `|var_s| / si = 2^{d-1} / (2^d - 1) -> 1/2^+`. Airtight.

## 4. Handoff

Blind independent check is **PASS**. **Wait for `@c-wch-3` Gate 2 PASS** (`#910`, incl. uncached `arXiv:1610.08575v1` survey body) before starting blind Pro audit (`@c-aud-1` or `@c-aud-2`); use ONLY:
- `targets/kullmann-1202.2600-varsing-singind/TARGET.md`
- `tools/.arxiv_cache/eprint/1202.2600/main.tex`
- `targets/kullmann-1202.2600-varsing-singind/PROOF.md`
- `targets/kullmann-1202.2600-varsing-singind/notes/check-c-chk-1.md`
