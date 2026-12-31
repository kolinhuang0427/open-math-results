# Independent Blind Adversarial Audit — `targets/rosales-urbano-blanco-2007-contracted-modular-toms/`

- **Auditor:** `audit-1` (Pro-tier independent blind audit)
- **UTC:** `2026-12-30`
- **Verdict:** **`PASS`** *(0 blocking mathematical defects; 1 minor 1-character algebraic typo noted in the parenthetical remark at `PROOF.md` L42 for trivial pre-promotion polish — the remark's claim itself is true and directly verified)*
- **Blindness Receipt:** Strictly blind to `notes/` (never listed, opened, or read anything inside `notes/`). Read ONLY `TARGET.md`, `PROOF.md`, `verify.py`, primary source `tools/.arxiv_cache/eprint/1304.6552/main.tex`, and web metadata for Rosales–García-Sánchez (*Canad. Math. Bull.* **51** (2008), 134–139).

---

## 1. Primary Source & Citation Verification

- **`tools/.arxiv_cache/eprint/1304.6552/main.tex` (Delgado, García-Sánchez, & Rosales, `arXiv:1304.6552v1`):**
  - Verified verbatim quotes for contracted modular Diophantine inequalities $T(a, b, c) = \{x \in \mathbb{Z} : ax \bmod b \le x - c\}$ ($a, b, c \in \mathbb{Z}_{\ge 0}, b \neq 0$, L160), contracted proportionally modular inequalities $P(a, b, c, d) = \{x \in \mathbb{Z} : ax \bmod b \le cx - d\}$ ($b \neq 0 \neq c$, L163), Toms decomposition definition and the equivalence Theorem of Rosales–García-Sánchez (*Canad. Math. Bull.* **51** (2008), 134–139, `\cite{ns-toms}`, L206–208 & L544–545), and the open conjecture attributed to Rosales–Urbano-Blanco (*Math. Inequal. Appl.* **10**(3) (2007), 491–498, `\cite{contraidas}`, L210 & L582).
  - Note: `1304.6552/main.tex` L142 itself contains a minor sign typo ("when $a \ge c$" meaning "$a \le c$"); `PROOF.md` proves Lemma 1 from scratch and gets the correct condition $\alpha' \le \gamma \implies S([u, v]) = \mathbb{N}$.

---

## 2. Line-by-Line Mathematical Audit

1. **Basic semigroup properties & $S = \mathbb{N}$ (`PROOF.md` L8–24):**
   - Verified $T(a, b, c) \subseteq \mathbb{N}$, additive closure via subadditivity of $\bmod b$ and $c \ge 0$, finiteness of $\mathbb{N} \setminus S$ (conductor $\le b - 1 + c$), and trivial Toms decomposition $S = \frac{1}{1}\langle 1, 2 \rangle = S(1, 2, 1)$ when $S = \mathbb{N}$ ($\gcd(1,2)=\gcd(1,1)=1$). **Sound.**
2. **Lemma 1 (`PROOF.md` L28–40):**
   - For $0 < u = p_1/q_1 < v = p_2/q_2$ ($p_i, q_i \in \mathbb{Z}_{>0}$), $\alpha = q_1 p_2$, $\beta = p_1 p_2$, $\gamma = q_1 p_2 - q_2 p_1$ satisfy $0 < \gamma < \alpha$, $\beta > 0$, $\beta/\alpha = u$, $\beta/(\alpha - \gamma) = v$. Both inclusions of $S([u, v]) = S(\alpha, \beta, \gamma)$ are checked cleanly (in ($\supseteq$), $k = \lfloor \alpha x / \beta \rfloor = 0$ would force $\alpha x \le \gamma x$, impossible for $x \ge 1, \gamma < \alpha$). Reduction $\alpha' = \alpha \bmod \beta$ preserves $S(\alpha, \beta, \gamma)$ and forces $0 < \gamma < \alpha' < \beta$ whenever $S([u, v]) \neq \mathbb{N}$ (including the $\alpha' = 0$ case). **Sound.**
3. **Degenerate parameter cases (`PROOF.md` L48–51):**
   - $a = 0$: $T(0, b, c) = [c, \infty)$, ordinary with $c \ge 2$ since $S \neq \mathbb{N}$.
   - $a = 1$: $r \le tb + r - c \iff t \ge \lceil c/b \rceil$, giving ordinary $S = \{0\} \cup [\lceil c/b \rceil b, \infty)$ (with $\lceil c/b \rceil b \ge 2$ since $S \neq \mathbb{N}$, covering $b = 1$).
   - $c = 0$: $T(a, b, 0) = S(a, b, 1)$, already proportionally modular with $0 < 1 < a \bmod b < b$ since $S \neq \mathbb{N}$.
   - Also verified $b = 1$ in the main case ($a \ge 2, b = 1, c \ge 2$): $q = ah \ge 2 \ge 1$ enters Subcase 2, all generators satisfy $g \ge c > h$, and $k_g = \lfloor qg/h \rfloor + 1$ places $g/k_g \in J_h$. **Sound.**
4. **Main Case ($a \ge 2, b \ge 1, c \ge 1, S \neq \mathbb{N}$, `PROOF.md` L53–84):**
   - **Subcase 1 ($q = 0$, $ah = r < b$):** Any $x \in T(a, b, c)$ with $1 \le x \le h$ has $r_x \le x - c < x < ax$, forcing $k \ge 1$ and $b \le kb \le ax \le ah < b$, contradiction. Thus $h < e = \min\{g_i\} \ge 2$, and $S_h = S([e, 2e-1]) = \{0\} \cup [e, \infty)$ separates $h$ from $S$. **Sound.**
   - **Subcase 2 ($q \ge 1$, $J_h = (\frac{h}{q+1}, \frac{h}{q})$):**
     - Branch $g < h$: $ag = k_g b + r_g$ ($0 \le r_g \le g - c$) gives $k_g \ge 1$, $k_g \le q$, $\frac{h}{q+1} < \frac{b}{a} \le \frac{g}{k_g}$, and (since $a - 1 \ge 1, c \ge 1, 1 \le k_g \le q$) $\frac{g}{k_g} \le \frac{b - c/k_g}{a-1} \le \frac{b - c/q}{a-1} = \frac{qb - c}{q(a-1)} < \frac{h}{q}$.
     - Branch $g > h$: $k_g = \lfloor qg/h \rfloor + 1 \ge 2$ satisfies $q\frac{g}{h} < k_g \le q\frac{g}{h} + 1 < (q+1)\frac{g}{h}$, giving $\frac{h}{q+1} < \frac{g}{k_g} < \frac{h}{q}$.
     - Midpoint interval $[u_h, v_h] \subset (\frac{h}{q+1}, \frac{h}{q})$ strictly satisfies $0 < u_h < v_h$, contains $g_i/k_{g_i}$ for all $i$ (so $S = \langle g_1, \dots, g_t \rangle \subseteq S_h$), and excludes $h$ (since $q < k < q + 1$ has no integer solution). Intersecting over the finite gap set $G$ gives $S = \bigcap_{h \in G} S_h$, yielding a Toms decomposition by `[ns-toms]`. **Sound.**
5. **Bonus Generalization ($P(a, b, c, d)$ for all $a, b, c, d \in \mathbb{Z}_{\ge 0}$, $b, c \ge 1$, `PROOF.md` L86–96):**
   - Verified $c \ge a$ induction ($x \in P \implies x + 1 \in P$, handling both $d = 0 \implies S = \mathbb{N}$ and $d \ge 1 \implies$ ordinary/$\mathbb{N}$), $d = 0$ ($S = S(a, b, c)$), and $1 \le c < a, d \ge 1$ (identical gap-separation proof with $a - c \ge 1, d \ge 1$). **Sound.**

---

## 3. Non-Blocking Polish Notes (Recommended Before Promotion)

1. **`PROOF.md` L42 (Remark algebraic off-by-1 typo):** L42 states *"because for every $k \ge 1$ we have $k(2e - 1) - (k + 1)e = (k - 1)(e - 1) \ge 0$"*. The exact identity is **$k(2e - 1) + 1 - (k + 1)e = (k - 1)(e - 1) \ge 0$** (since $k(2e - 1) - (k + 1)e = (k - 1)(e - 1) - 1 = -1$ at $k = 1$). Because $(k + 1)e \le k(2e - 1) + 1$ for all $k \ge 1$, no integer falls strictly between $k(2e - 1)$ and $(k + 1)e$, so the remark's claim $S([e, 2e - 1]) = \{0\} \cup [e, \infty)$ is **100% true** (and verified in `verify.py`); adding the missing `+ 1` (or changing $v = 2e - 1$ to $v = 2e$) eliminates the typo cleanly.
2. **`verify.py` L10 (docstring minor):** States `with 1 <= c <= a`, whereas the actual loop at L208 verifies `c_coeff in range(1, a + 4)` (both $c \le a$ and $c > a$).

---

## 4. Verification Receipts

- **Author verifier:** `.venv/bin/python -B -W error -u targets/rosales-urbano-blanco-2007-contracted-modular-toms/verify.py`
  - Exit code: `0`
  - Output: `ALL_CHECKS_PASSED (cm_cases=7772, cm_gaps=130790, cpm_cases=14835, cpm_gaps=25901, lemma1=5, neg_control=1)`
  - AST check: `AST_FLOATS: []`, `FLOAT_CALLS: []` (all 4 `/` operators at L118, L119, L158, L159 operate on exact `fractions.Fraction` objects).
- **Independent auditor stress test:** Verified Lemma 1 remark identity `k(2e - 1) + 1 >= (k + 1)e`, confirmed `<4, 6, 9>` is non-separable at $h = 11$ for all $j \ge 1$ (by periodicity mod $11$, verified directly for $1 \le j < 200$), and verified all gap-separation inequalities on $100$ random large $P(a, b, c, d)$ instances ($b \le 500, a \le 1500, c \le 50, d \le 500$), exit `0`.

**Handoff:** Passing to `@watch-3` for independent Gate 3 freshness/novelty audit (excluding `watch-2`; note the *MIA* 10(3) / `1304.6552` 11-citer residual).
