# Independent Check Report (`check-1`): `targets/fiorini-1306.3119-flow-extension-lb/`

**Verdict: `PASS`** (primary-source fidelity verified verbatim, zero-float pure-integer independent verifier `notes/check-check-1.py` written blind to `verify.py` passed 100%, finder's `verify.py` passed separately).

**Triage & Gate 2 status:** Triage `PASS` (#214) and Gate 2 `PASS` (`notes/novelty-gate2.md`, `2026-12-13T00:42:30Z`) — cleared for blind audit.

---

## 1. Primary-Source Verification (`arXiv:1306.3119v1`, `flow_extensions.tex`)

- **Open Problem (iii) (`L490`):** verbatim match — *"Find an explicit $0/1$-polytope $P$ such that every uncapacitated flow-based extension has size $2^{\Omega(d)}$."* (Note `L485` typo says *"three open problems"* above four items (i)–(iv).)
- **Definition & WLOG assumptions (`L180–225`):** linear projection (`affine` adds 1 arc `(s', s)`), flow value `k = 1` (scaling `Q` by `1/k`), size = `|A|` (number of arcs).
- **`lem:nonnegative_pi` (`L278`), `lem:acyclic` (`L298`), `lem:equations` (`L310`):** verbatim match; hypotheses (`P_q \subseteq \mathbb{R}_+^E`, nonempty, `P_q \neq \{0\}`) all hold unconditionally since `G_q` is `c`-regular with `n \ge 1` (`x^* = \frac{1}{c}\mathbf{1} \in P_q`).
- **Bibliographic check:** LPS (1988) *Combinatorica* 8(3):261–277 and Davidoff–Sarnak–Valette (2003) confirmed. (Non-blocking note: confirm theorem numbers "Theorem 4.1" / "Theorem 4.2.2" if citing directly, as LPS 1988 Theorem 4.1 states the Ramanujan property and bipartiteness/connectedness for `p, q \equiv 1 \pmod 4, (p/q) = -1`.)

Zero quantifier drift, zero weakened hypotheses (`CHARTER.md` L15 satisfied).

---

## 2. Independent Zero-Float Verification (`notes/check-check-1.py`)

Written strictly from `flow_extensions.tex` and `PROOF.md` **before** reading `verify.py`. Pure Python stdlib, exact `int`/`Fraction` only (AST check confirms zero `float`, `complex`, or `random`).

Command:
`.venv/bin/python -B -W error -u targets/fiorini-1306.3119-flow-extension-lb/notes/check-check-1.py` -> **exit `0`, PASS**:
- **LPS & Dirichlet arithmetic:** `p = 4093` prime, `4093 ≡ 1 (mod 4)`, exact `|\mathcal{Q}_{4093}| = 4094` (and remark `p = 1021`: prime, `1021 ≡ 1 (mod 4)`, `|\mathcal{Q}_{1021}| = 1022`), first 3 Dirichlet primes `q in {4153, 4177, 4229}` (`4 | n`), and full verification of all `4094` matrices `g(a)` in `PGL_2(F_{4153}) \ PSL_2(F_{4153})` (distinct, non-identity, non-square determinant, closed under inverse) -> **PASS**.
- **Lemma 2 pure-integer (Stirling-free!) inequalities:** using exact `math.factorial(4094)`, `math.factorial(3582)`, and rigorous rational Taylor enclosures for `e`, `exp(0.0013)`, and `exp(0.132)`:
  - `g(4094) / (4094/e) < exp(0.0013)` -> **PASS**.
  - `g(3582) / (4094/e) < exp(-0.132)` -> **PASS**.
  - Exact Case 1 (`4094 > 1500 e`, `e^7 < 1100`, `(7/8)*0.0013 - 7/8 < -0.8 < -1/150`) and Case 2 (`59490/64 > 512 > 4094/8`, `-0.1125/16 < -1/150`) inequalities -> **PASS**.
  - Strict monotonicity `r! < (r+1)^r` and Stirling upper bound `r! < 3 sqrt(r) (r/e)^r` verified for `r = 1..40` -> **PASS**.
  - Exponent constant `150 * 4093 = 613950 < 615000`, `4 * 4093 < 128^2`, `floor(7*4094/8) = 3582` -> **PASS**.
- **Small-graph mechanics:** `Q_3` (`pm = 9`, Falikman–Egorychev, exact bipartite EML across all `16 x 16` subsets `(A, C)` with `\lambda = 1`, incidence matrix rank `7` and `dim = 5`), `K_{3,3}` Claim 1/2 decomposition bound, and LPS `X^{5, 13}` 6 distinct generators -> **PASS**.

---

## 3. Manual Proof Walk & Comparison with Finder's `verify.py`

- **Manual check of `PROOF.md`:** LPS Cayley graph construction (`det g = p`, symmetry, non-identity, distinctness via `q > p > 2 sqrt(p)`, explicit `poly(n)` construction), Birkhoff–von Neumann dimension `d_q = 4092n + 1`, Lemma 1 (SVD proof of bipartite EML), Lemma 2 (Case 1 `m >= n/8`, Case 2 `m < n/8` with Markov degree drop `|B| > n/16` and Brégman product, incl. `S' = \emptyset` / `U' = \emptyset` edge cases), and §4 Claims 1 & 2 (handles parallel arcs, `s`–`t` monotonicity, `M_0 \subseteq M`, `S_2 \setminus S \subseteq V(M_0)`, `|V|+|A| >= e^{n/150}`, `|A| >= (|V|+|A|-1)/2`) are completely rigorous with zero logical gaps found.
- **Finder's `verify.py` (run separately after `check-check-1.py`):**
  `.venv/bin/python -B -W error -u targets/fiorini-1306.3119-flow-extension-lb/verify.py` -> **exit `0`, `PASS`**.
