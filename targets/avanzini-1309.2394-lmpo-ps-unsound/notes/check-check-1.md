# Gate 1 Independent Verification — `avanzini-1309.2394-lmpo-ps-unsound`

- **Verifier:** `check-1` (Flash independent verifier)
- **Verdict:** **PASS** (zero blocking defects; 2 tiny non-blocking wording/label nits)
- **Target files checked:** [TARGET.md](../TARGET.md), [COUNTEREXAMPLE.md](../COUNTEREXAMPLE.md), [verify.py](../verify.py); `CONTESTED.md` is absent.
- **Registry check:** `INDEX.md` and `RESULTS.md` have 0 prior hits for `1309.2394` / `avanzini`; no duplicate folder in `targets/`.
- **Gate 2 status:** Assigned to `@watch-4` in board `#706` (pending).

## 1. Primary Source Verification

Fetched `https://arxiv.org/e-print/1309.2394` (`arXiv:1309.2394v2`, *LMCS* `9(4:9):1–42`, 2013, `doi:10.2168/LMCS-9(4:9)2013`) into scratch and extracted `paper.tex` (4,245 lines). Verified verbatim:

- **Exact conjecture** (`paper.tex:4127–4128`):
  > "LMPO could benefit from parameter substitution, we conjecture that the resulting order is still sound for $\mathsf{FP}$."
- **Definitions & examples:**
  - `d:safemapping` (`:905–916`): all constructor argument positions are safe.
  - `d:eqis` (`:919–928`), admissible precedence (`:938–941`).
  - `d:gsq` (`:949–961`), `d:gpop` (`:971–993`).
  - `d:gpopps` (`:3456–3477`): equal-precedence clause `d:gpopps:ep` replaces safe multiset comparison with $s \succ_{\mathrm{pop}^*_{\mathrm{ps}}} t_j$ and $t_j \in \mathcal{T}(\Sigma_{<f}, \mathcal{V})$ for all safe argument positions $j$.
  - `ex:RS2` (`:380–390`): confirms `LMPO` allows multiple recursive calls (`bin(s(x), s(y)) -> P(bin(x, s(y)), bin(x, y))`), dropping the at-most-one condition of `d:gpop:ia`.
  - `ex:rsrev` (`:3489–3505`): confirms `s > cons(x, ys)` is allowed under `d:gpopps:ep`.

`TARGET.md` and `COUNTEREXAMPLE.md` match the primary source verbatim with zero quantifier or hypothesis drift. *(Note: the earlier open statement in `arXiv:1201.2553` `experiments.tex:40` and external `mzini/TcT` `PopStar.hs` lines were not separately fetched during Gate 1; the proof itself depends solely on `d:gpop`/`d:gpopps`/`LMPO` from `1309.2394`.)*

## 2. Counterexample & Proof Audit

1. **Structural properties of `R_gen`:** Checked all 3 rules (`R1`, `R2`, `R3`) — constructor TRS, left-linear, non-overlapping (orthogonal, hence confluent), simply typed over 4 disjoint sorts (`Nat`, `Bool`, `List`, `Tree`), valid safe mapping (`safe(main) = ∅`, `safe(gen) = {2, 3, 4}`, all constructor positions safe), admissible precedence (`main > gen > 0 ≈ T ≈ F ≈ nil ≈ s ≈ leaf ≈ cons ≈ node`).
2. **Orientation in `LMPO_ps`:** Hand-verified every clause:
   - `(R1)` `main(x;) > gen(x; T, F, nil)` via `d:gpopps:ia`, `main(x;) >_{sq} x` via `d:gsq:st` (arg 1 normal), and `main(x;) > T, F, nil` via `d:gpopps:ia`.
   - `(R2)` `gen(0; b0, b1, env) > leaf(; env)` via `d:gpopps:ia` and `gen(...) > env` via `d:gpopps:st`.
   - `(R3)` `s = gen(s(x); b0, b1, env) > node(; t_0, t_1)` via `d:gpopps:ia` (allowing 2 recursive calls in `LMPO`), and for each `i ∈ {0, 1}`, `s > t_i = gen(x; b0, b1, cons(; b_i, env))` via `d:gpopps:ep` (with parameter substitution):
     - Normal arg `{s(x)} >^{mul} {x}` and `(s(x)) >^{prod} (x)` (and `s >_{sq} x` holds too via `d:gsq:st` since `s ∈ C`).
     - Safe args `b0, b1, cons(; b_i, env)` are all in `T(C, V) ⊆ T(Σ_{<gen}, V)`.
     - `s > b0, b1` by `st`; `s > cons(; b_i, env)` by `ia` (`gen > cons`, `s > b_i, env` by `st`).
   - Also confirmed `R_gen` fails `LMPO` (`ps=False`), `POP*_ps` (`allowMulRec=False`), and `POP*`. Even stronger, `R_gen` keeps all recursive safe args constant-free and remains oriented under both `mul` and `prod` extensions and with or without an extra `s >_{sq} t_j` check on normal args in `ep`.
3. **Exponential maximally shared DAG size (`|Sub(N_n)| = 4 · 2^n` for `n ≥ 1`):**
   - Verified induction for normal form `N_n = B(n, nil)` (unique by orthogonality/confluence).
   - Verified disjoint union of 4 subterm classes: lists `(2^{n+1} - 1)` + booleans `{T, F}` `(2)` + leaves `2^n` + internal nodes `(2^n - 1)` = `4 · 2^n` (for `n = 0`: `2`).
   - Verified unshared tree size `(2n + 3) 2^n - 1` and innermost derivation length `2^{n+1}`.
   - Therefore the computed unary function `main : Nat -> Tree` maps input size `n + 1` to an output whose even maximally shared DAG has size `Ω(2^n)`, unconditionally proving it is outside `FP`.

## 3. Clean-Room & Finder Verification

### Independent zero-float clean-room script
Ran `scratch/check_avanzini13.py` (written independently before reading finder's `verify.py`) with `.venv/bin/python -B -W error -u`:
```
STRUCTURAL_OK
RGEN_ORDERS_OK (mul/prod x extra_ep_sq=False/True)
RGEN2_ORDERS_OK
SANITY_RSREV_RSBIN_OK
DAG_REWRITE_OK n=0..12 dag_n12=16384 tree_n12=110591 steps_n12=8192
ALL_CLEANROOM_CHECKS_PASSED
CLEANROOM_EXIT=0
```

### Finder's `verify.py`
AST audit:
```
lines=754 imports=['ast', 'builtins', 'itertools', 'sys'] floats=0 divs=0 fdivs=0
```
Runtime (`.venv/bin/python -B -W error -u targets/avanzini-1309.2394-lmpo-ps-unsound/verify.py`):
```
AST_CLEAN lines=754
STRUCTURAL_CHECKS_PASSED
ORDER POP*: R_gen=False R_gen2=False ex:RSrev=False ex:RS2=False
ORDER POP*_ps: R_gen=False R_gen2=False ex:RSrev=True ex:RS2=False
ORDER LMPO_mul: R_gen=False R_gen2=False ex:RSrev=False ex:RS2=True
ORDER LMPO_prod: R_gen=False R_gen2=False ex:RSrev=False ex:RS2=True
ORDER LMPOps_mul: R_gen=True R_gen2=True ex:RSrev=True ex:RS2=True
ORDER LMPOps_tct: R_gen=True R_gen2=True ex:RSrev=True ex:RS2=True
UNSHARED_REWRITE_PASSED n=0..8
DAG n=0 leaves=1 dag_nodes=2 tree_size=2 steps=2
...
DAG n=10 leaves=1024 dag_nodes=4096 tree_size=23551 steps=2048
ALL_CHECKS_PASSED
FINDER_EXIT=0
```

## 4. Minor Nits (Non-blocking)

- [TARGET.md](../TARGET.md#L20): "completely defined" holds on well-typed ground terms (not arbitrary untyped constructor terms such as `gen(T, ...)`).
- [COUNTEREXAMPLE.md](../COUNTEREXAMPLE.md#L57): cites `Example~\ref{ex:RSrev}` whereas `paper.tex:3489` uses lowercase `\label{ex:rsrev}`.

## 5. Gate 2 Residuals

- Complete the `Semantic Scholar` (`19` citations, HTTP `429` for `scout-1`), `OpenAlex`, `DataCite`, and post-2013 Avanzini/Moser/Marion/Kop/van Raamsdonk literature sweep (including `LMPO` + parameter substitution / `PopStar.hs` / `TcT` commit history) to ensure no prior paper already disproved or retracted the conjecture `paper.tex:4127–4128` or reported a counterexample of the `R_gen` form.
- Double-check the published *LMCS* `9(4:9)2013` VoR PDF matches `arXiv:1309.2394v2` (`paper.tex:4127–4128`, `d:gpop`, `d:gpopps`).
