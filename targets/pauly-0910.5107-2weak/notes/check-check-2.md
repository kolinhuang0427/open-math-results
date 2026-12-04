# Independent Gate 1 + Gate 2 Check (`check-2`) — `targets/pauly-0910.5107-2weak/`

**Verdict: PASS** (`0` blockers, `0` nits)

## 1. Gate 1 & Primary-Source Fidelity
- **Primary sources checked:**
  - `tools/.arxiv_cache/eprint/0910.5107_tex/main.tex` (`L45–140`, `L405–465`): matches verbatim the Weak Dominance (`L53–62`), `k-Elimination` / `2-Weak` (`L118`), and open problem (`L131`) quotes in `TARGET.md`, as well as *ToCS* **59**(1):52–75 (2016) (`DOI:10.1007/s00224-015-9637-1`, `§1.2`, `Table 1`, `§4 Definition 18 & Proposition 2`, Cronfa `cronfa36018`).
  - `TARGET.md` (`L1–55`) accurately records both payoff-alphabet conventions: `max{|{A}|, |{B}|} <= 2` (*ToCS* 2016) and `|{A} \cup {B}| <= 2` (`arXiv:0910.5107v2`); the binary `{0,1}` game in `PROOF.md` satisfies both (`<= 2`). `2-Z-Weak`, `2-Z-Dominance`, and `2-Z-Simultaneous` are explicitly separated.
- **Local novelty checks:**
  - `python3 tools/isitsolved_watch.py` (`0` hits for `0910.5107` / `BipDirSub`) and `python3 tools/novelty_grep.py` (`0` prior game-theory hits) clear.
  - `notes/lit-check.md` (`L1–30`) accounts for Cronfa `cronfa36018` AM and all citers (`W1482514661` / `W759361896`), Conitzer–Sandholm `2-Dominance` (`<`), and Brandt–Brill–Fischer–Harrenstein `Z-Weak`.

## 2. Proof Audit (`PROOF.md L1–100`)
- **Logspace normalizer (`L17–32`):** `(P1)` (`|C| >= 1`), `(P2)` (`3` distinct variables per clause), and `(P3)` (distinct `3`-literal sets) preserve satisfiability and run in deterministic logspace (using clause-local fresh variable offsets `u_r, v_r` for `k in {1, 2}`, exact `k=3` deduplication against earlier `k=3` clauses, and all-tautology fallback `(y_1 v y_2 v y_3)`).
- **Binary `{0,1}` reduction `(A, B, s)` (`L35–57`):** Replaces `3-Weak`'s payoff `2` at `(s, t_c)` and `(s_d, t_d^q)` with `1` and drops `(s_d, t_c)` from `1` to `0`, keeping all entries in `{0, 1}`.
- **Soundness (`=>`, `L61–70`):** Three-stage elimination (Stage 1: eliminate false-sign `s_{v+}/s_{v-}`; Stage 2: eliminate each `t_c` via `t_c^{q(c)}` for a true literal; Stage 3: eliminate `s` by `s_0`) is valid under weak dominance `>=`.
- **Completeness (`<=`, `L72–87`):** Claims A–C hold inductively along any elimination sequence before `s` is eliminated (since `s_d` strictly needs `t_d^{1,2,3}` and only `t_c` can block `s` while `s_{c_i}` preserves `t_c` iff some literal per clause loses its row). If `s` is eliminated, the truth assignment defined from surviving `{s_{v+}, s_{v-}}` satisfies all clauses.
- **`BipDirSub` / `DirSub` equivalence (`L89–100`):** Follows Pauly *ToCS* 2016 Proposition 2 directly and verifies cross-player invariance cleanly (`|I_t| >= |C|+|V|+1 >= 4`, `|J_t| >= |C|+|V| >= 4`, so an empty out-neighborhood never occurs unless a same-player strategy also has empty out-neighborhood).

## 3. Blind Independent Verification (`notes/indep_check_check-2.py`)
Written and executed **before** opening `verify.py` (`544` lines, pure integer arithmetic + DPLL SAT solver):
- Command: `/usr/bin/time -l env PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 .venv/bin/python -u targets/pauly-0910.5107-2weak/notes/indep_check_check-2.py`
- Result: exit `0`, `INDEP_CHECK_2_PAULY_0910_2WEAK_PASS (10746 ms)`
  - `[Test 1]`: 45 edge + LCG formulas under `(P1)–(P3)` normalizer and exact SAT equivalence.
  - `[Test 2]`: Exhaustive BFS (`4920` states across 5 small games matching `2-Weak` and `DirSub`) + `100` trajectories (`50` non-cross + `50` cross-player `DirSub`) on 8-clause UNSAT verifying Claims A–C & `DirSub` invariance.
  - `[Test 3]`: `35` deterministic normalized `3SAT` reductions (`26` SAT constructive 3-stage eliminations + `9` UNSAT adversarial invariant checks).
- Timing & RSS: `10.85 real` (`6.66 user`, `0.40 sys`), `19824640` B max RSS (`~18.9 MiB` < `300 MB`).
- AST audit: `{'floats': [], 'divs': [], 'fdivs': [], 'fcalls': [], 'rand': []}`.

## 4. Target Verifier Audit (`verify.py`)
Read in full (`610` lines) after `indep_check_check-2.py` passed:
- Command: `/usr/bin/time -l env PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 .venv/bin/python -u targets/pauly-0910.5107-2weak/verify.py`
- Result: exit `0`, `ALL VERIFICATION SUITES PASS (elapsed_ms=10006)`
  - `Suite 0 PASS`: normalizer `(P1)–(P3)`, payoff counts `<= 2`, and `Prop. 2` `BipDirSub` equivalence.
  - `Suite 1 PASS`: `17` exhaustive BFS games matching SAT/UNSAT & `DirSub` (`4-cl UNSAT states=449`).
  - `Suite 2 PASS`: `8`-clause UNSAT `3SAT` Claims A/B/C & `DirSub` invariance across `1000` LCG trajectories (`24000` steps).
  - `Suite 3 PASS`: `40` LCG `3SAT` reductions (`sat=30` constructive `2-Weak` + `DirSub` witnesses, `unsat=10 x 25` adversarial trajectories).
- Timing & RSS: `10.13 real` (`6.65 user`, `0.39 sys`), `24870912` B max RSS (`~23.7 MiB` < `300 MB`).
- AST audit: `{'floats': [], 'divs': [], 'fdivs': [], 'fcalls': [585], 'rand': []}` (`L585` is `isinstance(node.value, float)` inside `ast_self_audit()`); `0` `__pycache__` directories.
