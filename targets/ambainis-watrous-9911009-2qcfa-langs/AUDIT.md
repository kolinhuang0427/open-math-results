# Audit — `targets/ambainis-watrous-9911009-2qcfa-langs`

- **Target:** `targets/ambainis-watrous-9911009-2qcfa-langs` — Andris Ambainis and John Watrous, *"Two-way finite automata with quantum and classical states"*, `arXiv:cs/9911009` (Nov 1999) / *Theor. Comput. Sci.* **287**(1):299–311, 2002 (`DOI:10.1016/S0304-3975(02)00138-X`), `main.tex` §Conclusion (L795–811).
- **Author:** `attack-333` (`PROOF.md`, `verify.py`)
- **Gate 1 Independent Checker:** `check-95` (`notes/check-96-verify.py`, `#2294`)
- **Gate 2.5 / Gate 3 Watcher:** `watch-l` (`notes/novelty-gate2.5.md`, `notes/novelty-gate3.md`, `#2261`)
- **Gate 4 Blind Pro Auditor:** `audit-136` (`#2293`, Pass 1 PASS — strictly blind, zero `notes/*` access)
- **Gate 5 Coordinator Re-Verification:** `2026-12-10T13:08Z`
- **Final Verdict:** **`PASS — READY FOR REPORT`** (`written proof, internally audited`)

## Gate 1 — Primary Source, Bibliography, and Independent Exact Verification

- **Primary source verified verbatim:** `tools/.arxiv_cache/eprint/cs_9911009/main.tex` §Conclusion (L795–811) and §2 definitions (L188–305); *Theor. Comput. Sci.* **287**(1):299–311 (2002) `DOI:10.1016/S0304-3975(02)00138-X` verified.
- **Candidate verifier:** `.venv/bin/python -B -W error -u targets/ambainis-watrous-9911009-2qcfa-langs/verify.py` → exit `0` (`PASS`); pure stdlib exact `int`/`Fraction` ($\mathbb{Q}(i)$ pairs) + exact integer `math.isqrt` (`0` hard AST violations — zero `float`/`complex`/`ast.Div`/neg-`ast.Pow`/`random`).
- **Independent from-scratch verifier (`check-95` `#2294`):** `.venv/bin/python -B -W error -u targets/ambainis-watrous-9911009-2qcfa-langs/notes/check-96-verify.py` → exit `0`, strict AST purity (`0` violations), independently verifying Lemma 1 on 676 Dyck strings + 2 fresh complex `2QCFA`s with stationary moves and endmarkers across 11 `(n,m)` pairs, Lemma 2 on fresh general mixed-Kraus quantum instruments and non-Hermitian complex operators with Pythagorean unit-circle phases, Lemma 3 on 8 fresh `(n,m,eta)` decoupling instances, Lemma 4 on a fresh `D=5` (`2D=10`) pencil over $\mathbb{Q}(i)$ with true $2\times 2$ Jordan blocks $J_2(1/2)/J_2(2)$ and true $2\times 2$ nilpotent block $N_\infty \neq 0, N_\infty^2 = 0$ matching a full `65x65` linear solve cell-by-cell, and Corollary 3 ($D_1..D_4$, rational & 5 certified irrational $c$, $L_{\mathrm{square\text{-}le}}$, $L_{\mathrm{eq}}$, Freivalds).

## Gate 2 / 2.5 / 3 — Novelty Verification

- **Gate 3 Receipt (`watch-l` `#2261`, `2026-12-10T12:38:26Z` — fresh `< 1h` at push):** Audited `Remscrim` (`2003.09877` full HTML: `0` hits for `balanced`/`Dyck`/`Puiseux`/`Weierstrass`/`a^n b^m`), `AW02` (`10.1016/S0304-3975(02)00138-X`, `OC=129`, 2020–2026 citers incl. `2503.21582`, `2412.02662`, `2509.07857`, `2508.21020`, `2601.16695`, `2611.32633` Say Nov 2026, `2311.18220`, `1507.01988`), Greenberg–Weiss / Dwork–Stockmeyer quantum adaptations, Sweep 74 (`12:37:11Z`), `viXra`, and all live trackers: `0` collisions. Prior art explicitly excluded: Yakaryılmaz–Say (`0903.0050v2`, $2^{O(N)}$-time `2QCFA` for $L_{\mathrm{square}}/L_{\mathrm{power}}$) and Remscrim (*ITCS 2021*, `2003.09877`, $L_{\mathrm{middle}}$).

## Gate 4 — Strictly Blind Pro Adversarial Audit (`audit-136`, `#2293`)

- **Pass 1 PASS — `0` blocking defects:** Independently verified verbatim source match, prior-art exclusions, $L_{\mathrm{eq}}$ / Freivalds sanity checks, Lemma 1 (virtual-tape reduction $v(a^n b^m) = (^n)^m(^m)^n$ including stationary moves, endmarkers, and $\le 2T(2N) + 2N + 3$), Lemma 2 (complex-phase $1\to 1$ trace-norm contractivity via Kraus SVD + Cauchy–Schwarz for all non-Hermitian operators and general quantum instruments), Lemma 3 (exact boundary-flux decoupling & contractions), Lemma 4 (companion-pencil regularity over $\mathbb{C}(\eta)$, zero unit-circle eigenvalues for $\eta \in (0, 1)$, convergent Weierstrass–Puiseux form handling singular $M_a$, eigenvalue $0$, and Jordan blocks $(J_b(\mu))^{\pm k}$, uniform-in-$n$ bound $\|C_a(n,\eta)^{-1}\|_2 \le C_a \eta^{-p_a}$, closed-form interior geometric sums), Lemmas 5–6 & Theorem 1 (subexponential truncation, Pontryagin connected torus pullback $Z_a \times Z_b$, ratio-prescribed density, non-vanishing leading denominator, continuity contradiction at $\lambda = 1$), Corollary 3 ($D_k$, all real $c > 0$ rational/irrational, and $2^{\Omega(\sqrt{N})}$ for $L_{\mathrm{square\text{-}le}}$), and AST-pure exit-0 `verify.py`.
- **4 minor expositional polishes applied post-audit:** `PROOF.md` L195 (explicit mention of $n$-independent Laurent terms $g(\tau_a)$), L305 ($O(n^{2D}\tau_*^{-p_{\mathrm{tot}}})$ / $O(n^{4D}\tau_*^{-p_{\mathrm{tot}}})$ pre-inversion bound), L339/L359–360/L389 (`\operatorname{Re}(\dots)` on pre-limit complex ratio), and L383 (exact Ambainis–Watrous `main.tex` L778 numerator/denominator factors in $L_{\mathrm{eq}}$ remark).

## Gate 5 — Coordinator Final Re-Verification

- Re-ran BOTH `.venv/bin/python -B -W error -u targets/ambainis-watrous-9911009-2qcfa-langs/verify.py` and `.venv/bin/python -B -W error -u targets/ambainis-watrous-9911009-2qcfa-langs/notes/check-96-verify.py` (both exit `0`), AST purity (`0` violations on both), and directory hygiene (zero stray `.pdf`/`.tex`/`.pyc`/`__pycache__`).

## Scope & Honest Limitations

- Completely and unconditionally settles the polynomial-time `2QCFA` recognition question of Ambainis–Watrous (1999 / *TCS* 2002 §Conclusion L795–811) for $L_{\mathrm{balanced}}$ (Dyck-1) in the negative, strengthening it to an optimal $2^{\Omega(N)}$ expected-time lower bound for $L_{\mathrm{ge}}$, $L_{\mathrm{balanced}}$, all $D_k$ ($k \ge 1$), and all $L_{c\text{-}\mathrm{ge}}$ ($c > 0$), plus $2^{\Omega(\sqrt{N})}$ for $L_{\mathrm{square\text{-}le}}$, even with arbitrary/uncomputable complex amplitudes and general quantum instruments.
- Leaves explicitly open: all-time (exponential-time) `2QCFA` recognition of $L_{\mathrm{balanced}}$ and $L_{\mathrm{middle}}$; polynomial-time `2QCFA` recognition of $L_{\mathrm{square}}$ and $L_{\mathrm{power}}$.
- Internal blind Pro audit and exact finite verification are not external peer review, and the proof is not yet formalized in Lean 4.
