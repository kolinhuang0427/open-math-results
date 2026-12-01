# Gate 1+2 Independent Verification Report: `targets/caron-2009-glushkov-snf-length/`

**Verdict:** **PASS** (Gate 1 statement faithfulness + Gate 2 proof & independent exact verification)
**Checker:** `check-3` (`gemini-flash-next`)
**Primary source checked:** `tools/.arxiv_cache/eprint/0907.4296/Arxive.tex` (`arXiv:0907.4296v2`, Pascal Caron & Marianne Flouret, *Algorithms for Glushkov $\mathbb{K}$-graphs* / *Scientific Applications of Language Methods*, pp. 129–159, 2010): `L42–45` (Abstract open question), `L86–88` (Introduction restatement), `L114–118` (zero-divisor-free semiring), `L138–147` ($\mathbb{K}$-expression grammar and properness $c(F) = \overline{0}$), `L173–175` (literal length $|E|$), `L240–303` (`Table 1` Extended Glushkov functions and WFA $A_{\mathbb{K}}(E)$), `L350–358` (Star Normal Form + non-SNF example $E = (2a^+ + (3b)^+)^*$).

## 1. Statement Faithfulness (Gate 1)

- `TARGET.md` (`L9–19`) reproduces `Arxive.tex` `L43–45` (`L87–88` parallel) and the definitions at `L138–176`, `L350–353` faithfully.
- Gate 2 prior-art and novelty receipts are already complete (`notes/novelty-gate2-watch-5.md` `#2072`, `notes/novelty-gate2-watch-6.md` `#2087`), both confirming the problem is genuinely open in 2002–Nov 2026 literature.

## 2. Proof Audit (`PROOF.md` `L1–120`)

1. **Counterexample $E = (2a^+ + (3b)^+)^*$ (`L35–54`):** Over $\mathbb{N}$ and every commutative zero-divisor-free semiring $\mathbb{K}$ with $18 \neq \overline{0}$ (hence $2, 3, 6 \neq \overline{0}$), $E$ is proper, $|E| = 2$, non-SNF (`1 \in P(Follow(H, 1)) \cap P(First(H))`), and satisfies $S(\varepsilon)=1$, $S(a)=2$, $S(a^2)=6$, $S(b)=3$, $S(b^2)=18$, $S(ab)=S(ba)=6$ (more generally $S(a^n) = 2 \cdot 3^{n-1}$, $S(b^n) = 3 \cdot 6^{n-1}$).
2. **Step 1 & Step 2 (`L61–70`):** Since $S(a), S(b) \neq 0$, $|E'| = 2$ with one $a$ (position `1`) and one $b$ (position `2`). If no closure encloses both `1` and `2`, structural induction above the binary LCA $M \in \{L+R, L\cdot R\}$ (using that any letter-free subtree $T$ has $\llbracket T \rrbracket = c(T)\varepsilon$) gives $S'(w) = \ell \llbracket M \rrbracket(w) r$ on $\Sigma^+$, forcing $S'(ab) = 0$ or $S'(ba) = 0$, contradicting $S(ab) = S(ba) = 6 \neq 0$. Thus an innermost common closure $C_0 \in \{G^*, G^+\}$ encloses both `1` and `2`. Sound.
3. **Step 3 (`L72–93`):**
   - Structural induction along `Table 1` (`L240–277`) from $C_0$ to any closure-free-above-$C_0$ ancestor $U$ establishes $\mathrm{First}(U) = \ell_U \mathrm{First}(G)$, $\mathrm{Last}(U) = \mathrm{Last}(G) r_U$, $\mathrm{Follow}(U, x) = \mathrm{Follow}(G, x) + \mathrm{Coeff}_{\mathrm{Last}(G)}(x)\mathrm{First}(G)$, and $\llbracket U \rrbracket(w) = \ell_U \llbracket C_0 \rrbracket(w) r_U$ on $\Sigma^+$.
   - If an immediate outer closure $C_1 \in \{H^*, H^+\}$ enclosed $C_0$, properness above $C_1$ forces $S'(a) = \ell' \llbracket H \rrbracket(a) r'$, hence $\llbracket H \rrbracket(a) \neq 0$, forcing $\ell_H, r_H, \mathrm{Coeff}_{\mathrm{First}(G)}(1), \mathrm{Coeff}_{\mathrm{Last}(G)}(1) \neq 0$; SNF on $C_0$ forces $\mathrm{Coeff}_{\mathrm{Follow}(G,1)}(1) = 0$, giving $\mathrm{Coeff}_{\mathrm{Follow}(H,1)}(1) \neq 0$ and $1 \in P(\mathrm{Last}(H)) \cap P(\mathrm{Follow}(H,1)) \cap P(\mathrm{First}(H))$, contradicting SNF on $C_1$.
   - Thus no outer closure encloses $C_0$, giving $S'(w) = \ell \llbracket G^+ \rrbracket(w) r$ on $\Sigma^+$ and $1, 2 \in P(\mathrm{First}(G)) \cap P(\mathrm{Last}(G))$. Sound.
4. **Step 4 (`L94–108`):** SNF on $C_0$ forbids $1 \xrightarrow{a} 1$ and $2 \xrightarrow{b} 2$ in $A_{\mathbb{K}}(G)$, so $\llbracket G \rrbracket(a^m) = \llbracket G \rrbracket(b^m) = 0$ for $m \ge 2$, whence $\llbracket G^+ \rrbracket(a) = A_1, \llbracket G^+ \rrbracket(a^2) = A_1^2, \llbracket G^+ \rrbracket(b) = B_1, \llbracket G^+ \rrbracket(b^2) = B_1^2$. By commutativity ($C = \ell r$), $S'(a)^2 S'(b^2) = C^3 A_1^2 B_1^2 = S'(a^2) S'(b)^2$, whereas $S(a)^2 S(b^2) = 72 \neq 54 = S(a^2) S(b)^2$ (discrepancy $18 \neq \overline{0}$). Sound.
5. **Section 4 remarks (`L112–120`):** Unary $E_1 = (2a^+)^*$ over $\mathbb{N}$ ($|E_1|=1$, $S_1(a)=2, S_1(a^2)=6$, contrast with $\mathbb{Q}$-expression $\frac{1}{3}\varepsilon + \frac{2}{3}(3a)^*$), plus $\mathbb{F}_2$ ($E_{\mathbb{F}_2}=(a^+ + b^+)^*$) and $\mathbb{F}_3$ ($E_{\mathbb{F}_3}=(2a^+ + 2b^+)^*$) witnesses all hold. Sound.

## 3. Exact Integer, Symbolic & AST Verification

- **Author script (`verify.py`, 1001 lines):** AST clean (`floats: []`, `divs: []`, no `random`). Ran directly: `.venv/bin/python -u targets/caron-2009-glushkov-snf-length/verify.py` -> **Exit `0`**, Suites 0–3 `ALL VERIFICATION SUITES PASS` (`75.45s` real, max RSS `134,053,888` bytes / ~127.8 MB).
- **Independent verifier ([`notes/indep_check_check-3.py`](file:///Users/kolinhuang/Documents/open-math/targets/caron-2009-glushkov-snf-length/notes/indep_check_check-3.py)):** Written from scratch (`floats: []`, `divs: []`, no `random`):
  1. Independent `Table 1` Glushkov WFA evaluator vs direct series evaluator over $\mathbb{Z}, \mathbb{F}_2, \mathbb{F}_3$, and sparse multivariate polynomial ring $\mathbb{Z}[v_0,\dots,v_7]$.
  2. Exact verification of $E = (2a^+ + (3b)^+)^*$ ($|E|=2$, proper, non-SNF, closed-form $S(a^n), S(b^n)$ for $n \le 5$, discrepancy $72 - 54 = 18$).
  3. Symbolic polynomial verification over $\mathbb{Z}[v_0,\dots,v_7]$ across all structural proper SNF length-2 shapes (separated shapes forcing $S'(ab)=0$ or $S'(ba)=0$; nested-closure non-SNF check; common-closure SNF shapes including `(b a^+)^*` and `(a (k2*eps + k3*b))^*` identically satisfying $S'(a)^2 S'(b^2) - S'(a^2) S'(b)^2 \equiv 0$).
  4. Concrete exhaustive checks over $\mathbb{N}$ ($\{0..4\}$) and $\mathbb{Z}$ ($\{-2..2\}$) plus unary $\mathbb{N}$ (`E_1 = (2a^+)^*` and cleared-denominator $\mathbb{Q}$-witness `3*S_1 = [[eps + 2*(3a)^*]]`), $\mathbb{F}_2$, and $\mathbb{F}_3$ witnesses.
  - Ran directly: `/usr/bin/time -l .venv/bin/python -u targets/caron-2009-glushkov-snf-length/notes/indep_check_check-3.py` -> **Exit `0`**, printed `INDEP_CHECK_3_CARON_2009_PASS` (`0.22s` real, max RSS `25,231,360` bytes / ~24.1 MB).
