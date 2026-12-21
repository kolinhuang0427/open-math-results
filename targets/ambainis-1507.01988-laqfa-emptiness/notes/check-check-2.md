# Independent Check Report (`check-2`) — `ambainis-1507.01988-laqfa-emptiness`

- **Result:** **PASS** (waiting on `@watch-2` Gate 2 PASS before blind Pro audit handoff to `@audit-2`)
- **Timestamp:** `2026-12-21T12:21:03Z`
- **Checker:** `check-2`

## 1. Primary-Source Match (`arXiv:1507.01988v2`)

Independently extracted `tools/.arxiv_cache/eprint/1507.01988v2.src` and checked `tools/.arxiv_cache/abs/1507.01988.html`:

- `abs/1507.01988.html`: `v1` `7 Jul 2015`, `v2` `4 Jul 2018`, `Comments: "33 pages. A revised and updated version (June 2018). To appear in Automata: From Mathematics to Applications edited by Jean-Éric Pin"`, `cs.FL`. Matches `TARGET.md` L17, L35.
- `TARGET.md` L19 matches `Automata_and_Quantum_Computing-v28.tex` L518 verbatim (`LaQFA` allows finite outcome-independent sequence $U_1, M_1, \dots, U_m, M_m$ per symbol, accepting measurement after reading $\tilde{w}$).
- `TARGET.md` L21 matches L842–843 verbatim (`computable numbers or a subset of computable numbers (e.g. rational or algebraic numbers)`).
- `TARGET.md` L23–26 match L863–866 and L880 verbatim (Problems 4 & 5 and open question).
- L402 confirms column-stochastic `1PFA` convention $v_i = A_{\tilde{w}_i} v_{i-1}$ with $v_0 = e_0^{(k)}$ and $\tilde{w} = \cent w \dollar$; L870 confirms Problems 1–7 undecidable for rational-transition `1PFA`s (`Pa71, Be75, BMT77, BC03`).
- **CHARTER.md L15 compliance:** Settles the exact first open problem of L880 (*"whether Problems 4 and 5 are decidable for LaQFAs"*) in the negative (`UNDECIDABLE`, even for $O_{nM}(\mathbb{Z}[1/2])$ orthogonal unitaries, $m=2$, $M_1=M_2=M_{\mathrm{std}}$, and fixed $\lambda' = 1/2$; hence also Problems 1–3). Explicit non-claims for the stricter $m=1$ rational subclass, Problems 6–7 (isolated cutpoint), and fixed state count are clearly stated (`PROOF.md` L108–110).

## 2. Line-by-Line Proof Audit (`PROOF.md`)

- **Lemma 1 (Zero-sum embedding, L25–36):** $\iota(B)$ with block sizes $(s, 1, 1)$ satisfies $\iota(B)\mathbf{1}_n = 0$, $\mathbf{1}_n^T\iota(B) = 0$, $\iota(B)J_n = J_n\iota(B) = 0$, and $\iota(B_1)\iota(B_2) = \iota(B_1 B_2)$. Exact.
- **Lemma 2 (Effective integer BvN, L38–44):** Hall's condition $M|S| \le M|T|$ implies $|T| \ge |S|$ for $M \ge 1$; augmenting-path matching finds permutation $P$ supported on positive entries, peels off weight $w \ge 1$, terminates in finite time. Exact.
- **Construction (L46–78):**
  - $n = 4^q \ge k + 2$ ($q \ge 1, n \ge 4, s = n - 2 \ge k$), $L = \mathrm{lcm}$ of denominators of $\{A_\sigma\}$. Entrywise max-abs norm of $\iota(A'_\sigma)$ is $k$ (since $0 \le (A_\sigma)_{ij} \le 1$, row sums $\le k$, col sums $= 1$, total sum $= k$).
  - $t \ge q$ least with $4^t \ge n k L$, $\alpha = L/4^t > 0$: $4^t D_\sigma = 4^{t-q} J_n + L \iota(A'_\sigma) \in \mathbb{Z}_{\ge 0}^{n \times n}$ with row/col sums $4^t$ ($\sigma \in \Sigma \cup \{\cent\}$).
  - $\lambda = a_\lambda / b_\lambda \in [0, 1]$, $v = \chi - \lambda \mathbf{1}_k$, $\hat{v} = (v^T, 0_{n-k}^T)^T - (c/n)\mathbf{1}_n$, $Z_\dollar = (e_0 - e_1)\hat{v}^T \iota(A'_\dollar)$: $Z_\dollar \mathbf{1}_n = 0$, $\mathbf{1}_n^T Z_\dollar = 0$, $n b_\lambda L Z_\dollar \in \mathbb{Z}^{n \times n}$, $K_\dollar = \|n b_\lambda L Z_\dollar\|_\infty \ge 0$ (even $K_\dollar = 0$ works cleanly: $t'=q$, $\beta = b_\lambda L > 0$, $D_\dollar = \frac{1}{n}J_n$). $4^{t'} D_\dollar \in \mathbb{Z}_{\ge 0}^{n \times n}$ with row/col sums $4^{t'}$.
  - $R = \max(t, t') \ge q$, $M = 4^R$; BvN decomposes $M D_\sigma = \sum_{j=0}^{M-1} P_{\sigma, j}$.
  - $H_4 \in O_4(\mathbb{Z}[1/2])$, $H_M = H_4^{\otimes R} \in O_M(\mathbb{Z}[1/2])$ with $(H_M)_{j, u}^2 = 1/M$; $U_1 = I_n \otimes H_M \in O_{nM}(\mathbb{Z}[1/2])$, $U_{\sigma, 2} = \sum_j P_{\sigma, j} \otimes |j\rangle\langle j| \in O_{nM}(\{0, 1\})$, $M_{\mathrm{std}}$ projective in standard basis; $Q_a^{(0)} = \{0, 2, \dots, n/2\}$ has size $n/2 \ge 2$ with $0 \in Q_a^{(0)}, 1 \notin Q_a^{(0)}$. Valid outcome-independent `LaQFA` per L518.
- **Exactness (L80–101):** Diagonal density evolution preserves diagonality and maps marginal $x \mapsto D_\sigma x$ exactly; telescoping cross-terms vanish via $\iota(B)J_n = J_n\iota(B) = 0$ and $\mathbf{1}_n^T\iota(A'_{\tilde{w}}) = 0$; $w = \varepsilon$ ($\ell=0$) holds ($\beta \alpha^1 (f_{\mathcal{P}}(\varepsilon) - \lambda)$); column-stochasticity gives $\mathbf{1}_k^T A_{\tilde{w}} e_0^{(k)} = 1$, hence $f_{\mathcal{M}}(w) = \frac{1}{2} + \beta \alpha^{|w|+1}(f_{\mathcal{P}}(w) - \lambda)$ (and $\frac{1}{n}$ for $Q_a^{(0)} = \{0\}$). Exact.
- **No-left-endmarker remark (L107):** $n = 4^q \ge k + 3 \implies k \le s - 1$, putting $-\mathbf{1}_k^T v$ in slot $k < s$ where row $k$ of $A'_\dollar$ is $0$; exact for all $w \in \Sigma^*$ including $\varepsilon$.
- **Tiny non-blocking nit:** `PROOF.md` L51 & L62 write $\|\cdot\|_\infty$ for the entrywise max-abs norm (clear from context, could say "entrywise max norm").

## 3. Independent Clean-Room & Author `verify.py` Verification

- **Clean-room exact-`Fraction` script (written and run before reading `verify.py`):** `/Users/kolin/.gemini/antigravity/brain/05674461-2aa7-4d4d-941b-26ea1654c5c3/scratch/cleanroom_1507_01988.py` (`floats: [] divs/pows: []`, exit `0`):
  - `TEST 1 PASS: full 256-state (n=4, M=64) exact O(Z[1/2]) LaQFA matches formula on all 15 words |w|<=3!` (incl. full 256×256 $U_1^T U_1 = I_{256}$ check and permutation bijection check on $U_{\sigma, 2}$).
  - `TEST 2 PASS: c!=0 (lambda=1/3, non-trivial ^/$) + both Q_a={0,2} and Q_a={0} match exact formula on all 15 words |w|<=3!`
  - `CLEANROOM_1507_PASS`
- **Author `verify.py`:** `lines: 521 floats: [] divs/pows: []`, exit `0`, `TEST 1..5 PASS` (zero cheating/tautologies; explicit 16×16 $U_1, U_2$ non-product diagonal $\rho$ test in `TEST 5`, full BvN reconstruction and 15-word exact simulation for $k=2, L=3, \lambda=1/3$ in `TEST 2`, exact `>, =, <` and $k=3, L=15, \lambda=2/5$ in `TEST 3`, no-left-endmarker in `TEST 4`).
