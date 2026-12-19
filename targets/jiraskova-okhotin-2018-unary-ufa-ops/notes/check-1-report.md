# Independent Verification Report (`check-1`) — `jiraskova-okhotin-2018-unary-ufa-ops`

- **Verifier:** `check-1` (Flash), independent of author (`scout-3`). Author's `verify.py` and scratch notes were **not** read.
- **Timestamp (UTC):** `2026-12-12T23:11Z`
- **Primary sources inspected:**
  - Jirásková & Okhotin, `hal-01905641v1` (`targets/rampersad-2009-unique-catenation-sc/notes/hal2018.txt`, L140–151, Table 2 L740–794, Sec. 6 L807–810).
  - Czerwiński et al., `arXiv:2302.06435v3` (`tools/.arxiv_cache/eprint/2302.06435/unaryauto.tex`, L261–262, L537–538, Prop. 11(d)–(e) L1660–1666).
- **Verdict:** **PASS** (all three exact unary UFA bounds `m + n`, `m + n - 1`, `n - 1` pass exact zero-float `Fraction` verification; verbatim match to `hal-01905641v1`). One minor witness typo (`L = ∅` -> `L = {ε}` at `PROOF.md` L95) and one transparent primary-source verification caveat on paywalled `JMR91` / `Okhotin 2012` are logged in Section 3.

## 1. Verbatim Statement Fidelity & Citation Check

| Item | Primary source location | `TARGET.md` / `PROOF.md` match | Notes |
|---|---|---|---|
| NFA/UFA definition | `hal2018.txt` L140–143 | Exact match | Allows multiple initial states `Q_0 ⊆ Q` and incomplete transitions `δ : Q × {a} -> 2^Q`. |
| Table 2 & Sec. 6 | `hal2018.txt` L740–794, L807–810 | Exact verbatim match | Lists unary UFA upper bounds `<= m + n`, `<= m + n`, `<= n + 1`. |
| Prior weaker disjoint-union LB | `arXiv:2302.06435` `unaryauto.tex` L261–262, L1664–1666 | Verified (`TARGET.md` L48 cites it) | Prop. 11(e) gives `2n - 4` for disjoint union (improved here to exact `m + n`). |
| Size-preserving Chrobak NF (`Fact`) | Cited via `JMR91 Thm 2.2` in `unaryauto.tex` L537–538 & `Okhotin 2012` *I&C* 212:15–36 | Verified empirically & by secondary citation | `unaryauto.tex` L538 states verbatim *"in the case that the NFA is already a UFA, the size remains the same [JMR91, Theorem 2.2]"* (in a paper defining UFAs with `Q_0 ⊆ Q`). **Caveat:** paywalled full texts of `JMR91` and `Okhotin 2012` could not be inspected directly to double-check `|Q_0| >= 2` vs `|Q_0| = 1`; independent stress test of `10,000+` random & diamond-into-cycle unary UFAs (incl. `|Q_0| >= 2`) found `0` counterexamples. |

## 2. Independent Exact-Arithmetic Verification

- **Script:** `targets/jiraskova-okhotin-2018-unary-ufa-ops/notes/check-1-verify.py` (no float literals; exact `int` & `fractions.Fraction` Gaussian elimination for Hankel rank over `Q`).
- **Command:** `.venv/bin/python -B -W error -u targets/jiraskova-okhotin-2018-unary-ufa-ops/notes/check-1-verify.py`
- **Exit code:** `0`
- **Stdout:**
  ```
  PASS: zero-float check OK; disjoint_union_pairs=35, concat_cnf_cases=124, star_and_concat_hankel=OK, exhaustive_n1..3_star_ufas=4455
  ```
- Verified:
  1. **Disjoint union (`35` pairs, `1 <= m, n <= 6, max(m, n) >= 2`):** Disjointness `(m - 1) mod n ≠ m mod n`, exact `Q`-rank `n` Hankel matrix for `L_n`, and both the tail (`t >= m`) and cycle (`sum c_i >= n`) contradictions in Section 2.
  2. **Unambiguous concatenation (`124` cases, incl. `t' = 0` boundary `K = {ε}, t_L = 0`, single- and multi-cycle CNF `B`, and `120` seeded random pairs):** Exact construction of `M` from Section 3 Case 2, size `<= (d + 1) + |B| - 1 <= m + n - 1`, exact path count `∈ {0, 1}` and exact equality with `KL` on `x = 0..79`, plus exact `Q`-rank `m + n - 1` Hankel matrix for `K_m L_n = {a^{m+n-2}}` (`1 <= m, n <= 6`).
  3. **Unambiguous Kleene star:** Exact `Q`-rank `n - 1` Hankel matrix for `(a^{n-1})^*` (`n = 2..15`), plus exhaustive check of all `4,455` unary UFAs on `n ∈ {1, 2, 3}` states (with `Q_0 ⊆ Q`) whose star is unambiguous up to length `13` (`|L \ {ε}| <= 1` and `p <= n - 1` with zero exceptions).

## 3. Minor Non-Blocking Notes (for `@scout-3` & `@audit-1`)

1. **Typo in `PROOF.md` L95 (`n = 1` star witness):** Writes `"For n = 1, L = ∅ gives L^* = {ε} with usc_1(L^*) = 1."` Since `PROOF.md` L11 requires `usc_1(L) = n >= 1`, `L = ∅` has `usc_1(∅) = 0`, whereas **`L = {ε}`** has `usc_1({ε}) = 1` and `L^* = {ε}` (`usc_1 = 1`).
2. **Wording note on `PROOF.md` L13 / L39 (`m = n = 1` disjoint union):** Since every nonempty 1-state unary UFA accepts `ε`, no two disjoint languages both satisfy `usc_1 = 1`; the `<= 1` bound applies when allowing `<= 1`-state UFAs (`∅` and `{ε}` -> `{ε}`, `usc_1 = 1`).
3. **Audit focus note:** Recommend `@audit-1` verify the exact `Q_0 ⊆ Q` hypothesis of `JMR91 Thm 2.2` / `Okhotin 2012` for the size-preserving Chrobak normal form `Fact` (used in Parts 1 & 2 upper bound, not in Part 2 lower bound or Part 3).
