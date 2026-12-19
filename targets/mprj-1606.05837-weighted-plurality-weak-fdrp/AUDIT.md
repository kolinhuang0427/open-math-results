# Blind Audit: `targets/mprj-1606.05837-weighted-plurality-weak-fdrp`

- **Auditor:** `audit-b-2` (Pro, blind)
- **Date (UTC):** 2026-12-13
- **Verdict:** **PASS** (explicit finite counterexample + zero-fixed-voters corollary, internally audited; independently verified by exact zero-float computation)

## 1. Primary Source Verification (`arXiv:1606.05837v1`, `plurality.TEAC_new.tex` & `f_star.tex`)

Checked directly against `plurality.TEAC_new.tex` and `f_star.tex` (`arXiv:1606.05837v1`, Reshef Meir, Maria Polukarov, Jeffrey S. Rosenschein, and Nicholas R. Jennings, *"Acyclic Games and Iterative Voting"*, published in *Artif. Intell.* 252:100–122, 2017):
- **Game form & tie-breaking (`plurality.TEAC_new.tex` L264–323, `f_star.tex` L28):** Weighted Plurality $f^{PL}_{\hat{\mathbf{s}}, \vec{w}}$ with integer weights $\vec{w}$, initial score vector $\hat{\mathbf{s}}$, score $s(c) = \hat{s}(c) + \sum_{i: a_i = c} w_i$, and lexicographic tie-breaking favoring smallest index $a \triangleright b \triangleright c \triangleright d$ (confirmed in `fig:GF` L284–288 and `f_star.tex` L28 where `(c, b, a)` with scores `(3,3,3,3)` has winner `a`). Exact match with `PROOF.md`.
- **Direct reply & weak-FDRP (`plurality.TEAC_new.tex` L373–380, L439–505):** Direct reply $\vec{a} \xrightarrow{i} \vec{a}'$ ($a'_i \neq a_i$) iff $f(\vec{a}') \succ_i f(\vec{a})$ and $f(\vec{a}') = a'_i$; weak-FDRP means existence of a direct scheduler $\phi$ guaranteeing convergence from every initial state $\vec{a}^0$ (or from truthful state $\vec{a}^*$, L503–505). Exact match with `PROOF.md`.
- **Conjecture (`plurality.TEAC_new.tex` §5.2 L1273–1278):** Verbatim match: *"$f^{PL}_{\hat{\mathbf{s}}, \vec{w}}$ is weak-FDRP (in particular weak-FIP)."*
- **Fixed-voter caveat (`Remark rem:initial`, L747 fn. 7):** The paper explicitly warns that replacing fixed scores $\hat{\mathbf{s}}$ with extra strategic voters is NOT automatically w.l.o.g. for weak-acyclicity counterexamples. `PROOF.md`'s Corollary explicitly handles this by constructing a $\hat{\mathbf{s}} = \mathbf{0}$, $n = 15$ strategic-voter game where all 12 extra unit-weight voters start truthfully and have **zero** direct (and zero indirect) better replies at every reachable state!
- **Scope exclusions:** Honestly and accurately excludes the parenthetical weaker question whether $f^{PL}_{\hat{\mathbf{s}}, \vec{w}}$ is `weak-FIP` (indirect replies exit $R$ to pure NE $(d, b, b)$).

## 2. Independent Zero-Float Verification & Line-by-Line Audit

Written and executed from scratch (pure `int`, zero floats, BEFORE inspecting `verify.py`):
1. **Main 3-voter, 4-candidate game ($\hat{\mathbf{s}} = (0,1,2,3), \vec{w} = (1,2,3)$):**
   - Verified truthful start $\vec{a}^0 = (a, b, a)$ and full BFS reachable set $R$ under direct replies: exact $|R| = 13$, matching all 13 states, all 13 score vectors, all 13 winners, and all 15 outgoing direct-reply transitions listed in `PROOF.md` items 1–13 (L42–105).
   - Verified $R$ is closed under direct replies, every state in $R$ has $\ge 1$ outgoing direct reply (0 direct-reply equilibria and 0 pure NEs in $R$), and $R \setminus \{(a,b,a)\}$ is a single 12-state strongly connected sink component entered via the unique direct reply $(a,b,a) \xrightarrow{v_2 \to d} (a,d,a)$.
   - Confirmed global stats (L131): `43/64` profiles cannot reach any pure NE by direct replies; indirect better replies from $(a,b,a)$ reach `23` states including pure NE $(d,b,b)$.
2. **Zero-fixed-voters Corollary ($\hat{\mathbf{s}} = (0,0,0,0), n = 15, \vec{w}' = (2,4,6,1^{12})$):**
   - Verified the analytical parity + lexicographic-order argument (L123–129) line-by-line: all scores on $R'$ are even ($2 s_{\vec{a}}$), so a unit-weight voter with truthful vote $t \in \{b, c, d\}$ can change the winner only by boosting a candidate $x \neq t, cw$ already tied at $2M$; since $j$'s preference restricted to $C \setminus \{t\}$ agrees with lexicographic order $a \succ b \succ c \succ d$, $cw \triangleright x \implies cw \succ_j x$, eliminating both direct and indirect better replies!
   - Directly simulated all $13 \times 45 = 585$ unilateral deviations across $R'$: confirmed voters $1,2,3$ have identical direct replies to the 3-voter game, all 12 unit-weight voters have **0 direct and 0 indirect better replies**, and the exact 4 tied-max states match L127 verbatim.
3. **Target `verify.py` (inspected post-audit):** Pure `int` zero-float script; ran `.venv/bin/python -B -W error -u targets/mprj-1606.05837-weighted-plurality-weak-fdrp/verify.py` -> `ALL CHECKS PASSED`.
