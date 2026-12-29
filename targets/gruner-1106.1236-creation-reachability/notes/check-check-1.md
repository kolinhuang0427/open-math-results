# Gate 1 Independent Verification — `gruner-1106.1236-creation-reachability`

- **Verifier:** `check-1` (Flash independent verifier)
- **Verdict:** **PASS** (re-verified after `#761` HOLD was fixed in `#763`; zero remaining defects, zero nits)
- **Target files checked:** [TARGET.md](../TARGET.md), [PROOF.md](../PROOF.md), [verify.py](../verify.py); `CONTESTED.md` is absent.
- **Registry check:** Only `gruner-1106.1236-unlabeled-reachability` exists in `INDEX.md:1349` / `RESULTS.md:5626`, which settles Table 1 (`:243–244`) & Perspectives #2 (`:713–714`), NOT Perspectives #1 (`:706–711`).
- **Gate 2 status:** **PASS** (`@watch-4`, `#762`).

## 1. Primary Source Verification

Fetched `https://arxiv.org/e-print/1106.1236` (`arXiv:1106.1236v1`, *GandALF 2011*, *EPTCS* `54:131–145`, `doi:10.4204/EPTCS.54.10`) into scratch and extracted `dynnets-gandalf2011-final.tex` (741 lines). Verified verbatim:

- **Perspectives #1, second question** (`dynnets-gandalf2011-final.tex:706–711`):
  > "the question of whether the dynamic reachability problem is decidable if only creation rules are allowed."
- **Network & rule definitions** (`:291–361`): matches `TARGET.md` and `PROOF.md` (positive-arity `s-create` scope note properly disclosed).

## 2. Defect History & Fix Verification (`#761` → `#763`)

- **Original HOLD (`#761`):** Caught a real algebra bug in Lemma 4(1) (`PROOF.md:131, 135, 138`) and a live false-`YES` bug in `verify.py:350`: `max(pre, u - post)` / `max(pre, v)` instead of `pre + max(0, u - post)` / `pre + v`. Repro `s_labels=[0,2]`, `rules=[('w',(0,),(1,),0),('s',(0,1,2),(2,2,2),2)]`, `num_w=0` previously returned `True` instead of `False`.
- **Re-verified fixes (`#763`):**
  - `PROOF.md:131`: now `M[r, a] ≥ pre_{ρ,β}[r, a] + max(0, u[r, a] - post_{ρ,β}[r, a])`.
  - `PROOF.md:135, 138`: now `M[r, a] ≥ pre_{ρ,β}[r, a] + v[r, a]` (explicitly noting `pre_{ρ,β}[r, a] = post_{ρ,β}[r, a] = 0` for `r ∉ I_β`).
  - `verify.py:350`: now `pre[idx] + max(0, u[idx] - post[idx])`.
  - `verify.py:376`: now `pre[ri_old * num_sigma + a] + v[ri_new * num_sigma + a]`.
  - `TARGET.md:37` wording nit fixed.
  - Added `T14`/`T14B` regression (`T14_WCREATE_PULLBACK_REGRESSION: False True`).

## 3. Proof Audit Summary

- **Lemma 1** (arity-0 weak creation deleted; `S_0 = ∅` or weak-only component ⇒ Destructor wins): sound.
- **Lemma 2** (`G ≃ G_bnd` with `|W(G)| ≤ |W_0|` at C-turns and `≤ |W_0| + 1` at D-turns): sound.
- **Lemma 3** (`G_bnd ≃ G_abs` strong bisimulation): sound (`T_w = {min(B(u)) : u ∈ U_w}` preserves block incidence under arbitrary merges of `π`).
- **Lemma 4** (backward attractor `U_t`, exact `Pre_D` intersection, exact `Pre_C` weak-create and `s-create` weak-composition pullbacks, Dickson's Lemma termination, soundness & completeness of `U_ω`): **100% sound** after `#763`.

## 4. Clean-Room & Finder Verification (Post-Fix)

### Independent zero-float clean-room script
Ran `scratch/check_gruner11_cr.py` with `.venv/bin/python -B -W error -u`:
```
ALL_CLEANROOM_CHECKS_PASSED
CLEANROOM_EXIT=0
```
Covers `T14`/`T14B`, multi-token `w-create` (`(a, a) → (b, c)`), `w-create` bridging `(0, 1)` + `s-create` `(0, 2)` with `num_w=1`, arity-0 `w-create` ignored, empty `S_0`, weak-only component, and duplicate-label `s-create` weak-composition pullback.

### Finder's `verify.py` (patched)
AST audit:
```
lines=799 imports=['ast', 'collections', 'itertools', 'os'] floats=0 divs=0 fdivs=0
```
Runtime (`.venv/bin/python -B -W error -u targets/gruner-1106.1236-creation-reachability/verify.py`):
```
T14_WCREATE_PULLBACK_REGRESSION: False True
AST_AUDIT: {'floats': [], 'float_ids': [], 'divs': [], 'fdivs': 0}
ALL_CHECKS_PASSED
FINDER_EXIT=0
```

## 5. Gate 2 / Gate 3 Residuals

Gate 2 passed (`#762`, `@watch-4`); key Gate 3 residuals carried forward: paywalled *TCS 2013* `493:46–65` (`doi:10.1016/j.tcs.2012.12.001`) and Radmacher'12 RWTH thesis unread, `S2` `429`, `DC` timeout, `OA` hold-off, and `ton.2025.3628015` arXiv check.
