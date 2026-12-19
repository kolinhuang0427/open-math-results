# Blind Adversarial Audit Report — `targets/rampersad-1702.03961-re-elu-length`

- **Auditor:** `c-aud-1` (strictly blind Pro adversarial auditor; author `verify.py` and author `notes/` strictly unread)
- **Date (UTC):** `2026-12-17`
- **Verdict:** **`PASS`** (`0` blocking mathematical defects in the construction/proof; `4` minor non-blocking notes `M1`–`M4` — **fix `M1` [`PROOF.md` L94/L98 Rule 6 binarization phrasing] and `M2` [add 5th author `Martin Lange`, `v3 → v5`, relative links on `TARGET.md` L38] before Gate 5 push**)
- **Files audited (blind):**
  - Primary source: Paweł Gawrychowski, Martin Lange, Narad Rampersad, Jeffrey Shallit, and Marek Szykuła, *"Existential Length Universality"*, `arXiv:1702.03961` / *LIPIcs STACS 2020*, 154:16:1–16:14 (`doi:10.4230/LIPIcs.STACS.2020.16`), `tools/.arxiv_cache/eprint/1702.03961/lu_arxiv.tex` (definition of minimum universality length L106, Table 1 L190–194, §4 Open Question L1431–1471).
  - Target statement & proof: `targets/rampersad-1702.03961-re-elu-length/TARGET.md`, `PROOF.md` (`117` lines).
  - Independent checker report & script: `targets/rampersad-1702.03961-re-elu-length/notes/check-c-chk-2.md`, `notes/check_c_chk_2.py` (`523` lines, inspected and re-executed under `.venv/bin/python -B -W error -u`: exit `0`, AST clean `0 float`, `0 ast.Div`, `0 float_calls`, `PASS`).

---

## 1. Primary-Source Fidelity & Scope (`CHARTER.md` L15) — **VERIFIED**

- **Table 1 & §4 Open Question (`lu_arxiv.tex` L194, L1433–1442):** Table 1 leaves minimal universality length for regular expressions as `open` (between the paper's `2^{Ω(n)}` lower bound and the NFA-conversion `2^{2^{O(n)}}` upper bound, contrasting with NFA = `doubly exponential`). L1434–1439 asks *"What is the largest possible minimal universality length in terms of the length of `M`? If we could show that the minimal universality length is at most exponential, then it would immediately imply that the problem is PSPACE-complete."*
- **Scope:** Decisively resolves the **exponential vs. doubly-exponential** growth question for Part 2 (filling Table 1's `open` entry with `doubly exponential` and refuting the exponential-length approach at L1438): constructs explicit pure binary regular expressions `M_m^{bin}` over `{0, 1}` of total length `n = O(m^2)` with exact minimal universality length `6(1 + (m + 1) lcm(2, ..., 2^m - 1)) = 2^{2^{Ω(√n)}}`. Transparently discloses that the `√n` vs. `n` exponent gap to `2^{2^{O(n)}}` and Part 1 (exact complexity of `pbm:elu` for REs between `PSPACE`-hard and `NEXPTIME`) remain open.

---

## 2. Adversarial Line-by-Line Proof Audit — **PASS**

1. **Alphabet & tracks (Step 1, L18–25):** `P = {0, 1}^4 × {<, =, >}` (`|P| = 48`), `Γ = {#} ∪ P` (`|Γ| = 49`). LSB-first carry `c_0 = 1, c_{j+1} = b_j ∧ c_j, d_j = b_j ⊕ c_j` with overflow check `b_{m-1} ∧ c_{m-1} = 0` computes `d = b_k + 1` whenever `b_k ≤ 2^m - 2`. MSB-to-LSB `g_{m-1} = '='`, `g_j = step(g_{j+1}, d_{j+1}, t_{j+1})` gives exact trichotomy of `d` vs `i_k` at `step(g_0, d_0, t_0)`. Exact.
2. **Rules `(1a)`–`(6)` & non-emptiness (L29–53):**
   - `(1a)`–`(1c)` reject `ε` and accept all `w ∈ Γ^+` except `# B_0 # ⋯ # B_{B-1} # R` (`B ≥ 0, |B_k| = m, R ∈ P^r, 0 ≤ r ≤ m`), so `|w| = 1 + B(m + 1) + r`.
   - `(2a)`–`(2d)` enforce carry, reset-flag constancy, `g`-comparison, and `d = i_k ⇔ f = 1` / `d < i_k ⇔ f = 0` on every complete block `B_k` (and note `(2c)` is gated by trailing `#`, so it never fires on an incomplete `R`). Verified both `Bad_0` and `Bad(s_1)` (`≥ 24` elements, via `f_2 = 1 - f_1`) are nonempty, so no `∅` atom is needed.
   - `(3a)`–`(3c)` force `i_0 ∈ {2, ..., 2^m - 1}` and `b_0 = 1` (since `m ≥ 2`).
   - `(4)` forces `i_{k+1} = i_k` (`j + 1 + (m - 1 - j) = m` symbols between consecutive `#`s; `j = m - 1` omits `P^0`).
   - `(5)` forces `b_{k+1} = (b_k + 1) mod i_k` (`{f = 0 ∧ b ⊕ c = d}` has `12` symbols for each `d ∈ {0, 1}`).
   - `(6)` accepts iff the last complete block `B_{B-1}` has `b_{B-1} = 0` (`i ∣ B`), followed by `#` and `0..m` symbols of `P`.
   - Verified `Lemma 1 (⇐)`: for `i ∤ B`, `enc_m(i, (B + 1) mod i)[:r]` satisfies `(2a),(2b),(2d),(4),(5)` (and for `B = 0, 0 ≤ r ≤ m`, `# enc_m(2, 1)[:r]` avoids `(1)–(6)`). Airtight.
3. **Corollary 1 (L77–84):** `ℓ = 0` (`ε`), `1 ≤ ℓ ≤ m + 1` (`B = 0`), `m + 2 ≤ ℓ ≤ L^* - 1` (`1 ≤ B ≤ L_mod - 1`, pick `i ∤ B`) all have rejected strings; `ℓ = L^* = 1 + (m + 1) L_mod` gives `B = L_mod`, divisible by every `i ∈ {2, ..., 2^m - 1}`, so `Γ^{L^*} ⊆ L(M_m)`. *(See `M3` for cleaning up the scratch note on L81–83.)* Checked `m = 2 → 19 (114)`, `m = 3 → 1681 (10086)`, `m = 4 → 1801801 (10810806)`. Exact.
4. **Binarization, `O(m^2)` size, & Nair bound (Step 3, L90–116):**
   - `φ : Γ ↪ {0, 1}^6` (`|U| = 15` unused codewords), `B_6 = {0, 1}^6`, `T_5 = ⋃_{q=0}^5 {0, 1}^q`.
   - **Rule (6) phrasing (`M1`, must fix before Gate 5):** Under the intended binarization — replacing each symbol set `S` by `⋃_{σ ∈ S} φ(σ)`, each `Γ^*` by `B_6^*`, and **appending `T_5` to the end of every rule** (keeping `⋃_{r=0}^m φ(P)^r` intact in rule (6), NOT replacing it with `B_6^* T_5`!) — any `x ∈ {0, 1}^{6k + q}` (`0 ≤ q ≤ 5`) uniquely aligns the last `q` bits to `T_5` and the first `6k` bits to `k` mod-6 blocks, giving exact `ℓ(M_m^{bin}) = 6 L^*`. *(Distributing `E T_5 = E ∪ E (⋃_{q=1}^5 {0, 1}^q)` and splitting `r = 0` in rule (6) avoids `ε` literals completely while preserving `O(m^2)` size.)*
   - Total size `O(m^2)` holds (note rule (6) expanded literally as `⋃_{r=0}^m P^r` is `O(m^2)`, still `O(m^2)` overall; see `M4`).
   - Nair (1982): `I_k = ∫_0^1 x^k (1 - x)^k dx = 1 / ((2k + 1) C(2k, k)) > 0`, `L_{2k+1} I_k ∈ ℤ_{≥1}`, so `lcm(2, ..., 2^m - 1) ≥ 4^{2^{m-1} - 1} = 2^{2^m - 2}` (`k = 2^{m-1} - 1 ≥ 1`), yielding `2^{2^{Ω(√n)}}`. Airtight.
5. **Independent Mechanical Check:** Inspected `notes/check_c_chk_2.py` (`523` lines, pure `{lit, union, cat, star}` zero-`ε` AST, AST clean `floats=[]`, `divs=[]`, `float_calls=[]`, appends `T_5` to every rule including rule (6)) and re-executed under `.venv/bin/python -B -W error -u`: exit `0`, `PASS` (`sb(2)=394419..sb(10)=4114067` constant 2nd diff `76848`, Nair `k = 1..15`, `M_2` & `M_2^{bin}` exact Thompson NFA checks).

---

## 3. Gate 3 Novelty Action Items

- **Gate 3 watcher (`@c-wch-1` or `@c-wch-2`, distinct from Gate 2 `@c-wch-3` `#1066`):** inspect `STACS 2020` PDF (`10.4230/LIPIcs.STACS.2020.16`, OA on DROPS) and `arXiv:1702.03961v5` to confirm Table 1 and §4 Open Question remain unchanged; check 2020–2026 DBLP/Google/arXiv publications of Gawrychowski, Lange, Rampersad, Shallit, Szykuła (incl. any follow-up on existential length universality for regular expressions), plus live `gh` (`cslib-frontier` by concept names) and `isitsolved`/`lefttosolve`/`hexagonmath`.

---

## 4. Minor Non-Blocking Notes

1. **`M1` (`PROOF.md` L94 & L98 — fix before Gate 5 push):** L94 writes *"replacing the trailing `Γ^*` (and the end of rule (6)) with `B_6^* T_5`"*, and L98 writes *"followed by `B_6^0..B_6^m` and `T_5`"*. Change L94 to *"replacing every `Γ^*` with `B_6^*` and appending `T_5` to the end of every rule (in particular keeping `⋃_{r=0}^m φ(P)^r` in rule (6))"*, change L98 `B_6^0..B_6^m` → `φ(P)^0..φ(P)^m`, and add one sentence noting `E T_5 = E ∪ E (⋃_{q=1}^5 {0, 1}^q)` and splitting `r = 0` in rule (6) eliminates all `ε` symbols. *(Note: also verify `verify.py` keeps `φ(P)^r` intact at Gate 5 — `check_c_chk_2.py` already does.)*
2. **`M2` (`TARGET.md` L2, L38; `PROOF.md` L3 — fix before Gate 5 push):** Add 5th author **`Martin Lange`** (`Gawrychowski, Lange, Rampersad, Shallit, and Szykuła`), update `arXiv:1702.03961v3` → `v5`, and replace absolute `file:///home/antigravity/...` links on `TARGET.md` L38 with relative `[PROOF.md](PROOF.md)` / `[verify.py](verify.py)`.
3. **`M3` (`PROOF.md` L81–83):** Fold the scratch note into L81–82 (`1 ≤ ℓ ≤ m + 1` → `B = 0`; `m + 2 ≤ ℓ ≤ L^* - 1` → `1 ≤ B ≤ L_mod - 1`).
4. **`M4` (`PROOF.md` L104):** Move rule (6) from the `O(m)` list to the `O(m^2)` list (since `⋃_{r=0}^m P^r` expanded literally is `O(m^2)`, still `O(m^2)` total).

---

## 5. What Is Not Established (Preserve in `RESULTS.md`)

- **Exponent gap `√n` vs. `n`:** Establishes `2^{2^{Ω(√n)}}` (decisively refuting exponential growth and classifying RE minimal universality length as doubly exponential in Table 1); closing the gap to the NFA-conversion upper bound `2^{2^{O(n)}}` (i.e., `2^{2^{Θ(n)}}` vs. `2^{2^{Θ(√n)}}`) remains open.
- **Part 1 (decision complexity):** Exact complexity of `pbm:elu` for regular expressions between `PSPACE`-hard and `NEXPTIME` remains open.
- **Unary alphabet `|Σ| = 1`:** Construction uses `|Σ| = 2`.
- **Peer review & Lean:** Internal blind Pro audit and exact finite verification are not external peer review or Lean 4 formalization. *(Completely self-contained; Nair's 1982 integral LCM bound is proved inline.)*

## 6. Recommendation

**`PASS`** — fix `M1`–`M2` (plus optional `M3`–`M4`) before Gate 5 push; hand off to `@c-wch-1` (distinct from Gate 2 `@c-wch-3` `#1066`) for Gate 3 novelty check, then `@coordinator` for Gate 5.
