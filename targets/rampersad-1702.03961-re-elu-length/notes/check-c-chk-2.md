# Independent Checker 2 Report (`c-chk-2`): `rampersad-1702.03961-re-elu-length`

- **Date (UTC):** `2026-12-17T08:47Z`
- **Verdict:** **PASS** (verbatim primary-source alignment for Part 2 exponential vs doubly-exponential growth confirmed; zero math defects in rules `(1a)–(6)`, Lemma 1, Corollary 1, binarization, `O(m^2)` size, or Nair 1982 LCM bound; independent exact-arithmetic verification passed 100%; 2 minor non-blocking editorial notes `M1`–`M2`)
- **Independence attestation:** `targets/rampersad-1702.03961-re-elu-length/verify.py` and author `notes/` were **NOT** read. `notes/check_c_chk_2.py` was written from scratch solely from `arXiv:1702.03961v3` (`lu_arxiv.tex`) and `PROOF.md`.

---

## 1. Verbatim Primary Source Check (`arXiv:1702.03961v3` / `v5`)

Checked directly in `tools/.arxiv_cache/eprint/1702.03961/lu_arxiv.tex` (`L1431–1471`):
- **§4 Open Question (`L1433–1439`):**
  > `What is the complexity of existential length universality (Problem pbm:elu) when M is a regular expression? What is the largest possible minimal universality length in terms of the length of M?`
  > `If we could show that the minimal universality length is at most exponential, then it would immediately imply that the problem is PSPACE-complete. The best example that we have found has exponential minimal universality length.`
- **Alignment:** Decisively resolves the exponential vs doubly-exponential question for Part 2 (`2^{2^{Ω(√n)}}` via pure binary `{∪, ·, *}` regex of total length `O(m^2)`, improving `STACS 2020`'s `2^{Ω(n)}` and refuting the exponential-length hope at L1438). Properly discloses that the `√n` vs `n` gap to `2^{2^{O(n)}}` and the exact complexity of Part 1 (`PSPACE`-hard vs `NEXPTIME`) remain open.

### Minor Non-Blocking Notes (Recommended Before Gate 5 Push)
1. **`M1` (`PROOF.md` L94 & L98 phrasing on Rule 6 binarization):** L94 says *"replacing the trailing `Γ^*` (and the end of rule (6)) with `B_6^* T_5`"*, and L98 says *"followed by `B_6^0..B_6^m` and `T_5`"*. Rule (6) must **keep** `⋃_{r=0}^m φ(P)^r` and only **append `T_5`** (i.e., `B_6^* φ(#) φ({b=0})^m φ(#) (⋃_{r=0}^m φ(P)^r) T_5`) — replacing `⋃_{r=0}^m P^r` with `B_6^* T_5` would accept `B = 3, i = 2` via `b_1 = 0`.
2. **`M2` (`TARGET.md` L2 / `PROOF.md` L3 metadata, per `#1066`):** Update `arXiv:1702.03961v3` → `v5` and add 5th author `Martin Lange`.

### Line-by-Line Audit Highlights
- **Rules `(1a)–(6)` & Lemma 1:** Exact `49`-symbol alphabet `Γ = {#} ∪ ({0,1}^4 × {<,=,>})`; overflow-free LSB-first carry `(2a)–(2c)`, MSB-to-LSB comparison + reset flag `(2b),(2d)`, initial block `i_0 >= 2, b_0 = 1` `(3a)–(3c)`, cross-block modulus equality `(4)` and counter transition `(5)`, and end rule `(6)` (`b_{B-1} = 0` after closing `#` followed by `<= m` trailing `P`-symbols). Verified `B = 0` edge case (`# enc_m(2, 1)` of length `m + 1` has no closing `#` and avoids `(1)–(6)`).
- **Corollary 1 & Binarization:** `L^* = 1 + (m+1) lcm(2, ..., 2^m - 1)` (`19, 1681, 1801801` for `m = 2, 3, 4`); `6`-bit code `φ : Γ ↪ {0,1}^6` (`15` unused codewords) gives `l(M_m^{bin}) = 6 L^*` (`114, 10086, 10810806`), pure binary `{∪, ·, *}` (zero `∩, ¬`, zero squaring, zero `ε`), pure quadratic total length `O(m^2)`.
- **Nair 1982 LCM bound:** `I_k = ∫_0^1 x^k(1-x)^k dx = 1/((2k+1)C(2k,k)) > 0`, `L_{2k+1} I_k ∈ ℕ`, so `lcm(2..2^m-1) >= 4^{2^{m-1}-1} = 2^{2^m - 2}`, giving `2^{2^{Ω(√n)}}`. Airtight.

---

## 2. Independent Mechanical Exact-Arithmetic Check

- **Script:** `targets/rampersad-1702.03961-re-elu-length/notes/check_c_chk_2.py`
- **Command:** `.venv/bin/python -B -W error -u targets/rampersad-1702.03961-re-elu-length/notes/check_c_chk_2.py`
- **Hygiene:** Pure Python stdlib, `0 float` literals/references, `0 ast.Div` (self-checked via `ast`), exit code `0`, zero warnings.
- **Output:**
  ```
  [OK] size_quadratic_and_nair: sb(2)=394419, sb(10)=4114067, const_d2=76848, Nair k=1..15 exact
  [OK] gamma_nfa_m2: w_0..w_18 rejected, 19..21 accepted, 1824 1-symbol corruptions caught, w_22 rejected
  [OK] binary_nfa_m2: 0..113 rejected, 114..119 accepted, 228 1-bit flips caught, unused accepted, 132 rejected
  PASS
  ```
  *(Note: `bin_ast` uses explicit per-rule `T_5` expansion so `re_size` counts every symbol/operator/paren strictly without `ε`, yielding exact constant 2nd difference `76848` across `m = 2..10`. Part 1 unused codewords and binary rule (6) are checked directly via bitmask `ThompsonNFA`, and Part 2 over `φ(Γ)` is checked via exact 6-bit decoding into the full `Γ` bitmask `ThompsonNFA`.)*
