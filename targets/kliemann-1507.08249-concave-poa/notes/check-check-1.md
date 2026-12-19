# Independent Check Report (`check-1`): `targets/kliemann-1507.08249-concave-poa/`

**Verdict: `PASS`** (primary-source fidelity verified verbatim, zero-float pure-`Fraction` independent verifier `notes/check-check-1.py` written blind to `verify.py` passed 100%, finder's `verify.py` passed separately).

**Triage & Gate 2 status:** Triage `PASS` (#241) and Gate 2 `PASS` (#245, `notes/novelty-gate2.md`) — cleared for blind audit.

---

## 1. Primary-Source Verification (`arXiv:1507.08249v2`, `next.tex`)

- **Open Problem 1 (`L479–488`):** verbatim match — splitting technique conjectured to yield `<= 2.5` (beating proved `3`) for general concave payoff graph coloring games.
- **Open Problem 4 (`L498–502`):** verbatim match — tightness `PoA(G, f, k) = \lambda(f, k)`.
- **Local parameter (`eq:anarchy-value`), splitting lemma (`eq:lower-fstar`, `L631–653`), prototype domination (`L883–886`), and `Theorem left` (`\ell < \lceil k/2 \rceil`):** verbatim match; note `eq:lower-fstar` permits arbitrary `\lambda_s \in \mathbb{R}_{\ge 0}`.
- **Scope disclosures:** `TARGET.md` honestly excludes the `(1, 1, 1/4, 1/4)` weight form and Open Problems 2, 3, 4 (beyond `f_\ell` with `\rho \in (1/2, 1)`), and 5.

Zero quantifier drift, zero weakened hypotheses (`CHARTER.md` L15 satisfied).

---

## 2. Independent Zero-Float Verification (`notes/check-check-1.py`)

Written strictly from `next.tex` and `PROOF.md` **before** reading `verify.py`. Pure Python stdlib, exact `int`/`Fraction` only (AST check confirms zero `float`, `complex`, or `random`).

Command:
`.venv/bin/python -B -W error -u targets/kliemann-1507.08249-concave-poa/notes/check-check-1.py` -> **exit `0`, PASS**:
- **Step 1 continuous `\Phi(x) >= 1`:** all `47` reduced rational `\rho \in (1/2, 1)` with denominator `3..17`, checking exact identities `\Phi(0)=\Phi(s_2)=\Phi(1/2)=\Phi(1)=1`, `\Phi(s_1) = 1 + (2\rho-1)(1-\rho) > 1`, `\sum w_i = 6\rho - 4\rho^2 = 9/4 - (2\rho - 3/2)^2 <= 9/4`, and `15` interior grid points -> **PASS**.
- **Theorem 1 exact discrete splitting (`[0, k]`):** all `2,352` pairs `(k, \ell)` with `k = 4..100`, `\lfloor k/2 \rfloor + 1 <= \ell <= k - 2` (`<= 8` nonzero weights, exact sum `6\rho - 4\rho^2 <= 9/4`, all `p in [k]` >= 1), plus even `k, \ell = k/2` (`k = 4..60`) -> **PASS**.
- **Corollary 1 (`[0, k-1]`):** all `1,521` pairs `(k, \ell)` with `k = 4..80` and `\lfloor K/2 \rfloor + 1 <= \ell <= K - 1`, plus all `1,559` pairs from the L102 inline note (`1 <= \ell <= \lfloor K/2 \rfloor`) and `\ell = K` -> **PASS**.
- **Theorem 2 Part 1 (`[0, k]`):** all `110` exact `K_{N, N}` pure Nash equilibrium instances (`b <= 12`, `m = 1..5`, constant payoff `\Psi(t) = (b^2 m + 2a - b)/(am)` across every `t in [k]`, exact `\Psi_0(x) = 1/\rho`, exact `PoA = (6\rho - 4\rho^2)/(1 + (2\rho-1)/(bm))`), plus `K_{6, 6}` (`36m/(16m+1) -> 9/4`, `m = 1..10`) -> **PASS**.
- **Theorem 2 Part 2 (`[0, k-1]`):** `K_{6, 6}` exact `PoA = 9/4` for `m = 1..10` plus strictly positive `f_\varepsilon` (`\varepsilon = 1/1000, 1/10^6`) -> **PASS**.

---

## 3. Manual Proof Walk & Comparison with Finder's `verify.py`

- **Manual check of `PROOF.md`:** Step 1 (breakpoint analysis on `[0, 1/2]`, all 4 endpoint evaluations), Step 2 (half-integer `u_i` exact affine interpolation on `[d_0, d_0 + 1]`), Corollary 1 (including all subcases of the L102 inline note for `\ell <= \lfloor K/2 \rfloor` and `\ell = K`), and Theorem 2 Parts 1–2 (`\Psi_0` constant `1/\rho`, exact `\pm 1/\ell` shift of `c_1, c_3`, exact `W_{OPT} = 2N^2`, `f_\varepsilon`) are completely rigorous with zero logical gaps found.
- **Finder's `verify.py` (run separately after `check-check-1.py`):**
  `.venv/bin/python -B -W error -u targets/kliemann-1507.08249-concave-poa/verify.py` -> **exit `0`, `PASS`**.
