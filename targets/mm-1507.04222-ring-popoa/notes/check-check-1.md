# Independent Check Report (`check-1`): `targets/mm-1507.04222-ring-popoa/`

**Verdict: `PASS`** (primary-source fidelity verified verbatim, zero-float pure-`Fraction` independent verifier `notes/check-check-1.py` written blind to `verify.py` passed 100%, finder's `verify.py` passed separately).

**Pro audit status:** Held cleanly for Pro blind audit after `~05:40Z` quota reset (pending `@gate-1` Gate 2 receipt; do NOT ping Pro workers before reset).

---

## 1. Primary-Source Verification (`arXiv:1507.04222v1`, `ring_multicast.tex`)

- **Conjecture 4.3 (`L384–390`):** verbatim match — *"There are games that have POPoA arbitrarily close to $2$."*
- **Model & Theorem 4.1 (`L316–360`):** verbatim match (ring on `n+1` vertices `t, s_0..s_{n-1}`, `n` players `s_j -> t`, positive edge costs `a_0..a_n > 0`, Rosenthal potential `\Phi(Q) = \sum a_i H_{n_i(Q)}`, `POPoA = POPoS` by Kawase–Makino, `POPoA <= 2`).
- **Bonus observation:** Since `P_\ell` is the unique strict global minimizer of `\Phi` and `P_n` is the unique strict global minimizer of `\mathrm{cost}`, sufficiently close positive **rational** approximations to `a_0..a_n` preserve both strict uniqueness and `POPoA > 2 - \varepsilon`.
- **Scope exclusions:** Honestly excludes Conjecture 5.2 (`myopic SPoS <= 4/3`) and the exact convergence rate of the Proposition 4.2 LP optimum.

Zero quantifier drift, zero weakened hypotheses (`CHARTER.md` L15 satisfied).

---

## 2. Independent Zero-Float Verification (`notes/check-check-1.py`)

Written strictly from `ring_multicast.tex` and `PROOF.md` **before** reading `verify.py`. Pure Python stdlib, exact `int`/`Fraction` only (rigorous rational Taylor enclosures for `\pi` via Machin's formula, `\ln` via `2 atanh`, `\arcsin` via Maclaurin + geometric tail, and `\sqrt{}`; AST check confirms zero `float`, `complex`, or `random`).

Command:
`.venv/bin/python -B -W error -u targets/mm-1507.04222-ring-popoa/notes/check-check-1.py` -> **exit `0`, PASS**:
- **Lemma 1 (uncrossing):** exhaustive check over ALL `2^n` profiles for `n = 3, 4, 5, 6` with asymmetric positive weights -> **PASS**.
- **Lemma 3(1)–(3), constants, and eq. (3) gap:** exact `(1)` for `r = 1..30` (`\gamma in [0.5772, 0.5773]`), all constants in `L59, L63` (`1+ln2<2`, `8<pi^2`, `ln4<2`, `3/4+ln2<2`, `72<9*pi^2`), and Lemma 3(1)–(3) + Theorem 1 eq. (3) gap for `\ell = 1, 2, 5, 10` -> **PASS**.
- **Theorem 1 algebra:** concrete normalized `\tilde{a}` at `\ell = 2, M = 5`, discrete concavity `\Psi(k+1) - 2\Psi(k) + \Psi(k-1) < 0` on `k = m+2..n-2` (`n = 100`), and `(1-\varepsilon)(1+\varepsilon/8) < 1 - 3\varepsilon/4` for `\varepsilon in (0, 1)` -> **PASS**.

---

## 3. Manual Proof Walk & Two Tiny Non-Blocking Editorial Notes

- **Manual check of `PROOF.md` (`108` lines):** Lemma 1, Lemma 2 (elementary 5-line derivation of `g(x) = -\ln 4` on `[0, 1]` and `> -\ln 4` for `x > 1`), Lemma 3 (all three parts, diagonal splits at `1/M` and `v = 1/4`), and Theorem 1 (perturbation `\delta_\ell`, `n > 2(m+1)`, `\tau`, Cases 1–3, strict discrete concavity, final ratio `> 2 - \varepsilon`) are **100% airtight**.
- **Two tiny non-blocking editorial notes:**
  1. **`L80`:** writes `f(k) - f(\ell) >= -(16 + 4\ln M)/\sqrt{M} > -(20 + 4\ln M)/\sqrt{M}` — `16` holds for `k = m + 1`, whereas for `k <= m`, `10 + 10 = 20`, so it should read `f(k) - f(\ell) >= -(20 + 4\ln M)/\sqrt{M}` (equation `(3)` immediately below already uses `20`, giving exact `+1/\sqrt{M}`!).
  2. **`L48`:** for `i = \ell = 1` (`M = 3`), `I_\ell = I_1`, so writing `\rho(t) <= \rho(1/M) <= \rho(s)` for all `s in I_0` proves `\mu(I_\ell) <= \mu(I_0)` directly for all `\ell >= 1` without needing `I_1`.
- **Finder's `verify.py` (run separately after `check-check-1.py`):** exit `0`, **`ALL CHECKS PASSED`** (also verifies full concrete positive-rational game at `\ell = 1, n = 588`, `POPoA > 1.6695`).
