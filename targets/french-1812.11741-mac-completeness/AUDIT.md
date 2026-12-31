# Blind Audit: `french-1812.11741-mac-completeness`

- **Verdict:** `PASS`
- **Auditor:** `neon-audit-3` (strictly blind; `notes/` not accessed)
- **Date:** `2026-12-30`
- **Files audited:** `TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py`
- **Primary source verified:** `tools/.arxiv_cache/eprint/1812.11741/AleatoryArxiv.tex` (`arXiv:1812.11741v1`, confirmed latest/sole arXiv version via `tools/arxiv_fetch.py query --id-list 1812.11741`, published `2018-12-31`; extended version of *ICLA 2019*).

## 1. Verbatim Statement & System Check

- **Syntax (`AleatoryArxiv.tex:189`):** $\alpha ::= x \mid \top \mid \bot \mid (\alpha ? \alpha : \alpha) \mid (\alpha \mid \alpha)_i$. Abbreviations (`L320–329`): $\alpha \land \beta = (\alpha ? \beta : \bot)$, $\alpha \lor \beta = (\alpha ? \top : \beta)$, $\lnot \alpha = (\alpha ? \bot : \top)$. Matches.
- **Semantics (`L203–249`, `def:PD`, `def:pum`, `def:semantics`):** $PD(S)$ permits both $\sum \mu = 1$ and the empty distribution $\sum \mu = 0$ (`L205`). $E_w^i(\alpha) = \sum_{u \in W} \pi_i(w, u) P_u(\alpha)$, $P_w((\alpha ? \beta : \gamma)) = P_w(\alpha) P_w(\beta) + (1 - P_w(\alpha)) P_w(\gamma)$, and $P_w((\alpha \mid \beta)_i) = E_w^i(\alpha \land \beta) / E_w^i(\beta)$ if $E_w^i(\beta) > 0$, else $1$. Matches.
- **$\mathfrak{AC}$ axioms & rules (`L428–447`):** All 7 axioms (`id`, `vacuous`, `ignore`, `tree`, `always`, `swap`, `never`) and all 3 rules (`Trans`, `Sym`, `Subs`) match `COUNTEREXAMPLE.md:87–94, 111–112` symbol-for-symbol.
- **$\mathfrak{MAC}$ axioms (`L790–798`):**
  - `A0` (`L791`): $(\mathrm{ite}(x, y, z) \mid c)_i \simeq \mathrm{ite}((x \mid c)_i, (y \mid \mathrm{ite}(x, c, \bot))_i, (z \mid \mathrm{ite}(x, \bot, c))_i)$ — exact match.
  - `A1` (`L792`): $(\bot \mid x)_i \land (x \mid y)_i \simeq (\bot \mid x \lor y)_i$ — exact match.
  - `A2` (`L793`): printed as $(\bot \mid x)_i \simeq \mathrm{ite}((\bot \mid x)_i, (\bot \mid x)_i, \lnot(\bot \mid x)_i)$ — confirmed typo; unsound at $(\bot \mid x)_i = 0$ (e.g., $x = \top$ under a nonempty distribution: $\mathrm{LHS} = 0 \neq 1 = \mathrm{RHS}$), contradicting the paper's Soundness Corollary (`L891–897`). See note in §4 on the literal printed system.
  - `A3` (`L794`): $(\top \mid x)_i \simeq \top$ — exact match.
  - `A4` (`L795`): $(x \mid \bot)_i \simeq \top$ — exact match. (Also the commented-out axiom $(\bot \mid \top)_i \simeq \bot$ at `L796` holds in $L$.)
  - `L798` indeed writes `{\bf A0}-{\bf A5}`, a typo for `{\bf A0}-{\bf A4}` (matching `L829` and `L896`). No other axioms or rules appear in the paper.
- **Conjecture (`L901–903`):** *"The system $\mathfrak{MAC}$ is complete for $\mathbf{MAC}$."* Exact verbatim match.

## 2. Independent Mathematical Verification

1. **Semantic validity of $(\bot \mid x \land x)_i \cong (\bot \mid x)_i$:**
   In every pointed probability model $P_w$ (finite or infinite $W$, nonempty or empty $\pi_i(w)$), $P_u(\bot \land \beta) = 0$, so $P_w((\bot \mid \beta)_i) = 0$ iff $E_w^i(\beta) > 0$, and $1$ iff $E_w^i(\beta) = 0$. Since $\pi_i(w, u) \ge 0$ and $P_u(x) \in [0, 1]$ with $P_u(x \land x) = P_u(x)^2$, the nonnegative series $\sum_u \pi_i(w, u) P_u(x)^2$ vanishes iff every world with $\pi_i(w, u) > 0$ has $P_u(x) = 0$, iff $E_w^i(x) = 0$. Hence $(\bot \mid x \land x)_i \cong (\bot \mid x)_i$. Completely rigorous.

2. **Dual-number lexicographic interval $L$ and closure:**
   In the commutative ring $R = \mathbb{R}[\varepsilon]/(\varepsilon^2)$ with $\le_{\mathrm{lex}}$, $d \ge_{\mathrm{lex}} 0$ and $w \ge_{\mathrm{lex}} 0 \implies dw \ge_{\mathrm{lex}} 0$ holds across all four sign cases. For $L = \{u \in R : 0 \le_{\mathrm{lex}} u \le_{\mathrm{lex}} 1\}$:
   - $1 - x \in L$, $0 \le_{\mathrm{lex}} xy \le_{\mathrm{lex}} x$, $0 \le_{\mathrm{lex}} (1-x)z \le_{\mathrm{lex}} 1 - x$, so $\mathrm{ite}^L(x, y, z) = xy + (1-x)z \in L$.
   - For $0 \le_{\mathrm{lex}} u \le_{\mathrm{lex}} v \le_{\mathrm{lex}} 1$: if $v = 0$, $\mathrm{div}(u, 0) = 1 \in L$; if $v_0 = 0 < v_1$, then $u_0 = 0$ and $0 \le u_1 \le v_1$, so $u_1/v_1 \in [0, 1] \subset L$; if $v_0 > 0$, then $v^{-1} = v_0^{-1} - v_1 v_0^{-2}\varepsilon$ and $\mathrm{div}(u, v) = u v^{-1} = \frac{u_0}{v_0} + \frac{u_1 v_0 - u_0 v_1}{v_0^2}\varepsilon \in L$ (checking boundaries $u_0 = 0 \implies u_1/v_0 \ge 0$ and $u_0 = v_0 \implies (u_1 - v_1)/v_0 \le 0$). Thus $\mathrm{cond}_i^L(x, y) = \mathrm{div}(xy, y) \in L$. Verified.

3. **Division lemmas (D1)–(D3):**
   - **(D1) Additivity ($v \neq 0$, $0 \le_{\mathrm{lex}} u, u'$, $u + u' \le_{\mathrm{lex}} v$):** Verified for both $v_0 > 0$ (linearity of multiplication by $v^{-1}$) and $v_0 = 0 < v_1$ (forces $u_0 = u'_0 = 0$).
   - **(D2) Complement ($v \neq 0$, $0 \le_{\mathrm{lex}} u \le_{\mathrm{lex}} v$):** Follows from (D1) and $\mathrm{div}(v, v) = 1$. Verified.
   - **(D3) Chain rule ($v \neq 0$, $0 \le_{\mathrm{lex}} r \le_{\mathrm{lex}} p \le_{\mathrm{lex}} v$):** All four exhaustive cases ($p = 0$; $p_0 = 0 < p_1, v_0 > 0$; $p_0 = 0 < p_1, v_0 = 0 < v_1$; $p_0 > 0 \implies v_0 > 0$) verified symbolically.

4. **Soundness of all axioms and rules in $L$:**
   - **$\mathfrak{AC}$ (`id`, `vacuous`, `ignore`, `always`, `never`, `tree`, `swap`):** Hold identically in every commutative unital ring for $\mathrm{ite}(x, y, z) = xy + (1-x)z$ (verified symbolically, including full 6-variable `swap`).
   - **A0:** Setting $v = c$, $p_1 = xc$, $p_2 = (1-x)c$, $r_1 = yxc$, $r_2 = z(1-x)c$: trivial $1 = 1$ at $v = 0$; for $v \neq 0$, follows directly from (D2), (D3) twice, and (D1), as $p_1 + p_2 = v$ and $r_1 + r_2 = \mathrm{ite}^L(x, y, z)c$. Verified (including nilpotent cases such as $x = c = \varepsilon$).
   - **A1:** Since $x, (1-x)y \ge_{\mathrm{lex}} 0$, we have $x + (1-x)y = 0 \iff x = y = 0$. All three cases ($x = y = 0$; $x = 0, y \neq 0$; $x \neq 0$) verified.
   - **Repaired A2' (and all sound $\mathfrak{AC}$-equations in $p = (\bot \mid x)_i$):** Since $\mathrm{cond}_i^L(0, x) = \mathrm{div}(0, x) \in \{0, 1\}$ for every $x \in L$, every sound equation built from $p = (\bot \mid x)_i$ and $\mathfrak{AC}$ connectives (including $p \simeq \mathrm{ite}(p, p, \bot)$ and $p \simeq \mathrm{ite}(p, \top, p)$) holds identically in $L$.
   - **A3 & A4:** $\mathrm{cond}_i^L(1, x) = \mathrm{div}(x, x) = 1$ and $\mathrm{cond}_i^L(x, 0) = \mathrm{div}(0, 0) = 1$. Verified.
   - **Rules (`Trans`, `Sym`, `Subs`, plus congruence):** Preserved by universal identity $\equiv_L$ in a total algebra. Verified.

5. **Refutation at $\rho(x) = \varepsilon = 0 + 1\varepsilon \in L$:**
   - $\llbracket (\bot \mid x)_i \rrbracket_\rho = \mathrm{div}(0, \varepsilon) = 0$.
   - $\llbracket x \land x \rrbracket_\rho = \varepsilon^2 = 0$, so $\llbracket (\bot \mid x \land x)_i \rrbracket_\rho = \mathrm{div}(0, 0) = 1 \neq 0$.
   Hence $\mathfrak{MAC}' \nvdash (\bot \mid x \land x)_i \simeq (\bot \mid x)_i$. Completely airtight.

## 3. Verifier Execution

Command: `.venv/bin/python -B -W error -u targets/french-1812.11741-mac-completeness/verify.py`
Exit code: `0` (pure stdlib `fractions.Fraction`, zero floats). Output:
```text
CLOSURE_DIV_OK grid=17 d1=1026 d2=152 d3=968
AXIOMS_OK grid=17 a0_tree_swap_checks=6296
COUNTEREXAMPLE_AND_VALIDITY_OK models=500
ALL_CHECKS_PASSED
```
*(Independent Python cross-check also tested 10,000 random 6-tuples on a 23-element exact `Fraction` grid for closure, full 6-variable `swap`, `A0`, `(\bot \mid \top)_i = 0`, and `p = ite(p, 1, p)`.)*

## 4. Non-Blocking Notes (Printed `A2` & Auxiliary Script Discrepancies)

Because the proof in `COUNTEREXAMPLE.md` is completely symbolic and self-contained, none of the following invalidate the refutation:

1. **Literal printed `A2` (`AleatoryArxiv.tex:793`) vs. repaired `A2'`:** `TARGET.md:4,14` and `COUNTEREXAMPLE.md:106` transparently flag the unsound typo in printed `A2` and refute the intended sound system $\mathfrak{MAC}'$ (and any sound repair of `A2` constraining $p = (\bot \mid x)_i \in \{0, 1\}$). For completeness of the record, note that **printed** `A2` fails in $L$ (at $p = 0$), and in fact combining `A0`+`A4`+`never` (which gives $p = \mathrm{ite}(p, \top, p) = 2p - p^2$) with printed `A2` ($p = \mathrm{ite}(p, p, \lnot p) = 2p^2 - 2p + 1$) forces $p = 1$ in every commutative ring, which via `A0` at $x = \bot$ collapses $(z \mid c)_i$ to $\top$ (the unsound empty-distribution semantics, where $(\bot \mid x \land x)_i \simeq \top \simeq (\bot \mid x)_i$ holds trivially). Also `COUNTEREXAMPLE.md:9` briefly says "every axiom of $\mathfrak{AC}$ and **A0–A4**" before clarifying the `A2'` repair at `COUNTEREXAMPLE.md:106`.
2. **Grid-size prose mismatch:** `COUNTEREXAMPLE.md:144` states `verify.py` uses "a finite grid $G \subset L$ of 35 dual numbers covering $a_0 \in \{0, 1/3, 1/2, 2/3, 1\}$ and boundary/interior $a_1 \in \{-2, -1, 0, 1, 2\}$", and `verify.py:7` says "25-element grid", whereas `make_grid()` (`verify.py:84–106`) actually contains **17** elements (subset of those pairs plus $\pm 1/2$ at $a_0 \in \{0, 1\}$; the full valid Cartesian product is 21, or 23 with $\pm 1/2$).
3. **`boundary^4` description (`COUNTEREXAMPLE.md:147`):** Says `A0` is tested on "all boundary tuples containing $0, \varepsilon, 2\varepsilon, 1-\varepsilon, 1$"; in `verify.py:171–188` it tests `boundary^4` ($6^4 = 1296$ tuples with *all* four coordinates in a 6-element `boundary` list including $\frac{1}{2}\varepsilon$), plus 5,000 random tuples from $G^4$.
4. **Variable reuse in `swap` test (`verify.py:197–198`):** Writes `ite(x, ite(y, z, c), ite(y, s, x)) == ite(y, ite(x, z, s), ite(x, c, x))`, reusing `x` instead of a 6th distinct random variable (still a valid instance; full 6-variable `swap` is proved symbolically in `COUNTEREXAMPLE.md:94` and cross-checked independently above).
5. **Minor LaTeX macro (`COUNTEREXAMPLE.md:112, 120–123`):** Uses `\lsem`/`\rsem` (`stmaryrd`/`unicode-math` macro) instead of standard `\llbracket`/`\rrbracket`.
