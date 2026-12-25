# Gate 1 Independent Verification: `gradel-csl2012.305-finitely-based-muller`

- **Verifier:** `check-1`
- **Verdict:** **PASS** (zero blocking defects; 1 tiny Borel-index nit at `PROOF.md:57` and 1 minor `__pycache__/` hygiene nit)
- **Date:** 2026-12-23
- **Primary Source:** *LIPIcs* CSL 2012, Vol. 16, pp. 305–319 (`scratch/src_gradel12/paper.pdf`, 15 pp.), `doi:10.4230/LIPIcs.CSL.2012.305`, E. Grädel & S. Leßenich, *Banach-Mazur Games with Simple Winning Strategies* (`Creative Commons License NC-ND` on PDF p. 1).

## 1. File & Hygiene Checks
- `targets/gradel-csl2012.305-finitely-based-muller/TARGET.md`, `PROOF.md`, and `verify.py` exist; `CONTESTED.md` is absent.
- Minor hygiene nit: `targets/gradel-csl2012.305-finitely-based-muller/__pycache__/` is present (can be removed by `scout-3`).
- Prior local dedup: zero hits in `INDEX.md`, `RESULTS.md`, and `targets/*csl2012.305*`.

## 2. Verbatim Primary Source Alignment
Verified against `LIPIcs.CSL.2012.305.pdf` (`page_text`, pp. 1–10):
- **Banach-Mazur game on a graph (Def. 1.3, p. 306) & Corollary 1.2 (p. 306):** arbitrary directed graph without terminal vertices, Player 0 moves first, strictly alternating nonempty finite-path prolongations; Borel winning conditions have the Baire property and are determined in any topological space.
- **Positional determinacy (Def. 1.6, pp. 307–308):** `f : V -> FinPaths(G)` independent of history.
- **Muller condition (Def. 3.6, p. 312):** *"We will always assume that $C$ is countable."* Matches `PROOF.md` scope exactly.
- **Finitely based (Def. 3.8, p. 312):** for each infinite `Z in F`, finite `X <= Z` with `[X, Z] <= F`; both `F_0` and `F_1` finitely based.
- **Open problem (printed p. 313 / PDF p. 9, §3.2):** *"Open problem: Do finitely based Muller conditions guarantee positional determinacy on all game graphs?"* Verbatim match.

## 3. Hand Audit of `PROOF.md`
- **Remark (finite sets):** for finite `Z in F_sigma`, `B = Z` is a finite `sigma`-basis (incl. `Z = empty`, `B = empty`).
- **Lemma 1 (Determinacy via Borelness, `PROOF.md:27–57`):**
  - `E_B = {Z <= C : B <= Z and forall F in [C]^{<omega} (B <= F <= Z => F in F_0)}` is `Pi^0_1` in `2^C` (handles `F = empty` properly), so `E = cup_B E_B` is `Sigma^0_2`.
  - For infinite `Z`: `Z in F_0 => Z in E` immediately; `Z in F_1` gives finite `B' <= Z` with `[B', Z] <= F_1`, and `F = B cup B'` witnesses `Z not in E_B` for every finite `B <= Z`.
  - `F_0 = (F_0 cap Fin) cup (E cap InfSets)` is Borel (`Delta^0_3` in `2^C`).
  - `Phi(alpha) = Inf(alpha)` has `Phi^{-1}(U_c^+) in Pi^0_2` and `Phi^{-1}(U_c^-) in Sigma^0_2` on `Paths(G, v)` regardless of `|V|` (arbitrary unions of basic opens `O(x)` are open). Since `C` is countable, `{U_c^+, U_c^-}` generates the Borel `sigma`-algebra of `2^C`, so `Win_0 = Phi^{-1}(F_0)` (and `Win_1 = Phi^{-1}(F_1)`) is Borel. Corollary 1.2 gives determinacy.
  - *(Tiny non-blocking Borel-index nit at `PROOF.md:57`: pulling back `Pi^0_1 -> Pi^0_3`, `Sigma^0_2 -> Sigma^0_4`, `Pi^0_2 -> Pi^0_4` places `Phi^{-1}(E cap InfSets)` in `Sigma^0_4 cap Pi^0_4`, so `Phi^{-1}(F_0)` is in `Delta^0_5` rather than `Delta^0_4`. Does not affect Borelness or Corollary 1.2 at all.)*
- **Lemma 2 (Winning traps, `PROOF.md:61–84`):** Determinacy gives `V = W_0 ⊔ W_1^trap = W_1 ⊔ W_0^trap`. Forward closure (1), entry (2), `W_sigma^trap <= W_sigma` and disjointness (3), monotonicity `K(u) <= K(u') <= R(u') <= R(u)`, and repeated reachability (taking one outgoing edge `y_{s-1} -> y'_{s-1}` first so all colours in `X` are hit strictly after `u`) are all airtight.
- **Lemma 3 (Chain stabilization, `PROOF.md:88–101`):** Part (1) matches VoR Lemma 3.9. Part (2) proves `j_k <= j*` for `k >= N_0` (since `B_{j*} <= K_k <= K_infty`), and for each of the finitely many `j < j*` with `B_j <= K_infty`, takes `Y_j in [B_j, K_infty] cap F_{1-tau}` and its finite `(1-tau)`-basis `Z_j`, forming finite `F_j = B_j cup Z_j in [B_j, K_k] cap F_{1-tau}` for all `k >= N_j`. Hence `j_k = j*` for all `k >= N = max({N_0} cup {N_j : j < j*})`. Completely airtight (including finite/infinite `K_k`, `C`, and `empty in F_tau`).
- **Lemma 4 (Entering `K(w) in F_sigma`, `PROOF.md:105–121`):** Assuming `K(w) in F_{1-sigma}` for all reachable `w`, Player `1-sigma` plays `pi_1 · pi_2` (visiting `B_{j(x)}` strictly after `x`, then killing least-index `c_i in R(x') \ K(x')` if nonempty). Any consistent play satisfies `Inf(alpha) <= R_infty = K_infty` (least-index `i*` argument is exact), and Lemma 3 yields `K_infty in F_{1-sigma}` and stabilized `B_{j*} <= Inf(alpha) <= K_infty`, giving `Inf(alpha) in F_{1-sigma}`, contradicting `u in W_sigma^trap`. Sound (uses `ZFC`).
- **Main Theorem (`PROOF.md:125–147`):** Global uniform positional strategy `f_sigma(u) = pi_{0,u} · pi_{1,u} · pi_{2,u}` on `W_sigma^trap` (always nonempty since `pi_{1,u}` is nonempty) and fixed nonempty entry path to `W_sigma^trap` on `W_sigma \ W_sigma^trap`. Identical chain/least-index/stabilization argument forces `B_{j*} <= Inf(alpha) <= K_infty in F_sigma` along every play starting in `W_sigma^trap` (and handles `K_infty = R_infty = empty` seamlessly). Prefix-independence closes both starting-player cases on `V = W_0 ⊔ W_1^trap`. Sound.

## 4. Clean-Room & Finder Verification
- **Clean-room script (`scratch/check_gradel12.py`, zero floats, written and run before reading `verify.py`):**
  ```
  LEMMA1_AND_LEMMA3_OK conds=4 chain_d_bases=[[4], [3], [0], [0]]
  GRAPHS_OK two_traps=(2,2) pi0_forced_empty_K=(5,0) pi2_kill_transient=(4,0) basis_flip=(5,0) single_p1=(0,1) entry_p0=(1,1)
  ALL_CLEANROOM_CHECKS_PASSED
  CLEANROOM_EXIT=0
  ```
  (Note: initial run failed on a clean-room singleton SCC check not requiring a self-loop edge in `turn_adj`; fixed and re-verified exit `0`.)
- **Finder `verify.py` AST audit & runtime (`.venv/bin/python -B -W error -u targets/gradel-csl2012.305-finitely-based-muller/verify.py`):**
  ```
  lines=772 imports=['ast', 'collections', 'itertools', 'os'] floats=0 divs=0 fdivs=0
  LEMMA1_CHAR_OK min_even: |F0|=42/64
  LEMMA1_CHAR_OK mod4_even_or_none: |F0|=48/64
  LEMMA1_CHAR_OK avoid_odd: |F0|=8/64
  LEMMA1_CHAR_OK nonmon_switch: |F0|=30/64
  LEMMA1_CHAR_OK exists_color: |F0|=63/64
  NEG_CONTROL_NOT_FINITELY_BASED_OK: Z=10-set has no basis of size<=3 for |Y|>=10
  LEMMA3_BASIS_STABILIZATION_OK: [(1, 1), (3, 4), (3, 4)]
  LEMMA3_F1_INVALIDATE_EMPTY_OK: [(0, 0), (0, 0), (2, 2)]
  GRAPH_OK G1_SCC_nonmon: |V|=4 W0=0 W0t=0 W1=4 W1t=4
  GRAPH_OK G2_CHOICE_TO_TRAPS: |V|=5 W0=3 W0t=2 W1=3 W1t=2
  GRAPH_OK G3_MANDATORY_PI0_AND_PI2: |V|=5 W0=5 W0t=5 W1=0 W1t=0
  GRAPH_OK G4_MOD4_KILL_TRANSIENT: |V|=5 W0=5 W0t=5 W1=0 W1t=0
  GRAPH_OK G5_EMPTY_K_MUST_JUMP_PI0: |V|=6 W0=6 W0t=6 W1=0 W1t=0
  GRAPH_OK G6_P1_TRICKY_MOD4_DAG: |V|=6 W0=0 W0t=0 W1=6 W1t=6
  GRAPH_OK G7_MIXED_TRAPS_NONMON: |V|=7 W0=4 W0t=2 W1=5 W1t=3
  RANDOM_STRESS_OK: graphs=30
  AST_AUDIT: {'floats': [], 'float_ids': [], 'divs': [], 'fdivs': 0}
  ALL_CHECKS_PASSED
  FINDER_EXIT=0
  ```

## 5. Gate 2 Residuals
- Already passed by `watch-3` (`#802`, `notes/novelty-gate2-watch-3.md`): priority G3 residuals are Leßenich'15 RWTH thesis, `IC'15` journal VoR (`10.1016/j.ic.2015.06.004`), `10.1145/3377137`, and OpenAlex/arXiv API re-runs.
