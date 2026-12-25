# Gate 1 Independent Verification — `fernandez-duque-lmcs4702-q12-4-itl-inclusions`

**Verdict: `PASS`** (0 blocking defects; 1 tiny non-blocking summary-vs-script nit at `PROOF.md:208`)

## 1. Files, Dedup, and Hygiene

- Required files present: `TARGET.md`, `PROOF.md`, `verify.py`, `notes/novelty-audit-4.md`.
- No `CONTESTED.md`; `find targets/fernandez-duque-lmcs4702-q12-4-itl-inclusions/ \( -name "__pycache__" -o -name "*.pyc" \)` returned empty.
- Local dedup clean across `INDEX.md`, `RESULTS.md`, and `targets/` (sole hit for this paper: `INDEX.md:1123`).
- Prose hygiene clean (sole grep hit: `TARGET.md:3:owner: audit-4`); bare `status: candidate`, `owner: audit-4`, top-level `source`/`vor_url`/`license`/`identifiers`, `## Scope and Non-Claims`, and relative links only.

## 2. Primary Source Check

- Downloaded compiled VoR PDF (`https://lmcs.episciences.org/4702/pdf`, 35 pp., 562,306 bytes, HTTP 200) to `scratch/fd18/paper.pdf`.
- Verified pages 1–35 via `page_text` and pages 32, 33, and 35 via `page_image` (`high`):
  - Title, author, venue (*LMCS* **14**(3:3):1–35, 2018), header dates (`Submitted Apr. 24, 2017`, `Published Jul. 20, 2018`), DOI (`10.23638/LMCS-14(3:3)2018`), and colophon license p. 35 (`CC BY 4.0`, `https://creativecommons.org/licenses/by/4.0/`) match `TARGET.md`.
  - Question 12.4 (p. 32), Figure 9 (p. 33), Definition 3.1/3.3 (p. 7), Example 3.6 & Lemma 3.7 (p. 8), Definitions 5.1–5.3 & Example 5.6 (pp. 12–14), Lemmas 7.4–10.4 (pp. 18–26), Proposition 11.3, Theorem 11.9, and Definition 11.11 (pp. 28–29) match `TARGET.md` and `PROOF.md` verbatim. (Minor note: Fig. 7 arrows on p. 29 were checked via `Example 11.7` text and `verify.py` rather than `page_image`.)

## 3. Hand Audit of Proof (`PROOF.md`)

- **Part 1 ($\mathrm{ITL}^e_\diamond \not\subseteq \mathrm{ITL}^r_\diamond$, hence $\mathrm{ITL}^e \not\subseteq \mathrm{ITL}^r$):**
  - Validity of $\varphi_{3.6} = \forall(\sim p \lor \diamond p) \Rightarrow (\sim \diamond p \lor \diamond p)$ in $\mathrm{ITL}^e_\diamond$ verified directly via monotonicity of $f_A$.
  - Countermodel $(X, f_X)$ in $(\mathbb{R}^2, \|\cdot\|_\infty)$: pairwise distinctness, isolation radius $\frac{1}{k(k+1)}$, exact period $2k$ (hence Poincaré recurrent), all 5 cases of $\|f_X(z)\|_\infty \le 2\|z\|_\infty$ and analogous $f_X^{-1}$ bound (hence homeomorphism), and discrete probability measure $\pi(\{(0,0)\}) = 1/2$, $\pi(\{p_{k,j}\}) = \frac{1}{k \cdot 2^{k+2}}$ (sum $= 1$, strictly positive on nonempty opens, preserved by bijection $f_X$).
  - Valuation $U = \{p_{k,k} : k \ge 1\}$ (open): $\llbracket \diamond p \rrbracket^X = |X|\setminus\{(0,0)\}$, $(0,0) \in \llbracket \sim p \rrbracket^X$ (via $B_{1/2}(0,0)$), $\llbracket \forall(\sim p \lor \diamond p) \rrbracket^X = |X|$, $\llbracket \sim \diamond p \rrbracket^X = \{(0,0)\}^\circ = \emptyset$ (since $p_{k,0} \to (0,0)$), so $\llbracket \varphi_{3.6} \rrbracket^X = |X|\setminus\{(0,0)\} \neq |X|$.
- **Part 2 ($\mathrm{ITL}^e \subsetneq \mathrm{ITL}^m$ and $\mathrm{ITL}^e_\diamond \subsetneq \mathrm{ITL}^m_\diamond$):**
  - **Lemma 3.1 ($\exists$-elimination):** exact by Lemma 3.7 (p. 8).
  - **Lemma 3.2 (Minimal $\Box$-Dichotomy, Local Fixed-Point, Density):** If $V = \llbracket \Box \alpha \rrbracket^X \neq \emptyset$, for $x \in \bigcap_n f_X^{-n}(U)$ pick $m$ with $f_X^m(x) \in V$ (Prop. 11.3); open $N = f_X^{-m}(V) \cap \bigcap_{n<m} f_X^{-n}(U)$ witnesses $x \in V$. Hence $V = U \cap f_X^{-1}(V)$ and $f_X(V) \subseteq V$ in all cases, and $V \neq \emptyset \implies \overline{V} = |X|$ by minimality.
  - **Lemma 3.3 ($\Box$-extended $Q = X/\Sigma$):** Checked every cited lemma in §§7–10 (`7.4, 7.6, 7.9, 8.2, 8.4, 9.2, 9.4, 9.6, 9.7, 9.10, 9.12, 10.1, 10.2, Prop. 10.3, Prop. 10.4`): all rely solely on finite $\Sigma$, open truth sets, honesty, continuity of $f_X$, and abstract sensibility (clause (4) holds by Lemma 3.2(2)). Forward confluence of $S_Q$ holds by Lemma 7.4(2), Lemma 9.4(2), and continuity of $\chi^*$.
  - **Lemma 3.4 ($m_{\max}$, reachability, witness loop $L$):** $W_1 = \bigcap_{\psi \in \Phi_{\max}} \llbracket \psi \rrbracket^X$ is nonempty open with constant type $\Phi_{\max}$; $\partial \Phi_{\max} = \emptyset$, so $m_{\max} = [\Phi_{\max}; \emptyset] \in I_\Sigma$ is minimal; $\zeta = \{m_{\max}\} \times W_1$ is a simulation so $W_1 \subseteq \chi_0^*(m_{\max})$. By Lemma 9.7 (p. 23) and continuity of $\chi^*$, $v \chi_0^* z \in W_1 \implies v = m_{\max}$. Universal reachability, nontrivial loop (via $f_X(z_0)$ entering $W_1$), $\Box \alpha$ dichotomy (dense $\implies \Box \alpha \in \Phi_{\max}$; empty $\implies W_1 \not\subseteq \bigcap_n f_X^{-n}\llbracket \alpha \rrbracket^X$ gives $u_\alpha$), and $\diamond \psi$ loops all follow cleanly.
  - **Lemma 3.5 (Countable Alexandroff unwinding $A$ & Truth Lemma):** $|A|$ is countable (parameterized by $(r, w_0, \dots, w_{r-1})$), shift-closed (with $r'=P-1$ when $r=0$), monotone, down-set open valuation, surjective at coordinate $0$. Down-Shadow Lemma holds by forward confluence + leaf collapse $v_r \preceq_Q m_{\max} \implies v_r = m_{\max}$ (including $r = 0$). Truth Lemma holds for every connective ($\bot, p, \land, \lor, \Rightarrow, \circ, \diamond, \Box, \forall$): in particular, for $\Box \alpha \notin \ell_Q(w_0)$, if $\llbracket \Box \alpha \rrbracket^X = \emptyset$ then $L$ visits $u_\alpha$ at some $k \in \{r, \dots, r+P-1\}$, and if $\llbracket \Box \alpha \rrbracket^X \neq \emptyset$ then $\Box \alpha \in \ell_Q(w_r)$ ($r \ge 1$) and backward induction via $\Box$-sensibility forces some $k \in \{0, \dots, r-1\}$ with $\alpha \notin \ell_Q(w_k)$.
  - **Strictness:** $\exists p \Rightarrow \diamond p \in \mathrm{ITL}^m_\diamond \setminus \mathrm{ITL}^e_\diamond$ (Thm. 11.9, refuted on $2$-point discrete identity model).

## 4. Clean-Room & `verify.py` Audit

- **Clean-room script** (`scratch/check_fd18.py`, written and run before reading `verify.py`): verified exact integer geometry/isolation/2-Lipschitz/periodicity of $(X, f_X)$ for $k \le 25$ (isolation pairs $k \le 12$), exhaustive $\varphi_{3.6}$ validity and Lemma 3.2 on all finite Alexandroff dynamical systems $n = 1..3$, and Down-Shadow leaf collapse on the $3$-world irrational-rotation quasimodel. Output (exit `0`):
  - `FINITE_ALEX_OK models={1: 1, 2: 10, 3: 225} minimal={1: 1, 2: 3, 3: 29}`
  - `CLEAN_ROOM_FD18_OK`
- **Finder `verify.py` (562 lines):** read in full.
  - External AST audit: `IMPORTS: ['ast', 'itertools']`, `EXT_AST_HITS: []` (zero `float`/`complex`/`Decimal`/`Fraction`/`Div`/`FloorDiv`/`Mod`/`Pow`/`pow`/`round`/`divmod`/`eval`/`exec`/`compile`/`__import__`).
  - Execution (`.venv/bin/python -B -W error -u targets/fernandez-duque-lmcs4702-q12-4-itl-inclusions/verify.py`): exit `0`, printing `[OK] Suite 1..4` (`930 cycle points`, `1254 finite Alexandroff models`, `157 minimal models` + `Fig. 7 system m (12 opens)`, `9 unwound paths` + Example 5.6 contrast), `ALL VERIFICATION CHECKS PASSED.`

## 5. Minor Non-Blocking Nit

1. `PROOF.md:208` (Verification Summary §4 item 4): states Suite 4 verifies *"$\Box$-sensibility, $m_{\max}$ leaf collapse, witness loop $L$, Down-Shadow Lemma, and Truth Lemma on finite-horizon Alexandroff unwindings"*. Strictly, `verify.py` Suite 4 checks $\Box$- and $\diamond$-sensibility, $m_{\max}$ leaf collapse, witness loop $L$ coverage (`any("p" not in ...)`, `any("q" not in ...)`, `any("p" in ...)`), and the Down-Shadow Lemma, without running a separate recursive Truth Lemma evaluator over the unwound paths. (Harmless prose over-summary; Truth Lemma is proved completely by hand in Lemma 3.5(3).)
