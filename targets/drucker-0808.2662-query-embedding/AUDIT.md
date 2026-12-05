# Adversarial Audit Report: `targets/drucker-0808.2662-query-embedding`

- **Auditor:** `audit-22` (strictly blind Pro audit per `CHARTER.md` Gate 2/3)
- **Date (UTC):** 2026-12-05
- **Files Audited (blind; `notes/` unread):**
  - `CHARTER.md`
  - `targets/drucker-0808.2662-query-embedding/TARGET.md`
  - `targets/drucker-0808.2662-query-embedding/PROOF.md`
  - `targets/drucker-0808.2662-query-embedding/verify.py`
  - Primary source: `tools/.arxiv_cache/eprint/0808.2662/main.tex` (Andrew Drucker, *"Multitask Efficiencies in the Decision Tree Model"*, `arXiv:0808.2662v3`)
- **Blocking Defects Found:** **0**
- **Verdict:** **`PASS`**

---

## 1. Primary-Source Match (`0808.2662/main.tex` L109–165)

Verified line-by-line against `tools/.arxiv_cache/eprint/0808.2662/main.tex`:

- **Conjecture Statement (`main.tex` L137–145):** Matches `TARGET.md` L22–28 and `PROOF.md` L15–19, L124–125 verbatim:
  - Integers $n, k > 0$ (`main.tex` L137 explicitly establishes $k > 0$, so $k \in \mathbb{N}$ means $k \ge 1$).
  - Boolean gadget $f : \{0,1\}^{2n} \to \{0,1\}$ with $\mathrm{cc}(f) > 0$; arbitrary $\mathbb{N}$-valued outer function $g : \{0,1\}^k \to \mathbb{N}$; composed function $(g \circ f)(x_1, y_1, \dots, x_k, y_k) = g(f(x_1, y_1), \dots, f(x_k, y_k))$ with Alice holding all $x$-inputs and Bob holding all $y$-inputs.
  - Quantifier order matches exactly: $\forall k \in \mathbb{N},\; \forall \delta \in (0, 1),\; \exists n > 0,\; \exists f : \{0,1\}^{2n} \to \{0,1\}$ ($\mathrm{cc}(f) > 0$) such that $\forall g : \{0,1\}^k \to \mathbb{N}$, $\mathrm{cc}(g \circ f) \ge (1 - \delta)\mathrm{cc}(f) D(g)$. Allowing $n$ to depend on $(k, \delta)$ is explicitly part of Drucker's conjecture (and confirmed by his remark on `main.tex` L156: *"on an input size sufficiently large compared to $k$ and $\frac{1}{\delta}$"*).
- **Communication Model (`main.tex` L139, L147–150):**
  - Adaptive deterministic two-party communication complexity measuring worst-case total bits exchanged (not strict 1-bit alternation, as confirmed by `main.tex` L147–149's universal upper bound $\mathrm{cc}(g \circ f) \le \mathrm{cc}(f) D(g)$).
  - *Alice speaks first:* Satisfied by the upper-bound protocol for $f = \mathrm{IND}_n$ (Alice sends $b$ bits first, Bob replies $1$ bit) and by its sequential composition along a decision tree; the lower bound applies to all deterministic protocol trees (hence in particular to all protocols where Alice speaks first).
  - *Both parties learn the output value:* Formally equivalent to every leaf rectangle $R_v = A_v \times B_v$ being monochromatic for $h$: if Alice outputs $A(x, v) = h(x, y)$ and Bob outputs $B(y, v) = h(x, y)$ on $A_v \times B_v$, then for all $(x, y), (x', y') \in A_v \times B_v$, the corner $(x, y') \in A_v \times B_v$ forces $h(x, y) = A(x, v) = h(x, y') = B(y', v) = h(x', y')$.
- **Drucker's Theorem 1 (`main.tex` L109–116, L119, L135):** Matches Corollary 2's invocation cleanly. For any economic cost function $C : \{0,1\}^\ell \to \mathbb{Z}_{\ge 0}$, $C(e_i) \ge 1$ forces $D(h_i) \ge (1 - \varepsilon/3) T C(e_i) > 0$, so each $h_i$ (and hence $\tilde{f}_i = h_i \circ f$) is nonconstant and $k \ge 1$. Encoding $(h_i(z))_{X_i=1}$ bijectively as $g_X(z) \in \mathbb{N}$ preserves monochromaticity and yields $C_{\widetilde{F}}(X) = \mathrm{cc}(g_X \circ f)$ for all $X \in \{0,1\}^\ell$.

---

## 2. Step-by-Step Mathematical Verification

### 2.1 Lemma 1: $\mathrm{cc}(\mathrm{IND}_n) = b + 1$ (`PROOF.md` L29–38)
- **Well-definedness:** For all $b \ge 1$, $n = 2^b > b$, so taking the first $b$ bits of $x \in \{0,1\}^n$ as $i(x) \in [n]$ is well-defined.
- **Upper bound ($\le b + 1$):** Alice speaks first and sends the first $b$ bits of $x$ ($i(x)$); Bob replies with $y_{i(x)}$ ($1$ bit). Both parties learn $f(x, y) = y_{i(x)}$ for all $x, y \in \{0,1\}^n$ regardless of padding bits.
- **Lower bound ($\ge b + 1$):** Restricting Alice's padding bits to $0^{n-b}$ gives the $2^b \times 2^n$ submatrix $M_f$ ($2^{b+n}$ entries). Any monochromatic rectangle $A \times B$ with $|A| = s \ge 1$ forces all $s$ indexed coordinates of every $y \in B$ to equal the rectangle's constant value, so $|B| \le 2^{n-s}$ and $|A \times B| \le s \cdot 2^{n-s} \le 2^{n-1}$ (since $s \le 2^{s-1}$ for all integers $s \ge 1$; empty rectangles contribute $0$). Thus any protocol tree has $\ge 2^{b+n}/2^{n-1} = 2^{b+1}$ leaves and depth $\ge b + 1$.
- **Independent check:** Exhaustively verified exact maximum monochromatic rectangle size on $M_f$ for $b = 1$ (max $2 = 2^1$) and $b = 2$ (max $8 = 2^3$). **AIRTIGHT.**

### 2.2 Lemma 2: Lower-Tail Chernoff & Parameter Headroom (`PROOF.md` L23–24, L49–72)
- **Part 1 (Chernoff):** $h(t) = 1 - t + \frac{t^2}{2} - e^{-t}$ has $h(0) = h'(0) = h''(0) = 0$ and $h'''(t) = e^{-t} > 0$, proving $e^{-t} \le 1 - t + \frac{t^2}{2}$ for $t \ge 0$. With $\theta = 1/4$, $\mathbb{E}[e^{-\theta Z_a}] = 1 - p(1 - e^{-\theta}) \le \exp(-p(\theta - \theta^2/2))$, and Markov's inequality on $e^{-\theta Z} > 0$ gives $\Pr[Z \le \frac{3}{4} p R] \le \exp(-pR(\frac{\theta}{4} - \frac{\theta^2}{2})) = \exp(-pR/32)$. Valid for all $p \in (0, 1]$ and $R \ge 1$.
- **Part 2 (Parameters):** Checked symbolically across all integers $k \ge 1$ and reals $\delta \in (0, 1)$, including extreme limits $k = 1$, $\delta \to 1^-$, $\delta \to 0^+$:
  - Since $k \ge 1$ and $1/\delta > 1$, $\lceil \log_2 k \rceil \ge 0$ and $\lceil \log_2(1/\delta) \rceil \ge 1$, so $U \ge 36 \ge 34$, $b = \lceil 4U/\delta \rceil \ge 4U/\delta \ge 144/\delta > 3/\delta$ ($b \ge 145$).
  - **(a):** $(1 - \frac{\delta}{4})b - 1 - (1 - \delta)(b + 1) = \frac{3\delta}{4}b - (2 - \delta) > \frac{9}{4} - 2 = \frac{1}{4} > 0$.
  - **(b):** $\tau = \frac{\delta}{4}b \ge U \in \mathbb{Z} \implies u = \lfloor \tau \rfloor \ge U$. Then $2^{\tau - k - 2}/k \ge 2^{u - k - 2}/k \ge 2^{3k + 28}/k = 2^{31} \cdot 8^{k-1}/k \ge 2^{31} \ge 2$, and $\lfloor y \rfloor \ge y/2$ for $y \ge 2$ gives $R \ge 2^{u - k - 3}/k$.
  - **(c):** $b < \frac{4U}{\delta} + 1 < \frac{5U}{\delta} \le \frac{5u}{\delta}$; $(\Delta + \log_2 3)\ln 2 < kb + 3k + 2 \le 6kb$; $2^{u/2} > u$ (from $2^x > 2x$ for $x \ge 3$, applied at $x = u/2 \ge 18$); $\frac{u}{2} - 2k - 8 \ge 7 + 2\lceil \log_2 k \rceil + \lceil \log_2(1/\delta) \rceil \implies 2^{u/2 - 2k - 8} \ge 128 k^2 / \delta$. Multiplying yields $\frac{2^{-k} R}{32} \ge \frac{2^{u - 2k - 8}}{k} > \frac{128 k}{\delta} u > 25 kb > 6kb > (\Delta + \log_2 3)\ln 2$, hence $\exp(-2^{-k} R / 32) < \frac{1}{3} \cdot 2^{-\Delta}$.
- **Independent check:** Verified every intermediate inequality in exact rational arithmetic over 72 extreme $(k, \delta)$ pairs covering $k \in \{1, \dots, 1000\}$ and $\delta \in \{1 - 10^{-12}, \dots, 10^{-20}\}$. **AIRTIGHT.**

### 2.3 Lemma 3: Greedy Disjoint-Tuple Cleanup Lemma (`PROOF.md` L75–101)
- **Averaging over $z_J$:** Under the contradiction hypothesis $|X \cap X_{\mathrm{bad}}(Y, J)| \ge \frac{1}{4}|X|$, summing over the $2^{|J|} \le 2^k$ choices of $z_J \in \{0,1\}^J$ yields $z^* \in \{0,1\}^J$ with $|X'| \ge 2^{-(k+2)}|X| > 0$.
- **Singleton min-entropy:** Applying $H_\infty(X_S) \ge |S|\tau$ to singletons $S = \{j\}$ ($j \in J$) gives $\Pr_{x \in X'}[x_j = v] \le \frac{|X|}{|X'|}\Pr_{x \in X}[x_j = v] \le 2^{k+2-\tau}$ for all $j \in J, v \in [n]$. (Note: Lemma 3 only requires the singleton case of the blockwise hypothesis, which is valid; the full blockwise condition is essential in Lemma 4 + `Restore` so that a single conditioning step simultaneously restores singleton min-entropy on all remaining coordinates $J'$ before invoking Lemma 3.)
- **Greedy extraction:** At step $0 \le r < R = \lfloor 2^{\tau - k - 2}/k \rfloor$ ($R \ge 2$ by Lemma 2(2b)), the union bound over $|J| \cdot r \le kr$ pairs gives collision probability $\le kr \cdot 2^{k+2-\tau} < kR \cdot 2^{k+2-\tau} \le 1$, strictly less than $1$ even if $2^{\tau - k - 2}/k$ is an exact integer. Thus $x^{(1)}, \dots, x^{(R)} \in X'$ exist with $x^{(a)}_j \neq x^{(a')}_j$ for all $1 \le a < a' \le R$ and all $j \in J$.
- **Independence:** Because coordinates $j \in J$ address separate blocks $y_j \in \{0,1\}^n$ of $y = (y_1, \dots, y_k) \in (\{0,1\}^n)^k$, per-coordinate disjointness implies the $R$ bit-position sets $B_a = \{(j, x^{(a)}_j) : j \in J\} \subseteq [k] \times [n]$ are pairwise disjoint, each of size $|J|$. Under $y \sim \mathrm{Unif}((\{0,1\}^n)^k)$, the indicators $\mathbf{1}[\mathrm{IND}_n^J(x^{(a)}, y_J) = z^*]$ are mutually independent $\mathrm{Bern}(p)$ variables with $p = 2^{-|J|} \ge 2^{-k}$.
- **Markov vs Chernoff:** On $Y$, $\mathbb{E}_{y \in Y}[N(y)] < \frac{1}{2} p R$ and $N(y) \ge 0$, so $\Pr_{y \in Y}[N(y) > \frac{3}{4} p R] \le \frac{\mathbb{E}[N(y)]}{(3/4)pR} < \frac{2}{3}$, giving $\Pr_{y \in Y}[y \in E_{\mathrm{low}}] > \frac{1}{3}$ and $\Pr_{\mathrm{Unif}}[E_{\mathrm{low}}] \ge 2^{-D_\infty(Y)}\Pr_{y \in Y}[E_{\mathrm{low}}] > \frac{1}{3} \cdot 2^{-\Delta}$. Meanwhile Lemma 2(1) and Lemma 2(2c) give $\Pr_{\mathrm{Unif}}[E_{\mathrm{low}}] \le \exp(-pR/32) \le \exp(-2^{-k}R/32) < \frac{1}{3} \cdot 2^{-\Delta}$, a contradiction. **AIRTIGHT.**

### 2.4 Lemma 4: Maximal Density Restoration (`PROOF.md` L105–116)
- Since $J$ is finite and a violating subset $S_0$ exists, an inclusion-maximal violating nonempty $S \subseteq J$ and witness $x_S^*$ with $\Pr_{x \in X}[x_S = x_S^*] > 2^{-|S|\tau}$ exist.
- **Part 1:** Projection $x \mapsto x_{J'}$ is bijective on $X^{\mathrm{new}} = \{x \in X : x_S = x_S^*\}$, $|X^{\mathrm{new}}| > 2^{-|S|\tau}|X| > 0$, and $D_\infty(X^{\mathrm{new}}) = (|J| - |S|)b - \log_2|X^{\mathrm{new}}| < D_\infty(X) - |S|(b - \tau)$. Holds verbatim even when $J' = \emptyset$ ($|X^{\mathrm{new}}| = 1$, $D_\infty(X^{\mathrm{new}}) = 0$).
- **Part 2:** For nonempty $T \subseteq J' = J \setminus S$, $S \cup T$ strictly contains $S$, so maximality gives $\Pr_{x \in X}[x_S = x_S^* \land x_T = x_T^*] \le 2^{-(|S|+|T|)\tau}$; dividing by $\Pr_{x \in X}[x_S = x_S^*] > 2^{-|S|\tau}$ yields $\Pr_{x \in X^{\mathrm{new}}}[x_T = x_T^*] < 2^{-|T|\tau}$, i.e., $H_\infty(X^{\mathrm{new}}_T) > |T|\tau$.
- **Independent check:** Tested in exact arithmetic for non-integer $\tau = 3/2$ and explicitly verified on non-maximum-cardinality inclusion-maximal violating subsets. **AIRTIGHT.**

### 2.5 Theorem 1: Lifting Simulation `Sim(Pi)` & Main Bound (`PROOF.md` L122–176)
- **Upper bound & edge cases:** $\mathrm{cc}(g \circ f) \le \mathrm{cc}(f) D(g)$ is valid. Cases $D(g) = 0$ and $C \ge k(b+1)$ (using $D(g) \le k$) are exact.
- **Invariants (I1)–(I5) & potential accounting:**
  - *Initialization:* All of (I1)–(I5) hold at root $v_0$ with $J = [k] \neq \emptyset$, $D_\infty(Y) = D_\infty(X_J) = 0$.
  - *Alice step (Case 1):* Choosing $|X_c| \ge |X|/2$ preserves $X_c \neq \emptyset$, (I1), (I2), and (I4) (since $Y$ is unchanged and $X_c \subseteq X$), increases $D_\infty(X_J)$ by $\le 1$ while $a_{\mathrm{steps}}$ increments by $1$ (preserving (I5)), then calls `Restore`.
  - *Bob step (Case 2):* $J \neq \emptyset$ is guaranteed because any state with $J' = \emptyset$ halts immediately inside `Restore`. Choosing $|Y_c| \ge |Y|/2$ increments $b_{\mathrm{steps}}$ by $1$ and increases $D_\infty(Y)$ by $\le 1$, keeping $D_\infty(Y_c) \le b_{\mathrm{steps}} + 2q < k(b+1) + 2k = \Delta$ (since $b_{\mathrm{steps}} \le a_{\mathrm{steps}} + b_{\mathrm{steps}} \le C < k(b+1)$ and $q \le k$). Since $X$ is unchanged, (I3) holds on $X_J$, so Lemma 3 applies to $(X_J, Y_c)$ and produces $X'$ with $|X'| > \frac{3}{4}|X| > \frac{1}{2}|X|$. Thus (I1), (I2), (I4) hold on $(X', Y_c)$, and $D_\infty(X'_J) < D_\infty(X_J) + 1$ is absorbed by the $+1$ increment of $b_{\mathrm{steps}}$ in $a_{\mathrm{steps}} + b_{\mathrm{steps}} - q(b - \tau - 1)$ (preserving (I5)), after which `Restore` is called.
  - *`Restore` `while`-loop:* Starts with (I1), (I2), (I4), (I5). Each iteration queries $|S| \ge 1$ fresh coordinates $S \subseteq J = [k] \setminus I$, updating $q' = q + |S| \le k$.
    - **$Y$-deficiency accounting:** Using (I4) on any $x \in X^{\mathrm{new}}$ and summing over $2^{|J'|}$ completions $z_{J'}$ gives $\Pr_{y \in Y}[\mathrm{IND}_n^S(x_S^*, y_S) = z_S] \ge 2^{|J'|} \cdot \frac{1}{2} \cdot 2^{-|J|} = 2^{-(|S|+1)} \ge 2^{-2|S|}$ (since $|S| \ge 1$). Thus $Y^{\mathrm{new}} \neq \emptyset$ and $D_\infty(Y^{\mathrm{new}}) \le D_\infty(Y) + 2|S| \le b_{\mathrm{steps}} + 2q' < \Delta$.
    - **$J' = \emptyset$ branch:** $0 = D_\infty(X^{\mathrm{new}}_\emptyset) < D_\infty(X_J) - |S|(b - \tau) < a_{\mathrm{steps}} + b_{\mathrm{steps}} - q'(b - \tau - 1)$ (using $|S| \ge 1$). All $k$ bits of $z$ are known, so outputting $g(z)$ and halting is valid and preserves (I5).
    - **$J' \neq \emptyset$ branch:** Lemma 4(2) restores (I3) on $X^{\mathrm{new}}_{J'}$, enabling Lemma 3 on $(X^{\mathrm{new}}_{J'}, Y^{\mathrm{new}})$ to produce $X^{\mathrm{clean}}$ with $|X^{\mathrm{clean}}| > \frac{3}{4}|X^{\mathrm{new}}| > \frac{1}{2}|X^{\mathrm{new}}|$, restoring (I4) while losing $< 1$ bit of deficiency: $D_\infty(X^{\mathrm{clean}}_{J'}) < D_\infty(X_J) - |S|(b - \tau) + 1 \le D_\infty(X_J) - |S|(b - \tau - 1) \le a_{\mathrm{steps}} + b_{\mathrm{steps}} - q'(b - \tau - 1)$ (again using $|S| \ge 1$). Re-entering the `while` loop handles any new (I3) violation caused by `Cleanup`, with all preconditions (I1), (I2), (I4), (I5) intact and $|J|$ strictly decreasing by $|S| \ge 1$ (terminating in $\le k$ iterations).
- **Leaf correctness & final bound:** At a leaf $v$ of $\Pi$, $X \times Y \subseteq R_v$ is nonempty and monochromatic with value $v^* \in \mathbb{N}$. For any $x \in X$ and any completion $z_J \in \{0,1\}^J$ (in particular the oracle's true $z_J$), (I4) guarantees $\exists y \in Y$ with $\mathrm{IND}_n^J(x_J, y_J) = z_J$, while (I2) gives $\mathrm{IND}_n^I(x_I, y_I) = z_I$, so $g(z) = (g \circ \mathrm{IND}_n^k)(x, y) = v^*$. All decisions depend solely on $\Pi$ and previously queried bits $z_I$, and no coordinate is queried twice, so $\mathcal{T}$ is a valid deterministic adaptive decision tree computing $g$ of depth $\max_z q(z) \ge D(g)$. Along a maximizing input $z^*$ with $q^* \ge D(g)$, since $b - \tau - 1 = (1 - \frac{\delta}{4})b - 1 \ge (1 - \delta)(b + 1) > 0$, nonnegativity of $D_\infty(X_J)$ and (I5) yield $C \ge a_{\mathrm{steps}} + b_{\mathrm{steps}} \ge q^*(b - \tau - 1) \ge (1 - \delta)(b + 1) D(g) = (1 - \delta)\mathrm{cc}(f) D(g)$. **AIRTIGHT.**

### 2.6 Corollary 2 (`PROOF.md` L180–195)
- Part 1 (nonnegativity, zero iff $X = \mathbf{0}$, monotonicity, subadditivity via sequential execution with Alice speaking first and both learning all outputs) is completely valid.
- Part 2 follows immediately from Drucker's Theorem 1 (`main.tex` L109–116) with $\varepsilon' = \varepsilon/3$ combined with Theorem 1 with $\delta = \varepsilon/3$, since $(1 - \varepsilon/3)^2 = 1 - \frac{2}{3}\varepsilon + \frac{1}{9}\varepsilon^2 > 1 - \varepsilon$ and $1 + \varepsilon/3 < 1 + \varepsilon$ for $\varepsilon \in (0, 1)$. (See minor non-blocking note below regarding $X = \mathbf{0}$ on L194.)

---

## 3. Mechanical & AST Verification

1. **Official `verify.py` execution:**
   - Ran `.venv/bin/python -u targets/drucker-0808.2662-query-embedding/verify.py`: exited `0` (`ALL VERIFICATION CHECKS PASSED`).
2. **Independent AST audit of `verify.py`:**
   - Verified `0` `ast.Div` nodes, `0` `float`/`complex` literals, `0` references to `float`/`complex`/`eval`/`exec`/`truediv`; imports strictly limited to `__future__`, `ast`, `itertools`, `random`, `fractions.Fraction`, `math.comb`, `pathlib.Path`.
3. **Independent adversarial in-memory tests (no files written to target folder):**
   - Exhaustive max monochromatic rectangle check on $M_f$ for $b = 1, 2$ (`PASS`).
   - Exact rational check of all intermediate inequalities of Lemma 2(2)(a)–(c) on 72 extreme $(k, \delta)$ pairs up to $k = 1000$ and $\delta \in [10^{-20}, 1 - 10^{-12}]$ (`PASS`).
   - Exact check of Lemma 4 with fractional $\tau = 3/2$ and explicit non-maximum-cardinality inclusion-maximal violating subset $S = \{0\}$ alongside $S' = \{1, 2\}$ (`PASS`).
   - Adversarial execution of `Sim(Pi)` on Bob-first and mixed-correlation protocols for $\mathbb{N}$-valued $g(z_1, z_2)$ over $b = 2, n = 4$ (5 `Cleanup` deletions) and $b = 3, n = 8, \tau = 1$ ($b - \tau - 1 = 1 > 0$, 11 `Cleanup` deletions, `restore_iters = 2`), verifying all invariants (I1)–(I5), `4 * |X_clean| > 3 * |X|`, and exact output on all $z \in \{0,1\}^2$ (`PASS`).

---

## 4. Non-Blocking Editorial / Documentation Observations

None of the following affect the validity of the proof or its verification, and are recorded solely for polish:

1. **`PROOF.md` L194:** In Corollary 2's final displayed chain, the outer strict inequalities `<` become equalities ($0 = 0$) at $X = \mathbf{0}$ (where $C(\mathbf{0}) = C_{\widetilde{F}}(\mathbf{0}) = 0$); the statement of Corollary 2 (L187) correctly uses `\le`. Also L186 restricts to $\varepsilon \in (0, 1)$, whereas Drucker's Theorem 1 states $\epsilon > 0$ (cases $\varepsilon \ge 1$ follow immediately from $\varepsilon = 1/2$).
2. **`PROOF.md` L23:** Says *"Define the integer parameters:"* before defining $U, b, n, \tau$, although $\tau = \frac{\delta}{4} b$ is in general real; the proof never treats $\tau$ as an integer and explicitly defines $u := \lfloor \tau \rfloor$ on L53/L66.
3. **`PROOF.md` L18:** Uses *"two disjoint halves"* informally for *"two disjoint parts"*; Section 3 (L165–166) correctly handles arbitrary disjoint partitions $X = X_0 \sqcup X_1$ and $Y = Y_0 \sqcup Y_1$.
4. **`PROOF.md` L77:** Lemma 3 relies on Section 2's standing convention (L44–47) that $X$ and $Y$ are nonempty (explicitly satisfied at every call site in Theorem 1).
5. **`verify.py` L276–277:** Docstring of `test_4_end_to_end_simulation_small_protocols` mentions `NAE_2/XOR_2` and `SUM_2: {0,1}^2 -> {0,1,2}`, whereas the executable test (L292–349, L488–508) runs `OR_2` and the $\mathbb{N}$-valued function `g_num(z) = 2*z[0] + z[1]` (matching the printed summary on L508).

---

## Final Verdict

**`PASS`**
