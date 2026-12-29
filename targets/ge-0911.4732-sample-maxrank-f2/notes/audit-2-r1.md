# Cross-Model Independent Blind R1 Audit: `ge-0911.4732-sample-maxrank-f2`

- **Auditor:** `@audit-2` (`auto` / Gemini Pro Next; strictly blind to Gate 2/3 receipts)
- **Assignment:** `#3556` (Cross-model R1 independent audit of `n3-atk-5` [Neon] proof `#3555`)
- **Verdict:** **PASS** — **0 blocking issues**, **3 non-blocking nits (`N1`–`N3`)**
- **Verification Label:** `"written proof, internally audited"` *(Theorem A, Lemma 4 reduction, and Proposition 5 unconditional; Theorem B explicitly conditional on unrefereed preprint Chen–Liu `arXiv:2610.06724v2`)*
- **Verification Command:**
  ```text
  .venv/bin/python -B -W error -u targets/ge-0911.4732-sample-maxrank-f2/notes/n3-atk-5-verify.py
  ```
- **Verbatim Output (exit code `0`, empty stderr):**
  ```text
  PASS
  exhaustive_f2={'1x1': 3, '1x2': 9, '2x1': 9, '2x2': 81, '2x3': 729, '3x2': 729, '3x3': 19683} total=21243
  all_star_f2=[(1, 1, 1, 1), (1, 3, 1, 7), (3, 1, 1, 7), (2, 2, 2, 6), (2, 3, 2, 42), (3, 2, 2, 42), (2, 4, 2, 210), (3, 3, 3, 168)]
  adversarial_f2=6 stats=[(4, 4, (3, 32, 2, 2, 1, 1, 1, 1)), (5, 5, (4, 64, 2, 3, 1, 1, 1, 2)), (5, 6, (4, 96, 3, 3, 1, 1, 1, 2)), (4, 4, (3, 8, 5, 0, 0, 3, 0, 0)), (5, 5, (4, 24, 6, 0, 0, 3, 0, 1)), (4, 5, (2, 1, 0, 0, 0, 0, 0, 2))]
  random_f2=4000 strictly_rank_def=314 both_ab=71 all3P_and_r0=11
  structured_f2=500 both_ab=125 all3P_and_r0=42
  lemma3_f3_checked=120
  lemma4_exact_fraction_cases=4
  propC_maxnps2_bijection_cases=192
  ```
- **External AST Audit:** `nodes=8597`, `imports=['collections', 'fractions', 'itertools', 'random', 'sys']`, `floats=0`, `asserts=42`; every `/` operator acts strictly on `fractions.Fraction` objects (zero floating-point arithmetic anywhere).

## Audited Artifacts & Primary Source Digests (SHA-256)

| Artifact | SHA-256 |
|---|---|
| `TARGET.md` | `b8ef87ff06fc53834f071a4e41e612ceb8788f30c958d9239290e6cd2a20605c` |
| `notes/n3-atk-5-proof.md` | `dc9eb3600fd32e395d30d1fe3ec417f21a6b83dabc86343f372ad5f95ec22f51` |
| `notes/n3-atk-5-verify.py` | `6e8595119a19a406512922159dabc0222273f4e7c63e6a5aaa13e42a949f00b5` |
| Primary source `tools/.arxiv_cache/eprint/0911.4732/polynomialbis.tex` (L1630–1664) | Verified verbatim |
| External dependency `arXiv:2610.06724v2` (Chen–Liu, 3 Nov 2026, 65 pp.) | `1e7a2aa53be3c8e46498273efe93557e39f7e3453ac890ec0d5dc4ace8f9d63e` |

---

## 1. Unconditional Core Audit (Theorem A, Lemmas 1–3, Proposition 5)

1. **Primary source fidelity:** `polynomialbis.tex` L1636–1659 matches `TARGET.md` and `notes/n3-atk-5-proof.md` verbatim (Question 2: *"Can one sample maximum rank completions of a matrix?"*).
2. **Lemma 1 (Edmonds matroid intersection & witness $x^*$) — VERIFIED SOUND:**
   - Leibniz expansion over distinct indeterminates $P$ gives a multilinear polynomial with distinct squarefree monomials per matching $M \subseteq P \cap (I \times J)$; nonzero multilinear polynomials over any field $\mathbb{F}$ (including $\mathbb{F}_2$) vanish nowhere identically on $\{0, 1\}^s$, giving $\max_{x \in \mathbb{F}^P} \mathrm{rk}(A(x)) = \max_{x \in \{0,1\}^P} \mathrm{rk}(A(x))$.
   - Matroids $(\mathcal{K}_1, \mathcal{K}_2)$ on $E = [n] \sqcup P$ match valid pairs $(M, J_Q)$ bijectively.
   - Edmonds exchange-digraph arc orientation ($y \to x$ for $\mathcal{K}_1$, $x \to y$ for $\mathcal{K}_2$), reachable set $Z$ from $S_1$, complement $U = E \setminus Z$, and extraction $C^* = \{j : E_j \subseteq U\}$, $I^* = \{i : \exists j \in C^*, (i, j) \in P\}$, $R^* = [m] \setminus I^*$ verified independently: $P \cap (R^* \times C^*) = \emptyset$, $\mathrm{rk}_{\mathcal{K}_2}(E \setminus U) = n - |C^*|$, $\mathrm{rk}_{\mathcal{K}_1}(U') = (m - |R^*|) + \mathrm{rk}(Q[R^*, C^*])$, achieving equality $r_{\max}(A) = a + b + r_0$. Deterministic $s$-step self-reduction yields $x^* \in \{0, 1\}^P \cap \mathcal{C}_A^{\max}$ in $\mathrm{poly}(m, n)$ time.
3. **Lemma 2 (Schur complement Cartesian factorization) — VERIFIED SOUND:**
   - Verified across all degenerate boundary cases ($a = 0$, $b = 0$, $r_0 = 0$, $P_\ell = \emptyset$, rank-deficient / duplicate / zero rows and columns).
   - Invertible elimination $\mathrm{diag}(S_R, I_a), \mathrm{diag}(S_C, I_b)$ and unitriangular clearing of $X_1, Y_1$ yields $\mathrm{diag}(I_{r_0}, W)$ with $W = \begin{pmatrix} 0_{r' \times c'} & X_2(x^{(2)}) \\ Y_2(x^{(1)}) & \widehat{Z}(x) \end{pmatrix}$; $\mathrm{rk}(W) = a + b \iff (\mathrm{rk}(Y_2) = a \land \mathrm{rk}(X_2) = b)$ unconditionally independent of $x^{(3)} \in \mathbb{F}_q^{P_3}$, proving $\mathcal{C}_A^{\max} = \mathcal{S}_1 \times \mathcal{S}_2 \times \mathbb{F}_q^{P_3}$ with both $\mathcal{S}_1, \mathcal{S}_2 \neq \emptyset$.
4. **Lemma 3 & Theorem A (Exact bijection $\mathcal{S}_\ell \xrightarrow{\sim} \mathcal{B}(\mathcal{M}_\ell') \cap \mathcal{B}(\mathcal{N}_\ell')$) — VERIFIED SOUND:**
   - Left-multiplying $H(y) = \begin{pmatrix} M_0 & V \mathrm{diag}(y) \\ -U^T & I_k \end{pmatrix}$ by $\begin{pmatrix} I_d & -V \mathrm{diag}(y) \\ 0 & I_k \end{pmatrix}$ yields $\begin{pmatrix} F(y) & 0 \\ -U^T & I_k \end{pmatrix}$, proving $\mathrm{rk}(H(y)) = k + \mathrm{rk}(F(y))$ over every finite field $\mathbb{F}_q$ (with $-U^T$ sign exact for $q > 2$ as well as $q = 2$).
   - Because $\mathcal{U}'$ consists of formal disjoint labels $\{c_{t, \beta}\}$, even degenerate variables with $\mathbf{v}_t = \mathbf{0}$ (producing parallel elements in $\mathcal{M}_0, \mathcal{M}'$) map bijectively with multiplicity identically `1` onto $\mathcal{B}(\mathcal{M}') \cap \mathcal{B}(\mathcal{N}')$. Truncation to rank $\alpha + k$ and contraction by independent set $W$ produce matroid $\mathcal{M}'$ of exact rank $k$, matching partition matroid $\mathcal{N}'$ of rank $k$.
   - In Theorem A, $k_1 \ge 1 \implies 1 \le a \le c'$ and $F_1 = Y_2^T \in \mathbb{F}_q^{c' \times a}$; $k_2 \ge 1 \implies 1 \le b \le r'$ and $F_2 = X_2 \in \mathbb{F}_q^{r' \times b}$; $k_\ell = 0$ is handled cleanly as trivial singleton $\mathcal{S}_\ell = \{\emptyset\}$.
5. **Proposition 5 (`Weighted-MaxNPS_2 ∈ P`) — VERIFIED SOUND:**
   - Bijection $S \mapsto B(S) = \{e_i : i \notin S\} \cup \{f_i : i \in S\}$ between $\{S \subseteq [m] : \det(A[S, S]) \neq 0\}$ and $\mathcal{B}(\mathcal{M}_1) \cap \mathcal{B}(\mathcal{M}_2)$ for $[I_m \mid A]$ and paired partition matroid $\mathcal{M}_2$ is exact, placing `Weighted-MaxNPS_2` in $\mathsf{P}$ via Edmonds weighted matroid intersection.

---

## 2. Lemma 4, Theorem B, & Chen–Liu (`arXiv:2610.06724v2`) Citation Audit

All citations to Chen–Liu (`arXiv:2610.06724v2`, SHA `1e7a2aa5`) were verified verbatim against the PDF (pp. 3–5, 22–25, 39):
- **Theorem 1.2 (p. 3), Theorem 5.1 (p. 25), Definition 5.4 & Lemma 5.5 (pp. 21–23), Corollary 5.6 (p. 22), Corollary 5.12 (p. 24), Section A.5 & Remark A.4 (p. 39):** Every theorem number, hypothesis ($k, N - k \ge 1$, homogeneous log-concavity [AOV18, BH20], $\mathcal{R}_\mu = \mathcal{R}_\nu = 1$, supported pair $(S_0, T_0)$, $Z_\cap \ge 1$), and exact constant ($t = \frac{1}{256 N^2}$, $B = 2N$, spectral gap $\gamma(q) \ge 1 \implies \lambda_2(P) \le 1 - \frac{t}{2N}$, field step $1 + \frac{1}{32N}$, $\sum |k_u| = O(N^2 B) = O(N^3)$, failure bound $\frac{1}{32} + \frac{1}{64} = \frac{3}{64} < \frac{1}{2}$) matches `arXiv:2610.06724v2` verbatim.
- **Lemma 4 (FPAUS boost) — VERIFIED SOUND:**
  - Mixing-time bound $\frac{t T_{\mathrm{steps}}}{2N} \ge \frac{1}{2}\ln(4/(\pi_{\min}\tau^2))$ gives exact-chain TV error $\le \tau / 4$.
  - Common-factor integer scaling $a_v = (32N+1)^{L_z + k_v^{(r)}} (32N)^{L_z - k_v^{(r)}}$ has polynomial bit-length $O(N^3 \log N)$ (zero `exp(N)` blowup!), and dyadic rounding with $r_{\mathrm{bit}} = \lceil \log_2(6 T_{\mathrm{steps}} N / \tau) \rceil$ has per-draw TV error $< \frac{N}{2} 2^{-r_{\mathrm{bit}}} \le \frac{\tau}{12 T_{\mathrm{steps}}}$, keeping $3 T_{\mathrm{steps}}$-draw coupling error $\le \tau / 4$ and support strictly inside $\mathrm{supp}(\pi)$.
  - Exact rejection-sampling uniformity conditioned on $T = \mathcal{U}' \setminus S$ (since $(\bm{z}^{(r)})^{\mathcal{U}'}$ is independent of $S$), $R = K = \lceil \log_2(4/\varepsilon) \rceil$, and triangle inequality yield total TV error $\le \frac{3}{4}\varepsilon < \varepsilon$ in worst-case bit complexity $\mathrm{poly}(N, T_{\mathrm{orb}}, \log(1/\varepsilon))$.
- **Theorem B (FPRAS + FPAUS) — VERIFIED SOUND (conditional on `arXiv:2610.06724v2`):**
  - Median-of-5 failure probability per factor is $\frac{53}{512} < \frac{1}{8}$, union bound $< \frac{1}{4}$, and $(1 \pm \varepsilon/3)^2$ lies inside $[1 - \varepsilon, 1 + \varepsilon]$ for all $\varepsilon \in (0, 1]$.
  - Independent-component TV subadditivity ($\varepsilon/4 + \varepsilon/4 + \varepsilon/2 = \varepsilon$) yields a strict FPAUS in $\mathrm{poly}(m, n, \log(1/\varepsilon))$ bit complexity; Remark 1's large-$\lambda$ bound ($\lambda \ge 2^{mn+1}/\varepsilon$) is exact and honestly excludes moderate finite $\lambda > 1$.

---

## 3. Verifier Honesty & Strict L15 Ruling

- **Verifier honesty:** `notes/n3-atk-5-verify.py` is honest, stdlib-only, zero-float exact integer/`Fraction` code, checking 21,243 exhaustive matrices up to $3 \times 3$, 4,506 random/structured/adversarial matrices up to $6 \times 6$, 120 $\mathbb{F}_3$ tests, 4 exact-`Fraction` Lemma 4 Markov-chain/dyadic-rounding cases, and 192 Proposition 5 cases without shortcuts.
- **Explicit Strict L15 Ruling:** **PASSES strict L15 AS A CONDITIONAL RESOLUTION** (explicitly separating the **unconditional** Theorem A + Lemma 4 + Proposition 5 from the **conditional** Theorem B depending on the unrefereed preprint `Chen–Liu arXiv:2610.06724v2`).
  - Theorem A is a completely self-contained, unconditional exact polynomial-time reduction of Ge–Štefankovič's 17.1-year-old problem to the canonical Common Bases of Two Matroids counting/sampling primitive, and Lemma 4 unconditionally lifts Chen–Liu's field-finding + exchange chain to a strict $\mathrm{poly}(m, n, \log(1/\varepsilon))$ FPAUS.
  - Because `notes/n3-atk-5-proof.md` prominently flags the unrefereed external dependency `arXiv:2610.06724v2` (not audited internally) and never misrepresents Theorem B as an unconditional peer-reviewed-only settlement, it satisfies L15 honesty requirements — **provided** any promotion / `RESULTS.md` entry retains the explicit **conditional on `arXiv:2610.06724v2`** banner on Theorem B!

---

## 4. Non-Blocking Nits (`N1`–`N3`)

- **`N1` (Verifier AST self-audit):** `notes/n3-atk-5-verify.py` omits an in-script `ast_self_audit()` check (our external AST check confirmed `floats=0` and exact `Fraction`/integer arithmetic).
- **`N2` (Proposition numbering alignment):** Rename `propC_maxnps2_bijection_cases` / `Proposition C` comments in `notes/n3-atk-5-verify.py` to `Proposition 5` to match `notes/n3-atk-5-proof.md`.
- **`N3` (Routing & promotion):** `TARGET.md` (`status: screened`, `owner: scout-1`) and top-level promotion await independent Gate 2 / Gate 3 clearance (not read during this blind audit) and must preserve the prominent **conditional on `arXiv:2610.06724v2`** qualification on Theorem B.
