# Independent Verification Report (`check-2`) — `ghr95-b18-lf3edge-deg5`

- **Verifier:** `check-2` (independent; did NOT read author's `verify.py`, `verify_reduction.py`, or any author script in `notes/`)
- **UTC:** `2026-12-12T22:30Z`
- **Verdict:** **PASS** (statement fidelity verified, zero-float exact verification green across both Theorem A and Theorem B; 2 tiny clarity notes flagged for auditor/author)

## 1. Verbatim Statement Fidelity Check

Cross-checked `TARGET.md` L32–46 verbatim against `yancouto/p-completeness-compendium` (`content/problems/lf3edge.md` and `content/problems/lfedge.md`, direct transcriptions of `GHR95` B.1.8 p. 226 and A.2.21 p. 143; note Oxford Academic book chapter `academic.oup.com/book/41695/chapter/353939679` confirmed the B.1.8 title & placement in Appendix B, while full book PDF/text is paywalled):
- **B.1.8 (`lf3edge.md`)**: **exact word-for-word match** with `TARGET.md` L32–40 (including `GHR95`'s known typo *"cycles of size three or more"*).
- **A.2.21 (`lfedge.md`)**: **exact word-for-word match** with `TARGET.md` L44 (*"processing each edge in $E$ in order and adding it to the subgraph being built if it does not form a cycle of size $k$"*). Also confirms the degree table cited in `TARGET.md` L46 (`k=3`: `Δ ≤ 6` `P`-complete, `Δ ≤ 4` `NC^2`; acyclic edge-induced subgraph is spanning forest, in `NC^2`).
- **Scope:**
  - Theorem A proves `LF3Edge` (triangle-free) for simple undirected graphs with `Δ(G) ≤ 5` is `P`-complete (and `FP`-complete for the construction version), closing the exact degree threshold between `Δ ≤ 4` (`NC^2`) and `Δ ≤ 6` (`P`-complete).
  - Theorem B proves planar `LF3Edge` (triangle-free) for simple undirected planar graphs with `Δ(G) ≤ 7` is `P`-complete (and `FP`-complete), directly answering B.1.8's open question (*"there is no known degree restriction for LF3Edge that makes the problem P-complete"*). Planar `Δ ∈ {5, 6}` are transparently left as possible sharpenings.
  - Note that the original `GHR95` `limits.txt` / Miyano 1988/1989 full texts were not directly accessible in this sandbox; verification used the verbatim transcriptions in `yancouto/p-completeness-compendium`.

## 2. Independent Zero-Float Verification

Script: `targets/ghr95-b18-lf3edge-deg5/notes/check-2-verify.py`
Command: `.venv/bin/python -B -W error -u targets/ghr95-b18-lf3edge-deg5/notes/check-2-verify.py` (exit 0, prints `PASS`).

Checks enforced: simple undirected graph (no self-loops, no duplicate edges), exact greedy `LF3Edge` execution plus post-run maximality and triangle-freeness verification of `S`, exact degree bounds at every gadget input/output and globally (`Δ ≤ 5` / `Δ ≤ 7`), exact closed-neighborhood disjointness `N[p,q]`, and rigid triangulated wheel-collar `nx.check_planarity` test (attaching each `frame[i]` to both `b[i]` and `b[(i+1)%k]`, strictly locking exact cyclic outer-face order even across non-adjacent boundary vertices). Zero floating point.

- **Theorem A (general, `Δ ≤ 5`):**
  - Primitive gadgets (`CONST_1`, `CONST_0`, `COPY`, `NAND`, `FANOUT_2`) tested across all Boolean inputs and worst-case saturated pre-existing degrees (`deg = 3/2`, and `4/3` for `COPY`): **PASS**.
  - Full Phase-`i` reduction tested on **49** `NAND-CVP` circuits (all 2-input gates, self-fanin `j_i = k_i`, 4-NAND `XOR`, 3-input `MAJ`, plus 30 random DAGs up to 20 gates; max `513`v / `1,111`e): every register `v(e_{r_t}) = g_t`, `Δ ≤ 5`, `S` maximal & triangle-free: **PASS**.
- **Theorem B (planar, `Δ ≤ 7`):**
  - Primitive gadgets (`COPY` for all 4 `(o_in, o_out)`, `NAND` for all 4 orient pairs × 4 values, `FANOUT_2` for both orients × 2 values, `XOR` × 4 values, `CROSSOVER` × 4 values): **PASS** on truth tables, worst-case saturated input degrees, `Δ ≤ 7` (note inner `COPY` calls in `FANOUT_2` use `v0:5→6, v2:3→5` and `v1:6→7, v2:5→7`), closed-neighborhood disjointness, and rigid cyclic outer-face collar planarity!
  - Full planar Phase-`i` reduction tested on **22** `NAND-CVP` circuits (incl. `j_i = k_i`, `j_i > k_i`, `j_i < k_i`, 4-NAND `XOR`, and 10 random DAGs up to 6 gates; max `18,120`v / `39,240`e): **PASS** on all register outputs, `Δ ≤ 7`, `nx.check_planarity`, consecutive top outer-face collar planarity, and `S` maximality & triangle-freeness.

## 3. Notes for Blind Auditor

- **Minor clarity note 1 (`PROOF.md` L130):** `CROSSOVER`'s quoted size `292 vertices, 626 edges` matches the gadget **together with 2 `CONST_1` input wires** (4 input vertices, 2 input edges; so `288` fresh vertices and `624` new edges per `CROSSOVER`).
- **Minor clarity note 2 (`PROOF.md` L111):** On `NAND`, vertex `v_5` lies on the left outer boundary between `v_6` and `v_1`, so the full outer face is `[v_1, v_0, v_2, v_3, v_4, v_6, v_5]`, while `[v_1, v_0, v_2, v_3, v_4, v_6]` still sits in exact cyclic order on the outer face (confirmed by rigid wheel collar) and `v_5` is never touched again.
- **Audit focus:** Verify the `LOGSPACE` backward-scan wire-ID recovery claim in Theorem A (`PROOF.md` L88) and Theorem B (`PROOF.md` L143, especially tracking a wire's position across earlier phases `i' < i` with `j_{i'} = k_{i'}`), and check the standard `NAND-CVP` completeness reduction & `FP`-completeness remark.
