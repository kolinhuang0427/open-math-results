# Blind Audit: `targets/bfks-1407.5336-cgc-k6`

- **Auditor:** `audit-b-2` (Pro, blind)
- **Date (UTC):** 2026-12-13
- **Verdict:** **PASS** (written proof, internally audited; independently verified by exact zero-float computation and exact Z3 QF_IDL SMT soundness checks)

## 1. Primary Source Verification (`arXiv:1407.5336v3`)

Checked directly against the arXiv TeX sources of Édouard Bonnet, Florent Foucaud, Eun Jung Kim, and Florian Sikora, *"Complexity of Grundy coloring and its variants"* (`arXiv:1407.5336v1`–`v3` / *COCOON 2015* / *Discrete Applied Mathematics* **243**:99–114, 2018):
- **Definitions (`intro.tex` L22–52):** Proper first-fit coloring along a connected vertex ordering $\sigma = (v_1, \dots, v_n)$ (every prefix $\{v_1, \dots, v_i\}$ induces a connected subgraph); $\mathrm{Connected Grundy Coloring}$ asks whether $\Gamma_c(G) \ge k$. Exact match with `TARGET.md` and `PROOF.md`.
- **Source reduction (`negative.tex` L408):** $\mathrm{3-SAT 3-OCC}$ (Papadimitriou 1994), each variable appears in at most $3$ clauses and not all with the same polarity (so each literal appears in at most $2$ clauses). Exact match with `PROOF.md` L21–23.
- **Open problem (`conclusions.tex` L19):** Verbatim match: *"Regarding $\mathrm{Connected Grundy Coloring}$, we showed that it remains $\mathsf{NP}$-complete even for $k=7$. As $\mathrm{Connected Grundy Coloring}$ is polynomial-time solvable for $k\leqslant 3$, its complexity status for $k=4,5,6$ remains open."*
- **Scope exclusions:** Honestly settles **$k = 6$** and explicitly leaves $k = 4$ and $k = 5$ open.

## 2. Line-by-Line Proof Audit

- **$\mathsf{NP}$ membership & construction (§1, L19–66):**
  - Polynomial-time verification of connected ordering and first-fit coloring $\ge 6$; any connected prefix achieving color $6$ extends to a full connected ordering on connected $G_\phi$ without altering earlier colors.
  - Exact vertex count $31 + 2n + 3m + \sum_{j=0}^{m-1} |C_j|$ ($6 + 2n$ in start-lock/variables/bridge, $m + 3 + (2m-1) + \sum|C_j|$ in clause chain/sentinels/copies, $9$ in valve $F$, $14$ in right target gadget), simple, connected, and exact neighborhood/degree bounds verified for every vertex (L60–65). Airtight.
- **Completeness (§2, L69–87):** Explicit connected ordering from any satisfying assignment $\tau$ verified step-by-step: every vertex has an earlier neighbor, literal copies $\ell_{j,r}$ take color $3$ iff $\tau(\lambda)=\mathsf{TRUE}$ (else $1$), every $c_j$ receives $4$, valve delivers $f_0(4)$, right gadget delivers $s_1(1), s_2(2), s_3(3), u_1(1), u_2(2), u_3(3), u_4(4), u_5(5), t(6)$. Airtight.
- **Soundness (§3, L91–159):**
  - *Claim 1 ($w^* \in \{t, u_5\}$, L95–105):* Every vertex outside $\{v, f_0, t, u_5\} \cup S \cup C_{\mathrm{cl}}$ has degree $\le 4$ (color $\le 5$). Every neighbor of $v$ has degree $\le 4$, hence color $\le 4$ while $v$ is uncolored ($\varphi(v) \le 5$). For $f_0$, non-$u_5$ neighbors have degree $\le 3$ (color $\le 3$ before $f_0$); if $u_5 \prec f_0$, removing $\{f_0, u_5\}$ isolates $D_1 = \{d_{1u5}\}$ and $D_2 = \{q_{2a}, d_{2u5}\}$ from $\{a_3, t\}$, forcing $\varphi(u_5) \le 3$ both when $v_1 \notin D_1 \cup D_2$ ($\le 2$ colored neighbors) and when $v_1 \in D_r$ ($\le 1$ colored neighbor), so $\varphi(f_0) \le 4$. Key property of $S$: no two $s_\alpha, s_\beta \in S$ take distinct colors $4 \le p < q$ (forces $u_4$ of color $4$ before $s_\beta$, forcing $s_\alpha \in \{1, 2, 3\}$, contradiction), which rules out color $6$ on both $C_{\mathrm{cl}}$ and $S$. Airtight.
  - *Claim 2 (Boundary colors, L107–120):* Both cases $w^* = t$ and $w^* = u_5$ (using Claim 1's $\varphi(f_0) \le 4$ and $N(a_3) \setminus \{u_5\}$ degree-$2$ bound $\varphi(a_3) \le 3$) uniquely pin $\varphi(a_3)=3, \varphi(f_0)=4, \varphi(u_4)=4, \varphi(u_3)=3, \{\varphi(u_1), \varphi(u_2)\}=\{1,2\}, \varphi(s_3)=3, \{\varphi(s_1), \varphi(s_2)\}=\{1,2\}$, and hence no $c_j \in C_{\mathrm{cl}}$ takes colors $1, 2,$ or $3$. Airtight.
  - *Claim 3 (Ordering lock, L122–138):*
    - (1) $\varphi(a_3)=3$ with $a_3 \prec u_5$ requires at least one of $\{a_1, a_2\}$ before $a_3$; cut-vertex $\{a_3\}$ forces $v_1 \in \{a_1, a_2, a_3\}$.
    - (2) $s^*$ (color $2$) cannot get color $1$ from $C_{\mathrm{cl}}, u_3, u_4,$ or $u_2$ (since $u_2 \prec t$ and $u_2 \neq v_1 \implies s_1 \prec u_2$), so gets it from $e_{1b}$ or $e_2$, forcing $f_0 \prec s^*$ across $\{f_0, s^*\}$; similarly $s_3(3)$ needs $\{e_{3a}, e_{3b}\}$ before $s_3$, forcing $f_0 \prec s_3$.
    - (3) $\varphi(f_0)=4$ with $f_0 \prec u_5$ requires an earlier $3$-neighbor; all 7 deg-$2$ neighbors have color $\le 2$ and $e_{3a}$ is adjacent to $s_3(3)$, forcing $f_c \prec f_0$; cutsets $\{f_{\mathrm{pre}}, f_0\}$ and $\{c_{m-1}, f_0\}$ force $c_{m-1} \prec f_{\mathrm{pre0}} \prec f_{\mathrm{pre}} \prec f_0$.
    - (4) Since $v_1 \in \{a_1, a_2, a_3\}$ and $c_{m-1} \prec f_0 \prec u_5$, cutsets $\{a_4, u_5\}$ and $\{v, u_5\}$ force $a_4$ then $v$ to be the first vertices outside $\{a_1, a_2, a_3\}$ and $\{a_1, a_2, a_3, a_4\}$, fixing $\varphi(a_4)=1$ and $\varphi(v)=2$. Airtight.
  - *Claim 4 (Clause-by-clause induction & assignment, L139–158):* Because $v \prec \ell_{j,r}$ with $\varphi(v)=2$, no $\ell_{j,r}$ gets color $2$. For minimal $c_{j^*} \in \{c_j, \dots, c_{m-1}\}$, if $j^* > j$ then both $c_{j^*-1}$ and $c_{j^*+1}$ (or $f_0$) are uncolored, cutting off $p_{j^*, a}, p_{j^*, b}, p_{j^*+1, a}$ (or $f_{\mathrm{pre0}}$), leaving only $\{s^0(1)\} \cup \{\ell_{j^*, r}\}$ (none of color $2$), contradicting $\varphi(c_{j^*}) \ge 4$ even if $s^0$ precedes $c_{j^*}$. Thus $j^* = j$, and the bridge $\{a_0, p_{0,b}\}$ (or $\{p_{j,a}, p_{j,b}\}$) stays at color $\le 2$ while $c_j$ is uncolored, forcing some $\ell_{j,r} \prec c_j$ of color $3$, which forces $\varphi(\lambda) = 1$, hence $\tau(\lambda) = \mathsf{TRUE}$ for every clause. Airtight.

## 3. Independent Zero-Float & Z3 Verification

Written and executed from scratch (pure `int` + independent exact QF_IDL Z3 SMT check, BEFORE inspecting `verify.py`):
1. **Invariants, cutsets, & completeness:** Built $G_\phi$ from scratch and verified exact $|V|$, simplicity, connectedness, all degree/neighborhood invariants, all 11+ cutsets in Claims 1–4 via BFS, and connected first-fit color $6$ at $t$ on 5 diverse SAT formulas ($m = 1..5$, $|V| = 37..70$).
2. **Independent Z3 QF_IDL soundness attack (exact edge-orientation + unique root + first-fit encoding, arbitrary $v_1 \in V$):**
   - Positive sanity check: SAT formula `(x0)` target `t` -> **`sat`**.
   - UNSAT `(x0) ∧ (¬x0)` (`|V| = 41`): **ALL 9/9** degree-$\ge 5$ targets returned **`unsat`**.
   - UNSAT `(x0 ∨ x1) ∧ (¬x0) ∧ (¬x1)` (`|V| = 48`): **ALL 10/10** degree-$\ge 5$ targets returned **`unsat`**.
3. **Target `verify.py` (inspected post-audit):** Pure `int` zero-float script; ran `.venv/bin/python -B -W error -u targets/bfks-1407.5336-cgc-k6/verify.py` -> `PASS`.

## 4. Minor Non-Blocking Notes

- `verify.py` L184–187 contains a harmless dead `swap_u1_u2` `else` branch identical to the `if` branch.
