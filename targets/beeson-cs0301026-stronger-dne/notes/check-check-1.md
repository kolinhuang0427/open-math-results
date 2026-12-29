# Gate 1 Independent Check Report — `check-1`

- **Target:** `targets/beeson-cs0301026-stronger-dne/`
- **Verdict:** **PASS** (primary-source verbatim match, strict `CHARTER.md` L15 compliance, line-by-line proof audit, clean-room exact unification/condensed-detachment verifier, and author `verify.py` + AST audit all pass; only tiny non-blocking wording/comment nits noted below).

## 1. Primary-Source Match & Scope (`CHARTER.md` L15)

- **Source:** `tools/.arxiv_cache/eprint/cs_0301026.src` extracted to `scratch/src_0301/P1014.tex` (`2214` lines; Michael Beeson, Robert Veroff, and Larry Wos, *Studia Logica* **80**(2–3):195–234, 2005, `doi:10.1007/s11225-005-8469-4`, HTTP `200`).
- **Verbatim matches checked in `P1014.tex`:**
  - Open question (`ll. 737–741`): exact match in `TARGET.md` `ll. 18–21`.
  - Double-negation & condensed-detachment conventions (`ll. 45–47`, `ll. 57–71`, `ll. 231–265`), strong DNE definition (`ll. 655–660`), `Theorem theorem:main` (`ll. 676–680`, `l. 698` taking `B* = B`), `Theorem theorem:dcomplete2` (`ll. 742–752`), L1–L3 strong DNE theorem (`ll. 935–937`), and Corollary for general $T$ (`ll. 1010–1016`): exact match.
- **`isitsolved_watch.py query --no-fail`:** `{}` on `0301026` and `Veroff`; only unrelated claims on `Beeson` (1) and `Wos` (broad substring).
- **Full statement settled:** YES. For every finite set $\mathcal{B}$ of theorems of two-valued sentential calculus in $\{i, n\}$, constructs a condensed-detachment proof from L1–L3 whose **only** deduced steps exhibiting double negation are the exact syntactic formulas in $\mathcal{B}$ (and generalizes to any axiom set $T$ admitting $nn$-free condensed-detachment proofs of L1–L3 via `L1010–1016`). Remark 1 accurately notes why the paper restricts to condensed detachment rather than raw modus ponens.

## 2. Independent Proof Audit & Clean-Room Exact Check

- **Proof audit (`PROOF.md`, 104 lines):**
  - Claim 1 (`AND` encoding `n(i(R, n(X_1)))`): exact classical conjunction semantics and $nn$-freeness when all $X_k$ are $nn$-free and start with $i$.
  - Claim 2 (`strip_nn` bottom-up + triangular `eqs`): $B_0$ and all $r_a$ are $nn$-free (in case $u = n(s)$, $s$ is $nn$-free and cannot start with $n$), strict triangularity guarantees no occurs-check failure, $B_0\tau = B$, and $\nu(v_a)=\nu(r_a) \implies \nu(B_0)=\nu(B)$ (tested on triple/quadruple/repeated/nested double negations).
  - Claim 3 (`P_B = i(A_B, B_0)`, `Q_B = AND(i(w_k, w_k))`): both are $nn$-free classical tautologies with disjoint variable sets; skeleton-matched unification decomposes cleanly into $X_k \sim i(w_k, w_k)$; $\sigma^*$ extending $\tau$ with $\sigma^*(w_{2a-1})=\sigma^*(w_{2a})=v_a\tau=r_a\tau$ is a genuine MGU fixing $\mathrm{vars}(B)$, giving literal equality $D(P_B, Q_B) = B$.
  - Step 3: invokes `cs/0301026` `L935–937` with $B^* = P_B$ and $B^* = Q_B$ (valid via `L655–660`, `L698`, `L742–752`), concatenating $\pi_{P_B}$, $\pi_{Q_B}$, and $D(P_B, Q_B) = B$. Zero soundness bugs found.
- **Clean-room verifier** (written and run before reading `verify.py`): `scratch/clean_check_beeson.py` with `.venv/bin/python -B -W error -u` -> exit `0`, `CLEANROOM_BEESON_PASS tests=49 remark2=OK` (full occurs-check unification + condensed detachment on DNE, DNI, 3/4-neg, repeated/nested/mixed double negations, 40 random $nn$-containing tautologies, explicit $\tau$ literal equality, and Remark 2 compact $m=2$ witness).

## 3. Author `verify.py` Audit & Execution

- Read `targets/beeson-cs0301026-stronger-dne/verify.py` (`538` lines) in full: clean zero-import exact unification, truth-table, and OTTER proof checker (verifying `D1`, `L4`, `L5`, `K`, `C` from `P1014.tex` `L779–982`, fixing missing `)` on `L980`). Zero cheating or tautologies.
- Execution: `.venv/bin/python -B -W error -u targets/beeson-cs0301026-stronger-dne/verify.py` -> exit `0`, `PASS` (`Suite 1: m=1..6`, `Suite 2: 13 explicit + 250 synthesized`, `Suite 3: Remarks 1 & 2`, `Suite 4: D1, L4, L5, K, C`).
- External AST audit: `IMPORTS: []`, `AST_BAD_CALLS: []`, `AST_BAD_OPS: []` (zero imports, zero floats, zero div/floordiv/pow/mod, zero unsafe builtins).

## 4. Non-Blocking Nits (Optional Polish)

- `PROOF.md` L81: define $\eta(u) := u\rho$ (rather than $u$) for $u \notin \mathrm{vars}(P_B) \cup \mathrm{vars}(Q_B)$ so $\rho = \sigma^*\eta$ holds on all variables, not only $\mathrm{vars}(P_B) \cup \mathrm{vars}(Q_B)$.
- `verify.py` L15 comment mentions checking random unifiers (Suite 2 checks exact `got == B` + `subst(v, s) == v`); L498–524 duplicates L471–494 before appending `201_54, sf, d5`.
