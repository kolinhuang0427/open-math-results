# Independent Checker Report (`chk-1`): `phcom-gt3-minmax-circuit` (Pass 2)

- **Checker:** `chk-1` (independent; author `verify.py` and author notes strictly unread)
- **Date (UTC):** `2026-12-14T18:00Z`
- **Verdict:** **`PASS`** (all 3 Pass-1 blocking defects and 6 minor defects from `AUDIT.md` `#526` cleanly resolved; 1 harmless non-blocking parenthetical arithmetic nit noted below)
- **Script:** `targets/phcom-gt3-minmax-circuit/notes/chk-1-verify.py`
  - Run: `.venv/bin/python -B -W error -u targets/phcom-gt3-minmax-circuit/notes/chk-1-verify.py`
  - Output: exit `0`, `CHK-1 ALL CHECKS PASS (AST CLEAN: 0 ast.Div, 0 float)`

## 1. Primary-Source Statement Fidelity

- Verified verbatim against Schaefer & Umans `phcom.pdf` (Oct 5, 2008, Problem `[*GT3] MINMAX CIRCUIT`, p. 10): graph $G=(V,E)$, partition $(V_{i,j})_{i\in I,j\in J}$, $f_t(G)$ = longest cycle length in $G[\bigcup_{i\in I} V_{i,t(i)}]$, question $\min_{t\in J^I} f_t(G) \ge k$. Reference Ko–Lin [42].
- Verified `HRTS07` (`tools/.arxiv_cache/eprint/1806.04080/v003a003.tex`, Theorem 1.1, `\label{thm:gapEthreesatB}`): $\forall\exists\text{-3-SAT-}B[1-\varepsilon, 1]$ with exact clause size $3$ (repeated literals allowed).
- Verified compatibility with dependency `targets/phcom-sp3-maxmin-vc/PROOF.md` (`tau(G_x') = K + unsat_{Psi'}(x)`).
- Full scope (`CHARTER.md` L15): proves $\mathsf{\Pi_2^p}$-hardness of $c$-approximation (and $\mathsf{\Pi_2^p}$-completeness of the gap promise problem) for **every** constant $c > 1$, simple undirected graphs, strict uniform $|J| = 2$.

## 2. Pass-1 Defect Resolution Check

- **Blocking 1 (orientation rule, `PROOF.md` §4 L163–169):** Fixed. Explicitly requires inner $s_0^{(a)}$ to be identified with outer $s_0^{(a)}$ on both $e_a$ and $f_a$; `chk-1-verify.py` confirms $\deg(s_0^{(a+1)})=2$, $s_1^{(a+1)} \ne w_{a+1}$, fixedness on $K_4 - e$ ($a=1,2$), bowtie ($a=1$), 20-vertex miniature $H^{(0)}$ ($a=1$), and negative tests reversing $e_0$ or $f_0$ (raising $\deg(s_0^{(1)})$ to $1 + \deg_{H^{(0)}\setminus e_0}(s_1^{(0)})$).
- **Blocking 2 (Lemma 1 bounces & "clean", `PROOF.md` §2 L28–57):** Fixed. Explicitly allows 0–4 path components including 0-edge terminal bounces, unifies "clean" = exact 3 spanning Hamiltonian configurations, includes degree-1 non-terminal proof killing bounces when $d(W)=0$. Exhaustive enumeration over all $2^{14}$ edge subsets $\times$ all free-terminal bounce subsets found `clean=3, bad_bounce=75, bad_nonham_sameside=15, bad_zero=1, bad_crossing=34`, `max_comps=4`, 0 violations.
- **Blocking 3 (Step 2 specification & Lemma 2 verification, `PROOF.md` §3 L63–151):** Fixed. Preprocessing $\Psi \to \Psi'$ precedes template construction; fixed singleton end blocks $B_1, B_d$ enforced for every $v \in F$; universal slot chaining ($d \in \{2,3\}$) and leaf chaining ($d=1$) explicit. `chk-1-verify.py` verifies $\Psi \to \Psi'$ exact `unsat` invariance on 8 edge cases (unused vars, repeated/tautological/all-universal clauses, 2- and 3-universal-var clauses), builds `H^{(0)}` end-to-end on 7 instances (`r_un'=0` YES/NO, 1-var YES/NO, 2-var-same-clause YES, repeated-same-var YES, all-univ NO), verifies simplicity, $\deg(s_0)=2$, pad internal $\deg=2$ for all $x$, $\deg(v) \ge 2$ for all $v$, exact $|V(H_x^{(0)})| = L_0$, independent B&B $\tau(G_x') = K + \mathrm{unsat}_{\Psi'}(x)$, explicit length-$L_0$ Hamilton cycles through $e_0$ on all YES `x`, and exact DFS longest cycles on miniature $K=1$ widget graphs (YES $K_2$: $L_0=20$; NO $2K_2$: $\mathrm{LC}=26 \le 32-6$).
- **Minor 1–6:** All resolved (`L0 - U0 >= 2` removed; `56 -> 57` fixed; `phcom` p. 10 fixed; $k = \max(1, \lceil\dots\rceil)$ verified via exact `Fraction` squaring & Bernoulli + $k=1$ edge cases; `TARGET.md` L39 bonus exponent fixed; L16 unproved imperfect-completeness claim removed; `HRTS07` Thm 1.1 cited).

## 3. Non-Blocking Minor Nit Observed

- `PROOF.md` L130 parenthetical says `r_ex' >= 1` forces `|E_base| >= 57, L_0 >= 699`. Those exact numbers correspond to `r_ex' = 3, r_un' = 0`; `r_ex' >= 1` with `r_un' = 2` gives `|E_base| >= 45, L_0 >= 582`, while every actual preprocessed `Ψ'` has `r_ex' >= 2` (at most 1 universal literal per clause), giving `|E_base| >= 51, L_0 >= 640`. The stated lower bound `L_0 >= 86` and `L_0 > U_0 >= 85 >= 12` remain completely valid.
