# Independent Verification Report (`check-2`) — `ghr95-b17-rlfmis-planar-bipartite`

- **Verifier:** `check-2` (independent; did NOT read author's `verify.py` or any author script in `notes/`)
- **UTC:** `2026-12-12T23:11Z`
- **Verdict:** **PASS** (verbatim statement match, `LMS'09` Lemmas 4.1/4.3 & Prop 5.4 & Thm 5.8 hypotheses checked directly against `mpcvp-cc.txt`, zero-float exact verification green across all lemmas; 2 minor non-blocking clarity/citation nits flagged below)

## 1. Verbatim Statement Fidelity & `LMS'09` Hypothesis Audit

- **`GHR95 B.1.7` (`RLFMIS`, p. 225):** Cross-checked `TARGET.md` L27–35 verbatim against `yancouto/p-completeness-compendium` (`content/problems/rlfmis.md`, `status: "open"`) — **exact word-for-word match** (undirected, planar, bipartite graph with vertex numbering; find lexicographically first maximal independent set; remark cites Miyano [265]).
- **Limaye–Mahajan–Sarma (2009), *Comput. Complex.* 18(3):377–412 (`mpcvp-cc.txt` inspected directly):**
  - **Definitions (L192–196, L203–206, L224–230):** `AND`/`OR` fan-in 2, `NO-OP` fan-in 1, constants fan-in 0 / fan-out 1, max fan-out 2; multiple sinks allowed; generalized constant gates permitted; one-input-face embedding definable/constructible in `L`.
  - **Lemma 4.3 (L729–734) & Lemma 4.1 (L627–704):** `Lemma 4.3` requires a single-sink one-input-face embedding (`D̂` in Corollary 3 satisfies this, is strictly bimodal by Lemma 2, and has fan-in ≤ 2, fan-out ≤ 2, with `CONST_c` nodes temporarily labeled `NO-OP` [fan-in 1, fan-out ≤ 2; `s ∈ S_D` has fan-in 0, fan-out 1]). `Lemma 4.3` only adds/removes non-`G` edges and subdivides edges with `NO-OP` nodes, preserving every original vertex label. `Lemma 4.1` takes a layered cylindrical circuit (`D'`) and produces an equivalent layered upward planar circuit (`D''`), splitting `u → (u_in, u_out)` with `u_in` preserving `u`'s label across `2d + 1` copies. Restoring `CONST_c` on every copy of `u_{0,in}` and deleting its incoming edge yields a non-stratified layered upward planar monotone circuit (`D'''`) with fan-in-0, fan-out-1 constant sources at intermediate layers — strictly valid since `val(u_{0,in}) = c` in every copy regardless of boundary `0`s!
  - **Proposition 5.4 (L818–850) & Theorem 5.7 (L884–899):** `Proposition 5.4` evaluates **non-stratified** layered upward planar monotone circuits (with constant sources at intermediate layers and multiple sinks) in `AC^1(LogDCFL) ⊆ NC^3`. Note: `L(PDLP) ⊆ NL ⊆ AC^1` prepended to `AC^1(LogDCFL)` stays inside `AC^1(LogDCFL)` (`AC^1 ∘ AC^1 = AC^1`; `LMS'09` L897 uses the same composition for Theorem 5.7).
  - **Theorem 5.8 (L922–923):** General bimodal fan-in-≤2 fan-out-≤2 `MPCVP` is in `SAC^2 = AC^1(LogCFL) ⊆ NC^3` (multiple sinks handled in parallel). Theorem 2's 4-cycle gadget outputs strictly bimodal, planar, fan-in-≤2, fan-out-≤2 circuits (`NO-OP` allowed by `LMS'09` L192–193).
  - **Minor citation nit (non-blocking, `PROOF.md` L161):** Luby (1986, *SIAM J. Comput.* 15(4):1036–1053) is indeed deterministic `NC^2` (`O(log^2 n)` via pairwise independence). Note that Goldberg–Spencer (*SIAM J. Comput.* **18(3):419–427**, 1989) is `O(log^4 n)` EREW, whereas their `O(log^3 n)` EREW result is *SIAM J. Disc. Math.* **2(3):322–328**, 1989. Theorem 1 itself relies on Luby (1986) `NC^2`, so `NC^4` is unaffected.
  - **Minor proof-clarity nit (non-blocking, `PROOF.md` L38):** In Lemma 2 Case 2, if an intermediate vertex of `P_1` or `P_2` touches `∂Δ`, note that one takes the first hit on `∂Δ` walking backward from `v` (or closes `Γ` via a virtual node `p_∞` inside the exterior face outside `Δ`).

## 2. Independent Zero-Float Verification

Script: `targets/ghr95-b17-rlfmis-planar-bipartite/notes/check-2-verify.py`
Command: `.venv/bin/python -B -W error -u targets/ghr95-b17-rlfmis-planar-bipartite/notes/check-2-verify.py` (exit 0, prints `PASS`). Exact integer arithmetic only; uses `nx.check_planarity` combinatorial embeddings and independent dart-cycle face tracing (`V - E + F = 2` asserted at every round).

- **Lemma 1 (`RLFMIS` ↔ non-bimodal `MPCVP`) & explicit high-alternation wheels:** `k = 3` (6 transitions) and `k = 4` (8 transitions) wheels + 40 random planar bipartite graphs (42/56 total graphs contain non-bimodal vertices) + concentric rings, checkerboards, staggered grids (up to `144`v / `264`e): exact match with sequential greedy `LFMIS`.
- **Sections 3–4 full algorithm & all lemmas (incl. 60 inward `12×12` monotone planar DAGs, `W=6..12` forced DAGs, and `7×7` `all1`/`mixed_merge` grids):**
  - `121` total rounds (`max_rounds = 1` completed non-halting round, `merged_groups_seen = 2`, `min_shrink_num = 2` i.e. `2/49 ≤ 48/49`), `7,130` Lemma 2 strict-bimodality checks, `19,388` generalized `CONST_c` `in-deg ≥ 1` checks, `418` one-input-face base calls.
  - Every round passes: Euler `V - E + F = 2`, Lemma 4 (0 killing edges leaving `K_f`, `|J(w)| ≥ 2` on `W_1`), Lemma 5 (witness connectedness), Lemma 6(1) (unique face `R_j`), Lemma 6(2) (`H` simple & planar via `nx.check_planarity`), Lemma 7 (`7|U| ≥ r_1`, `7|I| ≥ |U|`, `49 k' ≤ 48 k`), and exact output match.
- **Theorem 2 4-cycle bimodalization gadget (`Δ ≤ 5 → SAC^2`):** Tested across `(1,1,1,1), (2,1,2,1), (2,2,1,1), (3,2,2,3)` × `{AND, OR}`: rigid wheel-collar outer-face planarity, strict bimodality, fan-in/fan-out `≤ 2`, and exhaustive `2^{|I_1|+|I_2|}` truth tables — **PASS**.

## 3. Notes for Blind Auditor

- Scrutinize `Corollary 3` Step 4–5 (`Lemma 4.3` + `Lemma 4.1` + restoring `CONST_c` on every copy `u_{0,in}` + `Proposition 5.4` non-stratified layered upward planar evaluation, plus the `L(PDLP) ⊆ NL ⊆ AC^1` uniformity composition inside `AC^1(LogDCFL)`) and the `Lemma 2` Case 2 wording.
- Scrutinize the `L` / `NL` complexity claims in `Section 3` (`Step 5` finding `f'(j)` containing all sources of group `j` in `L` — check whether a single-pass `L` query suffices, since `g(w) = j` is computable in `NC^2`, making the whole round `NC^3` regardless!).
- Verify the two minor nits (`PROOF.md` L161 Goldberg–Spencer citation journal/bound; L38 Lemma 2 Case 2).
