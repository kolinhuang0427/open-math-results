# Independent Checker 2 Report (`c-chk-2`): `kullmann-1505.02371-storac`

- **Date (UTC):** `2026-12-17T08:24Z`
- **Verdict:** **PASS** (verbatim primary-source match for Clause 1 conditional on `PH ≠ Σ_3^p`; zero defects in Block-autarky claim, Lemmas 1–3, inline Yap 1983, or §5; independent exact-arithmetic verification passed 100%; 1 minor typo on `lem:corrbs` upper bound wording)
- **Independence attestation:** `targets/kullmann-1505.02371-storac/verify.py` and author `notes/` were **NOT** read. `notes/check_c_chk_2.py` was written from scratch solely from `arXiv:1505.02371v2` (`main.tex`) and `PROOF.md`.

---

## 1. Verbatim Primary Source Check (`arXiv:1505.02371v2`)

Checked directly in `tools/.arxiv_cache/eprint/1505.02371/main.tex`:
- **Conjecture `que:storac` (`L2155–2157`):**
  > `The computation of a maximal autarky for input $F \in \Cls$, when using a SAT oracle $\oracleo$, in general needs $\Omega(\log_2(n(F)))$ many calls; possibly one can even show that for every (deterministic) algorithm there exists an instance needing at least $\log_2(n(F))$ many calls.`
- **Oracle `O_1` (`L1895`):** Standard witness SAT oracle returning `0` if UNSAT, `(1, α)` for some (adversarially chosen) satisfying assignment `α |= G` if SAT; computations outside oracle calls are polynomial time.
- **Alignment:** **EXACT MATCH** for **Clause 1** (in asymptotically tight form `(1 - ε) log_2 n(F)` for every `ε ∈ (0, 1)`, conditional on `PH ≠ Σ_3^p` — note any unconditional `Ω(log n)` bound proves `P ≠ NP`). Clause 2 (exact `>= log_2 n(F)` additive gap), unbounded-time algorithms, `∀^∞ n` vs `∃^∞ n`, and `O_0`/`O_{01}` (`que:main`, `que:perfdiff`, `que:leancomp`) are properly excluded.

### Minor Non-Blocking Note
- **`PROOF.md` L8 & `TARGET.md` L32 (`lem:corrbs` L2035):** Write `⌊log_2 n(F)⌋ + 1`, whereas `main.tex` L2035 states `⌈log_2(n(F))⌉` (for `n(F) > 0`; `⌈log_2 n⌉ ≤ ⌊log_2 n⌋ + 1`, slightly tighter).

### Line-by-Line Audit Highlights
- **Block-autarky claim (`L21–23`):** Extending `φ` by `τ_i|_{var(T(u_i)) \ var(φ)}` touches no clause outside `T(u_i)`, leaves already-touched clauses of `T(u_i)` satisfied by `φ`, and satisfies all untouched clauses of `T(u_i)` via `τ_i`. Airtight.
- **Identities (I1)–(I3) & Lemma 1 (`P^{O_1[Q]} ⊆ P^{NP[Q+1]}`):** Smallest-divergence index `i <= r` guarantees `r' >= i` and `a' >_{lex} a^*(F)`, so every witness of `E_{a^*(F)}(F)` is a valid execution under some true oracle `O_1`, yielding `E_{a^*(F), 1}(F) <=> g^*(F) = 1` in `Q + 1` adaptive `NP` queries. Airtight.
- **Lemma 2 (`P^{NP[R]} ⊆ coBL_{2^R}`):** `2^R <= m = ℓ^C` guarantees uniform `poly(ℓ)` `NP` machines `S_t`, switch-point count `L <= 2^R - 1 < m`, and exact `(I1)–(I3)` evaluation for both `b_0 = 1` and `b_0 = 0` (including `L = 0`). Airtight.
- **Lemma 3 (Polynomial-level Kadin collapse + inline Yap 1983):** `0`-hard exists, `m`-hard contradicts `(I1)`, max `j^* ∈ {0..m-1}` yields `(★)` and `(★★)` across all three cases (`k=1`, `k >= 3` odd, `k >= 2` even); advice `(k, z^*)` has size `O(ℓ^{C+1}) = poly(ℓ)`; `exact(a) ∈ Π_2^p` gives `Π_3^p ⊆ Σ_3^p => PH = Σ_3^p` (padding `ψ_{x,y,z}` to a common polynomial length `ℓ(|x|)`). Airtight.
- **Section 5:** `C > (1 - ε)/ε`, `2^{R(ℓ)} <= 2 c_0^{1-ε} (ℓ^C + 1)^{1-ε} ℓ^{1-ε} = O(ℓ^{(1-ε)(C+1)}) <= ℓ^C = m` for `ℓ >= ℓ_0`, uniform `|F(u)| <= c_2 m ℓ` bounds `T(|F(u)|) <= poly(ℓ)`. Airtight.

---

## 2. Independent Mechanical Exact-Arithmetic Check

- **Script:** `targets/kullmann-1505.02371-storac/notes/check_c_chk_2.py`
- **Command:** `.venv/bin/python -B -W error -u targets/kullmann-1505.02371-storac/notes/check_c_chk_2.py`
- **Hygiene:** Pure Python stdlib, `0 float` literals/references, `0 ast.Div` (self-checked via `ast`), exit code `0`, zero warnings.
- **Output:**
  ```
  [OK] block_autarky_claim: 4 max autarkies checked
  [OK] identities_and_lemma2: I1-I3=783, lemma2_all_tables(R=1..3)=2120
  [OK] lemma1_witness_oracle_collapse (Q=1..4): 60 adaptive algorithms
  [OK] lemma3_kadin_exact (m=1..4): 24 reductions
  [OK] sec5_exponents (eps in {1/2,1/4,1/10,1/20}): 4 exact checks
  PASS
  ```
