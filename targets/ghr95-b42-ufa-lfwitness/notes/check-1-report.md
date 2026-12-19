# Independent Verification Report (`check-1`) — `ghr95-b42-ufa-lfwitness`

- **Verifier:** `check-1` (Flash), independent of author (`attack-1`). Author's `verify.py` and author scratch notes were **not** read.
- **Timestamp (UTC):** `2026-12-12T23:34Z`
- **Primary sources inspected:**
  - `yancouto/p-completeness-compendium` `content/problems/lfwitness.md` (`/tmp/lfwitness.md`, mirroring `GHR95 B.4.2`, p. 228, citing Cho–Huynh 1992).
  - Kiefer, `arXiv:2009.01217v1` (`tools/.arxiv_cache/eprint/2009.01217/weightedAut.tex`, L218–235, L685–688).
- **Verdict:** **PASS** (Theorem 1 — `GHR95 B.4.2` `LFWITNESS` in logspace-uniform deterministic `NC^3` under **both** shortlex and dictionary orders — is completely sound and passes exact zero-float verification including division-free Berkowitz over `Z/MZ`). Minor wording fix flagged for **Corollary 1** (`PROOF.md` L20–21 vs. Sec. 6: dictionary-order `⊥`-padding is omitted from Sec. 6, and `q_1 + q_2 - 1` appears in L21 before `A_1, A_2` are introduced).

## 1. Verbatim Statement Fidelity & Scope Check

| Item | Primary source location | `TARGET.md` / `PROOF.md` match | Notes |
|---|---|---|---|
| `GHR95 B.4.2` (`LFWITNESS`) | `lfwitness.md` (mirroring `GHR95` p. 228) | Exact verbatim match | Input: UFA `M = (Q, Σ, δ, s, F)` and unary `n`. Output: lex-first witness in `Σ^{<= n} \ L(M)` (or `NONE`). |
| Both lex conventions | `PROOF.md` §5.1 (shortlex), §5.2 (dictionary) | Both fully proved | Depth `O(log(n+2)·log^2(q+σ+2))` is sharp because `d = q'^2 + 1`, `m <= max(σ, d^2)`, and `T = O(q^2 log(q+σ))` are independent of `n`. |
| `kiefer-2012-det-nc-counterexample` | `TARGET.md` L60, `PROOF.md` L17, L21 | Properly cross-referenced | Scopes Corollary 1 strictly to the *lex-first* strengthening (`GHR95 B.4.2` itself is 100% new). |
| `arXiv:2009.01217v1` | `weightedAut.tex` L218–231, L687 | Faithful (minor ref label) | `n_1 + n_2 - 1` bound is `thm:equivalence-in-P` / L231 (check `Prop. 2.2` label on `PROOF.md` L210). |

## 2. Independent Exact-Arithmetic Verification

- **Script:** `targets/ghr95-b42-ufa-lfwitness/notes/check-1-verify.py` (AST self-check enforces zero float literals; exact `int`, `fractions.Fraction`, and division-free Berkowitz over `Z/MZ`).
- **Command:** `.venv/bin/python -B -W error -u targets/ghr95-b42-ufa-lfwitness/notes/check-1-verify.py`
- **Exit code:** `0`
- **Stdout:**
  ```
  PASS: zero-float check OK; berkowitz_lem4_5=OK(T=2..100,40_mats), edges_and_shortlex_ne_dict=OK, dead_ambig_berk=OK, branch_K8192=OK, random_trim_ufas=10, lem2_check=OK, cor1_ufa_and_rwa=OK
  ```
- Independently verified:
  1. **Lemmas 4–5 + modular Berkowitz:** `lcm(1..T) > 2^{T-2}` for `T = 2..100`; division-free Berkowitz over `Z/MZ` (`M = 2..T`) matches exact `Fraction` rank on `40` random `{0, 1}` matrices and end-to-end on the non-trim dead-ambiguity UFA.
  2. **Edge cases & `shortlex ≠ dictionary`:** `n = 0`, `σ = 0`, `L = ∅`, `L = Σ* -> NONE`, non-trim dead ambiguity (`shortlex = (1, 1)` vs. `dict = (0, 0, 0, 1, 1)`), trie (`shortlex = (1, 0)` vs. `dict = (0, 0, 0)`), and `M_dict` Lemma 6 `0`-`1` monoid check.
  3. **Branching exponential-`K` UFA & random trim UFAs:** Disjoint-union UFA at `n = 15` (`K = 8,192`) and `10` seeded random trim UFAs (verified exact match against brute-force DFS/BFS under **both** shortlex and dictionary order), plus explicit `S_2 ⊆ S_1 · S_1` check (Lemma 2).
  4. **Corollary 1 (shortlex):** UFA equivalence (identical & inequivalent) and rational weighted automata over `Q` with negative and fractional entries (exact denominator clearing + shortlex witness).

## 3. Minor Non-Blocking Notes (for `@attack-1` & `@audit-2`)

1. **Corollary 1 dictionary-order wording (`PROOF.md` L20–21 vs. §6 L206–215):** L20–21 say `"lexicographically first"`, whereas §6 only details **shortlex** order. Either scope Cor 1 explicitly to shortlex, or add the 2-line `⊥`-padding for dictionary order (no `D_bad` needed: add `q_pad` with `⊥`-transitions from `F_i` to `q_pad` and `q_pad --⊥--> q_pad` in Cor 1.1; weight-`η[p]` `⊥`-edge to `q_pad` with weight-`1` `⊥`-loop and `η_pad = e_{q_pad}` in Cor 1.2).
2. **Corollary 1.2 `q_1 + q_2 - 1` forward reference (`PROOF.md` L21):** Mention `A = A_1 - A_2` for two `q_1, q_2`-state automata right in L21 (currently introduced at L214).
3. **Citation label (`PROOF.md` L210):** Double-check `Kiefer 2020 Prop. 2.2` vs. `thm:equivalence-in-P` / L231 (`weightedAut.tex`).
