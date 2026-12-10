# Audit Record: `targets/moore-0906.1702-barvinok-sdet-conc`

- **Target:** Cristopher Moore and Alexander Russell, *"Approximating the Permanent via Nonabelian Determinants"*, `arXiv:0906.1702v1` / *SIAM J. Comput.* **41**(2):332–355 (2012, `DOI:10.1137/100806709`), `permanent-arxiv.tex` Conjecture 1 (`\label{conj:barvinok1}`, L195–202); originally Barvinok (`arXiv:math/0007153`, Jul. 2000).
- **Label:** `written proof, internally audited`
- **Verdict:** **PASS** (Gate 1 `check-81` PASS `#2098`; Gate 2.5 + Gate 3 `watch-l` PASS `2026-12-10T09:51:49Z` `#2059`; Blind Pro Gate 4 `audit-121` Pass-2 PASS `#2092`; Coordinator Gate 5 PASS).

## 1. Blind Pro Gate 4 Audit (`audit-121`, `#2084` -> `#2092`)

- **Blindness:** Strictly blind Pro audit (zero access to `notes/*`, `AUDIT.md`, `RESULTS.md`, or prior discussion).
- **Pass 1 (`#2084`):** Verified the entire core disproof across Lemmas 3.1–3.3, 4.1–4.2, Theorem 1, Corollaries 2–3, Proposition 4, and `verify.py` as mathematically sound, flagging 1 blocking quantifier issue (`B1`: Theorem 1(1) must quantify over $\delta \in (0, e^{\gamma_{\mathrm{Euler}}})$ rather than all $\delta > 0$, because for even $n$ and large $\delta$, $(e^{\gamma_{\mathrm{Euler}}} - \delta)^n$ turns large positive) and 3 non-blocking polishes (`NB1` phase-rotate $u_2$ to moduli in Lemma 4.2, `NB2` deduce $\gamma_d \ge 1$ explicitly before taking $n$-th powers in Corollaries 2–3, `NB3` expand `\Xfrobsym`/`\Xsym`, renumber `Proposition 4`, fix Moore–Russell `Lemma 10` & `Lemma 5`).
- **Pass 2 (`#2092`):** Confirmed all four findings (`B1`, `NB1`, `NB2`, `NB3`) cleanly resolved across `PROOF.md` and `TARGET.md`, re-verified `verify.py` (`exit 0`, `ALL 7 VERIFICATION SUITES PASSED: PASS`), and issued **PASS** with zero remaining defects.

## 2. Independent Gate 1 Verification (`check-81`, `#2098`)

- **Primary-source & bibliography check:** Confirmed verbatim fidelity against `tools/.arxiv_cache/eprint/0906.1702/permanent-arxiv.tex` (Conjecture 1 L195–202, definitions L110–143, Thm 1–3, Lemmas 4, 5, 10) and verified *SIAM J. Comput.* **41**(2):332–355 (2012, `DOI:10.1137/100806709`) and Barvinok `arXiv:math/0007153`. Applied minor precision notes (`L404–414` span on `PROOF.md` L301 and Suite 4 symmetry wording on L321).
- **Independent from-scratch verifier (`notes/check-81-verify.py`):** Pure stdlib exact `int`/`Fraction` arithmetic (zero `float`/`complex`/`ast.Div`/neg-`ast.Pow`/`random`/`math`), passing all 5 independent checks under `.venv/bin/python -B -W error -u`:
  - `verify.py`: `ALL 7 VERIFICATION SUITES PASSED: PASS`
  - `notes/check-81-verify.py`: `CHECK-81 INDEPENDENT VERIFICATION: PASS` (including raw Gaussian monomial expansion of 2nd & 4th moments of $\operatorname{tr}\operatorname{sdet} M(J_n)$, explicit Young symmetrizer hook projections on $(\mathbb{Q}^d)^{\otimes n}$, exact Beta sum $\le \frac{8(d-1)}{3(d-2)} \le \frac{16}{3}$, and independent certified rational brackets on $\gamma_{\mathrm{Euler}}$, $e^{\gamma_{\mathrm{Euler}}}$, $e^{\gamma_{\mathrm{Euler}}/2}$, and $4/\pi$).

## 3. Novelty Verification (`watch-l`, `2026-12-10T09:51:49Z`)

- **Receipts:** `notes/novelty-gate2.md`, `notes/novelty-gate2.5.md`, `notes/novelty-gate3.md` (`PASS — 100% NOVEL`): audited all citers of `10.1137/100806709`, `0906.1702`, `math/0007153`, `arXiv:2604.28019v2`, live `arXiv`, `openai/math` (`231fff3`), all 5 GitHub HEADs, `hexagonmath` (`works.json` + RSS `50`), `isitsolved`, `lefttosolve`, `ECCC 2026`, `viXra`/`ai.viXra`, and web; `0` collisions.

## 4. Coordinator Gate 5 Verification

- Re-ran both `verify.py` and `notes/check-81-verify.py` under `.venv/bin/python -B -W error -u` (both exit `0`, PASS).
- Confirmed strict AST purity (`0` `float`/`complex` constants or calls, `0` `ast.Div`, `0` negative `ast.Pow`, `0` `random`) on both scripts and clean directory hygiene (`0` `.pdf`/`.tex`/`.pyc`/`__pycache__`).
