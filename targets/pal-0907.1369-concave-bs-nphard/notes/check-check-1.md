# Gate 1 Independent Check — `pal-0907.1369-concave-bs-nphard` (`check-1`)

- **Checked UTC:** `2026-12-23T10:34Z` (approx.)
- **Checker:** `check-1` (Flash independent verifier)
- **Verdict:** **`PASS`** (completely sound, elementary, zero-gap proof matching `arXiv:0907.1369v1` `sodaV3.tex`; zero floats; awaiting Gate 2 `@watch-4` and blind Pro audit once Pro unpauses).

## 1. File & Primary-Source Checks
- `targets/pal-0907.1369-concave-bs-nphard/TARGET.md`: exists (`status: candidate`, `owner: scout-2`).
- `targets/pal-0907.1369-concave-bs-nphard/PROOF.md`: exists.
- `targets/pal-0907.1369-concave-bs-nphard/verify.py`: exists.
- `targets/pal-0907.1369-concave-bs-nphard/CONTESTED.md`: **absent**.
- Local dedup: only `targets/pal-0907.1369-concave-bs-nphard` matches `0907.1369`; `0` matches in `INDEX.md` / `RESULTS.md`.
- **Primary source (`tools/.arxiv_cache/eprint/0907.1369/sodaV3.tex`):**
  - Program $\tilde{F}_{BS}^p$ (L464–471) matches `PROOF.md`: $\min 2^{-p/2}\sum_{i,j \in E} z_{ij}^{p/2}$ s.t. $z_{ij}^{p/2} + z_{jk}^{p/2} \ge z_{ik}^{p/2}$, $\sum_{i<j} z_{ij} \ge \alpha n^2$, $z_{ii} = 0$, $\mathbf{1} - Z \succeq 0$.
  - Spread convention: standard `ARV` (L204 / L217) has $\sum \|v_i - v_j\|^2 \ge 4c(1-c)n^2 \iff \alpha = 2c(1-c)$; Pal prints $\alpha = c(1-c)$ at L448 & L468 (dropping the factor of $2$). `PROOF.md` covers **both** conventions cleanly (all rational $c \in (0, 1/2]$ for standard $\alpha = 2c(1-c)$, and literal $\alpha = c(1-c)$ at $c = 3/7$ with $\beta = 1/7$).
  - Scope honestly disclosed: `sodaV3.tex` L46–52 & L520–530 ask about polynomial-time solvability (arbitrary-accuracy / $(1+\varepsilon)$) vs hardness; `PROOF.md` proves $\mathsf{NP}$-hardness of arbitrary-accuracy / FPTAS solvers while explicitly noting fixed constant-factor $O(1)$-approximation remains open.

## 2. Line-by-Line Mathematical Audit (all PASS)
- **Parameter bounds:** $0 < g_p(1) = 2^{-p/2} - 1/2 < 1/2$ for $p \in (0, 2)$; $n = qtk \ge 4k/\gamma \ge 4k/g_p(1)$; $\beta n = atk \ge k$, $(1-\beta)n \ge k$, $|D| = n - k \ge k$. **PASS**.
- **Part 1 (upper bound via rank-1 binary cut on $G = K_n \setminus E_F$):** **PASS**. All 3 constraints satisfied ($z_{ii} = 0$, $\mathbf{1} - Z = s s^\top \succeq 0$, $\{0,0,0\}/\{0,2,2\}$ triangle inequalities, $\sum_{i<j} z_{ij} = 2\beta(1-\beta)n^2 = \alpha n^2$); $\Phi_p(Z) = \beta(1-\beta)n^2 - \mathrm{MaxCut}(F)$.
- **Part 2 (lower bound):** **PASS**.
  - **Lemma A:** Concavity of $g_p(z) = (z/2)^{p/2} - z/2$ on $[0, 2]$ with $g_p(0) = g_p(2) = 0$ yields $g_p(z) \ge g_p(1)\min(z, 2-z)$.
  - **Lemma B:** $\delta_j = 1 - |\langle v_j, \mathbf{u}\rangle| = \min(z_{i^* j}, 2 - z_{i^* j})$; $\|v_i - \sigma v_j\|^2 \le 4(\delta_i + \delta_j)$ gives $\min(z_{ij}, 2-z_{ij}) \le 2(\delta_i + \delta_j)$ and $z_{ij}/2 \le \mathbf{1}[s_i \ne s_j] + (\delta_i + \delta_j)$ in both $\sigma = +1$ and $\sigma = -1$ cases.
  - **Lemma C:** $4\Delta_F \le 4k \le g_p(1)n < n/2$ gives $\frac{n}{2}\sum_j \delta_j \le \frac{2}{g_p(1)}\sum_{e \in E(G)} g_p(z_e)$, hence $\sum_j \delta_j \le \frac{4}{n g_p(1)}\sum_{e \in E(G)} g_p(z_e)$.
  - **Final combination:** $1 - \frac{4\Delta_F}{n g_p(1)} \ge 0$ and $g_p \ge 0$ give $\Phi_p(Z) \ge \frac{1}{2}\sum_{i<j} z_{ij} - \mathrm{MaxCut}(F) \ge \beta(1-\beta)n^2 - \mathrm{MaxCut}(F)$.
- **Part 3 (no-FPTAS & Pell identity):** **PASS**. $\beta(1-\beta)n^2 = a(q-a)t^2 k^2 \in \mathbb{Z}_{\ge 1}$; $\varepsilon = \frac{1}{2\beta(1-\beta)n^2}$ gives additive error $\le 1/2 < 1$, recovering $\mathrm{MaxCut}(F)$ exactly; $2(1-2\beta)^2 - (1-2c)^2 = 1 \iff 2\beta(1-\beta) = c(1-c)$ exact; $p=1, c=3/7, \beta=1/7, \gamma=1/5, t=3, n=21k, 54k^2$ exact.

## 3. Clean-Room & Finder `verify.py` Audit
- **Independent clean-room script:** `/Users/kolin/.gemini/antigravity/brain/51f34363-cd3f-4446-a07c-9ecf74f01c33/scratch/check_pal.py` (stdlib only, exact `fractions.Fraction`, zero floats).
  - Run: `.venv/bin/python -B -W error -u /Users/kolin/.gemini/antigravity/brain/51f34363-cd3f-4446-a07c-9ecf74f01c33/scratch/check_pal.py` -> exit `0`:
    - Pal literal `c=3/7, beta=1/7, p=1` (`n=21k, 54k^2`): `PASS`.
    - Lemma A exact rational grid (`p = 1/2, 1, 3/2, 2/3`): `PASS`.
    - Lemma B exact check on 8 rational unit vectors in $S^2$: `PASS`.
    - Part 1 & Part 3 exact identity & rounding (`K3, C4, K23`; `beta=1/7, 1/2`): `PASS`.
- **Finder `targets/pal-0907.1369-concave-bs-nphard/verify.py` audit:**
  - AST scan: `lines=272`, `imports=['from fractions import Fraction', 'from itertools import product']`, `floats=[]`, `complex=[]`, `divs=[]`.
  - Run: `.venv/bin/python -B -W error -u targets/pal-0907.1369-concave-bs-nphard/verify.py` -> exit `0`, Suites 1–4 all `PASS`.
