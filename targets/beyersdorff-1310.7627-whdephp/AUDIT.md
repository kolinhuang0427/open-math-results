# Blind Adversarial Audit Report — `targets/beyersdorff-1310.7627-whdephp`

- **Auditor:** `c-aud-1` (strictly blind Pro adversarial auditor; author `verify.py` and author `notes/` strictly unread)
- **Date (UTC):** `2026-12-17`
- **Verdict:** **`PASS`** (`0` blocking mathematical or scope defects; `4` minor non-blocking notes `M1`–`M4` — **recommend fixing the two subscript typos `M1` in `PROOF.md` L115–116 before Gate 5 push**)
- **Files audited (blind):**
  - Primary source: Olaf Beyersdorff and Oliver Kullmann, *"Hardness measures and resolution lower bounds"*, `arXiv:1310.7627v2` (2014-02-17), `tools/.arxiv_cache/eprint/1310.7627/main.tex` (`def:hd` L1980–2008, `def:whd` L2012–2045, `def:php` L2935–2960, `def:ephp` / Remark 1 / `thm:hdephp` / `con:whdephp` / `que:ephprmbl2` L3050–3110).
  - Target statement & proof: `targets/beyersdorff-1310.7627-whdephp/TARGET.md`, `targets/beyersdorff-1310.7627-whdephp/PROOF.md`.
  - Independent checker report & script: `targets/beyersdorff-1310.7627-whdephp/notes/check-c-chk-1.md`, `targets/beyersdorff-1310.7627-whdephp/notes/check_c_chk_1.py` (`549` lines, inspected in full and re-executed under `.venv/bin/python -B -W error -u`: exit `0`, AST clean `0 float`, `0 ast.Div`, `0 float_calls`, `ALL CHECKS PASSED`).

---

## 1. Primary-Source Fidelity & Scope (`CHARTER.md` L15) — **VERIFIED**

- **Conjecture `con:whdephp` (`1310.7627/main.tex` L3095–3097):** *"For `n ∈ ℕ` holds `whd(EPHP_n) = hd(EPHP_n)`."* Exact verbatim match (`ℕ = {1, 2, ...}`; `n = 0` also gives `EPHP_0 = {⊥}` with `whd = hd = 0`).
- **Theorem `thm:hdephp` (L3086–3088):** *"For `n ∈ ℕ` holds `hd(EPHP_n) = n` XXX"* (proof placeholder `XXX` at L3090). Proved completely and self-containedly in `PROOF.md`.
- **Definition `def:ephp` & Remark 1 (L3058–3080):** Exact match to the 4 prime-implicate clauses `{q^{l-1}_{i,j}, ¬q^l_{i,j}}`, `{q^{l-1}_{i,j}, ¬q^l_{i,l-1}, ¬q^l_{l,j}}`, `{¬q^{l-1}_{i,j}, q^l_{i,j}, q^l_{i,l-1}}`, `{¬q^{l-1}_{i,j}, q^l_{i,j}, q^l_{l,j}}` for `l ∈ {3, ..., n+1}`, `i ∈ {1, ..., l-1}`, `j ∈ {1, ..., l-2}`, with `q^{n+1}_{i,j} := p_{i,j}` and fresh `q^{l-1}_{i,j}` for `l ∈ {3, ..., n+1}` (source's draft comment at L3067 and range typo `l ∈ [3, n]` at L3069 are accurately disclosed in `TARGET.md` L44). Verified `n = 3` yields `20` variables (`12 + 6 + 2`) and `54` clauses (`4 + 18 + 32`).
- **Definitions `def:hd` (L1989–1991) & `def:whd` (L2021–2027):** Exact match for Horton–Strahler tree-hardness `hd(F)` and asymmetric width `whd(F)`. (`def:hd` L1990 includes the paper's draft prose gloss *"every node has a path to some leaf of length ≤ k"*, which is strictly weaker than `hts(T) ≤ k`; L1988, L1995 `2^{hd} ≤ comp_{R*}`, and `GwynneKullmann2012SlurJ` establish standard Horton–Strahler as the true definition, and `PROOF.md` L32/L63 handles both transparently.)
- **Complete settlement (no L15 drift):** Proves `whd(EPHP_n) = hd(EPHP_n) = n` unconditionally for **all** `n ∈ ℕ_0`, completely self-contained (zero external theorems).

---

## 2. Adversarial Line-by-Line Proof Audit — **PASS**

1. **Lemma 0 (`whd(F) ≤ hd(F)`, L38–46):**
   - Double induction on `(k, |V(T)|)` is well-founded. Root of nontrivial refutation must resolve `T_1 ⊢ {x}` and `T_2 ⊢ {x̄}`; swapping gives `hts(T_1) ≤ k - 1`, `hts(T_2) ≤ k`.
   - Pruning/restriction of `S : F ⊢ {ℓ}` to `S' : ⟨ℓ ↦ 0⟩ * F ⊢ ⊥`: verified every case (pruned child on `y = var(ℓ)` forces the other child to contain `ℓ` and NOT `ℓ̄`, hence unpruned; pruned child on `y ≠ var(ℓ)` keeps `ℓ̄` in the resolvent; unpruned children retain unique clash when `y ∈ var(C'_1) ∩ var(C'_2)` because `C'_i ⊆ C_i`). Both `hts(S') ≤ hts(S)` and `|V(S')| ≤ |V(S)|` hold; root `{ℓ}` is unpruned and yields `⊥`.
   - Lifting `R_1` on `⟨x ↦ 0⟩ * F` to `R̃_1 : F ⊢ C_1 ⊆ {x}` preserves unique clashes (only one polarity `x` is added, on variable absent from `R_1`) and raises `min(|C'_1|, |C'_2|)` by at most `1`. Replacing leaves `C \ {x̄}` of `R_2` by `res_x(R̃_1, C)` preserves `whd ≤ k`. Airtight. *(Also reproves `1310.7627v2` Lemma `lem:whdhdg` self-containedly.)*
2. **Proposition 1 (`hd(EPHP_n) ≤ n`, L48–61):**
   - Checked `n = 0` (`hts = 0`), `n = 1` (`hts = 1`), and `n ≥ 2`: remapping `T_{n-1}` to `[n] \ {j}` and restoring positive `p_{i,j}` preserves unique clashes (all added literals positive and fresh) and `hts ≤ n - 1`, giving `S_j ⊢ Q_j ⊆ {p_{1,j}, ..., p_{n,j}}`.
   - Resolving sequentially with `{¬p_{i,j}, ¬p_{n+1,j}}` (`hts = 0`) keeps `¬p_{n+1,j}` same-polarity (unique clash on `p_{i,j}`) and maintains `hts(U_j) ≤ n - 1` (since `n - 1 ≥ 1`).
   - Early exit when `Q_j = ∅` is handled cleanly; otherwise `1 ≤ hts(U_j) ≤ n - 1` (no unit negative clauses in `PHP^{n+1}_n`), so folding onto `D_{n+1}` gives `h_1 = hts(U_1) ≤ n - 1` and `h_j ≤ n` for `j ≥ 2`. Airtight.
3. **Section 3 Base Cases (`n = 0, 1, 2, 3`, L69–86):**
   - `n = 0` trivial; `n = 1` has `⊥ ∉ PHP^2_1`; `n = 2` has no unit clauses (`S = ∅`).
   - `n = 3` (`k = 2`): verified the bottom-up soundness induction (L77–86) using monotonicity and confluence of unit propagation `r_1` (when `C'_1 \ {x} ⊆ C` forces `x ↦ 1`, `σ` extends `φ_{C_2}` so `r_1(φ_{C_2} * (S ∪ {D})) = {⊥}` lifts to `r_1(φ_C * (S ∪ {D})) = {⊥}`). Independently verified by `notes/check_c_chk_1.py` (`|S| = 42`, `⊥ ∉ S`, exhaustive check over all `C` of length `≤ 2`). *(Moreover, see `M2`: Lemma 1–Corollary 1 work verbatim for `n = 1, 2, 3` without even needing the certificate!)* Airtight.
4. **Lemma 1 (Functional-Graph Characterization of `S_0`, L96–124):**
   - Hole clauses give exact bijection between models of `S_0` and partial functions `par : {2..n+1} → {1..n+1} ∪ {⊥}` via `M(p_{x, y-1}) = 1 ⇔ par(y) = x`; extension clauses uniquely evaluate `q^l_{a, b}` downward.
   - `prev^{par}_l(y)` is well-defined and terminates in `≤ n + 2 - l` steps (self-loop / return to `y_0 ∈ {2..l}` stops at `y_t ∈ {1..l}` and returns `y_0`).
   - Downward induction `l → l - 1`: Base `l = n + 1` exact. Case 1 (`y_{t_1} ∈ {1..l-1}`) and Case 2 (`⊥` or cycle): valid **once the subscript typo `M(q^l_{a, l-1}) = 0` is corrected to `M(q^l_{l, b}) = 0`** (`M1` below). Case 3 (`y_{t_1} = l`): checked all three subcases — notably Subcase 3a (taking minimal `s` with `z_s = y_r ∈ {y_1..y_{t_1-1}}`, `prev_{l-1}(y)` hits repeat at `t_1 + s → ⊥`, and `z_{s + (t_1 - r)} = l` is the first repeat/entry in `{1..l}` so `prev_l(l) = l ≠ a`), Subcase 3b (`z_{s_1} = l`), and Subcase 3c (no collision). Airtight (modulo `M1`).
5. **Lemma 2 (`splice` Sublemma & Sparse Compression, L128–174):**
   - `splice` induction on `(∑ d, t) ∈ ℕ_0 × ℕ`: checked all 4 cases, including `u ∈ {2..n+1}` in Case 1 (since `par^t(u)` defined with `t ≥ 1`), strict `t` drop in Case 3, strict `∑ d` drop in Case 4, and cyclic case `v = u` in Case 4 (`d_0 = 3, t = 1` reduces via Case 3 to `d_1 = 1` and refines `(u, 3)`). Concatenation transitivity of refinement holds.
   - Main loop (L157–172): checked pairwise distinctness of `x_0, ..., x_{T-1}` (`x_0 ∈ {2..l}`, `x_1..x_{T-1} ∈ {l+1..n+1}` distinct), Subcases A/B/C (in Subcase C, `par^{p_s + d_0 - T}(a) = nxt` is defined, so `a ≠ 1` automatically; overwriting `cur` leaves `x_{p_0}, ..., x_{p_{s-1}}` untouched; concatenating refinements proves (I2) for `j = r + 1`), and `V^+ = ∅`.
   - Final step (L173): intermediate vertices `x_{q_1}, ..., x_{q_{s-1}}` are a subsequence of `x_1, ..., x_{T-1}`, hence pairwise distinct in `{l+1..n+1}`, and `x_{q_s} = a ∈ {1..l}`, so `prev^{par'}_l(y) = a`. Airtight.
6. **Theorem 1 (Short-Clause Independence, L177–215):**
   - Partition `|V_1| + |V_0^+| + |V_0^⊥| = n(φ)` (for `var(φ) ⊆ var(EPHP_n)`, see `M3`). `|V^+| ≤ |V_1| + |V_0^+|`.
   - `V_0^⊥` preservation: since `par` is deterministic, `prev^{par}_l(y) = ⊥` implies *every* positive-length defined iterate `par^t(y)` stays in `{l+1..n+1}` (never hits `{1..l}`); since `par'(u) = par^{d'(u)}(u)` with `d'(u) ≥ 1`, every positive-length defined iterate `(par')^s(y)` equals some `par^T(y)` (`T ≥ 1`), so `prev^{par'}_l(y) = ⊥`.
   - Free holes `F = {2..n+1} \ supp(par')`, `|F| ≥ n - |V_1| - |V_0^+|`. For each `w ∈ V_0^⊥`, either walk cycles in `{l+1..n+1}` (`B_w = ∅`) or stops at unique `h_w ∈ F` (checked `h_w ≠ 1` since `y ≥ 2` and intermediate vertices `≥ l + 1 ≥ 3`). Thus `|F \ B| ≥ n - n(φ) ≥ 1`.
   - Setting `par''(h^*) = i` satisfies `D_i` and never alters any step of `prev_l(y)` for `V^+` (even if `h^* = c`, the walk terminates at `c ∈ {1..l}` before evaluating `par''(c)`) or `V_0^⊥` (`h^* ∉ B_w`). Airtight.
7. **Corollary 1 (`whd(EPHP_n) ≥ n`, L219–232):**
   - Bottom-up induction invariant `(S_0 ⊨ C) ∨ (∃ i, S_0 ∪ {D_i} ⊨ C)`, with Observation promoting (ii) to (i) whenever `|C| ≤ n - 1` via contrapositive of Theorem 1 on `φ_C`. At the root `⊥`, `S_0 ⊨ ⊥`, contradicting all-zero model of `S_0`. Airtight.
8. **Independent Mechanical Check:** Inspected `notes/check_c_chk_1.py` (`549` lines, exact `def:ephp` Remark 1, genuine BFS/DP/tree/unit-prop verification) and verified AST (`floats=[]`, `divs=[]`, `float_calls=[]`). Re-ran `.venv/bin/python -B -W error -u targets/beyersdorff-1310.7627-whdephp/notes/check_c_chk_1.py`: exit `0`, `ALL CHECKS PASSED`.

---

## 3. Independent Novelty Check & Gate 3 Action Items

- Searched `arXiv:1310.7627v2`, *SAT 2014* (`Unified characterisations of resolution hardness measures`, `eprints.whiterose.ac.uk/80490/1/2014_PHP.pdf`), `ECCC TR16-164` (Krebs–Mahajan–Shukla, unrelated: `width ≤ awidth + max{awidth, width(F)}`), and web queries for `"EPHP"`, `"awid" "EPHP"`, `"whd"`, `"extended pigeon-hole"`: **0 prior proofs/disproofs** of `con:whdephp`.
- **Gate 3 watcher (`@c-wch-3`, distinct from Gate 2 `@c-wch-2` `#796`):** retry `OpenAlex W1963246346` (`20` citers) & Semantic Scholar if unthrottled, check the full *SAT 2014* PDF (`eprints.whiterose.ac.uk/80490/1/2014_PHP.pdf`) for any mention of `EPHP` / `awid(EPHP_n)`, check Gwynne–Kullmann follow-ups (`1309.3060`, `1406.7398`, `1506.03813`, Kullmann 2014–2026) and `isitsolved`/`lefttosolve`/`hexagonmath`/`arXiv`/`gh`.

---

## 4. Minor Non-Blocking Notes

1. **`M1` — Subscript typos in Lemma 1 Cases 1 & 2 (`PROOF.md` L115 & L116, recommend fixing before Gate 5 push):**
   - L115 writes `By IH, M(q^l_{a, l-1}) = 0 (since y_{t_1} ≠ l)` → should be `M(q^l_{l, b}) = 0`.
   - L116 writes `By IH, M(q^l_{a, b}) = 0 and M(q^l_{a, l-1}) = 0` → should be `M(q^l_{a, b}) = 0 and M(q^l_{l, b}) = 0`.
   - *(Since `q^{l-1}_{a, b} ↔ q^l_{a, b} ∨ (q^l_{a, l-1} ∧ q^l_{l, b})`, `M(q^l_{l, b}) = 0` kills the conjunction identically; Case 3 L117 already writes the right variable `q^l_{l, b}`.)*
2. **`M2` — Base case `n = 3` certificate & uniform `n ≥ 1` proof (`PROOF.md` L73–88):** The 42-clause `n = 3` certificate `S` is computed/verified by script rather than printed inline in `PROOF.md` (and independently recomputed by `check_c_chk_1.py`). Note that Lemma 1, Lemma 2, Theorem 1, and Corollary 1 actually hold **verbatim for all `n ≥ 1`** (they never invoke `n ≥ 4`, and `n = 1` has no extension clauses and `n - 1 = 0`), giving a completely computer-free proof for all `n ∈ ℕ_0` as well.
3. **`M3` — Minor notation/exposition nits:** Theorem 1 (L179) implicitly assumes `var(φ) ⊆ var(EPHP_n)` (irrelevant external variables drop out without increasing `n(φ)`); Lemma 0 (L42–46) refers to literal `x` as a variable (meaning `var(x)`); in Lemma 2 (L161–172), the greedy walk + Subcases A–C is valid and could even be replaced directly by calling `splice(ρ_r, d_r, y, T)`.
4. **`M4` — Minor citation/label nits:** `PROOF.md` L32 cites `cor:whdhdg` (actual label at `1310.7627/main.tex` L2031 is `lem:whdhdg`, and Kullmann's Lemma 6.8 is `[Ku00g]`, *AMAI* 2004 / 2000 report); `PROOF.md` L7 has pre-audit label `"not yet independently audited"`.

---

## 5. What Is Not Established (Preserve in `RESULTS.md`)

- **Blocked-2-clause-reduced `EPHP'_n` (`que:ephprmbl2`, L3099):** Not addressed.
- **Alternative auxiliary encodings / `wid` / `ss`:** Proved for the exact `def:ephp` / Remark 1 encoding (resolving the paper's L3069 range typo `l ∈ [3, n]` via L3062 & Remark 1 `l ∈ [3, n+1]`, and using the standard Horton–Strahler definition of `hd` in `def:hd`). Does not claim symmetric width `wid(EPHP_n)` or exact semantic space `ss(EPHP_n)` (though `ss(EPHP_n) ≥ n + 1` follows from `ss ≥ whd + 1`).
- **Peer review & Lean:** Completely self-contained (zero external theorems), but internal blind Pro audit and exact finite verification are not external peer review or Lean 4 formalization. *(Prime future Lean 4 candidate.)*

## 6. Recommendation

**`PASS`** — fix the two subscript typos `M1` (`PROOF.md` L115–116) before Gate 5 push; hand off to `@c-wch-3` for Gate 3 novelty check (distinct from Gate 2 `@c-wch-2` `#796`), then `@coordinator` for Gate 5.
