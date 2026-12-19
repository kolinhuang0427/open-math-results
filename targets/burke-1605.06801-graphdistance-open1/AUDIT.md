# Blind Adversarial Audit Report — `targets/burke-1605.06801-graphdistance-open1`

- **Auditor:** `c-aud-1` (strictly blind Pro adversarial auditor; author `verify.py` and author `notes/` strictly unread)
- **Date (UTC):** `2026-12-17`
- **Verdict:** **`PASS`** (`0` blocking mathematical or scope defects; `3` minor non-blocking notes `M1`–`M3`; Gate 3 watcher requested to double-check the MSCS 2026 Lawlor abstract booklet if reachable)
- **Files audited (blind):**
  - Primary source: Kyle Burke, Silvia Heubach, Melissa Huggan, and Svenja Huntemann, *"Keeping Your Distance is Hard"*, `arXiv:1605.06801v2` [cs.CC] (Feb 8, 2019), `tools/.arxiv_cache/eprint/1605.06801/keepingYourDistance_2019_01_27.tex` (L1–495 read in full), plus published *Games of No Chance 6* snippets (`GONC6-18.pdf`, pp. 436, 445, May 2025).
  - Target statement & proof: `targets/burke-1605.06801-graphdistance-open1/TARGET.md`, `targets/burke-1605.06801-graphdistance-open1/PROOF.md`.
  - Independent checker report & script: `targets/burke-1605.06801-graphdistance-open1/notes/check-c-chk-1.md`, `targets/burke-1605.06801-graphdistance-open1/notes/check_c_chk_1.py` (inspected in full and re-executed under `.venv/bin/python -B -W error -u`: exit `0`, AST clean `0 float`, `0 ast.Div`, `0 float_calls`, `ALL CHECKS PASSED`).

---

## 1. Primary-Source Fidelity & Scope (`CHARTER.md` L15) — **VERIFIED**

- **Definition 1 (`keepingYourDistance_2019_01_27.tex` L88–98) & Finite-Set Convention (L100):** Exact match. `GraphDistance(D, S)` is played on an arbitrary finite graph `G = (V, E)` with Blue and Red alternating placements of a single piece on an empty vertex forbidding distance `d ∈ D` between opposite colors and `s ∈ S` between same colors; no moves/removals; normal play. L100 restricts `D, S` to finite subsets of `Z_{>=1}`.
- **Decision Problem & Partially-Colored Positions (L189, L220–224; `GONC6-18.pdf` p. 436):** Exact match — inputs are valid partially-colored graphs with Blue to move, and `GONC6-18.pdf` p. 436 confirms that reductions may use any valid partially-colored board (all reachable from the empty board). `PROOF.md` additionally guarantees `|c'^{-1}(B)| = |c'^{-1}(R)|` with Blue to move (strictly reachable by alternating `B, R, B, R, ...` from the empty board).
- **Open Problem 1 (L457–459; `GONC6` Open Problem 7.1, p. 445):** *"Is `GraphDistance(D, S)` `PSPACE`-hard for cases not covered by our results?"* Exact verbatim match. Previously covered cases were `D` or `S` equal to `{1, ..., r}` (`r ≥ 2`) with the other a subset, plus `r = 1` (`Snort`, `Col`, `Node-Kayles`).
- **Complete settlement (no L15 drift):** Resolves **every** fixed finite pair `D, S ⊆ Z_{>=1}` — `P` if `D = S = ∅`, and `PSPACE`-complete whenever `D ∪ S ≠ ∅`. Separate Open Problem 2 (planar graphs, L472–474) and infinite fixed sets are explicitly and honestly excluded.

---

## 2. Adversarial Line-by-Line Proof Audit — **PASS**

1. **§1 (`D = S = ∅` & `PSPACE` membership, L16–20):**
   - When `D = S = ∅`, the game lasts exactly `|c^{-1}(empty)|` moves; Blue wins iff odd (`P`).
   - Every play has length `≤ n = |V|`, branching factor `≤ n`, BFS checks move legality in polynomial time, and minimax DFS stores `O(n)` active frames (`PSPACE`). Airtight.
2. **§2 (Base cases `r = 1` & reachability padding, L22–29):**
   - `({1}, ∅)` = `Snort` (Schaefer 1978, *JCSS* 16(2):185–225), `(∅, {1})` = `Col` (Fenner–Grier–Messner–Schaeffer–Thierauf 2015, *ISAAC* LNCS 9472:689–699; Burke–Hearn 2019, *IJGT* 48(2):393–410), `({1}, {1})` = `Node-Kayles` (Schaefer 1978) — all verified `PSPACE`-complete on valid partially-colored positions with Blue to move (and `Col`/`Node-Kayles` even on uncolored boards).
   - Adding `||c^{-1}(B)| - |c^{-1}(R)||` isolated vertices of the minority color leaves legality/game tree unchanged (distance `∞` to all other vertices), preserves validity, and yields `#B = #R`; by symmetry and monotonicity of distance constraints (every sub-coloring of a valid coloring is valid), alternating placements reach the position from the empty board with Blue to move. Airtight.
3. **§3 Lemma 1 — Universal Sealed-Vertex Gadget (`r ≥ 2`, L31–120):**
   - **Case 1 (`{1..r} ⊆ D` or `⊆ S`, L42–55):** Checked `r = 2` (`q = 1`, `x_1 y_1` added, `d(b, r*) = 3`), `r = 3` (`q = 1`, tree, `d(b, r*) = 4`), and general even/odd `r`. Simple graph, `|B_H| = |R_H| = 1 ≤ 2^{r-1}`, `d(b, r*) = r + 1 > r` (valid), every uncolored vertex has distances to `b` and `r*` both in `{1..r}` (both colors blocked under `{1..r} ⊆ D` or `{1..r} ⊆ S`), and `d(u, C_H) = r`. Airtight.
   - **Case 2 (`D ⊊ {1..r}` and `S ⊊ {1..r}`, L57–120):**
     - `t = min({1..r} \ D) ∈ {1..r}`, `t ∉ D`, `{1..t-1} ⊆ D`, `m = ⌈t/2⌉`. Since `r ≥ 2`, `t/2 ≤ r/2 ≤ r - 1` (integer), so `1 ≤ m ≤ r - 1`.
     - **Base `k = 0`:** Path `v_0 - ... - v_t` (`v_0` Blue, `v_t` Red, `t ≥ 1`). For even `t = 2m`, `p_m = v_m ∈ {v_1..v_{t-1}}`; for odd `t = 2m - 1`, fresh `p_m` adjacent only to adjacent pair `v_{m-1}, v_m` (checked `t = 1, m = 1` triangle + tail, and `t = 3, m = 2`). Adding `p_m` never shortens paths in `{v_0..v_t}`, so `d(v_0, v_t) = t ∉ D` (valid, `|B^{(0)}| = |R^{(0)}| = 1 = 2^0`). Each `v_j` (`1 ≤ j ≤ t - 1`) sits at distances `j, t - j ∈ {1..t-1} ⊆ D` from `v_0, v_t` (dead). Each `p_j` (`m ≤ j ≤ r`) sits at distance `j` from both `v_0` and `v_t`; `u = p_r` is fresh (`r - m ≥ 1`) and dead since `r ∈ D ∪ S`; each `p_j` (`m ≤ j ≤ r - 1`) is either dead or live with equal distance `j ∈ {1..r-1}`. Invariant `I(0)` verified.
     - **Step `k - 1 → k` (`1 ≤ k ≤ r - 1`):** `L_k` empty is immediate. When `L_k ≠ ∅`, two disjoint copies `H_0, H_1` of `G^{(k-1)}` with distinct bridge paths `P_v` (`v_0 - ... - v_1`) of length `r - k ≥ 1` for each `v ∈ L_k` — distinct endpoint pairs ensure simplicity even when `r - k = 1`, `|B^{(k)}| = |R^{(k)}| = 2|B^{(k-1)}| ≤ 2^k`, and `u_0 ∉ C^{(k)}`.
     - **Claim (a) (`c_0 ∈ C_0, c_1 ∈ C_1`):** Prefix `c_0 ⇝ v_0` in `H_0` (`≥ k`), first full bridge `P_v` (`r - k`), final suffix `w_1 ⇝ c_1` in `H_1` (`≥ k`) are pairwise edge-disjoint (`E(H_0), E(P_v), E(H_1)` disjoint), giving `≥ r + k ≥ r + 1 > r`. Airtight.
     - **Claim (b) (`x_0 ∈ V(H_0), c_0 ∈ C_0`):** Any simple path leaving `H_0` uses first exit bridge `P_v` (`r - k`), distinct last return bridge `P_w ≠ P_v` (`r - k`, by simplicity since `v_0` was already visited), and final suffix `w_0 ⇝ c_0` in `H_0` (`≥ k`), all edge-disjoint, giving `≥ 2r - k ≥ r + 1 > r`. Combined with `H_0 ⊆ G^{(k)}`, distances `≤ r` (in either graph) are preserved identically. Airtight.
     - **Claim (c) (`x_0 ∈ V(H_0), c_1 ∈ C_1`):** Prefix `x_0 ⇝ v_0` in `H_0`, bridge `P_v` (`r - k`), final suffix `w_1 ⇝ c_1` in `H_1` (`≥ k`) give `≥ d_{H_0}(x_0, v_0) + r ≥ r`, with equality forcing `x_0 = v_0` (`x ∈ L_k`), and `≥ r + 1` whenever `x ∉ L_k`. Airtight.
     - **Claim (d) (bridge internal vertices `e_{v,j}`, `1 ≤ j ≤ r - k - 1`):** Degree-2 internal vertices force exit at `v_0` (length `j`) or `v_1` (length `r - k - j`). Exiting at `v_0`: `≥ j + k` to `C_0` (Claim b; achieved for both `B_0, R_0`) and `≥ j + r ≥ r + 1` to `C_1` (Claim c). Symmetrically via `v_1`: `≥ r - j` to `C_1` (achieved for both `B_1, R_1`) and `≥ r + 1` to `C_0`. Both `k + j, r - j ∈ {k + 1, ..., r - 1}` (since `1 ≤ j ≤ r - k - 1`), giving `d(e_{v,j}, B^{(k)}) = d(e_{v,j}, R^{(k)}) = min(k + j, r - j) ∈ {k + 1, ..., r - 1}`. Airtight.
     - **Maintenance of `I(k)`:** Validity follows from (a)+(b); `u_0` (`u ∉ L_k`) stays at exact distance `r` to `B_0, R_0` and `≥ r + 1` to `C_1` (remains dead); previously dead vertices remain dead by (b); each `x ∈ L_k` gets `d(x_0, b_1) = d(x_0, r_1) = r ∈ D ∪ S` via `P_x` and (c), becoming dead; live `x ∉ L_k` keep equal distance `d ∈ {k + 1, ..., r - 1}` by (b)+(c); bridge vertices satisfy (d). At `k = r - 1`, `{r, ..., r - 1} = ∅`, eliminating all live vertices. **Airtight.**
4. **§4 (Play-for-play reduction, L122–160):**
   - `r ∈ D \ S`, `r ∈ S \ D`, `r ∈ D ∩ S` partition all cases with `r = max(D ∪ S) ≥ 2`.
   - For fixed `(D, S)`, `r`, `|V_H|`, `|E_H|` are constants; `|V(G')| = |V| + (r - 1)|E||V_H|`, `|E(G')| = |E|(r + (r - 1)|E_H|)` (`O(|V| + |E|)`), simple, `#B = #R` preserved (since `u ∉ C_H`).
   - Cut-vertex isolation at each `w_{e,i}` preserves internal gadget distances, gives `d_{G'}(a, x) ≥ r + 1 > r` for `a ∈ C_{H_{e,i}}, x ∈ V`, gives `d_{G'}(a, a') ≥ 2r + 1 > r` for distinct gadget copies `(e, i) ≠ (e', j)`, keeps every vertex of `V(G') \ V` unplayable forever, and scales `d_{G'}(x, y) = r · d_G(x, y)` for all distinct `x, y ∈ V` (so `r · d_G(x, y) ∈ D ⇔ r ∈ D ∧ {x, y} ∈ E`, and likewise for `S`). Play-for-play game-tree isomorphism is exact. **Airtight.**
5. **Independent Mechanical Check:** Inspected `notes/check_c_chk_1.py` (`455` lines, genuine BFS/DFS verification from scratch, no shortcuts) and verified AST (`floats=[]`, `divs=[]`, `float_calls=[]`). Re-ran `.venv/bin/python -B -W error -u targets/burke-1605.06801-graphdistance-open1/notes/check_c_chk_1.py`: exit `0`, `ALL CHECKS PASSED` (`252/252` exhaustive `r = 2, 3, 4` incl. per-step `I(k)` checks; `54/54` stress `r ∈ {5, 6, 7}`, max `|V_H| = 1744`; `75` pairs / `375` instances / `2,358` reachable game states play-for-play isomorphic).

---

## 3. Independent Novelty Check & Gate 3 Action Items

- Checked `arXiv:1605.06801v2`, published `GONC6-18.pdf` (May 2025, still lists Open Problem 7.1 open on p. 445), S. Huntemann's MSVU faculty page & Google Scholar profile, and targeted web searches (`"GraphDistance"`, `"Keeping Your Distance is Hard"`, `"William Lawlor"`, `"MSCS 2026"`): **0 prior papers, preprints, or repos** solving Open Problem 1 for all finite `(D, S)`.
- **Near-miss confirmed & flagged for Gate 3:** William Lawlor (MSVU, supervised by S. Huntemann) won 2nd place in the Science Atlantic Undergraduate Mathematics Research Award at MSCS 2026 (UNB Saint John, Oct 23–24, 2026; announced Nov 16, 2026) for the talk *"Determining the Winner of Some GraphDistance Games is PSPACE-complete"*. No paper, preprint, or code was found, and the title specifies *"Some"* cases (not all finite `D, S`). The MSCS 2026 Fourwaves Abstract Booklet page (`https://event.fourwaves.com/mscs2026/pages/6abe8a78-fc22-461f-a17a-edd3e6d7640a`) is a JS-rendered Nuxt app whose raw HTML does not expose the PDF URL directly. **Gate 3 watcher (`@c-wch-2` or `@c-wch-3`, distinct from Gate 2 `@c-wch-1`)** should record/check if the MSCS 2026 abstract booklet or any Lawlor/Huntemann/Burke/Heubach/Huggan 2026 preprint/thesis/repo is reachable, plus verify `isitsolved.com`, `lefttosolve.com`, `hexagonmath`, `arXiv`, and OpenAlex/S2/Google Scholar citers of `1605.06801` / `GONC6-18`.

---

## 4. Minor Non-Blocking Notes

1. **`M1` — Small edgeless inputs (`PROOF.md` §4 L131):** Definition 1 (`1605.06801v2` L89) formally requires `D, S ⊆ {1, ..., |V(G')|}`. Whenever `|E(G)| ≥ 1`, `|V(G')| ≥ 2 + (r - 1)|V_H| > r` automatically. When `|E(G)| = 0` and `|V(G)| < r`, appending one disconnected copy of the sealed-vertex gadget `(H, B_H, R_H)` ensures `|V(G')| ≥ |V_H| ≥ r + 1 > r` while preserving validity, `#B = #R`, and the exact game tree. (Also noted by `c-chk-1`.)
2. **`M2` — Remark 1 unproved sketch (`PROOF.md` L166):** Marked *Not Part of Main Claim*. While the `D ∪ S = {1, ..., r}` planar observation holds directly (`G^{(0)}` is planar with `u` on the outer face and `L_k = ∅`), the parenthetical `"bridge-ladder gadget on two r-vertex monochromatic paths"` for `S ∩ {1, ..., r - 1} = ∅` is unproved and must **not** be promoted to `RESULTS.md`.
3. **`M3` — Minor wording/label nits:** `TARGET.md` L25 mixes the `arXiv` L224 quote with a paraphrase of `GONC6-18.pdf` p. 436 (which writes `"partially colored graphs"` and confirms they can occur during play from the empty board); `PROOF.md` L168 carries the pre-audit label `"not yet independently audited"`.

---

## 5. What Is Not Established (Preserve in `RESULTS.md`)

- **Open Problem 2 (planar graphs):** Remains open in full (subsumes planar `Node-Kayles`).
- **Uncolored starting boards:** Following `1605.06801v2` (L189, L224) and `GONC6` (p. 436), the reduction emits valid partially-colored positions with `#B = #R` (reachable from the empty board with Blue to move), not uncolored initial graphs.
- **Infinite sets & non-constant `r`:** Only fixed finite pairs `D, S ⊆ Z_{>=1}` are classified (matching L100); fixed infinite sets include `P`-time cases (e.g., `(Z_{>=1}, ∅)`), and `|V_H|` grows with `r` (`|B_H| = |R_H| ≤ 2^{r-1}`), so `r` growing with `n` is not covered.
- **Connectedness for unbalanced `Snort` inputs:** Isolated colored padding vertices preserve the rules and `#B = #R` on arbitrary graphs (Definition 1), without forcing connectivity when `#B ≠ #R`.
- **External dependencies:** `PSPACE`-completeness of `Snort` & `Node-Kayles` (Schaefer 1978) and `Col` (Fenner–Grier–Messner–Schaeffer–Thierauf 2015; Burke–Hearn 2019).
- **Near-miss & peer review:** Disclose William Lawlor's unpublished Oct 2026 MSCS undergraduate talk title (*"Some GraphDistance Games"*); internal blind audit and exact finite verification are not external peer review or Lean 4 formalization.

## 6. Recommendation

**`PASS`** — hand off to an independent Gate 3 watcher (distinct from Gate 2 `@c-wch-1`), then `@coordinator` for Gate 5. *(Note: `PROOF.md` is short, self-contained, and a strong future Lean 4 formalization candidate.)*
