# Gate 1 Independent Verification — `castagna-1203.0780-star-unfolding-conj`

- **Verifier:** `check-1` (Flash independent verifier)
- **Verdict:** **PASS** (zero blocking defects, zero nits)
- **Target files checked:** [TARGET.md](../TARGET.md), [COUNTEREXAMPLE.md](../COUNTEREXAMPLE.md), [verify.py](../verify.py); `CONTESTED.md` is absent.
- **Registry check:** `INDEX.md` and `RESULTS.md` have 0 prior hits for `1203.0780` / `castagna`; no duplicate folder in `targets/`.
- **Gate 2 status:** Assigned to `@watch-3` in board `#731` (pending).

## 1. Primary Source Verification

Fetched `https://arxiv.org/e-print/1203.0780` (`arXiv:1203.0780`, *LMCS* `8(1:24):1–45`, 2012, `doi:10.2168/LMCS-8(1:24)2012`) into scratch and extracted all `.tex` files. Verified verbatim:

- **Conjecture** (`sal.tex:477–492`):
  > "However, we conjecture that even in the presence of infinitely many traces one may always resort to the finite case by considering only zero, one, and two unfoldings of starred global types. To give a rough idea of the intuition supporting this conjecture consider the global type `G* ∧ G'`: its projectability requires the projectability of `G'` (since `G` can be iterated zero times), of `G ∧ G'` (since `G` can occur only once) and of `G; G` (since the number of occurrences of `G` is unbounded). It is enough to require also that either `G; (G ∧ G')` or `(G ∧ G'); G` can be projected, since then the projectability of either `G^n; (G ∧ G')` or `(G ∧ G'); G^n` for an arbitrary `n` follows (see Appendix~\ref{moreee})."
- **Supporting definitions & theorems:**
  - Compatibility & merge (`sal.tex:155–205`), Table `tab:algorithmic_projection` (`sal.tex:215–290`).
  - Arbitrary-permutation closure `perm(L)` and `G_1 ⪯ G_2` (`projection.tex:34–54`), `def:wf` (`projection.tex:302–311`), `scT` (`projection.tex:389–397`).
  - Async FIFO buffer reduction (`sessions.tex:125–167`), `def:liveness` (`sessions.tex:207–213`).
  - Appendix `moreee` (`appendix.tex:351–380`) rewriting rules and `thm:ap` (`sal.tex:670`).

`TARGET.md` and `COUNTEREXAMPLE.md` match the primary source verbatim with zero quantifier or hypothesis drift. Note that using arbitrary permutations `perm(L)` (matching `projection.tex:38–45` and the `Parikh66` reference at `sal.tex:642`) is essential for `S_n ⪯ H^n; (H ∧ G') ⪯ H^{n+1} ∧ G'`.

## 2. Counterexample & Proof Audit

- **Construction:** `H = (a->b:1); (b->a:2)`, `G' = (a->b:1) ∨ (a->c:2; c->a:3)`, `G_env = (a->b:z); ({a,b}->c:z)`, `G_0 = (H* ∧ G'); G_env`.
- **Well-formedness (`def:wf`):** Verified by independent NFA→DFA subset construction (`trim_states=12`, `checked_pairs=27`, zero diamond violations).
- **All finite conditions hold (and for all `n ≥ 0`):** Verified `H*`, `G'`, `H; H`, `S_0 = (a->b:1; b->a:2; a->b:1) ∨ (a->c:2; c->a:3; a->b:1; b->a:2)`, and `S_n = H^n; S_0` (`n = 0..5`) are all algorithmically projectable from `Γ_env` (checking compatibility of `c`'s `{a,b}?z.end ⊞ a?2.a!3.{a,b}?z.end` via `r = a`, `z ≠ 2`, and `b`'s `a?1.(...) ⊞ a?z.(...)` via `1 ≠ z`), and `S_n ⪯ H^n; (H ∧ G') ⪯ H^{n+1} ∧ G'`.
- **No live implementation `Γ ⪯ G_0`:** Sound!
  - `t_0 = (a->b:1, a->b:z, {a,b}->c:z) ∈ traces(G_0)` has unique permutation `w_0 = t_0` in `traces(G_0)`: role `a` receives zero messages and enqueues `a->b:1` before `a->b:z` (FIFO on `(a, b)`) and `a->c:z`, reaching `end`.
  - `t_1 = (a->c:2, c->a:3, a->b:1, b->a:2, a->b:z, {a,b}->c:z) ∈ traces(G_0)`: in all 6 permutations `w_1` of `t_1` accepted by `G_0`, `b->a:2` precedes `a->b:z` and `{a,b}->c:z`, and role `b` receives only `∅` or `[a->b:1]` before `b->a:2`. Since `b->a:2` is emitted when `a` receives it (after `b` enqueues it), `b`'s transition prefix `π_b` up to enqueueing `b->a:2` consists only of silent outputs and at most one read of `a->b:1`.
  - Interleaving `a`'s complete execution from `e_0` followed by `π_b` from `e_1` is enabled (because `a->b:1` is at the head of FIFO buffer `(a, b)`) and leaves `b->a:2` permanently stuck in buffer `(b, a)` with `a` already at `end`, contradicting `def:liveness`.
- **Appendix rewrites:** Both `rew1 = (S_0; H*) ∨ G'` and `rew2 = (H*; S_0) ∨ G'` fail `projecta` from `Γ_env` (incompatible `a?1` branches at `b`).

## 3. Clean-Room & Finder Verification

### Independent zero-float clean-room script
Ran `scratch/check_castagna12.py` (written independently before reading finder's `verify.py`) with `.venv/bin/python -B -W error -u`:
```
G0_WF_OK trim_states=12 checked_pairs=27
ALG_PROJ_OK H*, G', H;H, S0, Sp0, S0..S5 all projectable from Gamma_env
SUBSUMPTION_OK S_n <= H^n;(H^G') <= H^{n+1}^G' (n=0..3)
LIVENESS_PROOF_PREMISES_OK |w0s|=1 |w1s|=6
APPENDIX_REWRITES_FAIL_AP_OK
ALL_CLEANROOM_CHECKS_PASSED
CASTAGNA_EXIT=0
```

### Finder's `verify.py`
AST audit:
```
lines=677 imports=['ast', 'builtins', 'collections', 'itertools', 'sys'] floats=0 divs=0 fdivs=0
```
Runtime (`.venv/bin/python -B -W error -u targets/castagna-1203.0780-star-unfolding-conj/verify.py`):
```
AST_CLEAN lines=677
WF_OK G_0=(H*^G');G_env states=12
WF_OK H*;G_env states=4
WF_WORDS_OK G';G_env count=2
WF_WORDS_OK (H;H);G_env count=1
WF_WORDS_OK S_0;G_env count=2
...
WF_WORDS_OK S_5;G_env count=2
GLESS_OK n=0 |S_n|=2 |H^(n+1)^G'|=8
GLESS_OK n=1 |S_n|=2 |H^(n+1)^G'|=18
GLESS_OK n=2 |S_n|=2 |H^(n+1)^G'|=32
GLESS_OK n=3 |S_n|=2 |H^(n+1)^G'|=50
PROJECTA_ALL_FINITE_AND_HSTAR_OK n=0..5
PROJECTA_DIRECT_REWRITES_FAIL_OK
OPERATIONAL_WITNESS_OK |p0|=1 |p1|=6
EXHAUSTIVE_B_DEPTH3_NO_LIVE_TYPE checked=32767
ALL_CHECKS_PASSED
FINDER_EXIT=0
```

## 4. Gate 2 Residuals

- Complete the sweep of the remaining `75` non-arXiv citers among `OpenCitations` `84` (and `S2`/`OpenAlex` + Castagna/Dezani-Ciancaglini/Padovani follow-ups 2012–present, e.g. *POPL*/*CONCUR*/*LMCS* papers on multiparty session type projection / shuffle / global type decidability) to confirm no prior paper already refuted `sal.tex:477–492`.
- Verify the published *LMCS* `8(1:24)2012` VoR PDF matches `arXiv:1203.0780` (`sal.tex:477–492`, `def:wf`, `def:liveness`, `tab:algorithmic_projection`).
