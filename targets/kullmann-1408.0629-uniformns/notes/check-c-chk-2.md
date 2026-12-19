# Independent Checker 2 Report (`c-chk-2`): `kullmann-1408.0629-uniformns`

- **Date (UTC):** `2026-12-17T07:28Z`
- **Verdict:** **PASS** (verbatim primary-source alignment confirmed; line-by-line audit of Lemmas 1–4 and Theorems 1–2 found `0` defects; independent exact-arithmetic verification passed 100%)
- **Independence attestation:** `targets/kullmann-1408.0629-uniformns/verify.py` and author `notes/` were **NOT** read. `notes/check_c_chk_2.py` was written from scratch solely from `arXiv:1408.0629v5` (`main.tex`) and `PROOF.md`.

---

## 1. Verbatim Primary Source Check (`arXiv:1408.0629v5`)

Checked directly in `tools/.arxiv_cache/eprint/1408.0629/main.tex`:
- **Question `que:uniformns` (`§1.3.1`, `L2091–2093`):**
  > `Is $n(F)$ bounded for fixed $k$ for $F \in \Unimusat \cap \Musatnsi{\delta=k}$?`
- **Section 12 (`L4631`):**
  > `Question \ref{que:uniformns} raises the possibility, that there are only finitely many possibilities for uniform and nonsingular MUs of a given deficiency.`
- **Macro definitions (`L1089`, `L1108–1111`, `L1446`, `L2072`, `L2083`, `L2618`, `L5661`, `L5675`):** `\Unimusat` (uniform MUs, clause length `p` NOT fixed!), `\Musatnsi{\delta=k}` (nonsingular MUs of deficiency `k`), `\Pcls{p}` (clause length `<= p`), `\ldeg` (`ld`).
- **Alignment:** **EXACT MATCH (zero drift).** Answers `que:uniformns` **YES** for every fixed `k` over all uniform clause lengths `p ∈ ℕ_0` simultaneously (via the stronger bounded-width polynomial bound `n(F) <= C_k p^{d_k}` in Theorem 1), and confirms finitely many isomorphism types per `k`.

### Line-by-Line Audit Highlights
- **Lemma 1 (No pure literals, `φ*F ⊆ F`, strict `δ`-monotonicity):** Hall's marriage theorem applied to `R = F \ F'`, `U = var(F) \ var(F')` for `F' ⊂neq F` maximizing `δ(F')`. Airtight (incl. `F' = ∅`, `δ(F) >= 1`).
- **Lemma 2 (One-step singular DP-reduction in `MU`):** Complement-freeness (1), pairwise distinctness & disjointness from `R` (2, incl. `A = ∅`!), `c' = c - 1, n' = n - 1, δ' = δ` (3), `G' ∈ MU` (4), and `c_s(G) >= c_s(G') + 1` with `c_s(G) = 2` when `G' = {⊥}` (5). Airtight.
- **Lemma 3 (Iterated singular DP-reduction):** Tracking `U_j = U_{j-1} ∪ orig_{j-1}(P_j)` bounds `|U_j| <= jp` and `C ⊆ orig_j(C) ∪ U_j`, giving the **linear** clause-length bound `(t + 1)p` unconditionally (even when `P_j` itself has grown beyond `p`), with `t <= c_s(G) <= s(G)` and `s(G) >= n(G) + 1` when `H = {⊥}, n(G) >= 1`. Airtight.
- **Lemma 4 (Restriction-lift & `MU'_{δ=1} = {{⊥}}`):** (L1)–(L4) exact; strong induction on `n(G)` cleanly derives `s(G) >= n(G) + 1` for `n >= 1` and rules out `F ∈ MU'_{δ=1}` with `n >= 1`. Airtight.
- **Theorem 1 (`n(F) <= C_k p^{d_k}`):** Recursive `e_k, C_k, d_k` monotonic; helper estimate `(a+1)+n(G)+(k-1) <= K p^{2d}(a+1)^d` holds for all `p >= 1, d >= 1, a >= 0, k >= 2`; `0 <= δ(Q_0) <= k - 2` and `1 <= δ(M_q) <= k - 1` (forbidding `δ(M_1) = k` when `δ(Q_0) = 0` via Lemma 4(b)); backward recurrence `s(M_q) <= p a_q` and `s(G_1) <= p a_0` give `n(F) <= C_k p^{d_k}`. Airtight.
- **Theorem 2 (`que:uniformns`):** `k = 1 => {⊥}, n = 0`; `k >= 2 => p >= 2`, union bound `2^p <= c(F) = n + k <= (C_k + k)p^{d_k}`, `p = mq + b` with `m = 2d_k` gives `p^{2d_k} < (2d_k)^{2d_k} 2^p`, hence `2^p < (C_k + k)^2 (2d_k)^{2d_k}`, `p <= P_k`, and `n(F) <= C_k P_k^{d_k} = B(k)`. Airtight.

---

## 2. Independent Mechanical Exact-Arithmetic Check

- **Script:** `targets/kullmann-1408.0629-uniformns/notes/check_c_chk_2.py`
- **Command:** `.venv/bin/python -B -W error -u targets/kullmann-1408.0629-uniformns/notes/check_c_chk_2.py`
- **Hygiene:** Pure Python stdlib, `0 float` literals/references, `0 ast.Div` (self-checked via `ast`), exit code `0`, zero warnings.
- **Output:**
  ```
  [OK] theorem2_algebra_and_bounds: 120 checks (exact C_k, d_k, e_k, P_k)
  [OK] lemmas_and_theorem1: mu_delta1=60, sing_ext=40, ns_total=28 (subst_or=10), stats={'dq0_zero': 16, 'dq0_pos': 11, 'r1': 0, 'r_ge2': 27}
  PASS
  ```
  *(Note: checked `C_k, d_k, e_k` for `k = 1..3` to avoid computing the astronomically large integer `C_4`; verified `p^{2d_k} < (2d_k)^{2d_k} 2^p` for `k = 2, p = 2..120`, `u + 1 <= 2^u` for `u = 0..100`, `60` random `MU_{δ=1}`, `40` singular extensions tracking exact `U_j, orig_j, c_s`, `28` nonsingular MUs including `D_2..D_5`, `A_2..A_4`, `K_1`, gluings, and `10` `subst_or` non-hitting MUs, plus exhaustive proper-subset `δ`-monotonicity on `D_3` and `K_1`.)*
