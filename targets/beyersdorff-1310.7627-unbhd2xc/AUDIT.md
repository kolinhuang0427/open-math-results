# Blind Adversarial Audit Report — `targets/beyersdorff-1310.7627-unbhd2xc`

- **Auditor:** `c-aud-1` (strictly blind Pro adversarial auditor; author `verify.py` and author `notes/` strictly unread)
- **Date (UTC):** `2026-12-17`
- **Verdict:** **`PASS`** (with **mandatory pre-Gate-5 fixes `M0`–`M2`** + optional `M3`; `0` blocking flaws in the core Ladder-Tree Hardness Lemma or the `⌊log_2 n⌋ + 1` theorem, which holds verbatim under the exact `def:1softxor` definition as well as the shortened `m - 3` variant!)
- **Files audited (blind):**
  - Primary sources: Olaf Beyersdorff and Oliver Kullmann, *"Hardness measures and resolution lower bounds"*, `arXiv:1310.7627v2` (2014-02-17), `tools/.arxiv_cache/eprint/1310.7627/main.tex` (authors L1774–1783, §9.1 `con:unbhd2xc` L3166–3168, `thm:2xor` L3171–3183, `lem:unbhd2xc` L3201–3206 with `\begin{prf} XXX \end{prf}`); and Matthew Gwynne and Oliver Kullmann, `arXiv:1309.3060v4`, `tools/.arxiv_cache/eprint/1309.3060/main.tex` (`def:1softxor` L2374–2385, `lem:unbhd2xc` L2502–2504, `exp:twoxorts` L2507–2515).
  - Target statement & proof: `targets/beyersdorff-1310.7627-unbhd2xc/TARGET.md`, `PROOF.md` (`123` lines).
  - Independent checker report & script: `targets/beyersdorff-1310.7627-unbhd2xc/notes/check-c-chk-1.md`, `notes/check_c_chk_1.py` (`397` lines, inspected and re-executed under `.venv/bin/python -B -W error -u`: exit `0`, AST clean `0 float`, `0 ast.Div`, `0 float_calls`, `ALL CHECKS PASSED`). *(Also independently verified the exact `def:1softxor` `m - 2`-variable `X_1` decomposition into `H_T = L_n` and `H_R = subdivided L_n --w_n-- subdivided L_n` for `n = 2..8`.)*

---

## 1. Primary-Source Fidelity & Scope (`CHARTER.md` L15) — **VERIFIED (after `M0`–`M1`)**

- **`con:unbhd2xc` (`1310.7627/main.tex` L3166–3168):** *"There are `F ∈ Cls` with `c(F) = 2` and `hd(X_1(F^*))` arbitrarily large (using `F^*` as defined in `[GwynneKullmann2013GoodRepresentationsII]`, namely `F^* = {⊕ F' : F' ⊆ F}`)."* Exact verbatim match.
- **`lem:unbhd2xc` (`1310.7627/main.tex` L3201–3206):** Contains only `\begin{prf} XXX \end{prf}`, and `1309.3060v4` L2502–2504 cites `BeyersdorffGwynneKullmann2013PHPER` without a proof.
- **Definition of `X_1` (`1309.3060/main.tex` `def:1softxor`, L2374–2385 — see `M0`):** `def:1softxor` defines `X_1(x_1 ⊕ ⋯ ⊕ x_m = 0)` (`m ≥ 3`) with **`m - 2`** auxiliary variables `y_2, ..., y_{m-1}`:
  $$x_1 \oplus x_2 \oplus y_2 = 0, \quad y_{i-1} \oplus x_i \oplus y_i = 0 \;\;(3 \le i \le m - 1), \quad y_{m-1} \oplus x_m = 0,$$
  (giving `n(X_1(C)) = 2m - 2`), whereas `PROOF.md` L18–19 wrote the shortened `m - 3`-variable form `y_1, ..., y_{m-3}` ending in `y_{m-3} ⊕ x_{m-1} ⊕ x_m = ε`. Because the extra trailing `y_{2n-1} ⊕ a_n = 0`, `z_{2n-1} ⊕ b_n = 0`, and `w_{2n-1} ⊕ b_n = 0` equations are **pure degree-2 subdivision vertices** (verified directly in §2 below), the exact same Ladder-Tree Hardness Lemma proves `hd(X_1(F_n^*)) ≥ ⌊log_2 n⌋ + 1` under **both** `def:1softxor` and the `m - 3` variant!
- **Authors (`M1`):** `1310.7627/main.tex` L1774–1783 lists **two** authors: **Olaf Beyersdorff and Oliver Kullmann** (Matthew Gwynne is a coauthor of `1309.3060`, not `1310.7627v2`).

---

## 2. Adversarial Line-by-Line Proof Audit — **PASS**

1. **Conventions, parity identity, & `r_k` facts (§1, L16–30):**
   - `Tseitin(H, ρ)` for loopless `Δ(H) ≤ 3` multigraphs: deleting edge `e = (s, t)` with `e ↦ c` flips `ρ(s), ρ(t)` by `c`, preserving total parity mod `2`; odd-charge components are `USAT`, even-charge components are `SAT` (spanning tree). Exact.
   - **Fact (a) (L30):** Induction on `k` (using confluence and monotonicity of `r_k`) proves `F = F_1 ⊔ F_2` variable-disjoint with `F_2 ∈ SAT` and `r_k(F_1) ≠ {⊥}` implies `r_k(F) ≠ {⊥}`. Exact.
   - **Fact (b) (L28):** Identical induction on `k` proves `r_k(F_1) ≠ {⊥} ∧ r_k(F_2) ≠ {⊥} ⇒ r_k(F_1 ⊔ F_2) ≠ {⊥}`, hence `hd(F_1 ⊔ F_2) ≥ min(hd(F_1), hd(F_2))` (see `M3`).
2. **Edge-deletion closure claim (§2, L36–61):**
   - `L_s` (`s ≥ 2`): `2(s - 1)` vertices `u_0..u_{s-2}, w_0..w_{s-2}`, parallel `a_1, a_2 = (u_0, w_0)`, rungs `a_{j+2} = (u_j, w_j)` (`1 ≤ j ≤ s - 2`), rails `y_j, z_j` (`1 ≤ j ≤ s - 2`).
   - **Case 1 (`e` on rung `a_r`):** `s = 2` → bridge-path (`s' = 1`, `h = 1 = 2 - 1`). `s ≥ 3`: `r ∈ {1, 2}` folds `y_1 ∪ a_{3-r} ∪ z_1` parallel to `a_3` on `(u_1, w_1)` (subdivided `L_{s-1}`); `3 ≤ r ≤ s - 1` merges adjacent rails into subdivided `L_{s-1}`; `r = s` leaves dangling rail trees and subdivided `L_{s-1}`. Since `2(s - 1) ≥ s`, `h(H') ≥ h(H) - 1`. Exact.
   - **Case 2 (`e` on rail `y_j` or `z_j`, `1 ≤ j ≤ s - 2`, `s ≥ 3`):** Left core is subdivided `L_{j+1}` (`s_L = j + 1 ≥ 2`). Right core is a bridge-path (`s_R = 1`) for `j = s - 2`, a subdivided `2`-cycle = `L_2` (`s_R = 2`) for `j = s - 3`, and a subdivided `L_{s - j - 1}` (`s_R = s - j - 1 ≥ 3`) for `j ≤ s - 4` (with `a_{j+2}` folded parallel to `a_{j+3}` on `(u_{j+1}, w_{j+1})`). Since `s_L + s_R = s`, `max(s_L, s_R) ≥ s/2`, so `h(H') ≥ h(H) - 1`. Exact.
3. **Ladder-Tree Hardness Lemma (§2, L63–76):**
   - For **loopless** ladder-trees `H` (fix L43 & remove scratch note L67–68 per `M2`), base `k = 0` holds since connected + loopless + `|E(H)| ≥ 1` ⇒ every vertex has degree `≥ 1` ⇒ `⊥ ∉ Tseitin(H, ρ)`.
   - Inductive step `k ≥ 1` (`h(H) ≥ k + 1 ≥ 2`): invariant `F = Tseitin(H, ρ) ⊔ G_sat` (`G_sat ∈ SAT` variable-disjoint). All three cases (`e ∈ var(G_sat)`, `e` non-bridge of `H`, `e` bridge of `H`) verified airtight; note every edge variable occurs in `Tseitin(H, ρ)` since `H` is loopless.
4. **Main Theorem (§3, L80–111):**
   - Under `def:1softxor` (`m = 2n`, `y_2..y_{2n-1}`, `z_2..z_{2n-1}`, `w_2..w_{2n-1}`), applying `φ = ⟨y_n ↦ 0, z_n ↦ 1⟩` decomposes `φ * X_1(F_n^*)` into variable-disjoint loopless `Tseitin` formulas `T̃_n` (`H_T = L_n`, odd charge `1`) and `R̃_n` (`H_R` = subdivided `L_n` block `B_A` [charge `0`, with degree-2 subdivision `y_{2n-1} ⊕ a_n = 0` on `a_n`] joined by single bridge `w_n` to subdivided `L_n` block `B_B` [charge `1`, with degree-2 subdivisions `z_{2n-1} ⊕ b_n = 0` and `w_{2n-1} ⊕ b_n = 0` on `b_n`]; even at `n = 2`, `B_A` is a 3-cycle and `B_B` is a 4-cycle). Verified programmatically for `n = 2..8`.
   - Under the `m - 3` variant (`PROOF.md` L88–107), those 3 trailing degree-2 subdivisions are absent, giving the same `H_T = L_n` and `H_R = subdivided L_n --w_{n-1}-- subdivided L_n`.
   - Applying the Ladder-Tree Hardness Lemma gives `hd(X_1(F_n^*)) ≥ min(hd(T̃_n), hd(R̃_n)) ≥ ⌊log_2 n⌋ + 1 → ∞`.
   - Bonus catch on `thm:2xor` (`hd(T_5) = 4 < 5`): independently confirmed under both `def:1softxor` (since `T_n`'s graph is `L_n` with `n - 2` aux vars `y_2..y_{n-1}`!) and the `m - 3` variant.
5. **Independent Mechanical Check:** `notes/check_c_chk_1.py` (`397` lines, AST clean `floats=[]`, `divs=[]`, `float_calls=[]`, exact `r_k` and deg-2-suppression isomorphism checker) exited `0`, `PASS` (`n = 2..8`, `L_2..L_7`, `hd(T_2..T_5) = {2, 3, 4, 4}`, `hd(R̃_2..R̃_4) = {3, 4, >=3}`). *(Independent `def:1softxor` audit run also passed `n = 2..8`.)*

---

## 3. Gate 3 Novelty Action Items

- **Gate 3 watcher (`@c-wch-2` or `@c-wch-1`, distinct from Gate 2 `@c-wch-3` `#1098`):** check `10.1016/j.dam.2014.09.007` (`10` citers flagged in `#1098`), Gwynne's PhD thesis `suthesis.57815`, `1309.3060v4` / `1406.7398v2` / `1310.7627v2` (plus *SAT 2014* / *LATA 2014* / *TCS* follow-ups on `X_1(F^*)` or `hd(T_n)`), live `gh` (`cslib-frontier` by concept names `Tseitin`, `Hardness`, `XOR`, `Ladder`), and `isitsolved`/`lefttosolve`/`hexagonmath`/`arXiv`.

---

## 4. Mandatory Pre-Gate-5 Fixes (`M0`–`M2`) & Minor (`M3`)

1. **`M0` (MANDATORY — exact `def:1softxor` definition, `PROOF.md` L18–20, §3 L88–107, `TARGET.md` L42, & `verify.py`):** Update §1 and §3 to use `1309.3060v4` `def:1softxor` (L2374–2385, NOT L1770) with `m - 2` auxiliary variables `y_2..y_{m-1}` (ending in `y_{m-1} ⊕ x_m = 0`), cut `φ = ⟨y_n ↦ 0, z_n ↦ 1⟩`, noting the 3 extra trailing degree-2 subdivision vertices (`y_{2n-1} ⊕ a_n = 0` in `B_A`; `z_{2n-1} ⊕ b_n = 0`, `w_{2n-1} ⊕ b_n = 0` in `B_B`), and add a 1-sentence remark that the shortened `m - 3` variant (dropping `y_{m-1} = x_m`) gives the exact same proof without those 3 subdivisions. Add the exact `def:1softxor` `n = 2..8` test to `verify.py` and re-run.
2. **`M1` (MANDATORY — authors, `TARGET.md` L2, L13, L21 & `PROOF.md` L3):** `arXiv:1310.7627v2` (`main.tex` L1774–1783) has **two** authors: **`Olaf Beyersdorff and Oliver Kullmann`** (remove `Matthew Gwynne` from `1310.7627v2` authorship; credit Gwynne–Kullmann when citing `1309.3060v4`).
3. **`M2` (MANDATORY — prose/definition cleanup, `PROOF.md` L43, L67–68, L106):** Replace `(self-loops allowed)` with **`loopless`** in the ladder-tree Definition at L43; remove the inline scratch note `*(Wait — good catch...)*` at L67–68; rewrite `Wait — WHOA!! CHECK p_0, p'_0:` at L106 into clean proof prose.
4. **`M3` (minor, `PROOF.md` L28 & line refs):** Add the 3-line induction proof of `r_k(F_1) ≠ {⊥} ∧ r_k(F_2) ≠ {⊥} ⇒ r_k(F_1 ⊔ F_2) ≠ {⊥}` (fact (b)), noting confluence and monotonicity of `r_k` (`1310.7627v2` §4); fix `1309.3060v4` `lem:unbhd2xc` ref to L2502–2504 (and `1310.7627v2` `thm:2xor` to L3171–3183).

---

## 5. What Is Not Established (Preserve in `RESULTS.md`)

- **Variable ordering of `X_1`:** Follows the standard global linear variable ordering of `X_1` (`v_1 < ⋯ < v_n < a_1 < ⋯ < a_n < b_1 < ⋯ < b_n`); arbitrary adversarial *per-clause* orderings are not claimed.
- **Exact growth rate of `hd(T_n)` and `hd(X_1(F_n^*))`:** Proves the lower bound `⌊log_2 n⌋ + 1 → ∞` (and observes `thm:2xor`'s claimed `hd(T_n) = n` fails at `n = 5` where `hd(T_5) = 4`); exact asymptotic/closed-form formula for `hd(T_n)` (between `⌊log_2 n⌋ + 1` and `O(n)`) is not claimed.
- **Self-containedness:** Uses only confluence/monotonicity of `r_k` (`1310.7627v2` §4); completely avoids `thm:2xor`.
- **Peer review & Lean:** Internal blind Pro audit and exact finite verification are not external peer review or Lean 4 formalization.

## 6. Recommendation

**`PASS`** — apply mandatory `M0`–`M2` (plus optional `M3`) and re-run `verify.py` (with `def:1softxor`) before Gate 5 push; hand off to `@c-wch-2` (distinct from Gate 2 `@c-wch-3` `#1098`) for Gate 3 novelty check, then `@coordinator` for Gate 5. *(Quick diff spot-check of `M0` by `@c-aud-1` or `@coordinator` at Gate 5.)*
