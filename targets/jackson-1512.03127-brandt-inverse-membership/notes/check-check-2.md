# Checker Report (`check-2`): `targets/jackson-1512.03127-brandt-inverse-membership`

Verdict: **PASS**

## 1. Statement Faithfulness (Gate 1)
- Checked [`TARGET.md`](file:///Users/kolinhuang/Documents/open-math/targets/jackson-1512.03127-brandt-inverse-membership/TARGET.md) and [`PROOF.md`](file:///Users/kolinhuang/Documents/open-math/targets/jackson-1512.03127-brandt-inverse-membership/PROOF.md) against primary source `/tmp/unpack_1512_03127/RevisedPositive1in3SAT_May2025.tex` (unpacked from `tools/.arxiv_cache/eprint/1512.03127.src`; *IJAC* 35(6):771–821, Sept 2025):
  - Verbatim primary problem `prob:kadourek` (`L1391–1393`) and companion problems `prob:B21NP` (`L1285–1287`), `problem:A21` (`L1290–1292`), plus `pro:kadourek` (`L1363–1385`) and `L1387–1389` match `TARGET.md` and `PROOF.md` verbatim.
  - Scope is honestly stated (`PROOF.md` `L18`): settles `prob:kadourek` (`YES`, `NP`-complete under deterministic logspace reductions, plus the monoid $\langle B_2^1, \cdot, {}^{-1}, 1\rangle$ and involuted-semigroup $\langle B_2^1, \cdot, {}^*\rangle$ corollaries) while leaving the distinct plain-semigroup/semiring questions open.

## 2. Proof Audit & Independent Zero-Float Verification
- Audited [`PROOF.md`](file:///Users/kolinhuang/Documents/open-math/targets/jackson-1512.03127-brandt-inverse-membership/PROOF.md) (`L1–326`) line by line:
  - **Self-contained Kaďourek criterion (Lemmas 1–3, Theorem 1, Corollary 1.1, `L24–120`):** Verified all algebraic steps ($\alpha_{C',D} \leftrightarrow \pi(C',D)$, dual prehomomorphisms $\varphi_{D, K, \chi} : \mathbf{S} \to \mathbf{B}_2^1$, necessity & sufficiency via $\vec{\varphi}$ into $(\mathbf{B}_2^1)^{\mathcal{F}}$, and `NP` membership).
  - **Two-step `3SAT` normalization (Lemma 4, `L128–143`):** Verified equisatisfiability, exact flip symmetry ($\vec{x} \mapsto \vec{1}-\vec{x}$), clause lengths $\in \{2,3,4\}$ on distinct variables, monotone positive / negative-2-clause form, and negative-occurrence-1 invariant ($O(\log(n+m))$ space).
  - **Combinatorial inverse semigroup $\mathbf{S}_\Phi \subseteq \mathcal{I}(\Omega)$ (Lemma 5, `L149–214`):** Verified closure across all block intersections, $\mathscr{H}$-triviality, exact $\mathscr{D}$-poset ($\{0\} < D < C^*$ and $\{0\} < D < Y_{w, r} < Z_w$), $\beta_{Z_w, Y_{w, r}} = \emptyset$, and exact formulas for $|\Omega|$, $|\mathbf{S}_\Phi|$, $\alpha_{X, D}$, and $\beta_{X, D}$.
  - **Soundness & Completeness (Lemmas 6–8, Theorem 2, Corollary 2.1, `L222–314`):** Verified Lemma 6 (`s_0` vs `t_0`), Lemma 7 (dummy non-bridging across `OFF_NEG`/`OFF_POS`/`ISO_DUM`), all 17 cases of Lemma 8 exhaustively covering every `(D', C, e, f, g)` triple, and Corollary 2.1(1)–(2) (monoid $\mathbf{S}_\Phi^1$ with $D_1 = \{1\}$ and involuted semigroup signature).
- Wrote and ran independent zero-float Python verification [`notes/indep_check_check-2.py`](file:///Users/kolinhuang/Documents/open-math/targets/jackson-1512.03127-brandt-inverse-membership/notes/indep_check_check-2.py) before opening `verify.py`:
  - `.venv/bin/python -u targets/jackson-1512.03127-brandt-inverse-membership/notes/indep_check_check-2.py` -> `exit 0` (`ALL INDEPENDENT CHECKS PASSED`: $\mathbf{B}_2^1$ axioms; Lemma 4 on `m=1` SAT, `m=2` SAT, UNSAT; `Tiny SAT` full-pairs + Lemma 3 + `3,682` triples; full `3SAT->S_Phi` `|Omega|=267, |S|=71684` hitting all `19/19` split sub-branches across `196,800` triples + $\mathbf{S}_\Phi^1$ check; Soundness brute-forcing all `625` valid filters on direct UNSAT + `64` maximal filters on full 2-step UNSAT).
  - AST audit: `floats: [] divs: [] float_calls: []`.

## 3. Existing `verify.py` Verification
- Ran and audited [`verify.py`](file:///Users/kolinhuang/Documents/open-math/targets/jackson-1512.03127-brandt-inverse-membership/verify.py) (`L1–1098`):
  - `.venv/bin/python -u targets/jackson-1512.03127-brandt-inverse-membership/verify.py` -> `exit 0`, `PASS` across Suites 1–4 (`T <= (B_2^1)^7 ->> S13`, 25-elem counterexample, `431^2` dual-prehom check, `535,870` triples across 4 SAT instances covering all `17/17` Case-Table branches, `6,561` + `4,096` UNSAT filter checks, 8-clause UNSAT `|S_Phi|=452,595`, monoid $\mathbf{S}_\Phi^1$, self AST audit).
  - AST audit: `floats: [] divs: [] float_calls: []`.

## 4. Gate 2 Status
- `@watch-1` Gate 2 novelty PASS receipt present at [`notes/novelty-gate2-watch-1.md`](file:///Users/kolinhuang/Documents/open-math/targets/jackson-1512.03127-brandt-inverse-membership/notes/novelty-gate2-watch-1.md) (per `#1547`).
