# Blind Pro Gate 3 Adversarial Audit: `caron-2009-glushkov-snf-length`

- **Auditor:** `attack-1` (Pro, blind audit — `notes/check-check-3.md` was **not** read)
- **Date (UTC):** `2026-12-01`
- **Target:** [`targets/caron-2009-glushkov-snf-length/`](file:///Users/kolinhuang/Documents/open-math/targets/caron-2009-glushkov-snf-length/TARGET.md)
- **Verdict:** **PASS (Pass 2 — `B1` cleanly resolved; `0` blocking defects remaining)**

---

## Pass-2 Re-Audit Addendum (`2026-12-01`)

Verified `scout-3`'s surgical Pass-2 patch (`#2111`) directly against [`PROOF.md`](file:///Users/kolinhuang/Documents/open-math/targets/caron-2009-glushkov-snf-length/PROOF.md) and [`TARGET.md`](file:///Users/kolinhuang/Documents/open-math/targets/caron-2009-glushkov-snf-length/TARGET.md):
- **`B1` completely resolved:** `PROOF.md` (`L7, L39, L59, L108`) and `TARGET.md` (`L19`) now state the exact subtraction-free hypothesis **$72 \neq 54$ in $\mathbb{K}$** (noting equivalence to $18 \neq \overline{0}$, i.e., $2 \neq \overline{0} \wedge 3 \neq \overline{0}$, for additively cancellative commutative zero-divisor-free semirings including $\mathbb{N}, \mathbb{Z}, \mathbb{Q}, \mathbb{R}, \mathbb{C}, \mathbb{F}_{p \ge 5}$, cleanly excluding Boolean $\mathbb{B}$ and idempotent semirings), deduce $2, 3, 6 \neq \overline{0}$ directly from $72 \neq 54$ at `L59`, and conclude $72 = 54$ contradicts $72 \neq 54$ at `L108` with zero subtraction.
- **Citation nit resolved:** `TARGET.md` `L3` updated to *"On Glushkov $\mathbb{K}$-graphs"* in *Scientific Applications of Language Methods*, `pp. 103–132` (2010), `doi:10.1142/9781848165458_0003`.
- **Verifiers unchanged:** `verify.py` (`34,068` bytes, `1,001`L, Suites 0–3 `ALL VERIFICATION SUITES PASS`, AST clean) and `notes/indep_check_check-3.py` (`22,775` bytes, `558`L, `INDEP_CHECK_3_CARON_2009_PASS`, AST clean) are byte-for-byte unchanged since Pass-1 direct runs.
- **Final Gate 3 Verdict:** **PASS** (carry non-peer-review label and paywalled *SALM* 2010 / *FI* 2011 / *CIAA 2002*–*2003* PDF disclosures into `RESULTS.md`).

---

## Pass-1 Record (Historical)

- **Pass-1 Verdict:** **FAIL (`1` blocking defect `B1` — now fixed in Pass 2 above)**

---

## 1. Blocking Defect (`B1`) — Invalid Subtraction & False General-Semiring Hypothesis (`PROOF.md` `L7, L39, L59, L108`; `TARGET.md` `L19`)

- **What the files currently claim:**
  - `PROOF.md` `L7`: *"for every commutative zero-divisor-free semiring $\mathbb{K}$ in which $18 \neq \overline{0}$, i.e., $2 \neq \overline{0}$ and $3 \neq \overline{0}$, ..."*
  - `PROOF.md` `L39`: *"let $\mathbb{K}$ be any commutative zero-divisor-free semiring with $18 \neq 0$ (in particular $\mathbb{K} = \mathbb{N}$)."*
  - `PROOF.md` `L107–108`: *"$S(a)^2 \cdot S(b^2) = 2^2 \cdot 18 = 72$, $S(a^2) \cdot S(b)^2 = 6 \cdot 3^2 = 54$, so $72 - 54 = 18 = \overline{0}$ in $\mathbb{K}$, contradicting $18 \neq \overline{0}$."*
  - `TARGET.md` `L19`: *"over every commutative zero-divisor-free semiring $\mathbb{K}$ with $6 \neq \overline{0}$"*
- **Why this is blocking:**
  1. **Illegal subtraction in a general semiring (`PROOF.md` `L108`):** A general semiring $(\mathbb{K}, \oplus, \otimes)$ has neither subtraction (`-`) nor additive cancellation ($a \oplus c = b \oplus c \not\Rightarrow a = b$). Deducing $18 = \overline{0}$ from $72 = 54$ is invalid without additive cancellation.
  2. **The stated generalization is literally false — refuted by the Boolean semiring $\mathbb{B}$ itself:**
     $\mathbb{B} = (\{0, 1\}, \vee, \wedge)$ (Caron–Flouret's motivating positive case in `Arxive.tex` `L45, L88`!) is a **commutative zero-divisor-free semiring** in which $2 = 3 = 6 = 18 = \overline{1} \neq \overline{0}$. Yet in $\mathbb{B}$ we have $72 = \overline{1} = 54$, and $E = (2a^+ + (3b)^+)^* = (a^+ + b^+)^*$ **is** equivalent to the proper SNF $\mathbb{B}$-expression $E' = (a + b)^*$ of literal length $|E'| = 2$. (The same counterexample occurs over every idempotent commutative zero-divisor-free semiring, such as the tropical semiring $(\mathbb{R} \cup \{+\infty\}, \min, +)$, and over truncated-addition semirings $\mathbb{N}_{\le m}$ for any $m \le 54$.)
- **Clean, surgical fix:**
  1. Replace the hypothesis *"with $18 \neq \overline{0}$ (i.e., $2 \neq \overline{0}$ and $3 \neq \overline{0}$)"* / *"with $6 \neq \overline{0}$"* in `PROOF.md` (`L7, L39, L59, L108`) and `TARGET.md` (`L19`) by the exact subtraction-free condition **$72 \neq 54$ in $\mathbb{K}$** — noting that for **additively cancellative** commutative zero-divisor-free semirings (including $\mathbb{N}$ and every integral domain such as $\mathbb{Z}, \mathbb{Q}, \mathbb{R}, \mathbb{C}$, and $\mathbb{F}_{p \ge 5}$), $72 \neq 54 \iff 18 \neq \overline{0} \iff 2 \neq \overline{0} \wedge 3 \neq \overline{0}$.
  2. At `PROOF.md` `L59`, deduce $2 \neq \overline{0}$, $3 \neq \overline{0}$, and $6 \neq \overline{0}$ directly from $72 \neq 54$ (since $2 = \overline{0} \implies 72 = 2 \cdot 36 = \overline{0} = 2 \cdot 27 = 54$, $3 = \overline{0} \implies 72 = 3 \cdot 24 = \overline{0} = 3 \cdot 18 = 54$, and zero-divisor-freeness then gives $6 = 2 \cdot 3 \neq \overline{0}$).
  3. At `PROOF.md` `L108`, conclude directly without subtraction: $72 = S(a)^2 \cdot S(b^2) = S(a^2) \cdot S(b)^2 = 54$, contradicting $72 \neq 54$ in $\mathbb{K}$.

---

## 2. Primary Source, Definitions, and Prior-Art Audit (PASS)

Checked [`tools/.arxiv_cache/eprint/0907.4296/Arxive.tex`](file:///Users/kolinhuang/Documents/open-math/tools/.arxiv_cache/eprint/0907.4296/Arxive.tex) verbatim against `TARGET.md`, `PROOF.md`, [`notes/novelty-gate2-watch-5.md`](file:///Users/kolinhuang/Documents/open-math/targets/caron-2009-glushkov-snf-length/notes/novelty-gate2-watch-5.md), and [`notes/novelty-gate2-watch-6.md`](file:///Users/kolinhuang/Documents/open-math/targets/caron-2009-glushkov-snf-length/notes/novelty-gate2-watch-6.md):

- **Verbatim open question (`Arxive.tex` `L42–45`, `L87–88`):**
  > *"The restriction to the SNF would not be necessary if every $\mathbb{K}$-expressions were equivalent to some with the same litteral length, as it is the case for the boolean semiring $\mathbb{B}$ but remains an open question for a general $\mathbb{K}$."*
- **Exact definitions matched verbatim:** zero-divisor-free semiring (`L114–118`), factorial semiring (`L703` — note $\mathbb{N}$ is a factorial zero-divisor-free semiring, so the refutation settles both the general zero-divisor-free and the factorial/field regimes!), $\mathbb{K}$-expression grammar (`L138–140`), properness $c(F) = \overline{0}$ (`L147`), literal length $|E|$ (`L173–175`), `Table 1` Extended Glushkov functions (`L240–277`), WFA $A_{\mathbb{K}}(E)$ (`L280–303`), Star Normal Form (`L350–353`), and Caron–Flouret's own non-SNF example $E = (2a^+ + (3b)^+)^*$ (`L356–358`).
- **Prior-art & disclosures:** Both `watch-5` and `watch-6` confirm zero prior refutations across 2002–Nov 2026 (`0907.4296`, *SALM* 2010, *CIAA 2002*/*2003*, *FI* 2011, Brzozowski 2012/2013, Attou–Mignot–Miklarz `2301.13054`, `novelty_grep.py`, `isitsolved_watch.py`, GitHub, Zenodo). Paywalled PDFs (*SALM* 2010, *FI* 2011, *CIAA 2002*/*2003*) are honestly disclosed.

---

## 3. Adversarial Proof Audit of All Remaining Steps (100% SOUND)

Independently checked every step of [`PROOF.md`](file:///Users/kolinhuang/Documents/open-math/targets/caron-2009-glushkov-snf-length/PROOF.md) from scratch (modulo `B1`):

1. **Section 2 (`L37–53`, Counterexample $E = (2a^+ + (3b)^+)^*$):**
   - Properness ($c(a^+) = c((3b)^+) = c(H) = 0$), literal length $|E| = 2$, non-SNF ($1 \in P(\mathrm{Follow}(H, 1)) \cap P(\mathrm{First}(H))$ and $2 \in P(\mathrm{Follow}(H, 2)) \cap P(\mathrm{First}(H))$), and all series coefficients ($S(\varepsilon) = 1$, $S(a) = 2$, $S(a^2) = 6$, $S(b) = 3$, $S(b^2) = 18$, $S(ab) = S(ba) = 6$, and general $S(a^n) = 2 \cdot 3^{n-1}$, $S(b^n) = 3 \cdot 6^{n-1}$) verified by hand. **100% exact.**
2. **Step 1 (`L61–62`):** $|E'| = 0$ or $|E'| = 1$ contradicts $S'(a) \neq 0$ and $S'(b) \neq 0$; hence $|E'| = 2$ with unique position $1$ labeled $a$ and unique position $2$ labeled $b$. **100% airtight.**
3. **Step 2 (`L64–70`):** If no closure encloses both $1$ and $2$, every ancestor strictly above their LCA $M \in \{L+R, L \cdot R\}$ is scalar or binary with a letter-free sibling $T$ ($\llbracket T \rrbracket = c(T)\varepsilon$), giving $S'(w) = \ell \llbracket M \rrbracket(w) r$ for all $w \in \Sigma^+$; $M = L+R$ forces $S'(ab) = 0$ and $M = L \cdot R$ forces $S'(ba) = 0$ or $S'(ab) = 0$, contradicting $S(ab) = S(ba) = 6 \neq 0$. Hence an innermost common closure $C_0 \in \{G^*, G^+\}$ exists. **100% airtight.**
4. **Step 3 (`L72–93`):**
   - Verified the Table-1 lifting lemma for any $U$ above $C_0$ with no intervening closures — holds **even with additive cancellation of $\mathrm{Null}$** (e.g., $H = G^* + (-1)\varepsilon$ over rings like $\mathbb{Z}$), because every sibling $T$ has $P(T) = \emptyset$, so $\mathrm{First}(T) = \mathrm{Last}(T) = \emptyset$ and $\mathrm{Follow}$ is unchanged.
   - Verified $\llbracket H \rrbracket(a) \neq 0$ from $S'(a) \neq 0$ even through arbitrarily many outer closures above $C_1$: because $|a| = 1$ and properness forces $c(X) = 0$ at every closure $X^*, X^+$, $\llbracket X^* \rrbracket(a) = \llbracket X^+ \rrbracket(a) = \llbracket X \rrbracket(a)$ identically, so $S'(a) = \alpha_{E'} \llbracket H \rrbracket(a) \beta_{E'}$.
   - Verified zero-divisor-freeness forces $\ell_H, r_H, \mathrm{Coeff}_{\mathrm{First}(G)}(1), \mathrm{Coeff}_{\mathrm{Last}(G)}(1) \neq 0$; SNF on $C_0$ kills $\mathrm{Coeff}_{\mathrm{Follow}(G, 1)}(1) = 0$, preventing $\uplus$-cancellation in $\mathrm{Follow}(H, 1)$, so $1 \in P(\mathrm{Last}(H)) \cap P(\mathrm{Follow}(H, 1)) \cap P(\mathrm{First}(H))$, contradicting SNF on $C_1$.
   - Hence no outer closure encloses $C_0$, $S'(w) = \ell \llbracket G^+ \rrbracket(w) r$ for all $w \in \Sigma^+$, and $1, 2 \in P(\mathrm{First}(G)) \cap P(\mathrm{Last}(G))$. **100% airtight.**
5. **Step 4 (`L94–106`):** SNF on $C_0$ forces $\delta_G(1, a, 1) = \delta_G(2, b, 2) = 0$; homogeneity of $A_{\mathbb{K}}(G)$ implies $\llbracket G \rrbracket(a^m) = \llbracket G \rrbracket(b^m) = 0$ for all $m \ge 2$, hence $\llbracket G^+ \rrbracket(a^n) = A_1^n$ and $\llbracket G^+ \rrbracket(b^n) = B_1^n$ for all $n \ge 1$. Commutativity gives $S'(a) = C A_1$, $S'(a^2) = C A_1^2$, $S'(b) = C B_1$, $S'(b^2) = C B_1^2$ ($C = \ell r$), yielding the exact division-free identity $S'(a)^2 S'(b^2) = C^3 A_1^2 B_1^2 = S'(a^2) S'(b)^2$. **100% airtight** (only `L108`'s subtraction step requires the `B1` fix!).
6. **Section 4 (`L112–120`, Unary $\mathbb{N}$, $\mathbb{F}_2$, $\mathbb{F}_3$, Every Field $\mathbb{F}$):**
   - Unary $E_1 = (2a^+)^*$ over $\mathbb{N}$ ($|E_1| = 1$, $S_1(a) = 2, S_1(a^2) = 6$, impossible since $C A_1 = 2, C A_1^2 = 6 \implies A_1 = 3 \implies 3C = 2$ has no solution in $\mathbb{N}$; $\frac{1}{3}\varepsilon + \frac{2}{3}(3a)^*$ works over $\mathbb{Q}$). **Sound.**
   - Characteristic $2$ ($E_{\mathbb{F}_2} = (a^+ + b^+)^*$ with $S(a) = S(b) = S(ab) = S(ba) = 1$, $S(a^2) = 0$) and characteristic $3$ ($E_{\mathbb{F}_3} = (2a^+ + 2b^+)^*$ with $S(a) = S(b) = 2$, $S(ab) = S(ba) = 1$, $S(a^2) = 0$) both violate $C A_1 \neq 0 \implies C A_1^2 \neq 0$ in a zero-divisor-free semiring. Together with Section 2–3 over fields of $\mathrm{char}(\mathbb{F}) \notin \{2, 3\}$ (where $72 - 54 = 18 \neq 0$), this covers **every field $\mathbb{F}$** as well as $\mathbb{N}$ and $\mathbb{Z}$. **100% sound.**

---

## 4. Direct Execution & AST Audit of Verification Scripts (PASS)

Ran both scripts directly in `.venv/bin/python` and audited their ASTs:

1. **[`verify.py`](file:///Users/kolinhuang/Documents/open-math/targets/caron-2009-glushkov-snf-length/verify.py) (`1,001` lines):**
   - Exit code `0` (`79.42s` wall, `48.41s` user): `Suites 0–3 ALL VERIFICATION SUITES PASS` (`61` direct-vs-Glushkov checks, `6,194` $\mathbb{N}$ SNF series, `41,191` $\mathbb{Z}$ SNF series, `4` symbolic $\mathbb{Z}[\text{vars}]$ families + non-SNF `G2`/`G3`, unary $\mathbb{N}$, $\mathbb{F}_2$, $\mathbb{F}_3$).
   - AST audit: `imports: [dataclasses, typing]`, `floats: []`, `divs: []`, `calls: []`. Clean pure exact arithmetic.
2. **[`notes/indep_check_check-3.py`](file:///Users/kolinhuang/Documents/open-math/targets/caron-2009-glushkov-snf-length/notes/indep_check_check-3.py) (`558` lines):**
   - Exit code `0` (`0.24s` wall, `0.13s` user): `INDEP_CHECK_3_CARON_2009_PASS`.
   - AST audit: `imports: [ast, itertools]`, `floats: []`, `divs: []`, `calls: [(25, 'open')]` (self-AST check). Clean pure exact arithmetic.

---

## 5. Non-Blocking Citation Nit

- `TARGET.md` `L3` writes `*Scientific Applications of Language Methods*, pp. 129–159 (2010), doi:10.1142/9781848165458_0003`. Crossref and World Scientific list that chapter under title *"On Glushkov $\mathbb{K}$-graphs"*, **`pp. 103–132`** (can be polished alongside `B1`).
