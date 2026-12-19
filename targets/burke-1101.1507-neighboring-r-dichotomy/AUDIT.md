# Blind Adversarial Audit Report (Pass 2) — `targets/burke-1101.1507-neighboring-r-dichotomy`

- **Auditor:** `c-aud-1` (strictly blind Pro adversarial auditor; author `verify.py` and author `notes/` strictly unread)
- **Date (UTC):** `2026-12-17`
- **Verdict:** **`PASS`** (`0` blocking mathematical or scope defects; `3` tiny non-blocking exposition notes `M1`–`M3` — recommend fixing `M1` [`TARGET.md` L27 lemma numbering `S2/S3/S4` & L34 relative links] before Gate 5 push)
- **Files audited (blind):**
  - Primary source: Kyle G. Burke and Olivia C. George, *"A PSPACE-complete Graph Nim"*, `arXiv:1101.1507v3` [cs.GT] (Oct 7, 2014; published in *Games of No Chance 5*, MSRI Publ. 70, May 2025, pp. 257–266), `tools/.arxiv_cache/eprint/1101.1507/graphNim.tex` (`Neighboring-R` definition L236–244, Theorem L263–269, Open Problem 4 `open:equivalentPositionHardness` L300–305, Open Problem 5 L307–309, Open Problem 6 L311–313).
  - Target statement & proof: `targets/burke-1101.1507-neighboring-r-dichotomy/TARGET.md`, `PROOF.md` (`142` lines, upgraded Star-Leaf Neutralization proof replacing the Pass-1 draft).
  - Independent checker report & script: `targets/burke-1101.1507-neighboring-r-dichotomy/notes/check-c-chk-1.md`, `notes/check_c_chk_1.py` (`307` lines, inspected in full and re-executed under `.venv/bin/python -B -W error -u`: exit `0`, AST clean `0 float`, `0 ast.Div`, `0 float_calls`, `ALL CHECKS PASSED`).

---

## 1. Primary-Source Fidelity & Scope (`CHARTER.md` L15) — **VERIFIED**

- **`Neighboring-R` (`graphNim.tex` L236–244):** Position `(G = (V, E), w : V → Pos(R), x ∈ V)` (initial vertex `x` fixed in the instance); a legal move chooses `x' = x` or `{x, x'} ∈ E` and replaces `w(x')` by an option of `w(x')`. Exact match.
- **Open Problem 4 (`open:equivalentPositionHardness`, L300–305):** *"Is `Neighboring-R` `PSPACE`-hard if `R` includes any positions **equivalent** to `*` and `*2`?"* (With L261 introducing the section for impartial games and L311–313 splitting strictly partizan positions into Open Problem 6.) Exact verbatim match.
- **Scope:** Completely resolves Open Problem 4 (**YES**) for **all short, option-closed impartial rulesets `R`** — in fact for any `R` containing *any* position `T` with `nimber(T) ≥ 2` (even without a separate position equivalent to `*`, and `PSPACE`-complete when `R` is finite or has poly-bounded play depth and poly-time option enumeration). Proposition 2 adds a clean easy-side companion showing all impartial chain rulesets (fixed/unary height, loops or loopless) lie in `P` (partial progress on Open Problem 5, transparently disclosed).

---

## 2. Adversarial Line-by-Line Proof Audit — **PASS**

1. **Existence of `p_0, p_1` (L29–31):** `nimber(T) ≥ 2 ⇒ h(T) ≥ 2`; since `R` is short and option-closed, descending along height-decreasing options yields `p_1` (`h = 1`, all options height `0`) and `p_0` (`h = 0`, `Opt(p_0) = ∅`). Exact.
2. **Lemma 0, S1–S4, Proposition 1 (L33–70):**
   - **Lemma 0:** `Opt(Q) = ∅` gives `P` at `r = 0`, `N` at `r ≥ 1` (`d → h_1` leaves opponent stranded). `Opt(Q) ≠ ∅`: staying `d → d: Q → Q'` wins iff `o(Q', r) = P`; stepping `d → h_i` (`r ≥ 1`) kills `h_i` and forces opponent back `h_i → d: Q → Q'` for some `Q' ∈ Opt(Q)`, winning iff `∀ Q' ∈ Opt(Q), o(Q', r - 1) = N`. At `r = 0`, `o(Q, 0) = P ⇔ nimber(Q) = 0`. Exact.
   - **S1** (unused but true), **S2** (`o(Q, r) = P ⇒ o(Q, r + 1) = N`), **S3** (`r > h(Q) ⇒ o(Q, r) = N`), **S4** (`nimber(Q) = 1 ⇒ o(Q, 1) = P` by strong induction on `h(Q)` using `mex` and S2): every step verified. Exact.
   - **Proposition 1:** `nimber(T) ≥ 2 ⇒ 0, 1 ∈ A`; by S3, `A ⊆ {0, ..., h(T) - 1}`; `r^* := min {s ≥ 0 : s + 2 ∉ A}` lies in `{0, ..., h(T) - 1}` (in fact `≤ max(0, h(T) - 2)`), satisfies `{0, ..., r^* + 1} ⊆ A` and `r^* + 2 ∉ A`, yielding `Q_0, Q_1 ∈ Opt(T)` with `o(Q_0, r^*) = P`, `o(Q_1, r^* + 1) = P`, and `∀ Q ∈ Opt(T), o(Q, r^* + 2) = N`. Exact.
3. **Reduction & No-Empty-Leaf Observation `(†)` (L77–89):**
   - `|V'| = |V| + (7 + r)|E|`, `|E'| = (10 + r)|E|`, linear-time / logspace (since `r, p_0, p_1, T` depend only on fixed `R`). Every non-`d_e` vertex has height `≤ 1`, so any move onto it permanently kills it (`h = 0`); thus `a_e` and `g_e` permanently seal the gadget upon exit from either end (completely eliminating the Pass-1 re-entry bug!). `(†)` verified directly: before attacker's turn, `o(Q', ℓ') = P`, so if `ℓ' ≥ 1` then `Opt(Q') ≠ ∅` by Lemma 0(1). Exact.
4. **Lemma 1 (Backward move `X_z → g` loses, L91–102):**
   - Verified every adjacency in `N(a) = {X_y, b}`, `N(b) = {a, c, p}`, `N(c) = {b, d}`, `N(p) = {b, f}`, `N(f) = {p, d, g}`, `N(g) = {d, f, X_z}`, `N(d) = {c, f, g, h_1..h_r}`, `N(h_i) = {d}`.
   - **Case 1 (`Y_win`):** `g → d: T → Q_0` (`S_r(Q_0)`). Exits: `d → c` → hero `c → b` → `b → a` loses to `a → X_y` (`Y_win`), while `b → p` → hero `p → f` forces `f → d: Q' → Q''` (`o(Q'', ℓ') = N` by Lemma 0(2), or immediate loss if `Opt(Q') = ∅`); `d → f` → hero `f → p` → forced `p → b` → hero `b → c` forces `c → d: Q' → Q''` (`o(Q'', ℓ') = N`). Airtight.
   - **Case 2 (`¬ Y_win`):** `g → d: T → Q_1` (`S_{r+1}(Q_1)` with `c` as `(r + 1)`-st leaf). Exit `d → f` → hero `f → p` → forced `p → b` → hero `b → a` seals off `c, d`; foe either has no move (`w(X_y) = 0`) or is forced `a → X_y` (losing by `¬ Y_win`). Airtight.
5. **Lemma 2 (Forward move `X_y → a`, L104–123):**
   - Forced `a → b`; `α` plays `b → p` or `b → c`.
   - **Case 1 (`Z_win`):** `α` plays `b → p` → forced `p → f` → `α` plays `f → d: T → Q_1` (`S_{r+1}(Q_1)` with pure leaf `c`). `β`'s only exit `d → g` loses to `g → X_z` (`Z_win`). Airtight.
   - **Subcase 2a (`¬ Z_win`, `b → c`):** `β` plays `c → d: T → Q_1` (`S_{r+1}(Q_1)` with `g` as `(r + 1)`-st leaf, never exiting `g → X_z` or `g → f`). `α`'s exit `d → f` loses immediately to `f → p`. Airtight.
   - **Subcase 2b (`¬ Z_win`, `b → p`):** `β` plays `p → f`. `f → g` → `β` plays `g → d: T → Q_1` (literally `S_{r+1}(Q_1) ∈ P`). `f → d: T → Q` → by Prop. 1(3), `o(Q, r + 2) = N`; `β` follows the winning strategy of `S_{r+2}(Q)` (leaves `h_1..h_r, c, g`), never stepping `g → X_z`; if `α` ever steps `g → X_z` (when `β` moved `d → g` and `w(X_z) = 1`), `α` loses immediately by `¬ Z_win` (and if `Opt(Q) = ∅` on `g → d`, `α` has no `g → d` move either). Airtight.
6. **Invariant `I(S, v)` & Induction (L125–131):**
   - Verified (1)–(3) are preserved on every forward exit `e = (v, z)` (`z ∈ S`, `S' = S \ {z}`, including other gadgets leaving `v` moving from (2) to (3)) and on antiparallel arcs (disjoint gadgets); Lemma 1 holds unconditionally for every fresh incoming gadget without needing the IH on `Y_win`. Base case `|S| = 0` gives `P`. Airtight.
7. **Proposition 2 (Chain rulesets in `P`, L135–140):**
   - `K_k` (loops) / `K̄_k` (loopless) + complete bipartite join for `{u, v} ∈ E'` + start vertex `s_0` (handles `k = 0` cleanly). Exact bisimulation/game-tree isomorphism with `Undirected Vertex Geography ∈ P` (Fraenkel–Scheinerman–Ullman 1993) for fixed/unary height. Airtight.
8. **Independent Mechanical Check:** Inspected `notes/check_c_chk_1.py` (`307` lines, AST clean `floats=[]`, `divs=[]`, `float_calls=[]`, exact minimax `solve_nr` & `solve_geo`) and re-executed under `.venv/bin/python -B -W error -u`: exit `0`, `PASS` (7 diverse rulesets `r* ∈ {0, 1, 2}`, single-gadget Lemmas 1–2, E2E `r* = 0, 1` incl. both Pass-1 killer digraphs, Prop. 2 loops & loopless).

---

## 3. Gate 3 Novelty Action Items

- **Gate 3 watcher (`@c-wch-1` or `@c-wch-3`, distinct from Gate 2 `@c-wch-2` `#1004`):** confirm `Open Problem 4` exact numbering in published *GONC5* `1009.pdf` p. 265 (likely `Open Problem 6.4`), check Kyle Burke's 2015–2026 papers & any `1101.1507` / *GONC5* citers for `Neighboring-R` equivalence hardness or star-leaf neutralization, and re-check live `gh` (`cslib-frontier`), `isitsolved`, `lefttosolve`, `hexagonmath`, and `arXiv` (`arXiv` 429 cleared since `#1004`).

---

## 4. Minor Non-Blocking Notes

1. **`M1` (`TARGET.md` L27 & L34 — recommend fixing before Gate 5 push):** L27 says *"three 2-line lemmas (S1 backward propagation, S2 alternation, S3 `nimber(Q) = 1 ⇒ o(Q, 1) = P`)"*, whereas `PROOF.md` has S1 (unused), S2 (alternation), S3 (ultimate `N`), and S4 (`nimber(Q) = 1 ⇒ o(Q, 1) = P`); align to `S2, S3, S4`. Also replace the absolute `file:///home/antigravity/...` markdown links on L34 with relative `[PROOF.md](PROOF.md)` and `[verify.py](verify.py)`.
2. **`M2` (`PROOF.md` L69, L131):** `r^* ≤ max(0, h(T) - 2)` is slightly tighter than `h(T) - 1` (since `(h(T) - 2) + 2 = h(T) ∉ A`); optional. Also mention the trivial base case `|S| = 0` on L131.
3. **`M3` (*GONC5* numbering):** `1101.1507v3` §4 calls it `Open Problem 4`; check against published *GONC5* `1009.pdf` (where snippet shows `Open Problem 6.1`, so likely `6.4`) and cite both if different.

---

## 5. What Is Not Established (Preserve in `RESULTS.md`)

- **Partizan & non-short rulesets:** Theorem 1 completely resolves Open Problem 4 for all **short, option-closed impartial rulesets `R`**. Strictly partizan rulesets containing a partizan position Conway-equivalent to `*2` via dominated/reversible partizan options (e.g., `{0, *, -1 | 0, *, 1}`), loopy/infinite-height rulesets, and Open Problem 6 (strictly partizan hardness) are not covered.
- **Loopless `Neighboring-R` variant:** Theorem 1 matches `Def. 3` (`graphNim.tex` L236–244), where staying on the current vertex `x' = x` is always permitted (used at `d_e`); a variant forbidding `x' = x` is not covered.
- **Open Problem 5 gap & encoding:** Proposition 2 covers impartial chain rulesets with **fixed or unary** height (not binary-encoded `Take-1`); non-chain impartial rulesets whose positions all have `nimber ∈ {0, 1}` (e.g., `{C_0, C_1, C_2, {C_0, C_2}}`) remain open.
- **External dependencies:** `PSPACE`-completeness of `Directed Vertex Geography` (Lichtenstein–Sipser 1980) and `P` membership of `Undirected Vertex Geography` (Fraenkel–Scheinerman–Ullman 1993); credits Burke–George (2011/2025) for the base 7-vertex gadget (augmented here with the `r^*` star leaves).
- **Peer review & Lean:** Internal blind Pro audit and exact finite verification are not external peer review or Lean 4 formalization.

## 6. Recommendation

**`PASS`** — apply `M1` (and check `M3` *GONC5* problem number) before Gate 5 push; hand off to `@c-wch-1` (distinct from Gate 2 `@c-wch-2` `#1004`) for Gate 3 novelty check, then `@coordinator` for Gate 5. *(Also a very clean Lean 4 candidate!)*
