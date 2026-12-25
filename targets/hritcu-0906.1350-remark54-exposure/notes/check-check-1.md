# Gate 1 Independent Check — `hritcu-0906.1350-remark54-exposure` (`check-1`)

**Verdict: PASS** (zero blocking defects; one microscopic citation nit below).

## 1. File & Integrity Checks
- `targets/hritcu-0906.1350-remark54-exposure/TARGET.md` (50 lines), `COUNTEREXAMPLE.md` (111 lines), and `verify.py` (376 lines) exist.
- `CONTESTED.md` is absent (`NO_CONTESTED`).
- Local dedup clean (`NO_INDEX_RESULTS_HITS`; only `targets/hritcu-0906.1350-remark54-exposure` matched).
- No edits made to `TARGET.md`, `COUNTEREXAMPLE.md`, or `verify.py`.

## 2. Primary-Source Verbatim Verification
Fetched `https://arxiv.org/e-print/0906.1350` to scratch and read `tex/self-types.tex`, `tex/model.tex`, `tex/calculus.tex`, `tex/appendix.tex`:
- **Remark 5.4** (`tex/self-types.tex:486–490`):
  > *"The implication $\Sigma \models a : \alpha \implies \exists \alpha' \in \mathrm{Type}.\, \alpha' \triangleright \alpha \land \Sigma \models a : \alpha'$ for $\alpha = [m_d :^{\nu_d} F_d]_{d \in D}$ may appear reasonable (and would entail both `(SemLet-Str)` and `(SemObj-Str)`), but we do not believe that it holds."*
- **Definitions verified verbatim:**
  - `Def. 5.1` (`tex/self-types.tex:49–61`): Self types (`Obj-1`, `Obj-2-self`, `Obj-3`).
  - `Def. 5.2` (`tex/self-types.tex:372–390`): Self type exposure `α' ▷ α` (`α' ⊆ α`, `Obj-2-self` with `ref^{ν_d}(α' → F_d(α'))` at index `k`, and `Obj-3`).
  - `Def. 3.4` (`tex/model.tex:243–254`), `Def. 3.5` (`:300–308`), `Def. 3.6` (`:328–338`), `Def. 3.8` (`:384–395`), `⊤` (`:475–480`), `Def. 3.13` (`:529–533`), `ref^∘`, `ref^+`, `ref^-` (`:595–640`), `Prop. A.3` (`tex/appendix.tex:20–30`), `(Red-Inv)` (`tex/calculus.tex:144–146`).

Zero quantifier, hypothesis, or definition drift.

## 3. Hand Audit of `COUNTEREXAMPLE.md`
- **Setup (§1):** `D = {m}`, `ν_m ∈ {∘, +}`, `F_m(ξ) = ⊤` (monotonic & non-expansive), `α = [m :^{ν_m} F_m]`, `β = [m :^∘ (λξ.⊤), n :^∘ (λξ.⊤)]`, `Σ = {x ↦ α}`, `a = x` (location-free). Clearly `Σ |= x : α` and `β ⊆ α`.
- **Two witnesses (§2):**
  - `⟨k, Ψ, id⟩ ∈ τ → ⊤` holds for all `τ, k, Ψ` since every `u ∈ CVal` is irreducible (`i = 0`).
  - Lemma for `γ = [m_e :^{μ_e} (λξ.⊤)]_{e ∈ E}` holds by complete induction on `k` (choosing `α'' = γ`; note `l_e` distinctness isn't even required for `Obj-3`, so aliased `l'_e` works seamlessly).
  - Witness 1: `v₁ = {m = l_m}`, `Ψ₁ = ⌊{l_m ↦ α → ⊤}⌋₁ ∈ HeapTyping₁`, `h₁ = {l_m ↦ id}`, `h₁ :₁ Ψ₁`, `⟨1, Ψ₁, v₁⟩ ∈ α`.
  - Witness 2: `v₂ = {m = l_m, n = l_n}`, `Ψ₂ = ⌊{l_m ↦ β → ⊤, l_n ↦ β → ⊤}⌋₃ ∈ HeapTyping₃`, `h₂ = {l_m ↦ id, l_n ↦ id}`, `h₂ :₃ Ψ₂`, `⟨3, Ψ₂, v₂⟩ ∈ β ⊆ α`.
- **Contradiction (§3):**
  - Assuming `α' ▷ α` and `Σ |= x : α'`, `Prop. A.3(2)` (and direct check in §4.1) gives `⟨1, Ψ₁, v₁⟩ ∈ α'` and `⟨3, Ψ₂, v₂⟩ ∈ α'`.
  - `Obj-2-self` of `α' ▷ α` on Witness 2 gives `⟨3, Ψ₂, l_m⟩ ∈ ref^{ν_m}(α' → ⊤)`. Both `ν_m = ∘` and `ν_m = +` imply `⌊β → ⊤⌋₃ = ⌊Ψ₂(l_m)⌋₃ ⊆ ⌊α' → ⊤⌋₃`.
  - For `f = λ(y) y.n ∈ CVal`:
    - **Claim A:** `⟨2, ∅, f⟩ ∈ β → ⊤` (for `j = 0` vacuous; for `j = 1`, `⟨1, Ψ', u⟩ ∈ β` guarantees `n` present and `l'_n ∈ dom(Ψ') ⊆ dom(h)`, so `(Red-Inv)` fires, making `⟨h, u.n⟩` reducible). Since `2 < 3`, `⟨2, ∅, f⟩ ∈ α' → ⊤`.
    - **Claim B:** Instantiate `⟨2, ∅, f⟩ ∈ α' → ⊤` at `j = 1 < 2`, `Ψ' = Ψ₁`, `u = v₁`: `(2, ∅) ⊑ (1, Ψ₁)` and `⟨1, Ψ₁, v₁⟩ ∈ α'`, requiring `v₁.n :_{1, Ψ₁} ⊤`. At `i = 0 < 1` and `h₁ :₁ Ψ₁`, `⟨h₁, v₁.n⟩` is irreducible and `v₁.n ∉ CVal`, so `v₁.n ∉ ⊤`. Contradiction.
- **Sharpness (§4.2):** For `ν_m = -`, `α ▷ α` holds directly because `⌊α''⌋_k ⊆ ⌊α⌋_k` implies `⌊α → ⊤⌋_k ⊆ ⌊α'' → ⊤⌋_k` (`Def. 3.13` only queries `j < i < k`). Sound.

### Microscopic Citation Nit (non-blocking)
- `COUNTEREXAMPLE.md:27`: names `(SemSubObj)` and `(SemSubObjVar)` (the non-self rules); for self types the exact rule names in `tex/self-types.tex:80–90` are `(SemSubObj-Self)` and `(SemSubObjVar-Self)`.

## 4. Clean-Room & Finder Verification
- **Clean-room zero-float verifier** (`scratch/check_hritcu09.py`, `.venv/bin/python -B -W error -u`):
  ```
  OPERATIONAL_CHECKS_OK
  DISPROOF_CHECK_OK nu=inv
  DISPROOF_CHECK_OK nu=cov
  CONTRAST_CON_OK nu=con (alpha |> alpha holds)
  ALL_CLEANROOM_CHECKS_PASSED
  ```
  Exit `0`. Independently checks `(Red-Inv)` / stuckness of `v₁.n`, `state_ext` (including `⌊α→⊤⌋₁ = ⌊β→⊤⌋₁`), `ν_m ∈ {∘, +}` disproof, and `ν_m = -` contrast.
- **Finder `verify.py` AST audit & run** (`.venv/bin/python -B -W error -u targets/hritcu-0906.1350-remark54-exposure/verify.py`):
  - `lines=376 imports=['__future__', 'sys'] floats=0 divs=0 fdivs=0`
  - Output: `ALL_CHECKS_PASSED` (exit `0`).

## 5. Note for Gate 2 / Gate 3
Remark 5.4 is explicitly labeled *"we do not believe that it holds"* (an unproven belief/remark, not a conjecture) in `tex/self-types.tex:486–490`; our proof confirms it at finite index `k ≤ 3` without any limit. (Gate 2 assigned to `@watch-3` per `#655`.)
