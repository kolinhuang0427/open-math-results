# Blind Adversarial Pro Audit: `targets/raz-mckenzie-1999-const-gadget-lifting`

- **Auditor:** `audit-68` (strictly blind Pro audit; zero access to `notes/*`)
- **Date (UTC):** `2026-12-07`
- **Audited Files:** [CHARTER.md](file:///home/antigravity/kolinhuang0427/open-math/CHARTER.md), [TARGET.md](file:///home/antigravity/kolinhuang0427/open-math/targets/raz-mckenzie-1999-const-gadget-lifting/TARGET.md), [PROOF.md](file:///home/antigravity/kolinhuang0427/open-math/targets/raz-mckenzie-1999-const-gadget-lifting/PROOF.md), [verify.py](file:///home/antigravity/kolinhuang0427/open-math/targets/raz-mckenzie-1999-const-gadget-lifting/verify.py)
- **Overall Verdict:** **PASS** *(all core theorems, protocols, lower bounds, citations, scope boundaries, and exact arithmetic verifications hold unconditionally; 3 minor non-blocking editorial precision notes recorded below)*

---

## 1. Primary-Source Fidelity & Honest Scope

All primary published sources were inspected directly (PDF/HTML verbatim):

1. **Raz–McKenzie (1999):** *Separation of the Monotone NC Hierarchy*, *Combinatorica* 19(3):403–435 (1999) — bibliographic citation accurate.
2. **Chattopadhyay–Filmus–Koroth–Meir–Pitassi (`CFKMP19`, `arXiv:1904.13056v4` / *SICOMP* 2021):**
   - Both verbatim quotes in [TARGET.md](file:///home/antigravity/kolinhuang0427/open-math/targets/raz-mckenzie-1999-const-gadget-lifting/TARGET.md#L21-L24) match `arXiv:1904.13056v4` §1.1 (p. 2) and §1.4 (p. 7) word-for-word (including the original's missing article in *"there remains major open problem of the lifting literature to prove a lifting theorem that uses gadgets of constant size"*).
   - The linear-potential analysis cited in `Remark 5.2` (tracking weighted deficiencies $\Phi = w_A D_\infty(X_{\mathrm{free}}) + w_B D_\infty(Y_{\mathrm{free}})$) accurately captures the `CFKMP19` min-entropy framework (cf. ICALP 2019 §3.2 / `arXiv:1904.13056v4` §4.3).
3. **Podolskii–Sluch (*ICALP 2024*, `arXiv:2310.20606v2` §5):**
   - Directly inspected §5 (pp. 12–14): `Definition 25` defines $f_k$, `Theorem 26` proves $\mathrm{NADT}_\oplus(f_k) = \mathrm{DT}_\oplus(f_k) = k + 1$, `Theorem 28` gives the covering-code upper bound $D^{\to}_{\mathrm{cc}}(F_k) \le t$ for $F_k(x, y) = f_k(x \oplus y)$, and `Corollaries 30–31` give the linear-$k$ and $\Theta(\sqrt{n \log n})$ vs. $O(\log n)$ separations.
   - **Boundary vs. new results:** Podolskii–Sluch strictly treat **partial XOR functions** ($g = \mathrm{XOR}_2$ only) and do **not** address non-XOR columns, constant rows, $\mathrm{IND}_2$, $\mathrm{MAJ}_3$, $3$-bit gadgets, general $\le 2$-(non-constant-)row gadgets, or **total search problems**. Properly credited in `PROOF.md`.
4. **Podolskii–Shekhovtsov (*ITCS 2025*, `LIPIcs.ITCS.2025.78` / `ECCC TR24-199`):**
   - Directly inspected §2.2 (p. 78:5), §2.3 (pp. 78:6–78:7), and §3.2 (p. 78:8): semi-structured CC restricts Bob to $\mathbb{F}_2$-parities while Alice is unrestricted; §2.2 explicitly defines the model for arbitrary **relations** $f \subseteq (X \times \{0,1\}^m) \times \mathcal{R}$ (covering both partial Boolean functions and total search problems); `Lemma 8` shows $\mathrm{Ind}_m$ is a family of linear functions of order $m$ (so $\mathrm{IND}_2$ has linear diversity $k = 2$, Alice holding the $1$-bit index and Bob holding the $2$-bit array); `Theorem 14` & `Corollary 15` establish $D^{\mathrm{cc}}_{\to\oplus}(f \circ h^n) = \Omega(\log_2 k \cdot D^{\mathrm{dt}}(f))$ for every $k \ge 2$ and every relation $f$.
   - Independently verified that the deterministic simulation of `Beame–Koroth (ITCS 2023)` Algorithm 1 with $\tau = 1/2$ already works at $m = 2$ ($\mathrm{IND}_2$), with Bob-step deficiency penalty $\log_2(1/(1 - 2^{-1/2})) < 1.78$, confirming `PS25` Theorem 14 holds soundly at $k = 2$ with zero hidden edge-case failure.
   - `PROOF.md` properly applies `PS25` only to $\mathrm{IND}_2$ (and does *not* falsely apply semi-structured linear diversity to $\mathrm{MAJ}_3$).
5. **Chattopadhyay–Mande–Sanyal–Sherif (`CMSS23`, *ITCS 2023*, `arXiv:2211.17214v1`):**
   - Directly inspected `Definition 1.1`, `Theorem 1.2` ($\mathsf{PDTsize}(f \circ g) \ge 2^{\mathsf{DT}(f) \cdot k}$ for every $k$-stifled $g$ and every **relation** $f$), `Theorem 1.4` ($\mathsf{PDT}(f \circ g) \ge \mathsf{DT}(f) \cdot k$), and `Claim 1.7` + Appendix A ($\mathrm{IND}_2$ and $\mathrm{MAJ}_3$ are both $1$-stifled). Exact constants match `Corollary 4.3(2)` ($\log_2 \mathrm{PDTsize} \ge \frac{1}{2}\sqrt{n}$ on $\mathcal{S}_{n, 1}$ and $\ge \sqrt{n}$ on $f_{n, \sqrt{n}-1}$).
6. **Beame–Koroth (*ITCS 2023*, `LIPIcs.ITCS.2023.14`):**
   - Directly inspected §1 & §3 (`Theorems 1.2 & 1.4`, pp. 14:4–14:9): refutes LMMPZ Conjecture 1.1 for `IND_m` and `IP_b` below $\log_2 N$ by restricting Bob to inputs with many constant columns ($1^m$ for `IND_m`, $0^b$ for `IP_b`) and explicitly notes (p. 14:9) extension to gadgets having a constant row or constant column. `Theorem 2A` strictly extends the full-image/disperser failure below $\log_2 n$ to **every** Boolean gadget, including row/column-balanced, optimal-discrepancy, constant-row/column-free gadgets $g_b$.
7. **Other cited literature & honest scope boundaries:**
   - `Byramji–Impagliazzo` (*RANDOM 2025*, `LIPIcs.APPROX/RANDOM.2025.55` / `ECCC TR24-202`, lifting randomized DT depth to randomized PDT size for $1$-stifled gadgets; and `arXiv:2511.20023v1` on bounded-depth $\mathrm{Res}(\oplus)$) and `Itsykson–Podolskii–Shekhovtsov` (*CCC 2026*, `ECCC TR26-018` / `LIPIcs.CCC.2026.13`, lifting Resolution width to bounded-depth $\mathrm{Res}(\oplus)$ size for $1$-stifling gadgets such as $\mathrm{MAJ}_3$) are accurately cited.
   - All four explicit scope boundaries ([PROOF.md](file:///home/antigravity/kolinhuang0427/open-math/targets/raz-mckenzie-1999-const-gadget-lifting/PROOF.md#L33-L40)) are completely honest and mathematically verified:
     1. $\ge 3$ non-constant rows and columns ($\mathrm{IP}_2$, $\mathrm{IND}_4$) remain open.
     2. Randomized lifting remains open: verified $R^{\mathrm{dt}}_{1/3}(f_{n, \sqrt{n}-1}) = 1$, $R^{\mathrm{dt}}_{1/3}(\mathcal{S}_{n, 1}) = 0$, and the $\mathrm{UDISJ}_{\lfloor n/(n-k)\rfloor} \to f_{n,k} \circ \mathrm{IND}_2^n$ reduction (using $\mathrm{NAND}_2$ columns $\{3, 1\}$ of $\mathrm{IND}_2$) gives $R^{\mathrm{cc}}(f_{n, k} \circ \mathrm{IND}_2^n) = \Omega(n/(n-k)) = \Omega(R^{\mathrm{dt}}(f_{n, k}))$.
     3. Total Boolean functions: verified $\mathrm{IND}_2$ embeds both $\mathrm{AND}_2$ (cols $\{0, 2\}$) and $\mathrm{NAND}_2$ (cols $\{3, 1\}$), giving $D^{\mathrm{cc}}(f \circ \mathrm{IND}_2^n) \ge R^{\mathrm{cc}}(f \circ \mathrm{IND}_2^n) = \Omega(\mathrm{bs}(f)) = \Omega(D^{\mathrm{dt}}(f)^{1/3})$ via `Zhang (2009)` / `Alekseev–Filmus–Smal (CCC 2024)` and $D^{\mathrm{dt}}(f) \le \mathrm{bs}(f)^3$; linear deterministic lifting remains open.
     4. Constant-width CNF search problems under $\mathrm{IND}_2$ remain open.

---

## 2. Adversarial Audit of Lemma 2.1, Lemma 3.1, and Theorem 1A

- **Lemma 2.1 (Sylvester–Hadamard covering codes $W_n$ and direct sums $W_{N, t}$):** Every step verified — $|W_n| = 2n$, pairwise distance $\in \{n/2, n\}$, exact Parseval identity $\sum_a S_a^2 = n^2 \implies \max_a |S_a| \ge \sqrt{n} \implies R_n = (n - \sqrt{n})/2$, bent-function tightness, and direct-sum parameters $(N, (2N/t)^t, (N - \sqrt{tN})/2)$.
- **Lemma 3.1 ($D^{\mathrm{dt}}(f_{n, k}) = \mathrm{PDT}(f_{n, k}) = k + 1$):** Checked for all $n \ge 2$ and $0 \le k \le n - 1$, including $k = 0$ and affine parity queries. Because $b := B 1^n \in \mathrm{Col}(B)$ and $\mathrm{rank}_{\mathbb{F}_2}(B) \le d \le k$, a basis of $\mathrm{Col}(B)$ has size $\le d$ and expresses $b$ as a sum of $\le d$ columns, yielding a valid $0$-input $z$ of weight $\le k$ indistinguishable from $1^n$ along the PDT path.
- **Theorem 1A (1-round one-way deterministic protocol for $\le 2$ distinct non-constant rows/columns):**
  - Checked all 3 subcases: (1) $\le 2$ distinct rows total ($2R + k < n$, cost $\lceil \log_2 K \rceil$), (2) $\le 2$ non-constant rows + $\le 1$ constant row ($2R + k < n$, cost $\lceil \log_2(K+1) \rceil$, using $f^*_{n, k}(z) = f_{n, k}(\bar{z})$ when $\mathcal{X}_0 = \emptyset, \mathcal{X}_1 \neq \emptyset$), and (3) both constant rows + $\le 2$ non-constant rows ($2R + 3k < n$, cost $\lceil \log_2(K+2) \rceil$).
  - Verified the coordinate partition $[n] = S \sqcup ((B_{01} \cup B_{10}) \setminus K_1^A) \sqcup (B_{00} \setminus K_1^A)$ ($S := B_{11} \cup K_1^A$) is strictly disjoint, the subcube distance formula $\mathrm{dist}(c, A(y)) = |\{i \in B_{00} \cup B_{10} : c_i = 1\}| + |\{i \in B_{01} : c_i = 0\}|$ is exact, and both triangle-inequality bounds ($\le R + \mathbf{1}[\mathcal{X}_1 \neq \emptyset] k$ for $z = 1^n$ vs. $\ge n - (1 + \mathbf{1}[\mathcal{X}_1 \neq \emptyset])k - R$ for $|z| \le k$) hold in every degenerate subcase ($\mathcal{X}_A$ or $\mathcal{X}_B$ empty, $\alpha = \beta$, $\alpha$ or $\beta$ constant, duplicate rows, arbitrary column multiplicities).
  - Verified Corollary 3.2 exact bit-counts ($\lceil \log_2(2n) \rceil = \log_2 n + 1$, $\lceil \log_2(2n + 2) \rceil = \log_2 n + 2$, and for general $t$, $\lceil \log_2((2n/t)^t + 2) \rceil = t(\log_2(n/t) + 1) + 1$) and the strict convexity inequality $1 - H(\frac{1-c}{2}) < c$ for all $c \in (0, 1)$.
  - **Independent out-of-tree adversarial checks (`scratch/adv_audit.py`, `scratch/adv_audit_part2.py`):**
    - Tested all 256 $3$-bit functions under all 8 bipartitions $(0+3, 1+2, 2+1, 3+0)$ at $n = 4, k = 1$ (exhaustively on 22 functions incl. $\mathrm{IND}_2, \mathrm{MAJ}_3$, constant, parity, and randomized on all 256).
    - Exhaustively verified Case (2) ($\mathcal{X}_0 = \emptyset, \mathcal{X}_1 \neq \emptyset$, $3 \times 4$ gadget) with $f^*_{4, 1}(z) = f_{4, 1}(\bar{z})$ over all $3^4 \times 4^4$ inputs.
    - Exhaustively verified Case (3) ($4 \times 4$ gadget with 4 distinct rows and 4 distinct non-constant columns) at $n = 4, k = 0$ over all 8,192 promised inputs out of $4^4 \times 4^4 = 65{,}536$ total inputs, plus simultaneous extreme-boundary stress tests ($|K_1^A| = |B_{00}| = |B_{11}| = |z| = k$) at $n = 16, 64, 256$, and degenerate $0$-non-constant-row, $1$-non-constant-row, and $6 \times 5$ duplicate-row gadgets. **Zero failures.**

---

## 3. Adversarial Audit of Lemma 4.2, Theorem 1B, and Corollary 4.3

- **Totality of $\mathcal{S}_{n, t}$ (Lemma 4.2(1)):** For every $m \ge 1, t \ge 1, n = t \cdot 4^m$, $\tau_{n, t} = \frac{1}{2}\sqrt{tn} = t \cdot 2^{m-1} \in \mathbb{Z}_{\ge 1}$. Applying Lemma 2.1(3) to $\bar{z}$ guarantees a $w \in W_{n, t}$ with $\mathrm{dist}(z, w) \ge (n + \sqrt{tn})/2 > \tau_{n, t}$, so $\mathcal{S}_{n, t}(z) \neq \emptyset$ for **every** $z \in \{0, 1\}^n$ (zero undefined inputs). At $t = 1$, $d_{\min}(W_n) = n/2 = 2^{2m-1} \ge 2^m = 2\tau_{n, 1}$, so by the triangle inequality at least $2n - 1$ of the $2n$ codewords are valid for every $z$.
- **Query lower bounds (Lemma 4.2(2)):**
  - $D^{\mathrm{dt}}(\mathcal{S}_{n, t}) \ge C(\mathcal{S}_{n, t}) \ge \tau_{n, t}$: verified (fixing $< \tau_{n, t}$ bits lets adversary set all unqueried bits to $w_i$, giving $\mathrm{dist}(z', w) < \tau_{n, t}$).
  - $\mathrm{PDT}(\mathcal{S}_{n, t}) \ge \tau_{n, t}$: verified (consistent path on $0^n$ reduces to full row-rank $M \in \mathbb{F}_2^{d' \times n}$ with $d' \le d < \tau_{n, t}$; shifted RREF system $M u = b \oplus M w$ has a solution $u$ supported solely on the $d'$ pivot columns, hence $|u| \le d' < \tau_{n, t}$ and $z = w \oplus u$ satisfies all path constraints including redundant/affine ones; also holds at $d' = 0$). Independently brute-forced all $65{,}535$ nonzero parities on $\mathcal{S}_{16, 1}$ confirming $\mathrm{PDT}(\mathcal{S}_{16, 1}) \ge 2$.
  - $\mathrm{AND\text{-}DT}(\mathcal{S}_{n, t}) \ge \tau_{n, t}$ and $\mathrm{OR\text{-}DT}(\mathcal{S}_{n, t}) \ge \tau_{n, t}$: verified for monotone conjunctions $\bigwedge_{i \in S} z_i$ and disjunctions $\bigvee_{i \in S} z_i$ as defined in §1 (following edge $0$ on nonempty conjunctions is always consistent with $0^n$, and falsifying one index $i_\ell \in S_\ell$ per queried set changes $\le d < \tau_{n, t}$ bits of $w$; symmetric for OR-DT).
- **Theorem 1B (2-round deterministic protocol for $\le 2$ distinct rows/columns):**
  - Round 1 (Alice $\to$ Bob, exact $t$ bits): sends $a_j = \mathbf{1}[|\tilde{x}^{(j)}| \ge n'/2]$ for each block $j \in [t]$, guaranteeing $|\{r \in [n'] : \tilde{x}_r^{(j)} = a_j\}| \ge n'/2$ since $n' = 4^m$ is even (even at exact $n'/2$ ties).
  - Round 2 (Bob $\to$ Alice, exact $t(\log_2(n/t) + 1)$ bits): sets $w^{*(j)}_r = 1 - \alpha_{a_j}(y_{I_j, r})$, guaranteeing $\mathrm{dist}(z^{(j)}, w^{*(j)}) \ge n'/2$ regardless of whether $\alpha_0(y_i) = \alpha_1(y_i)$ on any subset of coordinates. Picks $c^{(j)} \in W_{n'}$ with $\mathrm{dist}(w^{*(j)}, c^{(j)}) \le (n' - \sqrt{n'})/2$. Triangle inequality gives $\mathrm{dist}(z^{(j)}, c^{(j)}) \ge \frac{1}{2}\sqrt{n'}$ per block, summing to $\mathrm{dist}(z, c) \ge \frac{1}{2}\sqrt{tn} = \tau_{n, t}$.
  - Exact protocol tree depth: $t + t(2m + 1) = t(\log_2(n/t) + 2)$ bits with zero rounding/prefix overhead, because $|W_{4^m}| = 2^{2m+1}$ is an exact power of $2$, and the transcript directly identifies the shared output $c \in W_{n, t}$ to both players.
  - **Independent adversarial tests (`scratch/adv_audit.py`):** Verified over all 256 $3$-bit gadgets under all 8 bipartitions at $n = 4$, plus adversarial bent-function worst cases ($1 - \alpha_{a_j}(y)$ equal to an exact bent function, simultaneously with exact $|\tilde{x}^{(j)}| = n'/2$ ties) at $n = 16, 64, 256$ ($t = 1, 4$), duplicate-row $5 \times 4$, constant-row, and $1$-row gadgets. **Zero failures.**
- **Corollary 4.3:**
  - Every $3$-bit gadget under every bipartition ($1+2, 2+1, 0+3, 3+0$) gives one player $\le 1$ bit ($\le 2$ distinct rows or columns), ruling out polynomial deterministic lifting on partial functions and total search problems; any such gadget requires $b, b' \ge 2$ (arity $\ge 4$, $\ge 3$ distinct rows and columns, and $\ge 3$ distinct non-constant rows/columns for partial functions).
  - Exponential separation from `PS25` ($\Omega(\sqrt{n})$) and `CMSS23` ($\log_2 \mathrm{PDTsize} \ge \frac{1}{2}\sqrt{n}$ / $\sqrt{n}$) vs. general $D^{\mathrm{cc}}$ ($\le \log_2 n + 2$) and $D^{\to}$ ($\le \log_2 n + 1$) verified verbatim against both papers. On $f_{n, \sqrt{n}-1} \circ \mathrm{IND}_2^n$, Alice's $\log_2 n + 1$ unrestricted bits are already permitted in `PS25`, so allowing Bob a single non-linear $1$-bit output genuinely collapses communication from $\Omega(\sqrt{n})$ to $\log_2 n + 1$ one-way bits ($\log_2 n + 2$ two-party bits).

---

## 4. Adversarial Audit of Theorems 2A & 2B

- **Theorem 2A (Universal two-sided disperser barrier):**
  - Checked Bernoulli's inequality $(1 - 1/q)^{-q} = (1 + 1/(q-1))^q \ge 1 + q/(q-1) > 2$ for all $q \ge 2 \implies p_q = 1 - (1 - 1/q)^q > 1/2$.
  - Strict stochastic dominance $\Pr[\mathrm{Bin}(k, p_q) \ge \lceil k/2 \rceil] > \Pr[\mathrm{Bin}(k, 1/2) \ge \lceil k/2 \rceil] \ge 1/2$ holds for all $k \ge 1$, giving $D_\infty(X) < 1$ and $H_\infty(X_I) > |I|\log_2 q - 1 \ge (1 - 1/\log_2 q)|I|\log_2 q$ for all nonempty $I \subseteq [n]$ (and trivially for $I = \emptyset$).
  - For $Y = V^{kq} \times \mathcal{Y}^{n - kq}$ with $|V| \ge \lceil r/2 \rceil \ge r/2$, $D_\infty(Y) \le kq$ and $H_\infty(Y_I) \ge |I|(\log_2 r - 1) = (1 - 1/\log_2 r)|I|\log_2 r$ for every $I \subseteq [n]$.
  - Every $(x, y) \in X \times Y$ achieves $g(x_i, y_i) = \sigma$ on at least $\lceil k/2 \rceil$ distinct blocks in $[kq]$.
  - Independently verified exhaustively in exact integer arithmetic on non-power-of-two and boundary pairs $(q, r, n, k) \in \{(2,2,4,2), (2,3,4,2), (3,2,3,1), (3,3,4,1), (3,3,6,2)\}$ (`scratch/adv_audit.py`). **Zero failures.**
- **Theorem 2B (Matching spectral full-image bound) & Example 5.1:**
  - Verified $A_{z_i} = \frac{1}{2}J + \frac{1}{2}(-1)^{z_i} M_g$, balancedness $M_g \mathbf{1}_r = 0, \mathbf{1}_q^T M_g = 0$, orthogonal SVD separation $\sigma_1(A_{z_i}) = \frac{1}{2}\sqrt{qr}$ on $(u_0, v_0)$ with all remaining singular values $\le \lambda \sigma_1(A_{z_i})$, $n$-fold Kronecker product singular values ($\sigma_2(A_z) \le \lambda (\frac{1}{2}\sqrt{qr})^n$), exact vanishing of cross terms in $\mathbf{1}_X^T A_z \mathbf{1}_Y$, and positivity whenever $D_\infty(X) + D_\infty(Y) < 2\log_2(1/\lambda)$.
  - Verified `Example 5.1` ($M_{g_b} = H_{b-1} \otimes \begin{pmatrix} 1 & -1 \\ -1 & 1 \end{pmatrix}$, $\|M_{g_b}\|_2 = 2^{(b+1)/2}$, $\lambda = 2^{-(b-1)/2}$, $2\log_2(1/\lambda) = b - 1$) and independently verified the exact integer minimal polynomial $G(G - 1024 I)(G - 2048 I) = 0$ for the projected $16 \times 16$ Kronecker matrix of $g_2$ at $n = 2$, plus the exact integer Gram identity $G^2 = 32 G$ for $g_4$ ($b = 4$).
  - Verified `Remark 5.2`: $w_A \varepsilon > w_B$ and $w_B \varepsilon > w_A$ ($w_A, w_B > 0$) $\implies \varepsilon > 1 \iff \delta = 1 - \varepsilon/b < 1 - 1/b$, right below Theorem 2A's $(1 - 1/b)$-dense counterexample.

---

## 5. Verifier Audit (`verify.py`)

- **Line-by-line & AST audit:** Pure Python stdlib only (`ast`, `fractions`, `itertools`, `math`, `pathlib`, `random`, `sys`); zero floats, zero complex numbers, zero `ast.Div` (`/`), zero calls to `pow()`, and zero negative exponents on `**` (independently audited via AST walk in `scratch/adv_audit.py`).
- **Execution:** Ran `.venv/bin/python -W error -u targets/raz-mckenzie-1999-const-gadget-lifting/verify.py`: exited with code `0`, printing `[PASS]` on Suites 0–6 and `ALL 7 SUITES PASSED`.
- **Independent out-of-tree adversarial scripts:** Both `scratch/adv_audit.py` and `scratch/adv_audit_part2.py` exited with code `0` under `.venv/bin/python -W error -u`.

---

## 6. Minor Non-Blocking Editorial / Precision Notes

None of the following affects the validity of any formal theorem or proof in `PROOF.md`, and all can be polished optionally:

1. **Executive Summary & `TARGET.md` omission of $f^*_{n, k}(z) = f_{n, k}(\bar{z})$ in Theorem 1A Case (2):** In [PROOF.md](file:///home/antigravity/kolinhuang0427/open-math/targets/raz-mckenzie-1999-const-gadget-lifting/PROOF.md#L15-L17) (and [TARGET.md](file:///home/antigravity/kolinhuang0427/open-math/targets/raz-mckenzie-1999-const-gadget-lifting/TARGET.md#L47)), the summary states that uncomplemented $f_k$ achieves $k = \sqrt{n} - 1$ whenever $g$ has $\le 2$ non-constant rows and $\le 1$ constant row. As formal **Theorem 1A(2)** ([PROOF.md](file:///home/antigravity/kolinhuang0427/open-math/targets/raz-mckenzie-1999-const-gadget-lifting/PROOF.md#L105-L107)) correctly states and proves, when $\mathcal{X}_0 = \emptyset$ and $\mathcal{X}_1 \neq \emptyset$, attaining $k = \sqrt{n} - 1$ requires replacing $f_{n, k}(z)$ with its input-complement $f^*_{n, k}(z) = f_{n, k}(\bar{z})$ (our scratch script explicitly verified that uncomplemented $f_{16, 3}$ collides on a $3$-row gadget with $\mathcal{X}_0 = \emptyset, \mathcal{X}_1 \neq \emptyset$ even under optimal nearest-codeword decoding). Likewise, the summary's symmetric $\le 2$-column case uses $D^{\leftarrow}$ (Bob $\to$ Alice), as Theorem 1A (line 112) already specifies.
2. **Comparison wording vs. `BK23` Theorems 1.2 & 1.4:** [PROOF.md](file:///home/antigravity/kolinhuang0427/open-math/targets/raz-mckenzie-1999-const-gadget-lifting/PROOF.md#L245) summarizes `BK23` Thms 1.2 & 1.4 as refuting the "disperser (full-image) property" of `LMMPZ22`. Strictly speaking, `BK23` Thms 1.2 & 1.4 refuted the stronger subcube-codimension $O(\Delta)$ conjecture (`LMMPZ22` Conjecture 1.1) for constant-column gadgets (`IND`, `IP`), whereas Theorem 2A refutes the **full-image / disperser** invariant $g^n(X \times Y) = \{0,1\}^n$ for *every* Boolean gadget (including balanced constant-row/column-free ones), while not refuting `LMMPZ22` Conjecture 1.1 for balanced gadgets (since fixing $I = [kq]$ of size $|I| = kq \approx D_\infty(Y)$ leaves $\mathcal{X}^{n-kq} \times \mathcal{Y}^{n-kq}$). Theorem 2A's statement and proof are completely accurate and make no overclaim.
3. **Minor notation / citation polish:**
   - [PROOF.md](file:///home/antigravity/kolinhuang0427/open-math/targets/raz-mckenzie-1999-const-gadget-lifting/PROOF.md#L91) cites `arXiv:2310.20606` §5 by an internal TeX label `thm:counterexample_dtp_large`; in `arXiv:2310.20606v2` PDF this is **Theorem 26**.
   - [PROOF.md](file:///home/antigravity/kolinhuang0427/open-math/targets/raz-mckenzie-1999-const-gadget-lifting/PROOF.md#L237) writes $D^{\to \oplus}$ instead of `PS25`'s $D^{\mathrm{cc}}_{\to \oplus}$ (clarifying multi-round semi-structured CC vs. one-way).
   - [PROOF.md](file:///home/antigravity/kolinhuang0427/open-math/targets/raz-mckenzie-1999-const-gadget-lifting/PROOF.md#L250) calls $(1 - 1/\log_2 q)$-density "Maximal nontrivial blockwise min-entropy rate", which is nontrivial for $q, r \ge 3$ and vacuous ($0$-dense) at $q = 2$ or $r = 2$ (though mathematically true for all $q, r \ge 2$).

---

## Final Verdict

**PASS.** Every theorem (`Theorem 1A`, `Corollary 3.2`, `Lemma 4.2`, `Theorem 1B`, `Corollary 4.3`, `Theorem 2A`, `Theorem 2B`, `Example 5.1`, `Remark 5.2`), every primary-source quotation and attribution, every scope boundary, and the pure-stdlib exact verifier [verify.py](file:///home/antigravity/kolinhuang0427/open-math/targets/raz-mckenzie-1999-const-gadget-lifting/verify.py) withstand ruthless adversarial scrutiny.
