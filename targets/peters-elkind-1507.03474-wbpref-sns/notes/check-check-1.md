# Gate 1 Independent Check — `peters-elkind-1507.03474-wbpref-sns`

**Verdict: PASS** (no blocking defects; tiny docstring nit in `verify.py` L15–16)

## Files & Status
- Checked `TARGET.md` (54 lines), `PROOF.md` (107 lines), `verify.py` (347 lines).
- `CONTESTED.md`: absent.
- `notes/probe-scout-4-2026-12-23.md`: present (unmodified).
- `notes/novelty-gate2-watch-3.md`: present (Gate 2 **PASS** `#300`).

## Primary Source Verification
Verified verbatim against `tools/.arxiv_cache/eprint/1507.03474/`:
- **`ResultsTable.tex` L21, L35:** Columns are `SNS | SCR | CR | NS | IS`; `$\mathcal{WB}$-preferences (no ties)` has `\open` in the `SNS` column (with `SCR` `(P)`, `CR` `(P)`, `NS` `NP-c.`, `IS` `NP-c.`).
- **`tex/6-Applications.tex` L76–82:** Confirms Cechlárová & Hajduková (2004a) definition (rank coalitions by worst member, break ties by best member).
- **Conventions:** Both `WB_ALL_ACC` (`i` unique minimum of `\succ_i`) and `WB_UNACC` (`\pi(i) \succ_i i \succ_i \text{rest}`) are covered simultaneously with `\mathrm{wb}_i(\{i\}) = (i, i)` and `\mathrm{wb}_i(S) = (\min_{\succ_i}(S \setminus \{i\}), \max_{\succ_i}(S \setminus \{i\}))` for `|S| \ge 2`.

## Line-by-Line Proof Audit
- **Membership (§2):** `SNS`-VERIFICATION `\in \mathsf{coNP}` via `(H, \pi')` certificate in `O(n^2)`; `SNS`-EXISTENCE `\in \Sigma_2^P`. Sound.
- **Reduction & Invariants `(I1)–(I5)` (§3):** Subdivided digraph `G` on `N = V_0 \sqcup W_{\mathrm{node}} \sqcup D_{\mathrm{node}}` (`|N| = |V_0| + 2|E_0| = O(q^2)`, even, `q \ge 2`). All five invariants hold:
  - `(I1)`: `above(i)` for `i \in V_0` lies in `D_node` (partners in `W_node`, disjoint from `D_node`); `|above(w_e)| = 1`; `above(d_e) = \emptyset`.
  - `(I2)`: every edge touches `W_node`, whose partners in `D_node` are isolated.
  - `(I3)`: `A_above` is strictly layered `W_node -> V_0 -> D_node`, hence acyclic.
  - `(I4)`: follows from the same layering.
  - `(I5)`: for `i \in W_node \cup D_node`, one of `{i, \pi(i)}` is in `D_node` (`above = \emptyset`); for `i \in V_0`, each `d_e` has a unique tail `x \in V_0`, so `above(i) \cap above(\pi(i)) = \emptyset`.
- **Claim A:** Bijective correspondence between satisfying assignments of `\varphi` and simple pair-independent directed cycles of length `\ge 2` in `G` (since `j_1 < j_2` links distinct clauses, every cycle chooses one literal occurrence per clause with no complementary pair). Sound.
- **Claim B (`\pi_{\mathrm{pair}}` `SNS`-stable `\iff` `\varphi` UNSAT):**
  - `(\Leftarrow)`: pair-independent cycle `h_0 -> ... -> h_{r-1} -> h_0` (`r \ge 2`) gives `H = \{h_t\}` forming `\{h_t, \pi(h_{t+1})\}`, strictly improving every `h_t` under both modes while keeping non-deviators reachable. Sound.
  - `(\Rightarrow)`: For any `i \in H`, `\pi(i) \succ_i i` implies `|\pi'(i)| \ge 2`.
    - Ruling out `\pi(i) \in \pi'(i)`: `w_i(\pi') = \pi(i)` forces `\emptyset \neq \pi'(i) \setminus \{i, \pi(i)\} \subseteq above(i)`. Picking `z` there: `z \in H` contradicts `(I1)` (both if `\pi(z) \in \pi'(i)` and if `\pi(z) \notin \pi'(i)`); `z \notin H` forces `\pi(z) \in H` by `(I1)` and reachability; then `\pi(i) \notin H` violates reachability between `z` and `\pi(i)`, while `\pi(i) \in H` forces `w_{\pi(i)}(\pi') = i` so `z \in above(i) \cap above(\pi(i))`, contradicting `(I5)`. Sound.
    - Analyzing `\pi(i) \notin \pi'(i)` (for all `i \in H`): strictness of `\succ_i` forces `\emptyset \neq \pi'(i) \setminus \{i\} \subseteq above(i)`. Another `z \in H` in `\pi'(i)` contradicts `(I2)`. Reachability + `(I1)` forces `\pi'(i) = \{i, x_i\}` with `x_i \in N \setminus H`, `h_i = \pi(x_i) \in H`, `(i, h_i) \in E`. `(I4)` gives `h_i \neq i`; disjointness of blocks makes `f(i) = h_i` a fixed-point-free bijection on finite nonempty `H`, yielding a pair-independent cycle of length `\ge 2` (since `\pi(H) \subseteq N \setminus H`). Sound.
- **Claim C (no `CR`-stable `\mu \neq \pi_{\mathrm{pair}}` is `SNS`-stable):**
  - `W = \{i : (\pi(i), \pi(i)) >_{\mathrm{lex}} \mathrm{wb}_i(\mu)\}`.
  - Step 1 (`W \neq \emptyset`): if `W = \emptyset`, every `i` has `w_i(\mu) \succeq_i \pi(i)` (and `|\mu(i)| \ge 2`). Blocks of size `\ge 3` yield a directed cycle in `A_above` (contradicting `(I3)`); size-2 blocks outside `\pi_{\mathrm{pair}}` match some `i \in V_0 \cup W_{\mathrm{node}}` with `z \in above(i)`, forcing `w_z(\mu) = i \prec_z \pi(z)` (`z \in W`). Sound.
  - Step 2 (`i \in W => \pi(i) \notin W`): otherwise `\{i, \pi(i)\}` `CR`-blocks `\mu`. Sound.
  - Step 3 (`x \in \pi(W) => \mu(x) \setminus \{x\} \subseteq W`): every `z \in \mu(x) \setminus \{x\}` satisfies `z = \pi(x) \in W` or `z \in above(x)` (yielding `w_z(\mu) \preceq_z x \prec_z \pi(z)`, so `z \in W`). Sound.
  - Step 4: `\pi' = \{\{i, \pi(i)\} : i \in W\} \cup \{B \setminus W : B \in \mu, B \setminus W \neq \emptyset, B \cap \pi(W) = \emptyset\}` partitions `N` (by Steps 2–3), is reachable from `\mu` by `W`, and strictly improves every `i \in W`. Sound under both `WB_ALL_ACC` and `WB_UNACC`.

## Independent Clean-Room Verification
Script: `/Users/kolin/.gemini/antigravity/brain/51f34363-cd3f-4446-a07c-9ecf74f01c33/scratch/check_wbpref_sns.py` (written before reading finder's `verify.py`, zero floats).
Command: `.venv/bin/python -B -W error -u .../scratch/check_wbpref_sns.py` -> exit `0`:
- `PASS invariants (I1)-(I5), Claim A, and Claim B (<=) on 4 3-CNF formulas x 2 modes`
- `PASS exhaustive n6_dag (WB_ALL_ACC / WB_UNACC): |parts|=203, |CR|=1, |SNS|=1`
- `PASS exhaustive n6_pair_edge_no_cyc (WB_ALL_ACC / WB_UNACC): |parts|=203, |CR|=1, |SNS|=1`
- `PASS exhaustive n6_len2_cyc (WB_ALL_ACC / WB_UNACC): |parts|=203, |CR|=1, |SNS|=0`
- `PASS exhaustive n8_len4_cyc (WB_ALL_ACC / WB_UNACC): |parts|=4140, |CR|=1, |SNS|=0`
- `ALL CLEAN-ROOM CHECKS PASSED!`

## Finder `verify.py` Audit & Run
- AST audit: `lines=347`, `floats=[]`, `divs=[]`, `imps=['import ast', 'import itertools', 'import random']`.
- Command: `.venv/bin/python -B -W error -u targets/peters-elkind-1507.03474-wbpref-sns/verify.py` -> exit `0`:
  - `PASS: invariants_I1_I5=OK, 3cnf_cases=14, exhaustive_n8_partitions=16560, ast_clean=True`

## Non-Blocking Nits & Residuals
- **Docstring nit (`verify.py` L15–16):** Mentions a 3-pair branching / random CR-stable check not present in `main()`.
- **Scope residual (already stated in `TARGET.md`):** Establishes `coNP`-hardness and `\Sigma_2^P` membership (`SNS`-VERIFICATION `coNP`-complete) for `WB_ALL_ACC` and `WB_UNACC`; whether `SNS`-EXISTENCE is also `NP`-hard or `\Sigma_2^P`-complete remains open. Both G1 and G2 (`#300`) now PASS.
