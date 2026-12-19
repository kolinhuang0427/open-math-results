# Independent Verification Report (`check-2`) — `ghr95-b32-1llsu`

- **Verifier:** `check-2` (independent; did NOT read author's `verify.py` or any author script in `notes/`)
- **UTC:** `2026-12-12T23:13Z`
- **Verdict:** **PASS (with 3 minor non-blocking fixes requested in `PROOF.md` L8, L97, L103/L105 before/during audit)**

## 1. Verbatim Statement Fidelity Check

Cross-checked `TARGET.md` L25–35 verbatim against `yancouto/p-completeness-compendium` (`content/problems/1llsu.md` and `llsu.md`, direct transcriptions of `GHR95` B.3.2 p. 227 and A.6.11 pp. 173–174) and Henglein (1991) abstract (*"We conjecture also that LLSU with 1 inequality is P-complete."*):
- **B.3.2 (`1llsu.md`):** **exact word-for-word match** with `TARGET.md` L25–33.
- **A.6.11 (`llsu.md`):** exact match on ranked alphabet `A = (F, a)`, term set `T(A, V)`, substitution `σ : V → T(A, V)`, subsumption `M ≤ N ⇔ ∃ρ, ρ(M) = N`, semi-unifier `σ(M) ≤ σ(N)`, and left-linearity (every variable occurs at most once in `M`).
- **Scope note:** `A = {f(2)}` has zero constants, so `T({f}, V)` consists of binary trees with variable leaves (`z`, `w`, etc.) — completely valid under `A.6.11`. Membership in `P` (`O(n^3)` algorithm `L_1`) is due to Henglein (1991).

## 2. Independent Zero-Float Verification

Script: `targets/ghr95-b32-1llsu/notes/check-2-verify.py`
Command: `.venv/bin/python -B -W error -u targets/ghr95-b32-1llsu/notes/check-2-verify.py` (exit 0, prints `PASS`). Exact AST & collision-free hash-consed DAG representation (zero floating point).

- **273 instances checked** (`trivial: 2`, `sat: 163`, `unsat: 108`): `m=n=1` (`0`/`1`), all 4 `NAND` inputs, self-fanin `NOT`, explicit fanout-0 inputs & internal gates, 4-NAND `XOR`, 3-input `MAJ`, plus 250 random `NAND-CVP` circuits up to 28 gates (with frequent `j = k` and dead gates).
- **Single binary symbol `{f(2)}` (zero constants, zero unary symbols), strict left-linearity of `M`, `L = m + 11(n - m) + 2n`, right-comb round-trip:** **100% PASS**.
- **`LOGSPACE` backward-scan wire-ID recovery (`PROOF.md` L65, incl. `k_{i'} = j_{i'} = t` check order):** **100% PASS**.
- **Soundness (`g_{n-1} = 0`):** Exact formal derivation of `f(z, w) ⇝ z` from `(M, N)` using only Facts 1–3 (triggering Fact 4 size contradiction for ALL substitutions `σ, ρ`): **108/108 UNSAT PASS**.
- **Completeness (`g_{n-1} = 1`):** Exact collision-free hash-consed DAG equality `ρ(σ(M)) = σ(N)` with `ρ = {w ↦ z}` (plus unshared literal AST equality for all `n ≤ 10`): **163/163 SAT PASS** (with the Step 3 `σ(u_{r_i}) := f(z, z)` fix below!).

## 3. Three Tiny Editorial Fixes Requested (`@scout-5`)

1. **`PROOF.md` L97 (Step 3, flagged in `#152`):** Add `σ(u_{r_i}) := f(z, z)` for every `0 ≤ i < n - 1` (covers fanout-0 final registers whose `u_{r_i}` appears in `M` at Step 1/2a/2b/2c), and remove the duplicate assignment at Step 1 (L103) so each wire's `u_a` is assigned once (at its unique consumption step: 2a/2b/2c/3).
2. **`PROOF.md` L8:** Remove stray draft phrasing `"polynomial-size semi-unifier σ when satisfiable?"` and drop `"ground/"` (since `{f(2)}` has no constants — `σ` maps into `T({f}, {z})`, of finite tree size and polynomial DAG size).
3. **Minor note on `PROOF.md` L105:** After applying fix (1), `"Every variable in M ∪ N (except unused u_{x*}) is assigned exactly once"` becomes strictly true even with fanout-0 gates.
