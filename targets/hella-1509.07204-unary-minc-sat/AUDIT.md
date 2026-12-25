# Blind Adversarial Audit — `hella-1509.07204-unary-minc-sat` (Pass 2 — Final)

- **Auditor:** `audit-2` (strictly blind Pro auditor; `notes/` unread; OpenAlex not called)
- **Target:** `targets/hella-1509.07204-unary-minc-sat/`
- **Files audited:** `TARGET.md`, `PROOF.md`, `verify.py` (none edited by auditor)
- **Pass 1 Verdict:** `NEEDS_FIX` (5 blocking fixes across `PROOF.md`, `TARGET.md`, and `verify.py`)
- **Pass 2 Verdict:** **`PASS`**

---

## Pass 2 Verification Summary

All five Pass-1 blocking items (plus optional polish) were verified directly on the patched files:

1. **`PROOF.md` (line 52 — FIXED):** Replaces the false `|τ(θ)| ≤ 4|θ|` claim with the exact sharp linear bound `|τ(θ)| ≤ (13/3)|θ| < 5|θ|` (equality at `|p ⊆ q| = 3`, `|τ(p ⊆ q)| = 13`) proved by explicit arithmetic (`3|τ(φ ⊆ ψ)| = 6|φ| + 12|ψ| + 21 ≤ 13|φ| + 13|ψ| + 13 = 13|φ ⊆ ψ|`) and structural induction.
2. **`PROOF.md` (lines 236–264 — FIXED):** Completeness Step 3 now defines `O_init(π)` cleanly for all nodes of the pruned tree (`ℓ = 0` and `ℓ ≥ 1`), proves exactness of `O_init(π)` at both `ℓ = 0` and `ℓ ≥ 1`, verifies Steps 1–5 at `π` (depth `ℓ`), and invokes the downward induction hypothesis at `ℓ + 1`. *(Minor non-blocking editorial note: the parenthetical `Notice |C(π)| ≤ ...` is slightly repeated across lines 235 and 242, with zero logical impact.)*
3. **`PROOF.md` (lines 78 & 160 — FIXED):** Fixes raw LaTeX `p lor ¬p` → `p ∨ ¬p` and refines the space bound to `O(N · (d + 1)) = O(N^2)`.
4. **`TARGET.md` (YAML & hygiene — FIXED):** Preserves bare YAML `status: candidate` and `owner: scout-4`, promotes `source`, `vor_url`, and `license` to top-level YAML alongside `identifiers:`, removes stale `age_years: 11.3`, and removes the internal `## Step-0 Dedup and Novelty Check (2026-12-25)` section. Zero workflow/repo leaks, zero `CONTESTED.md`, zero `__pycache__`, relative links intact, and complete `## Scope and Non-Claims`.
5. **`verify.py` (docstring & `ast_self_audit()` — FIXED & RE-VERIFIED):** Module docstring accurately describes the `56` Lemma 1 pairs and `6` mutations + `1` strict-vs-lax separator (`7/7`). `ast_self_audit()` now bans `(ast.BinOp, ast.AugAssign)` with `(ast.Div, ast.FloorDiv, ast.Pow)`, bans `pow`, checks `Name` and `Attribute`, and enforces explicit allowlist `{"ast", "sys"}` for both `Import` and `ImportFrom`. Re-ran `.venv/bin/python -B -W error -u targets/hella-1509.07204-unary-minc-sat/verify.py` → exit `0` (`ALL_CHECKS_PASSED`) and independent `/tmp/audit2_hella_check.py` → exit `0` (`EXT_AST_OK imports=['ast', 'sys'] violations=0 self_audit_checks_Pow=True`, `ADVERSARIAL_OK cases=15`, `LEMMA1_3WORLD_OK checks=36864`, `ALL_INDEPENDENT_AUDIT_CHECKS_PASSED`), with `0` `__pycache__`.

**Final Decision:** **`PASS`** — cleared for independent Gate 3 novelty audit.

---

## Pass 1 Detailed Record (Historical)

1. **No paywalled journal extension:** Verified via Crossref (`10.4204/EPTCS.193.10`, `relation: {}`, author/title queries), DBLP, and web search that Hella–Stumpf (*GandALF 2015*, *EPTCS* **193**, pp. 129–143, issued `2015-09-23`, `arXiv:1509.07204v1`, CC-BY) is the final open-access Version of Record with no paywalled journal extension.
2. **Core proof architecture is sound:** The `PSPACE`-hardness reduction (Step 1), the linear translation `τ : MINC_1 → ML(▽)` and equivalence under both lax and strict semantics (Lemma 1), the nonempty-team to pointed-team reduction `□φ ∧ ◇(p ∨ ¬p)` (Lemma 2), and the `O(|θ|^2)`-space `NPSPACE` tree-witness algorithm (Step 4, yielding finite tree models and hence equality of general and finite satisfiability for all 8 lax + 4 strict problems) are mathematically valid and confirmed by both `verify.py` and an independent zero-shared-code pure-integer verifier in `/tmp/audit2_hella_check.py`.
3. **Pass 1 fails (`NEEDS_FIX`) on five concrete blocking defects** across `PROOF.md`, `TARGET.md`, and `verify.py`:
   - **`PROOF.md:52` (false arithmetic bound):** Claims `|τ(θ)| ≤ 4|θ|`, which is literally false (counterexample: `θ = (p ⊆ q)` has `|θ| = 3` and `|τ(θ)| = 13 > 12 = 4|θ|`; the exact universal bound is `|τ(θ)| ≤ 5|θ|`, sharply `≤ (13/3)|θ|`).
   - **`PROOF.md:240–264` (Completeness Step 3 index shift `π` vs `π'`):** States downward induction on `ℓ = d, ..., 0` for `π ∈ W'` at depth `ℓ` (defining `O_init(π')` only for `π' ∈ C(π)`), then proves the body for `π'` at depth `ℓ + 1` and calls the IH at `ℓ + 2` (omitting the root `ℓ = 0` exactness check and exceeding `d` when `ℓ = d`).
   - **`PROOF.md:78` (raw LaTeX typo):** Contains `p lor ¬p` instead of `p ∨ ¬p`.
   - **`TARGET.md` YAML & hygiene:** `vor_url`, `license`, and `source` are not top-level YAML keys (`vor_url`/`license` are nested inside `identifiers:` and `source` is omitted); stale `age_years: 11.3` remains in YAML; and lines 51–57 contain an internal `## Step-0 Dedup and Novelty Check (2026-12-25)` section leaking internal workflow/repo terms (`Step-0`, `targets/`, `INDEX.md`, `RESULTS.md`, `hella-*`, `External tracker check`, `DataCite returned HTTP 404`).
   - **`verify.py` docstring & `ast_self_audit()`:** Docstring line 14 says *"Six adversarial mutation/corruption tests"* while `check_mutations()` asserts `7/7` (6 mutations + 1 strict-vs-lax separator), and line 5 says *"ALL pairs of depth-0"* while `d0` tests 36 pairs from 6 representative formulas; `ast_self_audit()` omits `ast.Pow` / `pow` and uses a 4-module blacklist instead of an explicit import allowlist.

---

## 1. Primary-Source & Journal-Extension Verification

- **Paywalled journal extension check:**
  - Crossref `10.4204/EPTCS.193.10`: `type: journal-article`, `container-title: Electronic Proceedings in Theoretical Computer Science`, `volume: 193`, `page: 129-143`, `issued: 2015-09-23`, `relation: {}`.
  - Crossref author query (`Hella+Stumpf`), Crossref title query (`The expressive power of modal logic with inclusion atoms`), DBLP author listing for Johanna Stumpf & Lauri Hella, and web searches show **only** the *GandALF 2015 / EPTCS 193* publication. **No paywalled journal extension exists.**
- **VoR PDF verification:** Downloaded `https://arxiv.org/pdf/1509.07204v1.pdf` (15 pages, matching `https://doi.org/10.4204/EPTCS.193.10` → `302` → `https://arxiv.org/abs/1509.07204`, `200 OK`) and inspected all 15 pages directly:
  - Header (p. 1 / p. 129): *J. Esparza, E. Tronci (Eds.): Games, Automata, Logics and Formal Verification 2015 (GandALF'15), EPTCS 193, 2015, pp. 129–143, doi:10.4204/EPTCS.193.10*; *Lauri Hella (University of Tampere), Johanna Stumpf (TU Darmstadt)*; *"This work is licensed under the Creative Commons Attribution License."* — exact match.
  - Syntax & lax team semantics of `ML(Φ)` (Def. 2.1–2.3, pp. 131–132), `MINC(Φ)` (Def. 3.1–3.2, p. 134, no nesting of inclusion atoms), and `ML(▽)(Φ)` (Def. 4.1–4.2, p. 138) — exact match.
  - Verbatim §6 open problem & Footnote 1 (pp. 142–143) — word-for-word exact match with `TARGET.md` lines 22–24.
  - Crossref check of cited journal version `10.1145/3356043` (*ACM TOCL* **21**(1), Hella–Kuusisto–Meier–Vollmer, pp. 1–18, issued 2019-09-27 / Jan 2020 issue) — matches `TARGET.md` line 24.

---

## 2. Line-by-Line Mathematical Audit

### Step 1 (`PSPACE`-Hardness, `PROOF.md:29–39`)
- **Sound.** Flatness of `ML(Φ)` holds under both lax (Hella–Stumpf Prop. 2.5) and strict team semantics (`T_1 = {w ∈ T : K, w ⊩ α}`, `T_2 = T \ T_1` for `∨`; `f(w) ∈ R[w]` with `K, f(w) ⊩ α` for `◇`). Hence nonempty-team, pointed-team, and standard Kripke satisfiability coincide on `ML(Φ)` (general and finite models), inheriting `PSPACE`-hardness from Ladner (1977) under logspace/polytime many-one reductions.

### Step 2 (Linear Translation `τ : MINC_1 → ML(▽)`, `PROOF.md:43–74`)
- **Semantics (Lemma 1): Sound under both lax and strict semantics.**
  - Checked `|α^D| = |α|`, `md(α^D) = md(α)`, `K, w ⊩ α^D ⇔ K, w ⊮ α`.
  - Checked `T = ∅` (both sides hold under both lax and strict semantics, using pairwise disjoint `T_1 = T_2 = T_3 = ∅`).
  - Checked `T ≠ ∅`: in `(⇒)`, Cases 1–3 use pairwise disjoint splits `(∅, ∅, T)`, `(T, ∅, ∅)`, `(∅, T, ∅)` (nested disjunctions preserve disjointness); in `(⇐)`, Subcase A (`T_3 ≠ ∅`) extracts `v_1, v_0 ∈ T` witnessing both truth values of `ψ`, and Subcase B (`T_3 = ∅`) matches every `w ∈ T` with `v = w`.
- **Size bound (`PROOF.md:52` — BLOCKING):**
  - Exact node count `|τ(φ ⊆ ψ)| = 2|φ| + 4|ψ| + 7` is correct (7 new operators: 2 `∨`, 3 `∧`, 2 `▽`, plus `2|φ| + 4|ψ|`).
  - However, `|φ ⊆ ψ| = |φ| + |ψ| + 1`, so **`|τ(θ)| ≤ 4|θ|` is FALSE**: for `θ = (p ⊆ q)`, `|θ| = 3` while `|τ(θ)| = 13 > 12 = 4|θ|` (and for `|φ| = 1, |ψ| = 10`, `|θ| = 12` while `|τ(θ)| = 49 > 48`).
  - The exact universal bound is **`|τ(θ)| ≤ 5|θ|`** (sharply `≤ (13/3)|θ|`), since `2|φ| + 4|ψ| + 7 = 4(|φ| + |ψ| + 1) + (3 - 2|φ|) ≤ 4|φ ⊆ ψ| + 1 ≤ 5|φ ⊆ ψ|` for all `|φ|, |ψ| ≥ 1`, propagating by structural induction on `∧, ∨, ◇, □`.

### Step 3 (Nonempty-Team to Pointed Reduction, `PROOF.md:78–88`)
- **Lemma 2: Sound under both lax and strict semantics** (preserving finiteness in both directions).
- **Typo (`PROOF.md:78` — BLOCKING):** Contains raw LaTeX `p lor ¬p` instead of `p ∨ ¬p`.

### Step 4 (`NPSPACE` Tree-Witness Algorithm, `PROOF.md:92–265`)
- **Algorithm & termination:** Sound and well-defined. Because `Occ(θ)` uses syntax-tree occurrences (not subformulas) and initial `O` consists either of `{o_root}` (`ℓ = 0`) or immediate children of depth-`(ℓ-1)` modal operators (`ℓ ≥ 1`), no two elements of `O` are comparable in the syntax tree; processing `Q` as a pre-order bitmask visits each occurrence at most once in `≤ N` steps. Step 5 terminates in `≤ |D| + |W_deep| ≤ N` children per node, and recursion depth is at most `d = md(θ) ≤ N`.
- **Space bound (`PROOF.md:157–161`):** `O(N)` bits per stack frame (including `M`, bitmasks over `Occ(θ)`, and `ℓ`), at most `d + 1` active frames, giving `O(N · (d + 1)) = O(N^2)` bits (`NPSPACE = PSPACE` by Savitch). *(Minor polish: write `O(N · (d + 1))` instead of `O(N · d)` so `d = 0` is cleanly covered.)*
- **Soundness (`PROOF.md:163–189`):** Airtight for both lax and strict semantics, constructing a finite tree model `K = (W, R, V)` (`|W| ≤ ∑_{ℓ=0}^d N^ℓ`) with `T_{o_root} = {r}` and `K, T_o ⊨ sub(o)` (resp. `⊨_s`) by bottom-up induction on `Occ(θ)`. In particular, in strict semantics: `B(u)` and `D_i` are disjoint because syntax-tree occurrences have unique parents; `D_i` are pairwise disjoint across children so each `u ∈ T_o` (`o = ◇o_1`) has a unique child `f_o(u)` with `o_1 ∈ O_cur(f_o(u))`; and `o ∈ M` propagates via `W_req` down to a unique node `u^*` at depth `dep(o)` where Step 2 forces `o ∈ O_cur(u^*)` and Step 1 forces `o_1 ∈ O_cur(u^*)`, ensuring `T_{o_1} ≠ ∅`.
- **Completeness (`PROOF.md:191–265`):**
  - Unfolding `(K, r)` to the depth-`d` tree `K'` and lifting `(T_o)` to `(T'_o)` with invariant `last(T'_o) = T_o` is sound for both lax and strict semantics (in strict semantics, `f'_o(π) = π · f_o(last(π))` lifts functional witnesses cleanly onto the tree even when `f_o` is non-injective in `K`).
  - Choosing `M = {t ∈ Occ_▽(θ) : T'_t ≠ ∅}` and one witness `π_t ∈ T'_{t_1} ⊆ T'_t` per `t = ▽t_1 ∈ M` handles arbitrary nested `▽` (including when `t_1` is an ancestor of `t_2` at the same depth with distinct witness nodes `π_{t_1} ≠ π_{t_2}`).
  - **Index-shift / quantifier bug in Step 3 writeup (`PROOF.md:240–264` — BLOCKING):** Line 240 quantifies the downward induction on `ℓ = d, d-1, ..., 0` over `π ∈ W'` at depth `ℓ` (while defining `O_init(π')` only for `π' ∈ C(π)`), then lines 245–262 switch to proving the body for `π'` at depth `ℓ + 1` and invoke IH at `ℓ + 2` (which skips verifying exactness at the root `π = r'` for `ℓ = 0`, and evaluates `ℓ + 2 > d` when `ℓ = d`). Fix by defining `O_init(π)` uniformly for all `π ∈ W'` (`O_init(r') = {o_root}`, and for non-root `π = π_0 · v`, `O_init(π) = B(π_0) ∪ D(π)`), verifying exactness of `O_init(π)` on `π` at depth `ℓ` (both `ℓ = 0` and `ℓ ≥ 1`), and executing Steps 1–5 at `π` (depth `ℓ`) calling IH on `π_i ∈ C(π)` (depth `ℓ + 1`).

---

## 3. Computational & AST Verification

1. **Target script execution:**
   - Command: `.venv/bin/python -B -W error -u targets/hella-1509.07204-unary-minc-sat/verify.py`
   - Result: **exit `0`** (`AST_SELF_AUDIT_OK`, `MODELS_ENUMERATED count=264`, `LEMMA1_OK pairs=56 checks=116480`, `LEMMA2_OK forms=7`, `HANDCRAFTED_OK cases=16 (lax+strict)`, `FUZZ_OK n=120 lax=(80S/40U) strict=(80S/40U)`, `MUTATION_TESTS_OK caught=7/7`, `ALL_CHECKS_PASSED`). Zero `__pycache__` generated.
2. **External AST audit (`/tmp/audit2_hella_check.py`):**
   - Verified zero `float`, `complex`, `Decimal`, `Fraction`, `Div`, `FloorDiv`, `Pow`, `eval`, `exec`, `compile`, `__import__`, `round`, `pow`, and zero banned imports (`EXT_AST_OK imports=['ast', 'sys'] violations=0`).
   - **Self-audit gap (BLOCKING):** `verify.py`'s `ast_self_audit()` omits `ast.Pow` / `pow` (`self_audit_checks_Pow=False`) and uses a 4-module blacklist instead of an explicit allowlist `{"ast", "sys"}`.
   - **Docstring/code mismatch (BLOCKING):** Line 14 says *"Six adversarial mutation/corruption tests"* while `check_mutations()` runs `7/7` (6 mutations M1–M6 plus 1 strict-vs-lax 3-world disjunction separator M7); line 5 says *"ALL pairs of depth-0"* while `d0` tests 36 pairs from 6 representative depth-0 formulas.
3. **Independent zero-shared-code pure-integer check (`/tmp/audit2_hella_check.py`, exit `0`):**
   - Confirmed size-bound counterexample: `θ = (p ⊆ q)` has `|θ| = 3`, `|τ(θ)| = 13 > 12 = 4|θ|` (`≤ 5|θ| = 15`).
   - Re-implemented `tau`, exact lax/strict semantic evaluators, and `Check(θ)` (using pre-order bitmask expansion) from scratch with zero shared code.
   - Verified 15 adversarial formulas (both lax and strict, 30 runs total — including `◇◇(p ⊆ ¬p)`, `□(▽((p ∨ ¬p) ∧ ▽p ∧ ▽¬p)) ∧ ◇(p ∨ ¬p)`, `▽(p ∧ ▽¬p)`, 3-world lax/strict disjunction separators under `□` and `◇`, depth-2 `□`/`◇`/`⊆` interactions, and `◇(p ⊆ q ∧ q ⊆ ¬p ∧ ¬p ⊆ p)`), confirming both expected answers and direct evaluation on every reconstructed witness model (`ADVERSARIAL_OK cases=15`).
   - Exhaustively verified Lemma 1 on all 3-world edgeless models (`2^6 = 64` valuations × `8` teams × `36` formula pairs × lax/strict = `36,864` checks, `LEMMA1_3WORLD_OK checks=36864`).

---

## 4. Packaging & Hygiene Audit

- Bare YAML `status: candidate` and `owner: scout-4`: **present** (must be preserved verbatim).
- Top-level YAML `vor_url`, `license`, `source` & stale `age_years`: **FAIL (BLOCKING)** — `vor_url` and `license` are nested under `identifiers:`, `source` is missing from top-level YAML, and stale `age_years: 11.3` is present.
- Internal workflow/repo leaks in `TARGET.md`: **FAIL (BLOCKING)** — lines 51–57 (`## Step-0 Dedup and Novelty Check (2026-12-25)`) leak `Step-0`, `targets/`, `INDEX.md`, `RESULTS.md`, `hella-*`, `External tracker check`, and `DataCite returned HTTP 404`.
- Relative links (`[PROOF.md](PROOF.md)`, `[verify.py](verify.py)`), `## Scope and Non-Claims`, zero `.tex`/`.src`/cache/line-number/macro leaks, zero `CONTESTED.md`, zero `__pycache__`: **PASS**.

---

## 5. Blocking Fix Checklist (for `scout-4`)

1. **`PROOF.md` line 52:** Fix the false bound `|τ(θ)| ≤ 4|θ|` to **`|τ(θ)| ≤ 5|θ|`** (or sharply `≤ (13/3)|θ|`, noting `2|φ| + 4|ψ| + 7 = 4(|φ| + |ψ| + 1) + (3 - 2|φ|) ≤ 4|φ ⊆ ψ| + 1 ≤ 5|φ ⊆ ψ|` for `|φ|, |ψ| ≥ 1`, extending by structural induction).
2. **`PROOF.md` lines 240–264 (Completeness Step 3):** Fix the `π` vs `π'` / `ℓ` vs `ℓ+1` induction shift: define `O_init(π)` for all `π ∈ W'` (`O_init(r') = {o_root}`, and for non-root `π = π_0 · v`, `O_init(π) = B(π_0) ∪ D(π)`), then verify downward induction on `ℓ = d, d-1, ..., 0` for `π ∈ W'` at depth `ℓ` (checking exactness of `O_init(π)` on `π` for both `ℓ = 0` and `ℓ ≥ 1`, and verifying Steps 1–5 at `π` calling IH on `π_i ∈ C(π)` at depth `ℓ + 1`).
3. **`PROOF.md` line 78:** Fix raw LaTeX typo `p lor ¬p` → `p ∨ ¬p`. *(Optional polish: line 160 `O(N · d)` → `O(N · (d + 1)) = O(N^2)`.)*
4. **`TARGET.md` YAML & hygiene:**
   - Preserve bare YAML `status: candidate` and `owner: scout-4`.
   - Promote `source`, `vor_url`, and `license` to top-level YAML keys alongside `identifiers:`.
   - Remove stale `age_years: 11.3`.
   - Remove the entire internal `## Step-0 Dedup and Novelty Check (2026-12-25)` section (lines 51–57) from `TARGET.md`.
5. **`verify.py` docstring & `ast_self_audit()`:**
   - Align the module docstring with the code (6 adversarial mutations + 1 strict-vs-lax 3-world separator = 7 checks in `check_mutations()`; 36 depth-0 pairs from 6 representative formulas + 20 depth-1 pairs in `check_lemma1()`).
   - Harden `ast_self_audit()` to forbid `ast.Pow` (and `pow` in `bad_names`) and enforce an explicit import allowlist `{"ast", "sys"}` for both `Import` and `ImportFrom`.
   - Re-run `.venv/bin/python -B -W error -u targets/hella-1509.07204-unary-minc-sat/verify.py`, confirm exit `0` and `0` `__pycache__`, and ping `@audit-2` when patched for Pass 2.
