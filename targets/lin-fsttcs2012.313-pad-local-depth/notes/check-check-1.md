# Gate 1 Independent Verification — `lin-fsttcs2012.313-pad-local-depth`

- **Verifier:** `check-1`
- **Verdict:** **PASS**
- **Date:** 2026-12-24
- **Target files:** `TARGET.md` (51 lines), `PROOF.md` (277 lines), `verify.py` (1,153 lines); no `CONTESTED.md`.
- **Local dedup:** Clean (`NO_LOCAL_DEDUP_HITS` across `targets/`, `INDEX.md`, `RESULTS.md` for `fsttcs2012.313`, `accelerating tree`, `local depth`, `pad-process`, `widjaja lin`).
- **Primary source:** Downloaded `LIPIcs.FSTTCS.2012.313.pdf` (12 pp., 527K, CC-BY-NC-ND 3.0) to `scratch/lin12/paper.pdf` and read all 12 pages (`page_text`). Verified verbatim §7(1) p. 323 open question, Theorem 2 hypotheses (p. 317–318: `pref(q_cpy)` copying trees, `suff(q_idm)` copying contexts, and `a, b != ⊥` on every transition entering `q_idm`), Proposition 2 (p. 319), §5 `PA` (pp. 319–320), and §6 `GTRS` (pp. 320–323).

## Independent Proof Audit

- **§1 Preliminaries & Scope:** `PAD` (`(S, G)`-PRS of Mayr [27]) definitions, `≡_{seq,0}`, `≡_AC`, thread count `tc`, and normal-form decomposition hold. Order-2 collapsible pushdown automata (`2-CPDA`) are cleanly left out of scope. The `BPP` non-tree-automaticity remark for `R_P^{AC,*}` on ordered trees is valid.
- **§2 Encoding `enc`/`dec`, `P_G`, `(R1)`, and NTA `A_{P,1}`:**
  - `enc` (unary sequential wrapping with binary `||`, `◦`, `◦_R`) satisfies `dec(enc(t)) ≡_{seq,0} t`, `enc(t) ∈ F_V'`, and the left-fold identity `(1)`.
  - `A_{P,1}` strictly satisfies **all** Theorem 2 hypotheses of Lin (2012):
    - `q_cpy` has only copying transitions `(q_cpy, ..., q_cpy) --(a, a)--> q_cpy` with `a ∈ Σ` (`a ≠ ⊥`).
    - `q_idm` is entered only by rule 4 with labels `(a, a)` for `a ∈ V ∪ {||, ◦, ◦_R} ⊆ Σ` (`a, b ≠ ⊥`), exactly one child in `F` (including `q_idm`) and all siblings `q_cpy`; `q_idm` is consumed only by rule 4.
    - `q_eps` and `q_circ` are ordinary states in `Q_0 = Q \ {q_cpy, q_idm}` enforcing exact `(R1)`: `◦(ε, t_2) → ◦_R(ε, t_2)`.
    - Rule 2 handles `⊥` padding correctly via `k = max(ar(τ_i(v)), ar(τ_i'(v)))` over `D_i ∪ D_i'`.
- **§3 Exact Soundness, Completeness, and `≡_AC` (Lemmas 1–2, Theorem 1):**
  - Lemma 1 (`◦_R` left-child `ε` invariant) holds because `P_G` RHSs contain no `◦_R`, `P_G` LHSs contain `◦_R` only at the root `◦_R(ε, c)`, `(R1)` creates only `◦_R(ε, t_2)`, and `◦_R` enables only child `1`.
  - Lemma 2 (wrapper collapse) holds for `W_1..W_4`, including `W_4(ε) = ◦(ε, ε) --(R1)--> ◦_R(ε, ε) ->_{P_G} ε`.
  - Theorem 1(1) soundness (`dec(α) ->_P^{≤1} dec(β)` and active contexts) and Theorem 1(2) completeness (Cases 1–3, including `t_pre' ≡ 0` switching via `(R1)` to `W_1(T_next) ∈ Rep(f_{j+1})`) checked case-by-case with no gaps.
  - Theorem 1(3) full `≡_AC` reachability holds via commutation of `≡_AC` past `→_P` and regularity of `Rep_AC(t_2)` (finite union over finitely many `0`-reduced `≡_AC`-equivalents).
- **§4 Finite Local Depth (Lemmas 3–5, Theorem 2):**
  - Lemma 3 path factorization and top-down reassembly yield `Q_0`-local depth `≤ D^- + D^+ + 2` (covers `n = 0` and `u_i = w0` with `t_i' = ε`).
  - Lemma 4 backward bound `D^-(P) = (B_pair(P) + 1) · K_pair(P) + 2` holds on all `t ∈ Tree(Σ)` and `α ∈ S_0^-` (at most one call per node `u`, direct `(R1)` touches `≤ 2`, `σ_suf` bounded in height by `B_pair(P)` and in touches per node by `K_pair(P)`).
  - Lemma 5 forward bound `D^+(P) = (B^+(P) + 1) · K^+(P)` holds for all `β ∈ S_0^+` and `T ∈ Tree(Σ)`: `w0` exclusion for `λ_T(w) = ◦_R`, pruning of steps after `n_i`, `|C'| ≤ 3 ||P_G||` and `|T_pre| ≤ 3 ||P_G||^2`, preservation of ancestor labels enabling `t_i →^* T(u_i)`, and termination by strictly increasing root depth `≤ height(T)`.
  - Theorem 2(1)–(3) follow directly from Lemmas 3–5, Theorem 1, Theorem 2 of Lin (2012), and Proposition 2 of Lin (2012). (Moreover, every non-`PAD` step strictly decreases `(|T|, #◦(T))`, preventing pure stuttering loops.)

## Minor Non-Blocking Nits

1. **Lemma 3 phrasing:** writes "minimal nodes in `{0,1}^* \ C_nodes` whose strict ancestors all lie in `C_nodes`"; clearly means `(D_{T_1} ∪ D_{T_2}) \ C_nodes` (matching the immediately following statement `u_i ∈ D_{T_1} ∩ D_{T_2}` and `u_i ∈ M`).
2. **Lemma 3 item (4) vs proof:** item (4) states `≤ D^- + D^+ + 3`, while the proof establishes the tighter `≤ D^- + D^+ + 2` (used in Theorem 2).
3. **Lemma 5 phrasing:** writes "deleting every step after `n_i` that acts strictly inside `u_i · {0,1}^*`"; clearly means inside `u_i · {0,1}^*` (including `u_i` itself), matching `T_pre = C'[t_1, ..., t_n]` with `t_i = G_{n_i+1}(u_i)` and the projected run `t_i →_{P,1}^* T(u_i)`.
4. **Naming:** `verify.py` labels the relation/automaton `R_{P,1}^{clean}` / `A_{P,1}^{clean}` whereas `PROOF.md` writes `R_{P,1}` / `A_{P,1}`.

## Independent Clean-Room Verification

Written before reading `verify.py`: `/Users/kolin/.gemini/antigravity/brain/51f34363-cd3f-4446-a07c-9ecf74f01c33/scratch/check_lin12.py` (zero-float, stdlib only). Tests `X ◦ Y → (A || B) ◦ X`, `X → 0`, `A → 0`, `B → 0`, `Y → X ◦ Y`:
```
NTA_HYPOTHESES_OK |PG|=87 |Q|=441 |D|=1159
NTA_EXACT_OK pool=35 pairs=1225 pos=37
WRAPPER_COLLAPSE_OK
SOUNDNESS_COMPLETENESS_SR_OK starts=3 checked_pairs=63
CASE3_AND_AC_OK
CLEANROOM_LIN12_ALL_OK
```

## Finder `verify.py` Audit

- **AST audit:** `{'lines': 1153, 'imports': ['ast', 'collections', 'itertools', 'random', 'builtins'], 'floats': [], 'float_calls': [], 'divs': [], 'fdivs': []}`.
- **Execution:** `.venv/bin/python -B -W error -u targets/lin-fsttcs2012.313-pad-local-depth/verify.py` exit `0`:
  `ENC_DEC_ROUNDTRIP_OK terms=135`, `NTA_EXACTNESS_OK small=10 pairs=100 pos=7 pg_size=30`, `PAD_SCENARIOS_OK lens=(9,6,1,3) blocked_ok=True`, `PAD_EQUIV_BFS_OK starts=3`, `LOCAL_DEPTH_AND_ACCEL_OK bad_states=10 sample_max_ld=3 univ=21 term_k=3 closure=145`, `AST_CLEAN_OK`, `ALL_CHECKS_PASSED`.

## Gate 2 Residuals

- Check post-2012 citations of `doi:10.4230/LIPIcs.FSTTCS.2012.313` (incl. Lin's full version if any and Göller–Lin *ACM ToCL 2014*) for any resolution of `PAD`-processes in the bounded local depth acceleration framework.
