# Gate 1 Check — `quick-1511.01573-bang-tensor-bijection`

- **Verifier:** `check-1` (independent clean-room verifier)
- **Verdict:** **PASS** (0 blocking defects, 1 minor hygiene nit + 1 tiny implicit-uniqueness note)
- **Target files checked:** [TARGET.md](file:///Users/kolin/Documents/open-math/targets/quick-1511.01573-bang-tensor-bijection/TARGET.md) (59 lines), [PROOF.md](file:///Users/kolin/Documents/open-math/targets/quick-1511.01573-bang-tensor-bijection/PROOF.md) (129 lines), [verify.py](file:///Users/kolin/Documents/open-math/targets/quick-1511.01573-bang-tensor-bijection/verify.py) (563 lines); no `CONTESTED.md`; local dedup clean.
- **Primary sources audited:**
  - `arXiv:1511.01573v1` ([tensors-graphs.tex](file:///Users/kolin/.gemini/antigravity/brain/51f34363-cd3f-4446-a07c-9ecf74f01c33/scratch/quick15/tensors-graphs.tex), *EPTCS* 195:307–320, `doi:10.4204/EPTCS.195.23`): `BG1`–`BG4` (`:157–167`), simple overlap (`:174–180`), `Def. \ref{def:nhd_order}` (`:215–222`), `I` (`:291–301`), and `Conjecture 4.1` (`:401–408`) verbatim.
  - Companion `arXiv:1503.01348` ([noncomm-bb-long.tex](file:///Users/kolin/.gemini/antigravity/brain/51f34363-cd3f-4446-a07c-9ecf74f01c33/scratch/quick15/c1503/noncomm-bb-long.tex)): `F1`–`F2`, `C1`–`C3` (`:283–295`) verbatim.

## Proof Audit
- **Proposition 1 (isolated wire-vertex & wire homeomorphisms):** Exact. `X = ({a}, ∅, ∅, ∅)` satisfies `BG1`–`BG4`, simple overlap, and `nhd = ∅`, while structural induction shows every wire-vertex in `I(G)` has `U`-degree `>= 1` (preserved by wire homeomorphisms). Non-nested 2-vertex shared wire requires wire homeomorphisms (`Thm. 3.2`). Closed wire-cycle uses two fresh names `1_{\hat\beta_w \check\alpha_w} 1_{\hat\alpha_w \check\beta_w}`.
- **Lemma 1 (forest structure):** Simple overlap rules out any box-vertex `B_0 ∈ C(B_1) ∩ C(B_2)` for incomparable `B_1, B_2`. Exact.
- **Lemma 2 (node box chains):** Simple overlap + `BG4` make `C(j)` an upward-closed chain. Exact.
- **Lemma 3 (wire decomposition & contexts):** `BG1` + no isolated wire-vertices partition `W(X)` into Types (i)–(iv) (incl. self-loops `u = v`, open `k >= 2`, closed `k >= 1`). `BG3` gives constant box membership `S_w` along each wire and `C(u) ⊆ S_w`. Checked every subcase for `C1`, `C2` (contiguity & boundary covering), and `C3`:
  - Types (iii)–(iv): `S_w` upward-closed chain (`es = [], bs = S_w`).
  - Type (ii): `E = S_w \ C(u)` contiguous chain disjoint from `C(u)`.
  - Type (i) Case 1 (`C_u, C_v` incomparable): `S_w = C_u ∪ C_v` proved cleanly in all 3 subcases using Lemma 1 and simple overlap; `es = [], bs = L`.
  - Type (i) Case 2 (`C_u ⊆ C_v`): `E = S_w \ C_v` contiguous, `B <_X min P_v` when `P_v ≠ ∅`, boundary contiguity `E ≺_X P_v`, and `es = E, bs = C_u`.
- **Construction & Round-Trip:** Fresh wire names `α_w` (Types i–ii) and `(α_w, β_w)` (Types iii–iv), recursive forest assembly `G_B`, `F1`–`F2`, `C1`–`C3`, `BG3` `∞`-tag preservation, empty graph (`G = 1`), empty boxes (`[1]^B`), and wire-homeomorphic equivalence `I(G) ≡ (X, nhd)` all hold.

## Non-Blocking Nits
1. Hygiene: remove leftover `targets/quick-1511.01573-bang-tensor-bijection/__pycache__/`.
2. Minor wording note (`PROOF.md:107`): `Def. \ref{def:nhd_order}` bullet 1 uses sets `{w : w -> N}`, implicitly assuming each incoming/outgoing wire name appears exactly once in `nhd(N)` (matching `F1`).

## Independent Clean-Room Verification
- Script: [check_quick15.py](file:///Users/kolin/.gemini/antigravity/brain/51f34363-cd3f-4446-a07c-9ecf74f01c33/scratch/check_quick15.py) (zero-float).
- Exit code `0`: `CLEANROOM_QUICK15_ALL_OK` (covers Type (i) incomparable, Type (i) nested `E`, Type (i) incomparable `E`, Type (i) self-loop with outer `E`, Types (ii)+(iii)+(iv) together, isolated wire-vertex rejection, and empty graph `G = 1`).

## Audit of Finder's `verify.py`
- Read in full (563 lines). AST audit clean:
  - `imports: ['itertools.combinations', 'itertools.product']`
  - `floats: [] float_calls: [] divs: [] fdivs: []`
- Executed with `.venv/bin/python -B -W error -u targets/quick-1511.01573-bang-tensor-bijection/verify.py`, exit code `0`:
  - `test_all_single_wire_posets PASS: 926 valid !-graphs reconstructed & round-tripped`
  - `test_multi_wire_two_nodes PASS: 75 valid multi-wire !-graphs reconstructed & round-tripped`
  - `test_isolated_wire_vertex_counterexample PASS: literal counterexample + witnesses + diamond rejected`
  - `ALL VERIFICATION CHECKS PASSED`

## Residuals
- Gate 2 novelty check (`watch-2`) pending (note `S2 429` & `OA $0`, check Quick 2015 thesis / later QPL).
