# Independent Blind Pro Audit: `deluca-1505.02309-separating-orbit`

- **Auditor:** `@audit-1` (Pro `auto`, strictly blind — `notes/` and prior author board posts not read)
- **Date (UTC):** `2026-12-29`
- **Verdict:** **PASS** (R1 blind audit — `0` blocking defects, `3` minor non-blocking nits `N1`–`N3`, `3` explicit residuals `R1`–`R3`)
- **Verification Label:** `written proof, internally audited` *(constructive infinite-word counterexample disproving Question L539–540, with supplementary exact finite-prefix / synchronization checks in `verify.py`)*
- **Exact Verification Command:**
  ```bash
  .venv/bin/python -B -W error -u targets/deluca-1505.02309-separating-orbit/verify.py
  ```

## 1. Audited Artifact Digests (SHA-256)

| File | SHA-256 |
|---|---|
| `targets/deluca-1505.02309-separating-orbit/TARGET.md` | `c1d4c66d236c8b2b337b15935e8efa0363e3a69343be0bfdce11f1cce49c87e3` |
| `targets/deluca-1505.02309-separating-orbit/COUNTEREXAMPLE.md` | `a889d811f53c2a4ed87f2115e4b2e557c2196040690a5578fd0d66428cc5679f` |
| `targets/deluca-1505.02309-separating-orbit/verify.py` | `ee99ad13eb40e24f4d61527c057e85afe1e8100637e8f919b2f1731bde2be37d` |
| `tools/.arxiv_cache/eprint/1505.02309.src` (unpacked `PrefixalFactorizations_May_8.tex`) | `284aac62b81ae173d687cc2aa6278a28f7e258874e86196ed69f90f1f497c78d` |

---

## 2. Primary-Source Statement Fidelity & Strict `CHARTER.md` L15 Completeness

Checked directly against the unpacked `arXiv:1505.02309v1` LaTeX source (`PrefixalFactorizations_May_8.tex`, `782` lines):

1. **Exact Question (`main.tex` §5, L539–540):**
   > `\begin{question} Let $x\in \A^\omega$ be uniformly recurrent. Given a finite coloring $\varphi:\A^+\rightarrow C$ does there exist a finite (possibly empty) set $\mathcal{A}\subset \Omega(x)$ such that for each $y\in \Omega(x)$ we have that $y$ admits a $\varphi$-monochromatic factorization if and only if $y\notin \mathcal{A}?$ \end{question}`

   Matches `TARGET.md` and `COUNTEREXAMPLE.md` character-for-character.
2. **Exact Definitions (`main.tex` §2 L191–222, §5 L452):**
   - Finite nonempty alphabet $\mathbb{A}$ (`L195`), $\mathbb{A}^+ = \mathbb{A}^* \setminus \{\varepsilon\}$ (`L193`).
   - *Uniformly recurrent* (`L215–216`): for every factor $u \in \mathrm{Fact}(x)$ there exists $k$ such that every factor of $x$ of length $k$ contains $u$ (empty factor $\varepsilon$ trivial).
   - *Shift orbit closure* (`L219`): $\Omega(x) = \{y \in \mathbb{A}^\omega \mid \mathrm{Fact}(y) \subseteq \mathrm{Fact}(x)\}$.
   - *$\varphi$-monochromatic factorization* (`L452`): $c \in C$ and $V_0, V_1, V_2, \dots \in \mathbb{A}^+$ with $y = V_0 V_1 V_2 \cdots$ and $\varphi(V_i) = c$ for all $i \ge 0$.
   - *Quantifier polarity confirmed by the authors' own immediately following remark (`L543–545`):* de Luca and Zamboni illustrate why uniform recurrence is necessary by exhibiting a single non-uniformly-recurrent word $x = 010^21^20^31^3\cdots$ and a single $3$-coloring $\varphi$ whose exceptional set in $\Omega(x)$ contains the infinitely many words $0^n 1^\omega$ ($n \ge 1$). Thus a single uniformly recurrent word $x \in \mathbb{A}^\omega$ over a finite alphabet $\mathbb{A}$ together with a single finite coloring $\varphi : \mathbb{A}^+ \to C$ whose exceptional set $\mathcal{E}(\varphi) \subseteq \Omega(x)$ is infinite completely refutes the exact Question at L539–540.
   - Conjecture `concol` reference in `COUNTEREXAMPLE.md` §4 L135 (`1505.02309v1` L136–138) matches `main.tex` L136–138 exactly.
3. **Full Completeness (`CHARTER.md` L15):**
   - **Theorem 1** refutes the question directly over the $4$-letter alphabet $\mathbb{A} = \{0, 1\}^2$ with a surjective $2$-coloring $\varphi$ (both colors realized on $\mathrm{Fact}^+(x)$, $\mathcal{E}(\varphi)$ uncountably infinite, and $\Omega(x) \setminus \mathcal{E}(\varphi)$ also uncountably infinite, containing $\mathcal{S}^2(x)$).
   - **Theorem 2** upgrades the refutation to the binary alphabet $\mathbb{A} = \{0, 1\}$ with a surjective $10$-coloring $\psi$ (all $10$ colors realized on $\mathrm{Fact}^+(x')$, $\mathcal{E}(\psi)$ uncountably infinite, and $\Omega(x') \setminus \mathcal{E}(\psi)$ nonempty, containing $\mathcal{S}^{10}(x')$).
   - No restricted subcase, unproved hypothesis, or missing edge case remains.

---

## 3. Line-by-Line Mathematical Verification

### Preliminaries (`COUNTEREXAMPLE.md` L15–21)
- For $\gamma \in (0, 1)$ and $t = n\gamma + \theta$, $\lfloor t + \gamma \rfloor - \lfloor t \rfloor = \lfloor \{t\} + \gamma \rfloor \in \{0, 1\}$ equals $0$ iff $\{t\} \in [0, 1-\gamma) = A_0(\gamma)$ and $1$ iff $\{t\} \in [1-\gamma, 1) = A_1(\gamma)$ (exact at both endpoints $0$ and $1-\gamma$).
- $\alpha = \sqrt{2}-1, \beta = \sqrt{3}-1 \in (0, 1) \setminus \mathbb{Q}$ since $1 < 2 < 3 < 4$.

### Lemma 1 (`COUNTEREXAMPLE.md` L23–35)
- **Part (1) ($\mathbb{Q}$-independence of $1, \alpha, \beta$):** Reduces cleanly to $1, \sqrt{2}, \sqrt{3}$. If $p + q\sqrt{2} + r\sqrt{3} = 0$ with $r \neq 0$, squaring yields $pq = 0$ and $p^2 + 2q^2 = 3r^2$; $p = 0 \implies 2(q/r)^2 = 3$ (forces $q/r \in \mathbb{Q}^\times$, odd vs even $2$-adic valuation); $q = 0 \implies (p/r)^2 = 3$ (forces $p/r \in \mathbb{Q}^\times$, even vs odd $3$-adic valuation). Airtight.
- **Part (2) (Right-continuity of Sturmian cylinders):** For each $j \in \{0, \dots, L-1\}$, $t_j = \{j\gamma + \theta\} \in A_{a_j}(\gamma) = [u_j, v_j)$ gives $\varepsilon_j = v_j - t_j > 0$ with $t_j + \varepsilon_j = v_j \le 1$. Note that because $L \ge 1$ includes $j = 0$, $\varepsilon \le \varepsilon_0 \le 1 - \theta$, so $\theta + \varepsilon \le 1$ and the interval $[\theta, \theta + \varepsilon)$ never wraps past $1$ (and $(\theta, \theta + \varepsilon) \subset (0, 1)$ is always a genuine nonempty open arc in $\mathbb{T}$). For every $\delta \in [0, \varepsilon)$ and $0 \le j < L$, $0 \le t_j \le t_j + \delta < v_j \le 1$, so $\{j\gamma + \{\theta + \delta\}\} = \{j\gamma + \theta + \delta\} = t_j + \delta \in A_{a_j}(\gamma)$. Airtight.
- **Part (3) (Injectivity of $\theta \mapsto s^-_{\gamma, \theta}$ on $[0, 1)$):** For $0 \le \theta_1 < \theta_2 < 1$ and $\delta = \theta_2 - \theta_1 \in (0, 1)$, $U = (1-\gamma, 1)$ and $V = (0, 1-\gamma)$ are open arcs in $\mathbb{T}$ with $\mathbb{T} \setminus V = \overline{U} = [1-\gamma, 1]$ (in $\mathbb{T}$) and $\mathrm{int}(\overline{U}) = U$. If $(U + \delta) \cap V = \emptyset$, then the open arc $U + \delta \subseteq \mathrm{int}(\overline{U}) = U$ has the same length $\gamma < 1$ as $U$, forcing $U + \delta = U$ and identical counterclockwise-start endpoints $1 - \gamma + \delta \equiv 1 - \gamma \pmod 1$, contradicting $\delta \in (0, 1)$. Thus $U \cap (V - \delta)$ is a nonempty open subset of $\mathbb{T}$; Kronecker density of $\{n\gamma + \theta_1\}_{n \ge 0}$ hits it at some $n \ge 0$, yielding $(s^-_{\gamma, \theta_1})_n = 1 \neq 0 = (s^-_{\gamma, \theta_2})_n$. Note that only lower Sturmian words $s^-$ are used and $U, V$ avoid endpoints $0, 1-\gamma$, so no singular-orbit collision occurs. Airtight.

### Lemma 2 (`COUNTEREXAMPLE.md` L37–51)
- **Part (1) ($x_1$ not purely periodic):** Exact telescoping $\sum_{n=0}^{N-1} (x_1)_n = \lfloor N\alpha \rfloor$ gives limiting frequency $\alpha = \sqrt{2}-1 \notin \mathbb{Q}$, whereas any purely periodic word has rational limiting frequency of $1$s. Airtight.
- **Part (2) (Uniform recurrence of $x = (x_1, x_2)$):** By Lemma 1(1), $h_1\alpha + h_2\beta \notin \mathbb{Z}$ for all $(h_1, h_2) \in \mathbb{Z}^2 \setminus \{(0,0)\}$, so the translation $R(t_1, t_2) = (t_1 + \alpha, t_2 + \beta) \pmod 1$ has dense forward orbits $\{R^k(z)\}_{k \ge 0}$ for every $z \in \mathbb{T}^2$ (Kronecker / Weyl). For any $U = x[m..m+L) \in \mathrm{Fact}^+(x)$, $(x_1)_{m+j} = (s^-_{\alpha, \{m\alpha\}})_j$ and $(x_2)_{m+j} = (s^-_{\beta, \{m\beta\}})_j$, so Lemma 1(2) produces a nonempty open box $B = (\{m\alpha\}, \{m\alpha\}+\varepsilon_1) \times (\{m\beta\}, \{m\beta\}+\varepsilon_2) \subset \mathbb{T}^2$ (with no wraparound since $\varepsilon_1 \le 1 - \{m\alpha\}$ and $\varepsilon_2 \le 1 - \{m\beta\}$) on which the $L$-letter prefix equals $U$. Continuity of $R$, density of forward orbits, and compactness of $\mathbb{T}^2$ yield $G \ge 0$ with $\mathbb{T}^2 = \bigcup_{k=0}^G R^{-k}(B)$, so every length-$(G+L)$ factor $x[n..n+G+L)$ contains $U$. Airtight.
- **Part (3) ($(x_1, s^-_{\beta, \theta}) \in \Omega(x)$ for all $\theta \in [0, 1)$):** Every factor of $y = (x_1, s^-_{\beta, \theta})$ is a factor of some prefix $y[0..L)$. Applying Lemma 1(2) to $(\alpha, 0, L)$ and $(\beta, \theta, L)$ gives a nonempty open box $B' = (0, \varepsilon_1) \times (\theta, \theta + \varepsilon_2) \subset \mathbb{T}^2$ whose image prefix is $y[0..L)$; density of $\{R^n(0, 0)\}_{n \ge 0}$ produces $n \ge 0$ with $x[n..n+L) = y[0..L) \in \mathrm{Fact}(x)$. Airtight.

### Lemma 3 (`COUNTEREXAMPLE.md` L53–73)
- **Well-definedness:** Non-periodicity of $w$ guarantees $w \neq \mathcal{S}^{|u|}(w)$ for every nonempty prefix $u$, so lexicographic trichotomy partitions $\{0, 1\}^+$ cleanly between colors $0$ and $1$.
- **Color-$0$/$1$ symmetry:** Reversing $0 \prec 1$ to $1 \prec' 0$ flips all strict comparisons on equal-length finite words and on distinct infinite words, replacing $\varphi_w$ by $1 - \varphi_w$. WLOG $\varphi_w(u_i) = 0$ for all $i \ge 1$.
- **Induction on $k \ge 1$ for $w \prec y_k$ and $S_{k+1} \le S_k$ (where $S_k = |u_1 \cdots u_k| + |p_k|$, $p_k = w \wedge y_k$):**
  - Base $k = 1$: $u_1 = P_w(|u_1|)$ and $\varphi_w(u_1) = 0 \implies w \prec y_1$.
  - Step $k \to k+1$: Assuming $w \prec y_k$, write $w = p_k 0 z'$ and $y_k = p_k 1 z''$. If $|u_{k+1}| > |p_k|$, then $P_w(|u_{k+1}|)$ begins with $p_k 0$ while $u_{k+1}$ begins with $p_k 1$, giving $P_w(|u_{k+1}|) \prec u_{k+1}$ and $\varphi_w(u_{k+1}) = 1$, contradiction (this also rules out $|p_k| = 0$). Hence $p_k = u_{k+1} v$ ($v \in \{0, 1\}^*$, including $v = \varepsilon$), so $w = u_{k+1} v 0 z'$ and $y_{k+1} = v 1 z''$. Because $u_{k+1} = P_w(|u_{k+1}|)$ and $\varphi_w(u_{k+1}) = 0$, we obtain $w \prec v 0 z'$. Comparing prefixes of length $|v| + 1 \ge 1$ yields $P_w(|v|+1) \preccurlyeq v 0 \prec v 1 = P_{y_{k+1}}(|v|+1)$, which simultaneously forces $w \prec y_{k+1}$ and $|p_{k+1}| = |w \wedge y_{k+1}| \le |v| = |p_k| - |u_{k+1}|$, hence $S_{k+1} \le S_k$.
  - Contradiction: $k \le |u_1 \cdots u_k| \le S_k \le S_1 < \infty$ for all $k \ge 1$. Airtight.

### Theorem 1 (`COUNTEREXAMPLE.md` L79–99)
- **(1):** Exact rational brackets $7^2 = 49 < 50 = 2 \cdot 5^2$ and $8 < 9$ give $2/5 < \alpha < 1/2$, forcing $(x_1)_0 = 0, (x_1)_1 = 0, (x_1)_2 = 1$. Thus $x_1[0..2) = 00$ with $x_1 \prec \mathcal{S}^2(x_1)$ (starts with $1 \succ 0$) gives $\varphi(x[0..2)) = \varphi_{x_1}(00) = 0$, while $\pi_1(x[2..3)) = 1 \succ 0 = P_{x_1}(1)$ gives $\varphi(x[2..3)) = 1$.
- **(2):** By Lemma 2(3) and Lemma 1(3), $\{y_\theta = (x_1, s^-_{\beta, \theta}) : \theta \in [0, 1)\}$ is an uncountable family of distinct words in $\Omega(x)$. Any $\varphi$-monochromatic factorization $y_\theta = U_0 U_1 \cdots$ projects via $\pi_1$ to a $\varphi_{x_1}$-monochromatic factorization of $x_1$, contradicting Lemma 3.
- **(3):** Any $y = (y_1, y_2) \in \Omega(x)$ with $(y_1)_0 = 1$ (including $\mathcal{S}^2(x)$ and all $(s^-_{\alpha, \theta_1}, s^-_{\beta, \theta_2})$ for $(\theta_1, \theta_2) \in [1-\alpha, 1) \times [0, 1)$) satisfies $y_1 \in \Omega(x_1)$; uniform recurrence of $x$ (hence of $x_1$) with $1 \in \mathrm{Fact}(x_1)$ guarantees infinitely many indices $0 = k_0 < k_1 < \cdots$ where $(y_1)_{k_i} = 1$. Setting $U_i = y[k_i..k_{i+1}) \in \mathbb{A}^+$ gives $\pi_1(U_i)$ starting with $1 \succ 0 = P_{x_1}(1)$, so $\varphi(U_i) = 1$ for all $i \ge 0$. Airtight.

### Theorem 2 (`COUNTEREXAMPLE.md` L103–129)
- **Well-definedness of $\psi$:** Every word in $C_0^+$ has length $\ge 5$ and starts with `110`, and $c$ is uniform-length-$5$ injective, so the four branches of $\psi$ partition $\{0, 1\}^+$ cleanly into $10$ colors.
- **Step 1 (Synchronization):** Every length-$3$ factor in $110ab\,110cd$ at offsets $0, 1, 2, 3, 4$ is `110`, `10a`, `0ab`, `ab1`, `b11`; thus `110` occurs in $c(y)$ iff starting index $\equiv 0 \pmod 5$.
- **Step 2 (Uniform recurrence of $x' = c(x)$):** Any $w \in \mathrm{Fact}^+(x')$ lies inside $c(U)$ for some $U \in \mathrm{Fact}^+(x)$. If every length-$K$ factor of $x$ contains $U$, then every interval $[p, p + 5(K+1))$ in $x'$ has first multiple of $5$ at $5q \le p + 4$, leaving $5(q+K) \le p + 5K + 4 < p + 5(K+1)$, hence contains $c(V)$ for some $|V| = K$, hence contains $w$.
- **Step 3 (All $10$ colors on $\mathrm{Fact}^+(x')$):** Every $(a, b) \in \{0, 1\}^2$ occurs in $x$ (see minor nit `N1`), so all four codewords in $C_0$ occur in $x'$. `11000` supplies `\texttt{0}`, `\texttt{1}`, `\texttt{00}`, `\texttt{10}`, `\texttt{11}`, `1100` (color `2`), and `100` (color `3`); `11001` supplies `\texttt{01}`; $c(x[0..2))$ supplies color `0`; $c(x[2..3))$ supplies color `1`.
- **Step 4 (Uncountable $\mathcal{E}(\psi)$):** For each $\theta \in [0, 1)$, $z_\theta = c(y_\theta) \in \Omega(x')$ are pairwise distinct by injectivity of $c$ and Lemma 1(3). All four color cases for a putative $\psi$-monochromatic factorization $z_\theta = W_0 W_1 \cdots$ of color $\gamma$ fail cleanly:
  - $|\gamma| \le 2 \implies z_\theta = \gamma^\omega$ has period $p \in \{1, 2\}$, hence period $5p$, forcing $(x_1)_{k+p} = (x_1)_k$, contradicting Lemma 2(1).
  - $\gamma = 3 \implies |W_0| \ge 3$ does not start with `110`, contradicting $z_\theta \in C_0^\omega$.
  - $\gamma = 2 \implies |W_0| \ge 3$, $W_0 \notin C_0^+$, so $|W_0| \not\equiv 0 \pmod 5$; then $W_1$ has $|W_1| \ge 3$ and starts at $|W_0| \not\equiv 0 \pmod 5$, so by Step 1 it does not start with `110`, giving $\psi(W_1) = 3 \neq 2$.
  - $\gamma \in \{0, 1\} \implies$ every $W_i = c(U_i) \in C_0^+$; injectivity of $c$ yields $y_\theta = U_0 U_1 \cdots$, projecting to a $\varphi_{x_1}$-monochromatic factorization of $x_1$, contradicting Lemma 3.
- **Step 5 (Non-exception):** $z = \mathcal{S}^{10}(x') = c(\mathcal{S}^2(x)) \in \Omega(x')$ factors into $W_i = c(\mathcal{S}^2(x)[k_i..k_{i+1})) \in C_0^+$ along consecutive occurrences of $1$ in $\mathcal{S}^2(x_1)$, each with $\psi(W_i) = 1$. Airtight.

---

## 4. Verifier Execution, AST Audit, and Clean-Room Cross-Checks

### Verbatim `verify.py` Output
Command: `.venv/bin/python -B -W error -u targets/deluca-1505.02309-separating-orbit/verify.py` (exit `0`):
```text
AST_BAD: []
Suite 1 (Exact rational brackets & Sturmian sums): PASS
Suite 2 (5-bit synchronization & all 2 / 10 colors realized): PASS
Suite 3 (Lemma 3 WZ invariant: 115+44 steps & color-1 witness): PASS
Suite 4 (Orbit-slice membership, distinctness & recurrence on 52 factors): PASS
ALL SUITES PASS
```

### Independent External AST & Exactness Audit of `verify.py`
- AST summary: `2637` AST nodes, `44` `assert` statements, stdlib imports only (`ast`, `fractions`), `0` float literals/names, `0` `ast.Div` (`/`), `0` `ast.Pow`, `trailing_nl=True`.
- `ast.FloorDiv` (`//`) appears only at lines `36` and `38` (`p // q` on integer numerator/denominator of `Fraction` `theta` with `q >= 1`): line `36` computes the exact floor for `n == 0` (`theta in [0, 1)`), and line `38` computes only an initial integer guess `k` subsequently certified by exact integer square inequalities `lo <= 0 or lo * lo <= d * n * n * q * q` and `hi > 0 and hi * hi > d * n * n * q * q` (lines `52–53`).

### Clean-Room Cross-Checks (Independent Script)
1. **Independent `math.isqrt` Sturmian generator:** Verified `(math.isqrt(d * n * n * q * q) + p) // q` agrees bit-for-bit with `verify.py`'s `sturmian_prefix` across `10` parameter pairs (`d in {2, 3}`, `theta in {0, 1/5, 1/3, 999/1000, 1/10000}`, length `300` each).
2. **Lemma 1(2)/(3) boundary checks:** Verified right-continuity at `theta = 999/1000` (near wraparound `1`) and distinctness across close phases including rational approximations to $1 - \alpha$ and $1 - \beta$ (`length = 2000`).
3. **Full BFS reachability check of Lemma 3:** Across `x1`, $\mathcal{S}^1(x_1)$, $\mathcal{S}^2(x_1)$, and Thue–Morse (`34` starting prefixes $u_1 = w[0..L_1)$ each, covering both colors `0` and `1`), verified by full graph BFS that no monochromatic chain starting with $u_1$ ever exceeds $S_1 = |u_1| + |w \wedge \mathcal{S}^{|u_1|}(w)|$.
4. **Full BFS reachability check of Theorem 2:** Across $\theta \in \{0, 1/7, 99/100\}$ and all `40` starting prefixes $W_0 = z_\theta[0..L_0)$ (`1 <= L_0 <= 40`), verified directly against `psi` that all 10 color classes fail to extend beyond the proved finite bounds (`<= 5 S_1` for colors `0, 1`; `0` next steps for color `2`; immediate mismatch for length `<= 2`; never realized on $W_0$ for color `3`), plus confirmed bonus non-aligned shift $\mathcal{S}^1(x')$ admits a color-`3` factorization into 5-bit blocks.

---

## 5. Minor Non-Blocking Nits

- **`N1` (`COUNTEREXAMPLE.md` L119):** Theorem 2 Proof Step 3 refers to $A_a(\alpha) \times A_b(\beta)$ as "four nonempty open boxes", whereas $A_0(\gamma) = [0, 1-\gamma)$ and $A_1(\gamma) = [1-\gamma, 1)$ are half-open intervals. Each has nonempty open interior $\mathrm{int}(A_a(\alpha)) \times \mathrm{int}(A_b(\beta))$ (since $0 < \alpha, \beta < 1$), so Kronecker density applies immediately and the claim is unaffected (`verify.py` Suite 2 also explicitly checks all $4$ pairs occur in $x[0..100)$).
- **`N2` (`COUNTEREXAMPLE.md` L107–115):** The 10-element color set $C = \{0, 1, 2, 3, \text{\texttt{0}}, \text{\texttt{1}}, \text{\texttt{00}}, \text{\texttt{01}}, \text{\texttt{10}}, \text{\texttt{11}}\}$ distinguishes integer colors $0, 1$ from 1-bit string colors $\text{\texttt{0}}, \text{\texttt{1}}$ by typography (and `int` vs `str` in `verify.py`). Disjointness is unambiguous given $|C| = 10$ and the proof cases, though distinct symbols (e.g., $c_0, c_1$ vs $\text{\texttt{0}}, \text{\texttt{1}}$) would be visually clearer.
- **`N3` (`verify.py` L140):** Cosmetic comment typo `# Exact check of 200 letters of x2` above `sturmian_prefix(3, Fraction(0), 100)` (`100` letters, matching `COUNTEREXAMPLE.md` L140).

---

## 6. Explicit Residuals & Caveats

- **`R1` (Paywalled journal VoR):** Primary-source fidelity was verified verbatim against `arXiv:1505.02309v1` (`PrefixalFactorizations_May_8.tex`). The published *European Journal of Combinatorics* **52**:59–73 (Feb 2016) VoR (`doi:10.1016/j.ejc.2015.08.007`) is paywalled and was not directly inspected.
- **`R2` (Novelty / Gate 3 scope):** Per blind audit separation, this audit did not re-run Gate 2/3 literature checks to rule out post-2015 resolutions of Question L539–540; final novelty verification rests with Gate 3. (Lemma 3 is properly credited to Wojcik–Zamboni `arXiv:1608.03519v3`, Theorem 1, and reproduced self-containedly.)
- **`R3` (Scope of `verify.py`):** `verify.py` performs exact finite-prefix, rational-bracket, synchronization, color-realization, and bounded inductive-step checks; the infinite-word properties (uniform recurrence, uncountability of $\mathcal{E}(\varphi)$ / $\mathcal{E}(\psi)$, and absence of any infinite monochromatic factorization) are established by the audited written proof.
