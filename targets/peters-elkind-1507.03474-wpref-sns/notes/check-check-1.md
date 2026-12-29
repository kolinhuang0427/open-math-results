# Gate 1 Verification Report (`check-1`): `peters-elkind-1507.03474-wpref-sns`

**Verdict:** **PASS**

## Files & Status Checked
- `TARGET.md`: present (54 lines).
- `PROOF.md`: present (140 lines).
- `verify.py`: present (499 lines).
- `CONTESTED.md`: absent.
- Local duplicates (`targets/*1507.03474*`, `INDEX.md`, `RESULTS.md`): distinct from `median-ns-npc`, `median-sns-nph`, and `smi-sns-ptime`; this target covers the `\mathcal{W}-preferences (no ties)` / `SNS` cell of `ResultsTable.tex` L31.

## Primary-Source Verification (`tools/.arxiv_cache/eprint/1507.03474/`)
- `ResultsTable.tex` L31: `$\mathcal{W}$-preferences (no ties) & \open & \knownP & \knownP & \knownNPC & \newNPC \\` — `SNS` column is `\open`.
- `tex/2-Preliminaries.tex` L43–52 & `tex/6-Applications.tex` L67–74: `SNS` reachability/blocking and `\mathcal{W}`-preference definition (worst-member ranking, strict individual orders) match `PROOF.md`. Both acceptability conventions (`W_ALL_ACC` and `W_UNACC`) are covered.

## Proof Audit Line-by-Line
- **Lemma 1 (Size `\le 3` for `CR`-stable partitions):** any pair `\{x, y\} \subseteq C` with `w_x \neq y` and `w_y \neq x` `CR`-blocks `\mu`; hence `|C| \ge \binom{|C|}{2}` forces `|C| = 3` and a directed 3-cycle `a \to b \to c \to a` of worst members (`b \prec_a c, c \prec_b a, a \prec_c b`). Exact.
- **Theorem 1 (Matching characterization of `SNS`):**
  - `(\Rightarrow)`: (1)–(2) follow from `SNS \implies IR, CR, NS`; (3) a pair-independent cycle `h_0 \to \dots \to h_{r-1} \to h_0` (`r \ge 2`) in `D(\pi)` swaps `\{h_t, \pi(h_t)\}` to `\{h_t, \pi(h_{t+1})\}` preserving equivalence on `N \setminus H` and strictly improving every `h_t`. Exact.
  - `(\Leftarrow)`: if `H` `SNS`-blocks `\pi` via `\pi'`, each `i \in H` has `|\pi'(i)| \ge 2` and `\pi'(i) \setminus \{i\} \subseteq N \setminus H` (by (1)), contained in a single block `B_i \in \pi` (by reachability). We cannot have `B_i \subseteq N \setminus H` (reachability forbids splitting `B_i`, leaving `B_i` as an `NS` deviation contradicting (2)). Hence `B_i = \{x_i, h_i\}` with `x_i \in N \setminus H, h_i \in H`, `\pi'(i) = \{i, x_i\}`. Then `f(i) = h_i` is an injection `H \to H \cap M_\pi` with no fixed points, forcing a cycle `C` of length `\ge 2` in `D(\pi)` with `\pi(i) = x_{f^{-1}(i)} \in N \setminus H` (pair-independent), contradicting (3). Exact.
- **Membership:** `SNS`-VERIFICATION `\in \mathsf{coNP}` (witness `(H, \pi')`, poly-time check); `SNS`-EXISTENCE `\in \Sigma_2^P`. Exact.
- **Reduction from `3-UNSAT` (`q \ge 2`, `n = |V_0| + 2|E_0| = O(q^2)` even):**
  - Handles duplicate literals in a clause, complementary literals in the same clause (`j_1 < j_2` only), and conflict-free occurrences (dummy `p_{j,a}, p'_{j,a}`). `G_0` is simple (`q \ge 2, s \ge 1`); subdivision adds `(w_e, d_e)`.
  - Invariants **(I1)–(I4)** verified: `above(V_0) \subseteq D_{\mathrm{node}}`, `above(W_{\mathrm{node}}) \subseteq V_0`, `above(D_{\mathrm{node}}) = \emptyset`; pair-disjoint out-neighborhoods, anti-symmetry, acyclicity of `A_{\mathrm{above}}` (max path length `2`), self/partner avoidance. Exact.
  - **Claim A (`\varphi` SAT `\iff` pair-independent cycle in `G`):** exact (cycles visit `h_0, \dots, h_{q-1}` in order, picking one literal per clause; `j_1 < j_2` conflicts forbid complementary pairs).
  - **Claim B (`\pi_{\mathrm{pair}}` `SNS`-stable `\iff` `\varphi` UNSAT):** (1) `IR` & no blocking pair via **(I2)**; (2) `NS` via **(I1)**; (3) `D(\pi_{\mathrm{pair}}) = G` via **(I4)**. Works identically for `W_ALL_ACC` and `W_UNACC`. Exact.
  - **Claim C (Every `CR`-stable `\mu \neq \pi_{\mathrm{pair}}` is `SNS`-blocked by `W = \{i : \pi(i) \succ_i w_i(\mu)\}`):**
    - Step 1 (`W \neq \emptyset`): `W = \emptyset` rules out size-3 blocks via Lemma 1 + **(I3)**, forcing matching `\mu \neq \pi_{\mathrm{pair}}` with some `\mu(i) = z \in above(i)`, which forces `w_z(\mu) = i \prec_z \pi(z)` in both `V_0` and `W_{\mathrm{node}}` cases (under both `W_ALL_ACC` and `W_UNACC`), contradiction. Exact.
    - Step 2 (`i \in W \implies \pi(i) \notin W`): else `\{i, \pi(i)\}` `CR`-blocks `\mu`. Exact.
    - Step 3 (`x \in \pi(W) \implies \mu(x) \setminus \{x\} \subseteq W`): handles `|\mu(x)| = 2` and `3` identically (`w_x(\mu) \succeq_x \pi(x)` by `CR`, any `z \in \mu(x) \setminus \{x\}` is either `\pi(x) \in W` or in `above(x)` giving `w_z(\mu) \preceq_z x \prec_z \pi(z)`). Exact.
    - Step 4 (`\pi'` valid partition, reachable by `W`, strictly improves every `i \in W`): exact.
- **Conclusion:** `SNS`-EXISTENCE is `\mathsf{coNP}`-hard (and `\in \Sigma_2^P`), `SNS`-VERIFICATION is `\mathsf{coNP}`-complete (both `W_ALL_ACC` and `W_UNACC`). `TARGET.md` honestly notes `\mathsf{NP}`-hardness / `\Sigma_2^P`-completeness and `\mathcal{WB}`-preferences remain open.
- No quantifier or hypothesis drift.

## Independent Clean-Room Verification
Script: `/Users/kolin/.gemini/antigravity/brain/51f34363-cd3f-4446-a07c-9ecf74f01c33/scratch/check_wpref_sns.py` (written before reading `verify.py`; zero floats).
Command: `.venv/bin/python -B -W error -u .../scratch/check_wpref_sns.py` — **exit 0**:
- `PASS W_ALL_ACC: 1300 matchings matched Theorem 1 100% (SNS_YES=0, CR_size3_seen=17)` (`50` random `n=5` games, full set-partition & reachability brute force).
- `PASS W_UNACC: 1300 matchings matched Theorem 1 100% (SNS_YES=3, CR_size3_seen=0)`.
- `PASS Theorem 2 reduction (I1)-(I4), Claim A, Claim B across 6 3-CNFs x 2 modes` (incl. duplicate literals, tautological clause, 1-var and 2-var UNSAT).
- `PASS Claim C & size-3 SNS-stable example`.

## Finder `verify.py` Audit & Run
- AST check: `lines=499 imports=['ast', 'itertools', 'random'] floats=[] divs=[]`.
- Command: `.venv/bin/python -B -W error -u targets/peters-elkind-1507.03474-wpref-sns/verify.py` — **exit 0**:
  `PASS: Thm1_matchings=2780, Lem1_cr_size3=35, 3cnf_cases=14, exhaustive_n8_partitions=16560, ast_clean=True`.

## Non-Blocking Nits
1. `PROOF.md` L48 contains the raw draft phrase `"... wait — check!"` inside the `B_i \subseteq N \setminus H` bullet (the proof immediately after it is completely valid; please remove the draft phrase).
2. `PROOF.md` §3.2 assumes `q \ge 2` (for `q = 1`, duplicate the single clause so `q = 2`).

## Residuals
- Gate 2 novelty check pending with `@watch-3` (verify against Karakaya 2011, Aziz–Savani 2016, Cechlárová–Hajduková, Peters' DPhil thesis, and 2015–2026 citers).
