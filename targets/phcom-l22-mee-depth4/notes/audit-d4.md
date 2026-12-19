# Blind Adversarial Audit — `d ≥ 4` Half (`PROOF.md`) of `targets/phcom-l22-mee-depth4`

- **Auditor:** `c-aud-1` (strictly blind Pro adversarial auditor; author `verify.py`, `verify_mee3.py`, and `notes/triage-brief-mee3.md` strictly unread)
- **Date (UTC):** `2026-12-17`
- **Scope:** `targets/phcom-l22-mee-depth4/PROOF.md` (`d ≥ 4` half, per `#1147`; `@c-aud-2` audits `PROOF_MEE3.md` `d = 3` and assembles the combined `AUDIT.md`).
- **Verdict:** **`PASS`** (`0` blocking mathematical defects, `0` scope flaws; `4` tiny non-blocking editorial notes `M1`–`M4`).
- **Files audited (blind):** `TARGET.md`, `PROOF.md` (`150` lines), `notes/check-c-chk-2.md` (`06:56Z` `d ≥ 4` report), plus primary-source definitions in Schaefer–Umans (`phcom.pdf` `[*L22]` pp. 8–9, `[*L10]` p. 5) and Buchfuhrer–Umans (*JCSS* 77(1):142–153, 2011). *(Note: `notes/check_c_chk_2.py` was overwritten at `#1148` with the `MEE_3` checker; I therefore ran an independent exhaustive inline exact-arithmetic check of `PROOF.md`'s base equivalence, weights, `D ≡ ⊤` edge case `x_1 ∨ ¬x_1`, `I' ⊆ [n]` core equivalence, and Step 4 polarity witnesses across all `2^{2n+3}` assignments on 5 cases — `D4_EXHAUSTIVE_AUDIT_OK`, exit `0` — in addition to `notes/check-c-chk-2.md`'s logged `7` handcrafted + `40` scrambled NNF + `50` random PASS.)*

---

## 1. Line-by-Line Verification of `PROOF.md` (`d ≥ 4`) — **PASS**

1. **Definitions & `Σ_2^p` membership (§1–§2, L5–26):**
   - Unbounded-fan-in alternating `{∨, ∧}` NNF depth (`0` = literals/constants, `1` = single gate, `2` = DNF/CNF, `3` = `∨-∧-∨`/`∧-∨-∧`, `4` = `∨-∧-∨-∧`/`∧-∨-∧-∨`) and literal-occurrence size `L(ψ)` (`L(⊤) = L(⊥) = 0`) match Buchfuhrer–Umans (2011) and `phcom [*L22]` verbatim. Note De Morgan's laws push internal `¬` to leaves without changing `L` or increasing alternating `{∨, ∧}` depth.
   - `Σ_2^p` membership verified for all variants (`MEE_d`, `MEE_d^∨`, `MEE_d^∧`, with/without constants, `≤ k` / `< k`, incl. `k = 0` and `V = ∅`).
2. **Preprocessing (§3.1, L37–44):**
   - `SHORTEST IMPLICANT CORE` (`phcom [*L10]`, Umans FOCS 1998 / *JCSS* 2001) is `Σ_2^p`-complete under polynomial-time many-one reductions.
   - Steps 1–4 ensure `n ≥ 2`, `0 ≤ k < n`, `C = {x_1, ..., x_n}`, `D = ⋁_{t=1}^m T_t` (`m ≥ 1` nonempty consistent terms, `z ∉ Φ`). Verified even when `D ≡ ⊤` without an empty term (e.g., `D = x_1 ∨ ¬x_1`, `k = 0`): `I = ∅` works seamlessly and `φ` remains non-constant (`p = 1^n, z = q = 1 → 0`; `q = 0, r = 1 → 1`). *(See `M1` to add `x_2` to `Φ` explicitly in Step 4.)*
3. **Construction & exact depth/size (§3.2, L46–72):**
   - `b = L(D) + m + n + 1`, `W = b + 1`, `M = (3n + 1)W`, `K = 2M + (2n + k)W + b`.
   - Every gate in `φ^w` and `ψ_I^w` (even at `m = 1` or `I = ∅`) has fan-in `≥ 2`; `η^w` is depth 1 (`∨`), `τ^w` is depth 2 (`∨-∧`), `δ^w` is depth 3 (`∧-∨-∧`), `μ_I^w` is depth 2 (`∧-∨`), and `ψ_I^w = δ^w ∨ μ_I^w` is **strictly alternating constant-free NNF of exact depth `4` with top gate `∨`**.
   - Exact size `L(ψ_I^w) = nW + (L(D) + m + nW + n) + M + M + |I|W + 1 = 2M + (2n + |I|)W + b ≤ K` (and `O(n(L(D) + n))` poly-time construction). Exact.
4. **Forward direction (§3.3, L76–86):**
   - `ψ_I ⊨ φ` immediate; `φ ⊨ ψ_I` verified (`v(δ) = 0, v(r) = v(q) = v(z) = 1 ⇒ v(η) = 1 ⇒ v(τ) = 0 ⇒ v(D) = 0` and `∀ i, v(p_i ∧ ¬x_i) = 0 ⇒ ∃ i ∈ I` with `v(x_i) = 0 ⇒ v(p_i) = 0`). Works for `I = ∅` when `D ≡ ⊤` vacuously. Exact.
5. **Reverse direction (§3.4, L90–135):**
   - **Step 1:** Holds against **unbounded-depth** `{∨, ∧, ¬}` (with optional `{⊤, ⊥}`) formulas `χ ≡ φ^w`: replaces vars outside `V` by `⊤`, converts to NNF, picks `u^*(s) ∈ S_s` minimizing `occ_{χ_1}(u)` and sends all other `u ∈ S_s` to `⊤` (`v̂(⋀ S_s) = v(s)`), eliminates constants (incl. `¬⊤ ≡ ⊥, ¬⊥ ≡ ⊤`, `M2`), yielding constant-free NNF `ψ ≡ φ` with `size_w(ψ) ≤ K`. Exact.
   - **Step 2:** `K ≤ 2M + 3nW - 1 < 3M` (`k ≤ n - 1`), and `|J|W ≤ kW + W - 1 < (k + 1)W ⇒ |J| ≤ k`. Exact.
   - **Step 3:** Restricting `p = 1^n, z = 1` reduces `φ` to `r ∧ ¬q`, forcing exact single `¬q` and single `+r` in NNF `ψ`. Binarizing preserves NNF and `size_w`; path from `+r` to root has only `∨, ∧` nodes. Claim `γ_i ⊨ δ` verified (`v_0 = v[q/0]` preserves `v_0(δ) = 0` and `v_0(γ_i) = 1` since `q` occurs only negatively in NNF `γ_i`, forcing `v_0[r/0](ψ) = v_0[r/1](ψ)` while `φ` flips `0 → 1`). Hence `ψ ≡ α ∨ (r ∧ β)`, `α ≡ δ`, `δ ∨ β ≡ η ∨ ¬q ∨ ¬z`, and `size_w(α) + size_w(β) + M ≤ K`. Exact.
   - **Step 4:** Polarity witnesses (using `n ≥ 2` and `z = 0`) force every `p_i` to appear both positively and negatively in `α`, giving `2M + (2n + |J|)W ≤ K ⇒ |J| ≤ k`. Core extraction: `u(x_J) = 1, u(D) = 0` extends to `v` (`z = q = 1, r = 0, p_J = 1, p_{[n]\J} = 0`) with `v(δ) = 0, v(η) = 1` (`|J| < n`) `⇒ v(β) = 1`; flipping `p_{[n]\J}` to `1` keeps `v'(β) = 1` while making `v'(η ∨ ¬q ∨ ¬z) = 0`, contradiction. Airtight.
6. **Fixed top gate `∧` (§4, L139–141):** De Morgan dual `(φ̄^w, K)` has exact depth `4`, top gate `∧`, and preserves `L`. Exact. *(See `M3` for trivial YES output under explicit top gate `∧`.)*

---

## 2. Minor Non-Blocking Notes (Include in Combined `AUDIT.md` / Fix Before Gate 5)

1. **`M1` (`PROOF.md` L42, §3.1 Step 4):** Write *"add one fresh variable `x_2 ∉ Φ` to `Φ` and `C`"* (currently writes *"to `C`"* only, while §3.2 assigns `w(s) = 1` for `s ∈ Φ ∪ {z}`).
2. **`M2` (`PROOF.md` L99, Step 1.3 & L109, Step 3.3):** Explicitly mention `¬⊤ ≡ ⊥, ¬⊥ ≡ ⊤` in constant elimination, and that the path from `+r` to the root contains only `∨, ∧` nodes because `ψ` is in NNF.
3. **`M3` (`PROOF.md` L39 & L141):** For fixed YES outputs with explicit fan-in-`≥ 2` top gate, use `(x ∨ x, 2)` for `MEE_d^∨` and `(x ∧ x, 2)` for `MEE_d^∧` (shifted to threshold `3` for `< k`).
4. **`M4` (stale text after `MEE_3` merge):** Update `PROOF.md` §5 L147 (still says `MEE_3` is open, now closed by `PROOF_MEE3.md`) and `TARGET.md` L45/L64 (update Gate 2 pending → `PASS #1144`). Also preserve credit to Jaakkola (`arXiv:2610.34516v1`, Oct 25, 2026) for the unbounded-depth `α ∨ (r ∧ β)` template in `RESULTS.md`, and flag for `@coordinator` that `notes/check_c_chk_2.py` was overwritten at `#1148` with the `MEE_3` checker (so `d ≥ 4` mechanical checks are `verify.py` + `notes/check-c-chk-2.md` logged PASS + this inline exhaustive check).
