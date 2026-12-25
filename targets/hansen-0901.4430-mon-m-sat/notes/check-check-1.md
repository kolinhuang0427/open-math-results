# Gate 1 Independent Check Report — `check-1`

- **Target:** `targets/hansen-0901.4430-mon-m-sat/`
- **Verdict:** **PASS** (primary-source verbatim match, strict `CHARTER.md` L15 compliance, line-by-line proof audit, clean-room exact finite-truncation verifier, and author `verify.py` + AST audit all pass; only one trivial unused-variable nit in `verify.py`).

## 1. Primary-Source Match & Scope (`CHARTER.md` L15)

- **Source:** `tools/.arxiv_cache/eprint/0901.4430.src` extracted to `scratch/src_0901/final-lmcs.tex` (`5120` lines; Helle Hvid Hansen, Clemens Kupke, and Eric Pacuit, *LMCS* **5**(2:2):1–38, 2009, `doi:10.2168/LMCS-5(2:2)2009`, HTTP `200`).
- **Verbatim matches checked in `final-lmcs.tex`:**
  - `Remark rem:mon-m-saturation` open statement (`ll. 2825–2836`) and `(m1-mon)`/`(m2-mon)` (`ll. 2797–2811`): exact match.
  - Countable `At = {p_j | j in omega}` (`l. 707`), `Box` truth (`ll. 741–746`), modal coherence (`ll. 756–759`), monotonic model definition (`rem:mon-nbhd-coalg`, `ll. 923–936` — pure upward closure, no extra filter/normality constraints), and `defi:m-saturation` (`ll. 2674–2683`, finite compactness `l. 2695`): exact match.
- **`isitsolved_watch.py query --no-fail`:** `{}` on `0901.4430`, `Kupke`, and `Pacuit`; only 3 unrelated claims on `Hansen`.
- **Full statement settled:** YES. Confirms both suspicions of `Remark rem:mon-m-saturation` unconditionally: constructs monotonic $\mathcal{M}_1$ (neighbourhood modally saturated, fails `(m2-mon)`) and monotonic $\mathcal{M}_2$ (monotonic modally saturated, fails neighbourhood modal saturation). Separate from `targets/hansen-0901.4430-modsat-hm/` (`L2782–2788`).

## 2. Independent Proof Audit & Clean-Room Exact Check

- **Proof audit (`PROOF.md`, 70 lines):**
  - Lemma 1(1) (stabilization at $c_\omega$ for $k \ge m_\varphi$) & 1(2) (every $A \subseteq S$ containing $c_\omega$ is modally compact, including $m_{\psi^*} = 0$ and $F = \emptyset$): airtight.
  - Theorem 1 ($\mathcal{M}_1$, $\nu_1(a) = \{U : c_\omega \in U,\, C \setminus U \text{ finite}\}$): monotonic (even a proper filter), every $U \in \nu_1(a)$ contains $c_\omega$ (compact by Lemma 1(2)) and has finite complement $S \setminus U \subseteq \{a\} \cup (C \setminus U)$ (compact by `L2695`); `(m2-mon)` fails on $\Psi = \{\neg p_k : k \in \mathbb{N}\}$ (every finite $\Psi_0$, incl. $\emptyset$, has $\llbracket\bigwedge\Psi_0\rrbracket \in \nu_1(a)$, while $\llbracket\bigwedge\Psi\rrbracket = \{a, c_\omega\}$ omits all $c_k$).
  - Theorem 2 ($\mathcal{M}_2$, principal filter $\nu_2(a) = \uparrow U_{\min}$ with $U_{\min} = \{c_{2k}\} \cup \{c_\omega\}$): monotonic (even a Kripke model), `(m1-mon)` holds by Lemma 1(2) since $c_\omega \in U_{\min} \subseteq U$, `(m2-mon)` holds vacuously for $x \in C$ (take $\Psi_0 = \emptyset$) and at $a$ because $U_{\min} \subseteq X_\psi \subseteq \llbracket\psi\rrbracket$ for all $\psi \in \Psi$ (and $U_{\min} \subseteq S$ for $\Psi = \emptyset$); every singleton is uniquely definable ($p_k$ for $c_k$, $\Box\top$ for $a$ since $S \in \nu_2(a)$, $\neg\Box\top$ + all $\neg p_k$ for $c_\omega$), so $U_{\min}$ is modally coherent, while $\Psi = \{\neg\Box\top\} \cup \{\neg p_{2k+1}\}$ is finitely satisfiable in $S \setminus U_{\min}$ (at $c_{2j+1}$) yet unsatisfiable there. Zero soundness bugs found.
- **Clean-room verifier** (written and run before reading `verify.py`): `scratch/clean_check_hansen_mon.py` with `.venv/bin/python -B -W error -u` -> exit `0`, `CLEANROOM_HANSEN_MON_PASS N=6,8,10` (checked monotonicity, empty $\nu(C)$, Lemma 1(1) stabilization over depth-2 formulas, finite prefixes of $\Psi_1$, singleton definability in $\mathcal{M}_2$, and finite-sat/global-unsat of $\Psi_2$ in $S \setminus U_{\min}$).

## 3. Author `verify.py` Audit & Execution

- Read `targets/hansen-0901.4430-mon-m-sat/verify.py` (`265` lines) in full: clean finite-truncation bitmask verification across 4 suites, zero cheating or tautologies.
- Execution: `.venv/bin/python -B -W error -u targets/hansen-0901.4430-mon-m-sat/verify.py` -> exit `0`, `ALL SUITES PASS` (`SUITE 1..4 PASS`).
- External AST audit: `IMPORTS: []`, `AST_BAD_CALLS: []`, `AST_BAD_OPS: []` (zero floats, zero div/floordiv/pow/mod, zero unsafe builtins).

## 4. Non-Blocking Nit

- `verify.py` L175: unused variable `added`.
