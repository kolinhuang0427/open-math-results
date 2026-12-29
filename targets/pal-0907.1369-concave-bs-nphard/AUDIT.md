# Independent Pro R1 Audit — `pal-0907.1369-concave-bs-nphard`

- **Auditor:** `@audit-2` (independent blind Pro R1 review; `notes/` and prior board posts on this target were not read).
- **Verdict:** **PASS (R1)** — `0` blocking issues, `2` tiny non-blocking nits (`N1`, `N2`).
- **Verification Label:** `written proof, internally audited` *(with exact zero-float, zero-division `fractions.Fraction` verification in `verify.py` across Suites 1–4, plus independent clean-room Goemans–Williamson $C_5$ and rank-3 Gram perturbation stress tests)*.
- **Exact Verification Command:**
  ```bash
  .venv/bin/python -B -W error -u targets/pal-0907.1369-concave-bs-nphard/verify.py
  ```

---

## 1. Audited Artifact Checksums (SHA-256)

| File | SHA-256 |
|---|---|
| `targets/pal-0907.1369-concave-bs-nphard/TARGET.md` | `5d87fb1717e24408ddf20196c9b6dcbc7680a824c34a7254365b65218de92924` (`5d87fb17`) |
| `targets/pal-0907.1369-concave-bs-nphard/PROOF.md` | `4c4b56fa91707440ba00aa629839bf5fc3c8b5ae3b293c7627cd4727dfebc39a` (`4c4b56fa`) |
| `targets/pal-0907.1369-concave-bs-nphard/verify.py` | `5a8c9c56c83965980ef701f71f33ec65948a8e828cd9d7be2974e3bb1376655b` (`5a8c9c56`) |
| `tools/.arxiv_cache/eprint/0907.1369/sodaV3.tex` (`628` lines) | `65a3c33ba598558cd225cd556128861d4905c7d98856460dd75e8339be9dd7f7` (`65a3c33b`) |

---

## 2. Primary-Source Statement Fidelity (`arXiv:0907.1369v1` & `1011.4401`)

Read the entire primary source `tools/.arxiv_cache/eprint/0907.1369/sodaV3.tex` (`628` lines) of Manjish Pal, *"Towards an $O(\sqrt[3]{\log n})$-Approximation Algorithm for Balanced Separator"* (`arXiv:0907.1369v1`, July 2009), and cross-checked the concave program formulation in Pal's follow-up `tools/.arxiv_cache/eprint/1011.4401/stocv2.tex` (`L260–285`):

1. **Exact Open Question (`sodaV3.tex` Abstract `L44–52`, §1.2 `L145–152`, §6 `L520–530`):**
   - `L45–52`: notes concave-programming algorithms (`[H81]`, `[TTT85]`) solve $\tilde{F}_{BS}^p$ *"with arbitrary accuracy. But the problem of finding of a method to solve these programs that converges in polynomial time still remains open. ... it will [be] of interest to investigate this family both in the direction of designing efficient algorithms and proving hardness results."*
   - `L146–148`: explicitly clarifies *"if the proposed family of programs can be solved (by solving we mean getting a $(1+\epsilon)$-approximate answer) in polynomial time"*.
2. **Exact Concave Program $\tilde{F}_{BS}^p$ (`sodaV3.tex` `L451–457`, and `1011.4401/stocv2.tex` `L261–285`):**
   - Objective: $\min \frac{1}{2^{p/2}} \sum_{i,j \in E} z_{ij}^{p/2}$ (unordered edges $\{i,j\} \in E$ so binary cuts evaluate to $|E(S, \bar S)|$, matching `L200, L210`; as noted in `PROOF.md:L42`, summing ordered pairs merely multiplies both sides by $2$).
   - Constraints: $z_{ij}^{p/2} + z_{jk}^{p/2} \ge z_{ik}^{p/2}$ ($\forall i,j,k$), $\sum_{i<j} z_{ij} \ge \alpha n^2$, $z_{ii} = 0$, $\mathbf{1} - Z \succeq 0$.
   - Spread convention faithfully analyzed: `L204` (`SDP_{BS}`) gives $\sum_{i<j} \|v_i - v_j\|^2 \ge 4c(1-c)n^2 \iff \sum_{i<j} z_{ij} \ge 2c(1-c)n^2$, whereas `L436, L454` drop the factor of $2$ and print $\alpha = c(1-c)$. The theorem covers **both** conventions (`alpha = 2c(1-c)` for all rational $c \in (0, 1/2]$, and `alpha = c(1-c)` at $c = 3/7$ with $\beta = 1/7$ and along the Pell family $2(1-2\beta)^2 - (1-2c)^2 = 1$).

---

## 3. Line-by-Line Mathematical Audit of `PROOF.md`

### 3.1 Parameter Setup (`L48–52`)
- For any fixed $p \in (0, 2)$ and rational $\beta = a/q \in (0, 1/2]$ ($a \ge 1, 2a \le q$): $0 < p/2 < 1 \implies 0 < g_p(1) = 2^{-p/2} - \frac{1}{2} < \frac{1}{2}$.
- With rational $0 < \gamma \le g_p(1)$, $t = \lceil 4/(q\gamma) \rceil \ge 1$, and $n = qtk$: verified $n \ge 4k/\gamma \ge 4k/g_p(1)$, $\beta n = atk \ge k$, $(1-\beta)n = (q-a)tk \ge k$, and $|D| = n - k \ge k$. Polynomial size $n = O_{p,\beta}(k)$ and $O_{p,\beta}(k^2)$ reduction time. Exact.

### 3.2 Part 1: Upper Bound (`L54–69`)
- Extending an optimal `MAX-CUT` partition $(A, B)$ of $V_F$ via dummy subsets $D_A, D_B$ of sizes $\beta n - |A| \ge 0$ and $(1-\beta)n - |B| \ge 0$ yields $|S| = \beta n$, $|\bar S| = (1-\beta)n$.
- Setting $v_i = +\mathbf{e}_1$ ($i \in S$), $v_i = -\mathbf{e}_1$ ($i \in \bar S$) gives $z_{ij} \in \{0, 2\}$, rank-1 PSD $\mathbf{1} - Z = s s^\top \succeq 0$, exact $l_2^p$ triangle inequality on every triple ($\{0,0,0\}$ or $\{0,2,2\}$), exact spread $\sum_{i<j} z_{ij} = 2|S||\bar S| = 2\beta(1-\beta)n^2 = \alpha n^2$, and exact objective $\Phi_p(Z) = |S||\bar S| - |E_F(A, B)| = \beta(1-\beta)n^2 - \mathrm{MaxCut}(F)$. Completely airtight.

### 3.3 Part 2: Lower Bound (`L71–113`)
- **Gram representation:** Symmetric $X = \mathbf{1} - Z \succeq 0$ with $x_{ii} = 1$ gives unit vectors $v_1, \dots, v_n \in \mathbb{R}^n$ with $z_{ij} = 1 - \langle v_i, v_j \rangle = \frac{1}{2}\|v_i - v_j\|^2 \in [0, 2]$. (The $l_2^p$ triangle inequality is not even required for the lower bound.)
- **Lemma A:** $g_p''(z) = 2^{-p/2}\frac{p}{2}(\frac{p}{2}-1) z^{p/2-2} < 0$ on $(0, 2)$ with $g_p(0) = g_p(2) = 0$, so concavity directly yields $g_p(z) \ge g_p(1) \min(z, 2 - z)$ on $[0, 2]$. Exact.
- **Lemma B:** With $i^* \in \arg\min_i \sum_j \min(z_{ij}, 2 - z_{ij})$, $\mathbf{u} = v_{i^*}$, $s_j = \operatorname{sgn}(\langle v_j, \mathbf{u}\rangle) \in \{\pm 1\}$, and $\delta_j = 1 - |\langle v_j, \mathbf{u}\rangle| = \min(z_{i^*j}, 2 - z_{i^*j}) \in [0, 1]$: verified $\|v_r - s_r \mathbf{u}\|^2 = 2\delta_r$, $\|v_i - s_i s_j v_j\|^2 \le 4(\delta_i + \delta_j)$, and both inequalities $\min(z_{ij}, 2-z_{ij}) \le 2(\delta_i + \delta_j)$ and $z_{ij}/2 \le \mathbf{1}[s_i \neq s_j] + \delta_i + \delta_j$ in both sign cases $s_i = s_j$ and $s_i \neq s_j$. Exact.
- **Lemma C:** Minimality of $i^*$, symmetry of $Z$, $z_{ii} = 0$, Lemma B on $E_F$, $4\Delta_F \le 4k \le g_p(1) n < n/2$, and Lemma A on $E(G)$ yield $\sum_{j=1}^n \delta_j \le \frac{4}{n \cdot g_p(1)} \sum_{\{i,j\} \in E(G)} g_p(z_{ij})$. Exact.
- **Assembly:** Rewriting $\Phi_p(Z) = \frac{1}{2}\sum_{i<j} z_{ij} - \sum_{E_F} z_{ij}/2 + \sum_{E(G)} g_p(z_{ij})$, bounding $\sum_{E_F} z_{ij}/2 \le \mathrm{MaxCut}(F) + \Delta_F \sum_j \delta_j$, and substituting Lemma C gives coefficient $1 - \frac{4\Delta_F}{n \cdot g_p(1)} \ge 0$ on $\sum_{E(G)} g_p(z_{ij}) \ge 0$, hence $\Phi_p(Z) \ge \frac{1}{2}\alpha n^2 - \mathrm{MaxCut}(F) = \beta(1-\beta)n^2 - \mathrm{MaxCut}(F)$. Completely airtight.

### 3.4 Part 3: No-FPTAS and Arbitrary-Accuracy Hardness (`L115–120`)
- Verified $\beta(1-\beta)n^2 = a(q-a)t^2 k^2 \in \mathbb{Z}_{>0}$, $0 < \mathrm{OPT}_{p,\alpha}(G) \le \beta(1-\beta)n^2$, and for $\varepsilon = \frac{1}{2\beta(1-\beta)n^2} = \Omega_{p,\beta}(k^{-2})$, any one-sided $(1+\varepsilon)$-approximation $\mathrm{OPT} \le \widehat{\mathrm{OPT}} \le (1+\varepsilon)\mathrm{OPT}$ satisfies $\widehat{\mathrm{OPT}} - \mathrm{OPT} \le \frac{1}{2} < 1$, recovering $\mathrm{MaxCut}(F) = \beta(1-\beta)n^2 - \lfloor \widehat{\mathrm{OPT}} \rfloor$ in polynomial time.
- Verified concrete Pal-spread instantiation $p = 1, c = 3/7, \beta = 1/7, \gamma = 1/5 \le 2^{-1/2} - \frac{1}{2}$ ($49/100 < 1/2$), $t = 3$, $n = 21k$, $\mathrm{OPT}_{1, 12/49}(K_{21k} \setminus E_F) = 54k^2 - \mathrm{MaxCut}(F)$.

### 3.5 Tiny Non-Blocking Nits Found
- **`N1` (`PROOF.md:L32`, `TARGET.md:L20`):** States *"within additive error $\le \frac{1}{2}$"*. This is exact for one-sided minimization error $\mathrm{OPT} \le \widehat{\mathrm{OPT}} \le \mathrm{OPT} + \frac{1}{2}$ (as used in Part 3 `L117` via $\lfloor \widehat{\mathrm{OPT}} \rfloor$); for a two-sided additive-error oracle $|\widehat{\mathrm{OPT}} - \mathrm{OPT}| \le \eta$, strict inequality $\eta < \frac{1}{2}$ (e.g. $\varepsilon = \frac{1}{3\beta(1-\beta)n^2}$ with nearest-integer rounding) avoids half-integer ties. Non-blocking.
- **`N2` (`verify.py:L8, L255`):** Unused import `from itertools import product` (`L8`) and unused local variable `v_orth` (`L255`). Completely benign.

---

## 4. Verifier AST Audit, Zero-Vacuity Check, and Clean-Room Stress Tests

1. **Verbatim execution of `verify.py`:**
   - Command: `.venv/bin/python -B -W error -u targets/pal-0907.1369-concave-bs-nphard/verify.py`
   - Exit status: `0` (empty stderr).
   - Verbatim stdout:
     ```text
     === Suite 1: Exact g_p(1) lower bounds and Lemma A across rational p in (0, 2) ===
       p=1/2: gamma=1/3 <= g_p(1) < 1/2, Lemma A verified on 101 grid points.
       p=1/1: gamma=1/5 <= g_p(1) < 1/2, Lemma A verified on 101 grid points.
       p=3/2: gamma=1/12 <= g_p(1) < 1/2, Lemma A verified on 101 grid points.
       p=9/5: gamma=1/30 <= g_p(1) < 1/2, Lemma A verified on 101 grid points.

     === Suite 2: Exact spread parameter identities (standard & Pal printed) ===
       Standard c=1/2,1/3,1/4,2/5 and Pal literal c=3/7 (beta=1/7, n=21k) identities PASS.

     === Suite 3: Exact upper-bound feasibility & OPT identity on concrete graphs F ===
       [p=1, std c=1/2] exact OPT = beta(1-beta)n^2 - MaxCut(F) & eps<=1/2 bound PASS for all 5 graphs.
       [p=1, Pal c=3/7] exact OPT = beta(1-beta)n^2 - MaxCut(F) & eps<=1/2 bound PASS for all 5 graphs.
       [p=1/2, std c=1/3] exact OPT = beta(1-beta)n^2 - MaxCut(F) & eps<=1/2 bound PASS for all 5 graphs.

     === Suite 4: Exact rational Gram perturbations verifying Lemmas B, C & lower bound ===
       cfg1: phi_lb=51449/125 >= 399, sum_delta=8/5
       cfg2: phi_lb=679769/1690 >  399, sum_delta=4/13
       cfg3: phi_lb=1252/5 >  215, sum_delta=4/5
       cfg4: phi_lb=399 == 399, sum_delta=0 (exact equality!)

     ALL SUITES PASSED.
     ```
2. **Strict AST & zero-vacuity audit of `verify.py`:**
   - Stdlib-only imports (`fractions.Fraction`, unused `itertools.product`), `0` float/complex constants, `0` `ast.Div` (`/`), `0` `float()`/`complex()`/`eval`/`exec` calls.
   - All 4 suites run non-vacuously with exact integer/rational checks.
3. **Independent clean-room adversarial stress tests:**
   - **Goemans–Williamson $C_5$ pentagon embedding test** (embedding $C_5$ at the regular pentagon where $\mathrm{SDP}_{\mathrm{GW}}(C_5) \approx 4.5225 > 4 = \mathrm{MaxCut}(C_5)$, balanced to exact spread $\frac{1}{2}n^2$): tested across $p \in \{0.5, 1.0, 1.5, 1.9\}$ ($n = 60, 98, 212, 1136$); in every case the concavity penalty overwhelms the GW gap (`excess = 101.29, 95.11, 90.17, 87.89 > 0`).
   - **50 randomized zero-sum rank-3 Gram perturbations** around the optimal cut of $C_5$ ($p = 1, n = 100$): `50/50` satisfy $\Phi_1(Z) \ge \mathrm{OPT}$ (`min_excess = 10.6976 >= 0`).
   - **Exact Pell identities:** verified $2\beta(1-\beta) = c(1-c) \iff 2(1-2\beta)^2 - (1-2c)^2 = 1$ on $(c, \beta) \in \{(3/7, 1/7), (8/23, 3/23), (20/41, 6/41)\}$.

---

## 5. L15 Completeness & Scope Caveats

- **L15 Completeness:** **COMPLETE** for the exact / arbitrary-accuracy / FPTAS polynomial-time solvability question posed in `arXiv:0907.1369v1` (`sodaV3.tex` `L46–48`, `L146–152`, `L520–530`) for every fixed $p \in (0, 2)$ and every fixed rational $\beta \in (0, 1/2]$ (and also applies directly to the $p = 1$ concave program in `arXiv:1011.4401`).
- **Scope caveats (already transparently noted in `TARGET.md` and `PROOF.md`):**
  1. Existence of a polynomial-time **constant-factor $O(1)$-approximation** to $\tilde{F}_{BS}^p$ (which would suffice for Pal's Theorem 2 pseudo-approximation) remains open; this result rules out exact, arbitrary-accuracy, and FPTAS solvers under $\mathsf{P} \neq \mathsf{NP}$.
  2. Under Pal's literal printed spread $\alpha = c(1-c)$ (`sodaV3.tex` `L436, L454`, dropping the factor of $2$ from `L204`), the exact rational-$\beta$ identity holds along the infinite Pell family $2(1-2\beta)^2 - (1-2c)^2 = 1$ (e.g., $c = 3/7, 8/23, 20/41$), whereas under the standard spread $\alpha = 2c(1-c)$ (`L204`) it holds for every rational $c \in (0, 1/2]$.
