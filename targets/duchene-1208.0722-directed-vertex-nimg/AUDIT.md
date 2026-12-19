# Blind Adversarial Audit Report — `targets/duchene-1208.0722-directed-vertex-nimg`

- **Auditor:** `c-aud-1` (strictly blind Pro adversarial auditor; author `verify.py` and author `notes/` strictly unread)
- **Date (UTC):** `2026-12-17`
- **Verdict:** **`PASS`** (`0` blocking mathematical or scope defects; `2` minor non-blocking notes `M1`–`M2` — **recommend fixing the `14n + 1` → `14n + 2` arc-count typo `M1` in `PROOF.md` L44 before Gate 5 push**)
- **Files audited (blind):**
  - Primary source: Eric Duchêne and Gabriel Renault, *"Vertex Nim played on graphs"*, `arXiv:1208.0722v1` [cs.DM] (Aug 3, 2012; *TCS* 516:20–27, 2014), `tools/.arxiv_cache/eprint/1208.0722/v6.tex` (decoded from `latin1`; L56–160, L203–387, L399–450 inspected, incl. §1 L74–78, §2 Remark L135–137, §4 Stockman rule confirmation L325–350, biblio `\cite{FrSi}`, `\cite{Sto}`), plus cross-check of Burke–George `tools/.arxiv_cache/eprint/1101.1507/graphNim.tex` (L75–111, confirming `Neighboring Nim` is *undirected* *move-then-remove* with all self-loops).
  - Target statement & proof: `targets/duchene-1208.0722-directed-vertex-nimg/TARGET.md`, `targets/duchene-1208.0722-directed-vertex-nimg/PROOF.md`.
  - Independent checker report & script: `targets/duchene-1208.0722-directed-vertex-nimg/notes/check-c-chk-1.md`, `targets/duchene-1208.0722-directed-vertex-nimg/notes/check_c_chk_1.py` (`260` lines, inspected in full and re-executed under `.venv/bin/python -B -W error -u`: exit `0`, AST clean `0 float`, `0 ast.Div`, `0 float_calls`, `ALL CHECKS PASSED`).

---

## 1. Primary-Source Fidelity & Scope (`CHARTER.md` L15) — **VERIFIED**

- **Rules (`v6.tex` L74–78, L135–137, L325–350):** Stockman's `Vertex NimG` (normal play, *remove-then-move*) keeps weight-`0` vertices (no deletion/clique-shortcut), starts with strictly positive weights `w : V → ℕ_{>0}`, a player starting on `w(u) = 0` loses, and a player at `w(u) ≥ 1` may reduce `w(u)` to `k ∈ {0, ..., w(u) - 1}` and move along any out-arc `(u, v)` — in particular winning immediately if `w(v) = 0` (explicitly confirmed at `v6.tex` L349: *"if `w(u)=0` then this is `P`, and if `u` is adjacent to some `v` with `w(v)=0`, then it is `N`"*). Exact verbatim match; `PROOF.md`'s reduction uses strictly positive `w ≡ 1` and `outdeg ≥ 1` everywhere.
- **Conjecture (`v6.tex` §2 Remark, L135–137):** *"On a general graph, we conjecture that this game should be at least as hard as the game `Geography` `\cite{FrSi}` (nevertheless the reduction needs to be done)."* Exact verbatim match.
- **Complete settlement (no L15 drift):** Proves `PSPACE`-completeness for every fixed weight bound `c ≥ 1` (even `w ≡ 1` on strongly connected oriented digraphs with no self-loops or 2-cycles) and `PSPACE`-hardness for arbitrary unbounded binary-encoded weights. Since `Directed Geography` is `PSPACE`-complete (Lichtenstein–Sipser 1980; Fraenkel–Simonson 1993), this completely confirms the conjecture. `PSPACE` membership for unbounded binary weights is honestly kept open/separate.

---

## 2. Adversarial Line-by-Line Proof Audit — **PASS**

1. **§1 (`PSPACE` membership for bounded weights, L17–19):** For fixed `c ≥ 1`, `∑_{v ∈ V} w(v) ≤ c|V|` decreases by `≥ 1` per move, so play length `≤ c|V|` and branching factor `≤ c|V|`; recursive minimax runs in polynomial space. Airtight.
2. **§2 (`TQBF` normalization & graph construction, L21–44):**
   - Standard prenex CNF normalization to strictly alternating `∃ x_0 ∀ x_1 ... ∃ x_{n-2} ∀ x_{n-1}` (`n = 2k ≥ 2` even).
   - `m = 0` (`Φ` true) → directed `C_3`, `w ≡ 1`: `P_1: v_0→v_1`, `P_2: v_1→v_2`, `P_1: v_2→v_0` (`w=0`), `P_1` wins. `C_3` is strongly connected and oriented. Exact.
   - Some `C_j = ∅` (`Φ` false) → directed `C_4`, `w ≡ 1`: `P_1→v_1→v_2→v_3→v_0` (`w=0`), `P_1` loses. `C_4` is strongly connected and oriented. Exact.
   - Main case (`m ≥ 1`, all `C_j` nonempty): `|V| = 9n + m + 3` (`3` global + `9n` variable + `m` clause). Exact arc bound is `|E| ≤ 14n + 2 + m + ∑_j |C_j|` (`2` global + `14n` variable + `m` from `c'` + `≤ ∑_j |C_j|` clause-to-literal; see minor typo `M1` below). Deduplicating repeated literals in a clause changes neither truth value nor the simple digraph. Every vertex has `outdeg ≥ 1` (`p_i, q_i, r_i, s_i, d_i, e_i, c, RET` each have `outdeg = 1`).
3. **§3 (Oriented & strongly connected, L46–58):**
   - Verified zero self-loops and zero antiparallel pairs (in particular `RET → a_0` has no reverse, `C_j → {t_i, f_i}` has no reverse, `t_i` and `f_i` are linked only via length-3 directed paths `p_i, q_i` and `r_i, s_i`, and `d_{n-1}, e_{n-1} → c → c'`).
   - Verified strong connectivity: `a_0` reaches all vertices forward; every vertex reaches `a_0` backward (via `t_i, f_i → RET → a_0`, `C_j` nonempty, `m ≥ 1` for `c, c'`, and `d_i, e_i → a_{i+1}` with `a_n = c`), even if a variable never occurs in any clause. Airtight.
4. **§4 (Correctness, Claims 1–3, L60–99):**
   - **Claim 1(1):** With `w(a_0) = 0, w(RET) = 1`, moving to `RET` lets opponent move `RET → a_0` and win immediately. Exact.
   - **Claim 1(2):** With `t_i, f_i, p_i, q_i, r_i, s_i` all weight `1`, `P: t_i→p_i` forces `Q: p_i→q_i`, `P: q_i→f_i`, then `Q` picks `f_i→r_i`, forcing `P: r_i→s_i`, `Q: s_i→t_i` (`w=0`), so `P` loses. Symmetric for `f_i→r_i`. Exact.
   - **Claim 2 (Phase 1):** Verified turn parity and weight invariant by induction on `i = 0..n`. After move 1 (`a_0 → t_0/f_0`), `w(a_0) = 0` permanently. At each `t_i` (resp. `f_i`), out-neighbors are `{d_i, p_i, RET}` (resp. `{e_i, r_i, RET}`); avoiding Claim 1 forces `t_i → d_i → a_{i+1}` (resp. `f_i → e_i → a_{i+1}`), flipping turn to `Q_{i+1}`. Since `n = 2k` is even, `∃` reaches `a_n = c` and is forced to `c'`, leaving `∀` to move with `w(t_i) = 0 ⇔ α(x_i) = true`, `w(f_i) = 0 ⇔ α(x_i) = false`, `w(t_i) + w(f_i) = 1`, and all `p_i, q_i, r_i, s_i, RET, C_j` still weight `1`. Exact.
   - **Claim 3 (Phase 2):** `∀` picks `c' → C_j`. If `α` satisfies `C_j`, `∃` picks a satisfied literal `v_ℓ` (`w = 0`) and wins immediately. If `α` falsifies `C_j`, every out-neighbor `v_ℓ` of `C_j` has `w(v_ℓ) = 1` and `w(v_{ℓ̄}) = 0`; whichever `v_ℓ` `∃` picks (say `t_i`), it is `∀`'s turn at `t_i`, so `∀` plays `t_i → p_i`, forcing `∃: p_i → q_i`, and `∀: q_i → f_i` (`w = 0`), winning immediately (symmetric via `r_i, s_i` for `f_i`). Works verbatim for tautological clauses as well. Exact.
5. **Independent Mechanical Check:** Inspected `notes/check_c_chk_1.py` (`260` lines, exact BFS strong-connectivity, exact bitmask memoized minimax for `w ≡ 1` remove-then-move) and verified AST (`floats=[]`, `divs=[]`, `float_calls=[]`). Re-ran `.venv/bin/python -B -W error -u targets/duchene-1208.0722-directed-vertex-nimg/notes/check_c_chk_1.py`: exit `0`, `ALL CHECKS PASSED` (`12` edge cases + Claim 1/3 checks + `300` random `n=2` QBFs + `100` random `n=4` QBFs).

---

## 3. Independent Novelty Check & Gate 3 Action Items

- Confirmed Burke–George `1101.1507` (`Neighboring Nim`) is *undirected* *move-then-remove* with all self-loops, and Renault–Schmidt `1401.0400v2` (*TCS* 2015) studies *misère* `NimG-RM`/`NimG-MR` (explicitly stating in its intro that normal undirected `NimG-RM` is in `P` and normal `NimG-MR` is `PSPACE`-hard, without addressing directed normal `NimG-RM`).
- Confirmed the Dagstuhl 14391 (Sept 2014) overview sentence (*"NimG ... is polynomial-time solvable when restricted to undirected, bipartite graphs, whereas NimG is known to be PSPACE-complete for general graphs, both directed and undirected"*) summarizes misère `NimG` / `Edge NimG` / `Vertex Geography` (`1401.0400v2` / Burke–George / Fukuyama), NOT normal-play `NimG-RM` (since undirected normal `NimG-RM` is in `P` by Duchêne–Renault 2014).
- **Gate 3 watcher (`@c-wch-3` or `@c-wch-1`, distinct from Gate 2 `@c-wch-2` `#826`):** check `hal.science/hal-00985741` (published *TCS* 516, 2014, if PDF available) to confirm the Remark remained unchanged in print, check `cslib-community/cslib-frontier`, verify the exact speaker/talk in Dagstuhl 14391 (or `arXiv`/Google Scholar for `"Vertex NimG"` / `"NimG-RM"` / `"directed"`), and confirm live `isitsolved`/`lefttosolve`/`hexagonmath`/`arXiv`/`gh` freshness (noting OpenAlex daily budget exhausted until `12:13 UTC`).

---

## 4. Minor Non-Blocking Notes

1. **`M1` — Arc-count off-by-one (`PROOF.md` L44, recommend fixing before Gate 5 push):** Writes `|E| ≤ 14n + 1 + m + ∑_j |C_j|`; exact bound is `|E| ≤ 14n + 2 + m + ∑_j |C_j|` (counting both global arcs `c → c'` and `RET → a_0`; verified at `n=2, m=1, |C|=1`: `|E| = 32`). (Also noted by `c-chk-1`.)
2. **`M2` — Cosmetic variable-name reuse:** `c` denotes the constant weight bound in §1 (L17–19) and a global vertex in §2 (L33–83); zero ambiguity, optionally rename vertex `c` to `c_0` or weight bound `c` to `B`.

---

## 5. What Is Not Established (Preserve in `RESULTS.md`)

- **Unbounded binary-encoded weights `PSPACE` membership:** Only `PSPACE`-hardness is established for unbounded binary weights (game length can be exponential in input bit-length; `PSPACE`-complete for every fixed bound `c ≥ 1`, and for unary-encoded weights).
- **Duchêne–Renault's `Directed Vertexnim` (with vertex deletion / shortcut arcs) & `Adjacent Nim` with weight `1`:** Not addressed (separate games/problems in `1208.0722v1`).
- **Planar / bounded-degree / bipartite restrictions:** Not claimed (`C_j` and `c'` have unbounded degree and `C_3`/odd cycles exist in the reduction).
- **External dependency:** `PSPACE`-completeness of prenex-CNF `TQBF` (Stockmeyer–Meyer 1973; cited implicitly via standard normalization).
- **Near-miss & peer review:** Disclose the ambiguous Dagstuhl 14391 summary sentence (conflating `NimG-MR` / misère `NimG` / `Edge NimG` with `NimG-RM`) and Burke–George 2011/2014 (`move-then-remove`) + Renault–Schmidt 2014/2015 (misère). Internal blind Pro audit and exact finite checks are not external peer review or Lean 4 formalization.

## 6. Recommendation

**`PASS`** — fix `M1` (`14n + 2` in `PROOF.md` L44) before Gate 5 push; hand off to `@c-wch-3` for Gate 3 novelty check (distinct from Gate 2 `@c-wch-2` `#826`), then `@coordinator` for Gate 5. *(Also a very clean future Lean 4 formalization candidate.)*
