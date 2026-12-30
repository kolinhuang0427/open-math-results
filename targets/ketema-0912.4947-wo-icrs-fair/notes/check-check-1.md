# Gate 1 Independent Verification — `ketema-0912.4947-wo-icrs-fair`

**Verdict: PASS** (counterexample to `thm:outermostfair`, `thm:fair`, `thm:neededfair`, and `lem:outermost_help` on fully-extended, weakly orthogonal iCRSs verified; 2 tiny non-blocking wording nits in `COUNTEREXAMPLE.md`)

## 1. Files, Duplicates, and Primary Source Check

- `TARGET.md` (33 lines), `COUNTEREXAMPLE.md` (107 lines), and `verify.py` (340 lines) are present; `CONTESTED.md` is absent; no local duplicates matching `0912.4947`, `ketema`, or `0911.1009` in `targets/`, `INDEX.md`, or `RESULTS.md`.
- Primary source `tools/.arxiv_cache/eprint/0912.4947.src` was extracted into scratch without modifying the cache.
- Verbatim conjecture confirmed in `0912.4947v1.tex:1539–1543` (Section 6, *Conclusion and suggestions for future work*):
  > *"We have shown that several well-known reduction strategies are normalising for fully-extended, orthogonal infinitary Combinatory Reduction Systems (iCRSs). ... In addition, we conjecture that most of our results carry over to fully-extended, **weakly** orthogonal iCRSs."*
- All definitions verified verbatim against `0912.4947v1.tex`: rewrite rules/left-linearity/overlap (`363–420`), `def:fully_extended` (`435–440`), weakly/strongly continuous & convergent (`461–474`, plus length-$\omega$ example at `486`), `def:pfair` (`1289–1296`), `P_outermost` (`1330–1333`), `lem:outermost_help` (`1339–1342`), `thm:outermostfair` (`1365–1369`), `thm:fair` (`1387–1391`), `P_needed` (`1409–1412`), `thm:neededfair` (`1453–1456`).
- Scope note: The conjecture says *"most of our results"*; all three main strategy theorems (`thm:outermostfair`, `thm:fair`, `thm:neededfair`) plus `lem:outermost_help` fail on the same 2-rule first-order collapsing weakly orthogonal iCRS $(\mathcal{C}, q)$. Prior-art credit to Endrullis–Grabmayer–Hendriks–Klop–van Oostrom (`arXiv:0911.1009` / *LMCS* `10(2:7)` 2014) is explicit; Gate 2 (`@watch-2`) checks whether `0912.4947` citers / `O99` / `LMCS 10(2:7)` already noted the failure of fair/needed-fair strategies on $(\mathcal{C}, q)$.

## 2. Proof Audit (`COUNTEREXAMPLE.md`)

- **Section 2 (Valid, left-linear, fully-extended, weakly orthogonal iCRS):** 100% sound. Both rules $r_1: P(S(Z))\to Z$ and $r_2: S(P(Z))\to Z$ are valid finite-RHS first-order rules with no abstractions (vacuously fully-extended). All non-variable, non-self overlaps are $P(S(P(t)))\to\langle P(t), P(t)\rangle$ and $S(P(S(t)))\to\langle S(t), S(t)\rangle$, both trivial.
- **Section 3 ($D_S: q\twoheadrightarrow^\omega S^\omega$ and $D_P: q\twoheadrightarrow^\omega P^\omega$):** 100% sound. $D_S$ reduces $(P^{2k-1}S^{2k})$ at depth $\ge k-1$ using only $r_1$-steps; $D_P$ leaves the leading $P$ and reduces $(S^{2k}P^{2k+1})$ at depth $\ge k$ using only $r_2$-steps. Both converge strongly to distinct normal forms $S^\omega \neq P^\omega$.
- **Section 4 (Claim 1, exact trajectory of $T$):** Verified by induction on $(m, j)$ for all $t \in [m(m-1), m(m+1))$; $b_2(t) \ge 2$ holds everywhere.
- **Section 5 (Claims 2–4):** Sound. $T$ is open of length $\omega$, hence vacuously weakly continuous (no limit ordinal $\gamma < \omega$; consistent with `0912.4947v1.tex:486`). Every redex $u$ in $s_\beta$ at depth $d$ stays at depth $d_t(u)\ge d_t+2$ whenever $d_t < d_t(u)$ (since $b_2(t)\ge 2$ forbids a redex at $d_t+1$), so it has a unique residual whose depth drops by $2$ per step until contracted at some $\gamma \le \beta + \lfloor d/2 \rfloor < \beta+\omega$. Root oscillates $P, S, P, S, \dots$ at $m(m-1)$ and $m^2$, so $T$ fails weak and strong convergence and never reaches a normal form.
- **Section 6 (Bonus $T_{\mathrm{nf}}$):** Sound. Because residuals preserve the rule label, no residual of any $r_2$-redex is ever contracted along an $r_1$-only reduction to $S^\omega$, and vice versa; thus $\mathcal{P}_{\mathrm{needed}}(s_t) = \emptyset$ and $\mathcal{P}_{\mathrm{needed}}(s'_t) = \emptyset$ for all intermediate terms of $T_{\mathrm{nf}}$ (every phase-1 and phase-2 inequality checked: `stage_min = 2k+1` strictly increasing, converging strongly to $(PS)^\omega$).

## 3. Independent Clean-Room Check & Finder `verify.py` Audit

- **Clean-room script** (`scratch/check_ketema09.py`, pure string/integer arithmetic, zero floats, written before reading `verify.py`):
  - `PASS weak orthogonality: 2 non-self overlaps, all critical pairs trivial`
  - `PASS LO trajectory (m<=18, t<=342), Claim 1, b2>=2, and explicit residual fairness (beta<=100, d<=200)`
  - `PASS D_S/D_P on q and s_0..s_99, plus bonus T_nf (k<=10, stage min=2k+1, all intermediates P_needed=empty)`
  - `ALL CLEAN-ROOM CHECKS PASSED`
- **AST audit of `targets/ketema-0912.4947-wo-icrs-fair/verify.py`:** `lines=340 imports=['__future__'] floats=[] fnames=[] divs=[]`.
- **Runtime check** (`.venv/bin/python -B -W error -u targets/ketema-0912.4947-wo-icrs-fair/verify.py`, exit `0`):
  - `OK: ketema-0912.4947-wo-icrs-fair verified (zero floats, zero divisions)`
  - `rules: r1: P(S(Z))->Z, r2: S(P(Z))->Z (2 trivial critical pairs)`
  - `T checked: m=1..18 (342 steps), residuals tracked for beta=0..120 (2*(gamma-beta) <= d)`
  - `pure r1->S^w and r2->P^w verified for all s_t, t=0..120 (20 blocks each)`
  - `bonus T_nf verified: k=1..10, frozen prefix (PS)^11, strictly increasing stage min depths`

## 4. Minor Non-Blocking Nits

1. `COUNTEREXAMPLE.md:71` states *"clause (1) of Definition `def:pfair` (a residual is contracted in finitely many steps) is independent of $\mathcal{P}$ — every fair reduction is automatically both outermost-fair and needed-fair."* In `0912.4947v1.tex:1292–1294`, clause (1) reads *"contracts a residual of $u$ **satisfying $\mathcal{P}$**"*. The argument still goes through cleanly for $T$ because every redex in $T$ has a **unique** residual $u_\gamma$ contracted at step $\gamma$ (so either $u_\gamma\in\mathcal{P}$ [clause 1] or $u_\gamma\notin\mathcal{P}$ [clause 2]), and moreover every contracted redex in $T$ is outermost and $\mathcal{P}_{\mathrm{needed}}(s_t)=\emptyset$ for all $t$.
2. `COUNTEREXAMPLE.md:94` asserts $(PS)^\omega$ *"has no normal form"* without noting the 1-line reason (the only normal forms are $P^\omega, S^\omega$, and converting $(PS)^\omega$ to either would require deleting infinitely many symbols at depth $0$, violating strong convergence).
