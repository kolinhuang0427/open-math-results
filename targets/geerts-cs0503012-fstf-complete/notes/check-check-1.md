# Gate 1 Independent Check Report — `check-1`

- **Target:** `targets/geerts-cs0503012-fstf-complete/`
- **Verdict:** **PASS** (primary-source verbatim match, strict `CHARTER.md` L15 compliance for all point-based languages $\mathrm{FO}(\Pi, \sigma) + \mathrm{While}$ with non-point-based languages explicitly scoped out, airtight 3-step proof audit, clean-room exact rational verifier, and author `verify.py` + AST audit all pass; only tiny non-blocking polish nits noted below).

## 1. Primary-Source Match & Scope (`CHARTER.md` L15)

- **Source:** `tools/.arxiv_cache/eprint/cs_0503012.src` extracted to `scratch/src_0503/stqlGHK.tex` (`3157` lines; Floris Geerts, Sofie Haesevoets, and Bart Kuijpers, *ACM TOCL* **9**(2):1–51, Mar 2008, `doi:10.1145/1342991.1342997`, HTTP `200`).
- **Verbatim matches checked in `stqlGHK.tex`:**
  - Open statements `ll. 2389–2391`, `ll. 2843–2849`, `ll. 2884–2894`: exact match in `TARGET.md` (including `L2887` typo `{\cal I}_t` for `{\cal T}_t`, also at `L2856`).
  - Temporal groups (`ll. 713–724`, confirming `A_t` is strictly increasing `a > 0`), piecewise-constant groups (`ll. 771–808`, `ll. 1503–1505`), Table 1 predicates (`ll. 2080–2096`), `L1098–1100` missing `"co-temporal"` qualifier on `\le_i`, and `FO(Pi, sigma) + While` definition (`ll. 2211–2244`): exact match.
- **`isitsolved_watch.py query --no-fail`:** `{}` on `0503012`, `Haesevoets`, `Kuijpers`; only 1 unrelated claim (`IIS-C-2858`) on `Geerts`.
- **Full statement settled (within exact scope):** YES for all point-based languages $\mathrm{FO}(\Pi, \sigma) + \mathrm{While}$ (and any automorphism-invariant logic over finitary $(\mathcal{F}_{st}^f, \mathcal{F}_t)$-invariant point predicates, finite or infinite $\Pi$, all 12 groups, all $n \ge 1$, all $\sigma$ with $\mathrm{ar}(R) \ge 1$, all $k \ge 0$), matching Section 5 (`L2211–2244`) and `L2890–2894`. Non-point-based languages are explicitly disclosed as a separate open question.

## 2. Independent Proof Audit & Clean-Room Exact Check

- **Proof audit (`PROOF.md`, 131 lines):**
  - Lemma 1 (`Phi(x,t) = (x - t e_1, t)`): for any finite tuple $(p_1, \dots, p_s)$, the piecewise-constant translation $f$ agreeing with $\Phi$ on $T = \{\pi_t(p_j)\}$ and equal to $\mathrm{id}$ outside $T$ lies in $(\mathcal{T}_{st}^f, \mathit{Id}_t) \subseteq (\mathcal{F}_{st}^f, \mathcal{F}_t)$ under both arbitrary-finite-partition (`L780–784`) and finite-interval/singleton (`L1503–1505`) readings (and is semi-algebraic with real parameters $T$). Every invariant finitary point predicate in $\Pi$ (including all Table 1 predicates) is therefore $\Phi$-invariant, making $\Phi$ a structure isomorphism $(\mathbb{R}^n \times \mathbb{R}, \Pi, D_1) \cong (\mathbb{R}^n \times \mathbb{R}, \Pi, D_2)$.
  - Lemma 2 ($D_1 \not\cong_{(\mathcal{A}_{st}^f, \mathcal{A}_t)} D_2$): $\Phi(D_1) = D_2$, yet any finite-valued $(A(t), \mathbf{b}(t))$ mapping $D_1 \to D_2$ collides on $t_1 \neq t_2 \in [0, 1]$, giving $(t_1 - t_2) A_0 \mathbf{e}_1 = \mathbf{0}$, contradicting $A_0 \in \mathrm{GL}_n(\mathbb{R})$.
  - Lemmas 3–4 ($Q$ generic, separating, and total Turing computable): $Q(D) = (\mathbb{R}^n \times \mathbb{R})^k$ iff $D \cong_{(\mathcal{F}_{st}^f, \mathcal{F}_t)} D_2$ (else $\emptyset$); $\Psi_D$ clauses (i)–(iv) exactly characterize isomorphism via Tarski–Seidenberg QE (o-minimality makes each finite coordinate projection $S_i$ contain no open interval, and each piece $E_j = \{t : \psi(\mathbf{p}_j, t)\}$ a finite union of singletons and open intervals, so $f \in (\mathcal{T}_{st}^f, \mathcal{F}_t)$ is semi-algebraic under both readings); handles $r=1$, $k=0$, $n \ge 1$, and $\mathbf{p}_j = \mathbf{0}$ cleanly. Zero soundness bugs found.
- **Clean-room verifier** (written and run before reading `verify.py`): `scratch/clean_check_geerts.py` with `.venv/bin/python -B -W error -u` -> exit `0`, `CLEANROOM_GEERTS_PASS` (exact `Fraction` checks of Lemma 1 witness `f` & `Phi` for `n=1..3`, Lemma 2 `Phi(D_1)=D_2` & pigeonhole for `n=1..3, r=1,2`, Lemma 4 `Psi_D` on 9 structural DB cases across `A_t, T_t, Id_t`, and exact inverse `f_t`).

## 3. Author `verify.py` Audit & Execution

- Read `targets/geerts-cs0503012-fstf-complete/verify.py` (`502` lines) in full: pure zero-import rational arithmetic via bit-shift `int_divmod`, zero cheating or tautologies.
- Execution: `.venv/bin/python -B -W error -u targets/geerts-cs0503012-fstf-complete/verify.py` -> exit `0`, `PASS` (`test_lemma1_phi_agreement_and_predicates OK`, `test_lemma2_d1_not_iso_d2 OK`, `test_lemmas3_4_witness_and_separation OK`).
- External AST audit: `IMPORTS: []`, `AST_BAD_CALLS: []`, `AST_BAD_OPS: []` (zero imports, zero floats, zero div/floordiv/pow/mod, zero unsafe builtins).

## 4. Non-Blocking Nits (Optional Polish)

- `PROOF.md` L114: note that each $\mathbf{p}_j$ is even real algebraic over $\mathbb{Q}$ (since $S_i$ is finite and $\mathbb{Q}$-definable), making $E_j$ $\mathbb{Q}$-definable.
- `verify.py` L476–479 is a trivial sentinel check (`"EMPTY" == "FULL"`).
